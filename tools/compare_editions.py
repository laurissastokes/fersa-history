"""Compare rebuilt versions of a section with each annual U.S. Code edition.
usage: compare_editions.py <versions.json> <glob of edition html> <out.json>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys, json, glob, re, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from usc_html import parse

versions = json.load(open(sys.argv[1]))
order = [v['law'] for v in versions]
PL = re.compile(r'Pub\.\s*L\.\s*(\d+)[–-](\d+)')


def norm(line):
    s = line
    s = s.replace('--', '—').replace('–', '-')
    s = s.replace('’', "'").replace('‘', "'").replace('``', '"').replace("''", '"')
    s = s.replace('"', "'")
    s = re.sub(r'(\d)1/2\b', r'\1½', s)
    s = re.sub(r'\)\s+\(', ')(', s)
    s = re.sub(r'(\d) \(', r'\1(', s)
    s = re.sub(r'^§\s*', '§ ', s)
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'\s+([,.;:])', r'\1', s)
    return s


def table_norm(lines):
    out = []
    for l in lines:
        if l.startswith('[table]'):
            cells = [c.strip(' .') for c in l[7:].split('|')]
            out.append('[table] ' + ' | '.join(c for c in cells if c))
        else:
            out.append(l)
    return out


HEAD_ONLY = re.compile(r"^(\(\w+\))+ [A-Z][^.—]*\.—$")


def norm_lines(lines):
    out = []
    for l in (norm(x) for x in table_norm(lines)):
        if out and HEAD_ONLY.match(out[-1]):
            out[-1] += l   # a run-in heading printed on its own line
        else:
            out.append(l)
    return out


results = []
for f in sorted(glob.glob(sys.argv[2])):
    year = re.search(r'_(\d{4})\.htm', f).group(1)
    d = parse(f)
    if not d['lines'] or len(d['lines']) < 2:
        results.append({'edition': year, 'error': 'no section text'})
        continue
    credit_pls = ['%s-%s' % m for m in PL.findall(d['credit'])]
    included = [p for p in order if p in credit_pls]
    expected = included[-1] if included else order[0]
    missing_from_credit = [p for p in order[:order.index(expected) + 1] if p not in credit_pls]
    ed = norm_lines(d['lines'])
    # best match against all versions, to report if edition matches a different version
    scores = []
    for v in versions:
        vn = norm_lines(v['lines'])
        r = difflib.SequenceMatcher(None, vn, ed, autojunk=False).ratio()
        scores.append((r, v['law']))
    best = max(scores)
    ev = versions[order.index(expected)]
    vn = norm_lines(ev['lines'])
    diff = [l for l in difflib.unified_diff(vn, ed, f"rebuilt after Pub. L. {expected}", f"U.S.C. {year} ed.", lineterm='', n=0)
            if not l.startswith('@@')]
    results.append({'edition': year, 'expected_version': expected, 'best_match': best[1],
                    'best_ratio': round(best[0], 5), 'identical': vn == ed,
                    'credit_missing': missing_from_credit, 'diff': diff})
json.dump(results, open(sys.argv[3], 'w'), indent=1)
for r in results:
    if 'error' in r:
        print(r['edition'], r['error']); continue
    flag = 'IDENTICAL' if r['identical'] else f"{len([l for l in r['diff'] if l[:1] in '+-' and l[:3] not in ('+++','---')])} diff lines"
    print(f"{r['edition']}: expect after {r['expected_version']:8s} best={r['best_match']:8s} {flag}"
          + (f"  credit lacks {r['credit_missing']}" if r['credit_missing'] else ''))
