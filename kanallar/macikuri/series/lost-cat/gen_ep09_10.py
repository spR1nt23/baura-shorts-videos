#!/usr/bin/env python3
"""Lost Cat Part 9-10 sahneleri (yılbaşı gecesi, gece yarısından hemen sonra). Yeni bileşenler: cat_purr, cass_owner (atkısı ve örgüleri açığa çıkmış Owner), cass_bits, scream_head (ağzında zil), long_hand, tag, open_coat, note (Cass'in el yazısı), growth, hug, pov_hands."""
import json
from gen import *
from gen_ep03_04 import *
from gen_ep05_06 import *
from gen_ep07_08 import *

DARK = (0, 0, 0, 0)
YEL, RED = '#c29a2e', '#a8482a'  # solmuş atkı / örgü


def cat_purr(x, y, s=1.0):
    """Gözleri kapalı, mırıldanan Biscuit."""
    lids = ''.join(f'<ellipse cx="{e}" cy="-214" rx="20" ry="20" fill="#d9812e"/><path d="M{e - 17} -216 Q{e} -198 {e + 17} -216" stroke="#3a1c0a" stroke-width="7" fill="none" stroke-linecap="round"/>' for e in (-30, 30))
    return cat(x, y, s) + f'<g transform="translate({x},{y}) scale({s})">{lids}</g>'


def braid(x, y, s=1.0, n=7, sway=6):
    return f'<g transform="translate({x},{y}) scale({s})">' + ''.join(f'<ellipse cx="{(-1) ** i * sway}" cy="{i * 22}" rx="16" ry="17" fill="{RED if i % 2 else "#bf5a34"}"/>' for i in range(n)) + f'<rect x="-13" y="{n * 22 - 14}" width="26" height="12" rx="5" fill="{YEL}"/><path d="M-9 {n * 22} L-14 {n * 22 + 34} M0 {n * 22} V{n * 22 + 40} M9 {n * 22} L14 {n * 22 + 34}" stroke="{RED}" stroke-width="8" stroke-linecap="round"/></g>'


def cass_bits(x, y, s, tilt):
    """Owner başına atkı, tasma ve örgüler. owner_head ile aynı dönüşüm."""
    return (f'<g transform="translate({x},{y}) rotate({tilt}) scale({s})">' + braid(-62, 40, .8) + braid(62, 40, .8) +
            f'<path d="M-40 206 Q0 236 40 206" stroke="{YEL}" stroke-width="34" fill="none" stroke-linecap="round"/><path d="M20 220 L30 318" stroke="{YEL}" stroke-width="28"/><path d="M17 292 l28 -4 M22 318 l-2 14 M32 318 v14 M42 316 l3 14" stroke="#8a6a1c" stroke-width="5"/></g>' + collar(x, y, s, tilt))


def cass_owner(x, y, s=1.0, dark=.1, arm=False):
    return owner(x, y, s, dark, arm) + f'<g transform="translate({x},{y}) scale({s})">' + cass_bits(0, -930, .95, -16) + '</g>'


def scream_head(x, y, s, tilt):
    """Ağzı açık baş; ses yerine zil."""
    return (owner_head(x, y, s, tilt) + f'<g transform="translate({x},{y}) rotate({tilt}) scale({s})"><path d="M0 14 Q34 16 32 56 Q28 96 0 97 Q-28 96 -32 56 Q-34 16 0 14Z" fill="#4a1010"/><path d="M0 22 Q26 24 25 56 Q22 89 0 90 Q-22 89 -25 56 Q-26 24 0 22Z" fill="#1c0406"/>' + bell(0, 58, .62) + '</g>')


def long_hand(x, y, s=1.0, rot=0):
    """Owner'ın aşağıyı gösteren eli: tek uzun parmak, diğerleri kıvrık. (x,y) = bilek."""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M0 0 L6 60" stroke="#050406" stroke-width="52" stroke-linecap="round"/><path d="M-8 60 L-16 150 L-10 250" stroke="#050406" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            '<path d="M14 66 q34 60 0 84 M28 56 q44 50 14 82 M36 40 q50 36 26 70" stroke="#050406" stroke-width="17" fill="none" stroke-linecap="round"/></g>')


def spot(x, y, r, op=.8):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#warm)" opacity="{op}"/>'


def tag():
    """Künye tam ekran, yazısı okunur."""
    e = lambda y, s, z: text(541, y + 3, s, z, '#fff0a8', 'Special Elite') + text(540, y, s, z, '#33240a', 'Special Elite')
    return ('<rect width="1080" height="1920" fill="#0d090c"/><path d="M330 0 H750 L770 330 H310Z" fill="#050406"/><path d="M-40 90 Q540 330 1120 90 V250 Q540 500 -40 250Z" fill="#c22a2a"/><path d="M-40 120 Q540 360 1120 120" stroke="#e85a4a" stroke-width="12" fill="none"/><path d="M-40 226 Q540 474 1120 226" stroke="#7a1a1a" stroke-width="8" stroke-dasharray="34 20" fill="none"/>'
            '<circle cx="540" cy="400" r="46" fill="none" stroke="#8a7024" stroke-width="20"/><circle cx="552" cy="832" r="412" fill="#000" opacity=".5"/><circle cx="540" cy="820" r="410" fill="#d8b64c"/><circle cx="540" cy="820" r="410" fill="none" stroke="#7a6420" stroke-width="16"/><circle cx="540" cy="820" r="376" fill="none" stroke="#a88a34" stroke-width="6"/><circle cx="540" cy="462" r="22" fill="#0d090c"/>'
            '<path d="M250 640 l70 -24 M770 1040 l60 -40 M300 1050 l44 24 M800 640 l34 40 M690 520 l40 14" stroke="#a88a34" stroke-width="6" stroke-linecap="round"/><path d="M230 700 Q290 540 430 490" stroke="#fff6c0" stroke-width="20" fill="none" stroke-linecap="round" opacity=".7"/>'
            + e(640, 'MY NAME IS', 76) + e(822, 'CASS', 210) + '<path d="M300 862 H780" stroke="#8a7024" stroke-width="5"/>' + e(945, 'IF FOUND, RETURN TO', 52) + e(1072, 'BISCUIT', 128) + spot(540, 760, 700, .45))


def open_coat():
    """Kâğıt palto iki yana açılmış: içeride solmuş sarı atkı ve kızıl örgüler; sol yakada Cass'in ilanı."""
    who = photo('<circle cx="0" cy="-30" r="46" fill="#1c1a18"/><path d="M-90 120 Q-80 20 0 20 Q80 20 90 120Z" fill="#1c1a18"/>', '#8a8272')
    side = lambda P: ''.join(lost_poster(x, y, z, r, t, ph, name=nm, dim=d) for x, y, z, r, t, ph, nm, d in P)
    grip = lambda x, m: f'<g transform="translate({x},0) scale({m},1)"><g transform="translate(0,290)">' + ''.join(f'<path d="M-420 {700 + i * 40} Q-200 {600 + i * 74} -30 {660 + i * 82} L36 {700 + i * 82}" stroke="#050406" stroke-width="32" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for i in range(4)) + '</g></g>'
    return ('<rect width="1080" height="1920" fill="#17101a"/><path d="M360 0 H720 L800 1920 H280Z" fill="#060508"/>' + spot(540, 640, 620, .55) +
            '<path d="M476 0 H604 V330 H476Z" fill="#050406"/>' + braid(425, 300, 2.7, 9) + braid(655, 300, 2.7, 9) +
            f'<path d="M410 250 Q540 370 670 250" stroke="{YEL}" stroke-width="120" fill="none" stroke-linecap="round"/><path d="M412 262 Q540 384 668 262" stroke="#8a6a1c" stroke-width="7" fill="none"/><path d="M545 330 L560 880" stroke="{YEL}" stroke-width="104"/><path d="M500 760 l118 -5 M502 806 l118 -5" stroke="#8a6a1c" stroke-width="16"/>' + ''.join(f'<path d="M{520 + i * 20} 880 v50" stroke="{YEL}" stroke-width="10"/>' for i in range(5)) +
            side([(90, 180, 1.1, 6, 'LOST', who, '', .4), (100, 1230, 1.1, 5, 'LOST', who, '', .4), (150, 1660, 1.1, -7, 'MISSING', who, '', .45), (195, 700, 1.1, -4, 'LOST GIRL', cass_photo(), 'CASS', 0),
                  (1000, 190, 1.1, -6, 'MISSING', who, '', .4), (930, 700, 1.1, 5, 'LOST DOG', dog_photo(), '', .25), (980, 1230, 1.1, -4, 'LOST', who, '', .4), (930, 1670, 1.1, 6, 'LOST', who, '', .45)]) + grip(345, 1) + grip(765, -1))


def note(lines, size=74, y=440, extra=''):
    """Eski ilanın arkasına Cass'in titrek el yazısı. lines: (metin, sıcak mı)."""
    o = ('<rect width="1080" height="1920" fill="#0f0c10"/>' + spot(540, 760, 820, .6) + '<g transform="rotate(-2 540 760)"><rect x="142" y="262" width="830" height="1010" fill="#000" opacity=".5"/><path d="M125 245 L955 238 L950 1240 L880 1262 L130 1258Z" fill="#e8dfc8"/><path d="M125 590 H952 M128 925 H951 M540 242 V1260" stroke="#d3c8a8" stroke-width="4"/>'
         '<g opacity=".07" transform="translate(1080,0) scale(-1,1)">' + text(540, 460, 'LOST CAT', 210, '#a8231f') + '</g>')
    for i, (ln, hot) in enumerate(lines):
        o += text(540 + (-1) ** i * 6, y + i * size * 1.45, ln, size, '#a8231f' if hot else '#1a1a2a', 'Special Elite', extra=f'transform="rotate({(-1) ** i * .8} 540 {y + i * size * 1.45})"')
    return o + extra + '</g>'


def growth(y):
    """Mürekkep çizim: çocuktan uzun şeye dört adım."""
    o = f'<path d="M190 {y + 4} Q540 {y - 8} 890 {y + 4}" stroke="#1a1a2a" stroke-width="6" fill="none"/>'
    for i, (x, h) in enumerate(((255, 170), (420, 255), (605, 360), (800, 490))):
        r = 27 - i * 2
        w = 13 + i * 2
        t = y - h
        lean = i * 5
        o += (f'<circle cx="{x + lean}" cy="{t + r}" r="{r}" fill="#1a1a2a"/><path d="M{x + lean} {t + 2 * r} L{x} {t + h * .32:.0f} V{y - h * .38:.0f} M{x} {y - h * .4:.0f} L{x - 20} {y} M{x} {y - h * .4:.0f} L{x + 20} {y} M{x} {t + h * .34:.0f} L{x - 34 - i * 4} {y - h * (.42 - i * .04):.0f} M{x} {t + h * .34:.0f} L{x + 34 + i * 4} {y - h * (.42 - i * .04):.0f}" stroke="#1a1a2a" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        if i == 0:
            o += f'<path d="M{x - 28} {t + 20} Q{x} {t - 28} {x + 28} {t + 20}Z" fill="#a83a32"/>'
        if i == 3:
            o += ''.join(f'<circle cx="{x + lean + d}" cy="{t + r - 2}" r="6" fill="#ff3b3b"/>' for d in (-9, 9))
        if i < 3:
            o += f'<path d="M{x + 62} {y - 40} h44 l-14 -12 M{x + 106} {y - 40} l-14 12" stroke="#a8231f" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return o


def hug(x, y, s):
    """Anlatıcı Biscuit'i kucaklıyor."""
    k = kid(x, y, s, bag=False).replace('Q-108 -190 -78 -140', 'Q-108 -190 -84 -176').replace('Q108 -190 78 -140', 'Q108 -190 84 -176').replace('<circle cx="-76" cy="-132" r="15" fill="#c9b8a6"/>', '').replace('<circle cx="76" cy="-132" r="15" fill="#c9b8a6"/>', '')
    return (k + cat_purr(x, y - 122 * s, .44 * s) + f'<g transform="translate({x},{y}) scale({s})"><path d="M-84 -176 Q-70 -116 20 -124" stroke="#2b3f66" stroke-width="36" fill="none" stroke-linecap="round"/><path d="M84 -176 Q80 -100 0 -108" stroke="#2b3f66" stroke-width="36" fill="none" stroke-linecap="round"/><path d="M-26 -140 L-18 -104" stroke="#e8efc0" stroke-width="10"/><circle cx="34" cy="-128" r="16" fill="#c9b8a6"/></g>')


def pov_hands():
    """Aşağı bakış: mont kolları kısa kalmış, bilekler ve parmaklar uzamış, uçları kararıyor."""
    arm = ('<path d="M-330 800 L-60 160" stroke="#c9b8a6" stroke-width="78" stroke-linecap="round"/><path d="M-60 160 L0 -40" stroke="#c9b8a6" stroke-width="62" stroke-linecap="round"/><path d="M-112 250 l40 20 M-90 196 l36 18" stroke="#a8967e" stroke-width="6" stroke-linecap="round"/>'
           '<ellipse cx="14" cy="-80" rx="62" ry="78" fill="#c9b8a6"/>' +
           ''.join(f'<path d="M{a} -110 L{b} {c} L{d} {e}" stroke="#c9b8a6" stroke-width="27" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M{(b + d) / 2:.0f} {(c + e) / 2:.0f} L{d} {e}" stroke="#2a2226" stroke-width="25" stroke-linecap="round"/><path d="M{b * .3 + d * .7:.0f} {c * .3 + e * .7:.0f} L{d} {e}" stroke="#050406" stroke-width="27" stroke-linecap="round"/>' for a, b, c, d, e in ((-28, -62, -240, -56, -385), (2, -10, -280, 6, -455), (32, 42, -270, 62, -430), (56, 88, -220, 116, -340))) +
           '<path d="M52 -50 L120 -90 L150 -170" stroke="#c9b8a6" stroke-width="28" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M136 -132 L150 -170" stroke="#050406" stroke-width="27" stroke-linecap="round"/>'
           '<path d="M-520 1240 L-200 490" stroke="#2b3f66" stroke-width="230"/><path d="M-330 445 L-95 545" stroke="#1e2d4c" stroke-width="34" stroke-linecap="round"/><path d="M-385 570 L-150 672" stroke="#e8efc0" stroke-width="34"/>')
    return f'<g transform="translate(290,740) rotate(-13)">{arm}</g><g transform="translate(790,740) scale(-1,1) rotate(-13)">{arm}</g>'


# ---------------- bölümler ----------------
def ep09():
    S = {'s1': open(os.path.join(HERE, 'ep08-s11.svg')).read()}
    S['hook'] = svg('<rect width="1080" height="1920" fill="#0b0508"/><path d="M540 1920 L-300 0 H1380Z" fill="#f4ff9a" opacity=".2"/><circle cx="540" cy="700" r="860" fill="url(#redg)" opacity=".55"/><path d="M290 1420 Q100 1560 0 1920 H1080 Q980 1560 790 1420 Q540 1300 290 1420Z" fill="#050406"/>' + owner_head(540, 620, 4.6, 14) + collar(540, 620, 4.6, 14))
    S['s2'] = svg(coat_bg(.62) + '<circle cx="560" cy="200" r="620" fill="url(#redg)" opacity=".35"/>' + old_flashlight(520, 900, 1.35, 8) + '<path d="M180 1920 L440 1230" stroke="#2b3f66" stroke-width="230"/><path d="M226 1450 L430 1526" stroke="#e8efc0" stroke-width="36"/><ellipse cx="478" cy="1150" rx="118" ry="106" fill="#c9b8a6"/>' + ''.join(f'<path d="M446 {1076 + i * 50} H{556 - i * 6}" stroke="#c9b8a6" stroke-width="48" stroke-linecap="round"/><path d="M466 {1101 + i * 50} H{560 - i * 6}" stroke="#a8967e" stroke-width="5"/>' for i in range(3)))
    S['s3'] = svg(street(DARK) + '<circle cx="600" cy="360" r="560" fill="url(#redg)" opacity=".4"/>' + owner(640, 1230, 1.0, dark=0) + collar(640, 300, .95, -16) + holder(330, 1450, 1.5, True) + cat_back(850, 1500, .85) + snow(34, .5))
    S['s4'] = svg(street(DARK) + spot(420, 1010, 720, .7) + owner(800, 1270, 1.02, dark=0, arm=False) + collar(800, 321, .97, -16) + '<path d="M745 560 Q560 470 470 640" stroke="#050406" stroke-width="40" fill="none" stroke-linecap="round"/>' + long_hand(470, 630, 1.0, 14) +
                  '<path d="M350 690 q-24 30 0 60 q24 30 0 60 M560 760 q24 30 0 60 q-24 30 0 60" stroke="#f4ff9a" stroke-width="7" fill="none" stroke-linecap="round" opacity=".75"/>' + cat(370, 1290, 1.15) + snow(26, .5))
    sh = '<g opacity=".8"><path d="M300 1290 Q90 900 190 520 L150 150 L380 330 H700 L930 150 L890 520 Q990 900 780 1290Z" fill="#030307"/></g>'
    S['s5'] = svg(street(DARK) + spot(540, 900, 900, .8) + sh + cat_purr(540, 1290, 2.5) + text(215, 560, 'PURRR', 120, '#f4ff9a', 'Creepster', extra='transform="rotate(-14 215 560)"') + text(860, 520, 'PURRR', 96, '#f4ff9a', 'Creepster', extra='opacity=".7" transform="rotate(12 860 520)"'))
    S['s6'] = svg(open_coat())
    S['s7'] = svg('<rect width="1080" height="1920" fill="#120d16"/>' + spot(540, 760, 900, .75) + '<path d="M300 1500 Q340 1150 384 900 H696 Q740 1150 780 1500 V1920 H300Z" fill="#050406"/><path d="M384 -20 H696 V950 H384Z" fill="#050406"/>' + braid(330, 60, 3.2, 8) + braid(750, 60, 3.2, 8) + collar(540, -500, 7, 0) +
                  '<path d="M1140 1720 L860 1180" stroke="#2b3f66" stroke-width="220"/><path d="M856 1420 L1040 1318" stroke="#e8efc0" stroke-width="36"/><ellipse cx="790" cy="1075" rx="122" ry="108" fill="#c9b8a6"/><path d="M730 1010 Q660 960 640 850" stroke="#c9b8a6" stroke-width="56" fill="none" stroke-linecap="round"/><path d="M720 1080 Q600 1080 556 936" stroke="#c9b8a6" stroke-width="58" fill="none" stroke-linecap="round"/><path d="M760 1140 Q660 1170 600 1110" stroke="#c9b8a6" stroke-width="52" fill="none" stroke-linecap="round"/>')
    S['s8'] = svg(tag())
    return S


def ep10(e9):
    S = {'s1': e9['s8']}
    S['hook'] = svg('<rect width="1080" height="1920" fill="#0b0508"/><circle cx="540" cy="760" r="900" fill="url(#redg)" opacity=".6"/><path d="M290 1500 Q100 1620 0 1920 H1080 Q980 1620 790 1500 Q540 1380 290 1500Z" fill="#050406"/>' + scream_head(540, 640, 4.7, -8) + cass_bits(540, 640, 4.7, -8))
    half = lambda cid, x, inner: f'<defs><clipPath id="{cid}"><rect x="{x}" width="540" height="1920"/></clipPath></defs><g clip-path="url(#{cid})">{inner}</g>'
    S['s2'] = svg(half('hl', 0, f'<g transform="translate(-270,0)">{street()}</g><rect width="540" height="1920" fill="#7a5a2a" opacity=".3"/>' + cass(270, 1290, 1.75)) + half('hr', 540, f'<g transform="translate(270,0)">{street(DARK)}</g>' + '<circle cx="810" cy="560" r="480" fill="url(#redg)" opacity=".5"/>' + spot(810, 900, 560, .5) + cass_owner(820, 1290, .74, dark=0)) +
                  '<rect x="534" width="12" height="1920" fill="#05040b"/>' + text(275, 400, 'CASS, 1996', 96, '#f4e6b8') + text(805, 400, 'CASS, NOW', 96, '#ff3b3b') + snow(50, .5))
    S['s3'] = svg('<rect width="1080" height="1920" fill="#120a14"/>' + spot(540, 1200, 900, .5) + '<circle cx="540" cy="600" r="800" fill="url(#redg)" opacity=".5"/><path d="M330 1350 Q160 1480 60 1920 H1020 Q920 1480 750 1350 Q540 1260 330 1350Z" fill="#050406"/>' + lost_poster(180, 1690, .9, -9, 'LOST DOG', dog_photo(), dim=.25) + lost_poster(900, 1690, .9, 9, 'LOST GIRL', cass_photo(), name='CASS', dim=.1) + scream_head(540, 560, 3.4, 7) + cass_bits(540, 560, 3.4, 7) +
                  ''.join(f'<path d="M{540 + d * a} {b} q{d * 34} 60 0 120" stroke="#f4ff9a" stroke-width="10" fill="none" stroke-linecap="round" opacity="{o}"/>' for d in (-1, 1) for a, b, o in ((250, 690, .9), (310, 670, .55))))
    wr = ('<path d="M1260 160 Q960 420 850 640" stroke="#050406" stroke-width="96" fill="none" stroke-linecap="round"/><path d="M850 640 L700 740 L640 890" stroke="#050406" stroke-width="36" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M860 660 L760 800 L752 900 M880 670 L830 830 L826 930 M890 650 L900 800 L890 900" stroke="#050406" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    S['s4'] = svg(coat_bg(.6) + spot(500, 800, 800, .6) + blank_sheet(500, 830, 1.85, -6) + '<g transform="rotate(-6 500 830)"><path d="M290 700 q20 -70 40 0 q14 -60 34 -4 q18 40 44 -16 q20 -30 34 16 q24 30 50 -10 M300 830 q24 -60 44 -4 q20 40 40 -8 q24 -44 46 6 q16 26 40 -6 q20 -20 36 10 q24 30 60 -10" stroke="#1a1a2a" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g><g transform="translate(-72,-78)">' + wr + '</g>')
    S['s5'] = svg(note([("HE ISN'T", False), ('LOST.', False), ('HE PICKS', False), ('SOMEONE', False), ('LONELY.', True)], 128, 420))
    S['s6'] = svg(my_house(False) + kid(560, 1500, 1.25, 'back', bag=False) + cat_back(760, 1480, .8) + snow(40, .7))
    S['s7'] = svg(note([('YOU GET TALLER.', False), ('YOU FORGET YOUR NAME.', False), ('THEN YOU LOOK FOR HIM', False), ('FOREVER.', True)], 62, 350, growth(1215)))
    S['s8'] = svg(street((0, 0, 1, 1)) + '<circle cx="640" cy="420" r="520" fill="url(#redg)" opacity=".4"/>' + spot(330, 700, 520, .6) + poles(boy_poster, ((445, 925, .2, 2), (660, 945, .27, -3), (840, 1060, .5, 3))) + pole(300, 1290, 1050, 1.3) + cass_owner(700, 1310, 1.02, dark=0) + boy_poster(300, 700, .95, -3) + '<path d="M650 620 Q560 480 470 560" stroke="#050406" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M470 560 L420 590 M470 560 L424 640 M474 566 L440 690" stroke="#050406" stroke-width="14" stroke-linecap="round"/>' + snow(34, .5))
    S['s9'] = svg(street(DARK) + spot(540, 960, 860, .85) + hug(540, 1440, 2.35) + text(200, 640, 'PURRR', 100, '#f4ff9a', 'Creepster', extra='transform="rotate(-14 200 640)"') + snow(30, .5))
    S['s10'] = svg('<rect width="1080" height="1920" fill="#4a5268"/><path d="M200 0 H880 L1080 1920 H0Z" fill="#161925"/>' + spot(540, 760, 900, .8) + cat(540, 860, 1.25, alert=True) + pov_hands() + snow(24, .5))
    return S


V9 = [('s1', 'in', ['red'], "It was wearing a COLLAR."),
      ('s2', 'in', ['flicker'], "Then the dead flashlight came back ON. All by itself."),
      ('s3', 'in', ['shake'], "I pointed it up. I waited for those long hands to GRAB me."),
      ('s4', 'in', [], "They didn't. It raised one shaking finger, and pointed at the CAT."),
      ('s5', 'in', ['flicker'], "Biscuit wasn't hissing anymore. He was PURRING."),
      ('s6', 'in', [], "Then it pulled its paper coat open. Underneath, there was a yellow SCARF. And two red BRAIDS."),
      ('s7', 'in', ['shake'], "I knew that scarf. I reached up, and I turned the tag OVER."),
      ('s8', 'in', ['red'], "The tag said: My name is CASS. If found, return to BISCUIT.")]
V10 = [('s1', 'in', ['red'], "If found, return to BISCUIT."),
       ('s2', 'in', [], "The monster on my street was the missing GIRL."),
       ('s3', 'in', ['shake'], "She tried to speak. All that came out was a BELL."),
       ('s4', 'in', ['flicker'], "So she tore a poster off her coat, and WROTE on the back."),
       ('s5', 'in', [], "He isn't lost. He picks someone LONELY."),
       ('s6', 'in', [], "Mom works nights. My house is always EMPTY."),
       ('s7', 'in', ['flicker'], "You get taller. You forget your name. Then you look for him FOREVER."),
       ('s8', 'in', [], "The posters are a WARNING."),
       ('s9', 'in', [], "I should have run. But Biscuit was already in my arms. Purring. So WARM."),
       ('s10', 'in', ['red'], "I looked down. The sleeves of my jacket were suddenly too SHORT.")]

if __name__ == '__main__':
    e9 = ep09(); e10 = ep10(e9)
    write('ep09', e9); write('ep10', e10)
    for n, V in ((9, V9), (10, V10)):
        d = {'format': 'short', 'voice': 'bm_george', 'speed': 0.92, 'title': f'Lost Cat — Part {n} 😨 #scarystories #horror', 'series': 'Lost Cat', 'episode': n, 'total': 12}
        if n % 2: d['next'] = 'TONIGHT'
        d['hook_svg'] = f'ep{n:02d}-hook.svg'
        d['scenes'] = [{'svg_file': f'ep{n:02d}-{k}.svg', 'move': m, 'fx': f, 'vo': v} for k, m, f, v in V]
        json.dump(d, open(os.path.join(HERE, f'ep{n:02d}.json'), 'w'), ensure_ascii=False, indent=1)
        print(n, sum(len(v.split()) for *_, v in V), 'words')
