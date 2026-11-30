import json, sys
sys.path.insert(0, '.'); from cast import *
FPS = 30
W = json.load(open('../../ep38/timing2.json'))['words']
def at(phrase, n=1):
    ws = phrase.split(); c = 0
    for i in range(len(W) - len(ws) + 1):
        if all(W[i + k]['text'].lower().strip('.,?:"') == ws[k] for k in range(len(ws))):
            c += 1
            if c == n: return W[i]['start']
    raise SystemExit('nf ' + phrase)
def A(id, ch, at_, **k): return dict(id=id, ch=ch, at=at_, **k)
def cam(p0, p1, t0, f=38, t1=None): d = dict(p0=p0, p1=p1, t0=t0, f0=f); d.update({'t1': t1} if t1 else {}); return d
def tag(t0, html, x=540, y=170, cls='', rot=-3): return dict(t0=t0, x=x, y=y, cls=cls, html=html, rot=rot)
S = []
def add(st, env, **k): k['env'] = env; k['start'] = st; S.append(k)
CLOSE = lambda z=0.6, x=0: cam([x, 1.95, 4.3 + z], [x, 1.93, 3.7 + z], [x, 1.82, z])
def chat(msgs, who='Ex 💔', extra=''):
    b = f'<div style="font-size:40px;color:#fff;font-weight:800;margin:0 0 26px">💬 {who}</div>'
    for m, mine in msgs:
        b += f'<div style="background:{"#d8fdd2" if mine else "#ffffff"};color:#141010;border-radius:26px;margin:12px {"30px 14px 70px" if mine else "70px 14px 30px"};padding:18px;font-size:36px;font-weight:700;text-align:left">{m}</div>'
    return dict(kind='phone', state='custom', body=b + extra)
def PH(t0, d, **k): d = dict(d); d.update(t0=t0, **k); return d
B = lambda **s: A('b', BRUNO, [0, 0.6], s=s)
NT = '#c8c8e8'
add(0.0, 'loft', ease='io', cam=cam([0, 2.1, 6.4], [0, 2.0, 5.2], [0, 1.6, 0.4]), dof=6, tint=NT,
    actors=[B(expr='neutral', arms='phone', prop='phone')], ov=[tag(0.9, '📱 O CELULAR RESPONDE SOZINHO', y=170, cls='yel')])
add(at('o celular respondia'), 'loft', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, tint=NT, punch=[0.6],
    actors=[], ov=[PH(0.0, dict(kind='phone', state='custom', body='<div style="font-size:160px;margin-top:120px">🤖</div><div style="font-size:46px;color:#fff;font-weight:800;margin-top:30px">RESPOSTA<br>AUTOMÁTICA</div><div style="font-size:36px;color:#9ad0ff;margin-top:20px">ativada para: Ex</div>'), y=880)])
add(at('era meia-noite'), 'loft', tr='whip', cam=cam([0.4, 2.0, 5.0], [0.4, 1.95, 4.2], [0.4, 1.4, -3.2]), dof=5, tint=NT,
    actors=[A('b', BRUNO, [0.6, -3.2], roll=1.5708, y=1.55, s=dict(expr='tired', arms='phone', prop='phone'))], ov=[tag(0.2, '🕛 00:00', y=170, cls='blue'), dict(kind='zzz', t0=0.4, x=420, y=1000)])
add(at('quando chegou'), 'loft', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, tint=NT, punch=[0.8], shake=[0.8],
    actors=[], ov=[PH(0.3, chat([['tô com saudade 🥺', False]]), y=880)])
add(at('o coração'), 'loft', cam=CLOSE(0.6), dof=10, tint=NT, shake=[0.3, 0.7, 1.1, 1.5],
    actors=[B(expr='surprise')], ov=[tag(0.4, '💓 TUM TUM', y=1650, cls='red')])
add(at('antes de'), 'loft', cam=cam([0.3, 2.0, 4.6], [0.3, 1.98, 4.0], [0.1, 1.85, 0.6]), dof=9, tint=NT,
    actors=[B(expr='worried', arms='phone', prop='phone')], ov=[tag(0.8, '⌨️ DIGITANDO SOZINHO...', y=1650, cls='blue')])
add(at('saudade de'), 'loft', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, tint=NT, punch=[0.1],
    actors=[], ov=[PH(0.0, chat([['tô com saudade 🥺', False], ['Saudade de quê? De me deixar sozinho no aniversário da minha mãe? 🙄', True]]), y=880)])
add(at('o bruno jogou'), 'loft', cam=cam([0, 2.1, 6.0], [0, 2.05, 5.2], [0, 1.6, 0.4]), dof=7, tint=NT, shake=[0.6],
    actors=[B(expr='surprise', arms='up')], ov=[tag(0.6, '📱💨 NO SOFÁ', y=170, cls='yel')])
add(at('na semana'), 'loft', tr='whip', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, tint=NT, punch=[2.9],
    actors=[], ov=[tag(0.1, 'SEMANA SEGUINTE', y=170, cls='blue'), PH(1.3, chat([['você me bloqueou? 🤨', False]]), y=900)])
add(at('e o celular'), 'loft', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, tint=NT, punch=[1.6], shake=[1.6],
    actors=[], ov=[PH(0.0, chat([['você me bloqueou? 🤨', False], ['Não. Eu me desbloqueei de você. ✌️', True]]), y=880)])
add(at('no bar'), 'boteco', tr='whip', ease='io', cam=cam([0, 2.4, 8.4], [0, 2.2, 7.0], [0, 1.6, -1]), dof=4,
    actors=[A('g', GUS, [-1.6, -0.8], s=dict(expr='happy', mouth='grin', look=[1, 0])), A('p', PEDRO, [1.7, -0.9], s=dict(expr='happy', look=[-1, 0])), A('b', BRUNO, [0, -0.4], s=dict(expr='smile', arms='phone', prop='phone'))], ov=[tag(0.8, 'KKKKKKKK 😂', y=170, cls='yel')])
add(at('um deles'), 'boteco', cam=cam([1.6, 2.4, 2.8], [1.6, 2.38, 2.3], [1.7, 2.2, -0.9]), dof=10,
    actors=[A('p', PEDRO, [1.7, -0.9], s=dict(expr='happy', arms='wave'), talk=[[0.9, 3.2]])], ov=[tag(1.4, '🏆 MERECE UM PRÊMIO', y=1650, cls='yel')])
add(at('mas o bruno'), 'boteco', cam=cam([0, 1.95, 3.4], [0, 1.93, 2.9], [0, 1.82, -0.4]), dof=10,
    actors=[A('b', BRUNO, [0, -0.4], s=dict(expr='neutral', look=[0, 1]))])
add(at('o celular dizia'), 'boteco', cam=cam([0.2, 1.95, 3.0], [0.2, 1.94, 2.6], [0, 1.85, -0.4]), dof=11,
    actors=[A('b', BRUNO, [0, -0.4], s=dict(expr='sad'))], ov=[tag(1.2, 'O QUE ELE NÃO TINHA', y=170, rot=-2), tag(2.6, 'CORAGEM DE DIZER', y=1650, cls='red', rot=3)])
add(at('na terceira'), 'loft', tr='whip', cam=cam([0, 2.1, 6.0], [0, 2.05, 5.0], [0, 1.6, 0.4]), dof=7, tint=NT, punch=[1.6],
    actors=[B(expr='angry', arms='phone', prop='phone')], ov=[tag(0.2, '3ª MENSAGEM', y=170, cls='blue'), tag(1.6, '✋ ELE PEGOU ANTES', y=1650, cls='yel')])
add(at('respirou'), 'loft', cam=CLOSE(0.6), dof=10, tint=NT,
    actors=[B(expr='closed')], ov=[tag(0.6, '😮‍💨', y=170)])
add(at('te desejo'), 'loft', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, tint=NT,
    actors=[], ov=[PH(0.0, chat([['saudade de nós 💔', False], ['Te desejo coisas boas, mas eu não volto.', True]], extra='<div style="color:#3ad86a;font-size:34px;font-weight:900;margin-top:24px">✍️ escrito por você</div>'), y=880)])
add(at('o celular não'), 'loft', cam=cam([0, 1.95, 4.4], [0, 1.93, 3.8], [0, 1.82, 0.6]), dof=10, tint=NT,
    actors=[B(expr='smile', arms='phone', prop='phone')], ov=[tag(1.0, '🤖 ...', y=170)])
add(at('naquela noite'), 'varanda', tr='whip', ease='io', cam=cam([0, 2.3, 7.0], [0, 2.1, 5.6], [0, 1.6, -2]), dof=3,
    actors=[A('b', BRUNO, [0, -2.0], s=dict(expr='closed', mouth='smile', arms='hold'))], ov=[tag(1.2, '🌃 A CIDADE', y=170, cls='blue')])
add(at('e dormiu'), 'loft', cam=cam([0.4, 2.0, 5.0], [0.4, 1.95, 4.2], [0.4, 1.4, -3.2]), dof=5, tint=NT,
    actors=[A('b', BRUNO, [0.6, -3.2], roll=1.5708, y=1.55, s=dict(expr='closed', mouth='smile'))], ov=[dict(kind='zzz', t0=0.2, x=420, y=1000), tag(1.0, '😴 TRANQUILO', y=1650, cls='green')])
add(at('nesse mundo', 2), 'varanda', tr='whip', cam=cam([0, 2.0, 2.6], [0, 1.98, 2.0], [0, 1.82, -2]), dof=8,
    actors=[A('b', BRUNO, [0, -2.0], s=dict(expr='smile', arms='pray'))], ov=[tag(1.6, '❤️ PROTEGEU O CORAÇÃO', y=170, cls='red')])
add(at('até o dia'), 'varanda', cam=cam([0, 2.0, 2.2], [0, 1.98, 1.6], [0, 1.82, -2]), dof=9, punch=[2.1],
    actors=[A('b', BRUNO, [0, -2.0], s=dict(expr='happy', arms='hips'))], ov=[tag(2.1, '💪 SE PROTEGER SOZINHO', y=170, cls='yel')])
END = 67.36 + 1.0
for k, s in enumerate(S):
    b = S[k + 1]['start'] if k + 1 < len(S) else END
    s['dur'] = (round(b * FPS) - round(s['start'] * FPS)) / FPS; s['name'] = f"s{k:02d}"
    if k + 1 < len(S) and S[k + 1].get('tr') == 'whip': s['trOut'] = 'whip'
bat, cur, acc = [], [], 0
for s in S:
    cur.append(s); acc += s['dur']
    if acc > 8: bat.append(cur); cur, acc = [], 0
if cur: bat.append(cur)
for i, b in enumerate(bat): json.dump(dict(shots=b), open(f'e38_b{i}.json', 'w'))
json.dump(dict(shots=S), open('shots38.json', 'w'))
print(len(S), len(bat), [round(sum(x['dur'] for x in b), 2) for b in bat], min(s['dur'] for s in S))
