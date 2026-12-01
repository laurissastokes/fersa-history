"""Rebuild 5 U.S.C. 8432 version by version from the enacted amending instructions.
Each block cites the Statutes at Large provision it executes."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from amend import Section, AmendError

OUT = SECTIONS + '/8432'
L0 = open(f'{OUT}/text/v00_99-335.txt').read().rstrip('\n').split('\n')
s = Section(L0)
versions = [{'law': '99-335', 'date': '1986-06-06', 'effective': '1987-01-01',
             'cite': '100 Stat. 541', 'lines': list(s.lines), 'log': []}]


def snap(law, date, cite, effective=None, note=None):
    versions.append({'law': law, 'date': date, 'cite': cite, 'effective': effective or date,
                     'note': note, 'lines': list(s.lines), 'log': list(s.log)})
    s.log.clear()


def first_sentence_replace(path, new_first, law, prov, desc):
    i = s.find(path)
    ln = s.lines[i]
    from amend import leading
    toks, rest = leading(ln)
    rest = rest.lstrip()
    # first sentence ends at the first ". " followed by a capital letter
    import re
    m = re.search(r'\.\s+(?=[A-Z])', rest)
    old_first = rest[:m.end()].rstrip() if m else rest
    tail = rest[m.end():] if m else ''
    s.lines[i] = ''.join(f'({t})' for t in toks) + ' ' + new_first + (' ' + tail if tail else '')
    s._rec(law, prov, f'{desc}; former first sentence: "{old_first}"')


# ---------------- Pub. L. 99-509, § 6001(a) — Oct. 21, 1986 ----------------
P = '99-509'
s.insert(P, '§6001(a)(1)(A)', ('b', '4'), '(A)', after='(4)')
s.insert(P, '§6001(a)(1)(B)', ('b', '4'), ' continues as an employee or Member without a break in service through April 1, 1987,', after='January 1, 1987,')
s.substitute(P, '§6001(a)(1)(C)', ('b', '4'), 'January 1, 1987.', 'April 1, 1987.')
s.substitute(P, '§6001(a)(1)(D)', ('b', '4'), 'the last day of that election period.', 'the date on which the employee or Member makes that election.')
s.add_after(P, '§6001(a)(1)(E)', ('b', '4'), [
    "(B) Notwithstanding subsection (a), the maximum amount that an employee or Member may contribute during any pay period which begins on or after April 1, 1987, and before October 1, 1987, pursuant to an election made during the election period provided under subparagraph (A) is the amount equal to 15 percent of such individual's basic pay for such pay period."],
    desc='added new subpar. (B)')
s.insert(P, '§6001(a)(2)(A)(i)', ('c', '1'), '(A)', after='(c)(1)')
s.add_after(P, '§6001(a)(2)(A)(ii)', ('c', '1'), [
    "(B) In the case of each employee or Member who is an employee or Member on January 1, 1987, and continues as an employee or Member without a break in service through April 1, 1987, the employing agency shall contribute to the Thrift Savings Fund for the benefit of such employee or Member the amount equal to 1 percent of the total basic pay paid to such employee or Member for that period of service.",
    "(C) If an employee or Member—",
    "(i) is an employee or Member on January 1, 1987;",
    "(ii) separates from Government employment before April 1, 1987; and",
    "(iii) before separation, completes the number of years of civilian service applicable to such employee or Member under subparagraph (A) or (B) of subsection (g)(2),",
    "the employing agency shall contribute to the Thrift Savings Fund for the benefit of such employee or Member the amount equal to 1 percent of the total basic pay paid to such employee or Member for service performed on or after January 1, 1987, and before the date of the separation."],
    desc='added new subpars. (B) and (C)')
s.add_after(P, '§6001(a)(2)(B)', ('c', '2', 'B'), [
    "(C) Notwithstanding subparagraph (B), the amount contributed under subparagraph (A) by an employing agency with respect to any contribution made by an employee or Member during any pay period which begins after the date on which such employee or Member makes an election under subsection (b)(4) and before July 1, 1987, shall be the amount equal to the sum of—",
    "(i) two times such portion of the total amount of the employee's or Member's contribution as does not exceed 3 percent of such employee's or Member's basic pay for such pay period; and",
    "(ii) such portion of the total amount of the employee's or Member's contributions as exceeds 3 percent, but does not exceed 5 percent, of such employee's or Member's basic pay for such pay period."],
    desc='inserted new subpar. (C)')
snap(P, '1986-10-21', '100 Stat. 1929, 1930')

# ---------------- Pub. L. 100-20, § 1(b) — Apr. 7, 1987 ----------------
P = '100-20'
first_sentence_replace(('b', '4', 'A'),
    "Notwithstanding paragraph (2)(A), an employee or Member who is an employee or Member on January 1, 1987, and continues as an employee or Member without a break in service through April 1, 1987, may make the first election for the purpose of subsection (a) during the election period prescribed for such purpose by the Executive Director.",
    P, '§1(b)', 'first sentence of (b)(4)(A) amended to read as follows')
snap(P, '1987-04-07', '101 Stat. 265')

# ---------------- Pub. L. 100-238 — Jan. 8, 1988 ----------------
P = '100-238'
s.insert(P, '§114', ('d',), ' However, no contribution made under subsection (c)(3) shall be subject to, or taken into account, for purposes of the preceding sentence.', after='Internal Revenue Code of 1954.')
s.substitute(P, '§115(1)', ('g', '1'), 'Except as provided in paragraphs (2) and (3),', 'Except as otherwise provided in this subsection,')
s.add_after(P, '§115(2)', ('g',), [
    "(4) Nothing in paragraph (2) or (3) shall cause the forfeiture of any contributions made for the benefit of an employee, Member, or Congressional employee under subsection (c)(1), or any earnings attributable thereto, if such employee, Member, or Congressional employee is not separated from Government employment as of date of death."],
    desc='added par. (4) at end of subsec. (g)')
s.substitute(P, '§121(a)(1)', ('c', '1', 'A'), 'At the end of', 'At the time prescribed by the Executive Director, but no later than 12 days after the end of')
s.substitute(P, '§121(a)(2)', ('c', '1', 'A'), 'at the end of each succeeding pay period,', 'within such time as the Executive Director may prescribe with respect to succeeding pay periods (but no later than 12 days after the end of each such pay period),')
s.substitute(P, '§121(b)', ('c', '2', 'A'), 'at the end of such pay period.', 'within such time as the Executive Director may prescribe, but no later than 12 days after the end of each such pay period.')
snap(P, '1988-01-08', '101 Stat. 1751, 1752')

# ---------------- Pub. L. 103-353 — Oct. 13, 1994 ----------------
P = '103-353'
s.add_end(P, '§4(c)', [
    "(i)(1) This subsection applies to any employee—",
    "(A) to whom section 8432b applies; and",
    "(B) who, during the period of such employee's absence from civilian service (as referred to in section 8432b(b)(2)(B))—",
    "(i) is eligible to make an election described in subsection (b)(1); or",
    "(ii) would be so eligible but for having either elected to terminate individual contributions to the Thrift Savings Fund within 2 months before commencing military service or separated in order to perform military service.",
    "(2) The Executive Director shall prescribe regulations to ensure that any employee to whom this subsection applies shall, within a reasonable time after being restored or reemployed (in the manner described in section 8432b(a)(2)), be afforded the opportunity to make, for purposes of this section, any election which would be allowable during a period described in subsection (b)(1)(A)."],
    desc='added subsec. (i)')
s.substitute(P, '§5(e)(3)', ('d',), '1954', '1986')
snap(P, '1994-10-13', '108 Stat. 3172, 3174')

# ---------------- Pub. L. 104-93, § 304(a) — Jan. 6, 1996 ----------------
P = '104-93'
s.add_after(P, '§304(a)', ('g',), [
    "(5) Notwithstanding any other provision of law, contributions made by the Government for the benefit of an employee or Member under subsection (c), and all earnings attributable to such contributions, shall be forfeited if the annuity of the employee or Member, or that of a survivor or beneficiary, is forfeited under subchapter II of chapter 83."],
    desc='added par. (5) at end of subsec. (g)')
snap(P, '1996-01-06', '109 Stat. 965',
     note='Applies to offenses occurring on or after Jan. 6, 1996 (§304(b), 5 U.S.C. 8432 note).')

# ---------------- Pub. L. 104-186, § 215(16) — Aug. 20, 1996 ----------------
P = '104-186'
s.substitute(P, '§215(16)', ('e',), 'Clerk of the House of Representatives, the Clerk may pay from the contingent fund',
             'Chief Administrative Officer of the House of Representatives, the Chief Administrative Officer may pay from the applicable accounts')
snap(P, '1996-08-20', '110 Stat. 1746')

# ---------------- Pub. L. 104-316, § 103(g) — Oct. 19, 1996 ----------------
P = '104-316'
s.substitute(P, '§103(g)', ('f',), 'Comptroller General of the United States', 'Secretary of the Treasury')
snap(P, '1996-10-19', '110 Stat. 3829')

# ---------------- Pub. L. 106-361 — Oct. 27, 2000 ----------------
P = '106-361'
s.add_end(P, '§1(a)', [
    "(j)(1) For the purpose of this subsection—",
    "(A) the term \"eligible rollover distribution\" has the meaning given such term by section 402(c)(4) of the Internal Revenue Code of 1986; and",
    "(B) the term \"qualified trust\" has the meaning given such term by section 402(c)(8) of the Internal Revenue Code of 1986.",
    "(2) An employee or Member may contribute to the Thrift Savings Fund an eligible rollover that a qualified trust could accept under the Internal Revenue Code of 1986. A contribution made under this subsection shall be made in the form described in section 401(a)(31) of the Internal Revenue Code of 1986. In the case of an eligible rollover distribution, the maximum amount transferred to the Thrift Savings Fund shall not exceed the amount which would otherwise have been included in the employee's or Member's gross income for Federal income tax purposes.",
    "(3) The Executive Director shall prescribe regulations to carry out this subsection."],
    desc='added subsec. (j)')
s.replace_span(P, '§2(a)', ('b', '4'), [
    "(4) The Executive Director shall prescribe such regulations as may be necessary to carry out the following:",
    "(A) Notwithstanding subparagraph (A) of paragraph (2), an employee or Member described in such subparagraph shall be afforded a reasonable opportunity to first make an election under this subsection beginning on the date of commencing service or, if that is not administratively feasible, beginning on the earliest date thereafter that such an election becomes administratively feasible, as determined by the Executive Director.",
    "(B) An employee or Member described in subparagraph (B) of paragraph (2) shall be afforded a reasonable opportunity to first make an election under this subsection (based on the appointment or election described in such subparagraph) beginning on the date of commencing service pursuant to such appointment or election or, if that is not administratively feasible, beginning on the earliest date thereafter that such an election becomes administratively feasible, as determined by the Executive Director.",
    "(C) Notwithstanding the preceding provisions of this paragraph, contributions under paragraphs (1) and (2) of subsection (c) shall not be payable with respect to any pay period before the earliest pay period for which such contributions would otherwise be allowable under this subsection if this paragraph had not been enacted.",
    "(D) Sections 8351(a)(2), 8440a(a)(2), 8440b(a)(2), 8440c(a)(2), and 8440d(a)(2) shall be applied in a manner consistent with the purposes of subparagraphs (A) and (B), to the extent those subparagraphs can be applied with respect thereto.",
    "(E) Nothing in this paragraph shall affect paragraph (3)."])
# §2(b)(1)(A): first sentence of (a): "(b)(1)" -> "(b)"
i = s.find(('a',))
a = s.lines[i]
k = a.find('. ')
first, rest = a[:k + 1], a[k + 2:]
assert first.count('(b)(1)') == 1
first = first.replace('(b)(1)', '(b)')
s._rec(P, '§2(b)(1)(A)', 'in (a), first sentence, struck "(b)(1)" and inserted "(b)"')
# §2(b)(1)(B): second sentence amended to read
assert rest.startswith('Contributions made under this subsection during any 6-month period') and rest.count('. ') == 0
s.lines[i] = first + ' ' + "Contributions under this subsection pursuant to such an election shall, with respect to each pay period for which such election remains in effect, be made in accordance with a program of regular contributions provided in regulations prescribed by the Executive Director."
s._rec(P, '§2(b)(1)(B)', f'in (a), second sentence amended to read as follows; former: "{rest}"')
s.insert(P, '§2(b)(2)', ('b', '1', 'B'), ' (or any election allowable by virtue of paragraph (4))', after='subparagraph (A)')
s.substitute(P, '§2(b)(3)', ('b', '3'), 'Notwithstanding paragraph (2)(A), an', 'An')
snap(P, '2000-10-27', '114 Stat. 1400, 1401',
     effective='earliest practicable date after Sept. 30, 2000, as determined by the Executive Director',
     note='§§1(b), 2(c) (5 U.S.C. 8432 notes): effective at the earliest practicable date after Sept. 30, 2000, as determined by the Executive Director in regulations.')

# ---------------- Pub. L. 106-554, § 1(a)(4) [div. B, title I, § 138(a)(1)] — Dec. 21, 2000 ----------------
P = '106-554'
s.insert(P, '§138(a)(1)(A)', ('a',), '(1)', after='(a)')
i = s.find(('a', '1'))
ln = s.lines[i]
k = ln.find('10 percent'); e = ln.find('period.', k)
old = ln[k:e + len('period.')]
s.lines[i] = ln[:k] + "the maximum percentage of such employee's or Member's basic pay for such pay period allowable under paragraph (2)." + ln[e + len('period.'):]
s._rec(P, '§138(a)(1)(B)', f'in (a)(1), struck "{old}" and inserted "the maximum percentage of such employee\'s or Member\'s basic pay for such pay period allowable under paragraph (2)."')
s.add_after(P, '§138(a)(1)(C)', ('a', '1'), [
    "(2) The maximum percentage allowable under this paragraph shall be determined in accordance with the following table:",
    "[table] In the case of a pay period beginning in fiscal year: | The maximum percentage allowable is:",
    "[table] 2001 | 11", "[table] 2002 | 12", "[table] 2003 | 13", "[table] 2004 | 14", "[table] 2005 | 15",
    "[table] 2006 or thereafter | 100."],
    desc='added par. (2)')
s.log.append({'law': P, 'prov': '§138(a)(1)(C)', 'status': 'source-discrepancy',
              'desc': 'Table heading follows the Statutes at Large (114 Stat. 2763A-233): "In the case of a pay period beginning in fiscal year:". '
                      'The govinfo public-law HTML text (PLAW-106publ554) omits the word "beginning".'})
snap(P, '2000-12-21', '114 Stat. 2763, 2763A-233',
     effective='pay periods beginning in fiscal year 2001 (table)',
     note='Enacted by reference: §1(a)(4) enacted H.R. 5666 as introduced Dec. 14, 2000, set out in the appendix to Pub. L. 106-554.')

# ---------------- Pub. L. 107-304, § 1(b)(1) — Nov. 27, 2002 ----------------
P = '107-304'
s.add_after(P, '§1(b)(1)', ('a',), [
    "(3) Notwithstanding any limitation under this subsection, an eligible participant (as defined by section 414(v) of the Internal Revenue Code of 1986) may make such additional contributions to the Thrift Savings Fund as are permitted by such section 414(v) and regulations of the Executive Director consistent therewith."],
    desc='added par. (3) at end of subsec. (a)')
snap(P, '2002-11-27', '116 Stat. 2363',
     effective='earliest practicable date, as determined by the Executive Director',
     note='§1(c) (5 U.S.C. 8351 note): effective as of the earliest practicable date, as determined by the Executive Director in regulations.')

# ---------------- Pub. L. 108-177, § 405(b)(2) — Dec. 13, 2003 ----------------
P = '108-177'
s.add_end(P, '§405(b)(2)', [
    "(k)(1) Only those employees of the Central Intelligence Agency participating in the pilot project required by section 402(b) of the Intelligence Authorization Act for Fiscal Year 2003 (Public Law 107-306; 50 U.S.C. 403-4 note) and making contributions to the Thrift Savings Fund out of basic pay may also contribute (by direct transfer to the Fund) any part of bonus pay received by the employee as part of the pilot project.",
    "(2) Contributions under this subsection are subject to subsection (d).",
    "(3) For purposes of subsection (c), basic pay of an employee of the Central Intelligence Agency participating in the pilot project referred to in paragraph (1) shall include bonus pay received by the employee as part of the pilot project."],
    desc='added subsec. (k)')
snap(P, '2003-12-13', '117 Stat. 2632, 2633')

# ---------------- Pub. L. 108-469 — Dec. 21, 2004 ----------------
P = '108-469'
s.insert(P, '§1(b)(1)(A)', ('b', '1', 'A'), '(i) ', before='The Executive Director')
s.substitute(P, '§1(b)(1)(B)', ('b', '1', 'A'), 'shall be afforded a reasonable period every 6 months to elect to', 'may')
s.strike(P, '§1(b)(2)', ('b', '1', 'A'), ' An election to make such contributions shall remain in effect until modified or terminated.')
s.log[-1]['desc'] = 'in (b)(1)(A), struck the second sentence ("An election to make such contributions shall remain in effect until modified or terminated.")'
s.add_after(P, '§1(b)(3)', ('b', '1', 'A'), [
    "(ii) An election to make contributions under this paragraph—",
    "(I) may be made at any time;",
    "(II) shall take effect on the earliest date after the election that is administratively feasible; and",
    "(III) shall remain in effect until modified or terminated."],
    desc='added cl. (ii) at end of (b)(1)(A)')
s.insert(P, '§1(c)(1)', ('b', '4', 'C'), '(i)', after='(C)')
s.add_after(P, '§1(c)(2)', ('b', '4', 'C'), [
    "(ii) Notwithstanding subparagraph (A) or (B), contributions under paragraphs (1) and (2) of subsection (c) shall not begin to be made with respect to an employee or Member described under paragraph (2)(A) or (B) until the date that such contributions would have begun to be made in accordance with this paragraph as administered on the date preceding the date of enactment of the Thrift Savings Plan Open Elections Act of 2004."],
    desc='added cl. (ii) at end of (b)(4)(C)')
s.substitute(P, '§1(d)(2)(A)', ('b', '2', 'A'), 'second period', 'date')
s.substitute(P, '§1(d)(2)(B)', ('b', '2', 'C'), 'second period', 'date')
s.substitute(P, '§1(d)(2)(C)', ('b', '2', 'D'), 'other than during a period afforded', 'as provided')
snap(P, '2004-12-21', '118 Stat. 3891, 3892')

# ---------------- Pub. L. 111-31, div. B, title I, § 102 — June 22, 2009 ----------------
P = '111-31'
# order in statute: (a) strike pars. (2)-(4) and insert new (2); (b) technical amendment to (b)(1)(B)
i2, _ = s.span(('b', '2')); _, j4 = s.span(('b', '4'))
old = s.lines[i2:j4]
s.lines[i2:j4] = [
    "(2)(A) The Executive Director shall by regulation provide for an eligible individual to be automatically enrolled to make contributions under subsection (a) at the default percentage of basic pay.",
    "(B) For purposes of this paragraph, the default percentage shall be equal to 3 percent or such other percentage, not less than 2 percent nor more than 5 percent, as the Board may prescribe.",
    "(C) The regulations shall include provisions under which any individual who would otherwise be automatically enrolled in accordance with subparagraph (A) may—",
    "(i) modify the percentage or amount to be contributed pursuant to automatic enrollment, effective not later than the first full pay period following receipt of the election by the appropriate processing entity; or",
    "(ii) decline automatic enrollment altogether.",
    "(D)(i) Except as provided in clause (ii), for purposes of this paragraph, the term \"eligible individual\" means any individual who, after any regulations under subparagraph (A) first take effect, is appointed, transferred, or reappointed to a position in which that individual becomes eligible to contribute to the Thrift Savings Fund.",
    "(ii) Members of the uniformed services shall not be eligible individuals for purposes of this paragraph.",
    "(E) Sections 8351(a)(1), 8440a(a)(1), 8440b(a)(1), 8440c(a)(1), 8440d(a)(1), and 8440e(a)(1) shall be applied in a manner consistent with the purposes of this paragraph."]
s._rec(P, '§102(a)', f'struck pars. (2) through (4) of subsec. (b) ({len(old)} lines) and inserted new par. (2)')
s.strike(P, '§102(b)', ('b', '1', 'B'), ' (or any election allowable by virtue of paragraph (4))',
         note='Statute says "striking the parenthetical matter in subparagraph (B)"; executed, as the Code does, by striking only the inserted parenthetical and not the "(A)" after "subparagraph", to reflect the probable intent of Congress')
snap(P, '2009-06-22', '123 Stat. 1853')

# ---------------- Pub. L. 114-92, div. A, title VI, § 632(b), (c) — Nov. 25, 2015 (effective Jan. 1, 2018) ----------------
P = '114-92'
s.substitute(P, '§632(b)(1)', ('b', '2', 'D', 'ii'), 'Members', '(ii) Except in the case of a full TSP member (as defined in section 8440e(a)), members')
s.log[-1]['status'] = 'executed-drafting-error'
s.log[-1]['desc'] += ' — DRAFTING ERROR: the inserted text repeats the clause designation, so the clause now reads "(ii) (ii) Except ...". Executed literally; the Code prints it the same way.'
s.substitute(P, '§632(b)(2)', ('b', '2', 'E'), '8440e(a)(1)', '8440e(b)(1)')
s.add_after(P, '§632(b)(3)', ('b', '2'), [
    "(F) Notwithstanding any other provision of this paragraph, if a full TSP member (as defined in section 8440e(a)) has declined automatic enrollment into the Thrift Savings Plan for a year, the full TSP member shall be automatically reenrolled on January 1 of the succeeding year, with contributions under subsection (a) at the default percentage of basic pay."],
    desc='added subpar. (F) at end of (b)(2)')
s.substitute(P, '§632(c)(1)(A)', ('g', '2', 'A', 'iii'), 'position; or', 'position;')
s.log[-1]['desc'] = 'in (g)(2)(A)(iii), struck "or" after the semicolon'
s.substitute(P, '§632(c)(1)(B)', ('g', '2', 'B'), 'time of separation.', 'time of separation; or')
s.add_after(P, '§632(c)(1)(C)', ('g', '2'), ["(C) 2 years of service in the case of a member of the uniformed services."], desc='added subpar. (C)')
s.add_after(P, '§632(c)(2)', ('g',), [
    "(6) For purposes of this subsection, a member of the uniformed services shall be considered to have separated from Government employment if the member is discharged or released from service in the uniformed services."],
    desc='added par. (6) at end of subsec. (g)')
snap(P, '2015-11-25', '129 Stat. 847', effective='2018-01-01',
     note='§635(a) (5 U.S.C. 8432 note): amendments take effect Jan. 1, 2018.')

# ---------------- Pub. L. 114-328, div. A, title VI, § 632 — Dec. 23, 2016 ----------------
P = '114-328'
s.strike_span(P, '§632', ('g', '6'))
s.log[-1]['desc'] = ('repealed Pub. L. 114-92 §632(c)(2) effective Dec. 23, 2016, "and the amendment proposed to be made by that '
                     'paragraph shall not be made or go into effect" — subsec. (g)(6) removed; it never took effect')
s.log[-1]['status'] = 'repeal-of-pending-amendment'
snap(P, '2016-12-23', '130 Stat. 2162')

os.makedirs(OUT, exist_ok=True)
for n, v in enumerate(versions):
    open(f"{OUT}/text/v{n:02d}_{v['law']}.txt", 'w').write('\n'.join(v['lines']) + '\n')
json.dump(versions, open(f'{OUT}/versions.json', 'w'), indent=1)
for n, v in enumerate(versions):
    print(f"v{n:02d} {v['law']:8s} {v['date']}  {len(v['lines'])} lines  {len(v['log'])} ops")
