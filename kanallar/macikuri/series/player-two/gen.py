#!/usr/bin/env python3
"""Player Two — sahne SVG üreticisi (bileşenler yeniden kullanılır).
python3 gen.py  -> bu klasöre mekân SVG'leri + ep01/ep02 sahnelerini yazar.
Sonraki bölümler: `from gen import *` ile bileşenleri kullanıp gen_epXX.py yaz."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))

DEFS = '''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05040b"/><stop offset=".55" stop-color="#101418"/><stop offset="1" stop-color="#1b1430"/></linearGradient>
<radialGradient id="warm" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#f4ff9a" stop-opacity=".45"/><stop offset="1" stop-color="#f4ff9a" stop-opacity="0"/></radialGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#a8ffd0" stop-opacity=".40"/><stop offset="1" stop-color="#a8ffd0" stop-opacity="0"/></radialGradient>
<radialGradient id="blueg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#7fb0ff" stop-opacity=".40"/><stop offset="1" stop-color="#7fb0ff" stop-opacity="0"/></radialGradient>
<radialGradient id="redg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ff3b3b" stop-opacity=".65"/><stop offset="1" stop-color="#ff3b3b" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".45" r=".7"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></radialGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1c2430"/><stop offset="1" stop-color="#06080c"/></linearGradient>
<pattern id="scan" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="2" fill="#000" opacity=".35"/></pattern>
<clipPath id="tvscr"><rect x="0" y="0" width="600" height="450" rx="40"/></clipPath>
</defs>'''


def svg(body, vig=True):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">' + DEFS + body +
            ('<rect width="1080" height="1920" fill="url(#vig)"/>' if vig else '') + '</svg>')


# ---------------- props ----------------
def controller(x, y, s=1.0, color='#3b6fd1', light=False, cord=True, rot=0):
    led = (f'<circle cx="0" cy="-34" r="9" fill="#ff3b3b"/><circle cx="0" cy="-34" r="60" fill="url(#redg)"/>' if light
           else '<circle cx="0" cy="-34" r="8" fill="#3a2a2a"/>')
    c = ('<path d="M0 -50 Q20 -160 -60 -220 T-140 -380" stroke="#222" stroke-width="8" fill="none"/>' if cord else '')
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">' + c +
            f'<rect x="-110" y="-50" width="220" height="100" rx="40" fill="{color}"/>'
            '<rect x="-110" y="-50" width="220" height="100" rx="40" fill="none" stroke="#000" stroke-opacity=".35" stroke-width="6"/>'
            '<path d="M-70 -12 h16 v-16 h16 v16 h16 v16 h-16 v16 h-16 v-16 h-16z" fill="#15151a"/>'
            '<circle cx="50" cy="8" r="13" fill="#15151a"/><circle cx="80" cy="-14" r="13" fill="#15151a"/>'
            '<rect x="-18" y="14" width="14" height="8" rx="4" fill="#15151a"/><rect x="6" y="14" width="14" height="8" rx="4" fill="#15151a"/>'
            + led + '</g>')


def console_box(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-150" y="-50" width="300" height="70" rx="10" fill="#8f8f8a"/><rect x="-150" y="-50" width="300" height="18" fill="#a6a6a0"/>'
            '<rect x="-80" y="-90" width="160" height="44" fill="#4a4a46"/><rect x="-70" y="-120" width="140" height="40" fill="#2a2a2a"/>'
            '<rect x="-60" y="-114" width="120" height="26" fill="#d8d0b8"/>'
            '<text x="0" y="-95" text-anchor="middle" font-family="Special Elite" font-size="16" fill="#8a1f1f">THEO</text>'
            '<rect x="-130" y="-20" width="40" height="14" rx="4" fill="#5a5a56"/><rect x="90" y="-20" width="40" height="14" rx="4" fill="#5a5a56"/>'
            '<circle cx="-100" cy="0" r="7" fill="#ff3b3b"/></g>')


def tree(x, y, s=1.0, lit=True):
    lights = ''.join(f'<circle cx="{cx}" cy="{cy}" r="9" fill="{c}"/>' for cx, cy, c in [
        (-60, -330, '#f4ff9a'), (40, -300, '#ff3b3b'), (-90, -230, '#7fb0ff'), (70, -210, '#f4ff9a'), (-20, -170, '#a8ffd0'),
        (-120, -110, '#ff3b3b'), (110, -100, '#7fb0ff'), (10, -70, '#f4ff9a'), (-150, -20, '#a8ffd0'), (140, -10, '#ff3b3b'),
        (0, -250, '#7fb0ff'), (-50, -40, '#f4ff9a')]) if lit else ''
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-20" y="20" width="40" height="70" fill="#2a1a10"/>'
            '<path d="M0 -440 L110 -260 L60 -260 L170 -100 L110 -100 L210 40 L-210 40 L-110 -100 L-170 -100 L-60 -260 L-110 -260Z" fill="#0f2a1c"/>'
            + lights + '<path d="M0 -470 l12 26 l28 2 l-22 18 l8 28 l-26 -16 l-26 16 l8 -28 l-22 -18 l28 -2z" fill="#f4ff9a"/>'
            + ('<circle cx="0" cy="-200" r="280" fill="url(#warm)" opacity=".5"/>' if lit else '') +
            '<rect x="-140" y="60" width="90" height="70" fill="#6a1f24"/><path d="M-95 60 V130 M-140 95 H-50" stroke="#f4ff9a" stroke-width="6"/>'
            '<rect x="50" y="70" width="80" height="60" fill="#23305a"/><path d="M90 70 V130" stroke="#e4e0d8" stroke-width="6"/></g>')


def sofa(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-260" y="-220" width="520" height="170" rx="40" fill="#3a2430"/>'
            '<rect x="-300" y="-110" width="600" height="110" rx="30" fill="#4a2e3a"/>'
            '<rect x="-320" y="-170" width="80" height="170" rx="30" fill="#3a2430"/><rect x="240" y="-170" width="80" height="170" rx="30" fill="#3a2430"/>'
            '<path d="M0 -110 V0" stroke="#2a1820" stroke-width="5"/>'
            '<rect x="-280" y="0" width="20" height="30" fill="#1a1010"/><rect x="260" y="0" width="20" height="30" fill="#1a1010"/></g>')


# ---------------- pixel game ----------------
def sprite(x, y, color, tall=False, tag=None, px=10):
    """Piksel insan sprite'ı (oyun içi). x,y = ayak ortası, ekran koordinatı."""
    h = 5 if tall else 3
    out = f'<g transform="translate({x},{y})">'
    out += f'<rect x="{-px}" y="{-px * (h + 2)}" width="{px * 2}" height="{px * 2}" fill="{color}"/>'  # head
    out += f'<rect x="{-px * 1.5}" y="{-px * h}" width="{px * 3}" height="{px * (h - 1)}" fill="{color}"/>'  # body
    out += f'<rect x="{-px * 1.5}" y="{-px}" width="{px}" height="{px}" fill="{color}"/><rect x="{px * .5}" y="{-px}" width="{px}" height="{px}" fill="{color}"/>'
    if tall:
        out += f'<rect x="{-px * .6}" y="{-px * (h + 1.4)}" width="{px * .4}" height="{px * .4}" fill="#fff"/><rect x="{px * .2}" y="{-px * (h + 1.4)}" width="{px * .4}" height="{px * .4}" fill="#fff"/>'
    if tag:
        out += f'<text x="0" y="{-px * (h + 2.6)}" text-anchor="middle" font-family="Bebas Neue" font-size="{px * 2.2}" fill="{color}">{tag}</text>'
    return out + '</g>'


def pixel_house(sprites='', extra_room=False, hud='PLAYER 1', clock='00:00'):
    """Oyunun piksel ev haritası; 600x450 ekran koordinatı. Odalar sabit (sonraki bölümler aynı koordinatları kullansın).
    Çatı arası y 30-110 (merdiven kapağı x 290-330), üst kat koridor y 120-230 (6 kapı; extra_room ile 7.), salon y 240-420 (ağaç x 80, TV x 440)."""
    o = '<rect width="600" height="450" fill="#0a0c24"/>'
    o += '<rect x="40" y="30" width="520" height="80" fill="#3a2a1a"/><path d="M40 30 L300 4 L560 30" fill="#2a1e14"/>'
    o += '<text x="60" y="62" font-family="Bebas Neue" font-size="22" fill="#d9c9a0">ATTIC</text>'
    o += '<rect x="290" y="96" width="40" height="22" fill="#000"/><path d="M294 100 H326 M294 108 H326 M294 116 H326" stroke="#8a6a40" stroke-width="3"/>'
    o += '<rect x="40" y="120" width="520" height="110" fill="#1f2a4a"/>'
    doors = [70, 140, 210, 390, 460, 530] + ([300] if extra_room else [])
    for dx in doors:
        o += f'<rect x="{dx - 16}" y="120" width="32" height="40" fill="{"#7a5a2a" if dx != 300 else "#2a6a2a"}"/>'
    o += '<text x="64" y="220" font-family="Bebas Neue" font-size="18" fill="#9ab0e0">UPSTAIRS</text>'
    o += '<rect x="500" y="180" width="40" height="50" fill="#5a4a30"/><path d="M500 190 H540 M500 202 H540 M500 214 H540" stroke="#2a2010" stroke-width="3"/>'
    o += '<rect x="40" y="240" width="520" height="180" fill="#3a1f24"/><rect x="40" y="380" width="520" height="40" fill="#5a2e30"/>'
    o += '<path d="M90 260 L120 320 L100 320 L130 370 L50 370 L80 320 L60 320Z" fill="#1f6a3a"/>'
    o += ''.join(f'<rect x="{x}" y="{y}" width="6" height="6" fill="{c}"/>' for x, y, c in [(86, 300, '#ff3b3b'), (100, 340, '#f4ff9a'), (70, 350, '#7fb0ff'), (110, 318, '#a8ffd0')])
    o += '<rect x="420" y="300" width="70" height="56" fill="#222"/><rect x="428" y="308" width="54" height="40" fill="#5f8fd3"/>'
    o += '<rect x="230" y="320" width="120" height="40" fill="#4a2e3a"/>'
    o += '<text x="300" y="440" text-anchor="middle" font-family="Bebas Neue" font-size="20" fill="#d9c9a0">LIVING ROOM</text>'
    o += sprites
    o += f'<text x="20" y="24" font-family="Bebas Neue" font-size="22" fill="#7fb0ff">{hud}</text>'
    o += f'<text x="580" y="24" text-anchor="end" font-family="Bebas Neue" font-size="22" fill="#ff7a7a">{clock}</text>'
    return o


def crt(cx, cy, inner, s=1.0, glass=False, red=False):
    """Tüplü TV; inner = 600x450 ekran içeriği (glass=True ise kapalı ekran, inner yansıma)."""
    scr = (('<rect width="600" height="450" fill="url(#glass)"/>' + inner +
            '<path d="M40 20 Q300 -10 560 40 L560 70 Q300 30 40 60Z" fill="#fff" opacity=".06"/>') if glass
           else inner + '<rect width="600" height="450" fill="url(#scan)"/>')
    if red:
        scr += '<rect width="600" height="450" fill="#ff3b3b" opacity=".15"/>'
    return (f'<g transform="translate({cx},{cy}) scale({s})">'
            + ('' if glass else '<circle cx="0" cy="0" r="560" fill="url(#blueg)"/>') +
            '<rect x="-380" y="-300" width="760" height="600" rx="50" fill="#2a2420"/>'
            '<rect x="-380" y="-300" width="760" height="600" rx="50" fill="none" stroke="#14100c" stroke-width="10"/>'
            '<rect x="-340" y="-262" width="680" height="490" rx="44" fill="#0a0806"/>'
            f'<g transform="translate(-300,-225)"><g clip-path="url(#tvscr)">{scr}</g></g>'
            '<circle cx="300" cy="260" r="12" fill="#4a3a2a"/><circle cx="260" cy="260" r="12" fill="#4a3a2a"/>'
            '<rect x="-300" y="252" width="200" height="14" rx="6" fill="#1a1410"/>'
            '<path d="M-160 300 L-200 360 M160 300 L200 360" stroke="#14100c" stroke-width="14"/></g>')


# ---------------- characters ----------------
def me(x, y, s=1.0, view='front', look_up=False, controller_on=True, scared=False):
    """Anlatıcı: hardal kapüşonlu #b8892a, koyu kot #2a3040, kısa koyu saç #1a1410, mavi kumanda."""
    if view == 'sit_back':  # TV'ye dönük, yerde bağdaş kurmuş, arkadan
        return (f'<g transform="translate({x},{y}) scale({s})">'
                '<ellipse cx="0" cy="0" rx="150" ry="40" fill="#2a3040"/>'
                '<path d="M-110 -10 Q-120 -200 0 -230 Q120 -200 110 -10Z" fill="#b8892a"/>'
                '<path d="M-70 -200 Q0 -250 70 -200 Q60 -160 0 -150 Q-60 -160 -70 -200Z" fill="#8f6a1e"/>'
                '<ellipse cx="0" cy="-280" rx="56" ry="62" fill="#1a1410"/>'
                '<ellipse cx="-58" cy="-270" rx="10" ry="16" fill="#c9b8a6"/><ellipse cx="58" cy="-270" rx="10" ry="16" fill="#c9b8a6"/>'
                + ('<path d="M-100 -120 Q-60 -70 -20 -80 M100 -120 Q60 -70 20 -80" stroke="#b8892a" stroke-width="32" fill="none" stroke-linecap="round"/>'
                   '<rect x="-40" y="-100" width="80" height="34" rx="14" fill="#3b6fd1"/>' if controller_on else '') + '</g>')
    eyes = ('<circle cx="-16" cy="-330" r="9" fill="#fff"/><circle cx="16" cy="-330" r="9" fill="#fff"/>'
            '<circle cx="-16" cy="-333" r="4" fill="#111"/><circle cx="16" cy="-333" r="4" fill="#111"/>') if (scared or look_up) else \
        '<circle cx="-16" cy="-326" r="5" fill="#1a1010"/><circle cx="16" cy="-326" r="5" fill="#1a1010"/>'
    if look_up:
        eyes = eyes.replace('cy="-333"', 'cy="-337"')
    mouth = '<ellipse cx="0" cy="-292" rx="8" ry="11" fill="#2a1010"/>' if (scared or look_up) else '<path d="M-10 -296 H10" stroke="#5a3a30" stroke-width="4"/>'
    head_tilt = 'rotate(-8 0 -320)' if look_up else ''
    ctrl = ('<g transform="translate(0,-170)"><rect x="-46" y="-20" width="92" height="40" rx="16" fill="#3b6fd1"/></g>' if controller_on else '')
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-44" y="-120" width="36" height="120" fill="#2a3040"/><rect x="8" y="-120" width="36" height="120" fill="#2a3040"/>'
            '<rect x="-50" y="-6" width="44" height="12" rx="6" fill="#111"/><rect x="6" y="-6" width="44" height="12" rx="6" fill="#111"/>'
            '<path d="M-66 -255 Q0 -285 66 -255 L72 -110 L-72 -110Z" fill="#b8892a"/>'
            '<path d="M-36 -190 H36 V-140 H-36Z" fill="#a07620"/>'
            '<path d="M-56 -245 Q-90 -200 -40 -170 M56 -245 Q90 -200 40 -170" stroke="#b8892a" stroke-width="34" fill="none" stroke-linecap="round"/>'
            + ctrl +
            '<path d="M-60 -262 Q0 -300 60 -262 L50 -240 Q0 -270 -50 -240Z" fill="#8f6a1e"/>'
            '<rect x="-12" y="-280" width="24" height="22" fill="#c9b8a6"/>'
            f'<g transform="{head_tilt}"><ellipse cx="0" cy="-320" rx="44" ry="50" fill="#c9b8a6"/>'
            '<path d="M-46 -330 Q-50 -384 0 -380 Q50 -384 46 -330 Q40 -356 20 -360 Q0 -350 -24 -360 Q-40 -354 -46 -330Z" fill="#1a1410"/>'
            + eyes + mouth + '</g></g>')


def nell(x, y, s=1.0, pale=False, whisper=False):
    """Büyükanne Nell: beyaz kıvırcık saç, yuvarlak gözlük, bordo Noel kazağı + kar tanesi."""
    skin = '#ddd6cc' if pale else '#c9b8a6'
    mouth = ('<ellipse cx="0" cy="-296" rx="9" ry="6" fill="#2a1010"/>' if whisper else '<path d="M-12 -296 Q0 -302 12 -296" stroke="#5a3a30" stroke-width="4" fill="none"/>')
    curls = ''.join(f'<circle cx="{cx}" cy="{cy}" r="20" fill="#e4e0d8"/>' for cx, cy in [(-40, -352), (-20, -370), (0, -376), (20, -370), (40, -352), (-48, -326), (48, -326)])
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<path d="M-70 -250 Q0 -280 70 -250 L86 0 L-86 0Z" fill="#6a1f24"/>'
            '<path d="M0 -190 V-130 M-26 -160 H26 M-18 -178 L18 -142 M18 -178 L-18 -142" stroke="#e4e0d8" stroke-width="6"/>'
            '<path d="M-70 -40 H70" stroke="#e4e0d8" stroke-width="8" stroke-dasharray="14 10"/>'
            f'<rect x="-12" y="-275" width="24" height="26" fill="{skin}"/>'
            f'<ellipse cx="0" cy="-322" rx="40" ry="50" fill="{skin}"/>' + curls +
            '<circle cx="-16" cy="-326" r="13" fill="none" stroke="#3a3a3a" stroke-width="4"/><circle cx="16" cy="-326" r="13" fill="none" stroke="#3a3a3a" stroke-width="4"/>'
            '<path d="M-3 -326 H3" stroke="#3a3a3a" stroke-width="4"/>'
            '<circle cx="-16" cy="-326" r="4" fill="#1a1010"/><circle cx="16" cy="-326" r="4" fill="#1a1010"/>' + mouth + '</g>')


def player_two(x, y, s=1.0, seated=True, ctrl=True, face_only=False):
    """Gerçek Player Two (sadece TV camı yansımasında): çok uzun ince siyah figür, kırmızı gözler, uzun parmaklar."""
    head = ('<ellipse cx="0" cy="0" rx="60" ry="86" fill="#000"/>'
            '<ellipse cx="-24" cy="-6" rx="13" ry="9" fill="#ff3b3b"/><ellipse cx="24" cy="-6" rx="13" ry="9" fill="#ff3b3b"/>'
            '<circle cx="-24" cy="-6" r="4" fill="#2a0000"/><circle cx="24" cy="-6" r="4" fill="#2a0000"/>'
            '<circle cx="0" cy="0" r="110" fill="url(#redg)"/>'
            '<path d="M-34 44 Q0 62 34 44" stroke="#ff3b3b" stroke-width="3" fill="none" opacity=".6"/>')
    if face_only:
        return f'<g transform="translate({x},{y}) scale({s})">{head}</g>'
    if seated:
        body = ('<path d="M-60 -40 Q-80 -300 -40 -520 L40 -520 Q80 -300 60 -40Z" fill="#000"/>'
                '<path d="M-50 -40 L-200 -260 L-230 40 M50 -40 L200 -260 L230 40" stroke="#000" stroke-width="34" fill="none" stroke-linejoin="round"/>'
                '<path d="M-36 -480 Q-150 -340 -60 -250 M36 -480 Q150 -340 60 -250" stroke="#000" stroke-width="20" fill="none"/>'
                '<path d="M-60 -250 l-10 50 M-60 -250 l6 56 M-60 -250 l22 44 M60 -250 l10 50 M60 -250 l-6 56 M60 -250 l-22 44" stroke="#000" stroke-width="8" stroke-linecap="round"/>'
                '<path d="M0 -520 V-600" stroke="#000" stroke-width="30"/>')
        c = controller(0, -210, 0.5, '#c22a2a', light=True, cord=False) if ctrl else ''
        return f'<g transform="translate({x},{y}) scale({s})">' + body + c + f'<g transform="translate(0,-680)">{head}</g></g>'
    body = ('<path d="M-50 -700 Q-80 -300 -90 0 L90 0 Q80 -300 50 -700Z" fill="#000"/>'
            '<path d="M-40 -660 Q-170 -400 -150 -160 M40 -660 Q170 -400 150 -160" stroke="#000" stroke-width="20" fill="none"/>')
    return f'<g transform="translate({x},{y}) scale({s})">' + body + f'<g transform="translate(0,-780)">{head}</g></g>'


# ---------------- places ----------------
def house_ext():
    flakes = ''.join(f'<circle cx="{(i * 137) % 1080}" cy="{(i * 263) % 1300}" r="{3 + i % 4}" fill="#e8eef5" opacity=".7"/>' for i in range(70))
    return ('<rect width="1080" height="1920" fill="url(#bg)"/>'
            '<circle cx="230" cy="280" r="70" fill="#e8e3c8" opacity=".8"/>'
            '<path d="M0 1240 Q80 980 160 1240Z M900 1240 Q990 940 1080 1240Z" fill="#06070c"/>'
            '<path d="M220 1240 V760 L540 520 L860 760 V1240Z" fill="#14111a"/>'
            '<path d="M190 780 L540 500 L890 780" stroke="#e8eef5" stroke-width="26" fill="none" opacity=".85"/>'
            '<rect x="700" y="560" width="70" height="150" fill="#14111a"/><rect x="694" y="548" width="82" height="20" fill="#e8eef5" opacity=".8"/>'
            '<path d="M500 690 L540 650 L580 690Z" fill="#0a0810"/>'
            '<rect x="300" y="830" width="130" height="150" fill="#f4ff9a" opacity=".85"/><path d="M365 830 V980 M300 905 H430" stroke="#14111a" stroke-width="10"/>'
            '<circle cx="365" cy="905" r="200" fill="url(#warm)"/>'
            '<rect x="650" y="830" width="130" height="150" fill="#0c0a12"/>'
            '<rect x="480" y="1050" width="120" height="190" fill="#2a1a14"/><circle cx="500" cy="1060" r="30" fill="none" stroke="#1f6a3a" stroke-width="12"/>'
            '<rect x="0" y="1240" width="1080" height="680" fill="#cfd6e0"/><rect x="0" y="1240" width="1080" height="680" fill="#05060c" opacity=".55"/>'
            '<path d="M540 1240 L470 1920 M540 1240 L610 1920" stroke="#6a7280" stroke-width="5" opacity=".6"/>' + flakes +
            '<text x="540" y="1210" text-anchor="middle" font-family="Bebas Neue" font-size="44" fill="#6a6280" letter-spacing="6">ASHGROVE FARM</text>')


def living_room(tree_on=True, hatch=False, hatch_open=False):
    o = ('<rect width="1080" height="1920" fill="#14201a"/>'
         + ''.join(f'<path d="M{x} 0 V1320" stroke="#18261e" stroke-width="30"/>' for x in range(40, 1080, 90)) +
         '<rect x="0" y="0" width="1080" height="120" fill="#0e1410"/>'
         '<rect x="0" y="1320" width="1080" height="600" fill="#2a1a14"/><path d="M0 1320 H1080" stroke="#3a2a1e" stroke-width="14"/>'
         '<ellipse cx="540" cy="1560" rx="460" ry="110" fill="#4a1f24"/><ellipse cx="540" cy="1560" rx="400" ry="86" fill="none" stroke="#6a2f30" stroke-width="10"/>')
    if hatch:
        o += ('<rect x="0" y="0" width="1080" height="330" fill="#0e1410"/><path d="M0 330 H1080" stroke="#2a2018" stroke-width="12"/>'
              '<rect x="380" y="330" width="320" height="60" fill="#0a0806"/><rect x="370" y="322" width="340" height="76" fill="none" stroke="#3a2a1e" stroke-width="14"/>'
              '<path d="M400 328 H680" stroke="#ff3b3b" stroke-width="4" opacity=".7"/>')
        if hatch_open:
            o += ('<path d="M420 390 L460 760 M660 390 L620 760" stroke="#5a4028" stroke-width="16"/>'
                  + ''.join(f'<path d="M{424 + i * 5} {440 + i * 64} H{656 - i * 5}" stroke="#5a4028" stroke-width="12"/>' for i in range(5)) +
                  '<rect x="390" y="332" width="300" height="56" fill="url(#redg)"/>'
                  '<ellipse cx="500" cy="360" rx="14" ry="9" fill="#ff3b3b"/><ellipse cx="580" cy="360" rx="14" ry="9" fill="#ff3b3b"/>'
                  '<path d="M470 388 l-6 40 M486 388 l0 46 M502 388 l6 40" stroke="#000" stroke-width="8" stroke-linecap="round"/>')
    o += tree(170, 1240, 1.15, lit=tree_on)
    o += ('<rect x="860" y="900" width="220" height="420" fill="#2a1e18"/><rect x="900" y="1100" width="140" height="220" fill="#0a0604"/>'
          '<path d="M920 1320 Q940 1240 970 1290 Q990 1210 1020 1320Z" fill="#ff8a3a" opacity=".7"/>'
          '<rect x="840" y="880" width="260" height="30" fill="#3a2a20"/>')
    return o


def attic(red=False):
    o = ('<rect width="1080" height="1920" fill="#120e0c"/>'
         '<path d="M0 760 L540 120 L1080 760" fill="#1c1510"/>'
         + ''.join(f'<path d="M{540 - i * 110} {120 + i * 130} L{540 - i * 110} 1400" stroke="#2a1e16" stroke-width="22"/>' for i in range(1, 5))
         + ''.join(f'<path d="M{540 + i * 110} {120 + i * 130} L{540 + i * 110} 1400" stroke="#2a1e16" stroke-width="22"/>' for i in range(1, 5)) +
         '<path d="M0 760 L540 120 L1080 760" stroke="#3a2a1e" stroke-width="30" fill="none"/>'
         '<path d="M460 400 L540 300 L620 400Z" fill="#1a2a4a"/><circle cx="560" cy="360" r="22" fill="#e8e3c8" opacity=".8"/>'
         '<path d="M460 400 L540 300 L620 400Z" fill="none" stroke="#3a2a1e" stroke-width="12"/>'
         '<path d="M540 300 L240 1400 L840 1400Z" fill="#cfd6e0" opacity=".05"/>'
         '<rect x="0" y="1400" width="1080" height="520" fill="#1a130e"/>'
         + ''.join(f'<path d="M0 {1430 + i * 60} H1080" stroke="#120d0a" stroke-width="4"/>' for i in range(8)) +
         '<rect x="60" y="1180" width="220" height="220" fill="#3a2a1a"/><rect x="90" y="1060" width="160" height="120" fill="#4a3624"/>'
         '<rect x="820" y="1220" width="220" height="180" fill="#3a2a1a"/>')
    if red:
        o += '<rect width="1080" height="1920" fill="#ff3b3b" opacity=".1"/>'
    return o


def kitchen_morning():
    return ('<rect width="1080" height="1920" fill="#22201c"/>'
            '<rect x="0" y="180" width="1080" height="260" fill="#2c2820"/>'
            + ''.join(f'<rect x="{40 + i * 260}" y="200" width="230" height="220" fill="#383024" stroke="#16120c" stroke-width="8"/>' for i in range(4)) +
            '<rect x="600" y="540" width="380" height="400" fill="#b8c4d4"/><path d="M790 540 V940 M600 740 H980" stroke="#16120c" stroke-width="16"/>'
            '<path d="M600 860 Q700 820 790 860 T980 850 V940 H600Z" fill="#e8eef5"/>'
            '<rect x="590" y="530" width="400" height="420" fill="none" stroke="#16120c" stroke-width="18"/>'
            '<circle cx="790" cy="740" r="420" fill="#cfd6e0" opacity=".08"/>'
            '<rect x="0" y="1260" width="1080" height="660" fill="#161310"/>'
            '<rect x="60" y="1100" width="960" height="40" fill="#4a3424"/><path d="M110 1140 V1320 M970 1140 V1320" stroke="#4a3424" stroke-width="26"/>')


def manual_page(rules, title='IF YOU FOUND THIS', red=False):
    """Kılavuzun arka sayfası, Theo'nun el yazısı. rules: [(no, metin_satırları)]"""
    o = ('<rect width="1080" height="1920" fill="#0c0a0a"/><circle cx="540" cy="860" r="620" fill="url(#warm)" opacity=".5"/>'
         '<g transform="rotate(-3 540 860)"><rect x="150" y="300" width="780" height="1080" fill="#e8dfc8"/>'
         '<rect x="150" y="300" width="780" height="1080" fill="none" stroke="#a89a78" stroke-width="6"/>'
         + ''.join(f'<path d="M190 {420 + i * 64} H890" stroke="#9fb0d0" stroke-width="2"/>' for i in range(15)) +
         f'<text x="540" y="390" text-anchor="middle" font-family="Special Elite" font-size="50" fill="#2a1a1a">{title}</text>')
    y = 480
    for no, lines in rules:
        o += f'<text x="200" y="{y}" font-family="Special Elite" font-size="54" fill="#8a1f1f">{no}.</text>'
        for ln in lines:
            o += f'<text x="270" y="{y}" font-family="Special Elite" font-size="44" fill="#1a1a2a">{ln}</text>'
            y += 64
        y += 40
    o += '<text x="880" y="1350" text-anchor="end" font-family="Special Elite" font-size="40" fill="#2a1a1a">— Theo, 12</text></g>'
    if red:
        o += '<rect width="1080" height="1920" fill="#ff3b3b" opacity=".12"/>'
    return o


# ---------------- episodes ----------------
def ep01():
    S = {}
    # s1 soğuk açılış: TV camında Player Two'nun yüzü (ilk kare korku yüzü)
    refl = ('<g opacity=".35">' + pixel_house(sprite(310, 100, '#ff3b3b', tall=True, tag='P2'), clock='00:00') + '</g>' +
            '<path d="M200 450 Q210 330 300 320 Q390 330 400 450Z" fill="#000"/>' +
            player_two(300, 215, 2.2, face_only=True))
    S['s1'] = svg('<rect width="1080" height="1920" fill="#050406"/>' + crt(540, 820, refl, 1.25, red=True) +
                  controller(780, 1290, 0.9, '#c22a2a', light=True, rot=-12) +
                  '<text x="540" y="300" text-anchor="middle" font-family="Creepster" font-size="96" fill="#ff3b3b">12:00 A.M.</text>')
    S['s2'] = svg(house_ext())
    # s3 çatı arası, açık kutu
    box = ('<g transform="translate(540,1250)"><rect x="-300" y="-220" width="600" height="300" fill="#6a4a2a"/>'
           '<path d="M-300 -220 L-380 -330 L220 -330 L300 -220Z" fill="#7a5a34"/>'
           '<text x="0" y="-40" text-anchor="middle" font-family="Special Elite" font-size="62" fill="#1a0a0a">THEO</text>'
           '<text x="0" y="30" text-anchor="middle" font-family="Special Elite" font-size="50" fill="#8a1f1f">DON\'T PLAY</text></g>')
    S['s3'] = svg(attic() + box + console_box(540, 900, 1.5) + controller(300, 1000, 0.8, '#3b6fd1', cord=False, rot=-15) +
                  controller(790, 1000, 0.8, '#c22a2a', cord=False, rot=15) +
                  '<circle cx="540" cy="900" r="380" fill="url(#warm)" opacity=".6"/>')
    # s4 salon, TV'de piksel ev, ben yerde
    game = pixel_house(sprite(455, 370, '#3b6fd1', tag='P1'), clock='11:41')
    S['s4'] = svg(living_room() + '<rect x="270" y="1060" width="540" height="260" fill="#2a1e18"/>' +
                  crt(540, 800, game, 0.72) + console_box(540, 1180, 0.8) + me(540, 1640, 1.0, view='sit_back'))
    # s5 kırmızı kumanda halıda, LED yanıyor, kimse yok
    S['s5'] = svg('<rect width="1080" height="1920" fill="#0a0708"/><ellipse cx="540" cy="1100" rx="520" ry="200" fill="#3a1418"/>'
                  '<path d="M540 300 Q620 600 480 820" stroke="#222" stroke-width="10" fill="none"/>' +
                  controller(540, 960, 2.2, '#c22a2a', light=True, cord=False) +
                  '<text x="540" y="560" text-anchor="middle" font-family="Bebas Neue" font-size="80" fill="#ff7a7a" letter-spacing="6">00:00</text>')
    # s6 oyun yakın: kırmızı sprite çatı merdiveninde
    game2 = pixel_house(sprite(310, 160, '#ff3b3b', tall=True, tag='P2') + sprite(455, 370, '#3b6fd1', tag='P1') +
                        '<path d="M310 165 V200 M300 190 L310 200 L320 190" stroke="#ff3b3b" stroke-width="4" fill="none"/>', clock='00:00')
    S['s6'] = svg('<rect width="1080" height="1920" fill="#050406"/>' + crt(540, 860, game2, 1.3))
    # s7 salon, tavanda merdiven kapağı, yukarı bakan ben
    S['s7'] = svg(living_room(hatch=True, hatch_open=True) + me(540, 1640, 1.25, look_up=True))
    return S


def ep02(prev):
    S = {'s1': prev['s7']}
    # s2 fişi çektim: kararmış camda yansıma — arkamdaki kanepede uzun şey
    refl = ('<g opacity=".85"><rect x="0" y="300" width="600" height="150" fill="#0c0f14"/>'
            + sofa(300, 380, 0.55).replace('#3a2430', '#1a1c22').replace('#4a2e3a', '#20232a') +
            player_two(300, 395, 0.52) +
            '<g transform="translate(300,450) scale(.7)"><ellipse cx="0" cy="-60" rx="70" ry="80" fill="#3a3020"/><path d="M-120 0 Q-110 -120 0 -130 Q110 -120 120 0Z" fill="#4a3a1a"/></g></g>')
    plug = ('<g transform="translate(250,1330) rotate(-20)"><rect x="-40" y="-60" width="80" height="110" rx="12" fill="#2a2a2a"/>'
            '<rect x="-24" y="-100" width="12" height="44" fill="#b0b0a8"/><rect x="12" y="-100" width="12" height="44" fill="#b0b0a8"/>'
            '<path d="M0 50 Q40 200 -40 400" stroke="#222" stroke-width="16" fill="none"/></g>'
            '<g transform="translate(250,1390)"><path d="M-60 0 Q-40 -60 20 -60 Q70 -50 60 20 L60 120 H-60Z" fill="#c9b8a6"/>'
            '<path d="M-80 120 H80 V300 H-80Z" fill="#b8892a"/></g>')
    S['s2'] = svg('<rect width="1080" height="1920" fill="#030304"/>' + crt(540, 820, refl, 1.25, glass=True) + plug)
    # s3 döndüm: kanepe boş, kırmızı kumanda yastıkta
    S['s3'] = svg(living_room(tree_on=True) + sofa(540, 1300, 1.3) +
                  controller(540, 1190, 0.7, '#c22a2a', light=False, cord=False, rot=8) +
                  '<path d="M500 1120 Q510 1090 500 1060 M540 1120 Q550 1080 540 1050 M580 1120 Q590 1090 580 1060" stroke="#e8e3c8" stroke-width="4" fill="none" opacity=".5"/>'
                  + me(860, 1700, 0.95, scared=True, controller_on=False))
    # s4 sabah mutfak, Nell bembeyaz, masada konsol
    S['s4'] = svg(kitchen_morning() + nell(380, 1100, 1.35, pale=True) + console_box(760, 1090, 0.9))
    # s5 kılavuzun arkası, kurallar 1–3
    S['s5'] = svg(manual_page([
        (1, ['After midnight, never', 'put your controller down.']),
        (2, ['Never let him reach', 'your room in the game.']),
        (3, ['NEVER turn it OFF while', 'he\'s on screen. Only PAUSE.'])]) +
        '<path d="M270 898 H880 M270 910 H880" stroke="#8a1f1f" stroke-width="5" transform="rotate(-3 540 860)"/>')
    # s6 Nell yakın, kırmızı, fısıltı
    S['s6'] = svg('<rect width="1080" height="1920" fill="#0e0a0a"/><circle cx="540" cy="760" r="520" fill="url(#redg)" opacity=".5"/>' +
                  nell(540, 1500, 2.3, pale=True, whisper=True) +
                  '<rect width="1080" height="1920" fill="#ff3b3b" opacity=".08"/>')
    return S


if __name__ == '__main__':
    places = {'house-ext': house_ext(), 'living-room': living_room(), 'attic': attic(), 'kitchen': kitchen_morning(),
              'tv-game': '<rect width="1080" height="1920" fill="#050406"/>' + crt(540, 860, pixel_house(sprite(310, 160, '#ff3b3b', tall=True, tag='P2') + sprite(455, 370, '#3b6fd1', tag='P1')), 1.3)}
    for k, v in places.items():
        open(os.path.join(HERE, k + '.svg'), 'w').write(svg(v))
    e1 = ep01(); e2 = ep02(e1)
    for ep, S in (('ep01', e1), ('ep02', e2)):
        for k, v in S.items():
            open(os.path.join(HERE, f'{ep}-{k}.svg'), 'w').write(v)
    print('ok')
