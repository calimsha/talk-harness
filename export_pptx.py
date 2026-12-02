#!/usr/bin/env python3
"""Build an editable talk.pptx from slides.json (native text, tables and shapes; images only for images).

Run:  uv run --with python-pptx python export_pptx.py
Needs assets/png/ (rasterised SVG logo, icons and architecture drawings); build_pngs() below lists them,
the browser helper in the omp session renders them. Fonts: Geist / Geist Mono if installed, else PowerPoint
substitutes; meme captions use Impact, Doge uses Comic Sans MS.
"""
import json, math, re
from pathlib import Path
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

ROOT = Path(__file__).resolve().parent
SLIDE_W, SLIDE_H = 1600, 900                      # design pixels; 1 px = 0.6 pt
PX = Emu(914400 * 13.3333 / SLIDE_W)              # EMU per design pixel
def px(v): return int(v * PX)
def pt(v): return Pt(v * 0.6)                     # px font size -> points

BG, FG, MUTED, BORDER, ACCENT, MINT, SURFACE, AMBER = (RGBColor.from_string(c) for c in
    ('111317', 'EEF0F3', 'AEB4BE', '272B32', '8AA9FF', '5FE3C4', '161A20', 'FFB86B'))
SANS, MONO, IMPACT, COMIC = 'Geist', 'Geist Mono', 'Impact', 'Comic Sans MS'
PAD_L, KICKER_Y, TITLE_Y, BODY_Y, CONTENT_W, FOOT_Y = 78, 64, 111, 277, 1444, 836

slides = json.loads((ROOT / 'slides.json').read_text())
comparison = json.loads((ROOT / 'comparison.json').read_text())
PNG = ROOT / 'assets' / 'png'

prs = Presentation()
prs.slide_width, prs.slide_height = px(SLIDE_W), px(SLIDE_H)
BLANK = prs.slide_layouts[6]

# ---------- primitives ----------
def rect(slide, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, lw=1):
    s = slide.shapes.add_shape(shape, px(x), px(y), px(w), px(h))
    s.shadow.inherit = False
    if fill is None: s.fill.background()
    else: s.fill.solid(); s.fill.fore_color.rgb = fill
    if line is None: s.line.fill.background()
    else: s.line.color.rgb = line; s.line.width = Pt(lw)
    return s

def text(slide, x, y, w, h, runs, size=34, color=FG, font=SANS, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, line_spacing=1.2, caps=False, spacing=None, outline=None, wrap=True):
    """runs: str, or list of paragraphs; a paragraph is str or list of (text, overrides) tuples."""
    tb = slide.shapes.add_textbox(px(x), px(y), px(w), px(h))
    tf = tb.text_frame; tf.word_wrap = wrap; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.line_spacing = line_spacing
        for seg in (para if isinstance(para, list) else [(para, {})]):
            t, o = seg if isinstance(seg, tuple) else (seg, {})
            r = p.add_run(); r.text = t
            f = r.font; f.name = o.get('font', font); f.size = pt(o.get('size', size)); f.bold = o.get('bold', bold)
            f.color.rgb = o.get('color', color)
            rpr = r._r.get_or_add_rPr()
            if caps or o.get('caps'): rpr.set('cap', 'all')
            sp = o.get('spacing', spacing)
            if sp is not None: rpr.set('spc', str(int(sp * 100)))
            ol = o.get('outline', outline)
            if ol:
                ln = etree.SubElement(rpr, qn('a:ln')); ln.set('w', str(int(ol[1] * 12700)))
                sf = etree.SubElement(ln, qn('a:solidFill')); c = etree.SubElement(sf, qn('a:srgbClr')); c.set('val', ol[0])
                rpr.insert(0, ln)  # ln must precede fill elements
    return tb

def picture(slide, path, x, y, w=None, h=None):
    kw = {}
    if w: kw['width'] = px(w)
    if h: kw['height'] = px(h)
    return slide.shapes.add_picture(str(path), px(x), px(y), **kw)

def image_size(path):
    from struct import unpack
    d = Path(path).read_bytes()
    if d[:8] == b'\x89PNG\r\n\x1a\n': return unpack('>II', d[16:24])
    i = 2
    while i < len(d):
        if d[i] != 0xFF: i += 1; continue
        m = d[i+1]; i += 2
        if m in (0xD8, 0x01) or 0xD0 <= m <= 0xD7: continue
        n = unpack('>H', d[i:i+2])[0]
        if m in (0xC0, 0xC1, 0xC2): h, w = unpack('>HH', d[i+3:i+7]); return w, h
        i += n
    return (1, 1)

def fit(path, max_w, max_h):
    w, h = image_size(path); s = min(max_w / w, max_h / h); return w * s, h * s

def lines_for(s, width_px, size_px, factor=0.5):
    return max(1, math.ceil(len(s) * size_px * factor / width_px))

# ---------- chrome ----------
def chrome(slide, index, kicker=None, title=None, title_size=70, title_w=1400):
    """Returns the y where the body may start: the shared grid line, or lower if the title needs three lines."""
    slide.background.fill.solid(); slide.background.fill.fore_color.rgb = BG
    rect(slide, PAD_L, 0, CONTENT_W * 0.55, 2, fill=MINT)
    if kicker: text(slide, PAD_L, KICKER_Y, 1300, 28, kicker, size=21, color=MINT, font=MONO, caps=True, spacing=2.5)
    if title: text(slide, PAD_L, TITLE_Y, title_w, 150, title, size=title_size, bold=True, line_spacing=1.07, spacing=-2.5)
    text(slide, SLIDE_W - PAD_L - 200, SLIDE_H - 44, 200, 24, f'{index:02} / {len(slides):02}', size=15, color=MUTED, font=MONO, align=PP_ALIGN.RIGHT)
    n = lines_for(title or '', title_w, title_size, 0.58)
    return max(BODY_Y, TITLE_Y + n * title_size * 1.22 + 22)

def lead_block(slide, s, y=BODY_Y, width=1220, size=35):
    y = max(y, s.get('_body_y', BODY_Y))
    if not s.get('lead'): return y
    n = sum(lines_for(part, width, size) for part in s['lead'].split('\n'))
    h = n * size * 1.35
    text(slide, PAD_L, y, width, h, s['lead'].split('\n'), size=size, color=MUTED, line_spacing=1.35)
    return y + h + 22

def bullets(slide, items, y, width=1310, size=34, x=PAD_L):
    for it in items:
        n = lines_for(it, width - 32, size); h = n * size * 1.32
        rect(slide, x, y + size * 0.55 - 4, 8, 8, fill=MINT, shape=MSO_SHAPE.OVAL)
        text(slide, x + 32, y, width - 32, h, it, size=size, line_spacing=1.32)
        y += h + 20
    return y

def cards(slide, items, y):
    n = len(items); cols = 2 if n == 4 else 3; gap = 22
    w = (CONTENT_W - gap * (cols - 1)) / cols; h = 230 if cols == 3 else 190
    for i, c in enumerate(items):
        cx = PAD_L + (i % cols) * (w + gap); cy = y + (i // cols) * (h + gap)
        rect(slide, cx, cy, w, h, fill=SURFACE, line=BORDER)
        rect(slide, cx, cy, w, 3, fill=MINT if i % 2 else ACCENT)
        text(slide, cx + 29, cy + 31, w - 58, 80, c['title'], size=33, bold=True, line_spacing=1.16, spacing=-1)
        tl = lines_for(c['title'], w - 58, 33)
        text(slide, cx + 29, cy + 31 + tl * 38 + 18, w - 58, h - 60 - tl * 38, c['text'], size=29, color=MUTED, line_spacing=1.38)

def steps(slide, items, y, kind):
    n = len(items); gap = 24 if kind == 'diagram' else 0
    w = (CONTENT_W - gap * (n - 1)) / n; h = 300
    if kind == 'timeline': rect(slide, PAD_L, y, CONTENT_W, 2, fill=ACCENT)
    for i, st in enumerate(items):
        cx = PAD_L + i * (w + gap)
        if kind == 'diagram':
            rect(slide, cx, y, w, h, fill=SURFACE, line=BORDER)
            if i < n - 1: text(slide, cx + w - 2, y + h / 2 - 20, gap + 4, 40, '→', size=28, color=MINT, align=PP_ALIGN.CENTER)
        else:
            if i < n - 1: rect(slide, cx + w - 1, y, 1, h, fill=BORDER)
        ix = cx + 24; iw = w - 48
        text(slide, ix, y + 28, iw, 26, f'{i+1:02}', size=21, color=MINT, font=MONO)
        text(slide, ix, y + 72, iw, 80, st['title'], size=30, bold=True, line_spacing=1.16, spacing=-1)
        tl = lines_for(st['title'], iw, 30)
        text(slide, ix, y + 72 + tl * 35 + 18, iw, h - 110 - tl * 35, st['text'], size=27, color=MUTED, line_spacing=1.38)

def code_block(slide, code, y):
    import textwrap
    lines = []
    for l in code.split('\n'):
        lines += textwrap.wrap(l, 92, subsequent_indent='    ', drop_whitespace=False) or ['']
    size = 25
    h = len(lines) * size * 1.45 + 60
    rect(slide, PAD_L, y, CONTENT_W, h, fill=SURFACE, line=BORDER)
    rect(slide, PAD_L, y, 4, h, fill=MINT)
    text(slide, PAD_L + 34, y + 30, CONTENT_W - 68, h - 60, lines, size=size, font=MONO, line_spacing=1.45, wrap=False)
    return y + h

def table(slide, cols, rows, y, tint=True, font_size=25):
    n_rows, n_cols = len(rows) + 1, len(cols)
    row_h = 72 if n_rows <= 6 else 62
    gt = slide.shapes.add_table(n_rows, n_cols, px(PAD_L), px(y), px(CONTENT_W), px(row_h * n_rows))
    tbl = gt.table
    tblPr = gt._element.graphic.graphicData.tbl.tblPr
    tblPr.set('firstRow', '0'); tblPr.set('bandRow', '0')
    style = tblPr.find(qn('a:tableStyleId'))
    if style is not None: tblPr.remove(style)
    widths = [0.21] + [(0.79 / (n_cols - 1))] * (n_cols - 1)
    for j, wf in enumerate(widths): tbl.columns[j].width = px(CONTENT_W * wf)
    tints = [FG, AMBER, ACCENT, MINT]
    for i in range(n_rows):
        tbl.rows[i].height = px(row_h)
        for j in range(n_cols):
            cell = tbl.cell(i, j); cell.fill.background()
            cell.margin_left = cell.margin_right = px(14); cell.margin_top = cell.margin_bottom = px(10)
            tf = cell.text_frame; tf.word_wrap = True
            val = cols[j] if i == 0 else rows[i - 1][j]
            p = tf.paragraphs[0]; r = p.add_run(); r.text = val
            if i == 0:
                r.font.name = MONO; r.font.size = pt(19); r.font.color.rgb = MINT; r._r.get_or_add_rPr().set('cap', 'all')
            else:
                last = i == n_rows - 1 and tint and rows[-1][0].lower().startswith(('weak', 'magi'))
                color = (MUTED if j else FG) if (rows[i-1][0] == 'Weak spot') else (tints[j] if (tint and j < 4) else (FG if j == 0 else MUTED))
                if rows[i-1][0] == 'MAGI': color = MINT
                r.font.name = SANS; r.font.size = pt(font_size); r.font.color.rgb = color; r.font.bold = (j == 0)
            # bottom border only
            tcPr = cell._tc.get_or_add_tcPr()
            for tag in ('a:lnL', 'a:lnR', 'a:lnT'):
                ln = etree.SubElement(tcPr, qn(tag)); ln.set('w', '0'); etree.SubElement(ln, qn('a:noFill'))
            lnB = etree.SubElement(tcPr, qn('a:lnB')); lnB.set('w', '9525')
            sf = etree.SubElement(lnB, qn('a:solidFill')); c = etree.SubElement(sf, qn('a:srgbClr')); c.set('val', '272B32')
    return y + row_h * n_rows

# ---------- meme overlays (fractions of the image box, mirrored from theme.css) ----------
OUTLINE = ('000000', 1.6)
def meme_caption(slide, ix, iy, iw, ih, stem, panels, logos=()):
    def cap(t, fx, fy, fw, fh, size=40, font=IMPACT, color=RGBColor(0xFF, 0xFF, 0xFF), align=PP_ALIGN.CENTER, caps=True, anchor=MSO_ANCHOR.TOP, outline=OUTLINE):
        text(slide, ix + iw * fx, iy + ih * fy, iw * fw, ih * fh, t, size=size, font=font, color=color, align=align, caps=caps, anchor=anchor, outline=outline, line_spacing=1.05)
    dark = RGBColor(0x10, 0x12, 0x15)
    if stem == 'drake':
        for k, fy in ((0, 0.0), (1, 0.5)):
            if k < len(panels): cap(panels[k], 0.51, fy, 0.46, 0.5, size=26, font=SANS, color=dark, align=PP_ALIGN.LEFT, caps=False, anchor=MSO_ANCHOR.MIDDLE, outline=None)
    elif stem == 'galaxy-brain':
        for k in range(min(4, len(panels))): cap(panels[k], 0.03, 0.25 * k, 0.40, 0.24, size=22, font=SANS, color=dark, align=PP_ALIGN.LEFT, caps=False, anchor=MSO_ANCHOR.MIDDLE, outline=None)
    elif stem == 'distracted-boyfriend':
        pos = [(0.33, 0.03), (0.44, 0.14), (0.68, 0.08)]  # new thing, me, current (panels: me, current, new)
        order = [2, 0, 1]
        for slot, k in enumerate(order):
            if k < len(panels): fx, fy = pos[slot]; cap(panels[k], fx, fy, 0.3, 0.2, size=28)
    elif stem == 'anakin-padme':
        for k, (fx, fy) in enumerate([(0.02, 0.38), (0.52, 0.38), (0.52, 0.88)]):
            if k < len(panels): cap(panels[k], fx, fy, 0.46, 0.12, size=24)
    elif stem == 'is-this-a-pigeon':
        if len(panels) > 0: cap(panels[0], 0.04, 0.60, 0.40, 0.14, size=26, align=PP_ALIGN.LEFT)
        if len(panels) > 1: cap(panels[1], 0.58, 0.12, 0.40, 0.14, size=26, align=PP_ALIGN.LEFT)
        if len(panels) > 2: cap(panels[2], 0.03, 0.88, 0.94, 0.1, size=36)
    elif stem == 'two-buttons':
        if len(panels) > 0: cap(panels[0], 0.09, 0.07, 0.32, 0.16, size=21)
        if len(panels) > 1: cap(panels[1], 0.50, 0.055, 0.34, 0.16, size=21)
    elif stem == 'first-time':
        if len(panels) > 0: cap(panels[0], 0.52, 0.04, 0.46, 0.12, size=26)
        if len(panels) > 1: cap(panels[1], 0.03, 0.54, 0.46, 0.12, size=26)
    elif stem == 'friendship-ended':
        for k, (fx, fy, fw, chip) in enumerate([(0.745, 0.02, 0.15, False), (0.415, 0.245, 0.13, True), (0.07, 0.575, 0.13, True), (0.80, 0.585, 0.13, True)]):
            if k < len(logos) and logos[k]:
                d = iw * fw
                if chip:
                    c = rect(slide, ix + iw * fx, iy + ih * fy, d, d, fill=RGBColor(0xFF, 0xFF, 0xFF), line=RGBColor(0xFF, 0xFF, 0xFF), shape=MSO_SHAPE.OVAL, lw=1.5)
                    etree.SubElement(c.fill._xPr.find(qn('a:solidFill'))[0], qn('a:alpha')).set('val', '55000')
                picture(slide, PNG / f'logo-{Path(logos[k]).stem}.png', ix + iw * fx + d * 0.19, iy + ih * fy + d * 0.19, d * 0.62, d * 0.62)
    elif stem == 'doge':
        cols = ['FF5AD9', '7CFF5A', 'FFD83D', '5AD9FF', 'FF8A5A']; pos = [(0.05, 0.05), (0.62, 0.14), (0.06, 0.44), (0.58, 0.62), (0.40, 0.86)]
        for k, t in enumerate(panels[:5]):
            fx, fy = pos[k]; cap(t, fx, fy, 0.4, 0.1, size=32 if k < 4 else 40, font=COMIC, color=RGBColor.from_string(cols[k]), align=PP_ALIGN.LEFT, caps=False, outline=('000000', 0.75))
    else:  # impact top / bottom
        if len(panels) > 0 and panels[0]: cap(panels[0], 0.03, 0.03, 0.94, 0.2)
        if len(panels) > 1 and panels[1]: cap(panels[1], 0.03, 0.82, 0.94, 0.16, anchor=MSO_ANCHOR.BOTTOM)

def meme_slide(slide, s):
    path = ROOT / 'assets' / 'memes' / s['image']; w0, h0 = image_size(path); tall = w0 / h0 < 1.2
    if tall:
        iw, ih = fit(path, 900, 740); ix, iy = SLIDE_W - PAD_L - 12 - iw, KICKER_Y
        chrome(slide, s['_i'], s.get('kicker'), s['title'], title_w=SLIDE_W - 2 * PAD_L - iw - 60)
    else:
        by = chrome(slide, s['_i'], s.get('kicker'), s['title'])
        iw, ih = fit(path, 1420, min(530, FOOT_Y - by)); ix, iy = PAD_L + (CONTENT_W - iw) / 2, by
    rect(slide, ix - 12, iy - 12, iw + 24, ih + 24, fill=SURFACE, line=BORDER)
    picture(slide, path, ix, iy, iw, ih)
    meme_caption(slide, ix, iy, iw, ih, Path(s['image']).stem, [p for p in s.get('panels', [])], s.get('logos', []))

def contact_row(slide, y):
    x = PAD_L
    for icon in ('discord', 'twitter', 'github'):
        picture(slide, PNG / f'{icon}.png', x, y, 30, 30); x += 40
    text(slide, x + 8, y - 2, 300, 34, 'calimsha', size=25, bold=True, font=MONO); x += 8 + 170
    picture(slide, PNG / 'calimsec.png', x, y, 30, 30)
    text(slide, x + 42, y - 2, 400, 34, 'calimsec.com', size=25, font=MONO, color=ACCENT)

# ---------- slide builders ----------
def build(s):
    sl = prs.slides.add_slide(BLANK); kind = s['type']
    if kind in ('title', 'closing'):
        sl.background.fill.solid(); sl.background.fill.fore_color.rgb = BG
        rect(sl, PAD_L, 0, CONTENT_W * 0.55, 2, fill=MINT)
        picture(sl, PNG / 'calimsec.png', PAD_L, 210, 51, 51); text(sl, PAD_L + 65, 214, 300, 44, 'calimsec', size=32, spacing=-1.5)
        text(sl, PAD_L, 292, 900, 28, s.get('kicker', ''), size=21, color=MINT, font=MONO, caps=True, spacing=2.5)
        text(sl, PAD_L, 340, 1350, 240, s['title'], size=106, bold=True, line_spacing=1.07, spacing=-4)
        tl = lines_for(s['title'], 1350, 106, 0.55); y = 340 + tl * 113 + 24
        if s.get('lead'): text(sl, PAD_L, y, 1300, 50, s['lead'], size=35, color=MUTED); y += 70
        contact_row(sl, y + 10)
        text(sl, SLIDE_W - PAD_L - 200, SLIDE_H - 44, 200, 24, f"{s['_i']:02} / {len(slides):02}", size=15, color=MUTED, font=MONO, align=PP_ALIGN.RIGHT)
    elif kind == 'about':
        pw, ph = fit(ROOT / 'assets' / 'portrait.webp.png', 520, 720)
        s['_body_y'] = chrome(sl, s['_i'], s.get('kicker'), s['title'], title_size=70, title_w=SLIDE_W - 2 * PAD_L - pw - 72)
        picture(sl, ROOT / 'assets' / 'portrait.webp.png', SLIDE_W - PAD_L - pw, KICKER_Y, pw, ph)
        y = lead_block(sl, s, width=SLIDE_W - 2 * PAD_L - pw - 72, size=31)
        y = bullets(sl, s.get('bullets', []), y, width=SLIDE_W - 2 * PAD_L - pw - 72, size=28)
        if s.get('terminal'):
            w = SLIDE_W - 2 * PAD_L - pw - 72; size = 24; rows = [l for g in s['terminal'] for l in g.split('\n')]; h = len(rows) * size * 1.55 + 44
            rect(sl, PAD_L, y, w, h, fill=SURFACE, line=BORDER); rect(sl, PAD_L, y, 4, h, fill=MINT)
            paras = [[('$ ', {'color': MINT}), (r[2:], {})] if r.startswith('$ ') else [('$', {'color': MINT})] if r == '$' else r for r in rows]
            text(sl, PAD_L + 30, y + 22, w - 60, h - 44, paras, size=size, font=MONO, line_spacing=1.15, wrap=False)
    elif kind == 'meme':
        meme_slide(sl, s)
    elif kind == 'network':
        s['_body_y'] = chrome(sl, s['_i'], s.get('kicker'), s['title']); y = lead_block(sl, s)
        p = PNG / Path(s['image']).with_suffix('.png').name; w, h = fit(p, CONTENT_W, 480); picture(sl, p, PAD_L, y, w, h)
    elif kind == 'screenshot':
        s['_body_y'] = chrome(sl, s['_i'], s.get('kicker'), s['title']); y = lead_block(sl, s)
        p = ROOT / 'assets' / s['image']; w, h = fit(p, CONTENT_W, 560)
        pic = picture(sl, p, PAD_L + (CONTENT_W - w) / 2, y, w, h); pic.line.color.rgb = BORDER; pic.line.width = Pt(0.75)
    elif kind == 'comparison':
        s['_body_y'] = chrome(sl, s['_i'], s.get('kicker'), s['title']); y = lead_block(sl, s)
        y = table(sl, ['Project', 'Layer', 'Who owns the loop?'], comparison['rows'], y, tint=False, font_size=29)
        text(sl, PAD_L, y + 18, CONTENT_W, 40, 'Their README, their words. I ran none of them.', size=23, color=MUTED)
    elif kind == 'table':
        s['_body_y'] = chrome(sl, s['_i'], s.get('kicker'), s['title']); y = lead_block(sl, s)
        table(sl, s['columns'], s['rows'], y)
    elif kind == 'quote':
        s['_body_y'] = y = chrome(sl, s['_i'], s.get('kicker'), s['title'])
        for q in s['quotes']:
            n = lines_for(q['text'], CONTENT_W - 70, 38); h = n * 48 + 90
            rect(sl, PAD_L, y, CONTENT_W, h, fill=SURFACE, line=BORDER); rect(sl, PAD_L, y, 4, h, fill=MINT)
            text(sl, PAD_L + 34, y + 27, CONTENT_W - 68, n * 48, f'“{q["text"]}”', size=38, line_spacing=1.25, spacing=-1)
            text(sl, PAD_L + 34, y + 27 + n * 48 + 18, CONTENT_W - 68, 28, q['by'], size=20, color=MUTED, font=MONO)
            y += h + 25
    elif kind == 'numbered':
        s['_body_y'] = y = chrome(sl, s['_i'], s.get('kicker'), s['title'], title_size=80)
        for i, it in enumerate(s['items'], 1):
            text(sl, PAD_L, y + 6, 44, 30, f'{i:02}', size=22, color=MINT, font=MONO)
            text(sl, PAD_L + 70, y, 1180, 48, it, size=36, line_spacing=1.25); y += 36 * 1.25 + 14
    else:
        s['_body_y'] = chrome(sl, s['_i'], s.get('kicker'), s['title'])
        y = lead_block(sl, s, size=35)
        if s.get('bullets'): y = bullets(sl, s['bullets'], y)
        if kind == 'cards': cards(sl, s['cards'], y)
        elif kind in ('diagram', 'timeline'): steps(sl, s['steps'], y, kind)
        elif kind == 'code': code_block(sl, s['code'], y)
    notes = [p for p in s.get('notes', '').split('\n\n') if p]
    if s.get('sources'): notes += ['Sources: ' + '; '.join(f"{x['label']}" + (f" ({x['url']})" if x.get('url') else '') for x in s['sources'])]
    sl.notes_slide.notes_text_frame.text = '\n\n'.join(notes)
# Same as the HTML deck: every slide after the first fades in.
FADE = '<p:transition spd="med"><p:fade/></p:transition>'

def add_transition(sl):
    # schema order inside p:sld: cSld, clrMapOvr, transition, timing; python-pptx slides have no timing, so append
    sl._element.append(etree.fromstring(FADE.replace('<p:transition', '<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"', 1)))

for i, s in enumerate(slides, 1):
    s['_i'] = i; build(s)
    if i > 1: add_transition(prs.slides[i - 1])
prs.core_properties.title = 'So Long, and Thanks for All the Refusals'; prs.core_properties.author = 'calimsha'
out = ROOT / 'talk.pptx'; prs.save(out)
print('wrote', out, len(prs.slides), 'slides', round(out.stat().st_size / 1e6, 1), 'MB')
