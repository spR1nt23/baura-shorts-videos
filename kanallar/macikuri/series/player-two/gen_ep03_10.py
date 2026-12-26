#!/usr/bin/env python3
"""Player Two — Part 3–10 sahneleri ve spec'leri. python3 gen_ep03_10.py"""
import json, os, re
from gen import *
from gen_ep11_12 import (theo, zoom, hud, upstairs_hall, knock, scare, room_game, ep11,
                         BLACK, RED, BLUE, GREEN, CRIMSON)

BN, SE = 'font-family="Bebas Neue"', 'font-family="Special Elite"'
NIGHT = '<rect width="1080" height="1920" fill="#05060c" opacity=".45"/>'


def T(x, y, s, size, fill, font=BN, anchor='middle', extra=''):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {font} font-size="{size}" fill="{fill}" {extra}>{s}</text>'


def house(sprites, clock='', extra=True, cx=300, cy=175, k=2.2, l='PLAYER 1', r='00:00'):
    return zoom(pixel_house(sprites, extra_room=extra, hud='', clock=''), cx, cy, k) + hud(l, r)


def eyed(x, y, color, px, tag=None, tall=False, down=False):
    """Kameraya bakan sprite: iri beyaz gözler."""
    h = 5 if tall else 3
    ey = y - px * (h + 1.3)
    e = ''.join(f'<rect x="{x + dx * px}" y="{ey + (px * .3 if down else 0)}" width="{px * .55}" height="{px * (.2 if down else .6)}" fill="#fff"/>'
                + ('' if down else f'<rect x="{x + dx * px + px * .17}" y="{ey + px * .2}" width="{px * .24}" height="{px * .3}" fill="#101010"/>') for dx in (-.75, .2))
    return sprite(x, y, color, tag=tag, px=px, tall=tall).replace('fill="#fff"', f'fill="{color}"') + e


def hallway(doors=True, paper_gap=True):
    """Üst kat koridoru, duvar kâğıdı sağlam; ortada kapı olması gereken boşluk."""
    o = ('<rect width="1080" height="1920" fill="#262a44"/>'
         + ''.join(f'<path d="M{x} 160 V1320" stroke="#323760" stroke-width="26"/>' for x in range(30, 1080, 80))
         + ''.join(f'<path d="M{x} {y - 16} l12 16 l-12 16 l-12 -16z" fill="#8a7a4a" opacity=".55"/>' for x in range(70, 1080, 80) for y in range(250, 1280, 130)) +
         '<rect width="1080" height="160" fill="#0b0c14"/><rect y="1320" width="1080" height="600" fill="#2c1d15"/><rect y="1290" width="1080" height="34" fill="#4a3524"/>'
         '<path d="M250 1920 L380 1330 H700 L830 1920Z" fill="#4a1f24"/>')
    if doors:
        for x in (40, 860):
            o += (f'<rect x="{x}" y="620" width="180" height="674" fill="#5a3f28" stroke="#33241a" stroke-width="18"/><rect x="{x + 34}" y="670" width="112" height="220" fill="#4a3320"/><rect x="{x + 34}" y="940" width="112" height="290" fill="#4a3320"/>'
                  f'<circle cx="{x + (152 if x < 500 else 28)}" cy="930" r="11" fill="#c8a850"/>')
    return o


def bedroom_door(night=True, shadow=True):
    """Odamın kapısı içeriden: altından ışık, iki uzun ayak gölgesi."""
    o = ('<rect width="1080" height="1920" fill="#1c2430"/>'
         + ''.join(f'<path d="M{x} 0 V1320" stroke="#222c3a" stroke-width="22"/>' for x in range(20, 1080, 70)) +
         '<rect y="1320" width="1080" height="600" fill="#1e1612"/>'
         '<rect x="330" y="360" width="420" height="950" fill="#4a3420" stroke="#2a1c12" stroke-width="26"/>'
         '<rect x="386" y="430" width="308" height="330" fill="#3c2a1a"/><rect x="386" y="840" width="308" height="400" fill="#3c2a1a"/><circle cx="706" cy="850" r="18" fill="#c8a850"/>'
         '<rect x="670" y="770" width="70" height="26" rx="6" fill="#8a8a8c"/>')
    if shadow:
        o += ('<rect x="344" y="1294" width="392" height="18" fill="#ff8a5a"/><path d="M344 1312 H736 L960 1700 H120Z" fill="#ff5a3b" opacity=".22"/>'
              '<path d="M440 1294 h44 l-20 420 h-90Z M596 1294 h44 l66 420 h-90Z" fill="#050406"/>')
    return o


def my_room():
    """Odam gece: pencere+kar, yatak, kapı sağda."""
    return ('<rect width="1080" height="1920" fill="#1c2430"/>'
            + ''.join(f'<path d="M{x} 0 V1320" stroke="#222c3a" stroke-width="22"/>' for x in range(20, 1080, 70)) +
            '<rect y="1320" width="1080" height="600" fill="#1e1612"/><ellipse cx="540" cy="1600" rx="430" ry="110" fill="#23305a"/>'
            '<rect x="110" y="220" width="260" height="300" fill="#1a2a4a" stroke="#3a2a1e" stroke-width="18"/><path d="M240 220 V520 M110 370 H370" stroke="#3a2a1e" stroke-width="12"/>'
            + ''.join(f'<circle cx="{130 + (i * 53) % 220}" cy="{240 + (i * 71) % 260}" r="5" fill="#e8eef5"/>' for i in range(14)) +
            '<rect x="800" y="330" width="230" height="980" fill="#4a3420" stroke="#2a1c12" stroke-width="20"/><circle cx="832" cy="860" r="14" fill="#c8a850"/>')


def theo_room(tv=True, lit=True):
    """Theo'nun 1994 odası (gerçek): posterler, dağınık yatak, küçük TV."""
    o = ('<rect width="1080" height="1920" fill="#16261f"/>'
         + ''.join(f'<path d="M{x} 0 V1320" stroke="#1b3027" stroke-width="30"/>' for x in range(40, 1080, 90)) +
         '<rect y="1320" width="1080" height="600" fill="#2a1d14"/>'
         '<g transform="rotate(-3 270 520)"><rect x="150" y="360" width="240" height="320" fill="#23305a"/><circle cx="270" cy="490" r="70" fill="#e8c860"/><path d="M160 560 L380 440" stroke="#d98a5a" stroke-width="14"/>' + T(270, 655, 'SATURN', 54, '#e8e0d0') + '</g>'
         '<g transform="rotate(4 800 500)"><rect x="690" y="350" width="230" height="300" fill="#a8322d"/><path d="M730 560 L805 410 L880 560Z" fill="#1a1010"/>' + T(805, 630, 'ROCKET 7', 50, '#f4ff9a') + '</g>'
         '<rect x="440" y="390" width="200" height="180" fill="#e8dfc8"/>' + T(540, 440, 'DEC 1994', 40, '#8a1f1f') +
         ''.join(f'<rect x="{458 + (i % 6) * 28}" y="{456 + i // 6 * 26}" width="18" height="16" fill="{"#a81418" if i == 21 else "#b8ac90"}"/>' for i in range(24)) +
         '<path d="M560 1290 V1080 Q560 1050 600 1050 H1080 V1290Z" fill="#5a4a6a"/><path d="M600 1130 Q760 1050 860 1140 T1080 1120 V1290 H600Z" fill="#7a688c"/><rect x="930" y="1030" width="150" height="90" rx="30" fill="#d9c9a0"/>'
         '<rect x="540" y="1000" width="30" height="330" fill="#3a2a1e"/>'
         '<path d="M0 0 L190 0 Q60 50 0 200Z M1080 0 L890 0 Q1020 50 1080 200Z" fill="#cfd6e0" opacity=".12"/>')
    o += ''.join(f'<circle cx="{(i * 173) % 1080}" cy="{300 + (i * 97) % 950}" r="{2 + i % 3}" fill="#d9ffe9" opacity=".35"/>' for i in range(40))
    if tv:
        o += '<rect x="110" y="1180" width="400" height="150" fill="#3a2a1e"/>' + crt(310, 1010, room_game(300), .5)
    return o


def gift(x, y, s=1.0, tag=True, rot=0):
    """Kumanda biçiminde paketlenmiş hediye."""
    o = (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-250 -80 Q-250 -120 -200 -120 L-60 -104 H60 L200 -120 Q250 -120 250 -80 L262 60 Q258 120 200 120 Q130 118 96 72 H-96 Q-130 118 -200 120 Q-258 120 -262 60Z" fill="#1f6a3a"/>'
         + ''.join(f'<path d="M{a} {b - 14} V{b + 14} M{a - 12} {b - 7} L{a + 12} {b + 7} M{a + 12} {b - 7} L{a - 12} {b + 7}" stroke="#d9ffe9" stroke-width="4" opacity=".7"/>' for a, b in [(-190, -50), (-120, 20), (-200, 60), (190, -50), (120, 20), (205, 60), (-90, -60), (90, -60)]) +
         '<path d="M0 -108 V74 M-256 0 H256" stroke="#c22a2a" stroke-width="26"/>'
         '<path d="M0 -104 Q-110 -210 -120 -120 Q-110 -80 0 -104 Q110 -210 120 -120 Q110 -80 0 -104Z" fill="#d93a3a"/><circle cx="0" cy="-106" r="22" fill="#a81f1f"/>')
    if tag:
        o += '<g transform="translate(150,150) rotate(8)"><path d="M-40 -30 L-60 -90" stroke="#e4e0d8" stroke-width="5"/><rect x="-110" y="-40" width="230" height="110" rx="10" fill="#e8dfc8"/>' + T(5, 40, 'SAM', 76, '#1a1a2a', SE) + '</g>'
    return o + '</g>'


def frame(x, y, w, h, inner, label, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot})"><rect x="{-w / 2 - 26}" y="{-h / 2 - 26}" width="{w + 52}" height="{h + 52}" fill="#6a4a2a"/><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="#c8b890"/>'
            f'<svg x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" viewBox="{-w / 2} {-h / 2} {w} {h}">{inner}<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="#8a6a30" opacity=".22"/></svg>'
            f'<rect x="{-w * .36}" y="{h / 2 + 34}" width="{w * .72}" height="62" fill="#c8a850"/>' + T(0, h / 2 + 82, label, 50, '#1a1010') + '</g>')


def young_nell(x, y, s=1.0, ctrl=True):
    """Nell, 1961: açık kıvırcık saç, yuvarlak gözlük, bordo elbise."""
    curls = ''.join(f'<circle cx="{a}" cy="{b}" r="22" fill="#a8783a"/>' for a, b in [(-44, -290), (-34, -320), (-12, -336), (12, -336), (34, -320), (44, -290), (-52, -262), (52, -262)])
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-30" y="-70" width="22" height="74" fill="#d6cdc2"/><rect x="8" y="-70" width="22" height="74" fill="#d6cdc2"/>'
            '<path d="M-46 -216 Q0 -232 46 -216 L84 -50 H-84Z" fill="#6a1f24"/><path d="M-20 -222 L0 -196 L20 -222Z" fill="#e4e0d8"/>'
            '<path d="M-46 -200 Q-70 -140 -30 -112 M46 -200 Q70 -140 30 -112" stroke="#6a1f24" stroke-width="24" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="0" cy="-274" rx="40" ry="46" fill="#d6cdc2"/>' + curls +
            '<circle cx="-16" cy="-274" r="13" fill="none" stroke="#3a3a3a" stroke-width="4"/><circle cx="16" cy="-274" r="13" fill="none" stroke="#3a3a3a" stroke-width="4"/><path d="M-3 -274 H3" stroke="#3a3a3a" stroke-width="4"/>'
            '<circle cx="-16" cy="-274" r="4" fill="#111"/><circle cx="16" cy="-274" r="4" fill="#111"/><path d="M-10 -248 H10" stroke="#5a3a30" stroke-width="4"/>'
            + (controller(0, -110, .62, '#c22a2a', light=True, cord=False) if ctrl else '') + '</g>')


def hand(x, y, s=1.0, flip=1, long=False):
    """Kumandayı saran el (uzun=True: Player Two)."""
    c = '#000' if long else '#c9b8a6'
    if long:
        return (f'<g transform="translate({x},{y}) scale({s * flip},{s})">'
                + ''.join(f'<path d="M150 {-90 + i * 44} Q20 {-170 + i * 46} -120 {-60 + i * 40} L-170 {-20 + i * 40}" stroke="#000" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                          f'<path d="M150 {-90 + i * 44} Q20 {-180 + i * 46} -120 {-70 + i * 40}" stroke="#ff3b3b" stroke-width="3" opacity=".55" fill="none"/>' for i in range(4))
                + '<path d="M120 -130 Q220 -110 420 -330 L520 -220 Q300 40 150 100Z" fill="#000"/><path d="M120 -130 Q220 -110 420 -330" stroke="#ff3b3b" stroke-width="4" opacity=".5" fill="none"/></g>')
    return (f'<g transform="translate({x},{y}) scale({s * flip},{s})"><path d="M-70 -40 Q-60 -90 0 -86 L90 -60 L120 220 L-30 220 Q-80 80 -70 -40Z" fill="{c}"/>'
            f'<path d="M-50 -60 L-120 -70" stroke="{c}" stroke-width="40" stroke-linecap="round"/><path d="M-40 200 L140 190 L200 640 L-20 640Z" fill="#b8892a"/></g>')


def sit_tv(game, red_ctrl=False, bg=None, s=1.0):
    return svg((bg or living_room()) + '<rect x="230" y="1060" width="620" height="260" fill="#2a1e18"/>' + crt(540, 720, game, s) + console_box(540, 1190, .8)
               + (controller(860, 1500, .8, '#c22a2a', light=True, cord=False, rot=12) if red_ctrl else '') + me(540, 1660, 1.05, view='sit_back'))


START = ('<rect width="600" height="450" fill="#05060f"/>' + ''.join(f'<rect x="{(i * 83) % 600}" y="{(i * 59) % 450}" width="4" height="4" fill="#7fb0ff" opacity=".6"/>' for i in range(40))
         + T(300, 200, 'PLAYER 1', 110, '#7fb0ff') + T(300, 310, 'PRESS START', 70, '#f4ff9a'))


def ep03(prev):
    S = {'s1': prev}
    ph = ('<rect x="-250" y="-300" width="500" height="600" fill="#5a6a58"/>' + tree(-120, 190, .95) + theo(70, 290, 1.5, smile=True))
    S['s2'] = svg('<rect width="1080" height="1920" fill="#1a1512"/><circle cx="540" cy="800" r="640" fill="url(#warm)" opacity=".6"/>' + frame(540, 780, 500, 600, ph, 'THEO  1994', -3))
    g = house(sprite(300, 224, CRIMSON, tall=True, px=10), k=2.0, l='PLAYER 2', r='06:00')
    S['s3'] = svg(living_room() + '<rect x="230" y="1060" width="620" height="260" fill="#2a1e18"/>' + crt(540, 720, g) + console_box(540, 1190, .8)
                  + '<ellipse cx="540" cy="1560" rx="240" ry="60" fill="url(#redg)"/>' + controller(540, 1545, 1.0, '#c22a2a', light=True, cord=False, rot=-14) + NIGHT.replace('.45', '.2'))
    box = ('<rect x="300" y="1090" width="480" height="330" fill="#6a4a2a"/><rect x="280" y="1050" width="520" height="60" fill="#7a5a34"/><rect x="510" y="1050" width="60" height="370" fill="#a08a58" opacity=".6"/>'
           + T(540, 1190, 'THEO', 78, '#1a0a0a', SE) + T(540, 1265, "DON'T PLAY", 58, '#8a1f1f', SE))
    S['s4'] = svg(attic() + nell(540, 1080, 1.35, pale=True) + box)
    S['s5'] = sit_tv(START, bg=living_room(tree_on=False) + NIGHT)
    S['s6'] = svg(BLACK + crt(540, 820, START, 1.3))
    plug = ('<path d="M400 1000 Q520 900 620 960 T560 1200 Q420 1290 330 1180" stroke="#222" stroke-width="26" fill="none"/>'
            '<rect x="350" y="560" width="190" height="270" rx="30" fill="#3a3a3c"/><rect x="386" y="450" width="30" height="120" fill="#c8c8c0"/><rect x="474" y="450" width="30" height="120" fill="#c8c8c0"/>'
            '<path d="M445 830 V960 Q440 1060 400 1000" stroke="#222" stroke-width="26" fill="none"/>'
            '<path d="M250 1010 Q230 760 330 700 L560 690 Q610 700 600 740 Q590 770 540 768 Q612 780 606 824 Q596 856 544 850 Q600 866 592 906 Q580 936 520 930 Q500 1010 480 1060 L480 1200 H270Z" fill="#c9b8a6"/>'
            '<path d="M380 768 H540 M390 850 H544 M390 930 H520" stroke="#a08f7e" stroke-width="7"/>'
            '<path d="M235 1150 H510 L560 1920 H170Z" fill="#b8892a"/>')
    S['s7'] = svg('<rect width="1080" height="1920" fill="#0a0708"/><circle cx="780" cy="880" r="560" fill="url(#redg)" opacity=".7"/>' + plug + controller(790, 900, 1.35, '#c22a2a', light=True, cord=False, rot=-10))
    return S


def room_tag(x=140):
    return f'<rect x="{x - 17}" y="119" width="34" height="42" fill="none" stroke="#f4ff9a" stroke-width="2.5"/>' + T(x, 113, 'MY ROOM', 14, '#f4ff9a')


def ep04(prev):
    S = {'s1': prev}
    g = house(sprite(140, 218, BLUE, tag='P1', px=8), cx=300, cy=175, k=1.15, l='', r='00:07')
    S['s2'] = svg(my_room() + '<rect x="230" y="1060" width="520" height="260" fill="#2a1e18"/>' + crt(500, 760, g, .9) + console_box(500, 1190, .8) + me(500, 1660, 1.05, view='sit_back'))
    g = house(room_tag() + sprite(310, 225, CRIMSON, tall=True, tag='P2', px=11) + '<path d="M270 190 h-34 M246 180 l-12 10 l12 10" stroke="#ff3b3b" stroke-width="5" fill="none"/>', cx=225, k=2.3, l='UPSTAIRS', r='02:41')
    S['s3'] = svg(BLACK + crt(540, 820, g, 1.3))
    g = house(room_tag() + sprite(150, 222, BLUE, tag='P1', px=10) + sprite(205, 226, CRIMSON, tall=True, tag='P2', px=12), cx=175, cy=172, k=3.2, l='RULE 2', r='04:18')
    S['s4'] = svg(BLACK + crt(540, 820, g, 1.3, red=True))
    # s5 yürüyen ayak sesleri: tavan-koridor, uzun gölge
    steps = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .36}" fill="#050406" opacity=".85"/><ellipse cx="{x}" cy="{y}" rx="{w * 1.5}" ry="{w * .7}" fill="none" stroke="#f4ff9a" stroke-width="5" opacity="{o}"/>' for x, y, w, o in
                    [(470, 1370, 26, .25), (600, 1430, 34, .4), (460, 1510, 44, .6), (620, 1610, 56, .85)])
    S['s5'] = svg(hallway() + NIGHT + '<path d="M480 1330 Q470 900 420 560 Q400 300 540 270 Q680 300 660 560 Q610 900 600 1330Z" fill="#000" opacity=".72"/><path d="M430 620 Q330 900 350 1180 M650 620 Q750 900 730 1180" stroke="#000" stroke-width="30" opacity=".72" fill="none"/>' + steps)
    g = house(room_tag() + sprite(150, 222, BLUE, tag='P1', px=10) + sprite(194, 226, CRIMSON, tall=True, tag='P2', px=12), cx=175, cy=172, k=3.2, l='', r='05:59') + '<rect width="600" height="450" fill="#000" opacity=".45"/><rect x="110" y="165" width="380" height="120" fill="#0a0c24" stroke="#fff" stroke-width="7"/>' + T(300, 256, 'PAUSED', 100, '#fff')
    S['s6'] = svg(BLACK + crt(540, 820, g, 1.3))
    S['s7'] = svg(bedroom_door() + knock(540, 780) + me(230, 1700, 1.05, scared=True) + RED)
    return S


def ep05(prev):
    S = {'s1': prev}
    scr = ''.join(f'<path d="M{430 + i * 60} {380 + i * 14} Q{440 + i * 60} 560 {410 + i * 62} {720 + i * 26}" stroke="#e8dfc8" stroke-width="{13 - i}" fill="none" stroke-linecap="round"/>' for i in range(4))
    S['s2'] = svg(hallway(doors=False) + '<rect x="330" y="330" width="420" height="964" fill="#6a4a2e" stroke="#33241a" stroke-width="24"/><rect x="386" y="800" width="308" height="420" fill="#5a3f28"/><circle cx="706" cy="860" r="18" fill="#c8a850"/>' + scr + me(230, 1680, 1.1, look_up=True, controller_on=False))
    # s3 kâğıt harita + mavi kumanda
    lines = ''
    for x in (250, 340, 430, 640, 730, 820):
        lines += f'<rect x="{x - 28}" y="700" width="56" height="86" fill="none" stroke="#1a2a5a" stroke-width="6"/>'
    S['s3'] = svg('<rect width="1080" height="1920" fill="#3a2718"/>' + ''.join(f'<path d="M0 {y} H1080" stroke="#2e1e12" stroke-width="8"/>' for y in range(100, 1920, 160)) +
                  '<g transform="rotate(-2 540 800)"><rect x="150" y="380" width="780" height="840" fill="#e8dfc8"/>' + T(540, 460, 'THE HOUSE', 62, '#1a2a5a', SE) +
                  '<path d="M200 660 L540 510 L880 660 V1160 H200Z M200 660 H880 M200 860 H880" stroke="#1a2a5a" stroke-width="8" fill="none"/>' + lines +
                  '<path d="M260 1130 L320 940 L380 1130Z" stroke="#1f6a3a" stroke-width="7" fill="none"/><rect x="620" y="970" width="140" height="110" stroke="#1a2a5a" stroke-width="7" fill="none"/>'
                  + T(540, 640, 'attic', 44, '#1a2a5a', SE) + T(500, 1050, 'tree, TV', 40, '#1a2a5a', SE) + '<path d="M760 760 l60 60 l110 -170" stroke="#a81418" stroke-width="0" fill="none"/></g>'
                  '<g transform="translate(800,1130) rotate(35)"><rect x="-18" y="-250" width="36" height="300" fill="#e8b84a"/><path d="M-18 50 H18 L0 100Z" fill="#c9b8a6"/></g>' + controller(270, 1500, 1.1, BLUE, cord=False, rot=-14))
    # s4 gerçek koridorda 6 kapı
    ds = ''
    for i, x in enumerate((60, 200, 340, 620, 760, 900)):
        ds += (f'<rect x="{x}" y="640" width="116" height="650" fill="#6a4a2e" stroke="#33241a" stroke-width="12"/><rect x="{x + 22}" y="690" width="72" height="200" fill="#5a3f28"/><rect x="{x + 22}" y="940" width="72" height="290" fill="#5a3f28"/><circle cx="{x + 98}" cy="930" r="8" fill="#c8a850"/>' + T(x + 58, 600, i + 1, 100, '#f4ff9a'))
    S['s4'] = svg(hallway(doors=False) + ds + me(538, 1720, 1.05, controller_on=False))
    nums = ''.join(T(x, 158, i + 1, 30, '#f4ff9a') for i, x in enumerate((70, 140, 210, 300, 390, 460, 530)))
    g = house(nums + '<circle cx="300" cy="140" r="32" fill="none" stroke="#ff3b3b" stroke-width="5"/>' + sprite(255, 220, BLUE, tag='P1', px=8), cx=300, cy=170, k=1.18, l='', r='PAUSED')
    S['s5'] = svg(BLACK + crt(540, 820, g, 1.3))
    mug = '<rect x="700" y="1000" width="130" height="110" rx="14" fill="#e8dfc8"/><path d="M830 1020 q60 30 0 70" stroke="#e8dfc8" stroke-width="16" fill="none"/><path d="M750 1000 L790 850" stroke="#b0b0a8" stroke-width="12"/><path d="M730 980 q-16 -40 4 -76 M690 1040 q-24 14 0 36 M850 1100 q24 -10 26 -30" stroke="#fff" stroke-width="6" opacity=".5" fill="none"/>'
    S['s6'] = svg(kitchen_morning() + nell(440, 1100, 1.7, pale=True) + '<path d="M540 800 Q680 850 780 880" stroke="#5a1a1f" stroke-width="56" fill="none" stroke-linecap="round"/><circle cx="786" cy="878" r="28" fill="#ddd6cc"/>' + mug + '<rect x="60" y="1100" width="960" height="40" fill="#4a3424"/>')
    S['s7'] = svg(hallway() + '<circle cx="540" cy="860" r="420" fill="url(#glow)" opacity=".5"/><rect x="380" y="560" width="320" height="730" fill="none" stroke="#a8ffd0" stroke-width="7" stroke-dasharray="26 20" opacity=".75"/>' + T(540, 990, '?', 260, '#a8ffd0', extra='opacity=".7"') + me(540, 1740, 1.1, view='sit_back', controller_on=False) + RED)
    return S


def ep06(prev):
    S = {'s1': prev}
    S['s2'] = svg(hallway() + NIGHT + knock(600, 820) + '<g transform="translate(330,1000)"><path d="M-120 420 L-60 120 Q-60 -20 60 -90 L190 -190 Q250 -200 252 -140 L240 -60 Q180 20 120 60 L110 420Z" fill="#c9b8a6"/><g transform="rotate(-32 130 -90)"><rect x="20" y="-200" width="230" height="210" rx="50" fill="#c9b8a6"/><path d="M76 -196 V-90 M134 -198 V-90 M192 -196 V-90 M40 -84 H236" stroke="#8f7d6c" stroke-width="8" stroke-linecap="round"/><rect x="30" y="-86" width="150" height="56" rx="28" fill="#d6c6b4" stroke="#8f7d6c" stroke-width="6"/></g><path d="M-160 230 L150 200 L170 920 H-260Z" fill="#b8892a"/></g>')
    # s3 yırtık kâğıt şeritleri düşerken
    strips = ''.join(f'<path d="M{x} {y} q{w} 40 {w * 1.2} {h} q-40 -20 -{w * .9} -30Z" fill="#c8bfa8" opacity=".8"/>' for x, y, w, h in [(200, 1180, 90, 200), (760, 1120, 110, 230), (400, 1400, 120, 120)])
    S['s3'] = svg(upstairs_hall() + strips + me(230, 1700, 1.1, scared=True, controller_on=False))
    S['s4'] = svg(theo_room(tv=False))
    S['s5'] = svg(theo_room(tv=False) + NIGHT + '<rect x="200" y="1200" width="680" height="150" fill="#3a2a1e"/>' + crt(540, 910, '<rect width="600" height="450" fill="#1f5a40"/><rect width="600" height="450" fill="#a8ffd0" opacity=".25"/>' + ''.join(f'<rect x="0" y="{y}" width="600" height="8" fill="#eafff4" opacity=".25"/>' for y in range(20, 450, 46)), 1.0)
                  + '<ellipse cx="540" cy="1400" rx="420" ry="90" fill="url(#glow)"/><path d="M880 1290 Q980 1300 960 1420 Q900 1500 800 1470" stroke="#1a1a1a" stroke-width="14" fill="none"/><g transform="translate(790,1468) rotate(-70)"><rect x="-22" y="-30" width="44" height="56" rx="8" fill="#1a1a1a"/><rect x="-14" y="-54" width="8" height="26" fill="#b0b0a8"/><rect x="6" y="-54" width="8" height="26" fill="#b0b0a8"/></g>')
    g = house('<rect x="262" y="120" width="76" height="106" fill="#122a20" stroke="#4fd67a" stroke-width="4"/>' + sprite(300, 216, GREEN, px=11) + sprite(110, 216, BLUE, px=8), cx=300, cy=175, k=1.9, l='1994', r='LIVE')
    S['s6'] = svg(BLACK + crt(540, 820, g, 1.3))
    g = zoom(room_game(300, '').replace(sprite(300, 370, GREEN, tag='THEO', px=30), eyed(300, 372, GREEN, 34, tag='THEO')), 300, 260, 1.45)
    S['s7'] = svg(BLACK + crt(540, 820, g, 1.3))
    return S


def ep07(prev):
    S = {'s1': prev}
    S['s2'] = svg(theo_room(tv=False) + '<rect x="200" y="1200" width="680" height="130" fill="#3a2a1e"/>' + crt(540, 910, room_game(300), .95) + me(540, 1720, 1.05, view='sit_back', controller_on=False))
    ks = ''
    for i, c in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
        x, y = 40 + (i % 7) * 75, 95 + i // 7 * 82
        hot = c == 'D'
        ks += f'<rect x="{x}" y="{y}" width="68" height="74" fill="{"#a8ffd0" if hot else "#1f4a38"}"/>' + T(x + 34, y + 58, c, 60, '#0a1a12' if hot else '#8fd6b0')
    g = '<rect width="600" height="450" fill="#122a20"/>' + ks + sprite(299, 251, GREEN, px=14) + T(34, 60, 'D_', 60, '#f4ff9a', anchor='start') + T(566, 56, 'THEO', 50, GREEN, anchor='end')
    S['s3'] = svg(BLACK + crt(540, 820, g, 1.3))
    g = '<rect width="600" height="450" fill="#0a1812"/>' + T(300, 150, "DON'T", 130, '#a8ffd0') + T(300, 265, 'PICK UP', 120, '#a8ffd0') + T(270, 420, 'RED', 180, '#ff3b3b') + sprite(490, 415, GREEN, px=20)
    S['s4'] = svg(BLACK + crt(540, 820, g, 1.3))
    S['s5'] = svg(living_room() + '<circle cx="330" cy="1080" r="420" fill="url(#warm)"/>' + gift(700, 1250, .55, tag=False, rot=20) + nell(540, 1500, 1.75) + me(880, 1760, .9, controller_on=False))
    n = nell(540, 1560, 2.4).replace('M-12 -296 Q0 -302 12 -296', 'M-24 -302 Q0 -276 24 -302')
    S['s6'] = svg('<rect width="1080" height="1920" fill="#14100e"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".35"/>' for x, y, r, c in [(150, 420, 50, '#ff3b3b'), (250, 760, 40, '#f4ff9a'), (880, 380, 60, '#7fb0ff'), (930, 800, 44, '#a8ffd0'), (130, 1050, 56, '#7fb0ff'), (960, 1080, 40, '#ff3b3b'), (380, 260, 34, '#a8ffd0'), (720, 240, 40, '#f4ff9a')]) + '<circle cx="540" cy="800" r="560" fill="url(#warm)" opacity=".5"/>' + n)
    S['s7'] = svg(living_room() + NIGHT + '<circle cx="540" cy="900" r="620" fill="url(#warm)" opacity=".9"/>' + '<ellipse cx="540" cy="1060" rx="430" ry="60" fill="#000" opacity=".5"/>' + gift(540, 880, 1.5))
    return S


def ep08(prev):
    S = {'s1': prev}
    g = house(sprite(300, 218, GREEN, tag='THEO', px=9) + sprite(420, 218, BLUE, tag='P1', px=9), k=1.7, r='00:00')
    S['s2'] = sit_tv(g, red_ctrl=True)
    g = house(sprite(395, 218, GREEN, tag='THEO', px=10) + sprite(300, 224, CRIMSON, tall=True, tag='P2', px=13) + '<path d="M240 176 h26 M232 192 h34 M240 208 h26" stroke="#ff3b3b" stroke-width="4" opacity=".7"/>', cx=335, cy=170, k=2.5, l='RUN', r='01:12')
    S['s3'] = svg(BLACK + crt(540, 820, g, 1.3))
    g = '<rect width="600" height="450" fill="#1f2a4a"/><rect y="400" width="600" height="50" fill="#141c38"/><rect x="30" y="40" width="110" height="150" fill="#7a5a2a"/><rect x="470" y="40" width="110" height="150" fill="#7a5a2a"/>' + eyed(300, 420, CRIMSON, 48, tall=True) + sprite(95, 410, BLUE, px=22, tag='P1') + sprite(510, 410, GREEN, px=22, tag='THEO')
    S['s4'] = svg(BLACK + crt(540, 820, g, 1.3))
    refl = ('<rect width="600" height="450" fill="#16202e"/><circle cx="240" cy="300" r="300" fill="url(#blueg)"/>'
            '<path d="M600 450 V60 Q520 -20 400 20 Q330 60 360 120 Q440 120 470 220 L440 450Z" fill="#000"/>' + me(220, 760, 1.45, scared=True, controller_on=False)
            + '<g transform="rotate(-24 400 120)">' + player_two(400, 120, .95, face_only=True) + '</g>')
    S['s5'] = svg(BLACK + crt(540, 820, refl, 1.3, glass=True) + controller(540, 1450, 1.0, BLUE, cord=False))
    arm = ('<path d="M1080 1010 Q820 830 560 850 Q380 860 230 1010 L330 1210 Q520 1080 640 1100 Q860 1130 1080 1330Z" fill="#b8892a"/><path d="M560 850 Q600 960 640 1100 M800 900 Q800 1010 850 1160" stroke="#8f6a1e" stroke-width="10" fill="none"/>'
           '<path d="M240 1000 Q120 1050 130 1180 Q180 1290 340 1206Z" fill="#c9b8a6"/>' + controller(190, 1190, .95, BLUE, cord=False, rot=-20))
    fingers = ''.join(f'<path d="M1080 {380 + i * 60} Q{860 - i * 16} {460 + i * 40} {720 - i * 90} {760 + i * 26} L{640 - i * 100} {1010 + i * 16}" stroke="#ff3b3b" stroke-width="50" opacity=".35" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M1080 {380 + i * 60} Q{860 - i * 16} {460 + i * 40} {720 - i * 90} {760 + i * 26} L{640 - i * 100} {1010 + i * 16}" stroke="#000" stroke-width="42" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for i in range(4))
    S['s6'] = svg('<rect width="1080" height="1920" fill="#1a2434"/><circle cx="420" cy="860" r="700" fill="url(#blueg)"/>' + arm + fingers)
    g = '<rect width="600" height="450" fill="#1f2a4a"/><rect y="380" width="600" height="70" fill="#141c38"/><rect x="60" y="60" width="110" height="170" fill="#7a5a2a"/><rect x="430" y="60" width="110" height="170" fill="#7a5a2a"/><circle cx="300" cy="260" r="260" fill="url(#redg)"/>' + sprite(300, 400, CRIMSON, px=42, tag='P1')
    S['s7'] = svg(BLACK + crt(540, 620, g, 1.05, red=True) + '<circle cx="600" cy="1200" r="620" fill="url(#blueg)"/><circle cx="800" cy="1150" r="420" fill="url(#redg)" opacity=".7"/>' + hand(330, 1240, 1.0, -1) + hand(750, 1240, 1.0, 1) + controller(540, 1180, 1.9, BLUE, cord=False) + '<g opacity="1">' + hand(700, 1190, 1.05, 1, long=True) + '</g>')
    return S


def ep09(prev):
    S = {'s1': prev}
    g = '<rect width="600" height="450" fill="#1f2a4a"/><rect y="400" width="600" height="50" fill="#141c38"/>' + sprite(130, 410, CRIMSON, tall=True, px=30) + sprite(470, 410, GREEN, px=34, tag='THEO') + '<rect x="521" y="240" width="30" height="86" fill="#4fd67a"/>' + '<rect x="100" y="40" width="400" height="120" fill="#0a0c24" stroke="#fff" stroke-width="7"/>' + T(300, 132, 'PAUSED', 104, '#fff')
    S['s2'] = svg(BLACK + crt(540, 820, g, 1.3))
    g = '<rect width="600" height="450" fill="#1f2a4a"/><rect y="380" width="600" height="70" fill="#141c38"/><circle cx="220" cy="260" r="240" fill="url(#blueg)"/>' + sprite(220, 400, BLUE, px=40, tag='P1') + sprite(430, 400, GREEN, px=32, tag='THEO')
    S['s3'] = svg(living_room() + NIGHT + '<rect x="230" y="1040" width="620" height="280" fill="#2a1e18"/>' + crt(540, 700, g, 1.0) + me(540, 1760, 1.35, scared=True))
    win = '<rect x="640" y="250" width="300" height="360" fill="#b8c4d4" stroke="#16120c" stroke-width="18"/><path d="M790 250 V610 M640 430 H940" stroke="#16120c" stroke-width="12"/><path d="M640 560 Q720 530 790 560 T940 550 V610 H640Z" fill="#e8eef5"/><path d="M640 250 L940 250 L700 1500 L100 1500Z" fill="#cfd6e0" opacity=".10"/>'
    S['s4'] = svg(living_room() + win + '<rect x="330" y="1100" width="460" height="220" fill="#2a1e18"/>' + crt(560, 930, '<rect width="600" height="450" fill="#0a0c24"/>' + T(300, 210, 'LOAD GAME', 110, '#f4ff9a') + T(300, 310, 'SAVED: 3', 74, '#7fb0ff'), .62) + console_box(560, 1200, .7) + me(560, 1680, 1.05, view='sit_back'))
    row = lambda y, n, name, yr, c, bg: f'<rect x="40" y="{y}" width="520" height="92" fill="{bg}" stroke="{c}" stroke-width="5"/>' + T(64, y + 64, f'SAVE {n}', 44, '#9ab0e0', anchor='start') + T(330, y + 68, name, 66, c) + T(540, y + 64, yr, 48, '#d9c9a0', anchor='end')
    g = '<rect width="600" height="450" fill="#0a0c24"/>' + T(300, 72, 'WHO IS PLAYING?', 60, '#fff') + row(100, 1, 'NELL', '1961', '#e4e0d8', '#141c38') + row(210, 2, 'THEO', '1994', GREEN, '#141c38') + row(320, 3, 'SAM', '2026', '#ff5a5a', '#3a0c14')
    S['s5'] = svg(BLACK + crt(540, 820, g, 1.3))
    S['s6'] = svg('<rect width="1080" height="1920" fill="#2a2016"/>' + ''.join(f'<path d="M{x} 0 V1320" stroke="#33281c" stroke-width="30"/>' for x in range(40, 1080, 90)) + '<rect y="1320" width="1080" height="600" fill="#1a120c"/>' + tree(180, 1240, 1.05) + '<circle cx="540" cy="1000" r="520" fill="url(#warm)" opacity=".6"/>' + T(580, 330, '1961', 170, '#f4ff9a') + young_nell(580, 1330, 2.5) + '<rect width="1080" height="1920" fill="#8a6a30" opacity=".12"/>')
    th = theo(560, 1330, 2.4, ctrl=True).replace('#3b6fd1', '#c22a2a')
    S['s7'] = svg(living_room() + NIGHT + '<path d="M390 1330 Q300 700 450 360 Q560 250 670 360 Q820 700 730 1330Z" fill="#000" opacity=".8"/>' + player_two(560, 390, 1.0, face_only=True) + th + '<circle cx="560" cy="1022" r="260" fill="url(#redg)"/><circle cx="560" cy="985" r="10" fill="#fff"/>' + T(560, 245, '1994', 140, '#ff3b3b') + RED)
    return S


def ep10(prev, last):
    S = {'s1': prev}
    S['s2'] = svg(living_room() + '<circle cx="300" cy="1000" r="420" fill="url(#warm)"/>' + sofa(560, 1390, 1.35) + nell(420, 1400, 1.45, pale=True) + me(740, 1420, 1.3, controller_on=False))
    fr = lambda x, y, inner, lab: frame(x, y, 250, 330, inner, lab)
    S['s3'] = svg('<rect width="1080" height="1920" fill="#2a1e24"/>' + ''.join(f'<path d="M{x} 0 V1920" stroke="#33252c" stroke-width="30"/>' for x in range(40, 1080, 90)) + '<circle cx="540" cy="800" r="640" fill="url(#warm)" opacity=".5"/>' +
                  fr(320, 520, young_nell(0, 150, .82), 'NELL') + fr(760, 520, theo(0, 150, .82, ctrl=True).replace('#3b6fd1', '#c22a2a'), 'THEO') +
                  fr(540, 1020, '<rect x="-125" y="-165" width="250" height="330" fill="#0c0a0a"/>' + T(0, 70, '?', 220, '#ff3b3b'), 'SAM'))
    S['s4'] = svg('<rect width="1080" height="1920" fill="#0e0a0a"/><circle cx="540" cy="820" r="600" fill="url(#redg)" opacity=".35"/>' + nell(540, 1560, 2.4, pale=True, whisper=True) + '<path d="M498 800 q-12 46 0 70 M582 800 q12 46 0 70" stroke="#9ad0ff" stroke-width="9" stroke-linecap="round" fill="none"/>')
    S['s5'] = svg('<rect width="1080" height="1920" fill="#241418"/><circle cx="540" cy="860" r="640" fill="url(#redg)" opacity=".7"/><path d="M130 640 L300 560 L380 640 L480 560 L620 640 L740 550 L830 650 L960 620 L900 860 L970 1080 L800 1050 L700 1170 L560 1090 L420 1180 L300 1070 L120 1110 L190 860Z" fill="#1f6a3a"/><path d="M200 700 L320 640 L460 660 L620 690 L760 640 L880 700 L850 860 L890 1010 L700 1070 L540 1040 L380 1080 L210 1010 L240 860Z" fill="#e8dfc8"/>'
                  + controller(540, 860, 2.0, '#c22a2a', light=True, cord=False)
                  + ''.join(f'<g transform="translate({x},{y}) scale({f},1)"><path d="M-40 -90 Q30 -130 60 -60 L70 40 Q40 110 -40 120 L-120 90Z" fill="#ddd6cc"/><path d="M-70 -110 L-220 -10 V260 L-50 140Z" fill="#6a1f24"/><path d="M-62 -110 L-40 140" stroke="#e4e0d8" stroke-width="18"/></g>' for x, y, f in [(190, 1000, 1), (890, 1000, -1)]))
    # s6: Nell'in arkasında TV, yeşil sprite oturuyor
    seat = ('<g transform="translate(300,372)"><rect x="-34" y="-98" width="68" height="60" fill="#4fd67a"/><rect x="-46" y="-40" width="92" height="40" fill="#4fd67a"/><rect x="46" y="-20" width="44" height="20" fill="#4fd67a"/>'
            '<rect x="-20" y="-66" width="14" height="6" fill="#0a1a12"/><rect x="8" y="-66" width="14" height="6" fill="#0a1a12"/></g>' + T(300, 256, 'THEO', 44, GREEN))
    g = zoom(room_game(300).replace(sprite(300, 370, GREEN, tag='THEO', px=30), seat), 300, 280, 1.25)
    S['s6'] = svg(BLACK + crt(540, 820, g, 1.3))
    S['s7'] = last
    return S


VO = {
    3: [('in', ['red'], "Grandma whispered, He's not in the GAME anymore."),
        ('in', [], "Then she told me about Theo. Her son. Christmas Eve, 1994. He was TWELVE."),
        ('left', ['flicker'], "He sat down to play that console. By morning, the game was still running. And the rug was EMPTY."),
        ('up', [], "She locked it in the attic, and never spoke his name again. But she wouldn't look at me when she said it."),
        ('in', ['static', 'flicker'], "That night, I left it unplugged. No power. No cable. At twelve, the TV turned itself ON."),
        ('in', ['static'], "Player one. Press START."),
        ('in', ['red', 'shake'], "The plug was still in my hand. And the red light was already ON.")],
    4: [('in', ['red'], "The plug was in my hand. The red light was ON."),
        ('in', ['static'], "Rule one. Never put your controller down. So I dragged it all up to my bedroom, locked the door, and played BLUE."),
        ('left', ['static'], "In the game, the red sprite was upstairs. Walking down the hallway. Straight to MY room."),
        ('in', ['shake'], "Rule two. Never let him reach it. I blocked the door with my blue sprite. He just stood there. WAITING."),
        ('up', ['flicker'], "Then I heard footsteps. Not from the TV. From the REAL hallway."),
        ('in', ['static'], "Five fifty-nine. I hit PAUSE. He was one step away."),
        ('in', ['red', 'shake'], "In the real hallway, the footsteps stopped outside my door. And something KNOCKED.")],
    5: [('in', ['red', 'shake'], "Something KNOCKED on my door. Then, silence."),
        ('up', [], "I waited for daylight. There were scratches down the wood. Long ones. All of them near the TOP."),
        ('in', [], "The game was still paused, so I drew a map. Same stairs. Same attic. Same Christmas tree. It was our house, EXACTLY."),
        ('right', [], "Except for one thing. I counted the doors in our hallway. SIX."),
        ('in', ['static'], "I counted the doors in the game. SEVEN."),
        ('in', ['flicker'], "I asked Grandma what used to be there. She didn't answer. She just kept stirring her tea. Her hand was SHAKING."),
        ('in', ['red'], "The game had one more room upstairs. Right where our hallway has only WALLPAPER.")],
    6: [('in', ['red'], "One more room. Behind the WALLPAPER."),
        ('in', ['shake'], "I waited until Grandma was asleep. Then I knocked on the wall. It was HOLLOW."),
        ('in', ['flicker'], "I tore the paper down, strip after strip. And there it was. A DOOR."),
        ('right', [], "Inside, it was still 1994. His posters. His unmade bed. Thirty-two years of dust."),
        ('in', ['static', 'flicker'], "And a little TV on the floor. It wasn't plugged in. It was ON."),
        ('in', ['static'], "It was the same pixel house. But someone was standing in the hidden room. Not blue. Not red. GREEN."),
        ('in', ['red'], "On Theo's TV, the little green sprite had a name tag. It said THEO. And it turned to LOOK at me.")],
    7: [('in', ['red'], "The green sprite turned, and LOOKED at me."),
        ('in', [], "It was Christmas Eve. Thirty-two years to the day. I whispered, Theo? And the little sprite NODDED."),
        ('in', ['static'], "Then his floor turned into letters. He walked across them, one by one. He was trying to WRITE."),
        ('in', ['static', 'shake'], "DON'T. PICK. UP. RED."),
        ('left', [], "I ran downstairs to tell Grandma. She was by the tree, wrapping one last gift. She hid it behind her BACK."),
        ('in', ['flicker'], "Then she smiled. For the first time all week. Open it tomorrow, dear."),
        ('in', ['red'], "Grandma's present had my name on it. And it was shaped exactly like a CONTROLLER.")],
    8: [('in', ['red'], "A present, shaped like a CONTROLLER."),
        ('in', ['static'], "I didn't open it. At midnight, the red light came on again. I grabbed BLUE, and I played."),
        ('left', ['shake'], "Theo was out of his room, running down the hallway. And the red one was CHASING him."),
        ('in', ['static'], "I stepped between them. The red one stopped. Then it turned, and looked out of the screen. At ME."),
        ('in', ['flicker'], "The picture went black. In the glass, I saw my own face. And something very tall, BENDING over my shoulder."),
        ('in', ['shake'], "Cold fingers slid down my sleeve. My REAL sleeve. I couldn't move."),
        ('in', ['red', 'shake'], "In the dark glass, a long hand closed over mine. And my blue sprite turned RED.")],
    9: [('in', ['red', 'shake'], "A long hand closed over mine. My sprite turned RED."),
        ('in', ['static'], "Then everything froze. PAUSED. But I hadn't touched it. The little green sprite had one hand UP."),
        ('in', ['flicker'], "I pulled free. My sprite was blue again. THEO had saved me."),
        ('in', [], "On Christmas morning, I opened the save menu. I wanted to know who else had played."),
        ('in', ['static'], "Save one. Nell, 1961. Save two. Theo, 1994. Save three was MY name. And I never made it."),
        ('in', ['flicker'], "Grandma played it first, in 1961. She got out by handing someone the RED controller."),
        ('in', ['red'], "In 1994, that someone was THEO.")],
    10: [('in', ['red'], "In 1994, that someone was THEO."),
         ('in', [], "I asked her if it was true. She sat down beside the tree, and she didn't even DENY it."),
         ('up', ['flicker'], "It never leaves this family, she said. First me. Then my boy. Somebody has to hold the RED one."),
         ('in', ['flicker'], "Red is never empty. Theo has held it for thirty-two years. Let him REST."),
         ('in', ['red'], "She tore the paper off my present herself. It was still WARM."),
         ('in', ['static'], "Behind her, the TV came on. The little green sprite was sitting on the floor. He looked so SMALL."),
         ('in', ['red'], "Grandma put the red controller in my lap. And from the TV, Theo's voice said, Please. I'm so TIRED.")],
}

if __name__ == '__main__':
    E = {}
    prev = ep02(ep01())['s6']
    for n, f in ((3, ep03), (4, ep04), (5, ep05), (6, ep06), (7, ep07), (8, ep08), (9, ep09)):
        E[n] = f(prev); prev = E[n]['s7']
    E[10] = ep10(prev, ep11()['s1'])
    for n, S in E.items():
        S['hook'] = scare(mouth=n % 2 == 0, fingers=n % 3 != 0)
        for k, v in S.items():
            open(os.path.join(HERE, f'ep{n:02d}-{k}.svg'), 'w').write(v)
        spec = {'format': 'short', 'voice': 'bm_george', 'speed': 0.92, 'title': f'Player Two — Part {n} 😨 #scarystories #horror', 'description': '',
                'series': 'Player Two', 'episode': n, 'total': 12, 'hook_svg': f'ep{n:02d}-hook.svg'}
        if n % 2:
            spec['next'] = 'TONIGHT'
        spec['scenes'] = [{'svg_file': f'ep{n:02d}-s{i + 1}.svg', 'move': m, 'fx': fx, 'vo': vo} for i, (m, fx, vo) in enumerate(VO[n])]
        json.dump(spec, open(os.path.join(HERE, f'ep{n:02d}.json'), 'w'), ensure_ascii=False, indent=1)
        print(n, sum(len(v[2].split()) for v in VO[n]), 'kelime')
