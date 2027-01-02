#!/usr/bin/env python3
"""SIGNED 2027-01-03 uzun (1920x1080): The Rise and Fall of Derrick Rose -> spec parçaları + kapak svg.
usage: 2027-01-03-long.py <out dir> [parça sayısı]   (parçalar ayrı render edilip ffmpeg concat ile birleştirilir)"""
import importlib.util, json, math, os, sys
sys.dont_write_bytecode = True
_s = importlib.util.spec_from_file_location('kit03', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2027-01-03.py'))
kit = importlib.util.module_from_spec(_s); _s.loader.exec_module(kit)
for _n in 'T R C L P G vest bball man STAND SIT stamp cal card bub Y W INK RED GRN SK SK2 arrow trophy bench paper contract cash DK DK2 clock squares'.split(): globals()[_n] = getattr(kit, _n)

BU, BU2, BUL = '#a10f26', '#1c0308', '#ce1b36'    # Bulls
ME, ME2 = '#1d4690', '#07122e'                    # Memphis
KS, KS2 = '#1c4fb0', '#081634'                    # Kansas
NY, NY2, OR = '#1d58b5', '#081a3c', '#ff8a2a'     # Knicks
CL, CL2 = '#6f1035', '#1b030c'                    # Cavs
UT, UT2 = '#1d3160', '#070d1f'                    # Jazz
MN, MN2, ML = '#16436e', '#051222', '#7ac143'     # Wolves
NI, NI2 = '#1b2340', '#060914'                    # gece

def wide(body, c1, c2, floor='rays'):
    f = ''
    if floor == 'court':
        f = R(0, 800, 1920, 280, '#a8672f', 0) + ''.join(L([(960+(i-8)*170, 800), (960+(i-8)*360, 1080)], '#7d4820', 5, .6) for i in range(17)) + R(0, 796, 1920, 8, W, 0, o=.7)
    elif floor == 'arena':
        f = ''.join(C((i*53) % 1960-10+(i//37)*17 % 40, 400+(i//37)*44+(i*7 % 13), 13, ['#ffffff', '#ffd23f', '#9fb2e8', '#ff8a8a'][i*5 % 4], o=.10+.05*(i % 3)) for i in range(37*9)) \
            + R(0, 800, 1920, 280, '#a8672f', 0) + ''.join(L([(960+(i-8)*170, 800), (960+(i-8)*360, 1080)], '#7d4820', 5, .6) for i in range(17)) + R(0, 796, 1920, 8, W, 0, o=.7)
    elif floor == 'rays':
        f = ''.join(P(f'M960 480 L{960+2400*math.cos(a/14*math.tau):.0f} {480+2400*math.sin(a/14*math.tau):.0f} L{960+2400*math.cos((a+.5)/14*math.tau):.0f} {480+2400*math.sin((a+.5)/14*math.tau):.0f}z', W, o=.055) for a in range(14))
    elif floor == 'diag':
        f = ''.join(P(f'M{x} 1080 L{x+430} 0 h110 L{x+110} 1080z', W, o=.045) for x in range(-500, 1950, 240))
    elif floor == 'city':
        f = sky(860)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080"><defs><linearGradient id="b" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#b)"/>{f}<g id="k">{body}</g></svg>')
def sky(y):
    s, x = '', -20
    for i, (w, h) in enumerate([(130, 250), (110, 360), (150, 210), (90, 470), (140, 300), (120, 400), (160, 240), (100, 560), (130, 330), (150, 270), (110, 430), (140, 220), (120, 380), (160, 300), (100, 490), (140, 250), (130, 340)]):
        s += R(x, y-h, w, h+240, ['#121931', '#0d1226'][i % 2], 4)
        s += ''.join(R(x+16+a*30, y-h+24+b*44, 14, 20, Y, 2, o=.55) for a in range(int((w-20)//30)) for b in range(int(h//44)) if (a*3+b*5+i*7) % 4 == 0)
        x += w
    return s
def H(s, col=W, y=190, size=140): return T(960, y, size, s, col, mw=1560)
def pill(x, y, w, s, fill=Y, ink=INK, h=110): return R(x-w/2, y, w, h, fill, h/2, INK, 7) + T(x, y+h*.77, h*.78, s, ink, mw=w-70)
def hoop(x, y, k=1): return G(R(-20, -190, 26, 260, '#e9eef8', 8, INK, 6) + R(-10, -30, 20, 20, RED, 2) + L([(0, 0), (-170, 0)], OR, 16) + ''.join(L([(-165+i*38, 8), (-140+i*26, 120)], W, 5, .8) for i in range(5)) + L([(-158, 45), (-12, 45)], W, 4, .8) + L([(-148, 85), (-24, 85)], W, 4, .8) + L([(6, 60), (60, 120), (60, 560)], '#5a6684', 22), x, y, k)
def board(y, n1, s1, c1, n2, s2, c2, sub='', x=960, w=1160):
    return R(x-w/2, y, w, 330, INK, 30, W, 9) + R(x-w/2+30, y+30, w/2-170, 100, c1, 14) + R(x+140, y+30, w/2-170, 100, c2, 14) \
        + T(x-w/4-70, y+106, 84, n1, W, mw=w/2-200) + T(x+w/4+70, y+106, 84, n2, W, mw=w/2-200) + T(x-w/4-70, y+295, 180, s1, Y, mw=w/2-200) + T(x+w/4+70, y+295, 180, s2, W, mw=w/2-200) + T(x, y+215, 74, sub, '#aeb8cc', mw=260)
def knee(x, y, k=1, col=RED): return G(L([(-150, -250), (0, 0)], SK2, 110) + L([(0, 0), (-40, 290)], SK2, 90) + C(0, 0, 92, col, W, 10) + P('M20 -66 L-38 12 H-2 L-22 68 L40 -12 H4z', W) + L([(-44, 250), (-48, 330), (60, 350)], W, 64), x, y, k)
def drive(x, y, k, top=BUL, num=True): return man(x, y, k, top, top, SK2, [((-120, -130), (-150, -30)), ((130, -150), (190, -60))], [((-80, 110), (-180, 190)), ((110, 70), (130, 220))], lean=12) + bball(x+225*k, y+20*k, 46*k)
def shoot(x, y, k, top=BUL): return man(x, y, k, top, top, SK2, [((-90, -290), (-20, -420)), ((110, -290), (50, -420))], [((-50, 125), (-70, 250)), ((50, 125), (40, 250))]) + bball(x+16*k, y-470*k, 46*k)
def dunk(x, y, k, top=BUL): return man(x, y, k, top, top, SK2, [((-130, -130), (-190, -60)), ((130, -290), (200, -420))], [((-110, 60), (-190, 170)), ((100, 50), (60, 190))], lean=8) + bball(x+262*k, y-430*k, 46*k)
def down(x, y, k, top=BUL): return man(x, y, k, top, top, SK2, [((-60, -90), (60, -60)), ((120, -110), (140, -50))], [((90, -40), (190, 90)), ((130, -60), (230, 80))], lean=-14)
def up(x, y, k, top=BUL, sk=SK2): return man(x, y, k, top, top, sk, [((-150, -270), (-190, -400)), ((150, -270), (190, -400))], [((-70, 120), (-110, 250)), ((70, 120), (110, 250))])
def kid(x, y, k, top, sk=SK2): return man(x, y, k, top, '#2c3654', sk, *STAND)
def letter(x, y, w, h, head): return R(x-w/2, y, w, h, '#f3ecd9', 8, INK, 9) + T(x, y+100, 86, head, INK, mw=w-60) + L([(x-w/2+30, y+125), (x+w/2-30, y+125)], INK, 6) + ''.join(R(x-w/2+40, y+155+i*38, w-80-(i*37 % 90), 14, '#b9ae92', 7) for i in range(int((h-190)//38)))
def ad(s1, s2, col=Y): return T(960, 470, 260, s1, W, mw=1500) + T(960, 730, 260, s2, col, mw=1500)
def rafter(): return R(160, 250, 1600, 34, '#8893ab', 8) + ''.join(L([(190+i*128, 284), (254+i*128, 190), (318+i*128, 284)], '#5a6684', 12) for i in range(12)) + R(160, 176, 1600, 24, '#8893ab', 8)
def banner(x, name, num, y=300, k=1, hot=False): return G(L([(-70, -30), (-70, 20)], '#dfe5f0', 8) + L([(70, -30), (70, 20)], '#dfe5f0', 8) + P('M-130 0 H130 V350 L0 420 L-130 350z', BUL if hot else '#7d1022', Y if hot else W, 9) + T(0, 90, 74, name, W, mw=220) + T(0, 300, 230, num, Y if hot else W, mw=220), x, y, k)

B, M = (BU, BU2), (ME, ME2)
Q = [
 # --- 1: kanca
 ("One minute left. Chicago are up by TWELVE. The game is over.", wide(H('PLAYOFFS 2012, GAME ONE') + board(330, 'BULLS', '99', BUL, 'SIXERS', '87', '#1d58b5', '4TH QTR'), *B, 'arena'), 'in'),
 ("But Derrick ROSE is still on the floor. He drives. He jumps. And when he lands, his left knee gives out.", wide(T(620, 300, 190, 'ONE MORE', W, mw=800) + T(620, 480, 190, 'DRIVE', Y, mw=800) + drive(1260, 560, .95) + hoop(1660, 330, .8), *B, 'court'), 'right'),
 ("He was 23. The YOUNGEST MVP in the history of the NBA.", wide(G(vest(BUL, W, 'ROSE', '1'), 560, 190, 1.0) + trophy(1270, 370, 1.15) + T(1270, 800, 110, 'YOUNGEST MVP EVER', Y, mw=760), *B), 'in'),
 ("He would never be an ALL-STAR again.", wide(H('ALL-STAR GAMES') + ''.join(G(P('M0 -150 L44 -46 L156 -40 L70 32 L98 142 L0 82 L-98 142 L-70 32 L-156 -40 L-44 -46z', Y if i < 3 else '#2a2f45', INK if i < 3 else '#5a6684', 9) + T(0, 30, 74, t, INK if i < 3 else '#8893ab'), 300+i*330, 500) for i, t in enumerate(('2010', '2011', '2012', '2013', '...'))), DK, DK2), 'out'),
 ("But if you only remember the injury, you've missed the best part. Because six years later, on a night nobody saw coming, he stood on a court and CRIED.", wide(T(1180, 400, 200, 'SIX YEARS', W, mw=900) + T(1180, 620, 200, 'LATER...', Y, mw=900) + man(460, 560, .95, '#aeb8cc', MN, SK2, [((-130, -190), (-50, -310)), ((130, -190), (50, -310))], STAND[1]), MN, MN2, 'arena'), 'in'),
 ("This is the rise, the FALL, and the return of Derrick Rose.", wide(L([(170, 790), (420, 640), (640, 430), (860, 250), (960, 690), (1120, 560), (1220, 740), (1420, 780), (1560, 760), (1660, 330)], Y, 26) + C(860, 250, 34, GRN, W, 8) + C(960, 690, 34, RED, W, 8) + C(1660, 330, 34, GRN, W, 8) + T(860, 190, 96, 'MVP') + T(1000, 810, 96, 'INJURY', RED, 'start') + T(1600, 265, 96, '50', GRN), NI, NI2, 'diag'), 'in'),
 # --- 2: çocukluk
 ("It starts in ENGLEWOOD, a neighborhood on the south side of Chicago.", wide(T(960, 250, 190, 'ENGLEWOOD', Y) + T(960, 370, 110, 'CHICAGO'), NI, NI2, 'city'), 'right'),
 ("Derrick is the youngest son of BRENDA Rose. And everyone around him can see the talent.", wide(H('BRENDA ROSE AND HER YOUNGEST') + man(760, 590, .8, '#8a4fbf', '#4a2590', SK2, *STAND) + kid(1110, 690, .5, BUL) + bball(1260, 765, 36), '#33507a', '#0b1526', 'court'), 'in'),
 ("So his older brothers build a WALL around him. They get him to school. They screen the recruiters.", wide(H('THE WALL') + kid(480, 605, .8, '#2c3654') + kid(780, 605, .8, '#3a4a6b') + kid(1140, 605, .8, '#3a4a6b') + kid(1440, 605, .8, '#2c3654') + kid(960, 680, .5, BUL), NI, NI2, 'court'), 'out'),
 ("One brother, REGGIE, even starts his own travel team, just so he can coach him.", wide(H('MEANSTREETS EXPRESS') + man(520, 600, .8, '#1a1d2b', '#1a1d2b', SK2, [((-110, -110), (-100, -10)), ((130, -170), (200, -260))], STAND[1]) + R(900, 300, 700, 440, '#187a55', 16, '#c98a4b', 18) + L([(1000, 660), (1150, 480), (1300, 560), (1480, 380)], W, 14, 1, '4 34') + ''.join(T(x, y, 110, 'X', Y) for x, y in ((1010, 440), (1310, 440), (1160, 690))) + C(1000, 660, 30, W) + P('M1480 380 l-60 10 l40 50z', W), '#33507a', '#0b1526', 'court'), 'in'),
 ("At Simeon high school, Derrick is given number TWENTY-FIVE. And in that gym, 25 is not just a number.", wide(T(1210, 330, 150, 'SIMEON', W, mw=800) + T(1210, 720, 420, '25', Y) + G(vest('#1f4fa8', Y, 'SIMEON', '25'), 560, 170, 1.0), '#14306b', '#060e22', 'court'), 'out'),
 ("It belonged to Ben WILSON. In 1984, he was the top-ranked high school player in the country.", wide(H('1984: BEN WILSON') + T(700, 690, 480, '#1', Y, mw=760) + T(700, 800, 90, 'HIGH SCHOOL PLAYER IN AMERICA', W, mw=800) + G(vest('#1f4fa8', Y, 'WILSON', '25'), 1380, 270, .82), '#14306b', '#060e22', 'rays'), 'in'),
 ("That November, he was SHOT near the school during his lunch break. He died the next morning.", wide(T(960, 400, 150, 'BEN WILSON') + R(810, 450, 300, 8, W, 4) + T(960, 620, 150, 'NOVEMBER 1984', '#aeb8cc') + ''.join(R(x-16, 700, 32, 110, '#e8e2d0', 6) + P(f'M{x} 620 q34 46 0 74 q-34 -28 0 -74z', Y) for x in (400, 1520)), '#12141c', '#040508', 'none'), 'in'),
 ("After that, Simeon gave 25 to the player they believed in MOST. Rose carried it to back-to-back state titles.", wide(H('STATE CHAMPIONS') + trophy(620, 440, .95) + trophy(1300, 440, .95) + T(620, 790, 130, '2006', Y) + T(1300, 790, 130, '2007', Y) + G(vest('#1f4fa8', Y, 'ROSE', '25'), 960, 330, .62), '#14306b', '#060e22', 'rays'), 'out'),
 ("No Chicago Public League school had EVER done that.", wide(ad('NEVER', 'DONE BEFORE'), '#14306b', '#060e22', 'diag'), 'in'),
 # --- 3: Memphis
 ("Next stop, MEMPHIS. One season of college basketball, under coach John Calipari.", wide(H('ONE COLLEGE SEASON') + C(480, 520, 170, '#1f4fa8', W, 10) + T(480, 550, 110, 'CHICAGO', W, mw=280) + arrow(690, 1010, 520, Y, 30) + G(vest(ME, '#c9ccd6', 'MEMPHIS', '23'), 1330, 260, .85), *M, 'diag'), 'right'),
 ("They win 38 GAMES. At the time, no team in college history had won more.", wide(T(560, 680, 560, '38', Y, mw=700) + T(560, 800, 120, 'WINS') + squares(40, set(range(38)), 960, 270, 8, 78, 16, GRN, RED) + T(1330, 800, 90, '2007-08 MEMPHIS', '#aeb8cc', mw=740), *M), 'in'),
 ("April 2008. The national championship game, against KANSAS. Ten seconds left. Memphis lead by two.", wide(H('NATIONAL FINAL') + board(320, 'MEMPHIS', '62', ME, 'KANSAS', '60', KS, '0:10'), *M, 'arena'), 'in'),
 ("Rose walks to the free throw line. Two shots to put it away. He makes ONE.", wide(T(1230, 260, 130, 'FREE THROWS', W, mw=800) + C(1030, 510, 150, RED, W, 10) + P('M960 450 L990 420 L1100 570 L1070 600z M1070 420 L1100 450 L990 600 L960 570z', W) + C(1430, 510, 150, GRN, W, 10) + L([(1365, 515), (1415, 565), (1500, 455)], W, 32) + T(1030, 770, 96, 'MISS', RED) + T(1430, 770, 96, 'MAKE', GRN) + shoot(460, 590, .82, '#8fb4ff'), *M, 'court'), 'out'),
 ("Then Mario CHALMERS, from three, ties it with two seconds left. Kansas win in overtime.", wide(T(560, 360, 190, 'TIED', Y) + T(560, 540, 130, '63 - 63') + pill(560, 640, 620, 'KANSAS 75, MEMPHIS 68', W) + L([(1000, 690), (1100, 400), (1300, 250), (1560, 330)], Y, 14, .9, '4 34') + bball(1300, 250, 56) + hoop(1680, 380, .8), KS, KS2, 'court'), 'in'),
 ("It hurts twice. The NCAA later ERASED those wins, in a case about Rose's entrance exam score.", wide(H('THE RECORD BOOK') + R(460, 290, 1000, 480, '#f3ecd9', 14, INK, 10) + T(960, 440, 130, 'MEMPHIS 2007-08', INK, mw=900) + T(960, 620, 150, '38 WINS', INK) + L([(560, 580), (1360, 560)], RED, 26) + G(stamp(0, 0, 'VACATED', RED, 1.0, -7), 960, 720, .9), DK, DK2, 'diag'), 'out'),
 # --- 4: draft
 ("Meanwhile, back home, the BULLS are a mess. Just 33 wins all season.", wide(H('CHICAGO, 2007-08') + T(620, 700, 440, '33-49', W, mw=880) + squares(82, set(range(33)), 1120, 280, 11, 44, 8, GRN, RED), *B, 'rays'), 'in'),
 ("Their chance of winning the number one pick? One point seven PERCENT.", wide(H('CHANCE AT THE FIRST PICK') + T(960, 700, 520, '1.7%', Y, mw=1300), DK, DK2), 'out'),
 ("There are eight teams with BETTER odds. This should not happen.", wide(H('LOTTERY ODDS, 2008') + ''.join(R(300+i*150, 760-h, 126, h, '#5a6684' if i < 8 else BUL, 10, INK, 7) + T(363+i*150, 740-h, 84, str(i+1) if i < 8 else 'CHI', W if i < 8 else Y, mw=130) for i, h in enumerate((430, 370, 310, 255, 205, 160, 120, 90, 45))), DK, DK2, 'diag'), 'in'),
 ("Then the ping pong balls start to bounce. And Chicago WIN.", wide(H('THE DRAFT LOTTERY', Y) + C(960, 540, 280, '#1b2338', W, 14, .9) + ''.join(C(960+math.cos(i*2.4)*(60+i*13), 560+math.sin(i*2.4)*(50+i*12), 44, W if i != 9 else BUL, INK, 6) + T(960+math.cos(i*2.4)*(60+i*13), 580+math.sin(i*2.4)*(50+i*12), 56, 'CHI' if i == 9 else str(i+1), INK if i != 9 else W, mw=74) for i in range(14)), DK, DK2, 'diag'), 'in'),
 ("So the kid from Englewood goes first overall, to his HOMETOWN team.", wide(T(1210, 280, 150, '2008 DRAFT', W, mw=800) + T(1210, 650, 400, '#1', Y) + T(1210, 770, 110, 'HOME', W) + G(vest(BUL, W, 'ROSE', '1'), 560, 180, .98), *B, 'city'), 'out'),
 # --- 5: yükseliş
 ("And he is FAST. First season, rookie of the year.", wide(H('2009: ROOKIE OF THE YEAR', Y) + drive(660, 570, .88) + trophy(1330, 440, 1.25) + ''.join(L([(180, 430+i*70), (380-i*30, 430+i*70)], W, 14, .6) for i in range(4)), *B, 'court'), 'right'),
 ("First playoff game ever. In Boston, against the defending CHAMPIONS.", wide(H('PLAYOFF DEBUT') + board(310, 'BULLS', '?', BUL, 'CELTICS', '?', '#0e7a4a', 'APRIL 2009'), '#0e6a42', '#03160d', 'arena'), 'in'),
 ("36 points. 11 assists. Chicago win in OVERTIME.", wide(H('BULLS 105, CELTICS 103') + card(560, 290, 640, 480, 'POINTS', '36', Y) + card(1360, 290, 640, 480, 'ASSISTS', '11', Y), *B), 'out'),
 ("No rookie had ever scored more in a playoff debut. He tied KAREEM Abdul-Jabbar.", wide(H('MOST BY A ROOKIE IN A PLAYOFF DEBUT', size=120) + R(430, 330, 420, 430, '#8893ab', 20, INK, 8) + R(1070, 330, 420, 430, BUL, 20, INK, 8) + T(640, 560, 220, '36') + T(1280, 560, 220, '36', Y) + T(640, 700, 90, 'KAREEM 1970', INK, mw=380) + T(1280, 700, 90, 'ROSE 2009', W, mw=380) + T(960, 590, 160, '='), *B, 'diag'), 'in'),
 ("The next January, in Phoenix, he takes off on a fast break and DUNKS right over Goran Dragic.", wide(T(480, 320, 170, 'PHOENIX', W, mw=620) + T(480, 480, 170, 'JANUARY 2010', Y, mw=620) + dunk(1040, 500, .85) + man(1240, 620, .7, '#4b2590', '#4b2590', SK, [((-120, -270), (-130, -390)), ((120, -270), (140, -390))], STAND[1]) + hoop(1560, 300, .95), '#4b2590', '#150a2e', 'court'), 'in'),
 ("Weeks later, he's an All-Star. The first Bull to do it since Michael JORDAN.", wide(H('BULLS ALL-STARS') + card(560, 290, 640, 470, 'JORDAN', '1998', W) + card(1360, 290, 640, 470, 'ROSE', '2010', Y) + arrow(890, 1030, 530, Y, 22), *B), 'out'),
 ("And then, before his third season, he says something BOLD. Why can't he be the MVP?", wide(H('BEFORE THE 2010-11 SEASON', '#aeb8cc') + bub(660, 270, 1040, 330, W) + T(1180, 430, 130, "WHY CAN'T I BE", INK, mw=900) + T(1180, 560, 130, 'THE MVP?', BUL, mw=900) + man(430, 590, .82, BUL, BUL, SK2, [((-110, -110), (-100, -10)), ((130, -150), (190, -230))], STAND[1]), *B, 'court'), 'in'),
 ("People raise an eyebrow. The season before, he hadn't received a single MVP VOTE.", wide(H('MVP VOTES, 2009-10') + T(960, 740, 600, '0', RED), DK, DK2), 'out'),
 ("So he goes out and averages 25 points and almost 8 ASSISTS a night.", wide(H('ROSE IN 2010-11') + card(440, 300, 480, 460, 'POINTS', '25.0', Y) + card(960, 300, 480, 460, 'ASSISTS', '7.7', Y) + card(1480, 300, 480, 460, 'GAMES', '81', W), *B, 'diag'), 'in'),
 ("The Bulls win SIXTY-TWO games. Best record in the league. Best in Chicago since Jordan.", wide(T(560, 600, 400, '62-20', Y, mw=840) + T(560, 760, 110, 'BEST IN THE NBA', W, mw=800) + squares(82, set(range(62)), 1110, 250, 11, 46, 8, GRN, '#5b0d17'), *B), 'out'),
 ("And the vote isn't even close. 113 first-place VOTES.", wide(H('FIRST-PLACE VOTES') + T(960, 690, 480, '113', Y) + T(960, 800, 100, 'MVP 2011: DERRICK ROSE'), *B), 'in'),
 ("At 22 years old, he is the youngest MVP EVER. More than fifteen years later, he still is.", wide(up(480, 610, .8) + trophy(480, 230, .55) + T(1200, 440, 330, 'AGE 22', Y, mw=900) + T(1200, 610, 120, '22 YEARS, 191 DAYS', W, mw=900) + pill(1200, 680, 760, 'STILL THE RECORD', W), *B, 'arena'), 'out'),
 ("Think about that. A kid from Englewood, MVP of the whole league, playing for the team he GREW UP with. It could not get better.", wide(G(vest('#1f4fa8', Y, 'SIMEON', '25'), 430, 270, .66) + arrow(620, 740, 500, Y, 22) + G(vest(BUL, W, 'ROSE', '1'), 960, 210, .8) + arrow(1180, 1300, 500, Y, 22) + trophy(1500, 420, 1.0), *B, 'city'), 'in'),
 # --- 6: Miami
 ("In the playoffs, he drops FORTY-FOUR on Atlanta. Chicago march into the conference finals.", wide(T(1230, 620, 560, '44', Y, mw=800) + T(1230, 760, 110, 'AT ATLANTA, MAY 2011', W, mw=800) + shoot(560, 610, .85), *B, 'court'), 'in'),
 ("One series away from the Finals. And waiting there, in Miami, is LeBron JAMES.", wide(H('EASTERN CONFERENCE FINALS') + G(vest(BUL, W, 'ROSE', '1'), 560, 270, .8) + T(960, 590, 190, 'VS', Y) + G(vest('#15161c', '#e0244e', 'JAMES', '6'), 1360, 270, .8), '#3d0a1c', '#0c0206', 'rays'), 'out'),
 ("Chicago win game one. Then Miami put LeBron on ROSE. In game five, Rose shoots one for ten against him.", wide(H('ROSE, GUARDED BY LEBRON, GAME 5') + ''.join((C(330+(i % 5)*315, 390+(i//5)*240, 90, GRN if i == 0 else '#3a1020', GRN if i == 0 else RED, 12) + T(330+(i % 5)*315, 430+(i//5)*240, 110, 'IN' if i == 0 else 'X', INK if i == 0 else RED)) for i in range(10)), '#3d0a1c', '#0c0206', 'diag'), 'in'),
 ("Miami win four straight. Season over. But he's 22, he's the MVP, and there will be other chances. RIGHT?", wide(H('HEAT WIN 4-1') + ''.join(C(480+i*240, 420, 90, BUL if i == 0 else '#15161c', W, 9) + T(480+i*240, 455, 84, 'CHI' if i == 0 else 'MIA', W, mw=150) for i in range(5)) + T(960, 740, 200, 'NEXT YEAR?', Y), '#3d0a1c', '#0c0206'), 'out'),
 # --- 7: düşüş
 ("That December, the Bulls hand him a new deal. 94 MILLION dollars. Five more years.", wide(contract(620, 190, 680, 580, 'BULLS', BUL) + T(620, 590, 240, '$94M', INK, mw=580) + cash(1330, 330, 1.35, -5) + cash(1330, 490, 1.35, 4) + cash(1330, 650, 1.35, -3), *B, 'diag'), 'in'),
 ("But his body is sending WARNINGS. Toe. Back. Groin. Ankle. Foot.", wide(H('THE WARNING SIGNS') + man(960, 600, .8, BUL, BUL, SK2, *STAND) + ''.join(C(x, y, 24, RED, W, 7) + L([(x, y), (lx, ly)], W, 6, .7) + pill(lx+(180 if lx > 960 else -180), ly-55, 340, t, RED, W) for x, y, lx, ly, t in ((1015, 812, 1260, 800, 'TOE'), (960, 490, 660, 380, 'BACK'), (945, 620, 660, 580, 'GROIN'), (995, 770, 1260, 600, 'ANKLE'), (925, 808, 660, 780, 'FOOT'))), DK, DK2, 'diag'), 'in'),
 ("He misses 27 of 66 games. And Chicago STILL finish first in the East.", wide(H('2011-12 REGULAR SEASON') + squares(66, set(range(39)), 260, 310, 11, 58, 12, GRN, RED) + T(1400, 560, 330, '27', RED) + T(1400, 680, 110, 'GAMES MISSED', W, mw=600), *B), 'out'),
 ("April 28th, 2012. Game one, against Philadelphia. He's one rebound and one assist from a TRIPLE-DOUBLE.", wide(H('ROSE, APRIL 28, 2012') + card(440, 300, 480, 460, 'POINTS', '23', Y) + card(960, 300, 480, 460, 'REBOUNDS', '9', W) + card(1480, 300, 480, 460, 'ASSISTS', '9', W), *B, 'arena'), 'in'),
 ("The lead is twelve. There's barely a minute on the CLOCK.", wide(H('BULLS LEAD 99-87') + clock(960, 530, 290, .0225, RED), *B), 'out'),
 ("He goes up. He comes DOWN. And he grabs his left knee.", wide(T(1290, 430, 200, 'LEFT', W, mw=700) + T(1290, 640, 200, 'KNEE', RED, mw=700) + down(600, 745, .95), '#4a0a14', '#0a0103', 'court'), 'in'),
 ("The building goes SILENT.", wide(''.join(C(120+i*84, 560+(i % 2)*36+(j*120), 50, ['#151a2c', '#1b2138'][(i+j) % 2]) + R(66+i*84, 606+(i % 2)*36+(j*120), 108, 120, ['#151a2c', '#1b2138'][(i+j) % 2], 40) for j in range(3) for i in range(21)) + T(960, 380, 230, '. . .', '#8893ab'), '#0e1222', '#030409', 'none'), 'out'),
 ("Torn A.C.L. His season is OVER.", wide(knee(560, 440, 1.0) + T(1260, 460, 280, 'TORN ACL', RED, mw=900) + T(1260, 640, 130, 'APRIL 28, 2012', W, mw=800), '#4a0a14', '#0a0103', 'rays'), 'in'),
 ("Without him, the number one seed is out in six games. They lose the last one by a single POINT.", wide(H('GAME SIX') + board(310, 'BULLS', '78', BUL, 'SIXERS', '79', '#1d58b5', 'FINAL'), *B, 'arena'), 'out'),
 ("He misses the whole next season too. But that's when it gets UGLY.", wide(H('2012-13') + bench(560, 620, 800) + T(960, 820, 120, 'GAMES PLAYED: 0', RED) + G(vest(BUL, W, 'ROSE', '1'), 960, 330, .44), DK, DK2, 'diag'), 'in'),
 ("In March, he's cleared to PLAY. But he says he isn't ready. And he sits.", wide(H('MARCH 2013') + R(360, 290, 560, 480, W, 20, INK, 10) + R(540, 260, 200, 70, '#8893ab', 14, INK, 7) + T(640, 440, 120, 'CLEARED', GRN) + L([(520, 600), (610, 690), (780, 510)], GRN, 44) + T(1330, 480, 170, 'BUT NOT', W, mw=700) + T(1330, 660, 170, 'READY', RED, mw=700), '#33507a', '#0b1526', 'diag'), 'out'),
 ("Callers flood the radio stations. Fans who adored him now question his TOUGHNESS.", wide(H('CHICAGO SPORTS RADIO') + bub(200, 290, 680, 200, W) + T(540, 425, 100, "WHY ISN'T HE PLAYING?", INK, mw=600) + bub(1040, 290, 680, 200, RED, -1) + T(1380, 425, 100, 'IS HE TOUGH ENOUGH?', W, mw=600) + R(900, 560, 120, 200, '#8893ab', 60, INK, 9) + ''.join(L([(915, 600+i*36), (1005, 600+i*36)], INK, 7) for i in range(4)) + L([(960, 760), (960, 840)], '#8893ab', 20) + R(880, 830, 160, 24, '#8893ab', 10), '#5a1530', '#17060d', 'rays'), 'in'),
 ("He finally returns that October. Ten games into the season, in PORTLAND, the other knee goes.", wide(H('NOVEMBER 22, 2013') + ''.join(R(200+i*152, 320, 136, 150, GRN if i < 9 else RED, 18, INK, 7) + T(268+i*152, 430, 110, str(i+1), INK if i < 9 else W) for i in range(10)) + knee(1100, 650, .5) + T(620, 720, 170, 'RIGHT KNEE', RED, mw=760), '#4a0a14', '#0a0103', 'diag'), 'in'),
 ("Torn meniscus. Season over. AGAIN.", wide(ad('SEASON OVER.', 'AGAIN.', RED), '#4a0a14', '#0a0103'), 'out'),
 ("February 2015. The same right knee needs ANOTHER surgery.", wide(H('THE KNEES') + ''.join(R(230, 290+i*170, 1460, 146, c, 24, INK, 7) + T(290, 290+i*170+106, 104, a, W, 'start', 460) + T(1630, 290+i*170+106, 104, b, W, 'end', 860) for i, (a, b, c) in enumerate((('APR 2012', 'LEFT KNEE: ACL', '#7d1022'), ('NOV 2013', 'RIGHT KNEE: MENISCUS', '#9c1630'), ('FEB 2015', 'RIGHT KNEE: MENISCUS', RED)))), '#4a0a14', '#0a0103', 'diag'), 'in'),
 # --- 8: son parıltı
 ("This time, he's back for the playoffs. May 2015. Cleveland in town. Tied at 96. THREE seconds left.", wide(H('GAME THREE, MAY 8, 2015') + board(310, 'BULLS', '96', BUL, 'CAVS', '96', CL, '0:03'), *B, 'arena'), 'out'),
 ("Rose, way outside. Hand in his face. Off the GLASS.", wide(L([(560, 250), (880, 130), (1250, 170), (1560, 270)], Y, 14, .9, '4 34') + shoot(480, 610, .82) + man(740, 610, .82, CL, CL, SK2, [((-120, -270), (-130, -400)), ((120, -270), (140, -390))], STAND[1]) + bball(1250, 170, 52) + hoop(1640, 380, .95), *B, 'court'), 'in'),
 ("GOOD! Chicago win. And for one night, they have him back.", wide(T(960, 420, 360, 'GOOD!', Y) + up(520, 680, .5) + up(1400, 680, .5) + pill(960, 520, 640, 'BULLS 99, CAVS 96', W), *B, 'arena'), 'out'),
 ("Three years after the knee. Three years of doubt. ONE shot.", wide(H('THREE YEARS LATER') + ''.join(C(480+i*320, 500, 110, c, W, 9) + T(480+i*320, 535, 96, t, k, mw=190) for i, (t, c, k) in enumerate((('2012', RED, W), ('2013', RED, W), ('2014', '#5a6684', W), ('2015', GRN, INK)))) + L([(595, 500), (685, 500)], W, 12) + L([(915, 500), (1005, 500)], W, 12) + L([(1235, 500), (1325, 500)], W, 12), *B), 'in'),
 ("It doesn't last. Two days later, LeBron hits a buzzer beater of his OWN. Cleveland take the series.", wide(H('CAVALIERS WIN 4-2') + G(vest(CL, Y, 'JAMES', '23'), 560, 270, .82) + hoop(1480, 400, 1.0) + bball(1395, 350, 56), CL, CL2, 'court'), 'in'),
 ("A year after that, the Bulls TRADE him. To the New York Knicks.", wide(H('JUNE 2016') + C(480, 520, 190, BUL, W, 12) + T(480, 555, 110, 'CHICAGO', W, mw=320) + arrow(720, 1190, 520, Y, 34) + C(1440, 520, 190, NY, OR, 12) + T(1440, 555, 110, 'NEW YORK', W, mw=320), NY, NY2, 'diag'), 'right'),
 ("The hometown hero is GONE.", wide(G(vest('#3a4058', '#5a6684', 'ROSE', '1'), 960, 190, .62) + T(960, 740, 170, 'GONE', Y), NI, NI2, 'city'), 'out'),
 # --- 9: dip
 ("New York. Another torn MENISCUS. Another season cut short.", wide(H('APRIL 2017') + G(vest(NY, OR, 'NEW YORK', '25'), 560, 270, .82) + knee(1310, 480, .85), NY, NY2, 'rays'), 'in'),
 ("Cleveland. A bad ankle. And in November 2017, he leaves the team to decide if he even wants to KEEP playing.", wide(H('NOVEMBER 2017') + R(1180, 260, 340, 560, '#050810', 10, W, 14) + T(1350, 380, 90, 'EXIT', GRN) + man(700, 590, .82, '#2c3654', '#1b2236', SK2, [((-110, -120), (-130, -10)), ((115, -110), (130, 0))], [((-60, 125), (-110, 245)), ((70, 115), (120, 240))]) + arrow(890, 1150, 560, Y, 22), CL, CL2, 'court'), 'out'),
 ("A source tells ESPN that he's TIRED of being hurt.", wide(T(960, 420, 210, 'TIRED OF', W) + T(960, 650, 210, 'BEING HURT', RED) + T(960, 780, 84, 'SOURCE TO ESPN', '#8893ab'), '#12141c', '#040508', 'none'), 'in'),
 ("February 2018. He's traded to UTAH. Two days later, Utah cut him.", wide(H('FEBRUARY 2018') + cal(560, 530, .95, 'TRADED', '8', UT) + arrow(840, 1080, 530, Y, 28) + cal(1360, 530, .95, 'CUT', '10', RED), UT, UT2, 'diag'), 'in'),
 ("Seven years after winning MVP, Derrick Rose has NO team.", wide(T(1240, 420, 190, 'MVP 2011', Y, mw=900) + T(1240, 640, 190, 'NO TEAM 2018', RED, mw=900) + bench(170, 690, 620) + man(470, 690, .78, '#3a4058', '#2c3654', SK2, *SIT), '#12141c', '#040508', 'none'), 'out'),
 # --- 10: 50
 ("One coach still believes. Tom THIBODEAU. He coached Rose in Chicago. Now he's in Minnesota, and in March, they SIGN him.", wide(H('MARCH 2018') + R(820, 260, 280, 540, INK, 44, W, 12) + R(850, 310, 220, 420, '#16436e', 14) + T(960, 440, 70, 'CALLING', W, mw=190) + T(960, 540, 96, 'THIBS', Y, mw=190) + C(960, 650, 48, GRN) + ''.join(P(f'M{960+d*(220+i*70)} {430-i*40} q{d*50} {100+i*40} 0 {200+i*80}', 'none', Y, 16) for d in (-1, 1) for i in range(3)), MN, MN2, 'rays'), 'in'),
 ("Halloween, 2018. Utah are in town. The same team that CUT him.", wide(H('OCTOBER 31, 2018') + P('M960 330 C1230 270 1330 420 1300 560 C1280 740 1120 800 960 780 C800 800 640 740 620 560 C590 420 690 270 960 330z', OR, INK, 12) + R(935, 250, 50, 90, '#3f7d2c', 10, INK, 8) + P('M770 500 L850 430 L890 530z M1150 500 L1070 430 L1030 530z', INK) + P('M740 600 Q960 740 1180 600 L1120 680 L1070 650 L1010 710 L960 680 L910 710 L850 650 L800 680z', INK), '#3a1a52', '#0d0516', 'none'), 'out'),
 ("Minnesota are missing three guards, including Jimmy BUTLER. So the ball goes to Rose.", wide(H('OUT TONIGHT') + ''.join(G(vest('#3a4058', '#5a6684', n, 'OUT'), x, 290, .58) for n, x in (('BUTLER', 340), ('TEAGUE', 680), ('JONES', 1020))) + arrow(1200, 1320, 500, Y, 22) + G(vest(MN, ML, 'ROSE', '25'), 1540, 250, .76), MN, MN2, 'court'), 'in'),
 ("TWENTY. Thirty. Forty.", wide(''.join(R(330+i*450, 660-i*170, 360, 180+i*170, c, 16, INK, 8) + T(510+i*450, 640-i*170, 190, t, c) for i, (t, c) in enumerate((('20', '#8fb4ff'), ('30', ML), ('40', Y)))), MN, MN2, 'rays'), 'in'),
 ("He hits 44, his career high from the MVP year. And he keeps GOING.", wide(H('OLD CAREER HIGH') + T(960, 700, 500, '44', W) + T(960, 810, 100, 'MAY 2011. TIED.', '#8fb4ff'), MN, MN2, 'diag'), 'in'),
 ("FIFTY points. More than he ever scored as the best player in the world.", wide(T(960, 700, 760, '50', Y, mw=1500) + T(960, 820, 110, 'OCTOBER 31, 2018'), MN, MN2), 'in'),
 ("Minnesota lead by three. Utah have the last shot. And Rose BLOCKS it.", wide(T(420, 340, 190, 'BLOCKED', Y, mw=560) + pill(420, 420, 520, '128 - 125', W) + man(1330, 590, .85, UT, UT, SK, [((-90, -290), (-20, -410)), ((110, -290), (50, -410))], STAND[1]) + man(980, 540, .88, '#aeb8cc', MN, SK2, [((-130, -150), (-180, -60)), ((120, -290), (200, -420))], [((-90, 100), (-180, 190)), ((80, 90), (60, 230))], lean=6) + bball(1235, 190, 50) + ''.join(L([(1235+75*math.cos(a), 190+75*math.sin(a)), (1235+115*math.cos(a), 190+115*math.sin(a))], W, 11) for a in (-2.6, -1.9, -1.2, -.5)), MN, MN2, 'court'), 'out'),
 ("The buzzer sounds. His teammates swarm him. And Derrick Rose breaks down in TEARS.", wide(''.join(up(x, 640, .62, '#aeb8cc', sk) for x, sk in ((330, SK), (600, SK2), (1320, SK2), (1590, SK))) + man(960, 590, .9, '#dfe5f0', MN, SK2, [((-130, -190), (-50, -310)), ((130, -190), (50, -310))], STAND[1]), MN, MN2, 'arena'), 'in'),
 ("I worked my BUTT off, bro, he says. His coach calls it courage, humility, and character.", wide(T(960, 420, 190, '"I WORKED MY', W, mw=1400) + T(960, 620, 190, 'BUTT OFF, BRO."', Y, mw=1400) + T(960, 760, 90, 'DERRICK ROSE, AFTER SCORING 50', '#8fb4ff'), MN, MN2, 'diag'), 'out'),
 # --- 11: kapanış
 ("He never became the MVP again. He became something else. A PRO. Detroit. New York, again. Memphis.", wide(H('THE SECOND CAREER') + ''.join(G(vest(c, t, n, '#'+m if 0 else m), x, 290, .68) for n, m, c, t, x in (('DETROIT', '25', '#1d3f9c', RED, 430), ('NEW YORK', '4', NY, OR, 960), ('MEMPHIS', '23', '#3c5687', '#c9dcff', 1490))), NI, NI2, 'court'), 'in'),
 ("In 2021, he finished THIRD in the vote for the league's best bench player.", wide(H('SIXTH MAN OF THE YEAR VOTE, 2021') + ''.join(R(x, 780-h, 380, h, c, 12, INK, 8) + T(x+190, 780-h/2+60, 180, n, k) for x, h, c, n, k in ((770, 440, '#8893ab', '1', INK), (370, 320, '#5a6684', '2', W), (1170, 260, Y, '3', INK))) + T(1360, 490, 110, 'ROSE', Y), NY, NY2, 'rays'), 'out'),
 ("September 2024. He says goodbye with a full-page LETTER, printed in every city he played for.", wide(H('SEPTEMBER 26, 2024') + ''.join(G(letter(0, 0, 420, 500, t), x, 290, 1, r) for t, x, r in (('CHICAGO', 380, -4), ('NEW YORK', 770, 2), ('CLEVELAND', 1160, -2), ('MEMPHIS', 1550, 4))), DK, DK2, 'diag'), 'in'),
 ("And in January 2026, Chicago hangs his number ONE from the rafters.", wide(rafter() + banner(960, 'ROSE', '1', 310, 1.15, True), *B, 'rays'), 'out'),
 ("Sloan. Love. Jordan. Pippen. And ROSE. Five players, in the whole history of the Bulls.", wide(rafter() + banner(330, 'SLOAN', '4') + banner(645, 'LOVE', '10') + banner(960, 'JORDAN', '23') + banner(1275, 'PIPPEN', '33') + banner(1590, 'ROSE', '1', hot=True), *B, 'rays'), 'in'),
 ("Which leaves one last VOTE. Right now, his name is on the Hall of Fame ballot for 2027.", wide(H('HALL OF FAME, CLASS OF 2027') + R(620, 480, 680, 320, '#2c3654', 16, W, 10) + R(780, 470, 360, 26, INK, 10) + R(800, 270, 320, 210, W, 8, INK, 8) + T(960, 400, 120, 'ROSE', BUL), DK, DK2), 'out'),
 ("Every eligible MVP before him got IN. But none of them lost their prime at 23.", wide(H('ELIGIBLE MVPS') + C(600, 500, 190, GRN, W, 12) + L([(515, 505), (580, 575), (695, 425)], W, 46) + T(600, 800, 120, 'ALL IN', GRN) + C(1320, 500, 190, Y, W, 12) + T(1320, 590, 260, '?', INK) + T(1320, 800, 120, 'ROSE', Y), DK, DK2, 'diag'), 'in'),
 ("So you decide. Is Derrick Rose a HALL of Famer? Yes, or no?", wide(T(960, 300, 190, 'HALL OF FAMER?', Y, mw=1500) + G(vest(BUL, W, 'ROSE', '1'), 960, 340, .68) + R(260, 480, 420, 190, GRN, 50, W, 9) + T(470, 622, 160, 'YES', INK) + R(1240, 480, 420, 190, RED, 50, W, 9) + T(1450, 622, 160, 'NO', W), *B), 'in'),
]
# 'out' hareketi sahneyi %25 yakından başlatır: içerik kenardan kesilmesin diye bu sahnelerde çizim küçültülür
Q = [(v, s.replace('<g id="k">', '<g id="k" transform="translate(106 72) scale(.89)">') if m == 'out' else s, m) for v, s, m in Q]
_v = vest(BUL, W, 'ROSE', '1')
THUMB = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720"><defs><radialGradient id="g" cx=".74" cy=".48" r=".8"><stop offset="0" stop-color="#3c4c86"/><stop offset=".55" stop-color="#121931"/><stop offset="1" stop-color="#05070f"/></radialGradient>'
         '<clipPath id="a"><path d="M-400 -100 H40 L-30 130 L70 250 L-50 400 L40 520 L-20 760 H-400z"/></clipPath><clipPath id="c"><path d="M400 -100 H40 L-30 130 L70 250 L-50 400 L40 520 L-20 760 H400z"/></clipPath></defs><rect width="1280" height="720" fill="url(#g)"/>'
         + ''.join(P(f'M960 350 L{960+1600*math.cos(a/12*math.tau):.0f} {350+1600*math.sin(a/12*math.tau):.0f} L{960+1600*math.cos((a+.5)/12*math.tau):.0f} {350+1600*math.sin((a+.5)/12*math.tau):.0f}z', W, o=.05) for a in range(12))
         + f'<g transform="translate(958 70) rotate(4) scale(.86)"><g clip-path="url(#a)">{_v}</g></g><g transform="translate(1012 82) rotate(-5) scale(.86)"><g clip-path="url(#c)">{_v}</g></g>'
         + T(60, 250, 230, 'MVP AT 22', Y, 'start', 640, INK) + T(60, 470, 230, 'BROKEN', W, 'start', 640, INK) + R(56, 520, 470, 130, RED, 20, INK, 9) + T(291, 626, 125, 'AT 23', W, mw=410) + '</svg>')
if __name__ == '__main__':
    out = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 1; os.makedirs(out, exist_ok=True)
    sz = -(-len(Q)//n)
    for p in range(n):
        json.dump({'format': 'long', 'style': 'clean', 'accent': '#ffd23f', 'voice': 'am_michael', 'speed': 1.0,
                   'scenes': [{'svg': s, 'vo': v, 'move': m} for v, s, m in Q[p*sz:(p+1)*sz]]}, open(f'{out}/long_p{p}.json', 'w'), ensure_ascii=False)
    for i, (v, s, m) in enumerate(Q): open(f'{out}/long_{i:02d}.svg', 'w').write(s)
    open(f'{out}/thumb.svg', 'w').write(THUMB)
    print(len(Q), 'scenes', sum(len(v.split()) for v, _, _ in Q), 'words')
