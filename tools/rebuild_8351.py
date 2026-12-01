import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
R = Rebuild('8351', first_law='99-335', date='1986-06-06', effective='1987-01-01', cite='100 Stat. 593'); s = R.s

def relabel(path, new, law, prov):
    """Redesignate a paragraph whose line may also carry its first subparagraph, e.g. '(7)(A) ...'."""
    i = s.find(path)
    old = f'({path[-1]})'
    assert s.lines[i].startswith(old), s.lines[i][:20]
    s.lines[i] = f'({new})' + s.lines[i][len(old):]
    s._rec(law, prov, f'redesignated ' + ''.join(f'({t})' for t in path) + f' as ({new})')

P = '100-238'
relabel(('c',), 'd', P, '§111(a)(1)')
s.add_after(P, '§111(a)(2)', ('b',), ["(c) A member of the Foreign Service described in section 103(6) of the Foreign Service Act of 1980 shall be ineligible to make any election under this section."], desc='added subsec. (c)')
R.snap(P, '1988-01-08', '101 Stat. 1750', effective='as of Mar. 31, 1987')

P = '101-335'
s.strike_span(P, '§3(b)(1)', ('b', '8'))
s.add_after(P, '§6(b)(1)(A)', ('b',), [
    "(8) Notwithstanding paragraph (6), if an employee or Member who elects to make contributions to the Thrift Savings Fund under subsection (a) separates from Government employment before becoming entitled to a deferred or immediate annuity under this subchapter, and such employee's or Member's nonforfeitable account balance is $3,500 or less, the Executive Director shall pay the nonforfeitable account balance to the participant in a single payment unless the employee or Member elects, at such time and otherwise in such manner as the Executive Director prescribes, to have the nonforfeitable account balance transferred to an eligible retirement plan as provided in section 8433(e).",
    "(9) Notwithstanding paragraphs (4) and (5), if an employee or Member separates from Government employment under circumstances making such employee or Member eligible to make an election under subsection (b) or (c) of section 8433, and such employee's or Member's nonforfeitable account balance is $3,500 or less, the Executive Director shall pay the nonforfeitable account balance to the participant in a single payment unless the employee or Member elects, at such time and otherwise in such manner as the Executive Director prescribes, one of the options available under such subsection (b) or (c), as applicable.",
    "(10) For the purpose of this section, the term \"nonforfeitable account balance\" has the same meaning as under section 8401(32)."],
    desc='added pars. (8)–(10)')
s.add_after(P, '§6(b)(1)(B)', ('b', '7'), [
    "(D) Except with respect to the making of loans under section 8433(i), none of the provisions of this paragraph requiring notification to a spouse or former spouse of an employee, Member, former employee, or former Member shall apply in any case in which the nonforfeitable account balance of the employee, Member, former employee, or former Member is $3,500 or less."],
    desc='added (b)(7)(D)')
R.snap(P, '1990-07-17', '104 Stat. 320, 323', effective='second TSP election period after July 17, 1990, or earlier by regulation')

P = '102-183'
relabel(('d',), 'e', P, '§308(a)(1)')
s.add_after(P, '§308(a)(2)', ('c',), ["(d) A foreign national employee of the Central Intelligence Agency whose services are performed outside the United States shall be ineligible to make an election under this section."], desc='added subsec. (d)')
R.snap(P, '1991-12-04', '105 Stat. 1265', effective='as of Jan. 1, 1987')

P = '102-484'
s.substitute(P, '§4437(c)', ('b', '4'), 'section 8337 of this title)',
    'section 8337 of this title), separates from Government employment pursuant to regulations under section 3502(a) of this title or procedures under section 3595(a) of this title in a reduction in force,')
R.snap(P, '1992-10-23', '106 Stat. 2724', effective='separations after Dec. 31, 1993, or earlier by regulation')

P = '103-353'
s.add_after(P, '§4(d)', ('b',), [
    "(11) In applying section 8432b to an employee contributing to the Thrift Savings Fund after being restored to or reemployed in a position subject to this subchapter, pursuant to chapter 43 of title 38—",
    "(A) any reference in such section to contributions under section 8432(a) shall be considered a reference to employee contributions under this section;",
    "(B) the contribution rate under section 8432b(b)(2)(A) shall be the maximum percentage allowable under subsection (b)(2) of this section; and",
    "(C) subsections (c) and (d) of section 8432b shall be disregarded."], desc='added par. (11)')
R.snap(P, '1994-10-13', '108 Stat. 3172', effective='Oct. 13, 1994 (for reemployment after Aug. 2, 1990)')

P = '103-226'
s.replace_span(P, '§9(a)(1)', ('b', '4'), ["(4) Section 8433(b) of this title applies to any employee or Member who elects to make contributions to the Thrift Savings Fund under subsection (a) of this section and separates from Government employment."])
for p in ('5', '6', '8'):
    s.strike_span(P, '§9(a)(2)', ('b', p))
relabel(('b', '7'), '5', P, '§9(a)(3)'); relabel(('b', '9'), '6', P, '§9(a)(3)'); relabel(('b', '10'), '7', P, '§9(a)(3)')
s.substitute(P, '§9(a)(4)', ('b', '5', 'C'), ' or former spouse', '', count=2)
s.replace_span(P, '§9(a)(5)', ('b', '6'), ["(6) Notwithstanding paragraph (4), if an employee or Member separates from Government employment and such employee's or Member's nonforfeitable account balance is $3,500 or less, the Executive Director shall pay the nonforfeitable account balance to the participant in a single payment unless the employee or Member elects, at such time and otherwise in such manner as the Executive Director prescribes, one of the options available under subsection (b)."])
s._rec(P, '§9(a)(6)', 'NOT EXECUTED: directs striking "nonforfeiture" in par. (7) and inserting "nonforfeitable", but "nonforfeiture" does not appear there')
s.substitute(P, '§9(i)(1)', ('b', '5', 'B'), 'section 8433(i)', 'section 8433(g)')
s.substitute(P, '§9(i)(2)', ('b', '5', 'D'), 'section 8433(i)', 'section 8433(g)')
R.snap(P, '1994-03-30', '108 Stat. 118, 121', effective='Mar. 30, 1995, or earlier by regulation')

P = '104-208'
pv = '§101(f) [title VI, §659 [title II, §202'
s.substitute(P, pv + '(1)(A)(i)]]', ('b', '5', 'B'), 'An election, change of election, or modification (relating to the commencement date of a deferred annuity)', 'An election or change of election')
s.substitute(P, pv + '(1)(A)(ii)]]', ('b', '5', 'B'), 'and a loan', 'and a loan or withdrawal')
s.substitute(P, pv + '(1)(A)(iii)]]', ('b', '5', 'B'), '8433(g)', '8433(g) and (h)')
s.substitute(P, pv + '(1)(A)(iv)]]', ('b', '5', 'B'), 'the election, change of election, or modification', 'the election or change of election')
s.substitute(P, pv + '(1)(A)(v)]]', ('b', '5', 'B'), 'for such loan', 'for such loan or withdrawal')
s.substitute(P, pv + '(1)(B)(i)]]', ('b', '5', 'D'), 'of loans', 'of loans or withdrawals')
s.substitute(P, pv + '(1)(B)(ii)]]', ('b', '5', 'D'), '8433(g)', '8433(g) or (h)')
s.substitute(P, pv + '(2)(A)]]', ('b', '6'), '$3,500 or less', 'less than an amount that the Executive Director prescribes by regulation')
s.strike(P, pv + '(2)(B)]]', ('b', '6'), ' unless the employee or Member elects, at such time and otherwise in such manner as the Executive Director prescribes, one of the options available under subsection (b)')
R.snap(P, '1996-09-30', '110 Stat. 3009-374')

P = '106-168'
relabel(('b', '11'), '8', P, '§203(b)')
s.add_after(P, '§203(b)', ('b',), ["(9) For the purpose of this section, separation from Government employment includes a transfer described in section 8431."], desc='added par. (9)')
R.snap(P, '1999-12-12', '113 Stat. 1820', effective='transfers before, on, or after Dec. 12, 1999')

P = '106-554'
pv = '§1(a)(4) [div. B, title I, §138(b)'
i = s.find(('b', '2')); s.lines[i] = '(2)(A)' + s.lines[i][3:]; s._rec(P, pv + '(1)]', 'struck "(2)" and inserted "(2)(A)"')
s.substitute(P, pv + '(2)]', ('b', '2', 'A'), "5 percent of the amount of the employee's or Member's basic pay for such period.",
    "the maximum percentage of such employee's or Member's basic pay for such pay period allowable under subparagraph (B).")
s.add_after(P, pv + '(3)]', ('b', '2'), [
    "(B) The maximum percentage allowable under this subparagraph shall be determined in accordance with the following table:",
    "[table] In the case of a pay period beginning in fiscal year: | The maximum percentage allowable is:",
    "[table] 2001 | 6", "[table] 2002 | 7", "[table] 2003 | 8", "[table] 2004 | 9", "[table] 2005 | 10",
    "[table] 2006 or thereafter | 100."], desc='added (b)(2)(B)')
R.snap(P, '2000-12-21', '114 Stat. 2763A-234')

P = '106-65'
s._rec(P, '§661(a)(3)(B)(i)', 'redesignation of par. (11) as (8): already made by Pub. L. 106-168 (identical amendment)')
s.substitute(P, '§661(a)(3)(B)(ii)', ('b', '8', 'A'), 'this section;',
    'this section, except that the reference in section 8432b(b)(2)(B) to employee contributions under section 8432(a) shall be considered a reference to employee contributions under this subchapter and section 8440e;')
R.snap(P, '1999-10-05', '113 Stat. 671', effective='180 days after Oct. 30, 2000 (as amended by Pub. L. 106-398), unless postponed')

P = '107-304'
s.add_after(P, '§1(a)', ('b', '2'), ["(C) Notwithstanding any limitation under this paragraph, an eligible participant (as defined by section 414(v) of the Internal Revenue Code of 1986) may make such additional contributions to the Thrift Savings Fund as are permitted by such section 414(v) and regulations of the Executive Director consistent therewith."], desc='added (b)(2)(C)')
R.snap(P, '2002-11-27', '116 Stat. 2363', effective='earliest practicable date set by the Executive Director')

P = '108-177'
i = s.find(('d',)); s.lines[i] = '(d)(1)' + s.lines[i][3:]; s._rec(P, '§405(b)(1)(A)', 'inserted "(1)" after "(d)"')
s.add_after(P, '§405(b)(1)(B)', ('d',), [
    "(2)(A) Only those employees of the Central Intelligence Agency participating in the pilot project required by section 402(b) of the Intelligence Authorization Act for Fiscal Year 2003 (Public Law 107-306; 50 U.S.C. 403-4 note) and making contributions to the Thrift Savings Fund out of basic pay may also contribute (by direct transfer to the Fund) any part of bonus pay received by the employee as part of the pilot project.",
    "(B) Contributions under this paragraph are subject to section 8432(d) of this title."], desc='added par. (2) to subsec. (d)')
R.snap(P, '2003-12-13', '117 Stat. 2632')

P = '108-469'
s.substitute(P, '§1(d)(1)', ('a', '2'), 'only during a period', 'as')
R.snap(P, '2004-12-21', '118 Stat. 3891')
R.write()
