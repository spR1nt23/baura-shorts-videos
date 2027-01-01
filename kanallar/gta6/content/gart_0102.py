"""2027-01-02 sahneleri (gart.py + gart_1228..0101.py üstüne). usage: gart_0102.py short1 [preview]"""
import cairo, math, random, sys
import gart, gart_0101
from gart import *
from gart_0101 import SKIN, GUNL, PUR, WOOD, WOODD, LUC
GREY, KHA, JS, JH, GRY2 = (196, 198, 210), (206, 180, 122), (120, 160, 140), (100, 70, 50), (222, 208, 184)
OSK, SLIME, SLD, STEEL, STEELD = (226, 176, 142), (110, 240, 120), (48, 160, 84), (150, 164, 184), (104, 116, 142)
J = dict(hair=JH)
ROAR = ((-170, -150, -190, -320), (170, -150, 190, -320))
REST = ((-120, -90, -130, 10), (120, -90, 130, 10))
class G7(gart_0101.G6):
    # ---------------------------------------------------------------- 1: yaşlı Jason / Lucia
    def oldj(s, x, y, k, t, arms=REST, mouth=1, luc=False, legs=True, **kw):
        if luc: s.circ(x, y - 290 * k, 92 * k, GRY2, 10, ry=128 * k); s.man(x, y, k, (150, 110, 170), (90, 96, 130), GRY2, arms, mouth=mouth, skin=OSK, **kw)
        else: s.man(x, y, k, OSK, KHA, GREY, arms, mouth=mouth, skin=OSK, **kw)
        W_ = (160, 104, 84); s.sv(x, y, k)
        for sd in (-1, 1): s.line([(sd * 14, -296), (sd * 30, -290), (sd * 44, -296)], W_, 6); s.line([(sd * 50, -322), (sd * 64, -330)], W_, 5); s.line([(sd * 50, -312), (sd * 64, -308)], W_, 5); s.line([(sd * 30, -262), (sd * 36, -280)], W_, 6)
        s.line([(-26, -364), (26, -364)], W_, 5)
        if not luc:
            [(s.line([(sd * 45, 104), (sd * 48, 176)], OUT, 62), s.line([(sd * 45, 100), (sd * 48, 180)], OSK, 42), s.rect(sd * 44 - 41, 66, 82, 36, KHA, 8, r=6)) for sd in (-1, 1)] if legs else None
            for sd in (-1, 1): s.line([(sd * 14, -350), (sd * 46, -350)], GREY, 9)
            s.line([(-44, -232), (-26, -190), (0, -176), (26, -190), (44, -232)], OUT, 15); s.line([(-44, -232), (-26, -190), (0, -176), (26, -190), (44, -232)], (226, 232, 244), 8)
            s.line([(-50, -130), (-14, -122)], W_, 6); s.line([(50, -130), (14, -122)], W_, 6); s.circ(0, -60, 6, W_, 0)
        s.rs()
    def old_hook(s, t, d, end=False):
        s.cam(1.0 + .16 * ez(t / d), 5 * math.sin(t * 31), 4 * math.cos(t * 27), cy=900); s.grad([(0, hx('3a0a2a')), (.5, hx('c0304a')), (1, hx('3a0a2a'))]); s.rays(YEL, cy=900, a=.12, t=t); s.glow(540, 900, 620, YEL, .35)
        a = 14 * math.sin(t * 16); s.oldj(540, 1500, 1.85, t, ((-170, -130, -190 + a, -290), (170, -130, 190 - a, -290)))
        s.tag("I'M YOU!", 800, 640, WHT, 92, RED, back((t - .15) / .25), .07)
    def gas(s, t, night=1):
        if night: s.night(t, '12082e', '5a2468', 'e0607a', (170, 640)); s.skyline(1180, 7, (44, 22, 74), hmin=60, hmax=200, dens=.2)
        s.rect(-300, 1180, 1800, 1100, (58, 52, 80), 12); s.rect(560, 860, 600, 330, (226, 206, 180), 13); s.rect(560, 830, 600, 60, RED, 11); s.rect(620, 950, 250, 150, (255, 232, 150), 11); s.rect(930, 950, 130, 240, (150, 224, 250), 11); s.glow(760, 1030, 300, YEL, .35)
        s.rect(60, 800, 30, 400, STEELD, 10); s.rect(430, 800, 30, 400, STEELD, 10); s.rect(-20, 730, 560, 90, WHT, 13); s.rect(-20, 780, 560, 40, RED, 9); s.glow(260, 850, 360, WHT, .35)
        for x in (190, 330): s.rect(x - 46, 1010, 92, 190, RED, 11, r=12); s.rect(x - 30, 1032, 60, 50, (200, 240, 220), 8); s.line([(x + 46, 1050), (x + 74, 1090), (x + 60, 1150), (x + 46, 1140)], OUT, 11)
    def old_gas(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cy=1000); s.gas(t); s.rect(760, 680, 24, 160, STEELD, 9); s.rect(535, 590, 470, 150, (40, 28, 70), 13, r=24); s.rect(553, 608, 434, 114, None, 7, r=16, line=YEL); s.text('EAGER BEAVER', 770, 667, 84, YEL if math.sin(t * 14) > -.8 else (120, 100, 50))
        k = back((t - .1) / .35); s.pin(260, 1000 - 200 * (1 - k) + 8 * math.sin(t * 5), 1.0)
    def old_wait(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=1050); s.gas(t); s.car2(430, 1390, 1.35, CYA, JH, t); s.clock(850, 720, 120, t * 3)
    def clock(s, x, y, r, a): s.circ(x, y, r, WHT, 14); [s.line([(x + r * .74 * math.cos(i * PI / 6), y + r * .74 * math.sin(i * PI / 6)), (x + r * .86 * math.cos(i * PI / 6), y + r * .86 * math.sin(i * PI / 6))], OUT, 7) for i in range(12)]; s.line([(x, y), (x + r * .62 * math.cos(a), y + r * .62 * math.sin(a))], RED, 11); s.line([(x, y), (x + r * .42 * math.cos(a / 12), y + r * .42 * math.sin(a / 12))], OUT, 13)
    def car2(s, x, y, k, body, hair=None, t=0, spin=0, face=1, lady=False, door=False):
        """yan görünüş, sürücü görünür; face=1 sağa"""
        s.sv(x, y, k, kx=k * 1); s.c.scale(face, 1); s.circ(0, 46, 270, (0, 0, 0), 0, a=.35, ry=18); s.poly([(-150, -90), (-96, -200), (70, -200), (150, -90)], (196, 236, 250), 13)
        if hair: s.circ(6, -128, 34, SKIN, 8, ry=38); s.circ(-2, -150, 36, hair, 8, ry=24); s.circ(22, -126, 5, INK, 0); s.line([(40, -96), (70, -110)], OUT, 12)
        s.line([(-30, -200), (-34, -90)], OUT, 22); s.line([(-30, -200), (-34, -90)], body, 8); s.line([(-150, -90), (-96, -200), (70, -200), (150, -90)], OUT, 13)
        s.rect(-270, -96, 540, 116, body, 13, r=34); s.rect(236, -70, 32, 30, YEL, 7, r=6); s.rect(-270, -70, 26, 30, RED, 7, r=6); s.line([(-34, -90), (-34, 14)], OUT, 7); s.line([(110, -90), (100, 14)], OUT, 7); s.rect(0, -66, 46, 14, OUT, 0, r=6)
        if door: s.rect(-30, -90, 132, 104, (30, 24, 44), 10)
        for wx in (-160, 160):
            s.circ(wx, 18, 56, (40, 38, 58), 11); s.circ(wx, 18, 24, (215, 220, 232), 7); [s.line([(wx, 18), (wx + 20 * math.cos(spin + i * 2.1), 18 + 20 * math.sin(spin + i * 2.1))], OUT, 6) for i in range(3)]
        s.rs()
    def old_random(s, t, d):
        s.cam(1.02, cy=1050); s.gas(t); q = t / d; h = .5
        x = 540 + 1300 * ez(q / h) if q < h else -500 + 940 * ez((q - h) / h); s.car2(x, 1390, 1.35, CYA, JH, t, t * 14)
        [s.circ(x - 400 - i * 60, 1400 - i * 12, 40 - i * 7, (220, 220, 236), 0, a=.5) for i in range(4)]
        s.sv(820, 690, back((t - .5) / .3), rot=.35 * math.sin(t * 5)); s.rect(-95, -95, 190, 190, WHT, 14, r=36); [s.circ(a, b, 19, RED, 0) for a, b in ((-48, -48), (48, 48), (0, 0), (-48, 48), (48, -48))]; s.rs()
    def old_drag(s, t, d):
        q = ez(t / (d * .6)); s.cam(1.04 + .1 * q, 10 * math.sin(t * 40) * (1 - q * .5), 0, cy=1100); s.gas(t); s.car2(860, 1390, 1.4, CYA, None, t, door=True); s.man(720 - 170 * q, 1230 + 30 * q, .92, JS, mouth=1, rot=-.95 * q, arms=((-150, -240, -230, -290), (140, -220, 200, -300)), run=t * 15, **J); s.oldj(270 - 60 * q, 1180, 1.05, t, ((-130, -120, -90, -20), (150, -170, 260 - 30 * q, -130))); s.tag('OUT!', 640, 690, YEL, 120, OUT, back((t - .25) / .25), -.08)
    def old_face(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=1000); s.grad([(0, hx('1a1240')), (.5, hx('5a2a86')), (1, hx('1a1240'))]); s.rays(CYA, t=t, a=.07)
        s.man(270, 1170, 1.18, JS, **J); k = back((t - .3) / .3); s.oldj(800, 1170, 1.18, t, mouth=2) if k > .4 else None; s.line([(540, 560), (540, 1420)], WHT, 9, .6); s.tag('NOW', 270, 650, CYA, 84, OUT, 1, -.04); s.tag('OLDER?', 800, 650, YEL, 84, OUT, k, .04)
    def old_yell(s, t, d):
        h = d * .5; s.cam(1.05 + .1 * ez(t / d), 9 * math.sin(t * 43), 7 * math.cos(t * 37), cy=900); s.grad([(0, hx('3a0a2a')), (.5, hx('e0503a')), (1, hx('3a0a2a'))]); s.rays(YEL, cy=950, a=.14, t=-t)
        g = 34 * math.sin(t * 14); s.man(820, 1400, 1.25, JS, mouth=1, arms=((-120, -130, -120, -20), (120, -130, 120, -20)), **J); s.oldj(310, 1400, 1.45, t, ((-150, -110, -130, 0), (190, -250, 270 + g, -300)))
        s.tag('YOU ARE ME!', 360, 650, WHT, 100, RED, back((t - .2) / .2), -.05); s.tag('GIVE IT BACK!', 690, 790, YEL, 78, OUT, back((t - h) / .25), .05)
    def old_lucia(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cy=1000); s.gas(t); q = ez((t - d * .25) / (d * .4)); s.man(250, 1210, 1.0, mouth=1, arms=((-120, -130, -90, -250), (130, -130, 90, -260)), **LUC); x = 980 - 200 * q; a = .25 * math.sin(t * 10); s.oldj(x, 1210, 1.12, t, ((-170, -190, -210, -300), (130, -90, 130, 10)), luc=True); s.knife(x - 262, 1210 - 365, .62, PI + .5 + a)
    def old_reward(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=1000); s.grad([(0, hx('0a3a34')), (.6, hx('1f8a5c')), (1, hx('0a3a34'))]); s.rays(GRN, t=t, a=.12); s.glow(540, 960, 460, YEL, .5); b = 16 * math.sin(t * 4); s.sv(540, 960 + b, 1.25 * back(t / .35), rot=-.7)
        s.rect(-260, -16, 110, 32, (220, 228, 240), 10); s.rect(-280, -62, 34, 124, STEEL, 11, r=12); s.rect(-150, -74, 330, 148, WHT, 14, r=22); s.rect(-110 + 40 * (1 - math.cos(t * 2)) * .2, -54, 250, 108, ORG, 9, r=14); [s.line([(-70 + i * 50, -54), (-70 + i * 50, -14)], OUT, 8) for i in range(4)]; s.rect(180, -44, 60, 88, STEEL, 12, r=10); s.line([(240, 0), (390, 0)], OUT, 15); s.line([(240, 0), (380, 0)], (230, 236, 246), 6); s.rs(); s.tag('ADRENALINE', 540, 1290, YEL, 110, OUT, back((t - d * .45) / .3), -.03)
    def tank(s, x, y, k, t, who, fill=GRN, kid=1):
        s.sv(x, y, k); s.rect(-170, -60, 340, 80, STEELD, 12, r=14); s.rect(-170, -700, 340, 80, STEELD, 12, r=14); s.glow(0, -340, 380, fill, .5); s.rect(-142, -622, 284, 564, tuple(int(v * .55) for v in fill), 0, r=10, a=.55); s.rs(); who(x, y - (250 - 12 * math.sin(t * 2.4 + x)) * k); s.sv(x, y, k); s.rect(-142, -622, 284, 564, fill, 0, r=10, a=.28); s.rect(-142, -622, 284, 564, None, 12, r=10); s.line([(-110, -580), (-110, -340)], WHT, 14, .6); [s.circ(-90 + i * 45, -90 - ((t * 190 + i * 130) % 480), 9, None, 5, line=(220, 255, 230)) for i in range(5)]; s.rs()
    def old_clones(s, t, d):
        s.cam(1.0 + .09 * ez(t / d), cy=1050); s.lab2(t); W2 = ((-90, -120, -90, -20), (90, -120, 90, -20))
        s.tank(190, 1380, .98, t, lambda x, y: s.man(x, y, .72, JS, arms=W2, **J)); s.tank(890, 1380, .98, t + 2, lambda x, y: s.man(x, y, .72, JS, arms=W2, **J)); s.tank(540, 1410, 1.15, t + 1, lambda x, y: s.oldj(x, y, .85, t, W2, mouth=2), RED if math.sin(t * 9) > 0 else ORG); s.tag('FAILED?', 540, 1290, RED, 92, WHT, back((t - d * .5) / .3), -.05)
    def old_leak(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=1000); s.grad([(0, hx('0c1a3a')), (1, hx('3a1a5e'))]); s.rect(-300, 1330, 1800, 900, WOODD, 13); s.rect(470, 1220, 140, 120, STEELD, 12); s.rect(130, 620, 820, 620, (36, 34, 54), 15, r=30); s.rect(168, 658, 744, 540, (40, 74, 120), 9, r=12); s.rect(168, 658, 744, 64, (24, 40, 76), 8); s.text('SEPTEMBER 2022', 540, 692, 54, WHT); s.glow(540, 950, 420, CYA, .4)
        s.c.save(); s.c.rectangle(172, 726, 736, 468); s.c.clip()
        for i in range(-4, 9): s.line([(540, 900), (540 + i * 190 - 380, 1260)], (84, 180, 220), 4, .5)
        [s.line([(160, 960 + i * i * 14), (920, 960 + i * i * 14)], (84, 180, 220), 4, .5) for i in range(5)]
        s.man(540 + 20 * math.sin(t * 2), 1120, .88, (150, 156, 170), (120, 124, 140), (110, 112, 126), ROAR, skin=(186, 190, 200)); s.c.restore(); s.tag('EARLY MODEL', 790, 1130, YEL, 62, OUT, back((t - d * .35) / .3), -.07)
    def old_end(s, t, d):
        s.cam(1.0 + .08 * ez(t / d), 4 * math.sin(t * 29), 0, cy=950); s.grad([(0, hx('3a0a2a')), (.5, hx('c0304a')), (1, hx('3a0a2a'))]); s.rays(YEL, cy=900, a=.12, t=t); s.oldj(300, 1390, 1.3, t, ((-140, -110, -120, -10), (150, -120, 130, -270))); s.oldj(790, 1390, 1.3, t, ((-150, -120, -130, -270), (140, -110, 120, -10)), luc=True); s.tag('?', 545, 720 + 12 * math.sin(t * 6), YEL, 190, OUT, back((t - .3) / .3))
    # ---------------------------------------------------------------- 2: dolandırıcı çağrı merkezi
    def bigphone(s, x, y, k, rot, t, l1, l2, c1=RED, c2=GRN):
        s.phonep(x, y, k, rot, (44, 30, 84)); s.sv(x, y, k, rot=rot); s.circ(0, -130, 84, (255, 236, 240), 10); s.text('?', 0, -128, 130, RED); s.text(l1, 0, 10, 66, WHT, maxw=300); s.text(l2, 0, 74, 48, (255, 180, 200), maxw=290)
        for sd, cc in ((-1, c1), (1, c2)): s.circ(sd * 84, 200, 56 * (1 + .08 * math.sin(t * 12 + sd)), cc, 9); s.line([(sd * 84 - 24, 206), (sd * 84 - 14, 190), (sd * 84 + 14, 190), (sd * 84 + 24, 206)], WHT, 15)
        s.rs()
    def scam_hook(s, t, d, end=False):
        s.cam(1.0 + .13 * ez(t / d), cy=980); s.grad([(0, hx('2a0a3a')), (.5, hx('b02a6a')), (1, hx('2a0a3a'))]); s.rays(PINK, 680, 960, a=.15, t=t); s.man(220, 1290, 1.25, mouth=2, arms=((-120, -110, -110, 10), (140, -140, 110, -290)), **LUC); r = .05 * math.sin(t * 42)
        [s.circ(715, 960, 300 + 190 * ((t * 1.4 + i / 3) % 1), None, 14, 1 - (t * 1.4 + i / 3) % 1, YEL) for i in range(3)]; s.bigphone(715, 960, 1.12, .06 + r, t, 'UNKNOWN', 'SPAM RISK'); s.circ(880, 615, 74, RED, 12); s.text(str(min(99, 7 + int(t * 9))), 880, 618, 92)
    def scam_map(s, t, d):
        z = ez(t / (d * .7)); s.cam(1 + .18 * z, cx=540, cy=1080); s.rect(-500, -300, 2200, 2700, (132, 192, 118), 0); c = s.c; c.new_path(); c.move_to(120, 480); c.curve_to(60, 800, 260, 980, 540, 950); c.curve_to(900, 960, 1020, 760, 940, 470); c.close_path(); s.fs((52, 140, 178), 13); [s.line([(x, y + 6 * math.sin(t * 3 + x)), (x + 60, y + 6 * math.sin(t * 3 + x + 1))], WHT, 7, .5) for x, y in ((260, 700), (640, 860), (720, 660), (380, 840))]
        s.text('LAKE LEONIDA', 540, 760, 96, WHT, 7, line=(20, 70, 100)); [(s.line(p, OUT, 46), s.line(p, (240, 232, 210), 30)) for p in ([(-300, 1120), (540, 1130), (1400, 1090)], [(540, 1130), (560, 2000)], [(260, 1120), (250, 1420), (900, 1430)])]
        for x, y in ((130, 1210), (360, 1240), (690, 1230), (830, 1250), (970, 1210), (400, 1340), (720, 1350)): s.rect(x - 45, y - 34, 90, 68, (236, 206, 176), 9); s.poly([(x - 56, y - 34), (x, y - 76), (x + 56, y - 34)], (206, 96, 84), 9)
        s.tag('AMBROSIA', 300, 1060, WHT, 72, OUT, back((t - d * .3) / .3)); s.pin(560, 1120 - 200 * (1 - back(t / .35)), 1.15)
    def scam_door(s, t, d):
        q = ez((t - d * .5) / (d * .25)); s.cam(1.0 + .32 * ez((t - d * .4) / (d * .6)), cy=1180); s.grad([(0, hx('2f86d8')), (.45, hx('9fe4f2')), (.66, hx('ffe6b8')), (1, hx('ffe6b8'))]); s.palm(40, 1400, 560, 1.2, 8 * math.sin(t * 2)); s.rect(130, 660, 820, 730, (214, 196, 170), 14); s.rect(100, 620, 880, 60, (150, 130, 120), 12)
        for x in (190, 420, 650): s.rect(x + 10, 730, 180, 150, (120, 150, 170), 11); [s.line([(x + 14, 752 + i * 26), (x + 186, 752 + i * 26)], (222, 228, 236), 11) for i in range(5)]
        s.rect(210, 980, 190, 180, (120, 150, 170), 11); s.rect(690, 980, 190, 180, (120, 150, 170), 11); s.tag('OFFICE', 545, 930, WHT, 60, OUT); s.rect(430, 990, 230, 400, (20, 14, 40), 13); s.glow(545, 1190, 300 * q, RED, .9); s.rect(442, 1002, 206, 380, (255, 60, 90), 0, a=.45 * q); w = 230 * (1 - .78 * q); s.poly([(430, 990), (430 + w, 990 - 20 * q), (430 + w, 1390 + 24 * q), (430, 1390)], (120, 70, 66), 13); s.circ(430 + w - 28, 1200, 12, YEL, 6)
        s.rect(-300, 1390, 1800, 800, (170, 164, 176), 12); s.tag('?!', 800, 780, YEL, 130, OUT, back((t - d * .7) / .25), .08)
    def office(s, t, red=.25):
        s.grad([(0, hx('1a2430')), (.6, hx('3c5260')), (1, hx('1a2430'))]); [s.rect(x, 540, 170, 26, (236, 250, 236), 8, r=8) for x in (100, 455, 810)]; f = 1 if math.sin(t * 23) + math.sin(t * 7) > -1.3 else .2; [s.glow(x + 85, 560, 380, (210, 255, 220), .25 * f) for x in (100, 455, 810)]; s.rect(-300, 1330, 1800, 900, (64, 66, 84), 12)
    def headset(s, x, y, k, rot=0): s.sv(x, y, k, rot=rot); c = s.c; c.new_path(); c.arc(0, 0, 80, PI, 0); s.fs(None, 34); c.new_path(); c.arc(0, 0, 80, PI, 0); s.fs(None, 16, line=STEEL); [s.rect(sd * 80 - 26, -14, 52, 84, INK, 9, r=18) for sd in (-1, 1)]; s.line([(-84, 60), (-60, 106), (-10, 112)], OUT, 13); s.circ(-6, 112, 15, RED, 6); s.rs()
    def desk(s, x, y, k, t, i=0):
        s.sv(x, y, k); s.rect(-190, -260, 380, 260, (110, 130, 150), 12); s.rect(-170, -240, 340, 200, (138, 160, 180), 0); s.rect(-110, -210, 170, 130, (30, 30, 48), 11, r=8); s.rect(-96, -196, 142, 102, (90, 230, 160) if math.sin(t * 5 + i * 2) > -.4 else (50, 140, 110), 0); [s.line([(-82, -176 + j * 24), (-82 + 40 + (j * 37 + i * 20) % 76, -176 + j * 24)], (20, 70, 54), 8) for j in range(4)]; s.rect(-38, -82, 28, 40, (30, 30, 48), 8); s.rect(-210, -44, 420, 46, (206, 170, 130), 12); s.rect(-190, 0, 30, 130, WOODD, 9); s.rect(160, 0, 30, 130, WOODD, 9); s.headset(118, -96, .52); s.rect(-60, 30, 120, 110, (54, 58, 84), 11, r=18); s.rect(-12, 140, 24, 40, OUT, 6); s.rs()
    def scam_desks(s, t, d):
        s.cam(1.0 + .05 * t / d, 60 - 120 * ez(t / d), cy=1050); s.office(t)
        for r, (y, k, n) in enumerate(((880, .62, 5), (1085, .85, 4), (1350, 1.15, 4))): [s.desk(540 + (i - (n - 1) / 2) * 430 * k, y, k, t, i + r * 3) for i in range(n)]
        s.tag('HELLO?', 540, 690, WHT, 92, OUT, back((t - d * .55) / .3), -.04)
    def scam_phones(s, t, d):
        s.cam(1.0 + .16 * ez(t / d), cy=980); s.rect(-300, -200, 1800, 2500, (20, 24, 40), 0); cs = (GRN, CYA, PINK, YEL)
        for r in range(6):
            s.rect(-100, 690 + r * 140, 1300, 20, STEELD, 8)
            for i in range(9):
                x, y = 20 + i * 130, 620 + r * 140; on = math.sin(t * 9 + i * 2.7 + r * 1.9) > -.2; s.line([(x, y + 50), (x + 30, y + 84), (x + 65, y + 72)], (230, 90, 90), 7); s.rect(x - 42, y - 62, 84, 128, INK, 10, r=14); cc = cs[(i * 3 + r) % 4]; s.rect(x - 32, y - 48, 64, 100, cc if on else tuple(v // 3 for v in cc), 0, r=5)
                if on: s.circ(x, y - 12, 17, WHT, 0); s.rect(x - 20, y + 14, 40, 20, WHT, 0, r=8)
        s.glow(540, 980, 760, GRN, .16 + .06 * math.sin(t * 12)); s.tag('BOT FARM', 540, 980, YEL, 170, OUT, back((t - d * .55) / .28), -.06)
    def scam_board(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=980); s.office(t); s.rect(110, 610, 860, 700, STEEL, 15, r=14); s.rect(140, 640, 800, 640, (248, 250, 252), 8); s.text('EARNINGS', 540, 710, 110, RED); s.line([(200, 775), (880, 775)], OUT, 8)
        for i, (w, cc) in enumerate(((470, GRN), (330, CYA), (400, ORG), (180, PINK))):
            q = ez((t - .25 - i * .22) / .4); y = 850 + i * 112; s.circ(215, y - 12, 24, GUNL, 7); s.rect(185, y + 14, 60, 30, GUNL, 7, r=12); s.rect(290, y - 32, w * q, 64, cc, 9, r=8) if q > .03 else None; s.text('$' * (4 - i if i != 2 else 3), 310 + w * q, y, 76, (30, 130, 80), align=0) if q > .6 else None
        s.rect(200, 1300, 680, 34, STEELD, 10)
    def elder(s, x, y, k, i):
        H = (GREY, WHT, (226, 214, 190))[i % 3]; c = ((120, 130, 180), (190, 110, 120), (110, 160, 130), (170, 130, 180))[i % 4]; s.sv(x, y, k); s.rect(-110, -130, 220, 260, (236, 236, 240), 11); s.c.save(); s.c.rectangle(-104, -124, 208, 248); s.c.clip(); s.rect(-110, -130, 220, 260, (176, 180, 194), 0)
        if i % 2: s.circ(0, -30, 78, H, 8, ry=80)
        s.rect(-78, 62, 156, 120, c, 9, r=36); s.circ(0, -10, 56, OSK, 8, ry=64); W_ = (160, 104, 84)
        if i % 2: s.circ(0, -76, 46, H, 8, ry=28)
        else: [s.circ(sd * 56, -24, 20, H, 7) for sd in (-1, 1)]; s.line([(-22, 26), (22, 26)], H, 18)
        [s.circ(sd * 22, -14, 17, (230, 246, 255), 6) or s.circ(sd * 22, -14, 5, INK, 0) for sd in (-1, 1)]; s.line([(-22, -52), (22, -52)], W_, 5); s.line([(-14, 30), (0, 34), (14, 30)], OUT, 6); s.c.restore(); s.circ(0, -128, 13, RED, 7); s.rs()
    def wall(s, t): s.rect(-300, -200, 1800, 2600, (74, 62, 84), 0); [s.rect(-60 + i * 130, -200, 8, 2600, (62, 50, 72), 0) for i in range(10)]
    def scam_wall(s, t, d):
        q = ez(t / (d * .8)); s.cam(1.25 - .22 * q, cy=900); s.wall(t); P = [(x, y) for y in (900, 1160, 1420) for x in (135, 405, 675, 945)]; [s.elder(x, y, .92, i) for i, (x, y) in enumerate(P)]; s.rect(180, 610, 720, 150, WHT, 13); s.text('TOP TARGETS', 540, 688, 150, RED, maxw=660); g = s.c; sx = 540 + 380 * math.sin(t * 1.9); s.glow(sx, 1060, 330, (255, 240, 180), .35)
    def scam_old(s, t, d):
        s.cam(1.0 + .14 * ez(t / d), cy=1000); s.wall(t); s.line([(-50, 660), (540, 720), (1130, 640)], RED, 10); s.elder(250, 960, 1.55, 1); s.elder(800, 990, 1.55, 2); s.sv(0, 0, 1); q = back((t - d * .35) / .3); s.rs(); s.ring(250, 940, 190, t - d * .25) if t > d * .25 else None; s.ring(800, 970, 190, t - d * .5) if t > d * .5 else None; s.tag('TARGET', 800, 1260, RED, 96, WHT, back((t - d * .6) / .25), -.07)
    def scam_theory(s, t, d):
        s.cam(1.0 + .06 * t / d, cy=1000); s.grad([(0, hx('1e1046')), (.5, hx('6a2a8a')), (1, hx('1e1046'))]); s.rect(20, 800, 420, 520, (60, 80, 96), 13, r=20); s.c.save(); s.c.rectangle(26, 806, 408, 508); s.c.clip(); [s.desk(230, 1010 + i * 260, .9, t, i) for i in range(2)]; s.c.restore(); s.man(860, 1200, 1.1, mouth=2, arms=((-140, -140, -110, -300), (120, -90, 120, 20)), **LUC); s.rect(722, 820, 50, 90, INK, 9, r=10)
        P = [(440 + 290 * i / 12, 900 - 190 * math.sin(PI * i / 12)) for i in range(13)]; [s.circ(x, y, 12, YEL, 5) for i, (x, y) in enumerate(P) if (i - int(t * 9)) % 4]; s.tag('FAN THEORY', 540, 620, YEL, 92, OUT, back((t - .25) / .3), -.03); s.tag('NOT CONFIRMED', 500, 1290, RED, 84, WHT, back((t - d * .6) / .25), -.03)
    def scam_nomission(s, t, d):
        s.cam(1.0 + .05 * t / d, cy=1000); s.office(t); s.desk(200, 1120, .9, t, 1); s.desk(880, 1120, .9, t, 2); s.man(540, 1230, 1.05, JS, mouth=2, arms=((-170, -140, -240, -190), (170, -140, 240, -190)), **J); k = back((t - .2) / .3); s.sv(540, 700, k); s.rect(-330, -95, 660, 190, (20, 16, 36), 13, r=34); s.text('MISSION', -120, 2, 100, WHT, maxw=330); s.text('NOT FOUND' if math.sin(t * 8) > -.5 else '', 170, 2, 76, RED, maxw=250); s.rs()
    def scam_end(s, t, d):
        s.cam(1.0 + .08 * ez(t / d), cy=980); s.office(t); s.desk(200, 1010, .85, t, 1); s.desk(880, 1010, .85, t, 2); s.man(300, 1260, 1.1, JS, arms=((-120, -90, -120, 20), (130, -130, 90, -40)), **J); s.man(780, 1260, 1.1, mouth=2, arms=((-130, -130, -90, -40), (120, -140, 100, -290)), **LUC); s.sv(0, 0, 1); s.rs(); s.rect(850, 890, 54, 96, INK, 9, r=10); [s.circ(877, 930, 60 + 120 * ((t * 1.5 + i / 2) % 1), None, 11, 1 - (t * 1.5 + i / 2) % 1, YEL) for i in range(2)]; s.tag('RING RING!', 790, 690, YEL, 96, OUT, back((t - d * .45) / .25) * (1 + .04 * math.sin(t * 40)), .05)
    # ---------------------------------------------------------------- 3: tuvalet / klon
    def toilet(s, x, y, k, t, green=1, lid=1):
        s.sv(x, y, k); s.circ(0, 10, 240, (0, 0, 0), 0, a=.35, ry=26); s.rect(-170, -560, 340, 250, (238, 244, 250), 14, r=24); s.rect(-190, -590, 380, 54, WHT, 13, r=18); s.rect(90, -520, 70, 30, STEEL, 8, r=10)
        if lid: s.circ(0, -360, 176, (222, 230, 240), 13, ry=130)
        s.poly([(-176, -260), (176, -260), (110, -90), (130, 0), (-130, 0), (-110, -90)], (238, 244, 250), 14); s.circ(0, -262, 196, WHT, 14, ry=66)
        if green: s.glow(0, -300, 420, SLIME, .7 + .1 * math.sin(t * 8))
        s.circ(0, -262, 146, SLIME if green else CYA, 11, ry=42); [s.circ(0, -262, 146 * (1 - ((t * .8 + i / 3) % 1)), None, 7, ry=42 * (1 - ((t * .8 + i / 3) % 1)) + .1, line=SLD) for i in range(3)]; s.rs()
    def restroom(s, t, green=1):
        s.rect(-300, -200, 1800, 2400, (30, 82, 92), 0)
        for yy in range(480, 1330, 110): [s.rect(xx, yy, 102, 102, (50, 120, 126) if (xx + yy) // 110 % 2 else (42, 106, 114), 0, r=6) for xx in range(-60, 1160, 110)]
        s.rect(-300, 1330, 1800, 900, (74, 84, 104), 12)
    def flush_hook(s, t, d):
        s.cam(1.0 + .15 * ez(t / d), cy=1050); s.restroom(t); s.rays(SLIME, 540, 1080, a=.1, t=t); s.toilet(540, 1400, 1.25, t); y = 1000 - 40 * abs(math.sin(t * 5)); q = back((t + .15) / .35)
        s.c.save(); s.c.rectangle(-200, -200, 1500, 1284); s.c.clip(); s.man(540, y + 300 - 110 * q, 1.0, (70, 200, 110), hair=(40, 120, 70), skin=(150, 236, 160), mouth=1, arms=((-170, -200, -190 + 20 * math.sin(t * 13), -360), (170, -200, 190 - 20 * math.sin(t * 13), -360)), legs=False); s.c.restore()
        [s.circ(540 + 300 * math.cos(i * 2.2 + 1), 1060 - ((t * 260 + i * 97) % 420), 12 + i % 3 * 6, SLIME, 7) for i in range(7)]; s.ring(540, 940, 330, t + .5)
    def flush_map(s, t, d):
        z = ez(t / (d * .7)); s.cam(1 + .18 * z, cx=640, cy=950); s.rect(-500, -300, 2200, 2700, (44, 150, 186), 0); [s.line([(x, y + 7 * math.sin(t * 3 + x)), (x + 70, y + 7 * math.sin(t * 3 + x + 1))], WHT, 7, .4) for x, y in ((80, 640), (880, 1240), (500, 620), (860, 660), (620, 1360), (60, 860))]
        I = [(60, 1330), (120, 1160), (300, 1080), (440, 1140), (470, 1260), (360, 1400), (160, 1420)]; s.poly(I, (244, 214, 150), 13); s.poly([(x * .8 + 54, y * .8 + 250) for x, y in I], (120, 186, 110), 0); s.line([(420, 1150), (690, 950)], OUT, 36); s.line([(420, 1150), (690, 950)], (240, 232, 210), 20); s.circ(740, 910, 130, (244, 214, 150), 13, ry=84); s.circ(740, 905, 94, (120, 186, 110), 0, ry=56); s.rect(700, 850, 90, 60, WHT, 9); s.poly([(686, 850), (745, 806), (804, 850)], (206, 96, 84), 9); s.palm(840, 930, 110, .4, 5 * math.sin(t * 2))
        s.tag('KEY LENTO', 260, 1250, WHT, 64, OUT); s.tag('CORSAIR KEY', 750, 1050, YEL, 72, OUT, back((t - d * .3) / .3)); s.pin(745, 850 - 200 * (1 - back(t / .35)), 1.0)
    def poster(s, x, y, k, rot=0):
        s.sv(x, y, k, rot=rot); s.rect(-240, -330, 480, 660, (255, 226, 92), 13); s.text("DON'T", 0, -252, 130, INK, maxw=420); s.text('FLUSH!', 0, -140, 150, RED, maxw=430); s.sv(-90, 190, .42); s.toilet(0, 0, 1, 0, 0); s.rs(); s.line([(-180, 200), (0, -40)], RED, 24); r = random.Random(5); s.rect(40, 30, 170, 170, WHT, 9); [s.rect(52 + i * 21, 42 + j * 21, 20, 20, INK, 0) for i in range(7) for j in range(7) if r.random() < .5 or (i < 2 and j < 2)]; s.rs()
    def flush_poster(s, t, d):
        s.cam(1.0 + .08 * t / d, cy=980); s.restroom(t); s.poster(400, 960, 1.1, -.03); q = ez(t / (d * .4)); x, y = 900 - 210 * q, 1300 - 190 * q; s.phonep(x, y, .72, .08, (200, 250, 240)); s.sv(x, y, .72, rot=.08); s.sv(0, -20, 1.3); r = random.Random(5); s.rect(-85, -85, 170, 170, WHT, 8); [s.rect(-73 + i * 21, -73 + j * 21, 20, 20, INK, 0) for i in range(7) for j in range(7) if r.random() < .5 or (i < 2 and j < 2)]; s.rs(); yy = -130 + 220 * abs(math.sin(t * 3)); s.line([(-140, yy), (140, yy)], RED, 11); s.rs(); s.tag('SCANNED', x, y + 130, GRN, 62, OUT, back((t - d * .65) / .25), -.05)
    def flush_text(s, t, d):
        s.cam(1.0 + .06 * t / d, cy=980); s.grad([(0, hx('2a0a3a')), (.5, hx('b02a6a')), (1, hx('2a0a3a'))]); s.rays(PINK, t=t); s.phonep(540, 1010, 1.25, 0, (36, 30, 70)); k = back(t / .3); s.sv(480, 790, k); s.rect(-130, -62, 290, 124, (96, 100, 140), 10, r=28); s.text('JOIN US?', 15, 2, 78, WHT); s.rs(); q = back((t - d * .5) / .25)
        if q > .1: s.sv(600, 970, q); s.rect(-130, -72, 260, 144, GRN, 11, r=30); s.text('TRUTH', 0, 2, 110, OUT); s.rs()
        elif t > .3: [s.circ(560 + i * 40, 970 - 14 * abs(math.sin(t * 9 + i)), 13, WHT, 6) for i in range(3)]
        [s.rect(375 + i * 84, 1160 + j * 74, 74, 62, (84, 80, 124), 7, r=10) for i in range(4) for j in range(3)]
    def merle(s, x, y, k, t, arms=REST, mouth=1, **kw):
        s.man(x, y, k, (238, 244, 250), (90, 86, 110), (236, 236, 240), arms, mouth=mouth, **kw); s.sv(x, y, k); [s.circ(sd * 72, -350, 34, (236, 236, 240), 9) for sd in (-1, 1)]; s.line([(0, -228), (0, 12)], OUT, 7); s.poly([(-34, -230), (0, -180), (34, -230)], (110, 200, 120), 8); [s.circ(sd * 30, -318, 27, (210, 250, 255), 8) for sd in (-1, 1)]; [s.circ(sd * 30 + 5 * math.sin(t * 7), -316, 8, INK, 0) for sd in (-1, 1)]; s.line([(-4, -318), (4, -318)], OUT, 8); s.rs()
    def flush_merle(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=1000); s.grad([(0, hx('3a1230')), (.6, hx('e07a3a')), (1, hx('3a1230'))]); s.rect(-300, 560, 1800, 90, RED, 12); [s.rect(-60 + i * 180, 560, 90, 90, WHT, 0) for i in range(8)]; s.rect(40, 690, 430, 130, (255, 226, 92), 12, r=20); s.text("FRANK'S WAFFLES", 255, 757, 80, RED, maxw=390); s.merle(660, 1230, 1.25, t, ((-160, -150, -210, -270 + 20 * math.sin(t * 9)), (150, -140, 190, -260 - 20 * math.sin(t * 9)))); s.rect(-300, 1210, 1800, 60, (246, 236, 214), 13); s.rect(-300, 1270, 1800, 900, (170, 60, 60), 13)
        s.circ(260, 1200, 170, WHT, 11, ry=34); s.circ(260, 1160, 130, (150, 90, 40), 0, ry=48); s.circ(260, 1140, 130, (232, 168, 78), 12, ry=48); [s.line([(260 + a, 1104 + abs(a) * .1), (260 + a, 1178 - abs(a) * .1)], (176, 112, 48), 9) for a in (-70, -24, 24, 70)]; s.line([(150, 1140), (370, 1140)], (176, 112, 48), 9); s.rect(236, 1108, 48, 34, YEL, 8, r=6); s.tag('DR. MERLE', 850, 720, WHT, 66, OUT, back((t - .3) / .3), .05)
    def helix(s, x, y, k, t, n=14, L=620):
        s.sv(x, y, k); P = [(i * L / n - L / 2, math.sin(i * .8 + t * 3)) for i in range(n + 1)]
        [(s.line([(xx, v * 90), (xx, -v * 90)], OUT, 20), s.line([(xx, v * 90), (xx, 0)], PINK, 10), s.line([(xx, 0), (xx, -v * 90)], YEL, 10)) for xx, v in P]
        for sg, cc in ((1, CYA), (-1, WHT)): p = [(xx, sg * v * 90) for xx, v in P]; s.line(p, OUT, 34); s.line(p, cc, 18)
        s.rs()
    def flush_dna(s, t, d):
        s.cam(1.0 + .08 * t / d, cy=1000); s.rect(-300, -200, 1800, 2500, (28, 40, 52), 0); [s.rect(-80 + (r % 2) * 80 + i * 160, 470 + r * 80, 150, 70, (40, 56, 70), 0, r=6) for r in range(13) for i in range(-1, 8)]; s.circ(540, 980, 430, (70, 84, 104), 15); s.circ(540, 980, 360, (10, 26, 30), 12); s.glow(540, 980, 420, SLIME, .5); s.helix(540, 920 + 20 * math.sin(t * 3), 1.05, t); s.c.save(); s.c.arc(540, 980, 354, 0, 2 * PI); s.c.clip(); s.poly([(100, 1150 + 0)] + [(100 + i * 60, 1150 + 14 * math.sin(t * 4 + i)) for i in range(16)] + [(1000, 1500), (100, 1500)], SLIME, 11); s.c.restore(); s.poly([(300, 1290), (780, 1290), (860, 2000), (220, 2000)], SLIME, 12); s.tag('YOUR DNA?', 540, 1250, YEL, 92, OUT, back((t - d * .45) / .3), -.04)
    def flush_plant(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=1000); s.rect(-300, -200, 1800, 2500, (36, 62, 66), 0); [(s.line([(x, -100), (x, 2000)], OUT, 84), s.line([(x, -100), (x, 2000)], (70, 110, 110), 58)) for x in (30, 1050)]; s.rect(130, 600, 820, 760, STEELD, 15, r=24); s.rect(166, 636, 788 - 40, 688, STEEL, 9, r=14); n = int(ez(t / (d * .55)) * 6.9)
        for i in range(6): x, y = 290 + (i % 3) * 170, 770 + (i // 3) * 190; on = i < n; s.glow(x, y, 130, SLIME if on else RED, .7); s.circ(x, y, 58, SLIME if on else RED, 12); s.circ(x - 18, y - 20, 13, WHT, 0, a=.8)
        q = ez((t - d * .62) / .3); s.rect(800, 730, 70, 440, (40, 44, 64), 11, r=30); ly = 790 + 300 * q; s.line([(835, 950), (835, ly)], OUT, 44); s.line([(835, 950), (835, ly)], (220, 226, 240), 24); s.circ(835, ly, 58, RED, 12); s.rect(220, 1130, 480, 120, (20, 26, 40), 11, r=14); s.text('OPEN' if q > .9 else 'LOCKED', 460, 1192, 104, SLIME if q > .9 else RED)
    def flush_chamber(s, t, d):
        s.cam(1.0 + .08 * ez(t / d), cy=1050); s.lab2(t); h = d * .45; a = t < h
        A = ((-90, -140, -110, -240), (90, -140, 110, -240)); q = ez((t - h * .55) / (h * .4)) if a else 0; q2 = ez((t - h - (d - h) * .5) / ((d - h) * .45)) if not a else 0
        who = (lambda x, y: s.merle(x, y + 260 * q, .95 * (1 - .8 * q), t, A, rot=q * 5)) if a else (lambda x, y: s.man(x, y + 260 * q2, .95 * (1 - .8 * q2), JS, mouth=1, arms=A, rot=q2 * 5, **J))
        s.tank(540, 1400, 1.3, t, who, SLIME); Q = q if a else q2
        if Q > 0: [s.circ(540, 1290 - i * 70, 150 - i * 6, None, 12, .7 * Q, WHT, 30) for i in range(7)]
        s.rect(850, 1130, 160, 270, STEELD, 12, r=14); s.circ(930, 1200 + (12 if Q > 0 else 0), 54, RED, 12); s.tag('FLUSH!', 860, 1000, YEL, 84, OUT, 1 if Q > 0 else 0, .06); s.tag('MERLE' if a else 'YOU', 190, 800, WHT if a else PINK, 92, OUT, back((t if a else t - h) / .25), -.06); s.line([(290, 830), (360, 880)], WHT, 12)
    def flush_wake(s, t, d):
        s.cam(1.0 + .06 * t / d, cy=1000); s.grad([(0, hx('ff9a6a')), (.5, hx('ffd59a')), (1, hx('ffd59a'))]); s.rays(YEL, 200, 820, a=.2, t=t); s.rect(70, 640, 330, 360, (190, 236, 250), 14); s.circ(200, 800, 70, YEL, 0); s.line([(235, 640), (235, 1000)], OUT, 10); s.rect(-300, 1350, 1800, 900, (170, 110, 90), 12); s.rect(150, 1180, 860, 150, WHT, 13, r=30); s.rect(960, 1000, 50, 380, WOODD, 11, r=14); s.rect(140, 1120, 50, 260, WOODD, 11, r=14); s.man(560, 1215, 1.1, JS, mouth=1, legs=False, arms=((-170, -210, -190, -370), (170, -210, 190, -370)), **J); s.poly([(180, 1190), (420, 1160), (700, 1170), (980, 1190), (980, 1350), (180, 1350)], (90, 190, 230), 13)
        [s.circ(x + 6 * math.sin(t * 3), 1120 + y, r, SLIME, 7) for x, y, r in ((470, -40, 14), (640, -120, 18), (520, -130, 10))]; q = ez((t - d * .3) / (d * .35)); s.rect(430, 590, 560, 96, (18, 26, 40), 13, r=44); s.rect(446, 606, 300 + 228 * q, 64, GRN, 0, r=30); s.rect(700, 606, 274 * q, 64, YEL, 0, r=30) if q > .25 else None; s.text('STAMINA', 710, 641, 66, WHT, 5, line=OUT); s.tag('+MAX', 880, 740, YEL, 84, OUT, back((t - d * .6) / .3), .06)
    def flush_bunker(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cy=1050); s.forest(t, 1330); s.poly([(60, 1380), (170, 760), (910, 760), (1020, 1380)], (112, 120, 132), 15); s.rect(230, 860, 340, 520, (58, 70, 84), 14); [s.line([(240, 950 + i * 110), (560, 950 + i * 110)], (40, 50, 64), 11) for i in range(4)]; s.circ(400, 1130, 62, STEEL, 12); [s.line([(400, 1130), (400 + 56 * math.cos(a + t * 2), 1130 + 56 * math.sin(a + t * 2))], OUT, 11) for a in (0, 2.1, 4.2)]
        s.rect(630, 860, 320, 460, (40, 44, 64), 14, r=24); s.rect(660, 890, 260, 110, (16, 40, 30), 10, r=10); n = int(cl((t - d * .5) / (d * .3)) * 4.2); s.text('3612'[:n] + '-' * (4 - n), 790, 947, 112, SLIME)
        for i in range(9): x, y = 708 + (i % 3) * 82, 1052 + (i // 3) * 84; hit = n and str(i + 1) == '3612'[min(n, 4) - 1]; s.rect(x - 34, y - 34, 68, 68, YEL if hit else (200, 208, 224), 8, r=12); s.text(str(i + 1), x, y + 2, 56, OUT)
    def flush_bodies(s, t, d):
        s.cam(1.0 + .12 * ez(t / d), cy=1060); s.bunkerbg(t); s.rect(-300, 950, 1800, 1400, (30, 84, 66), 13); [s.line([(x, y + 6 * math.sin(t * 2 + x)), (x + 90, y + 6 * math.sin(t * 2 + x + 1))], SLIME, 7, .5) for x, y in ((60, 1030), (800, 1010), (500, 1390), (120, 1350), (860, 1370), (420, 1010))]
        for x, y, r, kw in ((260, 1130, 1.5, dict(shirt=(90, 110, 120), hair=(60, 60, 70))), (880, 1290, -1.5, dict(shirt=(100, 90, 130), hair=(170, 170, 180)))): s.man(x + 120 * (1 if r > 0 else -1) * -1, y + 10 * math.sin(t * 2 + x), .7, rot=r, skin=(150, 176, 160), pants=(60, 70, 90), **kw)
        q = ez((t - d * .4) / .35); s.glow(560, 1180, 420, YEL, .55 * q); s.man(400, 1210 + 8 * math.sin(t * 2), .95, JS, rot=1.45, mouth=0, **J); s.ring(705, 1172, 120, t - d * .55) if t > d * .55 else None; s.tag('THAT\'S... ME?', 540, 790, YEL, 96, OUT, back((t - d * .6) / .3), -.04)
    def flush_end(s, t, d):
        s.cam(1.0 + .07 * ez(t / d), cy=1000); s.restroom(t); s.man(270, 1210, 1.1, JS, mouth=2, arms=((-120, -90, -120, 20), (150, -150, 130, -270)), **J); s.man(810, 1210, 1.1, JS, mouth=2, arms=((-150, -150, -130, -270), (120, -90, 120, 20)), **J); s.glow(810, 1000, 330, SLIME, .4 + .2 * math.sin(t * 9)); s.toilet(540, 1400, .6, t); s.tag('?', 540, 700 + 12 * math.sin(t * 6), YEL, 190, OUT, back((t - .3) / .3)); [s.circ(810 + x, 1100 + y, 13, SLIME, 7) for x, y in ((-60, -190), (70, -120), (-20, -40))]
gart.G = G7
if __name__ == '__main__': gart.render(sys.argv[1], len(sys.argv) > 2)
