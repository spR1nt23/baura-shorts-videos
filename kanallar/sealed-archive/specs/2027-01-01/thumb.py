import os, subprocess, sys
from sea import *
s = sky('storm', 560) + C(700, 420, 640, 'url(#glow)', op=.7) + water('storm', 560) + schooner(690, 800, 1.12, 1, -7) + breakers(3, 780, 1060, 26)
o = 'stroke="#120c08" stroke-width="26" paint-order="stroke"'
s += B(1880, 330, 'NO CREW.', 330, CREAM, anchor='end', extra=o) + B(1860, 940, 'FAKE CLUE.', 300, GOLD, anchor='end', extra=o) + stamp(270, 170, '1921', 190, -8, RED, True)
open(sys.argv[1]+'.svg', 'w').write(svg(s)); subprocess.run(['rsvg-convert', '-w', '1280', '-h', '720', sys.argv[1]+'.svg', '-o', sys.argv[1]], check=True); os.remove(sys.argv[1]+'.svg')
