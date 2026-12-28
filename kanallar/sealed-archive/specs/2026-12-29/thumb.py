import os, subprocess, sys
from lib import *
s = wallscene('dusk', man=False) + '<ellipse cx="830" cy="1010" rx="420" ry="34" fill="#000" opacity=".4"/>' + seated(640, 1000, 2.5) \
  + slip(1440, 850, 1.5, -5) \
  + B(1880, 300, 'NO NAME.', 330, CREAM, anchor='end', extra='stroke="#120c08" stroke-width="22" paint-order="stroke"') \
  + B(1880, 580, 'ONE CODE.', 300, GOLD, anchor='end', extra='stroke="#120c08" stroke-width="22" paint-order="stroke"') \
  + stamp(310, 200, '1948', 200, -8, RED, True)
open(sys.argv[1]+'.svg', 'w').write(svg(s))
subprocess.run(['rsvg-convert', '-w', '1280', '-h', '720', sys.argv[1]+'.svg', '-o', sys.argv[1]], check=True); os.remove(sys.argv[1]+'.svg')
