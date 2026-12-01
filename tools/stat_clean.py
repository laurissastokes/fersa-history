"""Turn pdftotext -layout output of a Statutes at Large section into one line per provision.
usage: stat_clean(text_lines, flush_starts=()) -> list of lines. Quotes ' ' become " "; apostrophes kept."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import re

MARGIN = re.compile(r'(?<=\S)\s{3,}(\d+ ?[Uu][Ss][CcEe]\S* .*|[A-Z][a-z]+\.|[a-z]+\.|Post, p\. \d+\.?|Ante, p\. \d+\.?)$')


def stat_clean(lines, flush_starts=()):
    out = []
    for ln in lines:
        if re.search(r'PUBLIC LAW \d+-\d+|\d+ STAT\. \d+', ln) or not ln.strip():
            continue
        ln = MARGIN.sub('', ln.rstrip())
        ln = re.sub(r'^\s*(\d+ ?[Uu][Ss][CcEe] \S+( note)?\.?|[A-Za-z][a-z]+\.)\s{2,}', '', ln)
        ln = re.sub(r'\s{2,}\d+ ?[Uu][Ss][CcEe] \d+[a-z]?( note)?\.\s{2,}', ' ', ln)
        ln = re.sub(r'(?<=\S)\s+\d+ ?[Uu][Ss][CcEe] \d+[a-z]?( note)?\.?$', '', ln)
        ln = ln.strip()
        if not ln:
            continue
        new = ln.startswith('"') or ln.startswith('“') or any(ln.startswith(f) for f in flush_starts)
        if new or not out:
            out.append(ln.lstrip('"“'))
        elif out[-1].endswith('-') and not re.search(r'(long|self|non|co)-$', out[-1]):
            out[-1] = out[-1][:-1] + ln
        elif out[-1].endswith('—'):
            out[-1] += ln
        else:
            out[-1] += ' ' + ln
    txt = '\n'.join(out)
    txt = re.sub(r"(?<![\w])'([^'\n]+?)'(?![\w])", r'"\1"', txt)
    txt = re.sub(r'(\d),(\d{4})', r'\1, \2', txt)
    txt = re.sub(r'\((\w)X(\w)\)', r'(\1)(\2)', txt)
    return [re.sub(r' {2,}', ' ', l).rstrip() for l in txt.split('\n')]
