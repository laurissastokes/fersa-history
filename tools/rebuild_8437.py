import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild

R = Rebuild('8437', cite='100 Stat. 550'); s = R.s

P = '100-238'
s.insert(P, '§116', ('e', '3'), " For the purposes of this paragraph, an amount contributed for the benefit of an individual under section 8432(c)(1) (including any earnings attributable thereto) shall not be considered part of the balance in such individual's account unless such amount is nonforfeitable, as determined under applicable provisions of section 8432(g).",
         after='(42 U.S.C. 659).')
s.substitute(P, '§117(a)(1)', ('d',), 'net earnings in such Fund attributable to sums contributed to such Fund under section 8432(c) of this title.', 'net earnings in such Fund.')
s.log[-1]['desc'] = 'in (d), inserted a period after "earnings in such Fund" and struck the matter after it'
s.insert(P, '§117(a)(2)', ('e', '1'), 'subsection (d) and ', before='paragraphs (2) and (3),')
R.snap(P, '1988-01-08', '101 Stat. 1751',
       effective='§ 117: Feb. 1, 1988 (first day of the first month after enactment)',
       note='§117(b) (5 U.S.C. 8437 note).')

P = '103-226'
s.substitute(P, '§9(i)(16)', ('c', '5'), 'section 8433(i)', 'section 8433(g)')
R.snap(P, '1994-03-30', '108 Stat. 122', effective='Mar. 30, 1995, or earlier by regulation')

P = '103-358'
s.substitute(P, '§2(b)(4)', ('e', '3'), '(42 U.S.C. 659).',
             '(42 U.S.C. 659) or relating to the enforcement of a judgment for physically, sexually, or emotionally abusing a child as provided under section 8467(a).')
s.log[-1]['desc'] = 'in (e)(3), struck the period at the end of the first sentence and inserted "or relating to the enforcement of a judgment for physically, sexually, or emotionally abusing a child as provided under section 8467(a)."'
R.snap(P, '1994-10-14', '108 Stat. 3421',
       note='§3 (5 U.S.C. 8345 note): applies to any decree, order, or other legal process, or notice of agreement, received on or after Oct. 14, 1994.')

P = '111-31'
s.substitute(P, '§108', ('e', '3'),
             'or relating to the enforcement of a judgment for physically, sexually, or emotionally abusing a child as provided under section 8467(a)',
             'the enforcement of an order for restitution under section 3663A of title 18, forfeiture under section 8432(g)(5) of this title, or an obligation of the Executive Director to make a payment to another person under section 8467 of this title',
             note='The law quotes the text to be struck as "a judgment for the physically, sexually, …", but the section reads "a judgment for physically, sexually, …". Executed, as the Code does, to reflect the probable intent of Congress')
R.snap(P, '2009-06-22', '123 Stat. 1856')

P = '112-267'
s.substitute(P, '§1(1)', ('e', '3'), '659)', '659),')
s.substitute(P, '§1(2)', ('e', '3'), 'under section 8467 of this title.', 'under section 8467 of this title, and shall be subject to a Federal tax levy under section 6331 of the Internal Revenue Code of 1986.')
s.log[-1]['desc'] = 'in (e)(3), first sentence, struck the period at the end and inserted ", and shall be subject to a Federal tax levy under section 6331 of the Internal Revenue Code of 1986."'
R.snap(P, '2013-01-14', '126 Stat. 2440')

P = '115-397'
s.insert(P, '§111(b)', ('e', '3'), 'an obligation of the Executive Director to make a transfer under section 415(d)(3) of the Congressional Accountability Act of 1995 (2 U.S.C. 1415(d)(3)), ', before='or an obligation')
R.snap(P, '2018-12-21', '132 Stat. 5311', note='§111(c) (2 U.S.C. 1415 note): applies to claims made on or after Dec. 21, 2018.')
R.write()
