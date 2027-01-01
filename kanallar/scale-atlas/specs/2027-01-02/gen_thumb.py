#!/usr/bin/env python3
"""1280x720 cover: paper plane far above a jet and Everest (heights to one scale)."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from icons import *
OUT = os.path.join(HERE, '../../../../scale-atlas/2027-01-02/long_thumb.jpg'); tmp = sys.argv[1]
def t(x, y, s, txt, f=W, a='start'): return f'<text x="{x}" y="{y}" font-family="Bebas Neue" font-size="{s}" fill="{f}" text-anchor="{a}" stroke="#04142e" stroke-width="16" paint-order="stroke" stroke-linejoin="round">{txt}</text>'
G = 680; p = 500/35043
st = ''.join(C((i*193) % 1280, (i*97) % 330, 2+(i % 2), '#fff', 'opacity=".7"') for i in range(40))
b = at(mountain(8848.86, 13000), 900, G, p)+at(jet(), 1010, G-10668*p-20, 250)+at(paper(), 930, G-35043*p, 470, -6)
b += L(f'M700 {G-40}V290', Y, 12)+L('M670 325L700 288L730 325', Y, 12)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720"><defs>{DEFS}<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050c1c"/><stop offset=".55" stop-color="#114079"/><stop offset="1" stop-color="#3f8fd8"/></linearGradient></defs><rect width="1280" height="720" fill="url(#g)"/>{st}<rect y="{G}" width="1280" height="40" fill="#04142e"/>{b}'+t(50, 220, 190, 'A PAPER')+t(50, 400, 190, 'PLANE?!', Y)+t(50, 530, 96, '22 MILES UP')+'</svg>'
open(tmp+'/th.svg', 'w').write(svg); subprocess.run(['rsvg-convert', '-w', '1280', tmp+'/th.svg', '-o', tmp+'/th.png'], check=True); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp+'/th.png', '-q:v', '2', OUT], check=True)
