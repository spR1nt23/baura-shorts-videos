import json, os
from lib import *
here = os.path.dirname(os.path.abspath(__file__))
def mk(name, scenes):
    out = [{'svg': svg(b, False), 'vo': v, 'move': m} for v, b, m in scenes]
    json.dump({'format': 'short', 'style': 'clean', 'accent': GOLD, 'voice': 'bm_george', 'speed': 1.08, 'scenes': out}, open(f'{here}/{name}.json', 'w'), ensure_ascii=False, indent=0)
    print(name, len(out), sum(len(s['vo'].split()) for s in out))
D, K, Z, RR = (desk(False, k) for k in ('lamp', 'cork', 'teal', 'redg'))
import random
# ---------- SHORT 1: KRYPTOS
def sculpture(hl=False, broken=0, sc=1):
    rnd = random.Random(3); s = '<ellipse cx="0" cy="430" rx="430" ry="36" fill="#000" opacity=".45"/>'
    s += P('M-380 -420Q-180 -350 0 -420T380 -420V420Q180 490 0 420T-380 420z', 'url(#cop)', '#2f4a40', 8)
    for r in range(13):
        for c in range(13):
            x = -330+c*55; y = -330+r*58+ (-1 if (c//6) % 2 else 1)*14*math.sin(c/12*math.pi*2)
            q = r // 3 if r < 12 else 3
            col = '#13231d'
            if q < broken: col = GOLD
            if hl and r >= 10: col = '#ff6b4a'
            s += B(x, y, rnd.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ'), 54, col, op=.95)
    return s
garden = R(0, 0, 1080, 1920, 'url(#nightsky)') + R(0, 1130, 1080, 790, '#1d2620') + ''.join(R(40+i*175, 260, 120, 870, '#1c2a3d') + ''.join(R(60+i*175+(j % 2)*44, 300+j*70, 34, 44, '#f0cf8b', op=.55 if (i*j+i) % 3 else .12) for j in range(11)) for i in range(6))
mk('short1', [
 ("This sculpture stands at the CIA. And nobody has publicly CRACKED its last 97 letters.", garden + C(540, 720, 640, 'url(#glow)', op=.45) + G(sculpture(True), 540, 720, 1.05) + stamp(540, 270, 'UNSOLVED', 130, -5, RED, True), 'in'),
 ("Kryptos went up in 1990, with FOUR secret messages.", D + G(sculpture(), 540, 600, .8) + ''.join(C(270+i*180, 1080, 66, BRASS) + B(270+i*180, 1112, str(i+1), 96, INK) for i in range(4)), 'out'),
 ("Three of them fell.", Z + ''.join(G(R(-370, -100, 740, 200, '#24505a', 16, GOLD, 6) + B(-300, 34, f'PART {i+1}', 100, CREAM, anchor='start') + stamp(200, 0, 'SOLVED', 80, -6, '#7fd0a0'), 540, 360+i*260) for i in range(3)), 'in'),
 ("A CIA analyst did it with PENCIL and paper.", D + note(540, 330, 760, [('NSA, 1992', RED)], -3, 90) + note(540, 630, 760, ['CIA ANALYST', ('PENCIL + PAPER', RED)], 2, 74) + note(540, 980, 760, ['COMPUTER', ('1999', RED)], -2, 74), 'out'),
 ("The fourth beat EVERYONE.", RR + B(540, 420, 'PART 4', 170) + T(540, 620, 'O B K R . . .', 110, GOLD, maxw=800) + stamp(540, 880, '97 LETTERS', 170, -7, '#e2564a'), 'in'),
 ("The artist even gave clues. BERLIN. CLOCK. NORTHEAST.", K + ''.join(note(x, y, 440, [(t, RED)], r, 84) + pin(x, y-76) for x, y, t, r in ((330, 340, 'BERLIN', -5), (740, 560, 'CLOCK', 4), (330, 800, 'EAST', 3), (720, 1030, 'NORTHEAST', -4))), 'out'),
 ("Then, in 2025, two writers searched his papers, at the SMITHSONIAN.", D + ''.join(G(shadow(-330, -110, 660, 220) + R(-330, -110, 660, 220, '#b98b5a', 8) + R(-150, -40, 300, 90, CREAM, 6) + T(0, 24, t, 44, INK, maxw=270), 540, 380+i*250, 1, (0, -2, 1)[i]) for i, t in enumerate(('PAPERS', 'KRYPTOS', 'DRAWINGS'))) + magnifier(760, 640, 130, B(760, 685, 'K4', 130, RED)), 'out'),
 ("The answer was there. He'd left it by ACCIDENT.", D + C(540, 700, 560, 'url(#glow)', op=.5) + ''.join(G(shadow(-340, -50, 680, 100) + R(-340, -50, 680, 100, CREAM) + R(-300, -18, 600, 36, INK), 540, 420+i*140, 1, (-5, 4, -2, 6, -3)[i]) for i in range(5)), 'in'),
 ("They found the message, but NOT the method.", K + note(540, 420, 760, ['MESSAGE', ('FOUND', '#2f6b3c')], -3, 110) + note(540, 880, 760, ['METHOD', ('STILL SECRET', RED)], 3, 110), 'out'),
 ("His own archive, answer included, sold for 962,500 DOLLARS.", D + G(R(-60, -170, 120, 340, '#7a4524', 20) + R(-250, -110, 500, 220, '#9a5d2f', 30) + R(-250, -70, 40, 140, BRASS) + R(210, -70, 40, 140, BRASS) + R(-22, 110, 44, 380, '#7a4524', 18), 540, 470, 1.0, 40) + B(540, 1060, '$962,500', 240, GOLD, maxw=840), 'in'),
 ("So, would you look at the answer, or CRACK it yourself?", garden + C(540, 720, 640, 'url(#glow)', op=.45) + G(sculpture(True), 540, 720, 1.05) + stamp(540, 270, 'LOOK OR CRACK?', 120, -5, RED, True), 'out'),
])
# ---------- SHORT 2: GRUINARD
def isle(sky='dawn', extra='', sheep=0, sign=True):
    sea = {'dawn': '#5f949f', 'nightsky': '#1b2f45', 'dusk': '#5b4a66'}[sky]; g = {'dawn': '#6f8a4c', 'nightsky': '#1d2a24', 'dusk': '#4b4a34'}[sky]
    s = R(0, 0, 1080, 1920, f'url(#{sky})') + R(0, 900, 1080, 1020, sea) + C(800, 420, 60, '#ffe3a3') + C(800, 420, 230, 'url(#glow)')
    s += P('M0 900L140 760L300 850L470 730L640 860L860 740L1080 880V910H0z', '#50656f', op=.6)
    s += P('M60 1090Q160 900 340 890Q480 780 660 860Q900 880 1020 1090Q540 1150 60 1090z', g) + P('M60 1090Q540 1150 1020 1090L980 1120Q540 1185 100 1120z', '#8a7d62')
    for i in range(5): s += P(f'M{-40+i*30} {1220+i*60}' + 'q50 -14 100 0t100 0'*7, 'none', '#fff', 5, .25)
    for i in range(sheep): s += G(C(0, 0, 26, '#f3efe4') + C(28, 4, 24, '#f3efe4') + C(-24, 6, 22, '#f3efe4') + C(56, -10, 15, '#241c17') + L(-14, 24, -14, 48, '#241c17', 7) + L(24, 24, 24, 48, '#241c17', 7), 250+i*125, 985+(i % 2)*42)
    if sign: s += G(R(-12, 0, 24, 230, '#5e3417') + shadow(-190, -230, 380, 240) + R(-190, -230, 380, 240, CREAM, 8, RED, 12) + B(0, -120, 'KEEP', 110, RED) + B(0, -25, 'OUT', 110, RED), 330, 860)
    return s + extra
spore = lambda x, y, r: C(x, y, r, '#a7d36a', op=.9) + C(x, y, r*.45, '#4d7a24')
def soil(n, deep=False):
    rnd = random.Random(5); s = R(0, 0, 1080, 1920, 'url(#dawn)') + R(0, 430, 1080, 90, '#6f8a4c') + R(0, 520, 1080, 340, '#6a4527') + R(0, 860, 1080, 1060, '#432a16')
    for _ in range(60): s += C(rnd.uniform(0, 1080), rnd.uniform(560, 1900), rnd.uniform(5, 16), '#20130a', op=.4)
    for _ in range(n): s += spore(rnd.uniform(140, 940), rnd.uniform(890 if deep else 560, 1200), rnd.uniform(14, 28))
    return s
mk('short2', [
 ("This Scottish island was OFF LIMITS for 48 years. And the reason was invisible.", isle(), 'in'),
 ("In 1942, scientists brought SHEEP here, and a secret weapon.", isle('dusk', person(560, 830, 1.0) + person(690, 840, 1.0), 5, False) + stamp(540, 330, '1942  SECRET', 130, -5, RED, True), 'out'),
 ("It was ANTHRAX.", RR + ''.join(spore(540+math.cos(i*.9)*(90+i*26), 640+math.sin(i*.9)*(80+i*22), 24+i % 4*7) for i in range(15)) + B(540, 720, 'ANTHRAX', 260, CREAM, maxw=850, extra='stroke="#170808" stroke-width="14" paint-order="stroke"'), 'in'),
 ("They tested it in BOMBS.", D + folder(540, 640, 840, 760, -2, 'PORTON DOWN') + G(P('M-60 -200Q0 -290 60 -200V120L110 220H-110L-60 120z', '#4a5148') + R(-60, -110, 120, 34, RED), 540, 560, 1.1) + stamp(540, 900, 'SECRET TEST', 120, -5), 'out'),
 ("Britain never used it in the war. But it stayed in the SOIL.", soil(26), 'in'),
 ("In 1971, it was STILL there.", soil(22, True) + stamp(540, 330, '1971', 200, -5, RED, True) + arrow(540, 560, 540, 830, '#ffb03a', 22), 'in'),
 ("In 1981, a BUCKET of soil appeared outside a government lab.", R(0, 0, 1080, 1920, 'url(#nightsky)') + R(0, 1030, 1080, 890, '#26282c') + R(120, 330, 840, 700, '#3b4654') + R(180, 390, 720, 90, INK, 6) + B(540, 460, 'PORTON DOWN', 84, GOLD, maxw=680) + R(420, 560, 240, 470, '#1b222b') + C(540, 1080, 330, 'url(#glow)', op=.6) + G(P('M-130 -130H130L100 150H-100z', '#9aa3a6') + '<ellipse cx="0" cy="-130" rx="130" ry="34" fill="#5a3a20"/>' + P('M-130 -130Q0 -330 130 -130', 'none', '#cfd4d3', 10), 540, 1060, 1.0), 'out'),
 ("It tested POSITIVE. A secret group demanded a clean-up.", K + note(540, 430, 780, ['DARK HARVEST', ('CLEAN THE ISLAND', RED)], -3, 90, 'A MESSAGE') + note(540, 900, 640, ['SOIL SAMPLE', ('POSITIVE', RED)], 3, 90), 'in'),
 ("In 1986, crews drenched it in FORMALDEHYDE and seawater.", isle('dawn', ''.join(L(180+i*90, 560, 160+i*90, 860, '#d9f0f5', 10, '26 20', .85) for i in range(9)) + B(540, 420, '280 TONNES', 210, INK, maxw=820), 0, False), 'out'),
 ("Sheep came back, and stayed HEALTHY.", isle('dawn', stamp(540, 480, 'ALL CLEAR?', 160, -5, RED, True), 6, False), 'in'),
 ("In April 1990, the warning sign came DOWN.", isle('dawn', person(700, 960, 1.6) + G(R(-190, -120, 380, 240, CREAM, 8, RED, 12) + B(0, -10, 'KEEP', 110, RED) + B(0, 85, 'OUT', 110, RED), 360, 960, .9, -24) + B(540, 420, '24 APRIL 1990', 160, INK, maxw=800), 0, False), 'out'),
 ("Officially, it's SAFE. Would you set foot on it?", isle('dawn', B(540, 380, 'WOULD YOU GO?', 180, INK, maxw=820), 0, False), 'in'),
])
