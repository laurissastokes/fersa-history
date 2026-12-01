import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
R = Rebuild('8477', first_law='99-335', date='1986-06-06', effective='1987-01-01', cite='100 Stat. 582'); s = R.s

P = '99-514'
s.substitute(P, '§2 (Code editorial)', ('e', '1', 'B'), 'Internal Revenue Code of 1954', 'Internal Revenue Code of 1986')
R.snap(P, '1986-10-22', '100 Stat. 2095',
       note='Section 2 renamed the Internal Revenue Code of 1954 as the Internal Revenue Code of 1986 and said references to the old name include the new one. The Code shows the new name here on that basis. Pub. L. 100-238 § 133(a)(2) later made the same change by express amendment.')

P = '99-556'
s.add_after(P, '§112', ('c', '3'), ["(E) Notwithstanding subparagraph (D), the Secretary of Labor may determine that an exemption granted for any class of fiduciaries or transactions under section 408(a) of the Employee Retirement Income Security Act of 1974 shall, upon publication of notice in the Federal Register under this subparagraph, constitute an exemption for purposes of the provisions of paragraph (2)."], desc='added (c)(3)(E)')
s.substitute(P, '§114(b)', ('e', '1', 'E', 'i'), 'prescribed by the Board', "prescribed by the Secretary of Labor (or the Board under section 114 of the Federal Employees' Retirement System Technical Corrections Act of 1986)")
R.snap(P, '1986-10-27', '100 Stat. 3133', effective='Jan. 1, 1987')

P = '100-238'
i = s.find(('e', '1', 'A'))
assert 'considers appropriate. A fiduciary' in s.lines[i]
s.lines[i] = s.lines[i].replace('considers appropriate. A fiduciary', 'considers appropriate, except as provided in paragraphs (3) and (4) of this subsection. A fiduciary')
s._rec(P, '§133(a)(1)', 'in (e)(1)(A), inserted a comma and "except as provided in paragraphs (3) and (4) of this subsection" before the period at the end of the first sentence')
s._rec(P, '§133(a)(2)', 'in (e)(1)(B), "Internal Revenue Code of 1954" → "Internal Revenue Code of 1986": already shown under Pub. L. 99-514')
s.substitute(P, '§133(a)(3)', ('e', '1', 'D'), 'by another fiduciary if—', 'by another fiduciary only if—')
from amend import paths
relabel = lambda path, new, prov: (s.lines.__setitem__(s.find(path), f'({new})' + s.lines[s.find(path)][len(path[-1]) + 2:]), s._rec(P, prov, f'redesignated ({path[0]})({path[1]}) as ({new})'))
relabel(('e', '5'), '8', '§133(a)(4)'); relabel(('e', '4'), '7', '§133(a)(4)')
s.strike_span(P, '§133(a)(5)', ('e', '3')); s.strike_span(P, '§133(a)(5)', ('e', '2'))
new = open(SECTIONS + '/8477/new_e_100-238.txt').read().rstrip('\n').split('\n')
i = s.find(('e', '7'))
s.lines[i:i] = new
s._rec(P, '§133(a)(5)', 'struck pars. (2) and (3) of subsec. (e) and inserted new pars. (2)–(6)')
R.snap(P, '1988-01-08', '101 Stat. 1760', effective='civil actions arising from acts or omissions on or after Oct. 1, 1986',
       note='Section 133(c) would have repealed these changes on Dec. 31, 1990. Pub. L. 101-335 § 8 (July 17, 1990) repealed § 133(c), so the changes stayed in effect.')

P = '100-366'
s.substitute(P, '§3(a)(1)(A)', ('e', '3', 'C', 'ii'), '28, if', '28, provided that')
s.substitute(P, '§3(a)(1)(B)', ('e', '3', 'C', 'ii'), 'is exclusive of', 'shall be exclusive of')
s.substitute(P, '§3(a)(2)', ('e', '5'), 'paragraphs (3) and (4)', 'paragraph (3)')
R.snap(P, '1988-07-13', '102 Stat. 826', effective='civil actions arising from acts or omissions on or after Oct. 1, 1986')

P = '111-31'
i = s.find(('e', '1', 'C'))
assert s.lines[i].startswith('(C) A fiduciary')
s.lines[i] = '(C)(i)' + s.lines[i][3:]
s._rec(P, '§106(b)(1)', 'redesignated (e)(1)(C) as (C)(i)')
s.add_after(P, '§106(b)(2)', ('e', '1', 'C'), [
    "(ii) A fiduciary shall not be liable under subparagraph (A), and no civil action may be brought against a fiduciary—",
    "(I) for providing for the automatic enrollment of a participant in accordance with section 8432(b)(2)(A);",
    "(II) for enrolling a participant in a default investment fund in accordance with section 8438(c)(2); or",
    "(III) for allowing a participant to invest through the mutual fund window or for establishing restrictions applicable to participants' ability to invest through the mutual fund window."], desc='added (e)(1)(C)(ii)')
R.snap(P, '2009-06-22', '123 Stat. 1855')

P = '113-255'
s.substitute(P, '§3(1)(A)', ('e', '1', 'C', 'ii', 'II'), 'enrolling a participant', 'enrolling a participant or beneficiary')
s.substitute(P, '§3(1)(B)', ('e', '1', 'C', 'ii', 'II'), 'investment fund', 'investment fund or option')
s.substitute(P, '§3(2)(A)', ('e', '1', 'C', 'ii', 'III'), 'allowing a participant', 'allowing a participant or beneficiary')
s.substitute(P, '§3(2)(B)', ('e', '1', 'C', 'ii', 'III'), "participants' ability", "participants' or beneficiaries' ability")
R.snap(P, '2014-12-18', '128 Stat. 2921')
R.write()
