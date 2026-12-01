"""Extract quoted statutory text from GPO public-law HTML into one-line-per-provision form.
gpo_block(path, start, end): text between the first line containing `start` and the next line
containing `end` (exclusive). Each source paragraph that opens with ``( starts a new line;
a heading paragraph ending in '--' is joined to the next line, as the Code prints it."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import re, html


def gpo_block(path, start, end, from_line=0):
    L = html.unescape(open(path).read()).split('\n')
    i = next(k for k in range(from_line, len(L)) if start in L[k])
    j = next(k for k in range(i + 1, len(L)) if end in L[k])
    paras, cur = [], []
    for ln in L[i:j]:
        if re.match(r'\s*\[\[Page', ln) or not ln.strip():
            continue
        s = ln.strip()
        if s.startswith('``') and cur:
            paras.append(' '.join(cur)); cur = []
        cur.append(s)
    if cur:
        paras.append(' '.join(cur))
    out = []
    for p in paras:
        p = re.sub(r'<<NOTE:[^>]*>>\s*', '', p)
        p = re.sub(r'^``', '', p)
        p = re.sub(r"''\.?$", '', p)
        p = p.replace('``', '"').replace("''", '"').replace('--', '—')
        p = re.sub(r"`([^`']*)'", r'"\1"', p)
        p = re.sub(r'\s+', ' ', p).strip()
        if out and out[-1].endswith('—') and re.match(r'\(\w+\) [A-Z][^—]*\.—', out[-1].split(') ', 1)[0] + ') x') is None and re.search(r'\.—$', out[-1]):
            out[-1] = out[-1] + p
        else:
            out.append(p)
    return out
