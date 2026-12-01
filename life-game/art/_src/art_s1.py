from art_lib import *

def house(x, base, w, h, wall, roof, door='#8A5A3C', win='#FFE6A0', chim=True):
    rh = h * .5
    out = ''
    if chim:
        out += rect(x + w * .66, base - h - rh * .75, w * .13, rh * .7, roof, 1)
    out += rect(x, base - h, w, h, wall, 2)
    out += poly([(x - w * .08, base - h + 1), (x + w / 2, base - h - rh), (x + w * 1.08, base - h + 1)], roof)
    out += rect(x + w * .14, base - h * .55, w * .22, h * .55, door, 2)
    out += rect(x + w * .52, base - h * .72, w * .28, h * .3, win, 2)
    out += line(x + w * .66, base - h * .72, x + w * .66, base - h * .42, wall, 1.4)
    return out

def bank(x, base, w, h, wall, shade, roof, step):
    ph = h * .3
    out = rect(x - 6, base - 6, w + 12, 6, step, 2) + rect(x - 2, base - 12, w + 4, 6, step, 2)
    cols = 5
    cw = w / cols
    out += rect(x, base - h + ph, w, h - ph - 12, wall, 1)
    for i in range(cols):
        out += rect(x + i * cw + cw * .22, base - h + ph + 6, cw * .56, h - ph - 24, shade, 3)
    out += rect(x - 4, base - h + ph - 8, w + 8, 8, roof, 2)
    out += poly([(x - 6, base - h + ph - 8), (x + w / 2, base - h - 2), (x + w + 6, base - h + ph - 8)], roof)
    out += circ(x + w / 2, base - h + ph * .55, 6.5, wall) + text(x + w / 2, base - h + ph * .55 + 4, '₩', 10, roof, extra='font-weight="700"')
    return out

def gauge(cx, cy, r, needle_deg, segs, hub='#3A322E', track='#fff'):
    def pt(a, rr):
        return cx + rr * math.cos(math.radians(a)), cy - rr * math.sin(math.radians(a))
    out = path('M%g %g A%g %g 0 0 1 %g %g' % (*pt(180, r), r, r, *pt(0, r)), 'none', 'stroke="%s" stroke-width="22" stroke-linecap="round" opacity=".9"' % track)
    for a0, a1, col in segs:
        out += path('M%g %g A%g %g 0 0 1 %g %g' % (*pt(a0, r), r, r, *pt(a1, r)), 'none', 'stroke="%s" stroke-width="13" stroke-linecap="butt"' % col)
    for a in range(0, 181, 30):
        out += line(*pt(a, r + 14), *pt(a, r + 19), '#5B6670', 2)
    nx, ny = pt(needle_deg, r - 6)
    out += line(cx, cy, nx, ny, hub, 4.5) + circ(cx, cy, 8, hub) + circ(cx, cy, 3, '#fff')
    return out

def boom():
    d = lg('bmS', [(0, '#FFD59A'), (1, '#FFF4DE')]) + rg('bmH', [(0, '#FFF2B0', 1), (1, '#FFF2B0', 0)])
    b = rect(0, 0, 400, 150, 'url(#bmS)')
    b += circ(330, 40, 52, 'url(#bmH)') + circ(330, 40, 20, '#FFC84A')
    b += cloud(262, 28, .8, '#fff', .9) + cloud(60, 14, .55, '#fff', .75)
    base = 124
    for i, (x, w, h, c, s) in enumerate([(208, 32, 58, '#5E8F94', '#44727A'), (243, 28, 84, '#44727A', '#355E66'), (274, 36, 48, '#CC9262', '#B57A4C'), (313, 30, 72, '#5E8F94', '#44727A'), (346, 38, 96, '#44727A', '#355E66')]):
        b += building(x, base, w, h, c, s, cols=3, rows=max(3, h // 16), lit='#FFE9A8', dark='#7BA6AB' if c != '#CC9262' else '#E0B48C', seed=i + 3)
    b += rect(0, base, 400, 150 - base, '#E4CFAE')
    b += rect(0, base, 400, 4, '#D3BC96')
    b += rect(24, 20, 170, 104, '#FFFDF6', 12, 'opacity=".96"') + rect(24, 20, 170, 104, 'none', 12, 'stroke="#E9DAC0" stroke-width="2"')
    b += line(36, 108, 182, 108, '#E3D6BF', 2)
    for i, hh in enumerate([16, 28, 40, 54, 70]):
        x = 40 + i * 28
        b += rect(x, 108 - hh, 20, hh, '#74B884', 4) + rect(x, 108 - hh, 20, 5, '#56A06A', 3)
    b += path('M40 86 L74 70 L104 76', 'none', 'stroke="#2F8F55" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"')
    b += arrow(104, 76, 172, 34, '#2F8F55', 5.5, 13)
    b += coin(196, 58, 10) + coin(212, 88, 8) + coin(184, 100, 7)
    b += sparkle(150, 30, 7, '#FFC84A') + sparkle(236, 48, 6, '#fff') + sparkle(176, 14, 5, '#FFC84A')
    return svg('경제 호황: 올라가는 그래프와 도시의 아침', b, d)

def bust():
    d = lg('bsS', [(0, '#AEBBC8'), (1, '#E4E9ED')])
    b = rect(0, 0, 400, 150, 'url(#bsS)')
    b += cloud(280, 26, 1.05, '#7F8C99', .95) + cloud(340, 40, .8, '#6C7A87', .95) + cloud(230, 46, .7, '#8B97A3', .9) + cloud(40, 20, .7, '#8B97A3', .85)
    base = 124
    for i, (x, w, h, c, s) in enumerate([(208, 32, 52, '#66737F', '#55616C'), (243, 28, 78, '#55616C', '#46515B'), (274, 36, 44, '#7E8B97', '#6D7985'), (313, 30, 66, '#66737F', '#55616C'), (346, 38, 88, '#55616C', '#46515B')]):
        b += building(x, base, w, h, c, s, cols=3, rows=max(3, h // 16), lit='#F1D58A', dark='#4A555F', seed=i + 9, litp=.14)
    b += rect(0, base, 400, 150 - base, '#CFC4B4') + rect(0, base, 400, 4, '#BDB09E')
    rnd = random.Random(4)
    for _ in range(46):
        x, y = rnd.uniform(0, 400), rnd.uniform(30, 120)
        b += line(x, y, x - 5, y + 11, '#fff', 1.3, 'opacity=".55"')
    b += rect(24, 20, 170, 104, '#FFFDF6', 12, 'opacity=".95"') + rect(24, 20, 170, 104, 'none', 12, 'stroke="#DDD6CC" stroke-width="2"')
    b += line(36, 108, 182, 108, '#E3DCD0', 2)
    for i, hh in enumerate([70, 56, 42, 30, 18]):
        x = 40 + i * 28
        b += rect(x, 108 - hh, 20, hh, '#E5857A', 4) + rect(x, 108 - hh, 20, 5, '#CC6A5E', 3)
    b += path('M40 36 L74 48 L104 44', 'none', 'stroke="#C2473A" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"')
    b += arrow(104, 44, 172, 92, '#C2473A', 5.5, 13)
    b += coin(204, 70, 9, '#E3C06A', '#B28E3A') + line(196, 52, 198, 60, '#fff', 2, 'opacity=".7"') + line(204, 48, 204, 58, '#fff', 2, 'opacity=".7"') + line(212, 52, 210, 60, '#fff', 2, 'opacity=".7"')
    b += coin(186, 106, 7, '#E3C06A', '#B28E3A')
    return svg('경제 불황: 내려가는 그래프와 흐린 도시', b, d)

def hup():
    d = lg('huS', [(0, '#FFA561'), (.55, '#FFC795'), (1, '#FFEBD2')]) + rg('huH', [(0, '#FFF0A8', 1), (1, '#FFF0A8', 0)])
    b = rect(0, 0, 400, 150, 'url(#huS)')
    b += circ(70, 100, 70, 'url(#huH)') + circ(70, 100, 26, '#FFD561')
    b += cloud(300, 24, .8, '#FFF4E6', .85) + cloud(160, 18, .55, '#FFF4E6', .7)
    base = 124
    for i, (x, w, h, c, s) in enumerate([(120, 40, 44, '#E58A58', '#CD7547'), (166, 42, 66, '#D87349', '#BF5F38'), (214, 44, 90, '#C86038', '#AE4D2A'), (262, 46, 112, '#B84F2C', '#9E3F20')]):
        b += building(x, base, w, h, c, s, cols=3, rows=h // 17, lit='#FFE9B0', dark='#E7A47E' if i < 2 else '#CF8C6A', seed=i + 20, litp=.6)
    b += rect(0, base, 400, 150 - base, '#D8B592') + rect(0, base, 400, 4, '#C4A07C')
    b += house(26, base, 54, 36, '#FFF0DC', '#C4553A')
    b += arrow(78, 106, 340, 24, '#E04A3A', 11, 24)
    b += rect(318, 36, 70, 30, '#FFF8EA', 9, 'transform="rotate(-6 353 51)"') + text(353, 58, '+18%', 17, '#D83F30', extra='transform="rotate(-6 353 51)"')
    b += sparkle(300, 20, 6, '#fff') + sparkle(110, 60, 5, '#fff')
    return svg('집값 폭등: 하늘로 치솟는 아파트와 화살표', b, d)

def hdn():
    d = lg('hdS', [(0, '#B9B8CC'), (1, '#E9E7F0')])
    b = rect(0, 0, 400, 150, 'url(#hdS)')
    b += cloud(80, 28, 1, '#8F8EA6', .9) + cloud(300, 22, .9, '#9D9CB2', .9) + cloud(200, 40, .6, '#A9A8BC', .8)
    base = 118
    b += house(30, base + 14, 64, 46, '#EADCC6', '#8E6E63', chim=True)
    b += house(196, base + 20, 52, 40, '#E5D2BE', '#7F625A', chim=False)
    b += rect(0, base, 400, 150 - base, '#B9A98E') + rect(0, base, 400, 5, '#A5957A')
    for i in range(10):
        b += rect(8 + i * 41, base + 8, 22, 3, '#A5957A', 1.5)
    b += rect(128, 82, 5, 52, '#7A5A3F', 2) + rect(106, 74, 50, 24, '#FFF3E0', 4, 'stroke="#C9B79B" stroke-width="2"') + text(131, 91, '급매', 14, '#C23A2C')
    b += rect(268, 86, 4, 42, '#7A5A3F', 2) + rect(250, 80, 40, 18, '#FFF3E0', 3, 'stroke="#C9B79B" stroke-width="2"') + text(270, 93, '매매', 11, '#C23A2C')
    b += arrow(330, 20, 330, 98, '#C2473A', 12, 26)
    b += rect(300, 98, 64, 26, '#FFF8EA', 9) + text(332, 116, '−15%', 15, '#C2473A')
    rnd = random.Random(6)
    for _ in range(8):
        x, y = rnd.uniform(10, 390), rnd.uniform(30, 110)
        b += path('M%g %g q4 -7 9 0 q-4 7 -9 0z' % (x, y), '#D68B52', 'opacity=".8" transform="rotate(%d %g %g)"' % (rnd.randint(0, 90), x, y))
    return svg('집값 폭락: 급매 푯말과 내려가는 화살표', b, d)

def rup():
    d = lg('ruS', [(0, '#B5D3EA'), (1, '#EEF6FB')])
    b = rect(0, 0, 400, 150, 'url(#ruS)')
    b += cloud(70, 24, .8, '#fff', .9) + cloud(230, 20, .6, '#fff', .8)
    base = 128
    b += rect(0, base, 400, 22, '#C9D9E3') + rect(0, base, 400, 4, '#B3C7D4')
    b += bank(34, base, 132, 94, '#F6F1E7', '#E1D8C6', '#C7BBA3', '#D9CFBB')
    b += gauge(290, 112, 62, 28, [(180, 120, '#6DB77F'), (120, 60, '#F2C14E'), (60, 0, '#E0594A')])
    b += text(290, 142, '금리', 13, '#3A4A5A')
    b += arrow(372, 64, 372, 14, '#E0594A', 9, 20)
    b += text(212, 70, '%', 34, '#E0594A', extra='opacity=".9"') + sparkle(196, 34, 6, '#fff')
    return svg('금리 인상: 은행과 빨간 영역을 가리키는 금리 계기판', b, d)

def rdn():
    d = lg('rdS', [(0, '#BFE8D4'), (1, '#F1FBF5')])
    b = rect(0, 0, 400, 150, 'url(#rdS)')
    b += cloud(70, 24, .8, '#fff', .9) + cloud(230, 20, .6, '#fff', .8)
    base = 128
    b += rect(0, base, 400, 22, '#CDE5D6') + rect(0, base, 400, 4, '#B6D2C1')
    b += bank(34, base, 132, 94, '#F6F1E7', '#E1D8C6', '#B8C4A4', '#D9CFBB')
    b += gauge(290, 112, 62, 152, [(180, 120, '#4FAE79'), (120, 60, '#F2C14E'), (60, 0, '#E0594A')])
    b += text(290, 142, '금리', 13, '#3A5A4A')
    b += arrow(372, 14, 372, 64, '#2F9E6E', 9, 20)
    b += g(rect(-24, -13, 48, 26, '#FFF7DD', 5, 'stroke="#E0B84E" stroke-width="2" stroke-dasharray="4 3"') + text(0, 5, '쿠폰', 13, '#C9892B'), 'translate(196 52) rotate(-8)')
    b += g(path('M-14 -6 h28 l-3 24 h-22z', '#F2A6BF') + path('M-7 -6 q0 -10 7 -10 q7 0 7 10', 'none', 'stroke="#C9738F" stroke-width="2.4" stroke-linecap="round"') + circ(0, 6, 3.5, '#fff'), 'translate(198 104) rotate(5)')
    b += sparkle(236, 28, 6, '#fff') + sparkle(160, 30, 5, '#fff')
    return svg('금리 인하: 은행과 초록 영역을 가리키는 금리 계기판', b, d)

SCENES = {'boom': boom, 'bust': bust, 'hup': hup, 'hdn': hdn, 'rup': rup, 'rdn': rdn}
