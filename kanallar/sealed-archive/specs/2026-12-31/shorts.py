import json, os, sys, math, random
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '../2026-12-29'))
from lib import *
def mk(name, scenes):
    out = [{'svg': svg(b, False), 'vo': v, 'move': m} for v, b, m in scenes]
    json.dump({'format': 'short', 'style': 'clean', 'accent': GOLD, 'voice': 'bm_george', 'speed': 1.2, 'scenes': out}, open(f'{here}/{name}.json', 'w'), ensure_ascii=False, indent=0)
    print(name, len(out), sum(len(s['vo'].split()) for s in out))
D, K, Z, RR = (desk(False, k) for k in ('lamp', 'cork', 'teal', 'redg'))
glow = lambda x, y, r, o=.5: C(x, y, r, 'url(#glow)', op=o)
# ---------- SHORT 1: SOMERTON MAN, the KEANE label
def shirt(x, y, sc=1, col='#cdd6d2', rot=0):
    return G(P('M-70 -130L-190 -80L-150 20L-110 0V150H110V0L150 20L190 -80L70 -130Q0 -80 -70 -130z', col, INK, 5) + P('M-70 -130Q0 -80 70 -130L40 -140H-40z', '#8a9490') + L(0, -96, 0, 150, INK, 4, op=.5) + ''.join(C(0, -60+i*52, 6, INK, op=.6) for i in range(4)), x, y, sc, rot)
def cutlabel(x, y, sc=1, rot=0):
    """empty place where a label was"""
    return G(R(-80, -32, 160, 64, '#000', 4, op=.18) + R(-80, -32, 160, 64, 'none', 4, RED, 6, extra='stroke-dasharray="16 12"') + T(0, 16, '?', 50, RED), x, y, sc, rot)
def tag(x, y, sc=1, rot=0, t='KEANE'):
    return G(R(-196, -66, 400, 150, '#000', 10, op=.35) + R(-200, -75, 400, 150, CREAM, 10) + R(-186, -61, 372, 122, 'none', 6, BRASS, 6) + ''.join(L(-192+i*32, a, -176+i*32, a, RED, 5) for i in range(13) for a in (-69, 69)) + T(0, 30, t, 92, INK, maxw=340), x, y, sc, rot)
def case_(x, y, sc=1):
    return suitcase(x, y, sc, True) + G(R(-370, 6, 230, 230, '#6b7f86', 12) + R(-370, 6, 230, 40, '#83979e', 12) + R(150, 6, 220, 230, '#7a3535', 12) + R(150, 6, 220, 40, '#944646', 12) + shirt(0, 120, .86) + ''.join(cutlabel(a, b, .95, r) for a, b, r in ((-255, 140, -5), (0, 70, 3), (260, 140, 6))), x, y, sc)
def spool(x, y, sc=1):
    o = '#e8812a'
    return G('<ellipse cx="0" cy="150" rx="150" ry="22" fill="#000" opacity=".4"/>' + R(-130, -150, 260, 300, CREAM, 14, INK, 5) + R(-104, -96, 208, 200, o, 6) + ''.join(L(-104, -84+i*20, 104, -76+i*20, '#a8520f', 5) for i in range(10)) + T(0, -112, 'THREAD', 34, INK), x, y, sc)
def web(x, y, body): return ''.join(string([(x, y), q]) for q in body)
def fam(x, y, name, dress=False, hl=False, sc=1):
    return G(paper(330, 420, '#fff2cf' if hl else 'url(#pap)') + R(-115, -185, 230, 250, '#b7a47c') + f'<clipPath id="f{x}{y}"><rect x="-115" y="-185" width="230" height="250"/></clipPath><g clip-path="url(#f{x}{y})">' + person(0, 122, 1.0, '#3b2c20', dress=dress) + '</g>' + B(0, 158, name, 100, RED if hl else INK, maxw=290), x, y, sc) + pin(x, y-200*sc)
mk('short1', [
 ("The names were gone from this SUITCASE. Except ONE.", D + glow(540, 640, 640, .7) + case_(540, 760, 1.12) + stamp(540, 270, 'NO NAMES', 190, -4, RED, True), 'in'),
 ("It was linked to a NAMELESS man, on an Australian beach in 1948.", beach('dusk', False) + R(0, 700, 330, 420, '#4d3b3a') + '<ellipse cx="590" cy="1106" rx="250" ry="22" fill="#000" opacity=".3"/>' + seated(470, 1100, 1.7) + B(540, 330, 'ADELAIDE', 170, CREAM) + B(540, 520, '1948', 190, GOLD), 'out'),
 ("His trousers were mended with the same ORANGE thread.", Z + spool(310, 480, 1.35) + G(P('M-190 -330H190L220 330H40L0 -90L-40 330H-220z', '#5a4a3a', INK, 6) + R(-190, -330, 380, 46, '#3e3125') + L(60, -210, 170, -190, INK, 6) + ''.join(L(66+i*17, -222+i*3, 74+i*17, -182+i*3, '#ff8f2e', 9) for i in range(7)), 740, 800, 1.1) + P('M440 600C560 700 560 520 700 560T860 580', 'none', '#ff8f2e', 9), 'in'),
 ("And on a tie, one name was left. KEANE.", RR + glow(540, 560, 560, .6) + tie(300, 560, 1.7, 8) + G(P('M-150 -150Q-210 180 -150 220H150Q210 180 150 -150z', '#d8c7a3', INK, 6) + P('M-160 -150Q0 -190 160 -150Q90 -210 60 -250H-60Q-90 -210 -160 -150z', '#c2ae84', INK, 6) + L(-120, -160, 120, -160, RED, 12), 760, 560, 1.2) + tag(540, 1000, 1.75, -4), 'in'),
 ("Police searched for a missing Keane, and found NOBODY.", K + ''.join(fam(a, b, '?', d, sc=.95) for a, b, d in ((230, 440, False), (540, 440, True), (850, 440, False), (230, 890, True), (540, 890, False), (850, 890, False))) + stamp(540, 670, 'NO MATCH', 210, -8, RED, True), 'out'),
 ("Was it left on PURPOSE, as a false trail?", D + tag(540, 330, 1.7, -3) + arrow(540, 500, 300, 740, GOLD, 16, '34 24') + arrow(540, 500, 780, 740, GOLD, 16, '34 24') + fam(290, 980, '?') + fam(790, 980, '?') + cross(290, 960, 130, 30) + cross(790, 960, 130, 30), 'in'),
 ("In 2022, DNA research pointed to Carl WEBB.", Z + helix(110, 380, 860, 120) + note(540, 820, 800, ['CARL WEBB'], -2, 150, '2022 RESEARCH'), 'in'),
 ("Not Keane. But look at his SISTER.", K + string([(300, 480), (780, 480)]) + fam(290, 640, 'CARL WEBB', sc=1.25) + fam(790, 640, 'SISTER', True, True, 1.25) + B(540, 260, 'HIS FAMILY', 150, CREAM), 'in'),
 ("She had married a man named KEANE.", RR + glow(540, 560, 600, .6) + string([(290, 400), (790, 400)]) + fam(290, 560, 'SISTER', True, sc=1.25) + fam(790, 560, 'HUSBAND', sc=1.25) + tag(540, 1010, 1.9, -4), 'in'),
 ("Just hand-me-downs? The CORONER hasn't confirmed it.", D + glow(540, 560, 560) + G(L(-430, 0, 430, 0, '#5e3417', 16) + P('M0 0V-50a28 28 0 1 1 28 -28', 'none', '#b9b2a2', 10) + P('M0 0L-150 70M0 0L150 70', 'none', '#b9b2a2', 12), 540, 330) + shirt(540, 640, 1.75) + tag(540, 520, .62) + stamp(540, 1080, 'NOT CONFIRMED', 150, -4, RED, True), 'out'),
 ("False trail, or family TIE? Full story on the channel.", D + glow(540, 640, 640, .7) + case_(540, 660, 1.05) + tag(540, 440, 1.0, -5) + stamp(540, 230, 'WHO LEFT IT?', 150, -3, RED, True) + B(540, 1130, 'FULL STORY ON THE CHANNEL', 110, GOLD, maxw=860), 'in'),
])
# ---------- SHORT 2: BOUVET ISLAND BOAT
SK = {'grey': ('#5f7686', '#c9d5d8', '#33505e'), 'day': ('#7fb0c8', '#eaf3f2', '#2f6678'), 'night': ('#0a1428', '#36566e', '#12303f'), 'dusk': ('#3a3f63', '#e0a07a', '#3b4a66')}
def sky(k, hz):
    a, b, sea = SK[k]; s = f'<defs><linearGradient id="s{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>' + R(0, 0, 1080, hz+2, f'url(#s{k})')
    if k == 'night':
        r = random.Random(2); s += ''.join(C(r.uniform(0, 1080), r.uniform(0, hz*.8), r.uniform(1.5, 4), '#fff', op=.8) for _ in range(80))
    if k == 'dusk': s += C(850, hz-70, 60, '#ffe3a3') + glow(850, hz-70, 280, .9)
    return s
def sea(k, hz):
    s = R(0, hz, 1080, 1920-hz, SK[k][2])
    for i in range(18): s += P(f'M{-120+(i*67) % 110} {hz+40+i*46}' + 'q45 -16 90 0t90 0'*8, 'none', '#fff', 4, .08+.016*(i % 5))
    return s
def island(x, y, sc=1):
    """ice dome above black cliffs, waterline at y"""
    s = P('M-470 0L-440 -120L-380 -190L-250 -270L-120 -350L20 -385L150 -350L290 -260L400 -170L455 -90L480 0z', '#eef5f6') + P('M-120 -350L20 -385L150 -350L290 -260L400 -170L300 -200L180 -290L60 -320z', '#c5d8df') + P('M-250 -270Q-150 -200 -190 -90M20 -330Q70 -220 30 -110M190 -280Q250 -190 220 -100', 'none', '#b2cad3', 7)
    s += P('M-470 0L-440 -120L-390 -84L-330 -132L-260 -70L-180 -116L-100 -62L-20 -112L70 -66L150 -118L230 -64L310 -110L390 -76L455 -90L480 0z', '#2a2523') + ''.join(L(-420+i*80, -70+(i % 3)*14, -430+i*80, -8, '#4a423d', 6) for i in range(11)) + P('M-500 4Q-250 -14 0 4T500 2', 'none', '#fff', 12, .8)
    return G(s, x, y, sc)
def boat(x, y, sc=1, rot=0, swamp=True, ghost=1):
    """open wooden ship's boat, seen from slightly above"""
    s = P('M-300 -60Q-316 -84 -330 -104Q-150 -66 0 -66T330 -104Q312 -84 296 -56Q230 70 130 84H-130Q-230 70 -300 -60z', '#b9a98a', INK, 7)
    s += '<path d="M-330 -104Q-150 -66 0 -66T330 -104Q160 -24 0 -24T-330 -104z" fill="#3c2c1f"/>'
    if swamp: s += P('M-230 -78Q-100 -58 0 -58T230 -78Q120 -34 0 -34T-230 -78z', '#5f93a3')
    s += ''.join(P(f'M{a-16} {-70+abs(a)*-.06}L{a+16} {-70+abs(a)*-.06}L{a+12} {-28-abs(a)*.12}H{a-20}z', '#8a6a45') for a in (-140, 0, 140)) + P('M-330 -104Q-150 -66 0 -66T330 -104M-330 -104Q-160 -24 0 -24T330 -104', 'none', '#e0d3b4', 10) + P('M-270 -10Q-150 24 0 24T266 -8M-226 34Q-120 56 0 56T224 34', 'none', '#7e6f55', 6)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({sc})" opacity="{ghost}">{s}</g>'
def lagoon(k='grey', body='', front=True, level=1010, seed=3):
    """rock shelf under an ice cliff with a small lagoon"""
    r = random.Random(seed); s = sky(k, 700)
    s += P('M0 420L160 350L330 390L520 300L700 350L880 280L1080 340V760H0z', '#e3eef1') + P('M0 420L160 350L330 390L520 300L700 350L880 280L1080 340V420L880 370L700 440L520 390L330 470L160 430L0 500z', '#fff', op=.8) + ''.join(P(f'M{60+i*150} {470-(i%3)*30}L{40+i*150} 740', 'none', '#a9c6d1', 9, .7) for i in range(8))
    s += P('M0 740L130 690L260 730L430 680L600 726L790 676L940 720L1080 684V1920H0z', '#4a4440')
    for _ in range(60):
        x, y = r.uniform(-20, 1080), r.uniform(770, 1900); w = r.uniform(24, 70)*(y/1200); s += P(f'M{x-w} {y}L{x-w*.5} {y-w*.6}L{x+w*.4} {y-w*.55}L{x+w} {y}z', r.choice(['#37322f', '#5d5650', '#6d655e']))
    s += f'<ellipse cx="540" cy="{level}" rx="490" ry="190" fill="#1f1b1a"/><ellipse cx="540" cy="{level}" rx="470" ry="174" fill="#3d7384"/><ellipse cx="540" cy="{level-30}" rx="400" ry="110" fill="#5f97a6" opacity=".6"/>' + ''.join(P(f'M{200+i*70} {level-90+i*46}q50 -14 100 0t100 0t100 0', 'none', '#fff', 5, .4) for i in range(5))
    return s + body
def heli(x, y, sc=1, flip=1):
    s = P('M-170 -10Q-160 -90 -40 -96H60Q110 -90 130 -50L380 -62V-20L120 30Q60 60 -60 56Q-160 50 -170 -10z', '#24434f', INK, 5) + P('M-160 -20Q-150 -78 -66 -82V-20z', '#bfe0e6') + R(-40, -74, 90, 96, '#122830', 8) + L(0, -96, 0, -134, INK, 14) + L(-330, -138, 330, -130, INK, 10) + C(384, -46, 46, 'none', INK, 7) + L(384, -88, 384, -4, INK, 8) + L(-90, 56, -96, 96, INK, 9) + L(60, 50, 66, 92, INK, 9) + C(-96, 104, 20, INK) + C(66, 100, 20, INK)
    return f'<g transform="translate({x} {y}) scale({sc*flip} {sc})">{s}</g>'
def oars(x, y, sc=1, rot=0): return G(''.join(G(L(-300, 0, 180, 0, '#a97b45', 20) + P('M170 -14L320 -34Q350 0 320 34L170 14z', '#a97b45'), 0, i*90, 1, 4) for i in (0, 1)), x, y, sc, rot)
def drum(x, y, sc=1): return G('<ellipse cx="0" cy="170" rx="150" ry="26" fill="#000" opacity=".4"/>' + R(-120, -160, 240, 320, '#8a4a2c') + '<ellipse cx="0" cy="160" rx="120" ry="30" fill="#8a4a2c"/><ellipse cx="0" cy="-160" rx="120" ry="30" fill="#b06a43"/><ellipse cx="0" cy="-160" rx="98" ry="22" fill="#6d3820"/>' + ''.join(P(f'M-120 {a}Q0 {a+34} 120 {a}', 'none', '#5a2c18', 9) for a in (-60, 50)), x, y, sc)
def whaler(x, y, sc=1):
    s = P('M-400 -110L-370 0H350L420 -130L270 -110z', '#1d1a1c') + P('M-380 -34L-370 0H350L368 -34z', '#7d3326') + R(-120, -200, 260, 92, '#d9d2c0') + R(-70, -262, 150, 64, '#c8c0ac') + ''.join(R(-104+i*48, -176, 26, 30, '#20282c') for i in range(5)) + R(-30, -360, 62, 110, '#26211f') + ''.join(R(m-6, -390, 12, 290, '#3a2a1c') + L(m, -380, m+110, -120, '#241c17', 4) + L(m, -380, m-110, -120, '#241c17', 4) for m in (-250, 250))
    return G(s, x, y, sc)
def snow(n, seed=3):
    r = random.Random(seed); s = ''
    for _ in range(n): x, y, q = r.uniform(-60, 1080), r.uniform(0, 1900), r.uniform(30, 100); s += L(x, y, x+q, y+q*.3, '#fff', r.uniform(3, 8), op=r.uniform(.35, .8))
    return s
mp = R(0, 0, 1080, 1920, '#4f7f8d') + ''.join(L(0, i*160, 1080, i*160, '#fff', 3, op=.14) + L(i*160, 0, i*160, 1920, '#fff', 3, op=.14) for i in range(12)) + P('M700 0Q690 90 780 150T960 240L1080 190V0z', '#d8c7a3', INK, 6) + P('M0 1190Q200 1120 420 1165T820 1130T1080 1170V1920H0z', '#f1f6f6', INK, 6) + T(905, 100, 'AFRICA', 60, INK) + T(300, 1218, 'ANTARCTICA', 56, INK) 
mk('short2', [
 ("This boat was found, EMPTY, on the loneliest island on Earth.", lagoon('grey', boat(540, 990, 1.35, -4)) + stamp(540, 230, 'WHOSE BOAT?', 165, -4, RED, True), 'in'),
 ("Bouvet Island. The nearest land is about a THOUSAND miles away.", mp + C(540, 520, 24, RED) + C(540, 520, 60, 'none', RED, 8) + C(540, 520, 105, 'none', RED, 5, .6) + B(540, 380, 'BOUVET ISLAND', 120, CREAM) + arrow(540, 640, 540, 1090, GOLD, 16, '34 26') + R(585, 780, 400, 130, INK, 12) + B(785, 880, '1,000 MILES', 100, CREAM, maxw=360), 'in'),
 ("In 1964, a navy helicopter landed a survey TEAM.", sky('day', 860) + sea('day', 860) + island(540, 880, 1.1) + heli(480, 300, 1.15) + B(540, 1130, 'APRIL 1964', 170, CREAM), 'left'),
 ("In a lagoon they found this BOAT, half SWAMPED.", lagoon('day', boat(560, 990, 1.15, 5) + person(130, 1130, 1.0) + person(960, 1180, 1.05), seed=8), 'in'),
 ("No engine, no sails, no MARKINGS.", Z + boat(540, 400, 1.25, -3, False) + ''.join(G(paper(270, 330) + b + cross(0, -10, 100, 22), 235+i*305, 900) + B(235+i*305, 1140, t, 84, CREAM, maxw=270) for i, (t, b) in enumerate((('ENGINE', R(-80, -60, 160, 100, '#6b6258', 10) + ''.join(R(-70+j*40, -90, 26, 30, INK) for j in range(4)) + C(90, -10, 26, INK)), ('SAILS', R(-6, -120, 12, 220, INK) + P('M12 -110Q110 -20 100 70H12z', '#b8873b') + P('M-12 -90Q-90 0 -80 70H-12z', '#d0a860')), ('MARKINGS', T(0, 10, 'NAME', 90, INK))))), 'in'),
 ("They looked for people, and found NO ONE.", sky('dusk', 760) + sea('dusk', 760) + island(540, 780, 1.05) + P('M0 1010L200 960L460 1000L720 950L1080 1000V1920H0z', '#2a2523') + person(260, 1110, 1.3) + person(760, 1120, 1.3, flip=-1) + B(540, 350, 'NO ONE', 230, CREAM), 'in'),
 ("And in 1955, this strip of land didn't even EXIST.", R(0, 0, 1080, 1920, '#22424d') + ''.join(sh_ + B(540, y0-350, t, 130, GOLD) for y0, t, sh_ in ((590, '1955', G(island(0, 0, .85), 540, 590)), (1130, '1964', G(island(0, 0, .85), 540, 1130) + P('M130 1142L160 1096L330 1088L372 1142z', '#c0562f', CREAM, 6) + arrow(120, 960, 226, 1064, RED, 16)))) + L(60, 650, 1020, 650, CREAM, 5, '20 16', .5), 'in'),
 ("Two years later, a new survey didn't MENTION it.", lagoon('grey', boat(540, 990, 1.2, -4, True, .16) + P('M250 930Q540 1060 840 930', 'none', CREAM, 8, .8, 'stroke-dasharray="26 20"') + B(540, 290, '1966', 170, INK), seed=5), 'in'),
 ("One theory: in 1958, a storm trapped a SOVIET landing party there.", sky('grey', 800) + sea('grey', 800) + island(800, 820, .75) + whaler(400, 980, .95) + snow(190) + stamp(540, 280, '1958', 220, -5, RED, True), 'left'),
 ("They left by helicopter. Maybe their boat stayed BEHIND.", lagoon('dusk', heli(600, 270, .95, -1) + boat(540, 1000, 1.1, 4), seed=14), 'in'),
 ("It was never confirmed. So who LEFT it there?", lagoon('night', R(0, 690, 1080, 1230, '#0a1428', op=.45) + glow(540, 960, 520, .6) + boat(540, 990, 1.35, -4)) + stamp(540, 230, 'WHO LEFT IT?', 165, -4, RED, True), 'in'),
])
