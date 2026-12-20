#!/usr/bin/env python3
"""Vėl Laura – galutiniai logotipo failai (Josefin Sans 200, tracking .06em, užrašas kreivėmis)."""
import math, os, json
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.boundsPen import BoundsPen

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts') + '/'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'knyga', 'logo') + '/'
os.makedirs(OUT, exist_ok=True)

NIGHT, CHAMP, INK, IVORY = '#0d0c0a', '#efe2c2', '#1a1712', '#f5efe3'
GOLD_A = [(0, '#8a6a2e'), (.32, '#c9a45a'), (.5, '#f2dea0'), (.62, '#d4b064'), (1, '#9c7834')]
GOLD_D = [(0, '#6b4f1c'), (.32, '#a37b30'), (.5, '#cfae62'), (.62, '#a9843d'), (1, '#7d5f27')]


class Font:
    def __init__(self, path):
        self.tt = TTFont(path)
        self.gs = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()
        blob = hb.Blob.from_file_path(path)
        self.hbf = hb.Font(hb.Face(blob))
        self.upm = self.tt['head'].unitsPerEm
        self.hbf.scale = (self.upm, self.upm)

    def shape(self, text, track=0):
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
        hb.shape(self.hbf, buf, {'kern': True})
        x = 0; out = []
        for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
            out.append((self.order[info.codepoint], x + pos.x_offset, pos.y_offset, text[info.cluster]))
            x += pos.x_advance + (track * self.upm if i < len(buf.glyph_infos) - 1 else 0)
        return out, x

    def contours(self, gname):
        p = DecomposingRecordingPen(self.gs); self.gs[gname].draw(p)
        cs, cur = [], []
        for op, a in p.value:
            cur.append((op, a))
            if op in ('closePath', 'endPath'): cs.append(cur); cur = []
        return cs

    def path(self, recs, tf):
        sp = SVGPathPen(None); tp = TransformPen(sp, tf)
        for op, a in recs: getattr(tp, op)(*a)
        return sp.getCommands()

    def bounds(self, recs):
        bp = BoundsPen(None)
        for op, a in recs: getattr(bp, op)(*a)
        return bp.bounds


F200 = Font(D + 'jsfull200.ttf')
F300 = Font(D + 'jsfull300.ttf')


def text_paths(font, text, size, x0, base, track=0, dot_char='ė'):
    """Grąžina (paths_ink, paths_dot, width). y – SVG koordinatės (žemyn), base – bazinė linija."""
    s = size / font.upm
    glyphs, adv = font.shape(text, track)
    ink, dot = [], []
    for g, x, y, ch in glyphs:
        tf = (s, 0, 0, -s, x0 + x * s, base - y * s)
        cs = font.contours(g)
        if ch in (dot_char, dot_char.upper()) and dot_char:
            bbs = [font.bounds(c) for c in cs]
            di = max(range(len(cs)), key=lambda i: bbs[i][1])
            for i, c in enumerate(cs):
                (dot if i == di else ink).append(font.path(c, tf))
        else:
            ink += [font.path(c, tf) for c in cs]
    return ink, dot, adv * s


def cap_height(font):
    g = font.tt.getBestCmap()[ord('L')]
    b = font.bounds([r for c in font.contours(g) for r in c])
    return b[3]


def grad(id_, stops, x1, y1, x2, y2):
    st = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{id_}" gradientUnits="userSpaceOnUse" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}">{st}</linearGradient>'


def mark(x, y, h, paint, sw=2.6):
    """Ženklas: 100x124 vienetų, mastelis pagal aukštį h."""
    k = h / 124
    return (f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.5f})">'
            f'<g fill="none" stroke="{paint}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M50 30V108H64"/><path d="M38 34L50 46L62 34"/><path d="M32 50L50 68L68 50"/><path d="M26 66L50 90L74 66"/></g>'
            f'<circle cx="50" cy="15" r="4" fill="{paint}"/></g>')


def svg(w, h, defs, body, title, bg=None):
    b = f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{title}">'
            f'<title>{title}</title><defs>{defs}</defs>{b}{body}</svg>')


def paths(ps, fill):
    return f'<path fill="{fill}" d="{" ".join(ps)}"/>' if ps else ''


SCHEMES = {
    'dark':  dict(text=CHAMP, gold=GOLD_A, mono=None),
    'light': dict(text=INK, gold=GOLD_D, mono=None),
    'black': dict(text=INK, gold=None, mono=INK),
    'white': dict(text='#ffffff', gold=None, mono='#ffffff'),
}
TRACK = 0.06
SIZE = 100  # užrašo šrifto dydis vienetais
CH = cap_height(F200) * SIZE / F200.upm
files = {}


def paint(sc, gid, box):
    if sc['mono']: return sc['mono'], ''
    x1, y1, x2, y2 = box
    return f'url(#{gid})', grad(gid, sc['gold'], x1, y1, x2, y2)


for name, sc in SCHEMES.items():
    txt = sc['mono'] or sc['text']
    # --- užrašas
    pad = 8
    ink, dot, w = text_paths(F200, 'Vėl Laura', SIZE, pad, pad + CH * 1.32, TRACK)
    W, H = w + 2 * pad, CH * 1.32 + 2 * pad + 4
    p, g = paint(sc, 'g', (0, 0, W, H))
    files[f'wordmark-{name}'] = svg(W, H, g, paths(ink, txt) + paths(dot, p), 'Vėl Laura')

    # --- horizontali: ženklas 1.93×šrifto dydžio, tarpas .7em
    mh = SIZE * 1.93; mw = mh * 100 / 124; gap = SIZE * .28
    base = pad + mh / 2 + CH / 2
    ink, dot, w = text_paths(F200, 'Vėl Laura', SIZE, pad + mw + gap, base, TRACK)
    W, H = pad * 2 + mw + gap + w, mh + pad * 2
    p, g = paint(sc, 'g', (pad - mw * .6, pad, pad + mw * 1.6, pad + mh))
    files[f'horizontal-{name}'] = svg(W, H, g, mark(pad, pad, mh, p) + paths(ink, txt) + paths(dot, p), 'Vėl Laura')

    # --- vertikali su šūkiu
    mh = SIZE * 2.6; mw = mh * 100 / 124
    ink, dot, w = text_paths(F200, 'Vėl Laura', SIZE, 0, 0, TRACK)
    tsz = SIZE * .3
    tink, tdot, tw = text_paths(F300, 'TYRINĖTOJA', tsz, 0, 0, .5, dot_char='')
    W = max(w, mw, tw) + pad * 2
    mx = (W - mw) / 2
    wy = pad + mh + SIZE * .62 + CH
    ty = wy + SIZE * .62 + tsz * .75
    H = ty + pad * 2
    ink, dot, _ = text_paths(F200, 'Vėl Laura', SIZE, (W - w) / 2, wy, TRACK)
    tink, tdot, _ = text_paths(F300, 'TYRINĖTOJA', tsz, (W - tw) / 2, ty, .5, dot_char='')
    p, g = paint(sc, 'g', (mx - mw * .6, pad, mx + mw * 1.6, pad + mh))
    files[f'vertical-{name}'] = svg(W, H, g, mark(mx, pad, mh, p) + paths(ink, txt) + paths(dot, p) + paths(tink, p), 'Vėl Laura · Tyrinėtoja')

    # --- ženklas
    p, g = paint(sc, 'g', (-60, 0, 160, 124))
    files[f'mark-{name}'] = svg(100, 134, g, mark(0, 5, 124, p), 'Vėl Laura ženklas')

    # --- antspaudas: užrašas aplink apskritimą
    R = 300; cx = cy = R + 10
    p, g = paint(sc, 'g', (0, 0, 2 * cx, 2 * cy))
    ring_txt = 'VĖL LAURA · TYRINĖTOJA · VĖL LAURA · TYRINĖTOJA · '
    tsz = 46; tr = R - 62
    glyphs, adv = F300.shape(ring_txt, 0)
    s = tsz / F300.upm
    circ = 2 * math.pi * tr
    extra = (circ - adv * s) / len(glyphs); print('ring extra', round(extra,2))
    body = []
    x = 0
    for gname, gx, gy, ch in glyphs:
        gw = F300.tt['hmtx'][gname][0] * s
        center = x + gw / 2
        ang = center / circ * 2 * math.pi - math.pi / 2
        px, py = cx + tr * math.cos(ang), cy + tr * math.sin(ang)
        rot = math.degrees(ang) + 90
        d = ' '.join(F300.path(c, (s, 0, 0, -s, -gw / 2, tsz * .36)) for c in F300.contours(gname))
        if d: body.append(f'<path transform="translate({px:.2f} {py:.2f}) rotate({rot:.2f})" d="{d}"/>')
        x += gw + extra
    ring = (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{p}" stroke-width="2"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R - 120}" fill="none" stroke="{p}" stroke-width="2"/>'
            f'<g fill="{p}">{"".join(body)}</g>' + mark(cx - 92, cy - 118, 236, p, sw=2.4))
    files[f'seal-{name}'] = svg(2 * cx, 2 * cy, g, ring, 'Vėl Laura antspaudas')

for k, v in files.items():
    open(OUT + f'vel-laura-{k}.svg', 'w').write(v)
print(len(files), 'failai')
