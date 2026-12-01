import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
R = Rebuild('8440c', first_law='101-650', date='1990-12-01', effective='1990-12-01', cite='104 Stat. 5110, 5111'); s = R.s

P = '102-198'
s.lines[0] = s.lines[0].replace('§ 8440b.', '§ 8440c.')
s._rec(P, '§7(c)(1)(A)', 'redesignated section 8440b (Claims Court judges) as section 8440c')
s.substitute(P, '§7(c)(1)(B)(i)', ('b', '4', 'A'), 'subsection (d)', 'subsection (c)')
s.strike_span(P, '§7(c)(1)(B)(ii)', ('b', '7'))
R.redesig_par(('b', '8'), '7', P, '§7(c)(1)(B)(ii)')
s.add_after(P, '§7(c)(1)(B)(iii)', ('b',), [
    "(8) Notwithstanding paragraph (4)(B), if any Claims Court judge who elects to make contributions to the Thrift Savings Fund under subsection (a) retires before becoming entitled to an annuity under section 178 of title 28, and such judge's nonforfeitable account balance is $3,500 or less, the Executive Director shall pay the nonforfeitable account balance to the participant in a single payment unless the judge elects, at such time and otherwise in such manner as the Executive Director prescribes, to have the nonforfeitable account balance transferred to an eligible retirement plan as provided in section 8433(e).",
    "(9) Notwithstanding paragraph (4)(A), if any Claims Court judge retires under circumstances making such judge eligible to make an election under section 8433(b), and such judge's nonforfeitable account balance is $3,500 or less, the Executive Director shall pay the nonforfeitable account balance to the participant in a single payment unless the judge elects, at such time and otherwise in such manner as the Executive Director prescribes, one of the options available under section 8433(b)."],
    desc='added pars. (8) and (9) to subsec. (b)')
R.snap(P, '1991-12-09', '105 Stat. 1624, 1625',
       effective='Dec. 9, 1991; new pars. (8) and (9) effective as of Jan. 1, 1991, for judges retiring on or after that date')

P = '102-572'
s.lines[0] = s.lines[0].replace('Claims Court judges', 'Court of Federal Claims judges')
s._rec(P, '§902(b)', 'section heading: "Claims Court" → "Court of Federal Claims" (Code editorial change)')
s.substitute(P, '§902(b)(1)', ('a', '1'), 'United States Claims Court', 'United States Court of Federal Claims')
for path, n in [(('b', '1'), 1), (('b', '2'), 1), (('b', '3'), 1), (('b', '4', 'A'), 1), (('b', '4', 'B'), 1),
                (('b', '5'), 1), (('b', '7'), 1), (('b', '8'), 1), (('b', '9'), 1)]:
    s.substitute(P, '§902(b)(2)', path, 'Claims Court', 'Court of Federal Claims', count=n)
R.snap(P, '1992-10-29', '106 Stat. 4516',
       note='Section 902(b) made every legal reference to the "Claims Court" a reference to the "Court of Federal Claims", without amending this section\'s words. The Code\'s editors substituted the new name throughout.')

P = '103-226'
s.substitute(P, '§9(g)(1)', ('b', '4', 'B'), 'Section 8433(d)', 'Section 8433(b)')
s.substitute(P, '§9(g)(2)', ('b', '5'), 'retirement under section 178 of title 28 is', 'any of the actions described in paragraph (4)(A) or (B) shall be considered')
s.strike_span(P, '§9(g)(3)', ('b', '8'))
R.redesig_par(('b', '9'), '8', P, '§9(g)(3)')
s.substitute(P, '§9(g)(4)', ('b', '8'), 'Notwithstanding paragraph (4)(A)', 'Notwithstanding paragraph (4)')
R.snap(P, '1994-03-30', '108 Stat. 121', effective='Mar. 30, 1995, or earlier by regulation')

P = '104-208'
s.substitute(P, '§101(f) [title VI, §659 [title II, §205(c)(1)]]', ('b', '7'), 'equal to the amount', 'equal to the amount of the distribution')
s.substitute(P, '§205(c)(2)(A)', ('b', '8'), '$3,500 or less', 'less than an amount that the Executive Director prescribes by regulation')
s.strike(P, '§205(c)(2)(B)', ('b', '8'), ' unless the judge elects, at such time and otherwise in such manner as the Executive Director prescribes, one of the options available under section 8433(b)')
R.snap(P, '1996-09-30', '110 Stat. 3009-378')

P = '106-554'
s.substitute(P, '§1(a)(4) [div. B, title I, §138(a)(4)]', ('b', '2'), '5 percent of basic pay for such pay period.',
    "the maximum percentage of such judge's basic pay for such pay period allowable under section 8440f.")
R.snap(P, '2000-12-21', '114 Stat. 2763A-233')

P = '108-469'
s.substitute(P, '§1(d)(6)', ('a', '2'), 'only during a period', 'as')
R.snap(P, '2004-12-21', '118 Stat. 3892')
R.write()
