import json, os, sys, math, random
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '../2026-12-29'))
from lib import *
def mk(name, scenes):
    out = [{'svg': svg(b, False), 'vo': v, 'move': m} for v, b, m in scenes]
    json.dump({'format': 'short', 'style': 'clean', 'accent': GOLD, 'voice': 'bm_george', 'speed': 1.12, 'scenes': out}, open(f'{here}/{name}.json', 'w'), ensure_ascii=False, indent=0)
    print(name, len(out), sum(len(s['vo'].split()) for s in out))
D, K, Z, RR = (desk(False, k) for k in ('lamp', 'cork', 'teal', 'redg'))
glow = lambda x, y, r, o=.5: C(x, y, r, 'url(#glow)', op=o)
# ---------- SHORT 1: SOMERTON MAN (scrap -> nurse)
def door(x, y, body=''):
    s = R(0, 0, 1080, 1920, '#6d5a49') + ''.join(R(-60+(j % 2)*70+i*140, 60+j*62, 130, 54, '#fff', 4, op=.06) for j in range(30) for i in range(9)) + R(0, 1130, 1080, 790, '#2c221b')
    return s + R(x-230, y-440, 460, 870, '#efe3c6', 10) + R(x-200, y-410, 400, 840, '#20120a') + R(x-200, y-410, 400, 840, '#ffd98f', op=.75) + body
mk('short1', [
 ("This scrap was hidden in an unknown man's POCKET. Tamam Shud.", D + glow(540, 640, 620) + slip(540, 640, 1.75, -5) + stamp(540, 300, 'CASE FILE 1948', 120, -4, RED, True) + magnifier(800, 930, 110), 'in'),
 ("In Persian, it means FINISHED.", RR + slip(540, 420, 1.3, -3) + arrow(540, 560, 540, 690, GOLD, 18) + B(540, 960, 'FINISHED', 270, CREAM, maxw=850), 'out'),
 ("He was found on an Australian beach in 1948. With NO name.", beach('dawn', False) + R(0, 700, 330, 420, '#8d8272') + R(0, 700, 330, 26, '#fff', op=.2) + '<ellipse cx="590" cy="1106" rx="250" ry="22" fill="#000" opacity=".3"/>' + seated(470, 1100, 1.7) + B(540, 330, 'WHO IS HE?', 200, INK, maxw=800), 'in'),
 ("Then a man found a book in his CAR. With a piece torn out.", Z + G('<ellipse cx="0" cy="150" rx="430" ry="26" fill="#000" opacity=".45"/>' + P('M-400 120V10Q-390 -30 -300 -36L-200 -150Q-180 -170 -140 -170H110Q150 -170 180 -140L260 -36Q390 -26 400 40V120z', '#7a3b32') + P('M-250 -40L-170 -136H-30V-40zM0 -40V-136H110Q136 -134 150 -116L206 -40z', '#cfe0dc') + ''.join(C(a, 120, 76, '#15110e') + C(a, 120, 34, '#b9b2a2') for a in (-240, 240)) + C(386, 30, 20, '#ffe3a3'), 540, 420, 1.05) + book(540, 900, .95, -6), 'in'),
 ("The scrap FIT.", D + openbook(540, 560, .88, right=''.join(R(70, -210+i*42, 370 if i % 4 != 3 else 230, 9, INK, op=.35) for i in range(8)) + P('M90 150L420 142L426 250L96 256z', '#2b1d12', op=.55) + '', left=''.join(R(-450, -210+i*42, 370 if i % 4 != 3 else 230, 9, INK, op=.35) for i in range(11))) + slip(730, 890, .85, -6) + arrow(740, 840, 768, 768, RED, 14) + stamp(300, 1110, 'MATCH', 150, -8, RED, True), 'in'),
 ("On the back, five lines of LETTERS. Still unexplained.", D + G(paper(880, 820), 540, 640) + code(540, 440, 92, gap=1.25) + stamp(540, 1130, 'UNREAD', 130, -4, '#e2564a'), 'out'),
 ("And a phone NUMBER. It led to a nurse, who lived near that beach.", Z + glow(540, 560, 520, .4) + phone(540, 600, 1.75) + note(540, 1060, 720, [('A NURSE, NEARBY', RED)], -2, 88), 'in'),
 ("She said she didn't KNOW him.", door(540, 700, person(540, 920, 1.6, '#1c1310', dress=True) + note(540, 210, 800, [('"I DON\'T KNOW HIM"', RED)], -3, 86)), 'in'),
 ("So police showed her a plaster cast of his FACE.", RR + glow(540, 600, 560, .55) + bust(540, 640, 1.75), 'in'),
 ("A detective wrote that she looked about to FAINT.", RR + glow(330, 640, 420, .5) + bust(320, 800, .95) + person(790, 960, 1.6, '#0d0705', dress=True, flip=-1) + note(540, 300, 860, ['"COMPLETELY TAKEN', 'ABACK"'], -2, 80), 'out'),
 ("In 2022, DNA research named him as Carl WEBB. The coroner hasn't confirmed it.", Z + helix(110, 380, 860, 110) + note(540, 720, 780, ['CARL WEBB?'], -2, 120, '2022 RESEARCH') + stamp(540, 1050, 'NOT OFFICIAL', 130, -5, RED, True), 'in'),
 ("So, did she KNOW him? Full story on the channel.", D + glow(540, 640, 620) + slip(540, 500, 1.5, -5) + stamp(540, 800, 'DID SHE KNOW?', 150, -4, RED, True) + B(540, 1080, 'FULL STORY ON THE CHANNEL', 110, GOLD, maxw=860), 'out'),
])
# ---------- SHORT 2: BAYCHIMO
SK = {'day': ('#8fb4c4', '#e9f1f0', '#dfeaec', '#4d7c8c'), 'night': ('#0a1428', '#2c5068', '#8fa9b8', '#16303f'), 'dusk': ('#3a3f63', '#e0a07a', '#c9c3cf', '#41566e'), 'storm': ('#4c5a66', '#93a3ac', '#c4cfd4', '#3a4d59')}
def sky(k):
    a, b, ice, sea = SK[k]; i = f'sk{k}'
    s = f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>' + R(0, 0, 1080, 860, f'url(#{i})')
    if k == 'night':
        rnd = random.Random(2)
        s += ''.join(C(rnd.uniform(0, 1080), rnd.uniform(0, 640), rnd.uniform(1.5, 4), '#fff', op=.8) for _ in range(90))
        for j, c in enumerate(('#5fe0a8', '#58c7c0', '#7fe39a')):
            for q in range(27): s += R(q*42-10, 250+j*95+70*math.sin(q*.42+j), 44, 230, c, op=.07+.05*math.sin(q*.9+j)**2)
    if k == 'dusk': s += C(800, 730, 70, '#ffe3a3') + glow(800, 730, 300, .9)
    return s
def ice(k, open_=False, seed=1):
    """sea with floes (open_) or a solid pack"""
    a, b, ic, sea = SK[k]; rnd = random.Random(seed); s = sky(k)
    s += P('M0 860L120 800L230 838L380 770L520 842L700 796L860 846L980 790L1080 838V870H0z', ic, op=.55) + R(0, 855, 1080, 1065, sea if open_ else ic)
    n = 16 if open_ else 26
    for i in range(n):
        y = 930+i*(62 if open_ else 38); x = rnd.uniform(-40, 1080); w = rnd.uniform(90, 190)*(1+i*.05); h = w*.2
        if open_: s += P(f'M{x-w} {y}L{x-w*.6} {y-h}L{x+w*.5} {y-h*1.1}L{x+w} {y}L{x+w*.4} {y+h*.8}L{x-w*.7} {y+h*.7}z', ic) + P(f'M{x-w} {y}L{x-w*.7} {y+h*.7}L{x+w*.4} {y+h*.8}L{x+w} {y}V{y+16}L{x+w*.4} {y+h*.8+18}L{x-w*.7} {y+h*.7+18}z', '#fff', op=.28)
        else: s += P(f'M{x-w} {y}L{x-w*.2} {y-h*.5}L{x+w*.4} {y+h*.3}L{x+w*1.2} {y-h*.2}', 'none', '#2b4a5a', 4, .28)
    return s
def ship(x, y, sc=1, lights=False, ghost=1, tilt=0, flip=1):
    """cargo steamer, waterline at y"""
    s = P('M-440 -120L-400 0H380L450 -140L300 -128L290 -100H-250L-262 -124z', '#1d1a1c') + P('M-412 -34L-400 0H380L397 -34z', '#7d3326') + P('M-440 -120L-262 -124L-250 -100H290L300 -128L450 -140', 'none', '#cfc7b6', 7)
    for i in range(9): s += C(-330+i*76, -66, 8, '#ffd98f' if lights else '#0b0a0b')
    for i, h in ((-370, 40), (-215, 54), (-60, 40), (110, 58), (250, 44), (345, 36)): s += P(f'M{i} -98q8 {h*.6} 2 {h}', 'none', '#a2542f', 8, .75)
    s += R(-110, -190, 230, 92, '#d9d2c0') + R(-76, -246, 160, 58, '#c8c0ac') + R(-90, -256, 188, 12, '#6b4a2b') + ''.join(R(-62+i*36, -232, 24, 26, '#ffd98f' if lights else '#20282c') for i in range(4)) + ''.join(R(-92+i*42, -164, 24, 30, '#ffd98f' if lights else '#20282c') for i in range(5))
    s += R(30, -372, 58, 120, '#26211f') + R(30, -350, 58, 26, BRASS) + R(-410, -160, 90, 44, '#d9d2c0')
    for m in (-250, 235): s += R(m-6, -430, 12, 330, '#3a2a1c') + L(m, -330, m+110, -150, '#3a2a1c', 7) + L(m, -330, m-90, -150, '#3a2a1c', 7) + L(m, -426, m-120, -110, '#241c17', 2.5, op=.8) + L(m, -426, m+130, -110, '#241c17', 2.5, op=.8)
    s += L(-250, -426, 235, -426, '#241c17', 2.5) + P('M-110 -192q26 -14 60 0t70 0t100 0', 'none', '#fff', 10, .9)
    return f'<g transform="translate({x} {y}) rotate({tilt}) scale({sc*flip} {sc})" opacity="{ghost}">{s}</g>'
def bank(x, y, w, col='#eef4f4'): return P(f'M{x-w} {y+50}L{x-w*.8} {y-24}L{x-w*.45} {y+4}L{x-w*.15} {y-34}L{x+w*.2} {y+2}L{x+w*.5} {y-30}L{x+w*.85} {y-6}L{x+w} {y+50}z', col)
def snow(n=170, seed=3):
    r = random.Random(seed); s = ''
    for _ in range(n):
        x, y, q = r.uniform(-60, 1080), r.uniform(0, 1900), r.uniform(30, 110); s += L(x, y, x+q, y+q*.28, '#fff', r.uniform(3, 9), op=r.uniform(.35, .85))
    return s
def hut(x, y, sc=1, lit=True):
    s = '<ellipse cx="0" cy="8" rx="300" ry="26" fill="#000" opacity=".25"/>' + R(-220, -190, 440, 195, '#6b4327') + ''.join(L(-220, -190+i*32, 220, -190+i*32, '#3c2210', 5) for i in range(1, 6)) + P('M-260 -184L0 -330L260 -184z', '#4a2c17') + P('M-268 -188L0 -346L268 -188L250 -176L0 -312L-250 -176z', '#f3f7f7') + R(110, -380, 34, 110, '#26211f') + R(-40, -130, 84, 135, '#2a170b')
    s += ''.join(R(a, -140, 78, 66, '#ffd98f' if lit else '#20282c', 4, '#2a170b', 7) for a in (-170, 96))
    return G(s, x, y, sc)
def plane(x, y, sc=1): return G(P('M-190 0Q-150 -46 -40 -46H90Q180 -40 210 0Q180 34 90 34H-60Q-150 30 -190 0z', '#a8772f') + R(-90, -72, 200, 18, '#c98f3c', 8) + P('M-190 -4L-216 -80H-170L-136 -30z', '#c98f3c') + R(20, -34, 50, 30, '#20282c', 6) + R(-30, -34, 40, 30, '#20282c', 6) + L(216, -58, 216, 58, '#241c17', 9) + L(-60, 34, -70, 70, '#241c17', 8) + L(70, 34, 80, 70, '#241c17', 8) + L(-120, 74, 130, 74, '#241c17', 12), x, y, sc)
def amap(extra):
    """schematic north Alaska coast, sea on top"""
    s = R(0, 0, 1080, 1920, '#6f9aa6') + ''.join(P(f'M{60+i%3*90} {140+i*90}q40 -14 80 0t80 0t80 0', 'none', '#fff', 4, .3) for i in range(6))
    s += P('M0 1250L90 1130L200 1060L310 930L420 830L540 690L640 640L760 700L900 720L1080 770V1920H0z', '#d8c7a3') + P('M0 1250L90 1130L200 1060L310 930L420 830L540 690L640 640L760 700L900 720L1080 770', 'none', INK, 7)
    return s + T(780, 960, 'ALASKA', 110, INK, ls=8, op=.7) + extra
def tag(x, y, t, anchor=1): 
    w = tw(t, 'Bebas Neue', 66)+44; return pin(x, y) + G(R(0, -48, w, 88, INK, 8) + B(w/2, 20, t, 66, CREAM), x+(28 if anchor > 0 else -28-w), y)
mk('short2', [
 ("This ship drifted the Arctic for DECADES. With nobody on board.", ice('night', True) + ship(540, 960, 1.12, tilt=-2) + bank(540, 975, 500, '#b9ccd6') + stamp(540, 250, 'CREW: 0', 190, -5, RED, True), 'in'),
 ("In October 1931, the Baychimo got trapped in ICE, off Alaska.", ice('day') + ship(540, 960, 1.05, tilt=2) + bank(540, 970, 520) + B(540, 330, 'OCTOBER 1931', 180, INK, maxw=820), 'in'),
 ("Some of the crew flew HOME.", ice('day', seed=4) + plane(560, 480, 1.9) + ship(270, 900, .42) + bank(270, 902, 220) + person(790, 1050, .7) + person(880, 1060, .7), 'in'),
 ("15 men stayed, in a wooden HUT on the shore.", ice('dusk', seed=6) + ship(820, 880, .4) + bank(820, 882, 210) + hut(400, 1130, 1.25) + B(540, 380, '15 MEN', 260, CREAM), 'out'),
 ("In November, a BLIZZARD hit.", ice('storm') + ship(700, 930, .7, ghost=.35) + hut(330, 1160, 1.0) + snow(260), 'in'),
 ("When it cleared, the ship was GONE.", ice('day', True, 9) + P('M150 960L300 925H800L930 965L800 1010H280z', '#1f4654') + P('M150 960L300 925H800L930 965L800 1010H280z', 'none', '#fff', 8, .8) + B(540, 560, 'GONE', 420, INK) + person(300, 1200, .9) + person(410, 1215, .9), 'in'),
 ("They thought she'd SUNK.", R(0, 0, 1080, 1920, '#143a48') + R(0, 0, 1080, 330, 'url(#dawn)') + P('M0 330L160 290L330 340L520 296L720 342L900 300L1080 336V400H0z', '#dfeaec') + ''.join(P(f'M{100+i*230} 400L{20+i*230} 1500H{230+i*230}L{190+i*230} 400z', '#fff', op=.05) for i in range(4)) + ship(540, 900, .95, ghost=.75, tilt=17) + ''.join(C(300+i*61 % 420, 420+i*37, 7+i % 4*4, 'none', '#cfe6ea', 4, .7) for i in range(9)) + B(540, 1200, 'SUNK?', 230, CREAM), 'out'),
 ("Then a hunter saw her, about 45 miles AWAY.", amap(L(620, 590, 250, 900, RED, 12, '26 20') + tag(620, 590, 'LOST HERE', 1) + tag(250, 900, 'FOUND', -1) + G(ship(0, 0, .3), 330, 560) + B(540, 330, '45 MILES', 230, INK)), 'in'),
 ("The men took the best FURS, and left her.", ice('dusk', seed=11) + ship(620, 900, .78) + bank(620, 905, 400) + G(R(-150, -20, 300, 16, '#5e3417', 8) + P('M-150 -12Q-190 -12 -190 -50', 'none', '#5e3417', 14) + ''.join('<ellipse cx="%d" cy="%d" rx="70" ry="34" fill="%s"/>' % (a, b, c) for a, b, c in ((-70, -52, '#7a4a26'), (60, -52, '#945e33'), (0, -102, '#5f381b'))), 330, 1190, 1.15) + person(620, 1130, .95) + person(740, 1140, .95), 'out'),
 ("But for YEARS, people kept seeing her.", ice('dusk', True, 5) + ship(540, 960, .95, tilt=-3) + ''.join(stamp(x, y, t, 104, r, RED, True) for x, y, t, r in ((250, 260, '1933', -8), (790, 250, '1934', 6), (250, 440, '1935', 5), (800, 440, '1939', -6))), 'in'),
 ("Some even climbed ABOARD. Nobody could bring her home.", ice('day', True, 12) + ship(640, 930, 1.25, flip=-1) + L(390, 800, 330, 1130, '#5e3417', 10) + L(440, 800, 380, 1130, '#5e3417', 10) + ''.join(L(388-i*8.6, 830+i*46, 432-i*8.6, 830+i*46, '#5e3417', 8) for i in range(7)) + person(410, 990, .8) + person(250, 1140, .9) + P('M60 1170H480L430 1225H110z', '#6b4327'), 'out'),
 ("The last reported sighting was in 1969.", ice('night', False, 7) + ship(540, 950, .9, tilt=5) + bank(540, 958, 470, '#b9ccd6') + B(540, 370, '1969', 340, CREAM) + stamp(540, 480, '38 YEARS LATER', 100, -3, RED, True), 'in'),
 ("No wreck was ever found. Is she on the SEABED, or still out there?", ice('night', True) + ship(540, 960, 1.12, ghost=.45, tilt=-2) + bank(540, 975, 500, '#b9ccd6') + stamp(540, 250, 'STILL OUT THERE?', 140, -4, RED, True), 'in'),
])
