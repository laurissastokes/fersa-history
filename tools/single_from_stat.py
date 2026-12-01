"""usage: single_from_stat.py SEC LAW DATE CITE EFFECTIVE STATTXT START END [fix=old=>new ...]
Builds v00 from statute text lines START..END (1-based, inclusive), writes versions.json, diffs with current Code."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys, re, subprocess, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stat_clean import stat_clean
sec, law, date, cite, eff, src, a, b = sys.argv[1:9]
fixes = [f.split('=>', 1) for f in sys.argv[9:]]
L = open(src).read().split('\n')[int(a) - 1:int(b)]
out = stat_clean(L)
out[0] = re.sub(r'^.*?§', '§', out[0])
txt = '\n'.join(out)
txt = txt.replace('(bXD', '(b)(1)').replace('(aXD', '(a)(1)').replace('(cXD', '(c)(1)').replace('(dXD', '(d)(1)').replace('fi-om', 'from')
for o, n in fixes:
    txt = txt.replace(o, n)
txt = re.sub(r'\.["”]\.?$', '.', txt.rstrip())
import os
d = f'{SECTIONS}/{sec}'; os.makedirs(d + '/text', exist_ok=True)
open(f'{d}/text/v00_{law}.txt', 'w').write(txt + '\n')
from rebuild_common import Rebuild
R = Rebuild(sec, first_law=law, date=date, effective=eff, cite=cite); R.write()
cur = subprocess.run(['python3', '-I', TOOLS + '/uslm_lines.py', CACHE + '/dl/uscode/usc05.xml', sec], capture_output=True, text=True).stdout
open(f'{d}/current_code.txt', 'w').write(cur)
norm = lambda s: [re.sub(r'\s+', ' ', re.sub(r'^§ ?', '§', l)).replace('–', '-').replace('’', "'").replace('“', '"').replace('”', '"').strip() for l in s.strip().split('\n')]
import difflib
dd = list(difflib.unified_diff(norm(txt), norm(cur), lineterm='', n=0))
print('CURRENT MATCH' if not dd else '\n'.join(x[:300] for x in dd))
