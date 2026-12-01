import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
R = Rebuild('8440b', first_law='100-659', date='1988-11-15', effective='1988-11-15', cite='102 Stat. 3919'); s = R.s

P = '101-335'
s.lines[0] = s.lines[0].replace('§ 8440a.', '§ 8440b.')
s._rec(P, '§9(a)', 'redesignated the second section 8440a as section 8440b')
s.strike_span(P, '§3(b)(3)', ('b', '7'))
R.redesig_par(('b', '8'), '7', P, '§3(b)(3)')
s.add_after(P, '§6(b)(3)', ('b',), [
    "(8) Notwithstanding paragraph (4)(C), if any bankruptcy judge or magistrate who elects to make contributions to the Thrift Savings Fund under subsection (a) retires before becoming entitled to an immediate annuity, or an annuity upon attaining age 65, under section 377 of title 28 or section 2(c) of the Retirement and Survivors' Annuities for Bankruptcy Judges and Magistrates Act of 1988, and such bankruptcy judge's or magistrate's nonforfeitable account balance is $3,500 or less, the Executive Director shall pay the nonforfeitable account balance to the participant in a single payment unless the bankruptcy judge or magistrate elects, at such time and otherwise in such manner as the Executive Director prescribes, to have the nonforfeitable account balance transferred to an eligible retirement plan as provided in section 8433(e).",
    "(9) Notwithstanding subparagraphs (A) and (B) of paragraph (4), if any bankruptcy judge or magistrate retires under circumstances making such bankruptcy judge or magistrate eligible to make an election under subsection (b) or (c) of section 8433, and such bankruptcy judge's or magistrate's nonforfeitable account balance is $3,500 or less, the Executive Director shall pay the nonforfeitable account balance to the participant in a single payment unless the bankruptcy judge or magistrate elects, at such time and otherwise in such manner as the Executive Director prescribes, one of the options available under such subsection (b) or (c), as applicable."],
    desc='added pars. (8) and (9) to subsec. (b)')
R.snap(P, '1990-07-17', '104 Stat. 320, 324, 326',
       effective='renumbering on enactment (July 17, 1990); other changes as of the second TSP election period after July 17, 1990, or earlier by regulation')

P = '103-226'
s.replace_span(P, '§9(f)(1)', ('b', '4', 'B'), [
    "(B) Section 8433(b) of this title applies to any bankruptcy judge or magistrate who elects to make contributions to the Thrift Savings Fund under subsection (a) of this section and who retires before attaining age 65 but is entitled, upon attaining age 65, to an annuity under section 377 of title 28 or section 2(c) of the Retirement and Survivors Annuities for Bankruptcy Judges and Magistrates Act of 1988."])
s.substitute(P, '§9(f)(2)', ('b', '4', 'C'), 'Section 8433(d)', 'Section 8433(b)')
s.substitute(P, '§9(f)(3)', ('b', '5'), 'retirement under section 377 of title 28 is', 'any of the actions described under paragraph (4)(A), (B), or (C) shall be considered')
s.strike_span(P, '§9(f)(4)', ('b', '8'))
R.redesig_par(('b', '9'), '8', P, '§9(f)(4)')
s.substitute(P, '§9(f)(5)(A)', ('b', '8'),
    'Notwithstanding subparagraphs (A) and (B) of paragraph (4), if any bankruptcy judge or magistrate retires under circumstances making such bankruptcy judge or magistrate eligible to make an election under subsection (b) or (c)',
    'Notwithstanding paragraph (4), if any bankruptcy judge or magistrate retires under circumstances making such bankruptcy judge or magistrate eligible to make an election under subsection (b)')
s.strike(P, '§9(f)(5)(B)', ('b', '8'), ' or (c), as applicable',
    note='Probable intent: the law says strike "and (c), as applicable", but the text reads "or (c), as applicable". Executed as "or (c), as applicable", as the Code does.')
R.snap(P, '1994-03-30', '108 Stat. 121', effective='Mar. 30, 1995, or earlier by regulation')

P = '104-208'
s.substitute(P, '§101(f) [title VI, §659 [title II, §205(b)(1)]]', ('b', '7'), 'equal to the amount', 'equal to the amount of the distribution')
s.substitute(P, '§205(b)(2)(A)', ('b', '8'), '$3,500 or less', 'less than an amount that the Executive Director prescribes by regulation')
s.strike(P, '§205(b)(2)(B)', ('b', '8'), ' unless the bankruptcy judge or magistrate elects, at such time and otherwise in such manner as the Executive Director prescribes, one of the options available under such subsection (b)',
    note='Probable intent: the law quotes "...one of the options available under subsection (b)", but the text reads "under such subsection (b)". Executed as the Code does.')
R.snap(P, '1996-09-30', '110 Stat. 3009-377, 3009-378')

# Pub. L. 101-650 § 321 (Dec. 1, 1990) renamed U.S. magistrates "magistrate judges" by a
# deeming rule, not by amending this text. The Code's editors applied it to this section
# first in the 2000 edition, at the places listed in the Code's Change of Name note.
P = '101-650'
s.lines[0] = s.lines[0].replace('Bankruptcy judges and magistrates', 'Bankruptcy judges and magistrate judges')
s._rec(P, '§321', 'section heading: "magistrates" → "magistrate judges" (Code editorial change)')
for path, old in [(('a', '1'), 'bankruptcy judge or magistrate who'), (('b', '1'), 'bankruptcy judges and magistrates who'),
                  (('b', '2'), 'bankruptcy judge or magistrate for'), (('b', '3'), 'bankruptcy judge or magistrate making'),
                  (('b', '4', 'A'), 'bankruptcy judge or magistrate who'), (('b', '4', 'C'), 'bankruptcy judge or magistrate who'),
                  (('b', '5'), 'bankruptcy judges and magistrates to'), (('b', '7'), 'bankruptcy judge or magistrate who'),
                  (('b', '8'), "bankruptcy judge's or magistrate's")]:
    new = old.replace("magistrate's", "magistrate judge's").replace('magistrates', 'magistrate judges') if ('magistrates' in old or "magistrate's" in old) else old.replace('magistrate', 'magistrate judge')
    s.substitute(P, '§321 (Code editorial)', path, old, new)
R.snap(P, '1990-12-01', '104 Stat. 5117',
       note='Shown out of date order. Pub. L. 101-650 § 321 (Dec. 1, 1990) made every legal reference to a U.S. magistrate a reference to a magistrate judge, without amending this section\'s text. The Code\'s editors first printed the new title here in the 2000 edition, after the 1994 and 1996 amendments, and only at some places (the Code\'s "Change of Name" note lists them). It is placed here so later amendments, which quote the Code\'s wording, line up.')

P = '106-554'
s.substitute(P, '§1(a)(4) [div. B, title I, §138(a)(3)]', ('b', '2'), '5 percent of basic pay for such pay period.',
    "the maximum percentage of such bankruptcy judge's or magistrate's basic pay for such pay period allowable under section 8440f.")
R.snap(P, '2000-12-21', '114 Stat. 2763A-234')

P = '108-469'
s.substitute(P, '§1(d)(5)', ('a', '2'), 'only during a period', 'as')
s.substitute(P, '§3(2)(A)', ('b', '2'), "bankruptcy judge's or magistrate's", "bankruptcy judge's or magistrate judge's")
s.substitute(P, '§3(2)(B)', ('b', '4', 'B'), 'bankruptcy judge or magistrate who', 'bankruptcy judge or magistrate judge who')
s.substitute(P, '§3(2)(B)', ('b', '8'), 'bankruptcy judge or magistrate', 'bankruptcy judge or magistrate judge', count=2)
R.snap(P, '2004-12-21', '118 Stat. 3892, 3893')
R.write()
