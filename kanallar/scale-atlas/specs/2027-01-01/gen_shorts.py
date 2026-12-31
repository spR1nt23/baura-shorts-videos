#!/usr/bin/env python3
"""Scale Atlas 2027-01-01 shorts. short1: planets at the Moon's distance (angular size computed). short2: biggest egg ever (inches to scale)."""
import json, math, os, random
HERE = os.path.dirname(os.path.abspath(__file__)); G = 1240; MI = 1.609344
W, A, Y, B, RD, NV = '#eef4ed', '#8dc7f7', '#ffd166', '#5b86bd', '#ff7a6b', '#0b2545'
def t(x, y, s, txt, fill=W, anchor='middle', ex=''): return f'<text x="{x:.0f}" y="{y:.0f}" font-family="Bebas Neue" font-size="{s}" fill="{fill}" text-anchor="{anchor}" letter-spacing="1" {ex}>{txt}</text>'
def ot(x, y, s, txt, fill=W, anchor='middle'): return t(x, y, s, txt, fill, anchor, f'stroke="{NV}" stroke-width="10" paint-order="stroke" stroke-linejoin="round"')
def box(x, y, w, h, f, rx=0, ex=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{f}" {ex}/>'
def ci(x, y, r, f, ex=''): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{f}" {ex}/>'
def el(x, y, a, b, f, ex=''): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}" fill="{f}" {ex}/>'
def ln(d, c=Y, w=6, ex=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {ex}/>'
DASH = 'stroke-dasharray="4 18"'
def dim(x0, x1, y, txt, col=Y, s=60, below=False): return ln(f'M{x0:.1f} {y}H{x1:.1f}M{x0:.1f} {y-14}v28M{x1:.1f} {y-14}v28', col, 5)+ot((x0+x1)/2, y+(s+4 if below else -22), s, txt, col)
def page(title, sub, note, body, rul='', bg=('#134a86', '#0b2545'), seed=1, ts=112, ground=False, stars=90):
    r = random.Random(seed)
    st = ''.join(ci(r.uniform(0, 1080), r.uniform(0, 1240), r.choice([1.5, 2, 2.6]), '#fff', f'opacity="{r.uniform(.2,.6):.2f}"') for _ in range(stars))
    gr = f'<rect y="{G}" width="1080" height="680" fill="#04142e"/><path d="M0 {G}H1080" stroke="{A}" stroke-width="5"/>' if ground else '<rect y="1500" width="1080" height="420" fill="#04142e" opacity=".55"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920"><defs><radialGradient id="bg" cx=".5" cy=".38" r=".75"><stop offset="0" stop-color="{bg[0]}"/><stop offset="1" stop-color="{bg[1]}"/></radialGradient>'
            '<radialGradient id="lm" cx=".38" cy=".34" r=".72"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient>'
            '<radialGradient id="sun"><stop offset="0" stop-color="#fff3c4"/><stop offset=".7" stop-color="#ffc545"/><stop offset="1" stop-color="#ff8a2b"/></radialGradient></defs>'
            f'<rect width="1080" height="1920" fill="url(#bg)"/>{st}{body}{gr}'+t(540, 235, ts, title)+t(540, 310, 60, sub, A)+(t(540, 360, 36, note) if note else '')+rul+'</svg>')
def ruler(px, step, lab, x0=100, x1=980, y=1640):
    o = f'<path d="M{x0} {y}H{x1}" stroke="{A}" stroke-width="5"/>'; i = 0
    while x0+i*px*step/2 <= x1+1:
        x = x0+i*px*step/2; o += f'<path d="M{x:.1f} {y}v{26 if i%2==0 else 14}" stroke="{A}" stroke-width="4"/>'
        if i % 2 == 0 and x < 970: o += t(x, y+68, 36, '0' if i == 0 else lab(i//2*step))
        i += 1
    return o
SP = ('#12305c', '#050d1c'); S1, S2 = [], []
def add(l, svg, vo, move='in'): l.append({'svg': svg, 'vo': vo, 'move': move})

# ================= short 1: planets where the Moon is
D = 384400; RK = dict(moon=1737.4, mars=3389.5, venus=6051.8, neptune=24622, saturn=58232, rings=136775, jupiter=69911, sun=695700)
ANG = {k: 2*math.degrees(math.asin(v/D)) for k, v in RK.items() if v < D}; M = ANG['moon']
IO = 421700; GMJ = 1.26686534e8; HRS = 2*math.pi*math.sqrt(D**3/(GMJ+398600))/3600
if __name__ == '__main__': print({k: (round(v, 2), round(v/M, 1)) for k, v in ANG.items()}, 'orbit h', HRS)
N = [0]
def disc(cx, cy, r, base, inner):
    """unit-circle artwork clipped and shaded"""
    N[0] += 1; i = f'c{N[0]}'
    return f'<clipPath id="{i}"><circle r="1"/></clipPath><g transform="translate({cx:.1f} {cy:.1f}) scale({r:.3f})"><g clip-path="url(#{i})"><rect x="-1" y="-1" width="2" height="2" fill="{base}"/>{inner}</g><circle r="1" fill="url(#lm)"/></g>'
E = lambda x, y, a, b, c, o=1: f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" opacity="{o}"/>'
def bands(rows): return ''.join(f'<path d="M-1.1 {y0}Q-.5 {y0+.035} 0 {y0}T1.1 {y0}V{y1}Q.5 {y1-.03} 0 {y1}T-1.1 {y1}Z" fill="{c}"/>' for y0, y1, c in rows)
def moon(x, y, r): return disc(x, y, r, '#d5dbe3', E(-.35, -.3, .32, .28, '#a9b3c0')+E(.2, -.35, .25, .2, '#aeb8c4')+E(.45, -.05, .2, .25, '#a9b3c0')+E(-.5, .15, .28, .36, '#b1bac6')+E(-.1, .62, .07, .07, '#f5f8fa')+E(.3, .5, .09, .08, '#bcc5cf'))
def mars(x, y, r): return disc(x, y, r, '#d9703f', E(.1, .15, .75, .16, '#a34a28', .8)+E(-.4, -.1, .25, .12, '#a34a28', .7)+E(.35, -.3, .3, .13, '#ec9a68', .8)+E(0, -.98, .42, .13, '#fff')+E(.0, 1, .3, .08, '#fff'))
def venus(x, y, r): return disc(x, y, r, '#ecd29a', bands([(-.7, -.5, '#f7e6bd'), (-.25, -.05, '#d9b670'), (.15, .3, '#f7e6bd'), (.5, .7, '#d9b670')]))
def neptune(x, y, r): return disc(x, y, r, '#4f86dc', bands([(-.6, -.42, '#6ea2ec'), (-.05, .12, '#416fc6'), (.5, .65, '#6ea2ec')])+E(-.25, -.22, .2, .09, '#2f58a8')+E(-.2, -.1, .16, .02, '#fff', .8)+E(.4, .33, .2, .02, '#fff', .7))
def jupiter(x, y, r): return disc(x, y, r, '#ead7b7', bands([(-1, -.72, '#b99f82'), (-.55, -.47, '#cfa77e'), (-.34, -.13, '#b4693f'), (-.05, .02, '#f7ead2'), (.14, .36, '#bd7a4e'), (.5, .57, '#cfa77e'), (.72, 1, '#a99077')])
    +''.join(E(a, b, .11, .022, '#f3e2c6', .8) for a, b in ((-.6, -.22), (-.2, -.25), (.25, -.2), (.6, -.27), (-.5, .27), (-.1, .22)))+E(.38, .33, .22, .115, '#f3e2c6')+E(.38, .33, .17, .08, '#cc4f31'))
def saturn(x, y, r, tilt=.32, rot=-12):
    N[0] += 1; q = N[0]
    def ann(a, b, c, o): a /= RK['saturn']; b /= RK['saturn']; return f'<path fill-rule="evenodd" fill="{c}" opacity="{o}" d="M-{b} 0A{b} {b*tilt} 0 1 0 {b} 0A{b} {b*tilt} 0 1 0 -{b} 0ZM-{a} 0A{a} {a*tilt} 0 1 0 {a} 0A{a} {a*tilt} 0 1 0 -{a} 0Z"/>'
    ring = ann(74658, 91975, '#8d8069', .75)+ann(91975, 117580, '#efdcb2', 1)+ann(122170, 136775, '#c9b68e', 1)
    g = lambda y0: f'<clipPath id="r{q}{y0+3}"><rect x="-3" y="{y0}" width="6" height="3"/></clipPath><g clip-path="url(#r{q}{y0+3})">{ring}</g>'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot}) scale({r:.3f})">{g(-3)}'+disc(0, 0, 1, '#e8cf9a', bands([(-1, -.75, '#c2a873'), (-.5, -.35, '#d8b97c'), (-.1, .05, '#f5e3b8'), (.3, .45, '#d2b177'), (.7, 1, '#c2a873')]))+g(0)+'</g>'
def town(seed=3, h=1):
    """house silhouettes along the horizon"""
    r = random.Random(seed); o = ''; x = -20
    while x < 1090:
        w, k = r.uniform(70, 120), r.uniform(45, 80)*h
        o += f'<path d="M{x:.0f} {G+2}V{G-k:.0f}L{x+w/2:.0f} {G-k-34*h:.0f}L{x+w:.0f} {G-k:.0f}V{G+2}Z" fill="#071a36"/>'+''.join(box(x+w*u, G-k*.62, w*.16, k*.3, Y, 2, f'opacity="{r.choice([.95, .85, .12])}"') for u in (.2, .62)); x += w+r.uniform(4, 30)
    return o
DG = lambda n: f'{n:g}°'
p1, p2, p3 = 200, 36, 22
fist = ln(f'M100 1590H{100+10*p2}M100 1576v28M{100+10*p2} 1576v28', Y, 5)+t(100+5*p2, 1572, 40, 'YOUR FIST AT ARM\'S LENGTH', Y)
def rad(k, p): return ANG[k]/2*p
add(S1, page('GOOD EVENING, JUPITER', 'WHAT IF IT REPLACED THE MOON?', 'APPARENT SIZE IN THE SKY, TO SCALE', jupiter(560, 800, rad('jupiter', p2))+moon(110, 480, rad('moon', p2))+ot(110, 545, 40, 'MOON')+town(), ruler(p2, 5, DG)+fist, bg=SP, ground=True), 'What if JUPITER hung where the Moon is?')
pk = f'<path d="M620 {G+2}V840Q620 720 720 720Q820 720 820 840V{G+2}Z" fill="#e3a884"/><path d="M655 850Q655 752 720 752Q785 752 785 850Q720 880 655 850Z" fill="#f9dccb"/>'+ln('M640 1010Q720 1030 800 1010M640 1030Q720 1050 800 1030', '#b97c59', 5)
add(S1, page('OUR MOON', 'HALF A DEGREE WIDE', '', moon(300, 780, rad('moon', p1))+dim(300-rad('moon', p1), 300+rad('moon', p1), 900, '0.5°', Y, 80, True)+pk+dim(620, 820, 690, 'YOUR PINKY: 1°', A, 56), ruler(p1, 1, DG), bg=SP, ground=True), 'The real one is TINY. Your pinky covers it.')
def near(show):
    o = moon(170, 780, rad('moon', p1))+ot(170, 890, 54, 'MOON')+mars(420, 780, rad('mars', p1))+ot(420, 950, 64, 'MARS')+ot(420, 1015, 60, '2X AS WIDE', Y)
    if show: o += venus(780, 780, rad('venus', p1))+ot(780, 1030, 64, 'VENUS')+ot(780, 1095, 60, '3.5X AS WIDE', Y)
    return o+town(4, .7)
add(S1, page('SWAP IN MARS', 'TWICE AS WIDE AS THE MOON', 'SAME DISTANCE, SAME SCALE', near(False), ruler(p1, 1, DG), bg=SP, ground=True), 'Swap in MARS. Twice as wide.')
add(S1, page('VENUS', '3.5 MOONS ACROSS', 'SAME DISTANCE, SAME SCALE', near(True), ruler(p1, 1, DG), bg=SP, ground=True), 'VENUS? Three and a HALF times.')
o = neptune(620, 790, rad('neptune', p2))+moon(270, 790, rad('moon', p2))+ot(270, 850, 60, 'MOON')+dim(620-rad('neptune', p2), 620+rad('neptune', p2), 980, '14 MOONS', Y, 90, True)+town(5)
add(S1, page('NEPTUNE', '7 DEGREES WIDE', 'ZOOMED OUT: CHECK THE RULER', o, ruler(p2, 5, DG)+fist, bg=SP, ground=True), "Now zoom OUT. That dot's the Moon. And that's NEPTUNE.")
r = rad('jupiter', p2); n = 40; o = jupiter(540, 800, r)+''.join(moon(540-r+(i+.5)*2*r/n, 800, r/n*.98) for i in range(n))+ot(540, 770, 110, '40 MOONS', W)+town(6)
add(S1, page('JUPITER', '21 DEGREES WIDE', 'EACH DOT IS ONE FULL MOON', o, ruler(p2, 5, DG)+fist, bg=SP, ground=True), 'JUPITER? FORTY Moons, side by side.')
k = 400/IO; cx, cy = 540, 800; a = math.radians(-38); ex, ey = cx+D*k*math.cos(a), cy+D*k*math.sin(a); b_ = math.radians(150); ix, iy = cx+400*math.cos(b_), cy+400*math.sin(b_)
o = f'<circle cx="{cx}" cy="{cy}" r="400" fill="none" stroke="{B}" stroke-width="4" stroke-dasharray="10 14"/><circle cx="{cx}" cy="{cy}" r="{D*k:.1f}" fill="none" stroke="{Y}" stroke-width="7"/>'+jupiter(cx, cy, RK['jupiter']*k)
o += ci(ex, ey, 6371*k, '#6db4ff')+ci(ex, ey, 24, 'none', f'stroke="{W}" stroke-width="5"')+ot(ex-40, ey+75, 70, 'EARTH', W, 'end')+ci(ix, iy, 1821.6*k+1, '#ffe27a')+ci(ix, iy, 18, 'none', f'stroke="{W}" stroke-width="4"')+ot(ix+85, iy+10, 56, "IO, JUPITER'S REAL MOON", A, 'start')+ot(540, 700, 60, 'JUPITER')
add(S1, page("WE'D BE ITS MOON", '1 LAP = 37 HOURS', 'SIZES AND ORBITS TO SCALE', o, ruler(k*1e3*MI, 100, lambda n: f'{n}K MI'), bg=SP), "And EARTH would become ITS moon. One lap every 37 hours.")
R_ = ANG['rings']*p3/2
add(S1, page('SATURN', 'RINGS: 42 DEGREES WIDE', 'RING TILT IS AN ILLUSTRATION', saturn(540, 760, rad('saturn', p3), rot=0)+moon(540, 480, rad('moon', p3))+ot(565, 494, 46, 'MOON', W, 'start')+dim(540-R_, 540+R_, 1010, '80 MOONS', Y, 100, True)+town(7), ruler(p3, 10, DG), bg=SP, ground=True), "SATURN's rings? EIGHTY Moons, end to end.")
k = 420/RK['sun']; cx, cy = 540, 815; ex = cx-D*k
o = ci(cx, cy, 440, '#ff8a2b', 'opacity=".35"')+ci(cx, cy, 420, 'url(#sun)')+ln(f'M{ex+26:.0f} {cy}H{cx-14}', NV, 7, DASH)+ci(ex, cy, 6371*k, '#1d5fc0')+ci(ex, cy, 24, 'none', f'stroke="{NV}" stroke-width="6"')+t(ex, cy-48, 76, 'YOU', NV)+ln(f'M{cx-14} {cy-14}L{cx+14} {cy+14}M{cx+14} {cy-14}L{cx-14} {cy+14}', NV, 7)+t(cx+160, cy+85, 58, 'WHERE THE', NV)+t(cx+160, cy+145, 58, 'MOON WAS', NV)+t(cx, 600, 90, 'THE SUN', NV)
add(S1, page('AND THE SUN?', "WE'D BE INSIDE IT", 'SIZES AND DISTANCE TO SCALE', o, ruler(k*1e3*MI, 200, lambda n: f'{n}K MI'), bg=SP), "And the SUN? We'd be INSIDE it.")
p = 20
o = jupiter(310, 650, rad('jupiter', p))+ot(310, 660, 72, 'JUPITER')+neptune(800, 560, rad('neptune', p))+ot(800, 580, 52, 'NEPTUNE')+venus(660, 760, rad('venus', p))+ot(660, 822, 44, 'VENUS')+mars(800, 760, rad('mars', p))+ot(800, 822, 44, 'MARS')+moon(920, 760, rad('moon', p))+ot(920, 822, 44, 'MOON')+saturn(545, 1040, rad('saturn', p), rot=-10)+ot(545, 1140, 72, 'SATURN')
add(S1, page('PICK YOUR MOON', 'ALL AT THE SAME DISTANCE', 'APPARENT SIZE, SAME SCALE', o, ruler(p, 10, DG), bg=SP), 'So, which one would YOU hang up there?')

# ================= short 2: eggs, inches
IN = 2.54; EG = {'hum': (1/IN, .62/IN), 'chk': (5.7/IN, 4.4/IN), 'ost': (15/IN, 13/IN), 'tit': (13/IN, 13/IN), 'bei': (45/IN, 15/IN), 'ele': (33/IN, 24/IN)}
COL = {'hum': '#f7f4ea', 'chk': '#e3b088', 'ost': '#f0e4c8', 'tit': '#b9a08a', 'bei': '#8c9a94', 'ele': '#ffd98a'}
def egg(kind, x, p, y=G, lie=False, spots=True):
    """x = centre, stands on y; true length and width in px"""
    l, w = (v*p for v in EG[kind]); c = COL[kind]; r = random.Random(kind)
    k = {'tit': .5, 'bei': .5, 'ost': .48}.get(kind, .43)  # widest point, from the bottom
    u = lambda s: s*.5523
    a, b = w/2, l*k; h = l-b
    d = f'M0 0C{u(a):.2f} 0 {a:.2f} {-(b-u(b)):.2f} {a:.2f} {-b:.2f}C{a:.2f} {-(b+u(h)):.2f} {u(a)*.94:.2f} {-l:.2f} 0 {-l:.2f}C{-u(a)*.94:.2f} {-l:.2f} {-a:.2f} {-(b+u(h)):.2f} {-a:.2f} {-b:.2f}C{-a:.2f} {-(b-u(b)):.2f} {-u(a):.2f} 0 0 0Z'
    N[0] += 1; i = f'e{N[0]}'
    sp = ''.join(ci(r.uniform(-a, a), -r.uniform(0, l), r.uniform(.006, .014)*l, '#5a4632', 'opacity=".28"') for _ in range(70)) if spots and l > 90 else ''
    g = f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{c}"/><g clip-path="url(#{i})">{sp}</g><path d="{d}" fill="url(#lm)"/>'
    return f'<g transform="translate({x-l/2:.1f} {y-w/2:.1f}) rotate(90)">{g}</g>' if lie else f'<g transform="translate({x:.1f} {y})">{g}</g>'
def tube(pts, c, n=26):
    """smooth variable-width limb: Catmull-Rom through (x, y up, r)"""
    q = [pts[0]]+pts+[pts[-1]]; o = []
    for i in range(1, len(q)-2):
        for j in range(n):
            u = j/n; o.append(tuple(.5*(2*q[i][m]+(q[i+1][m]-q[i-1][m])*u+(2*q[i-1][m]-5*q[i][m]+4*q[i+1][m]-q[i+2][m])*u*u+(3*q[i][m]-q[i-1][m]-3*q[i+1][m]+q[i+2][m])*u**3) for m in range(3)))
    o.append(pts[-1]); return f'<g fill="{c}">'+''.join(f'<circle cx="{x:.2f}" cy="{-y:.2f}" r="{max(r_, .05):.2f}"/>' for x, y, r_ in o)+'</g>'
def titan(x, p, c='#7fae8e', d='#4f7a62', ex=''):
    """31 m = 101.7 ft, head at x"""
    leg = lambda x0, s, c: tube([(x0, 13, 3.4), (x0-s, 7, 2.1), (x0, 1.7, 1.7)], c)+f'<rect x="{x0-1.9}" y="-1.7" width="3.8" height="1.7" fill="{c}"/>'
    g = leg(45, .6, d)+leg(61, -.8, d)+tube([(1.6, 41, 1.0), (4.5, 42, 1.5), (7, 41, 1.2), (15, 36.5, 1.6), (25, 28.5, 2.4), (34, 21, 4.2), (43, 16.5, 6.4), (52, 16, 6.8), (60, 16.5, 5.4), (70, 14.5, 3), (82, 10, 1.6), (93, 7.5, .8), (101.4, 7.5, .3)], c)+leg(40, .6, c)+leg(56, -.8, c)+'<circle cx="4.6" cy="-42.4" r=".4" fill="#0b2545"/>'
    return f'<g transform="translate({x} {G}) scale({p})" {ex}>{g}</g>'
def ebird(x, p, c='#a9825a', d='#d8b98c'):
    """3 m = 9.84 ft tall"""
    r = random.Random(5); lg = lambda x0, c: tube([(x0, 4, .85), (x0+.45, 2.5, .4), (x0+.05, 1.2, .24), (x0+.1, .25, .22)], c)+f'<path d="M{x0-.3} 0Q{x0+.1} -.5 {x0+.4} -.3L{x0+1.05} 0Z" fill="{c}"/>'
    f = ''.join(f'<path d="M{a:.2f} {-b:.2f}q-.25 .05 -.45 .4" stroke="#6f5132" stroke-width=".07" fill="none" stroke-linecap="round"/>' for a, b in ((r.uniform(-2, 1.4), r.uniform(4.2, 6.2)) for _ in range(46)))
    g = lg(-.75, '#9a8154')+'<ellipse cx="-.3" cy="-5.1" rx="2.35" ry="1.6" fill="%s"/><path d="M-2.2 -6Q-3.2 -5.4 -3 -4.2Q-2.2 -3.6 -1 -3.8Z" fill="%s"/>' % (c, c)+tube([(1.2, 5.3, 1.1), (2, 6.3, .55), (1.95, 7.6, .34), (2.15, 8.8, .3), (2.35, 9.47, .37)], c)+f+lg(.25, d)+f'<path d="M2.55 -9.7L3.55 -9.3L2.55 -9.16Z" fill="{Y}"/><circle cx="2.45" cy="-9.55" r=".075" fill="#0b2545"/>'
    return f'<g transform="translate({x} {G}) scale({p})">{g}</g>'
def person(x, h, col=W, y=G):
    return (f'<g transform="translate({x:.1f} {y}) scale({h/100:.4f})" fill="{col}"><circle cy="-92" r="8"/><path d="M-14 -80Q-14 -83 -10 -83H10Q14 -83 14 -80L17 -45Q17 -42 14 -42Q12 -42 11.5 -45L10 -66V-2Q10 0 7 0H3Q1 0 1 -2V-40H-1V-2Q-1 0 -3 0H-7Q-10 0 -10 -2V-66L-11.5 -45Q-12 -42 -14 -42Q-17 -42 -17 -45Z"/></g>')
IC = lambda n: f'{n:g} IN'
def top(kind, x, p, a, b=None, s=60, y=G): h = EG[kind][0]*p; return (ot(x, y-h-(s*.78+36 if b else 26), s, a)+(ot(x, y-h-22, s, b, Y) if b else ''))
def P(*a, **k): return page(*a, ground=True, stars=40, **k)
p = 38
add(S2, P('BIGGEST EGG EVER', 'WHO LAID IT?', '', egg('ele', 540, p*1.35)+t(540, G-200, 330, '?', NV)+titan(40, 4.2, '#4f8a86', '#386a68')+f'<g transform="translate(1950 0) scale(-1 1)">{ebird(1090, 46, "#c98a52", "#e6bd86")}</g>'+ot(255, 990, 72, 'DINOSAUR?')+ot(855, 720, 72, 'BIRD?'), t(540, 1640, 48, 'SILHOUETTES NOT TO SCALE. YET.', A), ts=130), 'Who laid the biggest EGG ever? A dinosaur, or a BIRD?')
p = 300; clip = f'<g transform="translate(640 {G-6})">'+ln('M0 0m-70 -60V-330Q-70 -390 0 -390Q70 -390 70 -330V-70Q70 -8 14 -8Q-42 -8 -42 -70V-290Q-42 -330 0 -330Q42 -330 42 -290V-110', '#b9c6d6', 13)+'</g>'
add(S2, P('THE SMALLEST', 'VERVAIN HUMMINGBIRD', 'BIRD RECORD, JAMAICA AND NEARBY ISLETS', egg('hum', 300, p)+top('hum', 300, p, 'UNDER 0.4 IN', '0.013 OZ', 72)+clip+ot(640, G-430, 60, 'PAPER CLIP', A), ruler(p, 1, IC)), 'Start small. A HUMMINGBIRD egg, lighter than a paper clip.')
p = 100
def two(o_): return egg('hum', 180, p)+top('hum', 180, p, 'HUMMINGBIRD', None, 38)+egg('chk', 360, p)+top('chk', 360, p, 'CHICKEN', '2.2 IN', 66)+(egg('ost', 720, p)+top('ost', 720, p, 'OSTRICH', '6 IN', 84) if o_ else '')
add(S2, P('CHICKEN', 'THE ONE IN YOUR FRIDGE', '', two(False), ruler(p, 2, IC)), 'CHICKEN: a bit over two inches.')
add(S2, P('OSTRICH', 'BIGGEST BIRD EGG TODAY', 'ABOUT 20 CHICKEN EGGS BY WEIGHT', two(True), ruler(p, 2, IC)), "OSTRICH: SIX inches. Today's biggest bird egg.")
p = 8.6
add(S2, P('NOW A TITANOSAUR', 'PATAGOTITAN: ABOUT 100 FT', 'LENGTH ESTIMATES: 102 TO 123 FT', titan(105, p)+person(200, 5.75*p)+ot(200, G-5.75*p-20, 48, 'YOU', A)+dim(105, 105+101.7*p, 720, '100 FEET', Y, 90), ruler(p, 20, lambda n: f'{n} FT')), 'Now, dinosaurs. TITANOSAURS could reach a hundred feet.')
p = 75
add(S2, P('...THAT IS IT?', 'TITANOSAUR EGG, ARGENTINA', 'AUCA MAHUEVO SITE. SPECIES UNKNOWN', egg('tit', 310, p)+top('tit', 310, p, 'TITANOSAUR', '5 IN', 80)+egg('ost', 770, p)+top('ost', 770, p, 'OSTRICH', '6 IN', 80), ruler(p, 2, IC)), 'But titanosaur eggs from ARGENTINA? Smaller than an OSTRICH egg.')
p = 47
add(S2, P('THE LONG ONE', 'BEIBEILONG, CHINA', 'SOME EGGS OF THIS TYPE REACH ABOUT 24 IN', egg('bei', 540, p, G, True)+dim(540-EG['bei'][0]*p/2, 540+EG['bei'][0]*p/2, 920, '18 INCHES', Y, 100)+egg('ost', 300, p, 760)+ot(300, 460, 50, 'OSTRICH')+egg('chk', 620, p, 760)+ot(620, 630, 50, 'CHICKEN')+ln('M100 762H980', B, 4), ruler(p, 5, IC)), 'This one from CHINA is longer. EIGHTEEN inches. But skinny.')
p = 82
add(S2, P('ELEPHANT BIRD', 'MADAGASCAR, NOW EXTINCT', 'UP TO 10 FT TALL', ebird(400, p)+person(830, 5.75*p)+ot(830, G-5.75*p-26, 60, 'YOU', A)+ln(f'M120 {G-9.84*p:.0f}V{G}M106 {G-9.84*p:.0f}h28', Y, 6)+ot(150, G-9.84*p+70, 84, '10 FT', Y, 'start'), ruler(p, 2, lambda n: f'{n} FT')), 'The winner? A BIRD. The extinct ELEPHANT bird.')
p = 27; cw, ch = EG['chk'][1]*p+2, EG['chk'][0]*p+2; o = ''
for i in range(150): o += egg('chk', 440+(i % 12)*cw, p, G-(i//12)*ch, spots=False)
add(S2, P('ONE EGG = 150', 'CHICKEN EGGS, BY VOLUME', 'ABOUT 8.5 LITERS, OR 2.25 GALLONS', o+egg('ele', 225, p)+top('ele', 225, p, '13 IN', None, 84), ruler(p, 5, IC)), 'ONE egg held about a hundred and fifty CHICKEN eggs.')
p = 28; o = ''; x = 100
for kd, nm in (('hum', ''), ('chk', ''), ('tit', 'TITANOSAUR'), ('ost', 'OSTRICH'), ('bei', 'BEIBEILONG'), ('ele', 'WINNER')):
    w = EG[kd][1]*p; o += egg(kd, x+w/2, p)+(top(kd, x+w/2, p, nm, None, 80 if kd == 'ele' else 38) if nm else ''); x += w+(14 if kd == 'hum' else 23)
if __name__ == '__main__': print('lineup ends', x)
add(S2, P('THE WINNER', 'MOST VOLUME OF ANY KNOWN EGG', 'BEIBEILONG IS LONGER, BUT HOLDS LESS', o, ruler(p, 5, IC)), 'More volume than any DINOSAUR egg ever found.')
p = 10.6
add(S2, P('ONE OMELET', 'FEEDS HOW MANY?', 'PERSON: 5 FT 9', person(330, 69*p)+egg('ele', 610, p)+top('ele', 610, p, 'ELEPHANT BIRD', None, 54)+egg('chk', 860, p)+top('chk', 860, p, 'CHICKEN', None, 54), ruler(p, 20, IC)), 'So, how many friends could you FEED with one omelet?')
for n, s in (('short1', S1), ('short2', S2)):
    json.dump({'format': 'short', 'style': 'clean', 'accent': '#8dc7f7', 'voice': 'am_michael', 'speed': 1.0, 'scenes': s}, open(os.path.join(HERE, n+'.json'), 'w'), ensure_ascii=False)
    print(n, len(s), sum(len(x['vo'].split()) for x in s), 'words')
