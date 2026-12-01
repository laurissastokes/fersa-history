"""Shared helpers for per-section rebuild scripts."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from amend import Section, AmendError, leading, paths


class Rebuild:
    def __init__(self, sec, first_law='99-335', date='1986-06-06', effective='1987-01-01', cite=''):
        self.out = f'{SECTIONS}/{sec}'
        self.s = Section(open(f'{self.out}/text/v00_{first_law}.txt').read().rstrip('\n').split('\n'))
        self.versions = [{'law': first_law, 'date': date, 'effective': effective, 'cite': cite,
                          'lines': list(self.s.lines), 'log': []}]

    def snap(self, law, date, cite, effective=None, note=None):
        self.versions.append({'law': law, 'date': date, 'cite': cite, 'effective': effective or date, 'note': note,
                              'lines': list(self.s.lines), 'log': list(self.s.log)})
        self.s.log.clear()

    def redesig_sub(self, old, new, law, prov):
        s = self.s
        i = s.find((old,))
        assert s.lines[i].startswith(f'({old})')
        s.lines[i] = f'({new})' + s.lines[i][len(old) + 2:]
        s._rec(law, prov, f'redesignated subsec. ({old}) as ({new})')

    def redesig_par(self, path, new, law, prov):
        """Redesignate the last level of path, e.g. ('f','2') -> '1'."""
        s = self.s
        i = s.find(path)
        toks, rest = leading(s.lines[i])
        depth_before = len(path) - len(toks)
        idx = len(path) - 1 - depth_before
        assert toks[idx] == path[-1], (path, toks)
        toks[idx] = new
        s.lines[i] = ''.join(f'({t})' for t in toks) + rest
        s._rec(law, prov, f'redesignated ' + ''.join(f'({t})' for t in path) + f' as ({new})')

    def strike_first_child(self, path, law, prov):
        """Strike a provision that shares a line with its parent's designation; the parent
        designation moves to the next line."""
        s = self.s
        i, j = s.span(path)
        toks, _ = leading(s.lines[i])
        parent_toks = toks[:len(toks) - 1] if len(toks) > 1 else []
        del s.lines[i:j]
        if parent_toks:
            s.lines[i] = ''.join(f'({t})' for t in parent_toks) + s.lines[i]
        s._rec(law, prov, 'struck ' + ''.join(f'({t})' for t in path))

    def write(self):
        for n, v in enumerate(self.versions):
            open(f"{self.out}/text/v{n:02d}_{v['law']}.txt", 'w').write('\n'.join(v['lines']) + '\n')
        json.dump(self.versions, open(f'{self.out}/versions.json', 'w'), indent=1, ensure_ascii=False)
        for n, v in enumerate(self.versions):
            print(f"v{n:02d} {v['law']:8s} {v['date']}  {len(v['lines'])} lines  {len(v['log'])} ops")
