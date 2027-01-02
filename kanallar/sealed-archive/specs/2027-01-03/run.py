"""2026-12-29/run.py koşucusu + bugünün telaffuzları. python3 run.py spec.json out.mp4"""
import importlib.util, os, sys
D29 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../2026-12-29'); sys.path.insert(0, D29)
sp = importlib.util.spec_from_file_location('run29', D29 + '/run.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
m.SAY[:0] = [(r'0\.2 PERCENT', 'zero point two percent'), (r'\bTV\b', 'T.V.'), (r'U\.S\. ', 'U.S. ')]
if __name__ == '__main__': m.render.main(sys.argv[1], sys.argv[2])
