import json, sys
sys.path.insert(0, '.'); from cast import *
FPS = 30
W = json.load(open('../../ep33/timing2.json'))['words']
def at(phrase, n=1):
    ws = phrase.split(); c = 0
    for i in range(len(W) - len(ws) + 1):
        if all(W[i + k]['text'].lower().strip('.,?:"') == ws[k] for k in range(len(ws))):
            c += 1
            if c == n: return W[i]['start']
    raise SystemExit('nf ' + phrase)
def A(id, ch, at_, **k): return dict(id=id, ch=ch, at=at_, **k)
def cam(p0, p1, t0, f=38, t1=None): d = dict(p0=p0, p1=p1, t0=t0, f0=f); d.update({'t1': t1} if t1 else {}); return d
def tag(t0, html, x=540, y=300, cls='', rot=-3): return dict(t0=t0, x=x, y=y, cls=cls, html=html, rot=rot)
S = []
def add(st, env, **k): k['env'] = env; k['start'] = st; S.append(k)
BED = dict(id='bed', kind='bed', w=3.4, h=1.6, at=[0.5, 0, 0.4])
def lying(ch, expr='closed', **k): return A('l', ch, [0.2, 0.1], roll=1.5708, y=1.25, s=dict(expr=expr, **k))
PH = lambda t0, **k: dict(kind='phone', t0=t0, **k)
add(0.0, 'quarto', cam=cam([0.3, 2.6, 8.0], [0.3, 2.4, 6.8], [0.3, 1.1, 0]), dof=3, tint='#e8d8d0',
    actors=[lying(LUCAS_PJ)], props=[BED], ov=[PH(0.3, state='ring', y=520, scale=0.55, rot=-6), dict(kind='zzz', t0=0, x=330, y=1150)])
add(at('desligava'), 'quarto', cam=cam([-0.5, 1.7, 4.4], [-0.5, 1.68, 3.8], [-0.6, 1.3, 0]), dof=8, tint='#e8d8d0', shake=[0.1],
    actors=[lying(LUCAS_PJ, 'angry')], props=[BED])
add(at('levantava'), 'quarto', cam=cam([0, 2.0, 6.4], [0, 1.95, 5.6], [0, 1.6, 0]), dof=6, tint='#f0e0d8', punch=[0.4],
    actors=[A('l', LUCAS_PJ, [0.15, 1.4], s=dict(expr='tired'), pop=0.25)], props=[BED], ov=[PH(0.45, state='ok', x=760, y=560, scale=0.5, rot=5)])
add(at('não tinha soneca'), 'quarto', cam=cam([0, 2.2, 6.0], [0, 2.2, 5.6], [0, 2.0, 0]), dof=14, tint='#e8d8d0', punch=[0.0], shake=[0.0], tr='whip',
    actors=[], props=[BED], ov=[PH(0.0, state='x', y=900, scale=1.0)])
add(at('não tinha só'), 'quarto', cam=cam([-0.5, 1.7, 4.6], [-0.5, 1.68, 4.0], [-0.6, 1.3, 0]), dof=8, tint='#e8d8d0',
    actors=[lying(LUCAS_PJ, 'worried')], props=[BED], ov=[tag(0.4, 'SÓ MAIS 5 MIN 🙏', y=330, cls='yel')])
add(at('o lucas era'), 'quarto', tr='whip', cam=cam([0.2, 2.3, 7.0], [0.2, 2.2, 6.0], [0.1, 1.2, 0]), dof=5, tint='#e8d8d0',
    actors=[lying(LUCAS_REI, 'closed', mouth='smile')], props=[BED], ov=[tag(0.5, 'REI DA SONECA 👑', y=330, cls='yel'), dict(kind='zzz', t0=0, x=330, y=1050)])
add(at('colocava'), 'quarto', cam=cam([0.2, 2.2, 6.6], [0.2, 2.1, 6.0], [0.1, 1.3, 0]), dof=10, tint='#e8d8d0',
    actors=[lying(LUCAS_PJ)], props=[BED], ov=[PH(0.0, state='list', y=760, scale=0.95), dict(kind='zzz', t0=0, x=330, y=1450)])
add(at('na primeira manhã'), 'quarto', tr='whip', cam=cam([0.8, 2.8, 9.0], [0.6, 2.5, 7.6], [0.3, 1.5, -1]), dof=3, tint='#f0d8c8',
    actors=[lying(LUCAS_PJ)], props=[BED], ov=[tag(0.2, 'DIA 1', y=280, cls='blue'), PH(1.2, state='ring', x=720, y=700, scale=0.55, rot=8)])
add(at('ele apertou'), 'quarto', cam=cam([-0.4, 1.7, 4.2], [-0.4, 1.68, 3.7], [-0.5, 1.4, 0]), dof=9, tint='#e8d8d0',
    actors=[lying(LUCAS_PJ, 'tired', arms='press')], props=[BED], ov=[PH(0.0, state='ring', x=760, y=520, scale=0.45, rot=-8, noSnooze=True)])
add(at('nada'), 'quarto', cam=cam([-0.4, 1.7, 3.4], [-0.4, 1.7, 3.2], [-0.5, 1.35, 0]), dof=10, tint='#e8d8d0', punch=[0.0], shake=[0.0],
    actors=[lying(LUCAS_PJ, 'surprise')], props=[BED], ov=[PH(0.0, state='ring', x=760, y=520, scale=0.45, rot=-8)])
add(at('jogou'), 'quarto', cam=cam([0, 2.0, 6.2], [0, 2.0, 5.4], [0, 1.6, 0]), dof=6, tint='#f0e0d8', shake=[0.5],
    actors=[A('l', LUCAS_PJ, [-0.3, 0.0], s=dict(expr='furious', arms='up'))], props=[BED])
add(at('continuou'), 'quarto', cam=cam([0.3, 1.9, 4.6], [0.3, 1.9, 4.0], [0.2, 1.75, 0.6]), dof=9, tint='#f0e0d8', shake=[0.0, 0.6, 1.2],
    actors=[A('l', LUCAS_PJ, [0.2, 0.6], s=dict(expr='furious', arms='cover', mouth='shout'))], ov=[PH(0.0, state='ring', x=800, y=430, scale=0.4, rot=10)])
add(at('só parou'), 'quarto', cam=cam([0, 2.1, 6.8], [0, 2.0, 6.0], [0, 1.5, 0]), dof=5, tint='#f0e0d8', punch=[1.0],
    actors=[A('l', LUCAS_PJ, [0.15, 1.4], s=dict(expr='surprise'), pop=0.9)], props=[BED], ov=[PH(1.0, state='ok', x=300, y=560, scale=0.5, rot=-5)])
add(at('e aí não'), 'quarto', cam=cam([0, 1.95, 4.2], [0, 1.93, 3.6], [0, 1.85, 0.8]), dof=10, tint='#f4e8e0',
    actors=[A('l', LUCAS_PJ, [0, 0.8], s=dict(expr='surprise'))])
add(at('no começo'), 'quarto_dia', tr='whip', cam=cam([0, 1.95, 4.4], [0, 1.93, 3.8], [0, 1.85, 0.8]), dof=9, punch=[0.9],
    actors=[A('l', LUCAS, [0, 0.8], s=dict(expr='angry'))], ov=[tag(1.0, 'ÓDIO 😤', y=300, cls='red')])
add(at('chegava'), 'escritorio', cam=cam([0, 2.3, 6.6], [0, 2.2, 5.6], [0, 1.6, 0]), dof=5, tint='#e0f0d8',
    actors=[A('l', LUCAS, [0, -0.2], s=dict(expr='tired', sway=3)), A('c1', COL1, [-2.2, -0.8], s=dict(expr='surprise')), A('c2', COL2, [2.1, -0.8], s=dict(expr='sly'))],
    props=[dict(id='d', kind='desk', w=3.4, h=2.3, at=[0, 0, 0.7])], ov=[tag(0.7, 'MODO ZUMBI 🧟', y=300, cls='green')])
add(at('mas na segunda'), 'escritorio', tr='whip', ease='io', cam=cam([0, 2.6, 9.5], [0, 2.4, 8.0], [0, 1.6, -1]), dof=3,
    actors=[A('l', LUCAS, [-3.0, 0.4], to=[0.2, 0.4], t0=0.3, t1=2.2, s=dict(expr='happy'))], ov=[tag(0.2, 'SEMANA 2', y=280, cls='blue'), tag(1.0, '⏰ 07:30', y=1650, cls='yel', rot=3)])
add(at('tomou'), 'cozinha', cam=cam([0, 2.1, 5.4], [0, 2.05, 4.6], [0, 1.8, -0.5]), dof=8,
    actors=[A('l', LUCAS, [0, -0.5], s=dict(expr='closed', mouth='smile', arms='cup', prop='cup'))], ov=[tag(0.3, '☕ COM CALMA', y=300, cls='yel')])
add(at('e deu'), 'manha', ease='lin', cam=cam([-2.2, 1.6, 7.6], [1.6, 1.6, 7.6], [-2.0, 1.4, 0], 40, t1=[1.8, 1.4, 0]), dof=5,
    actors=[A('l', LUCAS, [-3.0, 0.5], to=[2.4, 0.5], t0=0, t1=1.86, s=dict(expr='happy'))])
add(at('o chefe'), 'escritorio', tr='whip', cam=cam([0.4, 2.7, 5.4], [0.3, 2.65, 4.6], [0.2, 2.5, 0]), dof=8,
    actors=[A('ch', CHEFE, [0.2, 0], s=dict(expr='surprise', look=[-1, 0]))])
add(at('aconteceu'), 'escritorio', cam=cam([0, 2.5, 6.4], [0, 2.4, 5.6], [0, 1.8, 0]), dof=6,
    actors=[A('ch', CHEFE, [0.8, -0.2], s=dict(expr='worried', look=[-1, 0]), talk=[[0.0, 1.3]]), A('l', LUCAS, [-0.8, 0], s=dict(expr='happy', look=[1, 0]))], ov=[tag(0.4, '???', y=300, cls='yel')])
add(at('na terceira'), 'quarto', tr='whip', cam=cam([0, 2.1, 6.8], [0, 2.0, 5.8], [0, 1.5, 0]), dof=5, tint='#f8e8e0',
    actors=[A('l', LUCAS_PJ, [0.15, 1.4], s=dict(expr='smile', arms='wave'))], props=[BED], ov=[tag(0.2, 'SEMANA 3', y=280, cls='blue'), PH(1.4, label='ACORDOU ANTES 😎', time='05:50', x=760, y=620, scale=0.5, rot=6)])
add(at('e descobriu'), 'manha', ease='io', cam=cam([0, 2.8, 15.0], [0, 2.3, 11.5], [0, 1.8, 0]), dof=1.5,
    actors=[A('l', LUCAS, [0, 1.0], s=dict(expr='closed', mouth='smile', arms='hold'))], ov=[tag(1.8, '🤫 SILÊNCIO', y=300)])
add(at('dá pra'), 'manha', cam=cam([0, 1.95, 5.0], [0, 1.93, 4.4], [0, 1.75, 1.0]), dof=10,
    actors=[A('l', LUCAS, [0, 1.0], s=dict(expr='closed', mouth='smile'))])
add(at('começou'), 'manha', tr='whip', ease='lin', cam=cam([-2.2, 1.5, 7.2], [1.8, 1.5, 7.2], [-2.0, 1.4, 0], 40, t1=[2.0, 1.4, 0]), dof=5,
    actors=[A('l', LUCAS_RUN, [-3.2, 0.5], to=[3.0, 0.5], t0=0, t1=1.2, s=dict(expr='happy', arms='run'))], ov=[tag(0.2, '🏃 CORRER', y=300, cls='yel')])
add(at('a ler'), 'quarto_dia', cam=cam([0, 1.9, 4.6], [0, 1.88, 4.0], [0, 1.7, 0.6]), dof=9,
    actors=[A('l', LUCAS, [0, 0.6], s=dict(expr='smile', arms='book', prop='book', look=[0, 1]))], ov=[tag(0.1, '📖 LER', y=1660, cls='yel')])
add(at('a cuidar'), 'quarto_dia', cam=cam([0, 2.1, 6.0], [0, 2.0, 5.2], [0, 1.7, 0.4]), dof=7,
    actors=[A('l', LUCAS, [0.5, 0.4], s=dict(expr='happy', arms='hips'))], ov=[dict(kind='checks', t0=0.2, x=420, y=520, items=['Arrumar a cama', 'Pagar as contas', 'Ligar pra mãe', 'Treinar'])])
add(at('nesse mundo', 2), 'manha', tr='whip', ease='io', cam=cam([0.4, 2.8, 17.0], [0.4, 2.4, 13.5], [0.4, 1.6, 0]), dof=1.8,
    actors=[A('l', LUCAS_RUN, [-0.3, 0.6], s=dict(expr='happy', arms='wave')), A('c1', COL1, [-2.2, 0], s=dict(expr='smile', arms='cup', prop='cup'), pop=0.4), A('c2', COL2, [1.9, 0.2], s=dict(expr='happy', arms='book', prop='book'), pop=0.7), A('ch', CHEFE, [3.6, -1.0], s=dict(expr='smile', arms='wave'), pop=1.0)])
add(at('porque'), 'manha', cam=cam([0, 2.0, 5.0], [0, 1.95, 4.0], [0, 1.75, 0.6]), dof=9, punch=[1.3],
    actors=[A('l', LUCAS, [0, 0.6], s=dict(expr='happy', arms='up'))], ov=[tag(1.35, 'GANHA O DIA ☀️', y=300, cls='yel')])
END = 61.72 + 1.0
for k, s in enumerate(S):
    b = S[k + 1]['start'] if k + 1 < len(S) else END
    s['dur'] = (round(b * FPS) - round(s['start'] * FPS)) / FPS; s['name'] = f"s{k:02d}"
    if k + 1 < len(S) and S[k + 1].get('tr') == 'whip': s['trOut'] = 'whip'
bat, cur, acc = [], [], 0
for s in S:
    cur.append(s); acc += s['dur']
    if acc > 10: bat.append(cur); cur, acc = [], 0
if cur: bat.append(cur)
for i, b in enumerate(bat): json.dump(dict(shots=b), open(f'e33_b{i}.json', 'w'))
json.dump(dict(shots=S), open('shots33.json', 'w'))
print(len(S), len(bat), [round(sum(x['dur'] for x in b), 2) for b in bat], min(s['dur'] for s in S))
