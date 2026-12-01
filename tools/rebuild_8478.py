import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
R = Rebuild('8478', first_law='99-335', date='1986-06-06', effective='1987-01-01', cite='100 Stat. 586'); s = R.s
P = '99-556'
s.strike(P, '§108', ('a', '1'), ' (other than a member of the Employee Thrift Advisory Council with respect to his duties as a member)')
s.substitute(P, '§115', ('c', '2'), 'sections 6 through 13 of title 6', 'sections 9304 through 9308 of title 31')
R.snap(P, '1986-10-27', '100 Stat. 3132, 3134', effective='Jan. 1, 1987')
P = '102-378'
s.strike(P, '§2(72)', ('a', '2', 'B', 'iii'), ' or the Federal Savings and Loan Insurance Corporation',
    note='The law strikes "Corporation or the Federal Savings and Loan Insurance", which leaves "...Deposit Insurance Corporation,"; the effect is the same.')
R.snap(P, '1992-10-02', '106 Stat. 1355')
R.write()
