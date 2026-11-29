import json, sys
sys.path.insert(0, '.'); from cast import *
FPS = 30
def A(id, ch, at, **k): return dict(id=id, ch=ch, at=at, **k)
def cam(p0, p1, t0, f=38, t1=None): d = dict(p0=p0, p1=p1, t0=t0, f0=f); d.update({'t1': t1} if t1 else {}); return d
def tag(t0, html, x=540, y=300, cls='', rot=-3): return dict(t0=t0, x=x, y=y, cls=cls, html=html, rot=rot)
NT = '#c4cce8'  # night tint
S = []  # (start, spec)
def add(st, env, **k): k['env'] = env; k['start'] = st; S.append(k)
CAIOB = dict(CAIO)
add(13.76, 'casa_fria', tr='whip', cam=cam([0, 1.7, 5.0], [0, 1.65, 4.2], [0, 1.5, 0]), dof=7, tint='#d4dcf0',
    actors=[A('c', CAIO, [0, 0], s=dict(expr='sad', arms='photo', prop='photo', look=[0, 1]))], ov=[tag(0.4, 'MÃE ♥', y=330)])
add(15.84, 'casa_fria', ease='io', cam=cam([0, 3.4, 11], [0, 3.0, 9.4], [0, 1.6, -1], 40), dof=2, tint='#d4dcf0',
    actors=[A('c', CAIO, [-0.6, -1.2], s=dict(expr='sad'))])
add(17.84, 'casa_fria', cam=cam([0.2, 1.75, 4.6], [0.1, 1.7, 3.9], [0, 1.6, 0]), dof=8, tint='#c8d4f0', punch=[0.24],
    actors=[A('c', CAIO, [0, 0], s=dict(expr='worried', arms='hold', shiver=1))], ov=[tag(0.25, '12°C', y=330, cls='blue')])
add(19.28, 'vila', tr='whip', cam=cam([0, 1.7, 8.0], [0, 1.65, 6.8], [0, 1.45, 0.5]), dof=5,
    actors=[A('c', CAIO, [0.7, 0.6], s=dict(expr='smile', look=[-1, 0])), A('d', DAVI, [-0.6, 0.6], s=dict(expr='happy', arms='wave'), pop=0.35)],
    ov=[tag(0.7, 'MELHOR AMIGO', y=330, cls='yel')])
add(21.36, 'vila', cam=cam([-2.0, 2.3, 4.6], [-2.0, 2.2, 3.7], [-3.0, 2.0, -2]), dof=6,
    actors=[A('r', ROSA, [-3.0, -2], s=dict(expr='smile', arms='wave'), pop=0.2)], ov=[tag(1.25, 'DONA ROSA', y=300, cls='yel')])
add(23.60, 'cozinha', tr='whip', cam=cam([0, 2.6, 8.4], [0, 2.4, 7.0], [0, 2.0, -1]), dof=4, punch=[1.28], shake=[1.28],
    actors=[A('r', ROSA, [0.4, -2.2], s=dict(expr='happy', gest=1))], props=[dict(id='t', kind='table', w=4.6, h=2.2, at=[0, 0, 0.6], plates=6)],
    ov=[tag(1.3, 'COMIDA DEMAIS', y=330, cls='red')])
add(25.84, 'vila', ease='lin', cam=cam([-2.4, 1.6, 8.0], [1.6, 1.6, 8.0], [-2.2, 1.4, 0], 40, t1=[1.8, 1.4, 0]), dof=5,
    actors=[A('c', CAIO, [-3.0, 0.5], to=[2.4, 0.5], t0=0, t1=3.12, s=dict(expr='smile'))], ov=[tag(0.3, 'TODA TARDE', y=330, cls='yel')])
add(28.96, 'cozinha', cam=cam([0, 2.3, 7.6], [0, 2.2, 6.6], [0, 1.6, 0]), dof=5,
    actors=[A('d', DAVI, [-0.9, -0.6], s=dict(expr='happy')), A('c', CAIO, [0.8, -0.6], s=dict(expr='surprise'), ph=0.5), A('r', ROSA, [2.4, -1.4], s=dict(expr='smile', arms='hold'))],
    props=[dict(id='t', kind='table', w=4.4, h=2.1, at=[0, 0, 0.5], plates=2, addAt=1.25)], ov=[tag(1.3, '+1 PRATO', y=330, cls='yel')])
add(31.80, 'cozinha', cam=cam([0.6, 3.2, 4.6], [0.5, 3.2, 4.0], [0.4, 3.0, -1.4]), dof=8,
    actors=[A('r', ROSA, [0.4, -1.4], s=dict(expr='closed'))])
add(33.28, 'cozinha', cam=cam([0, 2.3, 6.4], [0, 2.2, 5.5], [0, 1.9, -0.6]), dof=7,
    actors=[A('c', CAIO, [-0.55, -0.4], s=dict(expr='closed', look=[0, -1])), A('r', ROSA, [0.75, -0.8], s=dict(expr='love', arms='pat', look=[-1, 1]))])
add(35.40, 'cozinha', cam=cam([0, 1.7, 3.6], [0, 1.68, 3.1], [0, 1.65, 0]), dof=10,
    actors=[A('c', CAIO, [0, 0], s=dict(expr='closed', mouth='smile'))], ov=[dict(t0=0.3, kind='hearts')])
add(37.04, 'casa_fria', ease='io', cam=cam([0, 1.75, 5.2], [0, 1.7, 4.0], [0, 1.6, 0]), dof=8, tint='#d4dcf0',
    actors=[A('c', CAIO, [0, 0], s=dict(expr='cry', mouth='frown'))])
add(40.08, 'cozinha_noite', tr='whip', cam=cam([0, 2.2, 6.6], [0, 2.1, 5.6], [0, 1.8, -0.8]), dof=6, tint='#e0d0c0',
    actors=[A('c', CAIO, [-0.5, -0.5], s=dict(expr='cry', arms='hug')), A('r', ROSA, [0.55, -0.9], s=dict(expr='sad', arms='hugL', look=[-1, 1]))], ov=[tag(0.2, 'UMA NOITE', y=300, cls='blue')])
add(42.72, 'cozinha_noite', cam=cam([3.6, 2.0, 2.2], [4.0, 2.0, 1.2], [4.6, 1.5, -4]), dof=6, tint='#f0e8f0', punch=[1.04], shake=[1.04],
    actors=[A('d', DAVI, [4.6, -4.1], s=dict(expr='surprise'))])
add(44.80, 'vila_noite', tr='whip', ease='lin', cam=cam([-2.5, 1.5, 7.5], [2.5, 1.5, 7.5], [-2.2, 1.3, 0], 40, t1=[2.8, 1.3, 0]), dof=5, tint=NT,
    actors=[A('c', CAIO, [-3.4, 0.5], to=[3.4, 0.5], t0=0, t1=2.96, s=dict(expr='cry', arms='run'))])
add(47.76, 'vila_noite', cam=cam([0, 1.6, 9.6], [0, 1.6, 8.4], [0, 1.55, 3]), dof=7, tint=NT, punch=[0.16], shake=[0.16],
    props=[dict(id='s', kind='sign', w=2.3, h=2.6, at=[0, 0, 3], lines=['PROIBIDO', 'AMAR A MÃE', 'DO AMIGO'])], ov=[tag(0.2, 'A LEI É A LEI', y=1680, cls='red')])
add(49.28, 'escola', tr='whip', cam=cam([0, 2.6, 9.5], [0, 2.3, 7.8], [0, 2.0, -2]), dof=3,
    actors=[A('d', DAVI, [0.6, -1.6], s=dict(expr='neutral', look=[-1, 0]))], ov=[tag(0.4, 'DIA SEGUINTE', y=1650, cls='yel')])
add(52.32, 'escola', cam=cam([-0.2, 1.4, 4.4], [-0.2, 1.38, 3.8], [-0.3, 1.25, 0]), dof=8,
    actors=[A('c', CAIO, [-0.3, 0], s=dict(expr='sad', look=[0, 1]))])
add(54.08, 'escola', cam=cam([0, 1.6, 3.8], [0, 1.58, 3.3], [0, 1.6, 0]), dof=9,
    actors=[A('c', CAIO, [0, 0], s=dict(expr='cry', look=[0, 0.5]), talk=[[0.0, 0.5], [0.95, 1.9]])])
add(56.32, 'escola', cam=cam([0, 1.6, 3.9], [0, 1.58, 3.3], [0, 1.6, 0]), dof=9,
    actors=[A('d', DAVI, [0, 0], s=dict(expr='smile', gest=1), talk=[[1.28, 2.95]])], ov=[dict(t0=1.8, kind='hearts')])
add(59.60, 'escola', cam=cam([0.3, 1.7, 5.0], [0.2, 1.7, 4.0], [0, 1.55, 0]), dof=8, punch=[2.08],
    actors=[A('d', DAVI, [0, 0], s=dict(expr='angry', arms='hips'), talk=[[0.0, 2.5]])], ov=[tag(2.1, 'NUNCA FICOU COM FOME', y=300, cls='red')])
add(62.32, 'escola', cam=cam([0, 1.9, 7.4], [0, 1.85, 6.2], [0, 1.4, 0]), dof=5,
    actors=[A('c', CAIO, [0.42, 0], s=dict(expr='cry', arms='hugL', mouth='smile')), A('d', DAVI, [-0.42, 0], s=dict(expr='happy', arms='hug'))], ov=[dict(t0=0.3, kind='hearts')])
add(65.28, 'cozinha_noite', tr='whip', cam=cam([0, 2.5, 8.6], [0, 2.3, 7.0], [0, 1.8, -0.6]), dof=4, tint='#f0e0d0', punch=[1.36], shake=[1.36],
    actors=[A('d', DAVI, [-1.1, -0.7], s=dict(expr='happy')), A('c', CAIO, [0.05, -0.7], s=dict(expr='happy'), ph=0.6), A('r', ROSA, [1.15, -1.3], s=dict(expr='love'))],
    props=[dict(id='t', kind='table', w=4.8, h=2.2, at=[0, 0, 0.6], plates=3)], ov=[tag(1.4, '3 PRATOS', y=300, cls='yel')])
add(68.21, 'cozinha_noite', ease='io', cam=cam([0, 2.3, 6.4], [0, 2.8, 9.6], [0, 1.8, -0.6]), dof=4, tint='#f0e0d0',
    actors=[A('d', DAVI, [-1.1, -0.7], s=dict(expr='happy')), A('c', CAIO, [0.05, -0.7], s=dict(expr='closed', mouth='grin'), ph=0.6), A('r', ROSA, [1.15, -1.3], s=dict(expr='love', arms='pat'))],
    props=[dict(id='t', kind='table', w=4.8, h=2.2, at=[0, 0, 0.6], plates=3)], ov=[dict(t0=0.5, kind='hearts')])
add(71.73, 'vila_noite', tr='whip', cam=cam([1.2, 2.4, 6.6], [0.9, 2.35, 5.4], [1.0, 2.2, 0]), dof=7, tint=NT,
    actors=[A('f', FISCAL, [1.0, 0], s=dict(expr='sad', look=[-1, 0]))])
END = 74.03
for k, s in enumerate(S):
    b = S[k + 1]['start'] if k + 1 < len(S) else END
    s['dur'] = (round(b * FPS) - round(s['start'] * FPS)) / FPS; s['name'] = f"s{k + 9:02d}"
    if k + 1 < len(S) and S[k + 1].get('tr') == 'whip': s['trOut'] = 'whip'
# batches of ~11-12 s
bat, cur, acc = [], [], 0
for s in S:
    cur.append(s); acc += s['dur']
    if acc > 10: bat.append(cur); cur, acc = [], 0
if cur: bat.append(cur)
for i, b in enumerate(bat): json.dump(dict(shots=b), open(f'b{i}.json', 'w'))
json.dump(dict(shots=S), open('shots2.json', 'w'))
print(len(S), len(bat), [round(sum(x['dur'] for x in b), 2) for b in bat])
