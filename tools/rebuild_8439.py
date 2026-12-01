import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild

R = Rebuild('8439', cite='100 Stat. 555'); s = R.s

P = '104-208'
s.substitute(P, '§103', ('d',),
             'Each employee, Member, former employee, or former Member who elects to invest in the Common Stock Index Investment Fund or the Fixed Income Investment Fund described in paragraphs (1) and (3),',
             'Each employee, Member, former employee, or former Member who elects to invest in the Common Stock Index Investment Fund, the Fixed Income Investment Fund, the International Stock Index Investment Fund, or the Small Capitalization Stock Index Investment Fund, defined in paragraphs (1), (3), (5), and (10),')
R.snap(P, '1996-09-30', '110 Stat. 3009-373, 3009-374')

P = '104-316'
s.strike(P, '§103(j)', ('b', '3'), ' and the Comptroller General of the United States')
R.snap(P, '1996-10-19', '110 Stat. 3829')

# Pub. L. 106-361 (Oct. 27, 2000) took effect before Pub. L. 106-65 (Oct. 5, 1999; effective 2001); the Code applies it first.
P = '106-361'
s.insert(P, '§2(b)(4)', ('a', '1'), ' who makes contributions or', after='for each individual')
s.substitute(P, '§2(b)(4)', ('a', '1'), 'section 8432(c)(1)', 'section 8432')
s.insert(P, '§2(b)(5)', ('c', '2'), ' Nothing in this paragraph shall be considered to limit the dissemination of information only to the times required under the preceding sentence.', after='sections 8432 and 8438 of this title.')
R.snap(P, '2000-10-27', '114 Stat. 1401', effective='earliest practicable date after Sept. 30, 2000, as set by the Executive Director')

P = '106-65'
s._rec(P, '§661(a)(5)(A)', 'directed striking "under section 8432(c)(1) of this title" in (a)(1); not executed, because those words no longer appeared after Pub. L. 106-361 § 2(b)(4) (the Code notes the same)', 'not-executed')
s.strike(P, '§661(a)(5)(A)', ('a', '1'), ' under section 8351 of this title')
s.strike(P, '§661(a)(5)(B)', ('a', '2', 'A', 'i'), ' under section 8432(a) or 8351 of this title')
s.log[-1]['desc'] = 'in (a)(2)(A)(i), struck all after "individual" and inserted a semicolon'
s.strike(P, '§661(a)(5)(C)', ('a', '2', 'A', 'ii'), ' under section 8432(c) of this title')
s.log[-1]['desc'] = 'in (a)(2)(A)(ii), struck all after "individual" and inserted "; and"'
R.snap(P, '1999-10-05', '113 Stat. 672', effective='180 days after Oct. 30, 2000, unless postponed')

P = '108-469'
s.substitute(P, '§1(d)(3)', ('c', '2'), 'at least 30 calendar days before the beginning of each election period under section 8432(b)(1)(A) of this title', 'on a regular basis')
R.snap(P, '2004-12-21', '118 Stat. 3892')

P = '111-31'
i = s.find(('d',)); ln = s.lines[i]
a = ln.find('who elects to invest in') + len('who elects to invest in'); b = ln.find('shall sign an acknowledgement')
old = ln[a:b]
s.lines[i] = ln[:a] + ' any investment fund or option under this chapter, other than the Government Securities Investment Fund, ' + ln[b:]
s._rec(P, '§106(a)(1)', f'in (d), struck the matter after "who elects to invest in" and before "shall sign an acknowledgement" ("{old.strip()}") and inserted "any investment fund or option under this chapter, other than the Government Securities Investment Fund,". The law names the end point as "shall sign an acknowledgment"; the section spells it "acknowledgement". Executed, as the Code does, to reflect the probable intent of Congress', 'executed-probable-intent')
s.substitute(P, '§106(a)(2)', ('d',), 'either such Fund', 'any such fund or option')
R.snap(P, '2009-06-22', '123 Stat. 1855')

P = '113-255'
s.insert(P, '§2(b)(1)', ('d',), '(1)', after='(d)')
s.add_after(P, '§2(b)(2)', ('d',), ["(2) Prior to enrollment in the Thrift Savings Fund, or as soon as practicable thereafter, an individual who is automatically enrolled pursuant to section 8432(b)(2) shall receive the risk acknowledgment information described under paragraph (1)."], desc='added par. (2) to subsec. (d)')
R.snap(P, '2014-12-18', '128 Stat. 2920', effective='Sept. 5, 2015 (effective date of the implementing guidance)')
R.write()
