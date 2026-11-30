import json, sys
sys.path.insert(0, '.'); from cast import *
FPS = 30
W = json.load(open('../../ep34/timing2.json'))['words']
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
CLOSE = lambda z=0.6: cam([0, 1.95, 4.3 + z], [0, 1.93, 3.7 + z], [0, 1.82, z])
def bia(fh=None, expr='surprise', **k): s = dict(expr=expr, **k); s.update({'forehead': fh} if fh else {}); return A('b', BIA, [0, 0.6], s=s)
PHONE = lambda t0, body, **k: dict(kind='phone', state='custom', t0=t0, body=body, **k)
def shop(title, price, btn='COMPRAR'): return f'<div style="background:#fff;margin:10px 26px;border-radius:30px;padding:24px;text-align:center"><div style="font-size:120px">{title}</div><div style="font-size:44px;font-weight:800;color:#141010">R$ {price}</div><div style="background:#e8342e;color:#fff;font-size:30px;font-weight:900;border-radius:16px;margin:10px 40px;padding:4px">-70% HOJE</div></div><div class="pbtn" style="background:#2ab86a;margin:30px 50px;font-size:46px">{btn}</div>'
add(0.0, 'vila', ease='io', cam=cam([0, 2.4, 12], [0, 2.1, 9.5], [0, 1.6, 0]), dof=2,
    actors=[A('b', BIA, [0, 0.8], s=dict(expr='happy', arms='bag', prop='bag')), A('p1', PASS1, [-2.0, -0.5], s=dict(expr='neutral', arms='bag', prop='bag', bagColor='#5ab8e8'), ph=0.5), A('p2', COL1, [2.0, -0.8], s=dict(expr='smile', arms='bag', prop='bag', bagColor='#e86a9a'), ph=1.0)],
    ov=[tag(0.8, 'COMPRA POR IMPULSO 🛍️', y=300, cls='yel')])
add(at('aparecia'), 'vila', cam=CLOSE(0.8), dof=9, punch=[1.3], shake=[1.3],
    actors=[A('b', BIA, [0, 0.8], s=dict(expr='surprise', forehead='IMPULSO', look=[0, -1]))])
add(at('a bia'), 'quarto', tr='whip', cam=cam([0, 2.0, 5.6], [0, 1.95, 4.8], [0, 1.6, 0.6]), dof=7, tint='#8a90c8',
    actors=[A('b', BIA_PJ, [0, 0.6], s=dict(expr='sly', arms='phone', prop='phone', phoneGlow='#e8f4ff', look=[1, 1]))], ov=[tag(0.4, '🕑 02:00', y=300, cls='blue')])
add(at('só porque'), 'quarto', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, tint='#8a90c8', punch=[0.85],
    actors=[A('b', BIA_PJ, [0, 0.6], s=dict(expr='happy'))], ov=[PHONE(0.0, shop('🎧', '199,90'), y=880)])
add(at('acordou'), 'quarto_dia', tr='whip', cam=CLOSE(0.6), dof=9, punch=[1.12], shake=[1.12],
    actors=[A('b', BIA_PJ, [0, 0.6], s=dict(expr='surprise', forehead='FONE QUE|NÃO PRECISAVA'))])
add(at('escrito'), 'quarto_dia', cam=cam([0.2, 2.2, 3.6], [0.2, 2.2, 3.2], [0, 2.05, 0.6]), dof=10,
    actors=[A('b', BIA_PJ, [0, 0.6], s=dict(expr='worried', forehead='FONE QUE|NÃO PRECISAVA', arms='cover'))], ov=[tag(0.3, 'LETRAS GIGANTES 😱', y=1650, cls='red')])
add(at('no ônibus'), 'onibus', tr='whip', cam=cam([0, 2.2, 7.2], [0, 2.1, 6.0], [0, 1.7, -1]), dof=5,
    actors=[A('b', BIA, [0, -0.6], s=dict(expr='worried', forehead='FONE QUE|NÃO PRECISAVA')), A('p1', PASS1, [-1.5, -1.6], s=dict(expr='happy', look=[1, 0])), A('p2', PASS2, [1.5, -1.8], s=dict(expr='grin' if False else 'happy', look=[-1, 0]), ph=0.6)],
    ov=[tag(0.8, '👀 TODO MUNDO LEU', y=300, cls='yel')])
add(at('no trabalho'), 'escritorio', cam=cam([0, 2.4, 6.6], [0, 2.3, 5.6], [0, 1.9, 0]), dof=6,
    actors=[A('ch', CHEFE, [0.9, -0.2], s=dict(expr='sly', look=[-1, -1])), A('b', BIA, [-0.8, 0.2], s=dict(expr='worried', forehead='FONE QUE|NÃO PRECISAVA', look=[1, 0]))])
add(at('a mãe'), 'cozinha', cam=cam([0, 2.3, 7.0], [0, 2.2, 6.0], [0, 1.7, -0.4]), dof=5,
    actors=[A('m', MAE_BIA, [0.9, -0.9], s=dict(expr='happy', gest=1), talk=[[0.0, 2.9]]), A('b', BIA, [-0.8, -0.5], s=dict(expr='worried', forehead='FONE QUE|NÃO PRECISAVA', arms='cover'))],
    props=[dict(id='t', kind='table', w=4.4, h=2.1, at=[0, 0, 0.5], plates=2)], ov=[tag(1.6, 'ALMOÇO DE DOMINGO 🍗', y=300, cls='yel')])
add(at('no outro dia'), 'vila', tr='whip', cam=cam([0, 2.0, 7.6], [0, 1.95, 6.4], [0, 1.5, 0.5]), dof=5,
    actors=[A('b', BIA, [0, 0.5], s=dict(expr='happy', arms='bag', prop='bag', bagColor='#2a2a30'))], ov=[tag(0.2, 'DIA 2', y=280, cls='blue')])
add(at('tênis repetido'), 'vila', cam=CLOSE(0.5), dof=9, punch=[0.0], shake=[0.0],
    actors=[A('b', BIA, [0, 0.5], s=dict(expr='surprise', forehead='TÊNIS|REPETIDO'))], ov=[tag(0.4, '👟 = 👟', y=1650, cls='yel', rot=4)])
add(at('depois veio'), 'quarto_dia', tr='whip', cam=cam([0.6, 2.0, 4.6], [0.5, 2.0, 4.2], [0.1, 1.85, 0.6]), dof=9, punch=[0.84],
    actors=[A('b', BIA, [0, 0.6], s=dict(expr='worried', forehead='CAPINHA'))], ov=[tag(0.84, '📱 CAPINHA', y=1650, cls='yel')])
add(at('o creme'), 'quarto_dia', cam=cam([-0.6, 2.0, 4.6], [-0.5, 2.0, 4.2], [-0.1, 1.85, 0.6]), dof=9, punch=[0.16],
    actors=[A('b', BIA, [0, 0.6], s=dict(expr='sad', forehead='CREME|NUNCA USADO'))], ov=[tag(0.16, '🧴 CREME', y=1650, cls='yel', rot=3)])
add(at('e o curso'), 'quarto_dia', cam=CLOSE(0.6), dof=9, punch=[0.12],
    actors=[A('b', BIA, [0, 0.6], s=dict(expr='cry', forehead='CURSO|NUNCA ABERTO'))], ov=[tag(0.12, '💻 CURSO ONLINE', y=1650, cls='yel', rot=-4)])
add(at('a testa da'), 'quarto_dia', cam=cam([0, 2.1, 6.0], [0, 2.05, 5.4], [0, 1.6, 0.6]), dof=8,
    actors=[A('b', BIA, [0, 0.6], s=dict(expr='sad'))], ov=[dict(kind='receipt', t0=0.2, y=1420, items=[['FONE', '199,90'], ['TÊNIS', '349,00'], ['CAPINHA', '59,90'], ['CREME', '89,90'], ['CURSO', '297,00']])])
add(at('até que'), 'quarto', tr='whip', cam=cam([0, 2.0, 5.6], [0, 1.95, 4.8], [0, 1.6, 0.6]), dof=7, tint='#8a90c8',
    actors=[A('b', BIA_PJ, [0, 0.6], s=dict(expr='smile', arms='phone', prop='phone', phoneGlow='#e8f4ff', look=[1, 1]))],
    ov=[tag(0.2, '🌙 UMA NOITE', y=280, cls='blue'), PHONE(1.2, shop('👗', '289,00', 'FINALIZAR'), x=760, y=760, scale=0.6, rot=6)])
add(at('e parou'), 'quarto', cam=CLOSE(0.6), dof=10, tint='#9aa0d0', punch=[0.0],
    actors=[A('b', BIA_PJ, [0, 0.6], s=dict(expr='surprise', sway=0))])
add(at('pensou'), 'quarto', cam=cam([0.3, 2.0, 4.8], [0.3, 1.98, 4.2], [0.1, 1.85, 0.6]), dof=10, tint='#9aa0d0',
    actors=[A('b', BIA_PJ, [0, 0.6], s=dict(expr='worried', look=[1, -1]))], ov=[tag(0.7, 'EU PRECISO DISSO? 🤔', y=290, cls='yel'), tag(2.4, 'OU SÓ QUERO SENTIR ALGO?', y=1660, rot=3)])
add(at('fechou'), 'quarto', cam=cam([0.3, 2.4, 7.0], [0.3, 2.3, 6.2], [0.3, 1.2, 0]), dof=6, tint='#8a90c8',
    actors=[A('l', BIA_PJ, [0.2, 0.1], roll=1.5708, y=1.25, s=dict(expr='closed', mouth='smile'))], props=[dict(id='bed', kind='bed', w=3.4, h=1.6, at=[0.5, 0, 0.4])],
    ov=[dict(kind='phone', state='ok', label='APP FECHADO', time='02:15', t0=0.0, x=760, y=560, scale=0.45, rot=-6), dict(kind='zzz', t0=1.2, x=330, y=1100)])
add(at('no outro dia', 2), 'quarto_dia', tr='whip', cam=CLOSE(0.6), dof=9, punch=[2.4],
    actors=[A('b', BIA, [0, 0.6], s=dict(expr='happy'))], ov=[tag(2.4, 'TESTA LIMPA ✨', y=1650, cls='green')])
add(at('no fim do'), 'quarto_dia', cam=cam([0, 2.0, 5.6], [0, 1.95, 4.8], [0, 1.6, 0.6]), dof=12, punch=[1.0],
    actors=[A('b', BIA, [0, 0.6], s=dict(expr='happy', arms='up'))], ov=[dict(kind='phone', state='custom', t0=0.6, y=820, scale=0.9, body='<div style="font-size:50px;color:#cde;margin-top:40px">SALDO</div><div style="font-size:84px;font-weight:900;color:#3ad86a;white-space:nowrap">+R$ 1.240</div><div style="font-size:150px;margin-top:40px">💰</div>')])
add(at('e ela usou'), 'praia', tr='whip', ease='io', cam=cam([0, 2.4, 11], [0, 2.1, 8.5], [0, 1.7, 0]), dof=2,
    actors=[A('b', BIA, [0, 0.6], s=dict(expr='happy', arms='up'))], ov=[tag(0.6, '✈️ VIAGEM DOS SONHOS', y=300, cls='yel')])
add(at('na volta'), 'praia', cam=CLOSE(0.6), dof=9, punch=[2.0], shake=[2.0],
    actors=[A('b', BIA, [0, 0.6], s=dict(expr='happy', forehead='VALEU CADA|CENTAVO', foreheadColor='#1aa84a'))])
add(at('nesse mundo', 2), 'vila', tr='whip', ease='io', cam=cam([0.3, 2.7, 15.5], [0.3, 2.3, 12.0], [0.3, 1.6, 0]), dof=1.8,
    actors=[A('b', BIA, [0.0, 0.8], s=dict(expr='happy', arms='wave')), A('p1', PASS1, [-2.0, -0.2], s=dict(expr='smile'), pop=0.4), A('m', MAE_BIA, [2.0, -0.4], s=dict(expr='smile', arms='wave'), pop=0.8), A('ch', CHEFE, [3.6, -1.4], s=dict(expr='smile'), pop=1.2)])
add(at('só o que'), 'vila', cam=cam([0, 2.0, 5.0], [0, 1.95, 4.2], [0, 1.75, 0.6]), dof=9, punch=[1.0],
    actors=[A('b', BIA, [0, 0.6], s=dict(expr='closed', mouth='grin'))], ov=[tag(1.0, 'SÓ O QUE FAZ FALTA ❤️', y=300, cls='yel')])
END = 69.12 + 1.0
for k, s in enumerate(S):
    b = S[k + 1]['start'] if k + 1 < len(S) else END
    s['dur'] = (round(b * FPS) - round(s['start'] * FPS)) / FPS; s['name'] = f"s{k:02d}"
    if k + 1 < len(S) and S[k + 1].get('tr') == 'whip': s['trOut'] = 'whip'
bat, cur, acc = [], [], 0
for s in S:
    cur.append(s); acc += s['dur']
    if acc > 10: bat.append(cur); cur, acc = [], 0
if cur: bat.append(cur)
for i, b in enumerate(bat): json.dump(dict(shots=b), open(f'e34_b{i}.json', 'w'))
json.dump(dict(shots=S), open('shots34.json', 'w'))
print(len(S), len(bat), [round(sum(x['dur'] for x in b), 2) for b in bat], min(s['dur'] for s in S))
