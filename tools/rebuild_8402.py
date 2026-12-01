import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
from gpo_block import gpo_block
G = CACHE + '/dl/gov/'
R = Rebuild('8402', first_law='99-335', date='1986-06-06', effective='1987-01-01', cite='100 Stat. 521'); s = R.s

def relabel(path, new, law, prov):
    i = s.find(path); old = f'({path[-1]})'
    assert s.lines[i].startswith(old), s.lines[i][:20]
    s.lines[i] = f'({new})' + s.lines[i][len(old):]
    s._rec(law, prov, 'redesignated ' + ''.join(f'({t})' for t in path) + f' as ({new})')

P = '99-556'
s.add_after(P, '§116', ('c',), [
    "(5) The Clerk of the House of Representatives and the Secretary of the Senate each may exclude from the operation of this chapter a Congressional employee—",
    "(A) whose employment is temporary or intermittent; and",
    "(B) who is paid by such Clerk or Secretary, as the case may be.",
    "(6) The Director of the Office of Technology Assessment may exclude from the operation of this chapter an employee under the Office of Technology Assessment whose employment is temporary or intermittent."], desc='added (c)(5) and (6)')
R.snap(P, '1986-10-27', '100 Stat. 3134', effective='Jan. 1, 1987')

P = '100-238'
s.substitute(P, '§130(1)', ('b',), 'except to the extent provided for under title III', 'except to the extent provided for under subsection (d) of this section or title III', within_span=True)
s.add_after(P, '§130(2)', ('c',), ["(d) Paragraph (2) of subsection (b) shall not apply to an individual who becomes subject to subchapter II of chapter 8 of title I of the Foreign Service Act of 1980 (relating to the Foreign Service Pension System) pursuant to an election and who subsequently enters a position in which, but for such paragraph (2), he would be subject to this chapter."], desc='added subsec. (d)')
R.snap(P, '1988-01-08', '101 Stat. 1759')

P = '100-659'
s.add_end(P, '§6(c)', ["(e) A bankruptcy judge or magistrate who is covered by section 377 of title 28 or section 2(c) of the Retirement and Survivors' Annuities for Bankruptcy Judges and Magistrates Act of 1988 shall be excluded from the operation of this chapter, other than subchapters III and VII of such chapter, if the judge or magistrate notifies the Director of the Administrative Office of the United States Courts of an election of a retirement annuity under those provisions. Upon such election, the judge or magistrate shall be entitled to a lump-sum credit under section 8424 of this title."], desc='added subsec. (e)')
R.snap(P, '1988-11-15', '102 Stat. 3919')

P = '101-94'
s.add_end(P, '§102(b)', ["(f) A judge who is covered by section 4096 of title 38 shall be excluded from the operation of this chapter if the judge notifies the Director of the Office of Personnel Management of an election of a retirement annuity under that section. Upon such election, the judge shall be entitled to a lump-sum credit under section 8424 of this title."], desc='added subsec. (f)')
R.snap(P, '1989-08-16', '103 Stat. 626')

P = '101-474'
s.add_after(P, '§5(p)', ('c', '6'), ["(7) The Director of the Administrative Office of the United States Courts may exclude from the operation of this chapter an employee of the Administrative Office of the United States Courts, the Federal Judicial Center, or a court named by section 610 of title 28, whose employment is temporary or of uncertain duration."], desc='added (c)(7)')
R.snap(P, '1990-10-30', '104 Stat. 1100')

P = '101-650'
s.add_end(P, '§306(e)(3)', ["(g) A judge of the United States Claims Court who is covered by section 178 of title 28 shall be excluded from the operation of this chapter, other than subchapters III and VII of such chapter if the judge notifies the Director of the Administrative Office of the United States Courts of an election of a retirement annuity under those provisions. Upon such election, the judge shall be entitled to a lump-sum credit under section 8424 of this title."], desc='added subsec. (g)')
s.substitute(P, '§321 (Code editorial)', ('e',), 'bankruptcy judge or magistrate who', 'bankruptcy judge or magistrate judge who')
s.substitute(P, '§321 (Code editorial)', ('e',), 'the judge or magistrate notifies', 'the judge or magistrate judge notifies')
s.substitute(P, '§321 (Code editorial)', ('e',), 'the judge or magistrate shall', 'the judge or magistrate judge shall')
R.snap(P, '1990-12-01', '104 Stat. 5112, 5117', effective='(g): Claims Court judges in active service on or after Dec. 1, 1990')

P = '102-40'
s.substitute(P, '§402(d)(2) (Code editorial)', ('f',), 'section 4096 of title 38', 'section 7296 of title 38')
R.snap(P, '1991-05-07', '105 Stat. 239')

P = '102-198'
s.substitute(P, '§7(d)', ('g',), 'such chapter if', 'such chapter, if')
R.snap(P, '1991-12-09', '105 Stat. 1625')

P = '102-572'
s.substitute(P, '§902(b)(1) (Code editorial)', ('g',), 'United States Claims Court', 'United States Court of Federal Claims')
R.snap(P, '1992-10-29', '106 Stat. 4516')

P = '104-53'
relabel(('c', '7'), '8', P, '§115(1)')
s.add_after(P, '§115(2)', ('c', '6'), ["(7) The Director of the Congressional Budget Office may exclude from the operation of this chapter an employee under the Congressional Budget Office whose employment is temporary or intermittent."], desc='added (c)(7)')
R.snap(P, '1995-11-19', '109 Stat. 527')

P = '104-186'
s.substitute(P, '§215(13)(A)', ('c', '5'), 'The Clerk of the House', 'The Chief Administrative Officer of the House')
s.substitute(P, '§215(13)(B)', ('c', '5', 'B'), 'such Clerk or Secretary', 'such Chief Administrative Officer or Secretary')
R.snap(P, '1996-08-20', '110 Stat. 1746')

P = '105-274'
s.add_after(P, '§6(a)', ('c',), ["(9) The Joint Committee on Judicial Administration in the District of Columbia may exclude from the operation of this chapter an employee of the District of Columbia Courts whose employment is temporary or of uncertain duration."], desc='added (c)(9)')
R.snap(P, '1998-10-21', '112 Stat. 2424', effective='as if included in title XI of the Balanced Budget Act of 1997 (Aug. 5, 1997)')

P = '106-168'
new2A = gpo_block(G + 'plaw_106publ168.htm', '``(2)(A) any employee or Member who has separated from the', '(2) Exception.--Subsection (d) of section 8402')
last = new2A[-1]; k = last.index(' determined without regard')
new2A[-1:] = [last[:k], last[k + 1:]]
i = s.find(('b', '2')); j = s.find(('b', '2', 'B'))
old = s.lines[i:j]; s.lines[i:j] = new2A
s._rec(P, '§202(b)(1)', 'struck the matter before (b)(2)(B) and inserted new (b)(2)(A)')
s.replace_span(P, '§202(b)(2)', ('d',), gpo_block(G + 'plaw_106publ168.htm', '``(d) Paragraph (2) of subsection (b) shall not apply to an', '(c) <<NOTE: 5 USC 8402 note.>>'))
R.snap(P, '1999-12-12', '113 Stat. 1818')

P = '109-435'
s.substitute(P, '§604(b)', ('c', '1'), 'Postal Rate Commission', 'Postal Regulatory Commission')
R.snap(P, '2006-12-20', '120 Stat. 3241')
R.write()
