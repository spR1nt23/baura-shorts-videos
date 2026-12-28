"""Runs macikuri/tools/render.py with pronunciation fixes and sentence-aware captions (render.py itself untouched)."""
import hashlib, os, re, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../macikuri/tools'))
import render, kokoro_onnx
SAY = [(r'Tamam Shud', 'Tamahm Shood'), (r'TAMAM SHUD', 'Tamahm Shood'), (r'Rubaiyat', 'Roobye-aht'), (r'Omar Khayyam', 'Omar Kigh-yahm'), (r'Somerton', 'Summerton'), (r'Boxall', 'Boxawl'),
       (r'Gruinard', 'Grinyard'), (r'Kryptos', 'Kriptoss'), (r'\b19(\d)(\d)\b', lambda m: 'nineteen ' + (('oh ' + m[2]) if m[1] == '0' else m[1] + m[2])), (r'\b20(2\d)\b', r'twenty \1'), (r'\b2075\b', 'twenty seventy-five')]
_c = kokoro_onnx.Kokoro.create
def create(self, text, **k):
    for a, b in SAY: text = re.sub(a, b, text)
    d = os.environ.get('TTS_CACHE')
    if not d: return _c(self, text, **k)
    os.makedirs(d, exist_ok=True); f = os.path.join(d, hashlib.md5(repr((text, sorted(k.items()))).encode()).hexdigest() + '.npy')
    if os.path.exists(f): return np.load(f), 24000
    a, sr = _c(self, text, **k); np.save(f, a); return a, sr
kokoro_onnx.Kokoro.create = create
_cw = render.chunk_words
def chunks(words, end, per=3):
    out, cur = [], []
    groups = []
    for w in words:
        cur.append(w)
        if len(cur) == per or w[1][-1] in '.?!': groups.append(cur); cur = []
    if cur: groups.append(cur)
    for i, g in enumerate(groups):
        out += _cw(g, groups[i+1][0][0] if i+1 < len(groups) else end, per)
    return out
render.chunk_words = chunks
if __name__ == '__main__': render.main(sys.argv[1], sys.argv[2])
