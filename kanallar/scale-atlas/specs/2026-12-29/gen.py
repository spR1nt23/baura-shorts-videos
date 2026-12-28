#!/usr/bin/env python3
"""Scale Atlas 2026-12-29: writes short1.json + short2.json (every size computed from metres)."""
import json, math, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
G = 1240  # ground line
W_, A, Y, B = '#eef4ed', '#8dc7f7', '#ffd166', '#5b86bd'

def t(x, y, s, txt, fill=W_, anchor='middle'):
    return f'<text x="{x:.0f}" y="{y:.0f}" font-family="Bebas Neue" font-size="{s}" fill="{fill}" text-anchor="{anchor}" letter-spacing="1">{txt}</text>'
def dim(x0, x1, y, txt, col=W_, s=52, below=False):
    o = f'<path d="M{x0:.1f} {y}H{x1:.1f}M{x0:.1f} {y-14}v28M{x1:.1f} {y-14}v28" stroke="{col}" stroke-width="5" fill="none"/>'
    return o + t((x0+x1)/2, y+(58 if below else -22), s, txt, col)
def ruler(ppu, step, unit, conv=1):
    """ppu = pixels per metre; conv = metres per displayed unit."""
    x0, x1, y = 100, 980, 1640; o = f'<path d="M{x0} {y}H{x1}" stroke="{A}" stroke-width="5"/>'
    n = int((x1-x0)/(ppu*step*conv/2)+1e-6)
    for i in range(n+1):
        x = x0+i*ppu*step*conv/2; o += f'<path d="M{x:.1f} {y}v{26 if i%2==0 else 14}" stroke="{A}" stroke-width="4"/>'
        if i%2 == 0 and x < 950:
            v = i//2*step; o += t(x, y+66, 36, '0' if v == 0 else f'{v:,g} {unit}', W_)
    return o
def page(title, sub, note, body, rul, ground=True, seed=1):
    r = random.Random(seed)
    stars = ''.join(f'<circle cx="{r.uniform(0,1080):.0f}" cy="{r.uniform(0,1240):.0f}" r="{r.choice([1.5,2,2.6])}" fill="#fff" opacity="{r.uniform(.15,.5):.2f}"/>' for _ in range(70))
    g = f'<rect y="{G}" width="1080" height="640" fill="#04142e"/><path d="M0 {G}H1080" stroke="{A}" stroke-width="5"/>' if ground else '<rect y="1500" width="1080" height="420" fill="#04142e" opacity=".55"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920"><defs>'
      '<radialGradient id="bg" cx=".5" cy=".38" r=".75"><stop offset="0" stop-color="#134a86"/><stop offset="1" stop-color="#0b2545"/></radialGradient>'
      '<radialGradient id="sh" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#d9b483"/><stop offset=".6" stop-color="#a87c4a"/><stop offset="1" stop-color="#5f4224"/></radialGradient>'
      '<radialGradient id="gl"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset=".25" stop-color="#ffd166" stop-opacity=".28"/><stop offset="1" stop-color="#ffd166" stop-opacity="0"/></radialGradient></defs>'
      f'<rect width="1080" height="1920" fill="url(#bg)"/>{stars if ground else ""}{g}'
      + t(540, 235, 108, title) + t(540, 308, 62, sub, A) + (t(540, 360, 36, note) if note else '') + body + rul + '</svg>')

def burst(cx, cy, R, cols=('#ffd166', '#ff9f6b', '#fff3cf'), n=40):
    """Chrysanthemum; outermost dot edge is exactly R from the centre."""
    o = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R:.1f}" fill="url(#gl)"/>'; k = max(R/280, .12)
    for ring, (f, c) in enumerate(zip((1, .72, .44), cols)):
        m = [n, int(n*.7), int(n*.45)][ring]
        for i in range(m):
            a = 2*math.pi*(i+.5*ring)/m; dr = 7*k+.6; r1 = R*f-dr; r0 = R*f*.42
            c_, s_ = math.cos(a), math.sin(a)
            o += (f'<path d="M{cx+c_*r0:.1f} {cy+s_*r0:.1f}L{cx+c_*r1:.1f} {cy+s_*r1:.1f}" stroke="{c}" stroke-width="{3.6*k+.4:.1f}" opacity=".62" stroke-linecap="round"/>'
                  f'<circle cx="{cx+c_*r1:.1f}" cy="{cy+s_*r1:.1f}" r="{dr:.1f}" fill="{c}"/>')
    return o
def trail(cx, cy): return f'<path d="M{cx} {G}V{cy}" stroke="{Y}" stroke-width="3" stroke-dasharray="4 14" opacity=".7"/>'
def person(x, h, col=W_, y=G):
    """standing person, x = centre, feet at y, h = pixels tall"""
    s = h/100
    return (f'<g transform="translate({x:.1f} {y}) scale({s:.4f})" fill="{col}"><circle cy="-92" r="8"/>'
            '<path d="M-14 -80Q-14 -83 -10 -83H10Q14 -83 14 -80L17 -45Q17 -42 14 -42Q12 -42 11.500 -45L10 -66V-2Q10 0 7 0H3Q1 0 1 -2V-40H-1V-2Q-1 0 -3 0H-7Q-10 0 -10 -2V-66L-11.500 -45Q-12 -42 -14 -42Q-17 -42 -17 -45Z"/></g>')
def burj(x, h):
    s = h/828; o = ''
    for w, z0, z1 in ((64,0,120),(56,120,220),(47,220,320),(38,320,420),(29,420,510),(21,510,585),(12,585,680),(6,680,760),(2.5,760,828)):
        o += f'<rect x="{x-w*s:.1f}" y="{G-z1*s:.1f}" width="{2*w*s:.1f}" height="{(z1-z0)*s+.6:.1f}"/>'
    return f'<g fill="{W_}">{o}</g>'
def esb(x, h):
    s = h/443; o = ''
    for w, z0, z1 in ((64,0,25),(52,25,90),(41,90,260),(34,260,320),(18,320,350),(11,350,381),(3,381,443)):
        o += f'<rect x="{x-w*s:.1f}" y="{G-z1*s:.1f}" width="{2*w*s:.1f}" height="{(z1-z0)*s+.6:.1f}"/>'
    win = ''.join(f'<rect x="{x+dx*s:.1f}" y="{G-300*s:.1f}" width="{4*s:.1f}" height="{270*s:.1f}" fill="#134074" opacity=".55"/>' for dx in (-28,-16,-3,11,23))
    return f'<g fill="{W_}">{o}</g>{win}'
def eiffel(x, h):
    s = h/330
    return (f'<g transform="translate({x} {G}) scale({s:.4f})" fill="{W_}"><path fill-rule="evenodd" d="M-62 0C-40 -40 -24 -90 -17 -120C-9 -170 -5 -230 -4 -300H4C5 -230 9 -170 17 -120C24 -90 40 -40 62 0H38C34 -28 20 -42 0 -42C-20 -42 -34 -28 -38 0Z'
            'M-25 -64H25L16 -108H-16ZM-12 -124H12L5 -200H-5Z"/><rect x="-1.500" y="-330" width="3" height="32"/><rect x="-37" y="-62" width="74" height="6"/><rect x="-20" y="-121" width="40" height="5"/><rect x="-7" y="-282" width="14" height="5"/></g>')
def liberty(x, h):
    s = h/46
    return (f'<g transform="translate({x} {G}) scale({s:.4f})" fill="#9fd8c4"><path d="M-6 0L-5 -17Q-6 -26 -3.500 -29L-1.200 -30.500H1.500L4.200 -29Q5.500 -27 5.300 -20L6.500 0Z"/>'
            '<path d="M-3.600 -28.500L-7 -41.500H-5L-1.200 -30.200Z"/><circle cx=".6" cy="-32.300" r="2.100"/><path d="M-1.600 -33.200L-3.300 -36.200L-.7 -34.500L-.4 -37.500L.8 -34.800L2.200 -37.300L2.300 -34.200L4.600 -35.700L2.900 -33Z"/>'
            '<path d="M4 -27L8.600 -21.500L7.400 -20L3.600 -23Z"/><path d="M7 -26L9.800 -25L8.300 -18.500L5.500 -19.500Z"/><path d="M-7.800 -42.500H-4.200L-4.800 -41H-7.200Z"/><path d="M-7.200 -42.500Q-7.600 -44.500 -6 -46Q-4.400 -44.500 -4.800 -42.500Z" fill="#ffd166"/></g>'
            f'<path d="M{x-2*s:.1f} {G}L{x-1.5*s:.1f} {G-18*s:.1f}M{x+1.5*s:.1f} {G}L{x+1*s:.1f} {G-20*s:.1f}" stroke="#5fa08c" stroke-width="{.5*s:.1f}"/>')
def shell(cx, R, y=G):
    cy = y-R
    return (f'<circle cx="{cx}" cy="{cy:.1f}" r="{R:.1f}" fill="url(#sh)"/><g fill="none" stroke="#4a3018" stroke-width="{R*.045:.1f}" opacity=".75">'
            f'<path d="M{cx-R:.1f} {cy:.1f}Q{cx} {cy+R*.32:.1f} {cx+R:.1f} {cy:.1f}"/><path d="M{cx} {cy-R:.1f}Q{cx+R*.34:.1f} {cy:.1f} {cx} {cy+R:.1f}"/><path d="M{cx} {cy-R:.1f}Q{cx-R*.75:.1f} {cy:.1f} {cx} {cy+R:.1f}"/></g>')
def skyline(ppm, seed=4, x0=0, x1=1080):
    hi = 70 if ppm < 3 else 20  # low houses when the statue is the star
    r = random.Random(seed); o = ''; x = x0
    while x < x1:
        w = r.uniform(18, 40)*max(ppm, .8); h = r.uniform(hi*.25, hi)*ppm
        o += f'<rect x="{x:.0f}" y="{G-h:.0f}" width="{w:.0f}" height="{h:.0f}"/>'; x += w+r.uniform(2, 14)
    return f'<g fill="#08203f">{o}</g>'

def fw(ppm, d, alt, cx, col=None):
    R = d/2*ppm; return burst(cx, G-alt*ppm, R, *( [col] if col else []))
def compare(ppm, d, alt, cx, bname, bh, bfun, bx, show, title, sub, note, rul, blab, seed, cols=None):
    R = d/2*ppm; b = skyline(ppm, seed)+trail(cx, G-alt*ppm)+fw(ppm, d, alt, cx, cols)
    yb = G-(alt-d/2)*ppm+42
    b += dim(cx-R, cx+R, yb, f'{d} M WIDE', Y, 60, True)
    if show:
        b += bfun(bx, bh*ppm)+t(bx, G-bh*ppm-66, 42, bname)+t(bx, G-bh*ppm-22, 48, blab, A)
    return page(title, sub, note, b, rul, seed=seed)

RED = ('#ff8a8a', '#ffd166', '#fff'); BLU = ('#8dc7f7', '#c9b6ff', '#fff'); GRN = ('#9be8b0', '#ffd166', '#fff')
s1 = []
def add(L, svg, vo, move='in'): L.append({'svg': svg, 'vo': vo, 'move': move})
P40 = .70
k40 = dict(ppm=P40, d=800, alt=800, cx=385, bname='BURJ KHALIFA', bh=828, bfun=burj, bx=850, blab='828 M', rul=ruler(P40, 400, 'M'), seed=4)
add(s1, compare(show=True, title='ONE FIREWORK', sub='VS THE TALLEST BUILDING ON EARTH', note='DRAWN TO THE SAME SCALE', **k40),
    "This is ONE firework. It opens almost as wide as the world's TALLEST building is high.")
def shell_burst(ppm, d, alt, cx, title, sub, note, rul, seed, cols, **k): return compare(ppm, d, alt, cx, '', 0, None, 0, False, title, sub, note, rul, '', seed, cols)
q = dict(ppm=5.4, d=60, alt=120, cx=340, title='START SMALL', sub='3.5 IN / 9 CM SHELL', rul=ruler(5.4, 50, 'M'), seed=5, cols=RED, note='')
add(s1, shell_burst(**q), 'Start small. A shell smaller than a SOFTBALL opens sixty meters wide.')
add(s1, compare(bname='STATUE OF LIBERTY', bh=46, bfun=liberty, bx=800, blab='46 M', show=True, **{**q, 'title': 'ALREADY WIDER', 'note': 'STATUE WITHOUT ITS PEDESTAL'}), 'The Statue of LIBERTY is only forty-six.')
q = dict(ppm=1.72, d=300, alt=330, cx=370, title='1-FOOT SHELL', sub='12 IN / 30 CM', rul=ruler(1.72, 200, 'M'), seed=6, cols=BLU, note='')
add(s1, compare(bname='EIFFEL TOWER', bh=330, bfun=eiffel, bx=820, blab='330 M', show=True, **q), 'A foot wide? Three HUNDRED meters. Nearly an EIFFEL Tower.')
q = dict(ppm=.93, d=600, alt=600, cx=380, title='3-FOOT SHELL', sub='35 IN / 90 CM', rul=ruler(.93, 200, 'M'), seed=7, cols=GRN, note='')
add(s1, shell_burst(**q), "Japan's three-foot shell opens SIX hundred.")
add(s1, compare(bname='EMPIRE STATE', bh=443, bfun=esb, bx=850, blab='443 M', show=True, **{**q, 'note': 'ANTENNA INCLUDED'}), 'The Empire State Building could HIDE behind it.')
p = 420; R = .6*p
add(s1, page('THE KATAKAI GIANT', '4-FOOT SHELL', 'PERSON: 1.75 M', shell(390, R)+person(830, 1.75*p)+t(830, G-1.75*p-26, 52, 'YOU', A)+dim(390-R, 390+R, G-2*R-40, '1.2 M', Y, 66)+t(390, G-2*R-190, 100, '925 LB', W_)+t(390, G-2*R-135, 46, '420 KG', A), ruler(p, .5, 'M'), seed=8),
    'And the first one? Its shell reaches your CHEST, and weighs nine hundred twenty-five pounds.')
p = 134
def car(x, L):
    s = L/100
    return (f'<g transform="translate({x} {G}) scale({s:.4f})"><path d="M2 -8Q0 -20 6 -22L20 -25Q32 -39 46 -39H70Q82 -39 90 -25L97 -22Q100 -18 99 -8Z" fill="{A}"/>'
            '<path d="M26 -25Q35 -35.500 46 -35.500H54V-25ZM58 -35.500H69Q78 -35.500 84 -25H58Z" fill="#0b2545"/><g fill="#04142e" stroke="#eef4ed" stroke-width="2"><circle cx="19" cy="-7.500" r="6.500"/><circle cx="80" cy="-7.500" r="6.500"/></g></g>')
k = .285  # px per lb
def bars(car_on):
    b = f'<rect x="100" y="470" width="{2797*k:.0f}" height="96" rx="8" fill="{Y}"/>'+t(124, 540, 68, 'SHELL: 2,797 LB', '#0b2545', 'start')
    if car_on: b += f'<rect x="100" y="600" width="{2084*k:.0f}" height="96" rx="8" fill="{A}"/>'+t(124, 670, 68, 'CAR: 2,084 LB', '#0b2545', 'start')
    return b
sr = .785*p
sc = lambda c: page('HEAVIEST EVER', 'COLORADO, 2020', 'GUINNESS WORLD RECORD SHELL', bars(c)+shell(210, sr)+dim(210-sr, 210+sr, G-2*sr-34, '62 IN / 1.57 M', Y, 48)+person(395, 1.75*p)+t(395, G-1.75*p-22, 42, 'YOU', A)+(car(470, 3.8*p)+t(470+1.9*p, G-1.62*p, 42, 'SMALL HATCHBACK', A) if c else ''), ruler(p, 1, 'M'), seed=9)
p2 = 225; ra, rb = .6*p2, .785*p2
b = shell(235, ra)+t(235, G-2*ra-76, 46, 'KATAKAI', A)+t(235, G-2*ra-26, 52, '925 LB', W_)+shell(570, rb)+dim(570-rb, 570+rb, G-2*rb-40, '62 IN / 1.57 M', Y, 54)+t(570, G-2*rb-130, 130, '2,797 LB', W_)+person(870, 1.75*p2)+t(870, G-1.75*p2-24, 48, 'YOU', A)
add(s1, page('HEAVIEST EVER', 'COLORADO, 2020', 'GUINNESS WORLD RECORD SHELL', b, ruler(p2, 1, 'M'), seed=9), 'But the HEAVIEST firework ever flew over COLORADO.')
add(s1, sc(True), 'One shell. Heavier than a small CAR.')
p = .5; b = skyline(p, 11); x = 100
for d, alt, c, nm in ((60,120,RED,'3.5 IN'),(300,330,BLU,'1 FT'),(600,600,GRN,'3 FT'),(800,800,('#ffd166','#ff9f6b','#fff3cf'),'4 FT')):
    r = d/2*p; cx = x+r; b += trail(cx, G-alt*p)+burst(cx, G-alt*p, r, c, 40 if d > 100 else 14); b += t(cx, G-(alt+d/2)*p-(22), 50 if d > 100 else 40, f'{d} M', Y); x += d*p
add(s1, page('WHICH ONE?', 'OVER YOUR HOUSE', 'BURST WIDTH AND HEIGHT TO SCALE', b, ruler(p, 400, 'M'), seed=12), 'So this New Year, which one do you want over YOUR house?')

# ---------------------------------------------------------------- short 2
s2 = []
low = lambda b, today: b if today else f'<g transform="translate(0 130)">{b}</g>'
def lying(x, y, L): return f'<g transform="translate({x:.1f} {y}) rotate(90)">'+person(0, L, W_, 0)+'</g>'  # head to the right? feet at right end
def myriapod(x, y, L, wid, n, body, leg, dark):
    o = ''; seg = L/n
    for i in range(n):
        u = (i+.5)/n; w = wid*(.62+.38*math.sin(math.pi*min(1, u*1.15+.05))) if u < .9 else wid*(.62-.9*(u-.9)*3)
        w = max(w, wid*.3); cx = x+seg*i
        o += f'<path d="M{cx+seg*.5:.1f} {y-w/2:.1f}l{-seg*.4:.1f} {-wid*.17:.1f}M{cx+seg*.5:.1f} {y+w/2:.1f}l{-seg*.4:.1f} {wid*.17:.1f}" stroke="{leg}" stroke-width="{seg*.22:.1f}" stroke-linecap="round"/>'
        o += f'<rect x="{cx:.1f}" y="{y-w/2:.1f}" width="{seg*.96:.1f}" height="{w:.1f}" rx="{seg*.4:.1f}" fill="{body}"/><path d="M{cx+seg*.5:.1f} {y-w*.28:.1f}V{y+w*.28:.1f}" stroke="{dark}" stroke-width="{seg*.16:.1f}" stroke-linecap="round"/>'
    return o
p = 325
def mil(today):
    b = lying(110, 608, 1.75*p)+dim(110, 110+1.75*p, 484, 'YOU: 5 FT 9', A)
    b += myriapod(110, 912, 2.6*p, .55*p*.82, 30, '#c97b4a', '#8a4c2a', '#7a4022')+dim(110, 110+2.6*p, 782, '8.5 FT / 2.6 M', Y, 64)
    if today: b += myriapod(110, 1150, .387*p, 22, 22, '#d9dfe6', '#8dc7f7', '#5b86bd')+t(110+.387*p+30, 1140, 58, "TODAY'S RECORD: 15 IN", W_, 'start')+t(110+.387*p+30, 1190, 44, '38.7 CM', A, 'start')
    return page('LONGER THAN YOU', 'ARTHROPLEURA' if not today else 'THEN VS NOW', 'TOP VIEW / ABOUT 326 MILLION YEARS AGO', low(b, today), ruler(p, 1, 'M'), False)
add(s2, mil(False), 'A MILLIPEDE, longer than you are tall. And it was REAL.')
add(s2, mil(True), "Eight and a half feet. Today's record holder? FIFTEEN inches.")
def dragon(cx, cy, span, body, wing):
    s = span/200
    w = lambda sx: (f'<g transform="scale({sx} 1)"><path d="M4 -8C30 -26 75 -34 97 -29Q102 -25 98 -19C75 -10 35 -4 4 -3Z"/><path d="M4 0C35 -4 70 2 90 13Q94 19 87 22C60 26 25 18 4 6Z"/></g>')
    v = lambda sx: (f'<g transform="scale({sx} 1)" fill="none" stroke="{body}" stroke-width=".8" opacity=".7"><path d="M4 -6C35 -20 70 -26 98 -25M10 -6C40 -14 70 -20 94 -19M30 -15L36 -8M48 -21L54 -11M66 -25L72 -14M82 -27L86 -16M4 2C35 2 65 8 88 18M10 5C35 10 60 16 80 21M30 1L34 14M50 4L54 19M68 7L70 21"/></g>')
    return (f'<g transform="translate({cx} {cy}) scale({s:.4f})"><g fill="{wing}" fill-opacity=".62" stroke="{body}" stroke-width="1.2">{w(1)}{w(-1)}</g>{v(1)}{v(-1)}'
            f'<g fill="{body}"><ellipse cy="-2" rx="8" ry="13"/><path d="M-4.500 8L-3 78Q0 86 3 78L4.500 8Z"/><circle cx="-5" cy="-18" r="6"/><circle cx="5" cy="-18" r="6"/></g></g>')
p = 1180
def grif(today):
    b = dragon(540, 640, .71*p, '#2f7d5b', '#c9f0dc')+dim(540-.355*p, 540+.355*p, 490, '28 IN / 71 CM', Y, 64)
    if today: b += dragon(300, 1110, .19*p, '#4a90d0', '#d8ecff')+dim(300-.095*p, 300+.095*p, 1040, '7.5 IN', W_, 56)+t(660, 1110, 56, "TODAY'S BIGGEST", W_)+t(660, 1160, 44, '19 CM WINGSPAN', A)
    return page('GRIFFINFLY', "THE DRAGONFLY'S GIANT COUSIN", 'WINGSPAN / TOP VIEW', low(b, today), ruler(p, 20, 'CM', .01), False)
add(s2, grif(False), 'DRAGONFLY cousins had wings twenty-eight inches across.')
add(s2, grif(True), 'Now? Seven and a HALF.')
def megath(x, L):
    s = L/600   # 600 units = 6 m nose to tail tip
    return (f'<g transform="translate({x} {G}) scale({s:.4f})"><path fill="#7b5a3a" d="M405 -120C420 -90 425 -50 424 -22L470 -14Q478 -2 462 0H380Q370 -60 352 -100Z M215 -90C214 -60 208 -40 204 -24L256 -14Q262 -2 250 0H150Q140 -4 146 -30Q150 -70 140 -110Z"/>'
            '<path fill="#a47a4e" d="M0 -22C40 -62 80 -100 112 -150C150 -205 215 -232 285 -226C350 -224 400 -226 440 -240C470 -262 505 -272 535 -262C560 -254 582 -240 597 -222Q604 -210 592 -203C560 -196 530 -192 508 -186C488 -168 470 -150 462 -130C464 -95 470 -60 470 -30L512 -14Q520 -2 505 0H425Q414 -4 414 -40C408 -72 396 -92 380 -104C330 -84 280 -82 246 -88C250 -62 244 -40 242 -26L300 -14Q306 -2 294 0H190Q178 -4 180 -34C176 -66 168 -88 150 -98C110 -70 60 -30 8 -10Q-6 -12 0 -22Z"/>'
            '<g stroke="#5f4224" stroke-width="5" stroke-linecap="round" opacity=".55"><path d="M170 -180l-16 26M215 -196l-14 28M265 -200l-12 28M315 -196l-10 28M360 -194l-8 28M405 -196l-6 28M200 -140l-14 24M255 -140l-12 24M310 -140l-10 24M360 -146l-8 24"/></g>'
            '<g stroke="#eef4ed" stroke-width="7" stroke-linecap="round" fill="none"><path d="M494 -12q22 0 26 11M480 -8q18 0 22 8M288 -12q18 0 22 11"/></g><circle cx="548" cy="-234" r="6" fill="#0b2545"/><path d="M560 -208Q578 -208 592 -214" stroke="#0b2545" stroke-width="3" fill="none"/></g>')
def minisloth(x, y, L):
    s = L/60  # 60 units = 0.6 m, hanging sideways under a branch
    return (f'<g transform="translate({x} {y}) scale({s:.4f})"><path d="M-14 -31H76" stroke="#5f7f5a" stroke-width="4" stroke-linecap="round"/><g stroke="#b99a72" stroke-width="7" stroke-linecap="round"><path d="M12 -8L8 -29M22 -8L20 -29M42 -8L46 -29M36 -8L36 -29"/></g>'
            '<ellipse cx="26" cy="-6" rx="26" ry="11" fill="#c9ab82"/><circle cx="51" cy="-7" r="9" fill="#e6d3b3"/><path d="M50 -10L58 -8" stroke="#5f4224" stroke-width="3" stroke-linecap="round"/><circle cx="54" cy="-9" r="1.500" fill="#0b2545"/></g>')
p = 142
def slo(today):
    b = megath(110, 6*p)+dim(110, 110+6*p, G-3.15*p, '20 FT / 6 M', Y, 64)
    b += person(180, 1.75*p, W_)+t(180, G-1.75*p-20, 44, 'YOU', A)
    b += t(540, 640, 120, '4 TONS', W_)+t(540, 700, 48, 'ABOUT 8,800 LB', A) if not today else ''
    if today: b += minisloth(230, 640, .6*p)+dim(230, 230+.6*p, 560, '2 FT', W_, 52)+t(400, 610, 58, "TODAY'S SLOTH", W_, 'start')+t(400, 660, 44, 'ABOUT 11 LB', A, 'start')
    return page('GIANT SLOTH', 'MEGATHERIUM', 'SOUTH AMERICA / ICE AGE', b, ruler(p, 2, 'M'), True, 21)
add(s2, slo(False), 'This is a SLOTH. Twenty feet long, four TONS.')
add(s2, slo(True), "Today's fits in your ARMS.")
def snake(x0, y0, L, wmax, amp, wl, cols, tail=.02):
    """sinuous snake whose centre-line ARC length is exactly L px"""
    pts = []; x = 0; acc = 0; dx = .5; f = lambda x: amp*math.sin(2*math.pi*x/wl); prev = (0, f(0))
    pts.append((0, prev[0], prev[1]))
    while acc < L:
        x += dx; c = (x, f(x)); acc += math.hypot(c[0]-prev[0], c[1]-prev[1]); prev = c; pts.append((acc, *c))
    up, dn, spots = [], [], []; step = 8
    for i in range(0, len(pts)-step, step):
        a, X, Yv = pts[i]; u = a/L; dxx, dy = pts[i+step][1]-X, pts[i+step][2]-Yv; n = math.hypot(dxx, dy)
        w = wmax*min(1, .10+1.5*u if u < .6 else 1)*(1 if u < .75 else 1-(u-.75)*2.2)
        w = max(w, wmax*.1)
        if u > .955: w = wmax*.55*math.sqrt(max(0, 1-((u-.965)/.035)**2)) + wmax*.05
        up.append((X-dy/n*w/2, Yv+dxx/n*w/2)); dn.append((X+dy/n*w/2, Yv-dxx/n*w/2))
        if .06 < u < .93 and i//step % max(3, int(wmax*.32)) == 0: spots.append((X, Yv, w*.27))
    P = up+dn[::-1]; d = 'M'+'L'.join(f'{x0+a:.1f} {y0+b:.1f}' for a, b in P)+'Z'
    hx, hy = pts[int(len(pts)*.985)][1:]
    return f'<path d="{d}" fill="{cols[0]}" stroke="{cols[1]}" stroke-width="2"/>'+''.join(f'<circle cx="{x0+a:.1f}" cy="{y0+b:.1f}" r="{r:.1f}" fill="{cols[1]}"/>' for a, b, r in spots)+f'<circle cx="{x0+hx:.1f}" cy="{y0+hy-wmax*.1:.1f}" r="{max(3,wmax*.07):.1f}" fill="#fff"/>', pts[-1][1]
p = 118
def sna(today):
    a, w = snake(110, 690, 12.8*p, .5*p, 142, 420, ('#7fa650', '#3e5a26')); b = a
    b += t(540, 500, 100, '42 FT / 12.8 M', Y)
    b += lying(110, 960, 1.75*p)+t(110+1.75*p+24, 975, 48, 'YOU', A, 'start')
    if today:
        a, w = snake(110, 1150, 5.21*p, .2*p, 52, 210, ('#b9c98a', '#5f7040')); b += a+t(110+w+30, 1140, 56, 'ANACONDA: 17 FT', W_, 'start')+t(110+w+30, 1190, 44, '5.2 M', A, 'start')
    return page('TITANOBOA', '58 MILLION YEARS AGO', 'LENGTH MEASURED ALONG THE BODY / TOP VIEW', low(b, today), ruler(p, 2, 'M'), False)
add(s2, sna(False), 'TITANOBOA. Forty-two feet of snake.')
add(s2, sna(True), 'A very big ANACONDA? Seventeen.')
def shark(x, y, L, fat, cols):
    s = L/1000  # nose at right (1000), tail tip at 0; fat scales height
    return (f'<g transform="translate({x} {y}) scale({s:.4f} {s*fat:.4f})"><path fill="{cols[0]}" d="M1000 5C960 -38 880 -72 770 -88C740 -94 700 -98 672 -100C650 -150 620 -196 575 -214C586 -170 584 -128 566 -96C450 -86 330 -58 250 -38L215 -62L212 -30C180 -22 150 -18 118 -16C90 -80 50 -150 0 -186C22 -120 40 -60 62 -8C44 50 30 90 14 130C60 100 95 60 122 14C200 26 280 44 360 58L352 92L410 68C520 84 610 88 690 82C668 130 630 178 586 204C660 196 730 150 772 76C860 66 950 40 1000 5Z"/>'
            f'<path fill="{cols[1]}" d="M985 16C940 26 880 30 820 32C650 48 400 38 200 20C300 46 520 84 690 82L772 76C860 66 950 40 985 16Z"/>'
            f'<path d="M965 24C940 34 915 38 890 36" stroke="#0b2545" stroke-width="6" fill="none"/><circle cx="920" cy="-16" r="8" fill="#0b2545"/><path d="M800 -36q-14 26 0 54M822 -36q-14 26 0 54M778 -36q-14 26 0 54" stroke="#0b2545" stroke-width="5" fill="none" opacity=".6"/></g>')
def swimmer(x, y, h): return f'<g transform="translate({x} {y}) rotate(80)">'+person(0, h, W_, 0)+'</g>'
MEG = ('#6f8fb3', '#dfe9f0'); GW = ('#9fb4c6', '#ffffff')
p = 35.4
def meg(today):
    b = shark(110, 680, 24.3*p, .78, MEG)+dim(110, 110+24.3*p, 480, 'UP TO 80 FT / 24.3 M', Y, 64)
    b += swimmer(150, 960, 1.75*p)+t(190+1.75*p, 975, 48, 'YOU', A, 'start')
    if today: b += shark(110, 1130, 6*p, 1, GW)+t(110+6*p+34, 1125, 60, 'GREAT WHITE: 20 FT', W_, 'start')+t(110+6*p+34, 1175, 44, 'ABOUT 6 M', A, 'start')
    return page('MEGALODON', 'NEWEST ESTIMATE, 2025', 'NO FULL SKELETON FOUND / SIZE STILL DEBATED', low(b, today), ruler(p, 5, 'M'), False)
add(s2, meg(False), 'MEGALODON: up to eighty, by the newest estimate.')
add(s2, meg(True), 'A great white? About TWENTY.')
def whale(x, y, L):
    s = L/1000
    return (f'<g transform="translate({x} {y}) scale({s:.4f})"><path fill="#5f9bd1" d="M1000 -4C985 -40 930 -58 850 -66C700 -84 540 -82 420 -62L300 -42L286 -58L268 -36C200 -24 140 -14 104 -10C80 -40 40 -58 0 -60C16 -36 30 -14 46 0C30 14 16 30 4 52C44 48 80 34 106 10C200 20 320 50 460 66C620 84 800 84 900 58C960 42 1000 20 1000 -4Z"/>'
            '<path fill="#cfe4f5" d="M992 14C900 24 800 20 720 14C640 30 560 48 480 58L460 66C620 84 800 84 900 58C950 45 982 30 992 14Z"/><g stroke="#5f9bd1" stroke-width="3" opacity=".8" fill="none"><path d="M960 32C860 44 740 44 640 42M930 45C840 58 720 60 580 56M890 58C800 70 700 72 600 68"/></g>'
            '<path fill="#3f76ab" d="M745 30C720 60 680 96 630 112C640 80 668 46 700 22Z"/><circle cx="858" cy="2" r="6" fill="#0b2545"/><path d="M996 8C940 16 900 18 866 12" stroke="#0b2545" stroke-width="4" fill="none"/></g>')
p = 25.6
b = whale(110, 640, 33.5*p)+dim(110, 110+33.5*p, 520, 'UP TO 110 FT / 33.5 M', Y, 64)+shark(110, 930, 24.3*p, .78, MEG)+t(110+24.3*p+22, 920, 46, 'MEGALODON', W_, 'start')+t(110+24.3*p+22, 966, 42, '24.3 M', A, 'start')+swimmer(150, 1160, 1.75*p)+t(210, 1172, 46, 'YOU', A, 'start')
add(s2, page('STILL ALIVE', 'BLUE WHALE', 'LONGEST ANTARCTIC ANIMALS', b, ruler(p, 10, 'M'), False), 'But the LONGEST giant here never died out. The blue whale is alive right NOW.')
p = 34
def row(y, svg, L, nm, l): return svg+t(110+L*p+24, y+6, 50, nm, W_, 'start')+t(110+L*p+24, y+48, 38, l, Y, 'start')
sn, sw = snake(110, 740, 12.8*p, .5*p, 26, 120, ('#7fa650', '#3e5a26'))
b = shark(110, 520, 24.3*p, .78, MEG)+t(110, 655, 46, 'MEGALODON: 80 FT', W_, 'start')
b += sn+t(110+sw+24, 756, 46, 'TITANOBOA: 42 FT', W_, 'start')
b += f'<g transform="translate(0 {920-G})">'+megath(110, 6*p)+'</g>'+t(110+6*p+24, 900, 46, 'GIANT SLOTH: 20 FT', W_, 'start')
b += myriapod(110, 1020, 2.6*p, .55*p, 16, '#c97b4a', '#8a4c2a', '#7a4022')+t(110+2.6*p+24, 1036, 46, 'MILLIPEDE: 8.5 FT', W_, 'start')
b += dragon(125, 1112, .71*p, '#9be8b0', '#c9f0dc')+t(110+.71*p+24, 1126, 46, 'GRIFFINFLY: 28 IN', W_, 'start')
b += person(120, 1.75*p, W_, 1232)+t(150, 1217, 46, 'YOU: 5 FT 9', A, 'start')
add(s2, page('BRING ONE BACK', 'ALL AT THE SAME SCALE', '', b, ruler(p, 5, 'M'), False), 'So which giant would you bring BACK?')

for n, s in (('short1', s1), ('short2', s2)):
    json.dump({'format': 'short', 'style': 'clean', 'accent': '#8dc7f7', 'voice': 'am_michael', 'speed': 1.0, 'scenes': s}, open(os.path.join(HERE, n+'.json'), 'w'), ensure_ascii=False)
    print(n, len(s), 'scenes', sum(len(x['vo'].split()) for x in s), 'words')
