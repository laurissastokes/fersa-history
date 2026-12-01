"""Extract section text (body only, one line per paragraph) plus source credit and
notes from a govinfo USCODE annual-edition section HTML page."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import re, html, sys, json


def clean(s):
    s = re.sub(r'<sup>.*?</sup>', '', s, flags=re.S)        # footnote markers
    s = re.sub(r'<br[^>]*>|<p[^>]*>', ' ', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s)
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', s).strip()


def table_lines(h, divstyle):
    """Return '[table] left | right' lines; header rows merged into one line."""
    rows = []
    if divstyle:
        for r in re.findall(r'<div><div class="[^"]*left[^"]*">(.*?)</div><div class="[^"]*right[^"]*">(.*?)</div></div>', h, re.S):
            rows.append(([clean(r[0]), clean(r[1])], '<strong>' in r[0]))
    else:
        for r in re.findall(r'<tr[^>]*>(.*?)</tr>', h, re.S):
            cells = re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', r, re.S)
            rows.append(([clean(c) for c in cells], '<th' in r))
    head = None
    out = []
    for cells, is_head in rows:
        if is_head:
            head = cells if head is None else [ (a + ('' if a.endswith('-') else ' ') + b).replace('- ', '').replace('-', '') if a.endswith('-') else a + ' ' + b for a, b in zip(head, cells)]
        else:
            if head is not None:
                out.append('[table] ' + ' | '.join(re.sub(r'\s+', ' ', c).strip() for c in head)); head = None
            out.append('[table] ' + ' | '.join(c for c in cells if c))
    if head is not None:
        out.append('[table] ' + ' | '.join(head))
    return out


def parse(path):
    t = open(path, encoding='utf-8', errors='ignore').read()
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    m = re.search(r'<h3 class="section-head">(.*?)</h3>', t, re.S)
    head = clean(m.group(1)) if m else ''
    start = m.end() if m else 0
    sc = re.search(r'<p class="source-credit">(.*?)</p>', t, re.S)
    end = sc.start() if sc else len(t)
    body = t[start:end]
    lines = [head]
    # paragraphs and table rows in order
    for pm in re.finditer(r'<p class="(statutory-body[^"]*)"[^>]*>(.*?)</p>|<table[^>]*>(.*?)</table>|<div class="analysis-style-table">(.*?)</div>\s*(?=<p)', body, re.S):
        if pm.group(3) is not None or pm.group(4) is not None:
            lines.extend(table_lines(pm.group(3) or pm.group(4), pm.group(4) is not None))
        else:
            c = clean(pm.group(2))
            if c:
                lines.append(c)
    notes = []
    for nm in re.finditer(r'<h4 class="note-head">(.*?)</h4>(.*?)(?=<h4 class="note-head">|$)', t[end:], re.S):
        notes.append({'head': clean(nm.group(1)),
                      'body': [clean(p) for p in re.findall(r'<p class="note-body[^"]*"[^>]*>(.*?)</p>', nm.group(2), re.S)]})
    cur = re.search(r'United States Code, (\d{4}) Edition', clean(t))
    return {'edition': cur.group(1) if cur else '', 'lines': lines,
            'credit': clean(sc.group(1)) if sc else '', 'notes': notes}


if __name__ == '__main__':
    d = parse(sys.argv[1])
    if len(sys.argv) > 2:
        json.dump(d, open(sys.argv[2], 'w'), indent=1)
    else:
        print('\n'.join(d['lines']))
        print('--', d['credit'][:300])
