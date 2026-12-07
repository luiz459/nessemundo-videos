from nm import *
E = Ep(41); at, rel = E.at, E.rel
MARCOS = dict(hair='short', hairColor='#2a1a14', mustache='handle', mustacheColor='#2a1a14', shirt='#3a6ac8', pocket=True, pants='#2a2a3a', scale=1.0)
THEO = dict(hair='spiky', hairColor='#2a1a14', skin='#e8c8a4', shirt='#e8a040', buttons=False, belt=False, pants='#2b3f6b', scale=0.76, headk=1.06)
BEBE = dict(hair='short', hairColor='#2a1a14', skin='#e8c8a4', shirt='#cfe8ff', buttons=False, belt=False, pants='#cfe8ff', scale=0.42, headk=1.15)
BANC = dict(hair='bun', hairColor='#5a3420', glasses=True, shirt='#2a5ab8', tie='#e8c040', pants='#2a2a40', scale=0.95)
VIZ1 = dict(hair='bun', hairColor='#7a4a2a', shirt='#e86a9a', buttons=False, belt=False, pants='#a84a7a', scale=0.95)
VIZ2 = dict(hair='bald', hairColor='#ddd', mustache='walrus', mustacheColor='#ddd', shirt='#c87a3a', plaid='#8a4a1a', pants='#4a3a2a', scale=0.95)
def D(t0, v, t1=None, color='#d81e1e', sfx='tick', label='NO BRAÇO DO PAI'): return counter(t0, label, v, 540, 1600, color, t1=t1, sfx=sfx, size=96)
M = lambda s, at_=[0, 0.6], **k: A('m', MARCOS, at_, s=s, **k)
T = lambda s, at_=[0, 0.6], **k: A('t', THEO, at_, s=s, **k)
def screen(lines):
    b = '<div style="font-size:40px;color:#9ad0ff;font-weight:800;margin:10px 0 24px">🏦 BANCO · DÍVIDA</div>'
    for l in lines: b += f'<div style="background:#fff;color:#141010;border-radius:20px;margin:14px 26px;padding:16px 10px;font-size:40px;font-weight:800">{l}</div>'
    return b

st = 0.0
E.add(st, 'cozinha', ease='io', cam=cam([0, 2.5, 8.6], [0, 2.2, 7.0], [0, 1.7, -0.4]), dof=4,
      actors=[M(dict(expr='worried', arms='hold'))],
      ov=title(41, 'TODA DÍVIDA APARECE<br><b style="color:#d81e1e">ESCRITA NO BRAÇO</b>') + [D(0.6, 'R$ 23.400', sfx='none'), tag(1.2, 'R$ 23.400', 700, 1200, 'red', 8, sfx='none')])
st = at('e todo mundo'); E.add(st, 'cidade', tr='whip', cam=cam([0, 2.4, 9.0], [0, 2.3, 7.6], [0, 1.6, -1]), dof=3,
      actors=[A('v1', VIZ1, [-1.4, -0.6], s=dict(expr='surprise', arms='point')), M(dict(expr='worried'), [0.2, 0.4]), A('v2', VIZ2, [1.5, -0.8], s=dict(expr='sly', arms='pointL'))],
      ov=[tag(0.3, '👀 TODO MUNDO VÊ', 540, 200, 'yel')])
st = at('por isso'); E.add(st, 'cidade', tr='whip', cam=MED(0.4), dof=6,
      actors=[M(dict(expr='tired', shiver=1))],
      ov=[tag(0.3, '🧥 SÓ MANGA COMPRIDA', 540, 200, 'yel'), tag(rel('quarenta graus', st), '🥵 40°C', 540, 350, 'red', 4)])
st = at('mas numa manhã'); E.add(st, 'cozinha', tr='whip', cam=TWO(0.4), dof=6, punch=[rel('subiu', st)], shake=[rel('subiu', st)],
      actors=[M(dict(expr='surprise', arms='cup', prop='cup'), [-0.7, 0.4]), T(dict(expr='surprise', look=[-1, 0]), [0.8, 0.6])], props=[dict(id='t', kind='table', w=3.2, h=2.0, at=[0, 0, 1.3], plates=2)],
      ov=[tag(0.2, '☕ CAFÉ DA MANHÃ', 540, 190, 'blue'), tag(rel('subiu', st), 'A MANGA SUBIU!', 540, 340, 'red', 3), tag(rel('theo de doze', st), 'THEO: 12 ANOS', 760, 1400, '', -4), D(rel('vinte e três', st), 'R$ 23.400')])
st = at('o theo nunca'); E.add(st, 'cozinha', cam=CLOSE(0.6), dof=11,
      actors=[T(dict(expr='surprise'))], ov=[tag(0.3, '😳 NUNCA VIU UM NÚMERO TÃO GRANDE', 540, 200, 'yel'), tag(rel('nem no braço', st), 'NEM NO BRAÇO DOS VIZINHOS', 540, 340, '', 3), D(0.0, 'R$ 23.400', sfx='none')])
st = at('e ele percebeu'); E.add(st, 'apto_noite', tr='whip', cam=MED(0.4), dof=8, tint='#d8d8ff', punch=[rel('subia', st)],
      actors=[T(dict(expr='worried'))],
      ov=[tag(0.3, '📅 TODO MÊS', 540, 200, 'yel'), D(0.0, 'R$ 22.900', t1=rel('todo mês', st) + 0.6, sfx='none'),
          D(rel('todo mês', st) + 0.6, 'R$ 23.150', t1=rel('subia', st)), D(rel('subia', st), 'R$ 23.400'), tag(rel('subia', st), '⬆️ SUBIA', 820, 1400, 'red', 6)])
st = at('o theo começou'); E.add(st, 'cidade_noite', tr='whip', ease='io', cam=cam([0, 2.4, 9.2], [0, 2.2, 7.4], [0, 1.6, -1.5]), dof=3,
      actors=[A('m', MARCOS, [0.6, -1.0], to=[1.4, -5.0], s=dict(expr='neutral', arms='bag', prop='bag', bagColor='#f4f0e0')), A('t', THEO, [-1.2, 1.2], to=[-0.4, -1.4], s=dict(expr='worried'))],
      ov=[tag(0.3, '🕵️ SEGUIU O PAI', 540, 200, 'yel')])
st = at('e viu o seu marcos'); E.add(st, 'cidade_noite', cam=MED(-0.4), dof=8, punch=[rel('envelope', st)],
      actors=[M(dict(expr='worried', arms='point'))], props=[dict(id='s', kind='sign', w=3.6, h=2.6, at=[1.0, 0, -1.8], lines=['PRÉDIO', 'FECHADO'])],
      ov=[tag(rel('envelope', st), '✉️ ENVELOPE DE DINHEIRO', 540, 200, 'red'), tag(rel('portas fechadas', st), '🚪 PORTAS FECHADAS', 540, 340, '', 3)])
st = at('na escola'); E.add(st, 'escola', tr='whip', cam=cam([0, 2.4, 8.8], [0, 2.3, 7.4], [0, 1.6, -0.8]), dof=4,
      actors=[A('k1', KID2, [-1.3, -0.2], s=dict(expr='happy', arms='point')), T(dict(expr='sad'), [0.2, 0.6]), A('k2', KID3, [1.4, -0.4], s=dict(expr='happy', arms='pointL'))],
      ov=[tag(0.3, '🏫 NA SAÍDA DA ESCOLA', 540, 190, 'blue'), tag(rel('filho do caloteiro', st), '"FILHO DO CALOTEIRO"', 540, 340, 'red', 3)])
st = at('o theo ficou'); E.add(st, 'apto', tr='whip', cam=CLOSE(0.6), dof=11, actors=[T(dict(expr='cry'))], ov=[tag(0.4, '😳 VERGONHA', 540, 220, 'yel')])
st = at('e depois'); E.add(st, 'apto', cam=CLOSE(0.6), dof=11, punch=[rel('raiva', st)], actors=[T(dict(expr='furious'))], ov=[tag(rel('raiva', st), '😠 RAIVA', 540, 220, 'red')])
st = at('ele parou'); E.add(st, 'apto', tr='whip', cam=TWO(0.4), dof=6,
      actors=[M(dict(expr='sad', look=[1, 0]), [-0.8, 0.2]), T(dict(expr='angry'), [0.9, 0.6], flip=True)],
      ov=[tag(0.2, '🚫 PAROU DE FALAR COM O PAI', 540, 200, 'red')])
st = at('mas no fundo'); E.add(st, 'escola', tr='whip', cam=TWO(0.4), dof=6,
      actors=[T(dict(expr='smile', arms='hold', prop='tiles'), [-0.6, 0.6]), A('k1', KID2, [0.9, 0.4], s=dict(expr='happy', look=[-1, 0]))],
      ov=[tag(0.3, '❤️ QUERIA AJUDAR', 540, 200, 'yel'), tag(rel('brigadeiro', st), '🍫 BRIGADEIRO NO RECREIO', 540, 340, '', 3), tag(rel('um real', st), 'R$ 1 CADA', 760, 1420, 'green', 5)])
st = at('em um mês'); E.add(st, 'apto', tr='whip', cam=MED(0.4), dof=8, punch=[rel('cinquenta', st)],
      actors=[T(dict(expr='happy', arms='up'))],
      ov=[tag(0.2, '📅 1 MÊS DEPOIS', 540, 200, 'blue'), counter(rel('cinquenta', st), 'JUNTOU', 'R$ 50', 540, 1600, '#1a9a4a', size=96, sfx='chime')])
st = at('e foi sozinho'); E.add(st, 'escritorio', tr='whip', ease='io', cam=cam([0, 2.4, 9.0], [0, 2.2, 7.4], [0, 1.6, -1]), dof=4,
      actors=[A('t', THEO, [-1.6, 1.0], to=[0.2, -0.2], s=dict(expr='neutral'))],
      ov=[tag(0.2, '🏦 FOI SOZINHO ATÉ O BANCO', 540, 200, 'yel'), tag(rel('pagar', st), 'PAGAR A DÍVIDA DO PAI', 540, 340, '', 3)])
st = at('a atendente'); E.add(st, 'escritorio', cam=TWO(0.2), dof=6,
      actors=[A('b', BANC, [-0.8, -0.2], s=dict(expr='neutral', look=[1, 0], gest=1)), T(dict(expr='worried', look=[-1, 0]), [0.9, 0.5])], props=[dict(id='d', kind='desk', w=3.0, h=2.4, at=[-0.8, 0, 0.6])],
      ov=[tag(0.4, '⌨️ "MARCOS..."', 540, 200, 'blue')])
st = at('ali estava'); s0 = st
k1, k2, k3, k4 = 0.0, rel('hospital infantil', st), rel('cirurgia', st), rel('paciente', st)
E.add(st, 'escritorio', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, punch=[k4], shake=[k4],
      actors=[], ov=[dict(kind='phone', state='custom', t0=k1, t1=k2, y=960, scale=1.45, body=screen(['ORIGEM DA DÍVIDA:'])),
                    dict(kind='phone', state='custom', t0=k2, t1=k3, y=960, scale=1.45, body=screen(['ORIGEM DA DÍVIDA:', '🏥 HOSPITAL INFANTIL'])),
                    dict(kind='phone', state='custom', t0=k3, t1=k4, y=960, scale=1.45, body=screen(['ORIGEM DA DÍVIDA:', '🏥 HOSPITAL INFANTIL', '❤️ CIRURGIA DO CORAÇÃO'])),
                    dict(kind='phone', state='custom', t0=k4, y=960, scale=1.45, body=screen(['ORIGEM DA DÍVIDA:', '🏥 HOSPITAL INFANTIL', '❤️ CIRURGIA DO CORAÇÃO', '<span style="color:#d81e1e">PACIENTE: THEO, 2 ANOS</span>']))])
st = at('o prédio de portas'); E.add(st, 'hospital', tr='whip', cam=TWO(0.4), dof=6, tint='#f0e8d0',
      actors=[M(dict(expr='cry', arms='pat'), [-0.6, 0.4]), A('b', BEBE, [0.6, 0.6], s=dict(expr='closed'))],
      ov=[tag(0.3, '🏥 ERA O HOSPITAL', 540, 200, 'yel'), tag(rel('o envelope', st), '✉️ = PARCELA', 540, 340, '', 3), tag(rel('a dívida era', st), '❤️ A DÍVIDA ERA O THEO', 540, 1420, 'red', -3, sfx='chime')])
st = at('naquela noite'); E.add(st, 'quarto', tr='whip', cam=TWO(0.4), dof=6, tint='#e0e0ff', punch=[rel('levantou', st)],
      actors=[M(dict(expr='surprise', look=[1, 0]), [-0.7, 0.4]), T(dict(expr='smile', arms='pointL', look=[-1, 0]), [0.8, 0.6])],
      ov=[tag(rel('levantou', st), '💪 LEVANTOU A MANGA', 540, 200, 'yel'), tag(rel('e não sentiu', st), 'SEM VERGONHA NENHUMA', 540, 340, 'green', 3), D(rel('levantou', st), 'R$ 23.400')])
st = at('ele colocou'); E.add(st, 'quarto', cam=MED(0.4), dof=8, punch=[rel('desceu', st)],
      actors=[M(dict(expr='cry'))], props=[dict(id='t', kind='table', w=3.0, h=1.9, at=[0, 0, 1.3], plates=0)],
      ov=[tag(0.2, '🧾 RECIBO: R$ 50', 540, 200, 'yel'), D(0.0, 'R$ 23.400', t1=rel('desceu', st), sfx='none'), D(rel('desceu', st), 'R$ 23.350', color='#1a9a4a', sfx='chime'), tag(rel('desceu', st), '⬇️ −R$ 50', 820, 1400, 'green', 6)])
st = at('nesse mundo tem'); E.add(st, 'quarto', tr='whip', ease='io', cam=cam([0, 2.3, 7.8], [0, 2.1, 6.2], [0, 1.6, -0.4]), dof=4,
      actors=[M(dict(expr='closed', arms='hug'), [-0.45, 0.4]), T(dict(expr='closed', arms='hugL'), [0.5, 0.5])],
      ov=[tag(0.3, 'TEM DÍVIDA QUE É PROVA DE AMOR', 540, 200, 'yel'), dict(t0=0.6, kind='hearts')])
st = at('e você contaria'); E.add(st, 'quarto', cam=MED(0.2), dof=8,
      actors=[M(dict(expr='smile', arms='wave'))],
      ov=[tag(0.1, '<div style="white-space:normal;width:760px;text-align:center;font-size:56px">VOCÊ CONTARIA PRO SEU FILHO OU ESCONDERIA O BRAÇO? 👇</div>', 540, 300, 'yel', -2)])
E.finish()
