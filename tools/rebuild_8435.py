import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild

R = Rebuild('8435', cite='100 Stat. 547'); s = R.s

# ---------- Pub. L. 101-335, §§ 5(c), 6(a)(3) — July 17, 1990 ----------
P = '101-335'
s.insert(P, '§5(c)(1)(A)', ('c', '1'), ' an annuity contract is purchased to provide for', after='the date on which')
s.substitute(P, '§5(c)(1)(B)', ('c', '1'), ' commences under this subchapter', ' under this subchapter')
s.log[-1]['desc'] = 'in (c)(1), struck "commences"'
s.substitute(P, '§5(c)(2)', ('d', '2', 'B', 'ii'), 'the annuity commences,', 'an annuity contract is purchased to provide for the annuity,')
R.redesig_sub('h', 'i', P, '§6(a)(3)')
s.add_after(P, '§6(a)(3)', ('g',), [
    "(h) Except with respect to the making of loans under section 8433(i), none of the provisions of this section requiring notification to, or the consent or waiver of, a spouse or former spouse of an employee, Member, former employee, or former Member shall apply in any case in which the nonforfeitable account balance of the employee, Member, former employee, or former Member is $3,500 or less."],
    desc='inserted new subsec. (h)')
R.snap(P, '1990-07-17', '104 Stat. 322, 323',
       effective='§ 5: as of Apr. 1, 1987; § 6: second TSP election period after July 17, 1990, or earlier by regulation')

# ---------- Pub. L. 102-484, § 4437(b) — Oct. 23, 1992 ----------
P = '102-484'
s.insert(P, '§4437(b)', ('c', '2', 'A'), ', or who separates from Government employment pursuant to regulations under section 3502(a) of this title or procedures under section 3595(a) of this title in a reduction in force,', after='8451 of this title')
R.snap(P, '1992-10-23', '106 Stat. 2724', effective='separations after Dec. 31, 1993, or earlier by regulation')

# ---------- Pub. L. 103-226, § 9(d), (i)(9)–(15) — Mar. 30, 1994 ----------
P = '103-226'
s.substitute(P, '§9(d)(1)', ('a', '1', 'A'),
             'subsection (b)(3), (b)(4), (c)(3), or (c)(4) of section 8433 of this title or change an election previously made under subsection (b)(1), (b)(2), (c)(1), or (c)(2)',
             'subsection (b)(3) or (b)(4) of section 8433 of this title or change an election previously made under subsection (b)(1) or (b)(2)')
s.strike_span(P, '§9(d)(2)', ('b',))
for o, n in zip('cdefghi', 'bcdefgh'):
    R.redesig_sub(o, n, P, '§9(d)(3)')
s.replace_span(P, '§9(d)(4)', ('b', '2'), [
    "(2) Paragraph (1) shall not apply if—",
    "(A) a joint waiver of such method is made, in writing, by the employee or Member and the spouse; or",
    "(B) the employee or Member waives such method, in writing, after establishing to the satisfaction of the Executive Director that circumstances described under subsection (a)(2) (A) or (B) make the requirement of a joint waiver inappropriate."])
s.strike(P, '§9(d)(5)', ('c', '1'), ' and a transfer may not be made under section 8433(d) of this title')
s.substitute(P, '§9(i)(9)', ('a', '1', 'B'), 'subsection (c)', 'subsection (b)')
s.substitute(P, '§9(i)(10)', ('d', '1', 'B'), 'subsection (d)(2)', 'subsection (c)(2)')
s.substitute(P, '§9(i)(11)', ('d', '3', 'A'), 'subsection (c)(1)', 'subsection (b)(1)')
s.substitute(P, '§9(i)(12)', ('d', '6'), 'or (c)(2)', 'or (b)(2)')
s.substitute(P, '§9(i)(13)', ('e', '1', 'A'), 'section 8433(i)', 'section 8433(g)')
s.substitute(P, '§9(i)(14)', ('e', '2'),
             'section 8433(i) of this title shall not be approved if approval would have the result described in subsection (d)(1)',
             'section 8433(g) of this title shall not be approved if approval would have the result described under subsection (c)(1)')
s.substitute(P, '§9(i)(15)', ('g',), 'section 8433(i)', 'section 8433(g)')
R.snap(P, '1994-03-30', '108 Stat. 120, 122', effective='Mar. 30, 1995, or earlier by regulation')

# ---------- Pub. L. 104-208, § 101(f) [title VI, § 659 [title II, § 204]] — Sept. 30, 1996 ----------
P = '104-208'
s.substitute(P, '§204(1)(A)', ('a', '1', 'A'),
             'may make an election under subsection (b)(3) or (b)(4) of section 8433 of this title or change an election previously made under subsection (b)(1) or (b)(2) of such section',
             'may withdraw all or part of a Thrift Savings Fund account under subsection (b)(2), (3), or (4) of section 8433 of this title or change a withdrawal election')
s.insert(P, '§204(1)(B)', ('a', '1', 'A'), ' A married employee or Member (or former employee or Member) may make a withdrawal from a Thrift Savings Fund account under subsection (c)(1) of section 8433 of this title only if the employee or Member (or former employee or Member) satisfies the requirements of subparagraph (B).',
         after='satisfies the requirements of subparagraph (B).')
s.substitute(P, '§204(2)(A)(i)', ('c', '1'), 'An election, change of election, or modification of the commencement date of a deferred annuity', 'An election or change of election')
s.substitute(P, '§204(2)(A)(ii)', ('c', '1'), 'modification, or transfer', 'or transfer')
s.substitute(P, '§204(2)(B)', ('c', '2'), 'change, modification, or contribution', 'change, or contribution', within_span=True)
s.log[-1]['desc'] = 'in (c)(2), in the closing matter after (B)(ii), struck "modification,"'
s.insert(P, '§204(3)(A)(i)(I)', ('e', '1', 'A'), ' or withdrawal', after='A loan')
s.insert(P, '§204(3)(A)(i)(II)', ('e', '1', 'A'), ' and (h)', after='8433(g)')
s.insert(P, '§204(3)(A)(i)(III)', ('e', '1', 'A'), ' or withdrawal', after='such loan')
s.insert(P, '§204(3)(A)(ii)', ('e', '1', 'B'), ' or withdrawal', after='loan')
s.insert(P, '§204(3)(A)(iii)(I)', ('e', '1', 'C'), ' or withdrawal', after='to a loan')
s.insert(P, '§204(3)(A)(iii)(II)', ('e', '1', 'C'), ' or withdrawal', after='for such loan')
s.insert(P, '§204(3)(B)(i)', ('e', '2'), ' or withdrawal', after='loan')
s.insert(P, '§204(3)(B)(ii)', ('e', '2'), ' and (h)', after='8433(g)',
         note='The law says to insert "and (h)" after "8344(g)", which does not appear; executed after "8433(g)", as the Code does, to reflect the probable intent of Congress')
s.insert(P, '§204(4)(A)', ('g',), ' or withdrawals', after='loans')
s.insert(P, '§204(4)(B)', ('g',), ' and (h)', after='8433(g)',
         note='The law says to insert "and (h)" after "8344(g)", which does not appear; executed after "8433(g)", as the Code does, to reflect the probable intent of Congress')
R.snap(P, '1996-09-30', '110 Stat. 3009-376, 3009-377',
       effective='Sept. 30, 1996; withdrawals and elections from the date set by the Executive Director')
R.write()
