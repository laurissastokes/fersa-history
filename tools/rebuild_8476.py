import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
R = Rebuild('8476', first_law='99-335', date='1986-06-06', effective='1987-01-01', cite='100 Stat. 581'); s = R.s
P = '101-509'
s.substitute(P, '§529 [title I, §101(b)(9)(K)]', ('d', '1'), 'grade GS-18 of the General Schedule', 'level IV of the Executive Schedule')
R.snap(P, '1990-11-05', '104 Stat. 1427, 1442', effective='a date set by the President, 90 to 180 days after Nov. 5, 1990')
R.write()
