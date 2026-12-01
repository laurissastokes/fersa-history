"""Render a section from the OLRC USLM XML into one-line-per-paragraph text,
combining designations the way the printed Code does ("(b)(1)(A)(i) The ...")."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import ROOT, DATA, SECTIONS, CACHE, TOOLS
import re, sys, json
import xml.etree.ElementTree as ET

NS = {'u': 'http://xml.house.gov/schemas/uslm/1.0'}
U = '{http://xml.house.gov/schemas/uslm/1.0}'
LEVELS = {U + t for t in ('subsection', 'paragraph', 'subparagraph', 'clause', 'subclause', 'item', 'subitem')}


def itxt(el):
    """itertext that skips footnote references and footnote bodies."""
    if el.tag in (U + 'ref',) and 'footnoteRef' in (el.get('class') or ''):
        yield el.tail or ''; return
    if el.tag.endswith('}sup') or el.tag == 'sup':
        yield el.tail or ''; return
    if el.tag == U + 'note' and el.get('type') == 'footnote':
        yield el.tail or ''; return
    if el.text: yield el.text
    for c in el:
        yield from itxt(c)
    if el.tail: yield el.tail


def txt(el):
    s = ''.join(itxt(el)) if False else _inner(el)
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', s).strip()


def _inner(el):
    parts = [el.text or '']
    for c in el:
        parts.append(''.join(itxt(c)))
    return ''.join(parts)


def render(sec):
    lines = []
    num = sec.find('u:num', NS); head = sec.find('u:heading', NS)
    lines.append(f"§ {num.get('value')}. {txt(head)}" if num is not None else '')

    def walk(el, pending):
        num = el.find('u:num', NS)
        raw = re.sub(r'\s+', ' ', num.text or '') if num is not None else ''
        des = pending + (raw.rstrip() if pending else raw.strip())
        hd = el.find('u:heading', NS)
        if hd is not None and txt(hd):
            des = des + ' ' + txt(hd)
        kids = list(el)
        first_text_done = False
        for k in kids:
            if k.tag == U + 'num' or k.tag == U + 'heading':
                continue
            if k.tag in (U + 'chapeau', U + 'content', U + 'continuation', U + 'p'):
                if k.tag == U + 'content' and k.find('.//u:table', NS) is not None or k.find('.//{http://www.w3.org/1999/xhtml}table') is not None:
                    # paragraph text before table, then rows
                    tb = k.find('.//{http://www.w3.org/1999/xhtml}table')
                    pre = ''.join(k.itertext()).split(''.join(tb.itertext()))[0] if tb is not None else txt(k)
                    pre = re.sub(r'\s+', ' ', pre).strip()
                    if pre:
                        lines.append((des + ' ' if not first_text_done else '') + pre); first_text_done = True; des = ''
                    if tb is not None:
                        rows = tb.findall('.//{http://www.w3.org/1999/xhtml}tr')
                        for r in rows:
                            cells = [re.sub(r'\s+', ' ', ' '.join(x.strip() for x in itxt(c) if x.strip())).strip() for c in r]
                            lines.append('[table] ' + ' | '.join(c for c in cells if c))
                    continue
                t = txt(k)
                if not first_text_done and k.tag != U + 'continuation':
                    lines.append((des + ('' if des.endswith('—') else ' ') + t).strip()); first_text_done = True; des = ''
                else:
                    lines.append(t)
            elif k.tag in LEVELS:
                if not first_text_done:
                    walk(k, des); first_text_done = True; des = ''
                else:
                    walk(k, '')
    for k in sec:
        if k.tag in LEVELS:
            walk(k, '')
        elif k.tag in (U + 'content', U + 'chapeau'):
            lines.append(txt(k))
    return lines


def section(xml_path, num):
    tree = ET.parse(xml_path)
    for sec in tree.getroot().iter(U + 'section'):
        if sec.get('identifier') == f'/us/usc/t5/s{num}':
            return render(sec)


if __name__ == '__main__':
    print('\n'.join(section(sys.argv[1], sys.argv[2])))
