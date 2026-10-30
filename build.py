#!/usr/bin/env python3
"""Build index.html from slides.json; no network or third-party Python dependencies.

Rebuild: python3 build.py
Present: python3 -m http.server 8765 --bind 127.0.0.1
Open http://127.0.0.1:8765. Arrow keys navigate; S opens speaker notes;
O opens overview; F toggles fullscreen; ? opens Reveal's keyboard help.
The main deck also opens directly as index.html. Speaker view needs HTTP.
Reference slides follow Q&A; the closing slide links to the appendix.
Edit slides.json for content, comparison.json for the project comparison,
and theme.css for layout. Rebuild after content changes.
"""
import html
import json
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

def steps(values, kind):
    return f'<ol class="{kind}">' + ''.join(f'<li><span class="step-index">{i:02}</span><h3>{esc(v["title"])}</h3><p>{esc(v["text"])}</p></li>' for i,v in enumerate(values,1)) + '</ol>'

# Panel index shown at each overlay position on the template (positions live in theme.css)
OVERLAY_ORDER = {'drake': [0, 1], 'galaxy-brain': [0, 1, 2, 3], 'distracted-boyfriend': [2, 0, 1]}

slides = json.loads((ROOT / 'slides.json').read_text())
main_count = sum(not slide.get('appendix') for slide in slides)
appendix_count = len(slides) - main_count
appendix_first = next((slide['id'] for slide in slides if slide.get('appendix')), None)
appendix_index = 0
sections = []
for index, slide in enumerate(slides,1):
    kind = slide['type']
    title = f'<h1>{esc(slide["title"])}</h1>' if kind in ('title','closing','statement') else f'<h2>{esc(slide["title"])}</h2>'
    head = f'<div class="kicker">{esc(slide.get("kicker", ""))}</div>{title}'
    lead = paragraph(slide.get('lead'), 'lead')
    body = listing(slide.get('bullets'))
    if kind == 'about':
        body = f'<div class="about-copy">{head}{lead}{body}</div><figure class="portrait"><img src="assets/portrait.webp" alt="Portrait supplied by calimsha, wearing cat ears"><figcaption>calimsha</figcaption></figure>'
        head = lead = ''
    elif kind in ('title','closing'):
        head = '<div class="brand"><img src="assets/calimsec.svg" alt="Calimsec logo">calimsec</div>' + head
        body = '<div class="contact"><strong>calimsha</strong><span>Discord · Twitter · GitHub</span><a href="https://calimsec.com">calimsec.com</a></div>'
        if kind == 'closing' and appendix_first:
            body += f'<a class="appendix-link" href="#/{esc(appendix_first)}">Technical appendix →</a>'
    elif kind == 'cards':
        body += cards(slide.get('cards', []))
    elif kind in ('timeline','diagram'):
        body += steps(slide.get('steps', []), kind)
    elif kind == 'code':
        body = f'<pre><code>{esc(slide.get("code", ""))}</code></pre>' + body
    elif kind == 'quote':
        body = '<div class="quotes">' + ''.join(f'<blockquote><p>“{esc(q["text"])}”</p><cite>{esc(q["by"])}</cite></blockquote>' for q in slide.get('quotes', [])) + '</div>' + body
    elif kind == 'meme':
        panels = slide.get('panels', [])
        fmt = esc(slide.get('format', 'drake'))
        if slide.get('image'):
            stem = Path(slide['image']).stem
            if stem in OVERLAY_ORDER:
                order = OVERLAY_ORDER[stem]
                spans = ''.join(f'<span class="ov ov-{stem}-{n}">{esc(panels[i])}</span>' for n, i in enumerate(order, 1) if i < len(panels))
                body = f'<figure class="meme-image"><div class="stack"><img src="assets/memes/{esc(slide["image"])}" alt="{esc(slide["title"])}">{spans}</div></figure>'
            else:
                top, bottom = (panels + ['', ''])[:2]
                body = f'<figure class="meme-image"><img src="assets/memes/{esc(slide["image"])}" alt="{esc(slide["title"])}"><figcaption><span>{esc(top)}</span><span>{esc(bottom)}</span></figcaption></figure>'
        else:
            body = f'<div class="meme meme-{fmt}">' + ''.join(f'<div class="panel panel-{i}"><span>{esc(p)}</span></div>' for i, p in enumerate(panels, 1)) + '</div>'
    elif kind == 'comparison':
        comparison = json.loads((ROOT / 'comparison.json').read_text())
        rows = comparison['rows']
        slide.setdefault('sources', comparison['sources'])
        body = '<table><thead><tr><th>Project</th><th>Layer</th><th>Who owns the loop?</th></tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{esc(c)}</td>' for c in row) + '</tr>' for row in rows) + '</tbody></table>' + paragraph('Source descriptions, not a hands-on evaluation or performance ranking.', 'caption')
    elif kind == 'table':
        cols = slide.get('columns', [])
        body = '<table class="grid"><thead><tr>' + ''.join(f'<th>{esc(c)}</th>' for c in cols) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{esc(c)}</td>' for c in row) + '</tr>' for row in slide.get('rows', [])) + '</tbody></table>' + body
    elif kind == 'network':
        body = f'<figure class="architecture"><img src="assets/{esc(slide["image"])}" alt="{esc(slide.get("diagram_alt", slide["title"]))}"></figure>' + body
    elif kind == 'screenshot':
        body = '<figure class="ui-capture"><img src="assets/magi-console.png" alt="Actual MAGI archived Findings view with identifying fields redacted"><figcaption>Archived run · read-only view · identifying fields redacted in the captured image</figcaption></figure>' + body
    sources = slide.get('sources', [])
    source_labels = []
    for source in sources[:2]:
        label = source['label']
        source_labels.append(label if len(label) <= 72 else label[:69].rstrip() + '…')
    foot = ' · '.join(esc(label) for label in source_labels)
    notes = ''.join(f'<p>{esc(p)}</p>' for p in slide.get('notes','').split('\n\n'))
    if sources:
        notes += '<h3>Sources / provenance</h3><ul>' + ''.join(f'<li>{esc(s["label"])} — {esc(s.get("url",""))}</li>' for s in sources) + '</ul>'
    notes += f'<p>Suggested time: {slide["minutes"]:g} min. Cumulative: {sum(s["minutes"] for s in slides[:index]):g} min.</p>'
    if slide.get('appendix'):
        appendix_index += 1
        number = f'A{appendix_index:02} / {appendix_count:02}'
        foot = f'<a href="#/questions">← Back to Q&amp;A</a> · ' + foot
    else:
        number = f'{index:02} / {main_count:02}'
    classes = f'slide-{kind}' + (' appendix' if slide.get('appendix') else '')
    sections.append(f'<section id="{esc(slide["id"])}" class="{classes}" aria-label="{esc(slide["title"])}"><div class="slide-body">{head}{lead}{body}</div><footer><span>{foot}</span><span>{number}</span></footer><aside class="notes">{notes}</aside></section>')

output = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>I panicked. Then I built a pentest harness. — calimsha</title>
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
print(f'Built {main_count} main slides + {appendix_count} reference slides; {sum(s["minutes"] for s in slides):g} minutes including Q&A.')
