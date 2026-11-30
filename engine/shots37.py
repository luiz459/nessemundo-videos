import json, sys
sys.path.insert(0, '.'); from cast import *
FPS = 30
W = json.load(open('../../ep37/timing2.json'))['words']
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
def chat(who, msgs):
    b = f'<div style="font-size:40px;color:#fff;font-weight:800;margin:0 0 30px">💬 {who}</div>'
    for m, mine in msgs:
        b += f'<div style="background:{"#d8fdd2" if mine else "#ffffff"};color:#141010;border-radius:26px;margin:14px {"30px 14px 80px" if mine else "80px 14px 30px"};padding:20px;font-size:40px;font-weight:700;text-align:left">{m}' + ('<div style="text-align:right;color:#1a8aff;font-size:34px;font-weight:900">✓✓</div>' if mine else '') + '</div>'
    return dict(kind='phone', state='custom', body=b)
def PH(t0, d, **k): d = dict(d); d.update(t0=t0, **k); return d
J = lambda **s: A('j', JULIA, [0, 0.6], s=s)
add(0.0, 'julia_quarto', ease='io', cam=cam([0, 2.1, 6.4], [0, 2.0, 5.2], [0, 1.6, 0.4]), dof=6,
    actors=[J(expr='worried', arms='phone', prop='phone')], ov=[tag(0.9, 'VISUALIZOU E NÃO RESPONDEU', y=300, cls='yel')])
add(at('ficava'), 'role', cam=CLOSE(0.6), dof=10, punch=[1.2], shake=[1.2],
    actors=[A('c', CRUSH, [0, 0.6], s=dict(expr='surprise', ticks=2))], ov=[tag(1.2, '🔵 TRACINHO AZUL', y=1650, cls='blue')])
add(at('a júlia'), 'julia_quarto', tr='whip', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, punch=[2.2],
    actors=[J(expr='smile')], ov=[PH(0.4, chat('Crush 😍', [['oi, sumido 👀', True]]), y=860)])
add(at('duas horas'), 'role', tr='whip', ease='io', cam=cam([0, 2.4, 9.0], [0, 2.2, 7.4], [0, 1.6, -1]), dof=3,
    actors=[A('a', AMIGA, [-1.8, -1.2], s=dict(expr='happy')), A('p', PASS1, [1.9, -1.4], s=dict(expr='smile', arms='cup', prop='cup')), A('c', CRUSH, [0, -0.4], s=dict(expr='neutral', ticks=2), pop=0.8)], ov=[tag(0.2, '⏰ 2 HORAS DEPOIS', y=280, cls='blue')])
add(at('com dois'), 'role', cam=cam([0, 1.95, 4.6], [0, 2.05, 3.6], [0, 2.0, -0.4]), dof=10, punch=[0.4], shake=[0.4],
    actors=[A('c', CRUSH, [0, -0.4], s=dict(expr='neutral', ticks=2))], ov=[tag(0.4, '✓✓ VISUALIZOU', y=1650, cls='blue', rot=3)])
add(at('todo mundo viu'), 'role', cam=cam([0, 2.2, 7.0], [0, 2.1, 6.2], [0, 1.6, -0.6]), dof=6,
    actors=[A('a', AMIGA, [-1.4, -1.0], s=dict(expr='happy', arms='point', look=[1, 0])), A('p', PASS1, [1.5, -1.1], s=dict(expr='happy', arms='pointL', look=[-1, 0])), A('c', CRUSH, [0, -0.4], s=dict(expr='worried', ticks=2))], ov=[tag(0.3, '👀 TODO MUNDO VIU', y=300, cls='yel')])
add(at('ele ficou'), 'role', cam=CLOSE(0.2), dof=10, punch=[1.9],
    actors=[A('c', CRUSH, [0, 0.2], s=dict(expr='worried', ticks=2, tickBig=False))], ov=[tag(0.3, '😳🔴', y=300), tag(1.9, 'AINDA MAIS AZUIS 🔵🔵', y=1650, cls='blue')])
add(at('no grupo'), 'jantar', tr='whip', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, punch=[3.5],
    actors=[], ov=[PH(0.0, dict(kind='phone', state='custom', body='<div style="font-size:40px;color:#fff;font-weight:800;margin-bottom:30px">👨‍👩‍👧‍👦 FAMÍLIA</div><div style="background:#fff;border-radius:26px;margin:0 30px;padding:20px;font-size:42px;font-weight:700;color:#141010;text-align:left">Tia Neide:<br>Bom dia! 🌻🌻</div><div style="color:#9ad0ff;font-size:40px;font-weight:900;margin-top:50px">👁️ Visto por 20</div><div style="color:#fff;font-size:36px;margin-top:10px">0 respostas</div>'), y=880)])
add(at('no almoço'), 'jantar', ease='io', cam=cam([0, 2.6, 8.4], [0, 2.4, 7.0], [0, 1.6, -0.8]), dof=4,
    actors=[A('t', TIA, [0, -1.6], s=dict(expr='sad')), A('p1', PRIMO1, [-1.8, -0.8], s=dict(expr='worried', ticks=2)), A('p2', PRIMO2, [1.8, -0.8], s=dict(expr='worried', ticks=2)), A('p3', PRIMO3, [-0.7, -0.4], s=dict(expr='surprise', ticks=2)), A('j', JULIA, [0.8, -0.4], s=dict(expr='sly', ticks=2))],
    props=[dict(id='t', kind='table', w=5.2, h=2.2, at=[0, 0, 0.6], plates=5)], ov=[tag(0.4, '🍗 ALMOÇO DE DOMINGO', y=300, cls='yel')])
add(at('vinte rostos'), 'jantar', ease='lin', cam=cam([-1.8, 1.9, 3.6], [1.8, 1.9, 3.6], [-1.8, 1.7, -0.8], 38, t1=[1.8, 1.7, -0.8]), dof=8,
    actors=[A('p1', PRIMO1, [-1.8, -0.8], s=dict(expr='worried', ticks=2)), A('p3', PRIMO3, [-0.7, -0.4], s=dict(expr='surprise', ticks=2)), A('j', JULIA, [0.8, -0.4], s=dict(expr='sly', ticks=2)), A('p2', PRIMO2, [1.8, -0.8], s=dict(expr='worried', ticks=2))], ov=[tag(0.3, '🔵 x 20', y=300, cls='blue')])
add(at('o chefe'), 'coworking', tr='whip', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14,
    actors=[], ov=[PH(0.0, dict(kind='phone', state='custom', body='<div style="font-size:40px;color:#fff;font-weight:800;margin-bottom:30px">💼 Chefe</div><div style="background:#fff;border-radius:26px;margin:0 30px;padding:20px;font-size:40px;font-weight:700;color:#141010;text-align:left">Alguém pode ver isso urgente?</div><div style="color:#cde;font-size:36px;margin-top:20px">Sábado, 23:40</div><div style="color:#9ad0ff;font-size:40px;font-weight:900;margin-top:40px">✓✓ Visto por todos</div>'), y=880)])
add(at('na segunda-feira'), 'coworking', ease='io', cam=cam([0, 2.4, 8.4], [0, 2.2, 7.0], [0, 1.6, -1]), dof=4,
    actors=[A('ch', CHEFA, [0, -1.6], s=dict(expr='angry', arms='hips')), A('p1', PASS1, [-2.0, -0.6], s=dict(expr='worried', ticks=2)), A('c2', COL2, [2.0, -0.7], s=dict(expr='worried', ticks=2)), A('c1', COL1, [-0.8, 0.0], s=dict(expr='surprise', ticks=2)), A('a', AMIGA, [0.9, 0.0], s=dict(expr='sad', ticks=2))],
    ov=[tag(0.3, 'SEGUNDA-FEIRA', y=280, cls='blue'), tag(1.8, '🔵 BANDO DE SMURFS', y=1650, cls='blue', rot=3)])
add(at('mas a pior'), 'julia_quarto', tr='whip', cam=CLOSE(0.6), dof=9, punch=[1.1],
    actors=[J(expr='worried')], ov=[tag(1.1, 'A PIOR FOI A JÚLIA', y=1650, cls='red')])
add(at('ela tinha'), 'julia_quarto', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, punch=[2.6],
    actors=[J(expr='sad')], ov=[PH(0.0, dict(kind='phone', state='custom', body='<div style="font-size:40px;color:#fff;font-weight:800;margin-bottom:30px">💬 Mãe ❤️</div><div style="background:#fff;border-radius:26px;margin:0 30px;padding:20px;font-size:40px;font-weight:700;color:#141010;text-align:left">Filha, tá tudo bem? Saudade 🥺</div><div style="color:#ffd23a;font-size:44px;font-weight:900;margin-top:40px">há 3 dias</div><div style="color:#9ad0ff;font-size:36px;margin-top:10px">✓✓ visualizada</div>'), y=880)])
add(at('quando se'), 'banheiro', tr='whip', cam=cam([0, 2.1, 4.4], [0, 2.1, 3.6], [0, 2.0, -1.4]), dof=6, punch=[2.0], shake=[2.0],
    actors=[A('j', JULIA, [0, -1.4], s=dict(expr='surprise', ticks=1, tickBig=True))], ov=[tag(2.0, 'TRACINHO ENORME 😱', y=1650, cls='blue')])
add(at('ela ligou'), 'julia_quarto', tr='whip', cam=cam([0.3, 1.95, 4.4], [0.3, 1.93, 3.9], [0.1, 1.82, 0.6]), dof=9,
    actors=[J(expr='cry', arms='phone', prop='phone', ticks=1, tickBig=True)], ov=[tag(0.3, '📞 LIGANDO PRA MÃE', y=300, cls='yel')])
add(at('a mãe atendeu'), 'jantar', cam=cam([0, 1.95, 4.2], [0, 1.93, 3.7], [0, 1.82, 0.4]), dof=10,
    actors=[A('m', MAE_J, [0, 0.4], s=dict(expr='cry', mouth='smile', arms='phone', prop='phone'), talk=[[1.4, 4.2]])], ov=[dict(t0=2.4, kind='hearts')])
add(at('naquele dia'), 'julia_quarto', tr='whip', cam=cam([0.6, 2.1, 6.0], [0.6, 2.05, 5.2], [0.6, 1.6, 0.4]), dof=8,
    actors=[A('j', JULIA, [1.0, 0.4], s=dict(expr='happy', arms='phone', prop='phone'))], ov=[dict(kind='checks', t0=0.2, x=540, y=1420, items=['Crush 😏', 'Chefe 💼', 'Mãe ❤️', 'Flor da tia 🌻'])])
add(at('e percebeu'), 'julia_quarto', cam=CLOSE(0.6), dof=10, punch=[1.7],
    actors=[J(expr='closed', mouth='smile')], ov=[tag(1.7, '⏱️ 5 SEGUNDOS', y=300, cls='yel'), tag(3.2, 'O SILÊNCIO MARCA', y=1650, cls='blue', rot=3)])
add(at('nesse mundo', 2), 'jantar', tr='whip', ease='io', cam=cam([0, 2.6, 9.0], [0, 2.4, 7.4], [0, 1.6, -0.8]), dof=4,
    actors=[A('m', MAE_J, [0.0, -1.6], s=dict(expr='love', arms='wave')), A('j', JULIA, [-1.0, -0.4], s=dict(expr='happy')), A('t', TIA, [1.2, -0.8], s=dict(expr='happy', arms='wave'), pop=0.5), A('p3', PRIMO3, [2.2, -0.2], s=dict(expr='happy'), pop=0.9)],
    props=[dict(id='t', kind='table', w=5.2, h=2.2, at=[0, 0, 0.6], plates=4)], ov=[dict(t0=0.6, kind='hearts')])
add(at('nem de'), 'jantar', cam=cam([0, 1.95, 4.4], [0, 1.93, 3.8], [0, 1.8, 0.4]), dof=10, punch=[0.4],
    actors=[A('j', JULIA, [0, 0.4], s=dict(expr='closed', mouth='grin'))], ov=[tag(0.4, 'RESPONDE QUEM VOCÊ AMA ❤️', y=300, cls='yel')])
END = 68.8 + 1.0
for k, s in enumerate(S):
    b = S[k + 1]['start'] if k + 1 < len(S) else END
    s['dur'] = (round(b * FPS) - round(s['start'] * FPS)) / FPS; s['name'] = f"s{k:02d}"
    if k + 1 < len(S) and S[k + 1].get('tr') == 'whip': s['trOut'] = 'whip'
bat, cur, acc = [], [], 0
for s in S:
    cur.append(s); acc += s['dur']
    if acc > 8: bat.append(cur); cur, acc = [], 0
if cur: bat.append(cur)
for i, b in enumerate(bat): json.dump(dict(shots=b), open(f'e37_b{i}.json', 'w'))
json.dump(dict(shots=S), open('shots37.json', 'w'))
print(len(S), len(bat), [round(sum(x['dur'] for x in b), 2) for b in bat], min(s['dur'] for s in S))
