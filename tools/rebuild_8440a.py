import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
R = Rebuild('8440a', first_law='100-654', date='1988-11-14', effective='1988-11-14', cite='102 Stat. 3846'); s = R.s

P = '101-335'
s.strike_span(P, '§3(b)(2)', ('b', '6'))
R.redesig_par(('b', '7'), '6', P, '§3(b)(2)')
s.add_after(P, '§6(b)(2)', ('b',), [
    "(7) Notwithstanding paragraph (5), if any justice or judge who elects to make contributions to the Thrift Savings Fund under subsection (a) resigns without having met the age and service requirements set forth in section 371(c) of title 28, and such justice's or judge's nonforfeitable account balance is $3,500 or less, the Executive Director shall pay the nonforfeitable account balance to the participant in a single payment unless the justice or judge elects, at such time and otherwise in such manner as the Executive Director prescribes, to have the nonforfeitable account balance transferred to an eligible retirement plan as provided in section 8433(e).",
    "(8) Notwithstanding paragraph (4), if any justice or judge retires under subsection (a) or (b) of section 371 or section 372(a) of title 28, and such justice's or judge's nonforfeitable account balance is $3,500 or less, the Executive Director shall pay the nonforfeitable account balance to the participant in a single payment unless the justice or judge elects, at such time and otherwise in such manner as the Executive Director prescribes, one of the options available under section 8433(b)."],
    desc='added pars. (7) and (8) to subsec. (b)')
R.snap(P, '1990-07-17', '104 Stat. 320, 323, 324',
       effective='second TSP election period after July 17, 1990, or earlier by regulation')

P = '102-378'
s.substitute(P, '§2(70)', ('b', '1'), 'subchapters III and VII of chapter 84 of this title', 'this subchapter and subchapter VII')
R.snap(P, '1992-10-02', '106 Stat. 1355')

P = '103-226'
s.substitute(P, '§9(e)(1)', ('b', '5'), 'Section 8433(d)', 'Section 8433(b)')
s.strike_span(P, '§9(e)(2)', ('b', '7')); s.strike_span(P, '§9(e)(2)', ('b', '8'))
s.add_after(P, '§9(e)(2)', ('b',), [
    "(7) Notwithstanding paragraphs (4) and (5), if any justice or judge retires under subsection (a) or (b) of section 371 or section 372(a) of title 28, or resigns without having met the age and service requirements set forth under section 371(c) of title 28, and such justice's or judge's nonforfeitable account balance is $3,500 or less, the Executive Director shall pay the nonforfeitable account balance to the participant in a single payment unless the justice or judge elects, at such time and otherwise in such manner as the Executive Director prescribes, one of the options available under section 8433(b)."],
    desc='struck pars. (7) and (8) and inserted new par. (7)')
s.substitute(P, '§9(i)(17)', ('b', '6'), 'section 8351(b)(7)', 'section 8351(b)(5)')
R.snap(P, '1994-03-30', '108 Stat. 120, 122', effective='Mar. 30, 1995, or earlier by regulation')

P = '104-208'
s.substitute(P, '§205(a)(1)', ('b', '7'), '$3,500 or less', 'less than an amount that the Executive Director prescribes by regulation')
s.strike(P, '§205(a)(2)', ('b', '7'), ' unless the justice or judge elects, at such time and otherwise in such manner as the Executive Director prescribes, one of the options available under section 8433(b)')
R.snap(P, '1996-09-30', '110 Stat. 3009-377')

P = '106-361'
i = s.find(('a', '2')); ln = s.lines[i]; k = ln.find('subject to') + len('subject to')
old = ln[k:]; s.lines[i] = ln[:k] + ' this chapter.'
s._rec(P, '§2(b)(6)', f'in (a)(2), struck all after "subject to" ("{old.strip()}") and inserted "this chapter."')
R.snap(P, '2000-10-27', '114 Stat. 1401', effective='earliest practicable date after Sept. 30, 2000, as set by the Executive Director')

P = '106-554'
s.replace_span(P, '§1(a)(4) [div. B, title I, §138(a)(2)]', ('b', '2'), [
    "(2) The amount contributed by a justice or judge for any pay period shall not exceed the maximum percentage of such justice's or judge's basic pay for such pay period allowable under section 8440f."])
R.snap(P, '2000-12-21', '114 Stat. 2763A-234')

P = '108-469'
s.substitute(P, '§1(d)(4)', ('a', '2'), 'only during a period', 'as')
R.snap(P, '2004-12-21', '118 Stat. 3892')
R.write()
