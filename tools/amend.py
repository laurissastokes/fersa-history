"""Minimal statutory amendment engine.

A section is a list of lines; each line is one paragraph whose text begins with its
designation(s), e.g. "(b)(1)(A) The Executive Director ...". Line 0 is the heading.
Paths are tuples like ('b','4') or ('c','2','B','ii').

Every operation either succeeds exactly as the statute instructs or raises
AmendError, so nothing is silently forced. Operations executed in a non-literal way
(e.g. 'probable intent') must be done explicitly with note=... so they get flagged.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import re

ROMAN_L = ['i','ii','iii','iv','v','vi','vii','viii','ix','x','xi','xii','xiii','xiv','xv']
ROMAN_U = [r.upper() for r in ROMAN_L]
DES = re.compile(r'^\(([0-9]+|[a-z]{1,4}|[A-Z]{1,4})\)')


class AmendError(Exception):
    pass


def kind(tok, prev_kinds, nxt=None):
    if tok.isdigit():
        return 1                                   # paragraph
    if tok.isupper():
        # subclause (I) etc. only below a clause
        if tok in ROMAN_U and 3 in prev_kinds and (tok == 'I' or prev_kinds.get(4)):
            return 4
        return 2                                   # subparagraph
    # lowercase: subsection or clause. A roman numeral followed by a paragraph
    # number ("(i)(1)") can only be a subsection.
    if nxt is not None and nxt.isdigit():
        return 0
    if tok in ROMAN_L and 2 in prev_kinds and (tok == 'i' or prev_kinds.get(3)):
        return 3
    return 0                                       # subsection


def leading(text):
    toks = []
    t = text
    while True:
        m = DES.match(t)
        if not m:
            break
        toks.append(m.group(1))
        t = t[m.end():]
    return toks, t


def paths(lines):
    """Return list of full paths (tuple) for each line (heading -> ())."""
    out = [()]
    cur = {}          # level -> token (None = phantom level, kept for kind() but not in paths)
    after_flush = False
    for ln in lines[1:]:
        toks, _ = leading(ln)
        p = None
        for n_, tok in enumerate(toks):
            k = kind(tok, cur, toks[n_ + 1] if n_ + 1 < len(toks) else None)
            cur = {lv: v for lv, v in cur.items() if lv < k}
            # Clauses (i), (ii)... that follow flush ("concluding") text after a paragraph's
            # subparagraphs belong to the paragraph itself, e.g. 8401(11)(i) and 8401(19)(i).
            if after_flush and k == 3 and tok == 'i' and cur.get(2):
                cur[2] = None
            cur[k] = tok
        if toks:
            after_flush = False
        p = tuple(cur[k] for k in sorted(cur) if cur[k] is not None)
        if not toks:
            after_flush = True
        out.append(p if toks else ('?cont',) + p)
    return out


class Section:
    def __init__(self, lines):
        self.lines = list(lines)
        self.log = []          # (law, provision, description, status)

    def text(self):
        return '\n'.join(self.lines) + '\n'

    def find(self, path):
        """Index of the line whose path == path (path is the paragraph's own full path)."""
        ps = paths(self.lines)
        path = tuple(path)
        n = len(path)
        hits = []
        for i, p in enumerate(ps):
            if not p or p[0] == '?cont' or p[:n] != path:
                continue
            toks, _ = leading(self.lines[i])
            if len(p) - len(toks) <= n - 1:      # this line introduces level n
                hits.append(i)
        if not hits:
            # allow path to match the deepest designation on a combined line like (b)(1)(A)
            raise AmendError(f'provision {fmt(path)} not found')
        return hits[0]

    def span(self, path):
        """Line indexes for a provision and all its subdivisions."""
        ps = paths(self.lines)
        i = self.find(path)
        n = len(path)
        j = i + 1
        while j < len(ps):
            p = ps[j]
            pp = p[1:] if p and p[0] == '?cont' else p
            if len(pp) > n and pp[:n] == tuple(path):
                j += 1
                continue
            if p and p[0] == '?cont' and pp[:n] == tuple(path):
                j += 1
                continue
            break
        return i, j

    # ---------- operations ----------
    def _rec(self, law, prov, desc, status='executed'):
        # typographic normalization: "(A) (i) The" -> "(A)(i) The" (designations run together)
        for k, ln in enumerate(self.lines):
            m = re.match(r'^((?:\([0-9A-Za-z]{1,4}\))+)\s+(\([0-9A-Za-z]{1,4}\)\s)', ln)
            while m:
                last = re.findall(r'\(([0-9A-Za-z]{1,4})\)', m.group(1))[-1]
                if m.group(2).strip() == f'({last})':
                    break          # doubled designation (drafting error) kept as printed: "(ii) (ii)"
                ln = m.group(1) + ln[m.end(1):].lstrip()
                m = re.match(r'^((?:\([0-9A-Za-z]{1,4}\))+)\s+(\([0-9A-Za-z]{1,4}\)\s)', ln)
            self.lines[k] = ln
        self.log.append({'law': law, 'prov': prov, 'desc': desc, 'status': status})

    def substitute(self, law, prov, path, old, new, count=1, within_span=False, note=None):
        """'striking "old" and inserting "new"' (count = how many occurrences instruction covers; 0=all)."""
        i, j = self.span(path) if within_span else (self.find(path), self.find(path) + 1)
        block = '\n'.join(self.lines[i:j])
        n = block.count(old)
        if n == 0:
            raise AmendError(f'{law} {prov}: "{old}" not found in {fmt(path)}')
        if count and n != count and not note:
            raise AmendError(f'{law} {prov}: "{old}" occurs {n}x in {fmt(path)}, instruction expects {count}')
        block = block.replace(old, new) if (count == 0 or count >= n) else block.replace(old, new, count)
        self.lines[i:j] = block.split('\n')
        self._rec(law, prov, f'in {fmt(path)}, struck "{old}" and inserted "{new}"' + (f' [{note}]' if note else ''),
                  'executed-probable-intent' if note else 'executed')

    def insert(self, law, prov, path, new, after=None, before=None, within_span=False, note=None):
        i, j = self.span(path) if within_span else (self.find(path), self.find(path) + 1)
        block = '\n'.join(self.lines[i:j])
        anchor = after if after is not None else before
        n = block.count(anchor)
        if n != 1 and not note:
            raise AmendError(f'{law} {prov}: anchor "{anchor}" occurs {n}x in {fmt(path)}')
        k = block.find(anchor)
        if k < 0:
            raise AmendError(f'{law} {prov}: anchor "{anchor}" not found in {fmt(path)}')
        pos = k + len(anchor) if after is not None else k
        block = block[:pos] + new + block[pos:]
        self.lines[i:j] = block.split('\n')
        self._rec(law, prov, f'in {fmt(path)}, inserted "{new}" ' + (f'after "{after}"' if after is not None else f'before "{before}"') + (f' [{note}]' if note else ''),
                  'executed-probable-intent' if note else 'executed')

    def strike(self, law, prov, path, old, within_span=False, note=None):
        self.substitute(law, prov, path, old, '', within_span=within_span, note=note)
        self.log[-1]['desc'] = f'in {fmt(path)}, struck "{old}"' + (f' [{note}]' if note else '')

    def add_after(self, law, prov, path, newlines, desc='added'):
        """Insert whole new paragraphs after the full span of path."""
        _, j = self.span(path)
        self.lines[j:j] = newlines
        self._rec(law, prov, f'{desc} after {fmt(path)}: ' + ' / '.join(l[:60] for l in newlines))

    def add_end(self, law, prov, newlines, desc='added at end of section'):
        self.lines.extend(newlines)
        self._rec(law, prov, desc + ': ' + ' / '.join(l[:60] for l in newlines))

    def replace_span(self, law, prov, path, newlines, desc='amended to read as follows'):
        i, j = self.span(path)
        old = self.lines[i:j]
        self.lines[i:j] = newlines
        self._rec(law, prov, f'{fmt(path)} {desc}')
        return old

    def strike_span(self, law, prov, path):
        i, j = self.span(path)
        old = self.lines[i:j]
        del self.lines[i:j]
        self._rec(law, prov, f'struck {fmt(path)}')
        return old

    def redesignate(self, law, prov, path, new_tok):
        """Change the last designation of path (on its own line) to new_tok."""
        i = self.find(path)
        ln = self.lines[i]
        old_tok = path[-1]
        # the token for this level is the last leading token on a combined line only if path depth matches
        toks, rest = leading(ln)
        # rebuild: replace the token belonging to this path level
        depth_before = len(path) - len(toks)
        idx = len(path) - 1 - depth_before
        if toks[idx] != old_tok:
            raise AmendError(f'{law} {prov}: redesignate {fmt(path)} mismatch')
        toks[idx] = new_tok
        self.lines[i] = ''.join(f'({t})' for t in toks) + rest
        self._rec(law, prov, f'redesignated {fmt(path)} as ({new_tok})')

    def manual(self, law, prov, desc, fn, status='executed'):
        fn(self.lines)
        self._rec(law, prov, desc, status)


def fmt(path):
    return ''.join(f'({t})' for t in path) if path else 'section'
