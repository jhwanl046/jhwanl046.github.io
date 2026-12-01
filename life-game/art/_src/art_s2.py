from art_lib import *

def virus(x, y, r, color, tip='#B3414F'):
    out = ''
    for i in range(12):
        a = math.radians(i * 30)
        x1, y1, x2, y2 = x + math.cos(a) * r, y + math.sin(a) * r, x + math.cos(a) * (r + 5), y + math.sin(a) * (r + 5)
        out += line(x1, y1, x2, y2, tip, 2.2) + circ(x2, y2, 2.4, tip)
    out += circ(x, y, r, color) + circ(x - r * .3, y - r * .3, r * .28, '#fff', 'opacity=".45"')
    out += circ(x + r * .25, y + r * .2, r * .13, tip, 'opacity=".5"') + circ(x - r * .05, y + r * .45, r * .1, tip, 'opacity=".5"')
    return out

def pan():
    d = lg('pnS', [(0, '#C9E4E0'), (1, '#F1F9F7')])
    b = rect(0, 0, 400, 150, 'url(#pnS)')
    b += rect(0, 124, 400, 26, '#BBD6D2')
    # 소독제
    b += rect(40, 82, 36, 44, '#FFFFFF', 7, 'stroke="#9CC3BE" stroke-width="2"') + rect(46, 98, 24, 18, '#7FC8D8', 4) + rect(52, 70, 12, 14, '#9CC3BE', 3) + rect(48, 66, 24, 6, '#9CC3BE', 3)
    b += sparkle(58, 107, 5, '#fff')
    # 사람 + 마스크
    b += rect(168, 120, 64, 34, '#7FA6E8', 18)
    b += circ(200, 78, 40, '#F6CDA6') + circ(160, 80, 8, '#F6CDA6') + circ(240, 80, 8, '#F6CDA6')
    b += path('M161 70 Q162 36 200 36 Q238 36 239 70 Q230 52 200 52 Q170 52 161 70Z', '#4A3A30')
    b += circ(184, 72, 4, '#3A322E') + circ(216, 72, 4, '#3A322E') + circ(185.5, 70.5, 1.3, '#fff') + circ(217.5, 70.5, 1.3, '#fff')
    b += path('M177 62 q7 -5 13 -1', 'none', 'stroke="#4A3A30" stroke-width="2.4" stroke-linecap="round"') + path('M210 61 q6 -4 13 1', 'none', 'stroke="#4A3A30" stroke-width="2.4" stroke-linecap="round"')
    b += circ(172, 86, 5, '#F2A592', 'opacity=".55"') + circ(228, 86, 5, '#F2A592', 'opacity=".55"')
    b += path('M162 82 Q150 90 164 100 M238 82 Q250 90 236 100', 'none', 'stroke="#fff" stroke-width="2.4" stroke-linecap="round"')
    b += path('M164 84 Q200 80 236 84 L232 112 Q200 126 168 112Z', '#FFFFFF', 'stroke="#C9D8D6" stroke-width="2" stroke-linejoin="round"')
    for yy in (92, 99, 106):
        b += path('M172 %g Q200 %g 228 %g' % (yy, yy + 4, yy), 'none', 'stroke="#DDE7E5" stroke-width="1.6" stroke-linecap="round"')
    # 바이러스 + 십자
    b += virus(98, 44, 13, '#E8707F') + virus(320, 50, 11, '#E8707F') + virus(122, 108, 7, '#F0A0A8', '#C9606E') + virus(298, 102, 8, '#F0A0A8', '#C9606E') + virus(356, 96, 6, '#F0A0A8', '#C9606E')
    b += circ(350, 28, 16, '#fff') + rect(346, 18, 8, 20, '#E0594A', 2) + rect(340, 24, 20, 8, '#E0594A', 2)
    b += sparkle(262, 24, 5, '#fff') + sparkle(140, 24, 4, '#fff')
    return svg('팬데믹: 마스크를 쓴 사람과 떠다니는 바이러스', b, d)

def umbrella(x, y, rot):
    return g(path('M-22 0 Q-22 -26 0 -26 Q22 -26 22 0 Q15 -7 11 0 Q7 -7 0 0 Q-7 -7 -11 0 Q-15 -7 -22 0Z', '#E0594A') + line(0, -26, 0, 22, '#5A4A40', 2.4) + path('M0 22 q0 8 -7 7', 'none', 'stroke="#5A4A40" stroke-width="2.4" stroke-linecap="round"'),
             'translate(%g %g) rotate(%g)' % (x, y, rot))

def dis():
    d = lg('dsS', [(0, '#3E5568'), (.6, '#7B97A9'), (1, '#B5C9D3')])
    b = rect(0, 0, 400, 150, 'url(#dsS)')
    b += cloud(60, 26, 1.5, '#2F4152', .95) + cloud(210, 18, 1.7, '#34475A', .95) + cloud(340, 30, 1.4, '#2C3C4C', .95) + cloud(130, 52, .9, '#51677A', .9)
    # 소용돌이
    b += path('M40 70 q40 -26 76 -6 q30 18 4 36 q-26 14 -46 -2 q-14 -14 2 -24 q14 -8 24 2', 'none', 'stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".38"')
    b += path('M300 62 q30 -18 56 -2 q24 16 4 30 q-20 10 -34 -2', 'none', 'stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".3"')
    rnd = random.Random(8)
    for _ in range(70):
        x, y = rnd.uniform(0, 400), rnd.uniform(30, 124)
        b += line(x, y, x - 7, y + 15, '#E8F2F7', 1.5, 'opacity=".55"')
    b += poly([(300, 18), (284, 58), (298, 58), (284, 96), (316, 46), (301, 46), (312, 18)], '#FFD54A', 'stroke="#F0A92A" stroke-width="1.5" stroke-linejoin="round"')
    # 휜 나무
    b += path('M92 124 Q86 100 70 80', 'none', 'stroke="#6B4A33" stroke-width="7" stroke-linecap="round"')
    for (cx, cy, r) in [(60, 76, 14), (72, 66, 13), (50, 88, 11)]:
        b += circ(cx, cy, r, '#4E8A63')
    b += circ(66, 72, 5, '#6BA67F', 'opacity=".7"')
    # 집 (지붕이 들뜸)
    x, base, w, h = 200, 126, 68, 44
    b += rect(x, base - h, w, h, '#EBDAC4', 2) + rect(x + 10, base - h * .55, 14, h * .55, '#8A5A3C', 2) + rect(x + 38, base - h * .72, 20, 16, '#9EC3D6', 2)
    b += g(poly([(-6, 0), (w / 2, -26), (w + 6, 0)], '#B24A3C') + rect(w * .64, -26, 8, 16, '#B24A3C', 1), 'translate(%g %g) rotate(-14 %g 0)' % (x + 4, base - h - 12, w / 2))
    for (sx, sy, rr) in [(268, 52, 24), (286, 34, -30), (252, 30, 10)]:
        b += rect(sx, sy, 10, 5, '#B24A3C', 1, 'transform="rotate(%d %g %g)"' % (rr, sx, sy))
    b += umbrella(160, 54, -32)
    # 물
    b += rect(0, 122, 400, 28, '#3F7C98')
    for i in range(0, 420, 40):
        b += path('M%g 126 q10 -9 20 0 t20 0' % (i - 10), 'none', 'stroke="#BFE0EC" stroke-width="2.4" stroke-linecap="round" opacity=".7"')
        b += path('M%g 138 q10 -9 20 0 t20 0' % (i + 8), 'none', 'stroke="#8BC1D6" stroke-width="2.4" stroke-linecap="round" opacity=".7"')
    return svg('태풍·폭우: 지붕이 들뜨는 집과 날아가는 우산', b, d)

def ball(x, y, r):
    out = circ(x, y, r, '#fff', 'stroke="#2B2B33" stroke-width="1.6"')
    pent = lambda cx, cy, rr: poly([(cx + rr * math.cos(math.radians(-90 + i * 72)), cy + rr * math.sin(math.radians(-90 + i * 72))) for i in range(5)], '#2B2B33')
    out += pent(x, y, r * .42)
    for i in range(5):
        a = math.radians(-90 + i * 72)
        out += pent(x + math.cos(a) * r * .95, y + math.sin(a) * r * .95, r * .28)
        out += line(x + math.cos(a) * r * .42, y + math.sin(a) * r * .42, x + math.cos(a) * r * .7, y + math.sin(a) * r * .7, '#2B2B33', 1.4)
    return g(out, '', 'clip-path="url(#wcClip%d)"' % int(x)) if False else out

def wc():
    d = lg('wcS', [(0, '#15234B'), (1, '#355AA6')]) + rg('wcL', [(0, '#FFF6C9', .95), (1, '#FFF6C9', 0)])
    b = rect(0, 0, 400, 150, 'url(#wcS)')
    for (x, y) in [(40, 22), (360, 22)]:
        b += circ(x, y, 40, 'url(#wcL)') + rect(x - 2, y, 4, 70, '#2B3C66') + rect(x - 18, y - 10, 36, 20, '#2B3C66', 3)
        for i in range(3):
            for j in range(2):
                b += circ(x - 10 + i * 10, y - 4 + j * 8, 3.2, '#FFF6C9')
    # 관중
    rnd = random.Random(12)
    b += rect(0, 84, 400, 30, '#1D2C57')
    cols = ['#E0594A', '#fff', '#F4C54F', '#7FB6F2', '#E0594A', '#fff']
    for i, x in enumerate(range(6, 400, 11)):
        yy = 92 + (i % 3) * 3.5
        b += circ(x, yy, 4.2, rnd.choice(['#F2C7A5', '#D9A57C', '#F2C7A5', '#B98462'])) + rect(x - 4.5, yy + 4, 9, 14, rnd.choice(cols), 3)
        if i % 4 == 1:
            b += line(x - 4, yy + 6, x - 8, yy - 6, '#F2C7A5', 2.4) + line(x + 4, yy + 6, x + 8, yy - 6, '#F2C7A5', 2.4)
    for x, c in [(70, '#E0594A'), (170, '#fff'), (290, '#E0594A')]:
        b += line(x, 66, x, 98, '#C9C9D6', 2) + poly([(x, 66), (x + 22, 71), (x, 78)], c)
    # 잔디
    b += rect(0, 112, 400, 38, '#3E9B57')
    for i in range(0, 400, 80):
        b += rect(i, 112, 40, 38, '#46A862')
    b += path('M0 140 L400 140', 'none', 'stroke="#fff" stroke-width="2" opacity=".6"') + circ(120, 140, 24, 'none', 'stroke="#fff" stroke-width="2" opacity=".5"')
    # 골대
    b += poly([(296, 124), (386, 124), (374, 88), (306, 88)], '#fff', 'opacity=".16"')
    for k in range(9):
        b += line(306 + k * 8.5, 88, 296 + k * 11.2, 124, '#fff', 1, 'opacity=".5"')
    for k in range(5):
        yy = 88 + k * 9
        b += line(306 - (k * 2.5), yy, 374 + (k * 2.5), yy, '#fff', 1, 'opacity=".5"')
    b += rect(294, 84, 6, 44, '#fff', 2) + rect(380, 84, 6, 44, '#fff', 2) + rect(294, 84, 92, 6, '#fff', 2)
    # 공
    b += path('M170 118 Q215 40 262 70', 'none', 'stroke="#fff" stroke-width="2.5" stroke-dasharray="2 7" stroke-linecap="round" opacity=".7"')
    b += ball(272, 76, 15)
    b += confetti(5, 40, (10, 0, 390, 80), ['#E0594A', '#fff', '#F4C54F', '#7FB6F2'], (3, 6))
    b += sparkle(226, 50, 7, '#fff')
    return svg('월드컵: 골대로 날아가는 공과 응원하는 관중', b, d)

def lot():
    d = rg('ltS', [(0, '#B58CE8', 1), (1, '#4A3485', 1)], .45, .4, .9) + rg('ltG', [(0, '#fff', .9), (1, '#fff', .25)], .35, .3, .8)
    b = rect(0, 0, 400, 150, '#4A3485') + rect(0, 0, 400, 150, 'url(#ltS)')
    b += confetti(21, 70, (0, 0, 400, 150), ['#F4C54F', '#FF8FB1', '#7FD6F0', '#fff', '#9BE08A'], (3, 7))
    # 추첨기
    b += poly([(98, 140), (182, 140), (170, 108), (110, 108)], '#E9B44C') + rect(92, 138, 96, 8, '#C98F2E', 3) + rect(122, 118, 36, 12, '#C98F2E', 3)
    b += circ(140, 68, 46, 'url(#ltG)', 'stroke="#fff" stroke-width="2.5" opacity=".95"') + rect(130, 20, 20, 6, '#E9B44C', 3)
    cols = ['#F4C54F', '#5BA7E8', '#E0594A', '#6DB77F', '#B07CD9', '#FF8FB1']
    pos = [(120, 78, 0, '7'), (140, 90, 1, '23'), (160, 80, 2, '14'), (126, 56, 3, '38'), (152, 58, 4, '5'), (140, 68, 5, '31'), (110, 66, 1, '19'), (168, 66, 0, '42')]
    for (x, y, c, n) in pos:
        b += circ(x, y, 10.5, cols[c]) + circ(x - 3, y - 3.5, 3, '#fff', 'opacity=".5"') + circ(x, y, 6.6, '#fff', 'opacity=".92"') + text(x, y + 3.4, n, 8.6 if len(n) == 1 else 7.6, '#3A322E', extra='font-weight="700"')
    b += path('M108 40 q-10 30 -2 50', 'none', 'stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".5"')
    # 당첨 번호 줄
    b += rect(214, 70, 164, 52, '#FFF4D6', 14, 'stroke="#E9B44C" stroke-width="3"')
    for i, (n, c) in enumerate([('7', 0), ('14', 2), ('23', 1), ('38', 3)]):
        x = 236 + i * 38
        b += circ(x, 96, 16, cols[c]) + circ(x - 5, 90, 4.5, '#fff', 'opacity=".5"') + circ(x, 96, 10.5, '#fff') + text(x, 100.5, n, 12.5, '#3A322E', extra='font-weight="700"')
    b += text(296, 60, '1등 당첨!', 21, '#FFE48A')
    b += coin(206, 124, 9) + coin(392, 132, 8) + coin(384, 52, 7) + sparkle(220, 36, 8, '#fff') + sparkle(372, 28, 6, '#FFE48A') + sparkle(60, 40, 6, '#FFE48A')
    return svg('복권 열풍: 번호 공이 든 추첨기와 당첨 번호', b, d)

def envelope(x, y, w, h, rot, seed=0):
    o = rect(-w / 2, -h / 2, w, h, '#D63D35', 5) + poly([(-w / 2, -h / 2), (0, h * .08), (w / 2, -h / 2)], '#B9302A', 'stroke-linejoin="round"')
    o += circ(0, h * .06, w * .15, '#F4C54F') + text(0, h * .06 + w * .055, '₩', w * .16, '#B9302A', extra='font-weight="700"')
    o += rect(-w / 2 + 4, h / 2 - 7, w - 8, 3, '#F4C54F', 1.5, 'opacity=".8"')
    return g(o, 'translate(%g %g) rotate(%g)' % (x, y, rot))

def sup():
    d = lg('spS', [(0, '#FFD9C2'), (1, '#FFF4EA')])
    b = rect(0, 0, 400, 150, 'url(#spS)')
    b += cloud(70, 24, .7, '#fff', .85) + cloud(330, 18, .6, '#fff', .8)
    b += confetti(3, 36, (0, 0, 400, 100), ['#F4C54F', '#FF8FB1', '#E0594A', '#fff'], (3, 6))
    b += rect(0, 128, 400, 22, '#E6C7A6') + rect(0, 128, 400, 4, '#D3B08B')
    b += envelope(110, 38, 46, 62, -18) + envelope(206, 30, 58, 76, 8) + envelope(300, 46, 44, 58, 20)
    for (x, y, r) in [(160, 70, 9), (262, 78, 10), (60, 80, 8), (350, 92, 8), (222, 100, 7), (140, 96, 6)]:
        b += coin(x, y, r)
    cols = ['#5BA7E8', '#6DB77F', '#B07CD9', '#F2A04A', '#E0594A', '#3FA6A0']
    for i, x in enumerate([40, 100, 160, 240, 300, 360]):
        b += person(x, 142, 40, cols[i], skin=['#F2C7A5', '#D9A57C', '#F2C7A5', '#B98462', '#F2C7A5', '#D9A57C'][i], hair=['#3A2A22', '#2B2B33', '#6B3F2A', '#3A2A22', '#2B2B33', '#5A4030'][i])
    b += sparkle(60, 30, 6, '#fff') + sparkle(372, 30, 6, '#fff') + sparkle(160, 14, 5, '#F4C54F')
    return svg('재난지원금: 하늘에서 내려오는 빨간 봉투와 올려다보는 사람들', b, d)

def ai():
    d = lg('aiS', [(0, '#1B1A4A'), (1, '#4331A0')]) + rg('aiG', [(0, '#7FE8FF', .55), (1, '#7FE8FF', 0)])
    b = rect(0, 0, 400, 150, 'url(#aiS)')
    rnd = random.Random(30)
    for i in range(7):
        y = 14 + i * 20
        x0 = rnd.choice([0, 20, 360])
        b += path('M%g %g h%g l10 10 h%g' % (x0, y, rnd.randint(30, 70), rnd.randint(20, 50)), 'none', 'stroke="#7FE8FF" stroke-width="1.4" opacity=".28"')
        b += circ(x0, y, 2.6, '#7FE8FF', 'opacity=".55"')
    for x in (30, 366):
        b += circ(x, 76, 4, '#7FE8FF', 'opacity=".5"')
    # 코드 창
    b += rect(30, 28, 112, 84, '#12113A', 9, 'stroke="#7F73E8" stroke-width="2"') + rect(30, 28, 112, 16, '#2A2672', 9) + circ(42, 36, 3, '#E0594A') + circ(52, 36, 3, '#F4C54F') + circ(62, 36, 3, '#6DB77F')
    for i, (w, c, ind) in enumerate([(54, '#7FE8FF', 0), (38, '#B07CD9', 12), (62, '#F4C54F', 12), (30, '#6DB77F', 24), (50, '#FF8FB1', 12), (24, '#7FE8FF', 0)]):
        b += rect(40 + ind, 52 + i * 10, w, 4.5, c, 2.2, 'opacity=".9"')
    # 로봇
    b += circ(200, 80, 70, 'url(#aiG)')
    b += rect(192, 8, 16, 14, '#C7D2F2', 3) + circ(200, 8, 6.5, '#FF8FB1') + circ(198, 6, 2, '#fff', 'opacity=".7"')
    b += rect(176, 126, 48, 26, '#C7D2F2', 8) + rect(150, 134, 100, 24, '#E8EEF9', 12)
    b += rect(160, 24, 80, 68, '#E8EEF9', 22) + rect(150, 46, 12, 22, '#B6C4EA', 4) + rect(238, 46, 12, 22, '#B6C4EA', 4)
    b += rect(168, 36, 64, 44, '#24235A', 15)
    b += circ(186, 56, 8, '#7FE8FF') + circ(214, 56, 8, '#7FE8FF') + circ(186, 56, 12, '#7FE8FF', 'opacity=".25"') + circ(214, 56, 12, '#7FE8FF', 'opacity=".25"') + circ(188.5, 53.5, 2.6, '#fff') + circ(216.5, 53.5, 2.6, '#fff')
    b += path('M188 68 Q200 78 212 68', 'none', 'stroke="#7FE8FF" stroke-width="3.2" stroke-linecap="round"')
    b += rect(164, 30, 72, 7, '#fff', 3.5, 'opacity=".5"')
    # 칩
    b += rect(268, 40, 76, 76, '#2A2672', 12, 'stroke="#7F73E8" stroke-width="2"')
    for i in range(5):
        b += rect(278 + i * 13, 32, 5, 8, '#B6A8FF', 1.5) + rect(278 + i * 13, 116, 5, 8, '#B6A8FF', 1.5) + rect(260, 50 + i * 13, 8, 5, '#B6A8FF', 1.5) + rect(344, 50 + i * 13, 8, 5, '#B6A8FF', 1.5)
    b += rect(284, 56, 44, 44, '#12113A', 8) + text(306, 88, 'AI', 25, '#7FE8FF')
    b += sparkle(256, 22, 6, '#fff') + sparkle(150, 110, 5, '#7FE8FF') + sparkle(372, 28, 5, '#fff') + sparkle(20, 128, 5, '#7FE8FF')
    return svg('AI 혁명: 웃고 있는 로봇과 코드 창, AI 칩', b, d)

SCENES = {'pan': pan, 'dis': dis, 'wc': wc, 'lot': lot, 'sup': sup, 'ai': ai}
