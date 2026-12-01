"""Build the site from the data in this repository.

    python build.py            -> writes _site/index.html and copies files/ into _site/files/

GitHub runs this automatically on every change (see .github/workflows/pages.yml), so you
normally never run it yourself. Run it locally only to preview: then open _site/index.html.

What it reads
  site.yaml                         repository name, used for the "Suggest an explanation" links
  data/sections.yaml                which sections appear, in what order, with their headings
  data/sections/<num>/versions.json the text of the section after each law (made by tools/rebuild_<num>.py)
  data/sections/<num>/notes.yaml    the notes for each law: names, effective dates, flags, "why" quotes
  data/sections/<num>/bill.json     the 1985-86 bill versions, if the section has them
  template/index.template.html      the page design
  files/                            PDFs the site links to
"""
import json, os, re, shutil, sys, difflib

try:
    import yaml
except ImportError:
    sys.exit('PyYAML is needed: pip install pyyaml')

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from amend import paths, leading  # noqa: E402

OUT = os.path.join(ROOT, '_site')
BILL_SHORT = {'s1527_is': 'S. 1527 (introduced)', 's1527_rs': 'S. 1527 (reported)', 'hr3660_ih': 'H.R. 3660',
              'hr2672_eas': 'Senate amendment', 'conf': 'Conference'}
LAW_KEYS = {'name', 'effective', 'changed', 'notes', 'flags', 'why', 'why_none', 'support'}
WHY_KEYS = {'quote', 'cite', 'link', 'in_zip', 'provision', 'caveat'}
problems = []
WITHHELD = set()   # from site.yaml: withheld_files


def problem(where, msg):
    problems.append(f'{where}: {msg}')


# ---------- reading and checking notes.yaml ----------
def load_yaml(path):
    try:
        with open(path, encoding='utf-8') as f:
            return yaml.safe_load(f) or {}
    except yaml.YAMLError as e:
        mark = getattr(e, 'problem_mark', None)
        where = f'{os.path.relpath(path, ROOT)}, line {mark.line + 1}' if mark else os.path.relpath(path, ROOT)
        problem(where, 'this file is not valid YAML. Common causes: a quote containing a colon or a quotation mark '
                       'that is not wrapped in "double quotes", or indentation that does not line up. '
                       f'(YAML said: {getattr(e, "problem", e)})')
        return None


def as_list(x):
    return x if isinstance(x, list) else ([] if x is None else [x])


def check_notes(num, notes, laws):
    where = f'data/sections/{num}/notes.yaml'
    if not isinstance(notes, dict):
        problem(where, 'should be a list of laws (e.g. "101-335:") each with its notes underneath')
        return {}
    out = {}
    for law, e in notes.items():
        law = str(law)
        if law not in laws:
            problem(where, f'"{law}" is not one of the laws that changed § {num} ({", ".join(laws)}). '
                           'Check the number, or add the law with a rebuild script first (README: "A new amending law").')
            continue
        e = e or {}
        if not isinstance(e, dict):
            problem(f'{where}, {law}', 'the notes under a law should be keys such as name:, notes:, why:')
            continue
        for k in e:
            if k not in LAW_KEYS:
                problem(f'{where}, {law}', f'unknown key "{k}" (allowed: {", ".join(sorted(LAW_KEYS))})')
        why = []
        for n, w in enumerate(as_list(e.get('why')), 1):
            if not isinstance(w, dict):
                problem(f'{where}, {law}, why #{n}', 'each why entry needs "- quote:" and "cite:" lines')
                continue
            for k in w:
                if k not in WHY_KEYS:
                    problem(f'{where}, {law}, why #{n}', f'unknown key "{k}" (allowed: {", ".join(sorted(WHY_KEYS))})')
            if not str(w.get('quote') or '').strip():
                problem(f'{where}, {law}, why #{n}', 'missing quote:')
            if not str(w.get('cite') or '').strip():
                problem(f'{where}, {law}, why #{n}', 'missing cite: (the page it came from)')
            link = str(w.get('link') or '')
            if link and not link.startswith(('http://', 'https://')):
                fn = link.split('#')[0]
                if not os.path.exists(os.path.join(ROOT, fn)) and os.path.basename(fn) not in WITHHELD:
                    problem(f'{where}, {law}, why #{n}', f'link "{link}" is not a web address and there is no such file in the repository')
            ent = {'q': str(w.get('quote', '')).strip(), 'cite': str(w.get('cite', '')).strip()}
            if link.startswith(('http://', 'https://')):
                ent['url'] = link
            elif link:
                ent['href'] = link
            for a, b in (('in_zip', 'file'), ('provision', 'prov'), ('caveat', 'caveat')):
                if w.get(a):
                    ent[b] = str(w[a])
            why.append(ent)
        sup = []
        for n, s in enumerate(as_list(e.get('support')), 1):
            if not isinstance(s, dict) or not s.get('label'):
                problem(f'{where}, {law}, support #{n}', 'each support entry needs "- label:" (and usually href:)')
                continue
            sup.append({'label': str(s['label']), 'href': s.get('href')})
        out[law] = {'name': str(e.get('name') or ''), 'eff': e.get('effective'), 'changed': as_list(e.get('changed')),
                    'notes': [str(x) for x in as_list(e.get('notes'))], 'flags': [str(x) for x in as_list(e.get('flags'))],
                    'why': why, 'whyNone': e.get('why_none'), 'support': sup}
    return out


# ---------- one section's page data (same logic the site has always used) ----------
def fmt(p):
    return ''.join(f'({t})' for t in p)


def subs(lines):
    return {q[0] for q in paths(lines) if q and q[0] != '?cont'}


def changed(prev, cur):
    pa, pb = paths(prev), paths(cur)
    ch = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, prev, cur, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        for p in pa[i1:i2] + pb[j1:j2]:
            if p and p[0] == '?cont':
                p = p[1:]
            s = fmt(p[:2])
            if s and s not in ch:
                ch.append(s)
    before, after = subs(prev), subs(cur)
    out, done = [], set()
    for c in ch:
        sub = re.match(r'\(([^)]+)\)', c).group(1)
        if sub in done:
            continue
        if sub not in before:
            out.append(f'added ({sub})'); done.add(sub); continue
        if sub not in after:
            out.append(f'struck ({sub})'); done.add(sub); continue
        if c == f'({sub})':
            out = [x for x in out if not x.startswith(f'({sub})(')]
            out.append(c); done.add(sub); continue
        out.append(c)
    return out


def depth(lines):
    d = []
    for ln, p in zip(lines, paths(lines)):
        if not p:
            d.append(0)
        elif p[0] == '?cont':
            d.append(max(0, len(p) - 2))
        else:
            t, _ = leading(ln); d.append(max(0, len(p) - len(t)))
    return d


def section_page(num, heading):
    sdir = os.path.join(ROOT, 'data', 'sections', num)
    V = json.load(open(os.path.join(sdir, 'versions.json'), encoding='utf-8'))
    laws = [v['law'] for v in V]
    raw = load_yaml(os.path.join(sdir, 'notes.yaml')) if os.path.exists(os.path.join(sdir, 'notes.yaml')) else {}
    M = check_notes(num, raw, laws) if raw is not None else {}
    pool, idx = [], {}

    def L(lines):
        o = []
        for l in lines:
            if l not in idx:
                idx[l] = len(pool); pool.append(l)
            o.append(idx[l])
        return o

    vs = []
    bj_path = os.path.join(sdir, 'bill.json')
    if os.path.exists(bj_path):
        bj = json.load(open(bj_path, encoding='utf-8'))
        for bv in bj['versions']:
            notes = [x for x in (bv.get('note'), bj.get('note') if bv['id'] == 'conf' else None) if x]
            vs.append({'i': len(vs), 'kind': 'bill', 'law': bv['id'], 'label': bv['label'], 'short': BILL_SHORT[bv['id']], 'date': bv['date'],
                       'bill_secs': bv.get('bill_secs') or [], 'src': bv.get('file'), 'href': bv.get('href'), 'notes': notes,
                       'why': bv.get('why', []), 'lines': L(bv['lines']), 'depth': depth(bv['lines'])})
        if bj.get('note') and vs:
            vs[0]['notes'] = vs[0]['notes'] + [bj['note']]
    base = len(vs)
    for n, v in enumerate(V):
        m = M.get(v['law'], {})
        vs.append({'i': base + n, 'orig': n == 0 and v['law'] == '99-335', 'law': v['law'], 'date': v['date'], 'cite': v.get('cite'),
                   'name': m.get('name', ''), 'eff': m.get('eff'), 'notes': m.get('notes', []), 'flags': m.get('flags', []),
                   'why': m.get('why', []), 'whyNone': m.get('whyNone'), 'support': m.get('support', []),
                   'changed': m.get('changed') or (changed(V[n - 1]['lines'], v['lines']) if n else []),
                   'lines': L(v['lines']), 'depth': depth(v['lines'])})
    return {'pool': pool, 'versions': vs, 'num': num, 'heading': heading}


# ---------- links to files that are not in files/ are shown as plain text ----------
def drop_missing_files(obj):
    if isinstance(obj, dict):
        for k in ('href',):
            h = obj.get(k)
            if isinstance(h, str) and h.startswith('files/') and not os.path.exists(os.path.join(ROOT, h.split('#')[0])):
                obj[k] = None
        for v in obj.values():
            drop_missing_files(v)
    elif isinstance(obj, list):
        for v in obj:
            drop_missing_files(v)


def main():
    site = load_yaml(os.path.join(ROOT, 'site.yaml')) or {}
    WITHHELD.update(str(x) for x in as_list(site.get('withheld_files')))
    order = load_yaml(os.path.join(ROOT, 'data', 'sections.yaml')) or []
    secs = []
    for n, s in enumerate(order, 1):
        if not isinstance(s, dict) or 'section' not in s:
            problem('data/sections.yaml', f'entry #{n} needs "- section:" and "heading:"'); continue
        num = str(s['section'])
        if not os.path.exists(os.path.join(ROOT, 'data', 'sections', num, 'versions.json')):
            problem('data/sections.yaml', f'§ {num} is listed but data/sections/{num}/versions.json does not exist'); continue
        secs.append(section_page(num, str(s.get('heading', ''))))
    if problems:
        print('The site was NOT built. Please fix:\n', file=sys.stderr)
        for p in problems:
            print('  - ' + p, file=sys.stderr)
        sys.exit(1)
    drop_missing_files(secs)
    data = json.dumps({'sections': secs}, separators=(',', ':'), ensure_ascii=False).replace('</', '<\\/')
    tpl = open(os.path.join(ROOT, 'template', 'index.template.html'), encoding='utf-8').read()
    html = tpl.replace('__DATA__', data).replace('__REPO__', str(site.get('repository', '')))
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(html)
    shutil.copytree(os.path.join(ROOT, 'files'), os.path.join(OUT, 'files'))
    open(os.path.join(OUT, '.nojekyll'), 'w').close()
    print(f'Built _site/index.html: {len(secs)} sections, {sum(len(s["versions"]) for s in secs)} versions.')


if __name__ == '__main__':
    main()
