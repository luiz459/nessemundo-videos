import json, sys
sys.path.insert(0, '.'); from cast import *
FPS = 30
B = [0, 1.28, 2.80, 3.52, 5.07, 7.04, 8.48, 11.00, 13.76]
def A(id, ch, at, **k): return dict(id=id, ch=ch, at=at, **k)
S = []
S.append(dict(name='wide', cam=dict(p0=[0.6, 3.4, 15], p1=[0.3, 2.5, 11.2], t0=[0, 1.8, 0], f0=40), dof=1.2,
  actors=[A('d', DAVI, [-1.4, 0.6], s=dict(expr='happy', arms='wave'), ph=0.3), A('c', CAIO, [0, 0.9], s=dict(expr='smile')), A('r', ROSA, [1.5, 0.2], s=dict(expr='smile'), ph=1.1)]))
S.append(dict(name='sign', tr='whip', cam=dict(p0=[0, 1.6, 10.2], p1=[0, 1.6, 9.0], t0=[0, 1.55, 3], f0=40), dof=7, shake=[0.27], punch=[0.27],
  props=[dict(id='s', kind='sign', w=2.3, h=2.6, at=[0, 0, 3], drop=0.05, lines=['PROIBIDO', 'AMAR A MÃE', 'DO AMIGO'])]))
S.append(dict(name='kids', cam=dict(p0=[0, 1.45, 4.9], p1=[0, 1.45, 4.5], t0=[0, 1.45, 1], f0=38), dof=8,
  actors=[A('d', DAVI, [-0.62, 1], s=dict(expr='happy', look=[1, 0])), A('c', CAIO, [0.62, 1], s=dict(expr='smile', look=[-1, 0]))]))
S.append(dict(name='fiscal', cam=dict(p0=[0.2, 2.6, 5.6], p1=[0.1, 2.6, 4.7], t0=[0, 2.45, 1], f0=38), dof=9, punch=[0.0], shake=[0.0],
  actors=[A('f', FISCAL, [0, 1], s=dict(expr='furious', arms='fist'), talk=[[0.2, 1.4]])],
  ov=[dict(t0=0.35, x=540, y=1690, cls='yel', html='FISCAL DA LEI', rot=-4)]))
S.append(dict(name='split', tr='whip', cam=dict(p0=[0, 1.7, 9.6], p1=[0.3, 1.7, 8.6], t0=[0.3, 1.3, 0.5], f0=40), dof=5,
  actors=[A('d', DAVI, [-0.75, 0.7], s=dict(expr='cry')), A('c', CAIO, [0.45, 0.6], to=[1.7, 0.2], t0=0.35, t1=1.9, s=dict(expr='sad'))],
  ov=[dict(t0=0.9, x=540, y=420, cls='red', html='FIM DA AMIZADE', rot=3)]))
S.append(dict(name='velho', cam=dict(p0=[-3.8, 2.5, 7.6], p1=[-4.3, 2.45, 6.5], t0=[-4.6, 2.25, 2.5], f0=38), dof=8,
  actors=[A('v', VELHO, [-4.6, 2.5], s=dict(expr='sly', arms='scroll', prop='scroll'))],
  ov=[dict(t0=0.3, x=540, y=230, cls='yel', html='LEI ANTIGA', rot=-3)]))
S.append(dict(name='abraco', cam=dict(p0=[0, 2.1, 7.4], p1=[0, 2.0, 6.4], t0=[0, 1.85, 1], f0=38), dof=8,
  actors=[A('d', DAVI, [-0.42, 1.25], s=dict(expr='happy', look=[1, -1])), A('r', ROSA, [0.42, 1], s=dict(expr='love', arms='hugL', look=[-1, 1]))],
  ov=[dict(t0=0.2, kind='hearts'), dict(t0=1.0, x=540, y=250, html='1 MÃE = 1 FILHO', rot=-3)]))
S.append(dict(name='pares', tr='whip', ease='io', cam=dict(p0=[0, 2.6, 15.8], p1=[0, 2.2, 12.6], t0=[0, 1.6, 0], f0=40), dof=1.8,
  actors=[A('r', ROSA, [-1.75, 0], s=dict(expr='smile', arms='hugL')), A('d', DAVI, [-2.4, 0.4], s=dict(expr='happy')),
          A('m2', MAE2, [0.35, -0.2], s=dict(expr='smile', arms='hugL'), ph=0.7, pop=0.5), A('k2', KID2, [-0.3, 0.2], s=dict(expr='happy'), ph=0.2, pop=0.55),
          A('m3', MAE3, [2.45, 0], s=dict(expr='smile', arms='hugL'), ph=1.3, pop=1.0), A('k3', KID3, [1.8, 0.4], s=dict(expr='happy'), ph=0.9, pop=1.05)]))
shots = []
for k, s in enumerate(S):
    s['env'] = 'vila'; s['dur'] = (round(B[k + 1] * FPS) - round(B[k] * FPS)) / FPS; s['start'] = B[k]
    if k + 1 < len(S) and S[k + 1].get('tr') == 'whip': s['trOut'] = 'whip'
    shots.append(s)
json.dump(dict(shots=shots), open('shots.json', 'w'))
print(sum(s['dur'] for s in shots))
