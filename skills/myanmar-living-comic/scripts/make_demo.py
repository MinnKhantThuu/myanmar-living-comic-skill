#!/usr/bin/env python3
"""Write an original three-paragraph Burmese EPUB for a local rehearsal."""
import argparse
import html
import zipfile
from pathlib import Path

TEXT = [
    'မိုးစက်သည် စာအုပ်ဆိုင်တံခါးကို ဖွင့်လိုက်သည်။ အပြင်မှာ မိုးဖွဲဖွဲ ရွာနေသည်။',
    '“ဒီနေ့ ဘာဖတ်ရမလဲ” ဟု မိုးစက်က ပြောလိုက်သည်။',
    'စားပွဲပေါ်က နာရီသည် တစ်ချက်မြည်လာသည်။ မိုးစက်က ပြုံးပြီး စာအုပ်တစ်အုပ်ကို ကောက်ယူလိုက်သည်။',
]


def write_demo(path):
    path = Path(path)
    if path.exists():
        raise FileExistsError('Refusing to overwrite ' + str(path))
    with zipfile.ZipFile(path, 'w') as z:
        z.writestr('mimetype', 'application/epub+zip')
        z.writestr('META-INF/container.xml', '<container xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="EPUB/book.opf"/></rootfiles></container>')
        z.writestr('EPUB/book.opf', '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="id">urn:myanmar-living-comic:demo</dc:identifier><dc:title>မိုးစက်၏ စာအုပ်ဆိုင်</dc:title><dc:creator>Myanmar Living Comic contributors</dc:creator><dc:language>my</dc:language></metadata><manifest><item id="story" href="story.xhtml" media-type="application/xhtml+xml"/></manifest><spine><itemref idref="story"/></spine></package>')
        z.writestr('EPUB/story.xhtml', '<html xmlns="http://www.w3.org/1999/xhtml"><head><title>မိုးစက်၏ စာအုပ်ဆိုင်</title></head><body>' + ''.join('<p>' + html.escape(x) + '</p>' for x in TEXT) + '</body></html>')
    return path


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('output')
    print(write_demo(p.parse_args().output))
