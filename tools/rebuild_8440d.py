import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
R = Rebuild('8440d', first_law='102-82', date='1991-08-06', effective='1991-08-06', cite='105 Stat. 376'); s = R.s

P = '102-198'
s.lines[0] = s.lines[0].replace('§ 8440c.', '§ 8440d.')
s._rec(P, '§7(c)(4)(A), as amended by Pub. L. 102-378 §5(d)(1)', 'redesignated the section 8440c on Court of Veterans Appeals judges as section 8440d')
R.snap(P, '1991-12-09', '105 Stat. 1625',
       note='As enacted, § 7(c)(4)(A) said to redesignate the section "as section 2440d". Pub. L. 102-378 § 5(d)(1) (Oct. 2, 1992, 106 Stat. 1358) changed "2440d" to "8440d", effective as of Dec. 9, 1991. Shown with that correction.')

P = '103-226'
s.substitute(P, '§9(h)', ('b', '5'), 'A transfer shall be made as provided in section 8433(d) of this title', 'Section 8433(b) of this title applies')
R.snap(P, '1994-03-30', '108 Stat. 121', effective='Mar. 30, 1995, or earlier by regulation')

P = '105-368'
s.lines[0] = '§ 8440d. Judges of the United States Court of Appeals for Veterans Claims'
s._rec(P, '§512(b)(2)(A)', 'section heading amended to read "Judges of the United States Court of Appeals for Veterans Claims"')
s.substitute(P, '§512(b)(1)(A)', ('a', '1'), 'Court of Veterans Appeals', 'Court of Appeals for Veterans Claims')
s.substitute(P, '§512(b)(1)(A)', ('b', '5'), 'Court of Veterans Appeals', 'Court of Appeals for Veterans Claims')
R.snap(P, '1998-11-11', '112 Stat. 3342', effective='Mar. 1, 1999 (first day of the first month beginning more than 90 days after enactment)')

P = '106-361'
i = s.find(('a', '2')); ln = s.lines[i]; k = ln.find('subject to') + len('subject to')
old = ln[k:]; s.lines[i] = ln[:k] + ' this chapter.'
s._rec(P, '§2(b)(6)', f'in (a)(2), struck all after "subject to" ("{old.strip()}") and inserted "this chapter."')
R.snap(P, '2000-10-27', '114 Stat. 1401', effective='earliest practicable date after Sept. 30, 2000, as set by the Executive Director')

P = '106-554'
s.substitute(P, '§1(a)(4) [div. B, title I, §138(a)(5)]', ('b', '2'),
    "The amount contributed by a judge may not exceed 5 percent of the amount of the judge's basic pay.",
    "The amount contributed by a judge of the United States Court of Appeals for Veterans Claims for any pay period may not exceed the maximum percentage of such judge's basic pay for such pay period allowable under section 8440f.",
    note='first sentence amended to read as follows')
R.snap(P, '2000-12-21', '114 Stat. 2763A-234')

P = '108-469'
s.substitute(P, '§1(d)(7)', ('a', '2'), 'only during a period', 'as')
R.snap(P, '2004-12-21', '118 Stat. 3892')
R.write()
