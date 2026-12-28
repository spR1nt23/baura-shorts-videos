"""Sealed Archive SVG kit: every helper returns an SVG fragment."""
import math, random
from html import escape
from PIL import ImageFont
import os
A = os.environ.get('MK_ASSETS', '/home/user/wt/mk_assets')
F = {'Bebas Neue': A + '/BebasNeue.ttf', 'Special Elite': A + '/special-elite.ttf'}
PAPER, INK, BRASS, RED, NIGHT, GOLD = '#d8c7a3', '#2b1d12', '#b8873b', '#8e1b1b', '#16110d', '#e0a94a'
CREAM = '#efe3c6'

def tw(s, font, size):
    return ImageFont.truetype(F[font], 200).getlength(s) * size / 200

def T(x, y, s, size=48, fill=INK, font='Special Elite', anchor='middle', maxw=None, rot=0, ls=0, op=1, extra=''):
    if maxw:
        w = tw(s, font, size) + ls * len(s)
        if w > maxw: size = size * maxw / w; ls = ls * maxw / w
    r = f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size:.1f}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}" opacity="{op}"{r} {extra}>{escape(s)}</text>'

def B(x, y, s, size=80, fill=CREAM, **k): return T(x, y, s, size, fill, 'Bebas Neue', **k)

DEFS = f'''<defs>
<radialGradient id="lamp" cx=".5" cy=".42" r=".75"><stop offset="0" stop-color="#8a5a30"/><stop offset=".5" stop-color="#4b2f1a"/><stop offset="1" stop-color="#1a0f08"/></radialGradient>
<radialGradient id="cork" cx=".5" cy=".42" r=".8"><stop offset="0" stop-color="#a87c4c"/><stop offset=".6" stop-color="#78532f"/><stop offset="1" stop-color="#38230f"/></radialGradient>
<radialGradient id="teal" cx=".5" cy=".42" r=".8"><stop offset="0" stop-color="#2d5560"/><stop offset=".6" stop-color="#17323b"/><stop offset="1" stop-color="#0a171c"/></radialGradient>
<radialGradient id="redg" cx=".5" cy=".42" r=".8"><stop offset="0" stop-color="#6d2020"/><stop offset=".6" stop-color="#3a1212"/><stop offset="1" stop-color="#170808"/></radialGradient>
<linearGradient id="nightsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1426"/><stop offset="1" stop-color="#35506e"/></linearGradient>
<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#27304f"/><stop offset=".55" stop-color="#9a5a55"/><stop offset="1" stop-color="#f0b066"/></linearGradient>
<linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d86a0"/><stop offset="1" stop-color="#f3d9a8"/></linearGradient>
<linearGradient id="pap" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1e6cb"/><stop offset="1" stop-color="#d2bf97"/></linearGradient>
<linearGradient id="man" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9ad63"/><stop offset="1" stop-color="#b08040"/></linearGradient>
<linearGradient id="leath" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a5d2f"/><stop offset="1" stop-color="#5e3417"/></linearGradient>
<linearGradient id="plas" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f4efe4"/><stop offset="1" stop-color="#a59d8c"/></linearGradient>
<linearGradient id="cop" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c98a55"/><stop offset=".5" stop-color="#7d9a80"/><stop offset="1" stop-color="#4f7a6c"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#ffe0a0" stop-opacity=".75"/><stop offset="1" stop-color="#ffe0a0" stop-opacity="0"/></radialGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="12"/></filter>
</defs>'''

def G(s, x=0, y=0, sc=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({sc})">{s}</g>'
def R(x, y, w, h, fill, rx=0, st='', sw=0, op=1, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" opacity="{op}"' + (f' stroke="{st}" stroke-width="{sw}"' if st else '') + f' {extra}/>'
def C(x, y, r, fill, st='', sw=0, op=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" opacity="{op}"' + (f' stroke="{st}" stroke-width="{sw}"' if st else '') + '/>'
def P(d, fill='none', st='', sw=0, op=1, extra=''): return f'<path d="{d}" fill="{fill}" opacity="{op}"' + (f' stroke="{st}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if st else '') + f' {extra}/>'
def L(x1, y1, x2, y2, st, sw=6, dash='', op=1): return P(f'M{x1} {y1}L{x2} {y2}', 'none', st, sw, op, f'stroke-dasharray="{dash}"' if dash else '')
def shadow(x, y, w, h, op=.45): return f'<rect x="{x+10}" y="{y+16}" width="{w}" height="{h}" fill="#000" opacity="{op}" filter="url(#sh)"/>'

def svg(body, long=True):
    W, H = (1920, 1080) if long else (1080, 1920)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{DEFS}{body}</svg>'

def desk(long=True, kind='lamp'):
    W, H = (1920, 1080) if long else (1080, 1920); rnd = random.Random(4)
    s = R(0, 0, W, H, f'url(#{kind})')
    if kind == 'lamp':
        for i in range(1, 9):
            y = H * i / 8; s += L(0, y, W, y, '#000', 4, op=.22)
            for _ in range(3):
                x = rnd.uniform(0, W); yy = y - rnd.uniform(20, H / 8 - 20); s += P(f'M{x} {yy}q120 -10 260 4', 'none', '#000', 3, .13)
    elif kind == 'cork':
        for _ in range(260): s += C(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 5), rnd.choice(['#3a240f', '#d9ac74']), op=.25)
    else:
        for i in range(1, 16): s += L(0, H * i / 16, W, H * i / 16, '#fff', 1, op=.06)
        for i in range(1, 24): s += L(W * i / 24, 0, W * i / 24, H, '#fff', 1, op=.06)
    # bottom shade under captions
    return s

def paper(w, h, fill='url(#pap)', lines=0):
    s = shadow(-w/2, -h/2, w, h) + R(-w/2, -h/2, w, h, fill, 3)
    for i in range(lines): s += R(-w*.4, -h*.3 + i*h*.6/max(lines, 1), w*(.8 if i % 3 != 2 else .55), max(5, h*.012), INK, op=.35)
    return s

def note(x, y, w, rows, rot=0, size=50, head=None, gap=1.35, fill='url(#pap)', col=INK):
    """paper card with auto height; rows = list of str or (str,color)"""
    hh = size*1.75 if head else 0
    h = len(rows)*size*gap + size*1.1 + hh
    s = paper(w, h, fill); yy = -h/2 + size*1.25
    if head:
        s += B(0, yy + size*.35, head, size*1.45, RED, maxw=w*.88); yy += hh
    for r in rows:
        t, c = r if isinstance(r, tuple) else (r, col)
        s += T(0, yy, t, size, c, maxw=w*.88); yy += size*gap
    return G(s, x, y, 1, rot)

def stamp(x, y, s, size=90, rot=-9, col=RED, bg=False):
    w = tw(s, 'Bebas Neue', size) + 4*len(s) + size*.7; h = size*1.25
    return G((R(-w/2, -h/2, w, h, CREAM, 8, op=.9) if bg else '') + R(-w/2, -h/2, w, h, 'none', 8, col, size*.08) + B(2, size*.37, s, size, col, ls=4), x, y, 1, rot)

def folder(x, y, w, h, rot=0, tab=''):
    s = shadow(-w/2, -h/2, w, h) + P(f'M{-w/2} {-h/2}h{w*.38}l40 46h{w*.62-40}v{h-46}h{-w}z', '#8f662f') + P(f'M{-w/2} {-h/2+14}h{w*.36}l40 46h{w*.64-40}v{h-60}h{-w}z', 'url(#man)')
    if tab: s += T(-w/2+30, -h/2+52, tab, 32, INK, anchor='start', maxw=w*.33)
    return G(s, x, y, 1, rot)

def pin(x, y, c=RED): return C(x+4, y+7, 13, '#000', op=.35) + C(x, y, 14, c) + C(x-4, y-5, 4, '#fff', op=.6)
def string(pts, c='#c22b2b'): return P('M' + 'L'.join(f'{a} {b}' for a, b in pts), 'none', c, 5)

def person(x, y, sc=1, col='#120e0b', hat=False, bag=False, dress=False, flip=1):
    s = C(0, -250, 34, col) + R(-12, -225, 24, 30, col)
    if dress: s += P('M-40 -200Q0 -214 40 -200L46 -120L30 -100L70 40H-70L-30 -100L-46 -120z', col) + R(-26, 30, 16, 80, col) + R(10, 30, 16, 80, col) + P('M-36 -262a38 38 0 0 1 72 0l4 44h-14v-30h-52v30h-14z', col)
    else: s += P('M-52 -190Q0 -215 52 -190L60 -40H46L42 -30V110H8V-10H-8V110H-42V-30L-46 -40H-60z', col)
    if hat: s += R(-54, -278, 108, 10, col, 5) + P('M-32 -276V-306Q0 -318 32 -306V-276z', col)
    if bag: s += R(50, -30, 84, 62, col, 6) + P('M76 -30v-16h32v16', 'none', col, 7)
    return f'<g transform="translate({x} {y}) scale({sc*flip} {sc})">{s}</g>'

def seated(x, y, sc=1, col='#120e0b', arm=False):
    """man leaning against a wall, legs out, feet crossed"""
    s = C(-20, -150, 32, col) + P('M-58 -122Q-20 -136 14 -118L40 -20L250 -22Q268 -24 272 -52L290 -50Q296 -8 270 2L-50 6Q-74 -50 -58 -122z', col)
    s += P('M200 -10L268 -30L262 -66L280 -68L292 -16L210 6z', col)
    if arm: s += P('M0 -100L96 -178', 'none', col, 24)
    else: s += P('M0 -100L52 -40L96 -32', 'none', col, 22)
    return G(s, x, y, sc)

def beach(sky='dusk', long=True, wall=True):
    W, H = (1920, 1080) if long else (1080, 1920); hz = H*.42; rnd = random.Random(8)
    sea = {'dusk': '#5b4a66', 'dawn': '#6fa0ab', 'nightsky': '#1b2f45'}[sky]; sand = {'dusk': '#a3764e', 'dawn': '#dcc08c', 'nightsky': '#4a4238'}[sky]
    s = R(0, 0, W, hz+2, f'url(#{sky})')
    if sky == 'nightsky':
        for _ in range(70): s += C(rnd.uniform(0, W), rnd.uniform(0, hz*.8), rnd.uniform(1, 3.4), '#fff', op=.7)
        s += C(W*.78, hz*.32, 52, '#f2e6c0') + C(W*.78, hz*.32, 150, 'url(#glow)', op=.5)
    else: s += C(W*.66, hz*(.96 if sky == 'dusk' else .7), 70, '#ffe3a3') + C(W*.66, hz*(.96 if sky == 'dusk' else .7), 260, 'url(#glow)')
    s += R(0, hz, W, H*.2, sea)
    for i in range(6): s += P(f'M{-50+i*40} {hz+16+i*24}' + 'q40 -12 80 0t80 0'*14, 'none', '#fff', 3, .22)
    s += P(f'M0 {hz+H*.15}Q{W*.3} {hz+H*.12} {W*.55} {hz+H*.16}T{W} {hz+H*.14}V{H}H0z', sand) + P(f'M0 {hz+H*.15}Q{W*.3} {hz+H*.12} {W*.55} {hz+H*.16}T{W} {hz+H*.14}', 'none', '#fff', 8, .5)
    for _ in range(90): s += C(rnd.uniform(0, W), rnd.uniform(hz+H*.2, H), rnd.uniform(1.5, 4), '#000', op=.18)
    return s

def wallscene(sky='dusk', man=True, arm=False):
    """long-format: sea wall on the left with stairs, man leaning on it"""
    s = beach(sky); wc = {'dusk': '#4d3b3a', 'dawn': '#8d8272', 'nightsky': '#25262c'}[sky]
    s += P('M0 330H560L620 830H0z', wc) + P('M0 330H560V356H0z', '#fff', op=.15)
    for j in range(5):
        for i in range(6): x0 = i*110-(j % 2)*55; s += R(x0, 372+j*92, min(100, 560+j*10-x0), 82, '#000', 4, op=.13)
    if man: s += f'<ellipse cx="790" cy="826" rx="250" ry="22" fill="#000" opacity=".35"/>' + seated(690, 820, 1.5, arm=arm)
    return s

def clock(x, y, r, h, m, sc=1):
    s = C(8, 12, r+14, '#000', op=.35) + C(0, 0, r+14, BRASS) + C(0, 0, r, CREAM)
    for i in range(12):
        a = math.radians(i*30); s += L(math.sin(a)*r*.82, -math.cos(a)*r*.82, math.sin(a)*r*.93, -math.cos(a)*r*.93, INK, r*.045)
    a = math.radians((h % 12+m/60)*30); b = math.radians(m*6)
    s += L(0, 0, math.sin(a)*r*.5, -math.cos(a)*r*.5, INK, r*.08) + L(0, 0, math.sin(b)*r*.75, -math.cos(b)*r*.75, RED, r*.05) + C(0, 0, r*.07, INK)
    return G(s, x, y, sc)

def ticket(x, y, w, h, rows, rot=0, col='#e6d3a0', size=44):
    s = shadow(-w/2, -h/2, w, h) + R(-w/2, -h/2, w, h, col, 10) + L(w/2-70, -h/2+8, w/2-70, h/2-8, INK, 3, '8 10', .6)
    yy = -h/2 + (h - len(rows)*size*1.25)/2 + size*.95
    for r in rows: s += T(-34, yy, r, size, INK, maxw=w-130); yy += size*1.25
    return G(s, x, y, 1, rot)

def suitcase(x, y, sc=1, open_=False):
    if not open_:
        s = shadow(-330, -200, 660, 420) + P('M-90 -200V-250Q-90 -270 -70 -270H70Q90 -270 90 -250V-200', 'none', '#3c200d', 24)
        s += R(-330, -200, 660, 420, 'url(#leath)', 26) + R(-330, 0, 660, 12, '#3c200d') + ''.join(R(a, -200, 40, 420, '#43240f', op=.75) for a in (-230, 190)) + ''.join(R(a, -22, 64, 54, BRASS, 6) for a in (-242, 178))
        for a, b in ((-330, -200), (290, -200), (-330, 180), (290, 180)): s += R(a, b, 40, 40, '#3c200d', 10)
    else:
        s = shadow(-420, -330, 840, 640) + R(-420, -330, 840, 300, '#5e3417', 26) + R(-395, -308, 790, 262, '#c9b084', 14) + R(-420, -40, 840, 350, 'url(#leath)', 26) + R(-392, -14, 784, 298, '#3b2413', 14)
    return G(s, x, y, sc)

def tie(x, y, sc=1, rot=0, label=''):
    s = P('M-34 -200H34L20 -150H-20z', '#5b2a2a') + P('M-20 -150H20L62 150L0 220L-62 150z', '#7a3535') + ''.join(L(-50+i*5, 120-i*60, 40-i*4, 70-i*55, '#d9a65a', 9, op=.7) for i in range(4))
    if label: s += R(-52, 96, 104, 50, CREAM, 4) + T(0, 134, label, 34, INK, maxw=94)
    return G(s, x, y, sc, rot)

def book(x, y, sc=1, rot=0, title=('THE', 'RUBAIYAT'), sub='OF OMAR KHAYYAM'):
    s = shadow(-190, -260, 380, 520) + R(-176, -250, 372, 510, '#e9dcbc', 4) + R(-190, -260, 376, 510, '#27504b', 8) + R(-190, -260, 34, 510, '#183834', 8) + R(-136, -236, 300, 462, 'none', 4, GOLD, 5)
    s += ''.join(B(14, -110+i*84, t, 82, GOLD, maxw=270) for i, t in enumerate(title)) + T(14, 40, sub, 30, GOLD, maxw=270)
    s += P('M14 80q40 40 0 90q-40 -50 0 -90z', GOLD) + P('M14 175v30', 'none', GOLD, 6)
    return G(s, x, y, sc, rot)

def openbook(x, y, sc=1, left='', right=''):
    s = shadow(-520, -300, 1040, 600) + R(-530, -300, 1060, 610, '#27504b', 14)
    s += P('M0 -270Q-260 -320 -505 -280V280Q-260 240 0 290z', 'url(#pap)') + P('M0 -270Q260 -320 505 -280V280Q260 240 0 290z', '#eadcb9') + P('M0 -270V290', 'none', '#7c6a48', 6, .6)
    return G(s+left+right, x, y, sc)

def slip(x, y, sc=1, rot=-4):
    s = '<g filter="url(#sh)" opacity=".5"><rect x="-240" y="-60" width="500" height="150"/></g>' + P('M-250 -78L-190 -86L-120 -74L-40 -88L50 -76L130 -88L200 -74L252 -84L246 -20L256 40L248 84L180 74L100 88L10 76L-80 90L-160 76L-252 86L-244 20z', '#f3e8cd') 
    s += f'<text x="0" y="26" font-family="DejaVu Serif, Liberation Serif, serif" font-style="italic" font-weight="bold" font-size="64" fill="{INK}" text-anchor="middle">Tamám Shud</text>'
    return G(s, x, y, sc, rot)

CODE = ['WRGOABABD', 'MLIAOI', 'WTBIMPANETP', 'MLIABOAIAQC', 'ITTMTSAMSTGAB']
def code(x, y, size=90, col=INK, op=1, gap=1.2, n=5):
    s = ''
    for i, l in enumerate(CODE[:n]):
        s += T(0, i*size*gap, l, size, col, op=op, ls=size*.1)
        if i == 1: w = tw(l, 'Special Elite', size)+size*.6; s += L(-w/2, i*size*gap-size*.32, w/2, i*size*gap-size*.24, RED, size*.07)
    return G(s, x, y)

def bust(x, y, sc=1):
    s = '<ellipse cx="0" cy="236" rx="260" ry="26" fill="#000" opacity=".4"/>' + P('M-230 230Q-226 90 -96 66L-60 40V-20H60V40L96 66Q226 90 230 230z', 'url(#plas)') + P('M-96 -120Q-100 -240 0 -244Q100 -240 96 -120Q92 -10 0 26Q-92 -10 -96 -120z', 'url(#plas)')
    s += P('M-98 -120Q-104 -252 0 -258Q104 -252 98 -120Q88 -190 40 -204Q-40 -214 -72 -186Q-92 -160 -98 -120z', '#8f8674') + P('M-54 -112h36M18 -112h36', 'none', '#7c7464', 8) + P('M0 -104L-12 -58H12', 'none', '#7c7464', 6) + P('M-28 -26Q0 -18 28 -26', 'none', '#7c7464', 6)
    s += R(-260, 226, 520, 40, '#5e3417', 6)
    return G(s, x, y, sc)

def magnifier(x, y, r=120, inner=''):
    return L(x+r*.7, y+r*.7, x+r*1.7, y+r*1.7, '#3c200d', 34) + C(x, y, r+12, BRASS) + C(x, y, r, '#f6eccf') + inner

def phone(x, y, sc=1):
    s = '<ellipse cx="0" cy="170" rx="230" ry="24" fill="#000" opacity=".45"/>' + P('M-190 170Q-180 10 -90 -40H90Q180 10 190 170z', '#17120f') + P('M-220 -70Q-220 -160 0 -160T220 -70V-34H120V-80Q0 -110 -120 -80V-34H-220z', '#241c17') + C(0, 66, 84, '#3a2e26') + C(0, 66, 30, CREAM)
    for i in range(10): a = math.radians(-60+i*30); s += C(math.cos(a)*58, 66+math.sin(a)*58, 11, CREAM)
    return G(s, x, y, sc)

def print_(x, y, sc=1, col=INK):
    s = ''.join(P(f'M{-i*18} {60+i*6}V{-i*6}A{i*18} {i*20} 0 0 1 {i*18} {-i*6}V{70-i*3}', 'none', col, 7, extra=f'stroke-dasharray="{60+i*17} {8+i%3*5}"') for i in range(1, 8)) + P('M0 0V70', 'none', col, 7)
    return G(s, x, y, sc)

def tube(x, y, sc=1, col='#8fc0a8', cross=False):
    s = P('M-34 -150H34V110A34 34 0 0 1 -34 110z', '#ffffff', op=.25) + P('M-28 -20H28V110A28 28 0 0 1 -28 110z', col, op=.9) + P('M-34 -150V110A34 34 0 0 0 34 110V-150M-46 -150H46', 'none', '#e9f3ee', 7)
    if cross: s += T(0, 225, 'NONE', 44, '#f1cdb8')
    return G(s, x, y, sc)

def helix(x, y, w, amp=90, n=36, c1=GOLD, c2='#7fc0c9'):
    s = ''; a = []; b = []
    for i in range(n+1):
        t = i/n; X = x+t*w; ph = t*math.pi*5
        a.append((X, y+math.sin(ph)*amp)); b.append((X, y-math.sin(ph)*amp))
        if i % 2: s += L(X, a[-1][1], X, b[-1][1], '#d8c7a3', 6, op=.6)
    pt = lambda q: 'M' + 'L'.join(f'{u:.0f} {v:.0f}' for u, v in q)
    return s + P(pt(a), 'none', c1, 14) + P(pt(b), 'none', c2, 14)

def grave(x, y, sc=1, rows=('HERE LIES', 'THE UNKNOWN', 'MAN'), flowers=False):
    s = '<ellipse cx="0" cy="250" rx="330" ry="34" fill="#000" opacity=".4"/>' + P('M-200 250V-120Q-200 -250 0 -250T200 -120V250z', '#8c8a84') + P('M-176 250V-116Q-176 -226 0 -226T176 -116V250z', '#a5a29a')
    s += ''.join(T(0, -60+i*66, r, 52, '#33312d', maxw=310) for i, r in enumerate(rows)) + R(-240, 238, 480, 34, '#6d6b66', 6)
    if flowers:
        for i, c in enumerate(('#d8574c', '#efe3c6', '#e0a94a', '#d8574c', '#efe3c6')):
            fx, fy = -90+i*44, 196-abs(2-i)*-10; s += L(fx, fy, 0, 280, '#4d6b3c', 7) + ''.join(C(fx+math.cos(k*1.256)*15, fy+math.sin(k*1.256)*15, 13, c) for k in range(5)) + C(fx, fy, 9, '#6b3d1a')
    return G(s, x, y, sc)

def news(x, y, w, h, head, rot=0, sub=''):
    s = shadow(-w/2, -h/2, w, h) + R(-w/2, -h/2, w, h, '#e4dcc8') + T(0, -h/2+58, 'EVENING NEWS', 36, INK, maxw=w*.8) + L(-w*.45, -h/2+76, w*.45, -h/2+76, INK, 4)
    s += B(0, -h/2+76+w*.13, head, w*.14, INK, maxw=w*.9)
    y0 = -h/2+76+w*.18
    if sub: s += T(0, y0+28, sub, 34, RED, maxw=w*.86); y0 += 44
    rows = int((h/2-20-y0)/22)
    for c in range(3):
        for i in range(rows): s += R(-w*.45+c*w*.31, y0+14+i*22, w*.28*(1 if i % 4 else .7), 8, INK, op=.35)
    return G(s, x, y, 1, rot)

def cross(x, y, r=90, sw=22, col='#c22b2b'): return L(x-r, y-r, x+r, y+r, col, sw) + L(x+r, y-r, x-r, y+r, col, sw)

def hatobj(x, y, sc=1): return G('<ellipse cx="0" cy="40" rx="170" ry="32" fill="#3a2c22"/>' + P('M-96 36L-84 -66Q-40 -96 0 -70Q40 -96 84 -66L96 36z', '#5a4433') + P('M-96 34L-92 0H92L96 34Q0 58 -96 34z', '#1f1712'), x, y, sc)
def wallet(x, y, sc=1): return G(R(-130, -80, 260, 170, '#6a3d1d', 16) + R(-130, -80, 260, 60, '#82502a', 16) + R(70, -30, 70, 50, '#4a2912', 10) + C(100, -5, 10, BRASS), x, y, sc)
def label(x, y, sc=1, rot=0, t='LABEL'): return G(shadow(-110, -50, 220, 100) + R(-110, -50, 220, 100, CREAM, 6) + ''.join(L(-104+i*26, a, -92+i*26, a, INK, 3, op=.6) for i in range(9) for a in (-42, 42)) + T(0, 14, t, 40, INK, maxw=190), x, y, sc, rot)

def shoe(x, y, sc=1): return G('<ellipse cx="20" cy="84" rx="230" ry="18" fill="#000" opacity=".4"/>' + P('M-190 60V-60Q-150 -90 -90 -70Q-40 -10 60 0Q190 10 200 60z', '#5a2c14') + P('M-196 58H206V80H-196z', '#1e100a') + P('M-60 -48L-20 -66M-30 -26L8 -46M4 -10L36 -30', 'none', CREAM, 7) + P('M80 14Q150 20 172 42', 'none', '#fff', 9, .65) + P('M-170 -50Q-172 0 -166 40', 'none', '#fff', 7, .35), x, y, sc)

def globe(x, y, r=200):
    s = C(0, 0, r, '#2f6673') + ''.join(f'<ellipse cx="0" cy="0" rx="{r*k}" ry="{r}" fill="none" stroke="#fff" stroke-width="3" opacity=".35"/>' for k in (.35, .7)) + ''.join(L(-r*math.cos(math.asin(k)), r*k, r*math.cos(math.asin(k)), r*k, '#fff', 3, op=.35) for k in (-.5, 0, .5))
    s += P(f'M{-r*.7} {-r*.4}q{r*.3} {-r*.4} {r*.6} {-r*.1}q{-r*.1} {r*.4} {-r*.35} {r*.5}z', PAPER, op=.85) + P(f'M{r*.25} {r*.25}q{r*.25} {-r*.15} {r*.4} {r*.05}q{-r*.05} {r*.3} {-r*.3} {r*.3}z', PAPER, op=.95)
    return G(C(10, 16, r, '#000', op=.4)+s, x, y)

def coast(pins=(), extra=''):
    """schematic Adelaide coast map, long format"""
    s = R(0, 0, 1920, 1080, '#cdb98d') + P('M0 0H760Q700 160 740 300T700 560T760 800T720 1080H0z', '#5f8b93') + P('M760 0Q700 160 740 300T700 560T760 800T720 1080', 'none', '#f1e6cb', 12)
    for i in range(7): s += P(f'M{80+i%3*60} {110+i*140}q40 -14 80 0t80 0t80 0', 'none', '#fff', 4, .35)
    for a in range(5): s += L(820, 130+a*190, 1920, 90+a*200, '#a38f62', 5, op=.55)
    for a in range(6): s += L(880+a*180, 0, 850+a*190, 1080, '#a38f62', 5, op=.55)
    s += T(330, 560, 'GULF ST VINCENT', 44, '#e9f0ea', rot=-78, ls=4) + R(24, 24, 1872, 1032, 'none', 0, INK, 6, .5)
    for x, y, t, c in pins:
        s += pin(x, y, c) + G(R(26, -40, tw(t, 'Bebas Neue', 60)+36, 74, INK, 8) + B(44, 19, t, 60, CREAM, anchor='start'), x, y)
    return s + extra

def arrow(x1, y1, x2, y2, col=RED, sw=12, dash=''):
    a = math.atan2(y2-y1, x2-x1); h = sw*2.6
    return L(x1, y1, x2, y2, col, sw, dash) + P(f'M{x2+math.cos(a)*h*.6} {y2+math.sin(a)*h*.6}L{x2+math.cos(a+2.4)*h} {y2+math.sin(a+2.4)*h}L{x2+math.cos(a-2.4)*h} {y2+math.sin(a-2.4)*h}z', col)

def idcard(x, y, name, rows, rot=0, sc=1, st=None, dress=False, hat=False):
    s = paper(420, 560) + R(-120, -240, 240, 250, '#b7a47c') + f'<clipPath id="ic{abs(hash((name,x)))%99999}"><rect x="-120" y="-240" width="240" height="250"/></clipPath><g clip-path="url(#ic{abs(hash((name,x)))%99999})">' + person(0, 118, 1.15, '#3b2c20', hat=hat, dress=dress) + '</g>' + B(0, 90, name, 70, INK, maxw=380)
    s += ''.join(T(0, 140+i*44, r, 34, INK, maxw=380) for i, r in enumerate(rows))
    if st: s += stamp(20, -40, st, 80, -14)
    return G(s, x, y, sc, rot)
