"""2027-01-01 sahneleri (gart.py + gart_1228..1231.py üstüne). usage: gart_0101.py short1 [preview]"""
import cairo, math, random, sys
import gart, gart_1231
from gart import *
from gart_1229 import SKIN, GUNL
PUR, OR2, ORD, GOLD, GOLDD, WOOD, WOODD = (178, 108, 255), (236, 122, 48), (186, 84, 34), (232, 178, 96), (206, 146, 70), (150, 102, 70), (104, 68, 54)
HEDGE, HEDGED, LAWN, SEA1 = (44, 128, 74), (28, 92, 60), (128, 200, 110), (30, 120, 168)
LUC = dict(hair=(52, 34, 40), shirt=PINK)
class G6(gart_1231.G5):
    # ---------------------------------------------------------------- 1: ??? kutusu
    def eyebox(s, x, y, k, t, rot=0, open_=0):
        s.sv(x, y, k, rot=rot); s.circ(0, 6, 220, (0, 0, 0), 0, a=.35, ry=24)
        s.poly([(-150, 0), (-200, -230), (200, -230), (150, 0)], (246, 236, 214), 13)
        [s.poly([(-190 + i * 76, -200), (-152 + i * 76, -168), (-190 + i * 76, -136), (-228 + i * 76, -168)] if 0 < i < 5 else [(-1, -200)] * 3, c, 0) for i, c in enumerate((PINK, CYA, YEL, PUR, GRN, ORG))]
        s.poly([(-200, -230), (-140, -330), (140, -330), (200, -230)], (255, 246, 226), 13)
        c = s.c; c.save(); c.translate(0, -108); b = .12 if (t % 1.7) < .12 else 1; c.scale(1, b); c.new_path(); c.move_to(-120, 0); c.curve_to(-60, -92, 60, -92, 120, 0); c.curve_to(60, 92, -60, 92, -120, 0); c.close_path(); s.fs(WHT, 11)
        dx = 26 * math.sin(t * 2.3); s.circ(dx, 0, 52, PUR, 9); s.circ(dx, 0, 36, CYA, 0); s.circ(dx, 0, 22, INK, 0); s.circ(dx + 12, -14, 9, WHT, 0); c.restore()
        [s.line([(xx * 1.0, -196), (xx * 1.18, -218)], OUT, 9) for xx in (-80, -40, 0, 40, 80)]; s.rs()
    def inbox(s, t, hue=PUR):
        """konteyner içi + tezgâh"""
        s.grad([(0, hx('2a1026')), (.6, hx('6a2c22')), (1, hx('2a1026'))]); [s.rect(-60 + i * 104, 400, 52, 900, (128, 58, 34), 0) for i in range(12)]; s.glow(540, 960, 760, hue, .45 + .08 * math.sin(t * 5)); s.rays(hue, t=t, a=.07)
        s.rect(-300, 1240, 1800, 90, WOOD, 13); s.rect(-300, 1330, 1800, 900, WOODD, 13); [s.rect(60 + i * 330, 1330, 60, 700, WOOD, 11) for i in range(4)]
    def box_hook(s, t, d):
        s.cam(1.0 + .22 * ez(t / d), cy=1080); s.inbox(t); s.eyebox(540, 1245, 1.5, t + .3, .02 * math.sin(t * 9))
        for i in range(9): q = (t * .5 + i / 9) % 1; a = i * 2.4; s.circ(540 + (180 + 420 * q) * math.cos(a), 960 + (120 + 330 * q) * math.sin(a), 16 * (1 - q) + 3, (PINK, CYA, YEL)[i % 3], 0, a=1 - q)
    def box_end(s, t, d):
        s.cam(1.0 + .06 * ez(t / d), cy=1080); s.inbox(t); s.man(200, 1270, .95, (120, 160, 140), hair=(100, 70, 50), arms=((-120, -90, -120, 20), (150, -130, 200, -60)), legs=False); s.circ(885, 985, 86, (52, 34, 40), 10, ry=120); s.man(885, 1270, .95, arms=((-150, -130, -200, -60), (120, -90, 120, 20)), legs=False, **LUC); s.rect(-300, 1240, 1800, 90, WOOD, 13); s.eyebox(540, 1245, .95, t, .03 * math.sin(t * 9))
        s.tag('?', 540, 780 + 12 * math.sin(t * 6), YEL, 130, OUT, back((t - .3) / .3))
    def lakemap(s, z=0):
        s.rect(-500, -300, 2200, 2700, (120, 186, 122), 0); r = random.Random(4)
        c = s.c; c.new_path(); c.move_to(230, 800); c.curve_to(240, 640, 520, 600, 660, 690); c.curve_to(860, 760, 800, 960, 690, 1040); c.curve_to(560, 1130, 340, 1090, 290, 980); c.curve_to(250, 920, 220, 880, 230, 800); c.close_path(); s.fs((52, 140, 178), 13)
        [(s.line(p, OUT, 44), s.line(p, (240, 232, 210), 28)) for p in ([(900, 300), (880, 900), (760, 1180), (720, 1290), (740, 2000)], [(-300, 1330), (720, 1290), (1500, 1250)])]
        [s.pine(x, y, .42, (46, 120, 92)) for x, y in ((90, 720), (140, 900), (60, 1080), (180, 1180), (990, 780), (1010, 1010), (960, 1160), (400, 1240), (100, 600), (980, 620))]
    def box_map(s, t, d):
        z = ez(t / (d * .7)); s.cam(1 + .16 * z, cx=640, cy=1050); s.lakemap(); s.text('LAKE TALLALOKO', 500, 850, 80, WHT, 6, line=(20, 70, 100)); s.tag('MILLPORT', 480, 1330, WHT, 62, OUT, back((t - d * .55) / .3)); k = back(t / .35); s.pin(745, 1110 - 180 * (1 - k), 1.05)
    def crateb(s, x, y, w, h, cc, dark, n=8, open_=None, t=0):
        s.rect(x, y, w, h, cc, 13); [s.rect(x + 14 + i * (w - 28) / n, y + 18, (w - 28) / n * .45, h - 36, dark, 0) for i in range(n)]
    def box_yard(s, t, d):
        s.cam(1.0 + .24 * ez(t / d), cx=540, cy=1150); s.forest(t, 1330); s.crateb(-170, 960, 420, 390, (80, 120, 150), (58, 92, 120)); s.crateb(830, 960, 420, 390, (92, 130, 96), (66, 100, 74))
        s.rect(330, 900, 420, 450, OR2, 14); s.rect(370, 945, 340, 392, (24, 12, 34), 11); s.glow(540, 1160, 330, PUR, .8 + .15 * math.sin(t * 6)); s.eyebox(540, 1270, .42, t); s.rect(430, 1268, 220, 24, WOOD, 8); s.rect(450, 1292, 20, 44, WOODD, 6); s.rect(610, 1292, 20, 44, WOODD, 6)
        for sd in (-1, 1): x = 540 + sd * 210; s.poly([(x, 900), (x + sd * 130, 860), (x + sd * 130, 1400), (x, 1350)], OR2, 13); [s.line([(x + sd * q, 940 - q * .28), (x + sd * q, 1320 + q * .34)], ORD, 13) for q in (40, 85)]
        s.arrow(540, 830 + 14 * math.sin(t * 8), PI / 2, .75) if t > d * .4 else None
    def box_prompt(s, t, d):
        s.cam(1.0 + .08 * t / d, cy=1050); s.inbox(t, YEL); s.eyebox(540, 1245, 1.1, t); k = back((t - .25) / .3)
        if k > 0: s.sv(540, 690, k * (1 + .03 * math.sin(t * 7))); s.rect(-240, -90, 480, 180, (20, 16, 36), 13, r=40); s.circ(-140, 0, 56, YEL, 9); s.circ(-140, 0, 34, None, 10, line=OUT); s.text('???', 70, 4, 150, WHT); s.rs()
    def box_slam(s, t, d):
        h = d * .52; q = ez((t - h) / .16) if t > h else 0; sh = 22 * math.exp(-(t - h - .16) * 7) if t > h + .16 else 0; s.cam(1.03, sh * math.sin(t * 70), sh * math.cos(t * 57), cy=1050); s.rect(-300, -200, 1800, 2400, (40, 18, 30), 0); s.forest(t, 1240); s.pine(330, 1260, 1.6, (30, 84, 80)); s.pine(790, 1250, 1.3, (30, 84, 80))
        for sd in (-1, 1):
            x = 540 + sd * 560 * (1 - q); x2 = 540 + sd * 1000; s.poly([(x, 480), (x2, 480), (x2, 1600), (x, 1600)], OR2, 14); [s.line([(x + sd * (60 + i * 80), 500), (x + sd * (60 + i * 80), 1600)], ORD, 26) for i in range(6)]; s.rect(x + sd * 34 - 12, 520, 24, 1050, GUNL, 8)
        s.rect(-300, -200, 1800, 700, (54, 24, 34), 13); s.rect(-300, 1380, 1800, 900, (54, 32, 36), 13)
        if q >= 1: s.glow(540, 1000, 700, PUR, .4 + .1 * math.sin(t * 9)); s.tag('SLAM!', 540, 830, YEL, 170, OUT, back((t - h - .16) / .2), -.06)
        s.man(540, 1330, .95, (120, 160, 140), hair=(100, 70, 50), back_=True, legs=False, arms=((-130, -160, -100, -300), (130, -160, 100, -300)) if q >= 1 else ((-110, -100, -110, 10), (110, -100, 110, 10)))
    def hall(s, t, cols, sp=1., tw=.05):
        c = s.c; s.rect(-600, -600, 2400, 3400, INK, 0); N = 11; f = (t * sp) % 1
        for i in range(N + 1):
            zz = i + 1 - f; k = 1.0 / zz ** .9; w, h = 900 * k, 1000 * k; cc = cols[(i + int(t * sp)) % len(cols)]; m = max(.18, 1 - i * .085); c.save(); c.translate(540 + 26 * math.sin(t * 1.4 + zz * .6), 980 + 18 * math.cos(t * 1.1 + zz * .5)); c.rotate(tw * math.sin(t + zz * .5)); s.rect(-w, -h, 2 * w, 2 * h, tuple(int(v * m) for v in cc), max(3, 12 * k)); c.restore()
    def walk(s, x, y, k, t, **kw): a = 40 * math.sin(t * 9); s.man(x, y + 6 * abs(math.sin(t * 9)), k, (120, 160, 140), hair=(100, 70, 50), run=t * 9, back_=True, arms=((-120, -100, -100, a), (120, -100, 100, -a)), **kw)
    def box_hall(s, t, d): s.hall(t, [(214, 70, 140), (120, 60, 190), (240, 120, 160), (80, 70, 170)], 1.6, .12); s.glow(540, 980, 300, WHT, .6); s.walk(540, 1190, .85, t)
    def box_logs(s, t, d):
        s.hall(t, [(30, 74, 66), (22, 56, 58)], .5, .02); s.glow(540, 1000, 560, GRN, .3); s.rect(-300, 1370, 1800, 900, (24, 44, 46), 12)
        for i, (x, y, k) in enumerate(((330, 1010, .7), (760, 1030, .75))): s.log(x, y, k, .16 * math.sin(t * 2.4 + i * 2))
        s.walk(540, 1190, .8, t); [s.log(x, 1130, 1.15, .22 * math.sin(t * 2.4 + x)) for x in (90, 980)]
    def log(s, x, y, k, a):
        s.c.save(); s.c.translate(x, 300); s.c.rotate(a); s.line([(0, 0), (0, y - 300 - 170 * k)], OUT, 18); s.line([(0, 0), (0, y - 300 - 170 * k)], (190, 170, 140), 8); s.c.translate(0, y - 300); s.c.scale(k, k); s.rect(-70, -190, 140, 400, WOOD, 13, r=22); [s.line([(xx, -140 + yy), (xx, -40 + yy)], WOODD, 10) for xx, yy in ((-34, 0), (8, 90), (36, 10), (-20, 180))]; s.circ(0, 210, 70, (222, 178, 124), 12, ry=24); s.circ(0, 210, 36, None, 7, ry=11, line=WOODD); s.c.restore()
    def box_float(s, t, d):
        s.cam(1.02, 0, 50 * t / d); s.grad([(0, hx('12062e')), (.5, hx('5a1e7a')), (.8, hx('e0609a')), (1, hx('e0609a'))]); s.stars(5, 90, 0, 1700, t); P = [(250, 1330, OR2, ORD), (760, 1160, (70, 150, 190), (50, 116, 154)), (330, 940, PINK, (200, 60, 110)), (800, 740, GRN, (56, 170, 90))]
        P = [(x, y + 16 * math.sin(t * 2 + i), a, b) for i, (x, y, a, b) in enumerate(P)]
        for i, (x, y, a, b) in enumerate(P): s.crateb(x - 200, y, 400, 170, a, b)
        u = cl(t / d * 1.12) * 2; i = min(1, int(u)); f = ez((u - i - .25) / .6); (x0, y0), (x1, y1) = P[i][:2], P[i + 1][:2]; s.man(x0 + (x1 - x0) * f, y0 - 118 + (y1 - y0) * f - 190 * math.sin(PI * f), .55, (120, 160, 140), hair=(100, 70, 50), run=t * 10 if 0 < f < 1 else None, arms=((-130, -230, -170, -340), (130, -230, 170, -340)) if 0 < f < 1 else ((-120, -90, -130, 10), (120, -90, 130, 10)))
    def jelly(s, x, y, k, t, cc):
        s.glow(x, y, 200 * k, cc, .7); s.sv(x, y + 20 * math.sin(t * 2 + x), k); [s.line([(xx + 12 * math.sin(t * 4 + j * .8 + xx), 20 + j * 30) for j in range(6)], cc, 10, .8) for xx in (-50, -18, 18, 50)]; c = s.c; c.new_path(); c.arc(0, 20, 84, PI, 0); c.curve_to(60, 50, 30, 10, 0, 34); c.curve_to(-30, 10, -60, 50, -84, 20); c.close_path(); s.fs(cc, 11, .92); s.rs()
    def box_swim(s, t, d):
        s.hall(t, [(24, 110, 160), (18, 84, 136), (34, 134, 176)], .9, .05); s.jelly(210, 760, .9, t, PINK); s.jelly(890, 880, .75, t + 1, PUR); s.jelly(850, 1290, .6, t + 2, GRN); q = t / d; x, y = 330 + 260 * q, 1120 - 90 * q; f = 26 * math.sin(t * 9); s.sv(x, y, 1.05, rot=-.2); P = (70, 90, 150)
        for sd in (-1, 1): p = [(-90, sd * 24), (-210, sd * 26 + sd * f), (-310, sd * 24 - sd * f)]; s.line(p, OUT, 62); s.line(p, P, 40)
        a = t * 5; p = [(80, 0), (180, 20 + 90 * math.sin(a)), (290, -10 + 60 * math.sin(a))]; s.rect(-120, -72, 240, 140, (120, 160, 140), 12, r=60); s.line(p, OUT, 56); s.line(p, SKIN, 36); s.circ(178, -50, 74, SKIN, 11); c = s.c; c.new_path(); c.arc(178, -56, 78, PI * .85, PI * 1.95); c.close_path(); s.fs((100, 70, 50), 9); s.circ(206, -40, 10, INK, 0); s.rs()
        [s.circ(x + 230 + 14 * math.sin(t * 5 + i), y - 110 - ((t * 190 + i * 70) % 420), 8 + i % 3 * 6, (200, 240, 255), 5, a=.8) for i in range(6)]
    def box_self(s, t, d):
        q = ez((t - d * .3) / (d * .4)); s.cam(1.0 + .1 * t / d, cy=1050); s.hall(t, [(120, 30, 90), (70, 24, 100)], .4, .03); s.glow(770, 1000, 460 * q, PINK, .8); s.rect(-300, 1390, 1800, 900, (40, 16, 50), 12); K = dict(hair=(100, 70, 50)); s.man(290, 1190, .98, (120, 160, 140), mouth=1, arms=((-130, -110, -130, 10), (130, -130, 90, -240)), **K)
        if q > 0: s.c.push_group(); j = 7 * math.sin(t * 50) * (1 - q); s.man(780 + j, 1190, .98, (70, 60, 110), hair=(50, 30, 70), mouth=0, skin=(190, 170, 220), pants=(40, 40, 80), arms=((-130, -130, -90, -240), (130, -110, 130, 10))); [s.circ(780 + j + sd * 27, 1190 - 312, 15, (255, 80, 130), 0) for sd in (-1, 1)]; s.c.pop_group_to_source(); s.c.paint_with_alpha(q)
        s.line([(535, 560), (535, 1390)], WHT, 6, .35)
    def box_giveup(s, t, d):
        s.cam(1.0 + .05 * t / d); s.hall(t, [(60, 50, 110), (40, 36, 84)], .6, .04); s.rect(150, 760, 780, 500, (24, 18, 44), 15, r=44); s.rect(178, 788, 724, 444, None, 6, r=30, line=PUR); s.rect(240, 840, 600, 150, GRN, 12, r=34); s.text('KEEP GOING', 540, 917, 110, OUT); p = 1 + .03 * math.sin(t * 9); s.sv(540, 1115, p); s.rect(-300, -75, 600, 150, (120, 120, 140), 12, r=34); s.text('GIVE UP', 0, 2, 110, OUT); s.rs()
        q = ez(t / (d * .3)); k = back((t - d * .38) / .25)
        if k > 0: s.sv(850, 1200, k); s.circ(0, 0, 100, RED, 14); s.line([(-42, -42), (42, 42)], WHT, 30); s.line([(42, -42), (-42, 42)], WHT, 30); s.rs()
        else: s.poly([(900 - 200 * q + a, 1400 - 260 * q + b) for a, b in ((0, 0), (0, 120), (30, 94), (52, 140), (78, 128), (56, 84), (94, 80))], WHT, 10)
    def box_reward(s, t, d):
        s.cam(1.0 + .06 * t / d, cy=1000); s.grad([(0, hx('0a3a34')), (.6, hx('1f8a5c')), (1, hx('0a3a34'))]); s.rays(GRN, t=t); s.man(540, 1200, .95, (120, 160, 140), hair=(100, 70, 50), run=t * 13, arms=((-150, -120, -110, -220 + 40 * math.sin(t * 13)), (150, -120, 110, -220 - 40 * math.sin(t * 13)))); q = ez((t - .2) / (d * .5)); s.rect(130, 640, 820, 110, (18, 26, 40), 14, r=50); s.rect(150, 660, 420 + 360 * q, 70, GRN, 0, r=34); s.text('STAMINA', 540, 697, 72, WHT, 5, line=OUT)
        if q > .3: s.rect(570, 660, 360 * q, 70, YEL, 0, r=34, a=.75); s.text('STAMINA', 540, 697, 72, WHT, 5, line=OUT)
        s.tag('+ A TATTOO', 830, 1300, YEL, 74, OUT, back((t - d * .55) / .3), -.06)
    # ---------------------------------------------------------------- 2: örümcek / soru işareti
    def leafy(s, pts, w=66):
        s.line(pts, OUT, w + 26); s.line(pts, HEDGED, w)
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(1, int(math.hypot(x1 - x0, y1 - y0) / 24)); [s.circ(x0 + (x1 - x0) * j / n + 8 * math.sin(j * 9 + x0), y0 + (y1 - y0) * j / n + 8 * math.cos(j * 7 + y0), w * .36, HEDGE if (j + int(x0)) % 2 else (62, 152, 88), 0) for j in range(n)]
    def garden(s, t):
        s.rect(-700, -500, 2600, 3200, LAWN, 0); [s.rect(-700, -500 + i * 180, 2600, 90, (118, 190, 102), 0) for i in range(18)]
        s.rect(-400, 430, 700, 330, (240, 170, 180), 14); s.poly([(-400, 430), (300, 430), (230, 595), (-400, 595)], (220, 110, 96), 11); s.poly([(-400, 760), (300, 760), (230, 595), (-400, 595)], (196, 88, 80), 11); s.rect(840, 560, 420, 300, (238, 232, 214), 13, r=40); s.rect(874, 594, 360, 232, CYA, 9, r=30); [s.line([(900 + i * 60, 640 + 20 * math.sin(t * 3 + i)), (940 + i * 60, 650 + 20 * math.sin(t * 3 + i))], WHT, 7, .7) for i in range(5)]
        s.circ(545, 1090, 420, (232, 214, 170), 13); s.circ(545, 1090, 380, LAWN, 9)
        s.leafy([(545 + 170 * math.cos(math.radians(a)), 960 + 150 * math.sin(math.radians(a))) for a in range(-185, 61, 15)] + [(560, 1130), (545, 1230)], 74); s.circ(545, 1350, 54, HEDGED, 13); [s.circ(545 + 26 * math.cos(a), 1350 + 26 * math.sin(a), 24, HEDGE, 0) for a in (0, 1.6, 3.1, 4.7)]
        for x, y in ((60, 960), (70, 1330), (1030, 1010), (1010, 1390)): s.circ(x + 14, y + 16, 80, (0, 0, 0), 0, a=.18); [s.line([(x, y), (x + 84 * math.cos(a + .05 * math.sin(t * 2)), y + 84 * math.sin(a + .05 * math.sin(t * 2)))], OUT, 38) for a in [i * PI / 4 for i in range(8)]]; [s.line([(x, y), (x + 80 * math.cos(a + .05 * math.sin(t * 2)), y + 80 * math.sin(a + .05 * math.sin(t * 2)))], (36, 150, 110), 22) for a in [i * PI / 4 for i in range(8)]]
    def hedge_hook(s, t, d): s.cam(1.0 + .14 * ez(t / d), cy=1080, rot=.05 * math.sin(t * .8)); s.garden(t)
    def hedge_end(s, t, d): s.cam(1.22 - .22 * ez(t / d), cy=1080, rot=.05 * math.sin(t * .8 - 1)); s.garden(t); None
    def capri(s, t, d):
        s.cam(1.0 + .12 * ez(t / d), cy=1150); s.grad([(0, hx('2f86d8')), (.45, hx('8fd6f4')), (.66, hx('ffe6b8')), (1, hx('ffe6b8'))]); s.circ(910, 690, 80, (255, 236, 150), 0); s.rect(-300, 1330, 1800, 900, LAWN, 12); W1 = (244, 160, 176)
        s.rect(190, 860, 700, 480, W1, 13); s.poly([(140, 870), (260, 730), (820, 730), (940, 870)], (206, 96, 84), 13); s.rect(440, 1090, 200, 250, (110, 66, 60), 12, r=8); s.circ(612, 1220, 11, YEL, 5); [s.rect(x, y, 120, 130, (150, 224, 250), 11) for x, y in ((250, 920), (710, 920), (250, 1130), (710, 1130))]; [s.line([(x + 60, y), (x + 60, y + 130)], OUT, 8) for x, y in ((250, 920), (710, 920), (250, 1130), (710, 1130))]; s.rect(460, 920, 160, 110, (150, 224, 250), 11); s.palm(70, 1400, 560, 1.25, 8 * math.sin(t * 2)); s.palm(1010, 1400, 500, 1.2, 8 * math.sin(t * 2 + 1)); s.leafy([(180, 1370), (420, 1370)], 60); s.leafy([(660, 1370), (900, 1370)], 60)
        s.poly([(440, 1340), (640, 1340), (900, 2300), (180, 2300)], (232, 214, 170), 11); s.tag('PLAYER FIND: DEC 6', 540, 680, YEL, 74, OUT, back((t - d * .5) / .3), -.03)
    def pole(s, x, y, h=780, k=1, wires=True):
        if wires: [s.line([(x - 900 + i * 90, y - h + 70 + sgn * 0 + 60 * math.sin(i / 10 * PI) ) for i in range(11)], OUT, 6) or s.line([(x + i * 90, y - h + 70 + 60 * math.sin(i / 10 * PI)) for i in range(11)], OUT, 6) for sgn in (0,)]
        s.rect(x - 28 * k, y - h, 56 * k, h, WOOD, 12); [s.line([(x + dx, y - h * a), (x + dx, y - h * a + 70)], WOODD, 7) for dx, a in ((-10, .8), (8, .55), (-6, .3), (12, .2))]; s.rect(x - 170 * k, y - h + 60, 340 * k, 34, WOODD, 10); [s.rect(x + sx * k - 10, y - h + 28, 20, 34, (200, 230, 236), 7, r=6) for sx in (-150, -80, 80, 150)]
    def gtr(s, x, y, k, rot, B=(214, 110, 50)):
        s.sv(x, y, k, rot=rot); s.rect(-24, -470, 48, 380, WOODD, 11); [s.line([(-22, -440 + i * 44), (22, -440 + i * 44)], (200, 180, 150), 5) for i in range(8)]; s.poly([(-34, -460), (-42, -580), (42, -580), (34, -460)], WOOD, 11); s.circ(0, -30, 116, B, 0); s.circ(0, -30, 116, None, 13); s.circ(0, 130, 156, B, 13, ry=140); s.circ(0, -20, 108, B, 0, ry=106); s.circ(0, 20, 52, INK, 8); s.rect(-60, 160, 120, 28, WOODD, 9, r=6); [s.line([(xx, -560), (xx, 165)], (240, 232, 214), 4) for xx in (-13, -4, 5, 14)]; s.rs()
    def guitarpole(s, t, d):
        s.cam(1.0 + .06 * t / d, cy=1050); s.field(t, 0, 1260); s.pole(860, 1330); s.gtr(270, 1190, .82, 1.0 + .02 * math.sin(t * 4)); q = ez((t - d * .3) / (d * .35)); x0, y0, x1, y1 = 660, 915, 800, 830
        [s.circ(x0 + (x1 - x0) * i / 4, y0 + (y1 - y0) * i / 4, 13, RED, 6) for i in range(int(4 * q) + 1)] if q > 0 else None
        s.ring(860, 800, 130, t - d * .62) if t > d * .62 else None
    def spider(s, x, y, r, cc, lw, t=0, legs=8, a=1):
        for i in range(8):
            sd = -1 if i < 4 else 1; j = i % 4; an = (-.75 + j * .5); w = .05 * math.sin(t * 6 + i); p = [(x + sd * r * .25, y - r * .1 + j * r * .1), (x + sd * r * .8 * math.cos(an * .7 + w), y + r * (an * 1.0 - .2)), (x + sd * r * 1.15 * math.cos(an * .6), y + r * (an * 1.35 + .12))]; s.line(p, cc, lw, a)
        s.circ(x, y + r * .22, r * .3, cc, 0, a=a, ry=r * .38); s.circ(x, y - r * .22, r * .2, cc, 0, a=a)
    def carving(s, t, d):
        s.cam(1.0 + .12 * ez(t / d), cy=1000); s.desert(t); s.rect(250, -200, 580, 2400, WOOD, 16); r = random.Random(4); [s.line([(x, y), (x + r.uniform(-8, 8), y + r.uniform(80, 220))], WOODD, 9) for x, y in [(r.uniform(280, 800), r.uniform(500, 1600)) for _ in range(26)]]; [s.line([(sx, -200), (sx, 2200)], (124, 82, 60), 14) for sx in (300, 785)]
        s.spider(546, 966, 190, (226, 176, 126), 30); s.spider(540, 960, 190, (58, 32, 34), 24); s.ring(540, 965, 285, t - d * .5) if t > d * .5 else None
    def legs(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=1000); s.rect(-300, -200, 1800, 2500, (112, 70, 52), 0); s.poly([(70, 590), (1010, 570), (1030, 1400), (50, 1410)], (232, 208, 160), 14); r = random.Random(8); [s.line([(r.uniform(90, 200), y), (400, y + r.uniform(-60, 60)), (700, y + r.uniform(-60, 60)), (r.uniform(860, 990), y)], (206, 178, 126), 8) for y in range(660, 1390, 90)]; s.line([(80, 1200), (330, 1140), (560, 1240), (1010, 1130)], (120, 170, 180), 26)
        P = [(170, 700), (390, 660), (720, 670), (920, 760), (930, 1290), (560, 1350), (170, 1270)]
        for i, (x, y) in enumerate(P):
            q = ez((t - d * (.3 + i * .07)) / .22)
            if q > 0: s.line([(540, 980), (540 + (x - 540) * q, 980 + (y - 980) * q)], RED, 11)
            if q >= 1: s.line([(x, y - 44), (x, y + 44)], OUT, 24); s.line([(x - 40, y - 26), (x + 40, y - 26)], OUT, 18); s.line([(x, y - 44), (x, y + 44)], WOOD, 11)
        s.spider(540, 980, 130, INK, 18, t)
    def web(s, x, y, r, t, q=1, a=.9):
        n = 10; A = [i * 2 * PI / n + .12 for i in range(n)]; [s.line([(x, y), (x + r * 1.08 * q * math.cos(v), y + r * 1.08 * q * math.sin(v))], (226, 236, 255), 6, a) for v in A]
        for j in range(1, 6):
            if j / 5 > q: continue
            R = r * j / 5; c = s.c; c.new_path(); c.move_to(x + R * math.cos(A[0]), y + R * math.sin(A[0]))
            for i in range(n): v = A[(i + 1) % n]; m = A[i] + PI / n; c.curve_to(x + R * .86 * math.cos(m), y + R * .86 * math.sin(m), x + R * .86 * math.cos(m), y + R * .86 * math.sin(m), x + R * math.cos(v), y + R * math.sin(v))
            c.set_line_width(5); c.set_source_rgba(.88, .92, 1, a); c.stroke()
    def feather(s, x, y, k, rot, cc=RED): s.sv(x, y, k, rot=rot); c = s.c; c.new_path(); c.move_to(0, -150); c.curve_to(80, -80, 60, 60, 0, 110); c.curve_to(-60, 60, -80, -80, 0, -150); c.close_path(); s.fs(cc, 11); s.line([(0, -130), (0, 170)], WHT, 9); [s.line([(sd * 40, -40 + i * 50), (0, -10 + i * 50)], OUT, 6) for i in range(2) for sd in (-1, 1)]; s.rs()
    def webs(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cy=950); s.night(t, '070a22', '1c2a5a', '40507e', (880, 660)); s.rect(-300, 1330, 1800, 900, (30, 40, 58), 12); s.pole(540, 1420, 860); q = ez((t - .15) / (d * .4)); s.glow(540, 930, 460 * q, CYA, .45); s.web(540, 930, 330, t, q); k = back((t - d * .52) / .3); s.feather(540, 930, 1.0 * k, .5 + .12 * math.sin(t * 3)) if k > 0 else None
    def mountain(s, t, d):
        s.cam(1.0 + .2 * ez(t / d), cy=1000); s.desert(t); s.poly([(-200, 1330), (110, 960), (260, 1040), (500, 640), (640, 700), (900, 1060), (1010, 990), (1350, 1330)], (150, 74, 70), 14); s.poly([(500, 640), (640, 700), (900, 1060), (760, 1000), (640, 860)], (176, 94, 80), 0); s.rect(-300, 1310, 1800, 900, (84, 36, 50), 12); q = back((t - d * .4) / .35)
        if q > 0: s.glow(555, 1040, 330, YEL, .6); s.sv(555, 1050, q); s.text('?', 0, 0, 470, (255, 236, 190), 14, line=OUT); s.rs()
        s.horse(190 + 60 * t / d, 1400, .42, t)
    def unsolved(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=1000); s.rect(-300, -200, 1800, 2500, (178, 128, 84), 0); r = random.Random(3); [s.circ(r.uniform(0, 1080), r.uniform(500, 1700), 5, (150, 100, 64), 0) for _ in range(90)]; C4 = [(250, 760), (820, 740), (240, 1220), (840, 1240)]
        for (x, y), ro in zip(C4, (-.07, .06, .05, -.05)): s.sv(x, y, 1, rot=ro); s.rect(-150, -130, 300, 260, (250, 244, 226), 11); s.rs()
        s.spider(250, 760, 80, INK, 12, t); s.web(820, 740, 105, t, 1, 0); s.feather(820, 745, .62, .5); s.text('?', 240, 1222, 220, HEDGE, 6, line=OUT); s.sv(840, 1240, 1); s.line([(0, -90), (0, 100)], WOOD, 26); s.line([(-80, -60), (80, -60)], WOODD, 18); s.rs()
        [s.line([a, b], RED, 9) for a, b in ((C4[0], C4[1]), (C4[1], C4[2]), (C4[2], C4[3]), (C4[0], C4[3]))]; [s.circ(x, y - 118, 17, RED, 7) for x, y in C4]; k = 1 + 1.3 * (1 - ez((t - .25) / .2)); s.tag('UNSOLVED', 540, 985, RED, 170, WHT, k, -.08) if t > .25 else None
    def lsign(s, t, scr=0):
        s.rect(-300, -200, 1800, 2500, (74, 84, 100), 0); [s.line([(-200, 560 + i * 90), (1300, 560 + i * 90)], (62, 72, 88), 9) for i in range(12)]; s.rect(-300, 1340, 1800, 900, (56, 54, 70), 13); s.glow(540, 700, 760, YEL, .35)
        s.rect(130, 700, 820, 400, (250, 240, 214), 15, r=18); s.rect(130, 700, 820, 92, (232, 176, 50), 13, r=18); s.text('NOTICE', 540, 748, 78, OUT); [s.circ(x, y, 12, GUNL, 6) for x, y in ((162, 1066), (918, 1066), (162, 730), (918, 730))]; [s.text(l, 540, 852 + i * 88, 82, OUT, maxw=740) for i, l in enumerate(('THE SPIDER INFESTATION', 'PROBLEM IS MOSTLY', 'RESOLVED'))]
    def lockup(s, t, d):
        s.cam(1.0 + .16 * ez((t - d * .4) / (d * .5)), cy=930); s.lsign(t); s.line([(620, 1070), (750, 1070)], RED, 0); s.front(230, 1450, .55, 0, (60, 130, 170)); q = ez((t - .1) / d); x = 860 - 60 * q; s.line([(x, 480), (x, 1190 + 20 * math.sin(t * 3))], (226, 236, 255), 6); s.spider(x, 1240 + 20 * math.sin(t * 3), 74, INK, 12, t * 2); s.ring(694, 940, 128, t - d * .74, 58) if t > d * .74 else None
    def scribble(s, t, d):
        s.cam(1.14 + .05 * t / d, 0, -70, cy=960); s.lsign(t); q = cl((t - .12) / (d * .45)); c = s.c; c.save(); c.rectangle(140, 1090, 860 * q, 260); c.clip(); s.c.translate(540, 1215); s.c.rotate(-.05); s.text('BULL@#$%!', 0, 0, 190, RED, 8, face='Lilita One', line=(60, 10, 20), maxw=720); c.restore()
        s.spider(250, 660, 60, INK, 11, t * 2) ; s.spider(870, 1330, 60, INK, 11, t * 2)
    def silence(s, t, d):
        s.cam(1.0 + .06 * t / d, cy=1000); s.night(t, '120a34', '3a1a66', 'c0507e', (180, 640)); s.skyline(1440, 11, (40, 22, 76)); k = back(t / .3); s.sv(540, 930, max(.02, k)); s.poly([(-60, 170), (60, 170), (-110, 300)], WHT, 14); s.rect(-370, -200, 740, 390, WHT, 14, r=120); s.rect(-60, 140, 110, 40, WHT, 0); [s.circ(-190 + i * 190, 0 - 34 * max(0, math.sin(t * 6 - i * .9)), 46, INK, 0) for i in range(3)]; s.rs()
    # ---------------------------------------------------------------- 3: köpek adası
    def day(s, t, y0=1080, sunset=0):
        s.grad([(0, hx('3a1a6a')), (.36, hx('e0607a')), (.56, hx('ffc070')), (1, hx('ffc070'))]) if sunset else s.grad([(0, hx('2f86d8')), (.45, hx('8fd6f4')), (.58, hx('d8f4fa')), (1, hx('d8f4fa'))]); s.circ(860, 760 if not sunset else 960, 90 if not sunset else 160, (255, 236, 150), 0)
        if not sunset: [s.circ(((x + t * 16) % 1500) - 200 + dx, y + dy, r, WHT, 0, a=.9) for x, y in ((200, 700), (900, 620)) for dx, dy, r in ((0, 0, 46), (50, -20, 56), (105, 4, 42))]
        s.sea(t, y0, (30, 120, 168) if not sunset else (70, 70, 140), (170, 232, 240) if not sunset else (255, 170, 150))
    def pup(s, x, y, k, t, F=GOLD, D=GOLDD, shades=False, vest=False, sit=True, face=1, mouth=1, rot=0, wag=1):
        """yandan oturan köpek; (x,y)=popo zemini, sağa bakar"""
        s.sv(x, y, k * 1.0, kx=k * face, rot=rot); w = 34 * math.sin(t * 15) * wag; T = [(-100, -30), (-190, -70 + w * .4), (-230, -150 + w)]; s.line(T, OUT, 58); s.line(T, F, 36)
        s.poly([(-130, 0), (-120, -120), (-40, -250), (70, -270), (110, -150), (96, 0)], F, 13); s.circ(-60, -52, 74, F, 11, ry=62); s.rect(-96, -30, 130, 36, F, 10, r=18)
        L = [(70, -150), (92, -10)]; s.line(L, OUT, 62); s.line(L, F, 40); s.rect(66, -26, 80, 34, F, 10, r=16)
        if vest: s.poly([(-104, -110), (-44, -252), (80, -272), (112, -150), (90, -90)], (255, 110, 40), 12); s.line([(-80, -140), (106, -176)], YEL, 20); s.rect(-6, -190, 40, 50, INK, 0, r=8)
        s.sv(80, -330, 1, rot=.05 * math.sin(t * 5)); s.circ(0, 0, 100, F, 13, ry=92); s.rect(50, -14, 126, 74, (246, 214, 150), 12, r=34); s.circ(166, -4, 21, INK, 0)
        if mouth: s.poly([(70, 52), (142, 52), (130, 104 + 10 * math.sin(t * 12)), (92, 108 + 10 * math.sin(t * 12))], (244, 110, 130), 9)
        c = s.c; c.new_path(); c.move_to(-50, -78); c.curve_to(-130, -70, -130, 60, -84, 96); c.curve_to(-36, 80, -30, 0, -18, -60); c.close_path(); s.fs(D, 12)
        if shades: s.line([(-60, -30), (90, -26)], INK, 14); s.rect(6, -52, 86, 56, INK, 6, r=16); s.line([(24, -36), (44, -16)], (150, 200, 230), 8)
        else: s.circ(42, -24, 13, INK, 0); s.circ(46, -28, 4, WHT, 0)
        s.rs(); s.rs()
    def jetski(s, x, y, k, t, dog=True, man=False, face=1, still=0, solo=False):
        b = 12 * math.sin(t * 6) * (1 - still); r = (-.07 + .04 * math.sin(t * 6)) * (1 - still); s.sv(x, y + b, k, kx=k * face, rot=r * face)
        if not still:
            for i in range(9): q = (t * 1.8 + i / 9) % 1; s.circ(-260 - 260 * q, 30 - 170 * q * (.4 + (i % 3) * .4) + 160 * q * q, 34 * (1 - q) + 8, WHT, 0, a=.85 * (1 - q))
        if man: s.man(-140, -100, .82, (120, 160, 140), hair=(100, 70, 50), mouth=1, legs=False, arms=((-110, -120, -60, -60), (110, -170, 150, -130)))
        if solo: s.man(-10, -100, .85, (120, 160, 140), hair=(100, 70, 50), mouth=0, legs=False, shades=True, arms=((-30, -130, 90, -90), (130, -140, 190, -80)))
        if dog: s.pup(40, -90, .92, t, shades=True, vest=True)
        s.line([(150, -90), (190, -190), (150, -200)], OUT, 38); s.line([(150, -90), (190, -190), (150, -200)], GUNL, 18)
        if dog: s.line([(104, -210), (160, -198)], OUT, 48); s.line([(104, -210), (160, -198)], GOLD, 28)
        s.rect(-230, -124, 260, 60, INK, 11, r=26); s.poly([(-280, -80), (60, -86), (150, -120), (330, -20), (250, 60), (-230, 60)], YEL, 14); s.poly([(-270, -10), (326, -18), (250, 60), (-230, 60)], (240, 70, 110), 11); s.line([(-240, -44), (180, -56)], WHT, 14); s.rs()
        if not still: [s.line([(x + face * (300 + i * 30) * k, y + 60 * k), (x + face * (380 + i * 26) * k, y + (10 - i * 40) * k + b)], WHT, 16, .8) for i in range(3)]
        for i in range(6): s.circ(x + (-280 + i * 112) * k, y + 66 * k + 6 * math.sin(t * 7 + i), 46 * k, (200, 240, 248), 0, a=.85, ry=17 * k)
    def isl(s, x, y, k):
        s.sv(x, y, k); s.circ(0, 0, 300, (244, 214, 150), 13, ry=50); s.circ(0, -16, 210, (120, 190, 110), 0, ry=34); s.palm(-90, -10, 260, .75); s.palm(80, -6, 210, .7); s.rs()
    def dog_hook(s, t, d): s.cam(1.0 + .1 * ez(t / d), cy=1150); s.day(t, 1090, 1); s.isl(230, 1100, .62); s.jetski(520 + 30 * math.sin(t * 1.5), 1300, 1.12, t + .2)
    def dog_end(s, t, d): s.cam(1.1 - .08 * ez(t / d), cy=1150); s.day(t, 1090, 1); s.isl(230, 1100, .62); s.jetski(520, 1300, 1.12, t); s.tag('MINE!', 850, 720, WHT, 100, RED, back((t - d * .45) / .3), .06)
    def dog_map(s, t, d):
        s.rect(-500, -300, 2200, 2700, (52, 140, 178), 0); [s.line([(-300, 480 + i * 110), (1500, 480 + i * 110)], (66, 156, 192), 5) for i in range(12)]; [s.line([(40 + i * 125, 300), (40 + i * 125, 1700)], (66, 156, 192), 5) for i in range(9)]; s.poly([(-300, 500), (130, 620), (90, 800), (210, 960), (110, 1160), (190, 2300), (-300, 2300)], (130, 196, 126), 13); s.poly([(1400, 1240), (960, 1290), (900, 1420), (1000, 2300), (1400, 2300)], (130, 196, 126), 13)
        P = ((420, 740), (820, 800), (540, 1230), (600, 960)); u = t / d * 3.4; i = min(2, int(u)); f = ez((u - i) / .7); x = P[i][0] + (P[i + 1][0] - P[i][0]) * f; y = P[i][1] + (P[i + 1][1] - P[i][1]) * f; [s.text('?', a, b, 150, WHT, 6, a=.75, line=(20, 70, 100)) for a, b in P[:3]]
        s.line([(x + 110, y + 110), (x + 230, y + 250)], OUT, 60); s.line([(x + 110, y + 110), (x + 230, y + 250)], ORG, 38); s.circ(x, y, 150, WHT, 0, a=.16); s.circ(x, y, 150, None, 42); s.circ(x, y, 150, None, 22, line=(225, 230, 242))
    def dog_jump(s, t, d):
        s.cam(1.0 + .06 * t / d, cy=1100); s.day(t, 1090); q = cl((t - d * .5) / (d * .3)); X, Y = 390, 1130; q0 = lambda: s.skiff(330 + 60 * ez(t / (d * .4)), 1240, 1.15, t, n=0); (q0() if q > 0 else None)
        if q < 1: s.man(X + 420 * q, Y - 40 + 190 * q * q - 330 * math.sin(q * PI) * .8, .68, ORG, rot=2.6 * q, arms=((-130, -230, -160, -330), (130, -230, 160, -330)) if q > 0 else ((-120, -90, -130, 10), (120, -90, 130, 10))); (q0() if q == 0 else None)
        else:
            e = t - d * .8; [s.circ(810 + math.cos(a) * 300 * v * min(1, e * 2.2), 1345 - 420 * v * math.sin(a) * math.sin(min(1, e * 1.5) * PI), 12 + 26 * (1 - v), WHT if n % 2 else (190, 232, 246), 0) for n in range(26) for a, v in [(.45 + (n * 7 % 26) / 26 * 2.25, .3 + (n * 11 % 26) / 26 * .7)]]
        s.circ(810, 1350, 150 * cl((t - d * .74) / .2) + .1, (220, 246, 252), 0, a=.8, ry=30)
    def swimmer(s, x, y, k, t, look=0):
        a = 30 * math.sin(t * 7); s.sv(x, y + 10 * math.sin(t * 3), k); s.man(0, 190, 1, ORG, legs=False, mouth=1, arms=((-170, -190, -210, -290 + a), (170, -190, 210, -290 - a))); s.rs(); s.c.save(); s.rect(x - 230 * k, y + 10 * k, 460 * k, 300 * k, SEA1, 0); s.c.restore(); [s.circ(x, y + 14 * k + i * 12, (150 + i * 70 + 12 * math.sin(t * 4)) * k, None, 7, ry=(24 + i * 13) * k, line=(200, 240, 248), a=.8) for i in range(3)]
    def dog_swim(s, t, d):
        s.cam(1.0 + .05 * t / d, cy=1100); s.day(t, 1090); s.swimmer(400, 1270, 1.05, t); s.sv(800, 850, 1); s.circ(0, 0, 160, WHT, 15); [s.line([(128 * math.cos(i * PI / 6), 128 * math.sin(i * PI / 6)), (144 * math.cos(i * PI / 6), 144 * math.sin(i * PI / 6))], OUT, 9) for i in range(12)]; m = -PI / 2 + t * 5; s.line([(0, 0), (112 * math.cos(m), 112 * math.sin(m))], RED, 15); s.line([(0, 0), (70 * math.cos(m / 12), 70 * math.sin(m / 12))], OUT, 17); s.circ(0, 0, 16, INK, 0); s.rs()
    def dog_bark(s, t, d):
        q = ez(t / d); s.cam(1.02, cy=1100); s.day(t, 1090); s.jetski(870 - 160 * q, 1120 + 100 * q, .22 + .62 * q, t, face=-1); s.swimmer(230, 1370, .8, t)
        for x, y, dl, r in ((330, 720, .05, -.1), (720, 640, .32, .08)): s.tag('WOOF!', x, y, WHT, 120, RED, back((t - d * dl) / .25), r)
    def dog_climb(s, t, d): s.cam(1.0 + .08 * ez(t / d), cy=1150); s.day(t, 1090); s.jetski(540, 1310, 1.1, t, man=True)
    def dog_beach(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=1100); s.day(t, 1090); s.poly([(420, 2300), (600, 1300), (820, 1150), (1400, 1110), (1400, 2300)], (244, 214, 150), 13); s.palm(980, 1230, 430, 1.1, 8 * math.sin(t * 2)); s.line([(810, 1300), (810, 1030)], OUT, 22); s.line([(810, 1300), (810, 1030)], WHT, 9); [s.poly([(810, 990), (660 + i * 60, 1090), (720 + i * 60, 1090)], RED if i % 2 else WHT, 9) for i in range(5)]; s.jetski(330, 1330, .85, t, man=True, still=1); k = back((t - d * .5) / .25)
        if k > 0: s.sv(700, 780, k * (1 + .04 * math.sin(t * 9))); s.poly([(120 * math.cos(PI / 8 + i * PI / 4), 120 * math.sin(PI / 8 + i * PI / 4)) for i in range(8)], RED, 14); s.text('STAY ON', 0, 3, 74, WHT); s.rs()
    def dog_go(s, t, d):
        q = ez(t / d); s.cam(1.0 + .04 * q, cy=1150); s.day(t, 1090, 1); s.isl(790, 1110, .5 + .55 * q); s.sv(790, 1070 - 40 * q, .5 + .5 * q); s.rect(-14, -120, 28, 130, WOOD, 9); s.rect(-170, -210, 340, 110, (240, 226, 190), 11, r=12); s.text('DOG ISLAND', 0, -153, 78, INK, maxw=300); s.rs(); s.jetski(300 + 90 * q, 1350, .82, t * 1.3, man=True)
    def sand(s, t, sunset=0): s.day(t, 1090, sunset); s.poly([(-300, 1250), (200, 1190), (700, 1210), (1400, 1180), (1400, 2200), (-300, 2200)], (244, 214, 150), 13); [s.circ(x, y, 7, (214, 180, 116), 0) for x, y in ((100, 1330), (380, 1420), (700, 1400), (930, 1300), (520, 1280))]
    def oldboat(s, x, y, k): s.sv(x, y, k); c = s.c; c.new_path(); c.move_to(-330, 0); c.curve_to(-260, -230, 220, -260, 340, 0); c.close_path(); s.fs((196, 84, 72), 14); [s.line([(-268 + i * 46, -46 - i * 42), (278 - i * 52, -46 - i * 42)], (150, 56, 56), 9) for i in range(4)]; s.poly([(-130, 0), (-100, -110), (110, -110), (140, 0)], (28, 26, 44), 11); s.rs()
    def dog_pals(s, t, d):
        s.cam(1.0 + .07 * ez(t / d), cy=1150); s.sand(t); s.palm(90, 1260, 520, 1.2, 8 * math.sin(t * 2)); s.oldboat(540, 1270, 1.45); h = [abs(math.sin(t * 7 + i)) * 26 for i in range(3)]
        for i, (x, y, k, F, D, fc) in enumerate(((560, 1275, .5, (236, 232, 226), (110, 90, 86), 1), (190, 1410, .72, (110, 78, 64), (74, 50, 46), 1), (900, 1420, .76, GOLD, GOLDD, -1))): s.pup(x, y - h[i], k, t + i, F, D, face=fc, shades=i == 2, vest=i == 2)
    def dog_wallet(s, t, d):
        s.cam(1.0 + .08 * ez(t / d), cy=1150); s.sand(t); s.palm(990, 1260, 500, 1.15, 8 * math.sin(t * 2)); dg = t < d * .5; s.circ(650, 1370, 130, (200, 160, 100), 11, ry=34); s.pup(400, 1390 + (8 * math.sin(t * 22) if dg else 0), 1.05, t, shades=True, vest=True, rot=.12 if dg else 0)
        if dg: [s.circ(650 + 190 * q * math.cos(i), 1360 - 330 * q * (1 - q) * (1.4 + i % 3) , 17, (220, 180, 116), 5) for i in range(10) for q in [(t * 2 + i / 10) % 1]]
        q = ez((t - d * .45) / .35)
        if q > 0:
            s.sv(760, 1350 - 420 * q, .4 + .8 * q, rot=-.1 + .05 * math.sin(t * 5)); s.glow(0, 0, 330, YEL, .7); [(s.sv(-60 + i * 60, -70, 1, rot=-.25 + i * .25), s.rect(-44, -90, 88, 150, (120, 200, 130), 9, r=6), s.text('$', 0, -40, 70, (30, 90, 60)), s.rs()) for i in range(3)]; s.rect(-140, -70, 280, 180, (130, 78, 54), 14, r=24); s.line([(-120, -40), (120, -40)], (180, 120, 80), 7); s.rect(70, -8, 90, 58, (160, 100, 68), 11, r=18); s.circ(104, 21, 12, YEL, 6); s.rs()
    def dog_shades(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cy=1100); s.sand(t); s.oldboat(250, 1290, .95); k = back((t - .15) / .35); s.poly([(420, 1170), (460, 1050), (930, 1050), (890, 1170)], (126, 136, 160), 13); s.glow(670, 960, 420, YEL, .6); s.rays(YEL, 670, 940, .1, 10, t); s.rect(420, 1170, 470, 220, (150, 160, 184), 14, r=12); s.rect(610, 1180, 90, 70, YEL, 11, r=8); y = 1140 - 260 * k; s.sv(660, y + 10 * math.sin(t * 4), 1.35, rot=.06 * math.sin(t * 3)); s.line([(-190, -40), (190, -40)], OUT, 26); [(s.rect(sd * 100 - 86, -56, 172, 112, INK, 12, r=34), s.line([(sd * 100 - 50, -20), (sd * 100 - 6, 26)], CYA, 13), s.line([(sd * 100 - 14, -26), (sd * 100 + 16, 6)], CYA, 8)) for sd in (-1, 1)]; s.rs()
    def dog_steal(s, t, d):
        s.cam(1.0 + .05 * t / d, cy=1100); s.day(t, 1090, 1); s.poly([(-300, 1250), (260, 1240), (430, 1330), (620, 2300), (-300, 2300)], (244, 214, 150), 13); s.palm(60, 1270, 480, 1.1, 8 * math.sin(t * 2)); s.jetski(640 + 170 * ez(t / d), 1270 - 40 * t / d, .82 - .12 * t / d, t, dog=False, solo=True); s.pup(230, 1430, .95, t, shades=True, vest=True, mouth=0, wag=0); s.tag('HEY!', 400, 900, WHT, 100, RED, back((t - d * .5) / .3))
gart.G = G6
if __name__ == '__main__': gart.render(sys.argv[1], len(sys.argv) > 2)
