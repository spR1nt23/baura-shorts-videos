#!/usr/bin/env python3
"""Scale Atlas 2027-01-02 shorts. short1: all the gold ever mined, as cubes (19.32 t/m3). short2: longest lives, time to scale."""
import json, math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); G = 1240; FT = .3048
from icons import person, redwood, W, A, Y, NV, P, L, C, E, R, DEFS
from icons import at
RD = '#ff7a6b'; S1, S2 = [], []
def t(x, y, s, txt, f=W, a='middle'): return f'<text x="{x:.0f}" y="{y:.0f}" font-family="Bebas Neue" font-size="{s}" fill="{f}" text-anchor="{a}" letter-spacing="1" stroke="{NV}" stroke-width="{max(6, s*.1):.0f}" paint-order="stroke" stroke-linejoin="round">{txt}</text>'
def page(title, sub, note, body, rul='', bg=('#134a86', '#0b2545'), seed=1, ts=112, ground=True):
    r = random.Random(seed); st = ''.join(C(round(r.uniform(0, 1080)), round(r.uniform(0, 1230)), r.choice([1.5, 2, 2.6]), '#fff', f'opacity="{r.uniform(.15,.45):.2f}"') for _ in range(60))
    gr = R(0, G, 1080, 680, '#04142e')+L(f'M0 {G}H1080', A, 5) if ground else R(0, 1290, 1080, 630, '#04142e', 0, 'opacity=".6"')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920"><defs>{DEFS}<radialGradient id="bg" cx=".5" cy=".38" r=".75"><stop offset="0" stop-color="{bg[0]}"/><stop offset="1" stop-color="{bg[1]}"/></radialGradient>'
            '<linearGradient id="gf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset=".5" stop-color="#f3b62f"/><stop offset="1" stop-color="#d9951a"/></linearGradient></defs>'
            f'<rect width="1080" height="1920" fill="url(#bg)"/>{st}{gr}{body}'+t(540, 235, ts, title)+t(540, 310, 58, sub, A)+(t(540, 360, 36, note) if note else '')+rul+'</svg>')
def ruler(px, step, lab, x0=100, x1=980, y=1640):
    o = L(f'M{x0} {y}H{x1}', A, 5); i = 0
    while x0+i*px*step/2 <= x1+1:
        x = x0+i*px*step/2; o += L(f'M{x:.1f} {y}v{26 if i%2==0 else 14}', A, 4)
        if i % 2 == 0 and x < 950: o += t(x, y+68, 36, '0' if i == 0 else lab(i//2*step))
        i += 1
    return o
def add(l, svg, vo, move='in'): l.append({'svg': svg, 'vo': vo, 'move': move})
def dimv(x, h, txt, y=G, s=72, a='end'): return L(f'M{x:.0f} {y}V{y-h:.0f}M{x-13:.0f} {y}h26M{x-13:.0f} {y-h:.0f}h26', Y, 6)+(t(x+(-22 if a == 'end' else 22), y-h/2+s*.35, s, txt, Y, a) if txt else '')
def put(s, x, p, y=G): return f'<g transform="translate({x:.1f} {y:.1f}) scale({p:.5f})">{s}</g>'
# ================= short 1: gold
RHO = 19.32; side = lambda tonnes: (tonnes/RHO)**(1/3)
OZ = 31.1034768e-6; PRICE = 3700
g = dict(mil=side(1e6/PRICE*OZ), ton=side(1), knox=side(147341858*OZ), bank=side(38666), jew=side(97645), all=side(219891), res=side(54770), me=side(219891/8.3e9))
if __name__ == '__main__': print({k: (round(v, 4), 'm', round(v/FT, 2), 'ft') for k, v in g.items()}, 'ton worth', 1/OZ*PRICE/1e6, 'share $', 219891/8.3e9/OZ*PRICE)
def cube(x, s, y=G, d=.3):
    """front face side s px at left x, with a shallow top and side for depth"""
    q = s*d; return P(f'M{x} {y-s}l{q} {-q*.6}h{s}l{-q} {q*.6}Z', '#fff0b8')+P(f'M{x+s} {y-s}l{q} {-q*.6}v{s}l{-q} {q*.6}Z', '#b87512')+f'<rect x="{x:.1f}" y="{y-s:.1f}" width="{s:.1f}" height="{s:.1f}" fill="url(#gf)"/>'+(L(f'M{x+s*.08} {y-s*.9}H{x+s*.55}', '#fff8dc', s*.025, 'opacity=".8"') if s > 40 else '')
def liberty(p, x):  # 93 m: 47 m base+pedestal, 46 m statue
    c, d = '#7fb8a4', '#5b9481'
    o = P('M-14 0V-6H14V0ZM-11 -6L-10 -20H10L11 -6Z', '#8d99a8')+P('M-9 -20L-7.6 -44H7.6L9 -20Z', '#b3bdc9')+P('M-8.6 -44H8.6V-47H-8.6Z', '#8d99a8')+P('M-5 -24H5V-27H-5ZM-4.6 -36H4.6V-39H-4.6Z', '#8d99a8')
    o += P('M-5 -47L-4.2 -66Q-4.4 -74 -1.8 -76.5H2.2Q4.6 -74 4.4 -66L5 -47Z', c)+L('M-2 -48L-1 -72M1.5 -48L1 -70M3.4 -48L2.6 -64', d, .7)+L('M2.8 -74.5L5.6 -82L5.2 -89', c, 2.3)+P('M3.8 -89H6.8L6.2 -90.4H4.4Z', d)+P('M5.3 -93Q7 -91.4 5.3 -90.2Q3.7 -91.4 5.3 -93Z', Y)+C(0, -79, 2.2, c)+L('M-2.2 -80.4L-3.8 -82.4M-1.2 -81L-2 -83.6M0 -81.2V-84M1.2 -81L2 -83.6M2.2 -80.4L3.8 -82.4', c, .6)+P('M-5.6 -70L-2.6 -71L-1.8 -64L-4.8 -63.4Z', d)
    return put(o, x, p)
def gbar(x, y, k): return at(P('M-.5 .18L-.4 -.14H.3L.42 .18Z', 'url(#gf)')+P('M-.4 -.14L-.3 -.24H.4L.3 -.14Z', '#fff0b8')+P('M.3 -.14L.4 -.24L.5 .06L.42 .18Z', '#b87512'), x, y, k)
FTL = lambda n: f'{n:g} FT'; INL = lambda n: f'{n:g} IN'
BL = L('M100 1640H980', A, 5)+''.join(L(f'M{100+i*88} 1640v{26 if i%2==0 else 14}', A, 4) for i in range(11))
b = ''.join(gbar(540+(j-(5-i)/2)*152, G-28-i*65, 155) for i in range(6) for j in range(6-i))
add(S1, page('ALL THE GOLD', 'EVER MINED. HOW BIG A PILE?', '', b+t(540, 660, 300, '?', Y), BL, ts=150), 'How big is ALL the gold ever mined?')
p = 420/(g['mil']*100)*1; cm = lambda v: v*p
p = 38.; s = g['mil']*100*p; r_ = 7.4/2*p
ball = C(0, 0, r_, W)+f'<g fill="none" stroke="#d8433b" stroke-width="7" stroke-dasharray="5 13"><path d="M{-r_*.62} {-r_*.76}Q{-r_*.1} 0 {-r_*.62} {r_*.76}"/><path d="M{r_*.62} {-r_*.76}Q{r_*.1} 0 {r_*.62} {r_*.76}"/></g>'+C(0, 0, r_, 'url(#lm)')
add(S1, page('$1 MILLION', 'IN SOLID GOLD', 'AT ABOUT $3,700 AN OUNCE, DECEMBER 2026', cube(150, s)+f'<g transform="translate(790 {G-r_:.0f})">{ball}</g>'+t(300, G-s-90, 84, '3 INCHES', Y)+t(790, G-2*r_-40, 64, 'BASEBALL'), ruler(p*2.54, 5, INL)), "A million dollars' worth? Barely bigger than a BASEBALL.")
p = 430; s = g['ton']*p
add(S1, page('ONE METRIC TON', 'WORTH ABOUT $119 MILLION', '', cube(190, s)+put(person(), 640, p)+dimv(160, s, '', G)+t(270, G-s-90, 84, '15 INCHES', Y)+t(770, G-1.75*p-26, 56, 'YOU'), ruler(p*FT, 1, FTL)), "A whole TON? It wouldn't even reach your knee.")
p = 68; s = g['knox']*p
house = R(.0, -5, 8, 5, '#c9d3de')+P('M-.5 -5L4 -7.6L8.5 -5Z', '#8d5a4a')+R(3.4, -2.1, 1.1, 2.1, '#5b3a2a')+''.join(R(x, y, 1.2, 1.2, Y, .06) for x in (.9, 5.9) for y in (-4.3, -1.9))+R(3.35, -4.3, 1.2, 1.2, Y, .06)
p = 52; s = g['knox']*p
add(S1, page('FORT KNOX', 'ABOUT 4,580 METRIC TONS', '', cube(70, s)+put(person(), 480, p)+put(house, 585, p)+t(250, G-s-90, 96, '20 FEET', Y)+t(792, G-8*p-20, 56, '2-STORY HOUSE'), ruler(p*FT, 10, FTL)), 'FORT KNOX? All of it? One small house.')
def lib(p, k, title, sub, fig, vo, note='', extra=''):
    s = g[k]*p; xr = 790
    add(S1, page(title, sub, note, cube(130, s)+liberty(p, xr)+t(130+s*.65, G-s*1.18-30, 96, fig, Y)+put(person(), 130+s*1.35+18, p)+extra, ruler(p*FT, 50, FTL)), vo)
p = 8.6
lib(p, 'bank', 'CENTRAL BANKS', 'NATIONAL GOLD RESERVES, WORLDWIDE', '41 FT', 'Every central BANK on Earth? 41 feet.', 'ABOUT 38,700 METRIC TONS')
lib(p, 'jew', 'ALL THE JEWELRY', 'EVERY RING, CHAIN AND CROWN', '56 FT', 'Every ring and CHAIN? 56.', 'ABOUT 97,600 METRIC TONS')
s = g['all']*p
lib(p, 'all', 'ALL OF IT', '219,891 METRIC TONS', '74 FT', "And ALL of it, ever? 74 feet. It wouldn't even top Lady Liberty's PEDESTAL.", 'WORLD GOLD COUNCIL, END OF 2025', L(f'M{130+s*1.3:.0f} {G-s:.0f}H960', Y, 4, 'stroke-dasharray="6 14"'))
p = 14; s, s2 = g['all']*p, g['res']*p
add(S1, page('STILL IN THE GROUND', 'KNOWN RESERVES: 46 FT', 'WHAT MINERS COULD PROFITABLY DIG TODAY', cube(90, s)+cube(590, s2)+t(260, G-s-110, 72, 'MINED', W)+t(720, G-s2-90, 72, 'LEFT', Y)+put(person(), 900, p), ruler(p*FT, 40, FTL)), "Known reserves still in the ground? Just THIS.")
def cut(cx, cy, r):
    return C(cx, cy, r, '#2467b3')+C(cx, cy, r*.985, '#a4472c')+C(cx, cy, r*.75, '#c9632f')+C(cx, cy, r*.546, '#f0a035')+C(cx, cy, r*.191, '#ffe9a6')
add(S1, page("EARTH'S CORE", 'THE REAL TREASURE', 'GOLD AND OTHER PRECIOUS METALS, ROUGH ESTIMATE', cut(540, 790, 380)+t(540, 825, 130, '13 FT DEEP', W)+t(540, 1240, 72, 'OVER THE ENTIRE PLANET', Y), ruler(380/3959, 2000, lambda n: f'{n:,} MI', 100, 980), ground=False), "But Earth's CORE may hold enough precious metal to bury the whole planet, 13 feet deep.")
p = 150; s = g['me']*100*p; d_ = 1.6*p
die = R(0, -d_, d_, d_, W, 30)+''.join(C(round(d_*a), round(-d_*b), 20, NV) for a, b in ((.25, .25), (.75, .25), (.5, .5), (.25, .75), (.75, .75)))
add(S1, page('YOUR FAIR SHARE', 'ALL OF IT, SPLIT 8.3 BILLION WAYS', 'ABOUT 26 GRAMS, WORTH AROUND $3,150', cube(230, s)+f'<g transform="translate(640 {G})">{die}</g>'+t(330, G-s-80, 80, '0.4 INCH', Y)+t(640+d_/2, G-d_-34, 64, 'DIE'), ruler(p*2.54, 1, INL)), 'And your fair SHARE? Smaller than a die. So, would you keep it, or SELL it?')
# ================= short 2: lifespans. px per year
def tort(k=1):
    sh = '#7a6a45'; sk = '#a59a72'
    return P('M-.34 -.12L-.38 0H-.24L-.2 -.12ZM.14 -.12L.16 0H.3L.28 -.12Z', sk)+P('M-.42 -.12Q-.4 -.5 0 -.52Q.34 -.5 .36 -.12Z', sh)+L('M-.2 -.47L-.26 -.14M0 -.52V-.14M.18 -.47L.24 -.14M-.38 -.3H.34', '#55492d', .016)+P('M.3 -.18Q.42 -.2 .42 -.36Q.44 -.46 .54 -.44Q.62 -.42 .6 -.34Q.54 -.3 .5 -.3Q.5 -.12 .34 -.1Z', sk)+C(.545, -.385, .014, '#111')+P('M-.42 -.16L-.5 -.1L-.4 -.1Z', sk)
def shark():
    g_, d = '#7f8c99', '#5d6a77'
    return P('M-.34 -.02L-.5 -.17Q-.46 -.05 -.45 .0L-.5 .12Q-.4 .07 -.34 .03Z', d)+P('M-.36 -.02Q-.15 -.12 .15 -.12Q.4 -.11 .5 -.01Q.46 .06 .32 .09Q.0 .13 -.36 .025Z', g_)+P('M.3 .09Q.0 .13 -.36 .025Q0 .06 .47 .035Q.4 .08 .3 .09Z', '#b6c0ca')+P('M-.02 -.115L-.07 -.17L-.1 -.1ZM-.24 -.07L-.29 -.11L-.3 -.05Z', d)+P('M.2 .08L.1 .19L.1 .09Z', d)+C(.4, -.045, .012, '#dff3d0')+L('M.25 -.05V.03M.22 -.05V.03M.19 -.05V.03', d, .007)+L('M.46 .035L.38 .05', d, .008)
def whale():
    b = '#3a4452'
    return P('M-.36 0L-.5 -.13Q-.52 -.02 -.44 .02L-.5 .08L-.34 .05Z', b)+P('M-.38 .0Q-.2 -.15 .1 -.16Q.2 -.16 .28 -.13Q.4 -.16 .5 .02Q.46 .14 .2 .15Q-.1 .16 -.38 .05Z', b)+P('M.49 .03Q.4 .14 .2 .15Q.28 .1 .33 .05Q.42 .07 .49 .03Z', W)+L('M.49 .02Q.38 -.02 .32 .07L.26 .02', '#6d7a8a', .01)+P('M.14 .12Q.06 .2 .0 .22Q.02 .14 .06 .1Z', '#2a323d')+C(.255, .035, .01, W)
def clam(): return P('M0 .32Q-.5 .3 -.5 -.0Q-.42 -.3 -.05 -.36Q.05 -.4 .12 -.34Q.48 -.22 .5 .04Q.44 .32 0 .32Z', '#6a4a35')+''.join(L(f'M{-.5*k} {0+.06*(1-k)}Q{-.45*k} {.3*k+.0} 0 {.32*k}Q{.45*k} {.3*k} {.5*k} {.04}', '#a98560', .012) for k in (.9, .78, .66, .54, .42, .3))+L('M-.05 -.36Q.05 -.4 .12 -.34', '#d9b98e', .03)
def pine():
    return P('M-.1 0Q-.02 -.3 -.16 -.5Q-.3 -.64 -.38 -.62Q-.26 -.7 -.12 -.62Q-.1 -.85 -.2 -1Q-.02 -.9 .02 -.66Q.12 -.86 .3 -.9Q.16 -.74 .12 -.52Q.06 -.3 .16 0Z', '#b98f63')+L('M-.03 -.02Q.04 -.3 -.06 -.55M.07 -.02Q.02 -.3 .06 -.6', '#7f5a38', .016)+''.join(E(x, y, a, a*.6, c) for x, y, a, c in ((-.38, -.66, .15, '#3b8d5d'), (-.24, -1.0, .16, '#2f7a4f'), (.32, -.94, .18, '#3b8d5d'), (.06, -.86, .12, '#27693f'), (-.1, -.78, .1, '#3b8d5d')))
def sponge():
    r = random.Random(3); return P('M-.1 -.24Q-.17 -.6 -.09 -.95Q0 -1.02 .09 -.95Q.17 -.6 .1 -.24Q0 -.18 -.1 -.24Z', '#e8dcc0')+''.join(E(round(r.uniform(-.1, .1), 3), round(r.uniform(-.92, -.28), 3), .014, .02, '#a9946a') for _ in range(44))+L('M0 0V-1.06', '#ffffff', .016)
def you(): return f'<g transform="translate(-.17 0) scale(.571)">{person()}</g>'
def bar(y, yrs, px, name, c, val=None, h=86):
    w = yrs*px; return R(90, y, max(w, 2), h, c, min(10, w/3))+(t(112, y+h*.7, h*.6, name, NV, 'start').replace(f'stroke="{NV}"', 'stroke="none"') if w > len(name)*h*.27+30 else t(90+w+16, y+h*.7, h*.6, name, W, 'start'))+(t(90+w+16, y+h*.72, h*.72, val, Y, 'start') if val and w > len(name)*h*.27+30 else '')
YR = lambda n: f'{n:,} YR'
ITEMS = [('HUMAN', 122), ('JONATHAN', 194), ('BOWHEAD', 211), ('SHARK', 392), ('MING', 507)]
def life(k, title, sub, icon, size, iy, vo, note='', px=1.45, ex=''):
    b = at(icon, 540, iy, size)+ex
    for i, (n, v) in enumerate(ITEMS[:k+1]): b += bar(830+i*80, v, px, n, Y if i == k else '#5b86bd', f'{v}', 66)
    add(S2, page(title, sub, note, b, ruler(px, 200, YR, 90, 980), ground=False), vo)
B = ('#0f4a72', '#061a33')
b = at(shark(), 540, 640, 860)+bar(900, 250, 1.9, 'USA', '#5b86bd', '250', 100)+bar(1030, 392, 1.9, 'THIS SHARK', Y, '392', 100)
add(S2, page('OLDER THAN THE USA', 'A LIVING THING, NOT A COUNTRY', 'AGE ESTIMATE: 392 YEARS, GIVE OR TAKE 120', b, ruler(1.9, 100, YR, 90, 980), bg=B, ground=False, ts=118), 'This SHARK was older than the United States.')
life(0, 'OLDEST HUMAN', 'JEANNE CALMENT, FRANCE', you(), 350, 785, 'The oldest HUMAN ever? 122.', '1875 TO 1997')
life(1, 'JONATHAN', 'OLDEST KNOWN LAND ANIMAL', tort(), 540, 760, 'JONATHAN the tortoise? About 194. And still alive.', 'HATCHED AROUND 1832. ST HELENA')
life(2, 'BOWHEAD WHALE', 'OLDEST KNOWN MAMMAL', whale(), 800, 620, 'A BOWHEAD whale made it to around 211.', 'ESTIMATE: 177 TO 245 YEARS')
life(3, 'GREENLAND SHARK', 'OLDEST KNOWN VERTEBRATE', shark(), 860, 620, 'Our shark? Nearly FOUR hundred.', 'ESTIMATE: 272 TO 512 YEARS')
life(4, 'MING THE CLAM', 'BORN IN 1499', clam(), 420, 620, 'And MING the clam hit 507. Scientists only found out by killing it.', 'AGE COUNTED FROM SHELL RINGS')
px = .155
b = at(pine(), 540, 830, 420)+bar(870, 4800, px, 'BRISTLECONE PINE', Y, '4,800+', 90)+bar(980, 4585, px, 'GREAT PYRAMID', '#5b86bd', '4,585', 90)+bar(1090, 507, px, 'MING', '#5b86bd', None, 90)
add(S2, page('NOW ZOOM OUT', 'METHUSELAH, CALIFORNIA', '', b, ruler(px, 1000, YR, 90, 980), ground=False), 'Now zoom OUT. This pine tree is older than the Great PYRAMID.')
px = .068
b = at(sponge(), 540, 850, 440)+bar(880, 11000, px, 'GLASS SPONGE', Y, None, 100)+bar(1000, 4800, px, 'PINE', '#5b86bd', '4,800+', 80)+bar(1100, 507, px, 'MING', '#5b86bd', None, 80)
add(S2, page('11,000 YEARS', 'A DEEP-SEA GLASS SPONGE', 'ESTIMATED FROM ITS SKELETON', b, ruler(px, 4000, YR, 90, 980), bg=B, ground=False), 'And the winner is a SPONGE. About ELEVEN thousand years.')
def mammoth():
    c, d = '#7a5235', '#5a3a24'
    return P('M-.3 0V-.3H-.16V0ZM.0 0V-.3H.14V0Z', d)+P('M-.44 0V-.34Q-.5 -.52 -.34 -.6Q-.1 -.68 .06 -.78Q.1 -.97 .25 -.97Q.4 -.96 .43 -.76L.42 -.5Q.3 -.34 .28 -.3V0H.14V-.22Q-.1 -.14 -.3 -.22V0Z', c)+L('M.38 -.62Q.47 -.4 .42 -.2Q.4 -.06 .5 -.07', c, .1)+L('M.3 -.52Q.36 -.24 .56 -.24Q.68 -.28 .64 -.42', W, .035)+E(.17, -.66, .06, .1, d)+C(.31, -.72, .014, '#111')+L('M-.45 -.46Q-.52 -.36 -.48 -.24', d, .03)+''.join(L(f'M{-.36+i*.06:.2f} -.24V{-.13-.02*(i%2):.2f}', d, .03) for i in range(9))
add(S2, page('WHEN IT STARTED', 'MAMMOTHS STILL WALKED THE EARTH', 'DRAWINGS NOT TO SCALE', at(mammoth(), 370, G-2, 640)+at(sponge(), 880, G-2, 560), BL, bg=B), 'When it began growing, MAMMOTHS still walked the Earth.')
b = ''.join(bar(480+i*118, v, px, n, c, f'{v:,}', 84) for i, (n, v, c) in enumerate((('GLASS SPONGE', 11000, Y), ('PINE', 4800, A), ('MING', 507, A), ('SHARK', 392, A), ('OLDEST HUMAN', 122, A), ('YOU, AT 80', 80, RD))))
add(S2, page('AND YOU?', 'ALL TO SCALE', '', b.replace('11,000</text>', '</text>'), ruler(px, 4000, YR, 90, 980), ground=False, ts=140), 'And you? That little RED line. So, how long would YOU want to live?')
if __name__ == '__main__':
    for n, s in (('short1', S1), ('short2', S2)):
        json.dump({'format': 'short', 'style': 'clean', 'accent': '#8dc7f7', 'voice': 'am_michael', 'speed': 1.0, 'scenes': s}, open(os.path.join(HERE, n+'.json'), 'w'), ensure_ascii=False)
        print(n, len(s), sum(len(x['vo'].split()) for x in s), 'words')
