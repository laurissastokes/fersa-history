import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
from gpo_block import gpo_block
G = CACHE + '/dl/gov/'
R = Rebuild('8401', first_law='99-335', date='1986-06-06', effective='1987-01-01', cite='100 Stat. 517'); s = R.s

def relabel(path, new, law, prov):
    i = s.find(path); old = f'({path[-1]})'
    assert s.lines[i].startswith(old), s.lines[i][:20]
    s.lines[i] = f'({new})' + s.lines[i][len(old):]
    s._rec(law, prov, 'redesignated ' + ''.join(f'({t})' for t in path) + f' as ({new})')

def end_and(law, prov, strike_and, add_and):
    """'striking "and" at the end of par. X' and 'striking the period at the end of par. Y and inserting "; and"'."""
    i, j = s.span((strike_and,)); k = j - 1
    assert s.lines[k].endswith('; and'), s.lines[k][-30:]
    s.lines[k] = s.lines[k][:-4]; s._rec(law, prov, f'struck "and" at end of par. ({strike_and})')
    i, j = s.span((add_and,)); k = j - 1
    assert s.lines[k].endswith('.'), s.lines[k][-30:]
    s.lines[k] = s.lines[k][:-1] + '; and'; s._rec(law, prov, f'struck period at end of par. ({add_and}) and inserted "; and"')

P = '99-556'
s.substitute(P, '§107(1)', ('19', 'B'), '; and', ';')
relabel(('19', 'C'), 'D', P, '§107(2)')
s.add_after(P, '§107(3)', ('19', 'B'), ["(C) amounts deposited by an employee, Member, or survivor under section 8411(f); and"], desc='added (19)(C)')
s.replace_span(P, '§109', ('18',), ["(18) the term \"loss\", as used with respect to the Thrift Savings Fund, includes the amount of any loss resulting from the investment of sums in such Fund, or from the breach of any responsibility, duty, or obligation under section 8477."])
s.substitute(P, '§119', ('11',), 'any of whose', 'whose', count=2, within_span=True)
R.snap(P, '1986-10-27', '100 Stat. 3132, 3134', effective='Jan. 1, 1987')

P = '100-238'
s.substitute(P, '§103(a)(2)', ('14', 'A', 'ii'), 'are required to be', 'should be')
s.substitute(P, '§103(a)(2)', ('17',), 'are required to be', 'should be', count=2, within_span=True)
relabel(('17', 'C'), 'D', P, '§103(c)(1)(A)'); relabel(('17', 'B'), 'C', P, '§103(c)(1)(A)')
s.add_after(P, '§103(c)(1)(B)', ('17', 'A'), ["(B) an employee of the Department of the Interior or the Department of the Treasury (excluding any employee under subparagraph (A)) who occupies a position that, but for the enactment of the Federal Employees' Retirement System Act of 1986, would be subject to the District of Columbia Police and Firefighters' Retirement System, as determined by the Secretary of the Interior or the Secretary of the Treasury, as appropriate;"], desc='added (17)(B)')
s.replace_span(P, '§103(c)(1)(C)', ('17', 'C'), ["(C) an employee who is transferred directly to a supervisory or administrative position after performing duties described in subparagraph (A) and (B) for at least 3 years; and"])
s.substitute(P, '§103(c)(2)', ('14', 'B'), 'for at least 10 years', 'for at least 3 years')
s.strike(P, '§103(d)(2)', ('11', 'i', 'II'), ' (other than an employee of the United States Park Police, or the United States Secret Service, whose civilian service after December 31, 1983, is such employment)')
s.substitute(P, '§113(b)(1)(A)', ('11', 'i', 'III'), 'such paragraph; or', 'such paragraph;')
s.substitute(P, '§113(b)(1)(B)', ('11', 'ii'), 'of this title;', 'of this title; or')
s.add_after(P, '§113(b)(1)(C)', ('11', 'ii'), ["(iii) a member of the Foreign Service described in section 103(6) of the Foreign Service Act of 1980;"], desc='added (11)(iii)')
R.snap(P, '1988-01-08', '101 Stat. 1744, 1745, 1750', effective='as of Jan. 1, 1987')

P = '100-679'
s.substitute(P, '§13(a)(2)', ('11', 'A'), 'or (J)', '(J), or (K)')
R.snap(P, '1988-11-17', '102 Stat. 4071')

P = '101-335'
s.substitute(P, '§6(a)(1)(A)', ('30', 'B'), 'military grade; and', 'military grade;')
s.substitute(P, '§6(a)(1)(B)', ('31',), 'States.', 'States; and', within_span=True)
s.add_end(P, '§6(a)(1)(C)', ["(32) the term \"nonforfeitable account balance\" means any amounts in an account, established and maintained under subchapter III, which are nonforfeitable (as determined under section 8432(g))."], desc='added par. (32)')
R.snap(P, '1990-07-17', '104 Stat. 322', effective='second TSP election period after July 17, 1990, or earlier by regulation')

P = '101-474'
s.substitute(P, '§5(o)', ('11', 'i', 'I'), '(v), ', '')
R.snap(P, '1990-10-30', '104 Stat. 1100')

P = '101-508'
pv = '§7202(k)(1)'
s.substitute(P, pv + '(A)(i)', ('11', 'A'), 'of this title; and', 'of this title;')
s.substitute(P, pv + '(A)(ii)', ('11', 'B'), 'Budget Office;', 'Budget Office; and')
i = s.find(('11', 'B'))   # insert before the flush text that follows (B)
s.lines.insert(i + 1, "(C) an employee described in section 2105(c) who has made an election under section 8461(n)(1) to remain covered under this chapter;")
s._rec(P, pv + '(A)(iii)', 'added (11)(C)')
s.substitute(P, pv + '(A)(iv)', ('11', 'ii'), 'of this title; or', 'of this title;')
s.substitute(P, pv + '(A)(v)', ('11', 'iii'), 'Act of 1980;', 'Act of 1980; or')
s.add_after(P, pv + '(A)(vi)', ('11', 'iii'), ["(iv) an employee who has made an election under section 8461(n)(2) to remain covered by a retirement system established for employees described in section 2105(c);"], desc='added (11)(iv)')
s.substitute(P, pv + '(B)', ('15',), 'and Gallaudet College;', ', Gallaudet College, and, in the case of an employee described in paragraph (11)(C), a nonappropriated fund instrumentality of the Department of Defense or the Coast Guard described in section 2105(c);',
             note='The new words begin with a comma, so the text reads "Federal Government, Gallaudet College"; the space before the comma is dropped, as the Code prints it.')
i = s.find(('15',)); s.lines[i] = s.lines[i].replace('Government , Gallaudet', 'Government, Gallaudet')
R.snap(P, '1990-11-05', '104 Stat. 1388-338', effective='moves on or after Jan. 1, 1987, between nonappropriated fund and other employment')

P = '103-337'
s.substitute(P, '§1677(a)(4)', ('30',), 'section 261(a) of title 10', 'section 10101 of title 10')
R.snap(P, '1994-10-05', '108 Stat. 3019', effective='Dec. 1, 1994')

P = '103-353'
s.substitute(P, '§5(c)', ('31',), 'in the service of the United States; and',
    'in the service of the United States or full-time National Guard duty (as such term is defined in section 101(d) of title 10) if such service interrupts creditable civilian service under this subchapter and is followed by reemployment in accordance with chapter 43 of title 38 that occurs on or after August 1, 1990; and', within_span=True)
s.substitute(P, '§5(e)(1)', ('11',), 'Internal Revenue Code of 1954', 'Internal Revenue Code of 1986', within_span=True)
R.snap(P, '1994-10-13', '108 Stat. 3174', effective='reemployments beginning 60 days after Oct. 13, 1994')

P = '104-208'
s.strike(P, '§101(f) [title VI, §659 [title II, §206(a)(1)]]', ('4',), 'except as provided in subchapter III of this chapter, ')
R.snap(P, '1996-09-30', '110 Stat. 3009-378')

P = '105-261'
end_and(P, '§3154(f)', '31', '32')
s.add_end(P, '§3154(f)(3)', ["(33) \"Nuclear materials courier\" has the meaning given that term in section 8331(27)."], desc='added par. (33)')
R.snap(P, '1998-10-17', '112 Stat. 2255', effective='first pay period beginning after Oct. 17, 1998')

P = '106-65'
s.replace_span(P, '§522(c)(2)', ('30',), ["(30) the term \"military technician (dual status)\" means an employee described in section 10216 of title 10;"])
R.snap(P, '1999-10-05', '113 Stat. 597')

P = '106-571'
end_and(P, '§3(c)(2)', '32', '33')
s.add_end(P, '§3(c)(2)', ["(34) the term \"Government physician\" has the meaning given such term under section 5948."], desc='added par. (34)')
R.snap(P, '2000-12-28', '114 Stat. 3056')

P = '108-83'
s.substitute(P, '§104(a)', ('20',), 'Retirement System;', "Retirement System, and who (in the case of an individual who is a Member of the House of Representatives, including a Delegate or Resident Commissioner to the Congress) serves as a Member prior to the date of the enactment of the Legislative Branch Appropriations Act, 2004;")
R.snap(P, '2003-09-30', '117 Stat. 1017')

P = '108-176'
end_and(P, '§226(a)(2)(A), (B)', '33', '34')
s.add_end(P, '§226(a)(2)(C)', ["(35) the term \"air traffic controller\" or \"controller\" means—",
    "(A) a controller within the meaning of section 2109(1); and",
    "(B) a civilian employee of the Department of Transportation or the Department of Defense who is the immediate supervisor of a person described in section 2109(1)(B)."], desc='added par. (35)')
R.snap(P, '2003-12-12', '117 Stat. 2529')

P = '110-181'
s.substitute(P, '§1115(b)', ('31',), 'but does not include', 'and includes service as a cadet at the United States Military Academy, the United States Air Force Academy, or the United States Coast Guard Academy, or as a midshipman at the United States Naval Academy, but does not include', within_span=True)
R.snap(P, '2008-01-28', '122 Stat. 361', effective='separations and academy service before, on, or after Jan. 28, 2008')

P = '110-161'
end_and(P, '§535(b)(1)(A), (B)', '34', '35')
s.add_end(P, '§535(b)(1)(C)', gpo_block(G + 'plaw_110publ161.htm', "(36) the term `customs and border protection officer'", '(2) Immediate retirement.--Paragraphs (1) and (2) of section'), desc='added par. (36)')
R.snap(P, '2007-12-26', '121 Stat. 2076', effective='later of June 30, 2008, or the first pay period beginning at least 6 months after Dec. 26, 2007')

P = '111-84'
s.substitute(P, '§1904(b)(1)', ('19', 'C'), '8411(f);', '8411(f) or 8422(i);')
R.snap(P, '2009-10-28', '123 Stat. 2616')

P = '112-96'
end_and(P, '§5001(a)(1), (2)', '35', '36')
s.add_end(P, '§5001(a)(3)', gpo_block(G + 'plaw_112publ96.htm', "(37) the term `revised annuity employee'", '(b) Increase in Contributions.--Section 8422(a)(3)'), desc='added par. (37)')
R.snap(P, '2012-02-22', '126 Stat. 199')

P = '113-67'
end_and(P, '§401(a)(1)(A), (B)', '36', '37')
s.add_end(P, '§401(a)(1)(C)', gpo_block(G + 'plaw_113publ67.htm', "(38) the term `further revised annuity employee'", '(2) Technical amendment.--Section 8401(37)(B)'), desc='added par. (38)')
s.substitute(P, '§401(a)(2)', ('37', 'B'), 'after December 31, 2012,', 'after December 31, 2012, and before January 1, 2014,')
R.snap(P, '2013-12-26', '127 Stat. 1183')

P = '116-126'
end_and(P, '§2(a)(2)(A), (B)', '37', '38')
s.add_end(P, '§2(a)(2)(C)', ["(39) \"representative payee\" means a person (including an organization) designated under section 8466(c)(1) to receive payments on behalf of a minor or an individual mentally incompetent or under other legal disability."], desc='added par. (39)')
R.snap(P, '2020-03-18', '134 Stat. 174', effective='Mar. 18, 2020; applies from the effective date of OPM regulations')
R.write()
