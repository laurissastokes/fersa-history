import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild

R = Rebuild('8434', cite='100 Stat. 546'); s = R.s

P = '100-238'
s.replace_span(P, '§129', ('a', '2', 'C'), [
    "(C) a method described in subparagraph (A) which provides for automatic adjustments in the amount of the annuity payable so long as the amount of the annuity payable in any one year shall not be less than the amount payable in the previous year;"])
s.replace_span(P, '§129', ('a', '2', 'D'), [
    "(D) a method described in subparagraph (B) which provides for automatic adjustments in the amount of the annuity payable so long as the amount of the annuity payable in any one year shall not be less than the amount payable in the previous year; and"])
R.snap(P, '1988-01-08', '101 Stat. 1759')

P = '101-335'
s.add_end(P, '§4(a)', [
    "(e)(1) No tax, fee, or other monetary payment may be imposed or collected by any State, the District of Columbia, or the Commonwealth of Puerto Rico, or by any political subdivision or other governmental authority thereof, on, or with respect to, any amount paid to purchase an annuity contract under this section.",
    "(2) Paragraph (1) shall not be construed to exempt any company or other entity issuing an annuity contract under this section from the imposition, payment, or collection of a tax, fee, or other monetary payment on the net income or profit accruing to or realized by that entity from the sale of an annuity contract under this section if that tax, fee, or payment is applicable to a broad range of business activity."],
    desc='added subsec. (e)')
s.substitute(P, '§5(b)(1)', ('b',), 'the annuity commences,', 'an annuity contract is purchased to provide for that annuity,')
s.substitute(P, '§5(b)(2)', ('d', '1'), 'At the time an annuity is to commence under this subchapter,',
             'Not earlier than 90 days (or such shorter period as the Executive Director may by regulation prescribe) before an annuity is to commence under this subchapter,')
R.snap(P, '1990-07-17', '104 Stat. 320, 321',
       effective='§ 4: Aug. 16, 1990 (30 days after enactment); § 5: as of Apr. 1, 1987',
       note='§4(b) and §5(d) (5 U.S.C. 8433, 8434 notes).')

P = '103-226'
s.replace_span(P, '§9(c)', ('c',), [
    "(c) Notwithstanding the elimination of a method of payment by the Board, an employee, Member, former employee, or former Member may elect the eliminated method if the elimination of such method becomes effective less than 5 years before the date on which that individual's annuity commences."])
s.substitute(P, '§9(i)(8)', ('b',), 'section 8435(c)', 'section 8435(b)')
R.snap(P, '1994-03-30', '108 Stat. 120, 122', effective='Mar. 30, 1995, or earlier by regulation')
R.write()
