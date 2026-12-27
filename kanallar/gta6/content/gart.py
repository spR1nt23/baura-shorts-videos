"""Vice City Daily: full-screen vector scenes (cairo). usage: gart.py short1 [preview]"""
import cairo, math, random, sys, json, subprocess, os
from common import load_content, OUTDIR, ASSETS
from palette import ACC
W, H, FPS = 1080, 1920, 30
OUT = (27, 24, 44); PI = math.pi
C = load_content()
def col(c, a=1.0): return tuple(v / 255 for v in c[:3]) + (a,)
def hx(s): return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
INK, WHT, RED, PINK, YEL, CYA, ORG, GRN = OUT, (255, 255, 255), (240, 40, 60), (255, 92, 150), (255, 210, 63), (84, 214, 255), (255, 154, 60), (91, 227, 125)
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ez(x): x = cl(x); return x * x * (3 - 2 * x)
def back(x): x = cl(x); return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2

class G:
    def __init__(s, c): s.c = c
    def fs(s, fill, lw=8, a=1, line=OUT):
        c = s.c
        if fill is not None:
            c.set_source_rgba(*col(fill, a)); (c.fill_preserve if lw else c.fill)()
        if lw: c.set_source_rgba(*col(line, a)); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    def poly(s, pts, fill, lw=8, a=1, line=OUT, close=True):
        s.c.new_path()
        for p in pts: s.c.line_to(*p)
        if close: s.c.close_path()
        s.fs(fill, lw, a, line)
    def rect(s, x, y, w, h, fill, lw=8, r=0, a=1, line=OUT):
        c = s.c; c.new_path()
        if r:
            for (cx, cy, t) in ((x + w - r, y + r, -PI / 2), (x + w - r, y + h - r, 0), (x + r, y + h - r, PI / 2), (x + r, y + r, PI)): c.arc(cx, cy, r, t, t + PI / 2)
            c.close_path()
        else: c.rectangle(x, y, w, h)
        s.fs(fill, lw, a, line)
    def circ(s, x, y, r, fill, lw=8, a=1, line=OUT, ry=None):
        c = s.c; c.new_path(); c.save(); c.translate(x, y); c.scale(1, (ry or r) / r); c.arc(0, 0, r, 0, 2 * PI); c.restore(); s.fs(fill, lw, a, line)
    def line(s, pts, colr, lw, a=1): s.poly(pts, None, lw, a, colr, False)
    def grad(s, stops, y0=0, y1=H, x=-400, w=W + 800):
        g = cairo.LinearGradient(0, y0, 0, y1)
        for k, cc in stops: g.add_color_stop_rgba(k, *(col(cc) if len(cc) == 3 else col(cc, cc[3])))
        s.c.set_source(g); s.c.rectangle(x, y0, w, y1 - y0); s.c.fill()
    def glow(s, x, y, r, cc, a=.5):
        g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col(cc, a)); g.add_color_stop_rgba(1, *col(cc, 0))
        s.c.set_source(g); s.c.arc(x, y, r, 0, 2 * PI); s.c.fill()
    def text(s, t, x, y, size, fill=WHT, stroke=0, face='Bebas Neue', a=1, maxw=None, align=.5, line=(0, 0, 0)):
        c = s.c; c.select_font_face(face); c.set_font_size(size); e = c.text_extents(t)
        if maxw and e.width > maxw: size *= maxw / e.width; c.set_font_size(size); e = c.text_extents(t)
        cap = c.text_extents('H').height
        c.new_path(); c.move_to(x - e.width * align - e.x_bearing, y + cap / 2); c.text_path(t)
        if stroke: c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*col(line, a)); c.set_line_width(stroke * 2); c.stroke_preserve()
        c.set_source_rgba(*col(fill, a)); c.fill(); return e.width
    def cam(s, z=1, dx=0, dy=0, cx=540, cy=1000, rot=0):
        s.c.translate(cx + dx, cy + dy); s.c.rotate(rot); s.c.scale(z, z); s.c.translate(-cx, -cy)
    # ---- props
    def stars(s, seed=1, n=70, top=0, bot=900, t=0):
        r = random.Random(seed)
        for _ in range(n): s.circ(r.uniform(-100, 1180), r.uniform(top, bot), r.choice([2, 3, 4]), WHT, 0, a=.35 + .5 * abs(math.sin(t * 1.5 + r.uniform(0, 6))))
    def moon(s, x, y, r=80):
        s.glow(x, y, r * 2.6, (255, 240, 200), .3); s.circ(x, y, r, (250, 240, 205), 0)
        for dx, dy, k in ((-.3, -.2, .2), (.25, .3, .15), (.3, -.35, .1)): s.circ(x + dx * r, y + dy * r, r * k, (226, 212, 175), 0)
    def skyline(s, base, seed, c1, x0=-200, x1=1300, hmin=150, hmax=460, win=(255, 205, 110), dens=.35, off=0):
        r = random.Random(seed); x = x0
        while x < x1:
            w = r.randint(90, 170); h = r.randint(hmin, hmax); s.rect(x + off, base - h, w, h + 10, c1, 0)
            for yy in range(int(base - h + 24), int(base - 20), 42):
                for xx in range(int(x + 16), int(x + w - 20), 32):
                    if r.random() < dens: s.rect(xx + off, yy, 13, 19, win if r.random() < .75 else PINK, 0, a=.8)
            x += w + r.randint(-6, 14)
    def palm(s, x, y, h=420, sc=1, sway=0, leaf=(24, 110, 104), trunk=(92, 56, 72)):
        tx, ty = x + 30 * sc + sway, y - h; c = s.c
        for lw, cc in ((34 * sc, OUT), (20 * sc, trunk)):
            c.new_path(); c.move_to(x, y); c.curve_to(x - 14, y - h * .4, x + 10, y - h * .7, tx, ty); c.set_line_width(lw); c.set_source_rgba(*col(cc)); c.stroke()
        for ang in (-172, -140, -100, -62, -28, 8, 172):
            a = math.radians(ang) + sway * .004; L = 175 * sc; ex, ey = tx + math.cos(a) * L, ty + math.sin(a) * L * .75 + 55 * sc
            mx, my = tx + math.cos(a) * L * .55, ty + math.sin(a) * L * .75 - 26 * sc
            c.new_path(); c.move_to(tx, ty); c.curve_to(mx, my - 22 * sc, mx + (ex - mx) * .6, my, ex, ey); c.curve_to(mx + (ex - mx) * .3, my + 40 * sc, mx, my + 30 * sc, tx, ty + 14 * sc); s.fs(leaf, 6 * sc)
    def arrow(s, x, y, ang, k=1):
        c = s.c; c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); s.poly([(0, 0), (-80, -70), (-80, -30), (-210, -30), (-210, 30), (-80, 30), (-80, 70)], RED, 10); c.restore()
    def ring(s, x, y, r, t, ry=None):
        p = ez(t / .35); c = s.c; c.save(); c.translate(x, y); c.scale(1, (ry or r) / r)
        for lw, cc in ((30, OUT), (17, RED)): c.new_path(); c.arc(0, 0, r, -2.2, -2.2 + 2 * PI * max(p, .02)); c.set_line_width(lw); c.set_source_rgba(*col(cc)); c.stroke()
        c.restore()
    def tag(s, txt, x, y, fill=YEL, size=62, tc=OUT, k=1, rot=0, pad=34):
        if k <= 0: return
        c = s.c; c.select_font_face('Bebas Neue'); c.set_font_size(size); w = c.text_extents(txt).width + pad * 2; h = size * 1.45
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); s.rect(-w / 2, -h / 2, w, h, fill, 8, r=18); s.text(txt, 0, 2, size, tc); c.restore()
    def pin(s, x, y, k=1, fill=RED):
        c = s.c; c.save(); c.translate(x, y); c.scale(k, k); c.new_path(); c.arc(0, -150, 70, math.radians(150), math.radians(30)); c.line_to(0, 0); c.close_path(); s.fs(fill, 10); s.circ(0, -150, 28, WHT, 8); c.restore()
    def car(s, x, y, k=1, body=CYA, t=0):
        c = s.c; c.save(); c.translate(x, y); c.scale(k, k)
        s.circ(0, 38, 210, (0, 0, 0), 0, a=.3, ry=16)
        s.poly([(-105, -70), (-65, -135), (65, -135), (120, -70)], body); s.poly([(-82, -72), (-52, -118), (-4, -118), (-4, -72)], (190, 235, 255), 6); s.poly([(12, -72), (12, -118), (56, -118), (94, -72)], (190, 235, 255), 6)
        s.rect(-200, -74, 400, 84, body, 8, r=26); s.rect(176, -52, 24, 22, YEL, 5, r=5); s.rect(-200, -52, 20, 22, RED, 5, r=5)
        for wx in (-115, 115):
            s.circ(wx, 12, 40, (40, 38, 58)); s.circ(wx, 12, 17, (215, 220, 232), 5)
            for i in range(3): a = t * 9 + i * 2.1; s.line([(wx, 12), (wx + 14 * math.cos(a), 12 + 14 * math.sin(a))], OUT, 4)
        c.restore()
    def fogband(s, y, h, t, a, seed=1, cc=(205, 212, 226)):
        r = random.Random(seed)
        for i in range(9):
            x = (r.uniform(0, 1500) + t * r.uniform(40, 110)) % 1700 - 300; yy = y + r.uniform(0, h); R = r.uniform(240, 420)
            c = s.c; c.save(); c.translate(x, yy); c.scale(1, .42); s.glow(0, 0, R, cc, a); c.restore()
    # ---- V1
    def neon(s, x, y, w, h, cc, icon, L, on, k=1, show=True):
        """sign: icon + dimmed bars + ONE readable letter"""
        c = s.c; c.save(); c.translate(x, y); c.scale(k, k)
        s.rect(-w / 2, -h / 2, w, h, (24, 18, 48), 8, r=20); s.rect(-w / 2 + 13, -h / 2 + 13, w - 26, h - 26, None, 5, r=12, line=cc)
        n = max(3, int((w - 40) // 54)); idx = icon % n; step = (w - 60) / n
        for i in range(n):
            xx = -w / 2 + 30 + step * (i + .5)
            if i == idx:
                if on: s.glow(xx, 0, h * .75, cc, .75)
                if not show: s.rect(xx - step * .3, -h * .2, step * .6, h * .4, WHT if on else cc, 0, r=8, a=1 if on else .3)
                else: s.text(L, xx, 0, h * .62, WHT if on else tuple(v // 3 for v in cc), 5 if on else 0, line=cc)
            else: s.rect(xx - step * .3, -h * .16, step * .6, h * .32, cc, 0, r=8, a=.42)
        c.restore()
    SG = [(270, 745, 330, 145, PINK, 0), (770, 730, 400, 145, CYA, 2), (250, 915, 300, 145, YEL, 1), (690, 905, 330, 145, GRN, 3), (185, 1085, 230, 145, ORG, 1), (520, 1085, 380, 145, (190, 120, 255), 4), (880, 1080, 250, 145, PINK, 0)]
    def signwall(s, t, letters=True):
        s.grad([(0, hx('140c32')), (.6, hx('3b1a66')), (1, hx('150e2c'))]); s.stars(3, 40, 0, 420, t)
        s.rect(-200, 540, 1480, 720, (58, 38, 96), 8)
        for yy in range(580, 1250, 44):
            for xx in range(-180 + (yy // 44 % 2) * 60, 1260, 120): s.rect(xx, yy, 104, 30, (68, 46, 110), 0, r=4)
        for x in (-60, 130, 320, 510, 700, 890, 1080): s.rect(x + 10, 1200, 160, 150, (255, 196, 110), 8); s.rect(x + 10, 1200, 160, 50, PINK if x % 380 == 130 else CYA, 6)
        s.rect(-200, 1350, 1480, 700, (44, 36, 66), 8); s.rect(-200, 1350, 1480, 34, (96, 84, 130), 8)
        for i, (x, y, w, h, cc, ic) in enumerate(s.SG):
            on = math.sin(t * 9 + i * 2.3) + .5 * math.sin(t * 23 + i) > -.15
            if on: s.glow(x, 1500 + i * 12, 190, cc, .16)
            s.neon(x, y, w, h, cc, ic, 'CONSUME'[i], on, show=letters)
    def signs_hook(s, t, d): s.cam(1.04 + .10 * ez(t / d), cy=950); s.signwall(t, False); s.ring(770, 730, 230, t + .3, 105); s.arrow(735 , 855 + 10 * math.sin(t * 9), -PI / 2.6 , .8)
    def signs_seven(s, t, d):
        s.cam(1.06, 20 - 40 * ez(t / d), 0, cy=950); s.signwall(t, False)
        n = min(7, int(t / d * 9) + 1)
        for i in range(n): x, y, w, h, *_ = s.SG[i]; s.circ(x - w / 2 + 6, y - h / 2 + 4, 32, RED, 6); s.text(str(i + 1), x - w / 2 + 6, y - h / 2 + 5, 46)
    def signs_end(s, t, d): s.cam(1.14 - .10 * ez(t / d), cy=950); s.signwall(t); s.car(-200 + 1500 * t / d, 1410, 1.15, PINK, t); s.ring(770, 730, 230, t - d * .55, 105) if t > d * .55 else None
    def plaza(s, t, d):
        s.grad([(0, hx('1c1250')), (.35, hx('8c2a86')), (.55, hx('ff7a6a')), (.7, hx('ffc070')), (1, hx('ffc070'))]); s.circ(560, 960, 170, (255, 226, 130), 0)
        s.skyline(1130, 5, (96, 38, 110), off=-40 * t / d, hmin=200, hmax=520, dens=.25); s.skyline(1180, 9, (52, 24, 84), off=-110 * t / d, hmin=100, hmax=300)
        s.rect(-200, 1180, 1480, 900, (62, 50, 92), 8); s.circ(540, 1400, 430, (214, 170, 160), 8, ry=130); s.circ(540, 1390, 330, (238, 200, 180), 6, ry=94)
        s.circ(540, 1370, 130, CYA, 8, ry=40)
        for i in range(7): a = (i - 3) * .2; k = (t * 1.6 + i * .3) % 1; s.circ(540 + a * 200 * k * 2, 1360 - 190 * math.sin(k * PI), 9, (210, 245, 255), 0)
        s.palm(110, 1400, 520, 1.25, 8 * math.sin(t * 2)); s.palm(980, 1420, 480, 1.2, 8 * math.sin(t * 2 + 1))
        b = back(t / .4); s.pin(540, 1220 - 380 * (1 - b) - 14 * abs(math.sin(t * 4)), 1.5); 
    def loupe(s, t, d):
        s.cam(1.0 + .06 * t / d); s.grad([(0, hx('140c32')), (1, hx('32165e'))]); s.rect(-200, 560, 1480, 860, (58, 38, 96), 0)
        for yy in range(580, 1420, 70):
            for xx in range(-180 + (yy // 70 % 2) * 90, 1260, 180): s.rect(xx, yy, 160, 52, (68, 46, 110), 0, r=5)
        on = math.sin(t * 13) > -.3; s.glow(540, 960, 620, CYA, .22); s.rect(70, 760, 940, 400, (24, 18, 48), 12, r=40); s.rect(100, 790, 880, 340, None, 10, r=28, line=CYA)
        for i in range(5):
            x = 190 + i * 175
            if i == 3:
                if on: s.glow(x, 960, 230, CYA, .9)
                s.text('N', x, 960, 250, WHT if on else (30, 70, 90), 8 if on else 0, line=CYA)
            else: s.rect(x - 58, 890, 116, 140, CYA, 0, r=20, a=.35)
        q = ez(t / (d * .55)); x, y = 215 + 500 * q, 990 - 30 * q; s.line([(x + 130, y + 130), (x + 270, y + 290)], OUT, 62); s.line([(x + 130, y + 130), (x + 270, y + 290)], ORG, 40)
        s.circ(x, y, 175, WHT, 0, a=.12); s.circ(x, y, 175, None, 44); s.circ(x, y, 175, None, 24, line=(225, 230, 242))
    def slots(s, t, d):
        s.grad([(0, hx('0f1238')), (.6, hx('14506e')), (1, hx('0d1a3a'))]); s.skyline(1500, 4, (14, 30, 66), hmin=100, hmax=420, dens=.2)
        cs = [PINK, CYA, YEL, GRN, ORG, (190, 120, 255), PINK]
        for i in range(7):
            x = 135 + (i % 4) * 270 if i < 4 else 270 + (i - 4) * 270; y = 800 if i < 4 else 1120
            k = back((t - i * .08) / .3)
            if k <= 0: continue
            s.c.save(); s.c.translate(x, y + 10 * math.sin(t * 4 + i)); s.c.rotate(.06 * math.sin(t * 5 + i)); s.c.scale(k, k); s.rect(-112, -135, 224, 270, (24, 18, 48), 10, r=30); s.rect(-94, -117, 188, 234, None, 6, r=20, line=cs[i]); s.text('?', 0, 0, 190, cs[i]); s.c.restore()
    def consume(s, t, d):
        s.cam(1 + .07 * t / d, cy=960); s.grad([(0, hx('12082a')), (.5, hx('4a1050')), (1, hx('12082a'))]); s.glow(540, 960, 800, PINK, .45 + .1 * math.sin(t * 12))
        for i in range(12): a = i * PI / 6 + t * .3; s.poly([(540, 960), (540 + 1600 * math.cos(a), 960 + 1600 * math.sin(a)), (540 + 1600 * math.cos(a + .2), 960 + 1600 * math.sin(a + .2))], PINK, 0, a=.09)
        s.rect(40, 760, 1000, 400, (20, 12, 40), 14, r=44); s.rect(72, 792, 936, 336, None, 10, r=30, line=PINK); s.text('CONSUME', 540, 962, 290, WHT, 10, line=PINK, maxw=850)
    def glasses(s, t, d):
        s.grad([(0, hx('3a78c8')), (.6, hx('ffd59a')), (1, hx('ffd59a'))]); s.skyline(1330, 12, (120, 130, 180), hmin=200, hmax=520, win=(210, 220, 245), dens=.3)
        s.rect(-200, 1330, 1480, 800, (90, 84, 108), 8)
        for x in (240, 800): s.rect(x, 1130, 40, 210, (120, 110, 130), 8)
        s.rect(90, 640, 900, 500, ORG, 12, r=14); s.circ(300, 890, 170, (255, 226, 130), 0)
        s.rect(195, 930, 210, 50, (190, 110, 50), 7, r=22); s.rect(185, 890, 230, 34, GRN, 7, r=14); s.rect(190, 862, 220, 36, (120, 60, 40), 7, r=12); s.c.new_path(); s.c.arc(300, 865, 110, PI, 0); s.c.close_path(); s.fs((225, 145, 70), 7)
        s.text('BURGER', 700, 820, 170, WHT, 9, line=OUT); s.text('MEGA DEAL!', 700, 980, 100, YEL, 7, line=OUT)
        q = ez((t - d * .30) / (d * .22)); gy = -500 + 1390 * q; c = s.c
        lens = [(300, gy), (780, gy)]
        for lx, ly in lens:
            c.save(); c.new_path(); s_r = 215; c.move_to(lx - 220, ly - 150); c.line_to(lx + 220, ly - 150); c.curve_to(lx + 220, ly + 120, lx + 110, ly + 190, lx, ly + 190); c.curve_to(lx - 110, ly + 190, lx - 220, ly + 120, lx - 220, ly - 150); c.close_path(); path = c.copy_path(); c.clip()
            s.rect(-200, -900, 1500, 3500, (196, 198, 204), 0); s.rect(90, 640, 900, 500, (240, 240, 240), 12); s.text('CONSUME', lx, ly - 15, 112, INK, 0); c.restore()
            c.new_path(); c.append_path(path); s.fs(None, 48); c.new_path(); c.append_path(path); s.fs(None, 24, line=(60, 56, 80))
        s.line([(500, gy - 105), (580, gy - 105)], OUT, 44)
    def theory(s, t, d):
        s.cam(1 + .05 * t / d); s.grad([(0, hx('2a1450')), (1, hx('b0444a'))]); s.skyline(1500, 21, (60, 22, 74), hmin=150, hmax=460)
        s.c.save(); s.c.translate(540, 960); s.c.rotate(-.05); s.rect(-370, -330, 740, 640, (245, 232, 200), 10, r=16); s.rect(-370, -330, 740, 110, (215, 170, 110), 10, r=16); s.text('CASE FILE', 0, -274, 80, OUT)
        for i, w in enumerate((560, 480, 520)): s.rect(-290, -150 + i * 80, w, 30, (200, 184, 150), 0, r=12)
        k = 1 + 1.4 * (1 - ez((t - .2) / .22)); 
        if t > .2: s.tag('NOT CONFIRMED', 0, 170, RED, 110, WHT, k, -.08)
        s.c.restore()
    # ---- V2
    def hotel(s, t, sky='night', lit=None, y0=1370):
        if sky == 'night': s.grad([(0, hx('0c0a26')), (.5, hx('2c1c5c')), (.8, hx('5a2a6e')), (1, hx('5a2a6e'))]); s.stars(8, 60, 0, 700, t); s.moon(955, 615, 60)
        else: s.grad([(0, hx('241450')), (.4, hx('c0406e')), (.68, hx('ffa060')), (1, hx('ffa060'))]); s.circ(130, 900, 120, (255, 226, 130), 0)
        s.skyline(y0, 31, (36, 20, 66) if sky == 'night' else (110, 40, 96), hmin=150, hmax=430, dens=.2)
        b = (112, 128, 150) if sky == 'night' else (206, 160, 150); dk = tuple(int(v * .75) for v in b)
        s.rect(200, 700, 680, y0 - 700, b, 10); s.rect(170, 660, 740, 56, dk, 10)
        s.rect(290, 735, 500, 92, (32, 24, 52), 8, r=12); s.text('MARBELLE', 540, 782, 82, (255, 190, 120) if math.sin(t * 17) > -.7 else (110, 80, 70))
        for r in range(3):
            for i in range(4):
                x, y = 245 + i * 160, 862 + r * 128
                if r == 2 and i in (1, 2): continue
                on = lit == (r, i) and (math.sin(t * 15) + math.sin(t * 7)) > -.8
                s.rect(x, y, 110, 92, (255, 226, 120) if on else (34, 30, 56), 8)
                if on: s.glow(x + 55, y + 46, 150, YEL, .5); s.circ(x + 55, y + 52, 18, INK, 0); s.poly([(x + 22, y + 92), (x + 38, y + 68), (x + 72, y + 68), (x + 88, y + 92)], INK, 0)
                else: 
                    s.line([(x + 55, y), (x + 55, y + 92)], OUT, 5)
                    if (r + i) % 2 == 0: s.poly([(x - 8, y + 20), (x + 116, y + 46), (x + 113, y + 68), (x - 10, y + 42)], (150, 104, 66), 6)
        s.rect(430, 1140, 220, y0 - 1140, (60, 40, 58), 10); s.line([(540, 1145), (540, y0)], OUT, 7)
        for k, (a, bb) in enumerate(((1175, 1215), (1255, 1225), (1315, 1335))): s.poly([(400, a), (680, bb), (680, bb + 36), (400, a + 36)], (168, 116, 70), 7)
        s.rect(-200, y0, 1480, 900, (44, 38, 64), 8); s.rect(-200, y0, 1480, 30, (92, 84, 120), 8)
        s.rect(720, 1270, 12, 100, (120, 90, 70), 5); s.rect(690, 1200, 180, 90, WHT, 8, r=6); s.text('FOR SALE', 780, 1246, 48, RED)
    def hotel_hook(s, t, d): s.cam(1.02 + .1 * ez(t / d), cy=1000); s.hotel(t, lit=(1, 2)); s.ring(620, 1035, 105, t + .3); s.arrow(778 , 1000 , PI - .35, .7)
    def hotel_front(s, t, d): s.cam(1.0 + .2 * ez((t - d * .45) / (d * .35)), 0, 0, cy=1400); s.hotel(t, 'dusk'); s.palm(70, 1400, 520, 1.2, 7 * math.sin(t * 2)); s.palm(1010, 1410, 450, 1.1, 7 * math.sin(t * 2 + 1)); k = back((t - d * .72) / .25); s.tag('LOCKED', 540, 1240, RED, 84, WHT, k, -.1)
    def hotel_end(s, t, d): s.cam(1.12 - .1 * ez(t / d), cy=1000); s.hotel(t, lit=(1, 2) if t > .5 else (0, 0)); s.fogband(1300, 160, t, .25, 4)
    def backdoor(s, t, d):
        s.cam(1 + .12 * ez(t / d), cy=1100); s.grad([(0, hx('0e0c24')), (1, hx('2c2450'))]); s.rect(-200, 520, 1480, 860, (84, 92, 118), 8)
        for yy in range(540, 1370, 56):
            for xx in range(-180 + (yy // 56 % 2) * 70, 1260, 140): s.rect(xx, yy, 124, 42, (94, 103, 131), 0, r=4)
        s.rect(-200, 1380, 1480, 800, (40, 36, 58), 8); q = ez((t - .15) / .5)
        s.rect(380, 800, 330, 580, (16, 10, 30), 12); s.glow(545, 1090, 380 * q, GRN, .5); s.rect(392, 812, 306, 562, (190, 255, 190), 0, a=.35 * q)
        for i in range(5): s.rect(420 + i * 22, 1340 - i * 60, 250 - i * 44, 26, (60, 90, 80), 4, a=q)
        e = 710 - 230 * q; s.poly([(380, 800), (380 + (330 - 230 * q), 800 - 40 * q), (380 + (330 - 230 * q), 1380 + 46 * q), (380, 1380)], (150, 70, 80), 12); s.circ(380 + (330 - 230 * q) - 30, 1100, 14, YEL, 6)
        s.rect(430, 690, 230, 76, (24, 60, 44), 8, r=10); s.text('EXIT', 545, 729, 64, GRN)
        s.rect(800, 1130, 230, 270, (54, 110, 90), 10, r=12); s.rect(784, 1100, 262, 44, (70, 140, 112), 10, r=10); s.rect(70, 1240, 180, 150, (170, 120, 74), 10); s.line([(70, 1300), (250, 1300)], OUT, 6)
    def stairs(s, t, d):
        die = t > d * .62; f = 0 if die else (1 if t < d * .35 or math.sin(t * 40) > 0 else .15); s.cam(1.03 + .1 * t / d, 0, 60 * t / d)
        s.grad([(0, hx('4a4460')), (1, hx('6e5a6a'))]); 
        for x in range(-100, 1200, 150): s.rect(x, 500, 70, 900, (92, 80, 112), 0)
        for i in range(9): y = 1420 - i * 84; x = -60 + i * 105; s.rect(x, y, 1400, 90, (150 - i * 6, 104 - i * 3, 90), 8); s.rect(x, y, 1400, 20, (186, 134, 112), 5)
        for i in range(0, 9, 1): s.line([(0 + i * 105, 1420 - i * 84), (0 + i * 105, 1240 - i * 84)], (60, 40, 58), 12)
        s.line([(-80, 1300), (900, 520)], OUT, 40); s.line([(-80, 1300), (900, 520)], (200, 120, 70), 24)
        s.line([(300, 480), (300, 660)], OUT, 8); s.poly([(230, 730), (265, 655), (335, 655), (370, 730)], (220, 90, 90), 8); s.circ(300, 742, 30, (255, 240, 170) if f > .5 else (70, 64, 80), 7)
        if f > .3: s.glow(300, 760, 700, YEL, .35)
        s.rect(-400, -200, 1900, 2500, (4, 3, 14), 0, a=.80 if die else .45 * (1 - f) + .05)
        if die:
            for ex, ey, dl in ((720, 800, .12), (860, 1010, .35)):
                if t > d * .62 + dl and math.sin(t * 3 + ex) > -.95:
                    for q in (-32, 32): s.glow(ex + q, ey, 60, RED, .6); s.circ(ex + q, ey, 15, (255, 80, 80), 0, ry=9)
    def walls(s, t, d):
        s.grad([(0, hx('2a2438')), (1, hx('3a3046'))]); fx, fy = 540 + 230 * math.sin(t * 2.6 - .6), 940 + 120 * math.cos(t * 2.1)
        c = s.c; ink = (150, 30, 44)
        def mark(kind, x, y, k):
            c.save(); c.translate(x, y); c.scale(k, k)
            if kind == 0:
                s.circ(0, 0, 100, None, 11, line=ink); p = [(100 * math.sin(i * 4 * PI / 7), -100 * math.cos(i * 4 * PI / 7)) for i in range(7)]; s.poly(p, None, 8, line=ink)
            elif kind == 1:
                c.new_path(); c.move_to(-110, 0); c.curve_to(-50, -80, 50, -80, 110, 0); c.curve_to(50, 80, -50, 80, -110, 0); s.fs(None, 11, line=ink); s.circ(0, 0, 36, ink, 0)
            elif kind == 2: s.line([((8 + i * 2.3) * math.cos(i * .35), (8 + i * 2.3) * math.sin(i * .35)) for i in range(45)], ink, 10)
            elif kind == 3:
                for i in range(4): s.line([(i * 34 - 60, -60), (i * 34 - 66, 60)], ink, 11)
                s.line([(-90, 40), (70, -40)], ink, 11)
            else: s.poly([(0, -100), (95, 70), (-95, 70)], None, 11, line=ink); s.circ(0, 15, 24, ink, 0)
            c.restore()
        for a in ((0, 540, 900, 1.7), (1, 210, 720, 1), (1, 880, 1180, 1), (2, 860, 720, 1), (2, 200, 1230, .9), (3, 200, 980, 1), (4, 540, 1290, .9), (3, 900, 950, 1), (4, 520, 610, .6)): mark(*a)
        for i in range(6): s.rect(240 + i * 130, 1080 + 0, 7, 40 + (i * 37) % 70, ink, 0, r=3, a=.8)
        g = cairo.RadialGradient(fx, fy, 170, fx, fy, 520); g.add_color_stop_rgba(0, .02, .01, .06, 0); g.add_color_stop_rgba(1, .05, .03, .12, .66); c.set_source(g); c.paint(); s.glow(fx, fy, 420, (255, 240, 180), .30)
    def note(s, t, d):
        s.cam(1 + .06 * t / d); s.grad([(0, hx('0c0a26')), (.6, hx('3a2468')), (1, hx('1a1434'))]); s.stars(5, 50, 0, 700, t); s.moon(160, 640, 60); s.skyline(1330, 41, (26, 18, 56), hmin=100, hmax=330, dens=.25)
        s.rect(-200, 1330, 1480, 900, (76, 70, 98), 8); s.rect(-200, 1300, 1480, 46, (110, 102, 138), 8)
        c = s.c; c.save(); c.translate(560, 960); c.rotate(-.07 + .02 * math.sin(t * 2)); k = back((t + .15) / .35); c.scale(k, k); s.rect(-330, -350, 660, 700, (250, 236, 190), 10, r=8); 
        for i in range(6): s.line([(-280, -230 + i * 105), (280, -230 + i * 105)], (170, 190, 220), 4)
        s.line([(-245, -345), (-245, 345)], (240, 130, 130), 4)
        for i, w in enumerate((330, 260)): s.line([(-210 + j * 12, -262 + i * 105 + 9 * math.sin(j * 1.9 + i)) for j in range(w // 12)], (70, 70, 110), 7)
        q = cl((t - d * .5) / (d * .4)); s.text('955214', 20, 60, 200, INK, 0) if t > d * .42 else [s.rect(-205 + i * 78, -20, 58, 150, (200, 186, 150), 0, r=10) for i in range(6)]
        if t > d * .42: c.save(); c.translate(20, 60); c.scale(1, .5); c.new_path(); c.arc(0, 0, 300, -2.4, -2.4 + 6.6 * ez((t - d * .42) / .5)); c.restore(); c.set_line_width(16); c.set_source_rgba(*col(RED)); c.stroke()
        s.line([(-210 + j * 12, 240 + 8 * math.sin(j * 1.7)) for j in range(32)], (70, 70, 110), 7); c.restore()
    def fog(s, t, d):
        s.cam(1.02 + .05 * t / d); s.grad([(0, hx('12102e')), (.6, hx('4a3a72')), (1, hx('6a6488'))]); s.stars(5, 40, 0, 600, t); q = ez(t / (d * .75)); s.moon(820, 620, 66)
        s.skyline(1330, 51, (48, 36, 88), hmin=260, hmax=560, dens=.3); s.fogband(1000, 250, t * 2, .5 * q, 2); s.skyline(1420, 53, (30, 22, 62), hmin=120, hmax=360, dens=.35)
        y = 1500 - 760 * q
        s.fogband(y, 380, t * 2.4, .75, 3); s.fogband(y + 260, 420, t * 2, .9, 6); s.grad([(0, (196, 202, 218, 0)), (1, (196, 202, 218, .92 * q))], y + 60, 1950)
        s.rect(-200, 1440, 1480, 700, (70, 64, 92), 10); s.rect(-200, 1400, 1480, 50, (108, 100, 134), 10)
    def fogstreet(s, t, d):
        s.cam(1.0 + .09 * t / d); s.grad([(0, hx('56607e')), (.7, hx('a7aec2')), (1, hx('7f879e'))]); s.skyline(1300, 61, (120, 128, 152), hmin=300, hmax=640, dens=0); s.fogband(800, 500, t * 2, .5, 8)
        s.poly([(400, 1290), (680, 1290), (1300, 2000), (-220, 2000)], (92, 96, 118), 0)
        for i in range(5): k = ((i + t * .8) % 5) / 5; y = 1290 + 640 * k ** 2; s.rect(540 - 6 - 18 * k, y, 12 + 36 * k, 14 + 70 * k, (214, 214, 200), 0, a=.7)
        for x, k in ((130, 1.0), (930, 1.0), (330, .6), (745, .6)):
            y = 1290 + 160 * (k - .4) * 1.5; s.line([(x, y), (x, y - 560 * k)], (52, 54, 78), 20 * k); sd = 1 if x < 540 else -1; s.line([(x, y - 560 * k), (x + sd * 90 * k, y - 580 * k)], (52, 54, 78), 16 * k); s.glow(x + sd * 90 * k, y - 560 * k, 190 * k, (255, 226, 150), .75); s.circ(x + sd * 90 * k, y - 562 * k, 18 * k, (255, 244, 200), 0)
        k = .55 + .5 * t / d; s.c.save(); s.c.translate(540, 1330); s.c.scale(k, k); s.circ(0, -325, 46, (48, 46, 68), 0); s.rect(-78, -268, 156, 260, (48, 46, 68), 0, r=44); s.rect(-104, -250, 38, 210, (48, 46, 68), 0, r=18); s.rect(66, -250, 38, 210, (48, 46, 68), 0, r=18); s.rect(-52, -30, 40, 150, (48, 46, 68), 0); s.rect(12, -30, 40, 150, (48, 46, 68), 0); s.c.restore(); s.fogband(1200, 300, t * 3, .55, 9)
    def safe(s, t, d):
        s.cam(1 + .07 * t / d); s.grad([(0, hx('123a44')), (1, hx('1c5a52'))]); s.rect(-200, 1360, 1480, 900, (90, 60, 60), 8)
        for x in range(-100, 1200, 130): s.rect(x, 500, 60, 850, (24, 78, 80), 0)
        q = ez((t - .35) / .45); s.glow(540, 960, 700 * q, YEL, .5); s.rect(200, 640, 680, 700, (96, 106, 130), 14, r=34); s.rect(270, 710, 540, 560, (30, 26, 48), 10, r=16); s.rect(270, 985, 540, 26, (120, 130, 155), 7)
        for i in range(3):
            for j in range(2): s.rect(310 + i * 150, 1200 - j * 62, 130, 58, GRN, 7, r=8); s.circ(375 + i * 150, 1229 - j * 62, 17, (220, 255, 220), 5)
        s.rect(505, 740, 70, 240, (190, 120, 60), 7, r=16); s.circ(540, 860, 72, YEL, 9); s.circ(540, 860, 48, WHT, 6); s.line([(540, 860), (540, 826)], OUT, 7); s.line([(540, 860), (566, 872)], OUT, 7)
        w = 540 * (1 - q) ; x0 = 270
        if q < .97: s.poly([(x0, 710), (x0 + w, 710 - 60 * q), (x0 + w, 1270 + 60 * q), (x0, 1270)], (150, 160, 184), 12); s.c.save(); s.c.translate(x0 + w / 2, 990); s.c.scale(max(1 - q, .05), 1); s.circ(0, 0, 110, (210, 216, 232), 10); s.c.rotate(t * 7); [s.line([(0, 0), (90 * math.cos(a), 90 * math.sin(a))], OUT, 14) for a in (0, 2.1, 4.2)]; s.c.restore()
        else: s.poly([(270, 710), (110, 650), (110, 1330), (270, 1270)], (150, 160, 184), 12)
        s.fogband(1150, 300, t * 2, .5 * (1 - q), 4)
    def lamp(s, t, d):
        s.cam(1.04 + .06 * t / d); s.grad([(0, hx('3a4058')), (.7, hx('8d93a8')), (1, hx('5a5f76'))])
        for x, k in ((60, 1.2), (980, 1.3), (250, .8), (820, .75)): s.poly([(x - 14 * k, 1340), (x - 8 * k, 1340 - 700 * k), (x + 8 * k, 1340 - 700 * k), (x + 14 * k, 1340)], (62, 66, 88), 0); [s.line([(x, 1340 - (260 + i * 110) * k), (x + sd * 110 * k, 1340 - (350 + i * 110) * k)], (62, 66, 88), 9 * k) for i, sd in enumerate((1, -1, 1, -1))]
        s.fogband(850, 450, t * 2, .5, 5); s.rect(-200, 1340, 1480, 900, (70, 74, 96), 0)
        for x in (330, 750): s.rect(x - 16, 850, 32, 500, (110, 84, 70), 9)
        s.rect(180, 740, 720, 330, (60, 104, 92), 14, r=22); s.rect(206, 766, 668, 278, None, 7, r=14, line=WHT); s.text('WELCOME TO', 540, 832, 84); s.text('THE FOG', 540, 950, 170, (255, 236, 190)); s.fogband(1150, 350, t * 3, .7, 7)
        s.tag('FAN THEORY', 700, 1105, ORG, 70, OUT, back((t - .5) / .3), -.06)
    # ---- V3
    def pizza(s, x, y, r, rot=0, sq=1):
        c = s.c; c.save(); c.translate(x, y); c.scale(1, sq); c.rotate(rot); s.circ(0, 0, r, (222, 150, 70), r * .06); s.circ(0, 0, r * .84, (255, 208, 90), r * .03, line=(214, 60, 40))
        for i in range(8): a = i * PI / 4; s.line([(0, 0), (r * .84 * math.cos(a), r * .84 * math.sin(a))], (214, 150, 50), r * .025)
        for i in range(8): a = i * PI / 4 + .39; s.circ(r * (.35 + .25 * (i % 2)) * math.cos(a), r * (.35 + .25 * (i % 2)) * math.sin(a), r * .13, (214, 56, 48), r * .025)
        for i in range(10): a = i * 2.4; s.circ(r * .62 * math.cos(a), r * .5 * math.sin(a), r * .035, (60, 140, 70), 0)
        c.restore()
    def house(s, t, pz=True, wall=(120, 200, 130), y0=1370, tyre=True):
        s.poly([(130, 960), (250, 690), (830, 690), (950, 960)], (150, 84, 82), 12)
        for r in range(1, 4): y = 690 + r * 67; q = r * 67 / 270 * 120; s.line([(250 - q, y), (830 + q, y)], (122, 62, 66), 6)
        s.rect(190, 960, 700, y0 - 960, wall, 12); s.rect(140, 940, 800, 40, (238, 232, 220), 10)
        s.rect(470, 1090, 140, y0 - 1090, (140, 80, 60), 10); s.circ(585, 1235, 9, YEL, 4)
        for x in (250, 670): s.rect(x, 1060, 160, 140, (255, 226, 140), 10); s.line([(x + 80, 1060), (x + 80, 1200)], OUT, 7); s.line([(x, 1130), (x + 160, 1130)], OUT, 7)
        if tyre: s.circ(740, 800, 62, (52, 48, 66), 9, ry=36); s.circ(740, 800, 30, (150, 84, 82), 7, ry=17)
        if pz: s.pizza(385, 815, 112, -.3, .62)
    def suburb(s, t, sky=0):
        if sky == 0: s.grad([(0, hx('2f86d8')), (.5, hx('8fd6f4')), (.72, hx('ffe6b8')), (1, hx('ffe6b8'))])
        else: s.grad([(0, hx('2a1658')), (.4, hx('d8527a')), (.7, hx('ffb066')), (1, hx('ffb066'))]); 
        s.circ(890, 620, 80, (255, 236, 150), 0)
        for i, (x, y) in enumerate(((150, 600), (640, 520), (1000, 760))): 
            for dx, r in ((-70, 40), (0, 62), (70, 44)): s.circ(x + dx + 14 * t, y, r, WHT, 0, a=.75 if sky == 0 else .3)
        for i in range(8): s.circ(i * 170 - 60, 1330, 140, (70, 150, 104) if sky == 0 else (96, 70, 100), 0)
        s.rect(-300, 1370, 1700, 800, (96, 176, 96) if sky == 0 else (90, 120, 86), 8); s.poly([(455, 1376), (625, 1376), (760, 2000), (320, 2000)], (206, 200, 196), 8)
    def pizza_hook(s, t, d): s.cam(1.03 + .1 * ez(t / d), cy=950, cx=480); s.suburb(t); s.palm(1010, 1400, 540, 1.2, 8 * math.sin(t * 2)); s.house(t, tyre=False); s.ring(385, 815, 165, t + .3, 125); s.arrow(560 + 8 * math.sin(t * 9), 815, PI, .8)
    def pizza_end(s, t, d): s.cam(1.8 - .72 * ez(t / (d * .6)), cx=420, cy=850); s.suburb(t, 1); s.palm(1010, 1400, 540, 1.2, 8 * math.sin(t * 2)); s.house(t); s.ring(385, 815, 165, t - d * .6, 125) if t > d * .6 else None
    def street(s, t, d):
        q = ez((t - d * .3) / (d * .4)); s.c.save(); s.suburb(t); s.c.restore(); s.c.translate(-60 + 0 * q, 0); c = s.c
        c.save(); c.translate(120 + 0 - 0 + (1 - q) * 0 + 1000 * (q - 0), 0)
        # gun store (shown first, slides right as we travel west)
        s.rect(60, 900, 720, 470, (206, 176, 140), 12); s.rect(30, 860, 780, 60, (150, 60, 60), 10); s.rect(160, 720, 520, 130, (150, 40, 50), 10, r=14); s.text('GUN STORE', 420, 786, 110, WHT); s.rect(140, 1010, 330, 200, (170, 226, 244), 10); s.rect(560, 1020, 150, 350, (90, 70, 80), 10)
        c.restore(); c.save(); c.translate(-1040 + 1100 * q, 0); s.house(t); c.restore()
        s.rect(-300, 1385, 1800, 190, (74, 70, 92), 8); [s.rect(-300 + i * 180 + (q * 1080) % 180, 1496, 90, 14, YEL, 0) for i in range(11)]; s.car(560 - 30 * math.sin(t * 2), 1412, .72, ORG, t)
    def pizza_close(s, t, d):
        s.cam(1.02 + .1 * t / d, rot=-.03); s.rect(-300, -200, 1800, 2400, (150, 84, 82), 0)
        for r in range(24):
            y = -100 + r * 95
            for i in range(12): s.rect(-250 + i * 150 + (r % 2) * 75, y, 146, 92, (158, 90, 88) if (i + r) % 3 else (138, 74, 76), 5, r=10, line=(108, 54, 60))
        s.circ(560, 1010, 390, (0, 0, 0), 0, a=.3); s.pizza(540, 970, 370, .1 + .08 * t)
        k1, k2, k3 = (back((t - d * a) / .25) for a in (.08, .36, .66)); s.tag('NO MISSION', 300, 660, RED, 78, WHT, k1, -.08); s.tag('NO REWARD', 780, 760, PINK, 78, WHT, k2, .06); s.tag('JUST PIZZA', 540, 1290, YEL, 96, OUT, k3, -.03)
    def drive(s, t, d):
        s.grad([(0, hx('2a1658')), (.35, hx('d8527a')), (.58, hx('ffb066')), (1, hx('ffb066'))]); s.circ(540, 1020, 190, (255, 232, 140), 0); s.skyline(1180, 71, (130, 52, 104), hmin=80, hmax=300, dens=.2, off=-60 * t); s.rect(-200, 1180, 1480, 60, (60, 150, 176), 0)
        for i in range(5): s.palm((i * 330 - t * 420) % 1650 - 250, 1300, 420, 1.05, 6)
        x = 1250 - 900 * ez(t / (d * .6)); s.rect(x - 210, 980, 26, 330, (120, 120, 140), 8); s.rect(x + 180, 980, 26, 330, (120, 120, 140), 8); s.rect(x - 280, 700, 560, 300, (34, 130, 90), 12, r=22); s.rect(x - 262, 718, 524, 264, None, 6, r=14, line=WHT); s.text('CAPRI', x, 800, 150); s.text('AZALEA ST', x, 920, 86, YEL)
        s.rect(-200, 1300, 1480, 800, (66, 62, 86), 8); [s.rect((i * 260 - t * 1500) % 1560 - 260, 1530, 140, 18, YEL, 0) for i in range(6)]; s.car(560 + 20 * math.sin(t * 3), 1385 + 4 * math.sin(t * 25), 1.35, PINK, t * 2)
    def tenth(s, t, lab=0, y0=1370):
        A, B = (246, 206, 70), (66, 150, 200); c = s.c; c.save(); c.new_path(); w = 6 * math.sin(t * 3)
        c.move_to(130, y0); c.curve_to(150 + w, 1200, 140 - w, 1080, 170, 950); c.line_to(330, 690 + w); c.curve_to(480, 720, 620, 700, 760, 690 - w); c.line_to(920, 950); c.curve_to(940 + w, 1080, 930, 1200, 950, y0); c.close_path(); p = c.copy_path(); c.clip()
        for i in range(-2, 12): s.poly([(i * 110, 600), (i * 110 + 110, 600), (i * 110 + 110, 1400), (i * 110, 1400)], A if i % 2 else B, 0)
        s.poly([(170, 950), (920, 950), (920, 965), (170, 965)], INK, 0, a=.25)
        if lab: s.glow(540, 1150, 420, GRN, .75 * lab)
        c.restore(); c.new_path(); c.append_path(p); s.fs(None, 12)
        s.poly([(470, y0), (540, 1080), (610, y0)], (24, 18, 40) if not lab else (150, 255, 170), 9)
        for x in (200, 330, 750, 880): s.circ(x, y0 - 6, 24, (196, 170, 120), 7, ry=16)
    def tent(s, t, d):
        s.cam(1.0 + .08 * ez(t / d), cy=1050); s.suburb(t); s.palm(40, 1400, 520, 1.15, 8 * math.sin(t * 2)); s.tenth(t)
        k = back((t - .5) / .3); 
        if t > .5: c = s.c; c.save(); c.translate(790, 1230); c.scale(k, k); s.rect(-12, 60, 24, 140, (130, 96, 70), 7); s.rect(-215, -110, 430, 190, WHT, 10, r=12); s.text('LEONIDA', 0, -62, 72, OUT); s.text('PEST CONTROL', 0, 20, 78, RED); c.restore()
    def both(s, t, d):
        c = s.c; c.save(); c.rectangle(0, 0, W, 960); c.clip(); s.grad([(0, hx('2a1658')), (1, hx('ff8f70'))], 0, 960); c.translate(0, -30); s.pizza(540, 780, 165, t * .4); c.restore()
        c.save(); c.rectangle(0, 960, W, 960); c.clip(); s.grad([(0, hx('1a5a86')), (1, hx('0e2a4a'))], 960, 1920); c.translate(232, 640); c.scale(.57, .57); s.tenth(t); c.restore()
        s.line([(-20, 960), (1100, 960)], OUT, 26); s.line([(-20, 960), (1100, 960)], WHT, 10); k = back((t - .15) / .3) * (1 + .06 * math.sin(t * 10)); c.save(); c.translate(860, 960); c.scale(max(k, .01), max(k, .01)); s.circ(0, 0, 105, YEL, 12); s.text('?', 0, 3, 170, OUT); c.restore()
    def beaker(s, x, y, k, cc, t):
        c = s.c; c.save(); c.translate(x, y); c.scale(k, k); body = [(-45, -230), (-45, -110), (-160, 90), (-140, 130), (140, 130), (160, 90), (45, -110), (45, -230)]
        s.poly(body, (210, 236, 244), 0, a=.35); s.poly([(-102, -10 + 6 * math.sin(t * 5)), (102, -10 - 6 * math.sin(t * 5)), (156, 90), (138, 126), (-138, 126), (-156, 90)], cc, 0); 
        for i in range(6): q = (t * .8 + i * .17) % 1; s.circ(-70 + i * 28, 100 - 110 * q, 7 + i % 3 * 4, WHT, 0, a=.6)
        s.poly(body, None, 11); s.rect(-62, -250, 124, 30, (230, 244, 250), 9, r=10); c.restore()
    def bb(s, t, d):
        s.cam(1 + .07 * t / d); s.grad([(0, hx('0a2a1c')), (.6, hx('1f7a4a')), (1, hx('0a2a1c'))]); s.glow(540, 960, 720, GRN, .35)
        r = random.Random(3)
        for i in range(12): x, y, k = r.uniform(0, 1080), (r.uniform(500, 1500) - t * 60) , r.uniform(30, 60); s.poly([(x + k * math.cos(a * PI / 3), y + k * math.sin(a * PI / 3)) for a in range(6)], None, 6, a=.35, line=GRN)
        s.beaker(540, 995, 1.42, CYA, t); s.pizza(215, 1230, 125, t * .5); c = s.c; c.save(); c.translate(690, 890); c.scale(.29, .29); s.tenth(t); c.restore()
    def throw(s, t, d):
        s.cam(1.04, cy=1000); s.suburb(t, 0); s.house(t, False, (232, 206, 160)); q = cl((t - d * .28) / (d * .36)); x0, y0, x1, y1 = 930, 1180, 385, 815
        s.circ(940, 1180, 46, (240, 190, 150), 8); s.rect(885, 1228, 112, 130, (70, 120, 90), 9, r=26); s.rect(895, 1340, 40, 90, (190, 160, 110), 8); s.rect(948, 1340, 40, 90, (190, 160, 110), 8); a = -2.3 if t > d * .28 else -.4; s.line([(900, 1255), (900 + 90 * math.cos(a), 1255 + 90 * math.sin(a))], OUT, 40); s.line([(900, 1255), (900 + 90 * math.cos(a), 1255 + 90 * math.sin(a))], (240, 190, 150), 24)
        if q < 1: s.pizza(x0 - 80 + (x1 - x0 + 80) * q, y0 + (y1 - y0) * q - 300 * math.sin(q * PI), 100, q * 9, .85 - .2 * q)
        else:
            s.pizza(385, 815, 112, .4, .62); e = t - d * .64
            if e < .35: [s.line([(385 + 150 * math.cos(v), 805 + 100 * math.sin(v)), (385 + (150 + 220 * e) * math.cos(v), 805 + (100 + 160 * e) * math.sin(v))], YEL, 12) for v in (-2.8, -2.2, -1.6, -1, -.4)]
    def lab(s, t, d):
        q = ez(t / (d * .4)); s.cam(1.03 + .08 * t / d, cy=1100); s.grad([(0, hx('0a1030')), (1, hx('24406e'))]); s.stars(4, 60, 0, 700, t); s.moon(880, 600, 60); s.rect(-300, 1370, 1700, 900, (40, 70, 74), 8); s.tenth(t, q); s.beaker(330, 1190, .62, CYA, t) ; s.beaker(750, 1190, .62, GRN, t + 1)
        for i in range(5): k = (t * .5 + i * .2) % 1; s.circ(540 + 40 * math.sin(k * 6 + i), 680 - 220 * k, 20 + 50 * k, (190, 255, 200), 0, a=.4 * (1 - k))

def chunks(ws):
    o = []; cur = []; m = []
    for w in ws:
        if m and m[-1]['w'] == 'GTA': m[-1] = dict(m[-1], w='GTA ' + w['w'])
        else: m.append(w)
    for w in m:
        cur.append(w)
        if len(cur) >= 3 or len(' '.join(x['w'] for x in cur)) >= 15 or w['w'][-1] in '.?!,:': o.append(cur); cur = []
    if cur: o.append(cur)
    return o

def render(name, prev=False):
    tl = json.load(open(f'{OUTDIR}/{name}.json')); sc = C.SHORTS[name]['scenes']; total = tl[-1]['end'] + .12; N = round(total * FPS)
    caps = [(ch[0]['t'], ch, ACC[x['acc']]) for x, st in zip(sc, tl) for ch in chunks(st['words'])]
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    out = f'{OUTDIR}/{name}_video.mp4'
    if prev: fr = sorted({int((st['start'] + (st['end'] - st['start']) * k) * FPS) for st in tl for k in (.5, .92)} | {0})
    else:
        fr = range(N); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr0', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-threads', '2', out], stdin=subprocess.PIPE)
    for f in fr:
        t = f / FPS; i = max(k for k, st in enumerate(tl) if st['start'] <= t + 1e-6); st = tl[i]; S = sc[i]; lt = t - st['start']; d = (tl[i + 1]['start'] if i + 1 < len(tl) else total) - st['start']; A = ACC[S['acc']]
        c = cairo.Context(surf); c.set_source_rgb(0, 0, 0); c.paint(); g = G(c); c.save()
        if lt < .16 and i: z = 1 + .10 * (1 - lt / .16); c.translate(540, 960); c.scale(z, z); c.translate(-540, -960)
        getattr(g, S['fn'])(lt, d); c.restore()
        g.grad([(0, (8, 6, 22, .72)), (.7, (8, 6, 22, .45)), (1, (8, 6, 22, 0))], 0, 620); g.grad([(0, (8, 6, 22, 0)), (.35, (8, 6, 22, .62)), (1, (8, 6, 22, .9))], 1330, 1920)
        g.rect(52, 152, 172, 66, RED, 0, r=12); g.text(getattr(C, 'PILL', {}).get(name, 'SECRET'), 138, 186, 52); g.text('VICE CITY DAILY', 248, 186, 40, face='Lilita One', align=0, stroke=3)
        a, b = S['t']; k = 1 if i == 0 else .8 + .2 * back(lt / .22); c.save(); c.translate(540, 390); c.scale(k, k); g.text(a, 0, -70, 158, WHT, 9, maxw=940); g.text(b, 0, 74, 158, A, 9, maxw=940); c.restore()
        cur = [x for x in caps if x[0] <= t + .03]
        if cur:
            _, ch, cc = cur[-1]; c.select_font_face('Bebas Neue'); c.set_font_size(118); sp = 28; ww = [c.text_extents(w['w'].upper()).x_advance for w in ch]; tw = sum(ww) + sp * (len(ww) - 1); k = min(1, 980 / tw); pop = .9 + .1 * ez((t - ch[0]['t']) / .1)
            c.save(); c.translate(540, 1490); c.scale(k * pop, k * pop); x = -tw / 2
            for w, wd in zip(ch, ww): g.text(w['w'].upper(), x, 0, 118, cc if w['hi'] else WHT, 9, align=0, a=1 if w['t'] <= t + .04 else .55); x += wd + sp
            c.restore()
        g.rect(0, H - 14, W, 14, (0, 0, 0), 0); g.rect(0, H - 14, W * t / total, 14, A, 0); surf.flush()
        if prev:
            surf.write_to_png(f'{OUTDIR}/pv_{name}_{f:05d}.png')
        else: p.stdin.write(surf.get_data())
    if prev: subprocess.run(f"cd {OUTDIR} && rm -f sheet_{name}*.jpg; ffmpeg -v error -y -pattern_type glob -i 'pv_{name}_*.png' -vf scale=400:-1,tile=6x2 sheet_{name}_%d.jpg; rm pv_{name}_*.png", shell=True)
    else: p.stdin.close(); p.wait(); print(out, total)
if __name__ == '__main__': render(sys.argv[1], len(sys.argv) > 2)
