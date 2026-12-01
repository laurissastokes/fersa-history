import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
from gpo_block import gpo_block
G = CACHE + '/dl/gov/'
R = Rebuild('8440e', first_law='106-65', date='1999-10-05',
            effective='180 days after Oct. 30, 2000, as amended by Pub. L. 106-398 (subject to postponement by the Secretary of Defense)',
            cite='113 Stat. 670'); s = R.s

P = '106-398'
s.substitute(P, '§1 [[div. A], title VI, §661(c)]', ('b', '2', 'B', 'i'),
    'as of the effective date described in paragraph (1) of section 663(a) of the National Defense Authorization Act for Fiscal Year 2000 (or, if applicable, paragraph (2) thereof)',
    'as of the effective date that applies with respect to such individual under section 663 of the National Defense Authorization Act for Fiscal Year 2000')
R.snap(P, '2000-10-30', '114 Stat. 1654A-167')

P = '106-554'
s.substitute(P, '§1(a)(4) [div. B, title I, §138(a)(6)(A)]', ('d', '1', 'A'), "5 percent of such member's basic pay for such pay period.",
    "the maximum percentage of such member's basic pay for such pay period allowable under section 8440f.")
s.substitute(P, '§1(a)(4) [div. B, title I, §138(a)(6)(B)]', ('d', '1', 'B'), '5 percent of such compensation, payable to such member for such pay period.',
    "the maximum percentage of such member's compensation for such pay period (received under such section 206) allowable under section 8440f.")
R.snap(P, '2000-12-21', '114 Stat. 2763A-233, 2763A-234')

P = '108-469'
s.substitute(P, '§1(d)(8)(A)', ('b', '2', 'A'), 'only during a period', 'as')
s.substitute(P, '§1(d)(8)(B)', ('b', '2', 'A'), ', subject to the same conditions as prescribed under paragraph (2) (A)-(D) thereof.', '.',
    note='struck all after "8432(b)" and inserted a period')
R.snap(P, '2004-12-21', '118 Stat. 3892')

P = '114-92'
new_a = gpo_block(G + 'plaw_114publ92.htm', '(1) Definitions.--Section 8440e(a)', '(2) TSP contributions.--Subsection (e)')[1:]
s.strike_span(P, '§632(a)(1)', ('a', '2')); s.strike_span(P, '§632(a)(1)', ('a', '1'))
s.add_after(P, '§632(a)(1)', ('a',), new_a, desc='inserted new pars. (1)-(4) in subsec. (a)')
new_e = gpo_block(G + 'plaw_114publ92.htm', '(2) TSP contributions.--Subsection (e) of section 8440e', '(b) Automatic Enrollment in Thrift Savings Plan')[1:]
s.replace_span(P, '§632(a)(2)', ('e',), new_e)
R.snap(P, '2015-11-25', '129 Stat. 845, 846, 847', effective='Jan. 1, 2018')
R.write()
