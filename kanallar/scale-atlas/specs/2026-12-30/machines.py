"""Machine silhouettes. Every function returns SVG in METRES: x from 0 (left) to its real length, y=0 ground, up is negative."""
import math, random
W, A, Y = '#eef4ed', '#8dc7f7', '#ffd166'
DK, ST, YE, RD = '#1a2433', '#9fb2c6', '#f2b632', '#d8433b'
def P(d, f, x=''): return f'<path d="{d}" fill="{f}" {x}/>'
def L(d, c, w, x=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def R(x, y0, w, h, f, rx=0): return f'<rect x="{x:.3f}" y="{-(y0+h):.3f}" width="{w:.3f}" height="{h:.3f}" rx="{rx}" fill="{f}"/>'  # y0 = height of the bottom edge
def C(x, y, r, f, x_=''): return f'<circle cx="{x:.3f}" cy="{-y:.3f}" r="{r:.3f}" fill="{f}" {x_}/>'
def wheel(x, r, hub='#c9d3de', y=None):
    y = r if y is None else y
    return C(x, y, r, DK, f'stroke="#3b4a60" stroke-width="{r*.1:.3f}" stroke-dasharray="{r*.12:.3f} {r*.12:.3f}"')+C(x, y, r*.86, '#26354a')+C(x, y, r*.5, hub)+C(x, y, r*.18, '#5c6b7e')
def truss(x0, y0, x1, y1, w0, w1, n, c, sw):
    """lattice girder between two points; w = depth at each end; y = height"""
    a = math.atan2(y1-y0, x1-x0); nx, ny = -math.sin(a), math.cos(a); t, b = [], []
    for i in range(n+1):
        u = i/n; x = x0+(x1-x0)*u; y = y0+(y1-y0)*u; w = (w0+(w1-w0)*u)/2
        t.append((x+nx*w, y+ny*w)); b.append((x-nx*w, y-ny*w))
    f = lambda q: ' '.join(f'{p[0]:.2f} {-p[1]:.2f}' for p in q)
    z = [(t if i % 2 else b)[i] for i in range(n+1)]
    return L('M'+f(t)+'M'+f(b)+'M'+f(z)+''.join(f'M{f([t[i], b[i]])}' for i in range(n+1)), c, sw)
def tracks(x, w, h, n=8): return R(x, 0, w, h, DK, h*.48)+''.join(C(x+h/2+(w-h)*i/(n-1), h/2, h*.3, '#5c6b7e') for i in range(n))

def person(): # 1.75 m, centred on x=.35
    s = 1.75/100
    return (f'<g transform="translate(.3 0) scale({s})" fill="{W}"><circle cy="-92" r="8"/><path d="M-14 -80Q-14 -83 -10 -83H10Q14 -83 14 -80L17 -45Q17 -42 14 -42Q12 -42 11.5 -45L10 -66V-2Q10 0 7 0H3Q1 0 1 -2V-40H-1V-2Q-1 0 -3 0H-7Q-10 0 -10 -2V-66L-11.5 -45Q-12 -42 -14 -42Q-17 -42 -17 -45Z"/></g>')
def peel():
    return (P('M.04 -.3Q0 -.75 .12 -1.02Q.2 -1.22 .5 -1.22H.72Q.9 -1.22 1 -1.05L1.12 -.8Q1.36 -.72 1.37 -.45V-.28Q1.3 -.16 1.1 -.16H.16Q.06 -.18 .04 -.3Z', '#5aa9e6')
        + P('M.24 -.78L.3 -1.05Q.33 -1.12 .42 -1.12H.7Q.82 -1.12 .88 -1.02L1 -.78Z', '#16304f')+L('M.6 -1.12V-.2M.24 -.76V-.2M.24 -.2H.98V-.76', '#2f6ea5', .018)
        + C(1.24, .52, .065, '#fff6d0')+R(.52, .6, .1, .025, W)+wheel(.22, .13)+wheel(1.12, .13)+L('M.06 -.95L-.0 -.95', W, .03))
def f150():
    return (P('M.03 -.62L.02 -1.2L.1 -1.27L1.95 -1.27L2 -1.3L2.12 -1.82Q2.16 -1.92 2.4 -1.92H3.5Q3.75 -1.92 3.95 -1.75L4.5 -1.3Q5.5 -1.24 5.75 -1.1Q5.86 -1 5.86 -.7L5.885 -.45L5.7 -.38H.2L.03 -.45Z', '#c23b34')
        + P('M2.2 -1.3L2.3 -1.78H3V-1.3ZM3.08 -1.3V-1.78H3.5Q3.68 -1.77 3.82 -1.64L4.24 -1.3Z', '#16304f')+L('M2.12 -1.28V-.48M3.04 -1.28V-.48M4.12 -1.28V-.6M2 -1.27V-.42', '#8e2823', .03)+R(5.62, .84, .2, .22, '#fff6d0', .03)
        + ''.join(C(x, .4, .5, '#101a28')+wheel(x, .41) for x in (1.2, 4.86)))
def bus():
    win = ''.join(R(1.55+i*1.12, 2.95, .98, .75, '#cfe6f7', .08) for i in range(5))+R(.35, 2.95, 1.0, .75, '#cfe6f7', .08)+''.join(R(1.55+i*1.12, 1.45, .98, .75, '#cfe6f7', .08) for i in range(4))
    return (P('M.05 -.45V-4.1Q.05 -4.38 .4 -4.38H7.6Q8 -4.38 8.05 -4L8.1 -2.4L8.38 -1.7V-.4H1.6V-.35H.05Z', '#c8202b')+R(.12, .5, 1.2, 1.9, '#5b1016')+L('M.25 -.5V-2.4', '#fff', .06)+win
        + P('M6.1 -1.5V-2.25H7.3V-1.5Z', '#cfe6f7')+R(.05, 2.42, 8, .3, '#f3e3c0')+R(7.55, 3, .4, .7, '#cfe6f7')+C(8.22, .85, .1, '#fff6d0')+wheel(2.4, .5)+wheel(7.0, .5))
def abrams():
    g, d = '#a99b6d', '#7f7450'
    return (tracks(.15, 7.3, .95, 9)+P('M.05 -.95L.0 -1.45L.6 -1.55H6.4L7.93 -1.15L7.6 -.75H.2Z', g)+P('M.1 -1.0H7.75L7.5 -.72H.3Z', d)
        + P('M1.1 -1.6L1.2 -2.3L4.7 -2.36L6.0 -2.0L5.7 -1.62Z', g)+R(5.7, 1.82, 4.07, .17, d, .05)+R(7.3, 1.77, .7, .27, g, .08)+R(3.0, 2.34, .9, .1, d)+L('M3.3 -2.4H4.4', DK, .07)+L('M1.5 -2.3V-2.44', d, .05)
        + L('M2.6 -1.62V-2.3M4.4 -1.62V-2.3', d, .04))
def cat(raised=False):
    body = 'M.0 -7.0L.35 -5.3L3.6 -3.3L9.4 -3.9L10.6 -6.5L14.6 -7.1L14.7 -7.55L10 -7.3L4 -7.0Z'
    b = P(body, YE)+L('M2 -6.9L4.2 -3.4M4.2 -7L6 -3.55M6.6 -7.1L7.8 -3.75M8.8 -7.2L9.4 -3.9', '#b98312', .16)
    if raised: b = f'<g transform="translate(3.2 -4.3) rotate(-55) translate(-3.6 3.5)">{P(body, YE)}{L("M2 -6.9L4.2 -3.4M4.2 -7L6 -3.55M6.6 -7.1L7.8 -3.75", "#b98312", .16)}</g>'+L('M7 -2.8L6.8 -9.2', W, .35)
    return (P('M2 -2.2H14.4L15.08 -2.6V-4.4H11.6L11 -3.2H2Z', '#8a6414')+b+P('M10.9 -4.3H15.0V-3H10.9Z', YE)+R(11.3, 4.4, 2.2, 2.1, YE)+R(11.6, 5.1, 1.7, 1.15, '#16304f')+R(14.1, 2.2, .95, 2.2, '#3b4a60')+L('M13.7 -4.4V-5.4H15', W, .08)+L('M14.4 -.9L15 -4.3', W, .12)
        + wheel(4.1, 2.0, YE)+wheel(11.3, 2.0, YE))
def loader():
    return (P('M.2 -2.3L.0 -4.6H5.6V-5.2H6.3V-6.73H9.2L9.6 -5.0L10.6 -3.0L9.6 -2H.6Z', '#e58a2b')+P('M6.6 -5.2V-6.4H8.9L9.2 -5.2Z', '#16304f')+L('M1 -4.2H5M1 -3.7H5M1 -3.2H5', '#9c5613', .12)
        + P('M9.8 -4.6L11 -4.9L15.7 -1.9L16.3 -.5L15.3 -.5L14.8 -1.5L10.4 -3.4Z', '#c97320')+L('M11 -4.7L14.4 -4L16 -2.4', '#9c5613', .3)
        + P('M15.6 -3.3L16.3 -.6L20.16 -.0H16.6Q15.2 -.3 15.1 -1.9Z', ST)+P('M15.6 -3.3L20.16 -0L17 -.35Q15.9 -1.2 15.6 -3.3Z', '#6d7f94')+wheel(3.6, 2.0, '#e58a2b')+wheel(11.47, 2.0, '#e58a2b'))
def belaz():
    return (P('M1.5 -2.4H19.6L20.5 -2.8V-4.8H16.5L15 -3.6H1.5Z', '#8a6414')+P('M.0 -7.7L.5 -5.6L4.6 -3.4L12.8 -4.2L14.6 -7.0L20.2 -7.75L20.3 -8.26L14 -7.95L6 -7.75Z', '#f0c419')
        + L('M3 -7.6L5.4 -3.6M6 -7.7L7.8 -3.8M9 -7.8L10.3 -4M12 -7.9L12.8 -4.3', '#b98312', .2)+P('M15 -4.7H20.4V-3.2H15Z', '#f0c419')+R(15.7, 4.7, 2.8, 2.2, '#f0c419')+R(16.0, 5.5, 2.2, 1.1, '#16304f')+R(19.1, 2.3, 1.4, 2.5, '#3b4a60')+L('M18.6 -4.8V-5.9H20.4', W, .09)+L('M19.7 -.9L20.5 -4.7', W, .14)
        + wheel(5.9, 2.0, '#f0c419')+wheel(14.6, 2.0, '#f0c419'))
def crawler():
    o = R(1.2, 3.8, 37.5, 2.4, ST)+R(3, 6.0, 33.9, .7, '#6d7f94')+''.join(R(4+i*3.2, 4.4, 2, 1.1, '#5c6b7e') for i in range(10))
    o += ''.join(R(x, 5.6, 2.2, 1.6, W) for x in (3.5, 34.2))+R(0, 4.2, 2, 2.2, W)+R(37.9, 4.2, 2, 2.2, W)
    for x in (2.2, 25.1): o += tracks(x, 12.6, 3.0, 8)+P(f'M{x+4} -2.6H{x+8.6}L{x+7.6} -4H{x+5}Z', '#5c6b7e')
    return o
def bigboy():
    o = R(27.3, 1.3, 12.9, 3.2, '#66778f', .3)+R(27.6, 4.3, 10.5, .5, '#33415a')+R(28, 2.3, 9, .7, '#f2d27a')
    o += P('M1.2 -2.0V-4.1Q1.2 -4.5 1.7 -4.5H23V-4.94H26.9V-1.6H1.2Z', '#66778f')+R(23.6, 3.1, 1.6, 1.0, '#cfe6f7')+R(.9, 2.2, .5, 1.9, '#7c8ca0')+P('M.0 -.3L1.3 -1.5H2V-.3Z', '#7c8ca0')
    o += R(3, 4.4, 2.2, .45, '#33415a')+C(9, 4.45, .45, '#33415a')+C(13.5, 4.45, .45, '#33415a')+L('M4 -3.4H22M7 -4.4V-2.1M11 -4.4V-2.1M15.5 -4.4V-2.1M19.5 -4.4V-2.1', '#97a7bc', .12)+R(3.2, 1.2, 2, 1.1, '#7c8ca0')+R(12.6, 1.2, 1.7, 1.1, '#7c8ca0')
    for x in (2.6, 3.9): o += wheel(x, .46)
    for b in (6.4, 15.0):
        for i in range(4): o += wheel(b+i*1.85, .865, '#7c8ca0')
        o += L(f'M{b-1.8} -1.2L{b+3.7} -.8M{b} -.6H{b+5.55}', W, .16)
    for x in (23.4, 25.2): o += wheel(x, .53)
    for i in range(7): o += wheel(28.5+i*1.75, .53)
    return o
def gustav():
    g, d = '#8c9a86', '#5f6b5b'; o = ''
    for x in (0.4, 12, 25.5, 37): o += R(x, 1.3, 9.9, 1.1, d, .2)+''.join(wheel(x+.8+i*1.18, .5) for i in range(8))
    o += P('M3 -2.6H20L22 -4H26L28 -2.6H45L47.3 -3.2V-4.6H42L36 -5.6H12L5 -4.6H0V-3.2Z', g)
    o += P('M9 -5L12 -9.4H27L32 -5Z', d)+R(8.6, 7.4, 7, 3.4, g, .3)+R(15.5, 7.8, 9, 2.6, g, .3)+R(24.3, 8.2, 15, 1.8, g, .1)+R(39, 8.5, 6.2, 1.2, g, .1)+R(10, 10.7, 4, .9, d)
    return o+L('M1 -4.6V-5.7H9M38 -5.4V-6.5H46.6V-4.6', W, .14)
def bertha():
    o = R(1, 0, 98.4, .5, '#5c6b7e')
    o += P('M81 -.0H97.4V-17.5H81Z', '#3f8f6b')+P('M97.4 -.1H98.4Q99.4 -4 99.4 -8.75Q99.4 -13.5 98.4 -17.4H97.4Z', '#d98a2b')+''.join(R(81+i*4, .0, .35, 17.5, '#2b6a4e') for i in range(5))+''.join(R(97.2, 1+i*2.6, 1.5, .9, DK) for i in range(7))
    for i, x in enumerate((60.5, 40.5, 20.5, .5)):
        o += R(x, .5, 19.4, 12.5-(i % 2), '#d5dde6', .4)+''.join(R(x+1.2+j*3.5, 7.8, 2.6, 2.4, '#7c93ad') for j in range(5))+R(x+.8, 1.8, 17.8, 3.6, '#5b86bd')+R(x+.4, 6, 18.6, .5, '#2b6a4e')
    return o+L('M2 -14H81', Y, .5)
def iss():
    m = lambda x, y, w, h, f=W: R(x, y, w, h, f, min(w, h)*.3); o = ''
    for c in (5.8, 20.4, 88.6, 103.2):  # each wing about 35 m x 11.6 m
        for s in (0, 38.2):
            for k in (-5.6, .5): o += R(c+k, s, 5.1, 34.8, '#c9862e')+''.join(R(c+k, s+j*2.9, 5.1, .22, '#7a4a12') for j in range(12))
            o += R(c-.3, s, .6, 34.8, W)
        o += R(c-.5, 32, 1, 9, ST)
    o += truss(0, 36.5, 109, 36.5, 3.6, 3.6, 40, W, .5)+R(0, 35.6, 109, 1.8, '#7c8ca0')
    for x in (33, 71): o += R(x, 19, 5, 15, '#e8edf2')+''.join(R(x, 20+j*2, 5, .2, ST) for j in range(7))
    return o+m(52.4, 10, 4.3, 52)+m(42, 45, 25, 4.3)+m(45, 53, 19, 4.2)+m(48, 22, 13, 3)+R(50.6, 14, .0, .0, W)+R(38, 14, 14, 2.4, '#4a78b0')+R(57, 14, 14, 2.4, '#4a78b0')
def taisun():
    r, d = '#d0473f', '#8e2823'; o = ''
    for x in (0, 124): o += P(f'M{x} 0L{x+2} -118H{x+8}L{x+10} 0H{x+7}L{x+5.6} -40H{x+4.4}L{x+3} 0Z', r)+R(x-.0, 0, 10, 4, DK)
    o += R(-0, 116, 134, 13, r)+''.join(R(4+i*8, 119, 5, 7, d) for i in range(16))+''.join(R(24+i*14, 129, 6, 4, Y) for i in range(7))
    return o
def taisun_load():
    return taisun()+''.join(L(f'M{27+i*14} -116V-52', W, .7) for i in range(7))+P('M16 -52H118L112 -32H22Z', '#4a78b0')+R(20, 50, 94, 3, W)
def muskie():
    o = R(6, 0, 34, 3.4, DK, 1)+R(14, 0, 40, 5, '#5c6b7e', 1.2)+P('M0 -7H50L56 -12V-34H4L0 -28Z', '#dfe6ee')+R(0, 6, 54, 4, '#5b86bd')+''.join(R(5+i*6, 22, 3.4, 4, '#4a78b0') for i in range(8))+R(47, 14, 7, 7, '#16304f')+R(3, 13, 42, 1, '#5b86bd')
    o += truss(55, 12, 148.6, 25, 7, 3, 20, Y, .7)+L('M26 -34L44 -67.8L54 -33M44 -67.8L18 -33', ST, 1.3)
    return o+L('M44 -67.8L147 -26.5M44 -67.8L100 -21', W, .45)+L('M148 -24V-3M56 -10L141 -3', W, .35)+P('M141 -7H149V-1Q145 1 141 -1Z', '#c9862e')
def bagger():
    b, d = '#dfe6ee', '#5b86bd'
    o = tracks(88, 17, 4, 7)+tracks(107, 17, 4, 7)+tracks(126, 14, 4, 6)+P('M92 -4H138L128 -16H100Z', d)+R(104, 16, 22, 5, ST)+P('M100 -21H134L128 -35H104Z', b)+R(106, 24, 20, 5, d)
    o += truss(128, 27, 211, 13, 9, 5, 16, b, .8)                                # wheel boom
    o += truss(102, 30, 48, 44, 8, 8, 9, b, .8)+R(38, 35, 14, 14, '#7c8ca0')       # counterweight
    o += truss(100, 19, 0, 24, 5, 3.4, 20, A, .6)+tracks(22, 14, 3.4, 5)+P('M25 -3.4H33L30 -22H28Z', d)   # discharge bridge
    o += L('M110 -34L117 -96L124 -34M112.4 -55H121.600M113.6 -72H119.8M106 -34L82 -80L98 -34', ST, 1.4)+L('M117 -96L82 -80L46 -48M117 -96L160 -24M117 -96L196 -17M82 -80L60 -42', W, .55)
    cx, cy, r = 214.2, 12.8, 9.0
    o += C(cx, cy, r, 'none', f'stroke="{RD}" stroke-width="2.2"')+L(''.join(f'M{cx} {-cy}L{cx+r*math.cos(k*math.pi/6):.2f} {-cy+r*math.sin(k*math.pi/6):.2f}' for k in range(12)), RD, .6)+C(cx, cy, 2.4, W)
    return o+''.join(f'<rect x="{r-.3}" y="-1.3" width="2.1" height="2.6" fill="{Y}" transform="translate({cx} {-cy}) rotate({k*20})"/>' for k in range(18))
def bigwheel(D=250, legs=True, col=W):
    r = D*.475; cy = D-r-D*.0; o = ''; cx = r
    if legs: o += L(f'M{cx} {-cy:.1f}L{cx-.36*D:.1f} 0M{cx} {-cy:.1f}L{cx+.36*D:.1f} 0', col, D*.028)
    o += L(''.join(f'M{cx} {-cy}L{cx+r*math.cos(k*math.pi/24):.2f} {-cy+r*math.sin(k*math.pi/24):.2f}' for k in range(48)), ST, D*.0014, 'opacity=".6"')
    o += C(cx, cy, r*.97, 'none', f'stroke="{col}" stroke-width="{D*.014}"')+C(cx, cy, r*.9, 'none', f'stroke="{A}" stroke-width="{D*.005}"')+C(cx, cy, D*.028, Y)
    n = 48 if D > 200 else 32
    return o+''.join(C(cx+r*.985*math.cos(k*2*math.pi/n), cy+r*.985*math.sin(k*2*math.pi/n), r*.015, Y) for k in range(n))
def carl():
    b, d = '#3f86d6', '#dfe6ee'; o = R(0, 0, 50, 2.2, '#5c6b7e')+''.join(wheel(2+i*4.6, 1.2) for i in range(11))+''.join(R(1+i*3.4, 3, 3, 9, '#c9862e') for i in range(5))+R(16, 3, 26, 4, b)
    o += truss(41, 6, 70, 158, 9, 7, 26, b, 1.0)+truss(70, 158, 112, 248, 6, 3, 18, b, .8)+truss(38, 6, 14, 112, 6, 4, 18, b, .8)+truss(68, 160, 40, 196, 4, 2.5, 8, b, .7)
    return o+L('M8 -10L14 -112L40 -196L112 -248M14 -112L70 -158', d, .7)+L('M112 -248V-70', d, .6)+R(104, 52, 16, 14, Y)+L('M112 -70L105 -66M112 -70L119 -66', d, .6)
def turbine():
    cx = 134.2; o = P(f'M{cx-6} 0L{cx-3.2} -182H{cx+3.2}L{cx+6} 0Z', W)
    for a in (0, 120, 240): o += f'<g transform="translate({cx} -185) rotate({a})">'+P('M-2.4 0L-4.2 -28L-2 -90L-.5 -155L.8 -155L2.6 -80L2.6 0Z', '#cfe4f5')+R(-1.4, 128, 2.2, 14, RD)+'</g>'
    return o+C(cx, 185, 6, A)
def blade(): return '<g transform="translate(0 -6) rotate(90)">'+P('M-2.4 0L-4.2 -28L-2 -90L-.5 -153L.8 -153L2.6 -80L2.6 0Z', '#cfe4f5')+R(-1.4, 126, 2.2, 14, RD)+'</g>'
def pspirit(lift=False):  # TOP view, bow right, y0 = centre line lifted by 62
    o = P('M4 0H372Q382 -2 382 -14V-22Q382 -32.5 372 -32.5H260V-91.5H372Q382 -91.5 382 -102V-110Q382 -122 372 -124H4Q0 -124 0 -118V-6Q0 0 4 0Z', '#4f7fb5')+L('M8 -5H370M8 -119H370', '#8dc7f7', 1.6)
    o += R(228, 42, 26, 40, W, 3)+C(330, 111, 9, 'none', f'stroke="{Y}" stroke-width="2"')+R(20, 20, 70, 12, '#c9862e')+R(20, 92, 70, 12, '#c9862e')+R(110, 44, 80, 36, '#3a6494', 3)+L('M120 -50H180M120 -62H180M120 -74H180', ST, 1.6)
    o += ''.join(R(264+i*14, 24, 5, 14, Y)+R(264+i*14, 86, 5, 14, Y) for i in range(8))
    return o+(R(272, 36, 88, 52, '#d8433b', 2)+R(280, 42, 30, 40, '#f2b632', 2)+R(316, 42, 36, 18, W, 2)+C(334, 72, 9, W) if lift else '')
def prelude():
    o = P('M0 -8Q0 -40 6 -44H478Q488 -42 488 -34L480 -0H10Z', RD)+R(2, 34, 484, 10, '#f3e3c0'); r = random.Random(3); x = 60
    while x < 400:
        w = r.uniform(18, 30); h = r.uniform(20, 38); o += R(x, 44, w, h, r.choice([ST, '#c9d3de', '#7c8ca0']))+L(f'M{x+w*.3:.0f} {-44-h:.0f}V{-52-h:.0f}M{x} {-44-h*.5:.0f}H{x+w:.0f}', W, 1.4)+(C(x+w*.6, 44+h*.3, 5, W) if r.random() > .5 else ''); x += w+4
    return o+R(8, 44, 34, 34, W)+R(12, 66, 26, 4, '#16304f')+R(12, 56, 26, 4, '#16304f')+truss(425, 44, 425, 118, 14, 9, 9, ST, 1.6)+P('M466 -44L484 -44L482 -110H476Z', '#7c8ca0')+P('M479 -110Q470 -124 480 -136Q489 -122 480 -110Z', Y)
def f60():
    b = '#c9d3de'; o = truss(92, 40, 382, 42, 22, 22, 32, b, 1.7)+truss(382, 46, 502, 68, 20, 6, 14, b, 1.5)+truss(0, 22, 92, 40, 6, 20, 11, b, 1.5)
    o += L('M8 -24L92 -42H382L498 -68', Y, 2.4)+L('M372 -53L388 -80L402 -56M388 -80L490 -70M388 -80L300 -54', W, 1.2)
    for x in (108, 330): o += P(f'M{x} -6L{x+12} -31H{x+22}L{x+34} -6Z', '#5b86bd')+tracks(x-10, 24, 6, 6)+tracks(x+20, 24, 6, 6)
    return o
def eiffel():
    return (f'<g fill="{W}"><path fill-rule="evenodd" d="M-62 0C-40 -40 -24 -90 -17 -120C-9 -170 -5 -230 -4 -300H4C5 -230 9 -170 17 -120C24 -90 40 -40 62 0H38C34 -28 20 -42 0 -42C-20 -42 -34 -28 -38 0ZM-25 -64H25L16 -108H-16ZM-12 -124H12L5 -200H-5Z" transform="translate(62 0)"/><rect x="60.5" y="-330" width="3" height="32"/><rect x="25" y="-62" width="74" height="6"/><rect x="42" y="-121" width="40" height="5"/><rect x="55" y="-282" width="14" height="5"/></g>')
def esb():
    o = ''.join(R(64-w, z0, 2*w, z1-z0+.6, W) for w, z0, z1 in ((64,0,25),(52,25,90),(41,90,260),(34,260,320),(18,320,350),(11,350,381),(3,381,443)))
    return o+''.join(R(64+dx, 30, 4, 270, '#5b86bd') for dx in (-28,-16,-3,11,23))
def liberty():  # 93 m with pedestal
    return (f'<g transform="translate(20 0)">{R(-20,0,40,8,"#b9a88a")}{P("M-14 -8L-9 -47H9L14 -8Z","#d6c6a5")}<g transform="translate(0 -47)" fill="#9fd8c4"><path d="M-6 0L-5 -17Q-6 -26 -3.5 -29L-1.2 -30.5H1.5L4.2 -29Q5.5 -27 5.3 -20L6.5 0Z"/><path d="M-3.6 -28.5L-7 -41.5H-5L-1.2 -30.2Z"/><circle cx=".6" cy="-32.3" r="2.1"/><path d="M-1.6 -33.2L-3.3 -36.2L-.7 -34.5L-.4 -37.5L.8 -34.8L2.2 -37.3L2.3 -34.2L4.6 -35.7L2.9 -33Z"/><path d="M4 -27L8.6 -21.5L7.4 -20L3.6 -23Z"/><path d="M7 -26L9.8 -25L8.3 -18.5L5.500 -19.5Z"/><path d="M-7.2 -42.5Q-7.6 -44.5 -6 -46Q-4.4 -44.5 -4.8 -42.5Z" fill="#ffd166"/></g></g>')
def sls():  # 98 m
    o = R(10, 0, 8.4, 64, '#d9822b')+P('M10 -64H18.4L17 -74H11.4Z', W)+R(11.5, 74, 5.4, 8, W)+P('M11.5 -82H16.900L15 -92H13.4Z', W)+R(13.8, 91, .8, 7, W)
    for x in (5.9, 18.7): o += R(x, 0, 3.7, 50, W)+P(f'M{x} -50H{x+3.7}L{x+1.85} -54.5Z', W)+R(x, 24, 3.7, 1.4, DK)
    return o
