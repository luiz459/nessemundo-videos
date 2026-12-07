from nm import *
E = Ep(43); at, rel = E.at, E.rel
ANA = dict(hair='long', hairColor='#5a2a14', shirt='#e86a9a', buttons=False, belt=False, pants='#3a3a5a', scale=0.9)
LEO = dict(hair='spiky', hairColor='#1a120e', skin='#e8c8a4', shirt='#3a8ae8', pocket=True, pants='#2a2a3a', scale=0.98)
LEO_T = dict(LEO, shirt='#ffffff', vest='#2a2a3a', tie='#c8282a')
BIA = dict(hair='bun', hairColor='#e8b850', shirt='#3ab8a8', buttons=False, belt=False, pants='#e8e0d0', scale=0.9)
CAROL = dict(hair='short', hairColor='#1a120e', glasses=True, shirt='#f0c040', buttons=False, belt=False, pants='#2b3f6b', scale=0.9)
def F(t0, v, t1=None, color='#d81e1e', sfx='tick', label='💔 FIM DO NAMORO', size=110): return counter(t0, label, v, 540, 1600, color, t1=t1, sfx=sfx, size=size)
An = lambda s, at_=[0, 0.6], **k: A('a', ANA, at_, s=s, **k)
Le = lambda s, at_=[0, 0.6], **k: A('l', LEO, at_, s=s, **k)
def phone(body, t0, t1=None): d = dict(kind='phone', state='custom', t0=t0, y=960, scale=1.45, body=body); d.update({'t1': t1} if t1 is not None else {}); return d
bub = lambda t, c='#fff', fc='#141010': f'<div style="background:{c};color:{fc};border-radius:26px;margin:16px 26px;padding:18px;font-size:40px;font-weight:700;text-align:left">{t}</div>'

st = 0.0
E.add(st, 'praia_tarde', ease='io', cam=cam([0, 2.4, 8.8], [0, 2.2, 7.2], [0, 1.6, -0.6]), dof=3,
      actors=[An(dict(expr='happy', arms='hug'), [-0.45, 0.6]), Le(dict(expr='happy', arms='hugL'), [0.5, 0.6])],
      ov=title(43, 'TODO CASAL VÊ QUANTOS DIAS<br><b style="color:#d81e1e">FALTAM PRO NAMORO ACABAR</b>') + [F(0.6, '365 DIAS', sfx='none')])
st = at('a ana e o léo'); E.add(st, 'praia_tarde', tr='whip', cam=TWO(0.4), dof=5, punch=[rel('trezentos', st)],
      actors=[An(dict(expr='smile', look=[1, 0]), [-0.7, 0.6]), Le(dict(expr='smile', look=[-1, 0]), [0.7, 0.6])],
      ov=[tag(0.2, '❤️ ANA E LÉO: 2 ANOS', 540, 190, 'yel'), F(rel('trezentos', st), '365 DIAS'), dict(t0=0.4, kind='hearts')])
st = at('as amigas'); E.add(st, 'role', tr='whip', cam=cam([0, 2.3, 8.4], [0, 2.2, 7.2], [0, 1.6, -0.6]), dof=4, punch=[rel('nove mil', st)],
      actors=[A('b', BIA, [-1.05, 0.5], s=dict(expr='happy')), An(dict(expr='worried'), [0, 1.1]), A('c', CAROL, [1.05, 0.5], s=dict(expr='happy'))],
      ov=[tag(rel('bia', st), 'BIA: 2.000 DIAS', 300, 260, 'green', -4), tag(rel('carol', st), 'CAROL: 9.000 DIAS', 780, 340, 'green', 4), tag(rel('nó na garganta', st), '😣 NÓ NA GARGANTA', 540, 1420, 'red', -2), F(0.0, '356 DIAS', sfx='none')])
st = at('ela fez de tudo'); E.add(st, 'jantar', tr='whip', cam=TWO(0.4), dof=6,
      actors=[An(dict(expr='happy', arms='hold'), [-0.7, 0.6]), Le(dict(expr='surprise'), [0.7, 0.6])], props=[dict(id='t', kind='table', w=3.2, h=2.0, at=[0, 0, 1.4], plates=2)],
      ov=[tag(0.1, 'TUDO PRA MUDAR O NÚMERO', 540, 190, 'yel'), tag(rel('jantar surpresa', st), '🕯️ JANTAR SURPRESA', 540, 340, '', 3), F(0.0, '340 DIAS', sfx='none')])
st = at('viagem pra praia'); E.add(st, 'praia', tr='whip', cam=TWO(0.4), dof=4,
      actors=[An(dict(expr='happy', arms='wave'), [-0.7, 0.6]), Le(dict(expr='happy'), [0.7, 0.6])], ov=[tag(0.1, '🏖️ VIAGEM PRA PRAIA', 540, 200, 'yel'), F(0.0, '322 DIAS', sfx='none')])
st = at('bilhete'); E.add(st, 'cozinha', tr='whip', cam=MED(0.4), dof=7,
      actors=[An(dict(expr='smile', arms='hold'))], ov=[tag(0.1, '💌 BILHETE NA MARMITA', 540, 200, 'yel'), F(0.0, '310 DIAS', sfx='none')])
st = at('o contador não'); E.add(st, 'cozinha', cam=CLOSE(0.6), dof=11, punch=[rel('descia', st)],
      actors=[An(dict(expr='sad'))],
      ov=[tag(0.2, '❌ NÃO MEXIA', 540, 200, 'red'), F(0.0, '310 DIAS', t1=rel('descia', st), sfx='none'), F(rel('descia', st), '309 DIAS'), tag(rel('descia', st), '⬇️ 1 POR DIA', 820, 1400, 'red', 6)])
st = at('ela pesquisou'); E.add(st, 'apto_noite', tr='whip', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14,
      actors=[], ov=[phone('<div style="font-size:42px;color:#fff;font-weight:800;margin:10px 0 20px">🔎 PESQUISAR</div>' + bub('como mudar o contador do namoro') + '<div style="font-size:120px;margin-top:40px">🤷</div><div style="font-size:44px;color:#ff6a6a;font-weight:900">0 RESULTADOS</div>', 0.0),
                     tag(rel('o fim', st), '📌 O FIM JÁ ESTAVA MARCADO', 540, 1660, 'red', -2)])
st = at('com duzentos'); E.add(st, 'cidade', tr='whip', ease='io', cam=cam([0, 2.4, 8.8], [0, 2.2, 7.4], [0, 1.6, -0.8]), dof=4,
      actors=[An(dict(expr='sad'), [-0.3, 0.6], to=[-2.2, -0.4], t0=0.6), Le(dict(expr='worried', look=[-1, 0]), [0.8, 0.4])],
      ov=[tag(0.2, '↔️ SE AFASTANDO', 540, 200, 'yel'), tag(rel('doer menos', st), 'PRA DOER MENOS DEPOIS', 540, 340, '', 3), F(0.0, '200 DIAS')])
st = at('com cem'); E.add(st, 'banheiro', tr='whip', cam=MED(0.4), dof=8,
      actors=[An(dict(expr='cry'))],
      ov=[dict(t0=0.0, kind='rain'), tag(0.3, '🚿 CHORAVA NO BANHO', 540, 200, 'blue'), tag(rel('e dizia', st), '"TÁ TUDO BEM" 🙂', 540, 340, '', 3), F(0.0, '100 DIAS')])
st = at('com trinta'); E.add(st, 'role', tr='whip', cam=TWO(0.4), dof=6,
      actors=[A('b', BIA, [-0.7, 0.4], s=dict(expr='sly', arms='point', look=[1, 0]), talk=[[rel('termina', st), rel('decide', st) + 0.5]]), An(dict(expr='worried', look=[-1, 0]), [0.7, 0.6])],
      ov=[tag(rel('termina', st), '"TERMINA VOCÊ PRIMEIRO"', 540, 200, 'yel'), tag(rel('pelo menos', st), '"PELO MENOS VOCÊ DECIDE"', 540, 350, '', 3), F(0.0, '30 DIAS')])
st = at('a ana escreveu'); E.add(st, 'apto_noite', tr='whip', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14,
      actors=[], ov=[phone('<div style="font-size:42px;color:#fff;font-weight:800;margin:10px 0 20px">💬 LÉO ❤️</div>' + bub('a gente precisa conversar... acho melhor terminar.', '#3ad86a') + '<div style="margin-top:60px"><span class="pbtn" style="background:#3a8ae8">ENVIAR ➤</span></div>', 0.0),
                     tag(rel('ficou com o dedo', st), '👆 DEDO NO BOTÃO...', 540, 1660, 'red', -2)])
st = at('mas o léo ligou'); E.add(st, 'apto_noite', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, punch=[0.0],
      actors=[], ov=[dict(kind='phone', state='custom', t0=0.0, y=960, scale=1.45, body='<div style="font-size:160px;margin-top:80px">📞</div><div style="font-size:70px;color:#fff;font-weight:900">LÉO ❤️</div><div style="font-size:40px;color:#9ad0ff">chamando...</div>')])
st = at('ele queria'); E.add(st, 'cidade_noite', tr='whip', cam=MED(0.4), dof=8,
      actors=[Le(dict(expr='smile', arms='phone', prop='phone'), talk=[[0.2, 3.0]])],
      ov=[tag(0.2, '🍝 JANTAR HOJE?', 540, 200, 'yel'), tag(rel('mesmo restaurante', st), 'MESMO RESTAURANTE DO 1º ENCONTRO', 540, 350, '', 3)])
st = at('a ana foi'); E.add(st, 'restaurante', tr='whip', cam=TWO(0.4), dof=6,
      actors=[An(dict(expr='sad', look=[1, 0]), [-0.7, 0.4]), A('l', LEO_T, [0.7, 0.4], s=dict(expr='smile', look=[-1, 0]))], props=[dict(id='t', kind='table', w=3.2, h=2.0, at=[0, 0, 1.3], plates=2)],
      ov=[tag(0.2, '👋 PRA SE DESPEDIR', 540, 200, 'yel'), F(0.0, '2 DIAS', t1=rel('um dia', st), sfx='none'), F(rel('um dia', st), '1 DIA')])
st = at('à meia-noite'); E.add(st, 'restaurante', cam=CLOSE(0.6, -0.4), dof=11, punch=[rel('zero', st)], boom=[rel('zero', st)], shake=[rel('zero', st)],
      actors=[An(dict(expr='surprise'), [-0.4, 0.6])],
      ov=[tag(0.0, '🕛 00:00', 540, 200, 'red'), F(0.0, '1 DIA', t1=rel('zero', st), sfx='none'), F(rel('zero', st), '0', size=200)])
st = at('e o léo se ajoelhou'); E.add(st, 'restaurante', tr='whip', cam=TWO(0.4), dof=6, punch=[rel('caixinha', st)],
      actors=[An(dict(expr='surprise', arms='cover'), [-0.7, 0.4]), A('l', LEO_T, [0.6, 0.6], y=0.85, s=dict(expr='happy', arms='point', look=[-1, 0]))],
      ov=[tag(rel('ajoelhou', st), '🧎 AJOELHOU', 540, 200, 'yel'), raw(rel('caixinha', st), '<div style="font-size:150px">💍</div>', 700, 1050, sfx='chime'), F(0.0, '0', size=200, sfx='none')])
st = at('o contador piscou'); E.add(st, 'restaurante', cam=MED(0.2, -0.4), dof=8, punch=[rel('mudou', st)],
      actors=[An(dict(expr='surprise'), [-0.4, 0.6])],
      ov=[F(0.0, '0', t1=0.25, size=200, sfx='none'), F(0.5, '0', t1=0.75, size=200, sfx='tick'), F(1.0, '0', t1=rel('mudou', st), size=200, sfx='tick'),
          counter(rel('mudou', st), '💍 CASAMENTO', '∞', 540, 1600, '#1a9a4a', size=200, sfx='chime'), tag(rel('não era mais', st), 'NÃO ERA MAIS "FIM DO NAMORO"', 540, 200, 'red'), dict(t0=rel('casamento', st), kind='hearts')])
st = at('o namoro acabou'); E.add(st, 'restaurante', tr='whip', ease='io', cam=cam([0, 2.3, 7.8], [0, 2.1, 6.2], [0, 1.6, -0.4]), dof=4,
      actors=[An(dict(expr='happy', arms='hug'), [-0.45, 0.4]), A('l', LEO_T, [0.5, 0.4], s=dict(expr='happy', arms='hugL'))],
      ov=[tag(0.2, 'O NAMORO ACABOU MESMO 😅', 540, 200, 'yel'), dict(t0=0.4, kind='hearts'), counter(0.0, '💍 CASAMENTO', '∞', 540, 1600, '#1a9a4a', size=160, sfx='none')])
st = at('nesse mundo nem'); E.add(st, 'restaurante', cam=TWO(0.2), dof=6,
      actors=[An(dict(expr='closed', arms='hug'), [-0.45, 0.4]), A('l', LEO_T, [0.5, 0.4], s=dict(expr='closed', arms='hugL'))],
      ov=[tag(0.2, 'NEM TODO FIM É UM FIM', 540, 200, 'yel'), dict(t0=0.2, kind='hearts')])
st = at('e você ia'); E.add(st, 'restaurante', cam=MED(0.2), dof=8,
      actors=[An(dict(expr='smile', arms='wave'))],
      ov=[tag(0.1, '<div style="white-space:normal;width:760px;text-align:center;font-size:58px">VOCÊ IA QUERER VER ESSE CONTADOR? 1 SIM · 2 NÃO 👇</div>', 540, 300, 'yel', -2)])
E.finish()
