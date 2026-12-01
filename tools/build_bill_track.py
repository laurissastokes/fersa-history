"""Build s{sec}/bill.json: the 1985-86 bill versions of each enacted section (unit = enacted section).
Each version lists the bill sections it draws on; lines are cleaned OCR text."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import json, sys, os
B = DATA + '/bills/'
SRC = {
 's1527_is':  dict(label='S. 1527, as introduced', date='1985-07-30', file='Part 1 › Bills › S 1527, 99th Cong., 1st Sess. (July 30 (legislative day, July 16), 1985).pdf', chamber='Senate'),
 's1527_rs':  dict(label='S. 1527, as reported (S. Rept. 99-166)', date='1985-10-30', file='Part 1 › Bills › S 1527 [Report No. 99-166], 99th Cong., 1st Sess. (Oct. 30 (legislative day, Oct. 28), 1985).pdf', chamber='Senate',
                   note='Reported with an amendment in the nature of a substitute. The struck-through original text matches the introduced bill (checked word by word, allowing for OCR noise in the struck type); the italic substitute is shown here.'),
 'hr3660_ih': dict(label='H.R. 3660, as introduced', date='1985-10-31', file='Part 1 › Bills › HR 3660, 99th Cong., 1st Sess. (Oct. 31, 1985).pdf', chamber='House'),
 'hr2672_eas':dict(label='H.R. 2672, Senate amendment', date='1985-11-14', file='Part 1 › Bills › HR 2672, 99th Cong. 1st Sess. (Nov. 14 (legislative day, Nov. 12), 1985).pdf', chamber='Senate',
                   note='The Senate passed H.R. 2672 with an amendment replacing its text with the Senate retirement bill. H.R. 2672 itself began as an unrelated House bill (Rep. Guarini, introduced June 5, 1985; passed the House July 8, 1985) to rename the New York International and Bulk Mail Center in Jersey City as the "New Jersey International and Bulk Mail Center" and to dedicate "Michael McDermott Place". A similar naming bill, H.R. 593, had passed the House in the 98th Congress (June 6, 1983). Both are in Part 1 › Bills; the June 5, 1985 file is labeled "HR 2762" but the bill printed is H.R. 2672.'),
}
SEN = lambda is_, rs: {'s1527_is': is_, 's1527_rs': rs, 'hr2672_eas': rs}
MAP = {
 '8351': {'hr3660_ih': ['8431'], '_note': 'Neither bill had a separate CSRS section. The House bill let CSRS employees join the TSP through its subchapter definitions (§ 8431); the conference agreement put CSRS participation in a new § 8351.'},
 '8401': dict(SEN(['8401'], ['8401']), hr3660_ih=['8401']),
 '8402': dict(SEN(['8402'], ['8402']), hr3660_ih=['8402']),
 '8432': dict(SEN(['8421', '8422'], ['8421', '8422']), hr3660_ih=['8432']),
 '8433': dict(SEN(['8423'], ['8423']), hr3660_ih=['8433']),
 '8434': dict(SEN(['8424'], ['8424']), hr3660_ih=['8433']),
 '8435': dict(SEN(['8423', '8433'], ['8423', '8433']), hr3660_ih=['8433']),
 '8436': dict(SEN(['8425'], ['8425'])),
 '8437': dict(SEN(['8426'], ['8426']), hr3660_ih=['8434']),
 '8438': dict(SEN(['8427'], ['8427']), hr3660_ih=['8436']),
 '8439': dict(SEN(['8428'], ['8428']), hr3660_ih=['8435', '8437']),
 '8440': dict(SEN(['8421'], ['8421']), hr3660_ih=['8432']),
 '8471': dict(hr3660_ih=['8471']),
 '8472': dict(SEN(['8491'], ['8491']), hr3660_ih=['8472']),
 '8473': dict(SEN(['8492'], ['8492', '8493']), hr3660_ih=['8473']),
 '8474': dict(SEN(['8493'], ['8494']), hr3660_ih=['8474']),
 '8475': dict(SEN(['8494'], ['8495']), hr3660_ih=['8475']),
 '8476': dict(SEN(['8495'], ['8496']), hr3660_ih=['8476']),
 '8477': dict(SEN(['8496'], ['8497']), hr3660_ih=['8477']),
 '8478': dict(SEN([], ['8498']), hr3660_ih=['8478']),
 '8479': dict(SEN([], ['8499']), hr3660_ih=['8479']),
}
import re
FIX = [(r'\b(subchapter|subchapters|chapter) (HI|IH|HE|BB)\b', r'\1 III'), (r'Hon\b', 'tion'), ('Dennitions', 'Definitions'), ('estabhshed', 'established'),
       ('SavingsFund', 'Savings Fund'), (r' (HI|IH|HE) of', ' III of')]
def fix(l):
    for a, b in FIX:
        l = re.sub(a, b, l)
    return l
TEXT = {k: {s: [fix(l) for l in L] for s, L in json.load(open(B + k + '.json')).items()} for k in SRC}
order = ['s1527_is', 's1527_rs', 'hr3660_ih', 'hr2672_eas']
for sec, m in MAP.items():
    out = {'note': m.get('_note'), 'versions': []}
    for k in order:
        secs = [x for x in m.get(k, []) if x in TEXT[k]]
        if not secs:
            continue
        lines = []
        for x in secs:
            lines += TEXT[k][x]
        out['versions'].append(dict(SRC[k], id=k, bill_secs=secs, lines=lines))
    # conference agreement = enacted text before the S. Con. Res. 142 correction
    v00 = open(f'{SECTIONS}/{sec}/text/v00_99-335.txt').read().rstrip('\n').split('\n')
    conf = list(v00)
    if sec == '8432':
        conf = [l for l in conf if not l.startswith('(4) Notwithstanding paragraph (2)(A), an employee or Member who is an employee or Member on January 1, 1987')]
    out['versions'].append(dict(id='conf', label='Conference agreement (H. Rept. 99-606)', date='1986-05-16', chamber='Conference', lines=conf,
        note='Shown as enacted, less the one change S. Con. Res. 142 made in enrollment.' if sec == '8432' else 'Same text as enacted (S. Con. Res. 142 made no change to this section).'))
    old = f'{SECTIONS}/{sec}/bill.json'
    if os.path.exists(old):   # keep joint-statement quotes attached earlier (see DECISIONS.md)
        prev = {v['id']: v for v in json.load(open(old))['versions']}
        for v in out['versions']:
            if prev.get(v['id'], {}).get('why'):
                v['why'] = prev[v['id']]['why']
    json.dump(out, open(old, 'w'), indent=1, ensure_ascii=False)
    print(sec, [(v['id'], v.get('bill_secs'), len(v['lines'])) for v in out['versions']])
