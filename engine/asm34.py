import json, wave, subprocess, numpy as np
DUR = 70.12; SR = 44100
words = [w for w in json.load(open('../../ep34/timing2.json'))['words'] if w['start'] < DUR - 0.05]
SMALL = {"a","o","as","os","um","uma","de","da","do","das","dos","na","no","e","que","é","só,"}
ch, cur = [], []
for w in words:
    cur.append(w)
    if w['text'].lower().strip('.,') in SMALL and len(cur) < 2: continue
    ch.append(cur); cur = []
if cur: ch.append(cur)
at = lambda t: f"0:{int(t // 60):02d}:{t % 60:05.2f}"
H = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: W,Poppins,140,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,9,6,5,40,40,0,1

[Events]
Format: Layer,Start,End,Name,Style,MarginL,MarginR,MarginV,Effect,Text
"""
ev = ''
for k, c in enumerate(ch):
    a = c[0]['start']; b = ch[k + 1][0]['start'] if k + 1 < len(ch) else DUR
    ev += f"Dialogue: 0,{at(a)},{at(b)},,W,0,0,0,,{{\\pos(540,1190)\\fscx80\\fscy80\\t(0,80,\\fscx100\\fscy100)}}{' '.join(w['text'] for w in c).replace(chr(34), '')}\n"
open('caps34.ass', 'w').write(H + ev)
rng = np.random.default_rng(3); out = np.zeros(int((DUR + 1) * SR), np.float32)
def put(t, x, g=1.0): i = int(t * SR); x = x[:len(out) - i]; out[i:i + len(x)] += g * x
def whoosh(d=0.35):
    n = int(d * SR); x = rng.standard_normal(n).astype(np.float32); env = np.sin(np.linspace(0, np.pi, n)) ** 2
    k = np.cumsum(x); k -= np.convolve(k, np.ones(60) / 60, 'same'); k /= np.abs(k).max() + 1e-6; return k * env * 0.55
def thud(d=0.3): n = int(d * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (90 - 40 * t / d) * t) * np.exp(-t * 14) * 0.9
def pop(): n = int(0.12 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * 620 * t) * np.exp(-t * 40) * 0.35
def chime(): n = int(0.8 * SR); t = np.arange(n) / SR; return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 5) for f in (880, 1320, 1760)) * 0.12
shots = json.load(open('shots34.json'))['shots']
for s in shots:
    a = s['start']
    if s.get('tr') == 'whip': put(max(0, a - 0.12), whoosh())
    for p in s.get('punch', []): put(a + p, thud(), 0.8)
    for p in s.get('props', []):
        if p.get('drop') is not None: put(a + p['drop'] + 0.2, thud(), 0.9)
    for o in s.get('ov', []):
        put(a + o['t0'], chime() if o.get('kind') == 'hearts' else pop())
w = wave.open('sfx34.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'list34.txt', '-i', '../../ep34/narr2.wav', '-i', 'sfx34.wav', '-i', '../../ep19/bed.wav', '-filter_complex',
  f"[0:v]subtitles=caps34.ass[v];[1:a]atrim=0:{DUR},loudnorm=I=-15:TP=-1.5,afade=t=out:st={DUR-0.4}:d=0.4[n];[2:a]atrim=0:{DUR},volume=0.6[s];[3:a]atrim=0:{DUR},volume=0.3,afade=t=out:st={DUR-1.5}:d=1.5[m];[n][s][m]amix=inputs=3:normalize=0[a]",
  '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), 'NESSE_MUNDO_34_compra_por_impulso.mp4'], check=True)
