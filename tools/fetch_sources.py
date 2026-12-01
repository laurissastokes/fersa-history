"""Download the official copies the tools read into .cache/ (git ignores it).

  python tools/fetch_sources.py                 public-law text and current title 5, needed by some rebuild scripts
  python tools/fetch_sources.py --editions 8432 annual U.S. Code editions of a section, needed by compare_editions.py

Sources: govinfo.gov (public laws; annual Code editions) and uscode.house.gov (current title 5)."""
import os, sys, urllib.request, urllib.error, zipfile, io, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import CACHE
GOV = os.path.join(CACHE, 'dl', 'gov'); USC = os.path.join(CACHE, 'dl', 'uscode'); ANN = os.path.join(CACHE, 'dl', 'uscode_annual')
for d in (GOV, USC, ANN):
    os.makedirs(d, exist_ok=True)


def get(url, out):
    if os.path.exists(out):
        return True
    try:
        data = urllib.request.urlopen(url, timeout=60).read()
    except urllib.error.HTTPError as e:
        print('  not available:', url, e.code); return False
    open(out, 'wb').write(data); print('  got', os.path.relpath(out, CACHE)); return True


if '--editions' in sys.argv:
    sec = sys.argv[sys.argv.index('--editions') + 1]
    for year in range(1994, datetime.date.today().year + 1):
        get(f'https://www.govinfo.gov/link/uscode/5/{sec}?year={year}&link-type=html', os.path.join(ANN, f's{sec}_{year}.htm'))
    print(f'then: python tools/compare_editions.py data/sections/{sec}/versions.json ".cache/dl/uscode_annual/s{sec}_*.htm" data/sections/{sec}/editions_cmp.json')
    sys.exit()

PLAWS = ['106publ168', '110publ161', '112publ96', '113publ67', '114publ92']   # public laws whose GPO text a rebuild script reads
for p in PLAWS:
    get(f'https://www.govinfo.gov/content/pkg/PLAW-{p}/html/PLAW-{p}.htm', os.path.join(GOV, f'plaw_{p}.htm'))
xml = os.path.join(USC, 'usc05.xml')
if not os.path.exists(xml):
    # Set USC05_ZIP to the newest title 5 XML zip listed at https://uscode.house.gov/download/download.shtml
    url = os.environ.get('USC05_ZIP')
    if not url:
        print('Current title 5: set USC05_ZIP to the title 5 XML zip link from https://uscode.house.gov/download/download.shtml and run again.')
    else:
        z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(url).read()))
        open(xml, 'wb').write(z.read([n for n in z.namelist() if n.endswith('.xml')][0])); print('  got dl/uscode/usc05.xml')
print('done')
