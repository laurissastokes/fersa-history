"""Clean a pdftotext -layout dump of a 1985-86 printed bill into paragraphs.
Strips line numbers, running heads and page numbers; joins wrapped lines and hyphenation.
A new paragraph starts where the text after the line number is indented 3+ spaces."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import re, sys, json

HEAD = re.compile(r'^\s*(•\s*)?(S|HR|H\.R\.)\s*\d+\s+[A-Z]{2,3}\s*$|^\s*\d{1,3}\s*$|^\s*[^\w"(§]{0,6}\s*$')
LINE = re.compile(r'^\s{0,6}(\d{1,2})(\s+)(.*)$')


def paragraphs(text):
    paras = []
    for raw in text.split('\n'):
        if not raw.strip() or HEAD.match(raw):
            continue
        m = LINE.match(raw)
        if not m:
            continue                      # cover-page matter, margin junk
        body = m.group(3).rstrip()
        indent = len(m.group(2))
        st = body.strip()
        starts = re.match(r'^["“\'`]?\s*(\([a-zA-Z0-9]{1,5}\)|§|SUBCHAPTER|CHAPTER|SEC\.|TITLE|PART)', st)
        newp = re.match(r'^["“”]', st) or re.match(r'^(SEC\.|TITLE|SUBCHAPTER)', st)
        if newp or not paras:
            paras.append(body.strip())
        else:
            prev = paras[-1]
            if prev.endswith('-') and not re.search(r'(long|self|non|co|lump|full|part)-$', prev):
                paras[-1] = prev[:-1] + body.strip()
            elif prev.endswith('—'):
                paras[-1] = prev + body.strip()
            else:
                paras[-1] = prev + ' ' + body.strip()
    out = []
    for p in paras:
        p = re.sub(r'\s+', ' ', p)
        p = re.sub(r"(?<![\w])'([^'\n]+?)'(?![\w])", r'"\1"', p)
        p = re.sub(r'\((\w)X(\w)\)', r'(\1)(\2)', p)
        out.append(p)
    return out


def sections(paras):
    """Split into {'8401': [heading, lines...]} keyed by section number; non-section paras dropped."""
    secs, cur = {}, None
    for p in paras:
        m = re.match(r'^"?\s*§\s*(\d{4}[a-z]?)\.\s*(.*)$', p)
        if m:
            cur = m.group(1); secs.setdefault(cur, []).append('§ %s. %s' % (cur, m.group(2).strip()))
            continue
        if re.match(r'^"?(SUBCHAPTER|CHAPTER|TITLE|SEC\. )', p) or re.match(r'^SEC\.', p):
            cur = None
            continue
        if cur:
            secs[cur].append(p.lstrip('"'))
    return secs


if __name__ == '__main__':
    t = open(sys.argv[1]).read()
    s = sections(paragraphs(t))
    json.dump(s, open(sys.argv[2], 'w'), indent=0, ensure_ascii=False)
    print(len(s), 'sections:', ' '.join(sorted(s)))
