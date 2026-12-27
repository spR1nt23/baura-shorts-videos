"""2026-12-28 sahneleri (gart.py üstüne). usage: gart_1228.py short1 [preview]"""
import cairo, math, random, sys
import gart
from gart import *
SHELL, SHD, SKIN = (226, 74, 52), (170, 44, 40), (238, 184, 146)
class G2(gart.G):
    def sv(s, x, y, k=1, kx=None, rot=0): s.c.save(); s.c.translate(x, y); s.c.rotate(rot); s.c.scale(kx or k, k)
    def rs(s): s.c.restore()
    # ---------------------------------------------------------------- 1: crab
    def crab(s, x, y, k, t, eyes=True, clap=1):
        s.sv(x, y, k); b = 8 * math.sin(t * 6)
        for sd in (-1, 1):
            for i in range(4):
                a = 10 * math.sin(t * 11 + i * 1.6 + sd); p = [(sd * 170, 20 + i * 22), (sd * (310 + i * 8), -30 + i * 46 + a), (sd * (350 - i * 22), 130 + i * 26 + a * .3)]
                s.line(p, OUT, 46); s.line(p, SHD, 28)
            arm = [(sd * 190, -30), (sd * 320, -100 + b), (sd * 330, -210 + b)]; s.line(arm, OUT, 74); s.line(arm, SHELL, 54)
            s.sv(sd * 330, -290 + b, 1, sd); op = clap * (.32 + .3 * math.sin(t * 9 + sd))
            for q, r in ((1, op), (-1, -op * .5)):
                s.c.save(); s.c.translate(0, 70); s.c.rotate(r); s.poly([(0, 20), (q * 88, -40), (q * 96, -150), (q * 20, -240), (q * 34, -140), (q * 4, -60)], SHELL, 11); s.poly([(q * 60, -60), (q * 70, -140), (q * 48, -168), (q * 52, -100)], (250, 130, 90), 0); s.c.restore()
            s.circ(0, 80, 48, SHELL, 11); s.rs()
        s.c.new_path(); s.c.move_to(-250, 20); s.c.curve_to(-250, -170, 250, -170, 250, 20); s.c.curve_to(230, 150, -230, 150, -250, 20); s.fs(SHELL, 13)
        for dx, dy, r in ((-150, -30, 26), (-90, -76, 18), (140, -40, 24), (80, -84, 16), (0, -92, 13)): s.circ(dx, dy, r, (250, 130, 90), 0)
        s.poly([(-90, 52), (-60, 86), (-30, 56), (0, 90), (30, 56), (60, 86), (90, 52)], None, 10, close=False)
        for sd in (-1, 1):
            s.line([(sd * 62, -100), (sd * 76, -196 + b * .5)], OUT, 38); s.line([(sd * 62, -100), (sd * 76, -196 + b * .5)], SHELL, 20); s.circ(sd * 76, -214 + b * .5, 46, YEL if eyes else WHT, 10); s.circ(sd * 70, -208 + b * .5, 17, INK, 0); s.line([(sd * 124, -262 + b * .5), (sd * 34, -232 + b * .5)], OUT, 15)
        s.rs()
    def swamp(s, t, night=1, y0=1300):
        if night: s.grad([(0, hx('081a2e')), (.45, hx('145060')), (.68, hx('3f9a80')), (1, hx('3f9a80'))]); s.stars(6, 60, 0, 700, t); s.moon(900, 640, 62)
        else: s.grad([(0, hx('2a1658')), (.4, hx('c8506e')), (.66, hx('ffb870')), (1, hx('ffb870'))]); s.circ(220, 900, 120, (255, 230, 140), 0)
        far = (22, 62, 70) if night else (120, 60, 96); r = random.Random(4)
        for i in range(16): x = -150 + i * 95; h = r.randint(170, 380); s.circ(x, y0 - h * .75, 92, far, 0, ry=60); s.rect(x - 9, y0 - h * .75, 18, h, far, 0)
        s.rect(-400, y0, 1900, 1200, (20, 74, 88) if night else (110, 70, 110), 0)
        for i in range(16): xx = r.uniform(-100, 1100); yy = y0 + r.uniform(20, 600); w = r.uniform(60, 190); s.rect(xx + 18 * math.sin(t * 1.6 + i), yy, w, 7, (110, 210, 200) if night else (255, 190, 150), 0, r=3, a=.45)
    def cypress(s, x, y, k=1):
        s.sv(x, y, k); s.poly([(-60, 0), (-22, -120), (-18, -560), (18, -560), (22, -120), (60, 0)], (52, 42, 60), 9)
        for dx, dy, r in ((-90, -520, 90), (70, -560, 110), (0, -640, 100)): s.circ(dx, dy, r, (26, 86, 78), 9, ry=r * .62)
        for i in range(6): s.line([(-150 + i * 58, -510), (-154 + i * 58, -420 - (i % 3) * 26)], (90, 140, 110), 7)
        s.rs()
    def labhut(s, x, y, k, on, t):
        s.sv(x, y, k)
        for xx in (-280, -100, 100, 280): s.rect(xx - 12, -30, 24, 150, (84, 62, 60), 8)
        s.rect(-340, -50, 680, 34, (140, 104, 84), 9); s.rect(-300, -320, 600, 272, (176, 188, 180), 10)
        for i in range(1, 9): s.line([(-300 + i * 66, -316), (-300 + i * 66, -54)], (146, 158, 152), 5)
        s.poly([(-340, -316), (-280, -400), (280, -400), (340, -316)], (110, 70, 70), 10); w = (255, 232, 130) if on else (30, 36, 54)
        for xx in (-250, 120): s.rect(xx, -250, 130, 100, w, 9); s.line([(xx + 65, -250), (xx + 65, -150)], OUT, 6); s.glow(xx + 65, -200, 200, YEL, .45) if on else None
        s.rect(-60, -230, 110, 180, (90, 60, 66), 9); s.circ(210, -470, 64, (210, 218, 226), 9, ry=40); s.line([(210, -430), (210, -400)], OUT, 14); s.rs()
    def crab_hook(s, t, d):
        s.cam(1.02 + .12 * ez(t / d), cy=1050); s.swamp(t); s.cypress(60, 1400, 1.0); s.cypress(1040, 1420, 1.05); s.labhut(290, 1120, .42, True, t); q = ez((t + .5) / .8)
        s.crab(570, 1160 + 200 * (1 - q), 1.02, t)
        for i in range(3): s.c.new_path(); s.c.save(); s.c.translate(570, 1330); s.c.scale(1, .16); s.c.arc(0, 0, 300 + i * 90 + 30 * math.sin(t * 4), 0, 2 * PI); s.c.restore(); s.c.set_line_width(8); s.c.set_source_rgba(.6, .95, .9, .6 - .15 * i); s.c.stroke()
        s.rect(-200, 1338, 1500, 700, (20, 74, 88), 0, a=.72)
    def crab_end(s, t, d):
        s.cam(1.0 + .06 * ez(t / d), cy=1000); s.swamp(t); s.labhut(540, 1240, 1.15, True, t); s.cypress(30, 1430, 1); s.cypress(1060, 1430, 1)
        if t > d * .3:
            q = ez((t - d * .3) / .5)
            for x in (490, 590): s.glow(x, 1395, 70, YEL, .5 * q); s.circ(x, 1395 , 27 * q + .1, YEL, 8); s.circ(x, 1399, 9 * q + .1, INK, 0)
    def outpost(s, t, d):
        q = ez(t / d); s.c.save(); s.c.translate(-70 * q, 0); s.swamp(t, 0); s.cypress(120, 1390, .95); s.c.restore(); s.labhut(600 - 40 * q, 1240, 1.05, False, t); s.pin(590 - 40 * q, 800 - 14 * abs(math.sin(t * 4)), 1.1)
        x = -120 + 460 * q; s.poly([(x - 150, 1370), (x + 130, 1370), (x + 175, 1320), (x - 160, 1320)], (230, 236, 240), 9); s.circ(x - 140, 1270, 52, (180, 190, 205), 8); [s.line([(x - 140, 1270), (x - 140 + 46 * math.cos(t * 30 + a), 1270 + 46 * math.sin(t * 30 + a))], OUT, 7) for a in (0, 2.1, 4.2)]
        s.rect(x - 10, 1220, 60, 100, PINK, 8, r=20); s.circ(x + 20, 1190, 34, SKIN, 8)
    def breaker(s, t, d):
        on = t > d * .5; s.cam(1.0 + .08 * t / d); s.rect(-300, -200, 1800, 2400, (112, 128, 122) if on else (62, 74, 82), 0)
        for i in range(16): s.line([(-250 + i * 110, 0), (-250 + i * 110, 1920)], (94, 110, 106) if on else (50, 60, 70), 10)
        s.line([(540, 1290), (540, 2000)], OUT, 52); s.line([(540, 1290), (540, 2000)], (150, 156, 170), 32)
        s.rect(260, 640, 560, 680, (150, 160, 176), 14, r=26); s.rect(310, 690, 460, 580, (44, 48, 66), 10, r=14)
        for i in range(4):
            for sx in (350, 630): s.rect(sx, 730 + i * 130, 100, 84, (88, 96, 116), 8, r=10); s.circ(sx + 50, 772 + i * 130, 14, GRN if on else RED, 5)
        s.rect(480, 760, 120, 440, (24, 26, 40), 9, r=20); a = back((t - d * .4) / .25) if t > d * .4 else 0; y = 1110 - 250 * a; s.rect(462, y - 45, 156, 90, RED, 11, r=20); s.text('ON', 540, 725, 60, GRN) if on else s.text('OFF', 540, 725, 60, RED)
        if on:
            s.glow(540, 960, 760, YEL, .4 * (1 - ez((t - d * .5) / 1)) + .08)
            for i in range(7): v = i * .9 + int(t * 14); e = 330 + 60 * (i % 2); s.line([(540 + e * math.cos(v), 950 + e * math.sin(v)), (540 + (e + 45) * math.cos(v + .12), 950 + (e + 45) * math.sin(v + .12)), (540 + (e + 90) * math.cos(v), 950 + (e + 90) * math.sin(v))], YEL, 11)
    def computer(s, t, d):
        s.cam(1 + .08 * t / d); s.grad([(0, hx('0a1830')), (1, hx('12384a'))]); s.glow(540, 900, 800, GRN, .28)
        s.rect(-200, 1330, 1500, 800, (110, 78, 70), 12); s.rect(150, 620, 780, 580, (206, 200, 180), 14, r=36); s.rect(210, 680, 660, 440, (10, 40, 34), 12, r=26); s.rect(430, 1200, 220, 80, (180, 174, 156), 12); s.rect(320, 1270, 440, 60, (206, 200, 180), 12, r=12)
        s.text('RESEARCH TERMINAL', 540, 750, 62, GRN); s.text('PASSWORD', 540, 850, 54, (120, 200, 150)); s.rect(260, 900, 560, 130, (18, 66, 54), 8, r=12, line=GRN); st = d * .52; n = int(cl((t - st) / .55) * 7 + .01); w = 'CLEAVES'[:n]
        s.text(w + ('_' if int(t * 4) % 2 and n < 7 else ''), 540, 967, 120, WHT) if w or int(t * 4) % 2 else None
        if n >= 7: s.tag('ACCESS GRANTED', 540, 1080, GRN, 58, OUT, back((t - st - .55) / .25))
        for i in range(10): s.rect(255 + i * 58, 1362, 48, 34, (230, 224, 206), 6, r=6)
    def crab_attack(s, t, d):
        b = t > d * .42; j = 14 * math.sin(t * 50) * max(0, 1 - (t - d * .42) / .6) if b else 0; s.cam(1.03, j, j * .6); s.rect(-300, -200, 1800, 2400, (52, 66, 76), 0)
        for i in range(16): s.line([(-250 + i * 110, 0), (-250 + i * 110, 1400)], (42, 54, 64), 10)
        s.rect(-200, 1370, 1500, 800, (92, 70, 66), 12); s.rect(210, 620, 660, 750, (30, 26, 44), 14)
        s.c.save(); s.c.rectangle(222, 632, 636, 732); s.c.clip(); s.c.translate(0, 100); s.swamp(t); s.c.restore()
        if not b:
            for x in (440, 640): s.glow(x, 990, 80, YEL, .5 * ez(t / .3)); s.circ(x, 990, 24, YEL, 6)
            q = ez(t / (d * .4)); s.rect(210, 620, 660 - 520 * q, 750, (120, 78, 66), 12); s.circ(210 + 610 - 520 * q, 1010, 18, YEL, 7)
        else:
            q = back((t - d * .42) / .3); s.glow(540, 1000, 800, RED, .4); s.crab(540, 1130, .55 + .75 * q, t * 1.5)
    def crab_grab(s, t, d):
        s.cam(1.04, 10 * math.sin(t * 34), 0); s.grad([(0, hx('3a0c1c')), (.6, hx('b0383c')), (1, hx('3a0c1c'))])
        for i in range(14): a = i * PI / 7 + t * .4; s.poly([(540, 960), (540 + 1700 * math.cos(a), 960 + 1700 * math.sin(a)), (540 + 1700 * math.cos(a + .2), 960 + 1700 * math.sin(a + .2))], YEL, 0, a=.10)
        s.crab(540, 1230, 1.0, t * 1.3); k = 1 + .02 * math.sin(t * 20)
        s.rect(150, 636, 780, 120, OUT, 10, r=60); f = .3 + .7 * ez((t - d * .4) / (d * .5)); s.rect(168, 654, 744 * f, 84, GRN if f > .8 else YEL, 0, r=42); s.text('BREAK FREE!', 540, 698, 82, WHT, 6, line=OUT)
    def bigsafe(s, t, d, code, st, back_, hue):
        n = int(cl((t - st) / .7) * 4 + .01); s.rect(190, 640, 700, 700, (100, 112, 138), 14, r=40); s.rect(240, 690, 600, 600, (126, 138, 166), 10, r=26)
        s.rect(290, 740, 500, 170, (14, 30, 34), 11, r=16)
        for i in range(4): s.text(code[i] if i < n else '-', 365 + i * 117, 827, 160, hue if i < n else (60, 90, 90))
        for i in range(3): s.circ(355 + i * 90, 1010, 30, (220, 226, 236), 8); s.circ(355 + i * 90, 1096, 30, (220, 226, 236), 8); s.circ(355 + i * 90, 1182, 30, (220, 226, 236), 8)
        s.sv(720, 1100, 1, rot=5 * ez((t - st - .7) / .5)); s.circ(0, 0, 96, (210, 216, 232), 12); [s.line([(0, 0), (84 * math.cos(a), 84 * math.sin(a))], OUT, 15) for a in (0, 2.1, 4.2)]; s.circ(0, 0, 26, RED, 8); s.rs()
        if n >= 4: s.glow(540, 960, 700, hue, .28 * (1 - .6 * ez((t - st - .7) / .6)))
    def crabsafe(s, t, d):
        s.cam(1 + .07 * t / d); s.grad([(0, hx('12303c')), (1, hx('1d5c58'))]); [s.rect(x, 480, 60, 880, (22, 74, 78), 0) for x in range(-100, 1200, 130)]; s.rect(-200, 1360, 1500, 800, (92, 70, 66), 12); s.bigsafe(t, d, '0072', d * .5, 0, GRN)
    def boathouse(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cy=1000); s.swamp(t, 0, 1240); s.poly([(420, 1250), (660, 1250), (900, 2000), (180, 2000)], (150, 108, 80), 10)
        for i in range(8): y = 1290 + i * 42 + i * i * 6; w = 120 + (y - 1250) * .32; s.line([(540 - w, y), (540 + w, y)], OUT, 6)
        s.rect(230, 880, 620, 380, (120, 72, 74), 12); [s.line([(230, 880 + i * 54), (850, 880 + i * 54)], (96, 54, 60), 6) for i in range(1, 7)]; s.poly([(180, 890), (540, 660), (900, 890)], (74, 92, 120), 12)
        s.rect(420, 1000, 240, 256, (60, 44, 60), 11); s.line([(540, 1000), (540, 1256)], OUT, 8); st = d * .55; n = int(cl((t - st) / .7) * 4 + .01); s.rect(330, 900, 420, 118, (14, 30, 34), 11, r=16)
        for i in range(4): s.text('0212'[i] if i < n else '-', 400 + i * 94, 961, 104, CYA if i < n else (60, 90, 100))
        s.circ(710, 1130, 16, GRN if n >= 4 else RED, 6); s.glow(540, 1130, 260, GRN, .4) if n >= 4 else None
    def smg(s, x, y, k, cc, rot=0):
        s.sv(x, y, k, rot=rot); s.rect(-330, -40, 150, 34, (90, 96, 116), 10, r=8); s.rect(-200, -80, 360, 116, cc, 12, r=18); s.rect(150, -56, 170, 30, (90, 96, 116), 10); s.rect(290, -70, 40, 130, (90, 96, 116), 10, r=10)
        s.poly([(-60, 36), (20, 36), (0, 220), (-76, 214)], (60, 64, 86), 11); s.poly([(90, 36), (156, 36), (186, 160), (120, 168)], cc, 11); s.rect(-120, -106, 60, 26, (60, 64, 86), 9); s.rect(60, -106, 40, 26, (60, 64, 86), 9); s.rect(-170, -40, 150, 34, WHT, 0, r=8, a=.3); s.rs()
    def prize(s, t, d):
        s.cam(1 + .07 * t / d); s.grad([(0, hx('1a0f3c')), (.6, hx('7a2a70')), (1, hx('1a0f3c'))]); s.glow(540, 950, 760, YEL, .4)
        for i in range(12): a = i * PI / 6 + t * .3; s.poly([(540, 950), (540 + 1700 * math.cos(a), 950 + 1700 * math.sin(a)), (540 + 1700 * math.cos(a + .2), 950 + 1700 * math.sin(a + .2))], YEL, 0, a=.09)
        for i in range(9): k = back((t - i * .05) / .3); x, y = 230 + (i % 3) * 310, 1330 - (i // 3) * 78; s.rect(x - 130, y - 36 * k, 260, 72 * max(k, .02), GRN, 9, r=10); s.circ(x, y, 22 * max(k, .02), (220, 255, 220), 6)
        if t > d * .38: k = back((t - d * .38) / .3); s.smg(540, 860 + 10 * math.sin(t * 4), 1.2 * max(k, .02), SHELL, -.08)
    # ---------------------------------------------------------------- 2: Mandy (tamamen özgün karikatür figür)
    def mandy(s, x, y, k, t, smile=1, shade=0, look=0, arm=None):
        s.sv(x, y, k); hair = (196, 92, 48)
        s.c.new_path(); s.c.move_to(-150, -40); s.c.curve_to(-190, -330, 190, -330, 150, -40); s.c.curve_to(190, 60, 170, 120, 130, 130); s.c.line_to(-130, 130); s.c.curve_to(-170, 120, -190, 60, -150, -40); s.fs(hair, 12)
        s.c.new_path(); s.c.move_to(-210, 420); s.c.curve_to(-210, 200, -120, 170, 0, 170); s.c.curve_to(120, 170, 210, 200, 210, 420); s.c.close_path(); s.fs((70, 180, 176), 12); s.poly([(-70, 172), (70, 172), (0, 250)], SKIN, 9); s.rect(-38, 90, 76, 100, SKIN, 9)
        s.circ(0, -30, 118, SKIN, 11, ry=136); s.c.new_path(); s.c.move_to(-122, -40); s.c.curve_to(-120, -190, 120, -190, 122, -40); s.c.curve_to(70, -80, 20, -110, -20, -128); s.c.curve_to(-50, -90, -90, -60, -122, -40); s.fs(hair, 9)
        bl = (t % 2.6) > 2.48
        for sd in (-1, 1):
            if bl: s.line([(sd * 48 - 20, -30), (sd * 48 + 20, -30)], OUT, 8)
            else: s.circ(sd * 48, -30, 25, WHT, 7); s.circ(sd * 48 + look * 9, -28, 11, INK, 0)
            s.line([(sd * 48 - 24, -72 + (sd * -8 if smile < 1 else 0)), (sd * 48 + 24, -72 + (sd * 8 if smile < 1 else 0))], (130, 56, 34), 10); s.circ(sd * 74, 18, 17, (240, 130, 120), 0, a=.5)
        s.c.new_path(); s.c.move_to(-48, 36); s.c.curve_to(-24, 80, 24, 80, 48, 36); s.c.close_path(); s.fs(WHT, 8) if smile == 1 else (s.c.new_path(), s.line([(-34, 50), (0, 56), (38, 42)], OUT, 9))
        s.rs()
        if shade: s.sv(x, y, k); s.c.rectangle(-230, -330, 230, 760); s.c.clip(); s.c.rectangle(-230, -330, 230, 760); s.c.set_source_rgba(.05, .02, .14, shade); s.c.rectangle(0, 0, 0, 0); s.rs()
    def cottage(s, t, night=0):
        if night: s.grad([(0, hx('0c0a26')), (.5, hx('2c1c5c')), (.72, hx('5a2a6e')), (1, hx('5a2a6e'))]); s.stars(8, 60, 0, 700, t); s.moon(180, 640, 56)
        else: s.grad([(0, hx('1f8fd8')), (.5, hx('8fe0f0')), (.72, hx('ffe6b8')), (1, hx('ffe6b8'))]); s.circ(180, 640, 70, (255, 240, 160), 0)
        s.rect(-300, 1180, 1700, 200, (40, 60, 110) if night else (60, 180, 200), 0); s.rect(-300, 1370, 1700, 900, (50, 70, 80) if night else (240, 214, 160), 8)
        for x in (250, 540, 830): s.rect(x - 16, 1240, 32, 150, (110, 84, 80), 8)
        w = (110, 90, 130) if night else (255, 150, 160); s.rect(190, 860, 700, 390, w, 12); [s.line([(196, 860 + i * 48), (884, 860 + i * 48)], tuple(int(v * .86) for v in w), 5) for i in range(1, 8)]
        s.poly([(140, 870), (260, 660), (820, 660), (940, 870)], (70, 74, 110) if night else (90, 150, 170), 12); s.rect(150, 1240, 780, 36, (120, 100, 120) if night else (240, 236, 226), 10)
        s.rect(600, 980, 150, 264, (60, 50, 90) if night else (70, 180, 176), 10); s.circ(730, 1120, 10, YEL, 4)
    def mandy_hook(s, t, d):
        z = 1.0 + .16 * ez(t / d); s.cam(z, cy=1000); s.cottage(t, 1); s.glow(540, 1000, 620, RED, .25); s.mandy(540, 1010, 1.28, t, 1, 0, math.sin(t * 2)); s.rect(-300, 1395, 1700, 800, (40, 50, 66), 0)
        c = s.c; g = cairo.LinearGradient(540, 0, 560, 0); g.add_color_stop_rgba(0, .05, .02, .16, .62); g.add_color_stop_rgba(1, .05, .02, .16, 0); c.set_source(g); c.rectangle(-300, 0, 1000, 1395); c.fill()
        for i, (x, y) in enumerate(((150, 760), (930, 820), (900, 1180))): s.text('?', x, y + 14 * math.sin(t * 4 + i), 200, RED, 9, line=WHT)
    def mandy_house(s, t, d):
        s.cam(1 + .12 * ez(t / d), cy=1100); s.cottage(t); s.palm(70, 1400, 560, 1.2, 8 * math.sin(t * 2)); s.palm(1010, 1410, 480, 1.1, 8 * math.sin(t * 2 + 1)); k = back((t - .1) / .4)
        s.mandy(400, 1190 + 400 * (1 - k), .74, t); s.rect(-300, 1455, 1700, 700, (240, 214, 160), 0)
        a = math.sin(t * 9) * .35; s.sv(540, 1290 + 400 * (1 - k), 1, rot=a); s.line([(0, 0), (40, -130)], OUT, 58); s.line([(0, 0), (40, -130)], SKIN, 38); s.circ(44, -150, 38, SKIN, 9); s.rs()
    def kitchen(s, y=1130):
        s.rect(-300, -200, 1800, 2400, (120, 196, 190), 0)
        for yy in range(500, y, 90):
            for xx in range(-60, 1160, 90): s.rect(xx, yy, 82, 82, (140, 212, 204) if (xx // 90 + yy // 90) % 2 else (156, 224, 214), 0, r=6)
        s.rect(-200, y, 1500, 60, (230, 222, 206), 11); s.rect(-200, y + 60, 1500, 900, (196, 136, 100), 11); [s.line([(x, y + 64), (x, 2000)], OUT, 8) for x in (90, 990)]
    def pipework(s, t, d):
        s.cam(1 + .08 * t / d, cy=1050); s.kitchen(870); s.rect(280, 830, 520, 60, (200, 210, 224), 11, r=14); s.line([(540, 830), (540, 690), (640, 690), (640, 740)], OUT, 56); s.line([(540, 830), (540, 690), (640, 690), (640, 740)], (214, 222, 236), 34)
        s.rect(130, 940, 820, 460, (46, 36, 54), 11); p = [(540, 930), (540, 1120), (700, 1120), (700, 1250), (560, 1250), (420, 1250), (420, 1010 + 370)]; s.line(p, OUT, 94); s.line(p, (170, 180, 200), 68)
        for x, y in ((540, 1040), (700, 1185), (490, 1250)): s.sv(x, y, 1, rot=0 if x != 490 else PI / 2); s.rect(-58, -24, 116, 48, YEL, 9, r=8); s.rs()
        a = .35 * math.sin(t * 7); s.sv(700, 1185, 1, rot=a); s.rect(50, -26, 260, 52, RED, 11, r=20); s.poly([(70, -26), (30, -70), (-40, -78), (-46, -44), (4, -36), (20, 0), (4, 36), (-46, 44), (-40, 78), (30, 70), (70, 26)], (190, 200, 216), 10); s.rs()
        s.sv(540, 1120, 1 + .12 * math.sin(t * 12)); s.text('?', 0, 0, 110, INK); s.rs()
        for i in range(4): q = (t * 1.3 + i * .25) % 1; s.circ(420 + 12 * math.sin(i * 3), 1300 + 100 * q, 10, CYA, 4)
    def thing(s, x, y, k, rot=0):   # belirsiz, çamurlu nesne - kan/gore yok
        s.sv(x, y, k, rot=rot); s.rect(-46, -170, 92, 330, (176, 158, 120), 12, r=46); s.rect(-26, -150, 52, 66, (214, 200, 166), 8, r=22); [s.line([(-24, yy), (24, yy)], (120, 104, 84), 7) for yy in (-30, -12, 60, 78)]
        s.poly([(-46, 90), (-20, 70), (10, 96), (46, 74), (46, 130), (40, 158), (-40, 158), (-46, 130)], (84, 96, 70), 9); s.circ(-34, 0, 13, (84, 96, 70), 0); s.circ(30, 30, 17, (84, 96, 70), 0); s.rs()
    def finger(s, t, d):
        z = 1 + .25 * ez(t / d); s.cam(z, 6 * math.sin(t * 30) * max(0, 1 - t), cy=960); s.kitchen(1500); s.rect(-300, -200, 1800, 2400, (10, 20, 40), 0, a=.5); s.glow(540, 940, 560, YEL, .55); k = back((t + .1) / .35)
        s.thing(540, 930, 1.45 * max(k, .02), .22 + .05 * math.sin(t * 5)); [s.circ(540 + dx, 1190 + ((t * 260 + o) % 220), 11, (110, 150, 120), 5) for dx, o in ((-70, 0), (-30, 90), (20, 160))]; s.ring(540, 940, 330, t - .3) if t > .3 else None
        [s.text('?', x, y + 10 * math.sin(t * 6 + x), 170, RED, 8, line=WHT) for x, y in ((130, 760), (950, 1120))]
    def snatch(s, t, d):
        s.cam(1.03); s.kitchen(1290); q = ez((t - .15) / .3); h = ez((t - d * .5) / .35)
        s.mandy(470, 960, 1.15, t, 0, 0, 1 if h < .5 else -1); s.rect(-200, 1290, 1500, 60, (230, 222, 206), 11); s.rect(-200, 1350, 1500, 900, (196, 136, 100), 11)
        x = 880 - 20 * q - 330 * h; y = 1010 + 200 * h; s.line([(660, 1310), (x + 10, y + 50)], OUT, 76); s.line([(660, 1310), (x + 10, y + 50)], SKIN, 54)
        if h < .85: s.thing(x, y - 20, .62, .3)
        s.circ(x, y + 30, 52, SKIN, 10); [s.line([(x - 40, y + 8 + i * 22), (x + 34, y + 6 + i * 22)], OUT, 6) for i in range(3)]
        if t < .6: [s.line([(900 + 120 * math.cos(a), 990 + 120 * math.sin(a)), (900 + 170 * math.cos(a), 990 + 170 * math.sin(a))], YEL, 13) for a in (-2.2, -1.5, -.8, -.1, .6)]
    def trunk(s, t, d):
        s.cam(1 + .07 * t / d, cy=1050); s.grad([(0, hx('0c1230')), (.6, hx('34306a')), (1, hx('34306a'))]); s.stars(4, 50, 0, 700, t); s.rect(-200, 1360, 1500, 800, (60, 58, 82), 10); q = back((t - .1) / .4); b = (120, 200, 190)
        s.poly([(190, 940), (890, 940), (850, 940 - 330 * q), (230, 940 - 330 * q)], b, 13); s.poly([(250, 920), (830, 920), (800, 940 - 300 * q), (280, 940 - 300 * q)], (80, 150, 146), 8)
        s.rect(130, 930, 820, 390, b, 13, r=50); s.rect(210, 930, 660, 220, (30, 26, 44), 11, r=16); s.glow(540, 1000, 380, YEL, .35)
        for x in (150, 830): s.rect(x, 1175, 100, 60, RED, 9, r=14)
        s.rect(420, 1200, 240, 70, WHT, 9, r=8); s.text('MANDY', 540, 1236, 60, INK); s.rect(110, 1290, 860, 60, (180, 188, 204), 11, r=26); [s.rect(x, 1330, 110, 70, (34, 32, 48), 10, r=16) for x in (190, 780)]
        a, b2 = back((t - d * .42) / .3), back((t - d * .7) / .3)
        if a > .01: s.sv(385, 1010 - 40 * a, max(a, .02) * 1.2, rot=-.3); s.rect(-110, -70, 160, 110, (214, 222, 236), 10, r=8); s.circ(-86, -46, 9, OUT, 0); s.rect(50, -62, 130, 36, (130, 80, 60), 9, r=12); s.rs()
        if b2 > .01: s.sv(710, 1020 - 40 * b2, max(b2, .02) * 1.2); s.circ(0, 0, 84, (178, 184, 200), 11); s.circ(0, 0, 60, None, 5, line=(140, 146, 164)); s.circ(0, 0, 34, (226, 196, 140), 9); s.poly([(60, 56), (150, 66), (150, 98), (30, 84)], (178, 184, 200), 9); s.rs()
        if t < 9 and b2 > .5: s.rect(210, 1100, 660, 60, (80, 150, 146), 10, r=10)
    def mop(s, t, d):
        s.cam(1 + .1 * ez(t / d), cy=980); s.cottage(t, 1); c = s.c; s.rect(200, 700, 680, 640, (72, 60, 100), 13); s.rect(250, 750, 580, 540, (255, 214, 120), 12); s.glow(540, 1000, 560, YEL, .4); c.save(); c.rectangle(256, 756, 568, 528); c.clip()
        m = 60 * math.sin(t * 5); K = (44, 26, 62); s.sv(500 + m * .25, 1010, .78, rot=.05 * math.sin(t * 5)); s.circ(0, -70, 100, K, 0, ry=118); s.poly([(-120, -60), (120, -60), (140, 80), (-140, 80)], K, 0); s.rect(-130, 40, 260, 460, K, 0, r=70); s.rs()
        s.line([(470 + m * .3, 930), (640 + m, 1262)], K, 22); s.line([(440 + m * .2, 1060), (560 + m * .7, 1100)], K, 44); s.poly([(590 + m, 1240), (690 + m, 1240), (720 + m, 1290), (560 + m, 1290)], K, 0); s.rect(262, 1200, 84, 90, K, 0, r=10); c.restore()
        s.line([(540, 750), (540, 1290)], OUT, 14); s.line([(250, 960), (830, 960)], OUT, 14); s.rect(170, 1290, 740, 46, (120, 100, 140), 11)
        for x in (196, 830): s.poly([(x, 740), (x + 54, 740), (x + 40, 1290), (x - 6, 1290)], PINK, 9)
        s.tag('REPORTEDLY', 760, 690, ORG, 66, OUT, back((t - d * .35) / .3), .07)
    def mtheory(s, t, d):
        s.cam(1 + .05 * t / d); s.rect(-300, -200, 1800, 2400, (150, 104, 74), 0); r = random.Random(5); [s.circ(r.uniform(-50, 1130), r.uniform(450, 1500), r.uniform(4, 12), (126, 84, 60), 0) for _ in range(130)]
        P = [(240, 760), (820, 740), (250, 1200), (830, 1210)]
        for i, (x, y) in enumerate(P):
            s.sv(x, y, 1, rot=(-.07, .06, .05, -.06)[i]); s.rect(-150, -130, 300, 280, WHT, 10); s.rect(-126, -106, 252, 190, ((60, 110, 130), (50, 60, 100), (90, 60, 100), (60, 100, 90))[i], 7)
            if i == 0: s.thing(0, -12, .45, 1.1)
            elif i == 1: s.rect(-70, -50, 90, 62, (214, 222, 236), 8); s.rect(20, -46, 70, 22, (130, 80, 60), 7)
            elif i == 2: s.line([(-40, -80), (30, 50)], YEL, 14); s.poly([(0, 40), (60, 40), (80, 76), (-20, 76)], WHT, 7)
            else: s.rect(-60, -50, 120, 100, (255, 214, 120), 8); s.line([(0, -50), (0, 50)], OUT, 7)
            s.rs()
        for x, y in P: s.line([(x, y - 118), (540, 960)], RED, 8); s.circ(x, y - 118, 16, RED, 6)
        s.sv(540, 990, 1); s.rect(-150, -190, 300, 380, WHT, 11); s.rect(-124, -164, 248, 280, (90, 70, 130), 7); s.c.rectangle(-120, -160, 240, 272); s.c.clip(); s.mandy(0, 0, .72, t, 1); s.rs(); s.text('MANDY', 540, 1143, 66, INK)
        if t > d * .45: s.tag('NOT CONFIRMED', 540, 1290, RED, 100, WHT, 1 + 1.2 * (1 - ez((t - d * .45) / .2)), -.05)
    def mandy_end(s, t, d): s.cam(1.0, cy=1000); s.c.save(); s.mandy_house(1.5 + t * .3, 3); s.c.restore(); s.grad([(0, (10, 4, 30, .55 * ez(t / d))), (1, (10, 4, 30, .55 * ez(t / d)))]); q = ez((t - d * .4) / .4); s.tag('TRUST', 270, 700, GRN, 90, OUT, back((t - d * .35) / .3), -.07); s.tag('RUN', 810, 700, RED, 90, WHT, back((t - d * .55) / .3), .07)
    # ---------------------------------------------------------------- 3: RV bunker
    def rv(s, x, y, k, t, ant=1, xray=0):
        s.sv(x, y, k); s.circ(0, 60, 420, (0, 0, 0), 0, a=.3, ry=24); B = (104, 148, 176)
        if ant:
            for i, (xx, h) in enumerate(((-300, 190), (-190, 260), (-20, 170), (90, 240), (250, 200))):
                w = 5 * math.sin(t * 3 + i); s.line([(xx, -330), (xx + w, -330 - h)], OUT, 15); s.line([(xx, -330), (xx + w, -330 - h)], (200, 206, 220), 6); [s.line([(xx - 44 + j * 9 + w, -330 - h + 28 + j * 34), (xx + 44 - j * 9 + w, -330 - h + 28 + j * 34)], OUT, 9) for j in range(3)]
            for xx, r in ((-250, 74), (165, 88), (-110, 50)): s.line([(xx, -330), (xx, -380)], OUT, 20); s.sv(xx, -400, 1, rot=-.5 + .08 * math.sin(t * 2 + xx)); s.circ(0, 0, r, (226, 230, 238), 10, ry=r * .55); s.line([(0, 0), (0, -r * .8)], OUT, 9); s.circ(0, -r * .8, 10, RED, 5); s.rs()
        s.poly([(-400, -20), (-400, -300), (-370, -334), (300, -334), (400, -180), (420, -120), (420, -20)], B, 13); s.poly([(-400, -150), (408, -150), (420, -110), (-400, -110)], (232, 226, 206), 7)
        s.poly([(300, -300), (380, -180), (260, -180), (260, -300)], (190, 230, 244), 9)
        for xx in (-340, -40): s.rect(xx, -280, 170, 100, (255, 226, 130) if t % 2.2 > .2 else (90, 80, 90), 10, r=10); s.line([(xx + 85, -280), (xx + 85, -180)], OUT, 7)
        s.rect(130, -290, 100, 270, (76, 112, 140), 10, r=10); s.circ(212, -150, 9, YEL, 4)
        for xx, yy, ww in ((-380, -70, 70), (-200, -50, 50), (330, -80, 60)): s.poly([(xx, yy), (xx + ww, yy - 12), (xx + ww - 10, yy + 22), (xx + 8, yy + 26)], (170, 100, 70), 0)
        for xx in (-250, 290): s.circ(xx, 0, 62, (40, 38, 58), 11); s.circ(xx, 0, 26, (190, 196, 210), 8)
        s.rs()
    def yard(s, t, night=0):
        if night: s.grad([(0, hx('0c0a26')), (.5, hx('2a2468')), (.72, hx('6a3a7e')), (1, hx('6a3a7e'))]); s.stars(9, 60, 0, 700, t); s.moon(930, 620, 54)
        else: s.grad([(0, hx('3a1a6a')), (.42, hx('e0607a')), (.7, hx('ffc070')), (1, hx('ffc070'))]); s.circ(860, 960, 130, (255, 232, 140), 0)
        s.skyline(1250, 81, (40, 30, 80) if night else (150, 62, 110), hmin=60, hmax=240, dens=.2)
        for i in range(30): x = -200 + i * 60; s.line([(x, 1100), (x + 150, 1290)], (120, 110, 140), 5); s.line([(x + 150, 1100), (x, 1290)], (120, 110, 140), 5)
        s.line([(-200, 1100), (1300, 1100)], (150, 140, 170), 12); [s.rect(x, 1080, 18, 220, (150, 140, 170), 6) for x in range(-60, 1200, 240)]
        s.rect(-300, 1290, 1800, 900, (84, 70, 84) if night else (176, 122, 92), 9)
    def rv_hook(s, t, d):
        s.rect(-300, -200, 1800, 2400, (12, 10, 38), 0); s.cam(.88 + .05 * ez(t / d), 0, -75, cy=1000); s.yard(t, 1); q = ez((t + .15) / .6); s.rect(-300, 1345, 1800, 900, (58, 44, 62), 10); s.rect(270, 1345, 560, 190, (24, 40, 50), 12); s.glow(550, 1440, 330 * q, GRN, .75); [s.rect(300 + i * 104, 1375, 80, 70, (70, 100, 90), 8, r=6) for i in range(5)]
        s.rv(540, 1240, 1.0, t); s.ring(570, 1430, 300, t - .15, 118) if t > .15 else None; s.arrow(180, 1430 , 0, .75) if t > .4 else None
    def rv_end(s, t, d): s.cam(1.0, cy=1000); s.yard(t, 1); s.rv(540, 1240, 1.0, t); s.rect(-300, 1330, 1800, 260, (56, 52, 78), 9); [s.rect((i * 260 - t * 500) % 1560 - 260, 1452, 130, 14, YEL, 0) for i in range(6)]; s.car(-260 + 1650 * t / d, 1410, 1.0, PINK, t * 2)
    def rv_map(s, t, d):
        s.cam(1.08 + .1 * ez(t / d), rot=-.04); s.rect(-300, -200, 1800, 2400, (70, 160, 190), 0); s.poly([(60, 300), (700, 220), (1300, 400), (1300, 2000), (260, 2000), (120, 1500), (180, 1100), (20, 800)], (150, 200, 140), 12)
        for p in ([(100, 900), (1300, 1000)], [(420, 300), (560, 1900)], [(860, 300), (820, 1900)], [(160, 1300), (1300, 1260)]): s.line(p, OUT, 58); s.line(p, (240, 232, 210), 42)
        for x, y in ((620, 1070), (690, 700), (960, 1110), (940, 800), (300, 700), (640, 1360), (300, 1080)): s.rect(x, y, 100, 80, (206, 186, 160), 8)
        s.circ(720, 760, 118, WHT, 11); s.circ(720, 760, 84, RED, 8); s.circ(720, 760, 52, WHT, 8); s.circ(720, 760, 20, RED, 6); s.tag('GRIFFIN RANGE', 800, 915, WHT, 56, OUT)
        q = ez((t - d * .3) / .6); n = int(q * 6); [s.circ(590 - i * 30, 860 + i * 40, 12, RED, 6) for i in range(n)]
        if q > .8: s.pin(370, 1230 - 120 * (1 - back((t - d * .3 - .5) / .3)), 1.2); s.tag('BALSERO', 400, 1290, YEL, 84)
    def rv_antennas(s, t, d):
        s.cam(1.25 + .12 * ez(t / d), 60 - 120 * ez(t / d), 160, cy=900); s.yard(t); s.rv(540, 1240, 1.0, t)
        for i in range(3): q = (t * 1.1 + i / 3) % 1; [(s.c.new_path(), s.c.arc(x, y, 30 + 120 * q, -2.4, -.7), s.c.set_line_width(9), s.c.set_source_rgba(*col(CYA, 1 - q)), s.c.stroke()) for x, y in ((345, 640), (630, 660))]
    def hatch(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cy=1150); s.rect(-300, -200, 1800, 2400, (170, 130, 100), 0); [s.line([(x, 0), (x, 1050)], (150, 110, 84), 9) for x in range(-60, 1200, 90)]
        s.rect(90, 640, 330, 210, (120, 190, 220), 12, r=14); s.rect(620, 620, 370, 260, (240, 232, 210), 10); s.line([(680, 690), (900, 780), (740, 830)], RED, 7); s.text('THE TRUTH?', 805, 665, 56, INK); [s.circ(x, y, 12, RED, 5) for x, y in ((680, 690), (900, 780), (740, 830))]
        s.rect(90, 880, 340, 170, (90, 120, 110), 11, r=16); s.poly([(-200, 1050), (1280, 1050), (1500, 2000), (-400, 2000)], (120, 84, 72), 11); [s.line([(-200 + i * 185, 1050), (-420 + i * 240, 2000)], (100, 68, 60), 8) for i in range(1, 9)]
        q = ez((t - d * .55) / .5); s.poly([(330, 1160), (750, 1160), (800, 1400), (280, 1400)], (14, 24, 30), 14); s.glow(540, 1290, 420 * q, GRN, .7)
        [s.line([(500 - i * 6, 1210 + i * 60), (580 + i * 6, 1210 + i * 60)], (170, 180, 196), 12) for i in range(3)] if q > .3 else None
        s.poly([(330, 1160), (750, 1160), (800 - 40 * q, 1400 - 480 * q), (280 + 40 * q, 1400 - 480 * q)], (150, 96, 70), 14); yy = 1340 - 370 * q; s.rect(480, yy, 120, 26, (210, 216, 228), 9, r=12)
    def ladder(s, t, d):
        s.grad([(0, hx('0c1418')), (1, hx('16382e'))]); o = (t * 420) % 130
        for i in range(-2, 18):
            for j in range(-1, 8): s.rect(j * 180 + (i % 2) * 90 - 60, i * 130 - o, 172, 122, (52, 66, 72) if (i + j) % 2 else (58, 74, 80), 5, r=8)
        s.glow(540, 1500, 700, GRN, .4); s.rect(330, -100, 40, 2200, (170, 178, 196), 10); s.rect(710, -100, 40, 2200, (170, 178, 196), 10); [s.rect(350, i * 130 - o, 380, 30, (200, 208, 222), 9, r=10) for i in range(18)]
        b = 26 * math.sin(t * 9); s.sv(540, 960, 1.15)
        for sd in (-1, 1): s.line([(sd * 80, -60), (sd * 128, -190 + sd * b)], OUT, 74); s.line([(sd * 80, -60), (sd * 128, -190 + sd * b)], ORG, 52); s.circ(sd * 130, -205 + sd * b, 34, SKIN, 9); s.line([(sd * 45, 150), (sd * 78, 300 - sd * b)], OUT, 82); s.line([(sd * 45, 150), (sd * 78, 300 - sd * b)], (70, 90, 150), 60); s.rect(sd * 82 - 46, 300 - sd * b, 92, 46, (50, 44, 60), 9, r=14)
        s.rect(-110, -110, 220, 290, ORG, 12, r=50); s.circ(0, -170, 72, (90, 58, 44), 11); s.rs(); s.tag('NO CODE', 840, 660, GRN, 76, OUT, back((t - .2) / .3), .06)
    def bunkerbg(s, t):
        s.grad([(0, hx('1a2830')), (1, hx('2c4a48'))]); [s.rect(x, 440, 150, 960, (52, 72, 78), 9, r=6) for x in range(-90, 1200, 160)]; s.rect(-300, 1380, 1800, 900, (70, 76, 84), 11)
        for x in (270, 810): s.rect(x - 90, 560, 180, 24, (240, 250, 230), 7, r=8); s.glow(x, 600, 420, (200, 255, 200), .28 + .05 * math.sin(t * 19))
    def crate(s, x, y, w, h, tx): s.rect(x - w / 2, y - h, w, h, (92, 124, 84), 11, r=8); s.rect(x - w / 2, y - h, w, 26, (116, 150, 104), 8, r=6); s.text(tx, x, y - h / 2 + 12, h * .36, YEL, maxw=w * .8)
    def hat(s, x, y, k, rot=0):
        s.sv(x, y, k, rot=rot); s.rect(-330, -44, 600, 88, (96, 128, 88), 13, r=20); s.poly([(-330, -44), (-400, -74), (-400, 74), (-330, 44)], (70, 96, 70), 12); s.poly([(270, -30), (330, -62), (440, 0), (330, 62), (270, 30)], RED, 12); s.rect(-60, 44, 50, 120, (60, 64, 86), 11, r=12); s.rect(90, 44, 46, 96, (60, 64, 86), 11, r=12); s.rect(-20, -104, 120, 60, (60, 64, 86), 11, r=10); s.rect(-200, -44, 30, 88, YEL, 0); s.rect(170, -44, 30, 88, YEL, 0); s.rs()
    def armory(s, t, d):
        s.cam(1.18 - .16 * ez(t / d), cy=1000); s.bunkerbg(t); s.rect(120, 660, 840, 420, (40, 50, 60), 12, r=12); [s.circ(160 + i * 50, 700 + j * 60, 5, (70, 84, 94), 0) for i in range(16) for j in range(7)]; s.hat(540, 780, .74); s.smg(400, 970, .62, (150, 160, 180)); [s.circ(690 + i * 88, 980, 34, (80, 120, 80), 9, ry=42) for i in range(3)]; [s.rect(680 + i * 88, 922, 20, 24, YEL, 6) for i in range(3)]
        s.crate(290, 1390, 360, 220, 'AMMO'); s.crate(760, 1390, 420, 250, 'ROCKETS')
    def type9(s, t, d): s.cam(1 + .07 * t / d); s.bunkerbg(t); s.glow(540, 930, 620, (190, 120, 255), .5); s.crate(540, 1390, 700, 180, 'TOP SECRET'); s.smg(540, 930 + 10 * math.sin(t * 4), 1.4 * max(.02, back((t + .1) / .3)), (190, 120, 255), -.07); s.tag('UNIQUE', 840, 700, YEL, 74, OUT, back((t - d * .4) / .3), .08)
    def launcher(s, t, d): s.cam(1 + .08 * t / d); s.bunkerbg(t); s.glow(540, 930, 660, YEL, .45); s.crate(540, 1390, 760, 180, 'ROCKETS'); s.hat(520, 950 + 10 * math.sin(t * 4), 1.12 * max(.02, back((t + .1) / .3)), -.12); s.tag('FREE', 250, 720, GRN, 120, OUT, back((t - .35) / .3), -.1)
    def price(s, t, d):
        s.cam(1 + .06 * t / d); s.grad([(0, hx('3a1a5a')), (1, hx('8a3a5a'))]); [s.rect(80, y, 920, 30, (160, 104, 84), 10) for y in (930, 1370)]; s.rect(70, 600, 24, 800, (120, 76, 70), 9); s.rect(986, 600, 24, 800, (120, 76, 70), 9); s.hat(530, 830, .98)
        s.sv(540, 1160, 1, rot=.05 * math.sin(t * 4)); s.line([(0, -190), (0, -120)], OUT, 8); s.poly([(-330, -130), (330, -130), (330, 150), (-330, 150)], YEL, 12); s.circ(0, -100, 15, OUT, 0); s.text('$16,000', 0, 24, 200, INK); 
        q = ez((t - d * .62) / .3); s.line([(-300, 90), (-300 + 600 * q, 90 - 140 * q)], RED, 24) if q > 0 else None; s.rs(); s.tag('YOURS: $0', 700, 1330, GRN, 92, OUT, back((t - d * .75) / .3), -.06)
    def sealed(s, t, d):
        s.cam(1.0 + .06 * t / d); s.rect(-300, -200, 1800, 2400, (120, 84, 72), 0); [s.line([(x, 0), (x, 2000)], (100, 68, 60), 9) for x in range(-60, 1300, 150)]; s.rect(230, 650, 620, 620, (150, 96, 70), 15, r=30); s.rect(280, 700, 520, 520, None, 9, r=20, line=(116, 70, 56))
        [s.circ(x, y, 15, (200, 206, 220), 7) for x in (262, 818) for y in (682, 1238)]; r = random.Random(2); [s.circ(r.uniform(290, 790), r.uniform(710, 1210), r.uniform(12, 40), (176, 116, 74), 0) for _ in range(14)]; j = 8 * math.sin(t * 40) if t < d * .3 else 0
        s.sv(540 + j, 950, 1.2); s.c.new_path(); s.c.arc(0, -60, 78, PI, 0); s.c.set_line_width(50); s.c.set_source_rgb(*col(OUT)[:3]); s.c.stroke(); s.c.new_path(); s.c.arc(0, -60, 78, PI, 0); s.c.set_line_width(28); s.c.set_source_rgb(.82, .85, .9); s.c.stroke(); s.rect(-120, -60, 240, 190, YEL, 13, r=24); s.circ(0, 20, 26, INK, 0); s.rect(-10, 24, 20, 58, INK, 0); s.rs()
        k = back((t - d * .42) / .3); s.sv(540, 1300, max(k, .01)); s.rect(-430, -76, 860, 152, WHT, 11, r=22); s.rect(-400, -40, 80, 80, GRN, 9, r=12); s.line([(-382, 2), (-364, 22), (-336, -22)], WHT, 13); s.text('BUILDING A LIFE', 50, 2, 118, INK, maxw=690); s.rs()
gart.G = G2
if __name__ == '__main__': gart.render(sys.argv[1], len(sys.argv) > 2)
