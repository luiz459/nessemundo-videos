from nm import *
E = Ep(50); at, rel = E.at, E.rel
LA = dict(hair='long', hairColor='#1a120e', shirt='#ff8a6a', buttons=False, belt=False, pants='#3a3a5a', scale=0.9)
PE = dict(hair='short', hairColor='#2a1a14', sideburns=True, skin='#c8946a', shirt='#3a7ab8', pocket=True, pants='#2a2a34', scale=0.97)
AM1 = dict(hair='bald', hairColor='#5a3420', glasses=True, shirt='#8ab848', pocket=True, pants='#3a3a3a', scale=0.97)
AM2 = dict(hair='bun', hairColor='#7a4a2a', shirt='#e86a9a', buttons=False, belt=False, pants='#a84a7a', scale=0.92)
def col(v):
    n = int(v.rstrip('%')); return '#1a9a4a' if n > 50 else '#d88a00' if n > 15 else '#e8342e'
def B(t0, v, t1=None, sfx='tick', size=120, label='🔋 BATERIA DO CASAL'): return counter(t0, label, v, 540, 1600, col(v), t1=t1, sfx=sfx, size=size)
La = lambda s, at_=[-0.7, 0.6], **k: A('l', LA, at_, s=s, **k)
Pe = lambda s, at_=[0.7, 0.6], **k: A('p', PE, at_, s=s, **k)
TBL = [dict(id='t', kind='table', w=3.2, h=2.0, at=[0, 0, 1.4], plates=2)]

st = 0.0
E.add(st, 'apto', ease='io', cam=TWO(0.4), dof=6,
      actors=[La(dict(expr='angry', look=[-1, 0])), Pe(dict(expr='angry', look=[1, 0]))],
      ov=title(50, 'TODO CASAL DIVIDE UMA BATERIA<br><b style="color:#e8342e">CADA BRIGA GASTA UM POUCO</b>') + [B(0.0, '100%', t1=1.0, sfx='none'), B(1.0, '97%')])
st = at('a lari e o pedro'); E.add(st, 'praia_tarde', tr='whip', cam=TWO(0.2), dof=5, punch=[rel('cem', st)],
      actors=[La(dict(expr='happy', arms='hug'), [-0.45, 0.6]), Pe(dict(expr='happy', arms='hugL'), [0.5, 0.6])],
      ov=[tag(0.1, '❤️ LARI E PEDRO: 3 ANOS', 540, 200, 'yel'), B(rel('cem', st), '100%', size=150), dict(t0=0.3, kind='hearts')])
st = at('primeira briga'); E.add(st, 'cozinha', tr='whip', cam=TWO(0.4), dof=6, punch=[rel('noventa', st)],
      actors=[La(dict(expr='angry', arms='point', look=[1, 0])), Pe(dict(expr='angry', arms='hips', look=[-1, 0]))],
      ov=[tag(rel('louça', st), '🍽️ BRIGA Nº 1: A LOUÇA', 540, 200, 'red'), B(0.0, '100%', t1=rel('noventa', st), sfx='none'), B(rel('noventa', st), '97%')])
st = at('depois o atraso'); E.add(st, 'apto', tr='whip', cam=TWO(0.4), dof=6,
      actors=[La(dict(expr='furious', arms='point', look=[1, 0])), Pe(dict(expr='angry', look=[-1, 0]))],
      ov=[tag(rel('atraso', st), '🎂 ATRASO NO NIVER DA SOGRA', 540, 200, 'red', -3), tag(rel('senha', st), '🔒 A SENHA DO CELULAR', 540, 340, 'red', 3),
          B(0.0, '97%', t1=rel('noventa', st), sfx='none'), B(rel('noventa', st), '91%', t1=rel('oitenta', st)), B(rel('oitenta', st), '84%')])
st = at('e tinha um detalhe'); E.add(st, 'apto', cam=CLOSE(0.6, -0.4), dof=11, punch=[rel('nunca', st)],
      actors=[La(dict(expr='worried', look=[0, 1]), [-0.4, 0.6])],
      ov=[tag(rel('a bateria não', st), '⚠️ A BATERIA NÃO CARREGA SOZINHA', 540, 200, 'yel'), tag(rel('nunca', st), 'NUNCA.', 540, 340, 'red', 3), B(0.0, '84%', sfx='none')])
st = at('os dois tinham'); E.add(st, 'apto', tr='whip', cam=TWO(0.4), dof=6,
      actors=[La(dict(expr='sly', arms='hips', look=[1, 0])), Pe(dict(expr='sly', arms='hips', look=[-1, 0]))],
      ov=[tag(rel('quem errou', st), '📜 QUEM ERROU, PEDE DESCULPA', 540, 200, 'yel'), tag(rel('o problema', st), '"EU NÃO ERREI" 🙄', 270, 400, '', -5), tag(rel('nunca tinham', st), '"NEM EU" 🙄', 800, 400, '', 5), B(0.0, '84%', sfx='none')])
st = at('então ninguém pedia'); E.add(st, 'quarto', tr='whip', cam=TWO(0.4), dof=6,
      actors=[La(dict(expr='sad', look=[-1, 0])), Pe(dict(expr='sad', look=[1, 0]))],
      ov=[tag(rel('dormir de costas', st), '🛏️ DORMIAM DE COSTAS', 540, 200, 'blue'),
          B(0.0, '84%', t1=rel('sessenta', st), sfx='none'), B(rel('sessenta', st), '60%', t1=rel('quarenta', st)), B(rel('quarenta', st), '40%', t1=rel('vinte', st)), B(rel('vinte', st), '20%')])
st = at('com quinze'); E.add(st, 'jantar', tr='whip', cam=TWO(0.4), dof=6, props=TBL,
      actors=[La(dict(expr='neutral', arms='phone', prop='phone')), Pe(dict(expr='neutral', arms='phone', prop='phone'))],
      ov=[tag(rel('pararam de conversar', st), '🤐 PARARAM DE CONVERSAR', 540, 200, 'yel'), tag(rel('jantavam', st), '📱 JANTAR OLHANDO O CELULAR', 540, 340, '', 3),
          B(0.0, '15%', t1=rel('em silêncio', st)), B(rel('em silêncio', st), '12%')])
st = at('os amigos deles'); E.add(st, 'varanda', tr='whip', cam=TWO(0.4), dof=6,
      actors=[A('a', AM1, [-0.45, 0.6], s=dict(expr='happy', arms='hug')), A('b', AM2, [0.5, 0.6], s=dict(expr='happy', arms='hugL'), talk=[[rel('sei lá', st), rel('resolve', st) + 0.4]])],
      ov=[tag(0.2, '💍 CASADOS HÁ 10 ANOS', 540, 200, 'yel'), tag(rel('sei lá', st), '"SEI LÁ, A GENTE SÓ SE RESOLVE" 🤷', 540, 340, '', 3), B(0.0, '100%', label='🔋 BATERIA DOS AMIGOS', sfx='none')])
st = at('com cinco'); E.add(st, 'apto_noite', tr='whip', cam=MED(0.4, -0.4), dof=8,
      actors=[La(dict(expr='cry', arms='bag', prop='bag'), [-0.4, 0.6])],
      ov=[tag(rel('fez a mala', st), '🧳 FEZ A MALA', 540, 200, 'red'), B(0.0, '5%')])
st = at('com três'); E.add(st, 'apto_noite', tr='whip', cam=TWO(0.4), dof=6,
      actors=[La(dict(expr='cry', arms='bag', prop='bag', look=[1, 0])), Pe(dict(expr='sad', look=[-1, 0]))],
      ov=[tag(rel('abriu a porta', st), '🚪 ABRIU A PORTA', 540, 200, 'yel'), tag(rel('o pedro', st), 'O PEDRO ESTAVA NO CORREDOR', 540, 340, '', 3),
          B(0.0, '3%', t1=0.6), B(1.0, '3%', t1=1.6, sfx='none'), B(2.0, '3%', sfx='none')])
st = at('ele não pediu'); E.add(st, 'apto_noite', cam=CLOSE(0.6, 0.4), dof=11,
      actors=[Pe(dict(expr='sad'), [0.4, 0.6])],
      ov=[tag(rel('louça', st), '❌ A LOUÇA', 540, 200, '', -4), tag(rel('sogra', st), '❌ A SOGRA', 300, 340, '', 4), tag(rel('senha', st), '❌ A SENHA', 780, 460, '', -4), B(0.0, '3%', sfx='none')])
st = at('ele disse desculpa'); E.add(st, 'apto_noite', cam=CLOSE(0.4, 0.4), dof=11,
      actors=[Pe(dict(expr='cry'), [0.4, 0.6], talk=[[rel('desculpa', st), rel('pra mim', st) + 0.4]])],
      ov=[tag(rel('desculpa', st), '"DESCULPA."', 540, 200, 'yel'), tag(rel('eu não lembro', st), '<div style="white-space:normal;width:760px;text-align:center">"NÃO LEMBRO O MOTIVO DE NENHUMA BRIGA"</div>', 540, 360, '', 3),
          tag(rel('só lembro', st), '<div style="white-space:normal;width:760px;text-align:center">"SÓ LEMBRO DE VOCÊ DORMINDO DE COSTAS PRA MIM"</div>', 540, 1380, 'red', -2), B(0.0, '3%', sfx='none')])
st = at('a bateria piscou'); E.add(st, 'apto_noite', tr='whip', cam=TWO(0.2), dof=6, punch=[rel('subiu', st)], boom=[rel('subiu', st)], shake=[rel('subiu', st)],
      actors=[La(dict(expr='surprise', arms='bag', prop='bag', look=[1, 0])), Pe(dict(expr='surprise', look=[-1, 0]))],
      ov=[B(0.0, '3%', t1=0.3, sfx='none'), B(0.6, '3%', t1=0.9), B(rel('subiu', st), '3%', t1=rel('quatro', st), sfx='none'), tag(rel('subiu', st), '⚡ PELA PRIMEIRA VEZ, SUBIU', 540, 200, 'green'),
          B(rel('quatro', st), '4%', t1=rel('cinco', st)), B(rel('cinco', st), '5%', t1=rel('vinte', st)), B(rel('vinte', st), '20%', sfx='chime', size=150)])
st = at('a lari largou'); E.add(st, 'apto_noite', cam=TWO(0.2), dof=6,
      actors=[La(dict(expr='cry', arms='hug', look=[1, 0]), [-0.5, 0.6], talk=[[rel('desculpa', st), rel('também', st) + 0.4]]), Pe(dict(expr='happy', arms='hugL', look=[-1, 0]), [0.55, 0.6])],
      ov=[tag(rel('largou', st), '🧳 LARGOU A MALA', 540, 200, 'yel'), tag(rel('desculpa', st), '"DESCULPA TAMBÉM"', 540, 340, '', 3),
          B(0.0, '20%', t1=rel('cinquenta', st), sfx='none'), B(rel('cinquenta', st), '50%', sfx='chime', size=150), dict(t0=rel('cinquenta', st), kind='hearts')])
st = at('nesse mundo a bateria'); E.add(st, 'apto', tr='whip', ease='io', cam=cam([0, 2.3, 7.8], [0, 2.1, 6.2], [0, 1.6, -0.4]), dof=4,
      actors=[La(dict(expr='happy', arms='hug'), [-0.45, 0.6]), Pe(dict(expr='happy', arms='hugL'), [0.5, 0.6])],
      ov=[tag(rel('não carrega', st), '<div style="white-space:normal;width:760px;text-align:center">❌ NÃO CARREGA QUANDO ALGUÉM GANHA</div>', 540, 180, '', -2), tag(rel('carrega quando', st, 2), '<div style="white-space:normal;width:760px;text-align:center">✅ CARREGA QUANDO ALGUÉM DESISTE DE GANHAR</div>', 540, 470, 'green', 2), B(0.0, '50%', sfx='none'), dict(t0=0.4, kind='hearts')])
st = at('na sua relação'); E.add(st, 'apto', cam=TWO(0.2), dof=6,
      actors=[La(dict(expr='smile', arms='wave'), [-0.5, 0.6]), Pe(dict(expr='smile', arms='wave'), [0.55, 0.6])],
      ov=[tag(0.1, '<div style="white-space:normal;width:780px;text-align:center;font-size:58px">QUEM PEDE DESCULPA PRIMEIRO NA SUA RELAÇÃO? EU OU ELE/ELA 👇</div>', 540, 300, 'yel', -2)])
E.finish()
