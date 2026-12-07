from nm import *
E = Ep(46); at, rel = E.at, E.rel
CAIO16 = dict(hair='short', hairColor='#1a120e', skin='#ecd0ae', shirt='#e8342e', buttons=False, belt=False, pants='#2b3f6b', scale=0.88)
CAIO = dict(hair='short', hairColor='#1a120e', skin='#ecd0ae', shirt='#ffffff', vest='#2a2a3a', tie='#c8282a', pants='#2a2a3a', scale=0.98)
CAIO_C = dict(CAIO, shirt='#5a8ae0', vest=None, tie=None, pocket=True)
RAF16 = dict(hair='spiky', hairColor='#3a2418', skin='#ecd0ae', shirt='#6a4a2a', pants='#2b3f6b', scale=0.94)
RAF = dict(hair='spiky', hairColor='#3a2418', skin='#ecd0ae', shirt='#6a4a2a', pants='#2a2a3a', scale=1.0)
RAF_SEM = dict(RAF, shirt='#f0f0f0')
PAI = dict(hair='short', hairColor='#5a3420', mustache='walrus', mustacheColor='#5a3420', shirt='#3aa86a', pocket=True, pants='#3a3a4a', scale=1.02)
PAI_V = dict(hair='bald', hairColor='#e8e4dc', mustache='walrus', mustacheColor='#f4f1ea', glasses=True, shirt='#c87a3a', plaid='#8a4a1a', pants='#4a3a2a', scale=0.98)
def chain(t0, name, x=760, y=1330, n=5, size=70, t1=None, rust=False):
    size = int(size * 1.6); n = n + 1; y = y + 40
    plate = f'<div style="display:inline-block;margin-top:6px;background:{"#b8754a" if rust else "#d8d8e0"};border:7px solid #141010;border-radius:14px;padding:6px 22px;font:900 64px Poppins;color:#141010">{name}</div>'
    h = '<div style="text-align:center;line-height:0.85">' + ''.join(f'<div style="font-size:{size}px;transform:rotate({12 if k % 2 else -12}deg)">⛓️</div>' for k in range(n)) + plate + '</div>'
    return raw(t0, h, x, y, t1=t1, sfx='none')
plate = lambda t0, name, rust=False: raw(t0, f'<div style="background:{"#b8754a" if rust else "#d8d8e0"};border:12px solid #141010;border-radius:30px;padding:30px 60px;font:900 150px Poppins;color:#141010;box-shadow:0 16px 0 rgba(0,0,0,.4)">{name}</div>', 540, 820, sfx='chime')
Ca = lambda s, at_=[0, 0.6], ch=CAIO, **k: A('c', ch, at_, s=s, **k)
Ra = lambda s, at_=[0, 0.6], ch=RAF, **k: A('r', ch, at_, s=s, **k)
Pv = lambda s, at_=[0, 0.6], **k: A('p', PAI_V, at_, s=s, **k)

st = 0.0
E.add(st, 'cidade', ease='io', cam=cam([0, 2.4, 8.6], [0, 2.2, 7.0], [0, 1.6, -0.6]), dof=4,
      actors=[Ra(dict(expr='smile'), ch=RAF_SEM)],
      ov=title(46, 'QUEM LEVA A CULPA POR ALGUÉM<br><b style="color:#d81e1e">CARREGA UMA CORRENTE</b>') + [chain(0.5, 'VOCÊ', 700, 1420, 4)])
st = at('e a corrente'); E.add(st, 'cidade', cam=MED(0.4), dof=7, actors=[Ra(dict(expr='smile'), ch=RAF_SEM)],
      ov=[tag(rel('só quebra', st), '🔓 SÓ QUEBRA QUANDO', 540, 190, 'yel'), tag(rel('o culpado', st), 'O CULPADO DE VERDADE CONFESSA', 540, 340, '', 3), chain(0.0, 'VOCÊ', 760, 1420, 4)])
st = at('você tinha dezesseis'); E.add(st, 'periferia', tr='whip', cam=MED(0.6), dof=7, punch=[rel('bateu', st)], shake=[rel('bateu', st)], boom=[rel('bateu', st)],
      actors=[Ca(dict(expr='surprise', arms='up'), ch=CAIO16)],
      ov=[tag(0.2, 'VOCÊ: 16 ANOS', 540, 190, 'blue'), tag(rel('carro', st), '🚗 O CARRO DO PAI, ESCONDIDO', 540, 340, 'yel', 3), tag(rel('bateu', st), '💥 BATEU NO MURO DA VIZINHA', 540, 1420, 'red', -3)])
st = at('o seu irmão'); E.add(st, 'periferia', tr='whip', cam=cam([0, 2.4, 8.8], [0, 2.2, 7.4], [0, 1.6, -0.8]), dof=4, punch=[rel('fui eu', st)],
      actors=[A('p', PAI, [-1.1, 0.2], s=dict(expr='furious', arms='hips')), Ca(dict(expr='worried'), [1.1, 0.4], ch=CAIO16), A('r', RAF16, [2.6, 1.0], to=[0.0, 0.9], t0=0.2, t1=2.2, s=dict(expr='neutral'), talk=[[rel('fui eu', st), rel('fui eu', st) + 0.7]])],
      ov=[tag(0.4, 'SEU IRMÃO: RAFAEL', 540, 190, 'blue'), tag(rel('fui eu', st), '"FUI EU, PAI"', 540, 340, 'yel', 3)])
st = at('o seu pai ficou'); E.add(st, 'apto', tr='whip', cam=TWO(0.4), dof=6,
      actors=[A('p', PAI, [-0.8, 0.2], flip=True, s=dict(expr='angry')), A('r', RAF16, [0.8, 0.6], s=dict(expr='sad', look=[-1, 0]))],
      ov=[tag(0.2, '🤐 1 ANO SEM FALAR COM ELE', 540, 190, 'red'), tag(rel('perdeu a bolsa', st), '🎓 PERDEU A BOLSA DA FACULDADE', 540, 340, '', 3), tag(rel('conserto', st), '🔧 PRA PAGAR O CONSERTO', 540, 1420, 'yel', -3)])
st = at('e você ficou quieto'); E.add(st, 'apto', cam=CLOSE(0.6), dof=11, actors=[Ca(dict(expr='worried'), ch=CAIO16)], ov=[tag(0.2, '🤫 E VOCÊ FICOU QUIETO', 540, 220, 'yel')])
st = at('você nunca viu'); E.add(st, 'praia', tr='whip', cam=MED(0.4), dof=6,
      actors=[Ra(dict(expr='smile'))], ov=[tag(rel('casaco', st), '🧥 SEMPRE DE CASACO', 540, 190, 'yel'), tag(rel('até no verão', st), '☀️ ATÉ NO VERÃO', 540, 340, 'red', 3), tag(rel('estilo', st), '😎 "É ESTILO"', 540, 1420, '', -3)])
st = at('vinte anos depois'); E.add(st, 'role', tr='whip', ease='io', cam=cam([0, 2.4, 9.0], [0, 2.2, 7.4], [0, 1.6, -0.8]), dof=3,
      actors=[Ca(dict(expr='happy'), [-1.0, 0.0]), Ra(dict(expr='happy', arms='wave'), [0.9, 0.6])],
      ov=[tag(0.2, '💍 20 ANOS DEPOIS: SEU CASAMENTO', 540, 190, 'yel'), tag(rel('dançar', st), '🕺 TIROU O CASACO PRA DANÇAR', 540, 340, '', 3), dict(t0=0.4, kind='hearts')])
st = at('e a corrente apareceu'); E.add(st, 'role', cam=MED(0.4, -0.3), dof=7, punch=[0.3], shake=[0.3], boom=[0.3],
      actors=[Ra(dict(expr='smile'), [-0.3, 0.6], ch=RAF_SEM)],
      ov=[chain(0.3, '???', 760, 1300, 6, 80), tag(rel('grossa', st), 'GROSSA', 300, 220, 'red', -5), tag(rel('pesada', st), 'PESADA', 780, 300, 'red', 5), tag(rel('arrastando', st), 'ARRASTANDO NO CHÃO', 540, 440, 'yel', -2)])
st = at('na plaquinha'); E.add(st, 'role', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.6], [0, 1.6, 0.6]), dof=14, punch=[rel('nome', st)],
      actors=[], ov=[plate(0.2, 'VOCÊ'), tag(rel('nome', st), 'O SEU NOME', 540, 1260, 'red', -3)])
st = at('ele carregou'); E.add(st, 'apto', tr='whip', cam=MED(0.4, -0.3), dof=7,
      actors=[Ra(dict(expr='smile'), [-0.3, 0.6], ch=RAF_SEM)],
      ov=[tag(0.2, '⛓️ 20 ANOS', 540, 190, 'yel'), tag(rel('formatura', st), '🎓 EM CADA FORMATURA', 540, 340, '', 3, t1=rel('natal', st)), tag(rel('natal', st), '🎄 EM CADA NATAL', 540, 340, '', 3, t1=rel('foto', st)), tag(rel('foto', st), '📸 EM CADA FOTO DE FAMÍLIA', 540, 340, '', 3),
          tag(rel('sem reclamar', st), 'SEM RECLAMAR UMA VEZ', 540, 480, 'green', -2), chain(0.0, 'VOCÊ', 760, 1300, 5)])
st = at('você ficou sem ar'); E.add(st, 'role', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Ca(dict(expr='cry'), [-0.75, 0.4]), Ra(dict(expr='smile', look=[-1, 0]), [0.75, 0.6], ch=RAF_SEM, talk=[[rel('relaxa', st), rel('acostumei', st) + 0.6]])],
      ov=[tag(0.2, '😶 SEM AR', 540, 190, 'blue'), tag(rel('relaxa', st), '"RELAXA, EU JÁ ME ACOSTUMEI"', 540, 340, 'yel', 3)])
st = at('naquela mesma noite'); E.add(st, 'varanda', tr='whip', ease='io', cam=cam([0, 2.4, 8.4], [0, 2.2, 7.0], [0, 1.6, -0.8]), dof=4,
      actors=[Pv(dict(expr='tired'), [0.8, 0.0]), Ca(dict(expr='worried'), [-2.4, 1.2], ch=CAIO_C, to=[-0.8, 0.4], t0=0.2, t1=2.4)],
      ov=[tag(0.3, '🌙 NA CASA DO SEU PAI', 540, 190, 'blue'), tag(rel('velho', st), 'JÁ VELHO, NA VARANDA', 540, 340, '', 3)])
st = at('você contou tudo'); E.add(st, 'varanda', cam=TWO(0.2), dof=6,
      actors=[Pv(dict(expr='neutral', look=[-1, 0]), [0.8, 0.0]), Ca(dict(expr='cry'), [-0.8, 0.4], ch=CAIO_C, talk=[[0.1, 3.6]])],
      ov=[tag(0.2, '🗣️ CONTOU TUDO', 540, 190, 'yel'), dict(kind='checks', t0=rel('o carro', st), x=540, y=420, items=['O CARRO 🚗', 'O MURO 🧱', 'A MENTIRA 🤥'])])
st = at('a corrente do rafael'); E.add(st, 'cidade_noite', tr='whip', cam=MED(0.4, -0.3), dof=7, punch=[rel('caiu', st)], shake=[rel('caiu', st)], boom=[rel('caiu', st)],
      actors=[Ra(dict(expr='surprise'), [-0.3, 0.6], ch=RAF_SEM)],
      ov=[chain(0.0, 'VOCÊ', 760, 1300, 5, t1=rel('caiu', st)), raw(rel('caiu', st), '<div style="font-size:90px">⛓️💥⛓️</div>', 760, 1700, sfx='none'), tag(rel('caiu', st), '🔓 A CORRENTE CAIU!', 540, 200, 'green'), tag(rel('você ouviu', st), '🔊 CLANG! DO OUTRO LADO DA CIDADE', 540, 350, 'yel', 3)])
st = at('mas o seu pai'); E.add(st, 'varanda', tr='whip', cam=MED(0.4), dof=8, punch=[rel('mostrou', st)],
      actors=[Pv(dict(expr='sad'))],
      ov=[tag(0.2, '😐 NÃO PARECEU SURPRESO', 540, 190, 'yel'), tag(rel('abriu a camisa', st), '👕 ABRIU A CAMISA', 540, 340, '', 3), chain(rel('mostrou', st), '?', 540, 1300, 3, 56, rust=True), tag(rel('enferrujada', st), 'FINA E ENFERRUJADA', 540, 480, 'red', -2)])
st = at('na plaquinha', 2); E.add(st, 'varanda', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.6], [0, 1.6, 0.6]), dof=14, punch=[rel('rafael', st)], boom=[rel('rafael', st)],
      actors=[], ov=[plate(rel('rafael', st), 'RAFAEL', rust=True)])
st = at('durante vinte'); E.add(st, 'varanda', tr='whip', cam=TWO(0.2), dof=6,
      actors=[Pv(dict(expr='cry', arms='hug'), [-0.45, 0.2]), Ca(dict(expr='cry', arms='hugL'), [0.5, 0.4], ch=CAIO_C)],
      ov=[tag(0.2, '⛓️ 20 ANOS DE CULPA TAMBÉM', 540, 190, 'red'), tag(rel('castigado', st), 'POR TER CASTIGADO O FILHO ERRADO', 540, 340, 'yel', 3), dict(t0=rel('castigado', st), kind='hearts')])
st = at('agora me diz'); E.add(st, 'varanda', cam=MED(0.2), dof=8,
      actors=[Ca(dict(expr='sad'), ch=CAIO_C)],
      ov=[tag(0.1, '<div style="white-space:normal;width:760px;text-align:center;font-size:58px">VOCÊ TERIA CORAGEM DE CONFESSAR DEPOIS DE 20 ANOS? 👇</div>', 540, 300, 'yel', -2)])
E.finish()
