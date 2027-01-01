#!/usr/bin/env python3
"""Lost Cat Part 11-12 (FİNAL) sahneleri. Yeni bileşenler: cat_bell (tasmasında zil), house_zero, big_cat (0 numaradaki dev gölge kedi), mom, girl (mor montlu yeni gazeteci), beanie, boy_owner (Owner'a dönüşmüş anlatıcı), lost_boy, hand_phone, girl_room."""
import json
from gen import *
from gen_ep03_04 import *
from gen_ep05_06 import *
from gen_ep07_08 import *
from gen_ep09_10 import *


def cat_bell(x, y, s=1.0, purr=False):
    return (cat_purr if purr else cat)(x, y, s) + f'<g transform="translate({x},{y}) scale({s})">' + bell(0, -78, .8) + '</g>'


def recolor(k, m):
    for a, b in m:
        k = k.replace(a, b)
    return k


def girl(x, y, s=1.0, **kw):
    """Yeni gazeteci: mor mont, turkuaz bere, koyu ten."""
    return recolor(kid(x, y, s, **kw), (('#2b3f66', '#6b489c'), ('#1e2d4c', '#4b3070'), ('#a83a32', '#2f8f8a'), ('#7a2620', '#1f625f'), ('#c9554c', '#58b8b0'), ('#c9b8a6', '#9a6a4a')))


def mom(x, y, s=1.0):
    """Anne: gri-yeşil uzun mont, kahverengi topuz."""
    k = recolor(kid(0, 0, 1, mood='scared', bag=False), (('#2b3f66', '#5f7f7a'), ('#1e2d4c', '#456059'), ('#e8efc0', '#456059'), ('#a83a32', '#5a3a26'), ('#7a2620', '#5a3a26')))
    k = k.replace('<circle cx="0" cy="-404" r="14" fill="#c9554c"/>', '<circle cx="0" cy="-412" r="30" fill="#4a2e1e"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{k}<path d="M-60 -136 L-74 -50 Q0 -32 74 -50 L60 -136Z" fill="#5f7f7a"/><path d="M0 -118 V-42" stroke="#456059" stroke-width="5"/></g>'


def beanie(x, y, s, tilt):
    """Anlatıcının kırmızı beresi, Owner başında. owner_head ile aynı dönüşüm."""
    return (f'<g transform="translate({x},{y}) rotate({tilt}) scale({s})"><path d="M-66 -52 Q-70 -150 0 -154 Q70 -150 66 -52 Q0 -78 -66 -52Z" fill="#a83a32"/><path d="M-67 -54 Q0 -80 67 -54" stroke="#7a2620" stroke-width="19" fill="none" stroke-linecap="round"/>'
            '<path d="M-30 -142 Q-38 -110 -36 -80 M0 -150 V-86 M30 -142 Q38 -110 36 -80" stroke="#7a2620" stroke-width="5" fill="none"/><circle cx="0" cy="-160" r="18" fill="#c9554c"/><path d="M40 -60 l10 26 M52 -56 l4 18" stroke="#a83a32" stroke-width="5"/></g>')


def boy_owner(x, y, s=1.0, dark=0, arm=True):
    """Anlatıcı artık Owner: kâğıt palto, üstünde kalan lacivert yaka ve reflektör şerit, kırmızı bere."""
    extra = ('<path d="M-64 -742 Q0 -776 64 -742 L76 -640 L40 -662 L16 -624 L-20 -660 L-46 -630 L-76 -646Z" fill="#2b3f66"/><path d="M-98 -500 Q0 -470 98 -500 L102 -470 Q0 -438 -102 -470Z" fill="#e8efc0"/>')
    return owner(x, y, s, dark, arm) + f'<g transform="translate({x},{y}) scale({s})">' + extra + owner_head(0, -930, .95) + beanie(0, -930, .95, -16) + '</g>'


def lost_boy(x, y, s=1.0, rot=0, dim=0):
    ph = photo('<rect x="-115" y="-112" width="90" height="120" fill="#3f66a8"/><path d="M-70 -112 V8 M-115 -52 H-25" stroke="#e4e0d8" stroke-width="6"/>' + kid(0, 290, 1.02, bag=False), '#2a2636')
    return lost_poster(x, y, s, rot, 'LOST BOY', ph, name='555-0142', dim=dim).replace('font-size="72"', 'font-size="58"')


def big_cat(x, y, s=1.0, mouth=False):
    """Dev gölge kedi: yalnız siluet, gözler ve bıyık parıltısı. (x,y) = baş merkezi."""
    eye = lambda e: (f'<circle cx="{e}" cy="0" r="120" fill="url(#eyeg)"/><path d="M{e - 62} 4 Q{e} -62 {e + 62} 4 Q{e} 54 {e - 62} 4Z" fill="#d9f06a"/><ellipse cx="{e}" cy="0" rx="10" ry="36" fill="#050406"/><circle cx="{e + 16}" cy="-16" r="6" fill="#fff"/>')
    m = ''
    if mouth:
        m = '<path d="M-120 118 Q0 78 120 118 Q96 250 0 258 Q-96 250 -120 118Z" fill="#3a0c10"/>' + ''.join(f'<path d="M{a} {b} l13 {c} l13 {-c}Z" fill="#f3efe6"/>' for a, b, c in ((-92, 110, 62), (-50, 100, 34), (-13, 98, 30), (24, 100, 34), (66, 108, 62))) + ''.join(f'<path d="M{a} 244 l11 -36 l11 36Z" fill="#f3efe6"/>' for a in (-56, -12, 34))
    return (f'<defs><radialGradient id="eyeg"><stop offset="0" stop-color="#d9f06a" stop-opacity=".55"/><stop offset="1" stop-color="#d9f06a" stop-opacity="0"/></radialGradient></defs><g transform="translate({x},{y}) scale({s})"><path d="M-226 -70 L-236 -330 L-80 -206 Q0 -226 80 -206 L236 -330 L226 -70 Q270 160 120 250 Q0 300 -120 250 Q-270 160 -226 -70Z" fill="#0c090e" stroke="#33263a" stroke-width="7"/>'
            '<path d="M-204 -130 L-208 -270 L-120 -200Z M204 -130 L208 -270 L120 -200Z" fill="#1d141f"/>' + eye(-104) + eye(104) + '<path d="M-24 62 H24 L0 88Z" fill="#4a2a30"/>' + m + '<path d="M-90 92 L-300 60 M-90 108 L-306 122 M90 92 L300 60 M90 108 L306 122" stroke="#8a7f92" stroke-width="5" opacity=".7"/></g>')


def house_zero(opened=False):
    """Son lambanın ötesindeki 0 numaralı ev: eğri, duvarları eski ilan kaplı."""
    who = photo('<circle cx="0" cy="-30" r="46" fill="#1c1a18"/><path d="M-90 120 Q-80 20 0 20 Q80 20 90 120Z" fill="#1c1a18"/>', '#8a8272')
    o = ('<rect width="1080" height="1920" fill="#06060e"/>' + ''.join(f'<circle cx="{(i * 211) % 1080}" cy="{(i * 97) % 420}" r="{1.5 + i % 3}" fill="#e8eef5" opacity=".45"/>' for i in range(26)) +
         '<path d="M130 1240 L170 560 L520 250 L930 540 L950 1240Z" fill="#232841"/>' + ''.join(f'<path d="M{165 - i * 2} {600 + i * 58} L{935 + i} {590 + i * 58}" stroke="#181c30" stroke-width="7"/>' for i in range(11)) + '<path d="M90 600 L520 226 L1000 580" stroke="#8a96b4" stroke-width="26" fill="none"/>')
    for x, y, r, t in ((250, 700, -6, 'LOST'), (255, 930, 5, 'MISSING'), (240, 1150, -3, 'LOST'), (835, 690, 5, 'MISSING'), (845, 920, -5, 'LOST'), (850, 1145, 4, 'LOST')):
        o += lost_poster(x, y, .42, r, t, who, line='', dim=.3)
    o += text(540, 520, '0', 190, '#e0c25a') + '<rect y="1240" width="1080" height="680" fill="#8d9ab4"/><rect y="1240" width="1080" height="680" fill="#0a0c18" opacity=".62"/><path d="M350 1240 H730 L900 1920 H180Z" fill="#12141f"/>'
    o += '<rect x="360" y="580" width="360" height="660" fill="#030205"/>' if opened else ('<rect x="360" y="580" width="360" height="660" fill="#33201c"/><path d="M400 620 H680 V880 H400Z M400 930 H680 V1200 H400Z" fill="#27171a"/><circle cx="680" cy="906" r="15" fill="#e0c25a"/>')
    return o + '<path d="M360 1240 V580 H720 V1240" stroke="#6a7592" stroke-width="22" fill="none"/>'


def hand_phone(x, y, s=1.0, rot=0, label='INCOMING CALL'):
    """Kararmış uzun parmaklarda çalan telefon; kolda lacivert mont artığı."""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M120 900 L40 300" stroke="#050406" stroke-width="120"/><circle r="520" fill="url(#glow)"/>'
            '<rect x="-150" y="-260" width="300" height="560" rx="38" fill="#15151c"/><rect x="-132" y="-240" width="264" height="520" rx="26" fill="#0c2a24"/>' + text(0, -186, label, 46, '#a8ffd0') +
            '<circle cx="0" cy="0" r="62" fill="#3aa86a"/><path d="M-28 -20 Q-20 24 24 30" stroke="#fff" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M-20 130 h40 M-20 160 h40" stroke="#a8ffd0" stroke-width="6"/>' +
            ''.join(f'<path d="M60 {330 - i * 10} L190 {190 - i * 105} L{80 - i * 6} {170 - i * 108}" stroke="#050406" stroke-width="36" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for i in range(4)) + '<path d="M20 340 L-180 200 L-170 20" stroke="#050406" stroke-width="40" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            '<path d="M-200 -180 q-46 60 0 130 M-240 -210 q-66 90 0 190 M226 -250 q46 50 20 110" stroke="#f4ff9a" stroke-width="11" fill="none" stroke-linecap="round"/></g>')


def girl_room(**kw):
    """Yeni kızın odası: aynı plan, mor duvar, başka battaniye."""
    return recolor(bedroom(**kw), (('#2a2636', '#3a2848'), ('#312c40', '#443054'), ('#7a2f3a', '#2f8f8a'), ('#35557a', '#6b489c'), ('#a83a32', '#58b8b0')))


def sheets(items, blank=True):
    return ''.join(blank_sheet(x, y, s, r) for x, y, s, r in items)


def ep11():
    S = {'s1': open(os.path.join(HERE, 'ep10-s10.svg')).read()}
    S['hook'] = svg('<rect width="1080" height="1920" fill="#08050a"/><circle cx="540" cy="820" r="900" fill="url(#redg)" opacity=".4"/>' + big_cat(540, 760, 2.05, True))
    S['s2'] = svg(note([('THE BELL IS HIS.', False), ('PUT IT BACK.', False), ('TAKE HIM HOME.', True)], 84, 450, bell(540, 960, 3.4) + '<path d="M400 900 q-34 60 0 130 M680 900 q34 60 0 130" stroke="#a8231f" stroke-width="9" fill="none" stroke-linecap="round"/>'))
    arm = lambda m: f'<g transform="translate({540},0) scale({m},1)"><path d="M620 1700 L300 1215" stroke="#2b3f66" stroke-width="190"/><path d="M300 1370 L470 1270" stroke="#e8efc0" stroke-width="30"/><path d="M330 1250 L210 1120" stroke="#c9b8a6" stroke-width="74" stroke-linecap="round"/><ellipse cx="180" cy="1085" rx="62" ry="56" fill="#c9b8a6"/><path d="M160 1050 L104 1004 L66 1010 M150 1085 L96 1066 L62 1050" stroke="#c9b8a6" stroke-width="28" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M80 1006 L66 1010 M76 1058 L62 1050" stroke="#050406" stroke-width="28" stroke-linecap="round"/></g>'
    S['s3'] = svg(street(DARK) + spot(540, 860, 900, .8) + cat_bell(540, 1290, 2.7) + arm(1) + arm(-1) + text(190, 560, 'DING', 120, '#f4ff9a', 'Creepster', extra='transform="rotate(-12 190 560)"') + snow(24, .4))
    S['s4'] = svg(last_lamp() + cat_walk(805, 1010, .55) + kid(640, 1150, .95, 'back', bag=False) + '<path d="M560 850 Q900 1000 1080 960 V820 H560Z" fill="#05050c" opacity=".12"/>' + snow(26, .5))
    S['s5'] = svg(house_zero() + cat_back(620, 1400, .85) + kid(390, 1490, 1.15, 'back', bag=False) + snow(20, .4))
    S['s6'] = svg('<g transform="translate(-378,-560) scale(1.7)">' + house_zero(True) + '<svg x="371" y="580" width="338" height="660" viewBox="371 580 338 660">' + big_cat(540, 800, .68) + '<path d="M420 1240 Q430 1010 470 960 H610 Q650 1010 660 1240Z" fill="#0c090e"/></svg></g>' + cat_back(540, 1420, .8) + text(190, 1110, 'PURRR', 110, '#f4ff9a', 'Creepster', extra='transform="rotate(-14 190 1110)"') + text(890, 1080, 'PURRR', 110, '#f4ff9a', 'Creepster', extra='transform="rotate(12 890 1080)"'))
    S['s7'] = svg('<g transform="translate(150,-60) scale(.72)">' + house_zero(True) + '<svg x="371" y="580" width="338" height="660" viewBox="371 580 338 660">' + big_cat(540, 790, .68) + '</svg></g><path d="M0 0 H1080 V1920 H0Z M150 -60" fill="#06060e" opacity=".0"/>' +
                  '<rect width="152" height="1920" fill="#06060e"/><rect x="926" width="154" height="1920" fill="#06060e"/><path d="M0 833 H1080 V1920 H0Z" fill="#1b2030"/><path d="M402 833 H676 L960 1920 H120Z" fill="#12141f"/>' + spot(300, 900, 500, .5) + cat_bell(690, 900, .5) +
                  '<path d="M600 800 q-26 26 0 56 M784 800 q26 26 0 56" stroke="#f4ff9a" stroke-width="7" fill="none" stroke-linecap="round"/>' + kid(400, 1500, 1.9, mood='scared', bag=False) + snow(26, .5))
    fly = [(150, 420, .42, -24), (900, 360, .46, 28), (760, 620, .3, -40), (230, 800, .34, 34), (930, 860, .4, 14), (100, 1120, .44, -50), (380, 300, .28, 12), (600, 240, .24, -18)]
    S['s8'] = svg(street_day() + '<circle cx="540" cy="820" r="700" fill="url(#warm)" opacity=".7"/>' + sheets(fly) + '<g transform="translate(540,1330) scale(1,.34)">' + sheets([(-260, 60, .6, 20), (250, 80, .6, -24), (40, 200, .6, 70), (-60, -60, .5, -60)]) + '</g>' + cass(540, 1310, 2.05) + snow(30, .6))
    S['s9'] = svg(street_day() + '<circle cx="540" cy="820" r="700" fill="url(#warm)" opacity=".8"/>' + sheets(fly[:5] + [(960, 1180, .4, 40)]) + kid(540, 1390, 2.35, bag=False).replace('M-10 -292 H10', 'M-16 -298 Q0 -280 16 -298') + snow(30, .6))
    S['s10'] = svg(street_day() + poles(blank_sheet, ((445, 925, .2, 2), (660, 945, .27, -3), (350, 1010, .45, 3), (215, 1250, 1.15, 2))) + '<circle cx="800" cy="800" r="380" fill="url(#redg)" opacity=".75"/>' + pole(800, 1260, 1000, 1.2) + lost_poster(800, 640, .85, -2, 'LOST', photo('<rect x="-130" y="-120" width="260" height="240" fill="#0c0a10"/>' + ''.join(f'<circle cx="{e}" cy="-10" r="11" fill="#ff3b3b"/>' for e in (-24, 24))), line='') + kid(560, 1420, 1.45, 'back', bag=False) + snow(40, .6))
    return S


def ep12(e11):
    S = {'s1': e11['s10']}
    face = recolor(kid(540, 2440, 5.2, mood='scared', bag=False), (('r="12" fill="#fff"', 'r="15" fill="#ff3b3b"'), ('r="4" fill="#111"', 'r="5" fill="#200"'), ('<ellipse cx="0" cy="-290" rx="9" ry="12" fill="#2a1010"/>', '<path d="M-22 -298 Q0 -306 22 -298 Q18 -262 0 -261 Q-18 -262 -22 -298Z" fill="#2a0a0a"/>')))
    S['hook'] = svg('<rect width="1080" height="1920" fill="#0b0508"/><circle cx="540" cy="760" r="900" fill="url(#redg)" opacity=".6"/>' + face + bell(540, 980, 1.9) + ''.join(f'<path d="M{540 + d * 620} {900 + i * 150} Q{540 + d * 400} {800 + i * 130} {540 + d * (215 - i * 8)} {850 + i * 90}" stroke="#050406" stroke-width="50" fill="none" stroke-linecap="round"/>' for d in (-1, 1) for i in range(3)))
    S['s2'] = svg(pole_scene().replace('opacity=".55"', 'opacity=".8"', 1) + '<circle cx="540" cy="760" r="760" fill="url(#redg)" opacity=".3"/>' + lost_boy(540, 760, 2.05, -2))
    S['s3'] = svg(note([('4. SOMEBODY IS', False), ('ALWAYS LOST.', False), ('WHEN ONE IS FOUND,', False), ('THE STREET PICKS', False), ('ANOTHER.', True)], 70, 420, '<path d="M330 940 v46 M420 940 v80 M650 940 v60 M730 940 v30" stroke="#a8231f" stroke-width="11" stroke-linecap="round"/>'
                       + text(820, 1180, '— Cass', 64, '#2a1a1a', 'Special Elite', 'end')).replace('>LOST CAT<', '>LOST BOY<'))
    me = '<g transform="translate(790,1270) scale(1.15,2.15)" opacity=".62">' + kid(0, 0, 1, mood='calm', bag=False) + '</g>'
    S['s4'] = svg(street() + me + mom(390, 1430, 1.6) + flashlight(262, 1205, 1.4, -75, True) + snow(50, .65))
    S['s5'] = svg(street((1, 1, 1, 1)) + '<circle cx="540" cy="460" r="480" fill="url(#redg)" opacity=".4"/>' + boy_owner(560, 1300, .9) + snow(40, .6))
    S['s6'] = svg(coat_bg(.3) + '<path d="M0 0 H1080 V300 L960 250 L860 380 L720 290 L600 420 L470 300 L340 400 L200 280 L90 370 L0 300Z" fill="#2b3f66"/><path d="M0 130 Q540 200 1080 130" stroke="#1e2d4c" stroke-width="16" fill="none"/><path d="M-20 1290 L380 1330 L350 1368 L400 1400 L-20 1370Z M1100 1280 L770 1320 L800 1350 L750 1392 L1100 1370Z" fill="#e8efc0"/>' + spot(540, 760, 700, .5) + lost_boy(540, 800, 1.75, -3))
    S['s7'] = svg(street((1, 1, 0, 1)) + '<ellipse cx="760" cy="740" rx="330" ry="520" fill="url(#shade)"/>' + boy_owner(800, 1130, .74, dark=.3) + pole(260, 1290, 1050, 1.3) + poster(260, 680, 1.0, -3) + girl(480, 1450, 1.5, view='back') + snow(40, .6))
    S['s8'] = svg(girl_room() + cat(560, 1130, 1.45) + girl(300, 1520, 1.5, view='back', bag=False))
    half = lambda cid, d, inner: f'<defs><clipPath id="{cid}"><path d="{d}"/></clipPath></defs><g clip-path="url(#{cid})">{inner}</g>'
    S['s9'] = svg(half('ht', 'M0 0 H1080 V660 L0 820Z', '<g transform="translate(0,-330)">' + girl_room() + cat(790, 1100, .9, 'side') + girl(400, 1520, 1.9, mood='scared', bag=False, phone=True) + '</g>') +
                  half('hb', 'M0 820 L1080 660 V1920 H0Z', street((0, 0, 0, 0)) + '<rect width="1080" height="1920" fill="#05060c" opacity=".55"/>' + hand_phone(540, 1080, .92, 6)) + '<path d="M0 820 L1080 660" stroke="#05040b" stroke-width="16"/>')
    S['s10'] = svg('<rect width="1080" height="1920" fill="#0b0508"/><circle cx="540" cy="700" r="900" fill="url(#redg)" opacity=".55"/><path d="M290 1420 Q100 1560 0 1920 H1080 Q980 1560 790 1420 Q540 1300 290 1420Z" fill="#2b3f66"/>' + lost_boy(200, 1660, .95, -9, .15) + lost_poster(890, 1670, .95, 9, 'LOST CAT', cat_photo(), dim=.15).replace('HAVE YOU SEEN ME?', 'ANSWERS TO BISCUIT') +
                    scream_head(520, 640, 3.9, 6) + beanie(520, 640, 3.9, 6) + collar(520, 640, 3.9, 6) +
                    '<g transform="translate(812,690) rotate(8)"><rect x="-44" y="-190" width="88" height="390" rx="26" fill="#15151c"/><path d="M-42 -160 V170" stroke="#a8ffd0" stroke-width="10"/><circle cx="-60" cy="0" r="230" fill="url(#glow)" opacity=".8"/>' + ''.join(f'<path d="M330 {330 + i * 30} L130 {-90 + i * 92} L-26 {-110 + i * 88}" stroke="#050406" stroke-width="34" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for i in range(4)) + '</g>' +
                    ''.join(f'<path d="M{a} {b} q-34 70 0 140" stroke="#f4ff9a" stroke-width="11" fill="none" stroke-linecap="round" opacity="{o}"/>' for a, b, o in ((240, 800, .9), (180, 780, .55))))
    return S


V11 = [('s1', 'in', ['red'], "The sleeves of my jacket were suddenly too SHORT."),
       ('s2', 'in', [], "Cass wrote one more line. The BELL is his. Take him home."),
       ('s3', 'in', [], "I tied her bell back on his COLLAR."),
       ('s4', 'in', ['flicker'], "Then I broke rule three. I followed the cat past the last STREETLIGHT."),
       ('s5', 'in', [], "There was one more house out there. Number ZERO."),
       ('s6', 'in', ['shake'], "The door opened by itself. Inside, something much BIGGER was purring."),
       ('s7', 'in', [], "I left him there, and I walked away. The bell rang, right BEHIND me. I did not look back."),
       ('s8', 'in', [], "The paper coat fell apart. And Cass was SEVENTEEN again."),
       ('s9', 'in', [], "My sleeves FIT again. It was over."),
       ('s10', 'in', ['red'], "At sunrise, every poster on Marrow Lane was blank. Except ONE.")]
V12 = [('s1', 'in', ['red'], "Every poster was blank. Except ONE."),
       ('s2', 'in', ['flicker'], "LOST BOY. And the boy was ME."),
       ('s3', 'in', [], "The ink on the back was still wet. Rule four. When one is found, the street picks ANOTHER."),
       ('s4', 'in', [], "All night, Mom walked the lane, calling a NAME. I didn't know it anymore."),
       ('s5', 'in', ['flicker'], "Weeks later, I was eye to eye with the STREETLIGHTS."),
       ('s6', 'down', [], "My jacket was PAPER."),
       ('s7', 'in', [], "Then a new girl took my route. I hung up posters to WARN her. She only saw a cat."),
       ('s8', 'in', [], "That night, Biscuit was sitting on her BED."),
       ('s9', 'in', ['shake'], "So she called the number on the poster."),
       ('s10', 'in', ['red'], "I picked up. I tried to say RUN. But all that came out was a BELL.")]

if __name__ == '__main__':
    e11 = ep11(); e12 = ep12(e11)
    write('ep11', e11); write('ep12', e12)
    for n, V in ((11, V11), (12, V12)):
        d = {'format': 'short', 'voice': 'bm_george', 'speed': 0.92, 'title': f'Lost Cat — {"FINAL" if n == 12 else "Part 11"} 😨 #scarystories #horror', 'series': 'Lost Cat', 'episode': n, 'total': 12}
        if n % 2: d['next'] = 'TONIGHT'
        d['hook_svg'] = f'ep{n}-hook.svg'
        d['scenes'] = [{'svg_file': f'ep{n}-{k}.svg', 'move': m, 'fx': f, 'vo': v} for k, m, f, v in V]
        json.dump(d, open(os.path.join(HERE, f'ep{n}.json'), 'w'), ensure_ascii=False, indent=1)
        print(n, sum(len(v.split()) for *_, v in V), 'words')
