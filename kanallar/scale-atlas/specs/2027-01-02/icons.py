"""Side-view icons. Unit length 1 (x -.5...5, nose right), y up is negative. Used enlarged: only ALTITUDES are to scale in the long video."""
import math, random
W, A, Y, NV = '#eef4ed', '#8dc7f7', '#ffd166', '#0b2545'
def P(d, f, x=''): return f'<path d="{d}" fill="{f}" {x}/>'
def L(d, c=W, w=.02, x=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def C(x, y, r, f, e=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
def E(x, y, a, b, f, e=''): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" {e}/>'
def R(x, y, w, h, f, rx=0, e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {e}/>'
def at(s, x, y, k, rot=0, op=1, flip=False): return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot}) scale({-k if flip else k:.3f} {k:.3f})" opacity="{op}">{s}</g>'

def jet():
    win = ''.join(R(-.3+i*.033, -.022, .014, .018, '#16304f', .004) for i in range(20))
    return P('M-.36 -.045L-.47 -.2H-.41L-.27 -.05Z', '#3d7fc0')+P('M-.5 -.035Q-.42 -.055 -.3 -.058H.36Q.47 -.05 .5 -.005Q.48 .035 .38 .045H-.25Q-.4 .03 -.5 -.035Z', W)+P('M-.3 .02H.4Q.47 .02 .498 0Q.48 .035 .38 .045H-.25Z', '#b9c9da')+win+P('M.42 -.035L.455 -.03L.475 -.012H.43Z', '#16304f')+P('M.1 .02L-.14 .13H-.2L-.06 .015Z', '#7d93ab')+R(-.06, .055, .13, .05, '#3d7fc0', .024)+P('M-.38 -.02L-.49 .02H-.45L-.33 -.005Z', '#7d93ab')
def vulture():
    c, d, l = '#6b4a33', '#4a3222', '#d9b98e'
    fe = ''.join(P(f'M{-.12-.04*i:.3f} {-.25-.025*i:.3f}L{-.34-.045*i:.3f} {-.47+.05*i:.3f}L{-.2-.05*i:.3f} {-.2+.0*i:.3f}Z', d) for i in range(5))
    return fe+P('M.1 -.04Q-.02 -.28 -.3 -.34Q-.36 -.2 -.2 -.08Q-.1 .02 .05 .05Z', c)+P('M-.18 0Q-.34 0 -.45 .07L-.42 .1Q-.28 .1 -.15 .08Z', d)+E(0, .02, .22, .085, c)+''.join(E(-.12+i*.06, .03+(i%2)*.02, .022, .012, l) for i in range(6))+L('M.18 -.0Q.28 .03 .32 -.03', l, .055)+E(.18, -.01, .05, .05, W)+E(.345, -.045, .042, .033, l)+P('M.375 -.065Q.43 -.06 .425 -.01Q.4 -.03 .37 -.028Z', '#3a3f47')+C(.35, -.053, .008, '#111')+P('M.08 -.02Q.12 -.3 .0 -.44Q-.08 -.3 -.07 -.02Z', '#7d5a3e')+L('M-.05 .09L-.14 .12M0 .1L-.08 .14', l, .014)
def heli():
    tr = L('M-.42 -.02L-.02 .04M-.42 -.02L-.02 -.06M-.34 -.03L-.27 .01L-.2 -.05L-.13 .03L-.06 -.055', '#c9d3de', .012)
    return tr+P('M-.04 .1Q-.05 -.1 .08 -.11H.18Q.34 -.1 .36 .05Q.35 .12 .26 .13H0Z', '#d8433b')+P('M.15 -.085Q.32 -.08 .34 .04Q.33 .09 .25 .095H.15Z', '#bfe1f7')+L('M.15 -.1V.12', '#8e2823', .012)+R(-.07, -.14, .17, .06, '#8a97a6', .02)+L('M.02 -.14V-.19M-.46 -.19H.5', W, .014)+L('M-.44 -.1L-.4 .07', W, .016)+L('M0 .13L-.02 .19M.24 .13L.26 .19M-.1 .19H.34Q.38 .19 .4 .16', '#c9d3de', .014)
def concorde():
    return P('M-.5 -.0L-.4 -.012L-.34 -.12H-.27L-.17 -.03Z', W)+P('M-.5 .0L-.3 -.032H.25Q.4 -.03 .5 .012Q.38 .025 .25 .025H-.3Z', W)+P('M.22 .012Q0 .02 -.32 .045H-.36L-.32 .01Z', '#9fb2c6')+R(-.3, .04, .17, .03, '#7d93ab', .008)+''.join(R(-.2+i*.028, -.018, .01, .01, '#16304f', .003) for i in range(16))+P('M.27 -.025L.33 -.02L.35 -.008H.28Z', '#16304f')+L('M-.34 -.1L-.28 -.05', '#d8433b', .016)
def sr71():
    b, h = '#46566f', '#a9c6e6'
    return P('M-.5 .012L-.44 -.02H-.1L.1 -.045Q.28 -.045 .5 .01Q.3 .025 .1 .025H-.44Z', b, f'stroke="{h}" stroke-width=".006"')+P('M-.34 -.02L-.35 -.13H-.27L-.17 -.025Z', b, f'stroke="{h}" stroke-width=".006"')+P('M-.42 .0H-.06L.02 .012L-.06 .03H-.42Z', '#5d6f8a', f'stroke="{h}" stroke-width=".006"')+P('M.2 -.04L.28 -.036L.31 -.022H.21Z', A)
def mig():
    g = '#9aa7b5'
    return P('M-.44 -.05L-.46 -.24H-.36L-.17 -.06Z', '#7f8d9c')+P('M-.47 .0L-.44 -.06H.1L.2 -.085Q.3 -.085 .5 .0Q.35 .02 .12 .02L.05 .055H-.42Z', g)+P('M.17 -.07L.24 -.082Q.3 -.075 .34 -.05L.18 -.045Z', '#16304f')+P('M.1 -.055L.05 .055H-.1L.0 -.05Z', '#6f7d8c')+P('M0 -.01L-.28 .03H-.38L-.2 -.015Z', '#c3cdd8')+P('M-.3 .0L-.47 .035H-.5L-.44 -.01Z', '#c3cdd8')+R(-.42, -.045, .1, .05, '#d8433b', .01)
def paper():
    return P('M.5 .02L-.5 -.22L-.28 .0Z', '#ffffff')+P('M.5 .02L-.28 .0L-.34 .2Z', '#c5d3e0')+P('M.5 .02L-.28 0L-.42 .09Z', '#e6edf3')+L('M.5 .02L-.28 0', '#8ea3b8', .008)
def diver():
    w, s = '#e9eef2', '#b6c2ce'
    return L('M-.08 .0L-.27 -.05L-.38 -.2M-.08 .05L-.28 .07L-.42 -.06', w, .085)+L('M.17 0L.28 .16L.42 .15M.12 .02L.14 .19L.27 .25', s, .07)+L('M-.1 .02L.18 0', w, .17)+R(-.12, -.14, .22, .1, '#d8433b', .03)+C(.3, -.02, .095, w)+P('M.29 -.07Q.4 -.06 .395 .02Q.37 .06 .3 .055Z', '#e0a63a')
def balloon():  # top at 0, hangs down 1
    return P('M0 0Q.3 .01 .29 .27Q.25 .5 .02 .74H-.02Q-.25 .5 -.29 .27Q-.3 .01 0 0Z', '#dcecf7', 'opacity=".9"')+''.join(L(f'M0 0Q{x} .1 {x*.95} .3Q{x*.7} .55 0 .74', '#9dbdd6', .005) for x in (-.18, -.07, .07, .18))+L('M0 .74V.93', W, .006)+R(-.03, .93, .06, .05, Y, .01)
def meteor():
    return P('M.5 0Q.46 .035 .4 .03L-.5 0L.4 -.03Q.46 -.035 .5 0Z', '#ffb347', 'opacity=".55"')+P('M.5 0Q.47 .02 .42 .016L-.2 0L.42 -.016Q.47 -.02 .5 0Z', '#fff3c4')+C(.475, 0, .016, '#fff')
def x15():
    b = '#46566f'; h = f'stroke="#a9c6e6" stroke-width=".006"'
    return P('M-.42 -.03L-.44 -.19H-.33L-.24 -.04Z', b, h)+P('M-.42 .04L-.42 .14H-.35L-.27 .04Z', b, h)+P('M-.46 -.045H.22Q.4 -.04 .5 .008Q.4 .04 .22 .045H-.46Z', b, h)+P('M.05 .015L-.16 .03H-.24L-.1 .01Z', '#55657b')+P('M.24 -.04L.3 -.035L.33 -.018H.24Z', A)+P('M-.46 -.03L-.62 0L-.46 .03Z', Y, 'opacity=".8"')
def dragon():
    return P('M.5 0Q.49 -.1 .38 -.13L.02 -.2V.2L.38 .13Q.49 .1 .5 0Z', W)+R(-.38, -.19, .4, .38, '#c6d2de')+R(-.38, -.19, .4, .19, '#1d2a3c')+''.join(L(f'M{-.3+i*.08} -.19V.0', '#4f6d94', .006) for i in range(5))+C(.2, -.03, .035, '#16304f')+C(.3, -.03, .03, '#16304f')+P('M-.38 .19H-.2L-.33 .27H-.38ZM-.38 -.19H-.2L-.33 -.27H-.38Z', '#9fb2c6')+P('M.1 .182L.24 .157V.1L.1 .11Z', '#9fb2c6')
def sat(c='#2f66b0', dish=False):
    pan = lambda x: R(x, -.075, .3, .15, c)+''.join(L(f'M{x+.05*i} -.075V.075', '#9cc4ec', .004) for i in range(7))+L(f'M{x} 0H{x+.3}', '#9cc4ec', .004)
    o = pan(-.5)+pan(.2)+L('M-.2 0H.2', '#c9d3de', .014)+R(-.1, -.11, .2, .22, '#d9a441', .01)+R(-.1, -.11, .2, .05, W, .01)
    return o+(P('M-.13 .15Q0 .26 .13 .15Z', W)+L('M0 .11V.17', W, .012) if dish else ''.join(L(f'M{x} .11V.17', W, .02) for x in (-.06, -.02, .02, .06)))
def orion():
    pan = lambda a: f'<g transform="rotate({a} -.18 0)">'+R(-.2, -.48, .05, .42, '#2f66b0')+''.join(L(f'M-.2 {-.1-.075*i}H-.15', '#9cc4ec', .005) for i in range(5))+'</g>'
    return pan(12)+pan(168)+P('M.34 -.06Q.36 0 .34 .06L.04 .19V-.19Z', '#aab7c5')+R(-.24, -.18, .28, .36, W)+R(-.24, -.18, .05, .36, '#c9a24a')+P('M-.24 -.07L-.33 -.1V.1L-.24 .07Z', '#5c6b7e')+C(.16, -.05, .025, '#16304f')
DEFS = ('<radialGradient id="lm" cx=".38" cy=".34" r=".72"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient>'
  '<radialGradient id="air"><stop offset=".86" stop-color="#8dc7f7" stop-opacity=".7"/><stop offset="1" stop-color="#8dc7f7" stop-opacity="0"/></radialGradient>'
  '<linearGradient id="au" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#4dffa0" stop-opacity=".0"/><stop offset=".08" stop-color="#4dffa0" stop-opacity=".9"/><stop offset=".45" stop-color="#4dffa0" stop-opacity=".35"/><stop offset=".62" stop-color="#ff5a6e" stop-opacity=".45"/><stop offset="1" stop-color="#ff5a6e" stop-opacity="0"/></linearGradient>')
def earth(x, y, r):
    land = P('M-.75 -.55Q-.5 -.85 -.15 -.75Q-.05 -.55 -.28 -.42Q-.3 -.2 -.5 -.15Q-.45 .0 -.32 .02Q-.55 .02 -.66 -.2Q-.85 -.3 -.75 -.55Z', '#4f9e6b')+P('M-.33 .05Q-.05 .05 .02 .3Q-.08 .5 -.18 .82Q-.3 .7 -.3 .45Q-.45 .25 -.33 .05Z', '#4f9e6b')+P('M.45 -.5Q.7 -.6 .95 -.3V.35Q.75 .3 .72 .1Q.45 .1 .42 -.12Q.42 -.3 .55 -.35Z', '#5aa873')+E(0, -1, .4, .12, W)+E(0, 1, .5, .1, W)
    cl = L('M-.8 .15Q-.5 .1 -.2 .2M.1 -.25Q.3 -.32 .5 -.2M-.1 .6Q.2 .52 .5 .62M-.2 -.55Q.1 -.6 .3 -.5', '#fff', .05, 'opacity=".55"')
    return f'<circle cx="{x}" cy="{y}" r="{r*1.13:.1f}" fill="url(#air)"/><clipPath id="ec{int(x)}{int(r)}"><circle r="1"/></clipPath><g transform="translate({x} {y}) scale({r:.3f})"><g clip-path="url(#ec{int(x)}{int(r)})"><circle r="1" fill="#2467b3"/>{land}{cl}</g><circle r="1" fill="url(#lm)"/></g>'
def moon(x, y, r):
    i = f'mc{int(x)}{int(r*10)}'
    return f'<clipPath id="{i}"><circle r="1"/></clipPath><g transform="translate({x} {y}) scale({r:.3f})"><g clip-path="url(#{i})"><circle r="1" fill="#d5dbe3"/>'+E(-.35, -.3, .32, .28, '#a9b3c0')+E(.2, -.35, .25, .2, '#aeb8c4')+E(.45, -.05, .2, .25, '#a9b3c0')+E(-.5, .15, .28, .36, '#b1bac6')+E(-.1, .62, .07, .07, '#f5f8fa')+E(.3, .5, .09, .08, '#bcc5cf')+'</g><circle r="1" fill="url(#lm)"/></g>'
# ---- true-scale things, metres, x from 0, ground y=0
def person(c=W): return f'<g transform="translate(.3 0) scale(.0175)" fill="{c}"><circle cy="-92" r="8"/><path d="M-14 -80Q-14 -83 -10 -83H10Q14 -83 14 -80L17 -45Q17 -42 14 -42Q12 -42 11.5 -45L10 -66V-2Q10 0 7 0H3Q1 0 1 -2V-40H-1V-2Q-1 0 -3 0H-7Q-10 0 -10 -2V-66L-11.5 -45Q-12 -42 -14 -42Q-17 -42 -17 -45Z"/></g>'
def jumper(c=W): return C(.02, -1.58, .15, c)+L('M0 -1.35V-.8', c, .3)+L('M-.08 -1.35L-.38 -1.62L-.42 -1.95M.08 -1.35L.38 -1.62L.42 -1.95', c, .11)+L('M-.06 -.8L-.2 -.45L-.34 -.12M.07 -.8L.24 -.48L.12 -.1', c, .14)
def arched(c=W): return C(-.72, .02, .13, c)+L('M-.5 -.06Q-.15 -.34 .22 -.1', c, .24)+L('M.22 -.1L.5 .05L.52 .42M.22 -.1L.45 -.02L.66 .3', c, .12)+L('M-.5 -.06L-.62 .28M-.45 -.1L-.95 -.3', c, .09)
def giraffe(h=5.5):
    g, d = '#e0a955', '#9a6430'
    sp = ''.join(E(x, y, .13, .16, d) for x, y in ((.7, -2.6), (1.1, -2.9), (1.5, -2.7), (1.0, -2.45), (1.45, -3.1), (1.85, -2.95), (2.05, -3.5), (2.25, -4.0), (2.45, -4.5)))
    return f'<g transform="scale({h/5.5})">'+L('M.6 -2.3L.55 0M.9 -2.2L1.0 0', '#c98f40', .2)+L('M1.75 -2.3L1.72 0M2.0 -2.4L2.08 0', '#c98f40', .2)+P('M.4 -2.2Q.3 -2.9 1 -3Q1.7 -3.3 1.95 -3.9L2.45 -5.1L2.75 -4.95L2.45 -3.6Q2.4 -2.4 2 -2.1Q1 -1.9 .4 -2.2Z', g)+sp+P('M2.4 -5.2Q2.6 -5.35 2.8 -5.25L3.25 -4.85L3.15 -4.7L2.7 -4.8Z', g)+L('M2.5 -5.2V-5.45M2.62 -5.22V-5.47', d, .05)+C(2.72, -5.1, .035, '#111')+L('M.42 -2.7L.2 -1.9', d, .06)+'</g>'
def redwood(h=116.07):
    r = random.Random(4); o = P(f'M-2.6 0L-1.1 -60L-.15 {-h+4}H.15L1.1 -60L2.6 0Z', '#8a4b2f')
    for i in range(46):
        y = 38+(h-40)*i/46; w = (h-y)*.13+1.6; o += P(f'M0 {-y-3.6}L{w*r.uniform(.8,1.1):.1f} {-y+r.uniform(0,1.6):.1f}L0 {-y+.5:.1f}L{-w*r.uniform(.8,1.1):.1f} {-y+r.uniform(0,1.6):.1f}Z', r.choice(['#2f7a4f', '#3b8d5d', '#27693f']))
    return o+P(f'M0 {-h}L2 {-h+5}H-2Z', '#3b8d5d')
def burj():
    st = [(0, 60), (120, 52), (200, 45), (280, 38), (360, 31), (440, 25), (510, 19), (570, 13), (620, 8), (680, 4.5), (740, 2.4)]; o = ''
    for i, (y, w) in enumerate(st):
        y1 = st[i+1][0] if i+1 < len(st) else 800; s = 4*(-1)**i*(w > 10)
        o += R(-w/2+s, -y1, w, y1-y+.5, ['#b8cfe4', '#a5c0d9'][i % 2])+L(f'M{s} {-y}V{-y1}', '#7fa3c4', w*.06)
    return o+L('M0 -800V-828', W, 1.2)
def mountain(h, half, c='#6f8fb5', snow=.66, seed=2):
    r = random.Random(seed); n = 9; lf, rt = [], []
    for i in range(1, n):
        u = i/n; lf.append((-half*(1-u)+r.uniform(-.05, .05)*half, -h*(u**1.25+r.uniform(-.02, .02)))); rt.append((half*(1-u)+r.uniform(-.05, .05)*half, -h*(u**1.25+r.uniform(-.02, .02))))
    f = lambda q: ' '.join(f'{a:.1f} {b:.1f}' for a, b in q)
    i = f'mt{seed}{int(h)}'; d = f'M{-half} 0L{f(lf)} 0 {-h} {f(rt[::-1])} {half} 0Z'
    return f'<clipPath id="{i}"><path d="{d}"/></clipPath>'+P(d, c)+f'<g clip-path="url(#{i})">'+P(f'M0 {-h}L{half*.1} {-h*.7}L{-half*.05} {-h*.45}L{half*.15} 0H{half}V{-h}Z', '#000', 'opacity=".22"')+P(f'M{-half} {-h*1.1}H{half}V{-h*snow}L{half*.2} {-h*(snow-.07)}L{half*.1} {-h*(snow+.04)}L0 {-h*(snow-.1)}L{-half*.1} {-h*(snow+.03)}L{-half*.2} {-h*(snow-.06)}Z', '#fff', 'opacity=".92"')+'</g>'
