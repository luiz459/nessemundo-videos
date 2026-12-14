from nm import *
E = Ep(48); at, rel = E.at, E.rel
VERA = dict(hair='bun', hairColor='#6a4a2a', shirt='#e86a7a', apron='#fff3d0', buttons=False, belt=False, pants='#5a4a7a', scale=0.94)
VERA_S = dict(VERA, apron=None, hairColor='#8a8a8a')
L15 = dict(hair='spiky', hairColor='#2a1a14', skin='#ecd0ae', shirt='#3a8ae8', headset=True, buttons=False, belt=False, pants='#2b3f6b', scale=0.84)
L17 = dict(L15, headset=False, shirt='#2a2a34', scale=0.9)
L18 = dict(L15, headset=False, shirt='#3aa86a', pocket=True, buttons=True, belt=True, scale=0.96)
L_PJ = dict(L18, shirt='#9ac8f0', stripes='#e8f4ff', pants='#9ac8f0', pocket=False, buttons=False, belt=False)
L_AV = dict(L18, apron='#e8a040')
RED = '#c8282a'
def G(t0, v, t1=None, color=RED, sfx='tick', size=110, y=1600): return counter(t0, '🍝 JANTARES COM O LUCAS', v, 540, y, color, t1=t1, sfx=sfx, size=size)
def Y(t0, v, t1=None, sfx='chime', size=110): return counter(t0, '👨‍🍳 JANTARES QUE O LUCAS FEZ PRA MÃE', v, 540, 1330, '#b8860b', bg='#fff6b0', t1=t1, sfx=sfx, size=size)
Ve = lambda s, at_=[0, 0.6], ch=VERA, **k: A('v', ch, at_, s=s, **k)
Lu = lambda ch, s, at_=[0, 0.6], **k: A('l', ch, at_, s=s, **k)
def phone(body, t0, t1=None): d = dict(kind='phone', state='custom', t0=t0, y=900, scale=1.45, body=body); d.update({'t1': t1} if t1 is not None else {}); return d
line = lambda t, c='#fff': f'<div style="font-size:52px;font-weight:900;color:{c};margin:22px 0;text-align:center">{t}</div>'

st = 0.0
E.add(st, 'cozinha', ease='io', cam=MED(0.4), dof=8,
      actors=[Ve(dict(expr='smile', arms='hold', look=[1, 0]))],
      ov=title(48, 'TODA MÃE VÊ NA GELADEIRA<br><b style="color:#c8282a">QUANTOS JANTARES AINDA TEM COM O FILHO</b>') + [G(0.0, '4.380', t1=1.2, sfx='none'), G(1.2, '4.379')])
st = at('quando o lucas'); E.add(st, 'hospital', tr='whip', cam=MED(0.4), dof=8, punch=[rel('quatro', st)],
      actors=[Ve(dict(expr='happy', arms='hug'))],
      ov=[tag(0.1, '👶 O LUCAS NASCEU', 540, 200, 'yel'), G(rel('quatro', st), '4.380', size=130), dict(t0=0.3, kind='hearts')])
st = at('ela achou muito'); E.add(st, 'cozinha', tr='whip', cam=MED(0.4), dof=8,
      actors=[Ve(dict(expr='happy', arms='hold'))],
      ov=[tag(rel('doze', st), '📅 12 ANOS DE JANTAR TODO DIA', 540, 200, 'yel'), tag(rel('parecia', st), 'PARECIA QUE NÃO IA ACABAR', 540, 340, '', 3), G(0.0, '4.200', sfx='none')])
st = at('aos quinze'); E.add(st, 'jantar', tr='whip', cam=TWO(0.4), dof=6, punch=[rel('dois mil', st)],
      actors=[Ve(dict(expr='worried', look=[1, 0]), [-0.7, 0.6]), Lu(L15, dict(expr='neutral', arms='phone', prop='phone'), [0.7, 0.6])], props=[dict(id='t', kind='table', w=3.2, h=2.0, at=[0, 0, 1.4], plates=2)],
      ov=[tag(0.1, '🎧 15 ANOS: JANTAVA DE FONE', 540, 200, 'yel'), G(0.0, '2.600', t1=rel('dois mil', st), sfx='none'), G(rel('dois mil', st), '2.000')])
st = at('aos dezessete'); E.add(st, 'gamer', tr='whip', cam=MED(0.4), dof=8,
      actors=[Lu(L17, dict(expr='happy', arms='hold'))],
      ov=[tag(0.1, '🎮 17 ANOS: COMIA NO QUARTO', 540, 200, 'yel'), tag(rel('a mãe deixava', st), '🍽️ PRATO NA PORTA', 540, 340, '', 3),
          G(0.0, '1.300', t1=rel('caía', st), sfx='none'), G(rel('caía', st), '1.299'), tag(rel('mesmo sem', st), '❗ MESMO SEM ELE SENTAR', 540, 1380, 'red', -2)])
st = at('ninguém tinha avisado'); E.add(st, 'cozinha', cam=CLOSE(0.6), dof=11, punch=[rel('também conta', st)],
      actors=[Ve(dict(expr='sad'))],
      ov=[tag(rel('prato na porta', st), 'PRATO NA PORTA TAMBÉM CONTA', 540, 220, 'red'), G(0.0, '1.299', sfx='none')])
st = at('aos dezoito'); E.add(st, 'rodoviaria', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Ve(dict(expr='cry', arms='wave', look=[1, 0]), [-0.7, 0.6]), Lu(L18, dict(expr='happy', arms='bag', prop='bag', look=[-1, 0]), [0.7, 0.6])],
      ov=[tag(0.1, '🎓 18 ANOS: FACULDADE', 540, 200, 'yel'), tag(rel('em outra cidade', st), '🚌 EM OUTRA CIDADE', 540, 340, '', 3)])
st = at('no dia da mudança'); E.add(st, 'cozinha', tr='whip', cam=CLOSE(0.6), dof=11, punch=[rel('quarenta', st)],
      actors=[Ve(dict(expr='sad', look=[0, 1]))],
      ov=[tag(0.1, '📦 DIA DA MUDANÇA', 540, 200, 'yel'), G(0.0, '700', t1=rel('quarenta', st), sfx='none'), G(rel('quarenta', st), '42', size=160)])
st = at('ela começou a fazer'); E.add(st, 'jantar', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Ve(dict(expr='happy', arms='hold', look=[1, 0]), [-0.7, 0.6]), Lu(L18, dict(expr='worried', look=[-1, 0]), [0.7, 0.6], talk=[[rel('mesmo quando', st), rel('caminho', st) + 0.4]])], props=[dict(id='t', kind='table', w=3.2, h=2.0, at=[0, 0, 1.4], plates=2)],
      ov=[tag(rel('lasanha', st), '🍝 LASANHA TODA VEZ QUE ELE VINHA', 540, 200, 'yel'), tag(rel('mesmo quando', st), '"JÁ COMI NO CAMINHO, MÃE" 😬', 540, 340, '', 3), G(0.0, '30', sfx='none')])
st = at('num feriado'); E.add(st, 'cozinha_noite', tr='whip', cam=MED(0.4), dof=8,
      actors=[Lu(L_PJ, dict(expr='tired', arms='cup', prop='cup'))],
      ov=[tag(0.1, '🌙 FERIADO, DE MADRUGADA', 540, 200, 'blue'), tag(rel('e viu', st), '👀 PELA PRIMEIRA VEZ DE VERDADE', 540, 340, '', 3)])
st = at('doze', 2); E.add(st, 'cozinha_noite', cam=CLOSE(0.6), dof=11, punch=[0.0], boom=[0.0], shake=[0.0],
      actors=[Lu(L_PJ, dict(expr='surprise'))],
      ov=[G(0.0, '12', size=220), tag(rel('pro resto', st), 'PRO RESTO DA VIDA', 540, 220, 'red')])
st = at('ele fez a conta'); E.add(st, 'cozinha_noite', tr='whip', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14,
      actors=[], ov=[phone('<div style="font-size:42px;color:#fff;font-weight:800;margin:10px 0 20px">🧮 CALCULADORA</div>' + line('🎄 NATAL + ☀️ FÉRIAS') + line('= 4 JANTARES POR ANO', '#9ad0ff') + line('12 ÷ 4 = <span style="color:#ff6a6a">3 ANOS</span>'), 0.0),
                     tag(rel('acabava', st), '⏳ ACABAVA EM 3 ANOS', 540, 1720, 'red', -2)])
st = at('ele não dormiu'); E.add(st, 'quarto', tr='whip', cam=MED(0.4), dof=8,
      actors=[Lu(L_PJ, dict(expr='tired', arms='phone', prop='phone'))],
      ov=[tag(0.1, '😳 NÃO DORMIU', 540, 200, 'yel'), raw(rel('cancelou', st), '<div class="tag" style="position:static;font-size:52px;background:#fffdf4;transform:rotate(-3deg)">🎫 PASSAGEM DE VOLTA<br><span style="color:#e8342e">❌ CANCELADA</span></div>', 540, 1500, sfx='pop')])
st = at('sentou na mesa'); E.add(st, 'jantar', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Ve(dict(expr='surprise', arms='hold', look=[1, 0]), [-0.7, 0.6]), Lu(L18, dict(expr='smile', look=[-1, 0]), [0.7, 0.6], talk=[[rel('pediu', st), rel('lasanha', st) + 0.5]])], props=[dict(id='t', kind='table', w=3.2, h=2.0, at=[0, 0, 1.4], plates=2)],
      ov=[tag(0.1, '📵 SEM CELULAR', 540, 200, 'yel'), tag(rel('pediu', st), '"MÃE, ME ENSINA A LASANHA?"', 540, 340, '', 3)])
st = at('à noite foi ele'); E.add(st, 'cozinha_noite', tr='whip', cam=MED(0.4), dof=8,
      actors=[Lu(L_AV, dict(expr='happy', arms='hold'))],
      ov=[tag(0.1, '👨‍🍳 DESSA VEZ, FOI ELE QUE COZINHOU', 540, 200, 'yel'), tag(rel('serviu', st), '🍽️ SERVIU O PRATO DA MÃE', 540, 340, '', 3)])
st = at('e aí na porta'); E.add(st, 'cozinha_noite', cam=MED(0.2), dof=8, punch=[rel('jantares que', st)],
      actors=[Ve(dict(expr='surprise', look=[0, 1]))],
      ov=[G(0.0, '11', sfx='none'), tag(rel('apareceu', st), '✨ UM NÚMERO NOVO', 540, 200, 'yel'), Y(rel('jantares que', st), '1', size=150), dict(t0=rel('jantares que', st) + 0.3, kind='hearts')])
st = at('o da mãe continua'); E.add(st, 'jantar', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Ve(dict(expr='happy', look=[1, 0]), [-0.7, 0.6]), Lu(L_AV, dict(expr='happy', arms='hold', look=[-1, 0]), [0.7, 0.6])], props=[dict(id='t', kind='table', w=3.2, h=2.0, at=[0, 0, 1.4], plates=2)],
      ov=[G(0.0, '11', t1=rel('nunca sobe', st), sfx='none'), G(rel('nunca sobe', st), '10'), tag(rel('domingo', st), '🍝 TODO DOMINGO', 540, 200, 'yel'),
          Y(0.0, '1', t1=rel('cresce', st), sfx='none'), Y(rel('cresce', st), '2', t1=rel('cresce', st) + 0.6, sfx='tick'), Y(rel('cresce', st) + 0.6, '3', t1=rel('domingo', st), sfx='tick'), Y(rel('domingo', st), '9', sfx='chime')])
st = at('nesse mundo ninguém'); E.add(st, 'jantar', cam=TWO(0.2), dof=6,
      actors=[Ve(dict(expr='closed', arms='hug'), [-0.45, 0.6]), Lu(L_AV, dict(expr='closed', arms='hugL'), [0.5, 0.6])],
      ov=[tag(rel('dá pra mudar', st), 'DÁ PRA MUDAR QUEM COZINHA', 540, 200, 'yel'), dict(t0=0.3, kind='hearts')])
st = at('quantos jantares você'); E.add(st, 'jantar', cam=MED(0.2), dof=8,
      actors=[Lu(L_AV, dict(expr='smile', arms='wave'))],
      ov=[tag(0.1, '<div style="white-space:normal;width:780px;text-align:center;font-size:58px">QUANTOS JANTARES VOCÊ AINDA TEM COM A SUA MÃE? CHUTA UM NÚMERO 👇</div>', 540, 300, 'yel', -2)])
E.finish()
