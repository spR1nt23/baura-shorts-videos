#!/usr/bin/env python3
"""The Baby Monitor — EP11 + EP12 (final) sahneleri. gen.py bileşenlerini kullanır.
python3 gen_ep11_12.py  -> ep11-sK.svg, ep12-sK.svg"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import (nanny, hush, crib, mobile, rocker, nursery_room, kitchen, stairs, monitor_big,  # noqa: E402
                 nv_nursery, card, write, nanny_shirt, monitor_on_table, cardigan_thing)

NOTES_RED = ('<g font-family="Creepster" font-size="90" fill="#ff3b3b" opacity=".85">'
             '<text x="150" y="420">♪</text><text x="860" y="360">♫</text><text x="900" y="1180">♪</text><text x="120" y="1240">♫</text></g>')


def held_pip(x, y, s=1.0):
    """Anlatıcının kucağında Pip (açık mavi battaniye)."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<ellipse cx="0" cy="-190" rx="80" ry="46" fill="#7fa3c7"/>'
            '<circle cx="-56" cy="-214" r="30" fill="#c9b8a6"/>'
            '<path d="M-68 -216 Q-63 -211 -58 -216 M-50 -216 Q-45 -211 -40 -216" stroke="#3a2a2a" stroke-width="3" fill="none"/>'
            '<path d="M-60 -200 Q0 -150 60 -200" stroke="#5a5e68" stroke-width="30" fill="none" stroke-linecap="round"/></g>')


def ceiling_hush(x=430, y=40, s=1.05, reach=False, op=1.0):
    """Tavandan baş aşağı açılan Hush."""
    return (f'<ellipse cx="{x + 60}" cy="{y - 10}" rx="260" ry="60" fill="#000"/>'
            f'<g opacity="{op}" transform="translate({x},{y}) scale({s},{-s})">' + hush(0, 0, 1.0, bend=True, reach=reach) + '</g>')


def pip_face(eyes_open=True, hum=True):
    """Pip yakın çekim: açık gözler, mırıldanan ağız."""
    eyes = ('<ellipse cx="-90" cy="-30" rx="34" ry="40" fill="#0a0a0a"/><ellipse cx="90" cy="-30" rx="34" ry="40" fill="#0a0a0a"/>'
            '<circle cx="-80" cy="-42" r="9" fill="#a8ffd0"/><circle cx="100" cy="-42" r="9" fill="#a8ffd0"/>') if eyes_open else \
           '<path d="M-124 -30 Q-90 -6 -56 -30 M56 -30 Q90 -6 124 -30" stroke="#3a2a2a" stroke-width="8" fill="none"/>'
    mouth = '<ellipse cx="0" cy="90" rx="22" ry="26" fill="#2a0e0e"/>' if hum else '<path d="M-24 90 Q0 104 24 90" stroke="#5a3a30" stroke-width="6" fill="none"/>'
    return ('<rect width="1080" height="1920" fill="#0d0a16"/><circle cx="540" cy="820" r="640" fill="url(#redg)"/>'
            '<g transform="translate(540,820)">'
            '<path d="M-420 220 Q-300 120 0 140 Q300 120 420 220 L460 620 L-460 620Z" fill="#7fa3c7"/>'
            '<path d="M-300 260 Q0 220 300 260" stroke="#6a8db0" stroke-width="10" fill="none"/>'
            '<circle cx="0" cy="0" r="250" fill="#c9b8a6"/>'
            '<path d="M-150 -200 Q-60 -260 0 -220 Q40 -250 90 -230" stroke="#c7a27a" stroke-width="14" fill="none"/>'
            + eyes + mouth +
            '<circle cx="-160" cy="50" r="40" fill="#e0a8a0" opacity=".35"/><circle cx="160" cy="50" r="40" fill="#e0a8a0" opacity=".35"/></g>'
            + ''.join(f'<rect x="{80 + i * 140}" y="0" width="26" height="1920" fill="#e2d9c9" opacity=".9"/>' for i in range(7))
            + NOTES_RED)


def new_nanny(x, y, s=1.0, **kw):
    """Yeni dadı: pas rengi kazak, kısa siyah saç (anlatıcıdan ayrılsın)."""
    return (nanny(x, y, s, **kw).replace('#2f5d5a', '#8a4a2a').replace('#1f403e', '#6a3a20').replace('#2a1a12', '#0e0e12')
            .replace('M40 -350 Q90 -330 70 -260 Q62 -300 38 -330Z', 'M40 -350 Q60 -330 50 -300Z'))


def tall_me(x, y, s=1.0, g='#a8ffd0', pip=True):
    """Final: anlatıcı (gri tişört, at kuyruğu) artık tavana sığmayan uzun şey; sandalyede Pip'i sallar."""
    t = cardigan_thing(x, y, s, sitting=True, g=g).replace('#2f5d5a', '#5a5e68')
    if pip:
        t += (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="-10" cy="-170" rx="70" ry="34" fill="#7fa3c7" opacity=".9"/>'
              '<circle cx="-62" cy="-186" r="24" fill="#c9b8a6"/></g>')
    return t


def face_in_screen():
    """Ekrana bakan uzun anlatıcı yüzü (gece görüşü, 600x760 ekran koordinatı)."""
    g = '#a8ffd0'
    return ('<g transform="translate(300,400) rotate(-18)">'
            '<path d="M-150 -40 Q-200 260 -120 520" stroke="#2a1a12" stroke-width="70" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="0" cy="0" rx="170" ry="230" fill="#000"/>'
            f'<ellipse cx="0" cy="0" rx="170" ry="230" fill="none" stroke="{g}" stroke-width="5" opacity=".7"/>'
            '<path d="M-172 -20 Q-170 -250 0 -238 Q170 -250 172 -20 Q130 -170 0 -170 Q-130 -170 -172 -20Z" fill="#2a1a12"/>'
            '<circle cx="-62" cy="10" r="20" fill="#ff3b3b"/><circle cx="62" cy="10" r="20" fill="#ff3b3b"/>'
            '<circle cx="-62" cy="10" r="70" fill="url(#redg)"/><circle cx="62" cy="10" r="70" fill="url(#redg)"/>'
            '<path d="M-50 110 Q0 140 50 110" stroke="#ff3b3b" stroke-width="5" fill="none" opacity=".8"/></g>'
            '<path d="M0 0 H600" stroke="#5fd39a" stroke-width="40" opacity=".25"/>')


# ---------------- EP11 ----------------
# s1: hatırlatma — ep10 son karesi: ekranda beşik başı boş, mırıltı arkamda
EP10_LAST = ('<rect width="1080" height="1920" fill="#06050a"/>' + monitor_big(nv_nursery(hush_on=False), red=True) + NOTES_RED +
             '<text x="540" y="200" text-anchor="middle" font-family="Creepster" font-size="84" fill="#ff3b3b" stroke="#000" stroke-width="3">RIGHT BEHIND ME</text>')
write('ep11-s1.svg', EP10_LAST)
write('ep11-s2.svg', stairs() + '<rect x="440" y="180" width="200" height="300" fill="#a8ffd0" opacity=".14"/>' +
      nanny_shirt(560, 1500, 1.2, monitor=False, back=True, arm_up=True) +
      '<path d="M380 1300 l-80 30 M380 1360 l-90 10 M740 1300 l80 30" stroke="#f4ff9a" stroke-width="6" opacity=".6"/>'
      '<text x="540" y="640" text-anchor="middle" font-family="Bebas Neue" font-size="72" fill="#ff3b3b">I BROKE RULE ONE.</text>')
write('ep11-s3.svg', nursery_room(red=True) + mobile(760, 760) + crib(620, 1300, .8) + ceiling_hush(360, 30, 1.0) +
      nanny_shirt(220, 1520, .9, monitor=False))
TORN = (nursery_room() + '<rect width="1080" height="1920" fill="#000" opacity=".25"/>'
        '<path d="M150 480 L260 450 L330 500 L450 440 L560 490 L700 450 L860 500 L930 470 L950 1080 L820 1110 L700 1060 L560 1120 L420 1070 L300 1120 L170 1080Z" fill="#d6ccb4"/>'
        '<path d="M150 480 L260 450 L330 500 L450 440 L560 490 L700 450 L860 500 L930 470" stroke="#3a3358" stroke-width="14" fill="none"/>'
        '<g font-family="Special Elite" fill="#6a1a1a" text-anchor="middle">'
        '<text x="545" y="640" font-size="56">She can\'t take</text><text x="545" y="730" font-size="56">a nanny who is</text>'
        '<text x="545" y="840" font-size="84">HOLDING HIM.</text><text x="760" y="980" font-size="44" fill="#4a2a3a">— A.</text></g>'
        '<circle cx="540" cy="760" r="520" fill="url(#warm)" opacity=".5"/>')
write('ep11-s4.svg', TORN)
write('ep11-s5.svg', nursery_room(red=True) + mobile(820, 700) + ceiling_hush(330, 20, 1.0, reach=True) +
      nanny_shirt(560, 1520, 1.25, monitor=False) + held_pip(560, 1520, 1.25) +
      '<g font-family="Creepster" font-size="64" fill="#a8ffd0" opacity=".6"><text x="800" y="1040">♪</text><text x="860" y="940">♫</text></g>')
write('ep11-s6.svg', nursery_room() + '<circle cx="540" cy="420" r="150" fill="#8a9ac0" opacity=".55"/><circle cx="540" cy="420" r="420" fill="url(#glow)" opacity=".4"/>'
      '<rect width="1080" height="1920" fill="#a8b8d8" opacity=".08"/>' + ceiling_hush(380, 10, .7, op=.25) +
      nanny_shirt(540, 1520, 1.25, monitor=False) + held_pip(540, 1520, 1.25) +
      '<text x="540" y="760" text-anchor="middle" font-family="Bebas Neue" font-size="66" fill="#f4ff9a" opacity=".9">6:00 AM</text>')
EP11_LAST = pip_face(eyes_open=True, hum=True)
write('ep11-s7.svg', EP11_LAST)

# ---------------- EP12 (FINAL) ----------------
write('ep12-s1.svg', EP11_LAST)  # hatırlatma: ep11 son karesi (Pip mırıldanıyor)
write('ep12-s2.svg', kitchen(dawn=True) + '<rect width="1080" height="1920" fill="#000" opacity=".2"/>'
      '<path d="M120 900 h60 M230 900 h60" stroke="#3a2a1e" stroke-width="8"/>'
      + nanny_shirt(700, 1500, 1.2, monitor=False) + held_pip(700, 1500, 1.2) +
      '<text x="540" y="560" text-anchor="middle" font-family="Bebas Neue" font-size="78" fill="#f4ff9a">THE HALES WERE GONE.</text>')
write('ep12-s3.svg', '<rect width="1080" height="1920" fill="#120e0a"/><circle cx="540" cy="800" r="560" fill="url(#warm)"/>' +
      card(['4. She doesn\'t want the baby.', '   She wants a NANNY.', '   Someone always has', '   to rock him.'], sig='— Agnes', y=440))
write('ep12-s4.svg', '<rect width="1080" height="1920" fill="#0e0c0a"/><circle cx="540" cy="820" r="600" fill="url(#warm)" opacity=".7"/>'
      '<g transform="translate(540,820) rotate(-4)"><rect x="-420" y="-520" width="840" height="1040" fill="#e6e0cc"/>'
      '<text x="0" y="-430" text-anchor="middle" font-family="Bebas Neue" font-size="72" fill="#2a2620" letter-spacing="8">CLASSIFIEDS</text>'
      '<path d="M-380 -400 H380" stroke="#2a2620" stroke-width="6"/>'
      + ''.join(f'<rect x="{-380 + (i % 2) * 400}" y="{-370 + (i // 2) * 60}" width="{340 - (i * 37) % 90}" height="18" fill="#b8b09a"/>' for i in range(4)) +
      '<rect x="-360" y="-210" width="720" height="560" fill="none" stroke="#8b1a1a" stroke-width="10"/>'
      '<text x="0" y="-110" text-anchor="middle" font-family="Bebas Neue" font-size="96" fill="#1a1610">NIGHT NANNY WANTED</text>'
      '<text x="0" y="-10" text-anchor="middle" font-family="Special Elite" font-size="48" fill="#2a2620">Wren House, Alder Lane</text>'
      '<text x="0" y="70" text-anchor="middle" font-family="Special Elite" font-size="48" fill="#2a2620">9 PM – 6 AM. Quiet baby.</text>'
      '<text x="0" y="190" text-anchor="middle" font-family="Special Elite" font-size="52" fill="#8b1a1a">Just watch the screen.</text>'
      + ''.join(f'<rect x="-380" y="{390 + i * 40}" width="{760 - i * 120}" height="16" fill="#b8b09a"/>' for i in range(3)) + '</g>')
write('ep12-s5.svg', kitchen() + '<rect width="1080" height="1920" fill="#000" opacity=".4"/>' +
      new_nanny(540, 1480, 1.3, monitor=True) +
      '<g font-family="Creepster" font-size="70" fill="#a8ffd0" opacity=".8"><text x="300" y="760">♪</text><text x="760" y="700">♫</text></g>'
      '<text x="540" y="460" text-anchor="middle" font-family="Bebas Neue" font-size="64" fill="#f4ff9a" opacity=".9">A NEW NANNY. 3:00 AM.</text>')
write('ep12-s6.svg', nursery_room(red=True) + mobile(820, 760) + crib(820, 1340, .55, pip=False) +
      '<rect x="0" y="0" width="1080" height="330" fill="#0a0810"/><path d="M0 330 H1080" stroke="#2a2340" stroke-width="14"/>' +
      rocker(430, 1380, 1.2, motion=True) + tall_me(430, 1292, 1.74, g='#2a2340') +
      '<g font-family="Creepster" font-size="70" fill="#a8ffd0" opacity=".7"><text x="720" y="560">♪</text><text x="800" y="470">♫</text></g>')
write('ep12-s7.svg', '<rect width="1080" height="1920" fill="#06050a"/>' + monitor_big(face_in_screen(), red=True) +
      '<text x="540" y="200" text-anchor="middle" font-family="Creepster" font-size="80" fill="#ff3b3b" stroke="#000" stroke-width="3">STRAIGHT INTO IT</text>')
print('ok1112')
