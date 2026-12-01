import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
R = Rebuild('8474', first_law='99-335', date='1986-06-06', effective='1987-01-01', cite='100 Stat. 580'); s = R.s
P = '109-435'
s.substitute(P, '§604(b)', ('c', '4'), 'Postal Rate Commission', 'Postal Regulatory Commission')
R.snap(P, '2006-12-20', '120 Stat. 3241')
R.write()
