"""2027-01-03 sahneleri (gart.py + gart_1228..0102.py üstüne). usage: gart_0103.py short1 [preview]"""
import cairo, math, random, sys
import gart, gart_0102
from gart import *
from gart_0102 import SKIN, GUNL, PUR, WOOD, WOODD, LUC, GREY, STEEL, STEELD, J, JS, OSK
ZS, ZH, COP, COPD, GLD, GLDD = (150, 160, 96), (150, 110, 70), (52, 74, 130), (34, 46, 88), (255, 206, 70), (206, 150, 40)
Z = dict(shirt=ZS, hair=ZH, pants=(96, 84, 76))
UP = ((-150, -190, -140, -330), (150, -190, 140, -330))
DN = ((-112, -100, -104, -10), (112, -100, 104, -10))
class G8(gart_0102.G7):
    # ---------------------------------------------------------------- ortak
    def camera(s, x, y, k, t, rot=0, on=True):
        """tripodlu kamera, lens izleyiciye"""
        s.sv(x, y, k, rot=rot); [s.line([(0, 90), (dx, 330)], OUT, 30) or s.line([(0, 90), (dx, 330)], STEELD, 14) for dx in (-130, 0, 130)]
        s.rect(-170, -130, 340, 230, (44, 46, 70), 14, r=30); s.rect(-120, -176, 130, 52, (60, 64, 92), 12, r=12); s.circ(10, -14, 104, (28, 28, 46), 13); s.circ(10, -14, 74, (30, 80, 150), 10); s.circ(10, -14, 40, CYA, 0); s.circ(-14, -40, 17, WHT, 0, a=.9)
        s.circ(130, -96, 17, RED if on and math.sin(t * 8) > -.2 else (90, 30, 40), 7); s.rs()
    def vf(s, t, rec=True):
        """vizör çerçevesi"""
        for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)): x, y = 540 + sx * 470, 975 + sy * 405; s.line([(x, y - sy * 110), (x, y), (x - sx * 110, y)], OUT, 26); s.line([(x, y - sy * 110), (x, y), (x - sx * 110, y)], WHT, 12)
        if rec: s.circ(160, 655, 24, RED, 7) if math.sin(t * 9) > -.3 else None; s.text('REC', 205, 655, 76, WHT, 6, align=0, line=OUT)
        s.text('00:%02d' % (int(t * 3) + 7), 905, 655, 70, WHT, 6, line=OUT)
    def motelw(s, t, blue=None, y0=1370, n0=3):
        """motel cephesi: 3 kapı/pencere; blue = mavi ışıklı pencere"""
        s.night(t, '120a34', '4a2474', 'd0608a', None); s.rect(-300, 640, 1800, y0 - 640, (222, 120, 126), 13); s.rect(-300, 600, 1800, 76, WHT, 12); s.rect(-300, 676, 1800, 26, CYA, 8)
        for i, x in enumerate((40, 400, 760)):
            s.rect(x, 900, 150, y0 - 900, (60, 108, 136), 12); s.circ(x + 124, 1140, 10, YEL, 5); s.text(str(i + n0), x + 75, 965, 74, WHT); s.glow(x + 75, 830, 150, YEL, .4); s.rect(x + 50, 780, 50, 40, YEL, 8, r=8)
            b = blue == i; s.rect(x + 176, 910, 154, 200, (30, 60, 130) if b else (54, 36, 70), 12)
            if b: s.glow(x + 253, 1010, 260, CYA, .75 + .1 * math.sin(t * 9)); s.circ(x + 253, 1010, 26, CYA, 6)
            else: [s.poly([(x + 182 + j * 48, 916), (x + 230 + j * 48, 916), (x + 224 + j * 48, 1104), (x + 188 + j * 48, 1104)], (150, 90, 110), 5) for j in range(3)]
        s.rect(-300, y0, 1800, 900, (66, 56, 88), 12); [s.line([(x, y0 + 50), (x - 60, 2000)], (200, 196, 214), 10, .5) for x in (140, 500, 860, 1220)]
    # ---------------------------------------------------------------- 1: motel kamerası
    def cam_hook(s, t, d, end=False):
        s.cam(1.0 + .1 * ez(t / d), 5 * math.sin(t * 2.3), 4 * math.cos(t * 2.9), cy=1000); s.grad([(0, hx('1a1038')), (.6, hx('5a3070')), (1, hx('2a1848'))]); s.rect(-300, 1330, 1800, 900, (96, 60, 72), 12); s.rect(430, 620, 220, 200, (60, 90, 150), 12); s.glow(540, 720, 300, CYA, .35); s.line([(540, 620), (540, 820)], OUT, 9)
        s.man(340, 1190, 1.12, JS, mouth=1, arms=((-120, -100, -110, 0), (130, -140, 150, -270)), **J); s.man(760, 1190, 1.12, mouth=1, arms=((-130, -140, -150, -270), (120, -100, 110, 0)), **LUC)
        s.rect(-300, -200, 1800, 2400, (10, 60, 90), 0, a=.22); [s.rect(-300, yy + (t * 60) % 24, 1800, 5, (0, 0, 0), 0, a=.16) for yy in range(500, 1480, 24)]; s.vf(t)
    def cam_motel(s, t, d):
        s.cam(1.0 + .09 * ez(t / d), cy=1100); s.motelw(t); s.palm(1020, 1400, 620, 1.3, 8 * math.sin(t * 2)); k = back(t / .3); s.sv(360, 720, k); s.rect(-280, -95, 560, 190, (36, 24, 76), 14, r=26); s.rect(-262, -77, 524, 154, None, 7, r=18, line=PINK); s.text('STARLET', 0, 4, 150, YEL if math.sin(t * 15) > -.85 else (110, 90, 50)); s.rs(); s.car(620, 1395, 1.1, CYA, 0)
    def cam_light(s, t, d):
        q = ez(t / (d * .7)); s.cam(1.02 + .1 * q, cy=1050); s.motelw(t, 1); s.man(60 + 340 * q, 1210, .95, JS, run=t * 9 if q < 1 else None, back_=q > .8, arms=DN, **J) if q < .97 else s.man(400, 1210, .95, JS, mouth=1, arms=((-112, -100, -104, -10), (140, -180, 190, -230)), **J); s.ring(653, 1010, 130, t - d * .6) if t > d * .6 else None
    def cam_zoom(s, t, d):
        h = d * .48; z = ez((t - h) / .25); s.cam(1.0 + .16 * z + .04 * t / d, 10 * math.sin(t * 50) * max(0, 1 - abs(t - h) / .25), 0, cy=960); s.rect(-300, -200, 1800, 2400, (222, 120, 126), 0); s.rect(110, 560, 860, 860, WHT, 15); s.rect(160, 610, 760, 760, (22, 34, 84), 12)
        if t < h: s.glow(540, 980, 520, CYA, .7); s.circ(540, 980, 90 + 8 * math.sin(t * 9), CYA, 10); s.text('?', 540, 985, 150, OUT)
        else: s.glow(560, 960, 560, CYA, .5); s.camera(540, 1010, 1.25, t)
        [s.poly([(160 + sd, 610), (290 + sd, 610), (240 + sd, 1000), (180 + sd, 1370), (160 + sd, 1370)], (240, 170, 150), 10) for sd in (0,)]; s.poly([(920, 610), (790, 610), (840, 1000), (900, 1370), (920, 1370)], (240, 170, 150), 10); s.line([(540, 610), (540, 650)], OUT, 8)
    def cam_door(s, t, d):
        s.cam(1.0 + .08 * ez(t / d), cy=1050); s.motelw(t, n0=5); x, y = 850, 1190; a = .3 + .05 * math.sin(t * 9); s.poly([(x - 40, y - 20), (380, 860), (380, 1380)], CYA, 0, a=a); s.poly([(x - 40, y - 20), (400, 1000), (400, 1260)], WHT, 0, a=a * .5)
        s.rect(395, 895, 160, 476, None, 15, line=RED); s.tag('THEIR ROOM', 470, 820, RED, 74, WHT, back((t - .25) / .3), -.04)
        s.sv(x, y, .9); [s.line([(0, 60), (dx, 240)], OUT, 28) or s.line([(0, 60), (dx, 240)], STEELD, 13) for dx in (-90, 0, 90)]; s.rect(-90, -80, 260, 150, (44, 46, 70), 13, r=22); s.rect(-170, -50, 90, 90, (28, 28, 46), 12, r=12); s.rect(-190, -58, 26, 106, CYA, 9, r=8); s.circ(130, -44, 15, RED if math.sin(t * 9) > 0 else (90, 30, 40), 6); s.rs()
    def zach(s, x, y, k, t, **kw): a = dict(Z); a.update(kw); s.man(x, y, k, **a); s.sv(x, y, k, rot=kw.get('rot', 0)); [s.circ(sd * 28, -318, 25, None, 7) for sd in (-1, 1)]; s.line([(-5, -318), (5, -318)], OUT, 7); s.rs()
    def cam_zach(s, t, d):
        h = d * .42
        if t < h: s.cam(1.0 + .08 * t / h, cy=1000); s.grad([(0, hx('3a2a10')), (.5, hx('b0803a')), (1, hx('3a2a10'))]); s.rays(YEL, t=t, a=.12); s.zach(540, 1230, 1.5, t, mouth=2, arms=((-130, -100, -60, -130), (130, -100, 60, -130))); s.tag('NEXT DOOR', 850, 760, YEL, 72, OUT, back((t - .2) / .3), .08)
        else:
            u = t - h; s.cam(1.0 + .08 * u / (d - h), cy=1000); s.rect(-300, -200, 1800, 2400, (222, 120, 126), 0); s.rect(560, 620, 360, 800, (60, 108, 136), 15); s.circ(870, 1060, 20, YEL, 8); s.rect(-300, 1420, 1800, 700, (66, 56, 88), 12); s.zach(400, 1200, 1.15, t, rot=.16, arms=((-120, -100, -110, 0), (130, -250, 110, -320)), mouth=0)
            for i in range(3): q = (u * 1.3 + i / 3) % 1; s.circ(560, 850, 60 + 150 * q, None, 12, 1 - q, YEL)
    def cam_fate(s, t, d):
        s.cam(1.0 + .14 * ez(t / d), cy=950); s.grad([(0, hx('08061a')), (.6, hx('3a1a5a')), (1, hx('08061a'))]); f = math.sin(t * 17) + math.sin(t * 6) > -.9; s.glow(540, 960, 620, PUR, .5 if f else .1); s.zach(540, 1240, 1.45, t, mouth=0, arms=DN); s.rect(-300, -200, 1800, 2400, (6, 4, 20), 0, a=.35 if f else .75); [s.text('?', x, y + 14 * math.sin(t * 4 + x), 190, PUR, 8, line=OUT) for x, y in ((170, 800), (910, 860), (880, 1240))]
    def cam_stop(s, t, d):
        s.cam(1.0 + .05 * t / d, cy=1000); s.rect(-300, -200, 1800, 2400, (150, 106, 76), 0); r = random.Random(2); [s.circ(r.uniform(-50, 1130), r.uniform(500, 1450), 5, (124, 84, 60), 0) for _ in range(90)]
        for i, (x, y, ro) in enumerate(((210, 860, -.06), (540, 830, .03), (870, 870, .05))):
            k = back((t - .1 - i * .28) / .25)
            if k <= 0: continue
            s.sv(x, y, k, rot=ro); s.rect(-140, -190, 280, 380, (250, 240, 214), 11); s.text('MISSING', 0, -140, 84, RED, maxw=240); s.rect(-90, -95, 180, 170, (176, 184, 200), 8); s.circ(0, -30, 42, (90, 96, 120), 0); s.rect(-64, 20, 128, 54, (90, 96, 120), 0, r=24); [s.line([(-90, 110 + j * 32), (90 - j * 40, 110 + j * 32)], (170, 156, 130), 9) for j in range(2)]; s.circ(0, -186, 17, RED, 7); s.rs()
        for i, (x, y) in enumerate(((210, 860), (540, 830), (870, 870))):
            if t > d * .32 + i * .18: s.sv(x + 80, y + 120, back((t - d * .32 - i * .18) / .2)); s.circ(0, 0, 56, GRN, 10); s.line([(-26, 2), (-6, 24), (28, -22)], WHT, 17); s.rs()
        k = back((t - d * .68) / .22)
        if k > 0: s.sv(540, 1210, k); s.poly([(150 * math.cos(PI / 8 + i * PI / 4), 150 * math.sin(PI / 8 + i * PI / 4)) for i in range(8)], RED, 15); s.text('STOP', 0, 4, 130, WHT); s.rs()
    def cam_call(s, t, d):
        s.cam(1.0 + .09 * ez(t / d), cy=980); s.grad([(0, hx('0a2a2a')), (.5, hx('1f7a5c')), (1, hx('0a2a2a'))]); s.rays(GRN, t=t, a=.12); [s.circ(540, 960, 380 + 190 * ((t * 1.4 + i / 3) % 1), None, 14, 1 - (t * 1.4 + i / 3) % 1, YEL) for i in range(3)]; s.bigphone(540, 1005, 1.12, .05 * math.sin(t * 42), t, 'TIP LINE', 'KELLY COUNTY')
    def wheel(s, x, y, r, t, sp=.12, glowc=None):
        c = s.c; [s.line([(x, y), (x + sd * r * .62, y + r * 1.25)], OUT, 44) or s.line([(x, y), (x + sd * r * .62, y + r * 1.25)], STEELD, 24) for sd in (-1, 1)]
        for rr in (r, r * .84): s.circ(x, y, rr, None, 22); s.circ(x, y, rr, None, 9, line=(200, 120, 140))
        for i in range(8):
            a = PI / 2 + i * PI / 4 + sp * math.sin(t * .8) * .15; X, Y = x + r * math.cos(a), y + r * math.sin(a); s.line([(x, y), (X, Y)], OUT, 15); s.line([(x, y), (X, Y)], (170, 150, 180), 5); cc = (PINK, YEL, CYA, ORG)[i % 4]; cc = tuple(int(v * .72) for v in cc); w = 50; s.sv(X, Y, r / 380, rot=.06 * math.sin(t * 2 + i)); s.line([(0, 0), (0, 30)], OUT, 10); s.poly([(-w - 8, 34), (0, 4), (w + 8, 34)], cc, 9); s.rect(-w, 34, 100, 56, (30, 26, 52), 8); s.rect(-w, 84, 100, 42, cc, 9, r=10); s.rs()
        s.circ(x, y, 34, YEL, 11)
    def cam_wheel(s, t, d):
        q = ez((t - d * .45) / (d * .4)); s.cam(1.0 + .55 * q, cx=540, cy=1290 - 120 * q + 30); s.night(t, '0a0a2c', '2c2a6a', '7a4a8a', (890, 640)); s.skyline(1330, 8, (34, 22, 66), hmin=50, hmax=140, dens=.12); s.rect(-300, 1320, 1800, 900, (50, 58, 66), 12); s.wheel(540, 920, 330, t); s.grassf(t, 1400)
        if q > .3: s.glow(540, 1310, 130, YEL, .35)
        s.ring(540, 1318, 84, t - d * .62) if t > d * .62 else None
    def grassf(s, t, y): r = random.Random(4); [s.poly([(x - 14, y + 60), (x + 8 * math.sin(t * 2 + x), y - r.uniform(20, 80)), (x + 14, y + 60)], (54, 104, 74), 6) for x in [r.uniform(-40, 1120) for _ in range(34)] if abs(x - 540) > 110]
    def cam_four(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cy=1000); s.night(t, '0a0a2c', '2c2a6a', '5a3a7a', None); s.line([(540, 400), (540, 640)], OUT, 26); s.poly([(140, 740), (540, 590), (940, 740)], (170, 66, 100), 15); s.rect(190, 740, 700, 640, (28, 24, 50), 15); s.glow(540, 930, 420, YEL, .35)
        s.zach(540, 1260, 1.25, t, skin=(176, 190, 172), legs=False, mouth=0, rot=.13, arms=((-130, -80, -120, 20), (130, -80, 120, 20))); s.sv(540, 1260, 1.25, rot=.13); [s.rect(sd * 28 - 19, -334, 38, 30, (176, 190, 172), 0) or s.line([(sd * 28 - 12, -328), (sd * 28 + 12, -308)], OUT, 7) or s.line([(sd * 28 + 12, -328), (sd * 28 - 12, -308)], OUT, 7) for sd in (-1, 1)]; s.rs()
        s.rect(170, 1170, 740, 250, (170, 66, 100), 15, r=26); [s.rect(x, 740, 30, 440, (130, 46, 80), 10) for x in (176, 874)]; r = random.Random(3)
        for i in range(11): x = 190 + i * 70; L = r.uniform(60, 190); s.line([(x + 12 * math.sin(j * 1.2 + i), 742 + j * L / 6) for j in range(7)], (50, 120, 80), 13); s.circ(x + 8, 742 + L, 15, (70, 150, 96), 6)
        k = back((t - d * .5) / .25); s.sv(780, 1290, k, rot=-.12); s.circ(0, 0, 105, YEL, 13); s.text('#4', 0, 4, 130, OUT); s.rs()
    def cam_end(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cy=980); s.grad([(0, hx('12082e')), (.6, hx('4a2a7a')), (1, hx('12082e'))]); s.glow(540, 970, 620, CYA, .35); s.camera(540, 960, 1.3, t); q = back((t - .3) / .3); s.tag("ZACH'S?", 240, 1290, YEL, 92, OUT, q, -.06); s.tag("THE FIB'S?", 830, 1290, CYA, 92, OUT, back((t - d * .3) / .3), .06); s.tag('NOT CONFIRMED', 540, 650, RED, 80, WHT, back((t - d * .5) / .3), -.03)
    # ---------------------------------------------------------------- 2: Karen
    def karen(s, x, y, k, t, arms=DN, mouth=2, **kw):
        H, HD = (240, 206, 110), (196, 150, 70); s.sv(x, y, k); s.poly([(-98, -300), (-122, -380), (-60, -440), (40, -446), (120, -390), (128, -270), (70, -236), (-60, -250)], H, 11); s.rs(); s.man(x, y, k, (255, 130, 160), (244, 240, 236), H, arms, mouth=mouth, **kw); s.sv(x, y, k)
        s.poly([(-80, -330), (-88, -400), (-30, -446), (50, -440), (104, -380), (102, -300), (78, -262), (66, -340), (10, -384), (-40, -360)], H, 10); s.line([(-20, -420), (40, -396), (84, -340)], HD, 8); [s.line([(sd * 12, -338), (sd * 46, -358)], OUT, 10) for sd in (-1, 1)]; [s.circ(sd * 28, -318, 26, None, 7, line=(190, 40, 80)) for sd in (-1, 1)]; [s.circ(i * 20 - 40, -228 + 8 * (1 - abs(i - 2) / 2), 10, WHT, 5) for i in range(5)]; s.rs()
    def notice(s, x, y, k, l1, l2, rot=0):
        if k <= 0: return
        s.sv(x, y, k, rot=rot); s.rect(-170, -130, 340, 260, (255, 246, 214), 12, r=8); s.rect(-170, -130, 340, 66, RED, 10, r=8); s.text('HOA VIOLATION', 0, -96, 50, WHT); s.text(l1, 0, -10, 74, OUT, maxw=300); s.text(l2, 0, 68, 74, RED, maxw=300); s.rs()
    def burb(s, t, y0=1300, houses=True):
        s.night(t, '0a0a30', '2a2a72', '6a4a90', (880, 640))
        if houses:
            for i, (x, cc) in enumerate(((-80, (110, 130, 170)), (270, (150, 110, 150)), (640, (100, 140, 150)), (990, (140, 120, 160)))): s.rect(x, y0 - 210, 290, 220, cc, 12); s.poly([(x - 30, y0 - 205), (x + 145, y0 - 330), (x + 320, y0 - 205)], (76, 52, 90), 12); s.rect(x + 40, y0 - 150, 80, 80, YEL if i % 2 else (50, 50, 90), 9); s.rect(x + 170, y0 - 130, 74, 140, (70, 50, 80), 9)
        s.rect(-300, y0, 1800, 1000, (52, 104, 88), 12)
    def body(s, x, y, k, sock=CYA):
        """örtülü figür, kan yok"""
        s.sv(x, y, k); [s.rect(-262, -46 + i * 40, 60, 34, sock, 9, r=14) for i in range(2)]; c = s.c; c.new_path(); c.move_to(-230, 40); c.curve_to(-240, -70, -120, -60, -40, -80); c.curve_to(30, -120, 110, -90, 150, -80); c.curve_to(190, -140, 270, -110, 270, -30); c.line_to(280, 40); c.close_path(); s.fs(WHT, 12); [s.line([(a, -50), (a - 14, 30)], (200, 206, 224), 8) for a in (-120, -20, 90, 180)]; s.rs()
    def hoa_hook(s, t, d, end=False):
        s.cam(1.0 + .14 * ez(t / d), 4 * math.sin(t * 27), 0, cy=980); s.grad([(0, hx('4a0a3a')), (.5, hx('e0407a')), (1, hx('4a0a3a'))]); s.rays(YEL, cy=950, a=.15, t=t); a = 20 * math.sin(t * 13); s.karen(540, 1330, 1.55, t, ((-160, -170, -220, -250 + a), (150, -150, 190, -290 - a)), mouth=1); s.knife(540 + 190 * 1.55 + 10, 1330 + (-290 - a) * 1.55, .75, -PI / 2 + .25 + a * .01); s.notice(190, 905 + a, .92, 'RULE', 'BROKEN!', -.1)
    def hoa_map(s, t, d):
        z = ez(t / (d * .6)); s.cam(1 + .12 * z, cx=540, cy=1000); s.rect(-500, -300, 2200, 2700, (60, 110, 110), 0); c = s.c; c.new_path(); c.move_to(520, 720); c.curve_to(820, 660, 960, 840, 860, 1000); c.curve_to(760, 1120, 480, 1060, 440, 920); c.curve_to(420, 820, 440, 740, 520, 720); s.fs((36, 76, 140), 13); P = [(160, 400), (220, 800), (260, 1160), (620, 1260), (1300, 1220)]; s.line(P, OUT, 50); s.line(P, (190, 184, 200), 32)
        for x, y in ((110, 720), (350, 760), (130, 900), (360, 960), (150, 1060), (380, 1120), (540, 1190), (740, 1180), (920, 1160), (420, 1330), (620, 1350), (820, 1330), (200, 1280)): s.rect(x - 40, y - 26, 80, 56, (210, 180, 190), 8); s.poly([(x - 50, y - 26), (x, y - 66), (x + 50, y - 26)], (150, 76, 110), 8)
        s.text('LAKE BONNER', 660, 880, 88, WHT, 7, line=(20, 40, 90), maxw=380); s.rect(-500, -300, 2200, 2700, (10, 10, 50), 0, a=.22); s.circ(850, 700, 105, WHT, 14); [s.line([(850 + 78 * math.cos(i * PI / 6), 700 + 78 * math.sin(i * PI / 6)), (850 + 90 * math.cos(i * PI / 6), 700 + 90 * math.sin(i * PI / 6))], OUT, 7) for i in range(12)]; m = -PI / 2 + t * .35; s.line([(850, 700), (850 + 46 * math.cos(-PI / 2 + t * .03), 700 + 46 * math.sin(-PI / 2 + t * .03))], OUT, 15); s.line([(850, 700), (850 + 68 * math.cos(m), 700 + 68 * math.sin(m))], RED, 10); k = back((t - d * .6) / .3); s.sv(540, 1180, k, rot=-.05) if k > 0 else None
        if k > 0: s.rect(-250, -62, 500, 124, (20, 16, 36), 12, r=24); s.text('NO MAP MARKER', 0, 2, 92, YEL, maxw=440); s.rs()
    def hoa_paint(s, t, d):
        s.cam(1.0 + .06 * t / d, cy=1050); s.burb(t, 1330, False); s.rect(-300, 680, 1800, 660, (232, 120, 90), 13); [s.line([(x, 690), (x, 1330)], (196, 92, 70), 8) for x in range(-40, 1200, 120)]; w = ez((t - .15) / (d * .5)); s.rect(120, 760, 620 * w, 200, WHT, 0) if w > .02 else None; s.text('WHITE WASH', 430, 862, 150, RED, maxw=560) if w > .95 else None
        s.body(420, 1410, 1.0); s.sv(860, 1370, 1); s.rect(-70, -130, 140, 150, STEEL, 12, r=8); s.rect(-70, -130, 140, 50, WHT, 10); s.text('PAINT', 0, -32, 50, OUT); s.rs(); s.notice(830, 1090, .95 * back((t - d * .5) / .3), 'USE', 'CHIFFON WHITE', .06)
    def hoa_garden(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=1080); s.burb(t, 1250); s.body(440, 1400, 1.1, YEL); [s.leafy([(x, y), (x + 90, y)], 50) for x, y in ((40, 1330), (620, 1370))]
        for i, (x, y) in enumerate(((780, 1400), (930, 1390), (860, 1310))): s.circ(x, y - 50, 84, (52, 60, 84), 12, ry=76); s.poly([(x - 30, y - 120), (x, y - 160), (x + 30, y - 120)], (52, 60, 84), 10)
        s.sv(250, 1180, 1, rot=.15); s.rect(-12, -220, 24, 340, WOOD, 10); s.rect(-90, 110, 180, 24, STEEL, 9); [s.line([(-78 + i * 39, 134), (-78 + i * 39, 172)], OUT, 12) for i in range(5)]; s.rs(); s.notice(640, 860, 1.15 * back((t - .2) / .3), 'RULE 331', 'GARDEN', -.05)
    def hoa_pool(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=1080); s.burb(t, 1120); s.poly([(40, 1200), (1040, 1200), (1200, 1480), (-120, 1480)], (226, 220, 232), 13); s.poly([(140, 1235), (940, 1235), (1060, 1450), (20, 1450)], (40, 160, 214), 12); [s.line([(x, y + 6 * math.sin(t * 4 + x)), (x + 90, y + 6 * math.sin(t * 4 + x + 1))], WHT, 8, .7) for x, y in ((180, 1280), (760, 1300), (420, 1410), (820, 1400))]; s.circ(330, 1340 + 8 * math.sin(t * 3), 84, PINK, 12, ry=40); s.circ(330, 1340 + 8 * math.sin(t * 3), 40, (40, 160, 214), 9, ry=17)
        s.body(690, 1190, .95, GRN); s.notice(400, 880, 1.15 * back((t - .15) / .3), 'RULE 726', 'POOL USE', .05)
    def hoa_noise(s, t, d):
        h = d * .45; op = ez((t - d * .72) / .4); s.cam(1.0 + .06 * t / d, (6 * math.sin(t * 60) if t > h and op < .1 else 0), 0, cy=1050); s.burb(t, 1300); s.rect(140, 760, 800, 610, (60, 120, 150), 15); [s.line([(x, 775), (x, 1355)], (44, 92, 120), 11) for x in range(180, 930, 62)]; s.rect(140, 760, 800, 50, (80, 146, 176), 11)
        if op > 0: s.rect(540 - 300 * op, 830, 600 * op, 520, (20, 16, 40), 13); s.glow(540, 1080, 380 * op, YEL, .4); s.text('NOISE POLLUTION', 540, 930, 100, RED, maxw=520 * op) if op > .5 else None; s.body(540, 1330, .85 * op, ORG) if op > .5 else None
        else:
            s.line([(540, 815), (540, 1355)], OUT, 14); s.rect(460, 1040, 160, 130, YEL, 13, r=14); s.circ(540, 1040, 52, None, 30); s.circ(540, 1040, 52, None, 15, line=STEEL)
            if t > h: s.circ(650, 1060, 84, (190, 196, 210), 12); s.sv(650, 1060, 1, rot=t * 30); [s.line([(0, 0), (76 * math.cos(i * 1.57), 76 * math.sin(i * 1.57))], STEELD, 8) for i in range(4)]; s.rs(); s.poly([(690, 1040), (980, 1160), (950, 1260), (680, 1130)], ORG, 13); [s.line([(590, 1060), (590 - r_ * math.cos(a), 1060 - r_ * math.sin(a))], YEL, 9) for i in range(8) for a in [(i * .4 - 1.2 + math.sin(t * 50 + i))] for r_ in [120 + 90 * abs(math.sin(t * 37 + i * 2))]]
            else: [s.circ(540, 1060, 110 + 220 * ((t * 1.6 + i / 3) % 1), None, 15, 1 - (t * 1.6 + i / 3) % 1, PINK) for i in range(3)]
    def hoa_notes(s, t, d):
        s.cam(1.0 + .05 * t / d, cy=1000); s.grad([(0, hx('1a1240')), (.5, hx('5a3a8a')), (1, hx('1a1240'))]); s.rays(YEL, t=t, a=.08)
        for i, (x, y, a, b) in enumerate(((290, 760, 'WRONG', 'PAINT'), (790, 760, 'RULE 331', 'GARDEN'), (290, 1090, 'RULE 726', 'POOL USE'), (790, 1090, 'TOO', 'LOUD'))):
            s.notice(x, y, 1.2 * back((t - i * .16) / .25), a, b, (-.05, .04, .05, -.04)[i]); k = back((t - .5 - i * .16) / .2)
            if k > 0: s.sv(x + 170, y + 120, k); s.circ(0, 0, 50, GRN, 10); s.line([(-24, 2), (-6, 22), (26, -20)], WHT, 16); s.rs()
        s.tag('4 / 4', 540, 1340, GRN, 110, OUT, back((t - d * .6) / .3))
    def hoa_house(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=1100); s.burb(t, 1340, False); s.rect(110, 900, 620, 450, WHT, 15); s.poly([(60, 910), (420, 680), (780, 910)], (200, 70, 110), 15); s.rect(730, 1010, 260, 340, (236, 232, 240), 14); s.poly([(710, 1016), (800, 920), (1010, 1016)], (200, 70, 110), 13)
        s.rect(330, 1080, 170, 270, (150, 40, 80), 12); s.circ(470, 1220, 11, YEL, 5); [s.rect(x, 980, 120, 130, YEL, 11) or s.line([(x + 60, 980), (x + 60, 1110)], OUT, 8) for x in (160, 560)]; s.karen(620, 1160, .32, t); s.rect(560, 1112, 120, 130, WHT, 0); s.line([(112, 1112), (728, 1112)], (210, 206, 220), 6); s.rect(330, 1080, 170, 270, (150, 40, 80), 12); s.circ(470, 1220, 11, YEL, 5)
        [s.rect(-60 + i * 62, 1330, 40, 100, WHT, 9, r=8) for i in range(6)]; s.glow(880, 1210, 170, GRN, .6); s.rect(815, 1100, 130, 250, (80, 180, 130), 12); s.circ(920, 1230, 10, YEL, 5); k = back((t - d * .25) / .25); s.sv(415, 1215, k); s.line([(-70, -70), (70, 70)], RED, 30); s.line([(70, -70), (-70, 70)], RED, 30); s.rs(); b = 16 * math.sin(t * 8); s.arrow(880, 1080 + b, PI / 2, .85) if t > d * .5 else None
    def parlor(s, t):
        s.grad([(0, hx('6a2a5a')), (.7, hx('c06a8a')), (1, hx('c06a8a'))]); [s.line([(x, 400), (x, 1330)], (150, 74, 116), 16, .5) for x in range(-40, 1200, 90)]; s.rect(-300, 1330, 1800, 900, (96, 56, 74), 13)
        for x, cc in ((180, CYA), (900, GRN)): s.rect(x - 90, 620, 180, 200, GLD, 12); s.rect(x - 66, 644, 132, 152, cc, 7); s.circ(x, 712, 34, WHT, 7); s.poly([(x - 30, 690), (x - 26, 650), (x - 4, 680)], WHT, 6); s.poly([(x + 30, 690), (x + 26, 650), (x + 4, 680)], WHT, 6)
    def hoa_book(s, t, d):
        q = ez((t - d * .5) / (d * .2)); s.cam(1.0 + .07 * t / d, 0, 0, cy=1000); s.parlor(t); s.rect(130, 1270, 820, 70, WOOD, 13); [s.rect(x, 1330, 50, 300, WOODD, 12) for x in (180, 850)]; y = 920 + 190 * q; ro = -.06 * (1 - q); s.sv(540, y, 1, rot=ro); s.rect(-190, -230, 380, 400, (40, 110, 90), 15, r=14); s.rect(-190, -230, 56, 400, (28, 80, 66), 12, r=10); s.text('LAKE BONNER', 28, -130, 74, WHT, maxw=280); s.text('HOA', 28, -10, 170, YEL); s.text('RULES', 28, 108, 92, WHT); s.rs()
        if q < .9: [s.circ(540 + sd * 200, y + 60, 46, SKIN, 11, ry=60) for sd in (-1, 1)]
        if q > .9: s.rect(-300, -200, 1800, 2400, (20, 0, 20), 0, a=.35 * ez((t - d * .7) / .4)); s.poly([(1180, 400), (900, 560), (860, 1420), (1180, 1420)], (20, 10, 30), 0, a=.7 * ez((t - d * .72) / .4)); s.tag('CREAK...', 800, 660, WHT, 96, OUT, back((t - d * .74) / .25), .06)
    def hoa_attack(s, t, d):
        h = d * .5; s.cam(1.06, 12 * math.sin(t * 47), 8 * math.cos(t * 41), cy=1000); s.parlor(t); a = t < h; x = 760 - (120 * ez((t - h) / .3) if not a else 0); s.man(230, 1210, 1.05, JS, mouth=1, arms=((-120, -250, -50, -320), (120, -250, 50, -320)), rot=-.12, **J)
        s.karen(x, 1210, 1.15, t, ((-170, -230, -240, -280), (140, -150, 180, -300 + 20 * math.sin(t * 15))), mouth=1)
        if a:
            s.sv(x - 300, 1210 - 345, 1); s.rect(-34, -40, 68, 130, RED, 12, r=16); s.rect(-20, -72, 40, 36, INK, 8, r=6); s.rs(); r = random.Random(1)
            for i in range(26): q = (t * 2.2 + i / 26) % 1; s.circ(x - 340 - 200 * q, 1210 - 395 + (r.uniform(-1, 1) * 150) * q + 40 * q, 14 + 42 * q, ORG, 0, a=.65 * (1 - q * .7))
        else: s.knife(x - 276, 1210 - 400, .8, -PI / 2 - .35 + .2 * math.sin(t * 15))
    def bike(s, x, y, k, t, B=(60, 190, 130)):
        s.sv(x, y, k); [s.circ(wx, 0, 118, (34, 32, 48), 14) or s.circ(wx, 0, 78, (200, 206, 220), 8) or [s.line([(wx, 0), (wx + 76 * math.cos(i * PI / 4), 76 * math.sin(i * PI / 4))], OUT, 5) for i in range(8)] or s.circ(wx, 0, 20, STEEL, 8) for wx in (-250, 250)]
        for p, cc in (([(-250, 0), (-40, -60), (60, -50)], STEEL), ([(250, 0), (190, -240), (170, -300)], STEEL), ([(-60, -170), (60, -50)], B), ([(190, -220), (40, -60)], B)): s.line(p, OUT, 42); s.line(p, cc, 24)
        s.rect(-70, -130, 150, 110, STEELD, 12, r=20); s.poly([(-330, -230), (-40, -190), (60, -260), (170, -260), (190, -190), (80, -130), (-60, -140), (-180, -190)], B, 13); s.poly([(-310, -236), (-60, -206), (20, -240), (-10, -262), (-250, -264)], (50, 46, 66), 11); s.poly([(150, -150), (210, -190), (380, -170), (360, -140)], B, 11); s.line([(170, -300), (120, -340)], OUT, 26); s.rect(190, -300, 60, 70, WHT, 10, r=8); s.rs()
    def hoa_bike(s, t, d):
        q = ez(t / (d * .45)); s.cam(1.0 + .08 * t / d, cy=1100); s.rect(-300, -200, 1800, 2400, (236, 232, 240), 0); s.rect(90, 620, 900, 760, (40, 36, 64), 15); s.glow(540, 1000, 560, YEL, .55); s.rect(-300, 1380, 1800, 800, (110, 106, 130), 13); s.bike(540, 1262, 1.12, t); hh = 740 * (1 - q); s.c.save(); s.c.rectangle(97, 627, 886, 746); s.c.clip(); [s.rect(97, 627 + i * 124 - 740 * q, 886, 124, WHT, 9) for i in range(6)]; s.c.restore(); s.tag('YOURS!', 800, 760, GRN, 110, OUT, back((t - d * .55) / .3), .07)
    def hoa_end(s, t, d):
        s.cam(1.0 + .08 * ez(t / d), cy=1000); s.burb(t, 1300); s.karen(540, 1260, 1.15, t, ((-130, -110, -80, -140), (150, -170, 130, -300 + 14 * math.sin(t * 11)))); Q = (('PAINT', PINK, 200, 740, -.07), ('LAWN', GRN, 880, 760, .07), ('POOL', CYA, 200, 1120, .05), ('NOISE', ORG, 890, 1140, -.05)); [s.tag(w, x, y + 8 * math.sin(t * 4 + i), cc, 104, OUT, back((t - .15 - i * .14) / .25), ro) for i, (w, cc, x, y, ro) in enumerate(Q)]
    # ---------------------------------------------------------------- 3: Capri polisleri
    def cop(s, x, y, k, t, arms=DN, mouth=2, **kw):
        s.man(x, y, k, COP, COPD, (40, 34, 50), arms, mouth=mouth, shades=True, **kw); s.sv(x, y, k, rot=kw.get('rot', 0)); s.poly([(-86, -356), (-100, -420), (-50, -446), (50, -446), (100, -420), (86, -356)], COPD, 11); s.poly([(-84, -362), (84, -362), (70, -338), (-70, -338)], INK, 8); s.circ(0, -398, 19, GLD, 7); s.poly([(40, -180), (66, -190), (62, -150), (50, -140)], GLD, 6); s.rect(-96, -20, 192, 32, INK, 8); s.rect(-20, -20, 40, 32, GLD, 6); s.rs()
    def gold(s, x, y, k, t, arms=((-140, -170, -90, -60), (150, -200, 190, -310)), **kw): s.man(x, y, k, GLD, GLD, GLDD, arms, skin=(255, 222, 120), **kw); s.sv(x, y, k); s.rect(-64, -470, 128, 90, GLD, 11, r=8); s.rect(-100, -392, 200, 30, GLDD, 10, r=10); s.line([(-60, -200), (-60, -70)], (255, 244, 190), 13); s.rs()
    def bars(s, x, y, w, h, n=8, lw=26, cc=STEEL):
        [s.line([(x + i * w / (n - 1), y), (x + i * w / (n - 1), y + h)], OUT, lw + 14) for i in range(n)]; [s.line([(x + i * w / (n - 1), y), (x + i * w / (n - 1), y + h)], cc, lw) for i in range(n)]; [s.rect(x - 30, yy - 22, w + 60, 44, STEELD, 12, r=8) for yy in (y, y + h)]
    def gar(s, t):
        s.grad([(0, hx('1c1e2c')), (.6, hx('46485a')), (1, hx('1c1e2c'))]); [s.rect(-60 + i * 180 + (j % 2) * 90, 500 + j * 90, 174, 84, (64, 66, 84), 5) for j in range(10) for i in range(-1, 8)]; s.line([(540, 400), (540, 560)], OUT, 9); f = math.sin(t * 21) + math.sin(t * 8) > -1.1; s.poly([(470, 620), (510, 556), (570, 556), (610, 620)], RED, 11); s.glow(540, 660, 760, YEL, .42 if f else .12); s.rect(-300, 1350, 1800, 900, (74, 72, 88), 13)
    def flash(s, t):
        b = math.sin(t * 16) > 0; s.glow(0 if b else 1080, 900, 800, RED if b else (60, 110, 255), .5)
    def cop_hook(s, t, d, end=False):
        h = d * .55; 
        if t < h:
            s.cam(1.0 + .09 * t / h, cy=1000); s.plaza2(t); s.flash(t); s.cop(760, 1210, 1.12, t, ((-150, -150, -260, -170), (120, -110, 110, 0))); s.man(390, 1210, 1.12, JS, mouth=1, arms=UP, **J)
        else:
            u = t - h; s.cam(1.16 - .1 * ez(u / .4), 14 * math.sin(u * 50) * max(0, 1 - u / .25), 0, cy=1000); s.gar(t); s.man(540, 1210, 1.2, JS, mouth=1, arms=((-130, -150, -105, -230), (130, -150, 105, -230)), **J); s.bars(120, 590, 840, 800, 9)
    def plaza2(s, t, day=1):
        s.grad([(0, hx('2f86d8')), (.45, hx('8fd6f4')), (.62, hx('ffe6b8')), (1, hx('ffe6b8'))]); s.palm(60, 1330, 560, 1.25, 8 * math.sin(t * 2)); s.palm(1020, 1330, 520, 1.2, 8 * math.sin(t * 2 + 1)); s.rect(-300, 1310, 1800, 900, (236, 206, 190), 12); s.circ(540, 1380, 520, (250, 226, 206), 10, ry=90)
        s.rect(250, 1270, 580, 50, WHT, 12); [s.rect(x - 22, 880, 44, 400, WHT, 11) for x in (290, 455, 625, 790)]; s.rect(230, 846, 620, 44, WHT, 12); c = s.c; c.new_path(); c.arc(540, 846, 270, PI, 0); c.close_path(); s.fs((110, 200, 190), 14); s.line([(540, 576), (540, 530)], OUT, 14); s.circ(540, 524, 18, GLD, 8)
    def cop_map(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cy=1050); s.plaza2(t); s.gold(540, 1122, .62, t); k = back((t - .1) / .35); s.pin(540, 812 - 220 * (1 - k) + 8 * math.sin(t * 5), .95)
    def star(s, x, y, r, cc, k=1, rot=0):
        if k > 0: s.sv(x, y, k, rot=rot); s.poly([((r if i % 2 == 0 else r * .44) * math.sin(i * PI / 5), -(r if i % 2 == 0 else r * .44) * math.cos(i * PI / 5)) for i in range(10)], cc, 13); s.rs()
    def cop_stars(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=1000); s.night(t, '120a3a', '3a2a7a', '8a4a8a', None); s.skyline(1330, 6, (40, 26, 80), hmin=100, hmax=300, dens=.2); s.rect(-300, 1320, 1800, 900, (64, 58, 86), 12); s.flash(t); u = d * .36
        for i in range(5): on = i < 2 and t > u + i * .22; s.star(240 + i * 150, 680, 66, YEL if on else (70, 66, 100), (1 + .5 * (1 - ez((t - u - i * .22) / .2))) if on else 1)
        q = t > d * .74; s.man(540, 1180, 1.1, JS, mouth=1 if q else 0, arms=UP if q else DN, **J); s.cop(150, 1210, .9, t, ((-110, -100, -100, 0), (140, -190, 230, -200))); s.cop(930, 1210, .9, t, ((-140, -190, -230, -200), (110, -100, 100, 0))); s.tag('OK, OK!', 540, 1330, WHT, 96, OUT, back((t - d * .76) / .22), -.04)
    def cop_busted(s, t, d):
        h = d * .58; s.cam(1.0 + .06 * t / d, cy=1000); s.grad([(0, hx('101018')), (.5, hx('34343e')), (1, hx('101018'))]); g = (120, 120, 130); s.sv(540, 900, 1, rot=-.04); s.rect(-440, -130, 880, 260, (24, 24, 34), 14); s.text('BUSTED', 0, 6, 290, (150, 150, 162), maxw=780); s.rs(); q = ez(t / (d * .45)); s.line([(150, 1060), (150 + 780 * q, 1060 - 330 * q)], RED, 36) if q > .03 else None
        k = back((t - h) / .25); s.tag('YOU\'RE IN', 540, 1230, GRN, 170, OUT, k, .03)
    def cop_cage(s, t, d):
        s.cam(1.0 + .09 * ez(t / d), cy=1050); s.gar(t); s.man(270, 1210, .95, (190, 110, 90), hair=(70, 50, 50), arms=DN, mouth=2); s.man(540, 1210, .95, JS, arms=((-120, -150, -95, -230), (120, -150, 95, -230)), mouth=2, **J); s.man(810, 1210, .95, (90, 150, 190), hair=(220, 180, 100), arms=DN, mouth=2); s.bars(90, 800, 900, 570, 11, 20); x = -60 + 620 * ez(t / d); s.cop(x + 480, 1290, 1.15, t, ((-130, -110, -70, -130), (130, -110, 70, -130)), run=t * 5); s.tag('KEEP OUT', 250, 690, RED, 90, WHT, back((t - d * .55) / .3), -.05)
    def cop_gold(s, t, d):
        s.cam(1.0 + .12 * ez(t / d), cy=1050); s.gar(t); s.glow(620, 960, 560, GLD, .6); s.gold(620, 1220, 1.25, t, ((-130, -150, -105, -230), (130, -150, 105, -230)), mouth=2); s.man(190, 1250, 1.0, JS, mouth=1, arms=((-120, -100, -110, 0), (140, -160, 210, -210)), **J); s.bars(60, 580, 960, 820, 8, 22); [s.star(x, y, 34, WHT, abs(math.sin(t * 5 + i))) for i, (x, y) in enumerate(((430, 760), (830, 820), (800, 1120), (450, 1190)))]
    def cop_kick(s, t, d):
        h = d * .42; s.cam(1.03, 16 * math.sin(t * 55) * max(0, 1 - abs(t - h * .6) / .3), 0, cy=1050); s.gar(t); hit = t > h * .6; q = ez((t - h * .6) / .3); fall = ez((t - d * .62) / .3)
        s.bars(40, 620, 360, 750, 5, 22); s.man(330, 1190, 1.1, JS, mouth=1, arms=((-150, -200, -190, -120), (110, -220, 170, -290)), rot=-.14, legs=False, **J); p = [(300, 1180), (270, 1300), (260, 1410)]; s.line(p, OUT, 84); s.line(p, (70, 90, 150), 60); p = [(350, 1180), (460, 1150), (570 if hit else 500, 1110)]; s.line(p, OUT, 84); s.line(p, (70, 90, 150), 60); s.rect(p[-1][0] - 20, 1050, 56, 120, (50, 44, 60), 12, r=18)
        s.sv(600 + 60 * q, 1000, 1, rot=.3 * q); s.bars(-10, -360, 130, 730, 3, 20); s.rs(); s.cop(880, 1240 + 60 * fall, 1.0, t, UP, mouth=1, rot=1.35 * fall); s.star(560, 900, 120, YEL, 1.2 * back((t - h * .6) / .15)) if hit and t < h * 1.15 else None; s.text('WHAM!', 560, 700, 170, YEL, 10, line=OUT) if hit and t < h * 1.5 else None
        if fall > .8: [s.star(700 + 90 * math.cos(t * 5 + i * 2.1), 1130 + 30 * math.sin(t * 5 + i * 2.1), 30, YEL) for i in range(3)]
    def rearcop(s, t, op, inner=None):
        """polis arabası arkadan; op=bagaj açıklığı"""
        s.circ(540, 1400, 470, (0, 0, 0), 0, a=.35, ry=34); [s.rect(540 + sd * 330 - 60, 1290, 120, 120, INK, 12, r=20) for sd in (-1, 1)]; s.poly([(230, 960), (310, 740), (770, 740), (850, 960)], WHT, 15); s.poly([(290, 940), (350, 776), (730, 776), (790, 940)], (60, 90, 120), 11); b = math.sin(t * 16) > 0; s.rect(400, 690, 140, 52, RED if b else (110, 30, 40), 12, r=12); s.rect(540, 690, 140, 52, (60, 110, 255) if not b else (30, 40, 110), 12, r=12); s.glow(470 if b else 610, 710, 300, RED if b else (60, 110, 255), .6)
        s.rect(120, 950, 840, 370, COP, 15, r=40); s.rect(150, 1030, 130, 90, RED, 11, r=14); s.rect(800, 1030, 130, 90, RED, 11, r=14); s.rect(100, 1290, 880, 64, STEEL, 13, r=20)
        if op > .02: s.rect(290, 1260 - 290 * op, 500, 290 * op, (20, 16, 34), 13); s.glow(540, 1120, 340 * op, YEL, .55); inner() if inner and op > .6 else None; s.poly([(280, 960), (800, 960), (770, 960 - 230 * op), (310, 960 - 230 * op)], COP, 14); s.text('POLICE', 540, 960 - 110 * op, 110 * op + 1, WHT)
        else: s.text('POLICE', 540, 1080, 150, WHT); s.rect(440, 1190, 200, 66, WHT, 10, r=8)
    def cop_trunk(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cy=1100); s.gar(t); o = ez((t - d * .4) / .35)
        def inn(): s.rect(350, 1150, 180, 100, (96, 120, 84), 11, r=20); s.line([(400, 1150), (440, 1116), (480, 1150)], OUT, 14); s.phonep(620, 1180, .2, .2, CYA); s.rect(680, 1170, 80, 76, GRN, 9, r=8); s.text('$', 720, 1210, 70, WHT)
        s.rearcop(t, o, inn)
    def shotgun(s, x, y, k, rot=0):
        s.sv(x, y, k, rot=rot); s.poly([(-430, -10), (-240, -44), (-190, 34), (-280, 40), (-420, 90)], WOOD, 14); s.poly([(-250, 26), (-180, 26), (-210, 130), (-268, 124)], WOOD, 13); s.rect(-240, -50, 250, 84, GUNL, 14, r=12); s.rect(0, -44, 430, 32, (60, 64, 86), 12); s.rect(0, -6, 380, 30, (80, 86, 112), 12); s.rect(90, -16, 190, 60, WOOD, 13, r=16); [s.line([(120 + i * 32, -8), (120 + i * 32, 36)], WOODD, 8) for i in range(5)]; s.circ(-150, 46, 34, None, 12); s.rect(-150, -34, 110, 24, GLD, 8, r=6); s.rs()
    def cop_gun(s, t, d):
        s.cam(1.0 + .07 * t / d, cy=960); s.grad([(0, hx('0a2a3a')), (.5, hx('1f8a6c')), (1, hx('0a2a3a'))]); s.rays(YEL, t=t, a=.14); s.glow(540, 960, 520, YEL, .5); s.shotgun(540, 950 + 12 * math.sin(t * 4), 1.08 * back(t / .3), -.12); s.tag('ONE OF A KIND', 540, 1240, YEL, 110, OUT, back((t - d * .4) / .3), -.03)
    def cop_free(s, t, d):
        s.cam(1.0 + .06 * t / d, cy=1050); s.gar(t); q = ez((t - d * .35) / (d * .35))
        for i, (x, sh, hr) in enumerate(((270, (190, 110, 90), (70, 50, 50)), (810, (90, 150, 190), (220, 180, 100)))): s.glow(x, 1050, 330, GRN, .5 * q); s.man(x, 1200 - 24 * abs(math.sin(t * 8)) * q, .98, sh, hair=hr, arms=UP if q > .5 else DN, mouth=1 if q > .5 else 2); w = 1 - .82 * q; s.bars(x - 170, 690, 340 * w, 690, 5 if w > .6 else 3 if w > .35 else 2, 20 if w > .35 else 12)
        s.tag('FREE!', 540, 780, GRN, 130, OUT, back((t - d * .6) / .3))
    def cop_boat(s, t, d):
        s.cam(1.0 + .05 * t / d, cy=1100); s.day(t, 1000, 1); s.rect(-300, 1330, 1800, 900, (70, 66, 92), 13); [s.line([(x - (t * 500) % 240, 1440), (x + 100 - (t * 500) % 240, 1440)], YEL, 12) for x in range(0, 1500, 240)]; u = t / d; x = 200 + 560 * u; y = 1170 + 10 * math.sin(t * 9)
        [s.circ(x - 330 - i * 60, y + 30 - i * 4, 40 - i * 6, WHT, 0, a=.7) for i in range(4)]; s.man(x - 10, y - 50, .55, JS, legs=False, arms=((-100, -110, 40, -110), (110, -110, 150, -120)), mouth=1, **J); s.poly([(x - 320, y - 60), (x + 350, y - 90), (x + 210, y + 60), (x - 270, y + 60)], WHT, 14); s.poly([(x - 312, y - 20), (x + 290, y - 30), (x + 250, y + 10), (x - 296, y + 10)], RED, 9); s.poly([(x + 70, y - 80), (x + 120, y - 170), (x + 150, y - 170), (x + 190, y - 86)], (190, 236, 250), 10)
        s.car2(900 - 500 * u, 1390, .95, ORG, (70, 50, 50), t, t * 14, face=1); s.tag('OR', 540, 720, YEL, 130, OUT, back((t - d * .4) / .3))
    def cop_end(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cy=1000); s.gar(t); s.glow(540, 960, 600, GLD, .6); s.gold(540, 1240, 1.3, t, UP if math.sin(t * 5) > 0 else ((-150, -170, -190, -300), (150, -170, 190, -300)), mouth=1); s.bars(200, 600, 680, 790, 6, 22); s.tag('YES?', 150, 760, GRN, 120, OUT, back((t - d * .25) / .3), -.07); s.tag('NO?', 930, 760, RED, 120, WHT, back((t - d * .4) / .3), .07)
gart.G = G8
if __name__ == '__main__': gart.render(sys.argv[1], len(sys.argv) > 2)
