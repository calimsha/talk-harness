#!/usr/bin/env python3
"""Build the print pages for talk.pdf and talk-with-notes.pdf from slide captures and slides.json.

1. Serve the deck:  python3 -m http.server 8765 --bind 127.0.0.1   (in this directory; python3 build.py first)
2. Capture every slide into WORKDIR/shots/NN.jpg (NN = 01..68), 1600x900 CSS px at devicePixelRatio 2 (3200x1800 JPEG),
   with Reveal's controls, progress bar and transitions off:
   Reveal.configure({controls:false, progress:false, transition:'none', backgroundTransition:'none', hash:false});
   then Reveal.slide(i, 0, 99) (99 = every click reveal shown: slides 2, 5, 34, 62 and 66 build up on clicks) and a
   screenshot per slide, in the managed Chromium (a Tern picture-in-picture cannot set the viewport or print PDFs).
3. python3 export.py WORKDIR           (needs Pillow; writes talk.html, notes.html and small/ into WORKDIR)
4. Serve WORKDIR over HTTP and print each page with preferCSSPageSize: talk.html -> talk.pdf (1152x648 pt, one
   capture per page), notes.html -> talk-with-notes.pdf (A4 landscape: slide left, notes and sources right).
   notes.html shrinks the text of any page whose notes would overflow, so no note or source is clipped.
5. uv run --with python-pptx python export_pptx.py   for talk.pptx.
"""
import html
import json
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
work = Path(sys.argv[1]).resolve()
slides = json.loads((ROOT / 'slides.json').read_text())
esc = lambda v: html.escape(str(v), quote=True)

(work / 'small').mkdir(exist_ok=True)
for i in range(1, len(slides) + 1):
    Image.open(work / 'shots' / f'{i:02d}.jpg').convert('RGB').resize((1400, 788), Image.LANCZOS).save(
        work / 'small' / f'{i:02d}.jpg', quality=82, optimize=True)

pages = ''.join(f'<img src="shots/{i:02d}.jpg">' for i in range(1, len(slides) + 1))
(work / 'talk.html').write_text(f'''<!doctype html><meta charset=utf-8><title>talk</title><style>
@page{{size:1152pt 648pt;margin:0}}html,body{{margin:0;padding:0}}
img{{display:block;width:1152pt;height:648pt;break-after:page}}img:last-child{{break-after:auto}}
</style>{pages}''')

sections = []
for i, x in enumerate(slides, 1):
    notes = ''.join(f'<p>{esc(p)}</p>' for p in x.get('notes', '').split('\n\n'))
    if x.get('sources'):
        notes += '<p class="src-h">Sources</p>' + ''.join(
            f'<p class="src">{esc(s["label"])}' + (f' — {esc(s["url"])}' if s.get('url') else '') + '</p>' for s in x['sources'])
    sections.append(f'<section><img src="small/{i:02d}.jpg"><div class="t"><h1>{i:02d} · {esc(x["title"])}</h1>{notes}</div></section>')

FIT = '''<script>document.fonts.ready.then(()=>{document.querySelectorAll('section').forEach(sec=>{
const t=sec.querySelector('.t'),h=t.querySelector('h1'),limit=sec.clientHeight-46;let fs=15.3;
while(46+t.offsetHeight>limit&&fs>9){fs-=0.2;t.style.fontSize=fs+'px';t.style.lineHeight=fs*1.3725+'px';
h.style.fontSize=fs*1.1307+'px';h.style.lineHeight=fs*1.3725+'px';}
if(fs<15.3)sec.dataset.fs=fs.toFixed(1)})});</script>'''
(work / 'notes.html').write_text(f'''<!doctype html><meta charset=utf-8><title>notes</title><style>
@page{{size:A4 landscape;margin:0}}html,body{{margin:0;padding:0}}
body{{font-family:Helvetica,Arial,sans-serif;font-size:15.3px;line-height:21px;color:#000}}
section{{box-sizing:border-box;width:297mm;height:209.5mm;padding:46px;display:grid;grid-template-columns:517px 485px;column-gap:28px;align-content:start;align-items:start;break-after:page;overflow:hidden}}
section:last-child{{break-after:auto}}
img{{width:517px;height:291px;border-radius:2px;display:block}}
h1{{font-size:17.3px;margin:0 0 8px;line-height:21px}}p{{margin:0 0 8px}}
</style>{''.join(sections)}{FIT}''')
print(f'wrote talk.html and notes.html for {len(slides)} slides in {work}')
