#!/usr/bin/env python3
"""Build index.html from slides.json; no network or third-party Python dependencies.

Rebuild: python3 build.py
Present: python3 -m http.server 8765 --bind 127.0.0.1
Open http://127.0.0.1:8765. Arrow keys navigate; S opens speaker notes;
O opens overview; F toggles fullscreen; ? opens Reveal's keyboard help.
The main deck also opens directly as index.html. Speaker view needs HTTP.
Edit slides.json for content, comparison.json for the project comparison,
and theme.css for layout. Rebuild after content changes.
"""
import html
import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def esc(value):
    return html.escape(str(value), quote=True)

def paragraph(value, cls=''):
    return f'<p class="{cls}">{esc(value)}</p>' if value else ''

def listing(values):
    return '<ul>' + ''.join(f'<li>{esc(v)}</li>' for v in values) + '</ul>' if values else ''

def cards(values):
    return '<div class="cards">' + ''.join(f'<article><h3>{esc(v["title"])}</h3><p>{esc(v["text"])}</p></article>' for v in values) + '</div>'

def frag(i, reveal):
    # With "reveal" the first item is on screen on arrival and each later one appears on a click.
    return ' class="fragment"' if reveal and i > 1 else ''

def steps(values, kind, reveal=False):
    return f'<ol class="{kind}">' + ''.join(f'<li{frag(i, reveal)}><span class="step-index">{i:02}</span><h3>{esc(v["title"])}</h3><p>{esc(v["text"])}</p></li>' for i,v in enumerate(values,1)) + '</ol>'


def image_aspect(path):
    """Width/height of a JPEG or PNG without Pillow (tall memes get a side layout)."""
    data = path.read_bytes()
    if data[:8] == b'\x89PNG\r\n\x1a\n':
        w, h = struct.unpack('>II', data[16:24]); return w / h
    i = 2
    while i < len(data):
        if data[i] != 0xFF: i += 1; continue
        marker = data[i+1]; i += 2
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7: continue
        size = struct.unpack('>H', data[i:i+2])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack('>HH', data[i+3:i+7]); return w / h
        i += size
    return 1.0

# Panel index shown at each overlay position on the template (positions live in theme.css)
OVERLAY_ORDER = {'drake': [0, 1], 'galaxy-brain': [0, 1, 2, 3], 'distracted-boyfriend': [2, 0, 1], 'anakin-padme': [0, 1, 2], 'is-this-a-pigeon': [0, 1, 2], 'two-buttons': [0, 1], 'doge': [0, 1, 2, 3, 4], 'first-time': [0, 1], 'friendship-ended': [0, 1, 2, 3]}

slides = json.loads((ROOT / 'slides.json').read_text())
main_count = len(slides)
sections = []
for index, slide in enumerate(slides,1):
    kind = slide['type']
    title = f'<h1>{esc(slide["title"])}</h1>' if kind in ('title','closing','statement') else f'<h2>{esc(slide["title"])}</h2>'
    head = f'<div class="kicker">{esc(slide.get("kicker", ""))}</div>{title}'
    lead = paragraph(slide.get('lead'), 'lead')
    body = listing(slide.get('bullets'))
    if kind == 'about':
        if slide.get('terminal'):
            def term_line(l):
                if l == '$': return '<span class="ps">$</span><span class="cursor">█</span>'
                return f'<span class="ps">$</span>{esc(l[2:])}' if l.startswith('$ ') else esc(l)
            groups = ['\n'.join(term_line(l) for l in g.split('\n')) for g in slide['terminal']]
            # first command is on screen on arrival; each later one appears on a click
            body += '<pre class="terminal"><code>' + groups[0] + ''.join(f'\n<span class="fragment">{g}</span>' for g in groups[1:]) + '</code></pre>'
        body = f'<div class="about-copy">{head}{lead}{body}</div><figure class="portrait"><img src="assets/portrait.webp" alt="Portrait supplied by calimsha, wearing cat ears"></figure>'
        head = lead = ''
    elif kind in ('title','closing'):
        head = '<div class="brand"><img src="assets/calimsec.svg" alt="Calimsec logo">calimsec</div>' + head
        body = ('<div class="contact">'
                '<span class="handle"><img src="assets/icons/discord.svg" alt="Discord"><img src="assets/icons/twitter.svg" alt="Twitter"><img src="assets/icons/github.svg" alt="GitHub"><strong>calimsha</strong></span>'
                '<a class="handle" href="https://calimsec.com"><img src="assets/calimsec.svg" alt="Calimsec">calimsec.com</a>'
                '</div>')
    elif kind == 'cards':
        body += cards(slide.get('cards', []))
    elif kind in ('timeline','diagram'):
        body += steps(slide.get('steps', []), kind, slide.get('reveal'))
    elif kind == 'code':
        body = f'<pre><code>{esc(slide.get("code", ""))}</code></pre>' + body
    elif kind == 'numbered':
        body = '<ol class="numbered">' + ''.join(f'<li{frag(i, slide.get("reveal"))}><span class="n">{i:02}</span><span>{esc(t)}</span></li>' for i, t in enumerate(slide.get('items', []), 1)) + '</ol>'
    elif kind == 'quote':
        body = '<div class="quotes">' + ''.join(f'<blockquote><p>“{esc(q["text"])}”</p><cite>{esc(q["by"])}</cite></blockquote>' for q in slide.get('quotes', [])) + '</div>' + body
    elif kind == 'meme':
        panels = slide.get('panels', [])
        stem = Path(slide['image']).stem
        if stem in OVERLAY_ORDER:
            logos = slide.get('logos', [])
            def overlay(n, i):
                if i < len(logos) and logos[i]:
                    return f'<span class="ov ov-logo ov-{stem}-{n}" role="img" aria-label="{esc(panels[i])}"><img src="assets/logos/{esc(logos[i])}" alt=""></span>'
                return f'<span class="ov ov-{stem}-{n}">{esc(panels[i])}</span>'
            spans = ''.join(overlay(n, i) for n, i in enumerate(OVERLAY_ORDER[stem], 1) if i < len(panels))
        else:
            spans = ''.join(f'<span class="cap cap-{stem}-{n}">{esc(p)}</span>' for n, p in enumerate(panels, 1) if p)
        shape = 'wide' if image_aspect(ROOT / 'assets' / 'memes' / slide['image']) >= 1.2 else 'tall'
        body = f'<figure class="meme-image meme-{shape}"><div class="stack"><img src="assets/memes/{esc(slide["image"])}" alt="{esc(slide["title"])}">{spans}</div></figure>'
    elif kind == 'comparison':
        comparison = json.loads((ROOT / 'comparison.json').read_text())
        rows = comparison['rows']
        slide.setdefault('sources', comparison['sources'])
        body = '<table><thead><tr><th>Project</th><th>Layer</th><th>Who owns the loop?</th></tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{esc(c)}</td>' for c in row) + '</tr>' for row in rows) + '</tbody></table>' + paragraph('Their README, their words. I ran none of them.', 'caption')
    elif kind == 'table':
        cols = slide.get('columns', [])
        # "reveal": the first column is the row label, the next one is on screen on arrival, each later column appears on a click
        cell = lambda tag, j, c: f'<{tag}' + (f' class="fragment" data-fragment-index="{j - 1}"' if slide.get('reveal') and j > 1 else '') + f'>{esc(c)}</{tag}>'
        body = f'<table class="grid{" weak-last" if slide.get("weak_last") else ""}"><thead><tr>' + ''.join(cell('th', j, c) for j, c in enumerate(cols)) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(cell('td', j, c) for j, c in enumerate(row)) + '</tr>' for row in slide.get('rows', [])) + '</tbody></table>' + body
    elif kind == 'network':
        body = f'<figure class="architecture"><img src="assets/{esc(slide["image"])}" alt="{esc(slide.get("diagram_alt", slide["title"]))}"></figure>' + body
    elif kind == 'screenshot':
        body = f'<figure class="ui-capture"><img src="assets/{esc(slide["image"])}" alt="{esc(slide.get("alt", "MAGI console, identifying fields redacted"))}"></figure>' + body
    sources = slide.get('sources', [])
    notes = ''.join(f'<p>{esc(p)}</p>' for p in slide.get('notes','').split('\n\n'))
    if sources:
        notes += '<h3>Sources</h3><ul>' + ''.join(f'<li>{esc(s["label"])}' + (f' — {esc(s["url"])}' if s.get('url') else '') + '</li>' for s in sources) + '</ul>'
    notes += f'<p>Durée suggérée : {slide["minutes"]:g} min. Cumul : {sum(s["minutes"] for s in slides[:index]):g} min.</p>'
    sections.append(f'<section id="{esc(slide["id"])}" class="slide-{kind}" aria-label="{esc(slide["title"])}"><div class="slide-body">{head}{lead}{body}</div><footer><span></span><span>{index:02} / {main_count:02}</span></footer><aside class="notes">{notes}</aside></section>')

output = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>So Long, and Thanks for All the Refusals — calimsha</title>
<meta name="description" content="A 45-minute talk on building an AI pentest harness: skills, state, runtime ownership and lessons from real runs.">
<link rel="icon" href="assets/calimsec.svg">
<link rel="stylesheet" href="vendor/reveal.js/dist/reset.css">
<link rel="stylesheet" href="vendor/reveal.js/dist/reveal.css">
<link rel="stylesheet" href="theme.css">
</head><body><div class="reveal"><div class="slides">''' + '\n'.join(sections) + '''</div></div>
<script src="vendor/reveal.js/dist/reveal.js"></script>
<script src="vendor/reveal.js/plugin/notes/notes.js"></script>
<script>Reveal.initialize({width:1600,height:900,margin:0.035,hash:true,controls:true,progress:true,center:false,transition:'fade',transitionSpeed:'fast',backgroundTransition:'none',slideNumber:false,showNotes:false,disableLayout:false,plugins:[RevealNotes]});</script>
</body></html>'''
(ROOT / 'index.html').write_text(output)
print(f'Built {main_count} slides; {sum(s["minutes"] for s in slides):g} minutes including Q&A.')
