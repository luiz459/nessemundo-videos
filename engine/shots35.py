import json, sys
sys.path.insert(0, '.'); from cast import *
FPS = 30
W = json.load(open('../../ep35/timing2.json'))['words']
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
PIX = '<div style="font-size:44px;color:#3ad8c8;font-weight:900;margin-top:30px">◆ PIX</div>'
add(0.0, 'cidade', ease='io', cam=cam([0, 2.2, 9.5], [0, 2.0, 7.6], [0, 1.5, 0.5]), dof=4,
    actors=[A('r', RAFA, [0, 0.6], s=dict(expr='neutral', arms='phone', prop='phone'))], ov=[tag(0.9, 'PIX ERRADO = SEM VOLTA', y=300, cls='red')])
add(at('errou um'), 'cidade', cam=CLOSE(0.6), dof=9, punch=[0.0], shake=[0.0],
    actors=[A('r', RAFA, [0, 0.6], s=dict(expr='surprise'))], ov=[tag(1.2, '❌ SEM DEVOLUÇÃO', y=1650, cls='red', rot=3)])
add(at('o rafa ia'), 'apto', tr='whip', cam=cam([0, 2.0, 5.8], [0, 1.95, 5.0], [0, 1.6, 0.6]), dof=7,
    actors=[A('r', RAFA, [0, 0.6], s=dict(expr='neutral', arms='phone', prop='phone', look=[1, 1]))], ov=[tag(0.3, '🏠 ALUGUEL', y=300, cls='yel')])
add(at('mil e'), 'apto', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, punch=[0.0],
    actors=[A('r', RAFA, [0, 0.6], s=dict(expr='neutral'))], ov=[PH(0.0, PIX + '<div style="font-size:100px;font-weight:900;color:#fff;margin-top:120px;white-space:nowrap">R$ 1.200</div>', y=880)])
add(at('digitou'), 'apto', cam=cam([0.4, 2.0, 4.6], [0.4, 1.98, 4.0], [0.1, 1.85, 0.6]), dof=9,
    actors=[A('r', RAFA, [0, 0.6], s=dict(expr='sly', arms='phone', prop='phone', gest=1))], ov=[tag(0.2, '⚡ PRESSA', y=1650, cls='yel')])
add(at('e apertou'), 'apto', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, punch=[0.6], shake=[0.6],
    actors=[A('r', RAFA, [0, 0.6], s=dict(expr='neutral'))], ov=[PH(0.0, PIX + '<div style="font-size:80px;font-weight:900;color:#fff;margin-top:90px">R$ 1.200</div><div class="pbtn" style="background:#3ad8c8;margin:120px 60px 0;font-size:54px">ENVIAR</div>', y=880)])
add(at('na tela'), 'apto', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, punch=[1.3],
    actors=[A('r', RAFA, [0, 0.6], s=dict(expr='neutral'))], ov=[PH(0.4, '<div style="font-size:170px;color:#3ad86a;font-weight:900;margin-top:60px">✓</div><div style="font-size:50px;color:#fff;font-weight:800">PIX ENVIADO</div><div style="font-size:38px;color:#cde;margin-top:40px">para</div><div style="font-size:52px;color:#ffd23a;font-weight:900">MARIA APARECIDA</div>', y=880)])
add(at('ele nunca'), 'apto', cam=CLOSE(0.6), dof=9, punch=[0.3],
    actors=[A('r', RAFA, [0, 0.6], s=dict(expr='surprise'))], ov=[tag(0.3, 'QUEM?? 😳', y=1650, cls='yel', rot=4)])
add(at('ligou'), 'callcenter', tr='whip', cam=cam([0, 2.4, 6.0], [0, 2.35, 5.2], [0, 2.1, 0]), dof=7,
    actors=[A('a', ATEND, [0, 0], s=dict(expr='neutral'))], props=[dict(id='d', kind='desk', w=3.4, h=2.3, at=[0, 0, 0.7])], ov=[tag(0.4, '🏦 BANCO', y=300, cls='blue')])
add(at('sinto muito'), 'callcenter', cam=cam([0, 2.5, 4.0], [0, 2.48, 3.5], [0, 2.4, 0]), dof=10,
    actors=[A('a', ATEND, [0, 0], s=dict(expr='sad'), talk=[[0.0, 1.3], [1.4, 2.5]])])
add(at('errou perdeu'), 'apto', cam=CLOSE(0.6), dof=9, punch=[0.0], shake=[0.0, 0.76],
    actors=[A('r', RAFA, [0, 0.6], s=dict(expr='cry'))], ov=[tag(0.0, 'ERROU, PERDEU.', y=300, cls='red')])
add(at('o rafa foi'), 'periferia', tr='whip', ease='lin', cam=cam([-2.4, 1.6, 7.0], [1.4, 1.6, 7.0], [-2.2, 1.4, 0], 40, t1=[1.6, 1.4, 0]), dof=5,
    actors=[A('r', RAFA, [-3.0, 0.6], to=[2.0, 0.6], t0=0, t1=1.9, s=dict(expr='worried', arms='phone', prop='phone'))], ov=[tag(0.4, '📍 ENDEREÇO', y=300, cls='yel')])
add(at('era uma'), 'periferia', ease='io', cam=cam([0, 3.2, 9.5], [0, 3.6, 7.5], [0, 3.2, -5]), dof=2, punch=[2.2],
    actors=[], ov=[tag(2.2, '🕳️ TELHADO FURADO', y=1650, cls='red')])
add(at('quem abriu'), 'periferia', cam=cam([0, 2.0, 5.2], [0, 2.0, 4.4], [-0.8, 1.6, -2.5]), dof=6,
    actors=[A('c', CIDA, [-1.2, -2.9], s=dict(expr='cry', mouth='smile'), pop=0.4), A('r', RAFA, [0.3, -1.3], s=dict(expr='surprise', look=[-1, 0]))])
add(at('uma senhora'), 'periferia', cam=cam([-1.2, 1.7, 0.8], [-1.2, 1.68, 0.3], [-1.2, 1.6, -2.9]), dof=10,
    actors=[A('c', CIDA, [-1.2, -2.9], s=dict(expr='smile'))], ov=[tag(0.5, '👵 80 ANOS', y=300, cls='yel')])
add(at('ela estava'), 'periferia', cam=cam([-1.2, 1.65, 0.4], [-1.2, 1.64, 0.0], [-1.2, 1.6, -2.9]), dof=10,
    actors=[A('c', CIDA, [-1.2, -2.9], s=dict(expr='cry', mouth='frown'))])
add(at('mas não era'), 'periferia', cam=cam([-1.2, 1.65, 0.0], [-1.2, 1.64, -0.3], [-1.2, 1.6, -2.9]), dof=10,
    actors=[A('c', CIDA, [-1.2, -2.9], s=dict(expr='cry', mouth='grin'))], ov=[dict(t0=0.3, kind='hearts')])
add(at('disse que'), 'periferia', cam=cam([-0.6, 1.9, 2.0], [-0.6, 1.88, 1.4], [-0.8, 1.6, -2.6]), dof=8,
    actors=[A('c', CIDA, [-1.2, -2.9], s=dict(expr='closed', arms='pray'), talk=[[0.0, 4.2]]), A('r', RAFA, [0.4, -1.6], s=dict(expr='sad', look=[-1, 0]))], ov=[tag(1.0, '🙏 ANTES DA CHUVA', y=300, cls='blue')])
add(at('e de manhã'), 'periferia', cam=cam([-1.2, 1.65, 0.6], [-1.2, 1.64, 0.3], [-1.2, 1.6, -2.9]), dof=14, punch=[1.6],
    actors=[A('c', CIDA, [-1.2, -2.9], s=dict(expr='happy'))], ov=[PH(1.0, PIX + '<div style="font-size:60px;color:#fff;margin-top:80px">RECEBIDO</div><div style="font-size:96px;font-weight:900;color:#3ad86a;white-space:nowrap">+R$ 1.200</div>', y=900, scale=0.9)])
add(at('o rafa não'), 'periferia', cam=cam([0.3, 1.95, 2.6], [0.3, 1.93, 2.1], [0.3, 1.82, -1.3]), dof=10,
    actors=[A('r', RAFA, [0.3, -1.3], s=dict(expr='sad', mouth='smile'))], ov=[tag(1.4, 'NÃO TEVE CORAGEM', y=1650, rot=3)])
add(at('ele mesmo'), 'periferia', tr='whip', cam=cam([0, 2.0, 6.0], [0, 1.95, 5.0], [0, 1.6, 0]), dof=6,
    actors=[A('r', RAFA, [0, 0], s=dict(expr='happy', arms='tiles', prop='tiles'))], ov=[tag(0.6, '🧱 TELHAS', y=300, cls='yel')])
add(at('e passou'), 'periferia', ease='io', cam=cam([0, 4.6, 7.5], [0, 5.0, 4.8], [0, 5.2, -5.5]), dof=4,
    actors=[A('r', RAFA, [0.6, -4.84], y=6.35, s=dict(expr='happy', arms='up', gest=1))], ov=[tag(0.5, '☀️ SÁBADO INTEIRO', y=300, cls='yel')])
add(at('no fim'), 'apto', tr='whip', cam=cam([0, 2.1, 6.2], [0, 2.05, 5.4], [0, 1.7, 0.4]), dof=7,
    actors=[A('r', RAFA, [-0.75, 0.4], s=dict(expr='happy', look=[1, 0])), A('p', PASS1, [0.8, 0.2], s=dict(expr='happy', arms='wave', look=[-1, 0]))], ov=[tag(0.5, '🏠 ALUGUEL ÷ 2', y=300, cls='yel')])
add(at('mas toda'), 'periferia_noite', tr='whip', ease='io', cam=cam([0, 3.0, 10.0], [0, 3.2, 8.2], [0, 3.0, -5]), dof=2,
    actors=[], ov=[dict(kind='rain', t0=0), tag(0.5, '🌧️ CHUVA', y=300, cls='blue')])
add(at('a dona cida', 2), 'apto_noite', cam=cam([0, 2.0, 5.4], [0, 1.98, 4.6], [0, 1.65, 0.6]), dof=10, tint='#c8c8e0', punch=[2.2],
    actors=[A('r', RAFA, [0, 0.6], s=dict(expr='closed', mouth='grin', arms='phone', prop='phone'))],
    ov=[dict(kind='rain', t0=0), PH(0.6, '<div style="font-size:44px;color:#fff;font-weight:800;margin:20px 0 60px">💬 Dona Cida</div><div style="background:#fff;color:#141010;border-radius:30px 30px 30px 6px;margin:0 30px;padding:26px;font-size:48px;font-weight:700;text-align:left">Aqui está sequinho, meu filho ❤️</div>', x=540, y=800, scale=0.85)])
add(at('nesse mundo', 2), 'periferia', tr='whip', ease='io', cam=cam([0, 2.2, 8.2], [0, 2.0, 6.6], [0, 1.5, 0]), dof=4,
    actors=[A('c', CIDA, [-0.55, 0], s=dict(expr='happy', arms='wave')), A('r', RAFA, [0.55, 0.1], s=dict(expr='happy', arms='hugL'))], ov=[dict(t0=0.4, kind='hearts')])
add(at('exatamente'), 'periferia', cam=cam([0, 1.85, 5.6], [0, 1.8, 4.8], [0, 1.5, 0]), dof=9, punch=[1.0],
    actors=[A('c', CIDA, [-0.5, 0], s=dict(expr='closed', mouth='grin')), A('r', RAFA, [0.5, 0.1], s=dict(expr='happy', arms='hugL'))], ov=[tag(1.0, 'NO LUGAR CERTO ❤️', y=300, cls='yel')])
END = 71.04 + 1.0
for k, s in enumerate(S):
    b = S[k + 1]['start'] if k + 1 < len(S) else END
    s['dur'] = (round(b * FPS) - round(s['start'] * FPS)) / FPS; s['name'] = f"s{k:02d}"
    if k + 1 < len(S) and S[k + 1].get('tr') == 'whip': s['trOut'] = 'whip'
bat, cur, acc = [], [], 0
for s in S:
    cur.append(s); acc += s['dur']
    if acc > 10: bat.append(cur); cur, acc = [], 0
if cur: bat.append(cur)
for i, b in enumerate(bat): json.dump(dict(shots=b), open(f'e35_b{i}.json', 'w'))
json.dump(dict(shots=S), open('shots35.json', 'w'))
print(len(S), len(bat), [round(sum(x['dur'] for x in b), 2) for b in bat], min(s['dur'] for s in S))
