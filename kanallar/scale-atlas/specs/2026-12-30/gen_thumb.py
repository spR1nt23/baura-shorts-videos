#!/usr/bin/env python3
"""1280x720 cover: bus, dump truck, Bagger 293 at one scale."""
import os, subprocess
from machines import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../scale-atlas/2026-12-30/long_thumb.png')
def t(x, y, s, txt, f=W, a='start', sw=14): return f'<text x="{x}" y="{y}" font-family="Bebas Neue" font-size="{s}" fill="{f}" text-anchor="{a}" stroke="#04142e" stroke-width="{sw}" paint-order="stroke" stroke-linejoin="round">{txt}</text>'
p = 4.55; G = 640
put = lambda s, x, q=p: f'<g transform="translate({x} {G}) scale({q})">{s}</g>'
b = put(bagger(), 225)+put(bus(), 70)+put(belaz(), 118)
b += f'<path d="M89 {G-120}V{G-34}M89 {G-26}l-16 -26M89 {G-26}l16 -26" stroke="{Y}" stroke-width="10" fill="none" stroke-linecap="round"/>'+t(40, G-135, 62, 'A BUS', Y)
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720"><defs><radialGradient id="g" cx=".6" cy=".5" r=".8"><stop offset="0" stop-color="#2470bd"/><stop offset="1" stop-color="#0b2545"/></radialGradient></defs><rect width="1280" height="720" fill="url(#g)"/>'
       f'<rect y="{G}" width="1280" height="80" fill="#04142e"/><path d="M0 {G}H1280" stroke="{A}" stroke-width="6"/>'+''.join(f'<path d="M{40+i*p*10:.0f} {G+22}v{26 if i%5==0 else 13}" stroke="{A}" stroke-width="4"/>' for i in range(27))+f'<path d="M40 {G+22}H1240" stroke="{A}" stroke-width="4"/>'
       + b+t(40, 150, 150, 'THIS THING')+t(40, 290, 150, 'DRIVES?!', Y)+'</svg>')
open('/tmp/claude-0/-home-user/c7ac9dc6-6fc3-5948-adc6-dadb7ab760e4/scratchpad/scaleatlas/th.svg', 'w').write(svg)
subprocess.run(['rsvg-convert', '-w', '1280', '-h', '720', '/tmp/claude-0/-home-user/c7ac9dc6-6fc3-5948-adc6-dadb7ab760e4/scratchpad/scaleatlas/th.svg', '-o', OUT], check=True)
