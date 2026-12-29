#!/usr/bin/env python3
"""Scale Atlas 2026-12-30 shorts. short1: the universe as one year (times computed). short2: one jump on 7 worlds (heights computed)."""
import json, math, os, random, datetime as dt
from machines import person, P, L, R, C
HERE = os.path.dirname(os.path.abspath(__file__)); G = 1240
W, A, Y, B, RD = '#eef4ed', '#8dc7f7', '#ffd166', '#5b86bd', '#ff7a6b'
def t(x, y, s, txt, fill=W, anchor='middle'): return f'<text x="{x:.0f}" y="{y:.0f}" font-family="Bebas Neue" font-size="{s}" fill="{fill}" text-anchor="{anchor}" letter-spacing="1">{txt}</text>'
def box(x, y, w, h, f, rx=0, ex=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{f}" {ex}/>'
def page(title, sub, note, body, rul='', ground=False, bg=('#134a86', '#0b2545'), gcol='#04142e', seed=1, line=A):
    r = random.Random(seed)
    st = ''.join(f'<circle cx="{r.uniform(0,1080):.0f}" cy="{r.uniform(0,1240):.0f}" r="{r.choice([1.5,2,2.6])}" fill="#fff" opacity="{r.uniform(.2,.6):.2f}"/>' for _ in range(90))
    g = f'<rect y="{G}" width="1080" height="680" fill="{gcol}"/><path d="M0 {G}H1080" stroke="{line}" stroke-width="5"/>' if ground else '<rect y="1500" width="1080" height="420" fill="#04142e" opacity=".55"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920"><defs><radialGradient id="bg" cx=".5" cy=".38" r=".75"><stop offset="0" stop-color="{bg[0]}"/><stop offset="1" stop-color="{bg[1]}"/></radialGradient>'
            '<radialGradient id="gl"><stop offset="0" stop-color="#fff"/><stop offset=".25" stop-color="#ffd166" stop-opacity=".8"/><stop offset="1" stop-color="#ff9f6b" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="1080" height="1920" fill="url(#bg)"/>{st}{g}'+t(540, 235, 112, title)+t(540, 310, 60, sub, A)+(t(540, 360, 38, note) if note else '')+body+rul+'</svg>')
def axis(labels, x0=100, x1=980, y=1640, minor=1):
    """evenly spaced ruler"""
    n = len(labels)-1; o = f'<path d="M{x0} {y}H{x1}" stroke="{A}" stroke-width="5"/>'
    for i in range(n*minor+1): x = x0+(x1-x0)*i/(n*minor); o += f'<path d="M{x:.1f} {y}v{26 if i%minor==0 else 14}" stroke="{A}" stroke-width="4"/>'
    return o+''.join(t(x0+(x1-x0)*i/n+(-10 if i==0 else 10 if i==n else 0), y+68, 36, l, W, 'start' if i==0 else 'end' if i==n else 'middle') for i, l in enumerate(labels) if l)
S1, S2 = [], []
def add(l, svg, vo, move='in'): l.append({'svg': svg, 'vo': vo, 'move': move})

# ================= short 1
AGE = 13.787e9; YEAR = 365*86400
def when(ago): return dt.datetime(2026, 12, 31)+dt.timedelta(days=1)-dt.timedelta(seconds=ago/AGE*YEAR)
EV = {'sun': 4.568e9, 'dino': 231e6, 'kpg': 66.0e6, 'sapiens': 3e5, 'pyr': 2026+2560, 'col': 2026-1492, 'life': 80}
if __name__ == '__main__':
    print('1 s =', AGE/YEAR, 'yr'); [print(k, when(v), f'{v/AGE*YEAR:.3f} s before midnight') for k, v in EV.items()]
def cal(cx, cy, w, month, day, sub='', col=RD):
    h = w*1.02
    return (box(cx-w/2, cy-h/2, w, h, W, 26)+box(cx-w/2, cy-h/2, w, h*.24, col, 26)+box(cx-w/2, cy-h/2+h*.16, w, h*.08, col)+t(cx, cy-h/2+h*.185, w*.17, month, '#fff')+t(cx, cy+h*.34, w*.66, day, '#0b2545')
            + ''.join(box(cx+s*w*.28-9, cy-h/2-24, 18, 50, A, 9) for s in (-1, 1))+(t(cx, cy+h*.46, w*.1, sub, B) if sub else ''))
def rock(x, y, r, tail=True):
    o = f'<path d="M{x+r*.3:.0f} {y-r*.9:.0f}L{x+r*5:.0f} {y-r*5.4:.0f}L{x+r*.95:.0f} {y+r*.2:.0f}Z" fill="{Y}" opacity=".75"/><path d="M{x} {y-r*.7:.0f}L{x+r*3.4:.0f} {y-r*3.6:.0f}L{x+r*.8:.0f} {y+r*.1:.0f}Z" fill="{RD}"/>' if tail else ''
    return o+f'<circle cx="{x}" cy="{y}" r="{r}" fill="#7a5a44"/><circle cx="{x-r*.3}" cy="{y-r*.2}" r="{r*.22}" fill="#5a4030"/><circle cx="{x+r*.3}" cy="{y+r*.35}" r="{r*.16}" fill="#5a4030"/>'
def rex(x, y, s, c='#6fae5c', flip=1):  # simple long-neck, feet at y, length 200*s
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})"><path fill="{c}" d="M0 -46C30 -52 46 -66 70 -72C96 -78 116 -74 130 -84C146 -98 152 -122 162 -140C168 -150 192 -150 198 -140Q202 -132 192 -130L178 -128C170 -112 166 -84 150 -62C146 -54 142 -50 141 -44L142 0H126L122 -34H86L84 0H66L62 -38C44 -42 20 -40 0 -46Z"/><circle cx="182" cy="-140" r="2.6" fill="#0b2545"/></g>'
def yeargrid(upto, marks, x0=112, y0=440, cw=71.5, ch=22.6):
    """365 day cells, one column per month; cells after `upto` stay dark"""
    o = ''; d = dt.date(2026, 1, 1)
    for i in range(365):
        q = d+dt.timedelta(days=i); on = i <= upto
        o += box(x0+(q.month-1)*cw, y0+(q.day-1)*ch, cw-9, ch-5, marks.get((q.month, q.day), '#3a6fae' if on else '#0f3158'), 4)
    return o+''.join(t(x0+m*cw+(cw-9)/2, y0-16, 40, 'JFMAMJJASOND'[m], A) for m in range(12))
add(S1, page('TODAY', 'IN COSMIC TIME', '', cal(400, 720, 560, 'DECEMBER', '30')+rock(700, 860, 95)+rex(110, 1235, 1.55)+rex(640, 1235, 1.1, '#4f8a4a'), axis(['DEC 1', '', '', '', 'DEC 31'], minor=6), True, seed=3), 'TODAY, December 30th, is the day the dinosaurs DIED.')
AX = ['BIG BANG', '', '', '', 'NOW']
add(S1, page('ONE YEAR', '= 13.8 BILLION YEARS', 'EVERY CELL IS A DAY: 37.8 MILLION YEARS', yeargrid(364, {}), axis(AX, minor=3)), 'Squeeze the whole UNIVERSE into one year. Every second is 437 years.')
add(S1, page('JANUARY 1', 'MIDNIGHT: THE BIG BANG', '', f'<circle cx="540" cy="800" r="420" fill="url(#gl)"/>'+''.join(f'<path d="M{540+math.cos(k*.3927)*170:.0f} {800+math.sin(k*.3927)*170:.0f}L{540+math.cos(k*.3927)*(400 if k%2 else 330):.0f} {800+math.sin(k*.3927)*(400 if k%2 else 330):.0f}" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".8"/>' for k in range(16))+f'<circle cx="540" cy="800" r="90" fill="#fff"/>', axis(AX, minor=3)), 'At midnight on January FIRST, the Big Bang.')
sd = when(EV['sun']); n = (sd.date()-dt.date(2026, 1, 1)).days
add(S1, page('SEPTEMBER 2', 'THE SUN LIGHTS UP', 'BRIGHT CELLS: TIME ALREADY GONE', yeargrid(n, {(9, 2): Y})+f'<circle cx="{112+8*71.5+31:.0f}" cy="{440+22.6+9:.0f}" r="48" fill="url(#gl)"/>', axis(AX, minor=3)), 'The SUN only shows up in September.')
def dec(a, b, col, xm=None, extra=''):
    """December, 7 columns; bars filled for the exact time span a..b"""
    cw, ch, x0, y0 = 126, 126, 99, 470; o = ''
    for d in range(1, 32):
        i = d+1; x, y = x0+(i % 7)*cw, y0+(i//7)*ch*1.04; s = dt.datetime(2026, 12, d); e = s+dt.timedelta(days=1)   # Dec 1 2026 is a Tuesday (Sunday-first grid)
        o += box(x, y, cw-10, ch-10, '#0f3158', 12); f0, f1 = max(a, s), min(b, e)
        if f1 > f0: u, v = (f0-s)/(e-s), (f1-s)/(e-s); o += box(x+u*(cw-10), y, (v-u)*(cw-10), ch-10, col, 8 if v-u > .3 else 2)
        if d == xm: o += box(x-4, y-4, cw-2, ch-2, 'none', 14, f'stroke="{RD}" stroke-width="8"')
        o += t(x+14, y+44, 42, str(d), W, 'start')
    return o+extra
dn, kp = when(EV['dino']), when(EV['kpg'])
DX = ['DEC 1', '', '', '', 'DEC 31']
add(S1, page('DECEMBER 25', 'THE FIRST DINOSAURS', '', dec(dn, dn+dt.timedelta(hours=2.9), '#6fae5c', 25)+rex(560, 1200, 1.7), axis(DX, minor=6)), 'Dinosaurs arrive on CHRISTMAS Day.')
add(S1, page('DECEMBER 30', '6:04 AM: ASTEROID', 'GREEN: THE ENTIRE AGE OF DINOSAURS', dec(dn, kp, '#6fae5c', 30)+rock(625, 1140, 58), axis(DX, minor=6)), 'And they are gone THIS morning, just after six.')
def clock(cx, cy, r, h, m, sec=None):
    o = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{W}" stroke="{A}" stroke-width="16"/>'+''.join(f'<path d="M0 {-r*.86}V{-r*(.7 if k%3==0 else .78)}" stroke="#0b2545" stroke-width="{12 if k%3==0 else 6}" transform="translate({cx} {cy}) rotate({k*30})"/>' for k in range(12))
    hnd = lambda a, l, w, c: f'<path d="M0 {r*.1}V{-r*l}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" transform="translate({cx} {cy}) rotate({a:.1f})"/>'
    o += hnd((h % 12+m/60)*30, .46, 24, '#0b2545')+hnd(m*6, .68, 16, '#0b2545')+(hnd(sec*6, .74, 8, RD) if sec is not None else '')
    return o+f'<circle cx="{cx}" cy="{cy}" r="18" fill="{RD}"/>'
def wedge(cx, cy, r, a0, a1, c): f = lambda a: f'{cx+r*math.sin(math.radians(a)):.1f} {cy-r*math.cos(math.radians(a)):.1f}'; return f'<path d="M{cx} {cy}L{f(a0)}A{r} {r} 0 {int(a1-a0>180)} 1 {f(a1)}Z" fill="{c}"/>'
hs = when(EV['sapiens'])
b = clock(540, 720, 300, 23, 48.57)+wedge(540, 720, 210, 48.57*6, 360, 'rgba(255,209,102,.6)')
add(S1, page('DECEMBER 31', '11:48 PM: HUMANS', 'HOMO SAPIENS, ABOUT 300,000 YEARS AGO', b+''.join(f'<g transform="translate({150+i*150} 1235) scale({s})">{person()}</g>' for i, s in enumerate((70, 85, 100, 90, 78, 66)))+t(540, 1090, 1, ''), axis(['11 PM', '', '', '', 'MIDNIGHT'], minor=3)), 'Humans? Not until TOMORROW night, at 11:48.')
def last(sec, ev, lab, icon, big):
    """bar = the last `sec` seconds of the year"""
    k = 880/sec; x = 980-ev*k
    return box(100, 1030, 880, 120, '#0f3158', 12)+box(x, 1030, ev*k, 120, Y, 4)+f'<path d="M{x:.0f} 1000V1180" stroke="{RD}" stroke-width="8"/>'+t(540, 520, 210, big, Y)+icon
pyr = lambda cx, y, w: f'<path d="M{cx-w/2} {y}L{cx} {y-w*.637:.0f}L{cx+w/2} {y}Z" fill="#e0b872"/><path d="M{cx} {y-w*.637:.0f}L{cx+w/2} {y}H{cx+w*.12}Z" fill="#b98a4a"/>'
add(S1, page('THE PYRAMIDS', 'GREAT PYRAMID, ABOUT 2560 BC', '', last(20, 10.5, '', pyr(540, 930, 500), '10.5 SECONDS'), axis(['-20 S', '-15', '-10', '-5', 'MIDNIGHT'], minor=5)), 'The Great PYRAMID goes up with ten seconds left.')
ship = '<g transform="translate(330 610) scale(2.1)"><path d="M10 110H190L172 146H34Z" fill="#8a5a34"/><path d="M60 108V20M112 108V4M158 108V34" stroke="#e8edf2" stroke-width="5"/><path d="M38 34H82Q90 60 80 86H40Q50 60 38 34ZM84 18H142Q152 56 140 90H86Q98 54 84 18ZM140 46H176Q184 68 174 90H142Q150 68 140 46Z" fill="#eef4ed"/><path d="M113 34V74M96 52H130" stroke="#d8433b" stroke-width="7"/></g>'
add(S1, page('1492', 'COLUMBUS CROSSES THE ATLANTIC', '', last(4, 534/437.18, '', ship, '1.2 SECONDS'), axis(['-4 S', '-3', '-2', '-1', 'MIDNIGHT'], minor=5)), 'Columbus sails with ONE second to go.')
add(S1, page('YOUR LIFE', 'ALL 80 YEARS OF IT', '', last(1, 80/437.18, '', f'<g transform="translate(470 940) scale(200)">{person()}</g>', '0.18 SECONDS'), axis(['-1 S', '', '-0.5', '', 'MIDNIGHT'], minor=5)), 'And your whole LIFE? Less than a fifth of a second.')
b = yeargrid(364, {(1, 1): '#fff', (9, 2): Y, **{(12, d): '#6fae5c' for d in range(25, 30)}, (12, 30): RD, (12, 31): A})
b += ''.join(box(112+i*0, 1190, 0, 0, W) for i in range(0))
add(S1, page('YOUR TURN', 'WHAT COMES NEXT?', 'BIG BANG, SUN, DINOSAURS, ASTEROID, US', b, axis(AX, minor=3)), 'So what will YOU do with yours?')

# ================= short 2
H0, g0 = .4572, 9.81; v = math.sqrt(2*g0*H0)  # 18 in on Earth
def h(g, Rb=None): x = v*v/2/g; return x*Rb/(Rb-x) if Rb else x
HT = {'jup': h(24.79), 'mars': h(3.71), 'moon': h(1.62), 'pluto': h(.62), 'phobos': h(.0057, 11100)}
def air(g, Rb):  # time aloft with inverse-square gravity
    H = h(g, Rb); n = 40000; T = 0
    for i in range(n):
        x = H*(1-((i+.5)/n)**2); vv = math.sqrt(max(1e-12, v*v-2*g*Rb*x/(Rb+x))); T += H*2*((i+.5)/n)/n/vv
    return 2*T
if __name__ == '__main__': print('takeoff', v, {k: (round(x, 3), round(x/.3048, 2)) for k, x in HT.items()}, 'phobos air min', air(.0057, 11100)/60)
def jumper(cx, y, s, col=W, rot=0):  # arms up, 1.75 m to top of head, feet at y; s = px per metre
    return f'<g transform="translate({cx:.1f} {y:.1f}) rotate({rot}) scale({s*.0175:.4f})" fill="{col}"><circle cy="-92" r="8"/><path d="M-10 -82H10L27 -108Q31 -112 34 -108Q36 -105 34 -101L12 -66V-40L22 -20L14 -1Q11 2 7 -1L12 -20L0 -38L-10 -20L-13 0Q-17 3 -20 0L-20 -22L-12 -42V-66L-34 -101Q-36 -105 -34 -108Q-31 -112 -27 -108Z"/></g>'
def ruler(ppm, step, u='M', f=1):
    o = f'<path d="M100 1640H980" stroke="{A}" stroke-width="5"/>'; i = 0
    while 100+i*ppm*step/2 <= 981: x = 100+i*ppm*step/2; o += f'<path d="M{x:.1f} 1640v{26 if i%2==0 else 14}" stroke="{A}" stroke-width="4"/>'+(t(x, 1708, 36, '0' if i == 0 else f'{i//2*step*f:g} {u}') if i % 2 == 0 and x < 960 else ''); i += 1
    return o
def dimv(x, hp, txt, s=60, side=1): return f'<path d="M{x} {G}V{G-hp:.1f}M{x-16} {G}h32M{x-16} {G-hp:.1f}h32" stroke="{Y}" stroke-width="6" fill="none"/>'+t(x+30*side, G-hp/2+20, s, txt, Y, 'start' if side > 0 else 'end')
def planet(cx, cy, r, c, c2, bands=False):
    o = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/>'
    if bands: o += ''.join(f'<path d="M{cx-math.sqrt(max(0,r*r-(d*r)**2)):.0f} {cy+d*r:.0f}H{cx+math.sqrt(max(0,r*r-(d*r)**2)):.0f}" stroke="{c2}" stroke-width="{r*.13:.0f}"/>' for d in (-.55, -.15, .3, .65))
    else: o += ''.join(f'<circle cx="{cx+a*r:.0f}" cy="{cy+b_*r:.0f}" r="{q*r:.0f}" fill="{c2}"/>' for a, b_, q in ((-.4,-.3,.2),(.3,.1,.26),(-.15,.5,.16),(.45,-.45,.12)))
    return o
def bennu(cx, cy, r):
    r_ = random.Random(5); pts = []
    for k in range(40): a = k*math.pi/20; q = r*(1-.17*abs(math.sin(a))**1.3+r_.uniform(-.018, .018)); pts.append((cx+q*math.cos(a), cy+q*math.sin(a)*.93))
    o = '<path d="M'+'L'.join(f'{x:.0f} {y:.0f}' for x, y in pts)+'Z" fill="#6d7480"/>'
    for _ in range(60):
        a, q = r_.uniform(0, 6.28), r*.8*math.sqrt(r_.random()); o += f'<circle cx="{cx+q*math.cos(a):.0f}" cy="{cy+q*math.sin(a)*.85:.0f}" r="{r_.uniform(4, r*.055):.0f}" fill="{r_.choice(["#565d69","#848c99","#4a505b"])}"/>'
    return o
dash = lambda d, c=Y: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="7" stroke-dasharray="6 20" stroke-linecap="round"/>'
SP = ('#0f2f5c', '#050d1c'); NT = 'SAME TAKEOFF SPEED EVERY TIME'
add(S2, page('DO NOT JUMP', 'ASTEROID BENNU', 'PERSON NOT TO SCALE', bennu(440, 1010, 300)+dash('M520 700C600 610 680 560 760 510')+jumper(810, 540, 95, W, 35), ruler(600/490, 200), bg=SP, seed=8), 'Jump here, and you NEVER come back down.')
p = 330
def w1(title, sub, hh, lab, bg, gc, lc, vo, ppm, step, extra='', cx=430, note=NT, f='M', fk=1):
    add(S2, page(title, sub, note, extra+jumper(cx, G-hh*ppm, ppm)+dimv(cx+230 if ppm > 200 else cx+130, hh*ppm, lab, 90)+(f'<ellipse cx="{cx}" cy="{G+4}" rx="{70}" ry="9" fill="#000" opacity=".3"/>'), ruler(ppm, step, f, fk), True, bg, gc, 5, lc), vo)
w1('EARTH', 'A DECENT JUMP', H0, '18 IN', ('#4a90d0', '#134074'), '#2f5d3a', '#7fc08a', 'On EARTH, a decent jump is 18 inches.', p, 1)
w1('JUPITER', 'IF IT HAD A FLOOR', HT['jup'], '7 IN', ('#b9875a', '#4a2f22'), '#3b2418', '#e0b48a', 'On JUPITER, if it had a floor? Seven.', p, 1, planet(850, 560, 150, '#d9a877', '#a8703f', True))
w1('MARS', '38% OF EARTH GRAVITY', HT['mars'], '4 FT', ('#c9724a', '#4d2015'), '#5a2718', '#e59a72', 'MARS gives you about four feet.', 230, 1)
pp = 135
door = box(690, G-2.03*pp, .82*pp, 2.03*pp, '#8a5a34', 4)+box(684, G-2.09*pp, .82*pp+12, 2.09*pp, 'none', 4, f'stroke="{W}" stroke-width="8"')+f'<circle cx="{690+.7*pp:.0f}" cy="{G-1*pp:.0f}" r="7" fill="{Y}"/>'+t(690+.41*pp, G-2.09*pp-24, 44, 'DOOR')
w1('THE MOON', 'ONE SIXTH OF EARTH GRAVITY', HT['moon'], '9 FT', SP, '#5d6470', '#b9c2cf', 'On the MOON, your feet would clear the top of a door.', pp, 2, door+planet(860, 560, 90, '#4a90d0', '#6fae5c'), 300)
pp = 68
hs_ = box(560, G-5.4*pp, 5.6*pp, 5.4*pp, '#c9d3de')+f'<path d="M{536} {G-5.4*pp:.0f}L{560+2.8*pp:.0f} {G-7.0*pp:.0f}L{584+5.6*pp:.0f} {G-5.4*pp:.0f}Z" fill="#8a4c3a"/>'+''.join(box(560+x*pp, G-y*pp, 1*pp, 1.1*pp, '#16304f') for x, y in ((.7,4.8),(2.3,4.8),(3.9,4.8),(.7,2.2),(3.9,2.2)))+box(560+2.3*pp, G-2.1*pp, 1*pp, 2.1*pp, '#8a5a34')
add(S2, page('PLUTO', '6% OF EARTH GRAVITY', NT, hs_+jumper(300, G-HT['pluto']*pp, pp)+dimv(410, HT['pluto']*pp, '24 FT', 70, -1)+t(560+2.8*pp, G+50, 1, ''), ruler(pp, 4), True, SP, '#7a6a5a', 5, '#d8c3a5'), 'On little PLUTO, you could sail over a two-story house.')
pp = .83
def burj(x, k):
    return f'<g fill="{W}">'+''.join(f'<rect x="{x-w*k:.1f}" y="{G-z1*k:.1f}" width="{2*w*k:.1f}" height="{(z1-z0)*k+.6:.1f}"/>' for w, z0, z1 in ((64,0,120),(56,120,220),(47,220,320),(38,320,420),(29,420,510),(21,510,585),(12,585,680),(6,680,760),(2.5,760,828)))+'</g>'
def ph(big, sub, cx=360): return burj(800, pp)+t(800, G-828*pp-24, 44, 'BURJ KHALIFA')+dash(f'M{cx} {G}V{G-HT["phobos"]*pp+10:.0f}')+f'<circle cx="{cx}" cy="{G-HT["phobos"]*pp:.0f}" r="60" fill="none" stroke="{Y}" stroke-width="6"/>'+jumper(cx, G-HT['phobos']*pp+34, 38)+t(560, 850, 100, big, Y)+t(560, 905, 44, sub, W)
def p_(big, sub, vo): add(S2, page('PHOBOS', 'A TINY MOON OF MARS', 'PERSON ENLARGED / HEIGHTS TO SCALE', ph(big, sub), ruler(pp, 200), True, SP, '#4a4038', 6, '#a8927d'), vo)
p_('2,800 FT', 'ABOUT 850 M', "Now try Phobos, a moon of Mars. You'd rise as high as the Burj KHALIFA.")
p_('19 MINUTES', 'UP AND BACK DOWN', 'And you would be up there for about 19 MINUTES.')
add(S2, page('BENNU', 'ESCAPE SPEED: ABOUT 0.45 MPH', 'YOUR JUMP: 6.7 MPH', bennu(440, 1000, 270)+dash('M520 720C600 620 680 560 760 510')+jumper(810, 540, 95, W, 35), ruler(540/490, 200), bg=SP, seed=9), "But Bennu can barely hold on to ANYTHING. One jump, and you're gone, for good.")
its = [('JUPITER', '7 IN', '#d9a877'), ('EARTH', '18 IN', '#4a90d0'), ('MARS', '4 FT', '#c9724a'), ('MOON', '9 FT', '#b9c2cf'), ('PLUTO', '24 FT', '#d8c3a5'), ('PHOBOS', '2,800 FT', '#a8927d'), ('BENNU', 'GONE', '#848c99')]
b = ''.join(f'<circle cx="170" cy="{455+i*118}" r="44" fill="{c}"/>'+t(245, 480+i*118, 76, n, W, 'start')+t(960, 480+i*118, 76, q, Y, 'end')+f'<path d="M126 {514+i*118}H960" stroke="{B}" stroke-width="2" opacity=".5"/>' for i, (n, q, c) in enumerate(its))
add(S2, page('ONE JUMP', 'SEVEN WORLDS', NT, b, '', bg=SP, seed=4), 'So, which one would you try FIRST?')
for n, s in (('short1', S1), ('short2', S2)):
    json.dump({'format': 'short', 'style': 'clean', 'accent': '#8dc7f7', 'voice': 'am_michael', 'speed': 1.0, 'scenes': s}, open(os.path.join(HERE, n+'.json'), 'w'), ensure_ascii=False)
    print(n, len(s), sum(len(x['vo'].split()) for x in s), 'words')
