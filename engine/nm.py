# Helpers compartilhados dos episódios NESSE MUNDO a partir do Ep40.
# Uso: from nm import *; E = Ep(40); E.add(...); E.finish()
import json, os, re, subprocess, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cast import *
FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))
def norm(w): return re.sub(r'[^\wà-ü]', '', w.lower())
def A(id, ch, at_, **k): return dict(id=id, ch=ch, at=at_, **k)
def cam(p0, p1, t0, f=38, t1=None):
    d = dict(p0=p0, p1=p1, t0=t0, f0=f)
    if t1: d['t1'] = t1
    return d
def tag(t0, html, x=540, y=170, cls='', rot=-3, t1=None, sfx=None):
    d = dict(t0=t0, x=x, y=y, cls=cls, html=html, rot=rot)
    if t1 is not None: d['t1'] = t1
    if sfx: d['sfx'] = sfx
    return d
def counter(t0, label, value, x=540, y=330, color='#141010', bg='#fff3d6', t1=None, rot=0, size=110, sfx='tick'):
    html = (f'<div style="font-size:36px;letter-spacing:3px;color:#7a5a30;text-align:center">{label}</div>'
            f'<div style="font-size:{size}px;line-height:1.05;text-align:center;color:{color}">{value}</div>')
    d = tag(t0, html, x, y, '', rot, t1, sfx); d['bg'] = bg; return d
def title(ep, rule, t1=None):
    """Cartela fixa do frame 0: NESSE MUNDO #NN + regra do mundo."""
    return [tag(0.0, f'NESSE MUNDO #{ep}', 540, 120, 'yel', -2, t1, sfx='none'),
            tag(0.15, f'<div style="font-size:68px;line-height:1.12;text-align:center;white-space:normal;width:860px">{rule}</div>', 540, 330, '', 0, t1, sfx='none')]
CLOSE = lambda z=0.6, x=0: cam([x, 1.95, 4.3 + z], [x, 1.93, 3.7 + z], [x, 1.82, z])
MED = lambda z=0.4, x=0: cam([x, 2.1, 6.2 + z], [x, 2.05, 5.2 + z], [x, 1.6, z])
WIDE = lambda z=0, x=0: cam([x, 2.4, 8.6 + z], [x, 2.2, 7.0 + z], [x, 1.6, z - 1])
TWO = lambda z=0: cam([0, 2.1, 6.8 + z], [0, 2.05, 5.8 + z], [0, 1.6, z - 0.4])

class Ep:
    def __init__(self, ep):
        self.ep = ep; self.dir = f'/home/claude/ep{ep}'
        self.W = json.load(open(f'{self.dir}/words.json'))['words']
        self.W = [w for w in self.W if w.get('type', 'word') == 'word']
        self.S = []
        self.end = self.W[-1]['end']
    def at(self, phrase, n=1, off=0.0):
        ws = [norm(x) for x in phrase.split()]; c = 0
        for i in range(len(self.W) - len(ws) + 1):
            if all(norm(self.W[i + k]['text']) == ws[k] for k in range(len(ws))):
                c += 1
                if c == n: return round(self.W[i]['start'] + off, 3)
        raise SystemExit(f'Ep{self.ep}: frase não encontrada: {phrase!r} #{n}')
    def wend(self, phrase, n=1):
        ws = [norm(x) for x in phrase.split()]; c = 0
        for i in range(len(self.W) - len(ws) + 1):
            if all(norm(self.W[i + k]['text']) == ws[k] for k in range(len(ws))):
                c += 1
                if c == n: return self.W[i + len(ws) - 1]['end']
        raise SystemExit(f'Ep{self.ep}: frase não encontrada: {phrase!r}')
    def add(self, st, env, **k):
        k['env'] = env; k['start'] = st; self.S.append(k)
    def rel(self, phrase, shot_start, n=1):
        """tempo (relativo ao início do plano) da n-ésima ocorrência da frase a partir do início do plano"""
        ws = [norm(x) for x in phrase.split()]; c = 0
        for i in range(len(self.W) - len(ws) + 1):
            if self.W[i]['start'] < shot_start - 0.05: continue
            if all(norm(self.W[i + k]['text']) == ws[k] for k in range(len(ws))):
                c += 1
                if c == n: return round(self.W[i]['start'] - shot_start, 3)
        raise SystemExit(f'Ep{self.ep}: frase não encontrada depois de {shot_start}: {phrase!r}')
    def finish(self, tail=1.2):
        END = self.end + tail; S = self.S
        S.sort(key=lambda s: s['start']); S[0]['start'] = 0.0
        for k, s in enumerate(S):
            b = S[k + 1]['start'] if k + 1 < len(S) else END
            s['dur'] = (round(b * FPS) - round(s['start'] * FPS)) / FPS; s['name'] = f"s{k:02d}"
            assert s['dur'] > 0.3, (k, s['start'], s['dur'])
            if k + 1 < len(S) and S[k + 1].get('tr') == 'whip': s['trOut'] = 'whip'
        out = f'{self.dir}/r'; os.makedirs(out, exist_ok=True)
        bat, cur, acc = [], [], 0
        for s in S:
            cur.append(s); acc += s['dur']
            if acc > 9: bat.append(cur); cur, acc = [], 0
        if cur: bat.append(cur)
        for f in os.listdir(out):
            if f.endswith('.json'): os.remove(f'{out}/{f}')
        for i, b in enumerate(bat): json.dump(dict(shots=b), open(f'{out}/b{i:02d}.json', 'w'))
        json.dump(dict(shots=S, end=END), open(f'{self.dir}/shots.json', 'w'))
        print(f'Ep{self.ep}: {len(S)} planos, {len(bat)} lotes, {END:.1f}s, menor plano {min(s["dur"] for s in S):.2f}s')

def raw(t0, html, x=540, y=900, t1=None, sfx=None):
    d = dict(kind='raw', t0=t0, x=x, y=y, html=html)
    if t1 is not None: d['t1'] = t1
    if sfx: d['sfx'] = sfx
    return d
def pile(n, size=86, width=900, seed=3):
    import random; r = random.Random(seed); h = f'<div style="width:{width}px;text-align:center;line-height:0.8">'
    rows = []; k = 0; w = 1
    while k < n:
        rows.append(min(w, n - k)); k += w; w += 2
    for c in rows:
        h += '<div>' + ''.join(f'<span style="font-size:{size}px;display:inline-block;transform:rotate({r.randint(-40,40)}deg)">🪨</span>' for _ in range(c)) + '</div>'
    return h + '</div>'
