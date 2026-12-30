#!/usr/bin/env python3
"""Scale Atlas 2026-12-31 shorts. short1: distance you moved in 2026 (computed). short2: 26 hours of New Year (real coastlines).
Geo data: Natural Earth geojson (ne10, c110, st50) in $GEO."""
import json, math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '2026-12-30'))
from machines import person
GEO = os.environ.get('GEO', '/home/user/work/scaleatlas'); G = 1240; MI = 1.609344
W, A, Y, B, RD, NV = '#eef4ed', '#8dc7f7', '#ffd166', '#5b86bd', '#ff7a6b', '#0b2545'
def t(x, y, s, txt, fill=W, anchor='middle', ex=''): return f'<text x="{x:.0f}" y="{y:.0f}" font-family="Bebas Neue" font-size="{s}" fill="{fill}" text-anchor="{anchor}" letter-spacing="1" {ex}>{txt}</text>'
def ot(x, y, s, txt, fill=W, anchor='middle'): return t(x, y, s, txt, fill, anchor, f'stroke="{NV}" stroke-width="10" paint-order="stroke" stroke-linejoin="round"')
def box(x, y, w, h, f, rx=0, ex=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{f}" {ex}/>'
def ci(x, y, r, f, ex=''): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {ex}/>'
def ln(d, c=Y, w=6, ex=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {ex}/>'
DASH = 'stroke-dasharray="4 18"'
def page(title, sub, note, body, rul='', bg=('#134a86', '#0b2545'), seed=1, ts=112):
    r = random.Random(seed)
    st = ''.join(f'<circle cx="{r.uniform(0,1080):.0f}" cy="{r.uniform(0,1240):.0f}" r="{r.choice([1.5,2,2.6])}" fill="#fff" opacity="{r.uniform(.2,.6):.2f}"/>' for _ in range(90))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920"><defs><radialGradient id="bg" cx=".5" cy=".38" r=".75"><stop offset="0" stop-color="{bg[0]}"/><stop offset="1" stop-color="{bg[1]}"/></radialGradient>'
            '<radialGradient id="gl"><stop offset="0" stop-color="#fff"/><stop offset=".25" stop-color="#ffd166" stop-opacity=".8"/><stop offset="1" stop-color="#ff9f6b" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="1080" height="1920" fill="url(#bg)"/>{st}<rect y="1500" width="1080" height="420" fill="#04142e" opacity=".55"/>'+t(540, 235, ts, title)+t(540, 310, 60, sub, A)+(t(540, 360, 36, note) if note else '')+body+rul+'</svg>')
def ruler(px, step, lab, x0=100, x1=980, y=1640):
    """px per unit; labelled every `step` units"""
    o = f'<path d="M{x0} {y}H{x1}" stroke="{A}" stroke-width="5"/>'; i = 0
    while x0+i*px*step/2 <= x1+1:
        x = x0+i*px*step/2; o += f'<path d="M{x:.1f} {y}v{26 if i%2==0 else 14}" stroke="{A}" stroke-width="4"/>'
        if i % 2 == 0 and x < 970: o += t(x, y+68, 36, '0' if i == 0 else lab(i//2*step))
        i += 1
    return o
SP = ('#0f2f5c', '#050d1c')
S1, S2 = [], []
def add(l, svg, vo, move='in'): l.append({'svg': svg, 'vo': vo, 'move': move})
def F(n): return json.load(open(os.path.join(GEO, n)))['features']
NE, C1, ST = F('ne10.geojson'), F('c110.geojson'), F('st50.geojson')
def rg(f): c = f['geometry']['coordinates']; return [p[0] for p in ([c] if f['geometry']['type'] == 'Polygon' else c)]
def ne(n): return [r for f in NE if f['properties']['ADMIN'] == n for r in rg(f)]
def hav(a, b):
    x, y, u, v = map(math.radians, (*a, *b)); return 2*6371.0088*math.asin(math.sqrt(math.sin((v-y)/2)**2+math.cos(y)*math.cos(v)*math.sin((u-x)/2)**2))
def poly(pts, fill, ex=''): return '<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f'Z" fill="{fill}" {ex}/>'
def local(lon0, lat0, ppk, cx=540, cy=820):
    """equirectangular around a point, px per km"""
    k = 111.195; c = math.cos(math.radians(lat0)); return lambda p: (cx+((p[0]-lon0+180) % 360-180)*k*c*ppk, cy-(p[1]-lat0)*k*ppk)

# ================= short 1 : miles
YS = 365.25*86400
D = {'foot': 4961*365.25*.762/1000/MI, 'spin': 40075.017*366.24/MI, 'orbit': 939.95e6/MI, 'voy': 17.0*YS/MI, 'gal': 828000/3600*YS/MI, 'cmb': 369.82*YS/MI, 'light': 299792.458*YS/MI}
MOON, NEP, AU = 384400/MI, 30.07*149.5979e6/MI, 149.5979e6/MI
if __name__ == '__main__': print({k: f'{v:,.0f}' for k, v in D.items()}, 'moon trips', D['spin']/MOON/2, 'nep', NEP, 'light/cmb', D['light']/D['cmb'])
B9 = lambda n: f'{n:g} BN'
# armchair on a globe
chair = (box(-150, -300, 60, 300, '#c8553d', 28)+box(-120, -150, 230, 110, '#e07a5f', 24)+box(-150, -210, 250, 60, '#c8553d', 30, 'opacity=".9"')+box(-120, -40, 24, 40, '#5a3a28')+box(80, -40, 24, 40, '#5a3a28')
    + f'<g fill="{W}"><circle cx="-52" cy="-345" r="42"/><path d="M-88 -290Q-88 -304 -70 -304H-36Q-16 -304 -14 -286L-6 -196H92Q116 -196 118 -172L122 -12Q122 2 106 2H92L82 -146H-62Q-88 -146 -88 -172Z"/></g>'
    + box(20, -262, 74, 50, '#1a2433', 6, 'transform="rotate(-12 57 -237)"')+box(26, -256, 62, 38, A, 4, 'transform="rotate(-12 57 -237)"'))
def earth(cx, cy, r, lon=-40, lat=15): return globe(cx, cy, r, lon, lat, lambda f, p: '#6fae5c')
def orth(cx, cy, r, lo, la):
    a0, b0 = math.radians(lo), math.radians(la)
    def f(p):
        a, b = math.radians(p[0])-a0, math.radians(p[1]); x = math.cos(b)*math.sin(a); y = math.cos(b0)*math.sin(b)-math.sin(b0)*math.cos(b)*math.cos(a); z = math.sin(b0)*math.sin(b)+math.cos(b0)*math.cos(b)*math.cos(a)
        if z < 0: q = math.hypot(x, y) or 1; x /= q; y /= q
        return cx+r*x, cy-r*y, z
    return f
SPLIT = {'Russia', 'Australia', 'Canada', 'United States of America', 'Brazil', 'Indonesia'}
def globe(cx, cy, r, lo, la, col, sea='#2a6aa8'):
    f = orth(cx, cy, r, lo, la); o = ci(cx, cy, r+10, A, 'opacity=".35"')+ci(cx, cy, r, sea)
    items = [(x, x['properties']['ADMIN'], None) for x in C1 if x['properties']['ADMIN'] not in SPLIT]+[(x, x['properties']['admin'], x['properties']['name']) for x in ST if x['properties']['admin'] in SPLIT]
    for x, c, s in items:
        for q in rg(x):
            q = [f(p) for i, p in enumerate(q) if s is None or i % 2 == 0 or len(q) < 400]
            if len(q) > 2 and any(p[2] > 0 for p in q): k = col(c, s); o += poly([p[:2] for p in q], k, f'stroke="{k}" stroke-width="1"' if s else f'stroke="{NV}" stroke-width="1.2"')
    return o
def arrow(x0, y, x1, c=Y, w=14): return ln(f'M{x0:.0f} {y}H{x1:.0f}M{x1-34:.0f} {y-30}L{x1:.0f} {y}L{x1-34:.0f} {y+30}', c, w)
speed = ''.join(ln(f'M{x} {y}h{l}', A, 9, 'opacity=".7"') for x, y, l in ((60, 520, 190), (110, 600, 150), (40, 690, 220), (80, 790, 170)))
add(S1, page('BILLIONS OF MILES', 'YOU, IN 2026', '', earth(540, 1640, 640)+speed+f'<g transform="translate(560 1012) scale(1.45)">{chair}</g>', ruler(640/3959, 1000, lambda n: f'{n:,} MI'), ts=130, bg=SP), 'You traveled BILLIONS of miles this year. Mostly sitting down.')
# US map, foot
la0 = math.radians(38); ny, sl = (-74.006, 40.713), (-90.199, 38.627); us = D['foot']; ppm = .56
fus = local(-83, 38.6, ppm/MI, 560, 800)
def usmap(): return ''.join(poly([fus(p) for p in r], '#2f5f97', f'stroke="{B}" stroke-width="2"') for f in ST if f['properties']['admin'] == 'United States of America' and f['properties']['name'] not in ('Alaska', 'Hawaii') for r in rg(f))
a, b = fus(ny), fus(sl)
if __name__ == '__main__': print('NY-StL', hav(ny, sl)/MI, 'map px/mi', math.dist(a, b)/(hav(ny, sl)/MI), ppm)
foot = ''.join(f'<g transform="translate({b[0]+(a[0]-b[0])*u:.0f} {b[1]+(a[1]-b[1])*u-(16 if i%2 else -16):.0f}) rotate(78)"><ellipse rx="9" ry="17" fill="{Y}"/><ellipse cy="26" rx="7" ry="8" fill="{Y}"/></g>' for i, u in enumerate([.07+.078*k for k in range(12)]))
add(S1, page('ON FOOT', '860 MILES', '4,961 STEPS A DAY, 2.5 FEET EACH', '<clipPath id="u"><rect x="0" y="410" width="1080" height="830"/></clipPath><g clip-path="url(#u)">'+usmap()+'</g>'+foot+ci(*a, 16, RD)+ci(*b, 16, RD)+ot(a[0]-10, a[1]-46, 62, 'NEW YORK', W)+ot(b[0]+20, b[1]+92, 62, 'ST. LOUIS', W), ruler(ppm, 500, lambda n: f'{n:,} MI')), 'On FOOT? About 860. New York to St. Louis.')
# spin
pp = 700/MOON; ex, mx = 150, 150+700
gl2 = globe(540, 720, 270, -60, 0, lambda f, p: '#6fae5c')+f'<ellipse cx="540" cy="720" rx="330" ry="62" fill="none" stroke="{Y}" stroke-width="10" stroke-dasharray="30 18"/>'+ln('M852 690L872 726L828 742', Y, 10)
add(S1, page("EARTH'S SPIN", '9.1 MILLION MILES', '24,901 MILES AROUND, 366 TURNS', gl2+t(540, 1130, 100, 'AT THE EQUATOR', Y), ruler(270/3959, 2500, lambda n: f'{n:,} MI')), "But at the EQUATOR, Earth's spin adds nine million.")
o = ci(150, 700, 7917.5/2*pp, '#4a90d0')+ci(mx, 700, 2159/2*pp, '#d5dbe3')+t(150, 640, 56, 'EARTH', A)+t(mx, 640, 56, 'MOON', W)
o += ''.join(ln(f'M{150+22} {760+i*20}H{mx-6}', Y if i % 2 == 0 else RD, 6, 'opacity=".9"') for i in range(19))
add(S1, page('19 ROUND TRIPS', 'TO THE MOON', 'DISTANCE, EARTH AND MOON TO SCALE', o+t(540, 540, 110, "THAT'S 38 CROSSINGS", Y) + t(540, 1190, 50, 'EVERY LINE: THERE AND BACK', W), ruler(pp, 50000, lambda n: f'{n//1000}K MI'), bg=SP), "That's nineteen trips to the MOON and back.")
# orbit: 1 px = AU/330
R = 330; cx, cy = 540, 800
o = ci(cx, cy, 200, 'url(#gl)')+ci(cx, cy, 46, Y)+f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{Y}" stroke-width="10"/>'+ci(cx+R, cy, 30, '#4a90d0', f'stroke="{W}" stroke-width="5"')+ln(f'M{cx+R-36} {cy-52}L{cx+R-8} {cy-90}L{cx+R+20} {cy-52}', Y, 10)
o += ln(f'M{cx+56} {cy}H{cx+R-36}', W, 5, DASH)+t(cx+178, cy-22, 48, '93 M MILES')
add(S1, page('AROUND THE SUN', '584 MILLION MILES', 'ORBIT TO SCALE, SUN AND EARTH ENLARGED', o, ruler(R/(AU/1e6), 50, lambda n: f'{n} M MI'), bg=SP), 'EARTH also circles the Sun. 584 MILLION.')
# voyager
k = 800/600e6
voy = f'<g transform="translate(300 1040) scale(1.3)">'+ln('M0 0L-150 60M0 0L150 -70M10 0L60 90', '#9fb2c6', 7)+box(-34, -28, 68, 56, '#c9a24a', 6)+'<ellipse cx="0" cy="-48" rx="82" ry="26" fill="#eef4ed"/><path d="M-82 -48Q0 -140 82 -48Z" fill="#c9d3de"/>'+ln('M0 -92V-120', W, 6)+'</g>'
def bar(y, v, k, c, lab, val, h=110, ins=True):
    w = v*k; return t(100, y-22, 62, lab, W, 'start')+box(100, y, 880, h, '#0f3158', 10)+box(100, y, max(w, 1), h, c, min(10, w/2))+(t(100+w-20, y+h*.72, 78, val, NV, 'end') if ins else t(980, y-22, 62, val, c, 'end'))
add(S1, page('YOU VS VOYAGER 1', 'MILES TRAVELED IN 2026', 'SPEEDS RELATIVE TO THE SUN', bar(500, D['orbit'], k, Y, 'YOU, ON EARTH', '584 MILLION')+bar(730, D['voy'], k, A, 'VOYAGER 1', '333 MILLION')+voy+t(700, 1080, 64, 'FARTHEST THING')+t(700, 1145, 64, 'WE EVER LAUNCHED'), ruler(k*1e6, 100, lambda n: f'{n} M'), bg=SP), 'You beat VOYAGER 1. It only managed 333.')
# galaxy: sun-neptune
k = 860/5e9
pl = [('EARTH', 1, '#4a90d0', 14), ('JUPITER', 5.203, '#d9a877', 26), ('SATURN', 9.537, '#e8cf9a', 24), ('URANUS', 19.19, '#9fe0e6', 20), ('NEPTUNE', 30.07, '#5b7fe0', 20)]
o = ci(100, 640, 90, 'url(#gl)')+ln('M100 640H980', B, 4)+t(100, 760, 46, 'SUN', Y)
for n, d, c, r in pl: x = 100+d*AU*k; o += ci(x, 640, r, c)+(t(x, 580 if n != 'SATURN' else 720, 42, n) if n != 'EARTH' else '')
o += box(100, 930, D['gal']*k, 60, Y, 8)+ln(f'M{100+D["gal"]*k-6:.0f} 895L{100+D["gal"]*k+44:.0f} 960L{100+D["gal"]*k-6:.0f} 1025', Y, 18)+t(100, 890, 72, 'YOUR 2026', Y, 'start')+t(100, 1100, 64, 'SUN TO NEPTUNE, AND 60% MORE', W, 'start')
if __name__ == '__main__': print('gal/nep', D['gal']/NEP)
add(S1, page('AROUND THE GALAXY', '4.5 BILLION MILES', 'DISTANCES TO SCALE, PLANETS ENLARGED', o, ruler(k*1e9, 1, B9), bg=SP), 'And the SUN drags us around the GALAXY. 4.5 BILLION.')
# cmb
k = 880/8e9
r_ = random.Random(9); m = ''.join(f'<ellipse cx="{r_.uniform(80,1000):.0f}" cy="{r_.uniform(420,760):.0f}" rx="{r_.uniform(14,60):.0f}" ry="{r_.uniform(10,34):.0f}" fill="{r_.choice(["#e2703a","#ffb35c","#3d7fd0","#7fc4f0","#f3d9a0"])}" opacity=".75"/>' for _ in range(190))
o = '<clipPath id="e"><ellipse cx="540" cy="590" rx="440" ry="180"/></clipPath><g clip-path="url(#e)"><rect x="80" y="400" width="920" height="380" fill="#24508c"/>'+m+f'</g><ellipse cx="540" cy="590" rx="440" ry="180" fill="none" stroke="{W}" stroke-width="5"/>'+t(540, 840, 50, 'THE OLDEST LIGHT WE CAN SEE (ILLUSTRATION)')
add(S1, page('VS THE BIG BANG GLOW', '7.3 BILLION MILES', '370 KM/S, OR 827,000 MPH', o+bar(970, D['cmb'], k, Y, 'YOUR 2026', '7.3 BILLION', 130), ruler(k*1e9, 1, lambda n: f'{n}BN' if n % 2 == 0 else ''), bg=SP), 'Against the glow of the BIG BANG? Over SEVEN billion.')
k = 880/D['light']
o = bar(560, D['cmb'], k, RD, 'YOU', '7.3 BILLION', 170, False)+bar(910, D['light'], k, Y, 'LIGHT', '5.9 TRILLION', 170)+ln('M160 800L112 742M112 772V742H142', RD, 8)+t(180, 812, 48, 'THIS THIN LINE IS YOU', RD, 'start')
add(S1, page('YOU VS LIGHT', 'DISTANCE IN ONE YEAR', '', o+t(540, 1200, 100, '810 TIMES FARTHER', W), ruler(k*1e12, 1, lambda n: f'{n} TN'), bg=SP), 'LIGHT still beat you, eight hundred times over.')
its = [('ON FOOT', '860'), ('EARTH SPIN', '9.1 MILLION'), ('AROUND THE SUN', '584 MILLION'), ('AROUND THE GALAXY', '4.5 BILLION'), ('VS BIG BANG GLOW', '7.3 BILLION')]
o = ''.join(t(100, 520+i*150, 76, n, W, 'start')+t(980, 520+i*150, 84, q, Y, 'end')+ln(f'M100 {556+i*150}H980', B, 2) for i, (n, q) in enumerate(its))
# logarithmic ruler with the five values
lx = lambda v: 100+880*math.log10(v/100)/8
lr = f'<path d="M100 1640H980" stroke="{A}" stroke-width="5"/>'+''.join(f'<path d="M{100+110*i} 1640v26" stroke="{A}" stroke-width="4"/>'+(t(100+110*i+(14 if i == 0 else 0), 1708, 36, l) if l else '') for i, l in enumerate(['100', '', '10K', '', '1 M', '', '100 M', '', '10 BN']))+''.join(ci(lx(D[q]), 1640, 15, Y) for q in ('foot', 'spin', 'orbit', 'gal', 'cmb'))
add(S1, page('YOUR 2026', 'IN MILES', 'EACH MEASURED AGAINST SOMETHING DIFFERENT', o, lr+t(540, 1590, 40, 'EACH STEP ON THIS RULER: 10 TIMES MORE', A), bg=SP), 'So, where did 2026 actually TAKE you?')

# ================= short 2 : 26 hours
def tl(h, h2=None, lab=None):
    """26-hour ruler; gold = hours since the first midnight"""
    px = 880/26; o = box(100, 1612, 880, 28, '#0f3158')+box(100, 1612, max(h*px, 3), 28, Y)+f'<path d="M100 1640H980" stroke="{A}" stroke-width="5"/>'
    o += ''.join(f'<path d="M{100+i*px:.1f} 1640v{26 if i%2==0 else 14}" stroke="{A}" stroke-width="4"/>' for i in range(27))+''.join(t(100+i*px, 1708, 36, f'{i}H') for i in (0, 6, 12, 18, 26))
    if h2 is not None: o += box(100+h2*px, 1612, (h-h2)*px, 28, RD)
    x = 100+h*px; return o+f'<path d="M{x-20:.0f} 1572h40l-20 32Z" fill="{RD}"/>'+t(min(max(x, 190), 890), 1560, 44, lab or f'+{h} HOURS', Y)
SAM, ASM, KIR = ne('Samoa'), ne('American Samoa'), ne('Kiribati')
APIA, PAGO = (-171.76, -13.833), (-170.70, -14.278)
if __name__ == '__main__': print('Apia-Pago mi', hav(APIA, PAGO)/MI, 'Kir-Baker mi', hav((-157.4, 1.87), (-176.48, .195))/MI)
def cal(cx, cy, w, top, day, col):
    h = w*.95; return box(cx-w/2, cy-h/2, w, h, W, 20)+box(cx-w/2, cy-h/2, w, h*.32, col, 20)+box(cx-w/2, cy-h/2+h*.2, w, h*.12, col)+t(cx, cy-h/2+h*.25, w*.24, top, '#fff')+t(cx, cy+h*.40, w*.62, day, NV)
def samoa(extra=''):
    k = 4.1/MI  # px per km : 4.1 px per mile
    f = local(-171.68, -13.93, k, 540, 890); o = ''.join(poly([f(p) for p in r], '#6fae5c', f'stroke="{W}" stroke-width="3"') for r in SAM+ASM if r[0][1] < -12)
    a, b = f(APIA), f(PAGO); q = (f((-171.14, 0))[0])
    return o+ln(f'M{q:.0f} 640V1150', RD, 7, DASH)+t(q, 1195, 44, 'DATE LINE', RD)+ci(*a, 11, NV)+ci(*b, 11, NV)+ot(230, 1070, 72, 'SAMOA')+ot(b[0]+40, b[1]+100, 60, 'AMERICAN')+ot(b[0]+40, b[1]+160, 60, 'SAMOA')+extra, a, b, 4.1
o, a, b, k = samoa()
add(S2, page('JAN 1 OR DEC 31?', 'UNDER 100 MILES APART', 'REAL COASTLINES, TO SCALE', o+ln(f'M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}', Y, 7, DASH)+cal(270, 560, 250, 'JAN 2027', '1', RD)+cal(850, 560, 250, 'DEC 2026', '31', '#2f6ea5'), ruler(k, 50, lambda n: f'{n} MI')), 'These islands are less than 100 miles apart.')
add(S2, page('24 HOURS APART', 'SAMOA VS AMERICAN SAMOA', 'UTC+13 VS UTC-11', o+cal(270, 560, 250, 'JAN 2027', '1', RD)+cal(850, 560, 250, 'DEC 2026', '31', '#2f6ea5')+ln('M430 560H690M660 530L692 560L660 590M460 530L428 560L460 590', Y, 10)+t(560, 515, 76, '1 DAY', Y), tl(25, 1, '24 HOURS')), 'But one gets 2027 a whole DAY before the other.')
KP, BP = (-157.4, 1.87), (-176.48, .195)
def pin(x, y, c=RD, r=16): return ci(x, y, r, c, f'stroke="{W}" stroke-width="5"')
LA, UN, LIT = None, '#3f5f86', Y
g = globe(540, 820, 375, -167, 0, lambda c, s: '#6fae5c'); f = orth(540, 820, 375, -167, 0); a, b = f(KP), f(BP)
add(S2, page('26 HOURS', 'FROM THE FIRST MIDNIGHT TO THE LAST', '', g+pin(*a[:2])+pin(*b[:2], '#fff')+ot(a[0]+30, a[1]-50, 76, 'FIRST', Y)+ot(b[0]-40, b[1]+95, 76, 'LAST', W), tl(26), ts=150), 'MIDNIGHT takes twenty-six HOURS to cross the planet.')
kr = [r for r in KIR if -157.7 < r[0][0] < -157 and 1.5 < r[0][1] < 2.2]; k = 23/MI; f = local(-157.36, 1.87, k, 540, 830)
add(S2, page('KIRITIMATI', 'KIRIBATI: FIRST PLACE IN 2027', 'ALSO CALLED CHRISTMAS ISLAND', ''.join(poly([f(p) for p in r], '#7fc08a', f'stroke="#f3e3c0" stroke-width="9"') for r in kr)+ln(f'M100 1190H{100+10*23}M100 1175v30M{100+230} 1175v30', W, 6)+t(350, 1208, 56, '10 MILES', W, 'start'), tl(0, None, 'MIDNIGHT')), 'It starts on tiny KIRITIMATI.')
# who has entered 2027, by winter-2026 UTC offset
G8 = {'China', 'Taiwan', 'Mongolia', 'Philippines', 'Malaysia', 'Brunei', 'Japan', 'North Korea', 'South Korea', 'East Timor', 'Papua New Guinea', 'Solomon Islands', 'Vanuatu', 'New Caledonia', 'Fiji', 'New Zealand', 'Australia'}
R8 = {'Irkutsk', 'Buryat', 'Amur', 'Chita', "Primor'ye", 'Sakha (Yakutia)', 'Yevrey', 'Khabarovsk', 'Maga Buryatdan', 'Sakhalin', 'Kamchatka', 'Chukchi Autonomous Okrug'}
I7 = {'Aceh', 'Jawa Barat', 'Jawa Tengah', 'Bengkulu', 'Banten', 'Jakarta Raya', 'Kalimantan Barat', 'Lampung', 'Sumatera Selatan', 'Bangka-Belitung', 'Jawa Timur', 'Kepulauan Riau', 'Jambi', 'Kalimantan Tengah', 'Sumatera Utara', 'Riau', 'Sumatera Barat', 'Yogyakarta'}
AM5 = {'Argentina', 'Chile', 'Haiti', 'Dominican Republic', 'The Bahamas', 'Falkland Islands', 'Greenland', 'Uruguay', 'Brazil', 'Bolivia', 'Peru', 'Colombia', 'Panama', 'Venezuela', 'Guyana', 'Suriname', 'Ecuador', 'Puerto Rico', 'Jamaica', 'Cuba', 'Paraguay', 'Trinidad and Tobago'}
AM6 = {'Mexico', 'Costa Rica', 'Nicaragua', 'Honduras', 'El Salvador', 'Guatemala', 'Belize', 'Antarctica'}
US5 = {'Maine', 'New Hampshire', 'Vermont', 'Massachusetts', 'Rhode Island', 'Connecticut', 'New York', 'New Jersey', 'Pennsylvania', 'Delaware', 'Maryland', 'District of Columbia', 'Virginia', 'West Virginia', 'North Carolina', 'South Carolina', 'Georgia', 'Florida', 'Ohio', 'Michigan', 'Indiana', 'Kentucky'}
CA5 = {'New Brunswick', 'Newfoundland and Labrador', 'Nova Scotia', 'Ontario', 'Prince Edward Island', 'Québec'}
def at8(c, s): return LIT if (s in R8 if c == 'Russia' else s not in I7 if c == 'Indonesia' else c in G8) else UN
def at0(c, s): return UN if c in AM5 | AM6 | {'Canada', 'United States of America'} else LIT
def at5(c, s): return LIT if (s in US5 if c == 'United States of America' else s in CA5 if c == 'Canada' else c not in AM6) else UN
def gscene(title, sub, lo, la, col, place, name, h, vo, note='GOLD: ALREADY IN 2027'):
    f = orth(540, 810, 385, lo, la); p = f(place); add(S2, page(title, sub, note, globe(540, 810, 385, lo, la, col, '#16406f')+pin(*p[:2])+ot(p[0], p[1]-36, 72, name), tl(h)), vo)
gscene('CHINA', '1.4 BILLION PEOPLE, ONE MIDNIGHT', 108, 22, at8, (116.4, 39.9), 'BEIJING', 6, 'Six hours later, CHINA. 1.4 billion people, ONE midnight.')
# Russia by federal subject
RZ = {2: 'Kaliningrad', 4: "Samara|Udmurt|Astrakhan'|Saratov|Ul'yanovsk", 5: "Bashkortostan|Perm'|Sverdlovsk|Chelyabinsk|Kurgan|Tyumen'|Khanty-Mansiy|Yamal-Nenets|Orenburg", 6: 'Omsk', 7: 'Altay|Gorno-Altay|Kemerovo|Khakass|Krasnoyarsk|Tuva|Novosibirsk|Tomsk', 8: 'Irkutsk|Buryat', 9: 'Amur|Chita|Sakha (Yakutia)', 10: "Primor'ye|Khabarovsk|Yevrey", 11: 'Maga Buryatdan|Sakhalin', 12: 'Chukchi Autonomous Okrug|Kamchatka'}
off = {n: z for z, s in RZ.items() for n in s.split('|')}
PAL = {z: c for z, c in zip(range(2, 13), ['#ff7a6b', '#ffd166', '#6fae5c', '#5aa9e6', '#ff9f6b', '#b58cd8', '#ffe6b0', '#4fc0b0', '#ff7a6b', '#ffd166', '#8dc7f7'])}
p1, p2, p0, l0 = map(math.radians, (50, 70, 60, 100)); n_ = (math.sin(p1)+math.sin(p2))/2; C_ = math.cos(p1)**2+2*n_*math.sin(p1); rho = lambda p: math.sqrt(C_-2*n_*math.sin(p))/n_
def alb(p):  # Albers equal area
    l = math.radians((p[0]+360 if p[0] < 0 else p[0]))-l0; r = rho(math.radians(p[1])); return r*math.sin(n_*l), r*math.cos(n_*l)-rho(p0)
ru = [(off.get(f['properties']['name'], 3), [alb(p) for p in r]) for f in ST if f['properties']['admin'] == 'Russia' and f['properties']['name'] not in ('Crimea', 'Sevastopol') for r in rg(f)]
xs = [p[0] for _, r in ru for p in r]; ys = [p[1] for _, r in ru for p in r]; sc = 900/(max(xs)-min(xs)); ox = 90-min(xs)*sc; oy = 800-(min(ys)+max(ys))/2*sc
o = ''.join(poly([(ox+x*sc, oy+y*sc) for x, y in r], PAL[z], f'stroke="{PAL[z]}" stroke-width="1"') for z, r in ru)
if __name__ == '__main__': print('zones', sorted({z for z, _ in ru}), 'map height', (max(ys)-min(ys))*sc)
add(S2, page('RUSSIA', '11 TIME ZONES, 11 MIDNIGHTS', 'EACH COLOR: ONE NEW YEAR (SIMPLIFIED)', o+t(540, 1200, 90, '10 HOURS, COAST TO COAST', Y), tl(12, 2, '+2 TO +12 HOURS')), 'RUSSIA is so wide, it gets ELEVEN of them.')
gscene('LONDON', 'BIG BEN STRIKES MIDNIGHT', 12, 38, at0, (-.13, 51.5), 'LONDON', 14, 'London waits FOURTEEN hours.')
gscene('TIMES SQUARE', 'THE BALL DROPS', -78, 28, at5, (-74, 40.75), 'NEW YORK', 19, 'Times SQUARE? NINETEEN.')
# Diomede: 10m outlines, to scale
bd = [r for r in ne('Russia') if -169.2 < r[0][0] < -168.95 and 65.7 < r[0][1] < 65.9]; ld = [r for r in ne('United States of America') if -168.99 < r[0][0] < -168.85 and 65.7 < r[0][1] < 65.8]
k = 62; f = local(-168.995, 65.782, k, 520, 790)
if __name__ == '__main__': print('diomede', len(bd), len(ld), 'gap km', min(hav(p[:2], q[:2]) for r in bd for p in r for s in ld for q in s))
dc = lambda r: (sum(p[0] for p in r)/len(r), sum(p[1] for p in r)/len(r))
u, v = min(((f(p), f(q)) for r in bd for p in r for s in ld for q in s), key=lambda z: math.dist(*z)); x1, x2 = f(dc(bd[0])), f(dc(ld[0]))
o = ''.join(poly([f(p) for p in r], '#c9d3de', f'stroke="{W}" stroke-width="5" stroke-linejoin="round"') for r in bd+ld)+ln(f'M{u[0]:.0f} {u[1]:.0f}L{v[0]:.0f} {v[1]:.0f}', Y, 8, DASH)+ot(800, 640, 100, '2.4 MILES', Y)
o += ot(max(x1[0], 230), 1130, 60, 'BIG DIOMEDE')+ot(max(x1[0], 230), 1190, 56, 'RUSSIA', A)+ot(min(x2[0], 850), 1130, 60, 'LITTLE DIOMEDE')+ot(min(x2[0], 850), 1190, 56, 'ALASKA, USA', A)
add(S2, page('21 HOURS APART', 'IN SIGHT OF EACH OTHER', 'SIMPLIFIED COASTLINES, TO SCALE', o, tl(23, 2, '21 HOURS')), 'Near ALASKA, these islands are 2.4 miles apart, and 21 HOURS.')
k = .5; f = local(-167, 1, k/MI, 540, 800); a, b = f(KP), f(BP); 
o = box(0, 430, 1080, 780, '#1d5a94', 0, 'opacity=".6"')+''.join(ln(f'M{x} 430V1210', B, 2, 'opacity=".5"') for x in range(90, 1080, 180))+''.join(ln(f'M0 {y}H1080', B, 2, 'opacity=".5"') for y in range(520, 1210, 180))
o += ln(f'M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}', Y, 7, DASH)+pin(*a, RD, 20)+pin(*b, W, 20)+ot(a[0], a[1]-50, 70, 'KIRITIMATI')+ot(a[0], a[1]+90, 70, 'FIRST', Y)+ot(b[0]+50, b[1]-50, 70, 'BAKER ISLAND')+ot(b[0], b[1]+90, 70, 'LAST', Y)+ot(540, 1100, 90, '1,320 MILES, 26 HOURS', Y)
add(S2, page('BAKER ISLAND', 'POPULATION: ZERO', 'DISTANCE TO SCALE, DOTS ENLARGED', o, tl(26)), 'Dead last? BAKER Island. NOBODY lives there.')
o, a, b, k = samoa()
mx, my = (a[0]+b[0])/2, min(a[1], b[1])-250
pln = f'<g transform="translate({mx:.0f} {my+128:.0f}) rotate(100) scale(1.15)" fill="{W}"><path d="M0 -70Q12 -60 12 -40V-14L78 26V42L12 22V52L32 68V80L0 70L-32 80V68L-12 52V22L-78 42V26L-12 -14V-40Q-12 -60 0 -70Z"/></g>'
add(S2, page('TWO MIDNIGHTS', 'ONE SHORT FLIGHT', 'REAL COASTLINES, TO SCALE', o+ln(f'M{a[0]:.0f} {a[1]:.0f}Q{mx:.0f} {my:.0f} {b[0]:.0f} {b[1]:.0f}', Y, 8, DASH)+pln+t(200, 640, 90, 'PARTY 1', Y)+t(870, 640, 90, 'PARTY 2', Y), ruler(k, 50, lambda n: f'{n} MI')), 'Fly from Samoa to American Samoa, and you could party TWICE. Would you?')
for n, s in (('short1', S1), ('short2', S2)):
    json.dump({'format': 'short', 'style': 'clean', 'accent': '#8dc7f7', 'voice': 'am_michael', 'speed': 1.0, 'scenes': s}, open(os.path.join(HERE, n+'.json'), 'w'), ensure_ascii=False)
    print(n, len(s), sum(len(x['vo'].split()) for x in s), 'words')
