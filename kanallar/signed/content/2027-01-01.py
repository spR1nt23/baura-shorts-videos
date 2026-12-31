#!/usr/bin/env python3
"""SIGNED 2027-01-01: 3 Short'un sahneleri + metinleri -> spec json.  usage: 2027-01-01.py <out dir>
Çizim yardımcıları 2026-12-31.py (ve onun üzerinden önceki günler) dosyasından gelir."""
import importlib.util, json, os, sys
sys.dont_write_bytecode = True
_s = importlib.util.spec_from_file_location('kit31', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2026-12-31.py'))
kit = importlib.util.module_from_spec(_s); _s.loader.exec_module(kit)
for _n in 'T R C L P G page shirt vest ball bball man STAND SIT goal stamp cal card bub Y W INK RED GRN SK SK2 arrow rays striker cheer ptag trophy bench agent city hooper'.split(): globals()[_n] = getattr(kit, _n)

MC, MC2, NAVY = '#5fa8dc', '#0b2545', '#12305a'   # Man City
LV, LV2 = '#b3121f', '#25040a'                    # Liverpool
RM, RM2 = '#3b3f8f', '#0d0f2b'                    # Real Madrid
DA, DA2 = '#1459b8', '#061a3c'                    # Mavericks
LA, LA2 = '#4b2380', '#160a2b'                    # Lakers
DK, DK2 = '#2a2f45', '#0b0d16'
def clock(x, y, r, frac, col=Y):                  # saat: frac kadar dilim dolu (0..1)
    import math
    a = frac * math.tau; ex, ey = x + r*.8*math.sin(a), y - r*.8*math.cos(a)
    return C(x, y, r, W, INK, 16) + P(f'M{x} {y} L{x} {y-r*.8} A{r*.8} {r*.8} 0 {int(frac > .5)} 1 {ex:.1f} {ey:.1f}z', col) + ''.join(L([(x+r*.84*math.sin(t), y-r*.84*math.cos(t)), (x+r*.93*math.sin(t), y-r*.93*math.cos(t))], INK, 10) for t in [i*math.tau/12 for i in range(12)]) + L([(x, y), (ex, ey)], INK, 16) + C(x, y, 18, INK)
def paper(x, y, w, h, head, sub, r=-3): return G(R(-w/2, -h/2, w, h, '#f3ecd9', 10, INK, 10) + T(0, -h/2+130, 120, head, INK, mw=w-60) + L([(-w/2+30, -h/2+160), (w/2-30, -h/2+160)], INK, 8) + T(0, -h/2+290, 130, sub, RED, mw=w-60) + ''.join(R(-w/2+40, -h/2+340+i*46, w-80-(i % 3)*70, 18, '#b9ae92', 9) for i in range(int((h-380)//46))), x, y, 1, r)
def coach(x, y, k): return agent(x, y, k)
def yn(a, b, ca=GRN, cb=RED, ka=INK, kb=W): return R(120, 1080, 400, 150, ca, 40, W, 8) + T(320, 1192, 110, a, ka, mw=360) + R(560, 1080, 400, 150, cb, 40, W, 8) + T(760, 1192, 110, b, kb, mw=360)
def gloves(x, y, k): return ''.join(G(R(-70, -20, 140, 190, '#2fc98d', 40, INK, 9) + ''.join(R(-72+i*37, -120, 33, 140, '#2fc98d', 16, INK, 7) for i in range(4)) + R(-60, 150, 120, 60, W, 12, INK, 8), x+dx, y, k, r) for dx, r in ((-110*k, -8), (110*k, 8)))

S = {}
S['short1'] = [
 ("Nine goals. Six assists. And he might want OUT.", page(T(540, 340, 150, 'THIS SEASON') + card(310, 430, 390, 400, 'GOALS', '9', Y, INK) + card(770, 430, 390, 400, 'ASSISTS', '6', Y, INK) + stamp(540, 1040, 'WANTS OUT?', RED, 1.15, -6), MC, MC2, 'rays'), 'in'),
 ("Rayan CHERKI. Manchester City's number ten.", page(T(540, 340, 150, 'MANCHESTER CITY') + G(shirt(MC, W, 'CHERKI', '10'), 540, 430, 1.12) + ball(860, 1180, 66), NAVY, '#050d1c'), 'out'),
 ("French paper L'Equipe says he's open to leaving in JANUARY.", page(T(540, 340, 130, "L'EQUIPE REPORTS") + paper(540, 800, 720, 780, 'THE REPORT', 'OPEN TO LEAVING'), '#5a1530', '#17060d', 'diag'), 'in'),
 ("The reported reason? A cold relationship with manager Enzo MARESCA.", page(T(540, 340, 170, 'ICE COLD', '#bfe6ff') + coach(270, 860, .95) + striker(800, 880, .92, MC, W, SK, MC, 0) + P('M500 470 L590 470 L560 720 L600 720 L520 1190 L540 860 L490 860z', '#bfe6ff', W, 8) + T(270, 1225, 90, 'MARESCA', Y) + T(800, 1225, 90, 'CHERKI', Y), '#2f6f9e', '#07192b', 'none'), 'in'),
 ("In late November, Maresca DROPPED him. He didn't like how he was training.", page(T(540, 340, 130, 'LEFT OUT AT ARSENAL') + R(230, 430, 620, 780, '#dfe5f0', 24, INK, 12) + R(420, 395, 240, 80, '#8893ab', 16, INK, 8) + T(540, 570, 110, 'SQUAD LIST', INK) + ''.join(R(300, y, 480, 44, '#aeb8cc', 14) for y in (620, 690, 760, 1020, 1090)) + T(540, 930, 150, 'CHERKI', INK, mw=440) + L([(290, 880), (790, 880)], RED, 26), DK, DK2, 'diag'), 'out'),
 ("Then, December 26 at Newcastle. He got just TEN minutes.", page(T(540, 340, 130, 'NEWCASTLE 1 - 2 CITY') + clock(540, 780, 330, 10/60, RED) + T(540, 1220, 130, '10 MINUTES', Y), MC, MC2), 'in'),
 ("Three days later, at Everton, he came OFF after about an hour.", page(T(540, 340, 130, 'EVERTON 0 - 0 CITY') + R(260, 440, 560, 330, INK, 30, W, 12) + T(540, 708, 290, '10', RED, mw=300) + R(505, 770, 70, 130, '#5a6684', 10) + T(540, 1010, 130, 'OFF AFTER') + T(540, 1160, 150, 'ABOUT AN HOUR', Y), '#1d3f86', '#070f24'), 'out'),
 ("City reportedly paid Lyon 36 million EUROS for him. He's signed until 2030.", page(T(540, 340, 130, 'SUMMER 2025') + city(240, 590, '#b01522', 'LYON') + arrow(410, 660, 590) + city(840, 590, MC, 'CITY') + ptag(540, 910, 1.05, '€36M', Y, -4) + T(540, 1200, 130, 'CONTRACT: 2030'), NAVY, '#050d1c', 'rays'), 'in'),
 ("And City reportedly don't want to help a direct RIVAL.", page(T(540, 340, 150, 'WHO CAN BUY HIM?') + ''.join(R(140, y, 800, 190, '#1b2338', 36, W, 7) + T(190, y+132, 110, t, W, 'start', 560) + L([(800, y+50), (890, y+140)], RED, 26) + L([(890, y+50), (800, y+140)], RED, 26) for y, t in ((440, 'PREMIER LEAGUE RIVAL'), (680, 'EUROPEAN RIVAL'))) + R(140, 920, 800, 190, Y, 36, INK, 7) + T(190, 1052, 110, 'ANYONE ELSE', INK, 'start', 560) + T(845, 1062, 170, '?', INK), MC, MC2, 'diag'), 'out'),
 ("No bid is confirmed. But the window is OPEN.", page(T(540, 340, 150, 'JANUARY 1, 2027', Y) + R(260, 430, 560, 780, '#8fd0ff', 10, W, 22) + C(700, 590, 70, Y) + P('M260 1210 V1010 Q420 900 560 1010 T820 980 V1210z', '#2f8f57') + P('M260 430 L90 500 V1290 L260 1210z', '#cfe4ff', W, 16, .85) + P('M820 430 L990 500 V1290 L820 1210z', '#cfe4ff', W, 16, .85) + T(540, 760, 110, 'CONFIRMED', INK, mw=480) + T(540, 870, 110, 'BIDS: NONE', INK, mw=480), NAVY, '#050d1c', 'none'), 'in'),
 ("So who blinks FIRST? Cherki, or Maresca?", page(T(540, 340, 180, 'WHO BLINKS?', Y) + G(shirt(MC, W, 'CHERKI', '10'), 285, 470, .62) + coach(820, 780, .85) + T(590, 760, 150, 'VS', Y) + yn('CHERKI', 'MARESCA', MC, INK), MC, MC2, 'rays'), 'in'),
]

def lfc(n, num): return shirt(LV, W, n, num)
S['short2'] = [
 ("Liverpool paid 75 MILLION pounds for this man.", page(T(540, 340, 150, 'LIVERPOOL PAID') + ptag(540, 560, 1.1, '£75M', Y, -5) + man(540, 1060, .8, LV, LV, SK2, *STAND, sock=LV), LV, LV2, 'rays'), 'in'),
 ("From today, he can agree to leave for NOTHING.", page(T(540, 340, 150, 'FROM TODAY') + T(540, 860, 620, '£0', Y) + stamp(540, 1080, 'FREE', RED, 1.0, -7), DK, DK2, 'rays'), 'out'),
 ("Virgil VAN DIJK joined on January 1, 2018. Nine years ago TODAY.", page(T(540, 340, 140, 'NINE YEARS TO THE DAY') + G(lfc('VAN DIJK', '4'), 330, 480, .8) + cal(800, 680, .78, 'JAN 1', '2018') + T(540, 1180, 120, '2018 - 2027', Y), LV, LV2), 'in'),
 ("His contract ends this JUNE.", page(T(540, 340, 140, 'CONTRACT ENDS') + cal(540, 740, 1.2, 'JUNE 30', '2027') + ''.join(R(150+i*132, 1090, 116, 110, GRN if i == 0 else '#5a6684', 14, W, 6) + T(208+i*132, 1172, 74, m, INK if i == 0 else W, mw=100) for i, m in enumerate(('JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN'))), '#4a1930', '#12060d', 'diag'), 'out'),
 ("Six months left? You can sign with a club ABROAD now.", page(T(540, 340, 140, 'THE PRE-CONTRACT') + R(170, 440, 520, 730, W, 18, INK, 10) + T(430, 560, 100, 'NEXT CLUB', INK) + ''.join(R(220, 600+i*50, 420-(i % 3)*60, 18, '#c3cad8', 9) for i in range(6)) + L([(230, 1070), (300, 1010), (320, 1090), (400, 1020), (440, 1080), (620, 1040)], '#12358f', 12) + G(P('M-22 -240 H22 V40 L0 90 L-22 40z', Y, INK, 8) + P('M-22 40 L0 90 L22 40z', INK), 690, 940, 1, 32) + C(830, 620, 130, '#2f7fd0', W, 9) + P('M760 560 q50 -50 90 -10 q30 40 -20 60 q-50 10 -70 -50z M830 660 q60 -30 80 10 q-20 60 -60 50z', GRN), '#1f5f7a', '#06161f', 'diag'), 'in'),
 ("You finish the season, and your old club gets ZERO.", page(T(540, 340, 140, 'JULY 1') + R(120, 480, 300, 700, '#1a0508', 10, W, 14) + T(270, 450, 90, 'EXIT', GRN) + G(man(0, 0, 1, LV, LV, SK2, [((-110, -110), (-150, -10)), ((110, -100), (150, 0))], [((-60, 120), (-110, 240)), ((70, 120), (90, 250))], lean=-6, sock=LV) + R(120, -10, 150, 120, '#8a5a2c', 14, INK, 8), 560, 920, .9) + R(700, 520, 270, 230, W, 20, INK, 8) + T(835, 600, 74, 'FEE', INK) + T(835, 725, 140, '£0', RED), DK, DK2), 'out'),
 ("Reportedly, AC Milan are WATCHING. Liverpool have opened talks, reports say.", page(T(540, 340, 140, 'THE TUG OF WAR') + G(lfc('VAN DIJK', '4'), 540, 480, .62) + city(205, 660, LV, 'LIVERPOOL') + city(875, 660, INK, 'MILAN') + L([(200, 960), (880, 960)], '#d8b27a', 26) + P('M500 930 h80 v110 l-40 -30 l-40 30z', RED) + T(260, 1100, 100, 'TALKS', GRN) + T(820, 1100, 100, 'WATCHING', Y, mw=330) + T(540, 1220, 90, 'NOTHING SIGNED'), LV, LV2, 'rays'), 'in'),
 ("Goalkeeper ALISSON is in the same spot. He says he wants to stay.", page(T(540, 340, 150, 'ALISSON TOO') + goal(130, 460, 820, 560) + gloves(540, 760, 1.25) + bub(260, 1070, 560, 140, W, 0) + T(540, 1172, 96, 'WANTS TO STAY', INK, mw=500), '#187a55', '#04201a'), 'out'),
 ("So is Real Madrid's RUDIGER. He left Chelsea for free in 2022.", page(T(540, 340, 150, 'RUDIGER') + city(230, 620, '#12358f', 'CHELSEA') + arrow(400, 670, 620) + city(850, 620, W, '') + T(850, 655, 90, 'MADRID', INK, mw=250) + T(540, 520, 90, '2022: £0', Y, mw=270) + arrow(850, 851, 800, '#ffffff00', 1) + L([(850, 790), (850, 920)], Y, 22, 1, '30 34') + C(850, 1050, 130, '#5a6684', W, 9) + T(850, 1115, 190, '?', Y) + T(400, 1080, 130, 'NEXT: 2027', W, mw=520), RM, RM2, 'diag'), 'in'),
 ("Even RONALDO's deal ends in June, though an extension is reported.", page(T(540, 340, 150, 'RONALDO?') + G(shirt('#f4cf2f', '#1b3f9c', 'RONALDO', '7'), 540, 430, .95) + R(170, 1070, 740, 150, INK, 30, GRN, 9) + T(540, 1180, 105, 'EXTENSION REPORTED', GRN, mw=680), '#1b4fa8', '#07153a', 'rays'), 'out'),
 ("So who walks for FREE? Van Dijk, Alisson, or Rudiger?", page(T(540, 340, 170, 'WHO WALKS FREE?', Y) + ''.join(R(140, y, 800, 210, c, 40, W, 8) + T(540, y+155, 150, n, W) for y, c, n in ((450, LV, 'VAN DIJK'), (710, '#187a55', 'ALISSON'), (970, RM, 'RUDIGER'))), DK, DK2, 'diag'), 'in'),
]

def jv(n, num, c=DA, t=W): return vest(c, t, n, num)
S['short3'] = [
 ("Many called it one of the WORST trades ever. Look at Dallas now.", page(T(540, 340, 180, 'REMEMBER THIS?', Y) + R(170, 460, 740, 420, '#1b2338', 40, W, 10) + G(P('M-150 0 L-20 -130 V-50 Q170 -50 170 130 Q110 40 -20 50 V130z', Y, INK, 10), 540, 670, 1.2) + T(540, 1040, 130, 'LUKA FOR AD') + stamp(540, 1170, 'WORST EVER?', RED, .8, -4), DK, DK2, 'rays'), 'in'),
 ("February 2025. Dallas sends LUKA Doncic to the Lakers.", page(T(540, 340, 140, 'FEBRUARY 2025') + G(jv('DONCIC', '77'), 540, 440, .8) + city(240, 1100, DA, 'DALLAS') + arrow(410, 665, 1100) + city(840, 1100, LA, 'LAKERS'), LA, LA2, 'court'), 'out'),
 ("Anthony DAVIS comes back. He plays just 29 games for them.", page(T(540, 340, 140, 'DAVIS IN DALLAS') + T(540, 760, 460, '29', Y) + T(540, 880, 120, 'GAMES') + ''.join(bball(150+(i % 10)*87, 970+(i//10)*92, 34) for i in range(29)), DA, DA2, 'diag'), 'in'),
 ("The GM who made the deal? FIRED, nine months later.", page(T(540, 340, 140, 'NOVEMBER 2025') + R(170, 760, 740, 60, '#c98a4b', 12, INK, 8) + R(210, 820, 660, 330, '#8a5a2c', 10, INK, 8) + R(390, 880, 300, 120, INK, 12, Y, 7) + T(540, 966, 84, 'GM, DALLAS', Y, mw=260) + R(420, 610, 250, 150, '#b98a55', 10, INK, 8) + L([(450, 610), (440, 520)], GRN, 16) + C(438, 500, 34, GRN) + R(560, 540, 70, 100, W, 6, INK, 7) + stamp(540, 1130, 'FIRED', RED, 1.1, -8), DK, DK2, 'diag'), 'out'),
 ("But in between, Dallas won the draft LOTTERY. Their odds? 1.8 percent.", page(T(540, 340, 140, 'DRAFT LOTTERY, MAY 2025') + C(540, 730, 290, '#cfe4ff', W, 14, .35) + ''.join(C(x, y, 62, W, INK, 6) + T(x, y+26, 74, n, INK, mw=90) for x, y, n in ((390, 840, '7'), (520, 900, '12'), (660, 850, '4'), (450, 710, '9'), (610, 720, '14'), (350, 690, '2'), (720, 700, '5'))) + C(540, 570, 84, Y, INK, 8) + T(540, 606, 100, '1', INK) + T(540, 1200, 210, '1.8%', Y), DA, DA2, 'rays'), 'in'),
 ("The prize was Cooper FLAGG.", page(T(540, 340, 150, 'NUMBER ONE PICK', Y) + G(jv('FLAGG', '32'), 540, 430, 1.1) + bball(880, 1160, 80), DA, DA2, 'court'), 'out'),
 ("In one December week, he scored 39, 41, and 39 POINTS.", page(T(540, 340, 140, 'DECEMBER 23 - 29') + ''.join(R(x-125, 1090-h, 250, h, c, 18, W, 7) + T(x, 1090-h+170, 190, n, INK) + T(x, 1190, 84, o, W, mw=260) for x, h, n, c, o in ((230, 520, '39', '#8fc4ff', 'KINGS'), (540, 640, '41', Y, 'SUNS'), (850, 520, '39', '#8fc4ff', 'HEAT'))), DK, DK2, 'court'), 'in'),
 ("Two of them with 15 ASSISTS. Nobody had done that back to back since 1972.", page(T(540, 340, 130, '35+ POINTS, 15+ ASSISTS') + T(540, 440, 96, 'IN CONSECUTIVE GAMES', Y) + ''.join(R(140, y, 800, 200, c, 32, W, 7) + T(190, y+138, 120, n, k, 'start', 500) + T(890, y+138, 120, yr, k, 'end', 230) for y, n, yr, c, k in ((510, 'ROBERTSON', '1965', '#1b2338', W), (750, 'ARCHIBALD', '1972', '#1b2338', W), (990, 'FLAGG', '2026', Y, INK))), DA, DA2, 'diag'), 'out'),
 ("But LUKA dropped 40 for the Lakers that same night.", page(T(540, 340, 140, 'TUESDAY, DECEMBER 29') + G(jv('FLAGG', '32'), 300, 450, .75) + G(jv('DONCIC', '77', LA, Y), 780, 450, .75) + T(300, 1160, 250, '39', W) + T(780, 1160, 250, '40', Y), LA, LA2, 'court'), 'out'),
 ("And Davis? Washington, and now reportedly GOLDEN STATE.", page(T(540, 340, 140, 'WHERE IS DAVIS NOW?') + city(210, 560, LA, 'LAKERS', '2025') + arrow(375, 680, 560) + city(860, 560, DA, 'DALLAS', '2025') + L([(800, 720), (330, 890)], Y, 24) + P('M300 900 L375 835 L395 905z', Y) + city(210, 1050, '#c21f3a', 'WIZARDS', '2026') + arrow(375, 680, 1050, Y) + city(860, 1050, '#1b3f9c', 'WARRIORS', 'REPORTED'), DK, DK2, 'diag'), 'in'),
 ("So, undo the Luka trade? YES, or no?", page(T(540, 340, 170, 'UNDO THE TRADE?', Y) + G(jv('DONCIC', '77', LA, Y), 300, 440, .82) + G(jv('FLAGG', '32'), 780, 440, .82) + yn('YES', 'NO'), DA, DA2, 'rays'), 'in'),
]
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, sc in S.items():
        json.dump({'format': 'short', 'style': 'clean', 'accent': '#ffd23f', 'voice': 'am_michael', 'speed': 1.03,
                   'scenes': [{'svg': s, 'vo': v, 'move': m} for v, s, m in sc]}, open(f'{out}/{k}.json', 'w'), ensure_ascii=False)
        for i, (v, s, m) in enumerate(sc): open(f'{out}/{k}_{i:02d}.svg', 'w').write(s)
