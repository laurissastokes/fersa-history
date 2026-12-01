import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
R = Rebuild('8473', first_law='99-335', date='1986-06-06', effective='1987-01-01', cite='100 Stat. 579'); s = R.s
P = '103-89'
s.substitute(P, '§3(b)(1)(N)', ('b', '8'), 'individuals subject to the Performance Management and Recognition System under chapter 54 of this title;', 'supervisors and management officials (as defined by section 7103(a));')
R.snap(P, '1993-09-30', '107 Stat. 982', effective='as of Nov. 1, 1993')
P = '106-65'
s.substitute(P, '§661(a)(6)(A)', ('a',), '14 members', '15 members')
s.substitute(P, '§661(a)(6)(B)(i)', ('b',), '14 members', '15 members')
s.substitute(P, '§661(a)(6)(B)(ii)', ('b', '8'), '7103(a)); and', '7103(a));')
s.substitute(P, '§661(a)(6)(B)(iii)', ('b', '9'), 'Senior Executive Service.', 'Senior Executive Service; and')
s.add_after(P, '§661(a)(6)(B)(iv)', ('b', '9'), ["(10) 1 shall be appointed to represent participants (under section 8440e) who are members of the uniformed services."], desc='added (b)(10)')
R.snap(P, '1999-10-05', '113 Stat. 672', effective='180 days after Oct. 30, 2000 (as amended by Pub. L. 106-398), unless postponed')
P = '117-286'
s.substitute(P, '§4(a)(10)', ('f',), 'Section 14(a)(2) of the Federal Advisory Committee Act', 'Section 1013(a) of this title')
R.snap(P, '2022-12-27', '136 Stat. 4306')
R.write()
