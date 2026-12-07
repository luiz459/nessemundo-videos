from nm import *
E = Ep(44); at, rel = E.at, E.rel
JORGE = dict(hair='short', hairColor='#2a1a14', skin='#c98d60', shirt='#e8a040', buttons=False, belt=False, pants='#3a3a4a', scale=1.0)
LIVIA = dict(hair='long', hairColor='#1a120e', skin='#c98d60', shirt='#f4d040', buttons=False, belt=False, pants='#e86a9a', scale=0.7, headk=1.06)
OTAVIO = dict(hair='short', hairColor='#9a9a9a', glasses=True, shirt='#ffffff', vest='#2a2a3a', tie='#2a5ab8', pants='#2a2a3a', scale=1.0)
JUIZ = dict(hair='long', hairColor='#f2f2f2', shirt='#141418', buttons=False, belt=False, pants='#141418', scale=1.02)
JUIZ_C = dict(JUIZ, hair='bald', hairColor='#7a6a5a')
PASS = dict(hair='spiky', hairColor='#1a120e', shirt='#8a6ad8', pants='#2b3f6b', scale=0.95)
def R(t0, v, t1=None, color='#141010', sfx='tick', label='⏳ RELÓGIO NA TESTA', size=104): return counter(t0, label, v, 540, 1600, color, t1=t1, sfx=sfx, size=size)
J = lambda s, at_=[0, 0.6], **k: A('j', JORGE, at_, s=dict(forehead='41A 2M', foreheadColor='#141010', **s), **k)
Lv = lambda s, at_=[0, 0.6], **k: A('l', LIVIA, at_, s=dict(forehead='72A', foreheadColor='#1a9a4a', **s), **k)
Ot = lambda s, f='35A', at_=[0, 0.6], **k: A('o', OTAVIO, at_, s=dict(forehead=f, foreheadColor='#d81e1e', **s), **k)
Jz = lambda s, at_=[0, 0.6], **k: A('z', JUIZ, at_, s=s, **k)
Jc = lambda s, at_=[0, 0.6], **k: A('z', JUIZ_C, at_, s=dict(forehead='0A 0M|3 DIAS', foreheadColor='#d81e1e', **s), **k)
LOW = lambda z=0: cam([0, 2.75, 6.2 + z], [0, 2.7, 5.4 + z], [0, 2.75, 0.4])
BENCH = cam([0, 3.0, 4.2], [0, 2.9, 3.6], [0, 2.6, -3.2])
def judge(s, **k): return A('z', JUIZ, [0, -2.2], y=3.0, s=s, **k)

st = 0.0
E.add(st, 'tribunal', ease='io', cam=cam([0, 2.6, 9.4], [0, 2.4, 7.8], [0, 1.8, -1.2]), dof=3,
      actors=[J(dict(expr='worried'), [0, 0.8])],
      ov=title(44, 'NESSE MUNDO, MENTIR<br><b style="color:#d81e1e">CUSTA 1 ANO DE VIDA</b>') + [R(0.6, '41 ANOS', sfx='none')])
st = at('e cada mentira'); E.add(st, 'cidade', tr='whip', cam=LOW(), dof=10, punch=[rel('tira um ano', st)],
      actors=[A('p', PASS, [0, 0.6], s=dict(expr='sly', talk=False, forehead='30A', foreheadColor='#141010'), talk=[[0.2, 1.6]])],
      ov=[tag(0.2, '🤥 CADA MENTIRA EM VOZ ALTA', 540, 200, 'yel'), R(0.0, '30 ANOS', t1=rel('tira um ano', st), sfx='none'), R(rel('tira um ano', st), '29 ANOS', color='#d81e1e'), tag(rel('tira um ano', st), '−1 ANO', 820, 1400, 'red', 6)])
st = at('o seu jorge estava'); E.add(st, 'tribunal', tr='whip', cam=LOW(), dof=7,
      actors=[J(dict(expr='sad'))],
      ov=[tag(0.2, 'RÉU: SEU JORGE', 540, 190, 'blue'), tag(rel('não cometeu', st), '🙅 NÃO COMETEU O ROUBO', 540, 340, '', 3), R(rel('quarenta', st), '41 ANOS E 2 MESES', size=84)])
st = at('a testemunha era'); E.add(st, 'tribunal', tr='whip', cam=LOW(), dof=7,
      actors=[Ot(dict(expr='sly', arms='point'), talk=[[rel('jurou', st), rel('noite', st) + 0.5]])],
      ov=[tag(0.2, '💼 EMPRESÁRIO OTÁVIO', 540, 190, 'yel'), tag(rel('jurou', st), '"EU VI ELE NA LOJA"', 540, 340, '', 3), R(0.0, '35 ANOS', sfx='none', label='⏳ RELÓGIO DO OTÁVIO')])
st = at('e o relógio do otávio'); E.add(st, 'tribunal', cam=LOW(), dof=11, punch=[rel('caiu', st)], shake=[rel('caiu', st)],
      actors=[A('o', OTAVIO, [0, 0.6], s=dict(expr='surprise', forehead='34A', foreheadColor='#d81e1e'))],
      ov=[R(0.0, '35 ANOS', t1=rel('caiu', st), sfx='none', label='⏳ RELÓGIO DO OTÁVIO'), R(rel('caiu', st), '34 ANOS', color='#d81e1e', label='⏳ RELÓGIO DO OTÁVIO'), tag(rel('caiu', st), '−1 ANO', 820, 1400, 'red', 6), tag(rel('o tribunal', st), '👀 O TRIBUNAL INTEIRO VIU', 540, 200, 'red')])
st = at('as pessoas'); E.add(st, 'tribunal', tr='whip', cam=BENCH, dof=6, punch=[rel('bateu', st)],
      actors=[judge(dict(expr='angry', arms='fist'), talk=[[rel('o relógio não', st), rel('prova', st) + 0.4]])],
      ov=[tag(0.1, '🤫 COCHICHOS...', 540, 200, 'yel'), tag(rel('bateu', st), '🔨 PAM!', 820, 420, 'red', 6), tag(rel('o relógio não', st), '"O RELÓGIO NÃO É PROVA"', 540, 1420, '', -3)])
st = at('então chamaram'); E.add(st, 'tribunal', tr='whip', ease='io', cam=cam([0, 2.3, 8.0], [0, 2.1, 6.4], [0, 1.5, -0.4]), dof=5,
      actors=[A('l', LIVIA, [-1.6, 1.2], to=[0, 0.6], t0=0.3, t1=3.0, s=dict(expr='worried', forehead='72A', foreheadColor='#1a9a4a'))],
      ov=[tag(0.2, 'ÚNICA TESTEMUNHA DE DEFESA', 540, 190, 'blue'), tag(rel('lívia', st), 'LÍVIA: 8 ANOS', 540, 340, 'yel', 3), tag(rel('a filha', st), 'FILHA DO RÉU', 540, 1420, '', -3)])
st = at('ela contou'); E.add(st, 'hospital', tr='whip', cam=TWO(0.4), dof=6, tint='#f2e6c8',
      actors=[J(dict(expr='worried', arms='pat'), [-0.7, 0.4]), Lv(dict(expr='sad'), [0.7, 0.6])],
      ov=[tag(0.2, '🏥 NAQUELA NOITE: HOSPITAL', 540, 190, 'blue'), tag(rel('crise de asma', st), '😮‍💨 CRISE DE ASMA', 540, 340, 'red', 3)])
st = at('o relógio dela'); E.add(st, 'tribunal', tr='whip', cam=cam([0, 2.15, 5.2], [0, 2.1, 4.6], [0, 1.95, 0.4]), dof=11,
      actors=[Lv(dict(expr='neutral'))],
      ov=[tag(rel('não mexeu', st), '✅ NÃO MEXEU', 540, 200, 'green'), tag(rel('a verdade', st), 'ELA FALAVA A VERDADE', 540, 340, '', 3), R(0.0, '72 ANOS', color='#1a9a4a', sfx='none', label='⏳ RELÓGIO DA LÍVIA')])
st = at('mesmo assim'); E.add(st, 'tribunal', tr='whip', cam=BENCH, dof=6,
      actors=[judge(dict(expr='angry', arms='point'), talk=[[rel('disse', st), rel('manda', st) + 0.4]])],
      ov=[tag(0.2, '🙉 NÃO QUIS OUVIR', 540, 200, 'red'), tag(rel('disse', st), '"CRIANÇA FALA O QUE O PAI MANDA"', 540, 1420, '', -3)])
st = at('o seu jorge foi'); E.add(st, 'tribunal', tr='whip', cam=TWO(0.4), dof=6, punch=[rel('condenado', st), rel('gritou', st)], shake=[rel('gritou', st)],
      actors=[J(dict(expr='cry'), [-0.7, 0.4]), A('l', LIVIA, [0.7, 0.6], s=dict(expr='furious', forehead='72A', foreheadColor='#1a9a4a'), talk=[[rel('gritou', st), rel('gritou', st) + 1.2]])],
      ov=[tag(rel('condenado', st), '⚖️ CONDENADO', 540, 200, 'red'), tag(rel('gritou', st), '"NÃÃÃO!"', 540, 340, 'yel', 4)])
st = at('e foi nesse'); E.add(st, 'tribunal', cam=BENCH, dof=6, actors=[judge(dict(expr='surprise'))], ov=[tag(rel('peruca', st), '😱 A PERUCA...', 540, 200, 'yel')])
st = at('caiu', 2); E.add(st, 'tribunal', cam=BENCH, dof=6, punch=[0.0], shake=[0.0],
      actors=[A('z', JUIZ_C, [0, -2.2], y=3.0, s=dict(expr='surprise', forehead='0A 0M|3 DIAS', foreheadColor='#d81e1e'))], ov=[tag(0.0, '...CAIU!', 540, 200, 'red')])
st = at('pela primeira vez'); E.add(st, 'tribunal', tr='whip', cam=LOW(), dof=12, punch=[rel('três dias', st)], boom=[rel('três dias', st)],
      actors=[Jc(dict(expr='surprise'))],
      ov=[tag(0.2, '👀 TODO MUNDO VIU', 540, 200, 'yel'), R(rel('zero anos', st), '0 ANOS', t1=rel('zero meses', st), color='#d81e1e', label='⏳ RELÓGIO DO JUIZ'), R(rel('zero meses', st), '0 MESES', t1=rel('três dias', st), color='#d81e1e', label='⏳ RELÓGIO DO JUIZ'), R(rel('três dias', st), '3 DIAS', color='#d81e1e', label='⏳ RELÓGIO DO JUIZ', size=180)])
st = at('ele tinha mentido'); E.add(st, 'tribunal', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Jc(dict(expr='sad'), [-0.7, 0.4]), Ot(dict(expr='worried'), '34A', [0.8, 0.4])],
      ov=[tag(0.2, '🤥 MENTIU A VIDA INTEIRA', 540, 190, 'red'), tag(rel('verdadeiro ladrão', st), '🦹 O LADRÃO: O FILHO DO JUIZ', 540, 340, 'yel', 3), tag(rel('o otávio estava', st), 'OTÁVIO COBRIA OS DOIS', 540, 1420, '', -3)])
st = at('o tribunal ficou'); E.add(st, 'tribunal', tr='whip', ease='io', cam=cam([0, 2.6, 9.4], [0, 2.4, 7.0], [0, 2.0, -1.6]), dof=3,
      actors=[A('z', JUIZ_C, [0, -2.2], y=3.0, s=dict(expr='sad', forehead='0A 0M|3 DIAS', foreheadColor='#d81e1e'))],
      ov=[tag(0.2, '🤫 SILÊNCIO', 540, 200, 'blue'), R(rel('três dias', st), '3 DIAS', color='#d81e1e', label='⏳ RELÓGIO DO JUIZ')])
st = at('então ele fez'); E.add(st, 'tribunal', tr='whip', cam=LOW(), dof=7, punch=[rel('anulou', st), rel('entregou', st)],
      actors=[Jc(dict(expr='cry'), talk=[[rel('disse a verdade', st), rel('filho', st) + 0.4]])],
      ov=[tag(rel('disse a verdade', st), '🗣️ DISSE A VERDADE', 540, 190, 'yel'), tag(rel('anulou', st), '✅ SENTENÇA ANULADA', 540, 340, 'green', 3), tag(rel('entregou', st), '🚔 ENTREGOU O PRÓPRIO FILHO', 540, 1420, 'red', -3)])
st = at('o seu jorge saiu'); E.add(st, 'cidade', tr='whip', ease='io', cam=cam([0, 2.3, 7.8], [0, 2.1, 6.2], [0, 1.6, -0.4]), dof=4,
      actors=[J(dict(expr='closed', arms='hug'), [-0.45, 0.4]), Lv(dict(expr='closed', arms='hugL'), [0.45, 0.6])],
      ov=[tag(0.2, '🤍 LIVRE', 540, 200, 'green'), dict(t0=0.4, kind='hearts')])
st = at('o juiz ficou'); E.add(st, 'tribunal', tr='whip', ease='io', cam=cam([0, 2.6, 8.6], [0, 2.4, 7.0], [0, 2.0, -1.6]), dof=4, tint='#b8b8d8',
      actors=[A('z', JUIZ_C, [0, -2.2], y=3.0, s=dict(expr='sad', forehead='0A 0M|3 DIAS', foreheadColor='#d81e1e'))],
      ov=[tag(0.2, 'SOZINHO NO BANCO', 540, 200, 'blue'), R(0.0, '3 DIAS', color='#d81e1e', label='⏳ RELÓGIO DO JUIZ', sfx='none')])
st = at('nesse mundo a verdade'); E.add(st, 'tribunal', cam=LOW(), dof=8, tint='#b8b8d8',
      actors=[Jc(dict(expr='tired'))], ov=[tag(0.2, 'A VERDADE NÃO DEVOLVE O TEMPO', 540, 200, 'yel'), tag(rel('mas decide', st), 'MAS DECIDE COMO VOCÊ GASTA O QUE SOBROU', 540, 350, '', 3)])
st = at('e você mentiria'); E.add(st, 'cidade', tr='whip', cam=MED(0.2), dof=8,
      actors=[Lv(dict(expr='smile', arms='wave'))],
      ov=[tag(0.1, '<div style="white-space:normal;width:760px;text-align:center;font-size:56px">VOCÊ MENTIRIA PRA PROTEGER QUEM AMA, MESMO PERDENDO 1 ANO DE VIDA? 👇</div>', 540, 320, 'yel', -2)])
E.finish()
