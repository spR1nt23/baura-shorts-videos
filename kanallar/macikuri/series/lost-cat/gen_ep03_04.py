#!/usr/bin/env python3
"""Lost Cat Part 3-4 sahneleri. Yeni bileşenler: boy_poster (ilanda ben), street_day, alder, cass, pole."""
import json
from gen import *

DAY = ('<linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c3654"/><stop offset=".55" stop-color="#8a6f86"/><stop offset="1" stop-color="#e0a27c"/></linearGradient>'
       '<linearGradient id="greyday" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a566c"/><stop offset="1" stop-color="#97a2b2"/></linearGradient>')


def snow(n=60, op=.7, size=3):
    return ''.join(f'<circle cx="{(i * 137) % 1080}" cy="{(i * 263) % 1500}" r="{size + i % 5}" fill="#eef3f8" opacity="{op}"/>' for i in range(n))


def street_day(sky='dawn', ground=.28):
    s = street((0, 0, 0, 0))
    s = s[s.index('<path d="M0 860 Q120'):].replace('opacity=".62"', f'opacity="{ground}"').replace('fill="#0a0c16"/>', 'fill="#3a4058"/>', 1)
    s = s.replace('#0b0d17', '#262c42').replace('#080912', '#1c2136').replace('#171c2e', '#3c4660')
    return f'<defs>{DAY}</defs><rect width="1080" height="1920" fill="url(#{sky})"/>' + s


def boy_photo():
    return ('<g clip-path="url(#photo)"><rect x="-130" y="-120" width="260" height="240" fill="#2a2636"/><rect x="-115" y="-112" width="90" height="120" fill="#3f66a8"/><path d="M-70 -112 V8 M-115 -52 H-25" stroke="#e4e0d8" stroke-width="6"/><rect x="-115" y="-112" width="90" height="120" fill="none" stroke="#e4e0d8" stroke-width="7"/>'
            f'<g transform="translate(-130,70)">{blanket(286, 60, 22)}</g>' + kid(-8, 214, .78, bag=False) + cat(66, 122, .47) +
            '</g><rect x="-130" y="-120" width="260" height="240" fill="none" stroke="#2a2018" stroke-width="5"/>')


def boy_poster(x, y, s=1.0, rot=0, dim=0):
    return poster(x, y, s, rot, boy_photo(), line='LAST SEEN WITH THIS BOY', dim=dim).replace('font-size="40"', 'font-size="36"')


def blank_sheet(x, y, s=1.0, rot=0, fill='#e8dfc8'):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-164" y="-232" width="340" height="480" fill="#000" opacity=".35"/>'
            f'<path d="M-170 -240 H170 V214 L144 240 H-170Z" fill="{fill}"/><path d="M170 214 L144 214 V240Z" fill="#b8ac8c"/><path d="M-170 80 H170 M20 -240 V240" stroke="#cfc4a4" stroke-width="3"/></g>')


def pole(x, y, h, k):
    return f'<rect x="{x - 15 * k}" y="{y - h}" width="{30 * k}" height="{h}" fill="#2c211a"/><rect x="{x - 90 * k}" y="{y - h + 50 * k}" width="{180 * k}" height="{14 * k}" fill="#2c211a"/>'


def poles(fn, items=((445, 925, .2, 2), (660, 945, .27, -3), (350, 1010, .45, 3), (790, 1080, .62, -2), (215, 1250, 1.15, 2))):
    return ''.join(pole(x, y, 900 * k, k) + fn(x, y - 400 * k, .62 * k, r) for x, y, k, r in items)


def flashlight(x, y, s=1.0, rot=0, on=False):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">' + ('<path d="M26 -58 L170 -620 H-170 L-26 -58Z" fill="#f4ff9a" opacity=".22"/>' if on else '') +
            f'<rect x="-15" y="-34" width="30" height="92" rx="7" fill="#50545f"/><path d="M-15 -34 L-27 -60 H27 L15 -34Z" fill="#7a7f8c"/><ellipse cx="0" cy="-60" rx="27" ry="8" fill="{"#fffbd0" if on else "#23262e"}"/><rect x="-6" y="-14" width="12" height="20" rx="4" fill="#c22a2a"/></g>')


def cat_head(x, y, s):
    """Yalnız baş (montun yakasından çıkan); (x,y) = baş merkezi."""
    return (f'<defs><clipPath id="cath"><rect x="-140" y="-330" width="280" height="188"/></clipPath></defs><g transform="translate({x},{y + 212 * s}) scale({s})"><g clip-path="url(#cath)">'
            + cat(0, 0, 1, alert=True) + '</g></g>')


def alder(x, y, s=1.0, arms='mug'):
    """Mr. Alder, 7 numara: beyaz saç/bıyık, gözlük, kahverengi hırka. ~400 birim."""
    ar = '<path d="M-64 -250 Q-112 -190 -78 -142" stroke="#6b4a32" stroke-width="34" fill="none" stroke-linecap="round"/><circle cx="-76" cy="-134" r="15" fill="#c9b8a6"/>'
    if arms == 'mug':
        ar += '<path d="M64 -250 Q118 -170 48 -188" stroke="#6b4a32" stroke-width="34" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="6" y="-226" width="42" height="46" rx="6" fill="#e4e0d8"/><path d="M6 -214 q-20 10 0 24" stroke="#e4e0d8" stroke-width="7" fill="none"/><circle cx="46" cy="-194" r="15" fill="#c9b8a6"/><path d="M18 -238 q-9 -16 2 -30 M34 -238 q-9 -16 2 -30" stroke="#fff" stroke-width="4" fill="none" opacity=".5"/>'
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-26 -140 V-10 M26 -140 V-10" stroke="#4a4a48" stroke-width="38"/><path d="M-50 -4 H-8 M8 -4 H50" stroke="#2a1c16" stroke-width="20" stroke-linecap="round"/>'
            '<path d="M-70 -262 Q0 -296 70 -262 L80 -110 Q0 -92 -80 -110Z" fill="#6b4a32"/><path d="M-22 -276 L0 -200 L22 -276Z" fill="#d8d4cc"/><path d="M0 -200 V-102" stroke="#4a3222" stroke-width="5"/><circle cx="9" cy="-176" r="5" fill="#2a1c16"/><circle cx="9" cy="-142" r="5" fill="#2a1c16"/>' + ar +
            '<ellipse cx="0" cy="-324" rx="46" ry="54" fill="#c9b8a6"/><path d="M-48 -312 Q-62 -352 -40 -366 Q-46 -330 -42 -310Z M48 -312 Q62 -352 40 -366 Q46 -330 42 -310Z" fill="#e8e8ea"/><path d="M-34 -362 Q0 -390 34 -362 Q0 -374 -34 -362Z" fill="#e8e8ea"/>'
            '<circle cx="-18" cy="-326" r="7" fill="#fff"/><circle cx="18" cy="-326" r="7" fill="#fff"/><circle cx="-19" cy="-325" r="4" fill="#111"/><circle cx="17" cy="-325" r="4" fill="#111"/>'
            '<circle cx="-18" cy="-326" r="15" fill="none" stroke="#2a2a30" stroke-width="4"/><circle cx="18" cy="-326" r="15" fill="none" stroke="#2a2a30" stroke-width="4"/><path d="M-3 -326 H3" stroke="#2a2a30" stroke-width="4"/>'
            '<path d="M-34 -348 l24 4 M34 -348 l-24 4" stroke="#e8e8ea" stroke-width="7" stroke-linecap="round"/><path d="M-24 -296 Q0 -314 24 -296 Q0 -288 -24 -296Z" fill="#e8e8ea"/><path d="M-9 -282 H9" stroke="#5a3a30" stroke-width="4"/></g>')


def cass(x, y, s=1.0):
    """Cass 1996: yeşil mont, sarı atkı, kızıl örgüler (bere yok)."""
    k = kid(0, 0, 1, bag=True).replace('#2b3f66', '#3f5f45').replace('#1e2d4c', '#2c4532').replace('#e8efc0', '#35523b').replace('#a83a32', '#b8522a').replace('#7a2620', '#b8522a')
    k = k.replace('<circle cx="0" cy="-404" r="14" fill="#c9554c"/>', '')
    braid = ''.join(f'<path d="M{sx * 46} -330 Q{sx * 60} -300 {sx * 54} -270" stroke="#b8522a" stroke-width="20" fill="none"/>' + ''.join(f'<ellipse cx="{sx * (55 + i)}" cy="{-262 + i * 22}" rx="13" ry="14" fill="{"#b8522a" if i % 2 else "#cc6334"}"/>' for i in range(4)) + f'<circle cx="{sx * 59}" cy="-176" r="9" fill="#d8b23a"/>' for sx in (-1, 1))
    scarf = '<path d="M-48 -272 Q0 -244 48 -272" stroke="#d8b23a" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M20 -262 L30 -176" stroke="#d8b23a" stroke-width="26"/><path d="M18 -196 l26 -4" stroke="#a8862a" stroke-width="6"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{k}<path d="M0 -400 V-352 M-18 -396 Q-34 -374 -40 -346 M18 -396 Q34 -374 40 -346" stroke="#8a3a1c" stroke-width="5" fill="none"/>{scarf}{braid}</g>'


def ep03():
    S = {}
    prev = open(os.path.join(HERE, 'ep02-s7.svg')).read()
    inner = prev[prev.index('</defs>') + 7:prev.rindex('<rect width="1080"')]
    S['s1'] = svg(f'<g transform="translate(-486,-190) scale(1.9)">{inner}</g>')
    S['hook'] = svg('<rect width="1080" height="1920" fill="#0c1730"/><circle cx="540" cy="800" r="900" fill="url(#redg)" opacity=".5"/>' + '<path d="M330 1500 Q80 1650 -60 1920 H760 Q560 1640 400 1500Z" fill="#050406"/>' + owner_head(520, 780, 4.0, 14) +
                    ''.join(f'<path d="M{x} 1500 Q{x - 20} 1250 {x + dx} {y}" stroke="#050406" stroke-width="44" fill="none" stroke-linecap="round"/>' for x, dx, y in [(90, -10, 1000), (180, 0, 940), (270, 20, 990), (810, -20, 990), (900, 0, 940), (990, 10, 1000)]) +
                    '<path d="M540 0 V1920 M0 1130 H1080" stroke="#8f8c86" stroke-width="40" opacity=".9"/>')
    S['s2'] = svg(bedroom(lamp_on=False) + '<path d="M342 720 L200 1500 H900 L738 720Z" fill="#7fb0ff" opacity=".10"/>' + cat(350, 1120, 1.2, 'side', alert=True) + kid(720, 1580, 1.75, mood='scared', bag=False) + flashlight(853, 1330, 1.7, 20))
    def curtain(m):
        t = 'transform="translate(-105,0)"' if m == 1 else 'transform="translate(1185,0) scale(-1,1)"'
        return (f'<g {t}><path d="M0 0 H300 Q230 700 300 1150 Q330 1500 260 1920 H0Z" fill="#1c2036"/>' + ''.join(f'<path d="M{x} 0 Q{x - 24} 900 {x + 6} 1920" stroke="#12152a" stroke-width="22" fill="none"/>' for x in (50, 125, 200)) + '<path d="M300 0 Q230 700 300 1150 Q330 1500 260 1920" stroke="#3a4266" stroke-width="9" fill="none"/></g>')
    S['s3'] = svg(street((1, 1, 1, 0)) + owner(540, 1290, 1.06, dark=.3) + curtain(1) + curtain(-1) +
                  '<g transform="translate(-105,0)"><path d="M0 1200 Q120 1120 236 1090" stroke="#2b3f66" stroke-width="110" fill="none"/>' + ''.join(f'<path d="M236 {1040 + i * 36} H296" stroke="#c9b8a6" stroke-width="30" stroke-linecap="round"/>' for i in range(4)) + '</g>')
    # palto yakın
    def sil(kind):
        shape = {'dog': '<path d="M-58 120 Q-62 40 -26 16 L26 16 Q62 40 58 120Z" fill="#1c1a18"/><ellipse cx="0" cy="-26" rx="44" ry="48" fill="#1c1a18"/><path d="M-34 -62 Q-82 -58 -72 14 Q-50 18 -40 -20Z M34 -62 Q82 -58 72 14 Q50 18 40 -20Z" fill="#1c1a18"/><ellipse cx="0" cy="-4" rx="20" ry="15" fill="#6a6456"/><ellipse cx="0" cy="-10" rx="8" ry="6" fill="#1c1a18"/>', 'cat': '<path d="M-60 110 Q-70 10 -44 -20 L-50 -90 L-16 -58 H16 L50 -90 L44 -20 Q70 10 60 110Z" fill="#1c1a18"/>', 'x': '<circle cx="0" cy="-30" r="46" fill="#1c1a18"/><path d="M-90 120 Q-80 20 0 20 Q80 20 90 120Z" fill="#1c1a18"/>'}[kind]
        return f'<g clip-path="url(#photo)"><rect x="-130" y="-120" width="260" height="240" fill="#8a8272"/>{shape}</g><rect x="-130" y="-120" width="260" height="240" fill="none" stroke="#2a2018" stroke-width="5"/>'
    P = [(190, 300, -7, 'LOST', 'x'), (560, 260, 5, 'MISSING', 'x'), (900, 330, -4, 'LOST DOG', 'dog'), (340, 720, 6, 'LOST CAT', 'cat'), (740, 760, -8, 'LOST', 'x'), (150, 1130, 4, 'MISSING', 'x'), (530, 1180, -3, 'LOST DOG', 'dog'), (930, 1190, 7, 'LOST', 'x'), (300, 1620, -6, 'LOST', 'x'), (760, 1640, 5, 'MISSING', 'cat')]
    S['s4'] = svg('<rect width="1080" height="1920" fill="#0b0a0c"/>' + ''.join(poster(x, y, 1.12, r, sil(k), title=t, line='HAVE YOU SEEN ME?', dim=.2 + .06 * (i % 4)).replace('font-size="96"', f'font-size="{96 if len(t) < 8 else 88}"').replace('555-0142', '') for i, (x, y, r, t, k) in enumerate(P)) +
                  '<path d="M1010 -20 Q930 420 700 640" stroke="#050406" stroke-width="86" fill="none" stroke-linecap="round"/><path d="M700 640 L560 900 M700 640 L640 930 M706 640 L730 900" stroke="#050406" stroke-width="30" stroke-linecap="round"/>' + bell(640, 1010, 2.6))
    S['s5'] = svg('<g transform="translate(-270,-260) scale(1.5)">' + bedroom(lamp_on=False) + '</g>' + kid(540, 1760, 3.3, mood='scared', bag=False) +
                  '<path d="M380 930 Q540 860 700 930 L640 1330 Q540 1370 440 1330Z" fill="#141d33"/>' + cat_head(540, 1085, 1.28) +
                  '<path d="M372 920 L430 1300 M708 920 L650 1300" stroke="#8a93a8" stroke-width="10" stroke-dasharray="14 9"/><path d="M425 1200 Q540 1160 655 1200 L664 1420 Q540 1450 416 1420Z" fill="#2b3f66"/><path d="M425 1200 Q540 1160 655 1200" stroke="#1e2d4c" stroke-width="14" fill="none"/>')
    S['s6'] = svg(street_day() + poles(boy_poster) + kid(620, 1330, .95, 'back'))
    S['s7'] = svg('<g opacity=".7">' + street_day() + '</g><rect x="440" y="0" width="200" height="1920" fill="#4a382c"/>' + ''.join(f'<path d="M{455 + i * 34} 0 Q{448 + i * 34 + (i % 2) * 16} 960 {455 + i * 34} 1920" stroke="#33261e" stroke-width="6" fill="none"/>' for i in range(6)) + boy_poster(540, 760, 2.05, 2))
    return S


def ep04(e3):
    S = {'s1': e3['s7']}
    S['hook'] = svg('<rect width="1080" height="1920" fill="#0a0508"/><circle cx="480" cy="800" r="850" fill="url(#redg)" opacity=".5"/>' + boy_poster(980, 1420, 1.9, 14, dim=.35) + boy_poster(110, 1480, 1.9, -12, dim=.35) + '<path d="M310 1500 Q120 1640 0 1920 H700 Q540 1640 400 1500Z" fill="#050406"/>' + owner_head(540, 700, 4.2, 12))
    S['s2'] = svg(street_day('greyday', .12) + poles(lambda x, y, s, r: blank_sheet(x, y, s, r) if s < .2 else boy_poster(x, y, s, r), ((445, 925, .2, 2), (660, 945, .27, -3), (350, 1010, .45, 3))) +
                  pole(250, 1290, 1080, 1.25) + '<path d="M170 470 h150 l-24 34 l-22 -14 l-26 30 l-24 -20 l-30 26Z" fill="#e8dfc8"/>' +
                  boy_poster(300, 1350, .55, 74) + boy_poster(840, 1270, .5, -62) + boy_poster(860, 520, .5, 24) + boy_poster(950, 830, .38, -20) + kid(610, 1330, 1.75, mood='scared') + boy_poster(425, 900, .8, -10) + '<circle cx="478" cy="1090" r="26" fill="#c9b8a6"/>' + snow(40, .6))
    # 7 numaranın verandası
    S['s3'] = svg('<rect width="1080" height="1920" fill="#4b5470"/>' + ''.join(f'<path d="M0 {60 + i * 74} H1080" stroke="#3f4760" stroke-width="7"/>' for i in range(16)) +
                  '<rect x="600" y="400" width="300" height="760" fill="#5a2f28"/><rect x="600" y="400" width="300" height="760" fill="none" stroke="#d8d4cc" stroke-width="22"/>' + text(525, 640, '7', 150, '#e0c25a') + '<circle cx="640" cy="800" r="14" fill="#e0c25a"/>'
                  '<rect x="150" y="450" width="300" height="330" fill="#f4e6a8" opacity=".75"/><path d="M300 450 V780 M150 615 H450" stroke="#d8d4cc" stroke-width="14"/><rect x="150" y="450" width="300" height="330" fill="none" stroke="#d8d4cc" stroke-width="20"/>'
                  '<rect y="0" width="1080" height="250" fill="#2a3046"/><path d="M0 250 H1080" stroke="#e8eef5" stroke-width="26"/><rect x="60" y="250" width="44" height="930" fill="#d8d4cc"/><rect x="976" y="250" width="44" height="930" fill="#d8d4cc"/>'
                  '<rect y="1160" width="1080" height="80" fill="#7a6a5a"/><rect y="1240" width="1080" height="680" fill="#9aa6ba"/><path d="M640 1240 H930 L980 1920 H560Z" fill="#6b7488"/>' + alder(700, 1190, 1.85) + kid(290, 1500, 1.7, 'back') + boy_poster(150, 1290, .5, -18) + snow(30, .6))
    hand = lambda x, y, m, c: f'<g transform="translate({x},{y}) scale({m},1)"><path d="M-90 900 L-10 90" stroke="{c}" stroke-width="150"/><ellipse cx="0" cy="30" rx="70" ry="80" fill="#c9b8a6"/><path d="M20 -20 L62 -66" stroke="#c9b8a6" stroke-width="40" stroke-linecap="round"/></g>'
    S['s4'] = svg('<rect width="540" height="1920" fill="#241420"/><rect x="540" width="540" height="1920" fill="#4b5470"/><circle cx="270" cy="700" r="560" fill="url(#redg)" opacity=".35"/>' + boy_poster(290, 760, 1.18, -3) + blank_sheet(790, 760, 1.18, 3) + hand(180, 1130, 1, '#2b3f66') + hand(900, 1130, -1, '#6b4a32') +
                  '<rect x="534" width="12" height="1920" fill="#05040b"/>' + text(290, 420, 'WHAT I SEE', 84, '#f4ff9a') + text(790, 420, 'WHAT HE SEES', 84, '#ffffff'))
    # 1996
    S['s5'] = svg(street_day('greyday', .05) + pole(790, 1240, 1000, 1.2) + blank_sheet(790, 640, .8, 3) + blank_sheet(250, 1310, .5, 70) + blank_sheet(190, 640, .42, -24) + blank_sheet(930, 1010, .36, 30) + cass(470, 1300, 2.0) + blank_sheet(300, 1010, .62, -12) + '<circle cx="322" cy="1040" r="28" fill="#c9b8a6"/>'
                  '<rect width="1080" height="1920" fill="#7a5a2a" opacity=".22"/>' + snow(90, .8, 4) + text(540, 300, 'WINTER 1996', 130, '#f4e6b8', 'Special Elite').replace('font-size="130"', 'font-size="100" stroke="#1a1420" stroke-width="10" paint-order="stroke"'))
    S['s6'] = svg(street() + poles(boy_poster, ((445, 925, .2, 2), (640, 945, .27, -3), (330, 1010, .45, 3), (800, 1080, .66, -2), (205, 1250, 1.15, 2))) + rider_back(560, 1310, 1.05))
    S['s7'] = svg(street((1, 0, 0, 0)) + '<ellipse cx="540" cy="860" rx="420" ry="330" fill="url(#shade)"/>' + owner(560, 1010, .42, dark=.75, arm=False) + kid(330, 1420, 1.6, mood='scared'))
    # yürüyen zil: ayaklar + parmaklarda zil, sönük sokak
    S['s8'] = svg(street((0, 0, 0, 0)) + '<rect width="1080" height="1920" fill="#05060c" opacity=".35"/><circle cx="640" cy="900" r="620" fill="url(#redg)" opacity=".45"/>' + owner(500, 1420, 1.9, dark=.25, arm=False) +
                  '<path d="M800 -20 Q900 420 800 620" stroke="#050406" stroke-width="64" fill="none" stroke-linecap="round"/><path d="M800 620 L700 810 M800 620 L790 850 M800 620 L880 800" stroke="#050406" stroke-width="24" stroke-linecap="round"/>' + bell(780, 930, 2.7) + '<path d="M650 880 q-34 50 0 100 M910 880 q34 50 0 100" stroke="#f4ff9a" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>')
    return S


V3 = [('s1', 'in', ['red'], "It was right under my WINDOW."),
      ('s2', 'in', ['flicker'], "Rule two. When you hear the bell, lights OFF. I killed my flashlight, and stopped breathing."),
      ('s3', 'in', ['red'], "I looked through the curtain. It was TALLER than the streetlight."),
      ('s4', 'down', [], "Its coat was made of paper. Old posters. Hundreds of them. All of them LOST."),
      ('s5', 'in', ['shake'], "Biscuit crawled inside my jacket. He was SHAKING. We stayed like that for hours."),
      ('s6', 'in', [], "At sunrise, it was gone. But every poster on the street had CHANGED."),
      ('s7', 'in', ['red', 'flicker'], "LOST CAT. Last seen with THIS BOY. And the boy in the photo was ME.")]
V4 = [('s1', 'in', ['red'], "The boy in the photo was ME."),
      ('s2', 'left', ['shake'], "So I tore them down. Every single one."),
      ('s3', 'in', [], "Old Mister Alder was watching from his porch. Son, he said. Why are you collecting BLANK paper?"),
      ('s4', 'in', ['flicker'], "I held up my own face. He only saw an EMPTY page."),
      ('s5', 'in', [], "Then he went quiet. Cass used to tear down blank paper too. Winter of ninety-six."),
      ('s6', 'in', [], "Cass. The name on the rules. At four in the morning, I went back to work. Every pole was FULL again."),
      ('s7', 'in', ['flicker'], "Then, one by one, the streetlights behind me went OUT."),
      ('s8', 'in', ['red', 'shake'], "And the bell was WALKING.")]

if __name__ == '__main__':
    e3 = ep03(); e4 = ep04(e3)
    write('ep03', e3); write('ep04', e4)
    for n, V in ((3, V3), (4, V4)):
        d = {'format': 'short', 'voice': 'bm_george', 'speed': 0.92, 'title': f'Lost Cat — Part {n} 😨 #scarystories #horror', 'series': 'Lost Cat', 'episode': n, 'total': 12}
        if n % 2: d['next'] = 'TONIGHT'
        d['hook_svg'] = f'ep0{n}-hook.svg'
        d['scenes'] = [{'svg_file': f'ep0{n}-{k}.svg', 'move': m, 'fx': f, 'vo': v} for k, m, f, v in V]
        json.dump(d, open(os.path.join(HERE, f'ep0{n}.json'), 'w'), ensure_ascii=False, indent=1)
        print(n, sum(len(v.split()) for *_, v in V), 'words')
