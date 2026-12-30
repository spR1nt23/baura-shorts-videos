#!/usr/bin/env python3
"""Lost Cat Part 7-8 sahneleri (yılbaşı gecesi). Yeni bileşenler: cat_back, cat_walk, cat_hiss, front_door, hallway, last_lamp, old_flashlight (Cass'in feneri), firework, flash_street, collar, fingers."""
import json, math
from gen import *
from gen_ep03_04 import *
from gen_ep05_06 import *


# ---------------- Biscuit, yeni pozlar ----------------
def cat_back(x, y, s=1.0):
    """Arkadan oturan Biscuit (beyaz pati arkadan bakınca solda)."""
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="130" ry="18" fill="#000" opacity=".35"/>'
            '<ellipse cx="-66" cy="-10" rx="26" ry="15" fill="#f3efe6"/><path d="M-56 -160 Q-112 -70 -86 -4 H86 Q112 -70 56 -160Z" fill="#d9812e"/>'
            '<path d="M-34 -132 Q0 -118 34 -132 M-50 -98 Q0 -80 50 -98 M-62 -62 Q0 -42 62 -62" stroke="#a8561a" stroke-width="11" fill="none" stroke-linecap="round"/>'
            '<path d="M30 -16 Q150 0 160 -70 Q162 -112 192 -120" stroke="#d9812e" stroke-width="30" fill="none" stroke-linecap="round"/><path d="M146 -40 l28 8 M148 -84 l27 -4" stroke="#a8561a" stroke-width="9" stroke-linecap="round"/>'
            '<path d="M-74 -236 L-70 -318 L-22 -272Z M74 -236 L70 -318 L22 -272Z" fill="#d9812e"/><ellipse cx="0" cy="-212" rx="82" ry="70" fill="#d9812e"/>'
            '<path d="M0 -280 V-240 M-24 -274 L-20 -242 M24 -274 L20 -242" stroke="#a8561a" stroke-width="10" stroke-linecap="round"/><path d="M-54 -154 Q0 -132 54 -154" stroke="#c22a2a" stroke-width="15" fill="none"/></g>')


def cat_walk(x, y, s=1.0):
    """Arkadan yürüyen Biscuit, kuyruk havada."""
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="100" ry="16" fill="#000" opacity=".4"/>'
            '<path d="M-52 -100 V-30" stroke="#c06f24" stroke-width="28" stroke-linecap="round"/><ellipse cx="-54" cy="-26" rx="19" ry="13" fill="#f3efe6"/><path d="M52 -100 V-32" stroke="#c06f24" stroke-width="28" stroke-linecap="round"/>'
            '<path d="M-34 -80 V-8 M36 -80 V-14" stroke="#d9812e" stroke-width="34" stroke-linecap="round"/>'
            '<path d="M-60 -262 L-58 -330 L-18 -292Z M60 -262 L58 -330 L18 -292Z" fill="#d9812e"/><ellipse cx="0" cy="-240" rx="66" ry="56" fill="#d9812e"/><path d="M0 -292 V-262 M-20 -288 L-17 -264 M20 -288 L17 -264" stroke="#a8561a" stroke-width="8" stroke-linecap="round"/>'
            '<path d="M-44 -194 Q0 -176 44 -194" stroke="#c22a2a" stroke-width="13" fill="none"/><ellipse cx="0" cy="-118" rx="72" ry="78" fill="#d9812e"/><path d="M-52 -150 Q-34 -140 -26 -146 M52 -150 Q34 -140 26 -146 M-62 -112 Q-40 -100 -28 -108 M62 -112 Q40 -100 28 -108 M-56 -76 l24 6 M56 -76 l-24 6" stroke="#a8561a" stroke-width="10" fill="none" stroke-linecap="round"/>'
            '<path d="M0 -130 Q-14 -250 24 -330 Q40 -372 72 -366" stroke="#d9812e" stroke-width="27" fill="none" stroke-linecap="round"/><path d="M-10 -196 l26 2 M-2 -250 l26 6 M16 -302 l24 12" stroke="#a8561a" stroke-width="9" stroke-linecap="round"/></g>')


def cat_hiss(x, y, s=1.0):
    """Yandan, sırtı kambur, tüyleri diken, sağa tıslıyor. Beyaz pati öndeki uzak bacakta."""
    spikes = ''.join(f'<path d="M{-128 + i * 27} {-196 - 74 * math.sin(math.pi * (i + .6) / 9):.0f} l{9 + (i - 4) * 3} -44 l22 40Z" fill="#d9812e"/>' for i in range(9))
    tail = '<path d="M-120 -150 Q-210 -190 -196 -300 Q-190 -350 -160 -372" stroke="#d9812e" stroke-width="58" fill="none" stroke-linecap="round"/>' + ''.join(f'<path d="M{-226 + i * 6} {-200 - i * 40} l-26 -14 l22 -14Z M{-158 + i * 2} {-210 - i * 38} l28 -14 l-22 -14Z" fill="#d9812e"/>' for i in range(4)) + '<path d="M-214 -230 l44 -8 M-220 -280 l48 0 M-208 -328 l44 10" stroke="#a8561a" stroke-width="12" stroke-linecap="round"/>'
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="190" ry="20" fill="#000" opacity=".4"/>' + tail +
            '<path d="M-66 -120 L-52 -14 M66 -130 L104 -16" stroke="#b8661f" stroke-width="32" stroke-linecap="round"/><path d="M96 -46 L104 -16" stroke="#f3efe6" stroke-width="34" stroke-linecap="round"/><ellipse cx="114" cy="-8" rx="28" ry="15" fill="#f3efe6"/>' + spikes +
            '<path d="M-136 -110 Q-150 -270 0 -278 Q120 -276 140 -180 L112 -92 Q0 -170 -72 -90Z" fill="#d9812e"/><path d="M-104 -120 L-98 -14 M84 -120 L70 -14" stroke="#d9812e" stroke-width="36" stroke-linecap="round"/><ellipse cx="-90" cy="-8" rx="28" ry="15" fill="#d9812e"/><ellipse cx="80" cy="-8" rx="28" ry="15" fill="#d9812e"/>'
            '<path d="M-84 -238 l12 62 M-34 -264 l8 70 M20 -266 l0 66 M72 -248 l-8 56" stroke="#a8561a" stroke-width="13" stroke-linecap="round"/>'
            '<path d="M106 -262 L70 -318 L136 -300Z M176 -262 L200 -326 L150 -302Z" fill="#c06f24"/><ellipse cx="150" cy="-222" rx="74" ry="66" fill="#d9812e"/><path d="M140 -286 l2 26 M162 -286 l-2 26 M84 -220 l24 4" stroke="#a8561a" stroke-width="9" stroke-linecap="round"/>'
            '<ellipse cx="136" cy="-234" rx="16" ry="14" fill="#d9f06a"/><ellipse cx="188" cy="-234" rx="14" ry="13" fill="#d9f06a"/><circle cx="140" cy="-233" r="8" fill="#0a0a08"/><circle cx="191" cy="-233" r="7" fill="#0a0a08"/><path d="M114 -258 L150 -246 M210 -256 L178 -246" stroke="#a8561a" stroke-width="9" stroke-linecap="round"/>'
            '<path d="M140 -204 Q166 -222 194 -204 Q196 -160 168 -156 Q142 -160 140 -204Z" fill="#4a1414"/><path d="M147 -204 l6 20 l8 -22Z M174 -206 l7 20 l7 -20Z M154 -160 l5 -14 l6 13Z M172 -159 l5 -13 l5 11Z" fill="#fff"/><path d="M158 -212 h16 l-8 9Z" fill="#7a3a2a"/>'
            '<path d="M128 -204 l-54 -10 M128 -196 l-52 6 M206 -204 l40 -12 M206 -196 l42 4" stroke="#f3efe6" stroke-width="3"/><path d="M96 -178 Q130 -142 172 -148" stroke="#c22a2a" stroke-width="14" fill="none"/><circle cx="146" cy="-136" r="14" fill="#e0c25a" stroke="#7a6420" stroke-width="3"/></g>')


# ---------------- Cass'in feneri ----------------
def old_flashlight(x, y, s=1.0, rot=0, on=True, name=True):
    """Hardal sarısı, paslı, bantlı metal fener; sapına CASS kazınmış. Uç yukarı (rot=0)."""
    beam = '<path d="M-64 -214 L-1180 -4500 H1180 L64 -214Z" fill="#f4ff9a" opacity=".26"/><path d="M-50 -214 L-630 -4500 H630 L50 -214Z" fill="#fffbd0" opacity=".22"/><circle cx="0" cy="-214" r="260" fill="url(#warm)"/>' if on else ''
    n = '<g transform="rotate(-90)">' + text(-62, 21, 'CASS', 62, '#2a1c08', 'Special Elite') + '</g>' if name else ''
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{beam}<rect x="-42" y="-110" width="84" height="320" rx="14" fill="#c9a032"/><rect x="-42" y="-110" width="24" height="320" rx="12" fill="#e0be58"/><rect x="24" y="-110" width="18" height="320" rx="9" fill="#96741e"/>'
            '<rect x="-46" y="176" width="92" height="40" rx="10" fill="#3a3430"/><path d="M-42 -110 L-72 -190 H72 L42 -110Z" fill="#3a3430"/><rect x="-76" y="-214" width="152" height="30" rx="8" fill="#5a524a"/>'
            f'<ellipse cx="0" cy="-214" rx="70" ry="16" fill="{"#fffbd0" if on else "#23262e"}"/><path d="M-42 130 q20 14 34 2 q18 -10 28 8 q12 10 22 0 v30 h-84Z M-42 -96 q16 18 30 4 l-4 -18 h-26Z" fill="#8a4a22" opacity=".75"/>'
            '<rect x="-12" y="-92" width="24" height="34" rx="6" fill="#2a2420"/><rect x="-46" y="146" width="92" height="22" fill="#d8d0b8" opacity=".85"/>' + n + '</g>')


# ---------------- mekânlar ----------------
def front_door(opened=True):
    """Evimin ön kapısı (dış): krem korkuluksuz sundurma, kahverengi kapı."""
    o = ('<rect width="1080" height="1920" fill="#161b2e"/>' + ''.join(f'<path d="M0 {40 + i * 62} H1080" stroke="#10142a" stroke-width="8"/>' for i in range(20)))
    if opened:
        o += ('<rect x="340" y="330" width="400" height="850" fill="#5a4030"/><rect x="340" y="330" width="400" height="850" fill="#f4d98a" opacity=".6"/><rect x="600" y="470" width="90" height="120" fill="#6a4a34"/><rect x="340" y="1080" width="400" height="100" fill="#7a5a3a"/>'
              '<path d="M740 330 L900 380 V1220 L740 1180Z" fill="#2a1c1a"/><path d="M766 420 L874 448 V720 L766 710Z M766 780 L874 796 V1110 L766 1086Z" fill="#3a2824"/><circle cx="872" cy="760" r="13" fill="#e0c25a"/>'
              '<path d="M340 1180 H740 L960 1920 H120Z" fill="#f4ff9a" opacity=".16"/><circle cx="540" cy="760" r="760" fill="url(#warm)" opacity=".6"/>')
    else:
        o += '<rect x="340" y="330" width="400" height="850" fill="#2a1c1a"/><circle cx="376" cy="780" r="15" fill="#e0c25a"/>'
    o += ('<path d="M340 1180 V330 H740 V1180" stroke="#cfd8e6" stroke-width="26" fill="none" opacity=".85"/><path d="M250 290 H830" stroke="#cfd8e6" stroke-width="34" opacity=".85"/>'
          '<rect x="110" y="420" width="130" height="230" fill="#0a0c16" stroke="#3a4260" stroke-width="12"/>'
          '<rect y="1180" width="1080" height="60" fill="#4a3f3a"/><rect y="1240" width="1080" height="680" fill="#8d9ab4"/><rect y="1240" width="1080" height="680" fill="#0a0c18" opacity=".5"/>')
    return o


def hallway():
    """Ev içi, kapalı ön kapı; duvarda 11:00."""
    o = ('<rect width="1080" height="1920" fill="#2a2636"/>' + ''.join(f'<path d="M{x} 0 V1180" stroke="#312c40" stroke-width="18"/>' for x in range(20, 1080, 80)) + '<rect y="1180" width="1080" height="740" fill="#3a2a22"/>'
         + ''.join(f'<path d="M{540 + (i - 5) * 60} 1180 L{540 + (i - 5) * 190} 1920" stroke="#2c1f1a" stroke-width="7"/>' for i in range(11)) + '<rect y="1160" width="1080" height="24" fill="#4a4456"/>'
         '<rect x="350" y="330" width="400" height="850" fill="#4a2f28"/><path d="M400 400 H700 V720 H400Z M400 790 H700 V1110 H400Z" fill="#3a2420"/><rect x="350" y="330" width="400" height="850" fill="none" stroke="#cfcac0" stroke-width="26"/><circle cx="712" cy="760" r="17" fill="#e0c25a"/><rect x="690" y="640" width="44" height="26" rx="6" fill="#e0c25a"/>'
         '<path d="M362 1172 H738" stroke="#a8ffd0" stroke-width="13"/><path d="M500 1172 h70" stroke="#050406" stroke-width="13"/>'
         '<circle cx="880" cy="470" r="82" fill="#e4e0d8" stroke="#4a3424" stroke-width="15"/><path d="M880 470 V408 M880 470 L858 430" stroke="#1a1410" stroke-width="9" stroke-linecap="round"/><circle cx="880" cy="470" r="8" fill="#a8231f"/>'
         '<rect x="140" y="420" width="140" height="180" fill="#1a2438" stroke="#4a3424" stroke-width="12"/><path d="M160 575 l34 -66 l24 34 l18 -18 l24 50Z" fill="#a83a32"/>'
         '<rect width="1080" height="1920" fill="#05060f" opacity=".28"/>')
    # tırmalama sesi (kapının altından)
    return o + text(520, 960, 'SCRATCH', 96, '#f4ff9a', 'Creepster', extra='transform="rotate(-8 520 960)"') + text(575, 1075, 'SCRATCH', 78, '#f4ff9a', 'Creepster', extra='opacity=".75" transform="rotate(6 575 1075)"')


def last_lamp():
    """Marrow Lane'in son lambası; ötesi zifiri karanlık, içinde 0 numaralı evin silueti."""
    stars = ''.join(f'<circle cx="{(i * 211) % 1080}" cy="{(i * 97) % 420}" r="{1.5 + i % 3}" fill="#e8eef5" opacity=".45"/>' for i in range(26))
    return ('<rect width="1080" height="1920" fill="#06060e"/>' + stars + '<path d="M600 900 V560 L770 420 L940 560 V900Z" fill="#0c0d18"/><path d="M590 566 L770 416 L950 566" stroke="#2a3048" stroke-width="9" fill="none"/><rect x="740" y="700" width="70" height="200" fill="#04040a"/><rect x="650" y="620" width="60" height="70" fill="#04040a"/><rect x="840" y="620" width="60" height="70" fill="#04040a"/>'
            '<path d="M0 900 H1080 V1920 H0Z" fill="#8d9ab4"/><path d="M0 900 H1080 V1920 H0Z" fill="#0a0c18" opacity=".66"/><path d="M430 900 H650 L960 1920 H120Z" fill="url(#road)"/><path d="M0 860 H1080 V1040 H0Z" fill="#05050c" opacity=".55"/>' + lamp(300, 1230, 900, 1, True))


def fingers(side=1):
    """Karenin kenarından karanlıktan uzanan uzun parmaklar."""
    t = '' if side == 1 else 'transform="translate(1080,0) scale(-1,1)"'
    return f'<g {t}>' + ''.join(f'<path d="M-40 {y0} Q{130 + i * 12} {y0 - 90} {x} {y}" stroke="#030307" stroke-width="{46 - i * 3}" fill="none" stroke-linecap="round"/>' for i, (y0, x, y) in enumerate([(560, 300, 640), (700, 340, 790), (850, 345, 930), (1000, 300, 1080)])) + '</g>'


# ---------------- havai fişek ----------------
def firework(x, y, r, c, n=16, c2='#fff6c0'):
    o = f'<circle cx="{x}" cy="{y}" r="{r * 1.7}" fill="{c}" opacity=".13"/><circle cx="{x}" cy="{y}" r="{r * 1.1}" fill="{c}" opacity=".15"/>'
    for i in range(n):
        a = 2 * math.pi * i / n
        ca, sa = math.cos(a), math.sin(a)
        o += (f'<path d="M{x + ca * r * .25:.0f} {y + sa * r * .25:.0f} Q{x + ca * r * .7:.0f} {y + sa * r * .7:.0f} {x + ca * r:.0f} {y + sa * r + r * .12:.0f}" stroke="{c}" stroke-width="{r * .045:.1f}" fill="none" stroke-linecap="round"/>'
              f'<circle cx="{x + ca * r:.0f}" cy="{y + sa * r + r * .12:.0f}" r="{r * .045:.1f}" fill="{c2}"/>')
        b = a + math.pi / n
        o += f'<circle cx="{x + math.cos(b) * r * .62:.0f}" cy="{y + math.sin(b) * r * .62:.0f}" r="{r * .035:.1f}" fill="{c2}"/>'
    return o + f'<circle cx="{x}" cy="{y}" r="{r * .12:.0f}" fill="#fff"/>'


def flash_street(lights, c, works):
    """Havai fişeğin aydınlattığı sokak: renkli ışık + fişekler."""
    return street(lights) + ''.join(firework(*w) for w in works) + f'<rect width="1080" height="1920" fill="{c}" opacity=".13"/><path d="M508 862 H572 L1010 1920 H70Z" fill="{c}" opacity=".16"/>'


def holder(x, y, s, on=False, view='back'):
    """Çantasız anlatıcı, elinde Cass'in feneri."""
    return kid(x, y, s, view, 'scared', bag=False) + old_flashlight(x + 84 * s, y - 158 * s, .2 * s, 14, on, name=False)


def eyes_dark(x, y, k):
    return (f'<circle cx="{x}" cy="{y}" r="{150 * k}" fill="url(#redg)" opacity=".8"/>' + ''.join(f'<circle cx="{x + d * k}" cy="{y}" r="{20 * k}" fill="#ff3b3b"/><circle cx="{x + d * k}" cy="{y}" r="{6 * k}" fill="#200"/>' for d in (-27, 27)))


def collar(x, y, s, tilt):
    """Owner'ın boynundaki yıpranmış kırmızı tasma + künye (yazısı Part 9'a kadar okunmaz). owner_head ile aynı dönüşüm."""
    return (f'<g transform="translate({x},{y}) rotate({tilt}) scale({s})"><path d="M-23 122 Q0 138 23 122 L25 146 Q0 163 -25 146Z" fill="#c22a2a"/><path d="M-23 126 Q0 142 23 126" stroke="#e85a4a" stroke-width="3" fill="none"/><path d="M-25 146 l-5 9 M-18 151 l-2 9 M25 146 l6 8" stroke="#c22a2a" stroke-width="3"/>'
            '<circle cx="0" cy="160" r="5" fill="none" stroke="#7a6420" stroke-width="3"/><circle cx="0" cy="183" r="21" fill="#e0c25a" stroke="#7a6420" stroke-width="3"/><path d="M-12 176 l5 -4 l4 6 l5 -5 l6 4 M-13 186 l7 -3 l5 4 l7 -4 l6 3 M-8 194 l6 -2 l8 2" stroke="#7a6420" stroke-width="2.4" fill="none"/><ellipse cx="-9" cy="170" rx="5" ry="3" fill="#fff6c0"/></g>')


# ---------------- bölümler ----------------
def ep07():
    S = {'s1': open(os.path.join(HERE, 'ep06-s9.svg')).read()}
    S['hook'] = svg('<rect width="1080" height="1920" fill="#07060c"/><path d="M540 1900 L-200 0 H1280Z" fill="#f4ff9a" opacity=".16"/><circle cx="540" cy="760" r="860" fill="url(#redg)" opacity=".55"/><path d="M300 1500 Q120 1640 0 1920 H1080 Q960 1640 780 1500 Q540 1400 300 1500Z" fill="#050406"/>' + owner_head(540, 700, 4.5, 8) +
                    ''.join(f'<path d="M{x} 1920 Q{x + d} 1500 {tx} {ty}" stroke="#050406" stroke-width="46" fill="none" stroke-linecap="round"/>' for x, d, tx, ty in [(40, 10, 130, 1130), (120, 10, 215, 1070), (200, 20, 300, 1120), (1040, -10, 950, 1130), (960, -10, 865, 1070), (880, -20, 780, 1120)]))
    S['s2'] = svg(front_door() + kid(540, 1185, 1.75, bag=False) + cat(270, 1290, 1.05, alert=True) + snow(34, .65))
    S['s3'] = svg(street() + cat_walk(540, 1250, 1.25) + ''.join(f'<ellipse cx="{540 + (-1) ** i * (26 + i * 5)}" cy="{1300 + i * 74}" rx="{12 + i * 2}" ry="{7 + i}" fill="#05060c" opacity=".7"/>' for i in range(6)) + snow(40, .55))
    S['s4'] = svg(last_lamp() + '<circle cx="454" cy="1120" r="330" fill="url(#glow)" opacity=".7"/>' + cat(470, 1220, 1.15, alert=True) + snow(26, .5))
    pb = poster_back([(1, ['NEVER call the number.'], False), (2, ['When you hear the bell,', 'lights OFF.'], False), (3, ['Never follow the cat', 'past the last streetlight.'], True)])
    S['s5'] = svg('<rect width="1080" height="1920" fill="#0f0c10"/><g transform="translate(-32,-20) scale(1.06)">' + pb + '<path d="M172 800 Q180 700 540 706 Q930 712 936 812 Q930 900 540 900 Q170 896 172 800Z" fill="none" stroke="#ff3b3b" stroke-width="11"/></g>')
    S['s6'] = svg(street((1, 1, 1, 1)) + kid(540, 1130, 1.3, mood='scared', bag=False) + '<path d="M0 1165 Q540 1125 1080 1165 V1920 H0Z" fill="#030307" opacity=".86"/>' + cat_back(560, 1290, .95) + '' + fingers(1) + fingers(-1) + '<path d="M0 0 H1080 V190 Q540 90 0 190Z" fill="#030307"/>')
    S['s7'] = svg(hallway() + kid(280, 1540, 1.7, 'back', bag=False))
    S['s8'] = svg(front_door() + '<path d="M170 1180 H910 L970 1310 H110Z" fill="#6a4a34"/><path d="M190 1196 H890 L930 1294 H150Z" fill="none" stroke="#8a6a4a" stroke-width="8"/>' + cat(560, 1165, 2.1) + old_flashlight(420, 1240, .72, 90) + snow(24, .5))
    thumb = '<path d="M-90 1500 L260 1010" stroke="#2b3f66" stroke-width="230"/><path d="M60 1160 L214 1290" stroke="#e8efc0" stroke-width="34"/><ellipse cx="300" cy="960" rx="120" ry="104" fill="#c9b8a6"/>'
    S['s9'] = svg('<rect width="1080" height="1920" fill="#17131a"/><circle cx="560" cy="760" r="800" fill="url(#warm)" opacity=".7"/>' + thumb + old_flashlight(480, 760, 1.95, 84) + ''.join(f'<path d="M{216 + i * 62} 900 Q{206 + i * 62} 850 {220 + i * 62} {846 + i * 4}" stroke="#c9b8a6" stroke-width="54" stroke-linecap="round" fill="none"/>' for i in range(3)))
    S['s10'] = svg(street((1, 0, 0, 0)) + '<ellipse cx="540" cy="820" rx="460" ry="330" fill="url(#shade)"/>' + owner(600, 960, .36, dark=.72, arm=False) + old_flashlight(500, 1130, .95, 4, name=False) +
                   '<path d="M250 1920 L450 1330" stroke="#2b3f66" stroke-width="190"/><path d="M290 1500 L470 1560" stroke="#e8efc0" stroke-width="30"/><ellipse cx="478" cy="1290" rx="92" ry="84" fill="#c9b8a6"/>' + ''.join(f'<path d="M456 {1232 + i * 40} H{538 - i * 4}" stroke="#c9b8a6" stroke-width="38" stroke-linecap="round"/><path d="M470 {1252 + i * 40} H{540 - i * 4}" stroke="#a8967e" stroke-width="4"/>' for i in range(3)) + snow(50, .8))
    return S


def ep08(e7):
    S = {'s1': e7['s10']}
    W1 = [(300, 330, 190, '#ff5a4a'), (800, 470, 120, '#ffd84a')]
    W2 = [(780, 300, 210, '#4ad8ff'), (260, 480, 130, '#a8ffd0')]
    W3 = [(230, 330, 200, '#ff7ad8'), (900, 300, 150, '#ffd84a')]
    W4 = [(190, 300, 200, '#ffd84a'), (900, 250, 190, '#ff5a4a')]
    S['hook'] = svg('<rect width="1080" height="1920" fill="#0b0612"/>' + firework(540, 780, 640, '#ff5a4a', 20) + firework(170, 250, 210, '#ffd84a') + firework(930, 1450, 220, '#4ad8ff') + '<path d="M400 -20 L480 420 H620 L720 -20Z" fill="#050406"/>' + owner_head(540, 820, 4.6, 172))
    S['s2'] = svg(street((1, 1, 1, 1)) + kid(290, 1420, 1.65, 'back', bag=False) + old_flashlight(432, 1180, .34, 12, name=False) + '<g transform="translate(720,1290)">' + cat_back(0, 0, 1.25) + ''.join(f'<path d="M{sx * (70 + i * 14)} {-190 + i * 46} l{sx * 32} -22 l{-sx * 10} 34Z" fill="#d9812e"/>' for sx in (-1, 1) for i in range(4)) + '</g>' + text(470, 330, '11:59', 190, '#f4ff9a') + snow(36, .6))
    S['s3'] = svg(flash_street((1, 1, 1, 0), '#ff5a4a', W1) + holder(260, 1440, 1.45, True) + owner(570, 975, .33, dark=0) + cat_back(500, 1290, .75))
    S['s4'] = svg(street((1, 1, 0, 0)) + '<rect width="1080" height="1920" fill="#030308" opacity=".72"/>' + eyes_dark(565, 640, .5) + holder(260, 1440, 1.45) + cat_back(500, 1290, .75) + '<rect width="1080" height="1920" fill="#030308" opacity=".45"/>' + eyes_dark(565, 640, .5))
    S['s5'] = svg(flash_street((1, 1, 0, 0), '#4ad8ff', W2) + owner(600, 1080, .56, dark=0) + holder(240, 1450, 1.45) + cat_back(470, 1300, .75))
    S['s6'] = svg(street((1, 0, 0, 0)) + '<rect width="1080" height="1920" fill="#030308" opacity=".72"/>' + holder(240, 1450, 1.45) + cat_back(470, 1300, .75) + '<rect width="1080" height="1920" fill="#030308" opacity=".5"/>' + eyes_dark(630, 400, 1.15))
    S['s7'] = svg(flash_street((0, 0, 0, 0), '#ff7ad8', W3) + owner(660, 1330, 1.02, dark=0) + holder(230, 1450, 1.4, view='front'))
    S['s8'] = svg(flash_street((0, 0, 0, 0), '#ffd84a', [(170, 330, 190, '#ffd84a'), (420, 210, 110, '#ff5a4a')]) + owner(850, 1330, 1.02, dark=.05, arm=False) + holder(215, 1330, 1.2, view='front') + cat_hiss(505, 1290, .85))
    shadow = '<g opacity=".62"><path d="M500 1285 Q310 1040 370 760 L345 470 L480 590 H660 L795 470 L770 760 Q830 1040 640 1285Z" fill="#04040a"/><ellipse cx="500" cy="720" rx="24" ry="34" fill="#d9f06a" opacity=".55"/><ellipse cx="640" cy="720" rx="24" ry="34" fill="#d9f06a" opacity=".55"/></g>'
    arms = ('<path d="M470 560 Q250 620 330 420 M690 560 Q900 620 830 420" stroke="#050406" stroke-width="34" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + ''.join(f'<path d="M{hx} 420 l{dx} -{dy}" stroke="#050406" stroke-width="14" stroke-linecap="round"/>' for hx in (330, 830) for dx, dy in ((-54, 70), (-18, 96), (22, 94), (56, 66))) +
            ''.join(f'<path d="M{x} {y} q{d} 24 0 48 q{-d} 24 0 48" stroke="#f4ff9a" stroke-width="7" fill="none" opacity=".75"/>' for x, y, d in ((228, 330, -16), (196, 340, -16), (930, 330, 16), (962, 340, 16))))
    S['s9'] = svg(flash_street((0, 0, 0, 0), '#a8ffd0', [(170, 700, 130, '#a8ffd0'), (930, 720, 120, '#4ad8ff')]) + owner(580, 1230, 1.0, dark=.05, arm=False) + shadow + arms + cat_back(570, 1290, .8))
    S['s10'] = svg(flash_street((0, 0, 0, 0), '#ff5a4a', [(180, 640, 170, '#ffd84a'), (900, 200, 150, '#4ad8ff')]) + '<g transform="translate(1000,1730) scale(1.5)">' + owner(0, 0, 1, dark=0, arm=False).split('<g transform="translate(0,-930)', 1)[0] + '</g></g>' + owner_head(560, 590, 2.6, -62) + holder(270, 1500, 1.55, view='front'))
    S['s11'] = svg('<rect width="1080" height="1920" fill="#120a1c"/>' + firework(160, 300, 260, '#ffd84a') + firework(930, 420, 260, '#ff5a4a') + firework(140, 1180, 190, '#4ad8ff') + '<circle cx="540" cy="600" r="760" fill="url(#redg)" opacity=".45"/><path d="M250 1420 Q90 1560 -20 1920 H1100 Q990 1560 830 1420 Q540 1280 250 1420Z" fill="#050406"/><path d="M446 1010 L400 1480 H680 L634 1010Z" fill="#050406"/>' +
                   lost_poster(230, 1640, .95, -10, 'LOST', photo('<circle cx="0" cy="-30" r="46" fill="#1c1a18"/><path d="M-90 120 Q-80 20 0 20 Q80 20 90 120Z" fill="#1c1a18"/>', '#8a8272'), dim=.3) + lost_poster(860, 1650, .95, 9, 'MISSING', photo('<circle cx="0" cy="-30" r="46" fill="#1c1a18"/><path d="M-90 120 Q-80 20 0 20 Q80 20 90 120Z" fill="#1c1a18"/>', '#8a8272'), dim=.3) +
                   owner_head(540, 480, 3.7, -4) + collar(540, 480, 3.7, -4) + '<circle cx="585" cy="1155" r="230" fill="url(#warm)" opacity=".6"/>')
    return S


V7 = [('s1', 'in', ['red'], "He was never the one who was LOST."),
      ('s2', 'in', [], "New Year's Eve. I put Biscuit outside, and I LOCKED the door."),
      ('s3', 'in', [], "He didn't cry. He just walked away, down the middle of the lane. So I FOLLOWED."),
      ('s4', 'in', ['flicker'], "Under the very last streetlight, he sat down. And he waited for ME."),
      ('s5', 'in', [], "Rule three. Never follow the cat past the last STREETLIGHT."),
      ('s6', 'in', ['shake'], "I took one step. Then the dark behind him LEANED closer. So I ran home."),
      ('s7', 'in', ['flicker'], "Eleven at night. Something scratched at my DOOR."),
      ('s8', 'in', [], "Biscuit was back. And he had dropped something on the mat. An old FLASHLIGHT."),
      ('s9', 'in', ['flicker'], "There was a name scratched into the metal. CASS."),
      ('s10', 'in', ['red'], "Thirty years in the dark. And the flashlight was still ON.")]
V8 = [('s1', 'in', ['red'], "The flashlight was still ON."),
      ('s2', 'in', [], "One minute to midnight. Biscuit was staring down the lane. His fur stood UP."),
      ('s3', 'in', [], "Then the first FIREWORK went off. And in the flash, I saw it. At the far end of the street."),
      ('s4', 'in', [], "Then, dark. Even the flashlight DIED."),
      ('s5', 'in', [], "Another flash. One pole CLOSER."),
      ('s6', 'in', [], "Dark again."),
      ('s7', 'in', ['shake'], "Another flash. It was right in FRONT of me."),
      ('s8', 'in', ['shake'], "I couldn't move. But Biscuit stepped between us. And he HISSED."),
      ('s9', 'in', [], "And the tall thing STOPPED. Its hands were shaking. It wasn't hunting the cat. It was AFRAID of him."),
      ('s10', 'in', ['shake'], "In the last flash, it bent down to my face."),
      ('s11', 'in', ['flicker'], "And it was wearing a COLLAR.")]

if __name__ == '__main__':
    e7 = ep07(); e8 = ep08(e7)
    write('ep07', e7); write('ep08', e8)
    for n, V in ((7, V7), (8, V8)):
        d = {'format': 'short', 'voice': 'bm_george', 'speed': 0.92, 'title': f'Lost Cat — Part {n} 😨 #scarystories #horror', 'series': 'Lost Cat', 'episode': n, 'total': 12}
        if n % 2: d['next'] = 'TONIGHT'
        d['hook_svg'] = f'ep0{n}-hook.svg'
        d['scenes'] = [{'svg_file': f'ep0{n}-{k}.svg', 'move': m, 'fx': f, 'vo': v} for k, m, f, v in V]
        json.dump(d, open(os.path.join(HERE, f'ep0{n}.json'), 'w'), ensure_ascii=False, indent=1)
        print(n, sum(len(v.split()) for *_, v in V), 'words')
