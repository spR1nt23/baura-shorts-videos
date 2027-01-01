#!/usr/bin/env python3
"""Scale Atlas 2027-01-02 long: 25 heights, from a jump to the Moon. Altitudes drawn from metres on a vertical + bottom ruler."""
import json, math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '../2026-12-30')); sys.path.insert(0, HERE)
from icons import *
from machines import iss
G, TOP = 790, 110; FT, MI = .3048, 1609.344; RE, RM, DM = 6371e3, 1737.4e3, 384400e3
S = []
_r = random.Random(11); STARS = [(_r.uniform(0, 1920), _r.uniform(0, 870), _r.uniform(.25, .8)) for _ in range(150)]
def t(x, y, s, txt, f=W, a='middle'): return f'<text x="{x:.0f}" y="{y:.0f}" font-family="Bebas Neue" font-size="{s}" fill="{f}" text-anchor="{a}" letter-spacing="1" stroke="{NV}" stroke-width="{max(5, s*.1):.0f}" paint-order="stroke" stroke-linejoin="round">{txt}</text>'
def mix(a, b, u): u = max(0, min(1, u)); p = lambda h: [int(h[i:i+2], 16) for i in (1, 3, 5)]; return '#'+''.join(f'{round(x+(y-x)*u):02x}' for x, y in zip(p(a), p(b)))
def sky(h): return mix('#050c1c', '#2a6fb5', math.exp(-h/16000))
def bg(ppm, flat=False):
    hs = [(G-y)/ppm for y in range(0, G+1, 79)] if ppm and not flat else None
    st = ''.join(f'<stop offset="{i/10}" stop-color="{sky(h)}"/>' for i, h in enumerate(hs)) if hs else '<stop offset="0" stop-color="#0b2545"/><stop offset="1" stop-color="#1a5596"/>'
    r = random.Random(7); o = ''
    for _ in range(110):
        x, y = r.uniform(0, 1920), r.uniform(0, 780); h = (G-y)/ppm if ppm and not flat else 0; op = (1-math.exp(-h/40000))*r.uniform(.3, .8) if hs else .2
        if op > .05: o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice([1.2,1.8,2.4])}" fill="#fff" opacity="{op:.2f}"/>'
    return f'<linearGradient id="sk" x1="0" y1="0" x2="0" y2="{G}" gradientUnits="userSpaceOnUse">{st}</linearGradient><rect width="1920" height="1080" fill="url(#sk)"/>{o}'
NICE_FT = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000]; NICE_MI = [10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000]
def unit(span_m, n):
    c = [(k*FT, lambda i, k=k: f'{i*k:,} FT' if i else '0') for k in NICE_FT]+[(k*MI, lambda i, k=k: f'{i*k:,} MI' if i else '0') for k in NICE_MI]
    return min((x for x in c if span_m/x[0] <= n), key=lambda x: x[0])
def rulers(ppm, vert=True, blank=False):
    u, f = unit(1640/ppm, 9); o = L('M130 975H1790', A, 4)
    for i in range(int(1660/ppm/u*5+1e-6)+1):
        x = 130+i*u/5*ppm; o += L(f'M{x:.1f} 975v{16 if i%5==0 else 8}', A, 3)
        if i % 5 == 0 and x < 1740 and not blank: o += t(x, 1014, 26, f(i//5))
    if vert:
        u, f = unit((G-TOP)/ppm, 6); o += L(f'M1640 {G}V{TOP}', A, 4)
        for i in range(int((G-TOP)/ppm/u*5+1e-6)+1):
            y = G-i*u/5*ppm; o += L(f'M1640 {y:.1f}h{18 if i%5==0 else 9}', A, 3)
            if i % 5 == 0: o += t(1668, y+10, 30, f(i//5), W, 'start')
    return o
def ground(ppm):
    if ppm and ppm*RE < 60000:
        r = RE*ppm; return f'<circle cx="960" cy="{G+r:.1f}" r="{r+7:.1f}" fill="{A}" opacity=".35"/><circle cx="960" cy="{G+r:.1f}" r="{r:.1f}" fill="#123f74"/><rect y="880" width="1920" height="200" fill="#04142e" opacity=".75"/>'
    return f'<rect y="{G}" width="1920" height="290" fill="#04142e"/><path d="M0 {G}H1920" stroke="{A}" stroke-width="4"/>'
def head(n, name, fig, sub=''):
    return t(130, 138, 38, f'{n:02d} / 25', A, 'start')+t(130, 222, 92, name, W, 'start')+R(130, 238, 150, 6, A)+t(130, 312, 66, fig, Y, 'start')+(t(130, 358, 34, sub, A, 'start') if sub else '')
def tit(a, b=''): return t(130, 165, 84, a, W, 'start')+t(130, 220, 42, b, A, 'start')
def add(body, hd, ppm, vo, move='in', r=True, vert=True, gr=True, flat=False, raw='', lab=False):
    sp = '<rect width="1920" height="1080" fill="#050c1c"/>'+''.join(f'<circle cx="{u:.0f}" cy="{v:.0f}" r="1.9" fill="#fff" opacity="{o:.2f}"/>' for u, v, o in STARS)
    S.append({'svg': f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080"><defs>{DEFS}</defs>{bg(ppm, flat) if gr else sp}{ground(None if flat else ppm) if gr else R(0, 880, 1920, 200, "#04142e", 0, "opacity=\'.75\'")}{body}{hd}{rulers(ppm, vert, flat and not lab) if r and ppm else ""}{raw}</svg>', 'vo': vo, 'move': move})
def put(s, x, ppm, y=G, op=1): return f'<g transform="translate({x:.1f} {y:.1f}) scale({ppm:.6f})" opacity="{op}">{s}</g>'
def level(h, ppm, x, txt='', c=Y, ly=-12): y = G-h*ppm; return f'<path d="M{x:.0f} {y:.1f}H1640" stroke="{c}" stroke-width="4" stroke-dasharray="14 10"/>'+(t(1625, y+ly, 46, txt, c, 'end') if txt else '')
def chart(n, name, fig, h, icon, k, vo, old=(), sub='ICONS ENLARGED, HEIGHTS TO SCALE', x=1080, H=520, extra='', move='in', dy=0, lab=None):
    """old: (height, icon svg, size, label, x)"""
    ppm = H/h; b = extra(ppm) if callable(extra) else extra
    for hh, ic, kk, lb, xx in old:
        y = G-hh*ppm; b += f'<path d="M{xx:.0f} {y:.1f}H1640" stroke="{A}" stroke-width="2" stroke-dasharray="4 12" opacity=".7"/>'+(at(ic, xx, y, kk, op=.9) if ic else '')+t(xx, y+(34 if hh*ppm > 60 else -14)+kk*.12, 30, lb, A)
    b += level(h, ppm, x, lab or fig.split(' / ')[0])+at(icon, x, G-h*ppm+dy, k)
    add(b, head(n, name, fig, sub), ppm, vo, move)
ev = lambda ppm, x=860, lab=True: put(mountain(8848.86, 9500), x, ppm)+(t(x, G-8848.86*ppm-14, 30, 'EVEREST', A) if lab else '')

# ---- hook
p = 520/35043
b = level(10668, p, 760, 'PASSENGER JET', A)+at(jet(), 860, G-10668*p, 190)+level(35043, p, 980, '115,000 FT')+at(paper(), 1100, G-35043*p, 240, 8)
add(b, tit('A PAPER PLANE', 'RELEASED THREE TIMES HIGHER THAN JETS FLY'), p, 'Somebody once let go of a PAPER PLANE three times higher than a passenger jet flies.')
p = 600/(DM+RM); x0 = 330; q = 1180/(DM)
b = earth(x0, 520, RE*q)+moon(x0+DM*q, 520, RM*q)+L(f'M{x0+RE*q+8:.0f} 520H{x0+DM*q-RM*q-8:.0f}', Y, 4, 'stroke-dasharray="6 14"')+t(x0, 590, 46, 'YOU ARE HERE', W)+t(x0+DM*q, 590, 46, 'STOP 25', Y)
add(b, tit('25 STOPS, STRAIGHT UP', 'EARTH, MOON AND THE GAP BETWEEN THEM: TO SCALE'), q, "Today we go straight UP. 25 stops, each one higher than the last. And the final one is a quarter of a million MILES away.", vert=False, gr=False, move='in')
# 1
p = 210
b = put(person(), 860, p)+t(925, G+42, 32, 'YOU')+put(jumper(Y), 1230, p, G-.4572*p)+level(.4572, p, 1130)+t(1490, G-.4572*p-16, 60, '18 IN', Y)
add(b, head(1, 'YOU', '18 IN / 46 CM', 'TYPICAL STANDING JUMP, ADULT MAN'), p, "Stop one is YOU. A typical standing jump lifts a grown man about 18 inches. Remember that number. By the end, it's going to look ridiculous.")
# 2
p = 205
bar = lambda h, x0, x1: L(f'M{x0} 0V{-h-.12}M{x1} 0V{-h-.12}', '#7d93ab', .05)+L(f'M{x0} {-h}H{x1}', '#d8433b', .045)
b = put(person(), 780, p)+t(845, G+42, 32, 'YOU')+put(bar(2.45, 0, 2.6), 1000, p)+put(arched(), 1270, p, G-2.72*p)+level(2.45, p, 1545)+t(1625, G-2.45*p-16, 50, '8 FT', Y, 'end')
add(b, head(2, 'HIGH JUMP', '8 FT 0.5 IN / 2.45 M', 'JAVIER SOTOMAYOR, CUBA, 1993'), p, "Two. The highest anyone has jumped with nothing but their LEGS. Javier Sotomayor, 1993. Eight feet, and half an inch.")
p = 205
door = R(0, -2.03, .91, 2.03, '#8a5a3a', .02)+R(.1, -1.85, .3, .7, '#6f4529', .02)+R(.51, -1.85, .3, .7, '#6f4529', .02)+R(.1, -.95, .3, .75, '#6f4529', .02)+R(.51, -.95, .3, .75, '#6f4529', .02)+C(.82, -.98, .04, Y)
b = put(door, 1000, p)+put(bar(2.45, 0, 2.2), 870, p)+t(1093, G+42, 32, 'FRONT DOOR: 6 FT 8 IN')+t(130, 520, 190, '30+ YEARS', Y, 'start')+t(130, 580, 52, 'AND NOBODY HAS JUMPED HIGHER', A, 'start')
add(b, tit('OVER YOUR FRONT DOOR', 'WITH MORE THAN A FOOT TO SPARE'), p, "That bar would clear your front DOOR, with more than a foot to spare. And over thirty years later, nobody has beaten it.")
# 3
p = 92
b = put(person(), 760, p)+t(790, G+42, 32, 'YOU')+put(bar(2.45, 0, 2.6), 900, p, op=.7)+t(1020, G+42, 32, 'HIGH JUMP', A)+put(bar(6.31, 0, 3.2), 1230, p)+put(arched(), 1400, p, G-6.66*p)+level(6.31, p, 1530)+t(1625, G-6.31*p-16, 50, '20 FT 8', Y, 'end')+L(f'M1290 {G-60}Q1230 500 1330 260', Y, 6)
add(b, head(3, 'POLE VAULT', '20 FT 8 IN / 6.31 M', 'MONDO DUPLANTIS, MARCH 2026'), p, "Three. Now give a human a POLE. Mondo Duplantis, 2026. Twenty feet, eight inches.")
p = 92
b = put(giraffe(5.5), 1060, p)+put(bar(6.31, 0, 4.2), 1010, p)+put(arched(), 1230, p, G-6.66*p)+t(1200, G+42, 32, 'GIRAFFE: 18 FT')+t(130, 500, 190, '15', Y, 'start')+t(130, 560, 52, 'WORLD RECORDS, ONE MAN', A, 'start')
add(b, tit('ROOM FOR A GIRAFFE', 'TRUE SCALE'), p, "A full-grown GIRAFFE could stand under that bar. And he has broken this record fifteen times.", 'in')
# 4
p = 600/116.07*.9
b = put(redwood(), 1250, p)+level(116.07, p, 1260)+t(1625, G-116.07*p-16, 50, '381 FT', Y, 'end')+put(bar(6.31, 0, 3.2), 1090, p)+t(1060, G-52, 32, 'POLE VAULT', A, 'end')+put(person(), 1040, p)+t(1040, G+42, 32, 'YOU')
add(b, head(4, 'HYPERION', '381 FT / 116 M', 'TALLEST KNOWN LIVING TREE'), p, "Four. The tallest living thing we know of. A California redwood named HYPERION. 381 feet.")
b = put(redwood(), 1330, p)+''.join(put(R(0, -6.31*(i+1)+.25, 9, 5.8, [A, '#5b86bd'][i % 2], .6), 1080, p) for i in range(18))+t(1103, G+42, 32, '18 VAULTS')+t(1330, G+42, 32, 'HYPERION')+t(130, 500, 170, '$5,000 FINE', Y, 'start')+t(130, 560, 52, 'FOR HIKING OUT TO FIND IT', A, 'start')
add(b, tit('STACK EIGHTEEN VAULTS', 'STILL SHORTER THAN THE TREE'), p, "Stack EIGHTEEN of those pole vaults, and the tree still wins. Just don't go looking for it. The fine is up to five thousand dollars.")
# 5
p = 560/828
b = put(burj(), 1300, p)+level(828, p, 1310)+t(1625, G-828*p+50, 50, '2,717 FT', Y, 'end')+put(redwood(), 1130, p)+t(1130, G-116*p-16, 30, 'HYPERION', A)
add(b, head(5, 'BURJ KHALIFA', '2,717 FT / 828 M', 'DUBAI'), p, "Five. The Burj Khalifa, in Dubai. 2,717 feet. The tallest thing humans have ever BUILT.")
b = put(burj(), 1300, p)+''.join(put(redwood(), 1080, p, G-i*116.07*p) for i in range(7))+t(1080, G+42, 32, '7 HYPERIONS')+t(1300, G+42, 32, 'BURJ KHALIFA')
add(b, tit('SEVEN REDWOODS', 'STACKED, AND STILL 51 FT SHORT'), p, "Seven Hyperions, one on top of ANOTHER, and you're still not at the tip. But watch what happens to it next.")
# 6
def town(ppm): r = random.Random(3); return ''.join(R(1000+i*19, G-5100*ppm-r.uniform(14, 30), 15, 34, r.choice(['#c9d3de', '#9fb2c6', '#d8a15a'])) for i in range(12))
p = 500/5100
b = put(P('M-5600 0L-3200 -2900L-1700 -4300L-1200 -5100H1300L1900 -4200L3000 -2700L4700 0Z', '#5f7fa6')+P('M100 -5100H1300L1900 -4200L3000 -2700L4700 0H1700Z', '#000', 'opacity=".2"'), 1110, p)+town(p)+level(5100, p, 1240)+t(1625, G-5100*p-14, 50, '16,700 FT', Y, 'end')+put(burj(), 760, p)+t(760, G-828*p-14, 30, 'BURJ KHALIFA', A)
add(b, head(6, 'LA RINCONADA', '16,700 FT / 5,100 M', 'PERU. HIGHEST TOWN ON EARTH'), p, "Six. People don't just visit this height. They LIVE here. La Rinconada, a gold mining town in Peru, 16,700 feet up. Six Burj Khalifas.")
b = t(960, 380, 120, 'AIR PRESSURE', W)+R(360, 450, 1200, 90, '#16406f', 12)+R(360, 450, 1200, 90, A, 12)+t(390, 515, 56, 'BEACH', NV, 'start').replace(f'stroke="{NV}"', 'stroke="none"')+R(360, 580, 1200, 90, '#16406f', 12)+R(360, 580, 1200*.53, 90, Y, 12)+t(390, 645, 56, 'LA RINCONADA', NV, 'start').replace(f'stroke="{NV}"', 'stroke="none"')+t(1530, 645, 56, 'ABOUT HALF', W, 'end')
add(b, '', 500/5100, "Every breath up here carries about HALF the oxygen you'd get at the beach.", r=True, vert=False, flat=True)
# 7
p = 540/8848.86
b = put(mountain(8848.86, 7200), 1150, p)+level(8848.86, p, 1160)+t(1625, G-8848.86*p-14, 50, '29,032 FT', Y, 'end')+put(burj(), 700, p)+t(700, G-828*p-14, 30, 'BURJ KHALIFA', A)+L(f'M560 {G-5100*p:.0f}H1640', A, 2, 'stroke-dasharray="4 12"')+t(600, G-5100*p-12, 30, 'LA RINCONADA', A)
add(b, head(7, 'MOUNT EVEREST', '29,032 FT / 8,849 M'), p, "Seven. The top of the WORLD. Mount Everest, 29,032 feet.")
b = t(960, 400, 250, '19,000+', Y)+t(960, 490, 76, 'OF YOUR JUMPS, STACKED', W)+put(mountain(8848.86, 9500), 960, .024)+''
add(b, '', .024, "That's your 18-inch jump, more than 19,000 times over. And from here on, there is nothing left to STAND on.", vert=False)
# 8
chart(8, 'PASSENGER JET', '35,000 FT / 10.7 KM', 10668, jet(), 330, "Eight. If you've ever taken a long flight, you've already BEATEN Everest. Jets cruise around 35,000 feet.", extra=lambda p: ev(p, 760), x=1180)
b = R(560, 160, 800, 620, '#dfe6ec', 60)+R(700, 210, 520, 520, '#b9c5d0', 200)+f'<clipPath id="wn"><rect x="740" y="250" width="440" height="440" rx="170"/></clipPath><g clip-path="url(#wn)"><rect x="740" y="250" width="440" height="440" fill="#1b5fa8"/><path d="M700 600Q820 540 900 600T1100 590T1240 600V720H700Z" fill="#fff" opacity=".9"/></g>'+t(960, 420, 150, '-66°F', W)+t(960, 480, 60, '-54°C', A)
add(b, '', None, "It's about 66 degrees below ZERO on the other side of that window. And you were upset about the legroom.", flat=True, r=False)
S[-1]['svg'] = S[-1]['svg'].replace('</svg>', rulers(.05, False, True)+'</svg>')
# 9
chart(9, "RÜPPELL'S VULTURE", '37,000 FT / 11.3 KM', 11300, vulture(), 260, "Nine. Here's what you don't expect outside that window. A BIRD. In 1973, a vulture collided with an airliner over Ivory Coast, at 37,000 feet.", old=[(10668, jet(), 130, '', 1480)], extra=lambda p: ev(p, 720), x=1130)
p = .2
b = put(mountain(8848.86, 7200), 1000, .2, G+1450)+at(vulture(), 1000, G+1450-11300*.2, 1)  # clipped peak
p = .13; off = 7000
yy = lambda h: G-(h-off)*p
b = f'<clipPath id="cl"><rect width="1920" height="{G}"/></clipPath><g clip-path="url(#cl)">'+put(mountain(8848.86, 9000), 1150, p, yy(0))+'</g>'+at(vulture(), 1150, yy(11300), 210)+L(f'M1400 {yy(8848.86):.0f}V{yy(11300):.0f}M1380 {yy(8848.86):.0f}h40M1380 {yy(11300):.0f}h40', Y, 6)+t(1430, (yy(8848.86)+yy(11300))/2+20, 80, '1.5 MILES', Y, 'start')
add(b, tit('HIGHEST BIRD EVER RECORDED', 'ZOOMED IN ON THE SUMMIT'), p, "It's the highest bird ever RECORDED. A mile and a half above the summit of Everest.", vert=False, flat=True, lab=True)
# 10
chart(10, 'HELICOPTER', '40,820 FT / 12.4 KM', 12442, heli(), 260, "Ten. A helicopter, flying higher than the JETS. In 1972, a French pilot named Boulet took one up to 40,820 feet.", old=[(10668, jet(), 130, '', 1480)], extra=lambda p: ev(p, 720), x=1120)
b = at(heli(), 1250, 260, 300, 8)+L('M1250 340Q1480 430 1300 540Q1130 630 1290 730', Y, 7, 'stroke-dasharray="4 20"')+L('M1262 700L1290 735L1318 700', Y, 7)+t(130, 480, 170, 'ENGINE: OFF', '#ff7a6b', 'start')+t(130, 545, 54, 'RECORD STILL STANDING AFTER 50+ YEARS', A, 'start')
add(b, tit('THEN IT GOT WORSE', 'AT 63 BELOW ZERO CELSIUS'), .05, "Then, in the freezing air, his engine DIED. He spun the whole way back down with no power, and landed safely.", vert=False, move='down' if 0 else 'in')
# 11
chart(11, 'CONCORDE', '60,000 FT / 18.3 KM', 18288, concorde(), 420, "Eleven. 60,000 feet, with champagne. CONCORDE flew so high that passengers said they could see the curve of the Earth.", old=[(12442, heli(), 110, '', 1180), (10668, jet(), 120, '', 1430)], extra=lambda p: ev(p, 700), x=1150)
p = 520/19202
b = level(19202, p, 560, '63,000 FT', '#ff7a6b')+t(1080, G-19202*p+80, 76, 'ABOVE THIS LINE, NO SUIT = NO CHANCE', W)+at(concorde(), 1000, G-18288*p+130, 230)+ev(p, 760)
b = level(19202, p, 560, '63,000 FT', '#ff7a6b')+t(1090, G-19202*p+74, 60, 'WATER BOILS AT 98.6°F / 37°C', W)+ev(p, 900)+at(jet(), 1320, G-10668*p, 150)
add(b, tit('THE ARMSTRONG LIMIT', ''), p, "Just above that, at around 63,000 feet, the air is so thin that water boils at body TEMPERATURE. From here on, no suit means no chance.")
# 12
chart(12, 'SR-71 BLACKBIRD', '85,069 FT / 25.9 KM', 25929, sr71(), 440, "Twelve. The SR-71 BLACKBIRD. 85,069 feet, a record for level flight, set in 1976.", old=[(18288, concorde(), 200, '', 1260), (10668, jet(), 110, '', 1430)], extra=lambda p: ev(p, 760), x=1130)
add(at(sr71(), 1100, 430, 1000)+t(960, 660, 130, '16 MILES UP', Y), tit('TWO PEOPLE, TWO PRESSURE SUITS', 'DRESSED LIKE ASTRONAUTS'), .0195, "Its crew dressed like ASTRONAUTS. Sixteen miles up, they basically were.", vert=False, flat=True)
# 13
chart(13, 'PAPER PLANE', '114,970 FT / 35 KM', 35043, paper(), 270, "Thirteen. And here is that PAPER PLANE. In 2015, it was released from a balloon at almost 115,000 feet.", old=[(25929, sr71(), 220, '', 1270), (18288, concorde(), 160, '', 1080), (10668, jet(), 100, '', 1430)], extra=lambda p: ev(p, 760), x=1130)
add(at(sr71(), 560, 470, 620)+at(paper(), 1370, 470, 430)+t(560, 660, 70, 'TWO GIANT ENGINES', A)+t(1370, 660, 70, 'ONE SHEET OF PAPER', Y)+t(960, 490, 90, 'VS'), tit('GUESS WHO WENT HIGHER', 'SIZES NOT TO SCALE'), .0195, "The Blackbird needed two of the most powerful jet engines of its day. This needed a sheet of PAPER. And a very patient balloon.", vert=False, flat=True)
# 14
chart(14, 'MIG-25', '123,523 FT / 37.65 KM', 37650, mig(), 340, "Fourteen. The highest any JET has ever climbed. A specially modified Soviet MiG-25, in 1977. 123,523 feet.", old=[(35043, paper(), 90, '', 1480), (25929, sr71(), 200, '', 1270), (18288, concorde(), 150, '', 1080), (10668, jet(), 100, '', 1430)], extra=lambda p: ev(p, 760), x=1090)
b = L('M240 760Q560 740 760 420Q900 210 1010 210Q1120 210 1260 420Q1440 720 1680 750', Y, 7, 'stroke-dasharray="4 20"')+at(mig(), 740, 440, 300, -57)+t(1010, 180, 64, 'OUT OF AIR', '#ff7a6b')+t(1330, 400, 60, 'AND BACK DOWN', A, 'start')
add(b, tit('THROWN, NOT FLOWN', 'A ZOOM CLIMB (ILLUSTRATION)'), .014, "It couldn't STAY there. The pilot basically threw his plane at the sky, and rode it back down.", vert=False, flat=True)
# 15
chart(15, 'ALAN EUSTACE', '135,890 FT / 41.4 KM', 41419, diver(), 220, "Fifteen. No plane at all. Just a man in a SUIT. In 2014, Alan Eustace let a balloon carry him to 135,890 feet.", old=[(37650, mig(), 140, '', 1480), (25929, sr71(), 190, '', 1290), (18288, concorde(), 140, '', 1080), (10668, jet(), 90, '', 1430)], extra=lambda p: ev(p, 760), x=1100)
b = at(diver(), 1330, 420, 420, 30)+''.join(L(f'M{x} {y}v-{l}', A, 5, 'opacity=".6"') for x, y, l in ((1120, 320, 120), (1210, 240, 100), (1400, 230, 110), (1540, 330, 140), (1480, 640, 90)))+t(130, 470, 200, '822 MPH', Y, 'start')+t(130, 535, 56, 'FASTER THAN SOUND', A, 'start')+t(130, 660, 110, '4.5 MINUTES OF FREEFALL', W, 'start')
add(b, tit('THEN HE LET GO', ''), .0125, "And then he let GO. He fell for about four and a half minutes, and broke the speed of sound with his body.", vert=False, flat=True)
# 16
chart(16, 'THE HIGHEST BALLOON', '176,000 FT / 53.7 KM', 53700, balloon(), 190, "Sixteen. This is where balloons run OUT of sky. Japan flew one to 176,000 feet, in 2013.", old=[(41419, diver(), 90, '', 1300), (25929, sr71(), 170, '', 1290), (18288, concorde(), 130, '', 1080), (10668, jet(), 90, '', 1430)], extra=lambda p: ev(p, 760), x=1080, sub='JAXA, CREWLESS. ICONS ENLARGED')
b = R(300, 420, 1320, 70*4, '#c98f5a', 20)+t(960, 590, 90, 'HUMAN HAIR: ABOUT 70 MICRONS')+R(300, 360, 1320, 2.8*4, W)+t(960, 335, 70, 'BALLOON SKIN: 2.8 MICRONS', Y)
add(b, tit('THICKNESS, TO SCALE', ''), .0097, "Its plastic skin was less than three MICRONS thick. Next to it, a human hair looks like a tree trunk.", vert=False, flat=True)
# 17
def plume(ppm, x=1230, h=57000):
    r = random.Random(9); H_ = h*ppm; o = ''
    for i in range(34): u = i/33; w = 26+60*u**2+(150 if u > .62 else 0)*math.sin(min(1, (u-.62)/.25)*math.pi/2 if u > .62 else 0)*(1 if u < .9 else .6); o += E(x+r.uniform(-8, 8), G-20-u*(H_-46), w, 26, r.choice(['#8f98a5', '#a5aeb9', '#7b8491']))
    return o+P(f'M{x-70} {G}L{x-22} {G-16}H{x+22}L{x+70} {G}Z', '#3a2a22')
p = 540/57000
b = ev(p, 760)+plume(p)+level(57000, p, 1240)+t(1625, G-57000*p-14, 50, '35 MILES', Y, 'end')+''.join(at(i, x, G-h*p, k, op=.9) for h, i, k, x in ((53700, balloon(), 90, 960), (41419, diver(), 80, 920), (25929, sr71(), 160, 950), (10668, jet(), 80, 1000)))
add(b, head(17, 'HUNGA TONGA', '35 MILES / 57 KM', 'VOLCANIC PLUME, JANUARY 2022'), p, "Seventeen. Forget machines. In January 2022, an undersea VOLCANO near Tonga threw its plume 35 miles up. The highest ever measured.")
b = ''.join(at(burj(), 330+(i % 34)*38, [G, G-250][i//34], .28) for i in range(68))+t(960, 330, 120, '68 BURJ KHALIFAS', Y)
add(b, tit('HOW TALL WAS THAT?', 'PICTURE THEM ALL IN ONE STACK'), .28, "That's sixty-eight Burj Khalifas, stacked. From ONE eruption.", vert=False, flat=True, lab=True)
# 18
chart(18, 'SHOOTING STARS', '60 MILES / 97 KM', 97000, '', 1, "Eighteen. SHOOTING stars. Most light up around 60 miles above your head.", old=[(53700, balloon(), 90, '', 1500), (41419, diver(), 70, '', 930), (25929, sr71(), 140, '', 1010), (10668, jet(), 70, '', 1430)], extra=lambda p: ev(p, 760)+plume(p, 1230)+at(meteor(), 900, G-97000*p-10, 300, 24)+at(meteor(), 1180, G-90000*p, 230, 24)+at(meteor(), 1330, G-110000*p, 180, 24), x=1040, sub='MOST APPEAR BETWEEN 50 AND 75 MILES', H=500)
b = C(560, 480, 5, Y)+C(560, 480, 46, 'none', f'stroke="{W}" stroke-width="5"')+t(560, 600, 60, 'GRAIN OF SAND')+E(1300, 470, 78, 62, '#8a97a6')+E(1275, 450, 30, 18, '#a9b5c2')+t(1300, 600, 60, 'SMALL PEBBLE')+t(930, 495, 76, 'TO', A)
add(b, tit('WHAT YOU WISHED ON', 'ROUGH SIZES OF MOST VISIBLE METEORS'), .0052, "And most are somewhere between a pebble and a grain of SAND. So, sorry. You made a wish on a crumb.", vert=False, flat=True)
# 19
chart(19, 'X-15', '67 MILES / 108 KM', 107960, x15(), 340, "Nineteen. Welcome to SPACE. The most widely used line is at 62 miles. And in 1963, Joe Walker flew past it in a plane with wings.", old=[(53700, balloon(), 90, '', 1400), (41419, diver(), 70, '', 1100), (25929, sr71(), 140, '', 1290), (10668, jet(), 70, '', 1430)], extra=lambda p: ev(p, 760)+level(100000, p, 560, '', '#ff7a6b')+t(700, G-100000*p+44, 42, 'SPACE: 62 MILES', '#ff7a6b'), x=1130, sub='354,200 FT. ICONS ENLARGED', H=540)
p = 1100/(62*MI)
b = L('M330 640H1590', '#3b4a60', 90)+L('M330 640H1590', Y, 6, 'stroke-dasharray="46 40"')+at(P('M-.5 .1V-.05L-.3 -.08L-.15 -.24H.2L.36 -.07L.5 -.03V.1Z', '#d8433b')+P('M-.22 -.09L-.11 -.2H.0V-.09ZM.04 -.09V-.2H.17L.27 -.09Z', '#bfe1f7')+C(-.28, .1, .09, '#101a28')+C(.3, .1, .09, '#101a28'), 620, 615, 260)+t(960, 450, 170, 'ABOUT 1 HOUR', Y)+t(960, 520, 60, 'AT HIGHWAY SPEED, IF ROADS WENT UP')
add(b, tit('SPACE IS CLOSE', '62 MILES'), .0052, "Here's the strange part. If your car could drive straight up, space is about one HOUR away.", vert=False, flat=True)
# 20
def aur(p, x0=720, x1=1560, lo=97000, hi=300000):
    r = random.Random(5); o = ''; n = 46
    for i in range(n):
        x = x0+(x1-x0)*i/n; w = (x1-x0)/n+1; y1 = G-lo*p+14*math.sin(i*.5); y0 = G-hi*p+40*math.sin(i*.33)+r.uniform(-14, 14); o += f'<rect x="{x:.0f}" y="{y0:.0f}" width="{w:.1f}" height="{y1-y0:.0f}" fill="url(#au)" opacity="{r.uniform(.55, 1):.2f}"/>'
    return o
p = 560/300000
b = aur(p)+level(200000, p, 700, 'RED: ABOVE 120 MI', '#ff9aa6')+level(100000, p, 700, 'GREEN: 60 TO 120 MI', '#7dffb8')+at(x15(), 1480, G-107960*p+60, 1)+put(mountain(8848.86, 9500), 860, p)+t(860, G-8848*p-10, 28, 'EVEREST', A)
add(b, head(20, 'NORTHERN LIGHTS', '60 TO 120+ MILES', '100 TO 200+ KM'), p, "Twenty. The northern LIGHTS. The green glow sits between 60 and 120 miles up. The rare red, even higher.", 'in')
# 21
p = 540/418000; L_ = at(f'<g transform="scale({1/109:.5f}) translate(-54.5 36)">{iss()}</g>', 0, 0, 1)
chart(21, 'SPACE STATION', '260 MILES / 420 KM', 418000, L_, 330, "Twenty one. The International Space Station, about 260 miles up. Someone has been living up here, without a break, since the year 2000.", extra=lambda p: aur(p, 620, 1000)+put(mountain(8848.86, 9500), 860, p)+t(820, G-8848*p-26, 28, 'EVEREST', A), x=1180, sub='ICON ENLARGED, HEIGHTS TO SCALE', H=520, old=[(107960, x15(), 90, 'X-15', 1400)])
r_ = 200; b = earth(960, 480, r_)+f'<circle cx="960" cy="480" r="{r_*(RE+418e3)/RE:.1f}" fill="none" stroke="{Y}" stroke-width="4" stroke-dasharray="10 10"/>'+C(960+r_*1.066*.7071, 480-r_*1.066*.7071, 11, W)+t(1230, 440, 130, '90 MINUTES', Y, 'start')+t(1230, 500, 54, 'PER LAP', A, 'start')+t(690, 440, 90, '17,500 MPH', W, 'end')
add(b, tit('CLOSER THAN IT FEELS', 'ORBIT HEIGHT TO SCALE'), r_/RE, "It laps the planet every ninety MINUTES. But look how close that really is. It's barely skimming the surface.", vert=False, gr=False)
# 22
chart(22, 'POLARIS DAWN', '870 MILES / 1,400 KM', 1400700, dragon(), 230, "Twenty two. In 2024, four private astronauts on Polaris DAWN went more than three times higher. 870 miles.", old=[(418000, L_, 130, 'SPACE STATION', 1320), (107960, x15(), 60, '', 1480)], sub='SEPTEMBER 2024. ICONS ENLARGED', x=1120, extra=lambda p: L(f'M700 {G-8848*p:.1f}H940', Y, 2)+t(820, G-36, 30, 'EVEREST IS THIS THICK', Y)+L(f'M820 {G-30}V{G-9}', Y, 3))
r_ = 200; b = earth(960, 490, r_)+f'<ellipse cx="{960+r_*(1400.7-196)/2/6371:.1f}" cy="490" rx="{r_*(12742+1400.7+196)/2/6371:.1f}" ry="{r_*1.117:.1f}" fill="none" stroke="{Y}" stroke-width="4" stroke-dasharray="10 10"/>'+C(960+r_*(1+1400.7/6371), 490, 11, W)+t(1290, 480, 90, '870 MI', Y, 'start')+t(680, 470, 90, '50+ YEARS', W, 'end')+t(680, 525, 48, 'SINCE ANYONE WENT THIS FAR', A, 'end')
add(b, tit('FARTHEST SINCE APOLLO', 'ORBIT TO SCALE'), r_/RE, "At that moment, no human had been this far from home since APOLLO. More than fifty years.", vert=False, gr=False)
# 23, 24, 25: sideways
def side(things, q, x0=280, y=500, lab=True):
    b = earth(x0, y, RE*q)
    return b
def dist(n, name, fig, h, icon, k, vo, q, sub='SIZE OF EARTH AND DISTANCE TO SCALE', x0=330, old=()):
    y = 610; sx = x0+RE*q; b = earth(x0, y, RE*q)
    for hh, ic, kk, lb in old: b += at(ic, sx+hh*q, y, kk)+t(sx+hh*q, y+kk*.25+46, 34, lb, A)
    X = sx+h*q; b += L(f'M{sx:.0f} {y+150}H{X:.0f}M{sx:.0f} {y+135}v30M{X:.0f} {y+135}v30', Y, 5)+t((sx+X)/2, y+130, 60, fig.split(' / ')[0], Y)+L(f'M{sx+6:.0f} {y}H{X-k*.55:.0f}', Y, 3, 'stroke-dasharray="4 14"')+at(icon, X, y, k)
    add(b, head(n, name, fig, sub), q, vo, vert=False, gr=False)
q = 1180/(RE+20200e3)*.76
dist(23, 'GPS SATELLITES', '12,550 MILES / 20,200 KM', 20200e3, sat(), 210, "Twenty three. Your phone hears from these every DAY. GPS satellites, 12,550 miles away.", q, x0=400, old=())
ph = R(-.25, -.5, .5, 1, '#101a28', .06, f'stroke="{W}" stroke-width=".015"')+R(-.22, -.44, .44, .86, '#1b5fa8', .02)+L('M.08 .32V.02Q.08 -.1 -.03 -.1H-.1', W, .06)+P('M-.19 -.1L-.06 -.2V0Z', W)
b = at(ph, 620, 500, 520)+''.join(at(sat(), x, y, 190, r)+L(f'M{x-60} {y+50}L780 {440+i*40}', A, 4, 'stroke-dasharray="4 16"') for i, (x, y, r) in enumerate(((1180, 200, 15), (1480, 330, -10), (1300, 520, 8), (1560, 680, 20))))
add(b, '', .01, "They cross all that distance to tell you that you should have turned LEFT.", vert=False, flat=True)
S[-1]['svg'] = S[-1]['svg'].replace('FT<', 'FT<')
q = 1180/(RE+35786e3)*.95
dist(24, 'GEOSTATIONARY ORBIT', '22,236 MILES / 35,786 KM', 35786e3, sat(dish=True), 200, "Twenty four. 22,236 miles. At this exact height, one lap takes exactly one DAY.", q, x0=360, old=[(20200e3, sat(), 90, 'GPS')])
sx = 960; R_ = 330; rr = R_*RE/(RE+35786e3); a1, a2 = -.9, -.25
b = f'<circle cx="960" cy="480" r="{R_*.93:.0f}" fill="none" stroke="{Y}" stroke-width="4" stroke-dasharray="10 12"/>'+earth(960, 480, rr*.93)+''.join(L(f'M{960+rr*.95*math.cos(a):.0f} {480+rr*.95*math.sin(a):.0f}L{960+R_*.84*math.cos(a):.0f} {480+R_*.84*math.sin(a):.0f}', W, 4, 'stroke-dasharray="4 14"')+at(sat(dish=True), 960+R_*.93*math.cos(a), 480+R_*.93*math.sin(a), 120, math.degrees(a)-90) for a in (-.5,))+t(1330, 480, 76, 'SAME SPOT, ALL DAY', Y, 'start').replace('76', '66')+t(600, 470, 66, 'NEARLY 3 EARTHS UP', W, 'end')
add(b, tit('IT NEVER SEEMS TO MOVE', 'SEEN FROM ABOVE THE POLE, TO SCALE'), R_*.93/(RE+35786e3), "So from the ground, the satellite hangs perfectly STILL. That's why your neighbor's TV dish never has to turn.", vert=False, gr=False)
# 25
q = 1220/DM; y = 590; x0 = 330
b = earth(x0, y, RE*q)+moon(x0+DM*q, y, RM*q)+L(f'M{x0} {y+90}H{x0+DM*q:.0f}M{x0} {y+75}v30M{x0+DM*q:.0f} {y+75}v30', Y, 5)+t(x0+DM*q/2, y+70, 60, '238,855 MILES', Y)+t(x0+DM*q, y-40, 44, 'MOON')+t(x0, y-50, 44, 'EARTH')+C(x0+RE*q+35786e3*q, y, 5, W)+t(x0+(RE+35786e3)*q+10, y-22, 30, 'TV SATELLITES', A)
add(b, head(25, 'THE MOON', '238,855 MILES / 384,400 KM', 'AVERAGE DISTANCE. ALL TO SCALE'), q, "And twenty five. The MOON. On average, almost 239,000 miles. Everything we've passed so far fits in that tiny gap on the left.", vert=False, gr=False)
b = ''.join(earth(x0+2*RE*q*(i+.0), 500, RE*q*.98) for i in range(30))+moon(x0+DM*q, 500, RM*q)+t(960, 400, 130, '30 EARTHS', Y)+t(960, 600, 60, 'SIDE BY SIDE, AND YOU ARE THERE')
add(b, tit('HOW FAR IS THAT?', 'TO SCALE'), q, "You could line up about THIRTY Earths between here and there.", vert=False, gr=False)
q2 = 1180/406771e3; x0 = 300; xm = x0+(406771e3)*q2-9000e3*q2; 
b = earth(x0, 540, RE*q2)+moon(x0+(406771e3-8000e3)*q2, 540, RM*q2)+L(f'M{x0+20} 530Q900 330 {x0+406771e3*q2:.0f} 505Q{x0+406771e3*q2+22:.0f} 540 {x0+406771e3*q2:.0f} 575Q900 720 {x0+20} 552', Y, 4, 'stroke-dasharray="6 14"')+at(orion(), 1390, 330, 260)+L('M1440 390L1482 500', A, 3)+t(900, 560, 130, '252,756 MILES', Y)
add(b, tit('ARTEMIS II, APRIL 2026', 'PATH SIMPLIFIED, CAPSULE ENLARGED'), q2, "And in April 2026, four people on Artemis Two flew around the back of it. 252,756 miles from home. Farther than any human has EVER been.", vert=False, gr=False)
# ---- finale
b = put(mountain(8848.86, 9500), 1130, .05)+t(130, 420, 76, 'JUMP TO ARTEMIS II, SHRUNK TO ONE EVEREST', W, 'start').replace('76', '60')+t(130, 560, 150, 'YOUR JUMP:', Y, 'start')+t(130, 640, 76, '10 MICRONS', W, 'start')
add(b, tit('REMEMBER YOUR JUMP?', '18 INCHES'), .05, "Now, remember your 18 INCHES? Shrink that whole journey down to the height of Everest, and your jump would be thinner than a human hair.", vert=False)
ic = [(jumper(Y), 90), (redwood(), 1.25), (burj(), .2), (jet(), 190), (vulture(), 150), (heli(), 160), (concorde(), 210), (paper(), 160), (diver(), 150), (balloon(), 150), (x15(), 190), (L_, 200), (dragon(), 140), (sat(), 170), (f'<g>{moon(0, 0, 1)}</g>', 50)]
b = ''
for i, (s, k) in enumerate(ic):
    c, rr = i % 5, i//5; yb = 380+rr*175; b += at(s, 300+c*330, yb+(60 if i < 3 else -75 if i == 9 else 0), k)
add(b, t(960, 160, 100, 'WHERE WOULD YOU GET OFF?')+t(960, 215, 40, 'NOT TO SCALE THIS TIME', A), .01, "So. If this elevator could stop at just ONE floor, which one would you pick?", vert=False, flat=True, gr=True)
if __name__ == '__main__':
    json.dump({'format': 'long', 'style': 'clean', 'accent': '#8dc7f7', 'voice': 'am_michael', 'speed': 1.0, 'scenes': S}, open(os.path.join(HERE, 'long.json'), 'w'), ensure_ascii=False)
    print(len(S), 'scenes', sum(len(s['vo'].split()) for s in S), 'words')
