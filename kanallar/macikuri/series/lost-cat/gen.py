#!/usr/bin/env python3
"""Lost Cat — sahne SVG üreticisi (bileşenler yeniden kullanılır).
python3 gen.py -> mekân SVG'leri + ep01/ep02 sahneleri.
Sonraki bölümler: `from gen import *` ile gen_epXX.py yaz."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))

DEFS = '''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05040b"/><stop offset=".6" stop-color="#131a2c"/><stop offset="1" stop-color="#22284a"/></linearGradient>
<linearGradient id="road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1e2a"/><stop offset="1" stop-color="#0a0b12"/></linearGradient>
<radialGradient id="warm" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#f4ff9a" stop-opacity=".55"/><stop offset="1" stop-color="#f4ff9a" stop-opacity="0"/></radialGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#a8ffd0" stop-opacity=".45"/><stop offset="1" stop-color="#a8ffd0" stop-opacity="0"/></radialGradient>
<radialGradient id="blueg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#7fb0ff" stop-opacity=".45"/><stop offset="1" stop-color="#7fb0ff" stop-opacity="0"/></radialGradient>
<radialGradient id="redg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ff3b3b" stop-opacity=".7"/><stop offset="1" stop-color="#ff3b3b" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".45" r=".7"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".8"/></radialGradient>
<radialGradient id="shade" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#04040a" stop-opacity=".85"/><stop offset="1" stop-color="#04040a" stop-opacity="0"/></radialGradient>
<linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9ffe9" stop-opacity=".38"/><stop offset="1" stop-color="#d9ffe9" stop-opacity=".03"/></linearGradient>
<clipPath id="photo"><rect x="-130" y="-120" width="260" height="240"/></clipPath>
</defs>'''


def svg(body, vig=True):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">' + DEFS + body +
            ('<rect width="1080" height="1920" fill="url(#vig)"/>' if vig else '') + '</svg>')


def text(x, y, s, size, fill, font='Bebas Neue', anchor='middle', extra=''):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" font-size="{size}" fill="{fill}" {extra}>{s}</text>'


# ---------------- Biscuit ----------------
def cat(x, y, s=1.0, look='front', alert=False):
    """Oturan turuncu kedi; (x,y) = alt orta. Tek beyaz pati sağda. look: front|side (gözler sağa)."""
    dx = 7 if look == 'side' else 0
    pw = 9 if alert else 4.5
    eyes = ''.join(f'<ellipse cx="{ex}" cy="-214" rx="17" ry="{18 if alert else 14}" fill="#d9f06a"/>'
                   f'<ellipse cx="{ex + dx}" cy="-214" rx="{pw}" ry="13" fill="#0a0a08"/><circle cx="{ex + dx + 4}" cy="-220" r="3" fill="#fff"/>' for ex in (-30, 30))
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<ellipse cx="0" cy="0" rx="130" ry="18" fill="#000" opacity=".35"/>'
            '<path d="M70 -16 Q170 -10 160 -80 Q152 -124 186 -138" stroke="#d9812e" stroke-width="30" fill="none" stroke-linecap="round"/>'
            '<path d="M150 -52 l28 6 M148 -92 l26 -8" stroke="#a8561a" stroke-width="9" stroke-linecap="round"/>'
            '<path d="M-56 -160 Q-112 -70 -86 -4 H86 Q112 -70 56 -160Z" fill="#d9812e"/>'
            '<path d="M-30 -140 Q0 -20 30 -140Z" fill="#edb06a"/>'
            '<path d="M-88 -80 l30 8 M-94 -52 l30 6 M88 -80 l-30 8 M94 -52 l-30 6" stroke="#a8561a" stroke-width="10" stroke-linecap="round"/>'
            '<path d="M-44 -86 V-14 M44 -86 V-14" stroke="#c06f24" stroke-width="38" stroke-linecap="round"/>'
            '<ellipse cx="-44" cy="-8" rx="27" ry="16" fill="#d9812e"/><path d="M44 -40 V-14" stroke="#f3efe6" stroke-width="38" stroke-linecap="round"/><ellipse cx="44" cy="-8" rx="28" ry="17" fill="#f3efe6"/>'
            '<path d="M36 -4 v-10 M50 -4 v-10" stroke="#b8b0a0" stroke-width="3"/>'
            '<path d="M-74 -236 L-70 -318 L-22 -272Z M74 -236 L70 -318 L22 -272Z" fill="#d9812e"/>'
            '<path d="M-62 -254 L-60 -296 L-34 -270Z M62 -254 L60 -296 L34 -270Z" fill="#7a3a2a"/>'
            '<ellipse cx="0" cy="-212" rx="82" ry="70" fill="#d9812e"/>'
            '<path d="M0 -280 V-252 M-20 -276 L-16 -252 M20 -276 L16 -252 M-80 -208 l26 4 M-76 -188 l24 0 M80 -208 l-26 4 M76 -188 l-24 0" stroke="#a8561a" stroke-width="9" stroke-linecap="round"/>'
            + eyes +
            '<ellipse cx="0" cy="-178" rx="26" ry="17" fill="#edb06a"/><path d="M-8 -190 H8 L0 -181Z" fill="#7a3a2a"/><path d="M0 -181 V-174 M-13 -170 Q-6 -164 0 -174 Q6 -164 13 -170" stroke="#5a2a1a" stroke-width="3.5" fill="none"/>'
            '<path d="M-34 -178 L-96 -188 M-34 -172 L-94 -168 M34 -178 L96 -188 M34 -172 L94 -168" stroke="#f3efe6" stroke-width="2.5" opacity=".8"/>'
            '<path d="M-54 -150 Q0 -124 54 -150" stroke="#c22a2a" stroke-width="15" fill="none"/>'
            '<circle cx="0" cy="-120" r="17" fill="#e0c25a" stroke="#7a6420" stroke-width="3"/></g>')


# ---------------- ilan ----------------
def blanket(w, h, step=26):
    cols = ['#7a2f3a', '#d8c9a0', '#35557a']
    return ''.join(f'<rect x="{i * step}" y="0" width="{step}" height="{h}" fill="{cols[i % 3]}"/>' for i in range(int(w / step)))


def cat_photo():
    """İlandaki fotoğraf: benim yatağım, çizgili battaniye, mavi pencere. 260x240, merkez 0,0."""
    return ('<g clip-path="url(#photo)"><rect x="-130" y="-120" width="260" height="240" fill="#2a2636"/>'
            '<rect x="-50" y="-112" width="100" height="112" fill="#3f66a8"/><path d="M0 -112 V0 M-50 -58 H50" stroke="#e4e0d8" stroke-width="7"/><rect x="-50" y="-112" width="100" height="112" fill="none" stroke="#e4e0d8" stroke-width="8"/>'
            f'<g transform="translate(-130,58)">{blanket(286, 70, 22)}</g>' + cat(0, 98, 0.56) +
            '</g><rect x="-130" y="-120" width="260" height="240" fill="none" stroke="#2a2018" stroke-width="5"/>')


def poster(x, y, s=1.0, rot=0, photo=None, title='LOST CAT', line='ANSWERS TO BISCUIT', dim=0):
    """İlan 340x480, merkez (x,y)."""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            '<rect x="-164" y="-232" width="340" height="480" fill="#000" opacity=".4"/>'
            '<path d="M-170 -240 H170 V214 L144 240 H-170Z" fill="#e8dfc8"/><path d="M170 214 L144 214 V240Z" fill="#b8ac8c"/>'
            '<path d="M-170 80 H170 M20 -240 V240" stroke="#cfc4a4" stroke-width="3"/>'
            + text(0, -152, title, 96, '#a8231f') + f'<g transform="translate(0,-14)">{photo or cat_photo()}</g>' +
            text(0, 154, line, 40, '#1a1410') + text(0, 212, '555-0142', 58, '#1a1410') +
            '<rect x="-30" y="-256" width="60" height="30" fill="#d9ffe9" opacity=".5"/>' +
            (f'<path d="M-170 -240 H170 V214 L144 240 H-170Z" fill="#05060c" opacity="{dim}"/>' if dim else '') + '</g>')


def poster_back(rules):
    o = ('<rect width="1080" height="1920" fill="#0f0c10"/>' + ''.join(f'<path d="M0 {150 + i * 220} H1080" stroke="#1a141a" stroke-width="8"/>' for i in range(9)) +
         '<circle cx="540" cy="800" r="720" fill="url(#warm)" opacity=".5"/>'
         '<g transform="rotate(2 540 800)"><rect x="160" y="272" width="790" height="1000" fill="#000" opacity=".5"/><rect x="145" y="255" width="790" height="1000" fill="#e8dfc8"/>'
         '<path d="M145 590 H935 M145 925 H935 M540 255 V1255" stroke="#d3c8a8" stroke-width="4"/>'
         '<g opacity=".07" transform="translate(1080,0) scale(-1,1)">' + text(540, 460, 'LOST CAT', 210, '#a8231f') + '</g>' +
         text(540, 345, 'IF THE CAT PICKED YOU', 54, '#2a1a1a', 'Special Elite'))
    y = 460
    for no, lines, hot in rules:
        o += text(195, y, f'{no}.', 62, '#a8231f', 'Special Elite', 'start')
        for ln in lines:
            o += text(275, y, ln, 46, '#a8231f' if hot else '#1a1a2a', 'Special Elite', 'start')
            y += 70
        y += 52
    return o + text(890, 1215, '— Cass', 50, '#2a1a1a', 'Special Elite', 'end') + '</g>'


# ---------------- karakterler ----------------
def bell(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -44 V-26" stroke="#7a6420" stroke-width="7"/>'
            '<circle cx="0" cy="0" r="30" fill="#e0c25a"/><path d="M-30 4 H30" stroke="#7a6420" stroke-width="6"/><circle cx="0" cy="15" r="6" fill="#3a2c08"/><path d="M0 18 V30" stroke="#3a2c08" stroke-width="5"/><ellipse cx="-11" cy="-13" rx="7" ry="5" fill="#fff6c0"/></g>')


def owner_head(x, y, s=1.0, tilt=-16):
    """Kâğıttan yaka, çok uzun boyun, yana eğik baş, kırmızı gözler."""
    return (f'<g transform="translate({x},{y}) rotate({tilt}) scale({s})"><circle cx="0" cy="0" r="190" fill="url(#redg)" opacity=".6"/>'
            '<path d="M-14 60 L-22 230 H22 L14 60Z" fill="#050406"/>'
            '<path d="M0 -112 Q66 -108 62 -20 Q56 78 0 104 Q-56 78 -62 -20 Q-66 -108 0 -112Z" fill="#050406"/>'
            '<path d="M-50 -70 L-70 -130 L-34 -98 M10 -108 L16 -160 L34 -98 M-14 -110 L-26 -158 L-34 -98" fill="#050406" stroke="#050406" stroke-width="6"/>'
            '<circle cx="-26" cy="-14" r="20" fill="#ff3b3b"/><circle cx="28" cy="-14" r="20" fill="#ff3b3b"/><circle cx="-26" cy="-14" r="6" fill="#200"/><circle cx="28" cy="-14" r="6" fill="#200"/>'
            '<path d="M-22 52 Q0 38 22 52" stroke="#7a1a1a" stroke-width="4" fill="none"/></g>')


def owner(x, y, s=1.0, dark=0.35, arm=True):
    """Tam boy ~1000 birim; (x,y) ayak. Palto = eski kayıp ilanları."""
    import random
    r = random.Random(4)
    sheets = ''
    words = ['LOST', 'MISSING', 'LOST DOG', 'LOST', 'LOST CAT', 'MISSING', 'LOST']
    n = 0
    for row in range(9):
        w = 62 + row * 13
        for cx in ((-w * .55, w * .55) if row % 2 else (-w * .8, 0, w * .8)):
            c = r.choice(['#cfc4a4', '#b8ac8c', '#d8ceb0', '#a89a78'])
            sheets += (f'<g transform="translate({cx:.0f},{-690 + row * 78}) rotate({r.randint(-13, 13)})"><rect x="-44" y="-50" width="88" height="112" fill="{c}" stroke="#4a4030" stroke-width="2"/>'
                       + text(0, -20, words[n % 7], 24, '#7a231f') + '<rect x="-26" y="-10" width="52" height="42" fill="#3a3630"/></g>')
            n += 1
    a = ('<path d="M58 -690 Q210 -560 170 -350 L196 -240" stroke="#050406" stroke-width="24" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         '<path d="M196 -240 l-14 60 M196 -240 l4 66 M196 -240 l24 56" stroke="#050406" stroke-width="8" stroke-linecap="round"/>' + bell(200, -140, 0.95)) if arm else ''
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-40 -120 L-46 0 M40 -120 L46 0" stroke="#050406" stroke-width="22"/>'
            '<path d="M-58 -690 Q-200 -540 -164 -300 L-180 -190 l-18 60 M-180 -190 l2 66 M-180 -190 l22 54" stroke="#050406" stroke-width="22" fill="none" stroke-linecap="round"/>'
            '<path d="M-60 -730 Q-90 -400 -160 -40 L160 -40 Q90 -400 60 -730Z" fill="#050406"/>' + sheets +
            f'<path d="M-66 -750 Q-120 -400 -190 0 L190 0 Q120 -400 66 -750Z" fill="#05060c" opacity="{dark}"/>' + a + owner_head(0, -930, 0.95) + '</g>')


def kid(x, y, s=1.0, view='front', mood='calm', bag=True, beam=None, phone=False):
    """Anlatıcı ~400 birim; kırmızı bere, lacivert şişme mont, reflektör şerit, krem çanta."""
    legs = ('<path d="M-26 -140 V-10 M26 -140 V-10" stroke="#3a3d45" stroke-width="38"/><path d="M-50 -4 H-8 M8 -4 H50" stroke="#15151a" stroke-width="20" stroke-linecap="round"/>')
    coat = ('<path d="M-70 -262 Q0 -296 70 -262 L82 -118 Q0 -100 -82 -118Z" fill="#2b3f66"/><path d="M-74 -222 Q0 -206 74 -222 M-79 -152 Q0 -134 79 -152" stroke="#1e2d4c" stroke-width="6" fill="none"/>'
            '<path d="M-77 -188 Q0 -170 77 -188" stroke="#e8efc0" stroke-width="13" fill="none"/>')
    strap = ('<path d="M-56 -262 L58 -140" stroke="#b8ac88" stroke-width="13"/><rect x="34" y="-160" width="84" height="76" rx="8" fill="#d8ceb0"/><path d="M50 -160 l6 -26 h16 l-4 26 M76 -160 l8 -22 h14 l-6 22" fill="#efeadc" stroke="#8a8060" stroke-width="2"/>') if bag else ''
    if view == 'back':
        return (f'<g transform="translate({x},{y}) scale({s})">' + legs + coat + strap +
                '<path d="M-64 -250 Q-108 -190 -78 -140 M64 -250 Q108 -190 78 -140" stroke="#2b3f66" stroke-width="36" fill="none" stroke-linecap="round"/>'
                '<ellipse cx="0" cy="-326" rx="46" ry="52" fill="#c9b8a6"/><path d="M-50 -316 Q-56 -396 0 -398 Q56 -396 50 -316 Q0 -296 -50 -316Z" fill="#a83a32"/><path d="M-51 -322 Q0 -300 51 -322" stroke="#7a2620" stroke-width="16" fill="none"/><circle cx="0" cy="-402" r="14" fill="#c9554c"/></g>')
    scared = mood == 'scared'
    eyes = ''.join(f'<circle cx="{e}" cy="-322" r="{12 if scared else 9}" fill="#fff"/><circle cx="{e}" cy="{-322 if scared else -320}" r="{4 if scared else 5}" fill="#111"/>' for e in (-17, 17))
    brows = '<path d="M-32 -340 l20 -7 M32 -340 l-20 -7" stroke="#4a3426" stroke-width="5" stroke-linecap="round"/>' if scared else '<path d="M-28 -338 h18 M28 -338 h-18" stroke="#4a3426" stroke-width="5" stroke-linecap="round"/>'
    mouth = '<ellipse cx="0" cy="-290" rx="9" ry="12" fill="#2a1010"/>' if scared else '<path d="M-10 -292 H10" stroke="#5a3a30" stroke-width="4"/>'
    arms = ('<path d="M-64 -250 Q-108 -190 -78 -140" stroke="#2b3f66" stroke-width="36" fill="none" stroke-linecap="round"/><circle cx="-76" cy="-132" r="15" fill="#c9b8a6"/>')
    if phone:
        arms += '<path d="M64 -250 Q122 -214 66 -300" stroke="#2b3f66" stroke-width="34" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="58" cy="-312" r="16" fill="#c9b8a6"/><rect x="44" y="-354" width="18" height="70" rx="5" fill="#0c0c10"/><path d="M44 -350 v60" stroke="#a8ffd0" stroke-width="4"/>'
    else:
        arms += '<path d="M64 -250 Q108 -190 78 -140" stroke="#2b3f66" stroke-width="36" fill="none" stroke-linecap="round"/><circle cx="76" cy="-132" r="15" fill="#c9b8a6"/>'
    return (f'<g transform="translate({x},{y}) scale({s})">' + legs + coat + strap + arms +
            '<ellipse cx="0" cy="-320" rx="46" ry="54" fill="#c9b8a6"/><path d="M-50 -336 Q-54 -400 0 -400 Q54 -400 50 -336 Q0 -356 -50 -336Z" fill="#a83a32"/><path d="M-51 -338 Q0 -358 51 -338" stroke="#7a2620" stroke-width="16" fill="none"/><circle cx="0" cy="-404" r="14" fill="#c9554c"/>'
            + eyes + brows + mouth + '</g>')


def rider_back(x, y, s=1.0):
    """Bisikletle arkadan giden anlatıcı."""
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="4" rx="90" ry="14" fill="#000" opacity=".5"/>'
            '<rect x="-13" y="-170" width="26" height="172" rx="13" fill="#0a0a0e" stroke="#4a4d58" stroke-width="4"/><path d="M-40 -110 H40" stroke="#4a4d58" stroke-width="8"/><circle cx="0" cy="-186" r="12" fill="#ff3b3b"/><circle cx="0" cy="-186" r="46" fill="url(#redg)"/>'
            '<path d="M-30 -230 Q-74 -160 -44 -92 M30 -230 Q74 -170 44 -126" stroke="#3a3d45" stroke-width="36" fill="none" stroke-linecap="round"/><path d="M-60 -84 h34 M28 -116 h34" stroke="#15151a" stroke-width="18" stroke-linecap="round"/>'
            '<path d="M-130 -330 H-96 M96 -330 H130" stroke="#15151a" stroke-width="16" stroke-linecap="round"/>'
            '<g transform="translate(0,-110)">' + kid(0, 0, 1, 'back').split('stroke-linecap="round"/>', 1)[1].rsplit('</g>', 1)[0].replace('Q-108 -190 -78 -140', 'Q-120 -250 -112 -222').replace('Q108 -190 78 -140', 'Q120 -250 112 -222') + '</g></g>')


# ---------------- mekânlar ----------------
def lamp(x, y, h, side=1, on=True):
    """Sokak lambası; (x,y) = taban, side=+1 kol sağa."""
    k = h / 700
    lx, ly = x + side * 120 * k, y - h + 34 * k
    o = (f'<path d="M{x} {y} V{y - h + 40 * k} Q{x} {y - h} {x + side * 60 * k} {y - h} H{lx}" stroke="#0a0b12" stroke-width="{20 * k}" fill="none"/>'
         f'<path d="M{x - 14 * k} {y} h{28 * k} v{-60 * k} h{-28 * k}Z" fill="#0a0b12"/><path d="M{lx - 44 * k} {ly} L{lx - 24 * k} {ly - 36 * k} H{lx + 24 * k} L{lx + 44 * k} {ly}Z" fill="#0a0b12"/>')
    if on:
        o += (f'<path d="M{lx - 40 * k} {ly} L{lx - 230 * k} {y + 20 * k} H{lx + 230 * k} L{lx + 40 * k} {ly}Z" fill="url(#cone)"/><ellipse cx="{lx}" cy="{y + 20 * k}" rx="{230 * k}" ry="{34 * k}" fill="#d9ffe9" opacity=".16"/>'
              f'<ellipse cx="{lx}" cy="{ly}" rx="{40 * k}" ry="{11 * k}" fill="#f0fff6"/><circle cx="{lx}" cy="{ly}" r="{170 * k}" fill="url(#glow)"/>')
    else:
        o += f'<ellipse cx="{lx}" cy="{ly}" rx="{40 * k}" ry="{10 * k}" fill="#2a2e38"/>'
    return o


def dark_house(x, y, w, h, flip=False, win=False):
    c = '#0b0d17'
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}"/><path d="M{x - w * .1} {y - h} L{x + w * .5} {y - h * 1.5} L{x + w * 1.1} {y - h}Z" fill="#080912"/>'
            f'<path d="M{x - w * .1} {y - h} L{x + w * .5} {y - h * 1.5} L{x + w * 1.1} {y - h}" stroke="#aebad0" stroke-width="{w * .03}" fill="none" opacity=".5"/>'
            + ''.join(f'<rect x="{x + w * a}" y="{y - h * b}" width="{w * .2}" height="{h * .22}" fill="{"#f4ff9a" if win and i == 0 else "#171c2e"}"/>' for i, (a, b) in enumerate([(.16, .8), (.62, .8), (.16, .4)]))
            + f'<rect x="{x + w * .6}" y="{y - h * .42}" width="{w * .22}" height="{h * .42}" fill="#141726"/>')


def street(lights=(1, 1, 1, 1), last=True):
    """Marrow Lane, ufuk y=860. lights: önden arkaya 4 çift lamba."""
    stars = ''.join(f'<circle cx="{(i * 211) % 1080}" cy="{(i * 97) % 560}" r="{1.5 + i % 3}" fill="#e8eef5" opacity=".5"/>' for i in range(40))
    o = ('<rect width="1080" height="1920" fill="url(#sky)"/>' + stars + '<circle cx="770" cy="260" r="58" fill="#e8e3c8" opacity=".85"/><circle cx="792" cy="248" r="50" fill="#0b0d1b"/>'
         '<path d="M0 860 Q120 770 260 830 T520 800 T800 830 T1080 790 V900 H0Z" fill="#0a0c16"/>')
    for x, y, w, h in [(400, 880, 60, 60), (622, 880, 60, 60), (270, 920, 110, 120), (700, 920, 110, 120), (60, 1010, 200, 240), (822, 1010, 200, 240)]:
        o += dark_house(x, y, w, h)
    o += ('<path d="M0 1000 L500 862 H580 L1080 1000 V1920 H0Z" fill="#8d9ab4"/><path d="M0 1000 L500 862 H580 L1080 1000 V1920 H0Z" fill="#0a0c18" opacity=".62"/>'
          '<path d="M508 862 H572 L1010 1920 H70Z" fill="url(#road)"/>'
          + ''.join(f'<path d="M{540 - w} {a} h{2 * w} l{w * .5} {b - a} h{-3 * w}Z" fill="#c9c08a" opacity=".55"/>' for a, b, w in [(900, 916, 1.5), (950, 976, 3), (1030, 1080, 5), (1170, 1250, 8), (1390, 1520, 13)]))
    for i, (lx, ly, h) in reversed(list(enumerate([(120, 1330, 860), (290, 1090, 470), (400, 975, 250), (460, 910, 120)]))):
        o += lamp(lx, ly, h, 1, bool(lights[i])) + lamp(1080 - lx, ly, h, -1, bool(lights[i]))
    return o


def pole_scene(lit=True):
    """Direğe yakın çekim, arkada bulanık sokak."""
    return ('<g opacity=".55">' + street() + '</g>' + '<rect x="440" y="0" width="200" height="1920" fill="#2c211a"/>'
            + ''.join(f'<path d="M{455 + i * 34} 0 Q{448 + i * 34 + (i % 2) * 16} 960 {455 + i * 34} 1920" stroke="#1c1410" stroke-width="6" fill="none"/>' for i in range(6)) +
            '<path d="M470 330 l24 14 M600 1290 l-26 12 M480 1340 l18 -16" stroke="#8a8f98" stroke-width="6"/>')


def bedroom(lamp_on=True, night=True):
    """Yatak odam: mavi pencere yatağın üstünde, çizgili battaniye, sağda masa."""
    o = ('<rect width="1080" height="1920" fill="#2a2636"/>' + ''.join(f'<path d="M{x} 0 V1160" stroke="#312c40" stroke-width="16"/>' for x in range(30, 1080, 70)) +
         '<rect y="1160" width="1080" height="760" fill="#1c1618"/><rect y="1140" width="1080" height="26" fill="#3a3340"/>'
         '<rect x="330" y="250" width="420" height="470" fill="#16305e"/><path d="M330 600 Q440 540 560 600 T750 580 V720 H330Z" fill="#0c1a34"/><circle cx="440" cy="350" r="34" fill="#e8e3c8" opacity=".9"/>'
         '<path d="M540 250 V720 M330 485 H750" stroke="#e4e0d8" stroke-width="18"/><rect x="330" y="250" width="420" height="470" fill="none" stroke="#e4e0d8" stroke-width="24"/><rect x="300" y="722" width="480" height="28" fill="#cfcac0"/>'
         '<rect x="150" y="800" width="40" height="560" fill="#4a3424"/><rect x="890" y="800" width="40" height="560" fill="#4a3424"/><rect x="170" y="830" width="740" height="200" rx="16" fill="#5a4030"/>'
         '<rect x="190" y="960" width="230" height="110" rx="40" fill="#d8d4cc"/>'
         f'<g transform="translate(170,1040)">{blanket(740, 260, 41)}</g><rect x="170" y="1040" width="740" height="260" fill="#0a0814" opacity=".18"/><path d="M856 1300 l30 -46 l22 46Z" fill="#1c1618"/><path d="M856 1300 l14 -22 M870 1300 l10 -26" stroke="#d8c9a0" stroke-width="3"/><rect x="150" y="1300" width="780" height="50" fill="#4a3424"/>'
         '<rect x="60" y="260" width="170" height="230" fill="#1a2438"/><path d="M80 440 l50 -90 l34 50 l22 -26 l26 66Z" fill="#a83a32"/>')
    o += '<rect x="830" y="560" width="190" height="16" fill="#4a3424"/>'
    o += ('<path d="M925 560 V500" stroke="#8a8f98" stroke-width="10"/><path d="M870 500 L895 420 H955 L980 500Z" fill="#f4ff9a"/><circle cx="925" cy="470" r="420" fill="url(#warm)"/>' if lamp_on else
          '<path d="M925 560 V500" stroke="#3a3d45" stroke-width="10"/><path d="M870 500 L895 420 H955 L980 500Z" fill="#4a4838"/><rect width="1080" height="1920" fill="#05060f" opacity=".55"/>')
    return o


def my_house(light=True):
    """Evim: üst katta yatak odası penceresi."""
    flakes = ''.join(f'<circle cx="{(i * 137) % 1080}" cy="{(i * 263) % 1300}" r="{2 + i % 4}" fill="#e8eef5" opacity=".6"/>' for i in range(45))
    o = ('<rect width="1080" height="1920" fill="url(#sky)"/><path d="M0 1200 V960 Q90 900 180 960 V1200Z M900 1200 V930 Q1000 870 1080 940 V1200Z" fill="#080a14"/>'
         '<rect x="230" y="640" width="620" height="580" fill="#161b2e"/>' + ''.join(f'<path d="M230 {670 + i * 34} H850" stroke="#10142a" stroke-width="5"/>' for i in range(16)) +
         '<path d="M180 660 L540 380 L900 660Z" fill="#0b0d18"/><path d="M176 662 L540 378 L904 662" stroke="#cfd8e6" stroke-width="24" fill="none" opacity=".8"/>'
         '<rect x="300" y="960" width="150" height="150" fill="#0a0c16" stroke="#3a4260" stroke-width="10"/><rect x="620" y="950" width="140" height="270" fill="#2a1c1a"/><circle cx="640" cy="1090" r="9" fill="#e0c25a"/><path d="M590 940 H790" stroke="#cfd8e6" stroke-width="16" opacity=".8"/>'
         '<rect y="1220" width="1080" height="700" fill="#8d9ab4"/><rect y="1220" width="1080" height="700" fill="#0a0c18" opacity=".6"/><path d="M620 1220 H760 L860 1920 H420Z" fill="#141826"/>')
    if light:
        o += '<path d="M450 850 L250 1330 H830 L630 850Z" fill="#f4ff9a" opacity=".10"/><rect x="450" y="680" width="180" height="170" fill="#f4ff9a"/><circle cx="540" cy="765" r="330" fill="url(#warm)"/>'
    else:
        o += '<rect x="450" y="680" width="180" height="170" fill="#0a0c16"/>'
    return o + '<path d="M540 680 V850 M450 765 H630" stroke="#e4e0d8" stroke-width="9"/><rect x="450" y="680" width="180" height="170" fill="none" stroke="#e4e0d8" stroke-width="13"/>' + flakes


def phone_close():
    """Telefon yakın: arama ekranı, kulağa zil sesi."""
    return ('<rect width="1080" height="1920" fill="#07070d"/><circle cx="540" cy="760" r="760" fill="url(#glow)" opacity=".6"/>'
            '<path d="M250 1920 V1180 Q250 1040 340 1000 L760 1000 Q850 1080 830 1240 V1920Z" fill="#c9b8a6"/><path d="M200 1920 V1560 H880 V1920Z" fill="#2b3f66"/><path d="M200 1640 H880" stroke="#e8efc0" stroke-width="30"/>'
            '<rect x="310" y="270" width="460" height="920" rx="56" fill="#15151c"/><rect x="332" y="296" width="416" height="868" rx="38" fill="#0c1a18"/>'
            + text(540, 420, 'CONNECTED', 46, '#a8ffd0', extra='letter-spacing="6"') + text(540, 530, '555-0142', 104, '#ffffff') + text(540, 600, '00:07', 54, '#a8ffd0') +
            '<path d="M372 790 ' + ' '.join(f'L{372 + i * 14} {790 + (-1) ** i * h}' for i, h in enumerate([3, 5, 3, 8, 5, 30, 70, 96, 60, 84, 40, 58, 26, 34, 14, 18, 8, 10, 4, 6, 3, 4, 2, 2])) + '" stroke="#f4ff9a" stroke-width="7" fill="none" stroke-linejoin="round"/>'
            '<circle cx="540" cy="1040" r="62" fill="#c22a2a"/><path d="M508 1050 Q540 1020 572 1050" stroke="#fff" stroke-width="17" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="285" cy="900" rx="42" ry="86" fill="#c9b8a6"/><path d="M790 690 Q850 700 850 760 M790 840 Q860 850 856 910 M790 990 Q850 1000 846 1050" stroke="#c9b8a6" stroke-width="66" stroke-linecap="round" fill="none"/>')


# ---------------- bölümler ----------------
def hook():
    return svg('<rect width="1080" height="1920" fill="#0b0508"/><circle cx="540" cy="800" r="800" fill="url(#redg)" opacity=".45"/>' + owner_head(540, 760, 4.4, -12))


def ep01():
    S = {}
    S['s1'] = svg(pole_scene() + poster(540, 760, 2.05, -2))
    S['s2'] = svg(street() + rider_back(540, 1290, 1.15))
    # her direkte ilan
    def pole(x, y, h, k):
        return f'<rect x="{x - 15 * k}" y="{y - h}" width="{30 * k}" height="{h}" fill="#2c211a"/><rect x="{x - 90 * k}" y="{y - h + 50 * k}" width="{180 * k}" height="{14 * k}" fill="#2c211a"/>'
    S['s3'] = svg(street() + ''.join(pole(x, y, 900 * k, k) + poster(x, y - 400 * k, .62 * k, r) for x, y, k, r in
                  [(445, 925, .2, 2), (660, 945, .27, -3), (350, 1010, .45, 3), (790, 1080, .62, -2), (215, 1250, 1.15, 2)]) + kid(620, 1330, 0.95, 'back'))
    # fotoğraf çok yakın
    S['s4'] = svg('<rect width="1080" height="1920" fill="#c9bf9f"/><rect width="1080" height="1920" fill="#0a0a14" opacity=".55"/>' +
                  f'<g transform="translate(540,790) rotate(-2) scale(3.3)">{cat_photo()}</g>' + '<circle cx="540" cy="800" r="780" fill="url(#warm)" opacity=".6"/>')
    # aynı oda: boş yatak + ben fotoğrafı tutuyorum
    S['s5'] = svg(bedroom() + poster(740, 1000, 0.95, 8) + kid(330, 1480, 1.55, mood='scared', bag=False))
    # arkamda zil, sönen lamba, karanlıkta gözler
    S['s6'] = svg(street(lights=(1, 0, 0, 1)) + '<ellipse cx="715" cy="800" rx="430" ry="520" fill="url(#shade)"/>' + owner(715, 1075, 0.62, dark=0.72) + kid(300, 1400, 1.35, mood='scared'))
    S['s7'] = svg(my_house(True) + kid(330, 1480, 1.05, 'back'))
    return S


def ep02(prev):
    S = {'s1': svg('<g transform="translate(-432,-600) scale(1.8)">' + my_house(True) + '</g>')}
    S['s2'] = svg(bedroom() + cat(560, 1130, 1.45))
    S['s3'] = svg('<rect width="1080" height="1920" fill="#2a2636"/><circle cx="800" cy="360" r="700" fill="url(#warm)" opacity=".8"/>'
                  f'<g transform="translate(0,1180)">{blanket(1120, 740, 62)}</g><rect y="1180" width="1080" height="740" fill="#0a0814" opacity=".25"/>' + cat(540, 1300, 3.1) +
                  text(540, 939, 'BISCUIT', 25, '#3a2c08'))
    S['s4'] = svg(bedroom() + cat(790, 1090, 0.95, 'side') + poster(265, 600, 0.72, -4) + kid(420, 1520, 1.7, bag=False, phone=True))
    S['s5'] = svg(phone_close())
    S['s6'] = svg(poster_back([(1, ['NEVER call the number.'], True), (2, ['When you hear the bell,', 'lights OFF.'], False),
                               (3, ['Never follow the cat', 'past the last streetlight.'], False)]))
    # pencerede dev baş, kedi pencereye bakıyor
    b = bedroom(lamp_on=False)
    head = ('<svg x="342" y="262" width="396" height="446" viewBox="342 262 396 446"><rect x="342" y="262" width="396" height="446" fill="#0c1730"/>'
            + owner_head(556, 575, 1.75, -10) + '</svg><path d="M540 250 V720 M330 485 H750" stroke="#8f8c86" stroke-width="14"/><circle cx="540" cy="490" r="520" fill="url(#redg)" opacity=".4"/>')
    S['s7'] = svg(b + head + cat(700, 1120, 1.05, alert=True) + kid(330, 1500, 1.45, mood='scared', bag=False))
    return S


def write(ep, scenes):
    for k, v in scenes.items():
        open(os.path.join(HERE, f'{ep}-{k}.svg'), 'w').write(v)


if __name__ == '__main__':
    for k, v in {'street': street(), 'house-ext': my_house(), 'bedroom': bedroom(), 'pole': pole_scene() + poster(540, 760, 2.05),
                 'owner': '<rect width="1080" height="1920" fill="#1b2036"/>' + owner(540, 1500, 1.15, 0.1)}.items():
        open(os.path.join(HERE, k + '.svg'), 'w').write(svg(v))
    e1 = ep01(); e2 = ep02(e1)
    e1['hook'] = hook(); e2['hook'] = e2['s7']
    write('ep01', e1); write('ep02', e2)
    print('ok')
