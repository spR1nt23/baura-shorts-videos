"""2026-12-31 sahneleri (gart.py + gart_1228..1230.py üstüne). usage: gart_1231.py short1 [preview]"""
import cairo, math, random, sys
import gart, gart_1230
from gart import *
from gart_1229 import SKIN, GUNL
PALE, HAIR, FOG, HAT, HATD = (214, 236, 228), (22, 20, 34), (110, 240, 150), (112, 78, 54), (74, 50, 38)
DIRT, DIRT2, DARK = (150, 100, 68), (112, 72, 54), (28, 18, 30)
class G5(gart_1230.G4):
    # ---------------------------------------------------------------- 1: hayalet kadın
    def road(s, t, fog=0, a='060a1c', b='14243e', c1='24485a', moon=(880, 660)):
        s.night(t, a, b, c1, moon); r = random.Random(6)
        for i in range(15): x = -120 + i * 95; h = r.uniform(230, 420); s.poly([(x - 70, 1240), (x, 1240 - h), (x + 70, 1240)], (10, 30, 40), 0); s.poly([(x - 56, 1240 - h * .35), (x, 1240 - h * 1.15), (x + 56, 1240 - h * .35)], (12, 36, 46), 0)
        s.rect(-400, 1225, 1900, 1100, (18, 40, 42), 0); s.poly([(470, 1225), (610, 1225), (1250, 2100), (-170, 2100)], (44, 44, 62), 9)
        for i in range(5): k = ((i + .3) / 5) ** 2; s.rect(540 - 5 - 16 * k, 1240 + 620 * k, 10 + 32 * k, 20 + 80 * k, YEL, 0, a=.75)
        if fog: s.fogband(1080, 280, t * 2, .4 * fog, 4, FOG); s.glow(540, 1200, 700, FOG, .22 * fog)
    def front(s, x, y, k, on=1, body=(196, 52, 70), rot=0):
        s.sv(x, y, k, rot=rot); s.circ(0, 6, 340, (0, 0, 0), 0, a=.35, ry=26)
        for sd in (-1, 1): s.rect(sd * 240 - 48, -90, 96, 104, (34, 32, 48), 11, r=16)
        s.poly([(-226, -270), (-170, -436), (170, -436), (226, -270)], body, 13); s.poly([(-194, -278), (-150, -412), (150, -412), (194, -278)], (40, 70, 92), 9); s.poly([(-120, -290), (-90, -400), (-40, -400), (-76, -290)], (90, 140, 160), 0)
        s.poly([(-226, -270), (226, -270), (300, -196), (-300, -196)], body, 13); s.rect(-310, -200, 620, 140, body, 13, r=30); s.rect(-150, -170, 300, 66, (40, 38, 56), 9, r=12); [s.line([(-140, -154 + i * 18), (140, -154 + i * 18)], GUNL, 5) for i in range(3)]; s.rect(-320, -84, 640, 46, GUNL, 11, r=16)
        for sd in (-1, 1): s.circ(sd * 228, -136, 44, (255, 246, 190) if on else (96, 100, 120), 10)
        s.rs()
        if on: [s.glow(x + sd * 228 * k, y - 136 * k, 300 * k * on, (255, 240, 170), .7 * on) for sd in (-1, 1)]
    def lady(s, x, y, k, t, crawl=False, reach=0, a=1, mouth=0, legs=True):
        """yüzünü saç örten solgun kadın; (x,y) = zemin"""
        c = s.c; c.push_group(); s.sv(x, y, k); w = 10 * math.sin(t * 7)
        if crawl:
            s.poly([(-120, -20), (-150, -190), (-60, -300), (90, -300), (160, -190), (120, -20)], (176, 200, 200), 12)
            for sd in (-1, 1): m = 22 * math.sin(t * 6 + (sd > 0) * PI); p = [(sd * 90, -210), (sd * 235, -250 - m), (sd * 215, -10 - max(0, m))]; s.line(p, OUT, 54); s.line(p, PALE, 32); [s.line([(sd * 215, -8 - max(0, m)), (sd * 215 + f * 24, 32 - max(0, m))], PALE, 13) for f in (-1, 0, 1)]
            s.c.translate(0, -190); s.c.rotate(.12 * math.sin(t * 5))
        else:
            if legs: s.poly([(-90, -470), (90, -470), (190, 0), (110 + w, -26), (40, 4), (-40, -24), (-110 + w, 4), (-190, -10)], (190, 212, 210), 12); s.line([(-20, -380), (-50, -60)], (150, 176, 180), 8); s.line([(30, -380), (70, -70)], (150, 176, 180), 8)
            for sd in (-1, 1): q = reach; p = [(sd * 82, -440), (sd * (140 + 20 * q), -340 - 100 * q), (sd * (120 + 70 * q), -220 - 330 * q + w)]; s.line(p, OUT, 50); s.line(p, PALE, 30); [s.line([p[2], (p[2][0] + f * 20, p[2][1] + (36 if q < .5 else -36))], PALE, 12) for f in (-1, 0, 1)]
            s.c.translate(0, -560)
        c.new_path(); c.move_to(-30, -128); c.curve_to(-150, -130, -140, 60, -150, 210); c.line_to(-90, 180 + w); c.line_to(-60, 230); c.line_to(60, 230); c.line_to(90, 180 - w); c.line_to(150, 210); c.curve_to(140, 60, 150, -130, 30, -128); c.close_path(); s.fs(HAIR, 12)
        s.circ(0, -10, 74, PALE, 9, ry=96)
        for sd in (-1, 1): s.circ(sd * 30, -14, 21, INK, 0, ry=27); s.circ(sd * 30, -12, 8, FOG, 0)
        s.circ(0, 46, 17 + 10 * mouth, INK, 0, ry=20 + 24 * mouth)
        for sd in (-1, 1): c.new_path(); c.move_to(0, -130); c.curve_to(sd * 60, -110, sd * 40, -40, sd * 62, 150); c.line_to(sd * 104, 170); c.curve_to(sd * 110, -40, sd * 100, -130, 0, -130); s.fs(HAIR, 0)
        s.rs(); c.pop_group_to_source(); c.paint_with_alpha(a)
    def lady_hook(s, t, d, end=False):
        s.cam(1.02 + .12 * ez(t / d), cy=1050); s.road(t, 1); fl = 1 if math.sin(t * 23) > -.4 else .3; s.glow(540, 900, 520, FOG, .5); s.lady(540, 1190, .82, t, reach=.5 + .5 * math.sin(t * 2.2), mouth=.4); s.front(540, 1400, 1.02, fl)
    def lady_end(s, t, d): s.lady_hook(t, d)
    def lummox(s, t, d):
        z = ez(t / (d * .7)); s.cam(1 + .28 * z, cx=560, cy=900); s.rect(-500, -300, 2200, 2700, (96, 150, 104), 0); r = random.Random(8)
        for i in range(60): s.circ(r.uniform(-200, 1300), r.uniform(500, 1700), r.uniform(26, 54), (66, 122, 88), 6, line=(50, 96, 74))
        for p, w in (([(-300, 1250), (260, 1180), (520, 960), (600, 700), (860, 640), (1500, 660)], 40), ([(520, 960), (900, 1040), (1500, 960)], 34)): s.line(p, OUT, w + 18); s.line(p, (236, 226, 200), w)
        p = [(520, 960), (600, 700), (585, 520)]; q = ez((t - .3) / .7); s.line([p[0], p[1]], RED, 26, .35 + .65 * q * abs(math.sin(t * 5))); s.rect(610, 985, 190, 120, (190, 130, 80), 11, r=8); s.poly([(590, 990), (705, 920), (820, 990)], (120, 74, 60), 11); s.tag("BRET'S KILLTELLIGENCE", 620, 1165, WHT, 54, OUT, back((t - d * .3) / .3)); k = back(t / .35); s.pin(588, 800 - 150 * (1 - k), .85)
    def clock(s, t, d):
        s.cam(1 + .05 * t / d); s.road(t, .3, moon=None); s.sv(540, 890, 1); s.glow(0, 0, 480, YEL, .3); s.circ(0, 0, 300, WHT, 18); s.c.new_path(); s.c.move_to(0, 0); s.c.arc(0, 0, 280, -PI / 2 + PI / 6, -PI / 2 + PI / 6 + (PI / 2) * ez((t - d * .3) / (d * .4)) + .01); s.c.close_path(); s.fs(FOG, 0)
        for i in range(12): a = i * PI / 6 - PI / 2; s.text(str(i or 12), 236 * math.cos(a), 236 * math.sin(a), 66, INK)
        h = -PI / 2 + PI / 6 + (PI / 2) * ez((t - d * .3) / (d * .4)); s.line([(0, 0), (150 * math.cos(h), 150 * math.sin(h))], OUT, 24); m = t * 6; s.line([(0, 0), (215 * math.cos(m), 215 * math.sin(m))], RED, 13); s.circ(0, 0, 20, INK, 0); s.rs()
        s.car(-100 + 700 * t / d, 1370, .9, (196, 52, 70), t); s.tag('SOLO', 860, 1250, YEL, 90, OUT, back((t - .25) / .3), .06)
    def fogcar(s, t, d):
        off = t > d * .55; q = ez(t / (d * .55)); j = 6 * math.sin(t * 40) if d * .45 < t < d * .7 else 0; s.cam(1.0 + .07 * t / d, j, 0, cy=1100); s.road(t, q); s.front(540, 1390, 1.0, (0 if off else 1)); s.fogband(1240, 240, t * 3, .5 * q, 9, FOG)
        if off:
            for i in range(5): v = ((t - d * .55) * .8 + i * .2) % 1; s.circ(480 + i * 34 + 20 * math.sin(v * 6 + i), 1100 - 280 * v, 30 + 50 * v, (190, 200, 206), 0, a=.5 * (1 - v))
            s.sv(850, 860, max(.02, back((t - d * .58) / .25))); s.rect(-120, -76, 240, 152, RED, 13, r=18); s.rect(-90, -106, 50, 32, RED, 11); s.rect(40, -106, 50, 32, RED, 11); s.text('-', -60, -4, 130, WHT); s.text('+', 62, 2, 130, WHT); s.rs()
    def crawl(s, t, d):
        q = ez(t / d); s.cam(1.0 + .1 * q, cy=1150); s.road(t, .9); s.poly([(300, 2000), (430, 1220), (650, 1220), (780, 2000)], (255, 244, 180), 0, a=.14); s.lady(540 + 30 * math.sin(t * 2), 1240 + 170 * q, .42 + .85 * q, t, crawl=True, mouth=.3 * q); s.fogband(1330, 150, t * 2, .3, 5, FOG)
    def cabin(s, t, view, radio=0, mirror=None, crack=False):
        """sürücü koltuğundan: view = ön cam çizimi"""
        s.rect(-400, -300, 1900, 2700, (40, 34, 54), 0); s.c.save(); s.c.new_path(); s.c.move_to(-40, 1230); s.c.line_to(110, 620); s.c.line_to(970, 620); s.c.line_to(1120, 1230); s.c.close_path(); p = s.c.copy_path(); s.c.clip(); view(); s.c.restore()
        s.c.new_path(); s.c.append_path(p); s.fs(None, 46, line=(40, 34, 54)); s.rect(-300, -200, 1800, 790, (40, 34, 54), 0); s.poly([(-300, 1220), (1400, 1220), (1400, 2200), (-300, 2200)], (58, 48, 72), 12)
        s.circ(300, 1500, 250, None, 74, ry=220); s.circ(300, 1500, 250, None, 48, line=(34, 32, 48), ry=220)
        s.rect(620, 1262, 370, 150, (24, 24, 40), 12, r=18); s.glow(805, 1330, 260, FOG, .55 * radio) if radio else None; s.rect(690, 1286, 230, 100, (90, 255, 150) if radio and math.sin(t * 19) > -.5 else (30, 70, 60), 8, r=8); [s.circ(x, 1338, 22, GUNL, 8) for x in (654, 956)]
    def glass(s, t, d):
        gone = t > d * .74; on = t > d * .3; j = 9 * math.sin(t * 45) if on and t < d * .3 + .3 else 0; s.cam(1.0 + .06 * t / d, j, abs(j), cy=950)
        def v():
            s.road(t, 1); q = ez((t - .05) / .5); s.poly([(-100, 1300), (120, 1130), (960, 1130), (1180, 1300)], (150, 40, 56), 11)
            if not gone:
                if on: s.lady(540, 1700, 1.45, t, legs=False, reach=1, mouth=.5 + .5 * math.sin(t * 9))
                else: s.lady(540, 1200 - 20 * q, .75 + .2 * q, t, crawl=True)
            else: s.fogband(900, 260, t * 3, .5, 7, FOG)
        s.cabin(t, v)
        if gone: s.sv(540, 900, max(.02, back((t - d * .76) / .25))); s.text('?', 0, 0, 330, WHT, 14, line=OUT); s.rs()
        elif on: [s.circ(x, 880 + 30 * math.sin(x), 40, PALE, 0, a=.5, ry=48) for x in (220, 860)]
    def callout(s, t, d):
        s.cam(1 + .07 * ez(t / d), cy=1080); s.road(t, .7); s.front(330, 1330, .66, 0); s.man(760, 1190, .92, arms=((-130, -200, -46, -270), (130, -200, 46, -270)), mouth=1)
        k = back((t - d * .5) / .25); 
        if k > 0: s.sv(700, 730, k, rot=-.04); s.rect(-240, -84, 480, 168, WHT, 12, r=60); s.poly([(40, 78), (120, 78), (90, 140)], WHT, 0); s.text('HELLO?', 0, 2, 140, INK); s.rs()
    def crying(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cx=640, cy=1100); s.rect(-400, -300, 2000, 2700, (46, 38, 60), 0); s.glow(540, 930, 700, FOG, .4 + .1 * math.sin(t * 13)); s.rect(110, 690, 860, 520, (24, 24, 40), 16, r=40); s.rect(180, 750, 720, 270, (16, 56, 44), 12, r=20); r = random.Random(int(t * 15)); pts = [(200 + i * 34, 885 + (100 * math.sin(i * .9 + t * 14) * math.sin(i * PI / 20) + r.uniform(-14, 14))) for i in range(21)]; s.line(pts, (120, 255, 170), 13)
        for x in (240, 840): s.circ(x, 1118, 58, GUNL, 12); a = t * 2; s.line([(x, 1118), (x + 40 * math.cos(a), 1118 + 40 * math.sin(a))], OUT, 12)
        s.rect(350, 1070, 380, 92, (120, 255, 170), 9, r=12); s.text('NO SIGNAL', 540, 1118, 78, OUT)
        for i in range(4): v = (t * .7 + i * .25) % 1; s.circ(280 + i * 170, 1220 + 180 * v, 17, CYA, 6, a=1 - v, ry=25)
    def mirror(s, t, d):
        b = t > d * .5; j = 10 * math.sin(t * 50) if b and t < d * .5 + .3 else 0; s.cam(1.0 + .14 * ez(t / d), j, 0, cy=900); s.road(t * 1.2, .5); s.rect(-300, -200, 1800, 800, (40, 34, 54), 0); s.rect(515, 500, 50, 230, (30, 28, 42), 12); s.rect(60, 690, 960, 460, (30, 28, 42), 16, r=130); c = s.c; c.save(); s.rect(100, 728, 880, 384, (28, 34, 50), 0, r=100); c.new_path(); c.rectangle(130, 730, 820, 380); c.clip()
        s.rect(260, 760, 560, 170, (60, 90, 110), 10, r=30); [s.rect(x, 900, 300, 300, (90, 50, 64), 11, r=50) for x in (170, 610)]; [s.rect(x, 850, 120, 80, (90, 50, 64), 11, r=26) for x in (260, 700)]
        if b: s.glow(540, 920, 330, FOG, .7); s.lady(540, 1330, .72, t, legs=False, mouth=.6)
        c.restore(); s.line([(180, 1000), (300, 780)], WHT, 16, .25); s.ring(540, 925, 210, t - d * .62, 180) if t > d * .62 else None
        s.fogband(1200, 200, t, .4, 3, FOG)
    def trunkjump(s, t, d):
        b = back((t - d * .3) / .3) if t > d * .3 else 0; s.cam(1.02 + .08 * b, 9 * math.sin(t * 45) * (1 if d * .3 < t < d * .3 + .3 else 0), 0, cy=1050); s.road(t, .6); s.glow(540, 960, 600 * max(b, .01), FOG, .6)
        s.poly([(250, 1078), (830, 1078), (840, 1080 - 330 * b), (240, 1080 - 330 * b)], (160, 40, 58), 13) if b else None; s.rect(230, 1070, 620, 90, (24, 18, 32), 12); s.lady(540, 1480 - 210 * b, .95, t, legs=False, reach=b, mouth=1) if b else None
        s.rect(190, 1130, 700, 210, (196, 52, 70), 14, r=34); s.rect(400, 1190, 280, 86, WHT, 9, r=8); s.text('B00', 540, 1235, 84, INK); [s.rect(x, 1170, 120, 66, RED, 9, r=12) for x in (222, 738)]; s.rect(180, 1300, 720, 52, GUNL, 11, r=16)
        if not b: s.rect(220, 1040, 640, 100, (196, 52, 70), 13, r=26)
    def flames(s, x, y, w, h, t, n=7, seed=1):
        for cc, m in ((RED, 1), (ORG, .75), (YEL, .45)):
            for i in range(n): xx = x - w / 2 + w * (i + .5) / n; hh = h * m * (.65 + .35 * math.sin(t * 11 + i * 1.9 + seed)); ww = w / n * .95 * (m * .4 + .6); c = s.c; c.new_path(); c.move_to(xx - ww, y); c.curve_to(xx - ww, y - hh * .5, xx - ww * .2, y - hh * .6, xx + 12 * math.sin(t * 9 + i), y - hh); c.curve_to(xx + ww * .3, y - hh * .6, xx + ww, y - hh * .5, xx + ww, y); c.close_path(); s.fs(cc, 9 if m == 1 else 0)
    def burning(s, t, d):
        s.cam(1.02 + .07 * t / d, 4 * math.sin(t * 31), 0, cy=1100); s.road(t, 0, '1c0a1c', '5a1e2e', '9a4a30'); s.glow(540, 1050, 900, ORG, .6); s.flames(540, 1330, 700, 600, t); s.front(540, 1390, 1.0, 0, (120, 40, 50)); s.lady(540, 1190, .3, t, legs=False, mouth=1); s.flames(300, 1400, 260, 260, t + 1, 3); s.flames(790, 1400, 260, 280, t + 2, 3)
        for i in range(12): v = (t * .7 + i * .083) % 1; s.circ(200 + i * 62 + 30 * math.sin(v * 7 + i), 1250 - 650 * v, 8, YEL, 0, a=1 - v)
    def wreck(s, t, d):
        h = d * .5; b = t > h; q = min(1, t / h); s.cam(1.02, (14 * math.sin(t * 50) if b and t < h + .35 else 0), 0, cy=1100); s.road(t, .1); s.rect(760, 900, 420, 500, (150, 150, 170), 14); [s.line([(760, y), (1180, y)], (110, 110, 134), 8) for y in range(980, 1400, 90)]
        x = -160 + 720 * q ** 2 if not b else 560 - 20 * ez((t - h) / .2); s.sv(x, 1385, 1.0, rot=-.09 if b else 0); s.car(0, 0, 1.2, (196, 52, 70), t * 2 if not b else 0); s.rs()
        if b:
            e = t - h; [s.poly([(770, 1240), (770 + (190 + 700 * e) * math.cos(v), 1240 + (190 + 700 * e) * math.sin(v)), (770 + 120 * math.cos(v + .3), 1240 + 120 * math.sin(v + .3))], YEL if i % 2 else ORG, 9, a=max(0, 1 - e * 1.4)) for i, v in enumerate([i * PI / 6 for i in range(12)])]; s.lady(540, 1130 - 300 * e, .42, t, a=max(0, .85 - e * .7), mouth=1); s.fogband(1250, 120, t * 2, .3, 5)
    # ---------------------------------------------------------------- 2: içi boş dünya
    def field(s, t, dusk=0, y0=1180):
        if dusk: s.grad([(0, hx('2a1658')), (.4, hx('c8506e')), (.62, hx('ffb870')), (1, hx('ffb870'))])
        else: s.grad([(0, hx('2f86d8')), (.45, hx('8fd6f4')), (.62, hx('ffe6b8')), (1, hx('ffe6b8'))])
        s.circ(880, 700, 84, (255, 236, 150), 0); [s.pine(-60 + i * 110, y0 + 10, .8 + .25 * ((i * 7) % 3) / 2, (60, 120, 92) if not dusk else (92, 52, 92)) for i in range(12)]; s.rect(-400, y0, 1900, 1300, (130, 168, 90) if not dusk else (128, 104, 82), 10)
    def tentc(s, x, y, k, cc=ORG): s.sv(x, y, k); s.poly([(-190, 0), (0, -260), (190, 0)], cc, 13); s.poly([(-60, 0), (0, -190), (60, 0)], DARK, 9); s.line([(0, -260), (0, -300)], OUT, 12); s.rs()
    def sign(s, x, y, k, l1, l2, rot=0): s.sv(x, y, k, rot=rot); s.rect(-14, -60, 28, 200, (120, 84, 60), 9); s.rect(-210, -220, 420, 190, (240, 226, 190), 12, r=10); s.text(l1, 0, -170, 66, INK); s.text(l2, 0, -88, 110, RED, maxw=380); s.rs()
    def stall(s, x, y, k): s.sv(x, y, k); [s.rect(sx, -330, 22, 330, (120, 84, 60), 9) for sx in (-210, 188)]; s.rect(-230, -130, 460, 130, (168, 116, 76), 12); [s.poly([(-250 + i * 84, -400), (-166 + i * 84, -400), (-166 + i * 84, -310), (-208 + i * 84, -284), (-250 + i * 84, -310)], (CYA, WHT)[i % 2], 10) for i in range(6)]; s.rs()
    def camp(s, t, sag=0): s.tentc(250, 1290, .95); s.stall(720, 1300, .95); s.sign(480, 1290, .72, 'THE EARTH IS', 'HOLLOW!', -.04)
    def cracks(s, q, seed=2):
        for i, (dx, dy) in enumerate(((-1, .02), (-.8, .3), (.9, .1), (.7, .4), (-.2, .5), (.25, .5))):
            r = random.Random(seed + i); p = [(540, 1345)]
            for j in range(5): x, y = p[-1]; p.append((x + dx * 105, y + dy * 60 + r.uniform(-24, 24)))
            n = 1 + int(q * 5); s.line(p[:n + 1], DARK, 20)
    def camp_hook(s, t, d):
        s.cam(1.02 + .08 * ez(t / d), 7 * math.sin(t * 42), 4 * math.sin(t * 37), cy=1050); s.field(t, 1); s.camp(t); s.cracks(.35 + .65 * ez(t / d)); s.man(925, 1235, .52, (190, 170, 110), arms=((-150, -240, -150, -350), (150, -240, 150, -350)), mouth=1)
        for i in range(8): v = (t * 1.3 + i * .125) % 1; s.circ(160 + i * 110, 1370 - 70 * v, 20 + 26 * v, (220, 190, 150), 0, a=.5 * (1 - v))
    def camp_end(s, t, d):
        s.camp_hook(t, d)
    def andrew(s, t, d):
        s.cam(1 + .06 * t / d, cy=1050); s.field(t); s.stall(540, 1330, 1.35); s.man(540, 1130, .82, (190, 170, 110), arms=((-150, -190, -190, -300 - 30 * math.sin(t * 9)), (140, -150, 150, -60)), hair=(150, 110, 70), legs=False, mouth=1); s.rect(220, 1155, 640, 180, (168, 116, 76), 13); s.text('HOLLOW EARTH', 540, 1246, 120, YEL, 6, line=OUT, maxw=580); s.tag('KELLY COUNTY', 800, 730, YEL, 60, OUT, back((t - d * .45) / .3), .05)
    def globe(s, t, open_):
        s.sv(540, 950, 1, rot=.04 * math.sin(t * 2)); s.glow(0, 0, 640, CYA, .4); s.circ(0, 0, 350, (50, 140, 200), 16); c = s.c; c.save(); c.new_path(); c.arc(0, 0, 342, 0, 2 * PI); c.clip()
        for x, y, r in ((-190, -150, 130), (150, -200, 110), (-120, 160, 110), (230, 130, 120)): s.circ(x + 20 * math.sin(t), y, r, (110, 190, 110), 9, ry=r * .7)
        c.restore()
        if open_ > .02: r = 290 * open_; s.circ(0, 0, r, DIRT, 13); s.circ(0, 0, r * .84, (30, 20, 60), 10); s.glow(0, 0, r * .8, YEL, .8); s.circ(0, 0, r * .24, YEL, 8)
        s.rs()
    def hollow(s, t, d): s.cam(1 + .06 * t / d); s.grad([(0, hx('0a0a28')), (1, hx('2a2060'))]); s.stars(4, 90, 0, 1900, t); s.globe(t, back((t - d * .4) / .4) if t > d * .4 else 0)
    def dino(s, x, y, k, t, cc=GRN):
        s.sv(x, y, k); b = 8 * math.sin(t * 4); s.poly([(-150, -130), (-400, -60 + b), (-140, -50)], cc, 12); [s.rect(xx, -70, 54, 130, cc, 12, r=16) for xx in (-120, -20, 40, 110)]; s.circ(0, -120, 180, cc, 12, ry=110); p = [(120, -170), (220, -330), (240, -430 + b)]; s.line(p, OUT, 100); s.line(p, cc, 76); s.circ(278, -450 + b, 74, cc, 12, ry=50); s.line([(100, -160), (140, -200)], cc, 60); s.circ(290, -464 + b, 11, INK, 0); s.line([(300, -428 + b), (340, -434 + b)], OUT, 7); [s.circ(xx, -170 + abs(xx) * .15, 20, (60, 170, 100), 0) for xx in (-90, -20, 50)]; s.rs()
    def inside(s, t, d):
        s.cam(1 + .06 * t / d, cy=1050); s.grad([(0, hx('5a2a6a')), (.5, hx('d86a6a')), (.7, hx('ffc070')), (1, hx('ffc070'))]); s.glow(540, 740, 420, YEL, .8); s.circ(540, 740, 96, (255, 240, 150), 10); s.poly([(-200, 0), (1300, 0), (1300, 560), (1000, 640), (860, 540), (640, 600), (420, 540), (220, 650), (60, 560), (-200, 640)], DIRT2, 13); s.rect(-300, 1290, 1800, 900, (90, 150, 90), 11); [s.palm(x, 1320, 300, .8, 6 * math.sin(t * 2 + x), (40, 140, 90)) for x in (70, 1000)]; s.dino(430, 1330, 1.05, t); s.alien(850, 1210, .55, t, arms=((-110, -60, -130, 20), (120, -160, 160, -260 - 20 * math.sin(t * 9)))) 
    def digging(s, t, d):
        s.cam(1 + .06 * t / d, cy=1050); s.field(t); s.tentc(180, 1230, .7); c = s.c; s.poly([(300, 1270), (820, 1270), (770, 2100), (360, 2100)], DARK, 13); [s.circ(x, 1275, 66, DIRT, 11, ry=r) for x, r in ((215, 50), (285, 74), (860, 74), (930, 50))]; a = math.sin(t * 8); s.man(560, 1300, .95, (190, 170, 110), hair=(150, 110, 70), arms=((-110, -130, 60, -120 + 40 * a), (130, -150, 150, -60 + 40 * a)), legs=False, mouth=1)
        s.sv(660, 1190 + 40 * a, 1, rot=.5 + .25 * a); s.rect(-11, -230, 22, 300, (170, 120, 76), 9); s.rect(-50, 60, 100, 120, GUNL, 11, r=20); s.rs(); s.rect(-200, 1395, 1600, 800, (0, 0, 0), 0, a=.0)
        [s.circ(700 + 330 * v, 1180 - 420 * v + 560 * v * v, 24, DIRT, 8) for v in [((t * 1.3 + i * .2) % 1) for i in range(5)]]; s.poly([(280, 1330), (840, 1330), (900, 1420), (220, 1420)], DIRT, 11)
    def days(s, t, d):
        s.cam(1 + .05 * t / d); s.grad([(0, hx('1c2a6a')), (.6, hx('5a7ac0')), (1, hx('1c2a6a'))]); s.rays(YEL, t=t); n = min(5, 1 + int(t / d * 6)); s.sv(540, 960, 1, rot=.03 * math.sin(t * 9)); s.rect(-300, -270, 600, 580, WHT, 15, r=30); s.rect(-300, -270, 600, 140, RED, 15, r=30); s.text('DAY', 0, -196, 110, WHT); s.text(str(n), 0, 90, 380, INK); [s.circ(x, -276, 24, GUNL, 9) for x in (-170, 170)]; q = (t / d * 6) % 1; s.rs()
    def hole(s, y, w, q=1):
        s.circ(540, y, w, DIRT, 14, ry=w * .3); s.circ(540, y + 14, w * .9, DIRT2, 9, ry=w * .25); s.circ(540, y + 30, w * .8, DARK, 0, ry=w * .2)
    def sinkhole(s, t, d):
        q = ez((t - .05) / .5); s.cam(1.1 - .08 * ez(t / d), (10 * math.sin(t * 45) if t < .5 else 0), 0, cy=1150); s.field(t, 1); s.hole(1290, 200 + 270 * q); f = ez((t - .1) / (d * .7)); c = s.c; c.save(); c.rectangle(-300, 0, 1800, 1335); c.clip(); s.tentc(400, 1310 + 330 * f, .72); s.c.save(); s.c.translate(680, 1240 + 330 * f); s.c.rotate(.5 * f); s.sign(0, 0, .8, 'THE EARTH IS', 'HOLLOW!'); s.c.restore(); c.restore()
        for i in range(9): v = (t * .6 + i * .11) % 1; s.circ(130 + i * 105, 1330 - 230 * v, 40 + 60 * v, (226, 196, 156), 0, a=.45 * (1 - v))
    def where(s, t, d):
        s.cam(1 + .12 * ez(t / d), cy=1100); s.field(t, 1); s.hole(1240, 480); b = 10 * math.sin(t * 3); s.sv(540, 1240 + b, .9, rot=.1 * math.sin(t * 2)); s.cowcap(0, 0, 1); s.rs(); [s.text('?', x, y + 14 * math.sin(t * 4 + x), z, cc, 11, line=OUT) for x, y, z, cc in ((270, 860, 240, YEL), (540, 780, 330, WHT), (810, 870, 240, PINK))]
    def cowcap(s, x, y, k, cc=GRN):
        s.sv(x, y, k); c = s.c; c.new_path(); c.move_to(-170, 0); c.curve_to(-180, -230, 150, -230, 160, 0); c.close_path(); s.fs(cc, 13); c.new_path(); c.move_to(20, 6); c.curve_to(120, -50, 300, -40, 330, 26); c.curve_to(240, 44, 120, 30, 20, 6); s.fs((50, 150, 90), 12); s.circ(-10, -172, 14, WHT, 7); s.circ(-20, -84, 58, (50, 140, 200), 9); s.circ(-20, -84, 28, YEL, 7); s.rs()
    def sapphire(s, t, d):
        s.cam(1 + .07 * ez(t / d), cy=1050); s.grad([(0, hx('1a1050')), (.4, hx('6a3a9a')), (.66, hx('ff9a7a')), (1, hx('ff9a7a'))]); s.skyline(1340, 5, (60, 30, 90), hmin=160, hmax=380); s.palm(80, 1390, 460, 1.1, 8 * math.sin(t * 2)); s.palm(1010, 1390, 480, 1.1, 8 * math.sin(t * 2 + 1)); s.rect(230, 690, 620, 680, (90, 150, 230), 14, r=20)
        [s.rect(275 + i * 140, 850 + j * 110, 100, 70, (255, 226, 130) if (i + j) % 3 else (50, 80, 150), 8) for i in range(4) for j in range(3)]; s.rect(270, 720, 540, 100, (24, 20, 60), 10, r=14); s.text('HOTEL SAPPHIRE', 540, 771, 82, CYA if math.sin(t * 15) > -.8 else WHT); s.rect(-300, 1370, 1800, 900, (70, 62, 96), 11); s.rect(430, 1180, 220, 190, (255, 236, 160), 11); s.man(540, 1310, .3, PINK, arms=((-140, -190, -170, -300), (140, -190, 170, -300 + 40 * math.sin(t * 10))), mouth=1)
    def cap(s, t, d): s.cam(1 + .06 * t / d); s.grad([(0, hx('14203c')), (.6, hx('1f7a5a')), (1, hx('14203c'))]); s.rays(YEL, t=t); k = max(.02, back((t + .1) / .3)); s.sv(430, 1040, 1.5 * k, rot=.06 * math.sin(t * 4)); s.cowcap(0, 0, 1); s.rs(); s.tag('HOLLOW EARTH CAP', 540, 1290, YEL, 84, OUT, back((t - d * .4) / .3))
    def foiled(s, t, d):
        b = t > d * .48; s.cam(1 + .05 * t / d, cy=1000)
        if not b:
            s.grad([(0, hx('3a2a30')), (1, hx('6a4a40'))]); s.glow(540, 900, 700, YEL, .3); s.sv(540, 970, 1.0 * max(.02, back((t + .1) / .3)), rot=-.06 + .03 * math.sin(t * 3)); s.rect(-300, -370, 600, 760, (236, 210, 90), 14, r=10); s.text('FOILED', 0, -276, 190, INK, maxw=540); s.circ(0, 30, 190, (50, 140, 200), 12); s.circ(0, 30, 110, DARK, 10); s.circ(0, 30, 40, YEL, 7); s.rect(-240, 270, 480, 80, RED, 9); s.text('GAVIN LOMBARD', 0, 312, 76, WHT, maxw=440); s.rs()
        else:
            u = t - d * .48; L = d * .52; s.rect(-300, -300, 1800, 2700, DIRT2, 0); r = random.Random(5); [s.circ(r.uniform(-100, 1200), r.uniform(400, 1900), r.uniform(20, 50), DIRT, 0) for _ in range(40)]; s.poly([(300, 300), (780, 300), (740, 800), (800, 1300), (760, 2100), (320, 2100), (280, 1300), (350, 800)], DARK, 14); y = 860 + 430 * u / L; s.line([(540, 200), (540, y - 60)], (220, 190, 130), 14); s.glow(540, y - 60, 260, YEL, .5 * (1 - ez((u - L * .55) / (L * .3)))); s.c.push_group(); s.man(540, y, .62, (90, 130, 170), back_=True, arms=((-120, -250, -20, -400), (120, -250, 20, -420))); s.c.pop_group_to_source(); s.c.paint_with_alpha(1 - .85 * ez((u - L * .55) / (L * .3)))
    def noway(s, t, d):
        s.cam(1 + .06 * t / d, cy=1000); s.rect(-300, -300, 1800, 2700, (92, 66, 50), 0); [s.rect(-200 + i * 330, 540, 320, 900, (112, 82, 62), 10) for i in range(5)]
        pts = [(190, 800), (520, 760), (870, 850), (330, 1160), (760, 1210)]; [s.line([pts[a], pts[b]], RED, 10) for a, b in ((0, 1), (1, 2), (0, 3), (3, 4), (2, 4), (1, 3))]
        for i, (x, y) in enumerate(pts):
            k = back((t + .15 - i * .08) / .25)
            if k <= 0: continue
            s.sv(x, y, k, rot=(-.08, .05, .07, .06, -.05)[i]); s.rect(-130, -110, 260, 220, WHT, 10, r=6); s.sv(0, 20, .42)
            [lambda: s.sign(0, 90, .9, 'EARTH IS', 'HOLLOW!'), lambda: s.cowcap(-60, 60, 1), lambda: (s.circ(0, 0, 190, DIRT, 12, ry=100), s.circ(0, 10, 140, DARK, 0, ry=66)), lambda: (s.rect(-150, -190, 300, 330, (236, 210, 90), 12), s.text('FOILED', 0, -60, 130, INK, maxw=260)), lambda: s.tentc(0, 130, 1)][i](); s.rs(); s.circ(0, -100, 15, RED, 7); s.rs()
        s.tag('UNSOLVED', 540, 1010, RED, 150, WHT, 1 + 1.2 * (1 - ez((t - d * .45) / .2)), -.07) if t > d * .45 else None
    # ---------------------------------------------------------------- 3: şapka
    def cowboy(s, x, y, k, rot=0):
        c = s.c; s.sv(x, y, k, rot=rot); c.new_path(); c.move_to(-340, -10); c.curve_to(-330, 90, -150, 76, 0, 76); c.curve_to(150, 76, 330, 90, 340, -10); c.curve_to(250, 30, 150, 10, 0, 10); c.curve_to(-150, 10, -250, 30, -340, -10); s.fs(HATD, 13)
        c.new_path(); c.move_to(-176, 34); c.curve_to(-170, -110, -150, -220, -80, -216); c.curve_to(-40, -214, -30, -180, 0, -180); c.curve_to(30, -180, 40, -214, 80, -216); c.curve_to(150, -220, 170, -110, 176, 34); c.curve_to(90, 56, -90, 56, -176, 34); s.fs(HAT, 13)
        c.new_path(); c.move_to(-176, 36); c.line_to(-172, -26); c.curve_to(-90, 0, 90, 0, 172, -26); c.line_to(176, 36); c.curve_to(90, 58, -90, 58, -176, 36); s.fs((196, 160, 104), 10); [s.line([(-150 + i * 34, 26 + 8 * math.sin(i * PI / 9)), (-134 + i * 34, -10 + 8 * math.sin(i * PI / 9))], (130, 98, 60), 7) for i in range(10)]
        s.line([(-90, -150), (-104, -70)], HATD, 9); s.line([(0, -170), (0, -90)], HATD, 9); s.line([(110, -120), (90, -60)], (150, 110, 80), 7); s.rs()
    def price(s, x, y, k, t): 
        if k > 0: s.sv(x, y, k, rot=.12 + .07 * math.sin(t * 5)); s.poly([(-130, -80), (110, -80), (110, 80), (-130, 80), (-190, 0)], YEL, 12); s.circ(-130, 0, 15, WHT, 7); s.text('$35', 10, 3, 150, OUT); s.rs()
    def yardsale(s, t, sale=True):
        s.grad([(0, hx('2f86d8')), (.45, hx('9fe4f2')), (.66, hx('ffe6b8')), (1, hx('ffe6b8'))]); s.palm(1010, 1290, 560, 1.2, 8 * math.sin(t * 2)); s.poly([(120, 880), (240, 660), (800, 660), (920, 880)], (90, 84, 120), 13); s.rect(170, 880, 700, 400, (92, 160, 224), 13); [s.line([(176, y), (864, y)], (74, 138, 200), 6) for y in range(930, 1270, 50)]; s.rect(450, 1010, 150, 270, (240, 236, 224), 11); s.circ(575, 1150, 10, YEL, 5); [(s.rect(x, 980, 150, 130, (255, 236, 170), 11), s.line([(x + 75, 980), (x + 75, 1110)], OUT, 7)) for x in (240, 670)]
        s.rect(-400, 1270, 1900, 1000, (110, 180, 100), 11); s.line([(880, 1010), (1010, 900)], OUT, 16); w = 8 * math.sin(t * 5); [s.poly([(930, 900 + i * 26), (1080, 890 + i * 26 + w), (1080, 916 + i * 26 + w), (930, 926 + i * 26)], RED if i % 2 == 0 else WHT, 4) for i in range(5)]; s.rect(930, 900, 62, 72, (40, 70, 150), 4)
        if sale: s.rect(120, 1300, 330, 34, (170, 120, 80), 11); [s.rect(x, 1330, 22, 90, (120, 84, 60), 8) for x in (140, 410)]; s.rect(160, 1230, 80, 70, RED, 9); s.circ(300, 1266, 34, YEL, 9); s.rect(360, 1210, 50, 90, GRN, 9)
    def woman(s, x, y, k, t, **kw): a = dict(shirt=(255, 150, 120), pants=(80, 110, 160), hair=(210, 120, 60), mouth=0); a.update(kw); s.circ(x, y - 300 * k, 96 * k, a['hair'], 10, ry=130 * k); s.man(x, y, k, **a)
    def hat_hook(s, t, d, end=False): s.cam(1.0 + .1 * ez(t / d), cy=1000); s.grad([(0, hx('3a1a4a')), (.55, hx('d8604a')), (1, hx('3a1a4a'))]); s.rays(YEL, a=.14, t=t); s.glow(540, 960, 560, YEL, .5); s.cowboy(540, 1010 + 10 * math.sin(t * 3), 1.32, .04 * math.sin(t * 2.4)); s.price(800, 1240, 1 if not end else back((t - .3) / .3), t)
    def hat_end(s, t, d): s.hat_hook(t, d, True)
    def seller(s, t, d): s.cam(1 + .06 * t / d, cy=1050); s.yardsale(t); u = 20 * math.sin(t * 6); s.woman(600, 1190, 1.0, t, arms=((-170, -150, -230, -250 - u), (170, -150, 230, -250 - u)), mouth=1); k = back((t - d * .35) / .3); s.text('?', 860, 760, max(1, 260 * k), YEL, 12, line=OUT) if k > 0 else None
    def sale(s, t, d): q = ez(t / d); s.cam(1.0 + .1 * q, cy=1050); s.yardsale(t); s.sign(760, 1290, .95, 'TODAY', 'YARD SALE', .04 * math.sin(t * 3)); k = back((t - d * .5) / .3); s.pin(525, 870 - 160 * (1 - k), 1.0) if k > 0 else None
    def chapter(s, t, d): s.cam(1 + .06 * t / d); s.grad([(0, hx('1c0f44')), (.6, hx('8a3a6a')), (1, hx('1c0f44'))]); s.rays(ORG, t=t); q = ez((t - d * .3) / .3); s.sv(540, 950, 1); s.rect(-360, -260, 720, 520, (244, 230, 194), 15, r=20); s.line([(0, -256), (0, 256)], (200, 180, 140), 9); s.text('CHAPTER', 0, -150, 150, INK, maxw=560); s.text('1' if q < .5 else '2', 0, 80, 330 * max(.25, abs(1 - 2 * q)), ORG if q > .5 else (150, 130, 110), 11, line=OUT); s.rs()
    def empty(s, t, d):
        b = t > d * .5; s.cam(1 + .05 * t / d, cy=1050)
        if not b: s.yardsale(t, False); s.rect(-400, -300, 1900, 2700, (16, 14, 60), 0, a=.5); s.moon(200, 640, 50); s.tag('NO SALE', 540, 1120, RED, 130, WHT, back((t - .15) / .3), -.06)
        else: s.yardsale(t); s.woman(760, 1180, .8, t, arms=((-130, -90, -130, 10), (150, -190, 190, -310 - 24 * math.sin(t * 10))), mouth=1); s.glow(890, 660, 300, YEL, .8); s.circ(890, 660, 76, YEL, 10)
    def couch(s, t, d):
        s.cam(1.0 + .2 * ez(t / d), cy=1000); s.grad([(0, hx('9fe4f2')), (1, hx('ffe6b8'))]); s.rect(-300, 500, 1800, 780, (92, 160, 224), 0); [s.line([(-300, y), (1500, y)], (74, 138, 200), 7) for y in range(540, 1280, 62)]; s.rect(-300, 1280, 1800, 1000, (110, 180, 100), 12); s.rect(130, 870, 820, 330, (190, 90, 80), 14, r=60); [s.rect(x, 1080, 385, 130, (214, 112, 96), 12, r=30) for x in (155, 540)]; [s.rect(x, 990, 130, 330, (170, 76, 72), 13, r=44) for x in (70, 880)]; s.rect(130, 1200, 820, 110, (170, 76, 72), 13, r=16)
        s.sv(540, 1090, 1, rot=-.05); s.circ(-190, 0, 118, (52, 44, 58), 12, ry=88); s.circ(-20, 0, 88, (52, 44, 58), 12, ry=68); s.rect(-190, -66, 170, 132, (52, 44, 58), 0); s.rect(40, -40, 300, 80, (52, 44, 58), 12, r=20); [s.rect(x, 28, 34, 26, YEL, 6) for x in (-210, -40, 180)]; s.rs(); s.cowboy(440, 960, .72, -.05); s.ring(440, 920, 300, t - d * .5, 190) if t > d * .5 else None
    def label(s, t, d): s.cam(1 + .07 * t / d); s.grad([(0, hx('2a1a3a')), (.6, hx('a0603a')), (1, hx('2a1a3a'))]); s.rays(YEL, t=t); s.cowboy(540, 860, .95, .03 * math.sin(t * 3)); s.line([(700, 900), (760, 1090)], (240, 230, 200), 8); k = max(.02, back((t - .1) / .3)); s.sv(540, 1190, k, rot=-.03); s.rect(-420, -110, 840, 220, (250, 240, 210), 13, r=20); s.text('GENUINE COWBOY HAT', 0, -26, 110, INK, maxw=760); s.text('$35', 0, 66, 72, RED); s.rs()
    def desert(s, t):
        s.grad([(0, hx('3a1440')), (.35, hx('c8403a')), (.6, hx('ffb050')), (1, hx('ffb050'))]); s.circ(540, 1010, 250, (255, 226, 130), 0); M = (120, 50, 60); s.poly([(-200, 1260), (-100, 980), (120, 980), (170, 1100), (250, 1120), (300, 1260)], M, 0); s.poly([(760, 1260), (820, 1060), (1000, 1050), (1060, 930), (1300, 940), (1300, 1260)], M, 0); s.rect(-400, 1250, 1900, 1000, (84, 36, 50), 0)
    def arthur(s, t, d):
        s.cam(1.0 + .1 * ez(t / d), cy=1050); s.desert(t); K = (34, 18, 34); c = s.c; s.poly([(330, 1400), (360, 1120), (460, 1060), (620, 1060), (720, 1120), (750, 1400)], K, 0); s.rect(490, 960, 100, 130, K, 0); s.circ(540, 920, 92, K, 0, ry=112); s.poly([(400, 1100), (540, 1190), (680, 1100), (600, 1060), (480, 1060)], (150, 40, 50), 0); s.cowboy(540, 860, .8, .02 * math.sin(t * 2)); s.tag('FAN FAVORITE', 800, 1270, YEL, 64, OUT, back((t - d * .55) / .3), -.05)
    def horse(s, x, y, k, t, K=(34, 18, 34)):
        s.sv(x, y + 10 * math.sin(t * 9), k)
        for i, xx in enumerate((-150, -100, 100, 150)): a = math.sin(t * 9 + i * 1.7); s.line([(xx, -140), (xx + 50 * a, -60), (xx + 90 * a - 20, 20 - 30 * max(0, a))], K, 34)
        s.circ(0, -190, 200, K, 0, ry=84); s.poly([(110, -240), (230, -400), (300, -420), (390, -330), (370, -290), (290, -320), (200, -130)], K, 0); s.poly([(236, -396), (250, -460), (286, -404)], K, 0); s.line([(-180, -220), (-270, -180 + 16 * math.sin(t * 8)), (-300, -80)], K, 36); s.rect(-50, -440, 100, 200, K, 0, r=34); s.line([(30, -400), (120, -330)], K, 32); s.line([(0, -260), (40, -120)], K, 40); s.circ(0, -480, 44, K, 0); s.rs(); s.cowboy(x, y + 10 * math.sin(t * 9) - 505 * k, .28 * k)
    def rdr(s, t, d): s.cam(1.03, cy=1000); s.desert(t); s.horse(260 + 420 * t / d, 1330, .95, t); s.tag('1899', 850, 740, YEL, 190, OUT, back((t - d * .55) / .3), -.04); [s.circ(200 + 420 * t / d - i * 70, 1340 - 14 * i, 26 + 12 * i, (230, 160, 110), 0, a=.4 - .07 * i) for i in range(5)]
    def wear(s, t, d):
        s.cam(1 + .05 * t / d, cy=1050); s.grad([(0, hx('2a1658')), (.4, hx('d8527a')), (.66, hx('ffb066')), (1, hx('ffb066'))]); s.circ(540, 1000, 220, (255, 232, 140), 0); s.palm(60, 1390, 560, 1.2, 8 * math.sin(t * 2)); s.palm(1030, 1390, 540, 1.2, 8 * math.sin(t * 2 + 1)); s.rect(-300, 1370, 1800, 900, (80, 60, 90), 11); s.man(320, 1160, .95, (120, 160, 140), hair=(100, 70, 50), mouth=0, arms=((-140, -110, -110, 0), (140, -110, 110, 0))); s.circ(760, 875, 90, (52, 34, 40), 10, ry=128); s.man(760, 1160, .95, PINK, hair=(52, 34, 40), mouth=0, arms=((-140, -110, -110, 0), (140, -110, 110, 0)))
        for x, dl in ((320, .1), (760, d * .4)): q = ez((t - dl) / .3); s.cowboy(x, 806 - 330 * (1 - q), .42) if t > dl else None
    def golf(s, t, d):
        s.cam(1 + .07 * ez(t / d), cy=1050); s.field(t, 0, 1240); s.rect(-300, 1290, 1800, 900, (80, 190, 100), 11); s.line([(900, 1330), (900, 900)], OUT, 20); s.line([(900, 1330), (900, 900)], WHT, 10); s.poly([(900, 900), (1040, 950 + 10 * math.sin(t * 6)), (900, 1000)], RED, 11); s.circ(900, 1336, 50, DARK, 8, ry=14); s.circ(180, 1350, 28, WHT, 9)
        T = (222, 170, 110); b = 8 * math.sin(t * 8); s.sv(500, 1330 , 1.15, rot=.03 * math.sin(t * 8)); [s.rect(x, -130, 36, 130, T, 11, r=14) for x in (-140, -90, 60, 110)]; s.line([(-150, -190), (-220, -270 + b)], OUT, 38); s.line([(-150, -190), (-220, -270 + b)], T, 20); s.rect(-170, -240, 330, 150, T, 13, r=70)
        [s.poly([(170 + sd * 20, -340), (170 + sd * 110, -470), (170 + sd * 90, -300)], T, 12) for sd in (-1, 1)]; s.circ(170, -290, 88, T, 12, ry=80); s.circ(236, -262, 44, (240, 205, 160), 10, ry=32); s.circ(262, -276, 14, INK, 0); s.circ(150, -306, 17, INK, 0); s.circ(208, -312, 17, INK, 0)
        s.rect(-86, -400, 110, 180, (70, 110, 170), 12, r=40); s.line([(0, -350), (80, -300)], OUT, 40); s.line([(0, -350), (80, -300)], (70, 110, 170), 22); s.line([(-30, -240), (0, -150)], OUT, 48); s.line([(-30, -240), (0, -150)], (110, 80, 60), 30); s.circ(-30, -450, 66, SKIN, 11); [s.circ(x, -448, 9, INK, 0) for x in (-46, 0)]; s.line([(-44, -418), (-6, -418)], OUT, 7); s.cowboy(-30, -500, .33); s.rs(); s.arrow(300, 760 + 10 * math.sin(t * 8), .5, .7) if t > d * .4 else None
gart.G = G5
if __name__ == '__main__': gart.render(sys.argv[1], len(sys.argv) > 2)
