from nm import *
E = Ep(53); at, rel = E.at, E.rel
DU = dict(hair='long', hairColor='#c8842a', shirt='#e86a9a', buttons=False, belt=False, pants='#3a3a5a', scale=0.9)
DU_PJ = dict(DU, shirt='#c8a8e8', stripes='#ece0f8', pants='#c8a8e8')
RA = dict(hair='short', hairColor='#1a120e', skin='#c8946a', shirt='#3a8ae8', pocket=True, pants='#2a2a34', scale=0.97)
MARI = dict(hair='bun', hairColor='#1a120e', shirt='#3ab8a8', buttons=False, belt=False, pants='#e8e0d0', scale=0.9)
LU = dict(hair='short', hairColor='#e8b850', glasses=True, shirt='#f0c040', buttons=False, belt=False, pants='#2b3f6b', scale=0.9)
TEC = dict(hair='spiky', hairColor='#2a1a14', glasses=True, hat='cap', hatColor='#2ab86a', shirt='#2ab86a', pocket=True, pants='#2a2a34', scale=0.95)
def R(t0, v, t1=None, sfx='tick', size=130, color='#e8342e'): return counter(t0, '📱 O RAFA PENSOU EM VOCÊ HOJE', v, 540, 1600, color, t1=t1, sfx=sfx, size=size)
def D(t0, v, t1=None, sfx='tick', size=110, y=1600): return counter(t0, '📱 A DUDA PENSOU EM VOCÊ HOJE', v, 540, y, '#7a2ad8', bg='#f1e6ff', t1=t1, sfx=sfx, size=size)
Du = lambda s, at_=[0, 0.6], ch=DU, **k: A('d', ch, at_, s=s, **k)
Ra = lambda s, at_=[0, 0.6], **k: A('r', RA, at_, s=s, **k)
def phone(body, t0, t1=None): d = dict(kind='phone', state='custom', t0=t0, y=900, scale=1.45, body=body); d.update({'t1': t1} if t1 is not None else {}); return d
bub = lambda t, c='#fff', fc='#141010': f'<div style="background:{c};color:{fc};border-radius:26px;margin:14px 26px;padding:16px;font-size:40px;font-weight:700;text-align:left">{t}</div>'
MANUAL = lambda hl: ('<div class="tag" style="position:static;background:#fffdf4;width:780px;white-space:normal;text-align:left;padding:34px 44px;font-size:54px;line-height:1.3;transform:rotate(-2deg)">'
                     '<div style="font-size:34px;color:#8a8a8a">📖 MANUAL DO CELULAR · PÁG. 82</div><br>O contador <b>NÃO</b> mostra quantas vezes a pessoa pensou em você.<br><br>'
                     f'Mostra quantas vezes ela <span style="background:{"#ffd23a" if hl else "transparent"};padding:0 8px">COMEÇOU</span> a pensar.</div>')

st = 0.0
E.add(st, 'quarto', ease='io', cam=MED(0.4), dof=8,
      actors=[Du(dict(expr='sad', arms='phone', prop='phone'), ch=DU_PJ)],
      ov=title(53, 'O CELULAR MOSTRA QUANTAS VEZES<br><b style="color:#e8342e">QUEM VOCÊ AMA PENSOU EM VOCÊ HOJE</b>') + [R(0.0, '0', t1=1.0, sfx='none'), R(1.0, '1 VEZ')])
st = at('toda noite'); E.add(st, 'quarto', tr='whip', cam=CLOSE(0.6), dof=11, punch=[rel('uma vez', st)],
      actors=[Du(dict(expr='sad'), ch=DU_PJ)],
      ov=[tag(0.1, '🌙 TODA NOITE', 540, 200, 'blue'), tag(rel('a tela da duda', st), '👩 DUDA, 23', 540, 340, '', 3), R(rel('uma vez', st), '1 VEZ', size=170)])
st = at('o dela pra ele'); E.add(st, 'apto_noite', tr='whip', cam=MED(0.4), dof=8,
      actors=[Ra(dict(expr='smile', arms='phone', prop='phone'))],
      ov=[tag(0.1, '📱 O CELULAR DO RAFA', 540, 200, 'yel'), D(rel('cento', st), '180', t1=rel('duzentos', st), size=150), D(rel('duzentos', st), '200', size=150)])
st = at('as amigas comparavam'); E.add(st, 'role', tr='whip', cam=cam([0, 2.3, 8.4], [0, 2.2, 7.2], [0, 1.6, -0.6]), dof=4,
      actors=[A('m', MARI, [-1.05, 0.5], s=dict(expr='happy', arms='phone', prop='phone')), Du(dict(expr='worried'), [0, 1.1]), A('l', LU, [1.05, 0.5], s=dict(expr='happy', arms='phone', prop='phone'))],
      ov=[tag(rel('o gui', st), '💚 GUI ➜ MARI: 40', 540, 200, 'green', -3), tag(rel('o namorado', st), '💚 NAMORADO DA LU: 90', 540, 340, 'green', 3), R(0.0, '1', sfx='none')])
st = at('e o da duda'); E.add(st, 'role', cam=CLOSE(0.6), dof=11, punch=[rel('um', st, 2)],
      actors=[Du(dict(expr='sad', look=[0, 1]))],
      ov=[tag(rel('nem zero', st), '❌ NEM 0', 300, 220, '', -4), tag(rel('nem dois', st), '❌ NEM 2', 780, 220, '', 4), tag(rel('todo dia', st), '📅 SEMPRE 1. TODO DIA.', 540, 380, 'red', -2), R(0.0, '1', sfx='none', size=170)])
st = at('ela começou a cobrar'); E.add(st, 'apto', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Du(dict(expr='angry', arms='point', look=[1, 0]), [-0.7, 0.6]), Ra(dict(expr='worried', look=[-1, 0]), [0.7, 0.6], talk=[[rel('mas eu penso', st), rel('inteiro', st) + 0.4]])],
      ov=[tag(0.2, '😤 COMEÇOU A COBRAR', 540, 200, 'yel'), tag(rel('mas eu penso', st), '<div style="white-space:normal;width:760px;text-align:center">"EU PENSO EM VOCÊ O TEMPO INTEIRO!"</div>', 540, 340, '', 3)])
st = at('o número dizia'); E.add(st, 'apto', cam=CLOSE(0.6, -0.4), dof=11,
      actors=[Du(dict(expr='sly'), [-0.4, 0.6])],
      ov=[tag(0.2, 'O NÚMERO DIZIA O CONTRÁRIO', 540, 200, 'red'), R(0.0, '1', sfx='none')])
st = at('ela parou de mandar'); E.add(st, 'quarto', tr='whip', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14,
      actors=[], ov=[phone('<div style="font-size:42px;color:#fff;font-weight:800;margin:10px 0 20px">💬 RAFA ❤️</div>' + bub('06:00 · bom dia, amor ☀️❤️', '#3ad86a'), 0.0),
                     tag(0.2, '🤐 PAROU DE MANDAR BOM DIA', 540, 200, 'yel'), tag(rel('ele mandou', st), '✅ ELE MANDOU. ÀS 6H.', 540, 1560, 'green', -2), R(rel('à noite', st), '1', size=110)])
st = at('ela levou'); E.add(st, 'lojagames', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Du(dict(expr='worried', look=[1, 0]), [-0.7, 0.6]), A('t', TEC, [0.7, 0.6], s=dict(expr='smile', arms='phone', prop='phone', look=[-1, 0]), talk=[[rel('tá funcionando', st), rel('moça', st) + 0.4]])],
      ov=[tag(0.2, '🔧 ASSISTÊNCIA TÉCNICA', 540, 200, 'yel'), tag(rel('tá funcionando', st), '<div style="white-space:normal;width:760px;text-align:center">"TÁ FUNCIONANDO DIREITINHO, MOÇA" ✅</div>', 540, 340, '', 3)])
st = at('numa sexta'); E.add(st, 'quarto', tr='whip', cam=MED(0.4), dof=8,
      actors=[Du(dict(expr='sad', arms='bag', prop='bag'))],
      ov=[tag(rel('um ano e meio', st), '📅 1 ANO E MEIO DE NAMORO', 540, 200, 'yel'), tag(rel('ia terminar', st), '💔 IA TERMINAR', 540, 340, 'red', 3)])
st = at('antes de sair'); E.add(st, 'quarto', tr='whip', cam=MED(0.4), dof=8,
      actors=[Du(dict(expr='neutral', arms='book', prop='book'))],
      ov=[tag(rel('ninguém faz', st), '🤓 UMA COISA QUE NINGUÉM FAZ', 540, 200, 'yel'), tag(rel('abriu o manual', st), '📖 ABRIU O MANUAL', 540, 340, '', 3), tag(rel('página', st), 'PÁGINA 82', 540, 1500, 'blue', -2)])
st = at('o contador não'); E.add(st, 'quarto', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14, punch=[rel('começou', st)], boom=[rel('começou', st)],
      actors=[], ov=[raw(0.1, MANUAL(False), 540, 900, t1=rel('começou', st), sfx='none'), raw(rel('começou', st), MANUAL(True), 540, 900, sfx='chime')])
st = at('a duda leu'); E.add(st, 'quarto', tr='whip', cam=CLOSE(0.6), dof=11, punch=[0.3],
      actors=[Du(dict(expr='surprise', arms='book', prop='book'))],
      ov=[tag(0.2, '😳 LEU DE NOVO', 540, 200, 'yel')])
st = at('o rafa começou'); E.add(st, 'restaurante', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Du(dict(expr='happy', look=[1, 0]), [-0.7, 0.4]), Ra(dict(expr='happy', look=[-1, 0]), [0.7, 0.4])], props=[dict(id='t', kind='table', w=3.2, h=2.0, at=[0, 0, 1.3], plates=2)],
      ov=[tag(0.1, '⏪ O PRIMEIRO ENCONTRO', 540, 200, 'blue'), R(rel('uma vez', st), '1', size=150), tag(rel('nunca mais', st), 'E NUNCA MAIS PAROU ❤️', 540, 340, 'red', 3), dict(t0=rel('nunca mais', st), kind='hearts')])
st = at('e os duzentos'); E.add(st, 'quarto', tr='whip', cam=CLOSE(0.6), dof=11,
      actors=[Du(dict(expr='worried'))],
      ov=[tag(0.1, 'E OS 200 DELA? 😅', 540, 200, 'yel'), tag(rel('parava', st), '🔁 PARAVA E COMEÇAVA DE NOVO', 540, 340, '', 3), D(0.0, '200', sfx='none')])
st = at('ela não terminou'); E.add(st, 'quarto', tr='whip', cam=MED(0.4), dof=8,
      actors=[Du(dict(expr='closed'), ch=DU_PJ)],
      ov=[tag(0.1, '💍 NÃO TERMINOU', 540, 200, 'green'), tag(rel('sem parar', st), '🧘 PENSAR NELE SEM PARAR', 540, 340, '', 3), D(0.0, '200', sfx='none')])
st = at('durou quatro'); E.add(st, 'quarto', cam=CLOSE(0.6), dof=11, punch=[rel('duzentos', st)],
      actors=[Du(dict(expr='surprise'), ch=DU_PJ)],
      ov=[tag(rel('quatro', st), '⏱️ DUROU 4 MINUTOS', 540, 200, 'yel'), D(0.0, '200', t1=rel('duzentos', st), sfx='none'), D(rel('duzentos', st), '201', size=160)])
st = at('nesse mundo o número'); E.add(st, 'restaurante', tr='whip', ease='io', cam=cam([0, 2.3, 7.8], [0, 2.1, 6.2], [0, 1.6, -0.4]), dof=4,
      actors=[Du(dict(expr='happy', arms='hug'), [-0.45, 0.6]), Ra(dict(expr='happy', arms='hugL'), [0.5, 0.6])],
      ov=[tag(rel('o número mais', st), '<div style="white-space:normal;width:760px;text-align:center">O NÚMERO MAIS BONITO PODE SER O MENOR</div>', 540, 260, 'yel', -2), R(0.0, '1', sfx='none', color='#1a9a4a'), dict(t0=0.4, kind='hearts')])
st = at('e o seu hoje'); E.add(st, 'restaurante', cam=MED(0.2), dof=8,
      actors=[Du(dict(expr='smile', arms='wave'))],
      ov=[tag(0.1, '<div style="white-space:normal;width:780px;text-align:center;font-size:58px">E O SEU HOJE, IA MARCAR QUANTO: 1 OU 200? 👇</div>', 540, 300, 'yel', -2)])
E.finish()
