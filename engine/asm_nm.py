# Renderiza e monta um episódio NESSE MUNDO (Ep40+).
# Uso: python3 asm_nm.py 40 [render|mix|all]
import json, os, subprocess, sys, wave, glob
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
ep = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'all'
D = f'/home/claude/ep{ep}'; R = f'{D}/r'
spec = json.load(open(f'{D}/shots.json')); shots = spec['shots']; DUR = round(spec['end'], 2); SR = 44100
if mode in ('render', 'all'):
    jobs = sorted(glob.glob(f'{R}/b*.json')); todo = []
    for i, j in enumerate(jobs):
        mp4 = j[:-5] + '.mp4'
        if os.path.exists(mp4) and os.path.getsize(mp4) > 1000: continue
        todo.append((i, j, mp4))
    for attempt in range(2):
        run = []; queue = list(todo)
        while queue or run:
            while queue and len(run) < 2:
                i, j, mp4 = queue.pop(0); port = 8600 + (ep % 10) * 40 + i + attempt * 20
                p = subprocess.Popen(['python3', 'render3d2.py', j, mp4 + '.part.mp4', str(port)], stdout=subprocess.DEVNULL, stderr=open(f'{R}/err.log', 'a'))
                run.append((p, mp4))
            p, mp4 = run.pop(0); p.wait()
            if p.returncode == 0 and os.path.exists(mp4 + '.part.mp4'): os.rename(mp4 + '.part.mp4', mp4)
        todo = [(i, j, m) for i, j, m in todo if not os.path.exists(m)]
        if not todo: break
    if todo: raise SystemExit(f'lotes faltando: {todo}')
    print('render ok', flush=True)
if mode in ('mix', 'all'):
    words = [w for w in json.load(open(f'{D}/words.json'))['words'] if w.get('type', 'word') == 'word']
    SMALL = {"a", "o", "as", "os", "um", "uma", "de", "da", "do", "das", "dos", "na", "no", "e", "que", "é", "pro", "pra", "em", "se", "eu", "tô", "com", "por", "ao", "à"}
    ch, cur = [], []
    for w in words:
        cur.append(w)
        if w['text'].lower().strip('.,?:"!') in SMALL and len(cur) < 2: continue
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
Style: W,Poppins,130,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,9,6,5,40,40,0,1

[Events]
Format: Layer,Start,End,Name,Style,MarginL,MarginR,MarginV,Effect,Text
"""
    ev = ''
    for k, c in enumerate(ch):
        a = c[0]['start']; b = ch[k + 1][0]['start'] if k + 1 < len(ch) else min(DUR, c[-1]['end'] + 0.8)
        txt = ' '.join(w['text'] for w in c).replace('"', '').replace('“', '').replace('”', '')
        ev += f"Dialogue: 0,{at(a)},{at(b)},,W,0,0,0,,{{\\pos(540,1190)\\fscx80\\fscy80\\t(0,80,\\fscx100\\fscy100)}}{txt}\n"
    open(f'{D}/caps.ass', 'w').write(H + ev)
    rng = np.random.default_rng(ep); out = np.zeros(int((DUR + 1) * SR), np.float32)
    def put(t, x, g=1.0):
        i = int(max(0, t) * SR); x = x[:len(out) - i]; out[i:i + len(x)] += g * x
    def whoosh(d=0.35):
        n = int(d * SR); x = rng.standard_normal(n).astype(np.float32); env = np.sin(np.linspace(0, np.pi, n)) ** 2
        k = np.cumsum(x); k -= np.convolve(k, np.ones(60) / 60, 'same'); k /= np.abs(k).max() + 1e-6; return k * env * 0.55
    def thud(d=0.3): n = int(d * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (90 - 40 * t / d) * t) * np.exp(-t * 14) * 0.9
    def pop(): n = int(0.12 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * 620 * t) * np.exp(-t * 40) * 0.35
    def tick(): n = int(0.09 * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * 1800 * t) + 0.5 * np.sin(2 * np.pi * 2700 * t)) * np.exp(-t * 60) * 0.35
    def chime(): n = int(0.8 * SR); t = np.arange(n) / SR; return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 5) for f in (880, 1320, 1760)) * 0.12
    def boom(): n = int(1.2 * SR); t = np.arange(n) / SR; f = 70 * np.exp(-t * 1.5) + 34; return 0.9 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3)
    for s in shots:
        a = s['start']
        if s.get('tr') == 'whip': put(a - 0.12, whoosh())
        for p in s.get('punch', []): put(a + p, thud(), 0.8)
        for p in s.get('boom', []): put(a + p, boom(), 0.7)
        for o in s.get('ov', []):
            f = o.get('sfx'); t0 = a + o['t0']
            if f == 'none' or (o['t0'] < 0.05 and s['start'] > 0 and f is None): continue
            put(t0, chime() if o.get('kind') == 'hearts' or f == 'chime' else tick() if f == 'tick' else pop())
    w = wave.open(f'{D}/sfx.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    # trilha de fundo: pad suave sintetizado (Lá menor - Fá - Dó - Sol)
    n = int((DUR + 1) * SR); t = np.arange(n) / SR; bed = np.zeros(n, np.float32)
    chords = [[220, 261.6, 329.6], [174.6, 220, 261.6], [130.8, 196, 261.6, 329.6], [196, 246.9, 293.7]]
    seg = 4.0
    for k in range(int(DUR / seg) + 2):
        a, b = int(k * seg * SR), int(min(n, (k + 1) * seg * SR + SR))
        if a >= n: break
        tt = np.arange(b - a) / SR; env = np.minimum(1, tt / 1.2) * np.minimum(1, (b - a) / SR - tt) ** 0.5
        for f in chords[k % 4]:
            bed[a:b] += (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(2 * np.pi * 2 * f * tt + 0.3)) * env * 0.06
    bed = np.convolve(bed, np.ones(40) / 40, 'same')
    w = wave.open(f'{D}/bed.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(bed, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    jobs = sorted(glob.glob(f'{R}/b*.mp4'))
    open(f'{R}/list.txt', 'w').write(''.join(f"file '{j}'\n" for j in jobs))
    outp = f'{D}/NESSE_MUNDO_{ep}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{R}/list.txt', '-i', f'{D}/narr.mp3', '-i', f'{D}/sfx.wav', '-i', f'{D}/bed.wav', '-filter_complex',
        f"[0:v]subtitles={D}/caps.ass[v];[1:a]atrim=0:{DUR},loudnorm=I=-15:TP=-1.5,apad[n];[2:a]atrim=0:{DUR},volume=0.6[s];[3:a]atrim=0:{DUR},volume=0.5,afade=t=in:d=1,afade=t=out:st={DUR-1.5}:d=1.5[m];[n][s][m]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.85:level=false[a]",
        '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), '-movflags', '+faststart', outp], check=True)
    print('ok', outp, DUR)
