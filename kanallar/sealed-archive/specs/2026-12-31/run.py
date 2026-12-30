"""2026-12-29/run.py ile aynı koşucu + bugünün telaffuz düzeltmeleri. Kullanım: MK_ASSETS=<assets> python3 run.py spec.json out.mp4"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../2026-12-29'))
import importlib.util
sp = importlib.util.spec_from_file_location('run29', os.path.join(sys.path[0], 'run.py')); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
m.SAY[:0] = [(r'Bouvet', 'Boovay'), (r'Keane|KEANE', 'Keen')]
m.render.main(sys.argv[1], sys.argv[2])
