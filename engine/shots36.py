import json, sys
sys.path.insert(0, '.'); from cast import *
FPS = 30
W = json.load(open('../../ep36/timing2.json'))['words']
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
CLOSE = lambda z=0.6, x=0: cam([x, 1.95, 4.3 + z], [x, 1.93, 3.7 + z], [x, 1.82, z])
PH = lambda t0, body, **k: dict(kind='phone', state='custom', t0=t0, body=body, **k)
CALL = '<div style="font-size:150px;margin-top:70px">💳</div><div style="font-size:50px;font-weight:900;color:#fff;margin-top:20px">CARTÃO DE<br>CRÉDITO</div><div style="font-size:36px;color:#cde;margin-top:10px">ligando...</div><div style="display:flex;justify-content:space-around;margin-top:120px"><div style="width:110px;height:110px;border-radius:55px;background:#e8342e;font-size:60px;line-height:110px">✕</div><div style="width:110px;height:110px;border-radius:55px;background:#3ad86a;font-size:60px;line-height:110px">✆</div></div>'
D = lambda **s: A('d', DIEGO, [0, 0.6], s=s)
add(0.0, 'gamer', ease='io', cam=cam([0, 2.1, 6.4], [0, 2.0, 5.2], [0, 1.6, 0.4]), dof=6,
    actors=[D(expr='neutral', arms='phone', prop='phone')], ov=[PH(1.0, CALL, x=760, y=640, scale=0.55, rot=6)])
add(at('você tem certeza'), 'gamer', cam=CLOSE(0.6), dof=9, punch=[0.0], shake=[0.0],
    actors=[D(expr='surprise')], ov=[tag(0.1, '💳 VOCÊ TEM CERTEZA?', y=300, cls='yel')])
add(at('às três'), 'gamer', tr='whip', cam=cam([0.8, 2.2, 5.6], [0.8, 2.15, 4.8], [1.0, 1.7, -1.2]), dof=6,
    actors=[A('d', DIEGO, [1.2, -1.0], s=dict(expr='happy', arms='phone', prop='phone', phoneGlow='#ffd23a'))], ov=[tag(0.2, '🕒 03:00', y=300, cls='blue'), tag(1.4, '🍔 3º LANCHE', y=1650, cls='yel', rot=3)])
add(at('o celular'), 'gamer', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, shake=[0.0, 0.6, 1.2],
    actors=[D(expr='surprise')], ov=[dict(kind='phone', state='custom', t0=0.0, body=CALL, y=880)])
add(at('era o'), 'gamer', cam=cam([0.3, 1.95, 4.4], [0.3, 1.93, 3.9], [0.1, 1.82, 0.6]), dof=9,
    actors=[D(expr='worried', arms='phone', prop='phone')], ov=[tag(0.8, '💳 "Você tem certeza?"', y=300)])
add(at('sua fatura'), 'gamer', cam=cam([0, 2.0, 5.6], [0, 1.98, 5.0], [0, 1.6, 0.6]), dof=10, punch=[1.6, 3.4],
    actors=[D(expr='worried')], ov=[tag(1.4, 'FATURA: R$ 2.000', y=1300, cls='red', rot=-4), tag(3.4, 'SALÁRIO: R$ 1.800', y=1480, cls='green', rot=3)])
add(at('silêncio'), 'gamer', cam=cam([0, 1.95, 3.8], [0, 1.95, 3.7], [0, 1.85, 0.6]), dof=11, tint='#c8c0e0',
    actors=[D(expr='surprise', sway=0)], ov=[tag(0.4, '. . .', y=300)])
add(at('no dia seguinte'), 'lojagames', tr='whip', ease='io', cam=cam([0, 2.5, 8.5], [0, 2.3, 7.0], [0, 1.7, -1]), dof=3,
    actors=[A('d', DIEGO, [-0.6, -0.8], s=dict(expr='happy', arms='bag', prop='bag', bagColor='#3aff8a')), A('v', VEND, [3.0, -1.9], s=dict(expr='smile'))], ov=[tag(0.2, 'DIA SEGUINTE', y=280, cls='blue')])
add(at('você ainda'), 'lojagames', cam=cam([-0.6, 2.0, 4.0], [-0.6, 1.98, 3.5], [-0.6, 1.6, -0.8]), dof=10, punch=[2.2],
    actors=[A('d', DIEGO, [-0.6, -0.8], s=dict(expr='worried', arms='phone', prop='phone'))], ov=[dict(kind='phone', state='custom', t0=0.0, body=CALL, x=780, y=560, scale=0.45, rot=-8), tag(2.2, '🎮 4 JOGOS NÃO TERMINADOS', y=1650, cls='red')])
add(at('o vendedor'), 'lojagames', cam=cam([3.0, 2.4, 2.6], [3.0, 2.38, 2.0], [3.0, 2.2, -1.9]), dof=9,
    actors=[A('v', VEND, [3.0, -1.9], s=dict(expr='happy', mouth='grin', arms='hips'))], ov=[tag(1.0, 'KKKKKK 😂', y=300, cls='yel')])
add(at('no shopping'), 'shopping', tr='whip', ease='lin', cam=cam([-2.0, 2.0, 7.2], [1.6, 2.0, 7.2], [-1.8, 1.5, 0], 40, t1=[1.8, 1.5, 0]), dof=5,
    actors=[A('d', DIEGO, [-2.4, 0.4], to=[1.4, 0.4], t0=0, t1=3.4, s=dict(expr='happy')), A('l', LIA, [-1.4, 0.2], to=[2.4, 0.2], t0=0, t1=3.4, s=dict(expr='smile', arms='bag', prop='bag', bagColor='#e86a9a'), ph=0.4)])
add(at('lembrando'), 'shopping', cam=cam([0, 2.1, 5.6], [0, 2.05, 4.8], [0, 1.6, 0.3]), dof=8, punch=[2.6], shake=[2.6],
    actors=[A('d', DIEGO, [-0.6, 0.4], s=dict(expr='worried', arms='phone', prop='phone')), A('l', LIA, [0.65, 0.2], s=dict(expr='surprise', look=[-1, 0]))], ov=[tag(2.6, '🎁 PARCELADO EM 12X', y=300, cls='red')])
add(at('o diego ficou'), 'shopping', cam=CLOSE(0.4, -0.2), dof=9, punch=[0.9], shake=[0.9],
    actors=[A('d', DIEGO, [-0.2, 0.4], s=dict(expr='furious'))], ov=[tag(0.9, 'RAIVA 😡', y=1650, cls='red')])
add(at('depois ficou'), 'shopping', cam=CLOSE(0.4, -0.2), dof=9,
    actors=[A('d', DIEGO, [-0.2, 0.4], s=dict(expr='sad', arms='cover'))], ov=[tag(1.0, 'VERGONHA 😳', y=1650, cls='yel')])
add(at('depois sentou'), 'gamer', tr='whip', cam=cam([0, 2.1, 6.0], [0, 2.05, 5.2], [0, 1.6, 0.4]), dof=8,
    actors=[D(expr='neutral', look=[0, 1])], ov=[dict(kind='receipt', t0=0.4, y=1400, items=[['DELIVERY', '640,00'], ['JOGOS', '780,00'], ['PRESENTE', '420,00'], ['OUTROS', '160,00']])])
add(at('pela primeira'), 'gamer', cam=CLOSE(0.6), dof=10, punch=[2.9],
    actors=[D(expr='surprise')], ov=[tag(2.9, 'DÍVIDA: R$ 2.000', y=300, cls='red')])
add(at('cortou'), 'gamer', cam=cam([0.6, 2.1, 6.0], [0.6, 2.05, 5.2], [0.6, 1.6, 0.4]), dof=8,
    actors=[A('d', DIEGO, [1.0, 0.4], s=dict(expr='happy', arms='hips'))], ov=[dict(kind='checks', t0=0.1, x=540, y=1450, items=['Cortou o delivery', 'Vendeu os jogos', 'Pagou a fatura'])])
add(at('um dia'), 'rodoviaria', tr='whip', cam=cam([0, 2.2, 6.4], [0, 2.1, 5.4], [0, 1.7, 0.2]), dof=6,
    actors=[D(expr='smile', arms='phone', prop='phone')], ov=[dict(kind='phone', state='custom', t0=0.6, body=CALL, x=780, y=600, scale=0.45, rot=6)])
add(at('tenho certeza'), 'rodoviaria', cam=CLOSE(0.6), dof=9,
    actors=[D(expr='happy', arms='phone', prop='phone')], ov=[tag(1.4, '🎫 PASSAGEM PRA VER A MÃE', y=1650, cls='yel')])
add(at('o cartão respondeu'), 'rodoviaria', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, punch=[1.2],
    actors=[D(expr='happy')], ov=[dict(kind='phone', state='custom', t0=1.0, y=880, body='<div style="font-size:180px;color:#3ad86a;font-weight:900;margin-top:80px">✓</div><div style="font-size:64px;color:#fff;font-weight:900">APROVADO</div><div style="font-size:44px;color:#cde;margin-top:30px">Boa viagem 🚌</div>')])
add(at('nesse mundo', 2), 'rodoviaria', tr='whip', ease='io', cam=cam([0, 2.8, 13.0], [0, 2.5, 10.5], [0, 1.8, -1]), dof=3,
    actors=[A('d', DIEGO, [0, 0.4], s=dict(expr='happy', arms='wave')), A('l', LIA, [-2.0, -0.6], s=dict(expr='smile', arms='wave'), pop=0.6), A('v', VEND, [2.1, -0.8], s=dict(expr='happy'), pop=1.0)])
add(at('alguém sempre'), 'rodoviaria', cam=cam([0, 2.0, 5.0], [0, 1.95, 4.2], [0, 1.75, 0.4]), dof=9, punch=[0.8],
    actors=[A('d', DIEGO, [0, 0.4], s=dict(expr='closed', mouth='grin', arms='up'))], ov=[tag(0.8, 'PERGUNTE ANTES 💳', y=300, cls='yel')])
END = 70.64 + 1.0
for k, s in enumerate(S):
    b = S[k + 1]['start'] if k + 1 < len(S) else END
    s['dur'] = (round(b * FPS) - round(s['start'] * FPS)) / FPS; s['name'] = f"s{k:02d}"
    if k + 1 < len(S) and S[k + 1].get('tr') == 'whip': s['trOut'] = 'whip'
bat, cur, acc = [], [], 0
for s in S:
    cur.append(s); acc += s['dur']
    if acc > 10: bat.append(cur); cur, acc = [], 0
if cur: bat.append(cur)
for i, b in enumerate(bat): json.dump(dict(shots=b), open(f'e36_b{i}.json', 'w'))
json.dump(dict(shots=S), open('shots36.json', 'w'))
print(len(S), len(bat), [round(sum(x['dur'] for x in b), 2) for b in bat], min(s['dur'] for s in S))
