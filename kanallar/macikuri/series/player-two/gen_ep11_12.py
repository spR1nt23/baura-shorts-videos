#!/usr/bin/env python3
"""Player Two — Part 11 + Part 12 (FİNAL) sahneleri ve spec'leri. python3 gen_ep11_12.py"""
import json, os
from gen import *

BLACK = '<rect width="1080" height="1920" fill="#050406"/>'
RED = '<rect width="1080" height="1920" fill="#ff3b3b" opacity=".08"/>'
BLUE, GREEN, CRIMSON = '#3b6fd1', '#4fd67a', '#ff3b3b'


def theo(x, y, s=1.0, kneel_hug=False, ctrl=False, smile=False):
    """Theo: 12 yaş, kırmızı-lacivert çizgili kazak, dağınık kahve saç, solgun."""
    stripes = ''.join(f'<rect x="-60" y="{-200 + i * 32}" width="120" height="16" fill="#23305a"/>' for i in range(4))
    mouth = '<path d="M-14 -262 Q0 -250 14 -262" stroke="#5a3a30" stroke-width="4" fill="none"/>' if smile else '<path d="M-9 -258 H9" stroke="#5a3a30" stroke-width="4"/>'
    c = '<rect x="-46" y="-148" width="92" height="40" rx="16" fill="#3b6fd1"/><circle cx="-22" cy="-128" r="8" fill="#15151a"/><circle cx="24" cy="-128" r="7" fill="#15151a"/>' if ctrl else ''
    arms = ('<path d="M-52 -190 Q-84 -140 -40 -126 M52 -190 Q84 -140 40 -126" stroke="#a8322d" stroke-width="26" fill="none" stroke-linecap="round"/>' if ctrl else
            '<path d="M-54 -190 L-70 -96 M54 -190 L70 -96" stroke="#a8322d" stroke-width="26" stroke-linecap="round"/><circle cx="-71" cy="-80" r="13" fill="#d6cdc2"/><circle cx="71" cy="-80" r="13" fill="#d6cdc2"/>')
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-38" y="-84" width="30" height="84" fill="#3a3a44"/><rect x="8" y="-84" width="30" height="84" fill="#3a3a44"/>'
            '<rect x="-46" y="-8" width="40" height="14" rx="7" fill="#d8d0b8"/><rect x="6" y="-8" width="40" height="14" rx="7" fill="#d8d0b8"/>'
            '<path d="M-54 -214 Q0 -232 54 -214 L60 -76 L-60 -76Z" fill="#a8322d"/>' + stripes + arms + c +
            '<rect x="-10" y="-236" width="20" height="22" fill="#d6cdc2"/><ellipse cx="0" cy="-282" rx="42" ry="48" fill="#d6cdc2"/>'
            '<path d="M-46 -284 L-54 -318 L-38 -314 L-40 -344 L-18 -330 L-4 -352 L10 -332 L34 -344 L34 -318 L54 -316 L46 -284 Q36 -310 14 -308 Q-14 -300 -30 -310Z" fill="#5a3a22"/>'
            '<circle cx="-16" cy="-284" r="6" fill="#141010"/><circle cx="16" cy="-284" r="6" fill="#141010"/>'
            '<path d="M-26 -270 h18 M8 -270 h18" stroke="#8a7a8a" stroke-width="3" opacity=".7"/>' + mouth + '</g>')


def zoom(inner, cx, cy, k):
    """Piksel haritaya yakınlaş: (cx,cy) ekran ortasına gelir."""
    return f'<rect width="600" height="450" fill="#0a0c24"/><g transform="translate(300,225) scale({k}) translate({-cx},{-cy})">{inner}</g>'


def hud(l, r):
    return (f'<text x="34" y="50" font-family="Bebas Neue" font-size="34" fill="#7fb0ff">{l}</text>'
            f'<text x="566" y="50" text-anchor="end" font-family="Bebas Neue" font-size="34" fill="#ff7a7a">{r}</text>')


def upstairs_hall(open_door=False):
    """Gerçek üst kat koridoru: yırtık duvar kâğıdı, altında Theo'nun kapısı."""
    o = ('<rect width="1080" height="1920" fill="#1a1c2c"/>'
         + ''.join(f'<path d="M{x} 160 V1320" stroke="#232640" stroke-width="26"/>' for x in range(30, 1080, 80)) +
         '<rect width="1080" height="160" fill="#0b0c14"/><rect y="1320" width="1080" height="600" fill="#241812"/><rect y="1296" width="1080" height="28" fill="#33241a"/>'
         '<path d="M300 420 L380 470 L420 380 L520 430 L610 370 L690 440 L800 400 L770 620 L810 800 L770 1000 L800 1296 H290 L320 1010 L280 800 L320 620Z" fill="#0c0a10"/>'
         '<path d="M300 420 L250 520 L320 620Z M800 400 L850 520 L770 620Z M280 800 L226 900 L320 1010Z M810 800 L860 900 L770 1000Z" fill="#c8bfa8" opacity=".45"/>')
    if open_door:
        o += ('<rect x="370" y="520" width="340" height="776" fill="#0d2a1c"/><rect x="370" y="520" width="340" height="776" fill="url(#glow)"/>'
              '<rect x="420" y="640" width="110" height="140" fill="#23305a"/><rect x="560" y="620" width="100" height="120" fill="#7a5a2a"/>'
              '<path d="M370 520 L250 570 V1330 L370 1296Z" fill="#5a3f28"/><circle cx="276" cy="940" r="11" fill="#c8a850"/>'
              '<path d="M370 1296 H710 L860 1600 H220Z" fill="#a8ffd0" opacity=".12"/>')
    else:
        o += ('<rect x="370" y="520" width="340" height="776" fill="#5a3f28"/><rect x="410" y="570" width="260" height="280" fill="#4a3320"/><rect x="410" y="900" width="260" height="340" fill="#4a3320"/>'
              '<circle cx="674" cy="920" r="16" fill="#c8a850"/><path d="M370 1292 H710" stroke="#a8ffd0" stroke-width="12"/><ellipse cx="540" cy="1330" rx="300" ry="60" fill="url(#glow)"/>')
    return o + '<rect x="350" y="500" width="380" height="796" fill="none" stroke="#33241a" stroke-width="22"/>'


def knock(x, y):
    return ''.join(f'<path d="M{x - r * .7} {y - r} A{r} {r} 0 0 0 {x - r * .7} {y + r} M{x + r * .7} {y - r} A{r} {r} 0 0 1 {x + r * .7} {y + r}" stroke="#f4ff9a" stroke-width="9" fill="none" opacity="{op}" stroke-linecap="round"/>'
                   for r, op in ((70, .95), (110, .65), (150, .35)))


def scare(mouth=False, fingers=True):
    """İlk kare (hook_svg): kameraya yapışmış Player Two yüzü."""
    f = ''
    if fingers:
        for sx in (-1, 1):
            for i, dy in enumerate((0, 70, 140, 210)):
                f += f'<path d="M{540 + sx * 560} {760 + dy * 1.6} Q{540 + sx * 420} {700 + dy * 1.5} {540 + sx * (300 - i * 14)} {800 + dy * 1.1}" stroke="#000" stroke-width="44" fill="none" stroke-linecap="round"/>'
    m = ('<path d="M-30 34 Q0 22 30 34 Q26 82 0 84 Q-26 82 -30 34Z" fill="#3a0206"/><path d="M-26 38 l7 14 l7 -16 l8 18 l8 -18 l8 18 l8 -18 l6 14" stroke="#e8e0d0" stroke-width="3" fill="none"/>' if mouth else '')
    return svg('<rect width="1080" height="1920" fill="#5a0c10"/><circle cx="540" cy="860" r="900" fill="url(#redg)"/>'
               + player_two(540, 860, 5.2, face_only=True)
               + f'<g transform="translate(540,860) scale(5.2)">{m}<circle cx="-24" cy="-6" r="5" fill="#fff" opacity=".9"/><circle cx="24" cy="-6" r="5" fill="#fff" opacity=".9"/></g>' + f)


def room_game(theo_x=300, extra=''):
    """Theo'nun piksel odası, yakın."""
    return ('<rect width="600" height="450" fill="#122a20"/><rect y="350" width="600" height="100" fill="#3a2a1a"/>'
            '<rect x="50" y="110" width="80" height="100" fill="#23305a"/><rect x="160" y="100" width="70" height="90" fill="#a8322d"/>'
            '<rect x="400" y="290" width="160" height="60" fill="#5a4a6a"/><rect x="400" y="260" width="40" height="40" fill="#d9c9a0"/>'
            + sprite(theo_x, 370, GREEN, tag='THEO', px=30) + extra)


def ep11():
    S = {'hook': scare()}
    # s1 = Part 10 sonu: Nell kırmızı kumandayı kucağıma koyar, TV'de Theo
    S['s1'] = svg(BLACK + crt(540, 640, room_game(), 1.15) +
                  '<path d="M120 1920 Q160 1330 420 1300 H660 Q920 1330 960 1920Z" fill="#2a3040"/>'
                  '<path d="M540 1330 V1920" stroke="#1a2030" stroke-width="12"/>' +
                  controller(540, 1190, 1.5, '#c22a2a', light=True, cord=False) +
                  '<path d="M1080 1000 L790 1130 L830 1250 L1080 1200Z" fill="#6a1f24"/><path d="M806 1130 Q700 1110 660 1170 Q650 1210 700 1206 Q760 1250 830 1244Z" fill="#ddd6cc"/>'
                  '<path d="M815 1120 L850 1240" stroke="#e4e0d8" stroke-width="14"/>')
    # s2 kartuşun altındaki satır
    S['s2'] = svg('<rect width="1080" height="1920" fill="#0c0a0a"/><circle cx="540" cy="800" r="640" fill="url(#warm)" opacity=".6"/>'
                  '<g transform="rotate(-4 540 800)"><rect x="190" y="420" width="700" height="740" rx="30" fill="#3a3a3c"/><rect x="190" y="420" width="700" height="740" rx="30" fill="none" stroke="#1a1a1c" stroke-width="12"/>'
                  '<rect x="290" y="1080" width="500" height="80" fill="#1a1a1c"/>' + ''.join(f'<rect x="{310 + i * 48}" y="1092" width="26" height="68" fill="#c8a850"/>' for i in range(10)) +
                  '<rect x="240" y="480" width="600" height="540" fill="#4a4a4d"/>'
                  '<circle cx="222" cy="452" r="12" fill="#8a8a8c"/><circle cx="858" cy="452" r="12" fill="#8a8a8c"/>'
                  + ''.join(f'<text x="540" y="{y}" text-anchor="middle" font-family="Special Elite" font-size="{fs}" fill="{c}">{t}</text>' for y, t, c, fs in
                            [(590, "He can't take", '#e8dfc8', 66), (690, 'a player who', '#e8dfc8', 66), (790, 'is still', '#e8dfc8', 66), (900, 'PLAYING.', '#ff6a5a', 96)]) +
                  '<path d="M350 925 H730" stroke="#ff6a5a" stroke-width="7"/><text x="540" y="990" text-anchor="middle" font-family="Special Elite" font-size="38" fill="#c8bfa8">- Theo</text></g>'
                  '<path d="M60 1500 Q90 1130 210 1000 Q270 960 280 1030 Q270 1120 300 1200 L330 1500Z" fill="#c9b8a6"/><path d="M1020 1500 Q990 1130 870 960 Q810 920 800 990 Q810 1080 780 1200 L750 1500Z" fill="#c9b8a6"/>'
                  '<path d="M30 1920 L50 1420 H340 L360 1920Z M1050 1920 L1030 1420 H740 L720 1920Z" fill="#b8892a"/>')
    # s3 gece yarısı oynarım
    g = zoom(pixel_house(sprite(345, 218, BLUE, tag='P1', px=9) + sprite(303, 218, GREEN, tag='THEO', px=9), extra_room=True, hud='', clock=''), 300, 180, 2.2) + hud('PLAYER 1', '00:00')
    S['s3'] = svg(living_room() + '<rect x="230" y="1060" width="620" height="260" fill="#2a1e18"/>' + crt(540, 720, g, 1.0) +
                  console_box(540, 1190, 0.8) + me(540, 1660, 1.05, view='sit_back'))
    # s4 kovalamaca
    g = zoom(pixel_house(sprite(360, 215, BLUE, tag='P1', px=9) + sprite(322, 215, GREEN, tag='THEO', px=9) + sprite(225, 218, CRIMSON, tall=True, tag='P2', px=13)
                         + '<path d="M182 170 h16 M176 184 h22 M182 198 h16" stroke="#ff3b3b" stroke-width="3" opacity=".7"/>', extra_room=True, hud='', clock=''), 295, 170, 2.5) + hud('RUN', '03:33')
    S['s4'] = svg(BLACK + crt(540, 820, g, 1.3, red=True))
    # s5 yansıma: omzumun üstünde, dokunamaz
    fing = ''.join(f'<path d="M{300 + sx * 200} {60 + i * 24} Q{300 + sx * 190} {190 + i * 36} {300 + sx * (118 + i * 5)} {215 + i * 42}" stroke="#000" stroke-width="15" fill="none" stroke-linecap="round"/>' for sx in (-1, 1) for i in range(4))
    refl = ('<rect width="600" height="450" fill="#1c2c40"/><circle cx="300" cy="260" r="300" fill="url(#blueg)"/>'
            '<path d="M130 450 Q100 40 300 0 Q500 40 470 450Z" fill="#000"/>' + me(300, 740, 1.45, scared=True, controller_on=False)
            + player_two(300, 92, 0.98, face_only=True) + fing)
    S['s5'] = svg(BLACK + crt(540, 820, refl, 1.3, glass=True) + controller(540, 1420, 1.0, BLUE, cord=False))
    # s6 piksel çatı arası, EXIT
    ex = ('<rect x="470" y="60" width="34" height="48" fill="#eaffd8"/><rect x="470" y="60" width="34" height="48" fill="none" stroke="#4fd67a" stroke-width="4"/>'
          '<text x="487" y="54" text-anchor="middle" font-family="Bebas Neue" font-size="20" fill="#a8ffd0">EXIT</text><circle cx="487" cy="84" r="70" fill="url(#glow)"/>')
    g = zoom(pixel_house(ex + sprite(420, 108, GREEN, tag='THEO', px=8) + sprite(380, 108, BLUE, tag='P1', px=8) + sprite(310, 145, CRIMSON, tall=True, px=9), hud='', clock=''), 400, 90, 2.6) + hud('ATTIC', '05:59')
    S['s6'] = svg(BLACK + crt(540, 820, g, 1.3))
    # s7 koridordaki mühürlü kapıdan vuruş
    S['s7'] = svg(upstairs_hall() + knock(540, 960) + me(230, 1660, 1.0, scared=True, controller_on=True) + RED)
    return S


def ep12(prev):
    S = {'hook': scare(mouth=True), 's1': prev['s7']}
    S['s2'] = svg(upstairs_hall(open_door=True) + theo(540, 1420, 1.9))
    # s3 Nell diz çöker, sarılır; Theo bana bakar
    n = nell(425, 1400, 1.55, pale=True)
    S['s3'] = svg(upstairs_hall(open_door=True) + n + theo(610, 1400, 1.6) +
                  '<path d="M370 1080 Q520 1190 690 1130" stroke="#7a262c" stroke-width="58" fill="none" stroke-linecap="round"/><circle cx="700" cy="1128" r="27" fill="#ddd6cc"/>'
                  '<path d="M398 915 q-6 26 0 36 M448 915 q6 26 0 36" stroke="#9ad0ff" stroke-width="7" stroke-linecap="round" fill="none"/>')
    # s4 Kural 4, taze mürekkep
    p = manual_page([], title='RULE FOUR', red=False)
    t = '<g transform="rotate(-3 540 860)">' + ''.join(
        f'<text x="540" y="{y}" text-anchor="middle" font-family="Special Elite" font-size="{fs}" fill="#a81418">{x}</text>' for y, x, fs in
        [(530, 'Red is never empty.', 60), (680, 'When someone gets out,', 54), (770, 'the one who let him out', 54), (930, 'goes IN.', 120)]) + ''.join(
        f'<path d="M{x} {y} v{l}" stroke="#a81418" stroke-width="7" stroke-linecap="round"/><circle cx="{x}" cy="{y + l}" r="7" fill="#a81418"/>' for x, y, l in [(410, 935, 70), (540, 940, 130), (650, 935, 90), (330, 540, 40), (760, 780, 50)]) + '</g>'
    S['s4'] = svg(p.replace('— Theo, 12', '') + t)
    # s5 piksel koridorda uyanırım, kırmızı kumanda
    blk = ''.join(f'<rect x="{x}" y="{y}" width="58" height="58" fill="{"#23305a" if (x + y) // 60 % 2 else "#1f2a4a"}"/>' for x in range(0, 1080, 60) for y in range(180, 1260, 60))
    doors = ''.join(f'<rect x="{x}" y="600" width="180" height="420" fill="#7a5a2a"/><rect x="{x + 30}" y="660" width="120" height="120" fill="#5a4020"/><rect x="{x + 140}" y="810" width="20" height="20" fill="#f4d060"/>' for x in (90, 810))
    px = lambda x, y, w, h, c: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
    body = (px(450, 620, 180, 60, '#1a1410') + px(450, 680, 180, 120, '#c9b8a6') + px(480, 700, 40, 40, '#fff') + px(560, 700, 40, 40, '#fff') + px(490, 710, 20, 20, '#111') + px(570, 710, 20, 20, '#111')
            + px(520, 760, 40, 30, '#2a1010') + px(420, 800, 240, 240, '#b8892a') + px(360, 820, 60, 160, '#b8892a') + px(660, 820, 60, 160, '#b8892a')
            + px(390, 940, 60, 50, '#c9b8a6') + px(630, 940, 60, 50, '#c9b8a6') + px(420, 1040, 90, 160, '#2a3040') + px(570, 1040, 90, 160, '#2a3040')
            + px(450, 915, 180, 90, '#d92a2a') + px(474, 945, 48, 16, '#15151a') + px(490, 929, 16, 48, '#15151a') + px(570, 945, 24, 24, '#15151a')
            + '<circle cx="540" cy="925" r="9" fill="#fff"/><circle cx="540" cy="940" r="300" fill="url(#redg)"/>')
    S['s5'] = svg('<rect width="1080" height="1920" fill="#0a0c24"/>' + blk + doors + px(0, 1200, 1080, 720, '#141c38') + body +
                  '<text x="540" y="400" text-anchor="middle" font-family="Bebas Neue" font-size="104" fill="#ff5a5a" letter-spacing="6">PLAYER 2: SAM</text>')
    # s6 camın içinden salon: Theo mavi kumandayla
    S['s6'] = svg(living_room() + sofa(560, 1300, 1.25) + theo(560, 1330, 1.75, ctrl=True, smile=True) +
                  '<rect x="60" y="330" width="960" height="1010" rx="90" fill="none" stroke="#0a0806" stroke-width="700" stroke-opacity="0"/>'
                  '<path fill-rule="evenodd" d="M0 0H1080V1920H0Z M210 420 Q140 420 140 490 V1230 Q140 1300 210 1300 H870 Q940 1300 940 1230 V490 Q940 420 870 420Z" fill="#070508"/>'
                  '<rect x="140" y="420" width="800" height="880" rx="70" fill="url(#scan)"/><rect x="140" y="420" width="800" height="880" rx="70" fill="none" stroke="#2a2420" stroke-width="20"/>'
                  '<path d="M190 470 Q540 420 890 480 L880 520 Q540 460 200 520Z" fill="#fff" opacity=".09"/>'
                  # camın bu yanındaki benim piksel ellerim
                  + ''.join(px(x, y, 50, h, '#c9b8a6') for x, y, h in [(170, 1100, 130), (228, 1060, 170), (286, 1080, 150), (742, 1080, 150), (800, 1060, 170), (858, 1100, 130)])
                  + px(170, 1220, 166, 120, '#c9b8a6') + px(742, 1220, 166, 120, '#c9b8a6') + px(150, 1330, 206, 590, '#b8892a') + px(722, 1330, 206, 590, '#b8892a'))
    # s7 döngü: Part 1 açılışının aynı kadrajı; camda kırmızı sprite = SAM
    g = zoom(pixel_house(sprite(350, 226, CRIMSON, tall=True, tag='SAM', px=11).replace('font-size="24.200000000000003"', 'font-size="30"') + '<path d="M380 190 h24 M394 180 l12 10 l-12 10" stroke="#ff3b3b" stroke-width="5" fill="none"/>', extra_room=True, hud='', clock=''), 310, 172, 2.5) + hud('PLAYER 1: THEO', '00:00')
    S['s7'] = svg(BLACK + crt(540, 820, g, 1.25, red=True) + controller(780, 1290, 0.9, '#c22a2a', light=True, rot=-12) +
                  '<text x="540" y="300" text-anchor="middle" font-family="Creepster" font-size="96" fill="#ff3b3b">12:00 A.M.</text>')
    return S


VO = {
    11: [('in', ['red'], "From the TV, Theo begged. Please. I'm so TIRED."),
         ('in', [], "I pushed the red controller away. Then I turned the cartridge over. One more line from Theo. He can't take a player who is still PLAYING."),
         ('in', ['static'], "So at midnight, I played BLUE. I walked to the hidden room, and Theo's little green sprite followed me out."),
         ('left', ['shake', 'red'], "The red one came after us. Down the hallway. Through every door. My thumbs went numb. I didn't STOP."),
         ('in', ['flicker', 'shake'], "In the dark glass, he leaned over my shoulder. Long fingers closed around my face. But they couldn't TOUCH me."),
         ('right', ['static'], "Five fifty-nine. The attic. One little door, marked EXIT."),
         ('in', ['red'], "At dawn, Theo's sprite stepped onto the exit. And someone small knocked from INSIDE the wall.")],
    12: [('in', ['red', 'shake'], "Someone small knocked from INSIDE the wall."),
         ('in', ['flicker'], "The door opened. A boy stepped out, in a striped sweater. THEO. Still twelve years old."),
         ('in', [], "Grandma held him and cried. Thirty-two years. But Theo only looked at me, and whispered, I'm SORRY."),
         ('in', ['flicker'], "Then I saw the manual. Rule four, the ink still wet. Red is never empty. When someone gets out, the one who let him out goes IN."),
         ('in', ['static'], "That night, I woke up in a hallway made of SQUARES. The red controller was in my hand. I couldn't let go."),
         ('in', ['static', 'flicker'], "Through the glass, I saw our living room. I screamed. It only came out as a BEEP."),
         ('in', ['red'], "Downstairs, Theo pressed START. And on the screen, a red sprite with MY name started to walk.")],
}

if __name__ == '__main__':
    e11 = ep11(); e12 = ep12(e11)
    for n, S in ((11, e11), (12, e12)):
        for k, v in S.items():
            open(os.path.join(HERE, f'ep{n}-{k}.svg'), 'w').write(v)
        spec = {'format': 'short', 'voice': 'bm_george', 'speed': 0.92,
                'title': f'Player Two — Part {n}{" FINAL" if n == 12 else ""} 😨 #scarystories #horror', 'description': '',
                'series': 'Player Two', 'episode': n, 'total': 12, 'hook_svg': f'ep{n}-hook.svg'}
        if n == 11:
            spec['next'] = 'TONIGHT'
        spec['scenes'] = [{'svg_file': f'ep{n}-s{i + 1}.svg', 'move': m, 'fx': fx, 'vo': vo} for i, (m, fx, vo) in enumerate(VO[n])]
        json.dump(spec, open(os.path.join(HERE, f'ep{n}.json'), 'w'), ensure_ascii=False, indent=1)
        print(n, sum(len(v[2].split()) for v in VO[n]), 'kelime')
