"""Where things live. Everything is relative to the repository, so the tools run from any checkout."""
import os
TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
DATA = os.path.join(ROOT, 'data')
SECTIONS = os.path.join(DATA, 'sections')   # data/sections/<section>/
CACHE = os.path.join(ROOT, '.cache')        # downloads and zip extracts; not committed (see .gitignore)
