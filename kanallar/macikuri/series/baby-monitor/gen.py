#!/usr/bin/env python3
"""The Baby Monitor — sahne SVG üreticisi (bileşenler yeniden kullanılır).
python3 gen.py  -> bu klasöre mekân SVG'leri + epNN-sK.svg yazar."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))

DEFS = '''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05040b"/><stop offset=".55" stop-color="#101418"/><stop offset="1" stop-color="#1b1430"/></linearGradient>
<radialGradient id="warm" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#f4ff9a" stop-opacity=".45"/><stop offset="1" stop-color="#f4ff9a" stop-opacity="0"/></radialGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#a8ffd0" stop-opacity=".45"/><stop offset="1" stop-color="#a8ffd0" stop-opacity="0"/></radialGradient>
<radialGradient id="redg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ff3b3b" stop-opacity=".6"/><stop offset="1" stop-color="#ff3b3b" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".45" r=".7"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></radialGradient>
<linearGradient id="nv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c2a1c"/><stop offset="1" stop-color="#05140d"/></linearGradient>
<pattern id="scan" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="3" fill="#000" opacity=".35"/></pattern>
<clipPath id="scr"><rect x="0" y="0" width="600" height="760" rx="18"/></clipPath>
</defs>'''


def svg(body, vig=True):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920">' + DEFS + body +
            ('<rect width="1080" height="1920" fill="url(#vig)"/>' if vig else '') + '</svg>')


# ---------------- characters ----------------
def nanny(x, y, s=1.0, monitor=True, back=False, arm_up=False):
    """Anlatıcı: koyu teal hırka #2f5d5a, at kuyruğu koyu kahve #2a1a12, gri pantolon, elinde beyaz monitör."""
    face = '' if back else ('<circle cx="-14" cy="-318" r="5" fill="#1a1010"/><circle cx="14" cy="-318" r="5" fill="#1a1010"/>'
                            '<path d="M-10 -296 Q0 -290 10 -296" stroke="#5a3a30" stroke-width="4" fill="none"/>')
    mon = ('<g transform="translate(40,-170)"><rect x="-6" y="-60" width="60" height="96" rx="12" fill="#d8d8d0"/>'
           '<rect x="2" y="-50" width="44" height="40" rx="4" fill="#a8ffd0"/><circle cx="24" cy="18" r="7" fill="#9a9a92"/>'
           '<circle cx="24" cy="-30" r="40" fill="url(#glow)"/></g>') if monitor else ''
    arm = ('<path d="M26 -230 Q70 -200 64 -150" stroke="#2f5d5a" stroke-width="34" fill="none" stroke-linecap="round"/>'
           if not arm_up else '<path d="M26 -230 Q80 -280 90 -340" stroke="#2f5d5a" stroke-width="34" fill="none" stroke-linecap="round"/>')
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-40" y="-110" width="32" height="110" fill="#3a3d45"/><rect x="8" y="-110" width="32" height="110" fill="#3a3d45"/>'
            '<path d="M-58 -250 Q0 -275 58 -250 L66 -100 L-66 -100Z" fill="#2f5d5a"/>'
            '<path d="M0 -258 V-104" stroke="#1f403e" stroke-width="5"/>'
            '<path d="M-26 -230 Q-70 -200 -60 -140" stroke="#2f5d5a" stroke-width="34" fill="none" stroke-linecap="round"/>'
            + arm + mon +
            '<rect x="-12" y="-275" width="24" height="24" fill="#c9b8a6"/>'
            '<ellipse cx="0" cy="-318" rx="44" ry="50" fill="#c9b8a6"/>'
            '<path d="M-46 -320 Q-44 -380 0 -372 Q46 -380 46 -320 Q30 -350 0 -350 Q-30 -350 -46 -320Z" fill="#2a1a12"/>'
            + ('<ellipse cx="0" cy="-320" rx="46" ry="52" fill="#2a1a12"/>' if back else '') +
            '<path d="M40 -350 Q90 -330 70 -260 Q62 -300 38 -330Z" fill="#2a1a12"/>'
            + face + '</g>')


def hale(x, y, s=1.0, hum=False):
    """Mrs. Hale: gri topuz #8a8a8a, mürdüm palto #4a2a3a, ince yüz."""
    mouth = ('<ellipse cx="0" cy="-300" rx="7" ry="9" fill="#1a1010"/>' if hum else
             '<path d="M-12 -298 H12" stroke="#4a2a2a" stroke-width="4"/>')
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<path d="M-60 -250 Q0 -275 60 -250 L80 0 L-80 0Z" fill="#4a2a3a"/>'
            '<path d="M-20 -250 L0 -200 L20 -250" stroke="#2e1a24" stroke-width="6" fill="none"/>'
            '<rect x="-12" y="-275" width="24" height="26" fill="#c9b8a6"/>'
            '<ellipse cx="0" cy="-322" rx="38" ry="50" fill="#c9b8a6"/>'
            '<path d="M-40 -330 Q-38 -378 0 -376 Q38 -378 40 -330 Q30 -360 0 -358 Q-30 -360 -40 -330Z" fill="#8a8a8a"/>'
            '<circle cx="0" cy="-385" r="22" fill="#8a8a8a"/>'
            '<path d="M-22 -326 H-8 M8 -326 H22" stroke="#1a1010" stroke-width="5"/>' + mouth + '</g>')


def hush(x, y, s=1.0, bend=True, reach=False):
    """The Hush: tavana sığmayan, eğilen çok uzun ince siyah kadın; uzun boyun, ip gibi saç, kırmızı gözler."""
    arm = ('<path d="M-30 -560 Q-160 -380 -150 -150" stroke="#000" stroke-width="20" fill="none" stroke-linecap="round"/>'
           '<path d="M-150 -150 l-20 50 M-150 -150 l0 58 M-150 -150 l18 50" stroke="#000" stroke-width="8" stroke-linecap="round"/>')
    if reach:
        arm += ('<path d="M30 -560 Q260 -520 330 -330" stroke="#000" stroke-width="20" fill="none" stroke-linecap="round"/>'
                '<path d="M330 -330 l-10 60 M330 -330 l14 56 M330 -330 l34 40" stroke="#000" stroke-width="8" stroke-linecap="round"/>')
    else:
        arm += ('<path d="M30 -560 Q150 -380 140 -150" stroke="#000" stroke-width="20" fill="none" stroke-linecap="round"/>'
                '<path d="M140 -150 l-18 50 M140 -150 l0 58 M140 -150 l20 50" stroke="#000" stroke-width="8" stroke-linecap="round"/>')
    head = (('<path d="M0 -600 Q40 -760 170 -720" stroke="#000" stroke-width="30" fill="none"/>'
             '<g transform="translate(190,-700) rotate(35)">') if bend else
            '<path d="M0 -600 V-740" stroke="#000" stroke-width="30"/><g transform="translate(0,-780)">')
    head += ('<ellipse cx="0" cy="0" rx="48" ry="64" fill="#000"/>'
             '<path d="M-48 -10 Q-60 120 -40 200 M-30 20 Q-36 140 -20 230 M30 20 Q40 150 26 220 M48 -10 Q60 110 46 190" stroke="#000" stroke-width="10" fill="none"/>'
             '<circle cx="-18" cy="0" r="9" fill="#ff3b3b"/><circle cx="18" cy="0" r="9" fill="#ff3b3b"/>'
             '<circle cx="0" cy="0" r="70" fill="url(#redg)"/>'
             '<path d="M-20 30 Q0 44 20 30" stroke="#ff3b3b" stroke-width="3" fill="none" opacity=".7"/></g>')
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<path d="M-40 -600 Q-70 -300 -90 0 L90 0 Q70 -300 40 -600Z" fill="#000"/>' + arm + head + '</g>')


def crib(x, y, s=1.0, pip=True, empty_dust=False):
    bars = ''.join(f'<rect x="{-200 + i * 40}" y="-200" width="12" height="200" fill="#d8cfc0"/>' for i in range(11))
    baby = ('<ellipse cx="0" cy="-50" rx="120" ry="40" fill="#7fa3c7"/><circle cx="-110" cy="-70" r="34" fill="#c9b8a6"/>'
            '<path d="M-124 -72 Q-118 -66 -112 -72 M-102 -72 Q-96 -66 -90 -72" stroke="#3a2a2a" stroke-width="3" fill="none"/>'
            '<path d="M-140 -96 Q-110 -120 -80 -96" stroke="#c7a27a" stroke-width="8" fill="none"/>') if pip else ''
    dust = '<rect x="-205" y="-60" width="420" height="40" fill="#5a5a5a" opacity=".5"/>' if empty_dust else ''
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-220" y="-30" width="440" height="30" fill="#bfb4a2"/>' + baby + dust + bars +
            '<rect x="-220" y="-215" width="440" height="22" rx="8" fill="#e2d9c9"/>'
            '<rect x="-230" y="-230" width="26" height="300" fill="#e2d9c9"/><rect x="204" y="-230" width="26" height="300" fill="#e2d9c9"/></g>')


def mobile(x, y):
    return (f'<g transform="translate({x},{y})"><path d="M0 -200 V0 M-120 0 H120" stroke="#9a9080" stroke-width="5"/>'
            '<path d="M-120 0 V60 M0 0 V90 M120 0 V50" stroke="#9a9080" stroke-width="3"/>'
            '<path d="M-135 60 a18 18 0 1 0 22 22 a14 14 0 1 1 -22 -22z" fill="#f4ff9a" opacity=".8"/>'
            '<circle cx="0" cy="105" r="16" fill="#e2d9c9"/><path d="M120 50 l8 20 l20 2 l-15 14 l5 20 l-18 -10 l-18 10 l5 -20 l-15 -14 l20 -2z" fill="#f4ff9a" opacity=".8"/></g>')


def rocker(x, y, s=1.0, motion=False, cardigan=False, shawl=False):
    m = ('<path d="M-200 60 Q-170 0 -200 -60 M-230 80 Q-195 0 -230 -80 M200 60 Q170 0 200 -60" stroke="#f4ff9a" stroke-width="6" fill="none" opacity=".7"/>' if motion else '')
    c = ('<path d="M-70 -330 Q0 -350 70 -330 L80 -160 L-80 -160Z" fill="#2f5d5a"/>' if cardigan else '')
    c += ('<path d="M-80 -320 Q0 -280 80 -320 L60 -120 L0 -150 L-60 -120Z" fill="#8a6fb0"/>' if shawl else '')
    return (f'<g transform="translate({x},{y}) scale({s})">' + m +
            '<path d="M-150 40 Q0 90 150 40" stroke="#3a2a1e" stroke-width="18" fill="none"/>'
            '<rect x="-110" y="-160" width="220" height="30" fill="#4a3424"/>'
            '<path d="M-100 -130 V50 M100 -130 V50" stroke="#4a3424" stroke-width="18"/>'
            '<path d="M-100 -160 V-420 M100 -160 V-420" stroke="#4a3424" stroke-width="20"/>'
            '<rect x="-110" y="-440" width="220" height="40" rx="14" fill="#4a3424"/>'
            '<path d="M-60 -400 V-170 M0 -400 V-170 M60 -400 V-170" stroke="#4a3424" stroke-width="12"/>' + c + '</g>')


# ---------------- places ----------------
def nursery_room(dark=True, red=False):
    """Çocuk odası: lavanta duvar kağıdı (ay deseni), yuvarlak pencere, beşik ortada, sallanan sandalye solda."""
    wall = '#1d1830'
    moons = ''.join(f'<circle cx="{90 + (i % 5) * 220 + (j % 2) * 110}" cy="{140 + j * 180}" r="10" fill="#3a3358"/>'
                    for j in range(7) for i in range(5))
    return (f'<rect width="1080" height="1920" fill="{wall}"/>' + moons +
            '<circle cx="540" cy="420" r="150" fill="#0a0d1a"/><circle cx="540" cy="420" r="150" fill="none" stroke="#2a2340" stroke-width="22"/>'
            '<path d="M540 270 V570 M390 420 H690" stroke="#2a2340" stroke-width="12"/>'
            '<circle cx="600" cy="370" r="40" fill="#e8e3c8" opacity=".7"/><circle cx="615" cy="362" r="38" fill="#0a0d1a"/>'
            '<rect x="0" y="1300" width="1080" height="620" fill="#140f1f"/><path d="M0 1300 H1080" stroke="#2a2340" stroke-width="10"/>'
            + ('<rect width="1080" height="1920" fill="#ff3b3b" opacity=".12"/>' if red else ''))


def kitchen(dawn=False):
    win = '#2a3550' if dawn else '#0a0d1a'
    return ('<rect width="1080" height="1920" fill="#1a1612"/>'
            '<rect x="0" y="200" width="1080" height="260" fill="#221c16"/>'
            + ''.join(f'<rect x="{40 + i * 260}" y="220" width="230" height="220" fill="#2b231b" stroke="#120e0a" stroke-width="8"/>' for i in range(4)) +
            f'<rect x="620" y="560" width="340" height="380" fill="{win}"/><path d="M790 560 V940 M620 750 H960" stroke="#120e0a" stroke-width="16"/>'
            '<rect x="610" y="550" width="360" height="400" fill="none" stroke="#120e0a" stroke-width="18"/>'
            '<path d="M280 0 V520" stroke="#111" stroke-width="6"/><path d="M220 520 H340 L310 580 H250Z" fill="#3a3024"/>'
            '<circle cx="280" cy="640" r="360" fill="url(#warm)"/>'
            '<rect x="0" y="1260" width="1080" height="660" fill="#100c09"/>'
            '<rect x="80" y="1080" width="760" height="40" fill="#3a2a1e"/><path d="M120 1120 V1300 M800 1120 V1300" stroke="#3a2a1e" stroke-width="26"/>')


def house_ext():
    return ('<rect width="1080" height="1920" fill="url(#bg)"/>'
            '<circle cx="840" cy="280" r="80" fill="#e8e3c8" opacity=".85"/><circle cx="866" cy="266" r="80" fill="#0d0a18"/>'
            '<g fill="#000"><path d="M0 1250 Q60 900 120 1250Z M940 1250 Q1010 880 1080 1250Z"/></g>'
            '<path d="M200 1250 V700 L540 420 L880 700 V1250Z" fill="#0c0a12"/>'
            '<path d="M660 560 V380 H740 V630Z" fill="#0c0a12"/>'
            '<path d="M170 720 L540 400 L910 720" stroke="#1d1830" stroke-width="20" fill="none"/>'
            '<circle cx="540" cy="620" r="70" fill="#f4ff9a" opacity=".9"/><circle cx="540" cy="620" r="70" fill="none" stroke="#0c0a12" stroke-width="12"/>'
            '<path d="M540 550 V690 M470 620 H610" stroke="#0c0a12" stroke-width="8"/><circle cx="540" cy="620" r="220" fill="url(#warm)"/>'
            '<g><rect x="430" y="610" width="40" height="0" fill="#000"/></g>'
            + ''.join(f'<rect x="{x}" y="{y}" width="110" height="150" fill="#14111c"/>' for x, y in [(280, 800), (690, 800), (280, 1010), (690, 1010)]) +
            '<rect x="480" y="1040" width="120" height="210" fill="#1d1622"/><circle cx="580" cy="1150" r="7" fill="#f4ff9a"/>'
            '<rect x="0" y="1250" width="1080" height="670" fill="#0b0a10"/>'
            '<path d="M540 1250 L480 1920 M540 1250 L600 1920" stroke="#1d1830" stroke-width="6"/>'
            '<text x="540" y="1220" text-anchor="middle" font-family="Bebas Neue" font-size="44" fill="#6a6280" letter-spacing="6">WREN HOUSE</text>')


def stairs():
    steps = ''.join(f'<rect x="{180 + i * 30}" y="{1500 - i * 110}" width="{720 - i * 60}" height="110" fill="{"#221a14" if i % 2 else "#1a140f"}"/>' for i in range(10))
    return ('<rect width="1080" height="1920" fill="#120e14"/>' + steps +
            '<path d="M180 1600 L480 400" stroke="#3a2a1e" stroke-width="18"/><path d="M900 1600 L600 400" stroke="#3a2a1e" stroke-width="18"/>'
            '<rect x="440" y="180" width="200" height="300" fill="#0a0810"/><rect x="440" y="180" width="200" height="300" fill="none" stroke="#3a2a1e" stroke-width="14"/>'
            '<rect x="470" y="470" width="140" height="14" fill="#a8ffd0" opacity=".5"/>'
            '<rect x="0" y="1600" width="1080" height="320" fill="#0c0a0e"/>')


# ---------------- monitor ----------------
def monitor_big(inner, cx=540, cy=820, ts='03:00', label='CAM 1 · NURSERY', red=False):
    """El monitörü büyük çekim; ekran gece görüşü yeşili. inner: 600x760 ekran koordinatlarında içerik."""
    x0, y0 = cx - 300, cy - 380
    return (f'<circle cx="{cx}" cy="{cy}" r="620" fill="url(#glow)"/>'
            f'<rect x="{x0 - 60}" y="{y0 - 80}" width="720" height="1060" rx="60" fill="#d8d8d0"/>'
            f'<rect x="{x0 - 60}" y="{y0 - 80}" width="720" height="1060" rx="60" fill="none" stroke="#9a9a92" stroke-width="10"/>'
            f'<rect x="{cx - 20}" y="{y0 - 260}" width="40" height="190" rx="18" fill="#c8c8c0"/>'
            f'<g transform="translate({x0},{y0})"><g clip-path="url(#scr)"><rect width="600" height="760" fill="url(#nv)"/>'
            + inner +
            '<rect width="600" height="760" fill="url(#scan)"/>'
            + ('<rect width="600" height="760" fill="#ff3b3b" opacity=".18"/>' if red else '') +
            f'<text x="24" y="52" font-family="Bebas Neue" font-size="40" fill="#d9ffe9">{label}</text>'
            f'<text x="576" y="52" text-anchor="end" font-family="Bebas Neue" font-size="40" fill="#d9ffe9">{ts}</text>'
            '<circle cx="30" cy="730" r="10" fill="#ff3b3b"/><text x="50" y="742" font-family="Bebas Neue" font-size="32" fill="#d9ffe9">LIVE</text>'
            '</g></g>'
            f'<circle cx="{cx - 150}" cy="{y0 + 870}" r="46" fill="#bdbdb5"/><text x="{cx - 150}" y="{y0 + 882}" text-anchor="middle" font-family="Bebas Neue" font-size="32" fill="#55554f">TALK</text>'
            f'<rect x="{cx + 40}" y="{y0 + 850}" width="180" height="40" rx="20" fill="#bdbdb5"/>'
            + ''.join(f'<rect x="{cx + 60 + i * 30}" y="{y0 + 862}" width="18" height="16" fill="{"#a8ffd0" if i < 3 else "#8a8a84"}"/>' for i in range(5)))


def nv_nursery(hush_on=True, rocking=False, pip=True):
    """Gece görüşü kamerasından (tavan köşesi açısı) beşik; isteğe bağlı Hush."""
    g = '#5fd39a'
    body = (f'<g opacity=".9"><rect x="0" y="560" width="600" height="200" fill="#082016"/>'
            f'<circle cx="300" cy="200" r="70" fill="none" stroke="{g}" stroke-width="6" opacity=".5"/>'
            f'<g transform="translate(330,640) scale(.75)">'
            f'<rect x="-220" y="-30" width="440" height="30" fill="{g}" opacity=".5"/>'
            + (f'<ellipse cx="0" cy="-50" rx="120" ry="40" fill="{g}" opacity=".6"/><circle cx="-110" cy="-70" r="34" fill="#a8ffd0" opacity=".8"/>' if pip else '')
            + ''.join(f'<rect x="{-200 + i * 40}" y="-200" width="12" height="200" fill="#a8ffd0" opacity=".7"/>' for i in range(11)) +
            '<rect x="-220" y="-215" width="440" height="22" fill="#a8ffd0" opacity=".8"/></g>'
            f'<g transform="translate(80,700) scale(.45)" opacity=".7">' + rocker(0, 0, 1.0, motion=rocking).replace('#4a3424', g).replace('#3a2a1e', g) + '</g></g>')
    if hush_on:
        body += ('<g transform="translate(220,760) scale(.95)">' + hush(0, 0, 1.0, bend=True) + '</g>')
    return body


def card(lines, sig='— Agnes', extra=None, rot=-3, y=420):
    """Agnes'in katlanmış kural kartı (krem kâğıt, el yazısı)."""
    t = ''.join(f'<text x="80" y="{140 + i * 82}" font-family="Special Elite" font-size="46" fill="#2a1a12">{l}</text>' for i, l in enumerate(lines))
    if extra:
        t += f'<text x="80" y="{140 + len(lines) * 82 + 40}" font-family="Special Elite" font-size="52" fill="#8b1a1a" transform="rotate(-2 400 {140 + len(lines) * 82})">{extra}</text>'
    h = 220 + len(lines) * 82 + (120 if extra else 0)
    return (f'<g transform="translate(110,{y}) rotate({rot} 430 {h / 2})">'
            f'<rect x="0" y="0" width="860" height="{h}" fill="#e8dcc0"/><path d="M0 {h / 2} H860" stroke="#c8b898" stroke-width="3"/>'
            + t + f'<text x="800" y="{h - 40}" text-anchor="end" font-family="Special Elite" font-size="44" fill="#4a2a3a">{sig}</text></g>')


def write(name, body, vig=True):
    open(os.path.join(HERE, name), 'w').write(svg(body, vig))


# ---------------- base places (sonraki bölümlerde yeniden kullan) ----------------
write('house-ext.svg', house_ext())
write('nursery.svg', nursery_room() + mobile(540, 760) + crib(540, 1280) + rocker(190, 1360, .8))
write('kitchen.svg', kitchen())
write('monitor.svg', '<rect width="1080" height="1920" fill="#0a0910"/>' + monitor_big(nv_nursery(hush_on=False)))
write('stairs.svg', stairs())

# ---------------- EP01 ----------------
write('ep01-s1.svg', '<rect width="1080" height="1920" fill="#06050a"/>' + monitor_big(nv_nursery(hush_on=True)))
write('ep01-s2.svg', house_ext())
write('ep01-s3.svg', kitchen() + hale(330, 1260, 1.25) + nanny(760, 1260, 1.25, monitor=False) +
      '<g transform="translate(545,920) rotate(-10)"><rect x="-34" y="-55" width="68" height="110" rx="12" fill="#d8d8d0"/><rect x="-24" y="-44" width="48" height="44" rx="4" fill="#a8ffd0"/><circle cx="0" cy="-22" r="60" fill="url(#glow)"/></g>'
      '<text x="540" y="1520" text-anchor="middle" font-family="Bebas Neue" font-size="64" fill="#f4ff9a" opacity=".85">"JUST WATCH THE SCREEN."</text>')
write('ep01-s4.svg', kitchen() + '<rect width="1080" height="1920" fill="#000" opacity=".55"/>' + nanny(840, 1330, 1.15, monitor=False, back=True) +
      '<g transform="translate(130,180) scale(.72)">' + monitor_big(nv_nursery(hush_on=True), cx=470, cy=760) + '</g>'
      '<g font-family="Creepster" font-size="70" fill="#a8ffd0" opacity=".85"><text x="860" y="420">♪</text><text x="930" y="560">♫</text><text x="820" y="680">♪</text></g>')
write('ep01-s5.svg', stairs() + nanny(560, 1560, 1.2, monitor=True, back=True))
NURSERY_ROCK = (nursery_room(red=True) + mobile(720, 820) + crib(740, 1300, .75) + rocker(370, 1400, 1.15, motion=True) +
                '<rect x="0" y="0" width="120" height="1920" fill="#0a0810"/><rect x="960" y="0" width="120" height="1920" fill="#0a0810"/>'
                '<rect x="120" y="0" width="840" height="1920" fill="#f4ff9a" opacity=".05"/>')
write('ep01-s6.svg', NURSERY_ROCK)

# ---------------- EP02 ----------------
write('ep02-s1.svg', NURSERY_ROCK)  # hatırlatma: ep01 son karesi
write('ep02-s2.svg', kitchen(dawn=True) + hale(420, 1260, 1.3) +
      '<text x="540" y="1520" text-anchor="middle" font-family="Bebas Neue" font-size="72" fill="#f4ff9a">"DID YOU GO UP?"</text>')
write('ep02-s3.svg', '<rect width="1080" height="1920" fill="#120e0a"/><rect x="0" y="1100" width="1080" height="820" fill="#2b2018"/>'
      '<circle cx="540" cy="800" r="520" fill="url(#warm)"/>'
      '<g transform="translate(540,760) rotate(-8)"><rect x="-200" y="-330" width="400" height="660" rx="50" fill="#d8d8d0"/>'
      '<rect x="-150" y="-260" width="300" height="420" rx="16" fill="#3a3a36"/>'
      '<rect x="-120" y="-220" width="70" height="300" rx="20" fill="#b08a3a"/><rect x="40" y="-220" width="70" height="300" rx="20" fill="#b08a3a"/></g>'
      '<g transform="translate(640,1080) rotate(14)"><rect x="-150" y="-90" width="300" height="180" fill="#e8dcc0"/><path d="M-150 0 H150" stroke="#c8b898" stroke-width="3"/>'
      '<text x="0" y="-20" text-anchor="middle" font-family="Special Elite" font-size="38" fill="#2a1a12">FOR THE</text><text x="0" y="50" text-anchor="middle" font-family="Special Elite" font-size="38" fill="#2a1a12">NEXT NANNY</text></g>')
write('ep02-s4.svg', '<rect width="1080" height="1920" fill="#120e0a"/><circle cx="540" cy="800" r="560" fill="url(#warm)"/>' +
      card(['1. At 3 AM the monitor will hum.', '   Do NOT go up.', '2. Never press TALK.', '   Never answer what talks back.'], sig='— Agnes', y=440))
write('ep02-s5.svg', '<rect width="1080" height="1920" fill="#120e0a"/><circle cx="540" cy="800" r="560" fill="url(#warm)"/>' +
      card(['3. If the rocking chair moves', '   on the screen, turn the', '   monitor FACE DOWN.', '   Never switch it off.'], sig='— Agnes', y=440))
write('ep02-s6.svg', '<rect width="1080" height="1920" fill="#120e0a"/><circle cx="540" cy="1100" r="600" fill="url(#redg)"/>' +
      '<g transform="translate(540,1700) scale(.8)">' + hush(0, 0, 1.0, bend=False) + '</g>' +
      card(['I went up once.'], sig='', extra='Now she knows my face.', rot=2, y=330))
# ---------------- EP03 / EP04 yardımcıları ----------------
def nanny_shirt(x, y, s=1.0, **kw):
    """Hırkasız anlatıcı (EP04: hırkası kayboldu) — gri tişört."""
    return nanny(x, y, s, **kw).replace('#2f5d5a', '#5a5e68').replace('#1f403e', '#5a5e68')


def talk_lit(cx=540, cy=820):
    """monitor_big üstüne: kendi kendine yanan TALK düğmesi."""
    y0 = cy - 380
    return (f'<circle cx="{cx - 150}" cy="{y0 + 870}" r="120" fill="url(#redg)"/>'
            f'<circle cx="{cx - 150}" cy="{y0 + 870}" r="46" fill="#ff3b3b"/>'
            f'<text x="{cx - 150}" y="{y0 + 882}" text-anchor="middle" font-family="Bebas Neue" font-size="32" fill="#2a0808">TALK</text>')


def monitor_on_table(face_down=False):
    """Mutfak masasında monitör (yukarıdan yakın)."""
    if face_down:
        return ('<g transform="translate(470,1040) rotate(6)"><rect x="-90" y="-40" width="180" height="80" rx="20" fill="#d8d8d0"/>'
                '<rect x="-96" y="34" width="192" height="12" fill="#a8ffd0" opacity=".55"/><ellipse cx="0" cy="44" rx="160" ry="26" fill="url(#glow)"/></g>')
    return ('<g transform="translate(470,1010) rotate(-4)"><rect x="-55" y="-90" width="110" height="160" rx="16" fill="#d8d8d0"/>'
            '<rect x="-40" y="-76" width="80" height="70" rx="5" fill="#a8ffd0"/><circle cx="0" cy="40" r="11" fill="#9a9a92"/><circle cx="0" cy="-40" r="110" fill="url(#glow)"/></g>')


def cardigan_thing(x, y, s=1.0, sitting=False, g='#a8ffd0'):
    """Ekranda: benim teal hırkamı giymiş, tavana sığmayan uzun ince şey (arkadan, at kuyruğu)."""
    if sitting:
        legs = ('<path d="M-20 -60 L120 -90 L150 60 M10 -50 L140 -60 L180 70" stroke="#000" stroke-width="16" fill="none" stroke-linecap="round"/>')
        body = '<path d="M-60 -380 Q0 -400 50 -380 L40 -60 L-50 -60Z" fill="#2f5d5a"/><path d="M-60 -380 Q0 -400 50 -380 L40 -60 L-50 -60Z" fill="none" stroke="' + g + '" stroke-width="4" opacity=".8"/>'
        neck = '<path d="M-5 -390 Q0 -470 70 -500" stroke="#000" stroke-width="18" fill="none"/>'
        head = '<g transform="translate(86,-504) rotate(40)">'
    else:
        legs = '<path d="M-20 -260 V0 M20 -260 V0" stroke="#000" stroke-width="16"/>'
        body = '<path d="M-50 -560 Q0 -580 50 -560 L60 -250 L-60 -250Z" fill="#2f5d5a"/><path d="M-50 -560 Q0 -580 50 -560 L60 -250 L-60 -250Z" fill="none" stroke="' + g + '" stroke-width="4" opacity=".8"/>'
        neck = '<path d="M0 -570 Q0 -650 -60 -690" stroke="#000" stroke-width="18" fill="none"/>'
        head = '<g transform="translate(-74,-700) rotate(-40)">'
    arms = ('<path d="M-50 -540 Q-90 -400 -80 -230" stroke="#2f5d5a" stroke-width="22" fill="none" stroke-linecap="round"/>'
            '<path d="M-80 -230 l-12 40 M-80 -230 l2 44 M-80 -230 l14 38" stroke="#000" stroke-width="6" stroke-linecap="round"/>') if not sitting else \
           ('<path d="M-50 -360 Q-80 -200 -40 -110" stroke="#2f5d5a" stroke-width="22" fill="none" stroke-linecap="round"/>')
    head += ('<ellipse cx="0" cy="0" rx="38" ry="50" fill="#2a1a12"/><ellipse cx="0" cy="0" rx="38" ry="50" fill="none" stroke="' + g + '" stroke-width="3" opacity=".6"/>'
             '<path d="M30 -20 Q80 0 62 70 Q54 30 28 0Z" fill="#2a1a12"/></g>')
    return f'<g transform="translate({x},{y}) scale({s})">' + legs + body + arms + neck + head + '</g>'


def nv_door(open_=True, g='#5fd39a'):
    """Ekranda çocuk odası kapısı (sağda), aralık."""
    return (f'<rect x="440" y="250" width="140" height="380" fill="#041008" stroke="{g}" stroke-width="5" opacity=".9"/>'
            + (f'<path d="M440 250 L500 270 V610 L440 630Z" fill="{g}" opacity=".35"/>' if open_ else ''))


def footprints():
    """Merdivende yukarı çıkan, kimsenin bırakmadığı ayak izleri (soluk yeşil)."""
    out = ''
    for i in range(8):
        x = 500 + (40 if i % 2 else -40) - i * 2
        y = 1550 - i * 110
        sc = 1 - i * .07
        out += (f'<g transform="translate({x},{y}) scale({sc})" opacity="{.9 - i * .07:.2f}"><ellipse cx="0" cy="0" rx="22" ry="40" fill="#a8ffd0"/>'
                f'<ellipse cx="0" cy="-58" rx="18" ry="14" fill="#a8ffd0"/></g>')
    return out


# ---------------- EP03 ----------------
EP02_LAST = ('<rect width="1080" height="1920" fill="#120e0a"/><circle cx="540" cy="1100" r="600" fill="url(#redg)"/>' +
             '<g transform="translate(540,1700) scale(.8)">' + hush(0, 0, 1.0, bend=False) + '</g>' +
             card(['I went up once.'], sig='', extra='Now she knows my face.', rot=2, y=330))
write('ep03-s1.svg', EP02_LAST)  # hatırlatma: ep02 son karesi (Agnes'in kartı)
write('ep03-s2.svg', kitchen() + '<rect width="1080" height="1920" fill="#000" opacity=".35"/>' + monitor_on_table() +
      nanny(780, 1330, 1.15, monitor=False) +
      '<g font-family="Creepster" font-size="80" fill="#a8ffd0" opacity=".85"><text x="360" y="860">♪</text><text x="520" y="780">♫</text><text x="430" y="700">♪</text></g>'
      '<text x="540" y="560" text-anchor="middle" font-family="Bebas Neue" font-size="70" fill="#f4ff9a" opacity=".9">RULE 1: DO NOT GO UP</text>')
write('ep03-s3.svg', '<rect width="1080" height="1920" fill="#06050a"/>' + monitor_big(nv_nursery(hush_on=False)) + talk_lit())
write('ep03-s4.svg', '<rect width="1080" height="1920" fill="#06050a"/>' + monitor_big(nv_nursery(hush_on=True)) + talk_lit() +
      '<rect x="230" y="205" width="620" height="145" rx="20" fill="#06050a" opacity=".85"/><text x="540" y="262" text-anchor="middle" font-family="Bebas Neue" font-size="62" fill="#f4ff9a">"PIP IS CRYING, DEAR.</text><text x="540" y="330" text-anchor="middle" font-family="Bebas Neue" font-size="62" fill="#f4ff9a">COME UP."</text>')
write('ep03-s5.svg', kitchen() + '<rect width="1080" height="1920" fill="#000" opacity=".5"/>' +
      '<g transform="translate(820,520)"><circle r="90" fill="#e2d9c9"/><circle r="90" fill="none" stroke="#3a2a1e" stroke-width="10"/>'
      '<path d="M0 0 V-62 M0 0 L8 -14" stroke="#1a1010" stroke-width="8" stroke-linecap="round"/><circle r="8" fill="#1a1010"/></g>'
      + nanny(470, 1360, 1.35, monitor=False) +
      '<g transform="translate(470,1360) scale(1.35)"><path d="M-40 -298 Q0 -270 40 -298 L36 -270 Q0 -250 -36 -270Z" fill="#c9b8a6"/>'
      '<path d="M-60 -150 Q-60 -240 -40 -290 M60 -150 Q60 -240 40 -290" stroke="#2f5d5a" stroke-width="30" fill="none" stroke-linecap="round"/></g>'
      '<text x="540" y="340" text-anchor="middle" font-family="Bebas Neue" font-size="56" fill="#f4ff9a" opacity=".9">THE HALES WERE AT WORK.</text>')
STAIRS_UP = (stairs() + footprints() + '<rect x="440" y="180" width="200" height="300" fill="#a8ffd0" opacity=".12"/>'
             '<rect width="1080" height="1920" fill="#ff3b3b" opacity=".1"/>'
             '<text x="540" y="1000" text-anchor="middle" font-family="Creepster" font-size="88" fill="#ff3b3b" stroke="#000" stroke-width="3">"I\'M COMING UP."</text>')
write('ep03-s6.svg', STAIRS_UP)

# ---------------- EP04 ----------------
write('ep04-s1.svg', STAIRS_UP)  # hatırlatma: ep03 son karesi (yukarı çıkan ayak izleri)
write('ep04-s2.svg', kitchen() + '<rect width="1080" height="1920" fill="#000" opacity=".45"/>' + monitor_on_table() +
      nanny_shirt(540, 1360, 1.3, monitor=False) +
      '<text x="540" y="480" text-anchor="middle" font-family="Bebas Neue" font-size="58" fill="#f4ff9a" opacity=".9">I NEVER LEFT THE KITCHEN.</text>')
write('ep04-s3.svg', '<rect width="1080" height="1920" fill="#06050a"/>' +
      monitor_big(nv_nursery(hush_on=False) + nv_door() + cardigan_thing(470, 720, .82)))
write('ep04-s4.svg', '<rect width="1080" height="1920" fill="#06050a"/>' +
      monitor_big(nv_nursery(hush_on=False, rocking=True) + nv_door() + cardigan_thing(95, 700, .8, sitting=True) +
                  '<g font-family="Creepster" font-size="54" fill="#d9ffe9" opacity=".8"><text x="250" y="300">♪</text><text x="300" y="230">♫</text></g>'))
write('ep04-s5.svg', kitchen(dawn=True) + '<rect width="1080" height="1920" fill="#000" opacity=".3"/>' + monitor_on_table(face_down=True) +
      '<g transform="translate(560,1000)"><ellipse cx="0" cy="0" rx="70" ry="40" fill="#c9b8a6"/><rect x="-26" y="10" width="52" height="140" fill="#c9b8a6"/></g>'
      '<g font-family="Creepster" font-size="60" fill="#a8ffd0" opacity=".6"><text x="330" y="930">♪</text><text x="620" y="880">♫</text></g>'
      '<text x="540" y="560" text-anchor="middle" font-family="Bebas Neue" font-size="70" fill="#f4ff9a" opacity=".9">RULE 3: FACE DOWN</text>')
write('ep04-s6.svg', nursery_room(red=True) + '<rect width="1080" height="1920" fill="#a8b8d8" opacity=".06"/>' + mobile(720, 820) + crib(740, 1300, .75) +
      rocker(370, 1400, 1.15, cardigan=True) +
      '<path d="M300 1090 Q330 1060 360 1090 M380 1080 Q410 1050 440 1080" stroke="#f4ff9a" stroke-width="5" fill="none" opacity=".5"/>'
      '<rect x="0" y="0" width="120" height="1920" fill="#0a0810"/><rect x="960" y="0" width="120" height="1920" fill="#0a0810"/>')
print('ok34')
