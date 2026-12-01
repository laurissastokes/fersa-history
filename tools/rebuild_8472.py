import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rebuild_common import Rebuild
R = Rebuild('8472', first_law='99-335', date='1986-06-06', effective='1987-01-01', cite='100 Stat. 578'); s = R.s
P = '99-509'
s.add_end(P, '§6001(e)', ["(i) The Board shall prepare and submit to the President, and, at the same time, to the appropriate committees of Congress, an annual budget of the expenses and other items relating to the Board which shall be included as a separate item in the budget required to be transmitted to the Congress under section 1105 of title 31.",
    "(j) The Board may submit to the President, and, at the same time, shall submit to each House of the Congress, any legislative recommendations of the Board relating to any of its functions under this title or any other provision of law."], desc='added subsecs. (i) and (j)')
R.snap(P, '1986-10-21', '100 Stat. 1931', effective='Jan. 1, 1987')
P = '113-255'
s.substitute(P, '§2(c)', ('g', '2'), 'required by section 8438 of this title to be invested in securities of the Government', 'under section 8438(c)(2)(B)')
R.snap(P, '2014-12-18', '128 Stat. 2920', effective='when the Executive Director issues guidance under § 2(d) of Pub. L. 113-255')
R.write()
