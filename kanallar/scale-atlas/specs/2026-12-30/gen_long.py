#!/usr/bin/env python3
"""Scale Atlas 2026-12-30 long: 24 machines, drawn from metres."""
import json, math, os, random, sys
from machines import *
HERE = os.path.dirname(os.path.abspath(__file__)); G = 790; B5 = '#5b86bd'
def t(x, y, s, txt, fill=W, anchor='middle', op=1):
    return f'<text x="{x:.0f}" y="{y:.0f}" font-family="Bebas Neue" font-size="{s}" fill="{fill}" text-anchor="{anchor}" letter-spacing="1" opacity="{op}">{txt}</text>'
def put(svg, x, ppm, y=G, op=1, rot=0): return f'<g transform="translate({x:.2f} {y:.2f}) scale({ppm:.5f}) rotate({rot})" opacity="{op}">{svg}</g>'
def dimh(x0, x1, y, txt, c=Y, s=46): return f'<path d="M{x0:.1f} {y:.1f}H{x1:.1f}M{x0:.1f} {y-11:.1f}v22M{x1:.1f} {y-11:.1f}v22" stroke="{c}" stroke-width="4" fill="none"/>'+t((x0+x1)/2, y-16, s, txt, c)
def dimv(x, h, txt, c=Y, s=46, side=1, y=G): return f'<path d="M{x:.1f} {y}V{y-h:.1f}M{x-11:.1f} {y}h22M{x-11:.1f} {y-h:.1f}h22" stroke="{c}" stroke-width="4" fill="none"/>'+t(x+18*side, y-h/2+14, s, txt, c, 'start' if side > 0 else 'end')
def ruler(ppm):
    x0, x1, y = 130, 1790, 965
    span = (x1-x0)/ppm; step = min((s for s in (.1,.2,.5,1,2,5,10,20,50,100,200,500,1000,2000,5000) if span/s <= 11))
    o = f'<path d="M{x0} {y}H{x1}" stroke="{A}" stroke-width="4"/>'; n = int(span/step*5+1e-6); km = step >= 500
    for i in range(n+1):
        x = x0+i*ppm*step/5; o += f'<path d="M{x:.1f} {y}v{18 if i%5==0 else 9}" stroke="{A}" stroke-width="3"/>'
        if i % 5 == 0 and x < 1765: v = i//5*step; o += t(x, y+44, 27, '0' if v == 0 else (f'{v/1000:g} KM' if km else f'{v:g} M'), W)
    return o
def page(head, body, ppm, ground=True, extra=''):
    r = random.Random(7); st = ''.join(f'<circle cx="{r.uniform(0,1920):.0f}" cy="{r.uniform(0,760):.0f}" r="{r.choice([1.2,1.8,2.3])}" fill="#fff" opacity="{r.uniform(.12,.4):.2f}"/>' for _ in range(90))
    g = f'<rect y="{G}" width="1920" height="290" fill="#04142e"/><path d="M0 {G}H1920" stroke="{A}" stroke-width="4"/>' if ground else '<rect y="890" width="1920" height="190" fill="#04142e" opacity=".6"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080"><defs><radialGradient id="bg" cx=".55" cy=".4" r=".8"><stop offset="0" stop-color="#134a86"/><stop offset="1" stop-color="#0b2545"/></radialGradient></defs>'
            f'<rect width="1920" height="1080" fill="url(#bg)"/>{st if ground else ""}{g}{body}{head}{extra}{ruler(ppm) if ppm else ""}</svg>')
def head(n, name, fig, sub='', x=130):
    return t(x, 128, 38, f'{n:02d} / 24', A, 'start')+t(x, 216, 96, name, W, 'start')+f'<rect x="{x}" y="234" width="150" height="6" fill="{A}"/>'+t(x, 312, 66, fig, Y, 'start')+(t(x, 356, 34, sub, A, 'start') if sub else '')
def tit(a, b='', x=130): return t(x, 160, 84, a, W, 'start')+t(x, 214, 44, b, A, 'start')
S = []
def add(svg, vo, move='in'): S.append({'svg': svg, 'vo': vo, 'move': move})
def fit(w, h, W_=1640, H_=560): return min(W_/w, H_/h)
def line(items, ppm, gap, x0=None):
    """items: (svg, length, height, label, opacity); returns body and x positions"""
    tot = sum(i[1] for i in items)*ppm+gap*(len(items)-1); x = 960-tot/2 if x0 is None else x0; o = ''; xs = []
    for s, l, h, lab, op in items:
        o += put(s, x, ppm, G, op)+(t(x+l*ppm/2, G+42, 32, lab, W if op == 1 else A) if lab else ''); xs.append(x); x += l*ppm+gap
    return o, xs
def pair(n, name, fig, new, nl, nh, old, ol, oh, olab, vo, sub='', H_=430, gap=110, W_=1640, vert=False, pers=True):
    """previous machine (left, dimmed) and new machine (right) at one scale"""
    ex = [(person(), .6, 1.75, 'YOU', 1)] if pers else []; k = 1 if pers else 0
    ppm = min((W_-gap-(60 if pers else 0))/(nl+ol+(.6 if pers else 0)), H_/max(nh, oh))
    b, xs = line(ex+[(old, ol, oh, olab, .6), (new, nl, nh, name, 1)], ppm, gap if not pers else 70)
    x = xs[-1]
    b += dimv(x-26, nh*ppm, '', Y) if vert else dimh(x, x+nl*ppm, G-nh*ppm-26, fig.split(' / ')[0])
    add(page(head(n, name, fig, sub), b, ppm), vo); return ppm

# ---- hook
p = 1.95; b = put(f60(), 160, p)+put(eiffel(), 1400, p)+dimh(160, 160+502*p, G-85*p-14, '1,647 FT', Y, 64)+dimv(1400+128*p, 330*p, '', B5)+t(1400+62*p, G+42, 32, 'EIFFEL TOWER: 1,083 FT')+t(160+251*p, G+42, 32, 'THIS MACHINE')
add(page(tit('LONGER THAN THE EIFFEL TOWER', 'BOTH DRAWN TO THE SAME SCALE'), b, p),
    "This machine is LONGER than the Eiffel Tower is tall. And it isn't even in our top THREE.")
def lhc(cx, cy, ppm, sw=9):
    r = 26659/2/math.pi*ppm
    return f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{A}" stroke-width="{sw*2}" opacity=".25"/><circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{Y}" stroke-width="{sw}"/>', r
def border(cx, cy, r, lab=True):  # schematic French-Swiss border, cuts the ring near its Geneva side
    d = f'M{cx+r*1.35:.0f} {cy-r*1.05:.0f}L{cx+r*.95:.0f} {cy-r*.55:.0f}L{cx+r*.62:.0f} {cy-r*.3:.0f}L{cx+r*.7:.0f} {cy+r*.12:.0f}L{cx+r*.35:.0f} {cy+r*.5:.0f}L{cx+r*.5:.0f} {cy+r*1.12:.0f}'
    return f'<path d="{d}" fill="none" stroke="{W}" stroke-width="5" stroke-dasharray="22 14"/>'+(t(cx-r*.2, cy-8, 60, 'FRANCE', W)+t(cx+r*1.0+130, cy+r*.35, 48, 'SWITZERLAND', W) if lab else '')
p = .072; o, r = lhc(1180, 510, p)
add(page(tit('24 MACHINES', 'SMALLEST TO BIGGEST, ALL TO SCALE'), o+border(1180, 510, r), p, False), '24 machines, smallest to biggest, every one drawn to SCALE. The last one is so big, it crosses a national BORDER.')
# ---- 1 Peel
p = 330
b, xs = line([(person(), .6, 1.75, 'YOU', 1), (peel(), 1.37, 1.22, 'PEEL P50', 1)], p, 170, 900)
add(page(head(1, 'PEEL P50', '54 IN / 1.37 M', 'ISLE OF MAN, 1962'), b+dimh(xs[1], xs[1]+1.37*p, G-1.22*p-30, '54 IN'), p), 'Number one is a car you could park in your HALLWAY. The Peel P50 is just 54 inches long.')
p = 420
add(page(tit('NO REVERSE GEAR', 'ORIGINAL MODEL, 1962 TO 1965'), put(peel(), 1000, p)+t(130, 400, 150, '130 LB', Y, 'start')+t(130, 456, 44, '59 KG, WITHOUT A DRIVER', A, 'start')+f'<path d="M960 600H760M760 600l44 -34M760 600l44 34" stroke="{Y}" stroke-width="16" fill="none" stroke-linecap="round"/>'+t(860, 690, 44, 'PULL HERE', W), p),
    'The original weighed 130 POUNDS, and had no reverse gear. To back up, you got out, grabbed the handle, and pulled.')
# ---- 2 F-150
p = 205; x = 330
b = put(f150(), x, p)+dimh(x, x+5.885*p, G-1.92*p-24, '19 FT 4 IN')+t(x+5.885*p/2, G+42, 32, 'F-150 CREW CAB')
add(page(head(2, 'FORD F-150', '19 FT / 5.9 M'), b, p), 'Two. A truck you see every DAY. A Ford F-150 crew cab is 19 feet long.')
b = put(f150(), x, p, 470)+''.join(put(peel(), x+i*1.42*p, p) for i in range(4))+f'<path d="M{x-40} 470H{x+5.885*p+40}" stroke="{A}" stroke-width="4"/>'
add(page('', b+t(x+5.885*p+60, 640, 90, '4 PEELS', Y, 'start')*0, p), "That's FOUR Peels, parked nose to tail. With room to spare.")
# ---- 3 bus
pair(3, 'ROUTEMASTER', '27 FT 6 IN / 8.4 M', bus(), 8.38, 4.38, f150(), 5.885, 1.92, 'F-150', "Three. London's classic double-decker, the ROUTEMASTER. 27 and a half feet long, and over 14 feet tall.")
p = 122; add(page(tit('OPEN AT THE BACK', '64 SEATS, NO DOOR'), put(bus(), 700, p, G)+put(person(), 560, p)+t(130, 420, 150, '64', Y, 'start')+t(130, 470, 44, 'SEATS', A, 'start'), p), 'It seats 64. And the back has no DOOR, so people just hopped on.')
# ---- 4 tank
pair(4, 'M1A2 ABRAMS', '32 FT / 9.8 M', abrams(), 9.77, 2.44, bus(), 8.38, 4.38, 'ROUTEMASTER', 'Four. The M1A2 ABRAMS tank. With the gun pointing forward, it stretches 32 feet, longer than the bus.', 'GUN FORWARD')
p = 42; b = put(abrams(), 180, 72)
b += ''.join(put(bus(), 1010+(i % 3)*8.38*24*1.12, 24, G-(i//3)*118) for i in range(8))
add(page(tit('WEIGHT CHECK', 'BUS WEIGHT: ABOUT 7.5 METRIC TONS, EMPTY'), b+t(500, 480, 120, '70 TONS', Y)+t(935, 660, 110, '=', W)+t(1290, 400, 80, '8 BUSES', Y)+t(1290, 850, 1, ''), 0, True), 'But it is far HEAVIER. Around 70 tons, the weight of more than eight empty double-deckers.')
# ---- 5 Cat
pair(5, 'CAT 797F', '49 FT 6 IN / 15.1 M', cat(), 15.08, 7.71, abrams(), 9.77, 2.44, 'ABRAMS', 'Five. Now it gets SERIOUS. This is the Cat 797F mining truck. 49 and a half feet long, and built to carry 400 tons.')
p = 40; b = put(cat(True), 1050, p)+dimv(1000, 15.7*p, '51 FT', Y, 60, -1)+put(bus(), 420, p)+put(bus(), 420, p, G-4.38*p)+put(bus(), 420, p, G-8.76*p)+put(person(), 340, p)
add(page('', b, p), 'Raise the dump body, and it stands 51 feet HIGH. Three double-deckers, stacked, still fall short.')
# ---- 6 loader
pair(6, 'L-2350 LOADER', '66 FT / 20.2 M', loader(), 20.16, 6.73, cat(), 15.08, 7.71, 'CAT 797F', 'Six. Something has to FILL those trucks. The LeTourneau L-2350, the largest wheel loader on Earth, according to Guinness. 66 feet.')
p = 118; x = 60-9*p+0
b = put(loader(), 1500-20.16*p, p)+put(person(), 1500-3.05*p, p, G-.25*p)+t(1500-2.7*p, G+42, 32, 'YOU')
add(page(tit('ONE SCOOP', '53 CUBIC YARDS / 40.5 CUBIC METERS', 1130), b, p), 'You could stand INSIDE that bucket. One scoop holds more than 10,000 gallons of rock.')
# ---- 7 BelAZ
pair(7, 'BELAZ 75710', '67 FT 7 IN / 20.6 M', belaz(), 20.6, 8.26, loader(), 20.16, 6.73, 'L-2350', "Seven. The biggest dump truck of them ALL. The BelAZ 75710, from Belarus. 67 and a half feet.")
p = 150; b = put(f'<g transform="translate(2.2 0)">{wheel(0,2.0,"#f0c419")}</g>', 1000, p)+put(person(), 860, p)+t(905, G+42, 32, 'YOU')+dimv(1690, 4.0*p, '13 FT', Y, 56)
add(page(tit('ONE TIRE', 'IT HAS EIGHT'), b, p), 'Each tire is 13 feet tall. The top of your head would not even reach the AXLE.')
k = 1.9; b = ''.join(f'<rect x="{130}" y="{y}" width="{v*k:.0f}" height="104" rx="8" fill="{c}"/>'+t(156, y+74, 62, l, '#0b2545', 'start')+t(130+v*k+22, y+72, 62, f'{v} T', W, 'start') for y, v, c, l in ((330,450,Y,'BELAZ PAYLOAD'),(490,412,A,'BOEING 747-400ER')))
b += put(belaz(), 1250, 24)
add(page(tit('WHAT IT CARRIES', 'METRIC TONS / 747 AT MAXIMUM TAKEOFF WEIGHT'), b, 24), 'And its payload is 450 metric tons. That is more than a fully loaded JUMBO jet.')
# ---- 8 crawler
pair(8, 'CRAWLER-TRANSPORTER', '131 FT / 40 M', crawler(), 39.9, 7.2, belaz(), 20.6, 8.26, 'BELAZ', "Eight. NASA's crawler-transporter, the machine that carries MOON rockets to the launch pad. 131 feet long, and almost as wide.")
p = 5.9; x = 1130; b = put(crawler(), x, p)+put(sls(), x+(19.95-14.2)*p, p, G-7.2*p)+dimv(x+39.9*p+40, (98+7.2)*p, '', B5)+t(x+39.9*p+66, 480, 44, 'SLS ROCKET', A, 'start')+t(x+39.9*p+66, 528, 44, '322 FT', W, 'start')
b += t(130, 440, 170, '1 MPH', Y, 'start')+t(130, 500, 46, 'TOP SPEED WITH A ROCKET ON BOARD', A, 'start')+t(130, 640, 100, '6.65 MILLION LB', W, 'start')
add(page(tit('A VERY SLOW DRIVE', 'LAUNCH TOWER NOT SHOWN'), b, p), "It weighs 6.65 MILLION pounds, the heaviest self-powered vehicle in the world. With a rocket on its back, it does about one mile an hour.")
# ---- 9 Big Boy
pair(9, 'BIG BOY', '133 FT / 40.5 M', bigboy(), 40.5, 4.94, crawler(), 39.9, 7.2, 'CRAWLER', 'Nine. A steam locomotive actually named BIG Boy. With its tender, just under 133 feet.', 'WITH TENDER')
p = 40; b = put(bigboy(), 150, p)+put(person(), 110, p)
add(page(tit('STILL RUNNING', 'UNION PACIFIC NO. 4014 / 1.2 MILLION POUNDS'), b, p), '1.2 million pounds of it. And one still RUNS. Number 4014 was restored, and went back on the rails in 2019.', 'in')
# ---- 10 Gustav
pair(10, 'GUSTAV', '155 FT / 47.3 M', gustav(), 47.3, 11.6, bigboy(), 40.5, 4.94, 'BIG BOY', 'Ten. The largest-caliber rifled gun ever used in COMBAT. The German railway gun Gustav, 155 feet long, and so heavy it needed two parallel tracks.', 'RAILWAY GUN, 1940S')
p = 100
sh = P('M0 0V-2.2Q.02 -3.2 .4 -3.6Q.78 -3.2 .8 -2.2V0Z', '#c9862e')+R(0, .25, .8, .14, '#7a4a12')
b = put(sh, 760, p)+dimv(735, 3.6*p, '11.8 FT', Y, 50, -1)+put(person(), 900, p)+t(935, G+42, 32, 'YOU')+put(bus(), 1010, p*.92)
add(page(tit('7 METRIC TONS', 'ONE ARMOR-PIERCING SHELL VS ONE EMPTY BUS'), b, 0), "Its heaviest shell weighed seven metric TONS. That's nearly a whole double-decker bus. Thrown for miles.")
add(page(tit('ALL THAT WORK', 'SIEGE OF SEVASTOPOL, 1942'), t(960, 460, 260, '48 SHOTS', Y)+t(960, 535, 60, 'ABOUT 12 DAYS OF FIRING', W)+put(gustav(), 960-23.65*16, 16), 16), 'And after all that? It fired around 48 shots in battle. In about 12 DAYS.')
# ---- 11 Bertha
pair(11, 'BERTHA', '326 FT / 99 M', bertha(), 99.4, 17.5, gustav(), 47.3, 11.6, 'GUSTAV', 'Eleven. Meet BERTHA. A tunnel boring machine that dug under downtown Seattle. 326 feet, from the cutter to the tail.', 'TUNNEL BORING MACHINE', pers=False)
p = 28; cx, r = 1230, 8.75*p
f = f'<g transform="translate({cx} {G-r})"><circle r="{r}" fill="#3f8f6b"/><circle r="{r*.93}" fill="#d98a2b"/>'+''.join(f'<path d="M0 0V{-r*.92}" stroke="{DK}" stroke-width="{r*(.11 if k%2 else .05)}" transform="rotate({k*30})"/>' for k in range(12))+f'<circle r="{r*.16}" fill="{W}"/></g>'
bl = R(0, 0, 13, 17, '#c9d3de')+''.join(R(1+j*2.4, 1+i*3.3, 1.5, 1.8, '#4a78b0') for i in range(5) for j in range(5))
add(page(tit('THE CUTTING FACE', '57 FT 6 IN / 17.5 M ACROSS'), f+put(bl, 520, p)+put(person(), 910, p)+t(520+6.5*p, G+42, 32, '5-STORY BUILDING')+t(918, G+42, 32, 'YOU')+dimv(cx+r+50, 2*r, '', Y), p), 'Its cutting face was 57 and a half feet ACROSS. That is a five-story building, chewing through the ground.')
b = f'<rect y="430" width="1920" height="360" fill="#3a2a1c"/><path d="M0 430H1920" stroke="{A}" stroke-width="4"/><path d="M0 {G-60}H480V{G-60-17.5*9.4}H0Z" fill="#0b1626"/>'+put(bertha(), 500, 9.4, G-60)+t(960, 520, 56, 'STUCK: DECEMBER 2013 TO DECEMBER 2015', Y)
add(page(tit('THEN IT BROKE DOWN', 'UNDERNEATH SEATTLE'), b, 9.4), 'Then it broke down, underground, and sat there for two YEARS before finishing the job.')
# ---- 12 ISS
pair(12, 'SPACE STATION', '357 FT / 109 M', iss(), 109, 73, bertha(), 99.4, 17.5, 'BERTHA', "Twelve. The only machine on this list that isn't on EARTH. The International Space Station is 357 feet, end to end.", 'INTERNATIONAL SPACE STATION', pers=False, H_=600)
p = 13.6; x = 960-54.86*p; y = 780
fld = f'<rect x="{x:.0f}" y="{y-48.8*p*.9:.0f}" width="{109.7*p:.0f}" height="{48.8*p*.9:.0f}" fill="#2f7a48"/>'+''.join(f'<path d="M{x+(9.14*(1+i))*p:.0f} {y}v{-48.8*p*.9:.0f}" stroke="#fff" stroke-width="3" opacity=".75"/>' for i in range(11))
b = fld+put(iss(), 960-54.5*8.2, 8.2, 0, 0)
p = 8.4; fx = 960-54.86*p
fld = f'<rect x="{fx:.0f}" y="{500-24.4*p:.0f}" width="{109.7*p:.0f}" height="{48.8*p:.0f}" fill="#2f7a48"/>'+''.join(f'<path d="M{fx+9.14*(1+i)*p:.0f} {500-24.4*p:.0f}v{48.8*p:.0f}" stroke="#fff" stroke-width="3" opacity=".7"/>' for i in range(11))
add(page(t(960, 120, 70, 'SPACE STATION VS FOOTBALL FIELD', W), fld+put(iss(), 960-54.5*p, p, 500+36.5*p), p, False), 'Lay it over a football FIELD, and it reaches from end to END, end zones included. And it is doing 17,500 miles an hour.')
# ---- halfway
its = [(peel(),1.37),(f150(),5.885),(bus(),8.38),(abrams(),9.77),(cat(),15.08),(loader(),20.16),(belaz(),20.6),(crawler(),39.9),(bigboy(),40.5),(gustav(),47.3),(bertha(),99.4),(iss(),109)]
p = (1650-11*14)/sum(i[1] for i in its); b, xs = line([(s, l, 1, '', 1) for s, l in its], p, 14)
add(page(tit('HALFWAY', 'ALL TWELVE AT ONE SCALE'), b+f'<path d="M{xs[0]+2:.0f} 660V{G-14}" stroke="{Y}" stroke-width="5"/>'+t(xs[0]-4, 640, 44, 'PEEL P50', Y, 'start'), p), 'Halfway. Here is everything so FAR, at one scale. Remember the little Peel? It is that dot on the far left.')
# ---- 13 Taisun
pair(13, 'TAISUN CRANE', '436 FT / 133 M HIGH', taisun(), 134, 133, iss(), 109, 73, 'SPACE STATION', 'Thirteen. From here on, these machines are more like BUILDINGS. The Taisun crane, at a shipyard in China, stands 436 feet high.', 'GANTRY CRANE, YANTAI', H_=640, pers=False, vert=True)
p = 4.7; b = put(taisun_load(), 1110, p)+t(130, 420, 150, '20,133 T', Y, 'start')+t(130, 476, 44, 'HEAVIEST CRANE LIFT, GUINNESS, 2008', A, 'start')
for i in range(2): b += put(eiffel(), 190+i*300, .78)
b += t(390, G+42, 32, 'EIFFEL TOWER: ABOUT 10,100 T EACH')
add(page(tit('ONE LIFT', 'EIFFEL TOWERS NOT TO SCALE, WEIGHT ONLY'), b, 0), 'In 2008 it picked up more than 20,000 metric TONS in one lift, a Guinness record. That is about two Eiffel Towers.')
# ---- 14 Muskie
pair(14, 'BIG MUSKIE', '487 FT / 149 M', muskie(), 148.6, 67.8, taisun(), 134, 133, 'TAISUN', 'Fourteen. A digger that could WALK. This is Big Muskie, from the coal fields of Ohio. 487 feet, with its boom down.', 'BOOM DOWN', H_=405, pers=False)
p = 92; bk = P('M0 -4.2H7.3L6.6 0H.7Q0 -.5 0 -4.2Z', '#c9862e')+P('M0 -4.2H7.3V-3.8H0Z', '#7a4a12')+''.join(P(f'M{.6+i*1.25} -4.2l.25 -.75l.25 .75Z', W) for i in range(6))
gb = R(0, .5, 2.59, 2.9, '#dfe6ee', .15)+R(.2, 1.6, 2.19, 1.3, '#16304f', .1)+R(.15, .7, .4, .25, Y)+R(2.04, .7, .4, .25, Y)+R(.3, .0, .4, .5, DK)+R(1.9, 0, .4, .5, DK)
b = put(bk, 790, p)+''.join(put(gb, 790+(.9+i*2.9)*p, p, G-4.2*p*.86) for i in range(2))+put(bk, 790, p, G, .55)+put(person(), 690, p)+t(715, G+42, 32, 'YOU')
add(page(tit('THE BUCKET', '220 CUBIC YARDS / SHAPE SIMPLIFIED'), b+t(130, 440, 110, '230 TONS', Y, 'start')+t(130, 490, 40, 'EMPTY', A, 'start'), p), 'Its bucket could hold two GREYHOUND buses, side by side. And the bucket is all that is left. The rest was scrapped in 1999.')
# ---- 15 Bagger
pair(15, 'BAGGER 293', '738 FT / 225 M', bagger(), 225, 96, muskie(), 148.6, 67.8, 'BIG MUSKIE', "Fifteen. Germany's BAGGER 293, the largest land vehicle in the world. 738 feet from end to end.", 'BUCKET-WHEEL EXCAVATOR', pers=False)
p = 5.6; b, xs = line([(liberty(), 40, 93, 'LIBERTY 305 FT', 1), (bagger(), 225, 96, 'BAGGER 293: 315 FT', 1)], p, 60)
add(page('', b, p), 'It is taller than the Statue of LIBERTY, pedestal and all. And that whole thing drives.')
p = 27; cx, r = 1230, 10.8*p
wh = f'<g transform="translate({cx} {G-r})"><circle r="{r*.8}" fill="none" stroke="{RD}" stroke-width="{r*.2}"/>'+''.join(f'<path d="M0 0V{-r*.75}" stroke="{RD}" stroke-width="{r*.05}" transform="rotate({k*30})"/>' for k in range(12))+''.join(f'<rect x="{-r*.1}" y="{-r}" width="{r*.2}" height="{r*.2}" fill="{Y}" transform="rotate({k*20})"/>' for k in range(18))+f'<circle r="{r*.2}" fill="{W}"/></g>'
add(page(tit('THE DIGGING WHEEL', 'ABOUT 70 FT / 21.6 M ACROSS'), wh+put(bus(), 620, p)+put(person(), 580, p)+t(740, G+42, 32, 'YOU AND A BUS'), p), 'The digging wheel alone is about 70 feet ACROSS. It can move 240,000 cubic meters of earth in a day, with a crew of five.')
# ---- 16 Ain Dubai
pair(16, 'AIN DUBAI', '820 FT / 250 M', bigwheel(), 237.5, 250, bagger(), 225, 96, 'BAGGER 293', 'Sixteen. A machine built just for the VIEW. Ain Dubai, the tallest observation wheel in the world. 820 feet.', 'OBSERVATION WHEEL', H_=650, pers=False, vert=True)
p = 2.75; b, xs = line([(bigwheel(135, True, A), 128, 135, 'LONDON EYE: 443 FT', 1), (bigwheel(), 237.5, 250, 'AIN DUBAI: 820 FT', 1)], p, 140, 480)
add(page('', b, p), 'The London EYE is 443 feet. This one is nearly twice as tall.')
# ---- 17 Carl
pair(17, 'BIG CARL', '820 FT / 250 M', carl(), 120, 250, bigwheel(), 237.5, 250, 'AIN DUBAI', 'Seventeen. A dead HEAT. Big Carl, the largest land-based crane in the world, also reaches 820 feet in its tallest setup.', 'SARENS SGC-250', H_=600, pers=False, vert=True) if 0 else None
p = 2.55; b, xs = line([(bigwheel(), 237.5, 250, 'AIN DUBAI', .55), (carl(), 120, 250, 'BIG CARL', 1)], p, 60, 780)
add(page(head(17, 'BIG CARL', '820 FT / 250 M', 'SARENS SGC-250, TALLEST SETUP'), b, p), 'Seventeen. A dead HEAT. Big Carl, the largest land-based crane in the world, also reaches 820 feet in its tallest setup.')
b = put(carl(), 1230, 2.6)+t(130, 430, 170, '5,000 T', Y, 'start')+t(130, 490, 46, 'MAXIMUM LIFT, METRIC TONS', A, 'start')+t(130, 640, 100, '52 X 100 T', W, 'start')+t(130, 696, 46, 'COUNTERWEIGHTS', A, 'start')
add(page(tit('NEEDS SOME BALLAST', 'HINKLEY POINT C, ENGLAND'), b, 2.6), 'To lift 5,000 metric tons, it needs 52 counterweights of 100 tons EACH. Its job? Building a nuclear power plant in England.')
# ---- 18 turbine
p = 1.95; b, xs = line([(carl(), 120, 250, 'BIG CARL', .6), (eiffel(), 124, 330, 'EIFFEL TOWER', .8), (turbine(), 268.4, 340, 'DONGFANG 26 MW', 1)], p, 30, 720)
add(page(head(18, 'DONGFANG 26 MW', '1,115 FT / 340 M', 'WIND TURBINE PROTOTYPE, CHINA'), b, p), 'Eighteen. A wind TURBINE. At a test site in China stands this 26 megawatt prototype. With a blade straight up, it reaches about 1,115 feet. Taller than the Eiffel Tower.')
p = 10.6; b = put(muskie(), 150, p*1.0, G)+put(blade(), 150, p, 0) if 0 else ''
p = 10; b = put(muskie(), 190, p*1, G)+f'<g transform="translate(190 0)">'+put(blade(), 0, p, 130)+'</g>'
p = 9.4; b = put(muskie(), 230, p*1.0, G)
p = 7.6; x = 960-153*p/2; b = put(muskie(), x, p)+put(blade(), x, p, 285)+t(960, 205, 60, 'ONE BLADE: 502 FT', Y)+t(x+148.6*p+30, 640, 50, 'BIG MUSKIE', A, 'start')+t(x+148.6*p+30, 690, 50, '487 FT', A, 'start')
add(page('', b, p), 'Each blade is 502 feet long. ONE blade. That is longer than all of Big Muskie.')
# ---- 19 Pioneering Spirit
p = 2.4
b = put(turbine(), 420, 0, G)+put(pspirit(), 960-382*p/2+180, p, 700)+dimh(960-382*p/2+180, 960+382*p/2+180, 700-124*p-30, '1,253 FT')
b += t(960+180, 752, 34, 'SEEN FROM ABOVE', A)
add(page(head(19, 'PIONEERING SPIRIT', '1,253 FT / 382 M', 'CONSTRUCTION SHIP / TOP VIEW'), b, p, False), 'Nineteen. Now we go to SEA. Pioneering Spirit is 1,253 feet long and 407 feet wide. And look at the front. There is a gap.')
p = 3.7; b = put(pspirit(True), 960-382*p/2, p, 500+62*p)
add(page(tit('WHY THE GAP?', 'SEEN FROM ABOVE'), b, p, False), 'It slides around an oil platform, and lifts the entire TOP off in one piece. Its record is 31,000 metric tons.')
# ---- 20 Prelude
pair(20, 'PRELUDE', '1,601 FT / 488 M', prelude(), 488, 136, turbine(), 268.4, 340, 'TURBINE', 'Twenty. PRELUDE. Not really a ship, more like a gas factory that floats. 1,601 feet long.', 'FLOATING GAS PLANT / HEIGHTS APPROXIMATE', pers=False, H_=440)
p = 1.42; b = put(esb(), 1010, p)+t(1010+64*p, G+42, 32, 'EMPIRE STATE: 1,454 FT')+f'<g transform="translate({1500} {G}) scale({p}) rotate(-90)">{prelude()}</g>'+t(1420, G+42, 32, 'PRELUDE: 1,601 FT')
add(page(tit('STOOD ON END', 'EMPIRE STATE BUILDING, ANTENNA INCLUDED'), b, p), 'Stand it on its end, and it would top the EMPIRE State Building, antenna included.')
# ---- 21 F60
pair(21, 'F60', '1,647 FT / 502 M', f60(), 502, 80, prelude(), 488, 136, 'PRELUDE', 'Twenty-one. The machine from the START. The F60 conveyor bridge, built to move earth across a coal mine in eastern Germany. 1,647 feet.', 'OVERBURDEN CONVEYOR BRIDGE', pers=False, gap=60)
p = 3.0; x = 960-251*p; e = f'<g transform="translate({x} 330) scale({p}) rotate(90) translate(-62 -330) ">{eiffel()}</g>'
e = f'<g transform="translate({x+330*p} 330) scale({p}) rotate(-90) translate(-62 330) scale(1 1)">{eiffel()}</g>'
e = f'<g transform="translate({x} 330) rotate(90) scale({p}) translate(-62 0)">{eiffel()}</g>'
add(page('', e+t(x+330*p+30, 345, 54, 'EIFFEL TOWER: 1,083 FT', W, 'start')+put(f60(), x, p)+dimh(x, x+502*p, 512, '1,647 FT', Y, 56), p), 'People call it the lying EIFFEL Tower. That undersells it. Lay the real one down, and it only gets about two thirds of the way.')
p = 9; b = put(f60(), 180, 3.1)+t(960, 420, 120, 'WORKED FOR ABOUT A YEAR', Y)+t(960, 486, 52, '1991 TO 1992 / NOW A VISITOR ATTRACTION', A)
add(page('', b, 3.1), 'The saddest part? It worked for about a YEAR. Then the mine closed. Today, tourists walk on top of it.')
# ---- ruler breaks
its2 = [(taisun(),134),(muskie(),148.6),(bagger(),225),(bigwheel(),237.5),(carl(),120),(turbine(),268.4),(prelude(),488),(f60(),502)]
p = (1650-7*12)/sum(i[1] for i in its2); b, xs = line([(s, l, 1, '', 1) for s, l in its2], p, 12)
add(page(tit('ONLY THREE LEFT', 'WATCH THE RULER'), b, p), 'Three machines left. Now watch the RULER at the bottom. Because the next one breaks it.')
# ---- 22 coaster
def closed(fn, n=1500): return [fn(2*math.pi*i/n) for i in range(n+1)]
def scaled(pts, length):
    d = sum(math.dist(a, b) for a, b in zip(pts, pts[1:])); k = length/d; return [(x*k, y*k) for x, y in pts]
def poly(pts, cx, cy, ppm, c, sw, extra=''):
    xs = [q[0] for q in pts]; ys = [q[1] for q in pts]; mx, my = (min(xs)+max(xs))/2, (min(ys)+max(ys))/2
    return L('M'+' '.join(f'{cx+(x-mx)*ppm:.1f} {cy+(y-my)*ppm:.1f}' for x, y in pts), c, sw, extra)
co = scaled(closed(lambda a: (3.3*math.cos(a)+.55*math.cos(3*a)+.25*math.sin(5*a), .72*math.sin(a)+.42*math.sin(4*a)*math.cos(a)+.16*math.cos(6*a))), 4250)
p = .82; b = poly(co, 960, 560, p, '#0b1626', 20)+poly(co, 960, 560, p, RD, 10)+put(f60(), 960-251*p, p, 830)+t(960+251*p+30, 822, 40, 'F60', A, 'start')
add(page(head(22, 'FALCONS FLIGHT', '2.6 MILES / 4.25 KM', 'TRACK SEEN FROM ABOVE / LAYOUT IS SCHEMATIC'), b, p, False), 'Twenty-two. A ROLLER coaster. Falcons Flight, in Saudi Arabia. Its track runs for more than two and a half miles. That speck below it is the F60.')
p = 2.6; h = 195
hill = f'M130 {G}C330 {G} 420 {G-h*p:.0f} 640 {G-h*p:.0f}S 860 {G-40} 1010 {G-40}S 1180 {G-90*p:.0f} 1290 {G-90*p:.0f}S 1500 {G} 1790 {G}'
sup = ''.join(f'<path d="M{x} {G}V{y:.0f}" stroke="{B5}" stroke-width="5"/>' for x, y in ((420,560),(500,390),(570,310),(640,286),(710,310),(780,400),(860,590),(1230,575),(1290,558),(1350,575),(1430,660)))
b = sup+L(hill, RD, 13)+dimv(640, h*p, '', Y)+t(700, 270, 70, '640 FT', Y, 'start')+t(1180, 330, 150, '155 MPH', Y, 'start')+t(1185, 384, 46, 'ABOUT 250 KM/H', A, 'start')+put(liberty(), 1560, p)+t(1560+20*p, G+42, 32, 'LIBERTY')
add(page('', b, p), 'It climbs to 640 feet, and hits 155 miles an HOUR. The fastest, tallest and longest coaster ever built. It opened on the very last day of 2025.')
# ---- 23 train
tr = scaled([(u, .035*math.sin(u*9)*(1-u*.4)) for u in [i/600 for i in range(601)]], 7600)
p = .205; b = poly(tr, 960, 560, p, '#0b1626', 24)+poly(tr, 960, 560, p, '#d98a2b', 14, '')+poly(tr, 960, 560, p, '#7a4a12', 14, 'stroke-dasharray="2 12" style="stroke-linecap:butt"')+poly(co, 420, 740, p, RD, 5)+t(700, 756, 40, 'FALCONS FLIGHT', A, 'start')
add(page(head(23, 'IRON ORE TRAIN', '4.7 MILES / 7.6 KM', 'SOUTH AFRICA, OCTOBER 2026 / WIDTH ENLARGED'), b, p, False), 'Twenty-three. A TRAIN. In October 2026, South Africa ran one with 696 wagons. 4.7 miles, from the first to the last.')
p = .205; bars = ''
for y, v, c, l in ((400, 7600, Y, 'SOUTH AFRICA 2026: 7.6 KM'), (560, 7353, A, 'AUSTRALIA 2001: 7.353 KM')): bars += f'<rect x="150" y="{y}" width="{v*p:.0f}" height="110" rx="8" fill="{c}"/>'+t(180, y+78, 68, l, '#0b2545', 'start')
add(page(tit('LONGEST TRAIN EVER?', 'GUINNESS CERTIFICATION PENDING AT TIME OF WRITING'), bars, p, False), 'That beats an Australian record from 2001, although Guinness had not confirmed it when we made this. Walk its full length, and you would need about an hour and a HALF.')
# ---- 24 LHC
p = .078; o, r = lhc(1240, 500, p)
add(page(head(24, 'HADRON COLLIDER', '16.6 MILES / 26.7 KM', 'THE LHC AT CERN'), o, p, False), 'And number twenty-four. You could drive right over it, and never KNOW. The Large Hadron Collider is a ring, about 330 feet underground. Sixteen and a half miles around.')
trr = [(math.cos(a), math.sin(a)) for a in [2*math.pi*(i/400)*(7600/26659)-math.pi/2 for i in range(401)]]; R0 = 26659/2/math.pi
arc = lambda k, c: L('M'+' '.join(f'{1240+R0*p*math.cos(a):.1f} {500+R0*p*math.sin(a):.1f}' for a in [2*math.pi*7600/26659*(k+i/200*.985)-math.pi/2 for i in range(201)]), c, 20)
add(page(tit('THREE TRAINS FIT', 'WITH HALF A TRAIN OF SPACE LEFT'), o+arc(0, '#d98a2b')+arc(1, RD)+arc(2, '#5fc08a')+t(1240, 520, 60, '3 RECORD TRAINS', W), p, False), 'You could park that record train along it. THREE times.')
add(page(tit('TWO COUNTRIES', 'BORDER DRAWN SCHEMATICALLY'), o+border(1240, 500, r)+t(130, 440, 150, '11,245', Y, 'start')+t(130, 496, 46, 'LAPS PER SECOND', A, 'start'), p, False), 'It runs from Switzerland into France, and BACK. And inside it, protons do that lap 11,245 times. Every second.')
# ---- finale
p = 300; sc = 1.37
add(page(tit('IF THE PEEL WERE ONE INCH LONG', ''), put(peel(), 330, 120)+dimh(330, 330+1.37*120, G-1.22*120-20, '1 INCH')+t(1180, 560, 230, '1,621 FT', Y)+t(1180, 630, 54, 'THE COLLIDER, ALL THE WAY AROUND', A), 0), 'To feel that jump, shrink the little Peel down to one INCH. At that scale, the collider would still be over 1,600 feet around.')
g = [(peel(),1.37,1.22),(f150(),5.885,1.92),(bus(),8.38,4.38),(abrams(),9.77,2.44),(cat(),15.08,7.71),(crawler(),39.9,7.2),(gustav(),47.3,11.6),(iss(),109,73),(muskie(),148.6,67.8),(bagger(),225,96),(prelude(),488,136),(f60(),502,80)]
b = ''
for i, (s, l, h) in enumerate(g):
    c, rr = i % 4, i//4; q = min(330/l, 125/h); b += put(s, 340+c*413-l*q/2, q, 420+rr*180)
add(page(t(960, 180, 100, 'WHICH ONE WOULD YOU DRIVE?', W)+t(960, 232, 40, 'NOT TO SCALE THIS TIME', A), b, 0, False), 'So. If someone handed you the KEYS to just one of these, which would you drive?')

json.dump({'format': 'long', 'style': 'clean', 'accent': '#8dc7f7', 'voice': 'am_michael', 'speed': 1.0, 'scenes': S}, open(os.path.join(HERE, 'long.json'), 'w'), ensure_ascii=False)
print(len(S), 'scenes', sum(len(s['vo'].split()) for s in S), 'words')
