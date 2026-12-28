#!/usr/bin/env python3
"""SIGNED 2026-12-29: 3 Short'un sahneleri + metinleri -> spec json.  usage: 2026-12-29.py <out dir>"""
import json, math, os, sys
from html import escape
from PIL import ImageFont
FONT = os.path.join(os.environ.get('MK_ASSETS', '/home/user/wt/mk_assets'), 'BebasNeue.ttf')
if not os.path.exists(FONT): FONT = os.path.expanduser('~/.fonts/BebasNeue.ttf')
Y, W, INK, RED, GRN = '#ffd23f', '#ffffff', '#0a0d16', '#ff4d5a', '#2fd07a'

def T(x, y, size, s, fill=W, a='middle', mw=850, stroke=None):
    w = ImageFont.truetype(FONT, 200).getlength(s) * size / 200
    if w > mw: size *= mw / w
    st = f' stroke="{stroke}" stroke-width="{size*.12:.0f}" paint-order="stroke" stroke-linejoin="round"' if stroke else ''
    return f'<text x="{x}" y="{y}" font-family="Bebas Neue" font-size="{size:.0f}" text-anchor="{a}" fill="{fill}"{st}>{escape(s)}</text>'
def R(x, y, w, h, fill, r=26, st=None, sw=8, o=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" opacity="{o}"' + (f' stroke="{st}" stroke-width="{sw}"' if st else '') + '/>'
def C(x, y, r, fill, st=None, sw=8, o=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" opacity="{o}"' + (f' stroke="{st}" stroke-width="{sw}"' if st else '') + '/>'
def L(pts, col, w, o=1, dash=''):
    return f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def P(d, fill, st=None, sw=8, o=1):
    return f'<path d="{d}" fill="{fill}" opacity="{o}"' + (f' stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"' if st else '') + '/>'
def G(s, x=0, y=0, k=1, r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({k})">{s}</g>'

def page(body, c1, c2, floor='pitch'):
    f = ''
    if floor == 'pitch':
        f = R(0, 1250, 1080, 670, '#17552f', 0) + ''.join(P(f'M{540+(i-4)*150} 1250 h150 L{540+(i-3)*420} 1920 h-420z', '#1c6439') for i in range(0, 9, 2)) + R(0, 1246, 1080, 10, '#ffffff', 0, o=.7) \
            + '<ellipse cx="540" cy="1690" rx="380" ry="120" fill="none" stroke="#fff" stroke-width="8" opacity=".35"/>'
    elif floor == 'court':
        f = R(0, 1250, 1080, 670, '#a8672f', 0) + ''.join(L([(540+(i-6)*110, 1250), (540+(i-6)*330, 1920)], '#7d4820', 5, .6) for i in range(13)) + R(0, 1246, 1080, 10, '#ffffff', 0, o=.7) \
            + '<ellipse cx="540" cy="1690" rx="380" ry="120" fill="none" stroke="#fff" stroke-width="8" opacity=".45"/>'
    elif floor == 'rays':
        f = ''.join(P(f'M540 740 L{540+2200*math.cos(a/12*math.tau):.0f} {740+2200*math.sin(a/12*math.tau):.0f} L{540+2200*math.cos((a+.5)/12*math.tau):.0f} {740+2200*math.sin((a+.5)/12*math.tau):.0f}z', '#fff', o=.06) for a in range(12))
    elif floor == 'diag':
        f = ''.join(P(f'M{x} 1920 L{x+760} 0 h110 L{x+110} 1920z', '#fff', o=.045) for x in range(-900, 1100, 230))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920"><defs><linearGradient id="b" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#b)"/>{f}{body}</svg>')

def shirt(col, trim, name, num, sleeve=None):     # football shirt, ~560 wide, centred, y 0..620
    s = sleeve or col
    return (P('M-150 0 L-290 70 L-350 250 L-225 300 L-190 215 L-190 620 L190 620 L190 215 L225 300 L350 250 L290 70 L150 0 Q0 90 -150 0z', col, W, 10)
            + P('M-290 70 L-350 250 L-225 300 L-190 215 L-175 60z', s, o=.9) + P('M290 70 L350 250 L225 300 L190 215 L175 60z', s, o=.9)
            + L([(-343, 236), (-232, 280)], trim, 18) + L([(343, 236), (232, 280)], trim, 18) + P('M-150 0 Q0 90 150 0 L122 -8 Q0 62 -122 -8z', trim)
            + T(0, 190, 86, name, W, mw=330) + T(0, 510, 330, num, W, mw=330))
def vest(col, trim, name, num):                   # NBA vest
    return (P('M-150 0 Q-150 150 -230 190 L-230 640 L230 640 L230 190 Q150 150 150 0 L95 0 Q80 130 0 130 Q-80 130 -95 0z', col, trim, 14)
            + T(0, 260, 84, name, W, mw=370) + T(0, 550, 290, num, trim, mw=380))
def ball(x, y, r): return C(x, y, r, W, INK, 6) + P(f'M{x} {y-r*.42} l{r*.4} {r*.29} l{-r*.15} {r*.47} h{-r*.5} l{-r*.15} {-r*.47}z', INK) + ''.join(L([(x+r*.45*math.sin(a), y-r*.45*math.cos(a)), (x+r*.9*math.sin(a), y-r*.9*math.cos(a))], INK, 6) for a in [i*math.tau/5 for i in range(5)])
def bball(x, y, r): return C(x, y, r, '#f08a2c', INK, 7) + L([(x-r, y), (x+r, y)], INK, 6) + L([(x, y-r), (x, y+r)], INK, 6) + P(f'M{x-r*.7} {y-r*.7} Q{x-r*.1} {y} {x-r*.7} {y+r*.7} M{x+r*.7} {y-r*.7} Q{x+r*.1} {y} {x+r*.7} {y+r*.7}', 'none', INK, 6)
def man(x, y, k, top, bot, skin, arms, legs, glove=None, lean=0, sock=W):
    """faceless figure; hip at 0,0; arms/legs = [elbow, hand], [knee, foot] pairs"""
    s = ''
    for (kn, ft), hx in zip(legs, (-32, 32)):
        s += L([(hx, 0), kn, ft], skin, 46) + L([((kn[0]+ft[0])/2, (kn[1]+ft[1])/2), ft], sock, 48) + L([ft, (ft[0]+34, ft[1]+8)], INK, 40) + L([(hx, 0), ((hx+kn[0]*2)/3, kn[1]*.66)], bot, 72)
    up = ''
    for (el, ha), sx in zip(arms, (-70, 70)):
        up += L([(sx, -200), el, ha], skin, 40) + L([(sx, -200), ((sx+el[0]*2)/3, (-200+el[1]*2)/3)], top, 58) + (C(*ha, 36, glove, INK, 6) if glove else C(*ha, 24, skin))
    s += R(-34, -290, 68, 80, skin, 20) + P('M-104 -215 Q0 -260 104 -215 L84 20 L-84 20z', top) + up + C(0, -325, 66, skin) + P('M-68 -330 Q-70 -402 0 -402 Q70 -402 68 -330 Q40 -362 0 -362 Q-40 -362 -68 -330z', '#2a1a14')
    return G(s, x, y, k, lean)
STAND = ([((-110, -110), (-100, -10)), ((110, -110), (100, -10))], [((-40, 130), (-44, 260)), ((40, 130), (44, 260))])
SIT = ([((-105, -120), (-40, -40)), ((105, -120), (50, -40))], [((-70, 30), (-74, 170)), ((70, 30), (74, 170))])
def goal(x, y, w, h):
    net = ''.join(L([(x+i*w/12, y), (x+i*w/12, y+h)], W, 3, .35) for i in range(1, 12)) + ''.join(L([(x, y+i*h/7), (x+w, y+i*h/7)], W, 3, .35) for i in range(1, 7))
    return net + L([(x, y+h), (x, y), (x+w, y), (x+w, y+h)], W, 26)
def stamp(x, y, s, col=RED, k=1, r=-9): 
    w = ImageFont.truetype(FONT, 150).getlength(s) + 90
    return G(R(-w/2, -90, w, 180, INK, 18, col, 14) + T(0, 54, 150, s, col, mw=w), x, y, k, r)
def cal(x, y, k, top, big, col=RED):
    return G(R(-230, -210, 460, 440, W, 34) + P('M-230 -100 v-76 q0 -34 34 -34 h392 q34 0 34 34 v76z', col) + T(0, -122, 88, top, W, mw=400) + T(0, 170, 300, big, INK, mw=400) + L([(-120, -240), (-120, -180)], '#c8ccd6', 24) + L([(120, -240), (120, -180)], '#c8ccd6', 24), x, y, k)
def card(x, y, w, h, small, big, bigc=Y, fill='#0a0d16', st=W, bs=None):
    return R(x-w/2, y, w, h, fill, 30, st, 7) + T(x, y+h*.3, h*.25, small, W if fill == INK else INK, mw=w-50) + T(x, y+h*.84, bs or h*.55, big, bigc, mw=w-60)
def tag(x, y, k, name, money, col=Y, r=0):
    return G(P('M-330 0 L-240 -95 H330 Q350 -95 350 -75 V75 Q350 95 330 95 H-240z', col, INK, 8) + C(-255, 0, 20, INK) + T(-205, 34, 96, name, INK, 'start', 300) + T(325, 38, 110, money, INK, 'end', 240), x, y, k, r)
def bub(x, y, w, h, fill=W, tail=1): return R(x, y, w, h, fill, 46) + P(f'M{x+w*.5-60*tail} {y+h-6} l{-60*tail} 110 l{150*tail} -110z', fill)

SK, SK2 = '#f0c19c', '#6d432c'
CH1, CH2 = '#12358f', '#061137'
LV1, LV2 = '#a3121f', '#2a050c'
BY1, BY2 = '#27324f', '#0a0e1a'
KG1, KG2 = '#4a2590', '#150a2e'
GKC = '#2fc98d'
crowd = ''.join(C(30+(i*67) % 1080+(i//16 % 2)*30, 560+(i//16)*62, 24, ['#3d63c4', '#2c4da6', '#5576cf', '#23408f'][i*7 % 4], o=.8) for i in range(16*11))

def bench():
    s = R(130, 1040, 820, 44, '#d8dde8', 12) + R(130, 880, 820, 60, '#aeb8cc', 12) + ''.join(R(x, 1084, 26, 170, '#8893ab', 4) for x in (170, 884)) + P('M90 700 Q540 560 990 700 L990 740 Q540 600 90 740z', '#8fb4ff', o=.6)
    return s + man(540, 1040, 1.02, GKC, '#1d8f63', SK, *SIT, glove='#ff8a3c')
S = {}
S['short1'] = [
 ("This goalkeeper sits on the BENCH.", page(T(540, 330, 190, 'BACKUP?') + T(540, 480, 120, 'SIGNED UNTIL 2033', Y) + bench(), CH1, CH2), 'in'),
 ("Chelsea just locked him in until 2033.", page(R(230, 260, 620, 900, W, 20) + T(540, 380, 100, 'CONTRACT', INK) + ''.join(R(300, 430+i*52, 480-(i % 3)*70, 18, '#c3cad8', 9) for i in range(5)) + T(540, 950, 300, '2033', '#12358f', mw=520) + L([(330, 1060), (400, 1000), (420, 1080), (500, 1010), (540, 1070), (640, 1030), (740, 1050)], '#12358f', 12) + stamp(560, 575, 'SIGNED', RED, .85, -8), '#2453c9', CH2, 'rays'), 'out'),
 ("Mike Penders, twenty-one. Signed on Christmas Eve.", page(T(540, 340, 130, 'CHRISTMAS EVE', Y) + G(shirt(GKC, '#0d5f40', 'PENDERS', 'GK'), 370, 480, .82) + cal(775, 740, .72, 'DEC', '24') + card(775, 960, 320, 210, 'AGE', '21', Y, INK), CH1, CH2, 'diag'), 'in'),
 ("But his old deal already ran to 2032.", page(T(540, 340, 130, 'HIS OLD DEAL') + ''.join(R(150+i*112, 640-i*0, 96, 260, '#5d7fd6', 14) + G(T(0, 0, 84, str(2027+i), W, mw=230), 215+i*112, 770, 1, -90) for i in range(6)) + R(822, 640, 96, 260, 'none', 14, Y, 8) + T(870, 800, 130, '?', Y) + L([(150, 980), (806, 980)], W, 14) + T(480, 1100, 110, 'ALREADY UNTIL 2032', W), '#1b46b8', CH2, 'diag'), 'out'),
 ("So why add another year, when Emi Martinez is number ONE?", page(T(540, 330, 130, 'WHO PLAYS?') + G(shirt('#e8a020', '#7a4c00', 'MARTINEZ', '#1'), 310, 470, .6) + G(shirt(GKC, '#0d5f40', 'PENDERS', '#2'), 770, 640, .5) + R(130, 900, 360, 350, Y, 10) + T(310, 1130, 230, '1ST', INK, mw=300) + R(590, 1010, 360, 240, '#c5ccda', 10) + T(770, 1190, 180, '2ND', INK, mw=300), CH1, CH2), 'in'),
 ("In October, Martinez gets hurt at Everton.", page(T(540, 330, 130, 'OCTOBER 17') + T(540, 460, 100, 'AT EVERTON', Y) + goal(150, 640, 780, 600) + man(520, 1130, .95, '#e8a020', '#a86c00', SK, [((-125, -140), (-60, -20)), ((125, -120), (60, 0))], [((-130, 60), (-20, 130)), ((90, 80), (190, 110))], glove=W, lean=-14) + C(860, 720, 84, RED, W, 10) + R(842, 666, 36, 108, W, 6) + R(806, 702, 108, 36, W, 6), '#1c3f8f', '#0a1633'), 'in'),
 ("Penders comes on, Chelsea's YOUNGEST Premier League goalkeeper ever.", page(crowd + R(110, 235, 860, 260, INK, 30, Y, 8) + T(540, 345, 110, 'YOUNGEST CHELSEA', W, mw=780) + T(540, 460, 110, 'PREMIER LEAGUE KEEPER', Y, mw=780) + man(540, 990, 1.0, GKC, '#1d8f63', SK, [((-120, -110), (-130, -10)), ((130, -260), (120, -400))], [((-70, 120), (-120, 250)), ((80, 100), (60, 250))], glove='#ff8a3c') + R(150, 1040, 260, 120, INK, 20, W, 6) + T(280, 1130, 90, '21 Y 78 D', Y, mw=220), CH1, CH2), 'out'),
 ("A week later. Man United. INJURY time.", page(T(540, 340, 130, 'ONE WEEK LATER') + C(540, 740, 300, INK, W, 16) + ''.join(L([(540+262*math.sin(i*math.tau/12), 740-262*math.cos(i*math.tau/12)), (540+(225 if i % 3 else 200)*math.sin(i*math.tau/12), 740-(225 if i % 3 else 200)*math.cos(i*math.tau/12))], W, 10) for i in range(12)) + T(540, 830, 270, '90+', Y) + T(540, 1160, 110, 'CHELSEA V MAN UNITED', W), '#6d1022', '#16050b', 'rays'), 'in'),
 ("He tips a rocket from Mbeumo onto the BAR.", page(T(540, 310, 150, 'FINGERTIPS!', Y) + goal(130, 560, 820, 680) + man(440, 985, 1.0, GKC, '#1d8f63', SK, [((-60, -330), (20, -410)), ((130, -300), (215, -385))], [((-90, 110), (-190, 210)), ((40, 130), (-10, 260))], glove='#ff8a3c', lean=24) + ball(770, 520, 58) + L([(900, 1180), (850, 860), (800, 610)], Y, 14, .9, '4 40') + ''.join(L([(770+90*math.cos(a), 520+90*math.sin(a)), (770+140*math.cos(a), 520+140*math.sin(a))], W, 12) for a in (-2.4, -1.6, -.8, 0)), CH1, CH2), 'in'),
 ("It won SAVE of the month.", page(T(540, 340, 140, 'SAVE OF THE MONTH', Y) + P('M330 470 H750 V640 Q750 880 540 900 Q330 880 330 640z', Y, '#a87800', 10) + P('M330 530 Q190 520 210 650 Q230 770 360 780', 'none', Y, 34) + P('M750 530 Q890 520 870 650 Q850 770 720 780', 'none', Y, 34) + R(500, 895, 80, 130, '#d9a900', 0) + R(380, 1020, 320, 110, INK, 14, Y, 8) + T(540, 1100, 80, 'OCTOBER 2026', mw=280) + T(540, 760, 190, 'PL', INK), '#2453c9', CH2, 'rays'), 'out'),
 ("Could he leave in January? Xabi Alonso said one word. NO.", page(T(540, 330, 105, 'COULD PENDERS LEAVE?') + bub(150, 450, 780, 500) + T(540, 850, 470, 'NO.', RED) + T(540, 1160, 110, 'XABI ALONSO', Y), CH1, CH2, 'diag'), 'in'),
 ("So should number one be the guy on the BENCH?", page(T(540, 330, 170, 'NUMBER 1?', Y) + T(540, 470, 100, 'MARTINEZ OR PENDERS', W) + bench(), CH1, CH2), 'in'),
]
def door(x, col, lab): return R(x, 560, 300, 680, col, 12, W, 10) + C(x+250, 910, 18, W) + T(x+150, 730, 84, lab, W, mw=260)
def winger(x, y, k, kit=LV1, lean=8): return man(x, y, k, '#d81e2e', '#b01522', SK2, [((-130, -150), (-190, -60)), ((130, -140), (90, -40))], [((-110, 90), (-210, 150)), ((80, 110), (60, 250))], lean=lean, sock='#d81e2e')
S['short2'] = [
 ("Bayern reportedly have a deal with Liverpool's wonderkid.", page(T(540, 330, 150, 'BAYERN + NGUMOHA') + T(540, 460, 110, 'DEAL REPORTEDLY AGREED', Y) + winger(400, 960, 1.05) + ball(520, 1210, 48) + G(R(-190, -240, 380, 480, W, 18) + T(0, -140, 80, 'TERMS', INK) + ''.join(R(-140, -90+i*50, 280-(i % 2)*70, 16, '#c3cad8', 8) for i in range(3)) + L([(-90, 110), (-30, 170), (100, 60)], GRN, 34), 780, 800, 1, 8), LV1, LV2), 'in'),
 ("One PROBLEM. Liverpool won't sell.", page(T(540, 340, 170, 'ONE PROBLEM') + P('M400 720 V600 Q400 450 540 450 Q680 450 680 600 V720', 'none', '#c5ccda', 56) + R(300, 700, 480, 420, '#d81e2e', 40, W, 12) + T(540, 880, 130, 'NOT', W) + T(540, 1040, 150, 'FOR SALE', Y, mw=420), '#c01a29', LV2, 'rays'), 'out'),
 ("His name is Rio Ngumoha. He's EIGHTEEN.", page(T(540, 340, 150, 'RIO NGUMOHA') + G(shirt('#d81e2e', Y, 'NGUMOHA', '18'), 540, 420, 1.0) + T(540, 1180, 110, 'YEARS OLD', Y) , LV1, LV2, 'diag'), 'in'),
 ("At sixteen, he won a game at Newcastle, in the hundredth minute.", page(R(150, 250, 780, 300, INK, 30, Y, 8) + T(540, 340, 80, 'NEWCASTLE 2 - 3 LIVERPOOL', W, mw=700) + T(540, 505, 170, "90+10'", Y) + goal(560, 720, 420, 520) + ball(800, 900, 50) + L([(400, 1190), (560, 1060), (730, 940)], Y, 14, .9, '4 40') + man(290, 1000, .9, '#d81e2e', '#b01522', SK2, [((-130, -150), (-190, -60)), ((130, -170), (180, -90))], [((-70, 120), (-130, 240)), ((110, 80), (200, 130))], lean=-8, sock='#d81e2e'), '#3a3f52', '#0c0e16'), 'in'),
 ("Liverpool's YOUNGEST goalscorer ever.", page(T(540, 340, 130, 'YOUNGEST EVER', Y) + C(540, 780, 330, INK, Y, 18) + T(540, 830, 380, '16', W) + T(540, 930, 84, 'YEARS, 361 DAYS', Y) + T(540, 1200, 90, 'LIVERPOOL GOALSCORER'), LV1, LV2, 'rays'), 'out'),
 ("Now BILD says Bayern have discussed a price. 120 MILLION euros.", page(T(540, 330, 100, 'BILD REPORT: BAYERN DISCUSS') + T(540, 660, 380, '€120M', Y) + ''.join(R(170+c*190, 1180-r*62, 170, 54, GRN, 8, '#0c5b33', 6) + C(255+c*190, 1207-r*62, 18, '#0c5b33') for c, n in enumerate((3, 5, 6, 7)) for r in range(n)), BY1, BY2, 'diag'), 'in'),
 ("For a winger with ONE league goal this season.", page(T(540, 340, 120, 'LEAGUE GOALS 2026-27') + T(540, 900, 640, '1', Y) + ball(540, 1090, 100), LV1, LV2, 'rays'), 'out'),
 ("Here's the pressure. His contract ends in 2028.", page(T(540, 340, 130, 'CONTRACT ENDS') + cal(540, 760, 1.35, 'JUNE', '2028') + T(540, 1200, 100, 'NO NEW DEAL SIGNED YET', Y), BY1, BY2, 'diag'), 'in'),
 ("Fabrizio Romano says he's STAYING in January, for sure.", page(T(540, 330, 110, 'ROMANO: JANUARY') + door(150, '#d81e2e', 'LIVERPOOL') + door(630, '#5a6684', 'BAYERN') + stamp(540, 960, 'STAYS', Y, 1.15, -8), LV1, LV2), 'in'),
 ("But Bayern reportedly still want him.", page(T(540, 340, 130, 'STILL INTERESTED?') + C(260, 780, 120, '#d81e2e', W, 10) + T(260, 805, 66, 'LIVERPOOL', W, mw=210) + C(820, 780, 120, '#5a6684', W, 10) + T(820, 805, 66, 'BAYERN', W, mw=200) + P('M300 640 Q540 420 770 640', 'none', Y, 18).replace('/>', ' stroke-dasharray="40 28"/>') + P('M800 672 l-78 -22 l62 -62z', Y) + T(540, 850, 260, '?', Y) + T(540, 1130, 100, 'STILL ON THEIR LIST'), BY1, BY2, 'diag'), 'out'),
 ("So, 120 million euros. Cash in, or KEEP the wonderkid?", page(T(540, 340, 200, '€120M?', Y) + winger(540, 820, .85) + ball(640, 1030, 40) + R(120, 1080, 400, 150, GRN, 40, W, 8) + T(320, 1190, 110, 'CASH IN', INK) + R(560, 1080, 400, 150, '#d81e2e', 40, W, 8) + T(760, 1190, 110, 'KEEP HIM', W), LV1, LV2), 'in'),
]
def phone(x, y, k): return G(R(-190, -340, 380, 680, INK, 50, W, 12) + R(-150, -280, 300, 540, '#2b2350', 16) + T(0, -120, 90, 'MISSED', W, mw=260) + T(0, -30, 90, 'CALLS', W, mw=260) + T(0, 200, 230, '0?', Y), x, y, k, -6)
S['short3'] = [
 ("Three NBA stars are for SALE. And the phone is barely ringing.", page(T(540, 330, 170, '3 STARS FOR SALE', Y) + ''.join(G(vest('#5f33b8', '#d9dde8', n, '?'), x, 480, .56, r) for n, x, r in (('LAVINE', 260, -5), ('SABONIS', 540, 0), ('MONK', 820, 5))) + G(R(-300, -80, 600, 160, W, 80) + C(-215, 0, 48, RED) + T(-140, 32, 96, 'NO NEW OFFERS?', INK, 'start', 400), 540, 1040), KG1, KG2, 'court'), 'in'),
 ("After Sunday, the Kings are 4 and 26.", page(T(540, 340, 130, 'SACRAMENTO KINGS') + T(540, 720, 400, '4-26', Y) + ''.join(C(185+(i % 10)*79, 850+(i//10)*100, 32, GRN if i < 4 else RED) for i in range(30)) + T(540, 1200, 90, 'WINS AND LOSSES'), KG1, KG2, 'diag'), 'out'),
 ("WORST record in the league. The coach is already fired.", page(T(540, 330, 150, 'WORST IN THE NBA', RED) + R(150, 480, 330, 760, '#22143f', 10, '#c9a06a', 16) + P('M150 480 L330 560 V1300 L150 1240z', '#c9a06a') + R(170, 400, 290, 66, GRN, 12) + T(315, 456, 70, 'EXIT', W) + man(700, 1000, .9, '#2c3550', '#1b2236', SK2, [((-110, -120), (-150, -20)), ((115, -110), (130, 0))], [((-90, 100), (-150, 230)), ((60, 120), (110, 240))], lean=-6, sock='#1b2236') + R(800, 1010, 130, 100, '#8a5a2c', 12, INK, 6), KG1, KG2, 'court'), 'in'),
 ("ESPN says LaVine, Sabonis and Monk are all available. But look at the PRICE tags.", page(T(540, 340, 130, 'THIS SEASON\'S SALARY') + tag(540, 560, 1.1, 'LAVINE', '$49M', Y, -2) + tag(540, 800, 1.1, 'SABONIS', '$45M', '#ffb03a', 2) + tag(540, 1040, 1.1, 'MONK', '$20M', '#ffe58a', -2), KG1, KG2, 'diag'), 'in'),
 ("Around 114 MILLION dollars. This season alone.", page(T(540, 340, 130, 'ADD IT UP') + T(540, 720, 360, '$114M', Y) + R(150, 860, 380, 150, Y, 0) + R(530, 860, 270, 150, '#ffb03a', 0) + R(800, 860, 130, 150, '#ffe58a', 0) + T(340, 965, 90, 'LAVINE', INK) + T(665, 965, 90, 'SABONIS', INK, mw=230) + T(865, 960, 70, 'MONK', INK, mw=110) + T(540, 1160, 90, 'THREE PLAYERS, ONE SEASON'), '#5a2fb0', KG2, 'rays'), 'out'),
 ("The Nets have talked about Sabonis. The sticking point, reportedly, is his CONTRACT.", page(T(540, 330, 130, 'KINGS - NETS TALKS') + G(vest('#5f33b8', '#d9dde8', 'SABONIS', '$'), 300, 500, .8) + L([(520, 760), (640, 760)], Y, 20) + P('M640 715 L710 760 L640 805z', Y) + R(740, 580, 210, 400, INK, 24, W, 8) + T(845, 760, 110, 'NETS', W, mw=170) + T(845, 880, 130, '?', Y) + stamp(540, 1130, 'STUCK', RED, .9, -6), '#33364a', '#0c0d15', 'diag'), 'in'),
 ("One Kings player was reportedly OFF the table.", page(T(540, 340, 140, 'OFF THE TABLE', Y) + R(130, 1000, 820, 50, '#c98a4b', 10) + R(190, 1050, 44, 200, '#8a5a2c', 0) + R(846, 1050, 44, 200, '#8a5a2c', 0) + G(vest('#8d8f9c', '#d9dde8', 'LAVINE', ''), 250, 780, .32) + G(vest('#8d8f9c', '#d9dde8', 'SABONIS', ''), 440, 780, .32) + G(vest('#8d8f9c', '#d9dde8', 'MONK', ''), 630, 780, .32) + ''.join(L([(840+80*math.cos(a), 650+110*math.sin(a)), (840+120*math.cos(a), 650+155*math.sin(a))], Y, 10) for a in [i*math.tau/10 for i in range(10)]) + G(vest('#5f33b8', Y, '', '?'), 840, 550, .32), KG1, KG2, 'court'), 'in'),
 ("Rookie Darius Acuff Junior. About 25 points a night.", page(T(540, 340, 140, 'DARIUS ACUFF JR.') + G(vest('#5f33b8', Y, 'ACUFF', ''), 360, 470, 1.0) + bball(360, 920, 120) + card(780, 480, 320, 270, 'DRAFT PICK', '7TH') + card(780, 800, 320, 270, 'POINTS A NIGHT', '~25'), KG1, KG2, 'rays'), 'out'),
 ("Sunday he scored 37. They LOST again.", page(R(130, 250, 820, 330, INK, 30, Y, 8) + T(335, 355, 90, 'KINGS') + T(745, 355, 90, 'JAZZ') + T(335, 540, 200, '117', W) + T(745, 540, 200, '122', Y) + man(400, 1040, .82, '#5f33b8', '#4a2590', SK2, [((-110, -120), (-80, -10)), ((140, -270), (210, -370))], [((-70, 120), (-110, 250)), ((80, 110), (90, 250))], sock=W) + bball(590, 700, 50) + T(790, 960, 250, '37', Y, mw=300) + T(790, 1050, 90, 'POINTS'), KG1, KG2, 'court'), 'in'),
 ("The trade deadline is February 11.", page(T(540, 340, 140, 'TRADE DEADLINE') + cal(540, 760, 1.4, 'FEB', '11') + T(540, 1200, 100, 'TICK TOCK', Y), '#5a1530', '#17060d', 'diag'), 'out'),
 ("So which team should pick up the PHONE?", page(T(540, 330, 150, 'WHO CALLS FIRST?', Y) + phone(540, 800, 1.1), KG1, KG2, 'court'), 'in'),
]
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, sc in S.items():
        json.dump({'format': 'short', 'style': 'clean', 'accent': '#ffd23f', 'voice': 'am_michael', 'speed': 1.03,
                   'scenes': [{'svg': s, 'vo': v, 'move': m} for v, s, m in sc]}, open(f'{out}/{k}.json', 'w'), ensure_ascii=False)
        for i, (v, s, m) in enumerate(sc): open(f'{out}/{k}_{i:02d}.svg', 'w').write(s)
