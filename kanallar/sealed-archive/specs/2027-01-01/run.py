"""2026-12-29/run.py koşucusu + bugünün telaffuzları + uzun video için parçalı render.
  python3 run.py spec.json out.mp4            # tek parça
  python3 run.py spec.json out.mp4 --tts      # yalnız TTS önbelleği + süre (TTS_CACHE gerekir)
  python3 run.py spec.json part_k.mp4 --part k n   # k. parça (video + part_k.mp4.wav, kazanç sabit)
  python3 run.py spec.json out.mp4 --join p0.mp4 p1.mp4 ...
"""
import importlib.util, json, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
D29 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../2026-12-29'); sys.path.insert(0, D29)
sp = importlib.util.spec_from_file_location('run29', D29 + '/run.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
m.SAY[:0] = [(r'Wormell|WORMELL', 'Wurmel'), (r'McLellan', 'Mac-Lellan'), (r'Lewes', 'Lewis'), (r'Ocracoke', 'Ohkra-coke'), (r'Richey', 'Ritchie'), (r'Kennebec|KENNEBEC', 'Kennebeck'),
             (r'Neele', 'Neel'), (r'Harrogate', 'Harrogut'), (r'\bLULA\b', 'Loola'), (r'\bVela\b', 'Veela')]
R = m.render; a = sys.argv
if '--part' in a:  # GitHub 100 MB sınırı
    _sh = R.sh; R.sh = lambda x: _sh(['23' if q == '21' else q for q in x])
if '--tts' in a:
    s = json.load(open(a[1])); d = R.tts_scenes(s['scenes'], s['voice'], s['speed']); print('TOTAL', round(sum(x['dur'] for x in d), 1), 's')
elif '--part' in a:
    k, n = map(int, a[a.index('--part')+1:][:2]); s = json.load(open(a[1])); N = len(s['scenes']); lo, hi = N*k//n, N*(k+1)//n
    s['scenes'] = s['scenes'][lo:hi]; t = tempfile.mkdtemp(prefix='sa_'); json.dump(s, open(t+'/p.json', 'w'))
    w = R.sf.write
    def keep(p, x, sr): w(a[2]+'.wav', x, sr); w(p, x, sr)
    R.sf.write = keep; R.main(t+'/p.json', a[2])
elif '--join' in a:
    parts = a[a.index('--join')+1:]; t = tempfile.mkdtemp(prefix='sa_'); au = []; ref = None
    for p in parts:
        x, sr = sf.read(p+'.wav', dtype='float32'); r = np.sqrt(np.mean(x[np.abs(x) > .01]**2)); ref = ref or r; x = x*min(ref/r, 1.15)
        fr = int(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', p]).split()[0].strip(b','))
        L = round(fr/30*sr); au.append(np.pad(x, (0, max(0, L-len(x))))[:L]); print(p, fr/30, len(x)/sr)
    x = np.concatenate(au); sf.write(t+'/a.wav', x/np.abs(x).max()*.92, sr)
    open(t+'/l.txt', 'w').write('\n'.join(f"file '{os.path.abspath(p)}'" for p in parts))
    R.sh(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', t+'/l.txt', '-i', t+'/a.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', a[2]])
else: R.main(a[1], a[2])
