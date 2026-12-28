"""2026-12-29 sahneleri (gart.py + gart_1228.py üstüne). usage: gart_1229.py short1 [preview]"""
import cairo, math, random, sys
import gart, gart_1228
from gart import *
GH, GHD, SKIN = (150, 255, 210), (70, 190, 160), (238, 184, 146)
GUN, GUNL = (60, 64, 86), (110, 116, 140)
class G3(gart_1228.G2):
    # ---------------------------------------------------------------- ortak figür: (x, y) = kalça
    def man(s, x, y, k=1, shirt=ORG, pants=(70, 90, 150), hair=(90, 58, 44), arms=((-120, -90, -130, 10), (120, -90, 130, 10)), run=None, back_=False, shades=False, mouth=0, rot=0, skin=SKIN, front=True, legs=True):
        s.sv(x, y, k, rot=rot)
        if legs:
            for i, sd in enumerate((-1, 1)):
                if run is None: p = [(sd * 38, -10), (sd * 44, 100), (sd * 48, 200)]
                else: a = math.sin(run + i * PI); p = [(sd * 30, -10), (sd * 36 + a * 26, 95 - 34 * max(a, 0)), (sd * 44 - a * 14, 200 - 92 * max(a, 0))]
                s.line(p, OUT, 78); s.line(p, pants, 56); fx, fy = p[-1]; s.rect(fx - 44, fy - 8, 88, 44, (50, 44, 60), 9, r=16)
        def arm(a, sd):
            p = [(sd * 82, -190), a[:2], a[2:]]; s.line(p, OUT, 64); s.line(p[:2], shirt, 42); s.line(p[1:], skin, 40); s.line(p[:2], shirt, 42); s.circ(a[2], a[3], 32, skin, 8)
        if not front: arm(arms[0], -1); arm(arms[1], 1)
        s.rect(-96, -230, 192, 250, shirt, 11, r=44); s.rect(-30, -262, 60, 50, skin, 8); s.circ(0, -318, 74, skin, 10, ry=82)
        c = s.c; c.new_path(); c.move_to(-78, -320); c.curve_to(-84, -430, 84, -430, 78, -320)
        if back_: c.curve_to(70, -250, -70, -250, -78, -320)
        else: c.curve_to(50, -372, -50, -372, -78, -320)
        s.fs(hair, 9)
        if not back_:
            if shades: s.rect(-62, -338, 54, 36, INK, 5, r=8); s.rect(8, -338, 54, 36, INK, 5, r=8); s.line([(-12, -326), (12, -326)], INK, 9)
            else: [(s.circ(sd * 28, -318, 10, INK, 0), s.line([(sd * 14, -346), (sd * 44, -346)], OUT, 8)) for sd in (-1, 1)]
            if mouth == 0: s.line([(-22, -276), (22, -276)], OUT, 8)
            elif mouth == 1: s.circ(0, -270, 18, (90, 30, 40), 7)
            else: s.line([(-26, -270), (0, -280), (26, -270)], OUT, 8)
        if front: arm(arms[0], -1); arm(arms[1], 1)
        s.rs()
    def sea(s, t, y0, c1=(18, 60, 84), hi=(120, 210, 210), seed=3):
        s.rect(-500, y0, 2100, 1500, c1, 0); r = random.Random(seed)
        for i in range(34): yy = y0 + 12 + (r.random() ** 1.6) * 640; w = 50 + (yy - y0) * .32 * r.uniform(.5, 1.2); s.rect(r.uniform(-250, 1250) + 22 * math.sin(t * 1.5 + i), yy, w, 7, hi, 0, r=3, a=.4)
    def night(s, t, a='0a0a28', b='2a3a78', c1='4a6a92', moon=(200, 650)):
        s.grad([(0, hx(a)), (.45, hx(b)), (.66, hx(c1)), (1, hx(c1))]); s.stars(12, 80, 0, 900, t)
        if moon: s.moon(*moon, 60)
    # ---------------------------------------------------------------- 1: fener + hayalet gemi
    def ship(s, x, y, k, t, a=1):
        c = s.c; c.push_group(); s.sv(x, y + 10 * math.sin(t * 1.8), k, rot=.03 * math.sin(t * 1.4)); L = (20, 90, 84)
        for i, (mx, h) in enumerate(((-210, 430), (10, 540), (220, 400))):
            s.line([(mx, -60), (mx, -60 - h)], L, 20)
            for j in range(3 if i == 1 else 2):
                w = 112 - j * 20; y1 = -120 - j * 150; b = 20 + 8 * math.sin(t * 2 + i + j)
                c.new_path(); c.move_to(mx - w, y1 - 120); c.line_to(mx + w, y1 - 120); c.curve_to(mx + w + b, y1 - 70, mx + w + b, y1 - 40, mx + w - 6, y1); c.line_to(mx + w * .5, y1 - 16); c.line_to(mx + w * .2, y1 + 6); c.line_to(mx - w * .3, y1 - 18); c.line_to(mx - w + 6, y1); c.curve_to(mx - w + b, y1 - 40, mx - w + b, y1 - 70, mx - w, y1 - 120); s.fs(GH, 9, line=L)
                s.circ(mx + 30 - i * 26, y1 - 62, 17, L, 0)
            s.poly([(mx, -60 - h), (mx + 78, -40 - h + 8 * math.sin(t * 6)), (mx, -14 - h)], GHD, 8, line=L)
        s.line([(330, -90), (500, -190)], L, 20)
        c.new_path(); c.move_to(-390, -150); c.line_to(-250, -140); c.line_to(-240, -70); c.line_to(290, -70); c.line_to(400, -110); c.curve_to(370, 40, 300, 90, 240, 100); c.line_to(-290, 100); c.curve_to(-350, 60, -380, -40, -390, -150); s.fs(GHD, 12, line=L)
        s.line([(-370, -20), (350, -20)], GH, 9)
        for i in range(7): s.circ(-250 + i * 84, 30, 18, (225, 255, 240), 6, line=L)
        s.rs(); c.pop_group_to_source(); c.paint_with_alpha(a)
    def lighthouse(s, x, y, k, t, beam=True, ghosts=False):
        if beam:
            a = math.sin(t * 1.1) * .5
            for b in (a, a + PI): s.c.save(); s.c.translate(x, y - 640 * k); s.c.rotate(b); g = cairo.LinearGradient(0, 0, 1100, 0); g.add_color_stop_rgba(0, 1, .95, .6, .6); g.add_color_stop_rgba(1, 1, .95, .6, 0); s.c.new_path(); s.c.move_to(0, 0); s.c.line_to(1100, -170); s.c.line_to(1100, 170); s.c.close_path(); s.c.set_source(g); s.c.fill(); s.c.restore()
        s.sv(x, y, k); s.poly([(-120, 0), (-78, -540), (78, -540), (120, 0)], (236, 232, 226), 12); q = lambda v: 120 - 42 * v / 540
        for v0, v1 in ((90, 200), (310, 420)): s.poly([(-q(v0), -v0), (-q(v1), -v1), (q(v1), -v1), (q(v0), -v0)], (206, 62, 74), 9)
        for v in (250, 470): s.rect(-20, -v - 20, 40, 56, (40, 36, 60), 8, r=18)
        s.rect(-36, -86, 72, 86, (70, 50, 60), 9, r=20); s.rect(-112, -566, 224, 30, (70, 74, 100), 10, r=6); s.rect(-54, -690, 108, 124, (255, 236, 150), 10); s.line([(0, -690), (0, -566)], OUT, 7); s.poly([(-76, -690), (0, -770), (76, -690)], (206, 62, 74), 11); s.circ(0, -780, 13, YEL, 7)
        for i in range(7): s.line([(-108 + i * 36, -566), (-108 + i * 36, -622)], OUT, 6)
        s.line([(-110, -622), (110, -622)], OUT, 9); s.rs()
        if beam: s.glow(x, y - 630 * k, 230 * k, (255, 240, 160), .7)
        if ghosts: s.ghost(x - 90 * k, y - 640 * k, .3 * k / .8, t, 1); s.ghost(x + 90 * k, y - 640 * k, .3 * k / .8, t + 1, -1)
    def ghost(s, x, y, k, t, face=1, a=.9, rot=0, arm=0, scared=False):
        c = s.c; s.glow(x, y, 300 * k, GH, .35 * a); c.push_group(); s.sv(x, y + 8 * math.sin(t * 3) * k, k, kx=k * face, rot=rot) if False else (c.save(), c.translate(x, y + 8 * math.sin(t * 3) * k), c.rotate(rot), c.scale(k * face, k)); L = (24, 96, 90)
        for ex, ey in ((150 + 60 * arm, -40 - 90 * arm), (150, 30 - 20 * arm)): s.line([(50, 10), (ex, ey)], L, 58); s.line([(50, 10), (ex, ey)], GH, 38); s.circ(ex, ey, 27, GH, 8, line=L)
        c.new_path(); c.move_to(-100, -20); c.curve_to(-100, -230, 100, -230, 100, -20); c.line_to(110, 170)
        for i in range(5): xx = 110 - (i + 1) * 44; c.curve_to(xx + 30, 230 + 12 * math.sin(t * 6 + i), xx + 14, 230 + 12 * math.sin(t * 6 + i), xx, 170 + (20 if i % 2 else 0))
        c.close_path(); s.fs(GH, 11, line=L)
        s.rect(-96, -168, 192, 34, (40, 70, 110), 9, r=10, line=L); s.poly([(-86, -164), (-66, -240), (66, -240), (86, -164)], (40, 70, 110), 9, line=L); s.poly([(60, -152), (146, -136), (70, -130)], (30, 50, 84), 7, line=L); s.circ(0, -202, 17, YEL, 6, line=L)
        for xx in (6, 62): s.circ(xx, -88, 17, L, 0, ry=26 if scared else 20)
        s.circ(36, -34, 19, L, 0, ry=26) if scared else s.line([(8, -36), (34, -46), (62, -34)], L, 10)
        [s.line([(xx - 20, -122 + (14 if xx > 40 else 0) * -1 + 4), (xx + 22, -122 + (0 if xx > 40 else 14))], L, 10) for xx in (6, 62)] if not scared else None
        s.rs(); c.pop_group_to_source(); c.paint_with_alpha(a)
    def isle(s, x, y, w, cc=(40, 74, 76), h=90):
        c = s.c; c.new_path(); c.move_to(x - w, y); c.curve_to(x - w * .7, y - h, x - w * .3, y - h * 1.1, x, y - h); c.curve_to(x + w * .4, y - h * 1.1, x + w * .8, y - h * .7, x + w, y); c.close_path(); s.fs(cc, 10)
    def ship_hook(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cy=1080); s.night(t, '061224', '0f4650', '2c8a80', (900, 640)); s.glow(560, 1080, 720, GH, .42); s.sea(t, 1270, (10, 58, 72), GH); s.ship(520, 1240, 1.05, t, .96)
        s.c.save(); s.c.translate(0, 2580); s.c.scale(1, -.98); s.ship(520, 1240, 1.05, t, .16); s.c.restore(); s.fogband(1210, 130, t, .3, 5, (170, 240, 220))
    def ship_reveal(s, t, d):
        q = ez(t / .7); s.cam(1.0 + .14 * ez(t / d), cy=1050); s.night(t, '061224', '0f4650', '2c8a80', (170, 640)); s.sea(t, 1270, (10, 58, 72), GH); s.glow(560, 1000, 800 * q, GH, .6); s.ship(530, 1240, .92, t, q); s.fogband(1180, 150, t * 2, .45 * (1.2 - q), 5, (170, 240, 220))
        for i in range(12): a = i * PI / 6 + t * .2; s.poly([(540, 1000), (540 + 1700 * math.cos(a), 1000 + 1700 * math.sin(a)), (540 + 1700 * math.cos(a + .16), 1000 + 1700 * math.sin(a + .16))], GH, 0, a=.07 * q)
    def ship_gone(s, t, d):
        q = ez((t - .15) / (d * .5)); s.cam(1.05, cy=1050); s.night(t, '061224', '0f3a48', '2c6a70', (170, 640)); s.sea(t, 1270, (10, 50, 66), (120, 200, 200)); s.ship(530 + 60 * q, 1240, .92, t, .9 * (1 - q)); s.fogband(1080, 220, t * 3, .55, 8, (190, 220, 220))
        if q > .85: k = back((t - d * .55) / .3); s.sv(540, 960, max(k, .02)); s.text('?', 0, 0, 380, WHT, 14, line=OUT); s.rs()
    def ship_map(s, t, d):
        z = ez((t - .2) / (d * .5)); s.cam(1 + .35 * z, -60 * z, 90 * z, cx=760, cy=820); s.rect(-500, -300, 2200, 2700, (52, 140, 178), 0)
        for i in range(12): s.line([(-300, 480 + i * 110), (1500, 480 + i * 110)], (66, 156, 192), 5); s.line([(-100 + i * 130, 300), (-100 + i * 130, 2000)], (66, 156, 192), 5)
        s.poly([(-200, 500), (330, 520), (470, 640), (520, 800), (600, 950), (560, 1120), (460, 1260), (400, 1420), (300, 1560), (-200, 1600)], (150, 200, 140), 12)
        for p in ([(100, 520), (260, 900), (300, 1450)], [(-100, 980), (560, 1000)], [(260, 900), (470, 700)]): s.line(p, OUT, 44); s.line(p, (240, 232, 210), 28)
        s.poly([(760, 660), (800, 640), (830, 700), (826, 860), (800, 960), (766, 940), (752, 800)], (168, 214, 150), 11); s.line([(790, 660), (792, 930)], (240, 232, 210), 12)
        k = back((t - d * .4) / .3); s.pin(792, 730 - 130 * (1 - k), .9) if k > 0 else None; s.tag('LITTLE HARDIN', 730, 1030, YEL, 58, OUT, k)
    def climb(s, t, d):
        s.cam(1.0 + .06 * t / d, 0, 60 - 120 * ez(t / d), cy=1000); s.night(t, moon=(170, 640)); s.sea(t, 1290); s.isle(560, 1400, 620); s.poly([(720, 1310), (720, 1200), (800, 1140), (880, 1200), (880, 1310)], (110, 96, 116), 10); s.rect(770, 1240, 44, 72, (40, 32, 52), 8); s.lighthouse(480, 1310, .92, t); s.fogband(1230, 160, t, .3, 7)
        k = back((t - d * .45) / .3); s.sv(850, 760, max(k, .01)); s.circ(0, 0, 118, WHT, 12); [s.circ(92 * math.cos(i * PI / 6), 92 * math.sin(i * PI / 6), 7, INK, 0) for i in range(12)]; h = -PI / 2 + PI / 6 * min(1, max(0, t - d * .5) * .5); s.line([(0, 0), (50 * math.cos(h), 50 * math.sin(h))], OUT, 15); m = -PI / 2 + t * 3; s.line([(0, 0), (78 * math.cos(m), 78 * math.sin(m))], RED, 9); s.circ(0, 0, 11, INK, 0); s.rs()
    def deck(s, t, rail=True):
        s.night(t, '0a0a28', '1f2c66', '3a5a88', (880, 640)); s.sea(t, 1180); s.fogband(1130, 90, t, .3, 9)
        s.rect(330, 300, 420, 960, (255, 236, 150), 12); s.glow(540, 900, 640, (255, 240, 160), .4); [s.line([(x, 300), (x, 1260)], OUT, 12) for x in (435, 540, 645)]; s.rect(-300, 1260, 1800, 120, (84, 88, 118), 12); s.rect(-300, 1370, 1800, 900, (52, 54, 82), 10)
    def rail(s, x0=-100, x1=1200):
        for x in range(x0, x1, 130): s.line([(x, 1290), (x, 1130)], OUT, 26); s.line([(x, 1290), (x, 1130)], (150, 156, 184), 12)
        for y in (1130, 1210): s.line([(x0, y), (x1 - 20, y)], OUT, 28); s.line([(x0, y), (x1 - 20, y)], (150, 156, 184), 14)
    def keepers(s, t, d):
        j = 12 * math.sin(t * 16); s.cam(1.03 + .06 * t / d, cy=1000); s.deck(t); a = abs(math.sin(t * 7)); s.ghost(330 + j, 1010, 1.22, t, 1, .95, .08 * math.sin(t * 9), a); s.ghost(760 - j, 1010, 1.22, t + 1, -1, .95, -.08 * math.sin(t * 8), 1 - a); s.rail()
        if math.sin(t * 14) > .2: [s.line([(545 + 60 * math.cos(v), 930 + 60 * math.sin(v)), (545 + 130 * math.cos(v), 930 + 130 * math.sin(v))], YEL, 15) for v in [i * PI / 4 for i in range(8)]]
    def railing(s, t, d):
        q = max(0, t - .25) / .75; s.cam(1.0, 0, -40 * ez(q), cy=1000); s.night(t, '0a0a28', '1f2c66', '3a5a88', None); s.sea(t, 1330); [s.poly([(560 + i * 90, 1390), (600 + i * 90, 1310 - 30 * (i % 3)), (670 + i * 90, 1390)], (50, 52, 80), 9) for i in range(6)]
        s.rect(-300, 470, 330, 1200, (236, 232, 226), 12); s.rect(-300, 700, 330, 150, (206, 62, 74), 9); s.rect(-300, 960, 760, 60, (84, 88, 118), 12)
        s.ghost(210, 800, .9, t, 1, .95, 0, 1); 
        for x in range(60, 470, 95): s.line([(x, 960), (x, 850)], OUT, 22); s.line([(x, 960), (x, 850)], (150, 156, 184), 10)
        s.line([(20, 850), (455, 850)], OUT, 26); s.line([(20, 850), (455, 850)], (150, 156, 184), 12)
        x = 400 + 330 * min(q, 1.3); y = 760 - 260 * q + 470 * q * q
        s.ghost(x, min(y, 1500), .9, t, -1, .95 * (1 - ez((y - 1150) / 300)), 2.2 * min(q, 1.4), 1, True); [s.line([(x - 40 + i * 40, y - 230), (x - 40 + i * 40, y - 330)], WHT, 9, .7) for i in range(3)] if .5 < q < 1.3 else None
        if q > 1.25: r = (q - 1.25) * 260; s.circ(780, 1370, 40 + r, None, 10, max(0, 1 - r / 300), GH, ry=(40 + r) * .3)
    def journal(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), rot=-.02, cy=1000); s.rect(-300, -200, 1800, 2400, (70, 46, 50), 0); [s.line([(-300, y), (1500, y)], (52, 34, 40), 9) for y in range(500, 1900, 150)]; s.glow(900, 640, 620, ORG, .5)
        s.rect(870, 700, 60, 130, (240, 232, 210), 9, r=8); f = 10 * math.sin(t * 13); s.poly([(900, 590 - f), (928, 660), (900, 700), (872, 660)], YEL, 8)
        s.poly([(120, 760), (540, 800), (960, 760), (980, 1350), (540, 1380), (100, 1350)], (120, 70, 50), 13); s.poly([(150, 750), (540, 790), (540, 1345), (130, 1320)], (244, 230, 194), 9); s.poly([(930, 750), (540, 790), (540, 1345), (950, 1320)], (236, 220, 180), 9)
        r = random.Random(4); [s.line([(185, 850 + i * 62), (185 + r.randint(220, 310), 858 + i * 62)], (130, 104, 90), 9) for i in range(7)]
        q = ez((t - d * .4) / .7); c = s.c; c.save(); c.rectangle(560, 700, 390 * q, 700); c.clip(); I = (60, 50, 80)
        s.poly([(610, 1130), (890, 1130), (850, 1200), (650, 1200)], I, 6); [s.line([(x, 1130), (x, 1130 - h)], I, 9) for x, h in ((670, 180), (750, 230), (830, 170))]; [s.poly([(x - 34, 1130 - h), (x + 36, 1130 - h + 10), (x + 40, 1100), (x - 34, 1090)], (150, 140, 150), 6, line=I) for x, h in ((670, 170), (750, 220), (830, 160))]; [s.line([(600 + i * 60, 1230), (630 + i * 60, 1215), (660 + i * 60, 1230)], I, 7) for i in range(5)]; c.restore()
        s.ring(752, 1060, 190, t - d * .62) if t > d * .62 else None
    def dive(s, t, d):
        s.cam(1.0, 0, 30 - 60 * ez(t / d)); s.grad([(0, hx('2a8ab0')), (.4, hx('125a88')), (.75, hx('0a2c54')), (1, hx('0a2c54'))]); [s.poly([(200 + i * 200, 400), (260 + i * 200, 400), (420 + i * 230 + 20 * math.sin(t + i), 1500), (240 + i * 230 + 20 * math.sin(t + i), 1500)], (190, 240, 255), 0, a=.08) for i in range(4)]
        s.poly([(-200, 1290), (200, 1260), (560, 1300), (900, 1250), (1300, 1290), (1300, 2100), (-200, 2100)], (196, 170, 120), 11)
        s.poly([(560, 1290), (590, 1120), (700, 1150), (1100, 1130), (1100, 1300)], (92, 64, 60), 11); [s.line([(640 + i * 90, 1290), (630 + i * 90, 1030 - 30 * (i % 2))], OUT, 34) for i in range(5)]; [s.line([(640 + i * 90, 1290), (630 + i * 90, 1030 - 30 * (i % 2))], (120, 84, 72), 16) for i in range(5)]
        [s.line([(x + 14 * math.sin(t * 2 + j * .6 + x) * j * .3, 1300 - j * 34) for j in range(6)], (50, 150, 110), 17) for x in (60, 110, 470, 1000)]
        q = ez(t / (d * .6)); x, y = 150 + 170 * q, 700 + 240 * q; s.sv(x, y, .85, rot=.62); f = 16 * math.sin(t * 9)
        for sd in (-1, 1): p = [(-90, sd * 24), (-200, sd * 24 + sd * f), (-270, sd * 26 - sd * f)]; s.line(p, OUT, 56); s.line(p, (44, 50, 80), 36); s.poly([(-260, sd * 26 - 20 - sd * f), (-370, sd * 26 - 44 - sd * f), (-370, sd * 26 + 44 - sd * f), (-260, sd * 26 + 20 - sd * f)], YEL, 9)
        s.rect(-120, -140, 210, 66, YEL, 10, r=30); s.rect(-110, -80, 230, 150, (44, 50, 80), 11, r=60); s.line([(80, 20), (200, 60)], OUT, 56); s.line([(80, 20), (200, 60)], (44, 50, 80), 36); s.circ(214, 66, 26, SKIN, 8); s.circ(160, -30, 68, SKIN, 10); s.rect(150, -66, 80, 60, (150, 230, 255), 9, r=18); s.rs()
        [s.circ(x + 110 + 10 * math.sin(i + t * 5), y - 60 - ((t * 160 + i * 60) % 300), 9 + i * 3, None, 6, line=(200, 240, 255)) for i in range(5)]
        k = ez((t - d * .4) / .4); s.glow(490, 1220, 330 * k, GH, .8); s.knife(490, 1190, .8, -.9)
    def knife(s, x, y, k, rot):
        s.sv(x, y, k, rot=rot); s.poly([(-20, -34), (220, -30), (300, 10), (220, 34), (-20, 34)], (190, 240, 226), 11); s.line([(20, 0), (210, 2)], GHD, 9); s.rect(-46, -64, 34, 128, YEL, 10, r=8); s.rect(-190, -28, 146, 56, (70, 40, 70), 10, r=18); [s.line([(-160 + i * 34, -24), (-160 + i * 34, 24)], (120, 70, 110), 8) for i in range(3)]; s.circ(-200, 0, 28, (200, 60, 90), 9); s.rs()
    def lookout(s, t, d):
        s.cam(1 + .05 * t / d, cy=1050); s.grad([(0, hx('0a0a28')), (.4, hx('1f2c66')), (.62, hx('5a5a98')), (1, hx('5a5a98'))]); s.stars(12, 60, 0, 850, t); s.sea(t, 1180, (24, 54, 88)); s.fogband(1120, 90, t, .35, 9); s.rect(-300, 1290, 1800, 120, (84, 88, 118), 12); s.rect(-300, 1390, 1800, 900, (52, 54, 82), 10)
        s.man(360, 1200, 1.05, back_=True, arms=((-130, -150, -60, -310), (130, -150, 60, -310))); s.rect(296, 830, 128, 60, (40, 42, 62), 9, r=14); s.rail(-100, 1300)
        q = ez((t - d * .35) / .6); s.sv(790, 850, 1); s.circ(0, 0, 165, (24, 20, 48), 12); s.circ(0, 0, 138, None, 6, line=YEL); [s.text(L, 100 * math.cos(a), 100 * math.sin(a), 62, WHT) for L, a in (('N', -PI / 2), ('E', 0), ('S', PI / 2), ('W', PI))]; s.c.rotate(-PI * 1.1 + (PI * 1.1 - PI / 4) * q + .05 * math.sin(t * 9)); s.poly([(118, 0), (0, -24), (0, 24)], RED, 7); s.poly([(-90, 0), (0, -24), (0, 24)], (200, 206, 222), 7); s.circ(0, 0, 12, INK, 0); s.rs(); s.tag('NORTHEAST', 790, 1065, YEL, 66, OUT, back((t - d * .5) / .3))
    def ship_end(s, t, d):
        s.cam(1.06 - .06 * ez(t / d), cy=1050); s.night(t, '061224', '0f4650', '2c8a80', (900, 640)); s.sea(t, 1270, (10, 58, 72), GH); s.glow(640, 1080, 560, GH, .3); s.ship(700, 1240, .62, t, .5 + .3 * math.sin(t * 3)); s.isle(140, 1420, 420); s.lighthouse(190, 1340, .8, t); s.fogband(1230, 130, t, .3, 5, (170, 240, 220))
    # ---------------------------------------------------------------- 2: Immortal Man
    def bad(s, x, y, k, t, **kw): a = dict(shirt=(236, 72, 120), pants=(48, 50, 78), hair=(40, 34, 50), shades=True, mouth=2); a.update(kw); s.man(x, y, k, **a)
    def rifle(s, x, y, k, rot=0, cc=(84, 110, 92)):
        s.sv(x, y, k, rot=rot); s.poly([(-340, -20), (-180, -34), (-180, 34), (-250, 40), (-340, 96)], cc, 12); s.rect(-190, -36, 330, 72, cc, 12, r=12); s.rect(130, -18, 330, 26, GUNL, 10); s.rect(440, -30, 60, 50, GUN, 10, r=8); s.poly([(-140, 36), (-80, 36), (-100, 130), (-154, 126)], GUN, 11); s.rect(-20, 36, 70, 70, GUN, 11, r=8); s.rect(-110, -74, 24, 40, GUN, 8); s.rect(20, -74, 24, 40, GUN, 8); s.rect(-150, -124, 240, 56, GUN, 11, r=20); s.rect(80, -134, 44, 76, GUNL, 9, r=10); s.rect(-176, -130, 36, 68, GUNL, 9, r=10); s.rs()
    def town(s, t, y0=1000):
        s.grad([(0, hx('1f8fd8')), (.45, hx('9fe4f2')), (.6, hx('ffe6b8')), (1, hx('ffe6b8'))]); s.rect(-300, y0 - 60, 1800, 100, (60, 180, 200), 0); s.rect(-300, y0, 1800, 1300, (240, 214, 160), 8)
        for x, cc in ((-60, PINK), (250, (120, 210, 190)), (640, YEL), (900, (170, 150, 240))): s.rect(x, y0 - 190, 230, 220, cc, 10); s.poly([(x - 26, y0 - 186), (x + 115, y0 - 280), (x + 256, y0 - 186)], WHT, 10); s.rect(x + 34, y0 - 130, 60, 70, (80, 130, 170), 8); s.rect(x + 134, y0 - 110, 60, 140, (110, 74, 70), 8)
        s.rect(-300, y0 + 170, 1800, 190, (90, 92, 112), 9); [s.rect(-200 + i * 230, y0 + 256, 120, 14, YEL, 0) for i in range(7)]
    def scopev(s, t, zoom=1, red=False):
        c = s.c; c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.new_path(); c.rectangle(-600, -400, 2300, 2900); c.new_sub_path(); c.arc(540, 960, 430, 0, 2 * PI); c.set_source_rgb(.03, .03, .07); c.fill(); c.restore(); s.circ(540, 960, 432, None, 40); s.circ(540, 960, 432, None, 12, line=GUNL); C1 = RED if red else INK
        s.line([(120, 960), (470, 960)], C1, 7); s.line([(610, 960), (960, 960)], C1, 7); s.line([(540, 540), (540, 890)], C1, 7); s.line([(540, 1030), (540, 1380)], C1, 7); s.circ(540, 960, 9, RED, 0); [s.line([(540 - 16, 1080 + i * 60), (540 + 16, 1080 + i * 60)], C1, 6) for i in range(4)]
    def ped(s, x, y, k, t, i): s.man(x, y, k, [CYA, YEL, GRN, (190, 120, 255), WHT][i % 5], [(70, 90, 150), (120, 80, 70), (60, 60, 90)][i % 3], [(90, 58, 44), (230, 180, 90), (40, 34, 50)][i % 3], run=t * 6 + i, back_=i % 2 == 0)
    def scope_hook(s, t, d):
        s.cam(1.0 + .05 * t / d, cy=960); s.c.save(); s.cam(1.15); s.town(t, 980); s.ped(280, 1130, .62, t, 1); s.ped(860, 1100, .56, t, 2); s.bad(545, 1090, .92, t, arms=((-120, -90, -120, 20), (120, -90, 120, 20)), run=None); s.glow(545, 830, 210, RED, .35 + .2 * math.sin(t * 9)); s.c.restore(); s.scopev(t, red=True)
        s.rifle(540, 1320, .95, -.05, ORG); s.tag('DON\'T', 850, 690, RED, 100, WHT, 1 + .04 * math.sin(t * 9), .1)
    def rtower(s, x, y, k, h=1150, t=0):
        s.sv(x, y, k); W2 = lambda v: 150 - 110 * v / h; n = 8
        for lw, cc in ((26, OUT), (13, (224, 70, 80))):
            for sd in (-1, 1): s.line([(sd * 150, 0), (sd * 40, -h)], cc, lw)
            for i in range(n): a, b = h * i / n, h * (i + 1) / n; s.line([(-W2(a), -a), (W2(b), -b)], cc, lw * .7); s.line([(W2(a), -a), (-W2(b), -b)], cc, lw * .7); s.line([(-W2(b), -b), (W2(b), -b)], cc, lw * .7)
        s.rect(-130, -h * .82, 260, 26, GUNL, 9); s.rect(-90, -h - 10, 180, 24, GUNL, 9); s.line([(0, -h - 10), (0, -h - 150)], OUT, 18); s.circ(0, -h - 155, 17, RED if math.sin(t * 6) > 0 else (120, 30, 40), 7)
        for sd, v in ((-1, .6), (1, .7)): s.circ(sd * 100, -h * v, 52, WHT, 9, ry=60); s.circ(sd * 100, -h * v, 14, RED, 6)
        s.rs()
    def tower(s, t, d):
        q = ez(t / d); s.cam(1.0 + .25 * q, 0, 260 * q, cy=700); s.rect(-600, -900, 2300, 1000, hx('3a1a6a'), 0); s.grad([(0, hx('3a1a6a')), (.4, hx('e0607a')), (.66, hx('ffc070')), (1, hx('ffc070'))]); s.circ(200, 1000, 130, (255, 232, 140), 0); s.rect(-500, 1220, 2100, 300, (60, 130, 180), 0); s.rect(-500, 1330, 2100, 900, (200, 150, 110), 9); s.palm(130, 1360, 420, 1.1, 8 * math.sin(t * 2)); s.palm(960, 1370, 380, 1, 8 * math.sin(t * 2 + 1)); s.rtower(540, 1370, .72, 1020, t); s.arrow(462, 640, 0, .6) if t > d * .35 else None
    def lookback(s, t, d):
        b = t > d * .62; j = 10 * math.sin(t * 50) if b and t < d * .62 + .3 else 0; s.cam(1.0, j, 0); s.c.save(); z = 1.0 + (.55 * ez((t - d * .62) / .3) if b else 0); s.cam(z, 40 * math.sin(t * 1.4) * (0 if b else 1), 0, cy=900); s.town(t, 960)
        for i, (x, y) in enumerate(((170, 1110), (360, 1080), (760, 1080), (930, 1120))): s.ped(x + (18 * math.sin(t * 2 + i)), y, .6, t, i)
        s.bad(545, 1110, .72, t, back_=not b); s.c.restore(); s.scopev(t, red=b)
        if b: s.tag('!', 760, 700, RED, 170, WHT, back((t - d * .62) / .2), .08)
    def gesture(s, t, d):
        s.cam(1.05 + .16 * ez(t / d), cy=900); s.grad([(0, hx('2a0a20')), (.6, hx('a02a4a')), (1, hx('2a0a20'))]); [s.poly([(540, 900), (540 + 1700 * math.cos(a), 900 + 1700 * math.sin(a)), (540 + 1700 * math.cos(a + .2), 900 + 1700 * math.sin(a + .2))], RED, 0, a=.16) for a in [i * PI / 7 + t * .2 for i in range(14)]]
        q = ez((t - d * .25) / (d * .4)); hx_ = 118 - 210 * q; s.bad(540, 1560, 1.85, t, arms=((-150, -110, -140, 30), (170, -120, hx_, -236)), legs=False)
        if 0 < q < 1: s.line([(540 + 1.85 * 130, 1560 - 1.85 * 236), (540 + 1.85 * (hx_ + 30), 1560 - 1.85 * 236)], WHT, 12, .8)
    def running(s, t, d):
        q = ez(t / d * .9 + .05); s.cam(1.02, 7 * math.sin(t * 30) * q, 5 * math.sin(t * 24)); s.grad([(0, hx('1f8fd8')), (.45, hx('ffb070')), (.6, hx('ffe6b8')), (1, hx('ffe6b8'))]); s.rect(-300, 960, 1800, 1300, (240, 214, 160), 8); s.poly([(500, 960), (580, 960), (1300, 2000), (-220, 2000)], (90, 92, 112), 10)
        for i in range(6): v = ((t * 1.6 + i / 6) % 1) ** 2; s.rect(540 - 40 * v - 3, 960 + 900 * v, 80 * v + 6, 90 * v + 4, YEL, 0)
        [s.palm(540 + sd * (180 + 460 * v), 980 + 500 * v, 140 + 560 * v, .3 + 1.1 * v) for sd in (-1, 1) for v in (.15, .5)]; k = .3 + 1.05 * q; a = math.sin(t * 15); s.circ(540, 1010 + 360 * q + 30 * k, 130 * k, (0, 0, 0), 0, a=.3, ry=22 * k); s.bad(540, 1010 + 180 * q - 20 * abs(a), k, t, run=t * 15, arms=((-150, -110, -90, -190 - 60 * a), (150, -110, 90, -190 + 60 * a)))
        [s.line([(540 + 420 * math.cos(v), 1000 + 420 * math.sin(v)), (540 + 640 * math.cos(v), 1000 + 640 * math.sin(v))], WHT, 9, .6) for v in [i * .52 + int(t * 12) * .2 for i in range(12)]]
    def bullets(s, t, d):
        s.cam(1.03, 6 * math.sin(t * 40) * (1 if t < d * .5 else 0), 0); s.town(t, 1000); s.rect(-300, -200, 1800, 2400, (30, 10, 50), 0, a=.35); s.glow(620, 960, 520, CYA, .3); s.bad(620, 1180, 1.25, t, arms=((-150, -110, -150, 20), (150, -110, 150, 20)))
        for i in range(4):
            u = (t * 2.2 + i * .25) % 1; y = 860 + i * 95
            if u < .5: x = -60 + 1080 * u; s.rect(x, y, 70, 22, YEL, 7, r=10); s.line([(x - 130, y + 11), (x - 14, y + 11)], (255, 240, 180), 8, .7)
            else: v = (u - .5) * 2; s.rect(480 - 260 * v, y - 120 * v + 300 * v * v, 40, 20, GUNL, 7, r=8); [s.line([(500 + 30 * math.cos(a), y + 30 * math.sin(a)), (500 + 80 * math.cos(a), y + 80 * math.sin(a))], YEL, 11) for a in (2.2, 2.9, 3.6, 4.3)] if v < .35 else None
        s.tag('0 DAMAGE', 270, 700, CYA, 86, OUT, back((t - d * .45) / .3), -.07)
    def teleport(s, t, d):
        s.cam(1 + .06 * t / d); s.grad([(0, hx('14082e')), (.6, hx('5a2a8a')), (1, hx('2a1450'))]); s.stars(4, 40, 0, 1200, t); s.rtower(540, 1700, 1.5, 1150, t); n = min(3, int(t / d * 5)); P = [(250, 1290), (800, 1060), (330, 800), (640, 700)]
        for i, (x, y) in enumerate(P):
            if i > n: break
            a = 1 if i == n else .28; c = s.c; s.glow(x, y - 60, 260, (190, 120, 255), .6 * a); c.push_group(); s.bad(x, y, .56, t, arms=((-150, -150, -160, -250), (150, -150, 160, -250))); c.pop_group_to_source(); c.paint_with_alpha(a)
            if i == n: u = (t / d * 5) % 1 if n < 3 else 1; s.circ(x, y - 80, 100 + 160 * u, None, 13, max(0, 1 - u), (220, 180, 255))
        s.tag('PLAYER REPORTS', 700, 1330, ORG, 62, OUT, back((t - .3) / .3), -.05)
    def onehit(s, t, d):
        h = t > d * .5; j = 26 * math.sin(t * 60) * max(0, 1 - (t - d * .5) / .4) if h else 0; s.cam(1.04, j, j * .5); s.grad([(0, hx('2a0a20')), (.6, hx('c03048')), (1, hx('2a0a20'))]); [s.poly([(540, 1000), (540 + 1700 * math.cos(a), 1000 + 1700 * math.sin(a)), (540 + 1700 * math.cos(a + .18), 1000 + 1700 * math.sin(a + .18))], YEL, 0, a=.12) for a in [i * PI / 8 + t * .3 for i in range(16)]]
        q = ez((t - d * .32) / .22); k = .5 + 1.0 * q; s.bad(540, 1340, 1.5, t, arms=((-150, -120, -130, 0), (150, -110, 60, -100)), legs=False)
        s.sv(560 - 20 * q, 1235, k * .95); s.rect(-120, -100, 240, 210, SKIN, 12, r=60); [s.rect(-122 + i * 61, -130, 62, 120, SKIN, 10, r=28) for i in range(4)]; s.rect(-140, 0, 170, 66, SKIN, 10, r=32); s.rs()
        if h: [s.line([(540 + 250 * math.cos(v), 1225 + 250 * math.sin(v)), (540 + 390 * math.cos(v), 1225 + 390 * math.sin(v))], WHT, 18) for v in [i * PI / 6 for i in range(12)]]
    def chute(s, t, d):
        s.cam(1.0, 0, -40 + 90 * ez(t / d)); s.rect(-600, -300, 2300, 400, hx('1f6fc8'), 0); s.grad([(0, hx('1f6fc8')), (.6, hx('9fe4f2')), (1, hx('ffe6b8'))]); s.circ(170, 700, 90, (255, 244, 180), 0); [s.circ((x + t * 50) % 1500 - 200, y - t * 60, r, WHT, 0, ry=r * .4, a=.8) for x, y, r in ((100, 900, 130), (600, 1250, 170), (1100, 760, 120), (1300, 1080, 150))]; s.rtower(960, 1900, 1.1, 1150, t); s.bad(960, 640, .32, t, arms=((-150, -150, -170, -240), (150, -150, 170, -240)))
        k = max(.05, back((t - .1) / .4)); a = .12 * math.sin(t * 2.4); s.sv(440, 1010, 1, rot=a); c = s.c
        [s.line([(x * k, -290), (sd * 60, 10)], OUT, 7) for x, sd in ((-290, -1), (-100, -1), (100, 1), (290, 1))]
        c.save(); c.scale(k, 1); c.new_path(); c.move_to(-300, -280); c.curve_to(-270, -500, 270, -500, 300, -280); c.curve_to(250, -330, 150, -330, 100, -280); c.curve_to(50, -330, -50, -330, -100, -280); c.curve_to(-150, -330, -250, -330, -300, -280); s.fs(PINK, 12); c.new_path(); c.move_to(-100, -280); c.curve_to(-90, -400, -40, -440, 0, -444); c.curve_to(40, -440, 90, -400, 100, -280); c.curve_to(50, -330, -50, -330, -100, -280); s.fs(YEL, 9); c.restore()
        s.man(0, 210, .82, arms=((-120, -270, -76, -250), (120, -270, 76, -250)), mouth=1); s.rs()
    def flame(s, x, y, k, t, i=0):
        f = 26 * math.sin(t * 11 + i * 2)
        for cc, m, lw in ((RED, 1, 10), (ORG, .72, 0), (YEL, .42, 0)): s.sv(x, y, k * m); c = s.c; c.new_path(); c.move_to(-120, 0); c.curve_to(-150, -160, -40, -190, -50 + f, -330); c.curve_to(30, -260, 50, -220, 60, -170); c.curve_to(90, -200, 90, -230, 86 + f * .4, -260); c.curve_to(150, -150, 140, -60, 120, 0); c.close_path(); s.fs(cc, lw); s.rs()
    def molotov(s, t, d):
        h = d * .42; s.cam(1.03 + .05 * t / d); s.grad([(0, hx('14082e')), (.6, hx('6a2a3a')), (1, hx('3a1420'))]); s.rect(-300, 1330, 1800, 900, (60, 44, 60), 10); hit = t > h
        if hit: s.glow(640, 1080, 760, ORG, .6)
        s.bad(660, 1140, 1.0, t, mouth=1 if hit else 2, arms=((-160, -190, -170, -300), (160, -190, 170, -300)) if hit else ((-120, -90, -120, 20), (120, -90, 120, 20)))
        if hit: q = back((t - h) / .3); [s.flame(420 + i * 120, 1370 + 14 * (i % 2), max(.02, q) * (.9 + .25 * (i % 2)), t, i) for i in range(5)]
        else:
            q = t / h; s.sv(60 + 560 * q, 1050 - 520 * math.sin(q * PI) * .7, 1, rot=q * 9); s.rect(-46, -60, 92, 170, (90, 160, 90), 11, r=22); s.rect(-20, -120, 40, 70, (90, 160, 90), 10); s.poly([(-14, -120), (14, -120), (24, -176), (-10, -168)], WHT, 8); s.flame(4, -160, .35, t); s.rs()
        s.tag('REPORTED TO WORK', 330, 690, ORG, 62, OUT, back((t - d * .6) / .3), -.05)
    def immortal(s, t, d):
        s.cam(1 + .07 * t / d, cy=960); s.grad([(0, hx('2a1450')), (1, hx('b0444a'))]); s.skyline(1500, 21, (60, 22, 74), hmin=150, hmax=460); s.sv(540, 960, 1, rot=-.03); s.rect(-310, -380, 620, 780, (245, 232, 200), 12, r=12); s.text('WHO IS HE?', 0, -310, 110, INK); s.rect(-230, -240, 460, 450, (120, 170, 190), 10); s.c.save(); s.c.rectangle(-225, -235, 450, 440); s.c.clip(); s.bad(0, 330, 1.12, t, legs=False); s.c.restore(); s.text('THE IMMORTAL MAN', 0, 300, 92, RED, maxw=540); s.rs()
        s.tag('NOT EXPLAINED', 760, 1165, YEL, 74, OUT, back((t - d * .55) / .3), -.06)
    def scope_end(s, t, d):
        s.cam(1.0 + .06 * t / d); s.c.save(); s.cam(1.1 + .1 * t / d, cy=900); s.town(t, 980); s.ped(280, 1130, .62, t, 1); s.ped(860, 1100, .56, t, 2); s.bad(545, 1110, .8, t, back_=t < d * .3); s.c.restore(); s.scopev(t, red=t > d * .3); s.tag('JUMP', 240, 1330, GRN, 100, OUT, back((t - d * .4) / .3), -.07); s.tag('FIGHT', 840, 1330, RED, 100, WHT, back((t - d * .62) / .3), .07)
    # ---------------------------------------------------------------- 3: Hyde Island
    def pine(s, x, y, k, cc=(20, 62, 62)):
        s.sv(x, y, k); s.rect(-14, -60, 28, 70, (60, 44, 56), 8); [s.poly([(-110 + i * 24, -50 - i * 90), (0, -210 - i * 90), (110 - i * 24, -50 - i * 90)], cc, 9) for i in range(3)]; s.rs()
    def eyes(s, x, y, k=1, cc=GRN): [(s.glow(x + sd * 24 * k, y, 60 * k, cc, .8), s.circ(x + sd * 24 * k, y, 14 * k, cc, 0)) for sd in (-1, 1)]
    def island(s, x, y, w, seed=1, k=.62):
        r = random.Random(seed); [s.pine(x + v * w * .82, y - 74 + 26 * abs(v) , k * r.uniform(.8, 1.15), (16, 48, 56)) for v in [-1 + i / 7 for i in range(15)]]; s.isle(x, y, w, (34, 70, 66), 80); [s.pine(x + v * w * .7, y - 40 + 16 * abs(v), k * r.uniform(.8, 1.1)) for v in [-1 + i / 4 for i in range(9)]]
    def skiff(s, x, y, k, t, n=1, face=1):
        s.sv(x, y + 7 * math.sin(t * 3), k, k * face, .03 * math.sin(t * 3)); [s.man(-30 + i * 130 - (n - 1) * 60, -10, .52, [ORG, (190, 120, 255)][i], hair=[(90, 58, 44), (60, 34, 40)][i], back_=True, legs=False) for i in range(n)]; s.rect(-220, -80, 60, 90, (60, 64, 86), 9, r=12); s.poly([(-200, -40), (230, -50), (170, 60), (-170, 60)], WHT, 11); s.line([(-185, 0), (200, -8)], RED, 14); s.rs()
    def isle_hook(s, t, d):
        s.cam(1.0 + .13 * ez(t / d), cy=1050); s.night(t, '0a0820', '2a2a62', '58628e', (820, 660)); s.glow(540, 1050, 640, RED, .22); s.sea(t, 1190, (24, 48, 82)); s.island(540, 1220, 480); [s.eyes(x, y, .8, RED) for x, y in ((420, 1130), (700, 1120)) if (t + x) % 2.4 > .15]; s.fogband(1150, 90, t, .35, 4); s.skiff(330 + 70 * t / d, 1380, .95, t); s.tag('KEEP OUT', 830, 1310, RED, 74, WHT, 1, .06)
    def isle_end(s, t, d): s.cam(1.1 - .1 * ez(t / d), cy=1050); s.night(t, '0a0820', '2a2a62', '58628e', (820, 660)); s.sea(t, 1190, (24, 48, 82)); s.island(540, 1220, 480); [s.eyes(420 + i * 130, 1125 + 14 * (i % 2), .8, RED) for i in range(3) if t > d * (.15 + i * .2)]; s.fogband(1150, 90, t, .35, 4); s.skiff(400, 1380, .95, t)
    def isle_map(s, t, d):
        z = ez((t - .2) / (d * .5)); s.cam(1 + .4 * z, 0, 170 * z, cx=520, cy=760); s.rect(-500, -300, 2200, 2700, (52, 140, 178), 0); [s.line([(-300, 480 + i * 110), (1500, 480 + i * 110)], (66, 156, 192), 5) for i in range(12)]
        s.poly([(-300, 930), (120, 900), (330, 960), (520, 930), (760, 970), (1000, 910), (1400, 930), (1400, 2100), (-300, 2100)], (150, 200, 140), 12); [(s.line(p, OUT, 44), s.line(p, (240, 232, 210), 28)) for p in ([(100, 920), (300, 1200), (420, 1700)], [(-300, 1240), (1400, 1180)], [(760, 980), (700, 1200), (900, 1700)])]; r = random.Random(3); [s.pine(r.uniform(-60, 1120), r.uniform(1040, 1560), .3, (60, 140, 110)) for _ in range(16)]
        s.poly([(420, 730), (500, 680), (610, 690), (660, 750), (600, 810), (470, 806)], (120, 176, 130), 11); [s.pine(x, y, .26, (40, 110, 90)) for x, y in ((470, 780), (530, 740), (590, 780))]; k = back((t - d * .35) / .3); s.pin(540, 740 - 130 * (1 - k), .9) if k > 0 else None; s.tag('LUMMOX COUNTY', 540, 1075, WHT, 54, OUT)
    def woods(s, t, seed=2, y0=1340, moon=(860, 640)):
        s.night(t, '081020', '16324a', '2c5a62', moon); r = random.Random(seed); [s.pine(-60 + i * 90, y0 - 60, r.uniform(1.0, 1.5), (18, 52, 62)) for i in range(14)]; s.fogband(y0 - 180, 80, t, .22, 6); s.rect(-300, y0 - 70, 1800, 1200, (26, 50, 56), 0); [s.pine(x, y0 + 20, k, (14, 40, 48)) for x, k in ((30, 1.9), (1050, 2.0))]; s.rect(-300, y0, 1800, 1200, (34, 60, 58), 9)
    def dart(s, t, d):
        h = d * .55; hit = t > h; q = ez((t - h) / .5); s.cam(1.03, 12 * math.sin(t * 50) * max(0, 1 - (t - h) / .3) if hit else 0, 0); s.woods(t); s.man(470, 1190, 1.1, back_=True, run=None if hit else t * 8, rot=.32 * q)
        X, Y = 560, 1030
        if not hit: u = ez((t - h * .55) / (h * .45)); x = 1250 - (1250 - X) * u; y = 900 + (Y - 900) * u
        else: x, y = X + 26 * q, Y + 26 * q
        s.line([(1300, 860), (x + 90, y - 20)], WHT, 6, .5) if not hit and t > h * .55 else None; s.sv(x, y, 1, rot=.2 + .3 * q); s.line([(-20, 0), (30, 0)], OUT, 10); s.rect(26, -18, 90, 36, CYA, 9, r=10); s.poly([(116, 0), (176, -44), (160, 0), (176, 44)], RED, 9); s.rs()
        if hit: [s.text('*', X + 180 * math.cos(t * 4 + i * 2.1), 740 + 40 * math.sin(t * 4 + i * 2.1), 130, YEL, 7, line=OUT) for i in range(3)]; s.rect(-300, -200, 1800, 2400, (0, 0, 0), 0, a=.55 * ez((t - h - .4) / .5))
    def container(s, t, d):
        s.cam(1.08 - .06 * ez(t / d), cy=1000); s.rect(-300, -200, 1800, 2400, (44, 60, 78), 0); s.poly([(-300, -200), (290, 640), (290, 1240), (-300, 2100)], (64, 88, 110), 11); s.poly([(1400, -200), (790, 640), (790, 1240), (1400, 2100)], (64, 88, 110), 11); s.poly([(-300, 2100), (290, 1240), (790, 1240), (1400, 2100)], (90, 74, 74), 11); s.rect(290, 640, 500, 600, (80, 106, 130), 11)
        for i in range(1, 6): u = i / 6; x = 290 - 590 * u * u * 1.0; s.line([(x, 640 - 840 * u * u), (x, 1240 + 860 * u * u)], (48, 68, 88), 11); s.line([(1080 - x, 640 - 840 * u * u), (1080 - x, 1240 + 860 * u * u)], (48, 68, 88), 11)
        s.line([(540, 640), (540, 1240)], OUT, 13); [s.line([(x, 660), (x, 1220)], (170, 180, 196), 13) for x in (480, 600)]; f = math.sin(t * 19) + math.sin(t * 7) > -.7; s.line([(540, 480), (540, 600)], OUT, 9); s.circ(540, 625, 30, YEL if f else (90, 80, 60), 9); s.glow(540, 700, 720, YEL, .38 if f else .08)
        s.man(540, 1330, .82, WHT, arms=((-130, -160, -90, -290), (130, -160, 90, -290)), mouth=1, legs=False); s.rect(420, 1345, 240, 60, (70, 90, 150), 10, r=30)
        k = back((t - d * .5) / .3)
        if k > 0: s.sv(835, 760, k); s.circ(0, 0, 128, WHT, 11); s.smg(0, 4, .33, GUNL); s.circ(0, 0, 128, None, 26, line=RED); s.line([(-88, -88), (88, 88)], RED, 26); s.rs()
    def collarp(s, x, y, k, on): s.sv(x, y, k); s.rect(-150, -44, 300, 88, (70, 74, 96), 13, r=40); s.rect(-54, -64, 108, 128, (40, 42, 62), 11, r=14); s.circ(0, -22, 24, (255, 60, 70) if on else (110, 30, 40), 8); s.rect(-34, 16, 68, 32, (20, 40, 36), 6); [s.rect(sd * 104 - 22, -32, 44, 64, (206, 62, 74), 8, r=8) for sd in (-1, 1)]; s.rs(); s.glow(x, y - 22 * k, 190 * k, RED, .6) if on else None
    def collar(s, t, d):
        s.cam(1.0 + .14 * ez(t / d), cy=1050); s.grad([(0, hx('1a0a20')), (.6, hx('6a1e3a')), (1, hx('1a0a20'))]); on = math.sin(t * 12) > 0; s.glow(540, 1030, 760, RED, .35 if on else .12); s.man(540, 1590, 2.0, WHT, mouth=1, legs=False, arms=((-150, -100, -150, 20), (150, -100, 150, 20))); s.collarp(540, 1120, 1.05, on); s.text('BEEP', 850 if on else 230, 980, 100, RED, 7, line=WHT)
    def tv(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cy=960); s.rect(-300, -200, 1800, 2400, (50, 68, 86), 0); [s.line([(x, 0), (x, 2000)], (38, 54, 72), 15) for x in range(-60, 1200, 110)]; s.glow(540, 930, 760, (190, 120, 255), .4); s.rect(-300, 1330, 1800, 900, (90, 74, 74), 11); [s.line([(540, 640), (540 + sd * 170, 520)], OUT, 14) for sd in (-1, 1)]
        s.rect(130, 620, 820, 640, (96, 70, 66), 15, r=40); s.rect(190, 680, 580, 520, (30, 20, 52), 12, r=50); [s.circ(860, y, 36, (200, 206, 220), 9) for y in (770, 880)]; [s.line([(815, 1000 + i * 34), (905, 1000 + i * 34)], OUT, 9) for i in range(5)]; [s.rect(x, 1260, 40, 80, OUT, 0) for x in (240, 800)]
        c = s.c; c.save(); c.rectangle(200, 690, 560, 500); c.clip(); s.glow(480, 940, 420, (190, 120, 255), .7); K = (20, 12, 36); s.poly([(230, 1260), (300, 1060), (660, 1060), (730, 1260)], K, 0); s.circ(480, 960, 130, K, 0, ry=150); s.rect(290, 860, 380, 34, K, 0, r=16); s.rect(370, 750, 220, 130, K, 0, r=30); s.eyes(480, 955, 1.7, GRN); r = random.Random(int(t * 15)); [s.rect(200, r.uniform(690, 1180), 560, r.uniform(4, 16), WHT, 0, a=.14) for _ in range(7)]; c.restore()
        if t > d * .45: s.tag('YOU = PREY', 480, 1110, RED, 104, WHT, back((t - d * .45) / .25), -.04)
    def leave(s, t, d):
        h = d * .58; hit = t > h; s.cam(1.02, 24 * math.sin(t * 60) * max(0, 1 - (t - h) / .5) if hit else 0, 0); s.night(t, '0a0820', '2a2a62', '58628e', (860, 650)); s.sea(t, 1180, (24, 48, 82)); s.island(140, 1210, 330, 2, .55); x = 330 + 320 * ez(t / h); s.skiff(x, 1330, .95, t)
        if not hit:
            on = math.sin(t * (10 + 30 * t / h)) > 0; s.glow(x - 28, 1220, 110, RED, .9) if on else None; n = max(1, 3 - int(t / h * 3)); s.tag(str(n), 540, 800, RED, 230, WHT, 1, pad=110)
        else: q = ez((t - h) / .35); v = [(630 + (r_ * q) * math.cos(i * PI / 11), 1140 + (r_ * q) * math.sin(i * PI / 11)) for i in range(22) for r_ in ((440 if i % 2 else 270),)]; s.glow(630, 1140, 900 * q + 1, ORG, .8); s.poly(v, ORG, 13); s.poly([(630 + (a - 630) * .62, 1140 + (b - 1140) * .62) for a, b in v], YEL, 0); s.text('BOOM!', 630, 1140, 230 * q + 1, WHT, 12, line=RED)
    def hunterp(s, x, y, k, t, rif=True):
        s.man(x, y, k, (74, 96, 70), (54, 60, 56), (40, 40, 50), arms=((-140, -110, 10, -90), (130, -120, 90, -60)), mouth=2); s.sv(x, y, k); s.rect(-82, -214, 164, 190, (50, 66, 56), 10, r=18); [s.rect(-66 + i * 48, -96, 38, 54, (86, 104, 80), 7, r=6) for i in range(3)]; s.rect(-88, -386, 176, 60, (62, 82, 60), 10, r=26); s.rect(-74, -346, 148, 50, (30, 34, 50), 9, r=16); s.rs(); s.eyes(x, y - 321 * k, k * 1.25, GRN)
        if rif: s.rifle(x + 40 * k, y - 80 * k, .66 * k, -.28)
    def dog(s, x, y, k, t, eye=RED):
        B = (92, 66, 60); s.sv(x, y, k); [(s.line([(lx, -60), (lx + 14 * math.sin(t * 9 + i * 2), 30)], OUT, 50), s.line([(lx, -60), (lx + 14 * math.sin(t * 9 + i * 2), 30)], B, 30)) for i, lx in enumerate((-110, -70, 70, 110))]; s.line([(-140, -120), (-220, -190 + 16 * math.sin(t * 14))], OUT, 44); s.line([(-140, -120), (-220, -190 + 16 * math.sin(t * 14))], B, 24); s.rect(-160, -170, 320, 130, B, 12, r=56); s.poly([(90, -140), (140, -250), (190, -220), (180, -90)], B, 11); s.rect(130, -290, 130, 116, B, 11, r=40); s.rect(220, -240, 110, 64, B, 11, r=24); s.circ(326, -226, 15, INK, 0); s.poly([(140, -280), (150, -350), (196, -286)], (60, 42, 44), 9); s.circ(218, -252, 11, YEL, 5); s.poly([(256, -178), (268, -152), (280, -178)], WHT, 5); s.line([(118, -176), (196, -150)], RED, 26); s.circ(150, -146, 17, (255, 60, 70), 6); s.rs()
    def hunter(s, t, d):
        s.cam(1.0 + .06 * t / d, cy=1050); s.woods(t, 5); s.glow(420, 900, 520, GRN, .25); s.hunterp(390, 1220, 1.15, t); k = back((t - d * .66) / .3); s.dog(745 + 380 * (1 - k), 1370, .85, t) if t > d * .66 else None
    def huts(s, t, d):
        s.cam(1.0 + .08 * ez(t / d), cy=1050); s.woods(t, 7); s.rect(260, 930, 460, 390, (120, 84, 72), 12); [s.line([(262, 930 + i * 56), (718, 930 + i * 56)], (96, 64, 58), 7) for i in range(1, 7)]; s.poly([(200, 940), (490, 740), (780, 940)], (70, 80, 100), 12); s.rect(340, 1030, 300, 290, (255, 224, 130), 12); s.glow(490, 1130, 640, YEL, .55); s.rect(370, 1230, 240, 90, (92, 124, 84), 10, r=6); s.smg(490, 1160, .45, GUNL); s.text('AMMO', 490, 1276, 62, YEL)
        s.line([(490, 740), (490, 690)], OUT, 12); s.circ(490, 680, 30, YEL, 9); s.glow(490, 680, 230, YEL, .7)
        if t > d * .55: q = ez((t - d * .55) / .3); s.eyes(910, 1010, 1.3 * q + .01, GRN); s.ring(910, 1010, 110, t - d * .6) if t > d * .6 else None
    def poacher(s, t, d): s.cam(1 + .07 * t / d); s.grad([(0, hx('14203c')), (.6, hx('2a6a5a')), (1, hx('14203c'))]); s.glow(540, 950, 720, YEL, .4); [s.poly([(540, 950), (540 + 1700 * math.cos(a), 950 + 1700 * math.sin(a)), (540 + 1700 * math.cos(a + .2), 950 + 1700 * math.sin(a + .2))], YEL, 0, a=.09) for a in [i * PI / 6 + t * .3 for i in range(12)]]; k = max(.02, back((t - .05) / .3)); s.rifle(485, 960 + 10 * math.sin(t * 4), 1.08 * k, -.14, (196, 130, 74)); s.tag('UNIQUE', 250, 700, GRN, 90, OUT, back((t - d * .3) / .3), -.08); s.tag('ISLAND POACHER', 540, 1280, YEL, 100, OUT, back((t - d * .55) / .3))
    def duo(s, t, d):
        s.cam(1 + .05 * t / d, cy=1050); s.grad([(0, hx('3a78c8')), (.45, hx('ffd59a')), (1, hx('ffd59a'))]); s.circ(860, 700, 90, (255, 244, 180), 0); s.sea(t, 1190, (60, 160, 190), (200, 240, 250)); s.island(540, 1220, 470, 3); s.skiff(420, 1370, 1.15, t, 2)
        if t > d * .5: s.tag('NO HUNT', 540, 840, CYA, 130, OUT, back((t - d * .5) / .3), -.05)
gart.G = G3
if __name__ == '__main__': gart.render(sys.argv[1], len(sys.argv) > 2)
