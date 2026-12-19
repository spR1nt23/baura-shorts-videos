#!/usr/bin/env python3
"""The Baby Monitor — EP05..EP10 sahneleri (Pazar Full Story için tamamlama). gen.py bileşenlerini kullanır.
python3 gen_ep05_10.py  -> ep05-sK.svg ... ep10-sK.svg"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import (hale, hush, crib, mobile, rocker, nursery_room, kitchen, stairs, monitor_big,  # noqa: E402
                 nv_nursery, card, write, nanny_shirt, monitor_on_table, house_ext)
from gen_ep11_12 import EP10_LAST, NOTES_RED  # noqa: E402  (ep11-s1 ile aynı kare)

G = '#5fd39a'
NOTES_GREEN = ('<g font-family="Creepster" font-size="70" fill="#a8ffd0" opacity=".75">'
               '<text x="170" y="430">♪</text><text x="850" y="380">♫</text><text x="880" y="1160">♪</text></g>')


def caption(text, y=360, size=66, color='#f4ff9a', font='Bebas Neue'):
    return (f'<text x="540" y="{y}" text-anchor="middle" font-family="{font}" font-size="{size}" fill="{color}" '
            f'stroke="#000" stroke-width="2" opacity=".95">{text}</text>')


def hallway_closet():
    """Koridor dolabı: kapı açık, askılar, Agnes'in lila şalı."""
    return ('<rect width="1080" height="1920" fill="#17121c"/>'
            + ''.join(f'<rect x="{i * 120}" y="0" width="6" height="1300" fill="#211a28"/>' for i in range(10)) +
            '<rect x="0" y="1300" width="1080" height="620" fill="#100c12"/><path d="M0 1300 H1080" stroke="#2a2232" stroke-width="10"/>'
            '<rect x="250" y="420" width="580" height="880" fill="#08060a"/>'
            '<rect x="240" y="410" width="600" height="900" fill="none" stroke="#3a2a1e" stroke-width="20"/>'
            '<path d="M830 420 L1000 470 V1250 L830 1300Z" fill="#2b2018"/><circle cx="970" cy="860" r="10" fill="#b08a3a"/>'
            '<path d="M270 520 H810" stroke="#6a5a48" stroke-width="10"/>'
            + ''.join(f'<path d="M{x} 520 v26 l-70 50 h140 l-70 -50" stroke="#8a8070" stroke-width="5" fill="none"/>' for x in (340, 470, 720)) +
            '<path d="M340 596 L300 980 L380 980Z M720 596 L690 900 L760 900Z" fill="#1d1a22"/>'
            '<g transform="translate(470,596)"><path d="M-80 0 Q0 30 80 0 L120 520 Q60 470 0 560 Q-60 470 -120 520Z" fill="#8a6fb0"/>'
            '<path d="M-60 60 L-80 480 M-20 70 L-30 520 M20 70 L30 520 M60 60 L80 480" stroke="#6f5794" stroke-width="5"/>'
            + ''.join(f'<path d="M{-110 + i * 22} {500 + (i % 2) * 20} v40" stroke="#8a6fb0" stroke-width="4"/>' for i in range(11)) + '</g>'
            '<circle cx="470" cy="800" r="380" fill="url(#warm)" opacity=".55"/>')


def card_back():
    """Kartın arkası: Agnes'in telefon numarası."""
    return ('<rect width="1080" height="1920" fill="#120e0a"/><circle cx="540" cy="820" r="560" fill="url(#warm)"/>'
            '<g transform="translate(540,820) rotate(4)"><rect x="-400" y="-260" width="800" height="520" fill="#e8dcc0"/>'
            '<path d="M-400 0 H400" stroke="#c8b898" stroke-width="3"/>'
            '<text x="0" y="-130" text-anchor="middle" font-family="Special Elite" font-size="50" fill="#2a1a12">If you need me, call.</text>'
            '<text x="0" y="0" text-anchor="middle" font-family="Special Elite" font-size="82" fill="#8b1a1a">555-0130</text>'
            '<text x="300" y="180" text-anchor="end" font-family="Special Elite" font-size="44" fill="#4a2a3a">— Agnes</text></g>')


def wall_phone(x, y):
    return (f'<g transform="translate({x},{y})"><rect x="-90" y="-150" width="180" height="300" rx="20" fill="#2a2420"/>'
            '<circle cx="0" cy="20" r="62" fill="#3a3430"/><circle cx="0" cy="20" r="20" fill="#1a1410"/>'
            + ''.join(f'<circle cx="{44 * __import__("math").cos(a / 10 * 6.0)}" cy="{20 + 44 * __import__("math").sin(a / 10 * 6.0)}" r="8" fill="#5a5450"/>' for a in range(10)) +
            '<path d="M-110 -150 Q-150 -40 -110 60 H-80 Q-110 -40 -80 -150Z" fill="#2a2420"/>'
            '<path d="M-95 60 Q-160 200 -40 300" stroke="#2a2420" stroke-width="8" fill="none"/></g>')


def ringing(cx=470, cy=1000):
    return (f'<g stroke="#f4ff9a" stroke-width="8" fill="none" opacity=".85" stroke-linecap="round">'
            f'<path d="M{cx - 130} {cy - 120} q-40 60 0 120 M{cx - 175} {cy - 160} q-60 100 0 200"/>'
            f'<path d="M{cx + 130} {cy - 120} q40 60 0 120 M{cx + 175} {cy - 160} q60 100 0 200"/></g>'
            f'<circle cx="{cx}" cy="{cy - 40}" r="260" fill="url(#glow)"/>')


def doll(x, y, s=1.0):
    """Raftaki tozlu oyuncak bebek (kamera yerine)."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<path d="M-60 0 Q-70 -110 -40 -150 H40 Q70 -110 60 0Z" fill="#b8a090"/>'
            '<circle cx="0" cy="-200" r="56" fill="#d8ccbc"/>'
            '<path d="M-58 -210 Q-50 -270 0 -262 Q50 -270 58 -210 Q40 -240 0 -238 Q-40 -240 -58 -210Z" fill="#6a4a30"/>'
            '<circle cx="-20" cy="-200" r="9" fill="#1a1010"/><circle cx="20" cy="-200" r="9" fill="#1a1010"/>'
            '<path d="M-10 -172 Q0 -166 10 -172" stroke="#8b3a3a" stroke-width="4" fill="none"/>'
            '<path d="M-70 -150 Q0 -120 70 -150 L70 0 L-70 0Z" fill="#9a9a9a" opacity=".35"/></g>')


def shelf_scene(day=True):
    wall = nursery_room(dark=not day)
    light = ('<rect width="1080" height="1920" fill="#d8c8a0" opacity=".10"/><circle cx="540" cy="420" r="150" fill="#b8c4d8" opacity=".6"/>'
             '<path d="M420 560 L120 1300 H600 Z" fill="#f4ff9a" opacity=".06"/>') if day else ''
    return (wall + light +
            '<rect x="230" y="820" width="620" height="34" fill="#4a3424"/><path d="M260 854 l20 40 M820 854 l-20 40" stroke="#4a3424" stroke-width="14"/>'
            + doll(420, 820, .9) +
            '<rect x="600" y="760" width="70" height="60" fill="#7fa3c7" opacity=".7"/><rect x="690" y="740" width="60" height="80" fill="#c7a27a" opacity=".7"/>'
            '<rect x="560" y="790" width="30" height="30" fill="none" stroke="#ff3b3b" stroke-width="5" stroke-dasharray="8 6"/>')


def nv_top_view(me=True, look_up=True, hush_hand=False):
    """Ekranda: odanın TAVAN KÖŞESİNDEN görüntü — küçük ben yukarı bakıyorum."""
    out = (f'<rect width="600" height="760" fill="#06180f"/>'
           f'<path d="M0 0 L180 220 H600 V760 H0Z" fill="#082016"/><path d="M180 220 V760" stroke="{G}" stroke-width="4" opacity=".4"/>'
           f'<path d="M180 220 H600" stroke="{G}" stroke-width="4" opacity=".4"/>'
           f'<g transform="translate(420,600) scale(.5) rotate(-12)" opacity=".85">'
           + ''.join(f'<rect x="{-200 + i * 40}" y="-200" width="12" height="200" fill="#a8ffd0" opacity=".7"/>' for i in range(11)) +
           '<rect x="-220" y="-215" width="440" height="22" fill="#a8ffd0" opacity=".8"/><ellipse cx="0" cy="-60" rx="110" ry="34" fill="#5fd39a" opacity=".6"/></g>'
           '<g transform="translate(240,360) scale(.4)" opacity=".6"><rect x="-110" y="-160" width="220" height="30" fill="#5fd39a"/>'
           '<path d="M-100 -160 V-420 M100 -160 V-420" stroke="#5fd39a" stroke-width="20"/><path d="M-150 40 Q0 90 150 40" stroke="#5fd39a" stroke-width="18" fill="none"/></g>')
    if me:
        face = ('<circle cx="-14" cy="-10" r="7" fill="#05140d"/><circle cx="14" cy="-10" r="7" fill="#05140d"/>'
                '<ellipse cx="0" cy="22" rx="8" ry="10" fill="#05140d"/>') if look_up else ''
        out += ('<g transform="translate(300,470)"><ellipse cx="0" cy="120" rx="70" ry="30" fill="#000" opacity=".5"/>'
                '<path d="M-50 20 Q0 0 50 20 L40 120 H-40Z" fill="#3f8f68"/>'
                '<ellipse cx="0" cy="0" rx="42" ry="46" fill="#a8ffd0"/>' + face +
                '<path d="M30 -36 Q70 -20 60 30" stroke="#1f5a3e" stroke-width="16" fill="none"/></g>')
    out += (f'<path d="M0 0 L80 0 L0 80Z" fill="#000" opacity=".6"/>')
    if hush_hand:
        out += ('<path d="M600 40 Q420 160 360 380" stroke="#000" stroke-width="18" fill="none"/>'
                '<path d="M360 380 l-24 50 M360 380 l-2 56 M360 380 l20 48" stroke="#000" stroke-width="7" stroke-linecap="round"/>')
    return out


def nv_stairs_down():
    """Ekranda: merdivenden aşağı inen bakış (görüntü hareket ediyor)."""
    steps = ''.join(f'<rect x="{60 + i * 22}" y="{760 - (7 - i) * 0 - i * 0 + i * 70 - 300}" width="{480 - i * 44}" height="70" fill="{"#0b2a1c" if i % 2 else "#082016"}" stroke="{G}" stroke-width="2" opacity=".9"/>' for i in range(7))
    return ('<rect width="600" height="760" fill="#05140d"/>' + steps +
            f'<path d="M60 460 L250 120 M540 460 L350 120" stroke="{G}" stroke-width="6" opacity=".6"/>'
            '<rect x="250" y="80" width="100" height="40" fill="#f4ff9a" opacity=".25"/>'
            '<path d="M0 0 H600" stroke="#5fd39a" stroke-width="30" opacity=".2"/>'
            '<path d="M-20 300 Q80 340 60 520" stroke="#000" stroke-width="22" fill="none"/>'
            '<path d="M60 520 l-20 40 M60 520 l0 48 M60 520 l18 40" stroke="#000" stroke-width="7" stroke-linecap="round"/>')


def nv_kitchen_me(hand=False, near=1.0):
    """Ekranda: mutfakta masada oturan BEN, arkadan; isteğe bağlı uzun el omzuma uzanıyor."""
    out = (f'<rect width="600" height="760" fill="#06180f"/>'
           f'<rect x="330" y="160" width="200" height="220" fill="#0c3a24" stroke="{G}" stroke-width="5" opacity=".8"/>'
           f'<path d="M430 160 V380 M330 270 H530" stroke="{G}" stroke-width="5" opacity=".6"/>'
           f'<path d="M120 0 V200" stroke="{G}" stroke-width="3"/><path d="M80 200 H160 L145 230 H95Z" fill="{G}" opacity=".7"/>'
           '<circle cx="120" cy="260" r="160" fill="#a8ffd0" opacity=".08"/>'
           f'<rect x="40" y="560" width="520" height="24" fill="{G}" opacity=".6"/><path d="M70 584 V760 M530 584 V760" stroke="{G}" stroke-width="14" opacity=".6"/>'
           '<g transform="translate(300,560)"><path d="M-70 0 Q-80 -150 -50 -190 Q0 -205 50 -190 Q80 -150 70 0Z" fill="#2c4a3c"/>'
           '<ellipse cx="0" cy="-250" rx="52" ry="58" fill="#0b2a1c"/>'
           '<path d="M44 -280 Q100 -250 80 -170 Q70 -220 40 -250Z" fill="#0b2a1c"/>'
           f'<ellipse cx="0" cy="-250" rx="52" ry="58" fill="none" stroke="{G}" stroke-width="3" opacity=".6"/></g>')
    if hand:
        ex, ey = 300 - 120 * near, 380
        out += (f'<path d="M-40 -40 Q60 120 {ex} {ey - 30}" stroke="#000" stroke-width="20" fill="none" stroke-linecap="round"/>'
                f'<path d="M{ex} {ey - 30} l10 60 M{ex} {ey - 30} l34 50 M{ex} {ey - 30} l50 30 M{ex} {ey - 30} l-8 62" stroke="#000" stroke-width="8" stroke-linecap="round"/>')
    return out


def hand_over_shoulder():
    """Mutfak: arkası dönük oturan ben, omzumun üstünde duran uzun siyah parmaklar."""
    return (kitchen() + '<rect width="1080" height="1920" fill="#000" opacity=".5"/>' + monitor_on_table() +
            '<g transform="translate(560,1330) scale(1.3)"><rect x="-70" y="-120" width="140" height="120" fill="#3a3d45"/></g>'
            + nanny_shirt(560, 1330, 1.3, monitor=False, back=True) +
            '<path d="M1080 120 Q860 300 760 760" stroke="#000" stroke-width="30" fill="none" stroke-linecap="round"/>'
            '<path d="M760 760 l-40 90 M760 760 l-8 104 M760 760 l26 96 M760 760 l56 72" stroke="#000" stroke-width="12" stroke-linecap="round"/>'
            '<circle cx="760" cy="800" r="160" fill="url(#redg)" opacity=".5"/>')


def attic():
    beams = ''.join(f'<path d="M540 140 L{x} 1300" stroke="#2b2018" stroke-width="26"/>' for x in (-200, 160, 920, 1280))
    return ('<rect width="1080" height="1920" fill="#0e0b09"/>' + beams +
            '<path d="M0 1300 H1080 V1920 H0Z" fill="#17120d"/>'
            + ''.join(f'<path d="M0 {1300 + i * 90} H1080" stroke="#211a12" stroke-width="6"/>' for i in range(7)) +
            '<rect x="140" y="1050" width="300" height="250" fill="#3a2c1e"/><rect x="140" y="1050" width="300" height="40" fill="#4a3826"/>'
            '<rect x="700" y="980" width="260" height="320" fill="#2e2418"/>'
            '<path d="M80 700 Q120 760 100 860 M980 600 Q940 700 1000 760" stroke="#5a5048" stroke-width="2" opacity=".5" fill="none"/>'
            '<path d="M540 1220 L380 1700 H700Z" fill="#f4ff9a" opacity=".08"/>')


def photo_1961(back=False):
    if back:
        return ('<rect width="1080" height="1920" fill="#0e0b09"/><circle cx="540" cy="820" r="560" fill="url(#warm)" opacity=".7"/>'
                '<g transform="translate(540,820) rotate(-3)"><rect x="-380" y="-300" width="760" height="600" fill="#e6dcc4"/>'
                '<rect x="-380" y="-300" width="760" height="600" fill="none" stroke="#b8a888" stroke-width="10"/>'
                '<text x="0" y="-40" text-anchor="middle" font-family="Special Elite" font-size="72" fill="#2a1a12">Nanny H. &amp; Pip</text>'
                '<text x="0" y="90" text-anchor="middle" font-family="Special Elite" font-size="96" fill="#8b1a1a">1961</text></g>')
    s = '#a89070'
    return ('<rect width="1080" height="1920" fill="#0e0b09"/><circle cx="540" cy="820" r="560" fill="url(#warm)" opacity=".6"/>'
            '<g transform="translate(540,820) rotate(3)"><rect x="-400" y="-500" width="800" height="1000" fill="#efe6d2"/>'
            '<rect x="-350" y="-450" width="700" height="800" fill="#6a5640"/>'
            + ''.join(f'<circle cx="{-300 + (i % 4) * 190}" cy="{-400 + (i // 4) * 160}" r="8" fill="#7e6a52"/>' for i in range(20)) +
            '<circle cx="0" cy="-330" r="80" fill="#3e3226"/><circle cx="0" cy="-330" r="80" fill="none" stroke="#54442f" stroke-width="12"/>'
            # crib
            '<g transform="translate(170,300) scale(.55)">'
            + ''.join(f'<rect x="{-200 + i * 40}" y="-200" width="12" height="200" fill="{s}"/>' for i in range(11)) +
            f'<rect x="-220" y="-215" width="440" height="22" fill="{s}"/></g>'
            # young Mrs Hale (same bun, same thin face), holding Pip in blanket
            '<g transform="translate(-110,350) scale(1.05)">'
            '<path d="M-60 -250 Q0 -275 60 -250 L80 0 L-80 0Z" fill="#4a3a32"/>'
            '<rect x="-12" y="-275" width="24" height="26" fill="#b8a48a"/>'
            '<ellipse cx="0" cy="-322" rx="38" ry="50" fill="#b8a48a"/>'
            '<path d="M-40 -330 Q-38 -378 0 -376 Q38 -378 40 -330 Q30 -360 0 -358 Q-30 -360 -40 -330Z" fill="#3a2e24"/>'
            '<circle cx="0" cy="-385" r="22" fill="#3a2e24"/>'
            '<path d="M-22 -326 H-8 M8 -326 H22" stroke="#1a1010" stroke-width="5"/><path d="M-12 -298 H12" stroke="#4a2a2a" stroke-width="4"/>'
            '<ellipse cx="10" cy="-170" rx="80" ry="40" fill="#8a9aa4"/><circle cx="-50" cy="-188" r="26" fill="#b8a48a"/></g>'
            '<rect x="-350" y="-450" width="700" height="800" fill="#c8a870" opacity=".25"/>'
            '<text x="0" y="440" text-anchor="middle" font-family="Special Elite" font-size="50" fill="#4a3a2a">WREN HOUSE · NURSERY</text></g>')


def hale_kitchen_night(hum=False):
    return (kitchen() + '<rect width="1080" height="1920" fill="#000" opacity=".35"/>' + hale(380, 1300, 1.35, hum=hum) +
            nanny_shirt(800, 1330, 1.15, monitor=False))


def hush_shawl_screen():
    """Ekranda: sallanan sandalyenin yanında lila şallı, eğik boyunlu uzun biri (Agnes'in kaderi)."""
    return (nv_nursery(hush_on=False, rocking=True) +
            '<g transform="translate(230,760) scale(.85)"><g transform="scale(.9)">' + hush(0, 0, 1.0, bend=True) +
            '<path d="M-70 -590 Q0 -540 70 -590 L110 -360 L0 -400 L-110 -360Z" fill="#8a6fb0" opacity=".9"/></g></g>')


# ---------------- EP05 ----------------
EP04_LAST_NOTE = 'ep05-s1 = ep04-s6 kopyası (sandalyede hırkam)'
write('ep05-s1.svg', nursery_room(red=True) + '<rect width="1080" height="1920" fill="#a8b8d8" opacity=".06"/>' + mobile(720, 820) + crib(740, 1300, .75) +
      rocker(370, 1400, 1.15, cardigan=True) +
      '<path d="M300 1090 Q330 1060 360 1090 M380 1080 Q410 1050 440 1080" stroke="#f4ff9a" stroke-width="5" fill="none" opacity=".5"/>'
      '<rect x="0" y="0" width="120" height="1920" fill="#0a0810"/><rect x="960" y="0" width="120" height="1920" fill="#0a0810"/>')
write('ep05-s2.svg', house_ext().replace('fill="url(#bg)"', 'fill="#3a4658"').replace('<circle cx="840" cy="280" r="80" fill="#e8e3c8" opacity=".85"/><circle cx="866" cy="266" r="80" fill="#0d0a18"/>', '<circle cx="840" cy="300" r="70" fill="#e8e8d8" opacity=".6"/>') + '<rect width="1080" height="1920" fill="#c8d0e0" opacity=".08"/>')
write('ep05-s3.svg', hallway_closet() + nanny_shirt(860, 1560, 1.05, monitor=False))
write('ep05-s4.svg', card_back())
write('ep05-s5.svg', '<rect width="1080" height="1920" fill="#17121c"/><rect x="0" y="1300" width="1080" height="620" fill="#100c12"/>' +
      wall_phone(300, 760) + nanny_shirt(640, 1500, 1.25, monitor=False, arm_up=True) +
      '<g transform="translate(730,1110) rotate(-20)"><rect x="-26" y="-80" width="52" height="160" rx="20" fill="#2a2420"/></g>'
      '<g font-family="Bebas Neue" font-size="64" fill="#f4ff9a"><text x="200" y="460">BRRR…</text></g>')
EP05_LAST = (kitchen() + '<rect width="1080" height="1920" fill="#000" opacity=".4"/>' + monitor_on_table() + ringing() +
             '<text x="540" y="620" text-anchor="middle" font-family="Creepster" font-size="110" fill="#ff3b3b" stroke="#000" stroke-width="3">RING. RING.</text>')
write('ep05-s6.svg', EP05_LAST)

# ---------------- EP06 ----------------
write('ep06-s1.svg', EP05_LAST)  # hatırlatma: ep05 son karesi
write('ep06-s2.svg', '<rect width="1080" height="1920" fill="#06050a"/>' +
      monitor_big(nv_nursery(hush_on=False), ts='03:00', red=True) + NOTES_GREEN +
      caption('A LULLABY. FROM THE SPEAKER.', y=200, size=58))
write('ep06-s3.svg', shelf_scene(day=True) + nanny_shirt(820, 1600, 1.1, monitor=True, arm_up=True) +
      caption('NO CAMERA.', y=1080, size=110, color='#ff3b3b'))
write('ep06-s4.svg', '<rect width="1080" height="1920" fill="#06050a"/>' +
      monitor_big(nv_nursery(hush_on=False), ts='2:14 PM') + caption('STILL LIVE.', y=200, size=80))
write('ep06-s5.svg', '<rect width="1080" height="1920" fill="#06050a"/>' +
      monitor_big(nv_top_view(me=True, look_up=True), ts='2:14 PM') +
      caption('FROM THE CEILING CORNER', y=190, size=62))
EP06_LAST = (nursery_room(red=True) + crib(640, 1300, .7) +
             '<path d="M1080 0 H700 Q820 160 1080 420Z" fill="#000"/>'
             '<path d="M900 120 Q860 260 800 330" stroke="#000" stroke-width="30" fill="none"/>'
             '<g transform="translate(780,360) rotate(30)"><ellipse cx="0" cy="0" rx="62" ry="84" fill="#000"/>'
             '<path d="M-60 -10 Q-80 150 -50 260 M-36 20 Q-44 170 -24 290 M36 20 Q48 180 30 280 M60 -10 Q78 140 58 240" stroke="#000" stroke-width="12" fill="none"/>'
             '<circle cx="-22" cy="0" r="12" fill="#ff3b3b"/><circle cx="22" cy="0" r="12" fill="#ff3b3b"/><circle cx="0" cy="0" r="110" fill="url(#redg)"/>'
             '<path d="M-24 40 Q0 58 24 40" stroke="#ff3b3b" stroke-width="4" fill="none" opacity=".7"/></g>'
             '<path d="M760 420 Q700 560 640 640" stroke="#000" stroke-width="18" fill="none"/>'
             '<path d="M640 640 l-26 40 M640 640 l-6 50 M640 640 l16 44" stroke="#000" stroke-width="7" stroke-linecap="round"/>'
             + nanny_shirt(360, 1560, 1.1, monitor=True) +
             caption('WHERE SHE STANDS', y=1000, size=90, color='#ff3b3b', font='Creepster'))
write('ep06-s6.svg', EP06_LAST)

# ---------------- EP07 ----------------
write('ep07-s1.svg', EP06_LAST)  # hatırlatma
write('ep07-s2.svg', '<rect width="1080" height="1920" fill="#06050a"/>' +
      monitor_big(nv_top_view(me=False), ts='02:59') + caption('HER EYES.', y=200, size=90, color='#ff3b3b'))
write('ep07-s3.svg', '<rect width="1080" height="1920" fill="#06050a"/>' +
      monitor_big(nv_stairs_down(), ts='03:00', label='CAM 1 · ???') + NOTES_GREEN)
write('ep07-s4.svg', '<rect width="1080" height="1920" fill="#06050a"/>' +
      monitor_big(nv_kitchen_me(), ts='03:01', label='CAM 1 · KITCHEN') + caption('THAT WAS ME. FROM BEHIND.', y=200, size=60))
write('ep07-s5.svg', kitchen() + '<rect width="1080" height="1920" fill="#000" opacity=".5"/>' +
      nanny_shirt(560, 1330, 1.3, monitor=True) +
      '<circle cx="540" cy="800" r="420" fill="url(#redg)" opacity=".35"/>'
      + caption('DON\'T TURN AROUND.', y=500, size=80, color='#ff3b3b'))
EP07_LAST = ('<rect width="1080" height="1920" fill="#06050a"/>' +
             monitor_big(nv_kitchen_me(hand=True), ts='03:02', label='CAM 1 · KITCHEN', red=True))
write('ep07-s6.svg', EP07_LAST)

# ---------------- EP08 ----------------
write('ep08-s1.svg', EP07_LAST)  # hatırlatma
write('ep08-s2.svg', hand_over_shoulder())
write('ep08-s3.svg', hand_over_shoulder() + NOTES_RED +
      '<g transform="translate(560,1330) scale(1.3)"><circle cx="-50" cy="-320" r="16" fill="#c9b8a6"/></g>'
      + caption('SO CLOSE I FELT HER BREATH.', y=240, size=58))
write('ep08-s4.svg', kitchen(dawn=True) + '<rect width="1080" height="1920" fill="#8a9ac0" opacity=".08"/>' +
      monitor_on_table() + nanny_shirt(560, 1330, 1.3, monitor=False, back=True) + caption('5:58 AM', y=480, size=90))
EP08_LAST = (kitchen(dawn=True) + hale(420, 1300, 1.4, hum=True) +
             '<g transform="translate(560,1060)"><rect x="-40" y="-60" width="80" height="90" rx="10" fill="#e2d9c9"/>'
             '<path d="M40 -40 q30 0 30 25 q0 25 -30 25" stroke="#e2d9c9" stroke-width="10" fill="none"/>'
             '<path d="M-16 -80 q-10 -30 6 -60 M10 -80 q-10 -30 6 -60" stroke="#d8d0c0" stroke-width="5" fill="none" opacity=".6"/></g>'
             + nanny_shirt(860, 1340, 1.05, monitor=False) +
             '<g font-family="Creepster" font-size="80" fill="#ff3b3b" opacity=".9"><text x="230" y="760">♪</text><text x="560" y="700">♫</text><text x="380" y="640">♪</text></g>')
write('ep08-s5.svg', kitchen(dawn=True) + hale(420, 1300, 1.4) + nanny_shirt(800, 1340, 1.1, monitor=False) +
      caption('"QUIET NIGHT?"', y=1500, size=80))
write('ep08-s6.svg', EP08_LAST)

# ---------------- EP09 ----------------
write('ep09-s1.svg', EP08_LAST)  # hatırlatma
write('ep09-s2.svg', stairs().replace('#a8ffd0', '#f4ff9a') + '<rect x="440" y="180" width="200" height="300" fill="#f4ff9a" opacity=".1"/>' +
      nanny_shirt(560, 1500, 1.2, monitor=False, back=True, arm_up=True) + caption('THE ATTIC.', y=700, size=96))
write('ep09-s3.svg', attic() + nanny_shirt(560, 1720, 1.15, monitor=False) +
      '<g transform="translate(290,1050) rotate(-8)"><rect x="-70" y="-50" width="140" height="100" fill="#efe6d2"/><rect x="-56" y="-38" width="112" height="72" fill="#6a5640"/></g>'
      '<circle cx="290" cy="1040" r="160" fill="url(#warm)"/>')
write('ep09-s4.svg', photo_1961())
write('ep09-s5.svg', photo_1961(back=True))
EP09_LAST = (photo_1961() + '<g transform="translate(540,820) rotate(3)">'
             '<circle cx="-110" cy="12" r="150" fill="none" stroke="#ff3b3b" stroke-width="10"/></g>'
             '<rect width="1080" height="1920" fill="#ff3b3b" opacity=".1"/>' +
             caption('MRS. HALE.', y=270, size=110, color='#ff3b3b', font='Creepster'))
write('ep09-s6.svg', EP09_LAST)

# ---------------- EP10 ----------------
write('ep10-s1.svg', EP09_LAST)  # hatırlatma
write('ep10-s2.svg', hale_kitchen_night() + caption('9:00 PM. SHE DIDN\'T LEAVE.', y=420, size=64) +
      caption('"YOU FOUND THE PHOTO."', y=1560, size=74))
write('ep10-s3.svg', '<rect width="1080" height="1920" fill="#06050a"/>' + monitor_big(hush_shawl_screen(), ts='03:00') +
      caption('AGNES WENT UP.', y=200, size=80, color='#ff3b3b'))
write('ep10-s4.svg', hale_kitchen_night() + '<rect width="1080" height="1920" fill="#ff3b3b" opacity=".08"/>' +
      caption('"A NANNY WHO GOES UP', y=1530, size=66) + caption('BECOMES HERS."', y=1610, size=66))
write('ep10-s5.svg', kitchen() + '<rect width="1080" height="1920" fill="#000" opacity=".5"/>' + monitor_on_table() +
      nanny_shirt(560, 1330, 1.3, monitor=False) + NOTES_GREEN + caption('3:00 AM', y=480, size=96))
write('ep10-s6.svg', EP10_LAST)
print('ok0510')
