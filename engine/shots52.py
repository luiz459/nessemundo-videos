from nm import *
E = Ep(52); at, rel = E.at, E.rel
TEO = dict(hair='spiky', hairColor='#1a120e', skin='#c8946a', shirt='#1a1a1a', buttons=False, belt=False, pants='#6a6a7a', scale=0.95)
MAE = dict(hair='bun', hairColor='#8a8a8a', glasses=True, shirt='#6aa8e8', apron='#fff3d0', buttons=False, belt=False, pants='#4a7ab8', scale=0.9)
ANT = dict(hair='bald', hairColor='#ddd', hat='cap', hatColor='#2a3a6a', mustache='walrus', mustacheColor='#ddd', shirt='#2a3a6a', tie='#e8c040', pants='#2a2a40', scale=0.95)
DIE = dict(hair='short', hairColor='#1a120e', hat='cap', hatColor='#e8342e', skin='#8a5a3a', shirt='#3aa86a', buttons=False, belt=False, pants='#2b3f6b', scale=0.95)
GR = '#5a5a6a'
def F(t0, v, t1=None, sfx='tick', size=130, color=GR): return counter(t0, '💭 SENTIRIAM SUA FALTA', v, 540, 1600, color, bg='#eef0f4', t1=t1, sfx=sfx, size=size)
Te = lambda s, at_=[0, 0.6], **k: A('t', TEO, at_, s=s, **k)
def phone(body, t0, t1=None): d = dict(kind='phone', state='custom', t0=t0, y=900, scale=1.45, body=body); d.update({'t1': t1} if t1 is not None else {}); return d
bub = lambda t, c='#fff', fc='#141010', foot='': f'<div style="background:{c};color:{fc};border-radius:26px;margin:14px 26px;padding:16px;font-size:38px;font-weight:700;text-align:left">{t}{foot}</div>'
big = lambda t, c='#fff', fc='#141010': f'<div style="background:{c};color:{fc};border:6px solid #141010;border-radius:30px;width:640px;padding:22px 28px;font-size:50px;font-weight:800;text-align:left;white-space:normal">{t}</div>'
seen = '<div style="font-size:24px;color:#8a8a8a;text-align:right">visualizado ✓✓</div>'
hdr = lambda t: f'<div style="font-size:42px;color:#fff;font-weight:800;margin:10px 0 20px">{t}</div>'

st = 0.0
E.add(st, 'apto', ease='io', cam=MED(0.4), dof=8,
      actors=[Te(dict(expr='happy', arms='phone', prop='phone'))],
      ov=title(52, 'TODO MUNDO VÊ NO PEITO<br><b style="color:#5a5a6a">QUANTAS PESSOAS SENTIRIAM SUA FALTA</b>') + [tag(0.4, '📱 214 MIL SEGUIDORES', 540, 1380, 'blue', 2, sfx='none'), F(0.0, '4', t1=1.2, sfx='none'), F(1.2, '3')])
st = at('o teo tinha'); E.add(st, 'apto', tr='whip', cam=MED(0.4), dof=8, punch=[rel('três', st)],
      actors=[Te(dict(expr='smile', arms='phone', prop='phone'))],
      ov=[tag(0.1, '🤳 TEO, 24 ANOS', 540, 200, 'yel'), tag(rel('duzentos', st), '📱 214 MIL SEGUIDORES', 540, 340, 'blue', 3), F(rel('três', st), '3', size=170)])
st = at('nos comentários'); E.add(st, 'apto', tr='whip', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14,
      actors=[], ov=[phone(hdr('💬 COMENTÁRIOS') + bub('tá quebrado, mano KKKK') + bub('3?? 💀💀') + bub('bugou o peito dele 😂'), 0.0), tag(rel('ria', st), '😂 RIA E POSTAVA DE NOVO', 540, 1720, 'yel', -2)])
st = at('até que ele fez'); E.add(st, 'apto_noite', tr='whip', cam=MED(0.4), dof=8, punch=[rel('três', st)],
      actors=[Te(dict(expr='happy', arms='wave'))],
      ov=[tag(rel('maior live', st), '🔴 A MAIOR LIVE DA VIDA', 540, 200, 'red'), tag(rel('quarenta', st), '👀 40 MIL AO VIVO', 540, 340, '', 3), F(0.0, '3', t1=rel('três', st), sfx='none'), F(rel('três', st), '3', size=170),
          tag(rel('nem um', st), 'NEM 1 A MAIS', 540, 1380, 'red', -2)])
st = at('aí ele começou'); E.add(st, 'apto_noite', cam=CLOSE(0.6), dof=11,
      actors=[Te(dict(expr='worried', look=[0, 1]))],
      ov=[tag(0.2, 'QUEM ERAM OS 3?', 540, 200, 'yel'), raw(rel('quem eram', st), '<div style="font-size:120px;letter-spacing:40px">❓❓❓</div>', 540, 1400), F(0.0, '3', sfx='none')])
st = at('a primeira era'); E.add(st, 'periferia', tr='whip', cam=MED(0.4), dof=6,
      actors=[A('m', MAE, [0, 0.6], s=dict(expr='smile', arms='wave'))],
      ov=[tag(rel('a mãe', st), '1️⃣ A MÃE', 540, 200, 'yel'), tag(rel('que ele', st), '📵 2 MESES SEM LIGAR PRA ELA', 540, 340, 'red', 3)])
st = at('o segundo ele'); E.add(st, 'periferia', tr='whip', cam=MED(0.4), dof=6,
      actors=[A('a', ANT, [0, 0.6], s=dict(expr='happy', arms='wave'), talk=[[rel('perguntava', st), rel('almoçado', st) + 0.4]])],
      ov=[tag(rel('seu antônio', st), '2️⃣ SEU ANTÔNIO, O PORTEIRO', 540, 200, 'yel'), tag(rel('perguntava', st), '"JÁ ALMOÇOU, MENINO?" 🍱', 540, 340, '', 3)])
st = at('o terceiro'); E.add(st, 'apto', tr='whip', cam=CLOSE(0.6), dof=11,
      actors=[Te(dict(expr='worried'))],
      ov=[tag(0.1, '3️⃣ ❓', 540, 200, 'yel'), tag(rel('não fazia', st), 'NÃO FAZIA IDEIA', 540, 340, '', 3)])
st = at('então ele parou'); E.add(st, 'apto', tr='whip', cam=MED(0.4), dof=8,
      actors=[Te(dict(expr='sly', arms='hips'))],
      ov=[tag(rel('uma semana', st), '📵 1 SEMANA SEM POSTAR', 540, 200, 'yel'), tag(rel('pra testar', st), '🧪 PRA TESTAR', 540, 340, '', 3)])
st = at('os seguidores nem'); E.add(st, 'apto', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14,
      actors=[], ov=[phone(hdr('🔔 NOTIFICAÇÕES') + '<div style="font-size:150px;margin-top:60px">🦗</div><div style="font-size:60px;color:#fff;font-weight:900">0 NOVAS</div>', 0.0),
                     tag(rel('ninguém', st), 'NINGUÉM PERGUNTOU NADA', 540, 1720, 'red', -2)])
st = at('só chegaram'); E.add(st, 'apto', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14,
      actors=[], ov=[phone(hdr('📥 3 MENSAGENS'), 0.0), raw(rel('da mãe', st), big('👩 MÃE: filho, tá tudo bem? ❤️'), 540, 720, sfx='pop'),
                     raw(rel('do seu antônio', st), big('📝 "tá vivo, menino?" — Antônio', '#fff6b0'), 540, 980, sfx='pop'),
                     raw(rel('e uma de', st), big('❔ número desconhecido', '#3a8ae8', '#fff'), 540, 1230, sfx='pop')])
st = at('era do diego'); E.add(st, 'apto', tr='whip', cam=CLOSE(0.6), dof=11, punch=[rel('diego', st)],
      actors=[Te(dict(expr='surprise'))],
      ov=[tag(rel('diego', st), '3️⃣ DIEGO', 540, 200, 'yel'), tag(rel('melhor amigo', st), 'MELHOR AMIGO DE INFÂNCIA', 540, 340, '', 3), tag(rel('deixou no vácuo', st), '✓✓ NO VÁCUO DESDE A FAMA', 540, 1400, 'red', -2)])
st = at('cinco anos'); E.add(st, 'apto', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14,
      actors=[], ov=[phone(hdr('💬 DIEGO') + bub('2021: feliz aniversário, irmão 🎉', foot=seen) + bub('2023: parabéns, Teo 🙌', foot=seen) + bub('2025: feliz aniversário 🎉', foot=seen), 0.0),
                     tag(rel('todo ano', st), 'TODO ANO. MESMO ASSIM.', 540, 1720, 'yel', -2)])
st = at('o teo foi'); E.add(st, 'periferia', tr='whip', cam=MED(0.4), dof=6,
      actors=[Te(dict(expr='worried'))],
      ov=[tag(rel('bateu', st), '🚪 BATEU NA PORTA', 540, 200, 'yel'), tag(rel('não sabia', st), 'NÃO SABIA O QUE FALAR', 540, 340, '', 3)])
st = at('o diego abriu'); E.add(st, 'periferia', cam=TWO(0.4), dof=6,
      actors=[Te(dict(expr='worried', look=[1, 0]), [-0.7, 0.6]), A('d', DIE, [0.7, 0.6], s=dict(expr='sly', arms='hips', look=[-1, 0]), talk=[[rel('demorou', st), rel('hein', st) + 0.4]])],
      ov=[tag(rel('demorou', st), '"DEMOROU, HEIN." 😏', 540, 220, 'yel'), dict(t0=rel('hein', st) + 0.3, kind='hearts')])
st = at('no mês seguinte'); E.add(st, 'apto', tr='whip', cam=MED(0.4), dof=8,
      actors=[Te(dict(expr='happy', arms='phone', prop='phone'))],
      ov=[tag(rel('perdeu', st), '📉 -100 MIL SEGUIDORES', 540, 200, 'red', -3), tag(rel('ligou', st), '📞 LIGOU PRA MÃE TODA SEMANA', 540, 340, '', 3), tag(rel('almoçou', st), '🍱 ALMOÇO COM O SEU ANTÔNIO', 540, 1380, 'green', -2)])
st = at('e o número no peito'); E.add(st, 'apto', cam=CLOSE(0.6), dof=11, punch=[rel('onze', st)], boom=[rel('onze', st)],
      actors=[Te(dict(expr='happy'))],
      ov=[F(0.0, '3', t1=rel('onze', st), sfx='none'), F(rel('onze', st), '11', size=190, color='#1a9a4a', sfx='chime'), dict(t0=rel('onze', st), kind='hearts')])
st = at('nesse mundo seguidor'); E.add(st, 'periferia', tr='whip', ease='io', cam=cam([0, 2.3, 7.8], [0, 2.1, 6.2], [0, 1.6, -0.4]), dof=4,
      actors=[Te(dict(expr='happy', arms='hug'), [-0.45, 0.6]), A('d', DIE, [0.5, 0.6], s=dict(expr='happy', arms='hugL'))],
      ov=[tag(rel('seguidor', st), 'SEGUIDOR NÃO SENTE FALTA', 540, 220, 'yel'), F(0.0, '11', sfx='none', color='#1a9a4a')])
st = at('quantas pessoas você'); E.add(st, 'apto', cam=MED(0.2), dof=8,
      actors=[Te(dict(expr='smile', arms='wave'))],
      ov=[tag(0.1, '<div style="white-space:normal;width:780px;text-align:center;font-size:58px">QUANTAS PESSOAS ESTÃO NO SEU NÚMERO? RESPONDE COM UM NÚMERO 👇</div>', 540, 300, 'yel', -2)])
E.finish()
