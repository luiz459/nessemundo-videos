from nm import *
E = Ep(42); at, rel = E.at, E.rel
DAVI = dict(hair='spiky', hairColor='#6a3e1e', shirt='#8a5a3a', pocket=True, pants='#2b3f6b', scale=0.74, headk=1.06)
PAULO = dict(hair='short', hairColor='#3a2418', sideburns=True, shirt='#2ab86a', pocket=True, pants='#3a3a4a', scale=1.0)
MAE = dict(hair='bun', hairColor='#2a1a14', shirt='#e8606a', buttons=False, belt=False, pants='#c04a54', scale=0.96)
def P(t0, v, t1=None, color='#141010', sfx='tick', label='🪨 PEDRAS NO BOLSO'): return counter(t0, label, v, 540, 1600, color, t1=t1, sfx=sfx, size=110)
Dv = lambda s, at_=[0, 0.6], **k: A('d', DAVI, at_, s=s, **k)
Pa = lambda s, at_=[0, 0.6], **k: A('p', PAULO, at_, s=s, **k)
rocks = lambda n, t0=0.3, y=1380, x=700: raw(t0, '<div style="font-size:70px">' + '🪨' * n + '</div>', x, y, sfx='none')

st = 0.0
E.add(st, 'periferia', ease='io', cam=cam([0, 2.4, 8.8], [0, 2.2, 7.2], [0, 1.6, -0.6]), dof=4,
      actors=[A('d', DAVI, [-0.6, 0.6], to=[0.4, 0.2], t0=0, t1=8, s=dict(expr='tired', lean=-10))],
      ov=title(42, 'TODO SEGREDO VIRA<br><b style="color:#d81e1e">UMA PEDRA NO BOLSO</b>') + [P(0.6, '7', sfx='none')])
st = at('e só vira'); E.add(st, 'periferia', cam=CLOSE(0.6), dof=10, actors=[Dv(dict(expr='worried'))],
      ov=[raw(0.2, '<div style="font-size:150px">🪨 ➜ ⏳</div>', 540, 300, sfx='pop'), tag(rel('quando você conta', st), '🗣️ SÓ QUANDO VOCÊ CONTA', 540, 470, 'yel'), P(0.0, '7', sfx='none')])
st = at('o davi tinha'); E.add(st, 'periferia', tr='whip', ease='io', cam=cam([0, 2.2, 7.6], [0, 2.1, 6.4], [0, 1.5, -0.4]), dof=5,
      actors=[A('d', DAVI, [-0.8, 0.6], to=[0.6, 0.0], t0=0.5, s=dict(expr='tired', lean=-14))],
      ov=[tag(0.2, 'DAVI: 10 ANOS', 540, 190, 'blue'), tag(rel('casaco', st), '🧥 O CASACO PUXAVA PRA BAIXO', 540, 340, '', 3), P(0.0, '7', sfx='none')])
st = at('a pedra maior'); E.add(st, 'escola', tr='whip', cam=MED(0.4), dof=7, punch=[rel('nota vermelha', st)],
      actors=[Dv(dict(expr='sad', arms='photo'))],
      ov=[tag(0.2, '🪨 A MAIOR', 540, 190, 'red'), tag(rel('nota vermelha', st), '📄 MATEMÁTICA: 3,5', 540, 340, '', 3), tag(rel('escondeu', st), '🤫 ESCONDEU DA MÃE', 540, 1420, 'yel', -3)])
st = at('a menor era'); E.add(st, 'apto', tr='whip', cam=MED(0.4), dof=7,
      actors=[Dv(dict(expr='worried'))],
      ov=[tag(0.2, '🪨 A MENOR', 540, 190, 'blue'), tag(rel('vaso', st), '🏺 O VASO DA SALA', 540, 340, '', 3), tag(rel('colou', st), '🩹 COLADO COM COLA BRANCA', 540, 1420, 'yel', -3)])
st = at('mas o que mais'); E.add(st, 'periferia', tr='whip', cam=TWO(0.4), dof=6, punch=[rel('nenhuma pedra', st)],
      actors=[Dv(dict(expr='worried', look=[1, 0]), [-0.8, 0.6]), Pa(dict(expr='happy'), [0.8, 0.2])],
      ov=[tag(rel('o seu paulo', st), 'SEU PAULO, O PAI', 540, 190, 'blue'), counter(rel('nenhuma pedra', st), '🪨 PEDRAS DO PAI', '0', 540, 1600, '#1a9a4a', size=110), tag(rel('nenhuma', st, 2), 'NENHUMA!', 540, 340, 'green', 3)])
st = at('ele andava leve'); E.add(st, 'periferia', tr='whip', ease='io', cam=cam([0, 2.3, 8.6], [0, 2.2, 7.2], [0, 1.6, -0.6]), dof=4,
      actors=[A('p', PAULO, [-1.6, 0.4], to=[1.8, -0.4], t0=0, s=dict(expr='closed', mouth='o'))],
      ov=[tag(0.2, '🪶 LEVE', 300, 200, 'yel', -4), tag(rel('rápido', st), '⚡ RÁPIDO', 760, 260, 'blue', 4), tag(rel('assobiando', st), '🎵 ASSOBIANDO', 540, 400, '', -2)])
st = at('o davi achava'); E.add(st, 'periferia', tr='whip', cam=CLOSE(0.6), dof=11,
      actors=[Dv(dict(expr='sad'))],
      ov=[tag(rel('nunca tinha', st), '"O PAI NUNCA GUARDOU SEGREDO"', 540, 200, ''), tag(rel('vergonha', st), '😞 VERGONHA DE SER TÃO PESADO', 540, 350, 'red', 3), P(0.0, '7', sfx='none')])
st = at('toda noite'); E.add(st, 'apto_noite', tr='whip', ease='io', cam=cam([0, 2.3, 8.4], [0, 2.2, 7.2], [0, 1.6, -1]), dof=4, tint='#d8d8ff',
      actors=[A('p', PAULO, [0, 0.4], to=[2.6, -3.0], t0=0.6, s=dict(expr='neutral'))],
      ov=[tag(0.3, '🌙 TODA NOITE', 540, 190, 'blue'), tag(rel('porão', st), '⬇️ DESCIA PRO PORÃO', 540, 340, 'yel', 3)])
st = at('e voltava'); E.add(st, 'apto_noite', cam=MED(0.4), dof=8, tint='#d8d8ff',
      actors=[Pa(dict(expr='closed', mouth='o'))], ov=[tag(0.2, '🎵 VOLTAVA ASSOBIANDO', 540, 200, 'yel')])
st = at('o davi tentou'); E.add(st, 'apto', tr='whip', cam=TWO(0.4), dof=6, punch=[rel('oito', st), rel('nove', st), rel('dez', st)],
      actors=[Dv(dict(expr='worried', look=[1, 0]), [-0.7, 0.6], talk=[[0.6, 1.6]]), Pa(dict(expr='smile', look=[-1, 0]), [0.8, 0.2])],
      ov=[tag(rel('não conseguia', st), '🤐 NÃO CONSEGUIA', 540, 200, 'red'), P(0.0, '7', t1=rel('oito', st), sfx='none'), P(rel('oito', st), '8', t1=rel('nove', st), color='#d81e1e'), P(rel('nove', st), '9', t1=rel('dez', st), color='#d81e1e'), P(rel('dez', st), '10', color='#d81e1e')])
st = at('um dia'); E.add(st, 'apto', tr='whip', cam=MED(0.6), dof=7, punch=[rel('tropeçou', st)], shake=[rel('tropeçou', st)],
      actors=[Dv(dict(expr='surprise', arms='up'), roll=0.0)],
      ov=[tag(rel('tropeçou', st), '💥 TROPEÇOU NA ESCADA', 540, 200, 'red'), tag(rel('pesado', st), 'DE TÃO PESADO', 540, 340, '', 3), P(0.0, '10', color='#d81e1e', sfx='none')])
st = at('e foi aí'); E.add(st, 'porao', tr='whip', ease='io', cam=cam([0, 2.4, 8.4], [0, 2.2, 7.0], [0, 1.6, -1]), dof=4,
      actors=[A('d', DAVI, [-2.4, 1.4], to=[0.0, 0.6], t0=0.2, s=dict(expr='worried'))], ov=[tag(0.4, '🔦 DESCEU ATÉ O PORÃO', 540, 200, 'yel')])
st = at('atrás da caldeira'); E.add(st, 'porao', ease='io', cam=cam([0, 2.6, 9.6], [0, 2.4, 8.0], [0, 1.8, -1.4]), dof=3, punch=[rel('montanha', st)], boom=[rel('montanha', st)],
      actors=[A('d', DAVI, [-1.0, 1.4], s=dict(expr='surprise', look=[1, 0]))],
      ov=[raw(rel('montanha', st), pile(28, 92, 820), 640, 1180, sfx='none'), tag(rel('centenas', st), '⛰️ CENTENAS DE PEDRAS', 540, 200, 'red'), tag(rel('data escrita', st), '✏️ CADA UMA COM UMA DATA', 540, 340, '', 3)])
st = at('o pai não era leve'); E.add(st, 'porao', cam=CLOSE(0.6), dof=11,
      actors=[Dv(dict(expr='surprise'))], ov=[tag(0.3, 'O PAI NÃO ERA LEVE', 540, 200, 'red'), tag(rel('esvaziava', st), '🌙 ESVAZIAVA OS BOLSOS TODA NOITE', 540, 350, 'yel', 3)])
st = at('a pedra mais antiga'); E.add(st, 'porao', tr='whip', cam=cam([0, 1.9, 4.6], [0, 1.9, 4.2], [0, 1.6, 0]), dof=14, punch=[rel('demitido', st)],
      actors=[],
      ov=[raw(0.2, '<div style="font-size:300px;line-height:1">🪨</div>', 540, 820, sfx='pop'), tag(rel('davi nasceu', st), '✏️ O DIA EM QUE O DAVI NASCEU', 540, 1060, '', -2),
          tag(rel('demitido', st), '📄 DEMITIDO', 540, 260, 'red', 3), tag(rel('trabalhou', st), '💼💼 2 EMPREGOS · 10 ANOS', 540, 410, 'yel', -2), tag(rel('em silêncio', st), '🤫 EM SILÊNCIO', 540, 1420, 'blue', 3)])
st = at('o seu paulo apareceu'); E.add(st, 'porao', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Pa(dict(expr='sad', look=[1, 0]), [-0.65, 0.2]), Dv(dict(expr='worried', look=[-1, 0]), [0.7, 0.7])], ov=[tag(rel('os dois', st), '👀', 540, 220, 'yel')])
st = at('o davi tirou'); E.add(st, 'porao', cam=CLOSE(0.6, 0.0), dof=11,
      actors=[Dv(dict(expr='cry', arms='hold'), talk=[[rel('fui eu', st), rel('fui eu', st) + 1.0]])],
      ov=[raw(0.3, '<div style="font-size:120px">🪨</div>', 540, 1400, sfx='pop'), tag(rel('fui eu', st), '"FUI EU, PAI"', 540, 220, 'yel'), P(0.0, '10', color='#d81e1e', sfx='none')])
st = at('a pedra virou'); E.add(st, 'porao', cam=CLOSE(0.6, 0.0), dof=11, punch=[rel('areia', st)],
      actors=[Dv(dict(expr='surprise', arms='hold'))],
      ov=[raw(0.0, '<div style="font-size:120px">🪨</div>', 540, 1400, t1=rel('areia', st), sfx='none'), raw(rel('areia', st), '<div style="font-size:120px">⏳✨</div>', 540, 1400, sfx='chime'), tag(rel('areia', st), 'VIROU AREIA!', 540, 220, 'green'),
          P(0.0, '10', t1=rel('areia', st), color='#d81e1e', sfx='none'), P(rel('areia', st), '9', color='#1a9a4a', sfx='none')])
st = at('e o seu paulo pegou'); E.add(st, 'porao', tr='whip', cam=CLOSE(0.4, 0.0), dof=11,
      actors=[Pa(dict(expr='cry', arms='hold'), talk=[[rel('eu também', st), rel('eu também', st) + 2.0]])],
      ov=[raw(0.2, '<div style="font-size:150px">🪨</div>', 540, 1400, sfx='pop'), tag(rel('eu também', st), '"EU TAMBÉM TENHO UMA PRA TE CONTAR"', 540, 220, 'yel')])
st = at('naquela noite'); E.add(st, 'porao', tr='whip', ease='io', cam=cam([0, 2.4, 8.6], [0, 2.2, 7.0], [0, 1.6, -0.6]), dof=3, tint='#ffe6a8',
      actors=[Pa(dict(expr='happy', arms='hug'), [-0.5, 0.4]), Dv(dict(expr='happy', arms='hugL'), [0.5, 0.6])],
      ov=[raw(0.2, '<div style="width:1100px;height:420px;background:radial-gradient(ellipse at 50% 100%,#f4d58a 0%,#e8c070 55%,rgba(232,192,112,0) 75%)"></div>', 540, 1700, sfx='none'), tag(0.3, '🏖️ O PORÃO VIROU PRAIA', 540, 200, 'yel'), dict(t0=0.8, kind='hearts')])
st = at('e você quantas'); E.add(st, 'porao', cam=MED(0.2), dof=8, tint='#ffe6a8',
      actors=[Dv(dict(expr='smile', arms='wave'))],
      ov=[tag(0.1, '<div style="white-space:normal;width:760px;text-align:center;font-size:58px">QUANTAS PEDRAS VOCÊ AINDA CARREGA NO BOLSO? 👇</div>', 540, 300, 'yel', -2)])
E.finish()
