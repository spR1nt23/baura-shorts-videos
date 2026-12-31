"""Ships + sea kit for the Carroll A. Deering case (long format, 1920x1080)."""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../2026-12-29'))
from lib import *
SKY = {'day': ('#6fa3bd', '#e6efe6', '#2f6274'), 'grey': ('#5a6b76', '#c3cbc8', '#33505a'), 'dawn': ('#5d6f92', '#f3c58f', '#3f5a68'), 'dusk': ('#2b3155', '#e08f5e', '#33405e'), 'night': ('#070d1c', '#2b4560', '#10293a'), 'trop': ('#3f9fc0', '#e4f3e3', '#1f8a93'), 'storm': ('#1d262d', '#5d6d72', '#22393f')}
CAP = '#1a120c'
def sky(k, hz=560, sun=None, seed=2):
    a, b, _ = SKY[k]; r = random.Random(seed)
    s = f'<defs><linearGradient id="k{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>' + R(0, 0, 1920, hz+3, f'url(#k{k})')
    if k == 'night': s += ''.join(C(r.uniform(0, 1920), r.uniform(0, hz*.85), r.uniform(1, 3.4), '#fff', op=.75) for _ in range(110)) + C(1560, 170, 50, '#f2e6c0') + C(1560, 170, 170, 'url(#glow)', op=.5)
    if k in ('dusk', 'dawn'): sx = sun or 1450; s += C(sx, hz-20, 270, 'url(#glow)') + C(sx, hz-30, 62, '#ffe3a3')
    if k in ('day', 'trop', 'grey', 'storm'):
        for _ in range(6):
            x, y, q = r.uniform(0, 1900), r.uniform(60, hz*.55), r.uniform(.7, 1.6); c = '#10181d' if k == 'storm' else '#fff'
            s += G(f'<ellipse cx="0" cy="0" rx="150" ry="26" fill="{c}"/><ellipse cx="-40" cy="-22" rx="70" ry="30" fill="{c}"/><ellipse cx="46" cy="-16" rx="60" ry="24" fill="{c}"/>', x, y, q).replace('<g ', '<g opacity=".4" ', 1)
    return s
def water(k, hz=560, big=1):
    s = R(0, hz, 1920, 1080-hz, SKY[k][2])
    for i in range(14): s += P(f'M{-160+(i*71) % 130} {hz+22+i*38}' + f'q{45*big} {-14*big} {90*big} 0t{90*big} 0'*12, 'none', '#fff', 4, .1+.02*(i % 5))
    if k in ('dusk', 'dawn'): s += ''.join(R(1450-90+i*9, hz+14+i*30, 180-i*14, 7, '#ffd9a0', 4, op=.5) for i in range(8))
    return s
def schooner(x, y, sc=1, flip=1, rot=0, sails=True, tint=None, name=False):
    """five-masted schooner, waterline at y, about 1150 units long, bow to the right"""
    h, s2, sh = tint or ('#1c1a1d', '#f0e6cd', '#cdbd98'); s = ''
    M = (-380, -205, -30, 145, 320)
    for m in M: s += L(m, -60, m, -610, '#4a3220', 13) + L(m-2, -600, m-172, -70, '#2a1d14', 3, op=.55) + L(m, -600, m+80, -70, '#2a1d14', 2, op=.45)
    s += L(470, -100, 660, -170, '#4a3220', 13) + ''.join(L(320, -600+i*70, 650-i*70, -166+i*22, '#2a1d14', 3, op=.6) for i in range(3))
    if sails:
        for i, m in enumerate(M):
            w = 158 if i else 176
            s += P(f'M{m-8} -112L{m-w} -124Q{m-w+10} -300 {m-w+42} -470L{m-8} -412Q{m-26} -260 {m-8} -112z', s2) + P(f'M{m-w} -124Q{m-w+10} -300 {m-w+42} -470L{m-w+66} -463Q{m-w+38} -300 {m-w+30} -122z', sh, op=.8)
            s += P(f'M{m-10} -424L{m-w+48} -484L{m-10} -592z', sh) + L(m, -110, m-w-6, -122, '#4a3220', 9) + L(m, -410, m-w+38, -476, '#4a3220', 8)
        for i in range(3): s += P(f'M{338+i*8} {-540+i*90}L{640-i*78} {-172+i*22}Q{470-i*40} {-190+i*14} {372-i*6} {-150}z', (s2, sh, s2)[i])
    else: s += ''.join(R(m-150, -128, 148, 22, sh, 9) + L(m, -112, m-160, -122, '#4a3220', 9) for m in M)
    s += P('M-560 -96Q-300 -62 0 -62T480 -110L520 -118Q490 -30 440 14H-470Q-540 -20 -560 -96z', h) + P('M-560 -96Q-300 -62 0 -62T480 -110L520 -118L516 -106Q300 -54 0 -50T-556 -82z', '#e8dcc0') + P('M-500 -14Q-480 14 -470 14H440Q458 0 470 -20z', '#7a2f22')
    s += R(-520, -128, 130, 44, '#e8dcc0') + R(-100, -92, 90, 30, '#e8dcc0') + ''.join(R(-506+i*30, -116, 16, 18, '#2c2018') for i in range(4))
    if name: s += T(-370, -28, 'CARROLL A. DEERING', 26, '#e8dcc0')
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({sc*flip} {sc})">{s}</g>'
SIL = ('#120f12', '#241d20', '#1b1618')
def foam(x, y, w, op=.85): return P(f'M{x-w/2} {y}' + 'q18 -16 36 0t36 0'*int(w/72), 'none', '#fff', 11, op)
def breakers(seed=1, y0=640, y1=880, n=26):
    r = random.Random(seed); s = ''
    for i in range(n): x, y = r.uniform(-40, 1900), y0+(y1-y0)*i/n; w = r.uniform(120, 340); s += P(f'M{x} {y}q{w*.25} -{w*.16} {w*.5} -{w*.06}t{w*.5} {w*.04}q-{w*.5} {w*.05} -{w} {w*.02}z', '#fff', op=r.uniform(.45, .9))
    return s
def lightship(x, y, sc=1, flip=1):
    s = P('M-330 -120Q0 -76 330 -130Q316 -20 280 16H-290Q-320 -20 -330 -120z', '#a5342a') + B(0, 0, 'CAPE LOOKOUT', 78, CREAM, maxw=440) + R(-120, -190, 220, 100, '#e8dcc0') + ''.join(R(-100+i*50, -166, 28, 32, '#223') for i in range(4))
    for m in (-180, 170): s += R(m-8, -420, 16, 330, '#3a2a1c') + R(m-34, -470, 68, 56, '#2a2320', 6) + R(m-24, -462, 48, 40, '#ffe49a') + C(m, -442, 110, 'url(#glow)')
    s += R(10, -280, 44, 96, '#2a2320')
    return f'<g transform="translate({x} {y}) scale({sc*flip} {sc})">{s}</g>' if flip > 0 else f'<g transform="translate({x} {y}) scale({sc})">{s}</g>'
def steamer(x, y, sc=1, flip=1, smoke=True, dark=False, name=''):
    c, c2 = ('#121114', '#1d1b20') if dark else ('#26282c', '#ddd2b6')
    s = (''.join(C(-40-i*62, -330-i*20, 34+i*11, '#3b3836', op=.55-i*.07) for i in range(7)) if smoke else '') + P('M-470 -110H-330L-310 -80H290L320 -130H480Q470 -30 430 14H-430Q-466 -30 -470 -110z', c) + R(-110, -190, 240, 112, c2) + R(-70, -240, 150, 54, c2) + ''.join(R(-92+i*44, -166, 22, 26, '#ffdf94' if dark else '#20282c') for i in range(5)) + R(-26, -330, 58, 96, '#5b2620' if not dark else '#17151a') + ''.join(R(m-6, -330, 12, 260, '#3a2a1c' if not dark else c) + L(m, -300, m+90, -110, '#241c17', 4) + L(m, -300, m-90, -110, '#241c17', 4) for m in (-280, 270))
    if name: s += T(0 if flip > 0 else 0, -20, name, 50, CREAM)
    return f'<g transform="translate({x} {y}) scale({sc*flip} {sc})">{s}</g>'
def rowboat(x, y, sc=1, n=5, sail=False, rot=0, col='#e8dcc0', man='#141012'):
    s = ''.join(C(-150+i*(300/max(n-1, 1)), -96, 20, man) + P(f'M{-176+i*(300/max(n-1, 1))} -30Q{-172+i*(300/max(n-1, 1))} -76 {-150+i*(300/max(n-1, 1))} -76T{-124+i*(300/max(n-1, 1))} -30z', man) for i in range(n)) if n else ''
    s += P('M-240 -50Q0 -14 250 -60Q220 20 160 34H-160Q-216 20 -240 -50z', col, INK, 5) + ''.join(L(-90+i*90, -20, -150+i*90, 66, '#a97b45', 9) for i in range(3 if n else 0))
    return G(s, x, y, sc, rot)
def coastmap(pins=(), extra=''):
    """schematic North Carolina coast (not to scale)"""
    s = R(0, 0, 1920, 1080, '#4f7f8d') + ''.join(L(0, i*135, 1920, i*135, '#fff', 2, op=.13) + L(i*160, 0, i*160, 1080, '#fff', 2, op=.13) for i in range(13))
    s += P('M0 0H880L900 90L850 150L930 230L800 300L910 350L760 420L800 500L640 560L700 620L520 690L470 780L330 830L250 960L160 1080H0z', '#d3c096', INK, 5)
    s += P('M930 0Q1010 150 1060 290T1130 470L1090 520Q960 590 850 690Q800 730 760 790Q700 800 560 860', 'none', '#efe3c6', 17) + P('M930 0Q1010 150 1060 290T1130 470L1090 520Q960 590 850 690Q800 730 760 790Q700 800 560 860', 'none', INK, 3, .5)
    s += T(430, 330, 'NORTH CAROLINA', 52, INK, op=.75, ls=4) + T(1480, 170, 'ATLANTIC OCEAN', 54, '#e9f0ea', op=.8, ls=5)
    for x, y, t, c, side in pins:
        w = tw(t, 'Bebas Neue', 58)+40; xx = 28 if side > 0 else -28-w
        s += pin(x, y, c) + G(R(xx, -38, w, 72, INK, 8) + B(xx+w/2, 19, t, 58, CREAM), x, y)
    return s + extra
SHOAL = ''.join(f'<ellipse cx="{1190+i*46}" cy="{505+i*20}" rx="{44-i*4}" ry="17" fill="#e9dcae" opacity=".75" transform="rotate(22 {1190+i*46} {505+i*20})"/>' for i in range(5))
def bottle(x, y, sc=1, rot=0, note_=True):
    s = P('M-60 -80Q-60 -150 -28 -180V-290H28V-180Q60 -150 60 -80V240Q60 262 36 262H-36Q-60 262 -60 240z', '#3f7a5c', op=.55) + (G(R(-34, -130, 68, 290, '#efe0b8', 8) + ''.join(L(-22, -100+i*28, 22, -100+i*28, INK, 3, op=.5) for i in range(9)), 0, 30, 1, 5) if note_ else '')
    s += P('M-60 -80Q-60 -150 -28 -180V-290H28V-180Q60 -150 60 -80V240Q60 262 36 262H-36Q-60 262 -60 240z', 'none', '#bfe0cc', 7) + R(-24, -330, 48, 60, '#a9743f', 5) + L(-40, -60, -40, 180, '#fff', 9, op=.5)
    return G(s, x, y, sc, rot)
def cat(x, y, sc=1, col='#5b5a60', flip=1):
    s = P('M-60 90Q-84 -30 -20 -60Q-46 -86 -44 -120L-52 -162L-20 -142H12L42 -162L36 -118Q38 -80 10 -58Q66 -20 56 90z', col) + P('M50 80Q130 80 120 0Q116 -30 134 -44', 'none', col, 20) + C(-20, -112, 7, '#f0d060') + C(14, -112, 7, '#f0d060') + P('M-8 -98h10l-5 7z', '#d58a8a') + ''.join(L(-10*k, -92, -62*k, -98+i*12, '#eee', 2) for k in (1, -1) for i in range(2))
    return f'<g transform="translate({x} {y}) scale({sc*flip} {sc})">{s}</g>'
def cabin(body='', warm=True, ports=True):
    s = R(0, 0, 1920, 1080, '#5a3b22') + ''.join(R(i*120, 0, 114, 760, '#6b482b') for i in range(17)) + R(0, 760, 1920, 320, '#2e1c10') + ''.join(L(0, 800+i*50, 1920, 800+i*50, '#000', 4, op=.3) for i in range(6)) + R(0, 60, 1920, 30, '#3a2515')
    s += ''.join(C(x, 300, 92, BRASS) + C(x, 300, 74, '#7f9aa3') + P(f'M{x-72} 316q36 -14 72 0t72 0', 'none', '#fff', 5, .6) for x in ((330, 1590) if ports else ()))
    return s + (C(960, 420, 700, 'url(#glow)', op=.35) if warm else '') + body
def wheel(x, y, sc=1, broken=False):
    s = ''
    for i in range(8):
        if broken and i in (1, 2, 5): continue
        a = i*math.pi/4; s += L(0, 0, math.cos(a)*230, math.sin(a)*230, '#8a5a30', 22) + C(math.cos(a)*238, math.sin(a)*238, 17, '#a5723f')
    s += C(0, 0, 44, BRASS, INK, 5)
    if broken: s += P('M-150 0A150 150 0 0 1 60 -137M130 75A150 150 0 0 1 -80 127', 'none', '#6b4323', 30) + P('M180 130L260 190L236 214z M210 -190L300 -160L290 -130z', '#8a5a30')
    else: s += C(0, 0, 150, 'none', '#6b4323', 30)
    return G(s, x, y, sc)
def hammer(x, y, sc=1, rot=30): return G(R(-14, -40, 28, 330, '#a97b45', 10) + R(-110, -100, 220, 90, '#4b4f54', 10) + R(-110, -100, 26, 90, '#6d7378', 8) + R(84, -100, 26, 90, '#6d7378', 8), x, y, sc, rot)
def pot(x, y, sc=1, steam=False): return G((''.join(P(f'M{a} -130q-26 -40 0 -80t0 -80', 'none', '#fff', 9, .4) for a in (-50, 0, 50)) if steam else '') + R(-120, -90, 240, 180, '#59636a', 18) + R(-136, -104, 272, 28, '#7b878e', 12) + R(-20, -128, 40, 26, '#2a2320', 8) + P('M-120 -40h-46v40h46M120 -40h46v40h-46', 'none', '#7b878e', 14), x, y, sc)
def capitol(): return R(0, 0, 1920, 1080, 'url(#dawn)') + R(0, 800, 1920, 280, '#6d7f55') + G(R(-620, -120, 1240, 260, '#e8e0cd') + ''.join(R(-590+i*62, -90, 30, 200, '#b9ad92') for i in range(20)) + R(-220, -210, 440, 100, '#f3ecdb') + P('M-250 -205L0 -290L250 -205z', '#d8cdb4') + R(-120, -350, 240, 80, '#e8e0cd') + ''.join(R(-105+i*36, -340, 16, 64, '#b9ad92') for i in range(6)) + P('M-125 -350Q-120 -500 0 -510Q120 -500 125 -350z', '#f3ecdb') + R(-16, -560, 32, 56, '#d8cdb4') + R(-660, 130, 1320, 30, '#cfc4a8'), 960, 690, 1.1)
