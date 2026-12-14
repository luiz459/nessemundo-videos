from nm import *
E = Ep(47); at, rel = E.at, E.rel
NINA = dict(hair='long', hairColor='#3a2014', shirt='#ff7a5a', buttons=False, belt=False, pants='#2b3f6b', scale=0.9)
TOMAS = dict(hair='short', hairColor='#5a3420', skin='#ecd0ae', shirt='#3aa86a', pocket=True, pants='#2a2a3a', scale=0.97)
TOMAS_AV = dict(TOMAS, shirt='#f4efe4', apron='#e8a040', hat='cap', hatColor='#e8a040')
PAULA = dict(hair='bun', hairColor='#e8b850', shirt='#3ab8a8', buttons=False, belt=False, pants='#e8e0d0', scale=0.9)
BRUNA = dict(hair='short', hairColor='#1a120e', glasses=True, shirt='#a04aff', buttons=False, belt=False, pants='#2b3f6b', scale=0.9)
BLUE = '#2a6ad8'
def P(t0, v, t1=None, color=BLUE, sfx='tick', label='📍 DISTÂNCIA DO AMOR', size=110, y=1600): return counter(t0, label, v, 540, y, color, t1=t1, sfx=sfx, size=size)
Ni = lambda s, at_=[0, 0.6], **k: A('n', NINA, at_, s=s, **k)
To = lambda s, at_=[0, 0.6], ch=TOMAS, **k: A('t', ch, at_, s=s, **k)
def phone(body, t0, t1=None): d = dict(kind='phone', state='custom', t0=t0, y=960, scale=1.45, body=body); d.update({'t1': t1} if t1 is not None else {}); return d
bub = lambda t, c='#fff', fc='#141010', op=1: f'<div style="background:{c};color:{fc};opacity:{op};border-radius:26px;margin:14px 26px;padding:16px;font-size:38px;font-weight:700;text-align:left">{t}</div>'
MAP = ('<svg width="900" height="620" viewBox="0 0 900 620"><rect x="0" y="0" width="900" height="620" rx="40" fill="#7ac0f0" stroke="#141010" stroke-width="8"/>'
       '<path d="M90 300 q60 -60 140 -30 q50 40 30 120 q-30 90 -100 120 q-70 -20 -80 -100 z" fill="#3ad86a" stroke="#141010" stroke-width="6"/>'
       '<path d="M700 120 q50 -10 80 30 q10 60 -30 90 q-50 10 -60 -40 z" fill="#3ad86a" stroke="#141010" stroke-width="6"/>'
       '<path d="M190 330 Q 450 40 735 175" fill="none" stroke="#e8342e" stroke-width="10" stroke-dasharray="26 18"/>'
       '<text x="150" y="560" font-size="54" font-weight="900" font-family="Poppins">🇧🇷 NINA</text><text x="620" y="290" font-size="54" font-weight="900" font-family="Poppins">🇵🇹</text>'
       '<text x="450" y="80" text-anchor="middle" font-size="60" font-weight="900" font-family="Poppins" fill="#141010">7.912 KM</text></svg>')

# 1. Regra do mundo + contador no pulso já mexendo
st = 0.0
E.add(st, 'apto', ease='io', cam=CLOSE(0.6), dof=11,
      actors=[Ni(dict(expr='worried', look=[0, 1]))],
      ov=title(47, 'TODO MUNDO TEM NO PULSO<br><b style="color:#2a6ad8">A DISTÂNCIA ATÉ O AMOR DA SUA VIDA</b>') + [P(0.0, '7.913 KM', t1=1.0, sfx='none'), P(1.0, '7.912 KM')])
st = at('o da nina dizia'); E.add(st, 'periferia', tr='whip', cam=MED(0.4), dof=8, punch=[rel('sete', st)],
      actors=[Ni(dict(expr='sad'))],
      ov=[tag(0.1, '👩 NINA, 24 ANOS', 540, 200, 'yel'), P(rel('sete', st), '7.912 KM', size=130)])
# 2. Mini-virada: as amigas zeram em lugares bobos
st = at('as amigas'); E.add(st, 'role', tr='whip', cam=cam([0, 2.3, 8.4], [0, 2.2, 7.2], [0, 1.6, -0.6]), dof=4,
      actors=[A('p', PAULA, [-1.05, 0.5], s=dict(expr='happy', arms='wave')), Ni(dict(expr='worried'), [0, 1.1]), A('b', BRUNA, [1.05, 0.5], s=dict(expr='happy'))],
      ov=[tag(rel('paula', st), '🎉 PAULA: 0 M (NUMA FESTA)', 540, 200, 'green', -3), tag(rel('bruna', st), '🏦 BRUNA: 0 M (FILA DO BANCO)', 540, 340, 'green', 3), P(0.0, '7.912 KM', sfx='none')])
st = at('o da nina não'); E.add(st, 'role', cam=CLOSE(0.6), dof=11, punch=[rel('nem', st)],
      actors=[Ni(dict(expr='sad'))],
      ov=[tag(rel('não mexia', st), '❌ NÃO MEXIA', 540, 200, 'red'), tag(rel('nem', st), 'NEM 1 METRO', 540, 340, '', 3), P(0.0, '7.912 KM', sfx='none')])
st = at('ela fez a conta'); E.add(st, 'apto_noite', tr='whip', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, punch=[rel('portugal', st)],
      actors=[], ov=[raw(0.1, MAP, 540, 900), tag(rel('do outro lado', st), '🌊 DO OUTRO LADO DO OCEANO', 540, 300, 'blue', -2), tag(rel('portugal', st), '🇵🇹 PORTUGAL', 540, 1500, 'yel', 3)])
# 3. Juntou dinheiro e foi
st = at('então ela juntou'); E.add(st, 'apto', tr='whip', cam=MED(0.4), dof=8,
      actors=[Ni(dict(expr='happy', arms='hold'))],
      ov=[tag(rel('dois anos', st), '💰 2 ANOS JUNTANDO', 540, 200, 'yel', -3), tag(rel('vendeu', st), '🏍️ VENDEU A MOTO', 300, 360, '', 4), tag(rel('fez hora', st), '⏰ HORA EXTRA', 780, 500, '', -4),
          raw(rel('comprou', st), '<div class="tag" style="position:static;font-size:52px;background:#fffdf4;transform:rotate(-3deg)">🎫 SÃO PAULO ➜ LISBOA<br><span style="color:#e8342e">SÓ IDA</span></div>', 540, 1550, sfx='chime')])
st = at('o único'); E.add(st, 'praia_tarde', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Ni(dict(expr='happy', look=[1, 0]), [-0.7, 0.6]), To(dict(expr='happy', arms='wave', look=[-1, 0]), [0.7, 0.6])],
      ov=[tag(rel('tomás', st), '👦 TOMÁS', 540, 200, 'yel'), tag(rel('melhor amigo', st), 'MELHOR AMIGO DESDE OS 8 ANOS', 540, 340, '', 3)])
st = at('ele tinha ido'); E.add(st, 'apto_noite', tr='whip', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14,
      actors=[], ov=[phone('<div style="font-size:42px;color:#fff;font-weight:800;margin:10px 0 20px">💬 TOMÁS 🇵🇹</div>'
                           + bub('2022: saudade de você!! liga hj?', '#fff', '#141010', 1) + bub('2023: tudo bem aí?', '#fff', '#141010', 0.7)
                           + bub('2024: 👍', '#fff', '#141010', 0.45) + bub('2025: ...', '#fff', '#141010', 0.25), 0.0),
                     tag(rel('estudar', st), '✈️ FOI ESTUDAR EM LISBOA', 540, 200, 'yel'), tag(rel('cada vez menos', st), '📉 CADA VEZ MENOS', 540, 1700, 'red', -2)])
# 4. Avião: o número cai
st = at('no avião'); E.add(st, 'onibus', tr='whip', cam=MED(0.4), dof=8,
      actors=[Ni(dict(expr='surprise', look=[0, 1]))],
      ov=[tag(0.1, '✈️ NO AVIÃO', 540, 200, 'blue'), P(0.0, '7.912 KM', t1=rel('cair', st), sfx='none'), P(rel('cair', st), '7.000 KM', t1=rel('cinco', st)),
          P(rel('cinco', st), '5.000 KM', t1=rel('mil', st, 2)), P(rel('mil', st, 2), '1.000 KM', t1=rel('cem', st)), P(rel('cem', st), '100 KM')])
st = at('em lisboa a nina'); E.add(st, 'feira', tr='whip', cam=MED(0.4), dof=6,
      actors=[Ni(dict(expr='happy', arms='wave'))],
      ov=[tag(0.1, '🇵🇹 LISBOA', 540, 200, 'yel'), tag(rel('bonde', st), '🚋 BONDE', 260, 380, '', -6), tag(rel('museu', st), '🏛️ MUSEU', 540, 470, '', 4), tag(rel('festa', st), '🎉 FESTA', 820, 380, '', -4), P(0.0, '3 KM', sfx='none')])
st = at('o número caía'); E.add(st, 'cidade_noite', tr='whip', cam=CLOSE(0.6), dof=11,
      actors=[Ni(dict(expr='worried', look=[0, 1]))],
      ov=[tag(0.1, '🐢 CAÍA DEVAGAR', 540, 200, 'yel'), P(0.0, '3 KM', t1=rel('quinhentos', st), sfx='none'), P(rel('quinhentos', st), '500 M', t1=rel('duzentos', st)),
          P(rel('duzentos', st), '200 M', t1=rel('cinquenta', st)), P(rel('cinquenta', st), '50 M', color='#e8342e')])
# 5. Virada: zero metros na padaria
st = at('e travou'); E.add(st, 'cidade', tr='whip', ease='io', cam=cam([0, 2.4, 8.8], [0, 2.2, 7.2], [0, 1.6, -0.6]), dof=4, punch=[rel('zero', st)], boom=[rel('zero', st)], shake=[rel('zero', st)],
      actors=[Ni(dict(expr='surprise'))],
      ov=[tag(rel('padaria', st), '🥐 UMA PADARIA PEQUENA', 540, 330, 'yel'), P(0.0, '50 M', t1=rel('zero', st), sfx='none', color='#e8342e'), P(rel('zero', st), '0 M', color='#1a9a4a', size=200)])
st = at('ela entrou'); E.add(st, 'boteco', tr='whip', cam=MED(0.4), dof=8,
      actors=[Ni(dict(expr='worried'))],
      ov=[tag(0.2, '😰 ENTROU TREMENDO', 540, 200, 'yel'), P(0.0, '0 M', color='#1a9a4a', sfx='none')])
st = at('do outro lado do balcão'); E.add(st, 'boteco', cam=MED(0.4, 0.2), dof=8,
      actors=[To(dict(expr='smile', arms='hold'), [0, 0.6], ch=TOMAS_AV)],
      ov=[tag(rel('avental', st), '🧑‍🍳 UM RAPAZ DE AVENTAL', 540, 200, 'yel'), tag(rel('pão de queijo', st), '🧀 PÃO DE QUEIJO', 540, 1450, '', 3)])
st = at('era o tomás'); E.add(st, 'boteco', cam=CLOSE(0.6), dof=11, punch=[rel('tomás', st)], boom=[rel('tomás', st)],
      actors=[To(dict(expr='surprise'), ch=TOMAS_AV)],
      ov=[tag(rel('tomás', st), 'ERA O TOMÁS 😳', 540, 220, 'red')])
st = at('ele puxou'); E.add(st, 'boteco', cam=CLOSE(0.6), dof=11, punch=[rel('zero', st)],
      actors=[To(dict(expr='smile', arms='up'), ch=TOMAS_AV)],
      ov=[tag(rel('manga', st), '👕 PUXOU A MANGA', 540, 200, 'yel'), P(rel('zero', st), '0 M', color='#1a9a4a', size=180, label='📍 PULSO DO TOMÁS'), dict(t0=rel('zero', st) + 0.2, kind='hearts')])
st = at('e tinha dito'); E.add(st, 'rodoviaria', tr='whip', cam=MED(0.4), dof=8,
      actors=[To(dict(expr='sad', arms='bag', look=[1, 0]))],
      ov=[tag(0.1, '⏪ 3 ANOS ANTES', 540, 200, 'blue'), tag(rel('quilômetro por', st), 'QUILÔMETRO POR QUILÔMETRO', 540, 340, '', 3),
          P(0.0, '0 M', t1=rel('quilômetro por', st), label='📍 PULSO DO TOMÁS: NINA', sfx='none'), P(rel('quilômetro por', st), '7.912 KM', label='📍 PULSO DO TOMÁS: NINA')])
st = at('ele sabia'); E.add(st, 'boteco', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Ni(dict(expr='surprise', look=[1, 0]), [-0.7, 0.6]), To(dict(expr='sad', look=[-1, 0]), [0.7, 0.6], ch=TOMAS_AV)],
      ov=[tag(rel('três anos', st), '🗓️ SABIA HÁ 3 ANOS', 540, 200, 'yel'), tag(rel('nunca contou', st), '🤐 NUNCA CONTOU', 540, 340, '', 3), tag(rel('com medo', st), 'MEDO DE PERDER A MELHOR AMIGA', 540, 1600, 'red', -2)])
st = at('ela perguntou'); E.add(st, 'boteco', cam=TWO(0.2), dof=6,
      actors=[Ni(dict(expr='smile', look=[1, 0]), [-0.7, 0.6], talk=[[0.1, rel('ele disse', st)]]), To(dict(expr='smile', look=[-1, 0]), [0.7, 0.6], ch=TOMAS_AV, talk=[[rel('eu sabia', st), rel('vinha', st) + 0.5]])],
      ov=[tag(0.2, '"POR QUE PÃO DE QUEIJO?" 🧀', 540, 200, 'yel'), tag(rel('eu sabia', st), '"EU SABIA QUE UM DIA VOCÊ VINHA"', 540, 1600, '', -2), dict(t0=rel('vinha', st), kind='hearts')])
# 6. Moral + CTA
st = at('nesse mundo às vezes'); E.add(st, 'cidade_noite', tr='whip', ease='io', cam=cam([0, 2.3, 7.8], [0, 2.1, 6.2], [0, 1.6, -0.4]), dof=4,
      actors=[Ni(dict(expr='happy', arms='hug'), [-0.45, 0.6]), To(dict(expr='happy', arms='hugL'), [0.5, 0.6])],
      ov=[tag(0.2, 'O AMOR QUE VOCÊ NEM PROCUROU', 540, 200, 'yel'), dict(t0=0.4, kind='hearts'), P(0.0, '0 M', color='#1a9a4a', sfx='none')])
st = at('quantos quilômetros'); E.add(st, 'cidade_noite', cam=MED(0.2), dof=8,
      actors=[Ni(dict(expr='smile', arms='wave'))],
      ov=[tag(0.1, '<div style="white-space:normal;width:780px;text-align:center;font-size:58px">QUANTOS KM IA MARCAR O SEU PULSO? CHUTA UM NÚMERO 👇</div>', 540, 300, 'yel', -2)])
E.finish()
