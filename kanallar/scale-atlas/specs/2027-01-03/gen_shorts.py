#!/usr/bin/env python3
"""Scale Atlas 2027-01-03 shorts. short1: the Sun's apparent size from other worlds (angles computed). short2: bite force, columns to scale (lbf)."""
import importlib.util, json, math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PREV = os.path.join(HERE, '..', '2027-01-02'); sys.path.insert(0, PREV)
sp = importlib.util.spec_from_file_location('prev', os.path.join(PREV, 'gen_shorts.py')); prev = importlib.util.module_from_spec(sp); sp.loader.exec_module(prev)
from icons import person, W, A, Y, NV, P, L, C, E, R, DEFS, at
t, page, ruler, put, BL, add, dimv = prev.t, prev.page, prev.ruler, prev.put, prev.BL, prev.add, prev.dimv
G = 1240; RD = '#ff7a6b'; BB = '#5b86bd'; S1, S2 = [], []
# ================= short 1: the Sun's angular diameter (degrees)
RS, AU = 695700, 149597870.7
ang = lambda km: 2*math.degrees(math.asin(RS/km))
DIST = dict(mercury=.387, venus=.723, earth=1, mars=1.524, jupiter=5.203, saturn=9.57, uranus=19.17, neptune=30.18)
AN = {k: ang(v*AU) for k, v in DIST.items()}; JAN, JUL = ang(147.10e6), ang(152.10e6)
PK = 2*math.degrees(math.asin(1/9.86)); KE = [2*math.degrees(math.asin(r*RS/(a*AU))) for r, a in ((2.362, .03462), (2.418, .03368))]; KEL = sum(KE)/2
if __name__ == '__main__':
    print({k: (round(v, 4), 'x%.2f' % (v/AN['earth']), '1/%.1f' % (AN['earth']/v)) for k, v in AN.items()})
    print('jan/jul', JAN, JUL, JAN/JUL, 'parker', PK, PK/AN['earth'], 'kelt', KE, KEL/AN['earth'], 'year h', 1.4811*24, 'neptune x full moon', 400000/DIST['neptune']**2)
SD = ('<radialGradient id="su"><stop offset="0" stop-color="#fffdf0"/><stop offset=".75" stop-color="#ffe27a"/><stop offset="1" stop-color="#ffb52e"/></radialGradient>'
      '<radialGradient id="gl"><stop offset=".35" stop-color="#ffd166" stop-opacity=".5"/><stop offset="1" stop-color="#ffd166" stop-opacity="0"/></radialGradient>'
      '<radialGradient id="bl"><stop offset="0" stop-color="#ffffff"/><stop offset=".8" stop-color="#dcebff"/><stop offset="1" stop-color="#9cc6ff"/></radialGradient>')
def sun(x, y, d, glow=1.45, f='url(#su)'): return C(x, y, d/2*glow+10, 'url(#gl)')+C(x, y, d/2, f)
def ring(x, y, d): return f'<circle cx="{x}" cy="{y}" r="{d/2:.1f}" fill="none" stroke="{W}" stroke-width="5" stroke-dasharray="12 12"/>'
def sky(c0, c1, body): return f'<defs>{SD}<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient></defs><rect width="1080" height="{G}" fill="url(#sk)"/>'+body
def stars(n=90, seed=4):
    r = random.Random(seed); return ''.join(C(round(r.uniform(0, 1080)), round(r.uniform(380, 1050)), r.choice([1.5, 2, 2.6]), '#fff', f'opacity="{r.uniform(.2,.6):.2f}"') for _ in range(n))
def hills(c, d, seed=1, h=110, craters=False, rocks=False):
    r = random.Random(seed); o = ''
    for k, (col, hh) in enumerate(((c, h), (d, h*.5))):
        pts = [(x, G-hh*r.uniform(.45, 1)) for x in range(-60, 1200, 135)]; s = f'M-60 {G+4}L{pts[0][0]} {pts[0][1]:.0f}'
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]): s += f'C{x0+67} {y0:.0f} {x1-67} {y1:.0f} {x1} {y1:.0f}'
        o += P(s+f'V{G+4}Z', col)
    if craters: o += ''.join(E(x, G-16, w, w*.16, c)+E(x, G-13, w*.8, w*.1, '#3c3a3a') for x, w in ((170, 70), (470, 46), (830, 90)))
    if rocks: o += ''.join(P(f'M{x} {G+2}l{w*.15:.0f} {-w*.5:.0f}l{w*.4:.0f} {-w*.16:.0f}l{w*.35:.0f} {w*.3:.0f}l{w*.1:.0f} {w*.36:.0f}Z', c) for x, w in ((90, 90), (380, 50), (760, 120), (930, 60)))
    return o
def clouds(cols, seed=2, y0=1025):
    r = random.Random(seed); o = ''; n = len(cols)
    for i, c in enumerate(cols):
        y = y0+i*(G-y0)/n; o += P(f'M-20 {G+4}V{y:.0f}'+''.join(f'Q{x+45} {y-r.uniform(12,46):.0f} {x+90} {y+r.uniform(-8,8):.0f}' for x in range(-20, 1100, 90))+f'V{G+4}Z', c)
    return o
DG = lambda n: f'{n:g}°'; p = 400; ex, ey = 800, 760; DE = AN['earth']*p
fig = lambda: ring(ex, ey, DE)+t(ex, ey+DE/2+62, 50, 'OUR SUN', W)+t(ex, ey+DE/2+112, 50, 'FROM EARTH', W)
def world(name, sub, k, c0, c1, land, big, vo, note='SAME SCALE, AVERAGE DISTANCE', col=Y, move='in', veil='', x=330):
    d = AN[k]*p
    b = sky(c0, c1, stars() if k != 'mars' else '')+sun(x, ey, d, 1.45 if d > 60 else 2.2)+veil+fig()+t(x, ey+max(d/2, 60)+96, 96, big, col)+land
    add(S1, page(name, sub, note, b, ruler(p, 1, DG)), vo, move)
q = 1000
b = sky('#3f86c8', '#bfe0f5', '')+C(540, 760, 470, 'url(#gl)')+f'<clipPath id="lh"><rect x="0" y="300" width="540" height="900"/></clipPath><clipPath id="rh"><rect x="540" y="300" width="540" height="900"/></clipPath><g clip-path="url(#lh)">{C(540, 760, JAN*q/2, "url(#su)")}</g><g clip-path="url(#rh)">{C(540, 760, JUL*q/2, "#ff9f43")}</g>'+L('M540 440V1075', NV, 6)+t(405, 785, 84, 'JAN 3', NV).replace(f'stroke="{NV}"', 'stroke="none"')+t(670, 785, 84, 'JULY', NV).replace(f'stroke="{NV}"', 'stroke="none"')+hills('#2c6e5a', '#1d4f46', 3, 120)
add(S1, page('CLOSEST OF THE YEAR', 'THE SUN, JANUARY VS JULY', '91.4 VS 94.5 MILLION MILES', b, ruler(q, .2, DG)), 'Right now, the Sun is 3 MILLION miles closer than in July.')
b = sky('#3f86c8', '#bfe0f5', '')+sun(540, ey-20, DE)+L(f'M{540-DE/2:.0f} {ey+120}h{DE:.0f}m0 -14v28M{540-DE/2:.0f} {ey+106}v28', Y, 6)+t(540, ey+215, 100, 'HALF A DEGREE', Y)+hills('#2c6e5a', '#1d4f46', 5, 120)+put(person('#123b38'), 180, 95, G-40)
add(S1, page('FROM EARTH', 'ONLY 3% WIDER THAN IN JULY', '', b, ruler(p, 1, DG)), "Can't tell? It's only 3 percent wider. So let's MOVE.")
world('FROM MERCURY', 'THE CLOSEST PLANET', 'mercury', '#000309', '#0b1220', hills('#77706a', '#554f4b', 2, 90, craters=True), '2.6X WIDER', 'From MERCURY? About two and a HALF times wider.')
veil = ''.join(E(x, y, w, h, c, f'opacity="{o}"') for x, y, w, h, c, o in ((300, 640, 420, 70, '#e9bd6c', .93), (420, 740, 480, 80, '#dba650', .95), (240, 840, 420, 70, '#e9bd6c', .93), (420, 900, 420, 50, '#dba650', .9)))
b = sky('#b9792a', '#eec27a', '')+sun(330, ey, AN['venus']*p)+veil+ring(330, ey, AN['venus']*p)+t(330, ey+25, 110, '?', W)+fig()+t(330, ey+240, 88, '1.4X WIDER', Y)+hills('#8c4f22', '#5e3216', 6, 110, rocks=True)
add(S1, page('FROM VENUS', 'HIDDEN BEHIND THICK CLOUDS', 'SAME SCALE, AVERAGE DISTANCE', b, ruler(p, 1, DG)), "VENUS? You'd never see it. Too CLOUDY.", 'right')
world('FROM MARS', 'A SMALLER, COLDER SUN', 'mars', '#a8683f', '#dca87a', hills('#a04a28', '#743019', 7, 120, rocks=True), 'TWO THIRDS', 'From MARS? Two thirds.')
world('FROM JUPITER', '5 TIMES FARTHER THAN US', 'jupiter', '#141021', '#5a3a30', clouds(['#a8704a', '#e2c49c', '#b9784e', '#ead7b7']), 'ONE FIFTH', 'JUPITER? One FIFTH.')
b = sky('#05070f', '#123a52', stars())+sun(190, ey, AN['saturn']*p, 2.4)+t(210, ey-70, 72, 'SATURN')+t(210, ey+110, 84, '1/10', Y)+sun(480, ey, AN['uranus']*p, 2.6)+t(480, ey-70, 72, 'URANUS')+t(480, ey+110, 84, '1/19', Y)+fig()+clouds(['#3f8f9c', '#6fc0c6', '#a5e0de'], 5)
add(S1, page('FARTHER OUT', 'FROM SATURN, THEN URANUS', 'SAME SCALE, AVERAGE DISTANCE', b, ruler(p, 1, DG)), 'SATURN, a tenth. URANUS, about half of THAT.')
b = sky('#02040c', '#16357e', stars())+sun(330, ey, AN['neptune']*p, 7)+f'<circle cx="330" cy="{ey}" r="58" fill="none" stroke="{Y}" stroke-width="5"/>'+t(330, ey-90, 72, 'THE SUN')+t(330, ey+150, 96, '1/30', Y)+fig()+clouds(['#274fa8', '#3d6fd0', '#6c9cec'], 8)
add(S1, page('FROM NEPTUNE', '400X BRIGHTER THAN A FULL MOON', 'SAME SCALE, AVERAGE DISTANCE', b, ruler(p, 1, DG)), 'From NEPTUNE? A dot. Yet still four hundred times brighter than our full MOON.')
p2 = 22; dE = AN['earth']*p2; fist = L(f'M100 1590h{10*p2}M100 1576v28M{100+10*p2} 1576v28', Y, 5)+t(345, 1604, 40, "= YOUR FIST AT ARM'S LENGTH", Y, 'start')
def probe(x, y, k): return at(R(-.16, -.5, .32, .09, '#f2f5f8')+P('M-.12 -.4H.12L.07 .0H-.07Z', '#8fa0b3')+R(-.07, 0, .14, .32, '#c9a24a')+P('M-.07 .06L-.36 .2V.3L-.07 .16ZM.07 .06L.36 .2V.3L.07 .16Z', '#3d6fb5')+L('M0 .32V.5', W, .02), x, y, k)
b = sky('#1a0d05', '#3a1c0a', stars(60))+sun(400, 720, PK*p2, 1.9)+t(400, 975, 100, '22X WIDER', Y)+C(800, 720, dE/2, '#ffe27a')+t(800, 670, 50, 'FROM EARTH')+f'<g transform="rotate(-62 840 980)">{probe(840, 980, 230)}</g>'+t(820, 1165, 50, 'PROBE NOT TO SCALE', A)
add(S1, page('PARKER SOLAR PROBE', 'JUST 3.8 MILLION MILES AWAY', 'ZOOMED OUT: CHECK THE RULER', b, ruler(p2, 10, DG)+fist), "Now flip it. NASA's PARKER probe sees a Sun TWENTY-TWO times wider.")
b = sky('#1b2c5e', '#a9c8ff', '')+C(540, 750, KEL*p2/2+50, '#dcebff', 'opacity=".35"')+C(540, 750, KEL*p2/2, 'url(#bl)')+C(540, 540, dE/2, '#ff9d2e')+t(565, 558, 56, '= OUR SUN FROM EARTH', W, 'start')+t(540, 820, 170, '70 SUNS', Y)+t(540, 900, 84, 'ACROSS', Y)+clouds(['#c4532b', '#e57b3d', '#8d2f1d'], 9, 1080)
add(S1, page('PLANET KELT-9b', 'ITS STAR FILLS THE SKY', 'ABOUT 38° WIDE', b, ruler(p2, 10, DG)+fist), "But THIS planet hugs its star. SEVENTY Suns wide.")
k = 62; cx, cy = 540, 760; rs = 2.39*k; ra = .03415*AU/RS*k
b = sky('#060b1c', '#14244d', stars(80))+C(cx, cy, rs*1.35, '#9cc6ff', 'opacity=".25"')+C(cx, cy, rs, 'url(#bl)')+f'<ellipse cx="{cx}" cy="{cy}" rx="{ra:.0f}" ry="{ra*.72:.0f}" fill="none" stroke="{Y}" stroke-width="6" stroke-dasharray="4 16"/>'+C(cx+ra*.77, cy+ra*.72*.64, 1.89*71492/RS*k, '#e5703a')+t(cx+ra*.77-20, cy+ra*.72*.64+80, 60, 'KELT-9b')+t(cx, cy+14, 72, 'ITS STAR', NV).replace(f'stroke="{NV}"', 'stroke="none"')
add(S1, page('1 YEAR = 36 HOURS', 'ABOUT 7,800°F ON THE DAY SIDE', 'SIZES AND DISTANCE TO SCALE, ORBIT TILTED', b, ruler(k, 5, lambda n: f'{n} SUN RADII' if n == 5 else f'{n}'), ts=124), 'Its whole YEAR lasts 36 hours.')
b = sky('#05070f', '#14244d', stars(80)); xs = [('MERCURY', 'mercury', 280, 590), ('EARTH', 'earth', 600, 590), ('MARS', 'mars', 850, 590), ('JUPITER', 'jupiter', 190, 950), ('SATURN', 'saturn', 430, 950), ('URANUS', 'uranus', 660, 950), ('NEPTUNE', 'neptune', 890, 950)]
for n, kk, x, y in xs: d = AN[kk]*250; b += sun(x, y, d, 1.3 if d > 60 else 2.4)+t(x, y+(d/2 if y < 700 else 20)+66, 54, n, Y if kk == 'earth' else W)
add(S1, page('PICK YOUR SKY', 'THE SUN FROM 7 PLANETS, TO SCALE', '', b, ruler(250, 1, DG)), 'So, which SKY would you wake up to?')
# ================= short 2: bite force, lbf
LB = 4.4482216; N2 = lambda n: n/LB
F = dict(you=162, man=975, croc=N2(16414), white=1.8*2204.6, rex=N2(57000), meg=41000); CAR = 4354; PIR = (N2(320), 2.5)
if __name__ == '__main__': print({k: round(v) for k, v in F.items()}, 'cars', F['rex']/CAR, F['meg']/CAR, 'piranha', PIR[0], PIR[0]/PIR[1], '180 lb person x30 =', 180*30)
def teeth(pts, l, up=True, w=None, c=W):
    """triangular teeth along straight segments; pts=[(x,y),...]"""
    o = ''; s = -1 if up else 1
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, round(math.hypot(x1-x0, y1-y0)/(w or l*.7)))
        for i in range(n):
            a, b_ = i/n, (i+1)/n; xa, ya, xb, yb = x0+(x1-x0)*a, y0+(y1-y0)*a, x0+(x1-x0)*b_, y0+(y1-y0)*b_
            o += f'M{xa:.3f} {ya:.3f}L{(xa+xb)/2:.3f} {(ya+yb)/2+s*l:.3f}L{xb:.3f} {yb:.3f}Z'
    return P(o, c)
def rex():
    c, d, e = '#6f9a5a', '#4d7340', '#8fb877'
    return (P('M-.3 .06L.2 .1L.34 .3Q.1 .36 -.12 .3L-.42 .33Q-.5 .31 -.48 .26Z', '#8e2f35')+P('M-.47 .25L-.1 .22L.16 .12L.3 .06L.6 .2V.62Q.36 .5 .26 .4Q.02 .42 -.14 .37L-.42 .38Q-.52 .34 -.47 .25Z', d)+teeth([(-.46, .26), (-.1, .225), (.1, .15)], .055, True)
            +P('M-.5 -.06Q-.5 -.18 -.38 -.2L-.12 -.25Q-.04 -.34 .08 -.33Q.2 -.33 .28 -.26Q.44 -.24 .6 -.1V.3Q.44 .26 .32 .14Q.24 .08 .14 .06Q-.1 .08 -.28 .05Q-.46 .06 -.5 -.06Z', c)+teeth([(-.47, .03), (-.28, .05), (.1, .06)], .085, False)
            +P('M-.12 -.25Q-.04 -.34 .08 -.33Q.14 -.33 .18 -.3Q.04 -.27 -.06 -.22Z', e)+C(.05, -.2, .034, Y)+E(.045, -.2, .01, .028, '#111')+E(-.42, -.12, .022, .014, d)+L('M.2 -.18Q.28 -.06 .2 .03M.36 -.14Q.42 0 .38 .12M-.3 -.12Q-.16 -.16 -.06 -.1', d, .016))
def croc():
    c, d, e = '#6d7d4b', '#4c5a34', '#8b9a63'
    return (P('M-.44 .02L.2 .06L.2 .2L-.44 .2Z', '#7d2f35')+P('M-.5 .18Q-.48 .14 -.4 .16L.1 .14L.24 .04L.6 .02V.3Q.3 .3 .1 .25L-.42 .25Q-.5 .24 -.5 .18Z', e)+teeth([(-.46, .165), (.08, .145)], .045, True, .05)
            +f'<g transform="rotate(9 .2 .05)">'+P('M-.52 -.0Q-.54 -.1 -.45 -.11Q-.4 -.1 -.36 -.06L-.02 -.08Q.04 -.18 .12 -.17Q.18 -.17 .22 -.11L.6 -.13V.12Q.36 .1 .2 .06L-.1 .03L-.3 .05Q-.5 .06 -.52 .0Z', c)+teeth([(-.5, .04), (-.3, .045), (-.1, .03), (.12, .05)], .055, False, .05)+C(.11, -.115, .026, Y)+E(.11, -.115, .007, .022, '#111')+E(-.45, -.085, .018, .01, d)
            +L('M-.3 -.03L-.06 -.04M.28 -.07V.03M.36 -.08V.04M.44 -.08V.04M.52 -.09V.04', d, .014)+''.join(P(f'M{x} -.12l.03 -.045l.03 .045Z', d) for x in (.26, .33, .4, .47, .54))+'</g>')
def shark(c='#73879b', d='#51657a'):
    return (P('M.34 -.02L.5 -.19Q.47 -.05 .46 .01L.5 .13Q.42 .09 .34 .04Z', d)+P('M-.5 -.01Q-.4 -.11 -.16 -.13Q.12 -.14 .36 -.03V.035Q.1 .1 -.12 .1L-.3 .085Q-.44 .05 -.5 -.01Z', c)+P('M-.4 .03Q-.3 .035 -.12 .035Q.14 .05 .36 .02V.035Q.1 .1 -.12 .1L-.3 .085Q-.36 .07 -.4 .03Z', '#e6edf2')
            +P('M-.43 .025L-.25 .015Q-.27 .06 -.33 .082Q-.38 .07 -.43 .025Z', '#8e2f35')+teeth([(-.42, .026), (-.26, .018)], .022, False, .018)+teeth([(-.37, .068), (-.28, .066)], .016, True, .016)
            +P('M-.08 -.125L.02 -.25Q.03 -.16 .07 -.115Z', d)+P('M-.1 .07L-.0 .2Q.02 .12 .02 .07Z', d)+P('M.24 -.07L.29 -.11L.29 -.05Z', d)+P('M.2 .07L.26 .11L.26 .05Z', d)+C(-.37, -.025, .0095, '#0a0f16')+L('M-.19 -.05V.02M-.17 -.05V.02M-.15 -.05V.02M-.13 -.05V.02', d, .006))
def head():
    s, d = '#e0a884', '#b97c59'
    return (P('M.02 .5V.3L.34 .2V.5Z', d)+P('M-.28 .1L-.06 .1L-.06 .22L-.24 .2Z', '#7d2f35')+P('M-.26 .2L-.04 .17L.1 .02L.3 .1Q.24 .34 .02 .37L-.14 .38Q-.27 .36 -.26 .2Z', s)+R(-.235, .165, .15, .035, W, .01)
            +P('M-.28 .06L-.27 .1Q-.1 .12 .06 .1L.3 .16Q.42 -.06 .38 -.2Q.3 -.46 .02 -.46Q-.22 -.44 -.25 -.24L-.24 -.16L-.36 .0Q-.37 .04 -.29 .035Z', s)+R(-.255, .085, .17, .04, W, .01)+P('M-.26 -.22Q-.3 -.5 .04 -.53Q.42 -.52 .42 -.14Q.4 .02 .32 .1Q.28 -.02 .2 -.06L.16 -.2Q-.02 -.22 -.1 -.32Q-.16 -.24 -.26 -.22Z', '#3b2a22')
            +C(-.14, -.12, .024, '#111')+L('M-.22 -.18L-.08 -.19', '#3b2a22', .022)+E(.17, -.02, .05, .075, d)+E(.175, -.02, .025, .045, s))
def piranha():
    c, d = '#46566a', '#2c394a'
    return (P('M.3 -.02L.5 -.22Q.44 0 .5 .2Z', d)+P('M-.06 -.26L.1 -.42Q.14 -.3 .2 -.2Z', d)+P('M.02 .26L.16 .4L.24 .16Z', '#b3402f')+P('M-.48 .06Q-.44 -.12 -.28 -.24Q-.04 -.36 .2 -.2L.34 -.06V.06L.2 .2Q.02 .32 -.2 .26Q-.34 .22 -.4 .16L-.28 .08Z', c)
            +P('M-.28 .08L-.4 .16Q-.34 .22 -.2 .26Q.02 .32 .2 .2Q-.02 .16 -.28 .08Z', '#c9573f')+P('M-.46 .05L-.26 .07L-.43 .16Z', '#5c1a20')+teeth([(-.47, .05), (-.28, .065)], .05, False, .045)+teeth([(-.43, .165), (-.29, .09)], .045, True, .045)+C(-.27, -.07, .045, '#d8433b')+C(-.27, -.07, .02, '#111')
            +L('M-.12 -.2Q-.04 -.02 -.14 .16', d, .018)+P('M-.06 .04L.08 .1L-.02 .16Z', d)+''.join(C(x, y, .008, '#8ea3ba') for x, y in ((.02, -.15), (.1, -.1), (.18, -.06), (.05, -.05), (.14, .02), (.22, .03), (.0, -.22), (.1, .12))))
def car(x, y, h, c):
    """car h px tall, bottom at y, centre x; about 2.9 h wide"""
    return at(P('M-1.45 -.2V-.5Q-1.4 -.6 -1 -.62L-.62 -.98H.5L.95 -.62Q1.4 -.58 1.45 -.45V-.2Z', c)+P('M-.84 -.63L-.56 -.9H-.08V-.63ZM.02 -.63V-.9H.44L.76 -.63Z', '#cfe6f7')+C(-.85, -.2, .2, '#101820')+C(.85, -.2, .2, '#101820')+C(-.85, -.2, .09, '#b9c6d6')+C(.85, -.2, .09, '#b9c6d6'), x, y, h)
CC = ['#d8574c', '#e7b04a', '#4fa3a0', '#8f79c9', '#7fb36a', '#dd7ba8']
NM = [('you', 'YOU'), ('man', 'RECORD'), ('croc', 'CROC'), ('white', 'G. WHITE'), ('rex', 'T. REX'), ('meg', 'MEG')]
LBS = lambda v: f'{v:,.0f}'
B_ = G-70  # column base, raised so the names stay clear of the captions
FLOOR = R(0, B_, 1080, 200, '#04142e')+L(f'M0 {B_}H1080', A, 5)
def cols(n, px, hot, x0=110, w=150, gap=36, lab=46):
    o = ''
    for i, (k, nm) in enumerate(NM[:n]):
        x = x0+i*(w+gap); h = F[k]*px; on = k == hot
        o += R(x, B_-h, w, h, Y if on else BB, min(8, h/3))+t(x+w/2, B_-h-(22 if on else 18), 76 if on else lab, {'croc': '3,689', 'white': '4,000', 'rex': '12,800', 'you': '160'}.get(k, LBS(F[k])), Y if on else W)+t(x+w/2, B_+48, 42 if w > 120 else 37, nm, Y if on else A)
    return o
def bite(n, px, title, sub, art, vo, note='', hot=None, move='in', **kw):
    add(S2, page(title, sub, note, FLOOR+art+cols(n, px, hot or NM[n-1][0], **kw), BL+t(540, 1710, 44, 'COLUMN HEIGHT = POUNDS OF FORCE', A)), vo, move)
b = f'<clipPath id="gc"><rect width="1080" height="{G-2}"/></clipPath><g clip-path="url(#gc)">{at(rex(), 620, 800, 900)}</g>'
add(S2, page('STRONGER THAN T. REX?', 'THE HARDEST BITES EVER', '', b, BL), 'What could out-bite a T. REX?')
bite(1, .25, 'YOUR BITE', 'AVERAGE ADULT, BACK TEETH', at(head(), 660, 800, 700), 'You? About a hundred and sixty POUNDS.', w=190)
def gnat(x, y): return at(R(-.5, -.05, 1, .1, '#b9c6d6', .03)+C(.62, 0, .2, '#eef4ed')+C(.62, 0, .16, NV)+L('M.62 0L.72 -.09', Y, .03), x, y, 230)
bite(2, .248, 'WORLD RECORD', 'RICHARD HOFMANN, FLORIDA, 1986', at(head(), 720, 720, 560)+gnat(560, 805), 'But in 1986, one MAN hit 975.', 'HELD FOR ABOUT 2 SECONDS', w=170)
bite(3, .051, 'SALTWATER CROC', 'STRONGEST BITE EVER MEASURED', at(croc(), 560, 640, 880), 'A saltwater CROC? 3,689. The strongest bite ever MEASURED.', 'LIVING ANIMAL, TESTED WITH A FORCE SENSOR', w=200, gap=60)
bite(4, .068, 'GREAT WHITE', 'ABOUT 4,000, BY COMPUTER MODEL', at(shark(), 540, 610, 900), 'A great WHITE may edge past it. But that is a computer MODEL.'.replace('that is', "that's"), 'ESTIMATE FOR THE LARGEST SHARKS', w=180)
h = 104; px = h/CAR
b = at(rex(), 800, 560, 480)+''.join(car(830, B_-i*h, h, CC[i]) for i in range(3))+L(f'M610 {B_-F["rex"]*px:.0f}H1050', Y, 4, 'stroke-dasharray="6 14"')
bite(5, px, 'T. REX', 'UP TO 12,800 POUNDS', b, 'T. REX? Up to 12,800. That is three CARS, stacked.'.replace('That is', "That's"), 'ESTIMATES RANGE FROM ABOUT 8,000 UP', x0=70, w=92, gap=14, lab=36)
h = 37; px = h/CAR; n9 = F['meg']/CAR
b = at(shark('#5c6b7b', '#3f4d5c'), 590, 590, 50*16)+put(person(), 110, 16/.3048, 645)+t(110, 695, 44, 'YOU', A)+''.join(car(900, B_-i*h, h, CC[i % 6]) for i in range(9))+f'<clipPath id="hc"><rect x="700" y="{G-F["meg"]*px:.1f}" width="380" height="{(n9-9)*h:.1f}"/></clipPath>'
bite(6, px, 'MEGALODON', 'UP TO 41,000 POUNDS', b, "Now, MEGALODON. Up to FORTY-ONE thousand. That's NINE cars.", 'ESTIMATE: 24,000 TO 41,000. SHARK: ABOUT 50 FT', x0=70, w=95, gap=14, lab=34)
def tooth(x, hpx, c, d, wid=.8):
    w = hpx*wid; return f'<g transform="translate({x} {G}) scale({hpx:.1f})">'+P(f'M{-wid/2} -.3Q{-wid*.3} -.7 0 -1Q{wid*.3} -.7 {wid/2} -.3Z', c)+P(f'M{-wid/2} -.3Q0 -.42 {wid/2} -.3L{wid*.46} -.06Q{wid*.3} .02 {wid*.2} -.02Q0 -.2 {-wid*.2} -.02Q{-wid*.3} .02 {-wid*.46} -.06Z', d)+L(f'M0 -.9V-.5M{-wid*.14} -.7L{-wid*.18} -.46M{wid*.14} -.7L{wid*.18} -.46', d, .012)+'</g>'
pi_ = 88; b = tooth(330, 7.48*pi_, '#c9d3dc', '#6a5a4c')+tooth(760, 2.74*pi_, W, '#cdbfa8')+t(330, G-7.48*pi_-30, 90, '7.5 IN', Y)+t(760, G-2.74*pi_-74, 84, '2.7 IN', Y)+t(760, G-2.74*pi_-26, 50, 'GREAT WHITE RECORD')
add(S2, page('ONE TOOTH', 'LARGEST KNOWN MEGALODON TOOTH', 'SLANT LENGTH, FOUND IN PERU', b, ruler(pi_, 2, lambda n: f'{n} IN')), 'Just ONE of its teeth could reach seven and a half INCHES.')
add(S2, page('POUND FOR POUND', 'THE CHAMPION IS ALIVE', 'BLACK PIRANHA, ABOUT 2.5 POUNDS', at(piranha(), 540, 800, 860), BL), 'But POUND for pound? A tiny PIRANHA wins.')
u = 14.5; b = FLOOR+at(piranha(), 265, 760, 420)
b += R(600, B_-30*u, 190, 30*u, Y, 8)+t(695, B_-30*u-24, 92, '72 LB', Y)+R(850, B_-u, 130, u, BB, 4)+t(915, B_-u-20, 64, '2.5 LB')+t(695, B_+48, 46, 'BITE', Y)+t(915, B_+48, 46, 'BODY', A)+t(265, 1050, 130, '30X', Y)+t(265, 1110, 50, 'ITS OWN WEIGHT')
b += ''.join(L(f'M600 {B_-i*u}h190', NV, 2, 'opacity=".55"') for i in range(1, 30))
add(S2, page('BLACK PIRANHA', 'MEASURED ON WILD FISH, AMAZON', '', b, BL+t(540, 1710, 44, 'COLUMN HEIGHT = POUNDS', A)), 'It bites with THIRTY times its own weight.')
px = .067; b = FLOOR+at(head(), 890, 565, 360)
for i, (v, nm, s, c) in enumerate(((F['you'], 'YOU NOW', '160', BB), (F['croc'], 'CROC', '3,689', BB), (5400, 'PIRANHA YOU', '5,400', Y))):
    x = 100+i*235; b += R(x, B_-v*px, 190, v*px, c, 6)+t(x+95, B_-v*px-22, 84 if c == Y else 60, s, Y if c == Y else W)+t(x+95, B_+48, 42, nm, Y if c == Y else A)
add(S2, page('IF YOU HAD THAT JAW', 'A 180-POUND PERSON, 30X', 'SIMPLE MATH, NOT BIOLOGY', b, BL+t(540, 1710, 44, 'COLUMN HEIGHT = POUNDS OF FORCE', A)), "With that jaw, you'd out-bite the CROC. So, what would YOU bite first?")
if __name__ == '__main__':
    for n, s in (('short1', S1), ('short2', S2)):
        json.dump({'format': 'short', 'style': 'clean', 'accent': '#8dc7f7', 'voice': 'am_michael', 'speed': 1.0, 'scenes': s}, open(os.path.join(HERE, n+'.json'), 'w'), ensure_ascii=False)
        print(n, len(s), sum(len(x['vo'].split()) for x in s), 'words')
