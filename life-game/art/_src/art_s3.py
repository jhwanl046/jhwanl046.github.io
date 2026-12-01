from art_lib import *

def moneybag(x, y, s=1, fill='#E9B44C', dark='#C98F2E'):
    o = path('M-16 -10 Q-34 4 -30 22 Q-26 36 0 36 Q26 36 30 22 Q34 4 16 -10 Q8 -16 0 -16 Q-8 -16 -16 -10Z', fill)
    o += path('M-12 -12 Q-4 -22 -14 -30 Q-4 -26 0 -22 Q4 -26 14 -30 Q4 -22 12 -12 Q0 -6 -12 -12Z', fill)
    o += rect(-14, -12, 28, 5, dark, 2.5) + text(0, 24, '₩', 24, dark, extra='font-weight="700"')
    o += path('M-20 2 Q-24 14 -16 24', 'none', 'stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".45"')
    return g(o, 'translate(%g %g) scale(%g)' % (x, y, s))

def pan_dish(cx, cy, w, fill='#C9A23A'):
    return path('M%g %g h%g q-%g %g -%g %g h-%g q%g 0 ...' % (0, 0, 0, 0, 0, 0, 0, 0), 'none') if False else path('M%g %g Q%g %g %g %g Z' % (cx - w / 2, cy, cx, cy + w * .42, cx + w / 2, cy), fill)

def tax():
    d = lg('txS', [(0, '#D9E7D0'), (1, '#F6F9F0')])
    b = rect(0, 0, 400, 150, 'url(#txS)') + rect(0, 128, 400, 22, '#C5D5B8')
    # 영수증
    b += g(path('M0 0 h58 v92 l-5 -5 l-6 5 l-6 -5 l-6 5 l-6 -5 l-6 5 l-6 -5 l-6 5 l-5 -5z', '#FFFFFF', 'stroke="#D8DFCF" stroke-width="2"') + ''.join(rect(8, 12 + i * 11, 30 + (i % 3) * 6, 4, '#C8D3BE', 2) for i in range(6)) + rect(8, 76, 42, 6, '#E0594A', 3, 'opacity=".75"'), 'translate(318 20) rotate(5)')
    # 저울
    bx, by = 190, 128
    b += poly([(bx - 36, by), (bx + 36, by), (bx + 22, by - 12), (bx - 22, by - 12)], '#8A7A5A') + rect(bx - 4, 34, 8, 94 - 12, '#A8935E', 3)
    b += circ(bx, 32, 9, '#C9A23A') + circ(bx, 32, 4, '#F4C54F')
    lx, ly, rx, ry = bx - 82, 62, bx + 82, 38
    b += line(lx, ly, rx, ry, '#8A7A5A', 6) + circ(bx, 46, 4, '#8A7A5A')
    b += line(lx, ly, lx - 30, ly + 36, '#8A7A5A', 1.8) + line(lx, ly, lx + 30, ly + 36, '#8A7A5A', 1.8)
    b += line(rx, ry, rx - 30, ry + 36, '#8A7A5A', 1.8) + line(rx, ry, rx + 30, ry + 36, '#8A7A5A', 1.8)
    b += path('M%g %g Q%g %g %g %g Z' % (lx - 36, ly + 36, lx, ly + 60, lx + 36, ly + 36), '#C9A23A')
    b += path('M%g %g Q%g %g %g %g Z' % (rx - 36, ry + 36, rx, ry + 60, rx + 36, ry + 36), '#C9A23A')
    b += moneybag(lx, ly + 22, .95)
    b += coin(rx - 12, ry + 28, 8) + coin(rx + 8, ry + 29, 8) + coin(rx - 2, ry + 18, 8)
    b += g(path('M0 -8 C-12 -22 -26 -4 0 14 C26 -4 12 -22 0 -8Z', '#F2788F'), 'translate(%g %g) scale(.75)' % (rx + 24, ry + 10))
    # 도장
    b += g(circ(0, 0, 21, 'none', 'stroke="#D63D35" stroke-width="3.5"') + circ(0, 0, 16, 'none', 'stroke="#D63D35" stroke-width="1.5"') + text(0, 8, '세', 21, '#D63D35'), 'translate(40 108) rotate(-14)', 'opacity=".88"')
    b += sparkle(300, 100, 5, '#fff') + sparkle(34, 36, 6, '#fff')
    return svg('부유세: 돈주머니와 복지를 올려 균형을 맞추는 저울, 세금 도장', b, d)

def burst(cx, cy, r, color, n=14, rot=0):
    o = circ(cx, cy, r * .22, color, 'opacity=".55"')
    for i in range(n):
        a = math.radians(rot + i * 360 / n)
        o += line(cx + math.cos(a) * r * .38, cy + math.sin(a) * r * .38, cx + math.cos(a) * r * .8, cy + math.sin(a) * r * .8, color, 2.6)
        o += circ(cx + math.cos(a) * r, cy + math.sin(a) * r, 2.4, color)
        a2 = a + math.radians(180 / n)
        o += circ(cx + math.cos(a2) * r * .62, cy + math.sin(a2) * r * .62, 1.8, color, 'opacity=".8"')
    return o

def fest():
    d = lg('fsS', [(0, '#231651'), (.6, '#5B3A94'), (1, '#C26A97')]) + rg('fsG', [(0, '#FFC87A', .8), (1, '#FFC87A', 0)])
    b = rect(0, 0, 400, 150, 'url(#fsS)')
    rnd = random.Random(2)
    for _ in range(26):
        b += circ(rnd.uniform(0, 400), rnd.uniform(0, 70), rnd.uniform(.6, 1.4), '#fff', 'opacity=".7"')
    b += burst(84, 54, 34, '#FF8FB1') + burst(206, 36, 28, '#FFD561', 12, 8) + burst(318, 58, 36, '#7FE0F0', 16, 5)
    b += burst(150, 82, 14, '#fff', 10) + burst(372, 24, 12, '#FF8FB1', 10)
    # 깃발 줄
    b += path('M0 20 Q100 52 200 22 Q300 52 400 18', 'none', 'stroke="#F3E6C8" stroke-width="2"')
    cols = ['#FF8FB1', '#FFD561', '#7FE0F0', '#9BE08A', '#B07CD9']
    for i in range(16):
        t = (i + .5) / 16
        x = 400 * t
        y = 20 + (math.sin(t * math.pi * 2) * -1 + 1) * 0 + 0
        # 곡선 위의 높이 근사
        yy = 18 + 28 * math.sin(math.pi * ((t * 2) % 1)) * 1.0 * (1 if True else 0)
        b += poly([(x - 7, yy - 1), (x + 7, yy - 1), (x, yy + 15)], cols[i % 5])
    # 어두운 지면과 천막
    b += rect(0, 124, 400, 26, '#2B1E52')
    b += circ(200, 96, 70, 'url(#fsG)')
    b += rect(150, 100, 100, 28, '#F7E9D2') + poly([(138, 100), (200, 62), (262, 100)], '#E0594A')
    for i in range(6):
        if i % 2 == 0:
            b += poly([(200, 62), (138 + i * 20.7, 100), (138 + (i + 1) * 20.7, 100)], '#FFF4E0')
    for i in range(6):
        b += circ(148 + i * 20.7, 101, 10.35, '#E0594A' if i % 2 else '#FFF4E0')
    b += rect(198, 52, 3, 14, '#F3E6C8') + poly([(201, 52), (214, 57), (201, 62)], '#FFD561')
    b += rect(184, 108, 32, 20, '#8A4A32', 3) + circ(200, 108, 16, '#8A4A32')
    b += circ(200, 108, 11, '#FFC87A', 'opacity=".9"')
    # 등불
    for x, y, c in [(40, 96, '#FF8F5A'), (66, 108, '#FFD561'), (336, 100, '#FF8F5A'), (362, 112, '#FFD561'), (104, 112, '#FF8FB1'), (298, 112, '#9BE08A')]:
        b += line(x, 50 if y < 104 else 66, x, y - 9, '#F3E6C8', 1.4) + circ(x, y, 14, c, 'opacity=".25"') + rect(x - 7, y - 9, 14, 18, c, 6) + rect(x - 4, y - 12, 8, 3, '#8A4A32', 1.5) + rect(x - 4, y + 9, 8, 3, '#8A4A32', 1.5)
    # 사람
    for x, c in [(60, '#241A44'), (82, '#2E2152'), (116, '#241A44'), (284, '#2E2152'), (318, '#241A44'), (350, '#2E2152'), (378, '#241A44')]:
        b += rect(x - 6, 120, 12, 24, c, 5) + circ(x, 116, 6, c) + line(x - 5, 124, x - 10, 112, c, 3) + line(x + 5, 124, x + 10, 112, c, 3)
    return svg('문화 축제: 밤하늘의 불꽃놀이와 천막, 등불', b, d)

def runner(x, y, s, shirt, shorts, skin='#F2C7A5', hair='#3A2A22'):
    L = lambda a, b_, c, d_, col, w: line(a, b_, c, d_, col, w)
    o = ''
    # 뒤쪽 팔·다리
    o += L(120, 76, 106, 84, skin, 4.2) + L(106, 84, 100, 96, skin, 4.2)
    o += L(112, 98, 100, 110, shorts, 6.5) + L(100, 110, 84, 104, skin, 5) + circ(82, 104, 3.4, '#fff', 'stroke="#3A4A6B" stroke-width="1.6"')
    # 몸통
    o += L(120, 74, 112, 98, shirt, 11)
    # 앞쪽 다리·팔
    o += L(112, 98, 130, 106, shorts, 6.5) + L(130, 106, 128, 122, skin, 5) + circ(131, 124, 3.6, '#fff', 'stroke="#3A4A6B" stroke-width="1.6"')
    o += L(122, 76, 136, 86, skin, 4.2) + L(136, 86, 146, 78, skin, 4.2)
    o += circ(128, 62, 7.5, skin) + path('M120 62 q1 -9 9 -9 q7 0 7 7 q-6 -4 -16 2z', hair)
    o += rect(120, 56.5, 17, 3.2, '#fff', 1.5, 'opacity=".9"')
    return g(o, 'translate(%g %g) scale(%g) translate(-112 -122)' % (x, y, s))

def fit():
    d = lg('ftS', [(0, '#F59A78'), (.55, '#FFCFA2'), (1, '#FFF1D2')]) + rg('ftH', [(0, '#FFF0A0', .95), (1, '#FFF0A0', 0)])
    b = rect(0, 0, 400, 150, 'url(#ftS)')
    b += circ(250, 92, 74, 'url(#ftH)') + path('M214 92 a36 36 0 0 1 72 0z', '#FFD561')
    b += cloud(80, 30, .8, '#FFE8D6', .8) + cloud(340, 24, .6, '#FFE8D6', .75)
    b += path('M30 20 q8 -8 14 0 q6 -8 14 0', 'none', 'stroke="#7A5A6A" stroke-width="2" stroke-linecap="round"') + path('M60 38 q6 -6 11 0 q5 -6 11 0', 'none', 'stroke="#7A5A6A" stroke-width="2" stroke-linecap="round"')
    # 먼 숲과 강
    b += path('M0 92 Q30 76 60 90 Q90 74 130 90 Q170 80 200 92 L200 100 L0 100Z', '#7B8F6E', 'opacity=".75"') + path('M290 92 Q320 76 350 88 Q380 74 400 90 L400 100 L290 100Z', '#7B8F6E', 'opacity=".75"')
    b += rect(0, 92, 400, 38, '#86B9C7')
    for i, w in enumerate([50, 36, 26, 18]):
        b += rect(250 - w, 96 + i * 7, w * 2, 3, '#FFE9A8', 1.5, 'opacity=".75"')
    # 길
    b += path('M0 126 L400 118 L400 150 L0 150Z', '#D9C3A3') + path('M0 126 L400 118', 'none', 'stroke="#6DA66B" stroke-width="6"')
    b += line(0, 138, 400, 133, '#fff', 2, 'stroke-dasharray="14 14" opacity=".6"')
    b += runner(120, 128, 1.05, '#E0594A', '#3A4A6B') + runner(302, 130, .82, '#4A90D9', '#3A3A4A', '#D9A57C', '#2B2B33')
    # 심박선
    b += path('M214 22 h16 l5 -9 l7 20 l6 -11 h14', 'none', 'stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity=".9"')
    b += g(path('M0 -5 C-7 -13 -15 -2 0 8 C15 -2 7 -13 0 -5Z', '#E0594A'), 'translate(278 18) scale(.7)')
    b += sparkle(60, 62, 5, '#fff')
    return svg('달리기 열풍: 아침 해가 뜨는 강변을 달리는 사람들', b, d)

def war():
    d = lg('wrS', [(0, '#272338'), (.6, '#7C3A40'), (1, '#E9955C')]) + rg('wrG', [(0, '#FFB070', .6), (1, '#FFB070', 0)])
    b = rect(0, 0, 400, 150, 'url(#wrS)')
    b += circ(300, 112, 90, 'url(#wrG)')
    rnd = random.Random(3)
    for _ in range(18):
        b += circ(rnd.uniform(0, 400), rnd.uniform(0, 50), rnd.uniform(.5, 1.2), '#fff', 'opacity=".55"')
    # 탐조등
    b += poly([(60, 124), (36, 0), (96, 0)], '#FFF3C4', 'opacity=".16"') + poly([(330, 124), (370, 0), (300, 0)], '#FFF3C4', 'opacity=".12"')
    # 연기
    for (x, y, s) in [(150, 60, 1.5), (168, 36, 1.2), (184, 14, 1)]:
        b += cloud(x, y, s, '#4B4452', .8)
    for (x, y, s) in [(262, 62, 1.3), (276, 38, 1.1), (292, 16, .9)]:
        b += cloud(x, y, s, '#4B4452', .75)
    # 폐허 도시
    sk = '#1E1B2B'
    b += poly([(0, 126), (0, 84), (18, 84), (18, 70), (40, 70), (40, 96), (58, 90), (58, 74), (84, 74), (84, 100), (100, 100), (100, 80), (124, 80), (124, 110), (140, 104), (140, 126)], sk)
    b += poly([(220, 126), (220, 96), (238, 90), (238, 78), (262, 78), (262, 100), (280, 94), (280, 70), (304, 70), (304, 92), (326, 98), (326, 80), (352, 80), (352, 104), (372, 100), (372, 88), (400, 88), (400, 126)], sk)
    b += rect(0, 120, 400, 30, '#2B2634')
    # 모래주머니
    for i in range(9):
        b += rect(i * 46 - 6, 124, 48, 14, '#BFA77C', 7) + rect(i * 46 - 6, 124, 48, 5, '#D5C095', 3, 'opacity=".7"')
    for i in range(7):
        b += rect(i * 46 + 14, 112, 44, 14, '#B79F72', 7)
    # 징집 통지서
    b += g(rect(-34, -26, 68, 52, '#F6EEDB', 4, 'stroke="#C9BB9B" stroke-width="2"') + rect(-26, -18, 40, 4, '#8A7A5A', 2) + rect(-26, -9, 52, 3, '#B5A684', 1.5) + rect(-26, -3, 52, 3, '#B5A684', 1.5) + rect(-26, 3, 36, 3, '#B5A684', 1.5)
           + g(circ(0, 0, 11, 'none', 'stroke="#D63D35" stroke-width="2.6"') + text(0, 5, '징집', 11, '#D63D35'), 'translate(18 14) rotate(-14)'), 'translate(130 100) rotate(-7)')
    # 헬멧
    b += g(path('M-38 6 Q-40 -30 0 -32 Q40 -30 38 6 Z', '#6E7D3C') + path('M-38 6 Q-40 -30 0 -32 Q-20 -24 -24 6Z', '#85954B', 'opacity=".75"') + rect(-46, 4, 92, 9, '#5C6A31', 4.5) + rect(-38, -4, 76, 5, '#4C5929', 2) + poly([(0, -24), (3.6, -17), (11, -16), (5.5, -11), (7, -4), (0, -8), (-7, -4), (-5.5, -11), (-11, -16), (-3.6, -17)], '#E9D26B'), 'translate(250 98)')
    return svg('전쟁: 연기가 오르는 저녁 도시와 군용 헬멧, 징집 통지서', b, d)

def balloon(x, y, r, c, sx=0):
    return line(x, y + r, x + sx, y + r + 34, '#B9A89A', 1.4) + path('M%g %g q-3 6 0 6 q3 0 0 -6' % (x, y + r - 1), c) + '<ellipse cx="%g" cy="%g" rx="%g" ry="%g" fill="%s"/>' % (x, y, r * .84, r, c) + '<ellipse cx="%g" cy="%g" rx="%g" ry="%g" fill="#fff" opacity=".4"/>' % (x - r * .3, y - r * .35, r * .18, r * .3)

def card_dol():
    d = lg('dlS', [(0, '#FFDDE6'), (1, '#FFF6EC')])
    b = rect(0, 0, 400, 150, 'url(#dlS)')
    b += path('M0 10 Q100 44 200 12 Q300 44 400 10', 'none', 'stroke="#E9C9B8" stroke-width="2"')
    for i, c in enumerate(['#FF8FB1', '#FFD561', '#7FD6F0', '#9BE08A', '#B07CD9']):
        for k in range(3):
            t = (i * 3 + k + .5) / 15
            x = 400 * t
            yy = 10 + 25 * math.sin(math.pi * ((t * 2) % 1))
            b += poly([(x - 6, yy), (x + 6, yy), (x, yy + 13)], c)
    b += balloon(46, 66, 20, '#FF8FB1', 6) + balloon(84, 80, 17, '#FFD561', -4) + balloon(354, 66, 20, '#7FD6F0', -6) + balloon(318, 82, 17, '#B07CD9', 4)
    # 상
    b += rect(80, 122, 240, 28, '#F2B98E', 8) + rect(70, 118, 260, 12, '#FFF8EE', 6) + rect(70, 118, 260, 4, '#fff', 2)
    # 아기
    b += rect(168, 90, 64, 36, '#FF8FB1', 18)
    for i, c in enumerate(['#E0594A', '#FFD561', '#5BA7E8', '#6DB77F']):
        b += rect(140 + i * 0, 0, 0, 0, c)
    b += rect(150, 98, 24, 14, '#E0594A', 7) + rect(226, 98, 24, 14, '#5BA7E8', 7)
    b += rect(158, 100, 4, 10, '#FFD561', 1) + rect(166, 100, 4, 10, '#6DB77F', 1) + rect(230, 100, 4, 10, '#FFD561', 1) + rect(238, 100, 4, 10, '#E0594A', 1)
    b += circ(200, 66, 30, '#F8D2B0') + circ(170, 68, 6, '#F8D2B0') + circ(230, 68, 6, '#F8D2B0')
    b += path('M176 52 Q178 30 200 30 Q222 30 224 52 Q214 42 200 42 Q186 42 176 52Z', '#2F2A33') + poly([(196, 30), (200, 18), (206, 31)], '#2F2A33')
    b += path('M188 66 q4 -5 9 0 M204 66 q4 -5 9 0', 'none', 'stroke="#3A322E" stroke-width="2.6" stroke-linecap="round"')
    b += circ(184, 77, 5, '#F2A592', 'opacity=".7"') + circ(216, 77, 5, '#F2A592', 'opacity=".7"')
    b += path('M193 77 Q200 86 207 77Z', '#C2473A') + path('M196 80 Q200 83 204 80Z', '#F2788F')
    # 돌잡이 물건
    b += rect(104, 106, 40, 9, '#FFD561', 2, 'transform="rotate(-10 124 110)"') + poly([(144, 108), (150, 104), (150, 112)], '#F2C7A5', 'transform="rotate(-10 124 110)"') + rect(104, 106, 7, 9, '#E0594A', 2, 'transform="rotate(-10 124 110)"')
    b += coin(160, 114, 6.5) + circ(286, 110, 8, '#E0594A') + path('M278 110 q8 -10 16 0 q-8 10 -16 0', 'none', 'stroke="#fff" stroke-width="1.5" opacity=".7"')
    b += rect(256, 100, 24, 16, '#5BA7E8', 2) + rect(256, 100, 4, 16, '#3F82C0', 1) + rect(262, 104, 14, 2.4, '#fff', 1) + rect(262, 109, 11, 2.4, '#fff', 1)
    b += rect(298, 104, 24, 14, '#fff', 3) + path('M298 104 h24 v5 h-24z', '#FF8FB1') + circ(310, 101, 3, '#E0594A') + rect(309.4, 94, 1.4, 6, '#F4C54F', .7)
    b += confetti(14, 26, (0, 20, 400, 110), ['#FF8FB1', '#FFD561', '#7FD6F0', '#9BE08A'], (3, 5))
    b += sparkle(120, 42, 6, '#fff') + sparkle(284, 40, 5, '#fff')
    return svg('돌잔치: 돌복을 입은 아기와 돌잡이 물건', b, d)

def car(x, base, w, body, roof, flip=False):
    o = rect(0, -26, w, 22, body, 7) + path('M%g -26 L%g -44 Q%g -48 %g -48 L%g -48 Q%g -48 %g -44 L%g -26Z' % (w * .2, w * .28, w * .3, w * .33, w * .68, w * .72, w * .78, w * .84), roof)
    o += path('M%g -28 L%g -43 L%g -43 L%g -28Z' % (w * .27, w * .32, w * .47, w * .47), '#CFE6F2') + path('M%g -28 L%g -43 L%g -43 L%g -28Z' % (w * .52, w * .52, w * .68, w * .77), '#CFE6F2')
    o += rect(w - 7, -22, 7, 7, '#FFE9A8', 2) + rect(0, -22, 5, 7, '#F2A04A', 2) + rect(2, -9, w - 4, 4, '#3A322E', 2)
    for wx in (w * .24, w * .76):
        o += circ(wx, -5, 10, '#2B2B33') + circ(wx, -5, 4.6, '#B8BEC9')
    t = 'translate(%g %g)' % (x, base) if not flip else 'translate(%g %g) scale(-1 1)' % (x, base)
    return g(o, t)

def card_crash():
    d = lg('crS', [(0, '#CFE4F5'), (1, '#F4F9FC')])
    b = rect(0, 0, 400, 150, 'url(#crS)') + cloud(70, 24, .8, '#fff', .9) + cloud(320, 20, .7, '#fff', .85)
    for i, (x, w, h, c) in enumerate([(10, 36, 50, '#B6C3CE'), (50, 28, 70, '#A5B4C1'), (82, 40, 44, '#B6C3CE'), (300, 34, 62, '#A5B4C1'), (338, 44, 48, '#B6C3CE'), (358, 30, 76, '#9AABB9')]):
        b += building(x, 96, w, h, c, None, cols=3, rows=max(2, h // 16), lit='#E8F2F8', dark='#8FA1B0', seed=i + 40, litp=.4)
    b += rect(0, 96, 400, 54, '#5E636C') + rect(0, 96, 400, 6, '#9A9FA8') + rect(0, 102, 400, 3, '#7C818A')
    for i in range(0, 400, 56):
        b += rect(i + 6, 124, 32, 4, '#F2EBD9', 2)
    b += line(40, 116, 94, 116, '#3F434B', 3, 'opacity=".55"') + line(40, 121, 94, 121, '#3F434B', 3, 'opacity=".55"')
    b += car(82, 120, 118, '#E0594A', '#C4453C') + car(318, 120, 118, '#4A90D9', '#3A78BC', True)
    sx, sy = 200, 92
    pts = []
    for i in range(16):
        r = 30 if i % 2 == 0 else 16
        a = math.radians(i * 22.5 - 90)
        pts.append((sx + math.cos(a) * r, sy + math.sin(a) * r))
    b += poly(pts, '#FFD54A', 'stroke="#F08A2A" stroke-width="2.5" stroke-linejoin="round"') + text(sx, sy + 7, '쾅!', 18, '#C2473A')
    for (x, y, rr) in [(172, 62, 20), (232, 64, -24), (160, 100, -50), (244, 102, 40)]:
        b += rect(x, y, 8, 4, '#B8BEC9', 1, 'transform="rotate(%d %g %g)"' % (rr, x, y))
    b += path('M150 56 q-6 -10 2 -16 q6 -6 0 -14', 'none', 'stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".8"') + path('M250 56 q6 -10 -2 -16 q-6 -6 0 -14', 'none', 'stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".8"')
    # 삼각대·콘
    b += poly([(30, 140), (52, 140), (41, 112)], '#E0594A', 'stroke="#fff" stroke-width="3" stroke-linejoin="round"') + poly([(36, 135), (46, 135), (41, 121)], 'none', 'stroke="#fff" stroke-width="1.4"')
    b += poly([(360, 140), (378, 140), (369, 116)], '#F2894A') + rect(356, 138, 26, 5, '#C4602A', 2) + rect(364, 126, 10, 4, '#fff', 1)
    return svg('접촉 사고: 서로 부딪힌 두 대의 자동차', b, d)

SCENES = {'tax': tax, 'fest': fest, 'fit': fit, 'war': war, 'card-dol': card_dol, 'card-crash': card_crash}
