from nm import *
E = Ep(49); at, rel = E.at, E.rel
JU = dict(hair='long', hairColor='#8a2a1a', shirt='#9a6ad8', buttons=False, belt=False, pants='#2b3f6b', scale=0.9)
JU_E = dict(JU, shirt='#f4f4f4', vest='#2a2a3a')
RE = dict(hair='bun', hairColor='#1a120e', glasses=True, skin='#c8946a', shirt='#f0c040', buttons=False, belt=False, pants='#3a5ab0', scale=0.9)
PUR = '#7a2ad8'
def M(t0, v, t1=None, sfx='pop', size=110, color=PUR): return counter(t0, '🟣 MARCAS NA MÃO DA JÚLIA', v, 540, 1600, color, bg='#f1e6ff', t1=t1, sfx=sfx, size=size)
Ju = lambda s, at_=[0, 0.6], ch=JU, **k: A('j', ch, at_, s=s, **k)
Re = lambda s, at_=[0, 0.6], **k: A('r', RE, at_, s=s, **k)
def phone(body, t0, t1=None): d = dict(kind='phone', state='custom', t0=t0, y=900, scale=1.45, body=body); d.update({'t1': t1} if t1 is not None else {}); return d
bub = lambda t: f'<div style="background:#fff;color:#141010;border-radius:26px;margin:14px 26px;padding:16px;font-size:40px;font-weight:700;text-align:left">{t}<div style="font-size:26px;color:#8a8a8a;text-align:right">visualizado ✓✓</div></div>'
DOTS = '<div style="font-size:64px;letter-spacing:6px;width:620px;text-align:center;line-height:1">' + '🟣' * 18 + '</div>'

st = 0.0
E.add(st, 'julia_quarto', ease='io', cam=CLOSE(0.6), dof=11,
      actors=[Ju(dict(expr='worried', look=[0, 1]))],
      ov=title(49, 'CADA VEZ QUE FALAM MAL DE VOCÊ<br><b style="color:#7a2ad8">APARECE UMA MARCA NA SUA MÃO</b>') + [M(0.0, '347', t1=1.0, sfx='none'), M(1.0, '348')])
st = at('a júlia tinha'); E.add(st, 'escola', tr='whip', cam=MED(0.4), dof=8, punch=[rel('trezentas', st)],
      actors=[Ju(dict(expr='sad'))],
      ov=[tag(0.1, '👩 JÚLIA, 22 ANOS', 540, 200, 'yel'), tag(rel('mais que', st), 'O RECORDE DA FACULDADE', 540, 340, '', 3), M(rel('trezentas', st), '348', size=130), raw(rel('trezentas', st) + 0.3, DOTS, 540, 1380, sfx='none')])
st = at('ela começou a desconfiar'); E.add(st, 'escritorio', tr='whip', cam=MED(0.4), dof=8,
      actors=[Ju(dict(expr='angry', look=[1, 0]))],
      ov=[tag(rel('colega', st), '🤨 A COLEGA DO ESTÁGIO?', 540, 200, 'yel', -3), tag(rel('o ex', st), '🤨 O EX?', 300, 360, '', 4), tag(rel('as amigas', st), '🤨 AS AMIGAS?', 780, 500, '', -4), M(0.0, '350', sfx='none')])
st = at('então ela foi'); E.add(st, 'apto', tr='whip', cam=MED(0.4), dof=8,
      actors=[Ju(dict(expr='angry', arms='phone', prop='phone'))],
      ov=[tag(rel('saiu', st), '🚪 SAIU DO GRUPO', 540, 200, 'red', -3), tag(rel('bloqueou', st), '⛔ BLOQUEOU O EX', 300, 360, 'red', 4), tag(rel('pediu', st), '🔁 TROCOU DE SETOR', 780, 500, 'red', -4), M(0.0, '352', sfx='none')])
st = at('só que as marcas'); E.add(st, 'apto_noite', tr='whip', cam=CLOSE(0.6), dof=11, punch=[rel('quinhentas', st)],
      actors=[Ju(dict(expr='surprise', look=[0, 1]))],
      ov=[tag(rel('com ela sozinha', st), '🌙 SOZINHA NO QUARTO', 540, 200, 'blue'), M(0.0, '352', t1=rel('à noite', st), sfx='none'), M(rel('à noite', st), '361', t1=rel('de madrugada', st)),
          M(rel('de madrugada', st), '377', t1=rel('quatrocentas', st)), M(rel('quatrocentas', st), '400', t1=rel('quinhentas', st)), M(rel('quinhentas', st), '500', color='#e8342e')])
st = at('ela passou a usar'); E.add(st, 'periferia', tr='whip', cam=MED(0.4), dof=6,
      actors=[Ju(dict(expr='sad', arms='hold'))],
      ov=[tag(rel('luva', st), '🧤 LUVA', 540, 200, 'yel'), tag(rel('no verão', st), '☀️ NO VERÃO', 300, 360, '', 4), tag(rel('trinta', st), '🌡️ 35°', 780, 470, 'red', -4)])
st = at('a única amiga'); E.add(st, 'apto_noite', tr='whip', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14,
      actors=[], ov=[phone('<div style="font-size:42px;color:#fff;font-weight:800;margin:10px 0 20px">💬 RÊ 💛</div>' + bub('KKKKK olha esse gato 🐱') + bub('esse aqui é a gente 😂') + bub('tô aqui tá? 💛'), 0.0),
                     tag(rel('rê', st), '💛 SÓ SOBROU A RÊ', 540, 200, 'yel'), tag(rel('mesmo sem resposta', st), 'MESMO SEM RESPOSTA', 540, 1720, 'red', -2)])
st = at('um dia a rê'); E.add(st, 'julia_quarto', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Re(dict(expr='happy', arms='wave', look=[1, 0]), [-0.7, 0.6]), Ju(dict(expr='surprise', look=[-1, 0]), [0.7, 0.6], ch=JU_E)],
      ov=[tag(0.2, '🚪 SEM AVISAR', 540, 200, 'yel'), tag(rel('entrevista', st), '💼 ENTREVISTA DE EMPREGO', 540, 340, '', 3)])
st = at('ela tirou a luva'); E.add(st, 'banheiro', tr='whip', cam=CLOSE(0.6), dof=11,
      actors=[Ju(dict(expr='sad'), ch=JU_E, talk=[[rel('que horrível', st), rel('contratar', st) + 0.5]])],
      ov=[tag(rel('olhou o reflexo', st), '🪞 OLHOU O REFLEXO', 540, 200, 'yel'), tag(rel('que horrível', st), '<div style="white-space:normal;width:760px;text-align:center">"QUE HORRÍVEL. NINGUÉM VAI TE CONTRATAR."</div>', 540, 1500, '', -2)])
st = at('e uma marca nova'); E.add(st, 'banheiro', cam=CLOSE(0.4), dof=11, punch=[rel('apareceu', st)], boom=[rel('apareceu', st)], shake=[rel('apareceu', st)],
      actors=[Ju(dict(expr='surprise'), ch=JU_E)],
      ov=[M(0.0, '511', t1=rel('apareceu', st), sfx='none'), M(rel('apareceu', st), '512', size=170, color='#e8342e'), tag(rel('na frente', st), '😳 NA FRENTE DAS DUAS', 540, 200, 'red')])
st = at('a júlia ficou parada'); E.add(st, 'banheiro', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Ju(dict(expr='surprise', look=[0, 1]), [-0.7, 0.6], ch=JU_E), Re(dict(expr='worried', look=[-1, 0]), [0.7, 0.6])],
      ov=[tag(0.2, '✋ OLHANDO A MÃO', 540, 200, 'yel'), M(0.0, '512', sfx='none', color='#e8342e')])
st = at('não era o ex'); E.add(st, 'banheiro', cam=CLOSE(0.6), dof=11, punch=[rel('quase todas', st)],
      actors=[Ju(dict(expr='cry'), ch=JU_E)],
      ov=[tag(0.1, '❌ NÃO ERA O EX', 540, 200, 'red', -3), tag(rel('não eram', st), '❌ NÃO ERAM AS AMIGAS', 540, 340, 'red', 3),
          tag(rel('quase todas', st), '<div style="white-space:normal;width:760px;text-align:center">QUASE TODAS ERAM <b style="color:#7a2ad8">DELA MESMA</b></div>', 540, 1380, 'yel', -2), M(0.0, '512', sfx='none', color='#e8342e')])
st = at('a rê sentou'); E.add(st, 'julia_quarto', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Ju(dict(expr='sad', look=[1, 0]), [-0.7, 0.6], ch=JU_E), Re(dict(expr='smile', arms='point', look=[-1, 0]), [0.7, 0.6], talk=[[rel('então agora', st), rel('de você', st) + 0.5]])],
      ov=[tag(rel('então agora', st), '<div style="white-space:normal;width:760px;text-align:center">"AGORA VOCÊ VAI OUVIR O QUE EU ACHO DE VOCÊ"</div>', 540, 260, 'yel', -2)])
st = at('e falou por'); E.add(st, 'julia_quarto', cam=TWO(0.2), dof=6,
      actors=[Ju(dict(expr='cry', look=[1, 0]), [-0.7, 0.6], ch=JU_E), Re(dict(expr='happy', arms='wave', look=[-1, 0]), [0.7, 0.6], talk=[[0.0, 2.0]])],
      ov=[tag(0.1, '⏱️ 10 MINUTOS', 540, 200, 'yel'), tag(rel('nenhuma', st), '❌ NENHUMA MARCA SUMIU', 540, 340, 'red', 3), tag(rel('elogio', st), 'ELOGIO NÃO APAGA MARCA', 540, 1380, '', -2), M(0.0, '512', sfx='none')])
st = at('mas no dia seguinte'); E.add(st, 'banheiro', tr='whip', cam=CLOSE(0.6), dof=11,
      actors=[Ju(dict(expr='closed'), ch=JU_E)],
      ov=[tag(0.1, '🌅 NO DIA SEGUINTE', 540, 200, 'yel'), tag(rel('não disse nada', st), '🤐 NÃO DISSE NADA', 300, 360, '', 4), tag(rel('só respirou', st), '😮‍💨 SÓ RESPIROU', 780, 480, '', -4)])
st = at('pela primeira vez'); E.add(st, 'julia_quarto', tr='whip', cam=MED(0.4), dof=8,
      actors=[Ju(dict(expr='smile'), ch=JU_E)],
      ov=[tag(0.2, '✅ NENHUMA MARCA NOVA', 540, 200, 'green'), M(0.0, '512', sfx='none', color='#1a9a4a')])
st = at('ela foi na entrevista'); E.add(st, 'escritorio', tr='whip', cam=MED(0.4), dof=8,
      actors=[Ju(dict(expr='happy', arms='wave'), ch=JU_E)],
      ov=[tag(0.2, '✋ SEM LUVA', 540, 200, 'yel'), tag(0.6, '💼 ENTREVISTA', 540, 340, '', 3)])
st = at('nesse mundo ninguém'); E.add(st, 'julia_quarto', tr='whip', ease='io', cam=cam([0, 2.3, 7.8], [0, 2.1, 6.2], [0, 1.6, -0.4]), dof=4,
      actors=[Ju(dict(expr='happy', arms='hug'), [-0.45, 0.6], ch=JU_E), Re(dict(expr='happy', arms='hugL'), [0.5, 0.6])],
      ov=[tag(0.2, '<div style="white-space:normal;width:800px;text-align:center">NINGUÉM FALA TÃO MAL DE VOCÊ QUANTO VOCÊ MESMO</div>', 540, 260, 'yel', -2), dict(t0=0.5, kind='hearts')])
st = at('quantas dessas'); E.add(st, 'julia_quarto', cam=MED(0.2), dof=8,
      actors=[Ju(dict(expr='smile', arms='wave'), ch=JU_E)],
      ov=[tag(0.1, '<div style="white-space:normal;width:780px;text-align:center;font-size:58px">QUANTAS DESSAS MARCAS SERIAM SUAS? RESPONDE COM UM NÚMERO 👇</div>', 540, 300, 'yel', -2)])
E.finish()
