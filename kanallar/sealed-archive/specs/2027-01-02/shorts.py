import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../2027-01-01'))
from sea import *
here = os.path.dirname(os.path.abspath(__file__))
def mk(name, scenes, speed):
    out = [{'svg': svg(b, False), 'vo': v, 'move': m} for v, b, m in scenes]
    json.dump({'format': 'short', 'style': 'clean', 'accent': GOLD, 'voice': 'bm_george', 'speed': speed, 'scenes': out}, open(f'{here}/{name}.json', 'w'), ensure_ascii=False, indent=0)
    print(name, len(out), sum(len(s['vo'].split()) for s in out))
D, K, Z, RR = (desk(False, k) for k in ('lamp', 'cork', 'teal', 'redg'))
gl = lambda x, y, r, o=.6: C(x, y, r, 'url(#glow)', op=o)
def big(x, y, t, z, c=GOLD, **k): return B(x, y, t, z, c, extra='stroke="#120c08" stroke-width="16" paint-order="stroke"', **k)
def grad(i, a, b, h=1920): return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>' + R(0, 0, 1080, h, f'url(#{i})')
def ocean(k, hz=860):
    s = sky(k, hz, 800) + R(0, hz, 1080, 1920-hz, SKY[k][2])
    return s + ''.join(P(f'M{-160+(i*71) % 130} {hz+26+i*46}' + 'q45 -14 90 0t90 0'*8, 'none', '#fff', 4, .1+.02*(i % 5)) for i in range(23))
def surf(y0, y1, n=16, seed=3):
    r = random.Random(seed); s = ''
    for i in range(n): x, y = r.uniform(-120, 980), y0+(y1-y0)*i/n; w = r.uniform(120, 320); s += P(f'M{x} {y}q{w*.25} -{w*.16} {w*.5} -{w*.06}t{w*.5} {w*.04}q-{w*.5} {w*.05} -{w} {w*.02}z', '#fff', op=r.uniform(.45, .9))
    return s
def room(body, floor=1010, ports=True):
    s = R(0, 0, 1080, 1920, '#5a3b22') + ''.join(R(i*120, 0, 114, floor, '#6b482b') for i in range(9)) + R(0, floor, 1080, 1920-floor, '#2e1c10') + ''.join(L(0, floor+50+i*70, 1080, floor+50+i*70, '#000', 4, op=.3) for i in range(12)) + R(0, 110, 1080, 28, '#3a2515')
    if ports: s += ''.join(C(x, 330, 100, BRASS) + C(x, 330, 80, '#7f9aa3') + P(f'M{x-76} 346q38 -14 76 0t76 0', 'none', '#fff', 5, .6) for x in (230, 850))
    return s + gl(540, 560, 620, .35) + body
def deck(body): return sky('grey', 470) + R(0, 470, 1080, 60, '#e8dcc0') + R(0, 530, 1080, 1390, '#8a6a45') + ''.join(L(540+(i-8)*90, 530, 540+(i-8)*300, 1920, '#5e4529', 5, op=.7) for i in range(17)) + body
def scrawl(x, y, w, col, wild=False):
    n = int(w/56); return P(f'M{x} {y}' + (f'q26 -62 50 -6t6 10' if wild else 'q28 -40 56 0')*n, 'none', col, 8)
def chart(hot):
    """chart: captain's notes left, unknown hand right"""
    s = G(paper(930, 860), 540, 620, 1, -1) + P('M90 860Q260 760 420 800T700 640T990 470', 'none', '#8d7a55', 9, .8, 'stroke-dasharray="26 18"') + L(540, 250, 540, 1000, INK, 6, '16 14', .6)
    a, b = (1, .18) if hot == 1 else (.35, 1)
    s += f'<g opacity="{a}">' + B(305, 330, 'THE CAPTAIN', 92, '#23395c', maxw=400) + ''.join(scrawl(120, 430+i*100, 340-i*50, '#23395c') for i in range(4)) + '</g>'
    s += f'<g opacity="{b}">' + (B(775, 330, 'WHO?', 110, RED) if hot > 1 else '') + ''.join(scrawl(590, 430+i*100, 360-(i % 2)*90, RED, True) for i in range(4 if hot > 1 else 0)) + '</g>'
    return D + s + G(R(-215, -62, 430, 124, INK, 10) + B(0, 36, '23 JANUARY', 108, GOLD, maxw=390), 540, 1110)
SIT = lambda k, body='', rot=-5, z=.66: ocean(k) + schooner(520, 950, z*1.1, 1, rot) + surf(930, 1230) + body
# ---------- SHORT 1: CARROLL A. DEERING, the chart
mk('short1', [
 ("There was food on the STOVE. But the crew was gone.", room(R(90, 800, 900, 420, '#33363a', 12) + ''.join(C(x, 1000, 90, '#1c1e21') + C(x, 1000, 56, '#e08a3a', op=.55) for x in (310, 770)) + pot(310, 720, 1.15) + pot(770, 720, 1.15) + big(540, 300, 'NOBODY HERE', 150), 1150, False), 'in'),
 ("January 1921. A five-masted schooner is AGROUND, off North Carolina.", SIT('dawn', big(540, 290, 'CARROLL A. DEERING', 140, maxw=900)), 'out'),
 ("The sea is so rough, it takes FOUR days to get aboard.", SIT('storm', rowboat(300, 1140, .85, 5, False, -8) + big(540, 320, '4 DAYS', 220)), 'left'),
 ("The deck is EMPTY. The wheel is smashed. And there's a sledgehammer nearby.", deck(wheel(500, 620, 1.5, True) + hammer(760, 1030, 1.15, 64)), 'in'),
 ("Both lifeboats are MISSING. So are the ship's papers.", Z + rowboat(540, 430, 1.5, 0) + cross(540, 430, 150, 30) + big(540, 660, 'LIFEBOATS', 100) + G(paper(300, 340, lines=7), 540, 880, 1, -4) + cross(540, 880, 130, 30) + big(540, 1150, 'PAPERS', 100), 'in'),
 ("But the strangest clue is on the ship's CHART.", D + G(paper(900, 800), 540, 620, 1, 2) + P('M140 800Q300 640 460 720T760 560T960 400', 'none', RED, 10, 1, 'stroke-dasharray="26 18"') + P('M620 260Q700 420 860 400T960 640', 'none', INK, 6) + magnifier(600, 640, 200, P('M420 680Q520 610 620 660T780 600', 'none', RED, 15, 1, 'stroke-dasharray="40 26"') + C(560, 648, 20, INK)), 'in'),
 ("Until January 23rd, the notes are in the CAPTAIN'S handwriting.", chart(1), 'left'),
 ("After that, they're in somebody ELSE'S.", chart(2), 'right'),
 ("Days later, a stranger called out from her deck. He was NOT the captain.", ocean('dusk') + R(0, 940, 1080, 980, '#2b2320') + R(0, 900, 1080, 44, '#e8dcc0') + person(400, 1130, 2.9, '#1a1512') + P('M480 430L720 340V530z', '#c9ccc9', INK, 6) + ''.join(P(f'M{780+i*70} {370-i*24}Q{820+i*70} 435 {780+i*70} {500+i*24}', 'none', GOLD, 13, 1-i*.2) for i in range(4)), 'in'),
 ("Not ONE of the crew was ever found.", RR + ''.join(G(person(0, 0, 1.15, '#120a08'), 140+(i % 6)*160+(80 if i > 5 else 0), 590+(i//6)*390) for i in range(11)) + stamp(540, 690, 'NEVER FOUND', 190, -6, RED, True), 'out'),
 ("So who was holding the PEN? Full story on the channel.", D + G(paper(880, 560), 540, 560, 1, -3) + ''.join(scrawl(170, 440+i*120, 620-i*130, RED, True) for i in range(3)) + G(P('M0 0L26 -70L60 -60L48 12z', '#2b1d12') + P('M26 -70L150 -470L184 -458L60 -60z', '#23395c'), 600, 720, 1.1, 12) + big(540, 1090, 'WHO WROTE THIS?', 150, maxw=900), 'in'),
], 1.14)
# ---------- SHORT 2: THE GREENBRIER BUNKER (Project Greek Island)
def hotel(x, y, sc=1):
    s = R(-470, -330, 940, 330, '#f3eee0') + R(-490, -352, 980, 26, '#d9cfb8') + R(-470, -410, 940, 60, '#5c6b62')
    s += ''.join(R(-440+i*66, -300+j*100, 34, 62, '#3c5560', 3) for i in range(14) for j in range(3) if not 5 <= i <= 8)
    s += R(-150, -450, 300, 450, '#faf6ea') + P('M-176 -450L0 -540L176 -450z', '#ece3cc', '#b9ad92', 5) + R(-52, -130, 104, 130, '#2f4a42', 4) + ''.join(R(-130+i*72, -430, 26, 430, '#fff', 4, '#c9bd9f', 3) for i in (0, .75, 2.55, 3.25)) + L(0, -540, 0, -640, '#5a4a3a', 7)
    return G(s, x, y, sc)
def mts(i='mt'): return grad(i, '#79aecb', '#f2e7c8') + P('M0 640Q200 430 420 560T800 500T1080 600V1000H0z', '#6f9080') + P('M0 740Q300 580 620 690T1080 660V1000H0z', '#4f7a5b')
TREES = lambda y: ''.join(C(x, y-50, 52, c) + R(x-7, y-20, 14, 40, '#4a3220') for x, c in ((60, '#3c6a48'), (1020, '#3c6a48')))
def bdoor(x, y, sc=1, open_=False):
    s = R(-330, -380, 660, 760, '#3a4044', 10) + R(-270, -320, 540, 640, '#8f9a9c', 8, '#22282b', 10) + R(-230, -280, 460, 560, '#a5b0b1', 6)
    s += ''.join(C(a, b, 15, '#59636a') for a in (-200, 200) for b in (-250, -84, 84, 250)) + ''.join(R(-310, b, 70, 90, '#59636a', 8) for b in (-230, 140))
    s += C(0, 0, 110, 'none', '#3a4044', 24) + ''.join(L(0, 0, math.cos(i*math.pi/3)*110, math.sin(i*math.pi/3)*110, '#3a4044', 18) for i in range(6)) + C(0, 0, 30, BRASS)
    return G(s, x, y, sc)
def conc(): return R(0, 0, 1080, 1920, '#4a5257') + ''.join(L(0, i*190, 1080, i*190, '#353c40', 7) for i in range(11)) + ''.join(C(x, 95+i*190, 9, '#353c40') for i in range(10) for x in (90, 360, 720, 990))
def bunk(x, y, sc=1):
    s = ''.join(R(a, -330, 14, 350, '#9aa4a6') for a in (-170, 156)) + ''.join(R(-170, b, 340, 18, '#9aa4a6') + R(-156, b-40, 312, 42, '#6b7a52', 8) + R(-150, b-62, 84, 34, '#f0e9d6', 12) for b in (-210, -50))
    return G(s, x, y, sc)
def under(body, cut=600):
    """cutaway: hotel on the surface, earth below"""
    s = mts('mc%d' % cut) + R(0, cut, 1080, 1920-cut, '#5d422b') + P(f'M0 {cut}H1080V{cut+34}H0z', '#5b8a4a')
    r = random.Random(6); s += ''.join(f'<ellipse cx="{r.uniform(0,1080):.0f}" cy="{r.uniform(cut+70,1900):.0f}" rx="{r.uniform(10,34):.0f}" ry="{r.uniform(7,18):.0f}" fill="#3f2c1b" opacity=".6"/>' for _ in range(70))
    return s + body
def box(x, y, w, h, t='', z=70, c='#c9ccbc'): return R(x-14, y-14, w+28, h+28, '#7d868a', 8) + R(x, y, w, h, '#22292c') + R(x, y, w, 12, '#ffe49a', op=.8) + (B(x+w/2, y+h/2+z*.36, t, z, c, maxw=w*.86) if t else '')
BUNK = box(130, 790, 820, 160, 'FOR CONGRESS', 120, GOLD) + box(130, 980, 380, 170, '') + box(570, 980, 380, 170, '') + G(bunk(0, 0, .42), 250, 1146) + G(bunk(0, 0, .42), 400, 1146) + ''.join(person(640+i*80, 1120, .42, '#d8c7a3') for i in range(4))
mk('short2', [
 ("This luxury hotel hid a SECRET bunker, for thirty years.", under(hotel(540, 600, .85) + box(150, 800, 780, 360) + stamp(540, 980, 'SECRET', 220, -6, RED, True)), 'in'),
 ("It's the Greenbrier, in West VIRGINIA.", mts() + R(0, 900, 1080, 1020, '#6fa05a') + P('M460 900H620L820 1920H260z', '#dccfae') + TREES(900) + hotel(540, 905, 1.02) + big(540, 260, 'THE GREENBRIER', 160, maxw=900), 'right'),
 ("In 1959, work started on a new hotel WING. That was the cover.", mts('mw') + R(0, 960, 1080, 960, '#a5794c') + R(200, 560, 680, 400, '#d9cfb8') + ''.join(R(240+i*126, 600+j*120, 70, 80, '#5d686c') for i in range(5) for j in range(3)) + ''.join(L(180+i*180, 500, 180+i*180, 960, '#6b4a2e', 12) for i in range(5)) + ''.join(L(160, 520+j*150, 920, 520+j*150, '#6b4a2e', 12) for j in range(3)) + person(150, 1100, 1.0) + person(930, 1110, 1.0) + G(R(-300, -80, 600, 160, GOLD, 10, INK, 8) + B(0, 36, 'NEW HOTEL WING', 108, INK, maxw=530), 540, 1100) + big(540, 330, '1959', 220), 'left'),
 ("Underneath, the government built a shelter for the U.S. CONGRESS.", under(hotel(540, 600, .85) + BUNK), 'down'),
 ("It had steel BLAST doors. One weighed about twenty-five tons.", conc() + bdoor(540, 620, 1.12) + G(R(-250, -76, 500, 152, INK, 10) + B(0, 48, '~25 TONS', 140, GOLD), 540, 1130), 'in'),
 ("And bunk beds, for around eleven HUNDRED people.", conc() + R(0, 1120, 1080, 800, '#2c3235') + ''.join(bunk(x, y, k) for x, y, k in ((270, 660, .9), (540, 660, .9), (810, 660, .9), (220, 1130, 1.15), (620, 1130, 1.15), (1020, 1130, 1.15))) + big(540, 290, '1,100 PEOPLE', 170, maxw=900), 'right'),
 ("And for decades, thousands of people walked through PART of it.", R(0, 0, 1080, 1920, '#d8cbb0') + R(0, 1060, 1080, 860, '#8e3b33') + ''.join(R(110+i*290, 320, 60, 740, '#efe6d2') + R(96+i*290, 300, 88, 30, '#b9ad92') for i in range(4)) + ''.join(C(x, 200, 120, 'url(#glow)') + C(x, 200, 34, '#fff3c4') for x in (285, 575, 865)) + ''.join(person(120+i*165, 1120+(i % 2)*60, 1.1, hat=i % 3 == 0, dress=i % 3 == 1) for i in range(6)) + R(190, 420, 700, 130, INK, 10) + B(540, 516, 'EXHIBIT HALL', 120, GOLD, ls=4), 'left'),
 ("To them, it was just an exhibit hall. A BLAST door was hidden behind a false wall.", R(0, 0, 1080, 1920, '#b9c7a8') + ''.join(G(''.join(C(math.cos(k*1.256)*17, math.sin(k*1.256)*17, 13, '#c96f6a') for k in range(5)) + C(0, 0, 10, GOLD) + P('M0 26q16 30 -4 54', 'none', '#5f7f52', 6), 60+i*160+(j % 2)*80, 130+j*130) for i in range(7) for j in range(14)) + R(0, 1180, 1080, 740, '#6b4323') + R(0, 1160, 1080, 30, '#efe6d2') + P('M250 240H830V1160H250z', '#22282b') + G(bdoor(0, 0, .86), 540, 690) + P('M250 240L120 300V1230L250 1160z', '#9fb08c', INK, 5) + P('M830 240L960 300V1230L830 1160z', '#9fb08c', INK, 5), 'in'),
 ("And the crew who kept it ready posed as TV REPAIRMEN.", Z + gl(540, 620, 620, .6) + person(300, 1090, 2.35, '#14100c', hat=True, bag=True) + G(R(-230, -170, 460, 340, '#6b4323', 20, INK, 7) + R(-196, -136, 300, 272, '#a9c4c4', 30) + C(160, -80, 26, BRASS) + C(160, 0, 26, BRASS) + ''.join(L(-170, -90+i*44, 76, -90+i*44, '#fff', 7, '24 14', .7) for i in range(5)) + L(-20, -170, -110, -300, BRASS, 9) + L(20, -170, 110, -300, BRASS, 9) + R(-180, 170, 30, 90, INK) + R(150, 170, 30, 90, INK), 740, 830) + stamp(700, 360, 'COVER JOB', 130, -5, RED, True), 'in'),
 ("In 1992, reporters EXPOSED it. The bunker was finished.", K + G(news(0, 0, 840, 800, 'BUNKER FOR CONGRESS', 0, 'WEST VIRGINIA, MAY 1992'), 540, 600, 1, -3) + stamp(620, 1060, 'EXPOSED', 190, -8, RED, True), 'out'),
 ("Congress never used it. Could a secret this big survive TODAY?", under(hotel(540, 600, .85) + box(150, 800, 780, 360, '?', 330, GOLD) ), 'in'),
], 1.18)
