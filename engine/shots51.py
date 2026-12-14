from nm import *
E = Ep(51); at, rel = E.at, E.rel
VO = dict(hair='bun', hairColor='#eeeeee', glasses=True, shirt='#c8282a', apron='#fff3d0', buttons=False, belt=False, pants='#7a2a3a', scale=0.84)
CA = dict(hair='spiky', hairColor='#1a120e', skin='#ecd0ae', shirt='#2ab8c8', pocket=True, pants='#2b3f6b', scale=0.96)
CA_P = dict(CA, shirt='#f0f0f0', stripes='#e8342e', buttons=False, belt=False, pants='#e8a040')
ANA = dict(hair='long', hairColor='#5a3420', shirt='#3ad86a', buttons=False, belt=False, pants='#2b3f6b', scale=0.88)
BETO = dict(hair='short', hairColor='#c8842a', glasses=True, shirt='#f0c040', pants='#2b3f6b', scale=0.9)
def H(t0, c, t1=None, sfx='tick', cc=None, size=64):
    cc = cc or ('#e8342e' if c in ('2', '3') else '#1a9a4a')
    html = (f'<div style="font-size:34px;letter-spacing:3px;color:#7a5a30;text-align:center">🖐️ NATAIS COM CADA NETO</div>'
            f'<div style="font-size:{size}px;text-align:center">ANA: 14 · BETO: 11 · <span style="color:{cc}">CAIO: {c}</span></div>')
    d = tag(t0, html, 540, 1600, '', 0, t1, sfx); d['bg'] = '#fff3d6'; return d
Vo = lambda s, at_=[0, 0.6], **k: A('v', VO, at_, s=s, **k)
Ca = lambda s, at_=[0, 0.6], ch=CA, **k: A('c', ch, at_, s=s, **k)
TBL = [dict(id='t', kind='table', w=3.2, h=2.0, at=[0, 0, 1.4], plates=4)]
def phone(body, t0, t1=None): d = dict(kind='phone', state='custom', t0=t0, y=900, scale=1.45, body=body); d.update({'t1': t1} if t1 is not None else {}); return d
PHOTO = ('<div style="font-size:42px;color:#fff;font-weight:800;margin:10px 0 16px">💬 VÓ LURDES 👵</div>'
         '<div style="background:#5a2a14;border-radius:24px;margin:10px 26px;padding:18px;text-align:center">'
         '<div style="font-size:60px;letter-spacing:4px">🪑🪑🪑🪑🪑🪑</div><div style="font-size:66px">🎄🍗🥘🍷</div>'
         '<div style="font-size:60px;letter-spacing:4px">🪑🪑🪑🪑🪑<span style="display:inline-block;background:#fff3d6;border-radius:12px;font-size:30px;font-weight:900;color:#141010;padding:4px 10px;vertical-align:middle">CAIO</span></div></div>')
CAP = '<div style="background:#3ad86a;color:#141010;border-radius:26px;margin:16px 26px;padding:18px;font-size:46px;font-weight:800;text-align:left">guardei a farofa 🥘❤️</div>'

st = 0.0
E.add(st, 'jantar', ease='io', cam=MED(0.4), dof=8,
      actors=[Vo(dict(expr='smile', arms='hold'))],
      ov=title(51, 'TODA AVÓ VÊ NA MÃO<br><b style="color:#1a9a4a">QUANTOS NATAIS AINDA VAI PASSAR COM CADA NETO</b>') + [H(0.0, '2', t1=0.8, sfx='none'), H(1.1, '2', t1=1.7, sfx='none'), H(2.0, '2')])
st = at('a dona lurdes'); E.add(st, 'jantar', tr='whip', cam=MED(0.4), dof=8,
      actors=[Vo(dict(expr='happy', arms='wave'))],
      ov=[tag(0.1, '👵 DONA LURDES: 3 NETOS', 540, 200, 'yel'), tag(rel('ana', st), '👧 ANA: 14', 270, 380, 'green', -5), tag(rel('beto', st), '👦 BETO: 11', 800, 380, 'green', 5),
          tag(rel('caio', st), '🧑 CAIO: 2', 540, 540, 'red', -2), H(rel('caio', st), '2', sfx='none')])
st = at('a família entrou'); E.add(st, 'hospital', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Vo(dict(expr='neutral', look=[1, 0]), [-0.7, 0.6]), A('a', ANA, [0.7, 0.6], s=dict(expr='worried', look=[-1, 0]))],
      ov=[tag(rel('pânico', st), '😱 PÂNICO NA FAMÍLIA', 540, 200, 'red'), tag(rel('exame', st), '🩺 EXAMES DE TUDO', 540, 340, '', 3)])
st = at('a vó estava'); E.add(st, 'praia', tr='whip', cam=MED(0.4), dof=6,
      actors=[Vo(dict(expr='happy', arms='up'))],
      ov=[tag(rel('ótima', st), '✅ A VÓ ESTAVA ÓTIMA', 540, 200, 'green'), tag(rel('hidroginástica', st), '🏊 HIDROGINÁSTICA TODA TERÇA', 540, 340, '', 3)])
st = at('o número não era'); E.add(st, 'jantar', cam=CLOSE(0.6), dof=11, punch=[rel('sobre ela', st)],
      actors=[Vo(dict(expr='sly'))],
      ov=[tag(rel('sobre ela', st), 'O NÚMERO NÃO ERA SOBRE ELA', 540, 220, 'red'), H(0.0, '2', sfx='none')])
st = at('o caio tinha'); E.add(st, 'role', tr='whip', cam=MED(0.4), dof=6,
      actors=[Ca(dict(expr='happy', arms='up'))],
      ov=[tag(0.1, '🧑 CAIO, 23 ANOS', 540, 200, 'yel'), tag(rel('natal numa festa', st), '🎉 NATAL? NA FESTA', 540, 340, '', 3)])
st = at('chegava no dia'); E.add(st, 'jantar', tr='whip', cam=MED(0.4), dof=8,
      actors=[Ca(dict(expr='tired', arms='hold'))], props=TBL,
      ov=[tag(0.1, '📅 DIA 25', 540, 200, 'yel'), tag(rel('ressaca', st), '🥴 DE RESSACA', 300, 360, '', 4), tag(rel('pernil', st), '🍖 O RESTO DO PERNIL', 780, 480, '', -4)])
st = at('quando viu o número'); E.add(st, 'jantar', tr='whip', cam=TWO(0.4), dof=6,
      actors=[Vo(dict(expr='neutral', look=[1, 0]), [-0.7, 0.6]), Ca(dict(expr='happy', arms='point', look=[-1, 0]), [0.7, 0.6], talk=[[rel('vó', st), rel('errado', st) + 0.4]])],
      ov=[tag(rel('vó', st), '"VÓ, ISSO AÍ TÁ ERRADO" 😂', 540, 200, 'yel'), H(0.0, '2', sfx='none')])
st = at('ela só respondeu'); E.add(st, 'jantar', cam=CLOSE(0.6), dof=11,
      actors=[Vo(dict(expr='smile'), talk=[[rel('faz dois', st), rel('quente', st) + 0.4]])],
      ov=[tag(rel('faz dois', st), '<div style="white-space:normal;width:760px;text-align:center">"FAZ 2 ANOS QUE VOCÊ NÃO COME A FAROFA QUENTE" 🥘</div>', 540, 260, 'yel', -2)])
st = at('naquele dezembro'); E.add(st, 'apto', tr='whip', cam=MED(0.4), dof=8,
      actors=[Ca(dict(expr='happy', arms='phone', prop='phone'))],
      ov=[tag(0.1, '💌 3 CONVITES', 540, 200, 'yel'), tag(rel('firma', st), '🏢 FIRMA', 270, 380, '', -5), tag(rel('faculdade', st), '🎓 FACULDADE', 800, 380, '', 5), tag(rel('praia', st), '🏖️ PRAIA COM O CRUSH 😍', 540, 540, 'blue', -2)])
st = at('ele escolheu'); E.add(st, 'apto', cam=CLOSE(0.6), dof=11,
      actors=[Ca(dict(expr='sly'))],
      ov=[tag(rel('praia', st), '✅ ESCOLHEU A PRAIA', 540, 220, 'blue'), H(0.0, '2', sfx='none')])
st = at('no dia vinte e quatro'); E.add(st, 'praia_tarde', tr='whip', cam=MED(0.4), dof=6,
      actors=[Ca(dict(expr='happy', arms='wave'))],
      ov=[tag(0.1, '🎆 24/12', 540, 200, 'yel'), tag(rel('onze', st), '🕚 23:40', 540, 340, '', 3), tag(rel('chegou uma foto', st), '📱 FOTO DA VÓ', 540, 1500, 'red', -2)])
st = at('a mesa posta'); E.add(st, 'praia_tarde', cam=cam([0, 2.0, 5.0], [0, 2.0, 4.8], [0, 1.6, 0.6]), dof=14,
      actors=[], ov=[phone(PHOTO, 0.0), tag(rel('doze', st), '🪑 12 CADEIRAS', 540, 200, 'yel'), tag(rel('uma vazia', st), '1 VAZIA: CAIO', 540, 340, 'red', 3),
                     raw(rel('guardei', st), CAP, 540, 1480, sfx='chime')])
st = at('ele pegou'); E.add(st, 'cidade_noite', tr='whip', cam=MED(0.4), dof=8,
      actors=[Ca(dict(expr='worried', arms='up'))],
      ov=[tag(0.1, '🚗 PRIMEIRO CARRO DE APLICATIVO', 540, 200, 'yel'), tag(rel('chegou', st), '🕛 23:59', 540, 340, 'red', 3), tag(rel('chinelo', st), '🩴 DE CHINELO E AREIA NO PÉ', 540, 1500, '', -2)])
st = at('quando ele abraçou'); E.add(st, 'jantar', tr='whip', cam=TWO(0.2), dof=6, punch=[rel('quinze', st)], boom=[rel('quinze', st)],
      actors=[Vo(dict(expr='cry', arms='hug'), [-0.45, 0.6]), Ca(dict(expr='closed', arms='hugL'), [0.5, 0.6], ch=CA_P)],
      ov=[tag(0.2, '🤗 ABRAÇOU A VÓ', 540, 200, 'yel'), H(0.0, '2', t1=rel('dois', st), sfx='none'), H(rel('dois', st), '2', t1=rel('três', st)), H(rel('três', st), '3', t1=rel('nove', st)),
          H(rel('nove', st), '9', t1=rel('quinze', st)), H(rel('quinze', st), '15', sfx='chime', size=58), dict(t0=rel('quinze', st), kind='hearts')])
st = at('nesse mundo quem'); E.add(st, 'jantar', tr='whip', ease='io', cam=cam([0, 2.4, 8.6], [0, 2.2, 7.2], [0, 1.6, -0.6]), dof=4,
      actors=[A('a', ANA, [-1.2, 0.6], s=dict(expr='happy', arms='wave')), Vo(dict(expr='happy', arms='hug'), [-0.35, 0.6]), Ca(dict(expr='happy', arms='hugL'), [0.45, 0.6], ch=CA_P), A('b', BETO, [1.25, 0.6], s=dict(expr='happy', arms='wave'))],
      ov=[tag(rel('não é o tempo', st), 'NÃO É O TEMPO QUE DECIDE', 540, 200, '', -2), tag(rel('é quem aparece', st), 'É QUEM APARECE 🎄', 540, 340, 'green', 2), H(0.0, '15', sfx='none', size=58)])
st = at('esse ano você'); E.add(st, 'jantar', cam=MED(0.2), dof=8,
      actors=[Vo(dict(expr='smile', arms='wave'))],
      ov=[tag(0.1, '<div style="white-space:normal;width:780px;text-align:center;font-size:58px">ESSE ANO VOCÊ VAI PASSAR O NATAL COM A SUA AVÓ? SIM OU NÃO 👇</div>', 540, 300, 'yel', -2)])
E.finish()
