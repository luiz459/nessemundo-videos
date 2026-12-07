from nm import *
E = Ep(45); at, rel = E.at, E.rel
MARC = dict(hair='long', hairColor='#c8842a', shirt='#8a6ad8', buttons=False, belt=False, pants='#2b3f6b', scale=0.82, headk=1.03)
SANDRA = dict(hair='bun', hairColor='#3a2014', shirt='#2ab86a', buttons=False, belt=False, pants='#3a3a5a', scale=0.95)
SANDRA_U = dict(SANDRA, shirt='#e8342e', apron='#fff3d0')
SANDRA_B = dict(SANDRA, shirt='#1a1a24', pants='#1a1a24', hat='cap', hatColor='#1a1a24')
RIC = dict(hair='short', hairColor='#2a1a14', mustache='handle', mustacheColor='#2a1a14', shirt='#e8d040', pocket=True, pants='#3a3a4a', scale=1.0)
PROF = dict(hair='short', hairColor='#9a9a9a', glasses=True, shirt='#ffffff', vest='#3a3a4a', tie='#8a1a1a', pants='#3a3a4a', scale=1.0)
def S(t0, v, t1=None, sfx='tick'): return counter(t0, '🤫 O SEGREDO', v, 540, 1600, '#141010', t1=t1, sfx=sfx, size=104)
Mc = lambda s, at_=[0, 0.6], **k: A('m', MARC, at_, s=s, **k)
Sa = lambda s, at_=[0, 0.6], ch=SANDRA, **k: A('s', ch, at_, s=s, **k)
Ri = lambda s, at_=[0, 0.6], **k: A('r', RIC, at_, s=s, **k)
card = lambda html, t0, y=880, x=540, t1=None: raw(t0, f'<div style="background:#fffdf4;border:8px solid #141010;border-radius:24px;padding:26px 36px;font:800 58px Poppins;color:#141010;text-align:center;box-shadow:0 12px 0 rgba(0,0,0,.35)">{html}</div>', x, y, t1=t1, sfx='pop')

st = 0.0
E.add(st, 'julia_quarto', ease='io', cam=cam([0, 2.3, 8.0], [0, 2.1, 6.6], [0, 1.6, -0.4]), dof=4,
      actors=[Mc(dict(expr='worried', arms='photo', prop='photo'))],
      ov=title(45, 'E SE A MARCELA CONTASSE<br><b style="color:#d81e1e">O SEGREDO DA MÃE?</b>') + [S(0.6, 'DIA 1', sfx='none')])
st = at('ela tinha treze'); E.add(st, 'julia_quarto', cam=MED(0.4), dof=7,
      actors=[Mc(dict(expr='surprise', arms='photo', prop='photo'))], ov=[tag(0.2, 'MARCELA: 13 ANOS', 540, 190, 'blue'), tag(rel('envelope', st), '✉️ ACHOU UM ENVELOPE', 540, 340, 'yel', 3), S(0.0, 'DIA 1', sfx='none')])
st = at('estava escondido'); E.add(st, 'julia_quarto', tr='whip', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14,
      actors=[], ov=[tag(0.2, '🚪 NO FUNDO DO ARMÁRIO', 540, 220, 'yel'), card('🪪 CRACHÁ<br><span style="font-size:110px">👩</span><br>SANDRA', rel('crachá', st), 760), tag(rel('horário', st), '🕖 SEG A SEX · 19h ÀS 23h', 540, 1300, 'red', -2)])
st = at('só que'); E.add(st, 'shopping', tr='whip', cam=MED(0.4), dof=7,
      actors=[Sa(dict(expr='smile', arms='wave'), ch=SANDRA_U)], ov=[tag(0.2, '🛒 "PLANTÃO NO MERCADO"', 540, 190, 'yel'), tag(rel('desde que', st), 'DESDE QUE A MARCELA ERA PEQUENA', 540, 340, '', 3)])
st = at('no dia dois'); E.add(st, 'cidade_noite', tr='whip', ease='io', cam=cam([0, 2.4, 9.0], [0, 2.2, 7.4], [0, 1.6, -1.4]), dof=3,
      actors=[A('s', SANDRA, [0.8, -1.0], to=[1.6, -4.0], s=dict(expr='neutral')), A('m', MARC, [-1.4, 1.2], to=[-0.6, -0.8], s=dict(expr='worried'))],
      ov=[tag(0.2, '🕵️‍♀️ SEGUIU A MÃE', 540, 200, 'yel'), S(0.0, 'DIA 2')])
st = at('e viu ela'); E.add(st, 'cidade_noite', cam=TWO(0.2), dof=6,
      actors=[Sa(dict(expr='happy'), [-0.7, 0.2]), A('p', PROF, [0.8, 0.2], s=dict(expr='happy', look=[-1, 0]))], props=[dict(id='s', kind='sign', w=3.0, h=2.2, at=[0, 0, -2.4], lines=['PRÉDIO', '???'])],
      ov=[tag(rel('rindo', st), '😳 RINDO COM UM HOMEM DE TERNO', 540, 200, 'red'), S(0.0, 'DIA 2', sfx='none')])
st = at('a marcela voltou'); E.add(st, 'apto_noite', tr='whip', cam=CLOSE(0.6), dof=11, tint='#d8d8ff', punch=[rel('a mãe estava', st)],
      actors=[Mc(dict(expr='cry', shiver=1))], ov=[tag(0.2, '😰 TREMENDO', 540, 200, 'blue'), tag(rel('a mãe estava', st), '"A MÃE TÁ ENGANANDO O PAI"', 540, 350, 'red', 3), S(0.0, 'DIA 2', sfx='none')])
st = at('no dia sete'); E.add(st, 'jantar', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Sa(dict(expr='worried', look=[1, 0]), [-0.7, 0.4]), Mc(dict(expr='angry'), [0.8, 0.6], flip=True)], props=[dict(id='t', kind='table', w=3.2, h=2.0, at=[0, 0, 1.4], plates=2)],
      ov=[S(0.0, 'DIA 7'), tag(rel('parou', st), '🚫 PAROU DE FALAR COM A MÃE', 540, 200, 'red'), tag(rel('uma palavra', st), '"HUM."', 540, 350, '', 3)])
st = at('no dia quinze'); E.add(st, 'julia_quarto', tr='whip', cam=MED(0.4), dof=7,
      actors=[Mc(dict(expr='angry', arms='book', prop='book'))],
      ov=[S(0.0, 'DIA 15'), tag(rel('escreveu', st), '✍️ UMA CARTA PRO PAI', 540, 200, 'yel'), dict(kind='checks', t0=rel('a foto', st), x=540, y=420, items=['A FOTO 📸', 'O HORÁRIO 🕖', 'O HOMEM DE TERNO 🤵'])])
st = at('no dia trinta'); E.add(st, 'quarto', tr='whip', cam=MED(0.4), dof=7, tint='#d0d0ff',
      actors=[Mc(dict(expr='cry'))], ov=[S(0.0, 'DIA 30'), tag(rel('travesseiro', st), '✉️ NO TRAVESSEIRO DO PAI', 540, 200, 'yel'), tag(rel('chorando', st), '😢 DORMIU CHORANDO', 540, 350, 'blue', 3)])
st = at('na manhã seguinte'); E.add(st, 'cozinha', tr='whip', cam=TWO(0.4), dof=6, punch=[rel('sorrindo', st)],
      actors=[Ri(dict(expr='smile', arms='scroll', prop='scroll'), [-0.7, 0.4]), Mc(dict(expr='worried', look=[-1, 0]), [0.8, 0.6])],
      ov=[tag(0.2, '☀️ NA MANHÃ SEGUINTE', 540, 190, 'blue'), tag(rel('sorrindo', st), '😊 SORRINDO?!', 540, 340, 'yel', 3), S(0.0, 'DIA 31', sfx='none')])
st = at('o seu ricardo'); E.add(st, 'cozinha', cam=CLOSE(0.4), dof=11, punch=[rel('há quatro', st)],
      actors=[Ri(dict(expr='happy', arms='scroll', prop='scroll'), talk=[[0.2, 2.2]])], ov=[tag(rel('já sabia', st), '"EU JÁ SABIA"', 540, 200, 'yel'), tag(rel('há quatro', st), '⏳ HÁ 4 ANOS', 540, 350, 'red', 3)])
st = at('o prédio era'); E.add(st, 'cidade_noite', tr='whip', cam=cam([0, 2.4, 8.6], [0, 2.3, 7.4], [0, 1.9, -1]), dof=4,
      actors=[Sa(dict(expr='happy', arms='book', prop='book'), [1.25, 0.9])], props=[dict(id='s', kind='sign', w=4.2, h=2.8, at=[-0.5, 0, -2.4], lines=['FACULDADE', 'ENFERMAGEM'])],
      ov=[tag(0.2, '🎓 ERA UMA FACULDADE', 540, 190, 'green'), tag(rel('largado', st), '<span style="font-size:44px">👶 LARGOU QUANDO A MARCELA NASCEU</span>', 540, 340, '', 3), tag(rel('voltou a estudar', st), '📚 VOLTOU ESCONDIDO', 540, 1420, 'yel', -3)])
st = at('o homem de terno era'); E.add(st, 'escritorio', tr='whip', cam=TWO(0.4), dof=6,
      actors=[A('p', PROF, [-0.7, 0.2], s=dict(expr='smile', arms='point')), Sa(dict(expr='smile', arms='book', prop='book'), [0.8, 0.4])],
      ov=[tag(0.2, '👨‍🏫 ERA O PROFESSOR', 540, 190, 'yel'), tag(rel('quem pagava', st), '💳 A MENSALIDADE...', 540, 340, '', 3), tag(rel('era o pai', st), '...QUEM PAGAVA ERA O PAI!', 540, 1420, 'green', -3)])
st = at('os dois estavam'); E.add(st, 'jantar', tr='whip', cam=TWO(0.2), dof=6,
      actors=[Ri(dict(expr='happy', arms='hug'), [-0.5, 0.4]), Sa(dict(expr='happy', arms='hugL'), [0.5, 0.4])],
      ov=[tag(0.2, '🤫 UM SEGREDO PRO OUTRO', 540, 190, 'yel'), dict(t0=0.5, kind='hearts'), tag(rel('quase estragou', st), '😬 E A MARCELA QUASE ESTRAGOU', 540, 340, 'red', 3)])
st = at('seis meses'); E.add(st, 'escola', tr='whip', ease='io', cam=cam([0, 2.4, 8.8], [0, 2.2, 7.2], [0, 1.6, -0.6]), dof=4,
      actors=[Sa(dict(expr='happy', arms='up'), [-0.7, 0.2], ch=SANDRA_B), Mc(dict(expr='cry', mouth='smile', arms='hold', prop='scroll'), [0.9, 0.8])],
      ov=[tag(0.2, '🎓 6 MESES DEPOIS: FORMATURA', 540, 190, 'yel'), card('DESCULPA, MÃE ❤️<br>EU TENHO ORGULHO<br>DE VOCÊ', rel('cartaz', st), 1400), dict(t0=rel('desculpa', st), kind='hearts')])
st = at('qual nome'); E.add(st, 'escola', cam=MED(0.2), dof=8,
      actors=[Mc(dict(expr='smile', arms='wave'))],
      ov=[tag(0.1, '<div style="white-space:normal;width:760px;text-align:center;font-size:58px">QUAL NOME EU FAÇO NO PRÓXIMO? COMENTA 👇</div>', 540, 300, 'yel', -2)])
E.finish()
