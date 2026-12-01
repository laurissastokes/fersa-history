import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild

R = Rebuild('8438', cite='100 Stat. 551'); s = R.s

# ---------- Pub. L. 100-43, § 2 — May 22, 1987 ----------
P = '100-43'
s.add_end(P, '§2(a)', [
    "(h)(1) Notwithstanding subsection (f) of this section, the Secretary of the Treasury may suspend the issuance of additional amounts of obligations of the United States, if such issuances could not be made without causing the public debt of the United States to exceed the public debt limit, as determined by the Secretary of the Treasury.",
    "(2) Any issuances of obligations to the Government Securities Investment Fund which, solely by reason of the public debt limit are not issued, shall be issued under subsection (f) by the Secretary of the Treasury as soon as such issuances can be issued without exceeding the public debt limit.",
    "(3) Upon expiration of the debt issuance suspension period, the Secretary of the Treasury shall immediately issue to the Government Securities Investment Fund obligations under chapter 31 of title 31 that (notwithstanding subsection (f)(2) of this section) bear such interest rates and maturity dates as are necessary to ensure that, after such obligations are issued, the holdings of obligations of the United States by the Government Securities Investment Fund will replicate the obligations that would then be held by the Government Securities Investment Fund under the procedure set forth in paragraph (5), if the suspension of issuances under paragraph (1) of this subsection had not occurred.",
    "(4) On the first business day after the expiration of any debt issuance suspension period, the Secretary of the Treasury shall pay to the Government Securities Investment Fund, from amounts in the general fund of the Treasury of the United States not otherwise appropriated, an amount equal to the excess of the net amount of interest that would have been earned by the Government Securities Investment Fund from obligations of the United States during such debt issuance suspension period if—",
    "(A) amounts in the Government Securities Investment Fund that were available for investment in obligations of the United States and were not invested during such debt issuance suspension period solely by reason of the public debt limit had been invested under the procedure set forth in paragraph (5), over",
    "(B) the net amount of interest actually earned by the Government Securities Investment Fund from obligations of the United States during such debt issuance suspension period.",
    "(5) On each business day during the debt limit suspension period, the Executive Director shall notify the Secretary of the Treasury of the amounts, by maturity, that would have been invested or redeemed each day had the debt issuance suspension period not occurred.",
    "(6) For purposes of this subsection and subsection (i) of this section—",
    "(A) the term \"public debt limit\" means the limitation imposed by section 3101(b) of title 31; and",
    "(B) the term \"debt issuance suspension period\" means any period for which the Secretary of the Treasury determines for purposes of this subsection that the issuance of obligations of the United States may not be made without exceeding the public debt limit."],
    desc='added subsec. (h)')
s.add_end(P, '§2(b)', [
    "(i)(1) The Secretary of the Treasury shall report to Congress on the operation and status of the Thrift Savings Fund during each debt issuance suspension period for which the Secretary is required to take action under paragraph (3) or (4) of subsection (h) of this section. The report shall be submitted as soon as possible after the expiration of such period, but not later than 30 days after the first business day after the expiration of such period. The Secretary shall concurrently transmit a copy of such report to the Executive Director and the Comptroller General of the United States.",
    "(2) Whenever the Secretary of the Treasury determines that, by reason of the public debt limit, the Secretary will be unable to fully comply with the requirements of subsection (f) of this section, the Secretary shall immediately notify Congress and the Executive Director of the determination. The notification shall be made in writing."],
    desc='added subsec. (i)')
R.snap(P, '1987-05-22', '101 Stat. 315, 316')

# ---------- Pub. L. 100-366, § 2(a) — July 13, 1988 ----------
P = '100-366'
s.strike(P, '§2(a)', ('e', '3', 'A'), ' and the earnings attributable to the investment of such sums')
R.snap(P, '1988-07-13', '102 Stat. 826',
       note='§2(b) (5 U.S.C. 8438 note): applies to earnings attributable to contributions made on or after Apr. 1, 1987.')

# ---------- Pub. L. 101-335, § 3(a) — July 17, 1990 ----------
P = '101-335'
s.strike_span(P, '§3(a)(1)', ('e',))
for o, n in zip('fghi', 'efgh'):
    R.redesig_sub(o, n, P, '§3(a)(1)')
s.substitute(P, '§3(a)(2)', ('b', '1', 'A'), 'subsection (f)', 'subsection (e)')
s.substitute(P, '§3(a)(3)', ('c', '1'), 'Subject to subsection (e), the', 'The')
s.strike(P, '§3(a)(4)', ('d', '1'), ' and not subject to subsection (e)')
s.substitute(P, '§3(a)(5)', ('g', '1'), 'subsection (f)', 'subsection (e)')
s.substitute(P, '§3(a)(5)', ('g', '2'), 'subsection (f)', 'subsection (e)')
s.substitute(P, '§3(a)(5)', ('g', '3'), 'subsection (f)(2)', 'subsection (e)(2)')
s.substitute(P, '§3(a)(6)', ('g', '6'), 'subsection (i)', 'subsection (h)')
s.substitute(P, '§3(a)(7)', ('h', '1'), 'subsection (h)', 'subsection (g)')
s.substitute(P, '§3(a)(7)', ('h', '2'), 'subsection (f)', 'subsection (e)')
R.snap(P, '1990-07-17', '104 Stat. 320',
       effective='second TSP election period after July 17, 1990, or earlier by regulation',
       note='§3(c) (5 U.S.C. 8351 note).')

# ---------- Pub. L. 102-378, § 2(68) — Oct. 2, 1992 ----------
P = '102-378'
s.substitute(P, '§2(68)', ('a', '7', 'B'), 'Federal Savings and Loan Insurance Corporation,', 'Federal Deposit Insurance Corporation,')
R.snap(P, '1992-10-02', '106 Stat. 1355')

# ---------- Pub. L. 104-208, § 101(f) [title VI, § 659 [title I, § 102]] — Sept. 30, 1996 ----------
P = '104-208'
for o, n in (('8', '9'), ('7', '8'), ('6', '7'), ('5', '6')):
    R.redesig_par(('a', o), n, P, '§102(1)(A)')
s.add_after(P, '§102(1)(B)', ('a', '4'), ["(5) the term \"International Stock Index Investment Fund\" means the International Stock Index Investment Fund established under subsection (b)(1)(E);"], desc='inserted new par. (5)')
s.substitute(P, '§102(1)(C)', ('a', '8'), 'excess of $750,000; and', 'excess of $750,000;', within_span=True)
s.log[-1]['desc'] = 'in (a)(8), struck "and" at the end'
s.substitute(P, '§102(1)(D)(i)', ('a', '9'), 'paragraph (7)(D)', 'paragraph (8)(D)', count=2)
s.substitute(P, '§102(1)(D)(ii)', ('a', '9'), 'for the purposes of this section.', 'for the purposes of this section; and')
s.add_after(P, '§102(1)(E)', ('a', '9'), ["(10) the term \"Small Capitalization Stock Index Investment Fund\" means the Small Capitalization Stock Index Investment Fund established under subsection (b)(1)(D)."], desc='added par. (10)')
s.substitute(P, '§102(2)(A)(i)', ('b', '1', 'B'), 'period of time; and', 'period of time;', within_span=True)
s.log[-1]['desc'] = 'in (b)(1)(B), struck "and" at the end'
s.substitute(P, '§102(2)(A)(ii)', ('b', '1', 'C'), 'as provided in paragraph (2).', 'as provided in paragraph (2);')
s.add_after(P, '§102(2)(A)(iii)', ('b', '1', 'C'), [
    "(D) a Small Capitalization Stock Index Investment Fund as provided in paragraph (3); and",
    "(E) an International Stock Index Investment Fund as provided in paragraph (4)."], desc='added subpars. (D) and (E) to (b)(1)')
s.add_after(P, '§102(2)(B)', ('b', '2'), [
    "(3)(A) The Board shall select an index which is a commonly recognized index comprised of common stock the aggregate market value of which represents the United States equity markets excluding the common stocks included in the Common Stock Index Investment Fund.",
    "(B) The Small Capitalization Stock Index Investment Fund shall be invested in a portfolio designed to replicate the performance of the index in subparagraph (A). The portfolio shall be designed such that, to the extent practicable, the percentage of the Small Capitalization Stock Index Investment Fund that is invested in each stock is the same as the percentage determined by dividing the aggregate market value of all shares of that stock by the aggregate market value of all shares of all stocks included in such index.",
    "(4)(A) The Board shall select an index which is a commonly recognized index comprised of stock the aggregate market value of which is a reasonably complete representation of the international equity markets excluding the United States equity markets.",
    "(B) The International Stock Index Investment Fund shall be invested in a portfolio designed to replicate the performance of the index in subparagraph (A). The portfolio shall be designed such that, to the extent practicable, the percentage of the International Stock Index Investment Fund that is invested in each stock is the same as the percentage determined by dividing the aggregate market value of all shares of that stock by the aggregate market value of all shares of all stocks included in such index."],
    desc='added pars. (3) and (4) to subsec. (b)')
R.snap(P, '1996-09-30', '110 Stat. 3009-372, 3009-373')

# ---------- Pub. L. 104-316, § 103(i) — Oct. 19, 1996 ----------
P = '104-316'
s.strike(P, '§103(i)', ('h', '1'), ' and the Comptroller General of the United States')
R.snap(P, '1996-10-19', '110 Stat. 3829')

# ---------- Pub. L. 111-31, div. B, title I, § 104 — June 22, 2009 ----------
P = '111-31'
s.substitute(P, '§104(a)(1)', ('b', '1', 'D'), 'paragraph (3); and', 'paragraph (3);')
s.substitute(P, '§104(a)(2)', ('b', '1', 'E'), 'paragraph (4).', 'paragraph (4); and')
s.add_after(P, '§104(a)(3)', ('b', '1', 'E'), ["(F) a service that enables participants to invest in mutual funds, if the Board authorizes the mutual fund window under paragraph (5)."], desc='added subpar. (F) to (b)(1)')
s.add_after(P, '§104(b)', ('b',), [
    "(5)(A) The Board may authorize the addition of a mutual fund window under the Thrift Savings Plan if the Board determines that such addition would be in the best interests of participants.",
    "(B) The Board shall ensure that any expenses charged for use of the mutual fund window are borne solely by the participants who use such window.",
    "(C) The Board may establish such other terms and conditions for the mutual fund window as the Board considers appropriate to protect the interests of participants, including requirements relating to risk disclosure.",
    "(D) The Board shall consult with the Employee Thrift Advisory Council (established under section 8473) before authorizing the addition of a mutual fund window or establishing a service that enables participants to invest in mutual funds."],
    desc='added par. (5) to subsec. (b)')
s.insert(P, '§104(c)', ('d', '1'), ' and options', after='investment funds')
R.snap(P, '2009-06-22', '123 Stat. 1854')

# ---------- Pub. L. 113-255, § 2(a) — Dec. 18, 2014 ----------
P = '113-255'
s.replace_span(P, '§2(a)', ('c', '2'), [
    "(2)(A) Consistent with the requirements of subparagraph (B), if an election has not been made with respect to any sums available for investment in the Thrift Savings Fund, the Executive Director shall invest such sums in an age-appropriate target date asset allocation investment fund, as determined by the Executive Director. Such investment fund shall consist of any of the funds described in subsection (b).",
    "(B) If an election has not been made by an eligible member under section 8440e with respect to any sums available for investment in such member's Thrift Savings Fund account, the Executive Director shall invest such sums in the Government Securities Investment Fund."])
R.snap(P, '2014-12-18', '128 Stat. 2920',
       effective='date the Executive Director issued implementing guidance (within 9 months)',
       note='§2(e) (5 U.S.C. 8438 note): takes effect when the Executive Director issues guidance, and applies to individuals enrolled on or after that date.')

# ---------- Pub. L. 114-92, div. A, title VI, § 632(d) — Nov. 25, 2015 ----------
P = '114-92'
s.substitute(P, '§632(d)(1)', ('c', '2', 'A'), '(A) Consistent with the requirements of subparagraph (B), if an', ' If an')
s.log[-1]['desc'] = 'in (c)(2)(A), struck "(A) Consistent with the requirements of subparagraph (B), if an" and inserted "If an"'
i = s.find(('c', '2', 'B')); del s.lines[i]; s._rec(P, '§632(d)(2)', 'struck subpar. (B) of (c)(2)')
R.snap(P, '2015-11-25', '129 Stat. 847', effective='Jan. 1, 2018', note='§635 (5 U.S.C. 8432 note): effective Jan. 1, 2018.')
R.write()
