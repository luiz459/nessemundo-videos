from nm import *
E = Ep(40); at, rel = E.at, E.rel
CELIA = dict(hair='bun', hairColor='#3a2418', shirt='#7ab8a0', buttons=False, belt=False, pants='#3a5a7a', scale=0.96)
CELIA_V = dict(CELIA, hairColor='#9a9a9a', glasses=True)
BB = dict(hair='short', hairColor='#3a2418', shirt='#f4d0e0', buttons=False, belt=False, pants='#f4d0e0', scale=0.42, headk=1.15)
J8 = dict(hair='long', hairColor='#3a2418', shirt='#f0a040', buttons=False, belt=False, pants='#3a5ab0', scale=0.7, headk=1.06)
J15 = dict(J8, shirt='#a04aff', scale=0.84, headk=1.0)
JAD = dict(J8, shirt='#e86a6a', scale=0.9, headk=1.0)
NOIVA = dict(J8, shirt='#ffffff', pants='#ffffff', scale=0.9, headk=1.0)
ENF = dict(hair='bun', hairColor='#c8842a', shirt='#8ad0e0', buttons=False, belt=False, pants='#8ad0e0', scale=0.95)
MARIDO = dict(hair='short', hairColor='#2a1a14', shirt='#5a6a8a', pants='#2a2a3a', scale=1.0)
def C(t0, v, t1=None, color='#141010', sfx='tick'): return counter(t0, 'TÔ BEM', v, 540, 1600, color, t1=t1, sfx=sfx)
c = lambda s, **k: A('c', CELIA, [0, 0.6], s=s, **k)

st = 0.0
E.add(st, 'hospital', ease='io', cam=cam([0, 2.6, 9.0], [0, 2.3, 7.6], [0, 1.8, -0.4]), dof=4,
      actors=[A('c', CELIA, [-0.5, 0.2], s=dict(expr='smile', arms='hold')), A('b', BB, [0.7, 0.4], s=dict(expr='closed'))],
      ov=title(40, 'TODA MÃE NASCE COM<br><b style="color:#d81e1e">1.204 "TÔ BEM"</b>') + [C(0.6, '1.204', sfx='none')])
st = at('e cada vez'); E.add(st, 'hospital', cam=CLOSE(0.6), dof=10, punch=[rel('desce', st)],
      actors=[c(dict(expr='smile', mouth='smile'))],
      ov=[tag(0.2, 'CADA "TÔ BEM" MENTIDO', 540, 200, 'yel'), C(0.0, '1.204', t1=rel('desce', st), sfx='none'), tag(rel('desce', st), '−1 ⬇️', 800, 1420, 'red', 6), C(rel('desce', st), '1.203', color='#d81e1e')])
st = at('a célia gastou'); E.add(st, 'hospital', tr='whip', cam=TWO(0.4), dof=6, punch=[rel('tô bem', st)],
      actors=[A('n', ENF, [0.9, -0.2], s=dict(expr='neutral', look=[-1, 0]), talk=[[rel('a enfermeira', st), rel('ela não tinha', st)]]), A('c', CELIA, [-0.8, 0.2], s=dict(expr='tired', arms='hold'), talk=[[rel('tô bem', st), rel('tô bem', st) + 0.7]])],
      ov=[tag(0.3, '🏥 MATERNIDADE', 540, 180, 'blue'), tag(rel('dois dias', st), '😵 2 DIAS SEM DORMIR', 540, 330, 'yel', 3), tag(rel('tô bem', st), '"TÔ BEM"', 360, 1430, '', -4), C(0.0, '1.204', t1=rel('tô bem', st), sfx='none'), C(rel('tô bem', st), '1.203', color='#d81e1e')])
st = at('ninguém sabe'); E.add(st, 'apto_noite', tr='whip', ease='io', cam=cam([0, 2.2, 7.6], [0, 2.1, 5.6], [0, 1.7, 0.2]), dof=6, tint='#c8c8ff',
      actors=[c(dict(expr='worried'))],
      ov=[counter(0.4, 'TÔ BEM', '0 ?', 540, 1600, '#d81e1e'), tag(rel('nunca viu', st), '❓ NINGUÉM NUNCA VIU', 540, 200, 'red'), tag(rel('porque mãe', st), 'MÃE NENHUMA DEIXA CHEGAR', 540, 340, 'yel', 3)])
st = at('quando a júlia'); E.add(st, 'quarto', tr='whip', cam=TWO(0.2), dof=7, tint='#d8d8ff',
      actors=[A('j', J8, [0.8, 0.0], s=dict(expr='sad', shiver=1)), A('c', CELIA, [-0.7, 0.2], s=dict(expr='worried', arms='pat'))],
      ov=[tag(0.3, '🌡️ 39°C', 760, 200, 'red', 4), tag(rel('passou a noite', st), '🌙 A NOITE TODA ACORDADA', 540, 340, 'blue', -2), C(0.0, '1.203', sfx='none')])
st = at('de manhã'); E.add(st, 'escritorio', tr='whip', cam=MED(0.2), dof=8, punch=[rel('tô bem', st)],
      actors=[c(dict(expr='tired'), talk=[[rel('tô bem', st), rel('tô bem', st) + 0.6]])], props=[dict(id='d', kind='desk', w=3.4, h=2.6, at=[0, 0, 1.2])],
      ov=[tag(0.2, '💼 FOI TRABALHAR', 540, 190, 'yel'), tag(rel('tô bem', st), '"TÔ BEM"', 540, 360, '', 3), C(0.0, '1.203', t1=rel('mil cento', st), sfx='none'), C(rel('mil cento', st), '1.190', color='#d81e1e')])
st = at('quando o marido'); E.add(st, 'cidade', tr='whip', ease='io', cam=cam([0, 2.4, 9.0], [0, 2.3, 7.8], [0, 1.6, -1]), dof=3,
      actors=[A('m', MARIDO, [0.6, -0.4], to=[3.6, -4.5], t0=0.2, s=dict(expr='neutral', arms='bag', prop='bag')), A('c', CELIA, [-0.9, 0.6], s=dict(expr='sad')), A('j', J8, [-0.1, 0.9], s=dict(expr='cry'))],
      ov=[tag(0.4, '🧳 FOI EMBORA', 760, 200, 'red', 4), tag(rel('oito anos', st), 'JÚLIA: 8 ANOS', 360, 340, 'blue', -3), C(0.0, '1.190', sfx='none')])
st = at('a célia sorriu'); E.add(st, 'escola', tr='whip', cam=TWO(0.6), dof=5, punch=[rel('tô bem', st)],
      actors=[A('c', CELIA, [-0.7, 0.6], s=dict(expr='smile', arms='wave'), talk=[[rel('tô bem', st), rel('tô bem', st) + 0.6]]), A('j', J8, [0.6, 0.8], s=dict(expr='smile', look=[-1, 0]))],
      ov=[tag(rel('tô bem', st), '"TÔ BEM" 😊', 540, 200, 'yel'), C(0.0, '1.190', t1=rel('novecentos', st), sfx='none'), C(rel('novecentos', st), '912', color='#d81e1e')])
st = at('quando faltou'); E.add(st, 'cozinha', tr='whip', cam=MED(0.4), dof=8, punch=[rel('vendeu', st)],
      actors=[c(dict(expr='sad', arms='hold'))],
      ov=[tag(0.2, '✏️ MATERIAL: R$ 180', 540, 190, 'red'), tag(rel('vendeu', st), '💍 ANEL DA AVÓ → VENDIDO', 540, 340, 'yel', 3), tag(rel('tô bem filha', st), '"TÔ BEM, FILHA"', 540, 1430, '', -3),
          C(0.0, '912', t1=rel('seiscentos', st), sfx='none'), C(rel('seiscentos', st), '600', color='#d81e1e')])
st = at('a júlia cresceu'); E.add(st, 'jantar', tr='whip', cam=TWO(0.4), dof=6,
      actors=[A('c', CELIA, [-0.7, 0.4], s=dict(expr='happy')), A('j', J15, [0.7, 0.5], s=dict(expr='happy', look=[-1, 0]))],
      ov=[tag(0.5, '😁 A MÃE MAIS FELIZ DO MUNDO', 540, 200, 'yel'), dict(t0=1.0, kind='hearts'), C(0.0, '600', sfx='none')])
st = at('aos quinze'); E.add(st, 'jantar', cam=TWO(0.2), dof=7, punch=[rel('mais um', st)],
      actors=[A('j', J15, [0.7, 0.5], s=dict(expr='worried', arms='pointL', look=[-1, 0]), talk=[[rel('perguntou', st), rel('a célia respondeu', st)]]), A('c', CELIA, [-0.7, 0.4], s=dict(expr='smile'), talk=[[rel('é que eu', st), rel('mais um', st)]])],
      ov=[tag(0.2, 'JÚLIA: 15 ANOS', 540, 180, 'blue'), tag(rel('é que eu', st), '"EU SOU MUITO FELIZ"', 540, 330, '', -3), C(0.0, '431', t1=rel('quatrocentos', st), sfx='none'), C(rel('quatrocentos', st), '430', color='#d81e1e')])
st = at('os anos passaram'); E.add(st, 'escola', tr='whip', cam=TWO(0.6), dof=5,
      actors=[A('j', JAD, [0.6, 0.8], s=dict(expr='happy', arms='up')), A('c', CELIA_V, [-0.7, 0.6], s=dict(expr='smile', arms='wave'))],
      ov=[tag(0.2, '🎓 FORMATURA', 540, 200, 'yel'), C(0.0, '300', color='#d81e1e')])
st2 = at('primeiro emprego'); E.add(st2, 'escritorio', tr='whip', cam=MED(0.4), dof=8,
      actors=[A('j', JAD, [0, 0.6], s=dict(expr='happy', arms='hold'))], props=[dict(id='d', kind='desk', w=3.4, h=2.6, at=[0, 0, 1.2])],
      ov=[tag(0.1, '💼 1º EMPREGO', 540, 200, 'yel'), C(0.0, '120', color='#d81e1e')])
st3 = at('a mudança'); E.add(st3, 'apto', tr='whip', cam=TWO(0.4), dof=6,
      actors=[A('j', JAD, [0.7, 0.5], s=dict(expr='smile', arms='bag', prop='bag', bagColor='#c8944a')), A('c', CELIA_V, [-0.7, 0.4], s=dict(expr='smile', arms='wave'))],
      ov=[tag(0.1, '📦 MUDANÇA', 540, 200, 'yel'), C(0.0, '40', color='#d81e1e')])
st = at('cada passo'); E.add(st, 'apto_noite', tr='whip', ease='io', cam=cam([0, 2.2, 7.4], [0, 2.0, 5.4], [0, 1.6, 0.2]), dof=7, tint='#d0d0ff',
      actors=[A('c', CELIA_V, [0, 0.4], s=dict(expr='tired'))],
      ov=[C(0.0, '40', t1=rel('pouquinho', st), sfx='none'), C(rel('pouquinho', st), '12', color='#d81e1e')])
st = at('no dia do casamento'); E.add(st, 'role', tr='whip', ease='io', cam=cam([0, 2.4, 9.4], [0, 2.2, 7.6], [0, 1.6, -0.6]), dof=3,
      actors=[A('j', NOIVA, [0.8, -0.2], s=dict(expr='happy')), A('c', CELIA_V, [-0.9, 0.4], s=dict(expr='smile', arms='wave'))],
      ov=[tag(0.3, '💍 CASAMENTO DA JÚLIA', 540, 200, 'yel'), dict(t0=0.6, kind='hearts'), tag(rel('primeira fileira', st), 'MÃE NA 1ª FILEIRA 😊', 540, 340, '', 3)])
st = at('e pela primeira vez'); E.add(st, 'role', cam=CLOSE(-0.2, 0.8), dof=11,
      actors=[A('j', NOIVA, [0.8, -0.2], s=dict(expr='surprise', look=[-1, 0]))],
      ov=[tag(rel('olhou o contador', st), '👀 O CONTADOR DA MÃE', 540, 220, 'yel')])
st = at('três'); E.add(st, 'role', cam=CLOSE(0.4, -0.9), dof=12, punch=[0.0], shake=[0.0], boom=[0.0],
      actors=[A('c', CELIA_V, [-0.9, 0.4], s=dict(expr='smile'))],
      ov=[counter(0.0, 'TÔ BEM', '3', 540, 1580, '#d81e1e', size=220)])
st = at('a mãe tinha gastado'); E.add(st, 'role', tr='whip', cam=MED(0.0), dof=6,
      actors=[A('c', CELIA_V, [0, 0.4], s=dict(expr='smile'))],
      ov=[tag(0.3, '1.201 "TÔ BEM" GASTOS', 540, 200, 'red'), tag(rel('quase todos', st), '❤️ QUASE TODOS POR ELA', 540, 350, 'yel', 3), counter(0.0, 'TÔ BEM', '3', 540, 1600, '#d81e1e', sfx='none')])
st = at('depois da festa'); E.add(st, 'jantar', tr='whip', cam=TWO(0.2), dof=7,
      actors=[A('c', CELIA_V, [-0.7, 0.4], s=dict(expr='neutral', look=[1, 0])), A('j', NOIVA, [0.7, 0.4], s=dict(expr='cry', look=[-1, 0]), talk=[[rel('mãe eu', st), rel('a célia segurou', st) - 0.1]])],
      ov=[tag(rel('mãe eu', st), '"MÃE, EU NÃO TÔ BEM"', 540, 200, ''), tag(rel('eu tô com medo', st), '"EU TÔ COM MEDO"', 540, 340, 'blue', 3)])
st = at('a célia segurou'); E.add(st, 'jantar', cam=CLOSE(0.4), dof=11,
      actors=[A('c', CELIA_V, [-0.45, 0.4], s=dict(expr='cry', arms='hug'), talk=[[rel('eu também', st), rel('eu também', st) + 1.2]]), A('j', NOIVA, [0.55, 0.4], s=dict(expr='cry', look=[-1, 0]))],
      ov=[tag(rel('eu também', st), '"EU TAMBÉM, FILHA"', 540, 200, 'yel')])
st = at('e o contador'); E.add(st, 'jantar', cam=MED(0.2), dof=8, punch=[rel('subiu', st)],
      actors=[A('c', CELIA_V, [0, 0.4], s=dict(expr='surprise'))],
      ov=[counter(0.0, 'TÔ BEM', '3', 540, 1580, '#d81e1e', t1=rel('subiu', st), sfx='none'), counter(rel('subiu', st), 'TÔ BEM', '4', 540, 1580, '#1a9a4a', size=200, sfx='chime'), tag(rel('subiu', st), '+1 ⬆️', 820, 1380, 'green', 6), dict(t0=rel('subiu', st) + 0.3, kind='hearts')])
st = at('nesse mundo quem'); E.add(st, 'jantar', tr='whip', ease='io', cam=cam([0, 2.3, 7.8], [0, 2.1, 6.2], [0, 1.6, -0.4]), dof=4,
      actors=[A('c', CELIA_V, [-0.45, 0.4], s=dict(expr='closed', arms='hug')), A('j', NOIVA, [0.5, 0.4], s=dict(expr='closed', arms='hugL'))],
      ov=[tag(0.4, 'QUEM DIVIDE O PESO GANHA FÔLEGO', 540, 200, 'yel'), dict(t0=0.6, kind='hearts')])
st = at('quantos tô bem'); E.add(st, 'jantar', cam=MED(0.0), dof=8,
      actors=[A('c', CELIA_V, [0, 0.4], s=dict(expr='smile', arms='wave'))],
      ov=[tag(0.1, '<div style="white-space:normal;width:760px;text-align:center;font-size:56px">QUANTOS "TÔ BEM" A SUA MÃE JÁ GASTOU COM VOCÊ? 👇</div>', 540, 300, 'yel', -2)])
E.finish()
