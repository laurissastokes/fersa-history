import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
R = Rebuild('8440', cite='100 Stat. 557'); s = R.s

P = '100-202'
s.strike(P, '§101(m) [title VI, §624(b)(1)]', ('a', '3'), 'the provisions of subsection (b) and ')
s.replace_span(P, '§101(m) [title VI, §624(b)(2)]', ('b',), [
    "(b) Nondiscrimination requirements.—Notwithstanding any other provision of law, the Thrift Savings Fund is not subject to the nondiscrimination requirements applicable to arrangements described in section 401(k) of title 26, United States Code, or to matching contributions (as described in section 401(m) of title 26, United States Code), so long as it meets the requirements of this section."],
    desc='struck subsec. (b) and substituted new text. The law gives the new text no designation and an all-capitals heading; shown as the Code prints it, as subsec. (b) with the heading in sentence case')
R.snap(P, '1987-12-22', '101 Stat. 1329-390, 1329-430')

P = '100-647'
s._rec(P, '§1011A(m)(2)', 'directed inserting ", 401(k)(4)(B) of such Code," after "subsection (b)" in (a)(3); not executed, because Pub. L. 100-202 had already struck "subsection (b)" (the Code notes the same)', 'not-executed')
R.snap(P, '1988-11-10', '102 Stat. 3483', effective='as if included in the Tax Reform Act of 1986')

P = '102-378'
s.insert(P, '§2(69)', ('a', '3'), 'section 401(k)(4)(B) of such Code and ', after='subject to ')
R.snap(P, '1992-10-02', '106 Stat. 1355', effective='Nov. 10, 1988 (retroactive)')

P = '103-353'
s.substitute(P, '§5(e)(5)(A)', ('a',), 'Internal Revenue Code of 1954', 'Internal Revenue Code of 1986')
s.substitute(P, '§5(e)(5)(B)', ('c',), 'Internal Revenue Code of 1954', 'Internal Revenue Code of 1986')
R.snap(P, '1994-10-13', '108 Stat. 3174')
R.write()
