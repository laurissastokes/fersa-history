import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
R = Rebuild('8440f', first_law='106-554', date='2000-12-21', effective='pay periods beginning in fiscal year 2001 (table)',
            cite='114 Stat. 2763, 2763A-234'); s = R.s
P = '107-304'
s.lines[1] = '(a) ' + s.lines[1]
s._rec(P, '§1(b)(2)(A)', 'struck "The maximum" and inserted "(a) The maximum"')
s.lines.append("(b) Notwithstanding any limitation under this section, an eligible participant (as defined by section 414(v) of the Internal Revenue Code of 1986) may make such additional contributions to the Thrift Savings Fund as are permitted by such section 414(v) and regulations of the Executive Director consistent therewith.")
s._rec(P, '§1(b)(2)(B)', 'added subsec. (b)')
R.snap(P, '2002-11-27', '116 Stat. 2363', effective='earliest practicable date set by the Executive Director')
R.write()
