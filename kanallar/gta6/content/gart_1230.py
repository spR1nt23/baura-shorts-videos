"""2026-12-30 sahneleri (gart.py + gart_1228.py + gart_1229.py üstüne). usage: gart_1230.py short1 [preview]"""
import cairo, math, random, sys
import gart, gart_1229
from gart import *
from gart_1229 import SKIN, GUNL
AL, ALD = (150, 236, 140), (92, 176, 100)
PUR = (190, 120, 255)
SN, SND, SNB = (150, 160, 84), (96, 92, 52), (226, 214, 150)
MAR = (156, 44, 66)
class G4(gart_1229.G3):
    def rays(s, cc, cx=540, cy=950, a=.09, n=12, t=0):
        for i in range(n): v = i * 2 * PI / n + t * .3; s.poly([(cx, cy), (cx + 1700 * math.cos(v), cy + 1700 * math.sin(v)), (cx + 1700 * math.cos(v + PI / n), cy + 1700 * math.sin(v + PI / n))], cc, 0, a=a)
    # ---------------------------------------------------------------- 1: uzaylı
    def ufo(s, x, y, k, t, beam=0, by=700):
        if beam:
            g = cairo.LinearGradient(0, y, 0, y + by); g.add_color_stop_rgba(0, .7, 1, .75, .75 * beam); g.add_color_stop_rgba(1, .7, 1, .75, .12 * beam)
            s.c.new_path(); s.c.move_to(x - 90 * k, y + 30 * k); s.c.line_to(x + 90 * k, y + 30 * k); s.c.line_to(x + 270 * k, y + by); s.c.line_to(x - 270 * k, y + by); s.c.close_path(); s.c.set_source(g); s.c.fill()
        s.glow(x, y, 420 * k, GRN, .4); s.sv(x, y + 8 * math.sin(t * 3), k, rot=.04 * math.sin(t * 2.3))
        s.c.new_path(); s.c.arc(0, -30, 125, PI, 0); s.c.close_path(); s.fs((170, 230, 250), 11); s.c.new_path(); s.c.arc(-20, -40, 80, PI * 1.05, PI * 1.45); s.fs(None, 11, line=WHT)
        s.circ(0, 0, 300, (150, 158, 186), 12, ry=72); s.circ(0, -16, 230, (190, 198, 220), 0, ry=36); s.circ(0, 44, 110, (120, 255, 150), 9, ry=22)
        for i in range(7): a = PI * (i + .5) / 7; s.circ(-255 * math.cos(a), 6 + 38 * math.sin(a), 17, YEL if (i + int(t * 6)) % 3 else RED, 6)
        s.rs()
    def alien(s, x, y, k, t, arms=((-110, -60, -130, 20), (110, -60, 130, 20)), sad=False, legs=True, suit=None):
        s.sv(x, y, k)
        if legs: [(s.line([(sd * 30, -20), (sd * 36, 130)], OUT, 50), s.line([(sd * 30, -20), (sd * 36, 130)], AL, 30), s.circ(sd * 42, 138, 34, AL, 8, ry=17)) for sd in (-1, 1)]
        for a, sd in zip(arms, (-1, 1)): p = [(sd * 50, -130), a[:2], a[2:]]; s.line(p, OUT, 44); s.line(p, AL, 26); s.circ(a[2], a[3], 24, AL, 7)
        s.rect(-62, -170, 124, 180, AL, 11, r=50); s.circ(0, -60, 34, (190, 250, 180), 0, ry=46)
        c = s.c; c.new_path(); c.move_to(0, -160); c.curve_to(-70, -170, -150, -270, -140, -350); c.curve_to(-130, -480, 130, -480, 140, -350); c.curve_to(150, -270, 70, -170, 0, -160); s.fs(AL, 12)
        bl = (t % 2.4) > 2.28
        for sd in (-1, 1):
            c.save(); c.translate(sd * 62, -320); c.rotate(sd * .45); s.line([(-34, 0), (34, 0)], OUT, 9) if bl else (s.circ(0, 0, 40, INK, 0, ry=56), s.circ(-10, -22, 13, WHT, 0)); c.restore()
        s.line([(-24, -204), (0, -212), (24, -204)] if sad else [(-24, -216), (0, -204), (24, -216)], OUT, 8); s.rs()
    def cow(s, x, y, k):
        s.sv(x, y, k); [s.rect(lx, 20, 34, 100, WHT, 9, r=8) for lx in (-130, -80, 60, 110)]; s.rect(-160, -90, 320, 150, WHT, 11, r=60); s.circ(-60, -30, 40, INK, 0, ry=30); s.circ(60, 10, 34, INK, 0, ry=26); s.rect(130, -150, 120, 110, WHT, 10, r=36); s.rect(150, -84, 116, 48, (255, 170, 180), 8, r=22); s.circ(190, -116, 9, INK, 0); s.rs()
    def room(s):
        s.rect(-300, -200, 1800, 2400, (20, 28, 66), 0); s.glow(170, 760, 420, CYA, .35); s.rect(60, 590, 240, 300, (120, 90, 90), 12); s.rect(82, 612, 196, 256, (16, 22, 60), 8); s.circ(200, 690, 34, (250, 240, 205), 0); s.line([(180, 612), (180, 868)], OUT, 9); s.rect(-300, 1370, 1800, 900, (74, 52, 70), 11)
    def bed(s, x, y, t):
        b = 6 * math.sin(t * 2); s.rect(x - 400, y - 250, 60, 420, (130, 84, 70), 12, r=14); s.rect(x - 380, y - 20, 830, 130, (130, 84, 70), 12, r=16); s.rect(x - 370, y - 60, 810, 76, WHT, 11, r=30); s.rect(x - 340, y - 126, 260, 90, (236, 240, 252), 11, r=40)
        s.circ(x - 190, y - 160, 84, SKIN, 11, ry=78); c = s.c; c.new_path(); c.move_to(x - 268, y - 130); c.curve_to(x - 300, y - 270, x - 160, y - 280, x - 122, y - 214); c.curve_to(x - 180, y - 214, x - 226, y - 190, x - 268, y - 130); s.fs((90, 58, 44), 9)
        s.line([(x - 178, y - 170), (x - 150, y - 164)], OUT, 8); s.circ(x - 126, y - 140, 13, SKIN, 7); s.line([(x - 158, y - 112), (x - 138, y - 114)], OUT, 7)
        c.new_path(); c.move_to(x - 120, y + 20); c.curve_to(x - 130, y - 130 - b, x + 40, y - 150 - b, x + 200, y - 120 - b); c.curve_to(x + 400, y - 130, x + 450, y - 60, x + 446, y + 40); c.close_path(); s.fs(PINK, 12); s.line([(x - 60, y - 86 - b), (x - 70, y + 14)], (255, 150, 190), 13)
    def dream_hook(s, t, d, end=False):
        s.cam(1.0 + .07 * ez(t / d), cy=1000); s.room(); s.bed(560, 1290, t); [s.circ(x, y, r, WHT, 9) for x, y, r in ((440, 1050, 18), (490, 990, 28))]
        s.glow(660, 790, 480, GRN, .35)
        for ps in (0, 1): [s.circ(x, y, r + (0 if ps else 11), (18, 60, 60) if ps else OUT, 0) for x, y, r in ((420, 790, 130), (560, 700, 140), (740, 690, 150), (890, 780, 130), (800, 880, 120), (620, 890, 130), (500, 870, 110))]
        if end: s.alien(655, 905, .55, t, arms=((-130, -150, -150, -260 - 24 * math.sin(t * 9)), (110, -60, 130, 20)), legs=False)
        else:
            cd = '????' if t < .35 else '2431'
            for i in range(4): s.sv(480 + i * 117, 790 + 9 * math.sin(t * 5 + i), 1); s.rect(-50, -76, 100, 152, (10, 34, 38), 9, r=16, line=GRN); L = str((int(t * 16) + i * 3) % 4 + 1); s.text(L, 0, 2, 140, GRN); s.rs()
        [s.text('Z', 280 - i * 46, 1010 - i * 70 - 16 * math.sin(t * 3 + i), 90 + i * 24, WHT, 6, line=OUT) for i in range(3)] if end else None
    def dream_end(s, t, d): s.dream_hook(t, d, True)
    def motel(s, x, y, k):
        s.sv(x, y, k); s.rect(-300, -170, 600, 170, (236, 130, 130), 11); s.rect(-320, -196, 640, 36, WHT, 10); [(s.rect(-270 + i * 145, -120, 60, 120, (70, 110, 140), 8), s.rect(-196 + i * 145, -110, 50, 50, YEL, 7)) for i in range(4)]; s.rect(330, -400, 26, 400, (90, 90, 120), 8); s.rect(230, -470, 230, 130, (40, 30, 80), 10, r=16); s.text('MOTEL', 345, -404, 84, YEL); s.rs()
    def abduct(s, t, d):
        s.cam(1.0 + .05 * t / d, cy=1050); s.night(t, '070a20', '1c2c5e', '3a5a7a', (930, 660)); r = random.Random(2); [s.pine(-60 + i * 95, 1330, r.uniform(.8, 1.2), (16, 44, 60)) for i in range(14)]; s.rect(-300, 1320, 1800, 900, (44, 60, 58), 10); s.poly([(420, 1320), (560, 1320), (760, 2000), (200, 2000)], (120, 96, 80), 9); s.motel(800, 1330, .56)
        q = ez(t / (d * .8)); s.ufo(400, 700, .95, t, 1, 640); s.man(400, 1210 - 260 * q, .62, arms=((-150, -190, -190, -270), (150, -190, 190, -270)), mouth=1, rot=.25 * math.sin(t * 2.4)); [s.circ(400 + 130 * math.sin(i * 2.4), 1300 - ((t * 260 + i * 70) % 520), 8, (200, 255, 200), 0, a=.8) for i in range(9)]
        s.tag('2 AM', 860, 830, YEL, 110, OUT, back((t - d * .3) / .3), .06)
    def alone(s, t, d):
        b = t > d * .45; s.cam(1 + .05 * t / d, cy=1050); s.night(t, '070a20', '1c2c5e', '3a5a7a', (900, 650)); s.rect(-300, 1330, 1800, 900, (44, 60, 58), 10); c = s.c
        s.man(300, 1150, .95, mouth=0); s.man(780, 1150, .95, PUR, hair=(60, 34, 40), arms=((-120, -90, -130, 10), (120, -170, 170, -280 - 20 * math.sin(t * 10))))
        s.ufo(300, 680, .55, t, .8, 640) if b else None
        if b: k = back((t - d * .45) / .25); s.sv(780, 990, max(k, .02)); [(s.line([(-150, -190 * v), (150, 190 * v)], OUT, 74), ) for v in (-1, 1)]; [s.line([(-150, -190 * v), (150, 190 * v)], RED, 46) for v in (-1, 1)]; s.rs()
    def shiproom(s, t):
        s.grad([(0, hx('bcd6ea')), (.5, hx('eef6fc')), (1, hx('bcd0e4'))]); s.c.set_line_width(1)
        s.poly([(240, 560), (840, 560), (840, 1160), (240, 1160)], (246, 250, 255), 9, line=(150, 170, 200)); [s.line(p, (150, 170, 200), 9) for p in ([(240, 560), (-200, 200)], [(840, 560), (1280, 200)], [(240, 1160), (-200, 1700)], [(840, 1160), (1280, 1700)])]; s.glow(540, 760, 520, CYA, .35)
    def egg(s, x, y, k, t, i=0):
        s.sv(x, y, k, rot=.04 * math.sin(t * 5 + i)); s.circ(0, 90, 120, (0, 0, 0), 0, a=.16, ry=20); s.circ(0, -40, 105, (120, 206, 150), 12, ry=145); s.circ(-34, -90, 22, (200, 250, 214), 0, ry=36); [s.circ(dx, dy, r, ALD, 0) for dx, dy, r in ((40, -70, 18), (20, 20, 24), (-46, 10, 14))]; s.rs()
    def eggs(s, t, d):
        s.cam(1.12 - .1 * ez(t / d), cy=1000); s.shiproom(t); [s.egg(x, y, k, t, i) for i, (x, y, k) in enumerate(((360, 1090, .6), (730, 1090, .6), (150, 1260, 1.05), (930, 1260, 1.05)))]; q = back((t - d * .3) / .35)
        s.man(540, 1180, .95, WHT, arms=((-140, -150, -80, -300), (140, -150, 80, -300)), mouth=1); s.text('?!', 540, 660, 210, RED, 10, line=WHT) if t > d * .5 else None
    def padbox(s, x, y, k, bars, n):
        s.sv(x, y, k); s.rect(-440, -330, 880, 250, (24, 32, 60), 13, r=24); gx = -330
        for i, b in enumerate(bars):
            on = i < n; cx = -330 + i * 220
            for j in range(b):
                xx = cx + (j - (b - 1) / 2) * 40; s.glow(xx, -205, 80, CYA, .55) if on else None; s.rect(xx - 11, -275, 22, 140, (210, 250, 255) if on else (60, 90, 120), 5, r=8)
        s.rs()
    def keypad(s, t, d):
        B = (2, 4, 3, 1); n = int(cl((t - d * .3) / (d * .5)) * 4 + .01); s.cam(1 + .05 * t / d); s.shiproom(t); s.padbox(540, 990, 1, B, n); [s.tag(str(B[i]), 210 + i * 220, 960, YEL, 84, OUT, back((t - d * .3 - i * d * .125) / .2), pad=26) for i in range(4)]
        s.rect(330, 1050, 420, 330, (90, 100, 130), 13, r=26); [s.rect(362 + (i % 4) * 92, 1090 + (i // 4) * 92, 76, 76, (220, 228, 240), 8, r=14) for i in range(12)]
    def codes(s, t, d):
        s.cam(1 + .05 * t / d); s.grad([(0, hx('1a0f3c')), (.6, hx('7a2a70')), (1, hx('1a0f3c'))]); s.rays(PINK, t=t)
        for i, (nm, cd, cc) in enumerate((('YOU', '2431', GRN), ('YOUR FRIEND', '3214', CYA), ('THAT GUIDE', '1423', ORG))):
            k = back((t - .1 - i * d * .2) / .3)
            if k > 0: s.sv(540, 740 + i * 230, k, rot=(-.03, .03, -.02)[i]); s.rect(-430, -96, 860, 192, (22, 22, 50), 12, r=30, line=OUT); s.text(nm, -390, 0, 84, WHT, align=0, maxw=370); s.text(cd, 400, 4, 170, cc, align=1); s.rs()
    def airfield(s, t, d):
        q = ez(t / (d * .8)); s.cam(1.0 + .05 * t / d, cy=1050); s.night(t, '0c0a2c', '4a2a6e', 'd0706a', (160, 640)); s.rect(-300, 1330, 1800, 900, (70, 66, 88), 10); [s.rect(-100 + i * 250, 1430, 130, 16, WHT, 0) for i in range(6)]; s.rtower(920, 1340, .5, 1100, t)
        s.rect(150, 960, 610, 375, (150, 160, 180), 12); s.rect(120, 930, 670, 44, (96, 104, 130), 11); [s.line([(190 + i * 62, 980), (190 + i * 62, 1330)], (128, 138, 160), 6) for i in range(9)]; s.rect(220, 1080, 200, 255, (70, 76, 100), 10); s.rect(500, 1060, 200, 100, YEL, 9, r=8); s.text('RESTRICTED', 600, 1111, 48, OUT)
        s.rect(400, 900, 170, 36, (18, 14, 30), 10); s.glow(485, 890, 200, GRN, .7); s.poly([(570, 900), (640, 790), (660, 804), (592, 916)], (96, 104, 130), 9)
        f = ez((t - d * .55) / (d * .3)); s.c.save(); s.c.rectangle(-300, 0, 1800, 926); s.c.clip(); s.man(485, 820 + 230 * f, .55, arms=((-140, -190, -150, -290), (140, -190, 150, -290)), mouth=1); s.c.restore(); s.arrow(300, 760, .55, .7) if t < d * .55 else None
    def lab2(s, t):
        s.grad([(0, hx('0c1c30')), (1, hx('1a4a54'))]); [s.rect(x, 420, 60, 960, (20, 54, 72), 0) for x in range(-100, 1200, 130)]; s.rect(-300, 1370, 1800, 900, (50, 60, 84), 12)
    def pod(s, t, x=540, y=1370, k=1, sad=True, milk=0, open_=0):
        s.sv(x, y, k); s.rect(-240, -60, 480, 80, (120, 130, 156), 12, r=16); s.rect(-240, -790, 480, 80, (120, 130, 156), 12, r=16); s.glow(0, -380, 460, GRN, .5); s.rect(-200, -712, 400, 654, (120, 220, 170), 0, r=30, a=.25); s.rs()
        s.alien(x, y - 230 * k + 10 * math.sin(t * 2.5), 1.0 * k, t, sad=sad, arms=((-120, -140, -150, -250), (120, -140, 150, -250)) if sad else ((-130, -160, -150, -270), (130, -160, 150, -270)))
        s.sv(x, y, k); s.rect(-200, -712, 400, 654, None, 12, r=30); s.line([(-160, -640), (-160, -300)], WHT, 16, .6); [s.circ(-120 + i * 60, -90 - ((t * 200 + i * 130) % 560), 10, None, 5, line=(210, 255, 230)) for i in range(5)]; s.rs()
    def capsule(s, t, d): s.cam(1.0 + .1 * ez(t / d), cy=1050); s.lab2(t); s.pod(t); s.tag('LOCKED', 850, 760, RED, 80, WHT, back((t - d * .55) / .3), .08)
    def bottle(s, x, y, k, rot=0): s.sv(x, y, k, rot=rot); s.poly([(-50, -190), (50, -190), (56, -100), (110, -20), (110, 220), (-110, 220), (-110, -20), (-56, -100)], (226, 244, 252), 13); s.poly([(-100, 0), (100, 0), (100, 210), (-100, 210)], WHT, 0); s.rect(-62, -240, 124, 56, RED, 11, r=12); s.rect(-110, 40, 220, 100, CYA, 9); s.text('MILK', 0, 92, 92, WHT, 5, line=OUT); s.rs()
    def milk(s, t, d):
        s.cam(1 + .08 * t / d); s.grad([(0, hx('1c6fb8')), (.6, hx('7fd0f0')), (1, hx('1c6fb8'))]); s.rays(WHT, a=.16, t=t); s.cow(240, 1260, .8); s.alien(860, 1290, .7, t); k = max(.02, back((t - .05) / .35)); s.bottle(540, 930, 1.35 * k, .1 * math.sin(t * 5))
    def home(s, t, d):
        s.cam(1.0 + .04 * t / d, cy=1050); s.night(t, '0c0a2c', '3a2468', '7a4a8a', (900, 650)); s.rect(-300, 1330, 1800, 900, (60, 56, 80), 10); q = ez((t - d * .3) / (d * .65)); s.ufo(480, 700 , .9, t, 1, 640); s.alien(480, 1230 - 330 * q, .55, t, arms=((-120, -60, -130, 20), (120, -160, 170, -270 - 30 * math.sin(t * 12))))
        s.man(860, 1220, .72, arms=((-150, -170, -180, -290 + 26 * math.sin(t * 11)), (120, -90, 130, 10)))
    def boost(s, t, d):
        s.cam(1 + .05 * t / d); s.grad([(0, hx('14203c')), (.6, hx('2a5a7a')), (1, hx('14203c'))]); s.rays(YEL, t=t)
        for i, (nm, cc) in enumerate((('HEALTH', GRN), ('STAMINA', CYA), ('FOCUS', YEL))):
            k = back((t - .1 - i * d * .12) / .3); y = 760 + i * 215
            if k <= 0: continue
            s.sv(540, y, k); s.rect(-440, -84, 880, 168, (22, 24, 50), 12, r=30); s.text(nm, -400, -34, 62, WHT, align=0); s.rect(-404, 10, 808, 48, (60, 66, 100), 7, r=20); f = .6 + .4 * ez((t - d * .4 - i * .12) / .5); s.rect(-404, 10, 808 * f, 48, cc, 7, r=20); s.tag('MAX UP', 300, -40, cc, 52, OUT, back((t - d * .55 - i * .1) / .25)); s.rs()
    # ---------------------------------------------------------------- 2: yılan
    def snakep(s, pts, w, t=0, head=1, belly=None):
        """pts: kontrol noktaları, Catmull-Rom; w: kalınlık; belly: (indeks oranı, ek)"""
        P = []
        for i in range(len(pts) - 1):
            p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
            for j in range(14): u = j / 14; P.append(tuple(.5 * (2 * p1[a] + (p2[a] - p0[a]) * u + (2 * p0[a] - 5 * p1[a] + 4 * p2[a] - p3[a]) * u * u + (3 * p1[a] - p0[a] - 3 * p2[a] + p3[a]) * u ** 3) for a in (0, 1)))
        n = len(P); R = []
        for i in range(n):
            u = i / n; r = w * (.18 + .82 * min(1, u * 3.2))
            if belly: r += belly[1] * math.exp(-((u - belly[0]) / .1) ** 2)
            R.append(r)
        [s.circ(x, y, r + 11, OUT, 0) for (x, y), r in zip(P, R)]; [s.circ(x, y, r, SN, 0) for (x, y), r in zip(P, R)]; [s.circ(x, y + r * .42, r * .5, SNB, 0, a=.5) for (x, y), r in zip(P, R)]
        for i in range(5, n - 4, 6): x, y = P[i]; r = R[i]; s.circ(x, y - r * .3, r * .46, SND, 0, ry=r * .34); s.circ(x, y - r * .3, r * .2, SN, 0)
        return P[-1]
    def shead(s, x, y, k, t, mouth=0, rot=0, face=1):
        s.sv(x, y, k, k * face, rot); c = s.c
        if mouth: s.poly([(0, 40), (150, 30 + 70 * mouth), (210, 60 + 80 * mouth), (120, 110 + 80 * mouth), (-30, 90)], SNB, 12)
        else: s.line([(200, 20), (290, 26 + 8 * math.sin(t * 20)), (330, 0)], RED, 11); s.line([(290, 26), (330, 50)], RED, 11)
        c.new_path(); c.move_to(-70, -70); c.curve_to(20, -120, 130, -90, 220, -20); c.curve_to(250, 20, 220, 50, 150, 56); c.curve_to(60, 70, -20, 80, -80, 70); c.close_path(); s.fs(SN, 12); s.poly([(-50, -50), (40, -76), (20, -40), (-50, -20)], SND, 0); s.circ(196, -4, 7, INK, 0)
        s.circ(92, -44, 27, YEL, 9); s.circ(96, -44, 8, INK, 0, ry=21); s.line([(60, -78), (126, -62)], OUT, 12); s.rs()
    def legsout(s, x, y, k, t, rot=0, kick=1):
        s.sv(x, y, k, rot=rot)
        for sd in (-1, 1): f = 14 * math.sin(t * 9 + sd) * kick; p = [(-30, sd * 34), (120, sd * 42), (240, sd * 46 + f)]; s.line(p, OUT, 74); s.line(p, SKIN, 50); s.line(p[:2], (90, 190, 230), 52); s.sv(262, sd * 46 + f, 1); s.rect(-22, -34, 52, 78, PINK, 10, r=14); s.rect(24, -34, 18, 78, WHT, 8, r=6); s.rs()
        s.rs()
    def armstick(s, x, y, t, k=1, rot=0):
        s.sv(x, y, k, rot=rot); p = [(-20, 40), (110, -30), (200, -110)]; s.line(p, OUT, 58); s.line(p, SKIN, 36); s.line([(180, -80), (390, -330)], OUT, 26); s.line([(180, -80), (390, -330)], (60, 64, 86), 12); s.circ(200, -108, 34, SKIN, 9); s.line([(388, -326), (410, -350)], RED, 24); s.sv(424, -376, 1, rot=.3); s.poly([(-58, -14), (-58, 34), (58, 34), (58, -14)], WHT, 10); s.rs(); s.rs()
    def bogland(s, t, night=0, y0=1240):
        s.swamp(t, night, y0 - 130); s.cypress(70, y0 + 20, .95); s.cypress(1020, y0 + 10, .85); s.rect(-300, y0, 1800, 1200, (92, 104, 62) if not night else (36, 66, 58), 11); r = random.Random(8); [s.line([(x, y), (x + 12 * math.sin(t * 2 + x), y - 46)], (130, 146, 80) if not night else (60, 110, 84), 10) for x, y in [(r.uniform(-100, 1180), r.uniform(y0 + 30, y0 + 240)) for _ in range(26)]]
    def eaten(s, t, kick=1, stick=True):
        x, y = s.snakep([(1010, 1330), (900, 1240), (740, 1330), (560, 1240), (380, 1310), (170, 1220), (150, 1040), (330, 930), (500, 950)], 62, t, belly=(.55, 34)); s.legsout(650, 995, .95, t, .14, kick); s.armstick(770, 1080, t, .85, -.25); s.shead(560, 950, 1.35, t, 1.0)
    def snake_hook(s, t, d): s.cam(1.0 + .06 * ez(t / d), -85, 0, cx=560, cy=1000); s.bogland(t); s.eaten(t)
    def snake_end(s, t, d):
        s.cam(1.0, cy=1000); s.bogland(t, 1); x = 150 * ez(t / d); s.snakep([(-60, 1330), (120, 1230), (300, 1330), (480, 1240), (600, 1050), (440, 880), (510, 760)], 66, t); s.shead(560 + 20 * math.sin(t * 2), 740, 1.6 + .25 * ez(t / d), t, 0, .12 * math.sin(t * 3))
    def nomark(s, t, d):
        s.cam(1.03 + .06 * t / d); s.rect(-500, -300, 2200, 2700, (120, 180, 120), 0); s.poly([(-300, 1250), (300, 1050), (620, 1200), (1400, 900), (1400, 1080), (640, 1360), (280, 1220), (-300, 1420)], (80, 170, 200), 11); [(s.line(p, OUT, 42), s.line(p, (240, 232, 210), 26)) for p in ([(200, 300), (330, 2000)], [(-200, 760), (1300, 640)], [(820, 300), (760, 2000)])]; [s.circ(x, y, 40, (70, 140, 90), 8) for x, y in ((520, 720), (600, 760), (930, 780), (110, 960), (960, 1240), (480, 1420))]
        s.pin(540, 1080, 2.0, (150, 156, 176)); k = back((t - d * .4) / .25)
        if k > 0: s.sv(540, 900, k); s.circ(0, 0, 270, None, 60); s.line([(-190, -190), (190, 190)], OUT, 60); s.circ(0, 0, 270, None, 36, line=RED); s.line([(-190, -190), (190, 190)], RED, 36); s.rs()
    def swampmap(s, t, d):
        s.cam(1.0 + .05 * t / d); s.swamp(t, 0, 1150); s.cypress(40, 1260, 1.0); s.cypress(1050, 1270, 1.05); q = ez(t / d); x = 300 + 260 * q; y = 1330
        s.poly([(x - 230, y + 26), (x + 190, y + 26), (x + 260, y - 50), (x - 240, y - 50)], (230, 236, 240), 11); s.circ(x - 200, y - 130, 86, (180, 190, 205), 11); [s.line([(x - 200, y - 130), (x - 200 + 76 * math.cos(t * 30 + a), y - 130 + 76 * math.sin(t * 30 + a))], OUT, 11) for a in (0, 2.1, 4.2)]; s.man(x + 40, y - 40, .75, legs=False); s.rect(x - 60, y - 60, 300, 70, (230, 236, 240), 11, r=8)
        k = back((t - d * .3) / .3); s.sv(760, 800, max(k, .02)); s.rect(-16, 90, 32, 260, (110, 80, 66), 9); s.rect(-240, -100, 480, 200, (60, 110, 90), 12, r=20); s.text('PELICAN RIVER', 0, -30, 88, WHT, maxw=430); s.text('MARIANA COUNTY', 0, 50, 62, YEL); s.rs()
    def belly(s, t, d):
        s.cam(1.0 + .08 * ez(t / d), cy=1050); s.bogland(t); b = 8 * math.sin(t * 3); x, y = s.snakep([(-160, 1200), (0, 1290), (200, 1190), (420, 1140), (640, 1160), (800, 1210), (880, 1120)], 58, t, belly=(.6, 120 + b)); s.shead(900, 1080, 1.05, t, 0, -.2); s.ring(505, 1140, 250, t - d * .35, 215) if t > d * .35 else None
    def stick(s, t, d):
        z = 1.18 + .1 * ez(t / d); s.cam(z, -250, 90, cx=620, cy=960); s.bogland(t); s.eaten(t, .3); s.ring(1040, 681, 95, t - .35) if t > .35 else None
    def phonep(s, x, y, k, rot=0, scr=None): s.sv(x, y, k, rot=rot); s.rect(-190, -350, 380, 700, (36, 34, 54), 14, r=50); s.rect(-160, -306, 320, 612, scr or (30, 60, 100), 6, r=22); s.rs()
    def grass(s, t, y, n=24, h=260, cc=(84, 130, 62), seed=3): r = random.Random(seed); [s.poly([(x - 26, y + 300), (x + 26 * math.sin(t * 2 + x), y - r.uniform(.5, 1) * h), (x + 30, y + 300)], tuple(int(v * r.uniform(.75, 1.15)) for v in cc), 8) for x in [r.uniform(-60, 1140) for _ in range(n)]]
    def phone(s, t, d):
        s.cam(1.0 + .13 * ez(t / d), cy=1020); s.rect(-300, -200, 1800, 2400, (58, 84, 52), 0); s.grass(t, 900, 26, 420, (62, 96, 54), 1); s.glow(540, 1020, 560, CYA, .5); s.phonep(540, 1030, .82, .35); s.sv(540, 1030, .82, rot=.35); s.text('REC', 20, -230, 90, WHT); s.circ(-90, -230, 26, RED, 0) if math.sin(t * 9) > 0 else None; s.poly([(-60, -70), (90, 20), (-60, 110)], WHT, 9); s.rs(); s.grass(t, 1390, 22, 240)
        s.ring(540, 1020, 330, t - d * .5) if t > d * .5 else None
    def play(s, t, d):
        s.cam(1 + .06 * t / d); s.grad([(0, hx('12142e')), (1, hx('3a2050'))]); s.glow(540, 960, 760, PINK, .4); s.phonep(540, 990, 1.12, .03 * math.sin(t * 3), (90, 170, 200)); p = .1 * math.sin(t * 10); s.sv(540, 970, 1 + p); s.circ(0, 0, 130, WHT, 12); s.poly([(-40, -66), (76, 0), (-40, 66)], RED, 9); s.rs()
        s.line([(400, 1270), (680, 1270)], WHT, 12, .6); s.line([(400, 1270), (430 + 60 * t / d, 1270)], RED, 14)
        s.sv(700, 1330 - 210 * ez(t / (d * .4)), 1.1, rot=-.4); s.rect(-36, -20, 72, 260, SKIN, 11, r=34); s.rs()
    def girl(s, x, y, k, t, mood=1, look=0):
        s.sv(x, y, k); H = (246, 206, 110); s.rect(-160, -190, 320, 420, H, 12, r=120); s.rect(-170, 170, 340, 420, (90, 190, 230), 12, r=80); s.rect(-40, 90, 80, 110, SKIN, 9); s.circ(0, -30, 122, SKIN, 11, ry=136); c = s.c; c.new_path(); c.move_to(-124, -40); c.curve_to(-120, -190, 120, -190, 124, -40); c.curve_to(90, -110, 10, -110, -30, -124); c.curve_to(-60, -90, -100, -70, -124, -40); s.fs(H, 9)
        for sd in (-1, 1): s.circ(sd * 48, -26, 25, WHT, 7, ry=25 if mood == 1 else 33); s.circ(sd * 48 + look * 11, -24, 12, INK, 0); s.circ(sd * 78, 24, 18, (245, 140, 130), 0, a=.5)
        if mood == 1: c.new_path(); c.move_to(-50, 32); c.curve_to(-26, 92, 26, 92, 50, 32); c.close_path(); s.fs(WHT, 8)
        else: s.circ(0, 58, 24, (110, 40, 50), 8, ry=32)
        s.rs()
    def vid(s, t, d, fn):
        s.grad([(0, hx('12142e')), (1, hx('3a2050'))]); c = s.c; c.save(); X, Y, w_, h_ = 130, 580, 820, 860; c.rectangle(X, Y, w_, h_); c.clip(); s.grad([(0, hx('2f9fe0')), (.55, hx('bfeaf4')), (1, hx('bfeaf4'))], 500, 1500); s.circ(260, 700, 60, (255, 244, 170), 0); [s.circ(100 + i * 110, 1010, 90, (90, 150, 110), 0, ry=70) for i in range(10)]; s.rect(0, 1020, 1100, 220, (70, 170, 200), 0); [s.rect(180 + i * 130 + 20 * math.sin(t * 2 + i), 1060 + (i % 3) * 40, 90, 8, WHT, 0, a=.6) for i in range(6)]; s.rect(0, 1220, 1100, 400, (120, 160, 90), 9); fn(); c.restore()
        s.rect(X, Y, w_, h_, None, 40, r=20); s.rect(X, Y, w_, h_, None, 20, r=20, line=(60, 58, 84)); s.circ(X + 62, Y + 62, 18, RED, 0) if math.sin(t * 8) > 0 else None; s.text('LIVE?' if False else 'REC', X + 96, Y + 64, 60, WHT, 5, align=0, line=OUT)
    def video1(s, t, d): s.vid(t, d, lambda: (s.girl(600 + 12 * math.sin(t * 5), 1080 + 10 * abs(math.sin(t * 6)), 1.15, t, 1, -.6), s.arrow(330, 1110 , PI * .62, .55) if t > d * .5 else None))
    def video2(s, t, d):
        def f(): s.man(420, 1190, .82, (190, 90, 70), hair=(80, 60, 54), arms=((-120, -90, -130, 10), (120, -90, 170, 10))); s.sv(670, 1270, .62); s.girl(0, -160, .72, t, 1); s.rs(); s.line([(560, 1195), (610, 1180)], SKIN, 30); [s.circ(x, 1290, 26, YEL, 7, ry=20) for x in ()]; s.sv(0, 0, 1); [s.text('*', 250 + i * 290, 760 + 14 * math.sin(t * 4 + i), 110, YEL, 5, line=ORG) for i in range(3)]; s.rs(); s.rect(0, 500, 1100, 1000, (255, 190, 120), 0, a=.22)
        s.vid(t, d, f)
    def video3(s, t, d):
        h = d * .42
        def f():
            q = ez(t / h); s.snakep([(1000, 1100), (900, 900), (940, 740 - 40 * q), (840 - 50 * q, 700)], 58, t); s.shead(790 - 50 * q, 700, 1.0 + .2 * q, t, .5 + .7 * q, .35, -1); s.girl(400, 1100, 1.05, t, 0, 1)
            if t > h: r = random.Random(int(t * 18)); s.rect(0, 400, 1100, 1300, (22, 20, 34), 0); [s.rect(0, r.uniform(580, 1440), 1100, r.uniform(4, 26), r.choice([WHT, GUNL, PINK, CYA]), 0, a=r.uniform(.15, .5)) for _ in range(22)]; s.text('NO SIGNAL', 540, 1000, 170, WHT, 8, line=OUT)
        s.cam(1.0, 12 * math.sin(t * 50) * (1 if t < h else 0), 0); s.vid(t, d, f)
    def noloot(s, t, d):
        s.cam(1 + .05 * t / d, cy=1050); s.bogland(t, 1); s.glow(540, 1050, 520, CYA, .35); s.rect(250, 1010, 580, 330, (150, 96, 66), 13, r=16); s.rect(280, 1040, 520, 90, (30, 22, 36), 10); s.poly([(250, 1010), (300, 800), (780, 800), (830, 1010)], (176, 116, 78), 13); s.rect(500, 1130, 80, 90, YEL, 10, r=10)
        x = 540 + 130 * math.sin(t * 2); y = 920 + 40 * math.sin(t * 5); f = abs(math.sin(t * 22)) + .2; [s.circ(x + sd * 20, y - 14, 24 * f, WHT, 6, ry=16) for sd in (-1, 1)]; s.circ(x, y, 14, INK, 0); s.tag('0 LOOT', 800, 720, RED, 100, WHT, back((t - d * .3) / .3), .07)
    # ---------------------------------------------------------------- 3: LIV plakası
    def bfly(s, x, y, k, t, cc=PUR):
        f = .45 + .55 * abs(math.cos(t * 7)); s.sv(x, y, k)
        for sd in (-1, 1): s.c.save(); s.c.scale(sd * f, 1); s.circ(58, -34, 52, cc, 10, ry=46); s.circ(44, 42, 36, PINK, 10, ry=34); s.circ(62, -36, 20, WHT, 0, a=.6); s.c.restore()
        s.rect(-11, -50, 22, 112, OUT, 0, r=11); [s.line([(0, -46), (sd * 26, -86)], OUT, 8) for sd in (-1, 1)]; s.rs()
    def platep(s, x, y, k, t, fl=True, rot=0):
        s.sv(x, y, k, rot=rot); s.rect(-430, -210, 860, 420, (250, 246, 232), 16, r=44); s.rect(-404, -184, 808, 368, None, 8, r=30, line=ORG); s.text('LEONIDA', 0, -128, 78, ORG); s.text('LIV', -255, 40, 250, (40, 60, 120)); s.text('AS1', 250, 40, 250, (40, 60, 120)); s.bfly(-10, 45, .82, t if fl else 0); [s.circ(sd * 350, -140, 16, GUNL, 6) for sd in (-1, 1)]; s.rs()
    def rear(s, x, y, k, t, op=0, inside=None):
        s.sv(x, y, k); D = (116, 28, 50); [s.rect(sd * 330 - 60, 150, 120, 130, (34, 32, 48), 12, r=20) for sd in (-1, 1)]
        s.poly([(-330, -160), (-250, -400), (250, -400), (330, -160)], MAR, 14)
        s.poly([(-280, -170), (-218, -366), (218, -366), (280, -170)], (70, 90, 130) if not op else (30, 22, 40), 11)
        s.rect(-430, -170, 860, 360, MAR, 14, r=50); s.rect(-450, 130, 900, 80, (70, 66, 84), 13, r=30)
        for sd in (-1, 1): s.rect(sd * 340 - 74, -120, 148, 90, RED, 11, r=14); s.rect(sd * 340 - 74 + (0 if sd > 0 else 90), -120, 58, 90, ORG, 8, r=10)
        if op: s.rect(-250, -170, 500, 190, (30, 22, 40), 12, r=10); s.glow(0, -100, 260, YEL, .5); s.sv(0, 0, 1); s.poly([(-300, -400), (-270, -400 - 240 * op), (270, -400 - 240 * op), (300, -400)], MAR, 13); s.poly([(-220, -420), (-200, -400 - 200 * op), (200, -400 - 200 * op), (220, -420)], (110, 140, 180), 9); s.rs()
        s.platep(0, 74, .34, t, False) if op else s.platep(0, 20, .5, t, False); s.rs()
    def forest(s, t, y0=1330):
        s.grad([(0, hx('2a1a50')), (.4, hx('b8507a')), (.66, hx('ffb878')), (1, hx('ffb878'))]); r = random.Random(6); [s.pine(-80 + i * 85, y0 - 10, r.uniform(1.3, 2.0), (70, 60, 96)) for i in range(16)]; [s.pine(x, y0 + 10, k, (30, 84, 80)) for x, k in ((20, 2.5), (1070, 2.6))]; s.rect(-300, y0, 1800, 900, (112, 112, 74), 10)
    def plate_hook(s, t, d): s.cam(1.0 + .08 * ez(t / d), cy=1000); s.rect(-300, -200, 1800, 2400, MAR, 0); s.rect(-300, 560, 1800, 40, (190, 70, 90), 0); s.rect(-300, 1300, 1800, 900, (60, 56, 76), 14); [s.rect(sd * 640 + 540 - 130, 780, 260, 420, RED, 14, r=30) for sd in (-1, 1)]; s.glow(540, 970, 620, YEL, .35); s.platep(540, 970, 1.08, t)
    def plate_end(s, t, d): s.cam(1.0 + .12 * ez(t / d), cy=1100); s.forest(t); s.rear(540, 1130, 1.0, t); s.ring(540, 1150, 270, t - d * .5, 150) if t > d * .5 else None
    def butterfly(s, t, d):
        z = 1 + .9 * ez((t - d * .4) / (d * .3)); s.cam(z, cy=1005); s.rect(-300, -200, 1800, 2400, MAR, 0); s.rect(-300, 1330, 1800, 900, (60, 56, 76), 14); s.platep(540, 960, 1.05, t * (1 if t > d * .4 else 0)); s.ring(275, 1000, 170, t, 150) if t < d * .4 else s.ring(540, 1000, 130, t - d * .5) if t > d * .5 else None
    def carport(s, t, d):
        s.cam(1.0 + .08 * ez(t / d), cy=1100); s.forest(t); s.rect(40, 960, 330, 380, (96, 150, 110), 12); [s.line([(44, 960 + i * 54), (366, 960 + i * 54)], (74, 120, 90), 6) for i in range(1, 7)]; s.poly([(0, 966), (205, 840), (410, 966)], (120, 80, 76), 12); s.rect(150, 1130, 110, 210, (80, 60, 70), 10)
        [s.rect(x, 940, 24, 400, (150, 110, 84), 9) for x in (430, 1000)]; s.poly([(390, 940), (450, 870), (1060, 870), (1060, 940)], (150, 156, 176), 12); s.rear(730, 1230, .52, t)
    def kelly(s, t, d):
        z = ez((t - .2) / (d * .5)); s.cam(1 + .3 * z, 0, 60 * z, cx=560, cy=900); s.rect(-500, -300, 2200, 2700, (150, 200, 140), 0); s.poly([(-300, 1300), (240, 1260), (420, 1420), (300, 2100), (-300, 2100)], (52, 140, 178), 12); [(s.line(p, OUT, 44), s.line(p, (240, 232, 210), 28)) for p in ([(100, 300), (260, 900), (480, 1300), (620, 2000)], [(-300, 800), (240, 860), (1400, 760)], [(900, 300), (860, 2000)])]; r = random.Random(9); [s.pine(r.uniform(420, 820), r.uniform(900, 1240), .42, (50, 130, 100)) for _ in range(16)]; [s.pine(r.uniform(930, 1150), r.uniform(560, 1450), .4, (60, 140, 110)) for _ in range(9)]
        s.tag('SOUTH KELLY COUNTY', 560, 1205, WHT, 56, OUT); k = back((t - d * .35) / .3); s.pin(630, 1060 - 130 * (1 - k), 1.2) if k > 0 else None
    def trunkshut(s, t, d):
        h = d * .55; q = back((t - h) / .3) if t > h else 0; s.cam(1.05 + .05 * t / d, 10 * math.sin(t * 45) * (1 if t < h else 0), 0, cy=1100); s.forest(t); s.rear(540, 1200, .92, t, q)
        if t < h: a = .22 * math.sin(t * 26); s.sv(840, 880, 1, rot=-.8 + a); s.rect(-280, -20, 460, 40, RED, 11, r=14); s.poly([(-280, -20), (-350, -56), (-360, -24), (-300, 20)], RED, 11); s.rs()
    def trunkbg(s, t, d, cc): s.cam(1.0 + .07 * t / d); s.rect(-300, -200, 1800, 2400, (44, 36, 56), 0); [s.line([(x, 0), (x, 2000)], (54, 46, 70), 22) for x in range(-60, 1200, 90)]; s.glow(540, 960, 700, cc, .55); s.rect(-300, 1350, 1800, 900, MAR, 14)
    def guitar(s, t, d):
        s.trunkbg(t, d, YEL); k = max(.02, back((t + .1) / .3)); s.sv(500, 1010, 1.12 * k, rot=.72 + .05 * math.sin(t * 5)); c = s.c; W1 = (248, 248, 252)
        s.rect(-30, -520, 60, 480, (190, 130, 84), 11, r=8); [s.line([(-28, -480 + i * 52), (28, -480 + i * 52)], (120, 80, 60), 7) for i in range(8)]; s.poly([(-34, -510), (-54, -660), (46, -690), (34, -510)], W1, 12); [s.circ(-62, -640 + i * 38, 13, GUNL, 6) for i in range(4)]
        c.new_path(); c.move_to(-40, -110); c.curve_to(-60, -40, -190, -190, -200, -50); c.curve_to(-200, 30, -130, 40, -150, 110); c.curve_to(-240, 220, -120, 330, 10, 320); c.curve_to(150, 320, 230, 210, 150, 110); c.curve_to(120, 40, 190, 0, 170, -90); c.curve_to(150, -170, 70, -40, 40, -110); c.close_path(); s.fs(W1, 14)
        s.poly([(-60, 0), (60, 0), (110, 130), (90, 250), (-40, 200), (-90, 90)], (60, 56, 84), 9); [s.rect(-50, yy, 100, 26, W1, 7, r=10) for yy in (30, 100)]; s.rect(-60, 190, 120, 34, GUNL, 9, r=6); [s.line([(xx, -640), (xx, 200)], (200, 206, 222), 4) for xx in (-16, -5, 6, 17)]; [s.circ(x, y, 15, YEL, 7) for x, y in ((112, 190), (90, 245))]; s.rs()
    def phones(s, t, d):
        s.trunkbg(t, d, PUR); k = max(.02, back((t + .1) / .3)); s.sv(540, 1000 + 8 * math.sin(t * 5), 1.15 * k, rot=.05 * math.sin(t * 6)); c = s.c
        for lw, cc in ((96, OUT), (70, PUR)): c.new_path(); c.arc(0, 0, 250, PI, 0); c.set_line_width(lw); c.set_source_rgba(*col(cc)); c.stroke()
        for sd in (-1, 1): s.rect(sd * 245 - 62, -40, 124, 230, PUR, 13, r=50); s.rect(sd * 180 - 34, -20, 68, 190, (70, 50, 100), 12, r=30); s.circ(sd * 262, 76, 28, PINK, 8)
        s.rs()
    def disc(s, t, d):
        s.trunkbg(t, d, CYA); k = max(.02, back((t + .1) / .3)); s.sv(540, 980, 1.1 * k, rot=t * 2.2); s.circ(0, 0, 290, (214, 222, 240), 14)
        for i, cc in enumerate((PINK, YEL, CYA, PUR)): a = i * PI / 2; s.c.new_path(); s.c.move_to(0, 0); s.c.arc(0, 0, 280, a, a + .5); s.c.close_path(); s.c.set_source_rgba(*col(cc, .5)); s.c.fill()
        s.circ(0, 0, 100, (240, 244, 252), 9); s.circ(0, 0, 40, (44, 36, 56), 10); s.rs()
    def notes(s, t, cc=WHT):
        for i in range(5): q = (t * .5 + i * .2) % 1; x = 160 + i * 190 + 24 * math.sin(t * 3 + i); y = 1300 - 620 * q; a = 1 - q; s.circ(x, y, 26, cc, 6, a=a, ry=20); s.line([(x + 22, y - 6), (x + 22, y - 90), (x + 60, y - 70)], cc, 11, a)
    def who(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=1000); s.grad([(0, hx('1c0f44')), (.6, hx('7a3ac0')), (1, hx('1c0f44'))]); [s.poly([(x, 380), (x + 40, 380), (x2 + 170, 1400), (x2 - 170, 1400)], cc, 0, a=.22) for x, x2, cc in ((100, 420, PINK), (940, 640, CYA), (520, 540, YEL))]; s.rect(-300, 1370, 1800, 900, (40, 24, 74), 12); K = (22, 12, 42)
        s.rect(410, 780, 260, 420, K, 0, r=110); s.circ(540, 860, 110, K, 0, ry=126); s.poly([(420, 1060), (660, 1060), (740, 1380), (340, 1380)], K, 0)
        if t < d * .5: s.sv(540, 860, 1 + .06 * math.sin(t * 9)); s.text('?', 0, 0, 180, YEL); s.rs()
        else: [s.bfly(x + 20 * math.sin(t * 2 + x), y + 16 * math.sin(t * 3 + y), k * ez((t - d * .5) / .3) + .01, t + x) for x, y, k in ((230, 800, 1.0), (860, 740, 1.2), (890, 1120, .8), (180, 1120, .7))]
        s.tag('FAN THEORY', 760, 1290, ORG, 72, OUT, back((t - d * .55) / .3), -.05)
    def licence(s, t, d):
        s.cam(1 + .06 * t / d); s.grad([(0, hx('16324e')), (.6, hx('3a90b0')), (1, hx('16324e'))]); s.rays(WHT, a=.07, t=t); s.sv(540, 960, 1, rot=-.05 + .02 * math.sin(t * 3)); s.rect(-430, -280, 860, 560, (240, 246, 250), 14, r=40); s.rect(-430, -280, 860, 130, (90, 110, 200), 12, r=40); s.text('DRIVERS LICENSE', 0, -212, 104, WHT, maxw=780); s.rect(-390, -110, 280, 350, (190, 210, 240), 10, r=12); K = (90, 70, 130); s.circ(-250, 30, 74, K, 0, ry=86); s.rect(-346, 110, 192, 126, K, 0, r=50); s.text('?', -250, 30, 110, YEL)
        for i, w in enumerate((400, 320, 360, 220)): s.rect(-60, -90 + i * 72, w, 34, (180, 194, 214), 0, r=14)
        s.bfly(330, 180, .7, t); s.rs(); s.notes(t); s.tag('#1 DEBUT HIT', 700, 1290, YEL, 1, OUT, 0)
    def radio(s, t, d):
        s.cam(1 + .06 * t / d); s.grad([(0, hx('12082a')), (.6, hx('2a6a6a')), (1, hx('12082a'))]); s.glow(540, 960, 700, GRN, .3); s.rect(90, 700, 900, 560, (60, 58, 84), 15, r=46); s.rect(330, 760, 420, 250, (14, 40, 44), 12, r=18); s.text('NOW PLAYING', 540, 815, 60, GRN); s.text('GOOD 4 U', 540, 920, 120, WHT, maxw=380)
        for x in (210, 870): p = 1 + .05 * math.sin(t * 16); s.circ(x, 880, 96 * p, (36, 34, 52), 12); s.circ(x, 880, 48 * p, GUNL, 9)
        [s.rect(160 + i * 64, 1190 - (30 + 90 * abs(math.sin(t * 7 + i * 1.3))), 44, 30 + 90 * abs(math.sin(t * 7 + i * 1.3)), (GRN, YEL, PINK)[i % 3], 0, r=6) for i in range(12)]
    def unconf(s, t, d):
        s.cam(1 + .05 * t / d); s.forest(t); s.rear(540, 1160, .9, t); s.rect(-300, -200, 1800, 2400, (20, 8, 40), 0, a=.45); s.tag('NOT CONFIRMED', 540, 900, RED, 150, WHT, 1 + 1.2 * (1 - ez((t - .25) / .2)), -.07) if t > .25 else None
gart.G = G4
if __name__ == '__main__': gart.render(sys.argv[1], len(sys.argv) > 2)
