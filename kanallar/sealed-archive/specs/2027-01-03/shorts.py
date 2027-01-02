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
# ---------- SHORT 1: CARROLL A. DEERING, the bottle
def shore(k='dawn'): return ocean(k, 560) + P('M0 820Q300 770 620 830T1080 800V1920H0z', '#d2b680') + P('M0 820Q300 770 620 830T1080 800', 'none', '#fff', 12, .7) + ''.join(C((i*197) % 1080, 880+(i*131) % 1000, 4, '#8a6f42', op=.5) for i in range(80))
def light(x, y, sc=1):
    s = P('M-70 0L-44 -560H44L70 0z', '#f0ead9') + ''.join(P(f'M{-68+i*6.5} {-20-i*140}L{68-i*6.5} {-90-i*140}V{-160-i*140}L{-62+i*6.5} {-90-i*140}z', '#26282c') for i in range(4)) + R(-62, -580, 124, 22, '#26282c') + R(-36, -660, 72, 80, '#ffe49a', 4, '#26282c', 8) + P('M-50 -660L0 -716L50 -660z', '#26282c') + C(0, -620, 190, 'url(#glow)')
    return G(s, x, y, sc)
def msg(x, y, sc=1, rot=-3, rows=('CAPTURED', 'BY OIL-BURNING', 'BOAT')):
    return G(paper(800, 640) + ''.join(T(0, -120+i*150, r, 108, INK, maxw=690) for i, r in enumerate(rows)) + B(0, -235, 'THE NOTE SAYS:', 64, RED), x, y, sc, rot)
def handwriting(x, y, w, t, rot): return G(paper(w, 420) + B(0, -130, t, 70, RED, maxw=w*.86) + ''.join(scrawl(-w*.38, -40+i*90, w*(.76-.16*(i % 2)), '#23395c') for i in range(3)), x, y, 1, rot)
if __name__ == '__main__':
 mk('short1', [
 ("A man says he found a BOTTLE. Inside, a message about a GHOST ship.", shore('dusk') + bottle(540, 860, 1.5, 62) + big(540, 330, 'A MESSAGE?', 200, maxw=900), 'in'),
 ("April 1921. The Carroll A. Deering ran aground ten weeks ago. Her crew is MISSING.", SIT('grey', big(540, 300, 'CREW: MISSING', 190, maxw=760)), 'left'),
 ("The note says the ship was CAPTURED. By an oil-burning boat.", D + msg(540, 650), 'in'),
 ("It seems to come from her ENGINEER. The handwriting looks REAL.", K + handwriting(540, 430, 800, 'THE BOTTLE NOTE', -3) + handwriting(540, 900, 800, "THE ENGINEER'S LETTERS", 2) + stamp(700, 1120, 'MATCH?', 130, -9, RED, True), 'right'),
 ("The newspapers cry PIRATES.", RR + G(news(0, 0, 860, 860, 'PIRATES?', 0, 'CREW OF SCHOONER MISSING'), 540, 660, 1, 3), 'out'),
 ("But experts look AGAIN. And they doubt the man who FOUND it.", Z + gl(540, 560, 640, .5) + person(540, 1060, 2.9, '#14100c', hat=True) + magnifier(540, 420, 230, B(540, 530, '?', 330, RED)), 'in'),
 ("In August, he CONFESSES. He wrote the note HIMSELF.", D + msg(540, 600, 1, 2) + stamp(540, 640, 'FORGED', 300, -12, RED, True) + G(P('M0 0L26 -70L60 -60L48 12z', '#2b1d12') + P('M26 -70L150 -470L184 -458L60 -60z', '#23395c'), 640, 1130, .9, 20), 'in'),
 ("Why? By most accounts, he hoped the attention would get him HIRED.", shore('dawn') + light(250, 860, 1.0) + person(700, 1060, 1.9, '#1a1512', hat=True) + big(620, 360, 'WHY?', 230), 'right'),
 ("So the best clue was FAKE. And the crew was never found.", ocean('night', 760) + schooner(520, 860, .72, 1, -4, tint=('#0c0d12', '#6b7a88', '#4a5866')) + surf(850, 1120) + big(540, 1120, 'CREW NEVER FOUND', 190, maxw=900), 'out'),
 ("What do YOU think happened to them? Full story on the channel.", ocean('dusk', 700) + bottle(540, 860, 1.25, 20, False) + P('M0 1010Q140 960 280 1010T560 1010T840 1010T1120 1010V1920H0z', '#2b3752') + big(540, 320, 'WHAT HAPPENED?', 180, maxw=900), 'in'),
 ], 1.2)
 # ---------- SHORT 2: KOLA SUPERDEEP BOREHOLE
 def snow(k='grey', hz=620): return sky(k, hz, 800) + P(f'M0 {hz-40}Q200 {hz-170} 430 {hz-60}T820 {hz-90}T1080 {hz-50}V1000H0z', '#8d9aa0') + P(f'M0 {hz+40}Q400 {hz-30} 1080 {hz+50}V1920H0z', '#dfe5e6') + ''.join(P(f'M{(i*263) % 1000} {hz+110+i*70}q60 -22 130 0', 'none', '#b4c1c6', 7, .7) for i in range(16))
 def lid(x, y, sc=1):
    s = '<ellipse cx="0" cy="96" rx="330" ry="80" fill="#000" opacity=".35"/>' + P('M-250 -10V70A250 82 0 0 0 250 70V-10z', '#6e3d20') + '<ellipse cx="0" cy="-10" rx="250" ry="82" fill="#a8623a" stroke="#4d2814" stroke-width="8"/><ellipse cx="0" cy="-14" rx="150" ry="46" fill="#8b4e2b" stroke="#4d2814" stroke-width="6"/>'
    s += ''.join(G('<ellipse cx="0" cy="0" rx="22" ry="13" fill="#4d2814"/><ellipse cx="0" cy="-7" rx="18" ry="10" fill="#c98a5a"/>', math.cos(i*math.pi/5)*202, -12+math.sin(i*math.pi/5)*64) for i in range(10))
    return G(s, x, y, sc)
 def rig(x, y, sc=1):
    s = P('M-130 0L-46 -620H46L130 0z', '#566067', INK, 7) + ''.join(P(f'M{-118+i*17} {-90-i*124}L{100-i*17} {-210-i*124}M{118-i*17} {-90-i*124}L{-100+i*17} {-210-i*124}', 'none', '#aeb8bd', 7) for i in range(4)) + R(-320, -170, 640, 170, '#7b4a2e') + R(-340, -192, 680, 28, '#4d2d1a') + ''.join(R(-290+i*90, -120, 46, 54, '#ffe49a') for i in range(7)) + R(-60, -650, 120, 34, '#8e1b1b')
    return G(s, x, y, sc)
 LAY = ['#7a6148', '#6b4f3c', '#5d4436', '#54382f', '#4a2b28', '#5a2622', '#7a2a1c']
 def earth(y0=0, hot=False, body='', bot=None, hx=540, shaft=True):
    r = random.Random(5); n = 7; h = (1920-y0)/n
    s = ''.join(P(f'M0 {y0+i*h}Q270 {y0+i*h-26} 540 {y0+i*h}T1080 {y0+i*h}V1920H0z', c) for i, c in enumerate(LAY if not hot else ['#5a2622', '#6d2a1f', '#84301c', '#9c3b1b', '#b34b1c', '#c9601f', '#dd7a26']))
    s += ''.join(f'<ellipse cx="{r.uniform(0,1080):.0f}" cy="{r.uniform(y0+50,1900):.0f}" rx="{r.uniform(10,40):.0f}" ry="{r.uniform(6,16):.0f}" fill="#000" opacity=".2"/>' for _ in range(70))
    b = bot or 1920
    if not shaft: return s + body
    return s + R(hx-22, y0-20, 44, b-y0+20, '#0e0a08') + R(hx-7, y0-20, 14, b-y0-20, '#aab4b8') + (P(f'M{hx-26} {b-50}H{hx+26}L{hx} {b+14}z', BRASS, INK, 5) if bot else '') + body
 def plank(x, y, r):
    return G(C(0, 0, r, '#9fc7b2', '#e9f3ee', 7) + C(0, 0, r*.55, '#5f8f7c') + ''.join(L(math.cos(i*.785)*r, math.sin(i*.785)*r, math.cos(i*.785)*r*1.45, math.sin(i*.785)*r*1.45, '#e9f3ee', 7) for i in range(8)) + ''.join(C(math.cos(i*1.05)*r*.76, math.sin(i*1.05)*r*.76, r*.09, '#e9f3ee') for i in range(6)), x, y)
 def thermo(x, y, f, t, c): return G(R(-44, -430, 88, 470, CREAM, 44, INK, 7) + C(0, 70, 82, CREAM, INK, 7) + C(0, 70, 58, c) + R(-20, 40-430*f, 40, 430*f+30, c, 20) + big(0, 260, t, 150, c if c != RED else '#ff7a4a'), x, y)
 def bars():
    s = ''; bg = R(0, 0, 1080, 1920, '#23404c') + R(0, 300, 1080, 8, '#e9f0ea').replace('y="300"', 'y="318"'); k = .068*.98
    def col(x, m, c, t, u): h = m*k; return R(x-95, 304, 190, h, c, 6) + big(x, 264, t, 84, maxw=300) + big(x, 304+h+92, u, 84, maxw=300)
    return bg + G(s + P('M40 304H300L170 894z', '#c9d1d4') + P('M116 700L170 894L224 700z', '#fff') + big(170, 264, 'EVEREST', 84) + big(170, 984, '8.8 KM', 84) + col(540, 10935, '#2f7f9a', 'DEEPEST SEA', '10.9 KM') + col(900, 12262, '#0e0a08', 'THE HOLE', '12.3 KM'), 76, 60, .86)
 mk('short2', [
 ("Under this rusty LID is the deepest hole on Earth.", snow('grey', 560) + lid(540, 800, 1.35) + big(540, 330, 'DEEPEST HOLE', 200, maxw=920), 'in'),
 ("It's in Arctic RUSSIA. And it's only about nine INCHES wide.", snow('dawn', 560) + C(540, 800, 210, '#8b8f90', INK, 8) + C(540, 800, 165, '#0b0807') + L(375, 1060, 705, 1060, RED, 12) + L(375, 1030, 375, 1090, RED, 12) + L(705, 1030, 705, 1090, RED, 12) + big(540, 1200, '9 INCHES', 130) + big(540, 330, 'KOLA PENINSULA', 150, maxw=900), 'in'),
 ("In 1970, Soviet scientists start to DRILL, for science.", snow('day', 640) + earth(820, False) + P('M0 830Q270 790 540 826T1080 826V790H0z', '#eef2f2') + rig(540, 826, .78) + big(540, 1120, '1970', 210), 'down'),
 ("It goes deeper than Everest is TALL. Deeper than any OCEAN.", bars(), 'down'),
 ("About four miles down, they find FOSSILS. Microscopic plankton.", earth(-60, False, magnifier(540, 660, 330, C(540, 660, 330, '#3c5a50') + plank(450, 590, 90) + plank(670, 750, 66) + plank(640, 510, 44) + plank(430, 830, 50)) + big(540, 250, '4 MILES DOWN', 160)), 'in'),
 ("Then comes the HEAT. They expect a hundred degrees Celsius. They get a hundred and EIGHTY.", earth(-60, True) + R(70, 230, 940, 970, '#1a0f0c', 24, op=.72) + big(310, 340, 'EXPECTED', 100) + big(770, 340, 'ACTUAL', 100) + thermo(310, 870, .5, '100°C', GOLD) + thermo(770, 870, .92, '180°C', '#ff7a4a'), 'in'),
 ("The rock acts like PLASTIC. Drilling is nearly impossible.", earth(-60, True, ''.join(P(f'M{540+k*340} {260+i*130}Q{540+k*200} {200+i*130} {540+k*60} {270+i*130}', 'none', '#ffd08a', 16, .75) for k in (-1, 1) for i in range(7)) + P('M512 -10V330C512 460 536 480 536 600C536 760 506 800 506 900C506 1000 532 1040 534 1920H546C548 1040 574 1000 574 900C574 800 544 760 544 600C544 480 568 460 568 330V-10z', '#0e0a08') + R(533, -10, 14, 480, '#aab4b8') + P('M514 455H566L540 520z', BRASS, INK, 5) + big(540, 1130, 'LIKE PLASTIC', 180, maxw=880), shaft=False), 'left'),
 ("They stop at seven and a half MILES.", earth(-60, True, big(540, 470, '7.5 MILES', 230, maxw=900) + big(540, 620, '12,262 METERS', 130, maxw=800), 900), 'down'),
 ("That's about 0.2 PERCENT of the way to the Earth's centre.", R(0, 0, 1080, 1920, '#0b0f1c') + ''.join(C((i*173) % 1080, (i*307) % 1900, 2+i % 3, '#fff', op=.6) for i in range(70)) + C(540, 720, 400, '#3f7f9a') + C(540, 720, 388, '#8b3a22') + C(540, 720, 220, '#d9772b') + C(540, 720, 90, '#ffe08a') + L(540, 332, 540, 720, '#fff', 5, '14 12', .7) + C(540, 326, 16, RED, '#fff', 5) + big(540, 260, '0.2%', 180), 'in'),
 ("Later, people claim they heard SCREAMS from hell. It's a HOAX.", RR + G(news(0, 0, 860, 820, 'SCREAMS FROM HELL?', 0, 'THE "WELL TO HELL" LEGEND'), 540, 640, 1, -3) + stamp(560, 820, 'HOAX', 300, -10, RED, True), 'out'),
 ("Today, the hole is sealed SHUT. Would YOU look inside?", snow('dusk', 560) + lid(540, 800, 1.35) + stamp(540, 400, 'SEALED', 240, -6, RED, True), 'in'),
 ], 1.2)
