import json, sys
sys.path.insert(0, '.'); from cast import *
FPS = 30
W = json.load(open('../../ep39/timing2.json'))['words']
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
PHONECAM = cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6])
def lock(msg): return dict(kind='phone', state='custom', body=f'<div style="font-size:150px;margin-top:70px">🔒</div><div style="font-size:42px;color:#ff6a6a;font-weight:900">NÃO DÁ PRA POSTAR</div><div style="background:#fff;color:#141010;border-radius:26px;margin:40px 30px 0;padding:22px;font-size:38px;font-weight:700">{msg}</div>')
def PH(t0, d, **k): d = dict(d); d.update(t0=t0, **k); return d
L = lambda **s: A('l', LARI, [0, 0.6], s=s)
add(0.0, 'lari_quarto', ease='io', cam=cam([0, 2.1, 6.4], [0, 2.0, 5.2], [0, 1.6, 0.4]), dof=6,
    actors=[L(expr='smile', arms='phone', prop='phone')], ov=[tag(0.9, '📸 SÓ POSTA SE A VIDA TÁ BOA', cls='yel')])
add(at('a larissa'), 'praia_tarde', tr='whip', ease='io', cam=cam([0, 2.2, 7.6], [0, 2.0, 6.0], [0, 1.6, 0]), dof=3,
    actors=[A('l', LARI, [0, 0], s=dict(expr='happy', arms='phone', prop='phone'))], ov=[tag(0.4, '🏖️ FOTO LINDA', cls='yel')])
add(at('a tela travou'), 'praia_tarde', cam=PHONECAM, dof=14, punch=[0.0], shake=[0.0],
    actors=[], ov=[PH(0.0, lock('Você está brigada com sua irmã há 2 semanas 😶'), y=880)])
add(at('tentou postar um'), 'restaurante', tr='whip', cam=cam([0, 2.1, 6.2], [0, 2.05, 5.2], [0, 1.6, -0.6]), dof=6,
    actors=[A('l', LARI, [0, -0.8], s=dict(expr='smile', arms='phone', prop='phone'))], props=[dict(id='t', kind='table', w=3.0, h=2.0, at=[0, 0, 0.3], plates=1)], ov=[tag(0.4, '🍝 PRATO BONITO', cls='yel')])
add(at('apareceu'), 'restaurante', cam=PHONECAM, dof=14, punch=[0.0], shake=[0.0],
    actors=[], ov=[PH(0.0, lock('Você está devendo o cartão e pediu o mais caro do cardápio 💸'), y=880)])
add(at('tentou uma'), 'lari_quarto', tr='whip', cam=CLOSE(0.6), dof=10,
    actors=[L(expr='happy', arms='phone', prop='phone')], ov=[tag(0.6, '✨ FILTRO E TUDO', y=1650, cls='yel')])
add(at('o celular avisou'), 'lari_quarto', cam=PHONECAM, dof=14, punch=[0.6], shake=[0.6],
    actors=[], ov=[PH(0.0, lock('Você chorou no banheiro do trabalho hoje 😢'), y=880)])
add(at('o feed'), 'lari_quarto', cam=PHONECAM, dof=14,
    actors=[], ov=[PH(0.0, dict(kind='phone', state='custom', body='<div style="font-size:44px;color:#fff;font-weight:900;margin-bottom:20px">@lari</div><div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin:0 20px">' + ''.join('<div style="height:110px;background:#2a3450;border-radius:8px"></div>' for _ in range(9)) + '</div><div style="font-size:40px;color:#ff6a6a;font-weight:900;margin-top:30px">FEED PARADO ⏸️</div>'), y=880)])
add(at('nenhuma foto'), 'lari_quarto', cam=CLOSE(0.6), dof=10, punch=[0.0, 1.24],
    actors=[L(expr='sad')], ov=[tag(0.0, '📷 0 FOTOS', y=1500, cls='red', rot=-4), tag(1.24, '❤️ 0 CURTIDAS', y=1660, cls='red', rot=3)])
add(at('sem ter'), 'lari_quarto', cam=cam([0, 2.1, 5.8], [0, 2.05, 5.0], [0, 1.6, 0.4]), dof=8, punch=[2.0],
    actors=[L(expr='angry', arms='hips')], ov=[tag(2.0, '💪 ARRUMAR A VIDA', cls='yel')])
add(at('ligou pra'), 'lari_quarto', tr='whip', cam=cam([0.3, 1.95, 4.4], [0.3, 1.93, 3.9], [0.1, 1.82, 0.6]), dof=9,
    actors=[L(expr='sad', arms='phone', prop='phone')], ov=[tag(0.3, '📞 IRMÃ', cls='blue'), tag(1.2, '"ME DESCULPA"', y=1650)])
add(at('as duas'), 'lari_quarto', cam=CLOSE(0.6), dof=11,
    actors=[A('i', IRMA, [0, 0.6], s=dict(expr='cry', mouth='smile', arms='phone', prop='phone'))], ov=[dict(t0=0.5, kind='hearts')])
add(at('organizou'), 'lari_quarto', tr='whip', cam=cam([0, 2.1, 6.0], [0, 2.05, 5.2], [0, 1.6, 0.4]), dof=8,
    actors=[L(expr='neutral', look=[0, 1])], ov=[dict(kind='checks', t0=0.1, x=540, y=1430, items=['Cartão 💳', 'Aluguel 🏠', 'Luz 💡'])])
add(at('e conversou'), 'sala_chefe', tr='whip', cam=cam([0, 2.4, 6.6], [0, 2.3, 5.6], [0, 1.8, -0.4]), dof=6,
    actors=[A('c', CHEFE_L, [0.9, -0.8], s=dict(expr='neutral', look=[-1, 0])), A('l', LARI, [-0.8, -0.2], s=dict(expr='neutral', gest=1, look=[1, 0]), talk=[[0.4, 3.0]])], ov=[tag(0.6, '🗣️ CONVERSA FRANCA', cls='blue')])
add(at('um mês'), 'feira', tr='whip', ease='io', cam=cam([0, 2.4, 9.0], [0, 2.2, 7.4], [0, 1.6, -1]), dof=3,
    actors=[A('l', LARI, [-0.6, -0.6], s=dict(expr='happy', arms='cup', prop='cup')), A('i', IRMA, [0.6, -0.6], s=dict(expr='happy', arms='cup', prop='cup'), ph=0.5)], ov=[tag(0.3, '1 MÊS DEPOIS', cls='blue'), tag(2.0, '🥟 PASTEL NA FEIRA', y=1650, cls='yel')])
add(at('com a boca'), 'feira', cam=cam([0, 1.85, 4.2], [0, 1.83, 3.6], [0, 1.6, -0.6]), dof=10,
    actors=[A('l', LARI, [-0.55, -0.6], s=dict(expr='closed', mouth='grin')), A('i', IRMA, [0.55, -0.6], s=dict(expr='happy', look=[-1, 0]))], ov=[tag(0.8, '🥤 CALDO DE CANA', cls='yel')])
add(at('o celular deixou'), 'feira', cam=PHONECAM, dof=14, punch=[0.6],
    actors=[], ov=[PH(0.2, dict(kind='phone', state='custom', body='<div style="font-size:150px;margin-top:60px">👭</div><div style="font-size:160px;color:#3ad86a;font-weight:900;line-height:1">✓</div><div style="font-size:56px;color:#fff;font-weight:900">POSTADO!</div>'), y=880)])
add(at('foi a'), 'feira', cam=PHONECAM, dof=14, punch=[2.3],
    actors=[], ov=[PH(0.0, dict(kind='phone', state='custom', body='<div style="font-size:150px;margin-top:70px">👭🥟</div><div style="font-size:40px;color:#cde;margin-top:20px">sem filtro</div><div style="font-size:72px;color:#ff4d6d;font-weight:900;margin-top:40px;white-space:nowrap">❤️ 12.483</div><div style="font-size:36px;color:#fff">curtidas</div>'), y=880), dict(t0=2.3, kind='hearts')])
add(at('nesse mundo', 2), 'feira', tr='whip', ease='io', cam=cam([0, 2.3, 7.6], [0, 2.1, 6.2], [0, 1.6, -0.6]), dof=4,
    actors=[A('l', LARI, [-0.6, -0.6], s=dict(expr='happy', arms='wave')), A('i', IRMA, [0.6, -0.6], s=dict(expr='happy', arms='hugL'))], ov=[dict(t0=0.4, kind='hearts')])
add(at('quem quisesse'), 'feira', cam=cam([0, 1.95, 3.8], [0, 1.93, 3.1], [0, 1.8, -0.6]), dof=10, punch=[2.5],
    actors=[A('l', LARI, [0, -0.6], s=dict(expr='closed', mouth='grin'))], ov=[tag(2.5, 'FELIZ DE VERDADE ❤️', cls='yel')])
END = 65.2 + 1.0
for k, s in enumerate(S):
    b = S[k + 1]['start'] if k + 1 < len(S) else END
    s['dur'] = (round(b * FPS) - round(s['start'] * FPS)) / FPS; s['name'] = f"s{k:02d}"
    if k + 1 < len(S) and S[k + 1].get('tr') == 'whip': s['trOut'] = 'whip'
bat, cur, acc = [], [], 0
for s in S:
    cur.append(s); acc += s['dur']
    if acc > 8: bat.append(cur); cur, acc = [], 0
if cur: bat.append(cur)
for i, b in enumerate(bat): json.dump(dict(shots=b), open(f'e39_b{i}.json', 'w'))
json.dump(dict(shots=S), open('shots39.json', 'w'))
print(len(S), len(bat), [round(sum(x['dur'] for x in b), 2) for b in bat], min(s['dur'] for s in S))
