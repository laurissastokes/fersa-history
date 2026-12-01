"""Rebuild 5 U.S.C. 8433 version by version from the enacted amending instructions."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys, json, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from amend import Section, AmendError, leading, paths

OUT = SECTIONS + '/8433'
s = Section(open(f'{OUT}/text/v00_99-335.txt').read().rstrip('\n').split('\n'))
versions = [{'law': '99-335', 'date': '1986-06-06', 'effective': '1987-01-01', 'cite': '100 Stat. 544',
             'lines': list(s.lines), 'log': []}]


def snap(law, date, cite, effective=None, note=None):
    versions.append({'law': law, 'date': date, 'cite': cite, 'effective': effective or date, 'note': note,
                     'lines': list(s.lines), 'log': list(s.log)})
    s.log.clear()


def line_of(prefix):
    hits = [i for i, l in enumerate(s.lines) if l.startswith(prefix)]
    assert len(hits) == 1, (prefix, hits)
    return hits[0]


def set_line(i, new, law, prov, desc, status='executed'):
    s.lines[i] = new
    s._rec(law, prov, desc, status)


def redesig_sub(old, new, law, prov):
    """Redesignate subsection (old) as (new): change the first token of its first line."""
    i = s.find((old,))
    assert s.lines[i].startswith(f'({old})')
    s.lines[i] = f'({new})' + s.lines[i][len(old) + 2:]
    s._rec(law, prov, f'redesignated subsec. ({old}) as ({new})')


def redesig_par(sub, old, new, law, prov):
    i = s.find((sub, old))
    ln = s.lines[i]
    if ln.startswith(f'({sub})({old})'):
        s.lines[i] = f'({sub})({new})' + ln[len(sub) + len(old) + 4:]
    else:
        assert ln.startswith(f'({old})'), ln[:20]
        s.lines[i] = f'({new})' + ln[len(old) + 2:]
    s._rec(law, prov, f'redesignated ({sub})({old}) as ({sub})({new})')


def strike_par(sub, par, law, prov):
    """Strike paragraph (sub)(par) and all its subdivisions, moving the subsection
    designation to the next paragraph if it sat on the struck line."""
    i, j = s.span((sub, par))
    carry = s.lines[i].startswith(f'({sub})({par})')
    del s.lines[i:j]
    if carry:
        s.lines[i] = f'({sub})' + s.lines[i]
    s._rec(law, prov, f'struck ({sub})({par})')


# ---------- Pub. L. 100-238, § 132 — Jan. 8, 1988 ----------
P = '100-238'
s.replace_span(P, '§132', ('i', '3'), [
    "(3) Loans under this subsection shall be available to all employees and Members on a reasonably equivalent basis, and shall be subject to such other conditions as the Board may by regulation prescribe. The restrictions of section 8477(c)(1) of this title shall not apply to loans made under this subsection."])
snap(P, '1988-01-08', '101 Stat. 1760')

# ---------- Pub. L. 101-335, §§ 5(a), 6(a)(2) — July 17, 1990 ----------
P = '101-335'
s.substitute(P, '§5(a)(1)', ('f', '3', 'A'), 'an annuity elected by the former employee or Member commences.',
             'an annuity contract is purchased to provide for the annuity elected by the former employee or Member.')
s.replace_span(P, '§5(a)(2)', ('f', '3', 'B'), [
    "(B) A modification of a date may not be made under paragraph (2) on or after the date on which an annuity contract is purchased to provide for the annuity involved, and may not specify a date for the commencement of an annuity earlier than 90 days after the date on which the modification is submitted to the Executive Director (or such period shorter than 90 days as the Executive Director may by regulation prescribe)."])
s.replace_span(P, '§6(a)(2)', ('h',), [
    "(h)(1) Notwithstanding subsection (d), if an employee or Member separates from Government employment before becoming entitled to a deferred annuity under subchapter II, and such employee's or Member's nonforfeitable account balance is $3,500 or less, the Executive Director shall pay the nonforfeitable account balance to the participant in a single payment unless the employee or Member elects, at such time and otherwise in such manner as the Executive Director prescribes, to have the nonforfeitable account balance transferred to an eligible retirement plan as provided in subsection (e).",
    "(2) Notwithstanding subsections (b) and (c), if an employee or Member separates from Government employment under circumstances making such employee or Member eligible to make an election under either of those subsections, and such employee's or Member's nonforfeitable account balance is $3,500 or less, the Executive Director shall pay the nonforfeitable account balance to the participant in a single payment unless the employee or Member elects, at such time and otherwise in such manner as the Executive Director prescribes, one of the options available under subsection (b) or (c), as applicable.",
    "(3) Unless otherwise elected under this section, and subject to paragraphs (1) and (2), benefits under this subchapter shall be paid as an annuity commencing for an employee, Member, former employee, or former Member on February 1 of the year following the latest of the year in which—",
    "(A) the employee, Member, former employee, or former Member becomes 65 years of age;",
    "(B) occurs the tenth anniversary of the year in which the employee, Member, former employee, or former Member became subject to this subchapter; or",
    "(C) the employee, Member, former employee, or former Member separates from Government employment."])
snap(P, '1990-07-17', '104 Stat. 321, 322',
     effective='§ 5: as of Apr. 1, 1987; § 6: second TSP election period after July 17, 1990, or earlier by regulation',
     note='§5(d) (5 U.S.C. 8433 note): the § 5 amendments are effective as of Apr. 1, 1987.')

# ---------- Pub. L. 102-484, div. D, title XLIV, § 4437(a) — Oct. 23, 1992 ----------
P = '102-484'
s.insert(P, '§4437(a)', ('b',), ' any employee who separates from Government employment pursuant to regulations under section 3502(a) of this title or procedures under section 3595(a) of this title in a reduction in force,', after='chapter 81 of this title,')
snap(P, '1992-10-23', '106 Stat. 2724', effective='separations after Dec. 31, 1993, or earlier by regulation',
     note='§4437(d) (5 U.S.C. 8351 note): applies to separations after Dec. 31, 1993, or an earlier date set by the Executive Director.')

# ---------- Pub. L. 103-353, §§ 4(b), 5(e)(4) — Oct. 13, 1994 ----------
# Executed against the section as it stood before Pub. L. 103-226 (Mar. 30, 1994) took effect, as the Code does.
P = '103-353'
s.insert(P, '§4(b)(1)', ('d',), ', unless an election under section 8432b(h)(2) is made to treat such separation for purposes of this subsection as if it had never occurred',
         after='as provided in subsection (e)',
         note='The law says to strike "subsection (e)." and insert "subsection (3), unless …". Executed, as the Code does, as an insertion after "subsection (e)"; "(3)" is read as a misprint for "(e)"')
for par in ('1', '2'):
    i = s.find(('h', par)); ln = s.lines[i]
    assert ln.endswith('.')
    s.lines[i] = ln[:-1] + ', or unless an election under section 8432b(h)(2) is made to treat such separation for purposes of this paragraph as if it had never occurred.'
    s._rec(P, '§4(b)(2)', f'in (h)({par}), struck the period at the end and inserted ", or unless an election under section 8432b(h)(2) …"')
s.substitute(P, '§5(e)(4)', ('i', '4'), 'Internal Revenue Code of 1954', 'Internal Revenue Code of 1986')
snap(P, '1994-10-13', '108 Stat. 3172, 3174',
     note='§4(e), (f) (5 U.S.C. 8432b note): § 4 applies to employees whose release from military service or similar qualifying event occurs on or after Aug. 2, 1990.')
versions[-1]['order_note'] = 'Shown before Pub. L. 103-226, though enacted later: these amendments refer to the section as it stood before 103-226 took effect, and the Code applies them in that order.'

# ---------- Pub. L. 103-226, § 9(b), (i)(3)–(7) — Mar. 30, 1994 (effective 1995) ----------
P = '103-226'
i = s.find(('b',))
s.lines[i] = "(b) Subject to section 8435 of this title, any employee or Member who separates from Government employment is entitled and may elect—"
s._rec(P, '§9(b)(1)', 'in (b), struck the matter before par. (1) and inserted new matter')
s.strike_span(P, '§9(b)(2)', ('c',)); s.strike_span(P, '§9(b)(2)', ('d',))
for o, n in zip('efghi', 'cdefg'):
    redesig_sub(o, n, P, '§9(b)(2)')
s.substitute(P, '§9(b)(3)', ('c', '1'),
             'or (c)(4) or required under subsection (d) directly to an eligible retirement plan or plans (as defined in section 402(a)(5)(E) of the Internal Revenue Code of 1954)',
             'directly to an eligible retirement plan or plans (as defined in section 402(c)(8) of the Internal Revenue Code of 1986)')
s.substitute(P, '§9(b)(4)', ('d', '2'), ' or (c)(2)', '')
strike_par('f', '1', P, '§9(b)(5)(A)')
redesig_par('f', '2', '1', P, '§9(b)(5)(A)'); redesig_par('f', '3', '2', P, '§9(b)(5)(A)')
s.substitute(P, '§9(b)(5)(B)(i)', ('f', '1'),
             "Notwithstanding subsections (b) and (c), if an employee or Member separates from Government employment under circumstances making such employee or Member eligible to make an election under either of those subsections, and such employee's or Member's",
             "Notwithstanding subsection (b), if an employee or Member separates from Government employment, and such employee's or Member's")
s.substitute(P, '§9(b)(5)(B)(ii)', ('f', '1'), ' or (c), as applicable', '')
s.substitute(P, '§9(b)(5)(C)', ('f', '2'), 'paragraphs (1) and (2)', 'paragraph (1)')
s.substitute(P, '§9(i)(3)', ('b', '4'), 'subsection (e)', 'subsection (c)')
s.substitute(P, '§9(i)(4)', ('d', '1'), '(d) of section 8435', '(c) of section 8435')
s.substitute(P, '§9(i)(5)', ('d', '2'), 'section 8435(d)', 'section 8435(c)')
s.substitute(P, '§9(i)(6)', ('e',), 'section 8435(d)(2)', 'section 8435(c)(2)')
s.substitute(P, '§9(i)(7)', ('g', '5'), 'section 8435(f)', 'section 8435(e)')
snap(P, '1994-03-30', '108 Stat. 119, 121, 122',
     effective='Mar. 30, 1995, or earlier by regulation',
     note='§9(j) (5 U.S.C. 8351 note): takes effect 1 year after enactment, or earlier as the Executive Director provides by regulation.')

# ---------- Pub. L. 104-208, div. A, title I, § 101(f) [title VI, § 659 [title II, § 203(a)]] — Sept. 30, 1996 ----------
P = '104-208'
i, _ = s.span(('b',)); _, j = s.span(('c',))
s.lines[i:j] = [
    "(b) Subject to section 8435 of this title, any employee or Member who separates from Government employment is entitled and may elect to withdraw from the Thrift Savings Fund the balance of the employee's or Member's account as—",
    "(1) an annuity;",
    "(2) a single payment;",
    "(3) 2 or more substantially equal payments to be made not less frequently than annually; or",
    "(4) any combination of payments as provided under paragraphs (1) through (3) as the Executive Director may prescribe by regulation.",
    "(c)(1) In addition to the right provided under subsection (b) to withdraw the balance of the account, an employee or Member who separates from Government service and who has not made a withdrawal under subsection (h)(1)(A) may make one withdrawal of any amount as a single payment in accordance with subsection (b)(2) from the employee's or Member's account.",
    "(2) An employee or Member may request that the amount withdrawn from the Thrift Savings Fund in accordance with subsection (b)(2) be transferred to an eligible retirement plan.",
    "(3) The Executive Director shall make each transfer elected under paragraph (2) directly to an eligible retirement plan or plans (as defined in section 402(c)(8) of the Internal Revenue Code of 1986) identified by the employee, Member, former employee, or former Member for whom the transfer is made.",
    "(4) A transfer may not be made for an employee, Member, former employee, or former Member under paragraph (2) until the Executive Director receives from that individual the information required by the Executive Director specifically to identify the eligible retirement plan or plans to which the transfer is to be made."]
s._rec(P, '§203(a)(1)', 'struck subsecs. (b) and (c) and inserted new subsecs. (b) and (c)')
s.substitute(P, '§203(a)(2)(A)', ('d', '1'), 'Subject to paragraph (3)(A)', 'Subject to paragraph (3)')
strike_par('d', '2', P, '§203(a)(2)(B)')
redesig_par('d', '3', '2', P, '§203(a)(2)(B)')
i = s.find(('d', '2', 'A'))
assert s.lines[i].startswith('(2)(A) A former employee')
s.lines[i] = '(2) ' + s.lines[i][len('(2)(A) '):]
s._rec(P, '§203(a)(2)(C)(i)', 'in (d)(2), struck the subpar. (A) designation. The law reads "in subparagraph (A) by striking out "(A) by striking out "(A)"", a garbled instruction in the enacted text; executed, as the Code does, by striking the "(A)" designation',
       'executed-probable-intent')
i, j = s.span(('d', '2')); k = [n for n in range(i, j) if s.lines[n].startswith('(B) A modification')]
assert len(k) == 1; del s.lines[k[0]]
s._rec(P, '§203(a)(2)(C)(ii)', 'struck subpar. (B) of (d)(2)')
s.substitute(P, '§203(a)(3)(A)', ('f',), '$3,500 or less', 'less than an amount that the Executive Director prescribes by regulation')
s.substitute(P, '§203(a)(3)(B)', ('f',),
             ' unless the employee or Member elects, at such time and otherwise in such manner as the Executive Director prescribes, one of the options available under subsection (b), or', ',')
s.substitute(P, '§203(a)(4)(A)', ('f', '2'), 'February 1', 'April 1')
s.substitute(P, '§203(a)(4)(B)(i)', ('f', '2', 'A'), 'becomes 65 years of age;', 'becomes 70½ years of age;')
s.insert(P, '§203(a)(4)(B)(ii)', ('f', '2', 'A'), ' or', after='years of age;')
i = s.find(('f', '2', 'B')); del s.lines[i]; s._rec(P, '§203(a)(4)(C)', 'struck (f)(2)(B)')
i = s.find(('f', '2', 'C')); s.lines[i] = '(B)' + s.lines[i][3:]; s._rec(P, '§203(a)(4)(D)', 'redesignated (f)(2)(C) as (B)')
s.strike(P, '§203(a)(5)(A)', ('g', '1'), 'after December 31, 1987, and ')
s.insert(P, '§203(a)(5)(A)', ('g', '1'), " Before a loan is issued, the Executive Director shall provide in writing the employee or Member with appropriate information concerning the cost of the loan relative to other sources of financing, as well as the lifetime cost of the loan, including the difference in interest rates between the funds offered by the Thrift Savings Fund, and any other effect of such loan on the employee's or Member's final account balance.", after='section 8432(a) of this title.')
s.strike_span(P, '§203(a)(5)(B)', ('g', '2'))
for o, n in (('3', '2'), ('4', '3'), ('5', '4')):
    redesig_par('g', o, n, P, '§203(a)(5)(B)')
s.add_after(P, '§203(a)(6)', ('g',), [
    "(h)(1) An employee or Member may apply, before separation, to the Board for permission to withdraw an amount from the employee's or Member's account based upon—",
    "(A) the employee or Member having attained age 59½; or",
    "(B) financial hardship.",
    "(2) A withdrawal under paragraph (1)(A) shall be available to each eligible participant one time only.",
    "(3) A withdrawal under paragraph (1)(B) shall be available only for an amount not exceeding the value of that portion of such account which is attributable to contributions made by the employee or Member under section 8432(a) of this title.",
    "(4) Withdrawals under paragraph (1) shall be subject to such other conditions as the Executive Director may prescribe by regulation.",
    "(5) A withdrawal may not be made under this subsection unless the requirements of section 8435(e) of this title are satisfied."],
    desc='added subsec. (h)')
snap(P, '1996-09-30', '110 Stat. 3009-374 to 3009-376',
     effective='Sept. 30, 1996; withdrawals and elections at the earliest practicable date set by the Executive Director',
     note='§203(b) (5 U.S.C. 8433 note): elections under former (b)(2) for annuities not yet begun are invalid.')

# ---------- Pub. L. 106-65, div. A, title VI, § 661(a)(4) — Oct. 5, 1999 ----------
P = '106-65'
s.strike(P, '§661(a)(4)', ('g', '1'), ' under section 8432(a) of this title')
s.strike(P, '§661(a)(4)', ('h', '3'), ' under section 8432(a) of this title')
snap(P, '1999-10-05', '113 Stat. 672', effective='180 days after Oct. 30, 2000, unless postponed',
     note='§663 (5 U.S.C. 8440e note): effective 180 days after Oct. 30, 2000, unless postponed.')

# ---------- Pub. L. 108-469, § 3(1) — Dec. 21, 2004 ----------
P = '108-469'
s.substitute(P, '§3(1)', ('d', '1'), 'paragraph (3)', 'paragraph (2)')
snap(P, '2004-12-21', '118 Stat. 3893')

# ---------- Pub. L. 111-31, div. B, title I, § 109 — June 22, 2009 ----------
P = '111-31'
s.insert(P, '§109(1)', ('e',), '(1)', after='(e)')
s.add_after(P, '§109(2)', ('e',), [
    "(2) Notwithstanding section 8424(d), if an employee, Member, former employee, or former Member dies and has designated as sole or partial beneficiary his or her spouse at the time of death, or, if an employee, Member, former employee, or former Member, dies with no designated beneficiary and is survived by a spouse, the spouse may maintain the portion of the employee's or Member's account to which the spouse is entitled in accordance with the following terms:",
    "(A) Subject to the limitations of subparagraph (B), the spouse shall have the same withdrawal options under subsection (b) as the employee or Member were the employee or Member living.",
    "(B) The spouse may not make withdrawals under subsection (g) or (h).",
    "(C) The spouse may not make contributions or transfers to the account.",
    "(D) The account shall be disbursed upon the death of the surviving spouse. A beneficiary or surviving spouse of a deceased spouse who has inherited an account is ineligible to maintain the inherited spousal account.",
    "(3) The Executive Director shall prescribe regulations to carry out this subsection."],
    desc='added pars. (2) and (3) to subsec. (e)')
snap(P, '2009-06-22', '123 Stat. 1856')

# ---------- Pub. L. 115-84, § 2(a)–(d) — Nov. 17, 2017 ----------
P = '115-84'
s.substitute(P, '§2(a)(1)(A)', ('c', '1'), 'and who has not made a withdrawal under subsection (h)(1)(A) may make one withdrawal', 'may make one or more withdrawals')
s.substitute(P, '§2(a)(1)(B)', ('c', '1'), 'as a single payment', 'in the same manner as a single payment is made')
s.add_after(P, '§2(a)(2)', ('c',), ["(5) Withdrawals under this subsection shall be subject to such other limitations or conditions as the Executive Director may prescribe by regulation."], desc='added par. (5) to subsec. (c)')
s.insert(P, '§2(b)(1)', ('d', '1'), ', except that in the case of an election to receive an annuity, a former employee or Member may not change an election under this section on or after the date on which an annuity contract is purchased to provide for the annuity elected by the former employee or Member', after='this subchapter')
s.substitute(P, '§2(b)(2)(A)', ('d', '2'), 'change an', 'return a payment that was made pursuant to an')
i = s.find(('d', '2')); ln = s.lines[i]
k = ln.find(' on or after'); e = ln.find('the former employee or Member', k) + len('the former employee or Member')
old = ln[k:e]; s.lines[i] = ln[:k] + ln[e:]
s._rec(P, '§2(b)(2)(B)', f'in (d)(2), struck "on or after" and all that follows through "the former employee or Member": "{old.strip()}"')
s.substitute(P, '§2(c)(1)', ('f',), '(f)(1) Notwithstanding', '(f) Notwithstanding')
s.substitute(P, '§2(c)(2)', ('f',), 'this paragraph', 'this subsection')
i, j = s.span(('f', '2')); del s.lines[i:j]; s._rec(P, '§2(c)(3)', 'struck (f)(2)')
s.strike_span(P, '§2(d)(1)', ('h', '2'))
for o, n in (('3', '2'), ('4', '3'), ('5', '4')):
    redesig_par('h', o, n, P, '§2(d)(2)')
s.insert(P, '§2(d)(3)', ('h', '3'), 'limitations or ', before='conditions')
snap(P, '2017-11-17', '131 Stat. 1272, 1273', effective='Sept. 15, 2019 (date the implementing regulations took effect)',
     note='§2(g) (5 U.S.C. 8432b note): effective when the regulations under § 2(f) take effect.')

for n, v in enumerate(versions):
    open(f"{OUT}/text/v{n:02d}_{v['law']}.txt", 'w').write('\n'.join(v['lines']) + '\n')
json.dump(versions, open(f'{OUT}/versions.json', 'w'), indent=1, ensure_ascii=False)
for n, v in enumerate(versions):
    print(f"v{n:02d} {v['law']:8s} {v['date']}  {len(v['lines'])} lines  {len(v['log'])} ops")
