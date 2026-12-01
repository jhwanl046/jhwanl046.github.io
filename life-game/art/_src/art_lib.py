# 일러스트 공용 도구: 400x150 가로 배너, 납작한 면 위주의 따뜻한 색
import math, random
W, H = 400, 150
FONT = "'Black Han Sans','Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif"

import re
def _r(m):
    t = ('%.1f' % float(m.group())).rstrip('0').rstrip('.')
    return '0' if t in ('-0', '') else t

def svg(label, body, defs=''):
    return re.sub(r'-?\d+\.\d+', _r, _svg(label, body, defs))

def _svg(label, body, defs=''):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 150" role="img" aria-label="%s">'
            '<defs>%s</defs>%s</svg>' % (label, defs, body))

def lg(i, stops, x1=0, y1=0, x2=0, y2=1):
    s = ''.join('<stop offset="%s" stop-color="%s"/>' % (o, c) for o, c in stops)
    return '<linearGradient id="%s" x1="%s" y1="%s" x2="%s" y2="%s">%s</linearGradient>' % (i, x1, y1, x2, y2, s)

def rg(i, stops, cx=.5, cy=.5, r=.5):
    s = ''.join('<stop offset="%s" stop-color="%s" stop-opacity="%s"/>' % (o, c, a) for o, c, a in stops)
    return '<radialGradient id="%s" cx="%s" cy="%s" r="%s">%s</radialGradient>' % (i, cx, cy, r, s)

def rect(x, y, w, h, fill, rx=0, extra=''):
    return '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" %s/>' % (x, y, w, h, rx, fill, extra)

def circ(x, y, r, fill, extra=''):
    return '<circle cx="%g" cy="%g" r="%g" fill="%s" %s/>' % (x, y, r, fill, extra)

def path(d, fill='none', extra=''):
    return '<path d="%s" fill="%s" %s/>' % (d, fill, extra)

def poly(pts, fill, extra=''):
    return '<polygon points="%s" fill="%s" %s/>' % (' '.join('%g,%g' % p for p in pts), fill, extra)

def line(x1, y1, x2, y2, stroke, w=2, extra=''):
    return '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="%g" stroke-linecap="round" %s/>' % (x1, y1, x2, y2, stroke, w, extra)

def text(x, y, s, size, fill, anchor='middle', extra=''):
    return '<text x="%g" y="%g" font-family="%s" font-size="%g" fill="%s" text-anchor="%s" %s>%s</text>' % (x, y, FONT, size, fill, anchor, extra, s)

def g(inner, tf='', extra=''):
    return '<g transform="%s" %s>%s</g>' % (tf, extra, inner)

def cloud(x, y, s=1, fill='#fff', op=1):
    return g(circ(0, 0, 12, fill) + circ(15, -7, 15, fill) + circ(31, 0, 11, fill) + rect(-12, -2, 54, 12, fill, 6),
             'translate(%g %g) scale(%g)' % (x, y, s), 'opacity="%g"' % op)

def coin(x, y, r=9, fill='#F4C54F', edge='#C99A2E', mark=True):
    out = circ(x, y, r, edge) + circ(x, y, r - 1.6, fill) + circ(x, y, r - 4, 'none', 'stroke="%s" stroke-width="1.2" opacity=".65"' % edge)
    if mark:
        out += text(x, y + r * .36, '₩', r * 1.05, edge, extra='font-weight="700"')
    return out + path('M%g %g a%g %g 0 0 1 %g %g' % (x - r * .55, y - r * .25, r * .6, r * .6, r * .5, -r * .42), 'none', 'stroke="#fff" stroke-width="1.4" stroke-linecap="round" opacity=".7"')

def sparkle(x, y, r, fill='#fff', op=1):
    k = r * .28
    return path('M%g %g Q%g %g %g %g Q%g %g %g %g Q%g %g %g %g Q%g %g %g %g Z' % (
        x, y - r, x + k, y - k, x + r, y, x + k, y + k, x, y + r, x - k, y + k, x - r, y, x - k, y - k, x, y - r), fill, 'opacity="%g"' % op)

def window_grid(x, y, w, h, cols, rows, lit, dark, seed=1, litp=.55, gap=3.2):
    rnd = random.Random(seed)
    cw = (w - gap * (cols + 1)) / cols
    ch = (h - gap * (rows + 1)) / rows
    out = ''
    for r in range(rows):
        for c in range(cols):
            out += rect(x + gap + c * (cw + gap), y + gap + r * (ch + gap), cw, ch, lit if rnd.random() < litp else dark, 1)
    return out

def building(x, base, w, h, fill, shade=None, cols=3, rows=5, lit='#FFE6A0', dark=None, seed=1, litp=.55, roof=None):
    dark = dark or shade or fill
    out = rect(x, base - h, w, h, fill, 2)
    if shade:
        out += rect(x + w * .72, base - h, w * .28, h, shade, 2, 'opacity=".55"')
    out += window_grid(x, base - h, w, h, cols, rows, lit, dark, seed, litp)
    if roof:
        out += rect(x - 1.5, base - h - 3, w + 3, 4, roof, 1.5)
    return out

def person(x, base, h, body, skin='#F0C6A0', hair='#4A3A30', arms='up', hat=None):
    # 아주 단순한 사람(머리+몸+팔)
    hd = h * .2
    out = rect(x - h * .15, base - h * .55, h * .3, h * .55, body, h * .1)
    out += circ(x, base - h * .68, hd, skin)
    out += path('M%g %g a%g %g 0 0 1 %g 0 z' % (x - hd, base - h * .72, hd, hd * 1.05, hd * 2), hair)
    if arms == 'up':
        out += line(x - h * .13, base - h * .46, x - h * .3, base - h * .85, body, h * .1) + line(x + h * .13, base - h * .46, x + h * .3, base - h * .85, body, h * .1)
        out += circ(x - h * .3, base - h * .87, h * .06, skin) + circ(x + h * .3, base - h * .87, h * .06, skin)
    return out

def confetti(seed, n, area, colors, size=(3, 6)):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = area
    out = ''
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        w, h = rnd.uniform(*size), rnd.uniform(*size) * .55
        out += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="1" fill="%s" transform="rotate(%d %.1f %.1f)"/>' % (x, y, w, h, rnd.choice(colors), rnd.randint(0, 180), x, y)
    return out

def arrow(x1, y1, x2, y2, color, w=7, head=14):
    a = math.atan2(y2 - y1, x2 - x1)
    hx, hy = x2 - math.cos(a) * head * .5, y2 - math.sin(a) * head * .5
    p1 = (x2, y2)
    p2 = (x2 - math.cos(a - .5) * head * 1.2, y2 - math.sin(a - .5) * head * 1.2)
    p3 = (x2 - math.cos(a + .5) * head * 1.2, y2 - math.sin(a + .5) * head * 1.2)
    return line(x1, y1, hx, hy, color, w) + poly([p1, p2, p3], color, 'stroke="%s" stroke-width="2" stroke-linejoin="round"' % color)
