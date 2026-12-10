"""Semana del 14/12: tutorial de stickers de packaging con círculos troquelados (mar), propósitos 2027 con post-its (jue),
mitos de Instagram en las fiestas con sellos MITO y curva de retención (sáb), e historias. Esquemas de láminas nuevos. Nudo nuevo vía kit.mark_svg."""
import sys, pathlib
sys.path.insert(0, '/home/claude/triweb'); sys.path.insert(0, '/home/claude/triweb/semana5')
from kit import *
from carruseles5 import sig, X, story, NOTE
OUT = pathlib.Path('/home/claude/triweb/semana9/out/feed'); OUT.mkdir(parents=True, exist_ok=True)
P = lambda top, txt, size=46, color=None, extra='': f'<div style="position:absolute;left:96px;right:96px;top:{top}px;font-size:{size}px;line-height:1.35;{f"color:{color};" if color else ""}{extra}">{txt}</div>'
K = lambda top, txt, color: f'<div class="k" style="position:absolute;left:96px;top:{top}px;color:{color}">{txt}</div>'
H = lambda top, txt, size=104, color=None: f'<div class="d" style="position:absolute;left:96px;right:96px;top:{top}px;font-size:{size}px;{f"color:{color};" if color else ""}">{txt}</div>'
XX = X + ' .o{color:transparent;-webkit-text-stroke:5px currentColor}'
BIGN = lambda n, color, right=96, top=90: f'<div class="d o" style="position:absolute;right:{right}px;top:{top}px;font-size:300px;color:{color}">{n}</div>'

# ---------------- MARTES 15/12 · Branding · TUTORIAL 3 PASOS: el sticker de tu packaging (círculos troquelados) ----------------
def sticker(x, y, d, bg, fg, inner, cut=True, rot=0, border=None):
    ring = f'<div style="position:absolute;left:-18px;top:-18px;width:{d+36}px;height:{d+36}px;border-radius:50%;border:4px dashed {GRIS}"></div>' if cut else ''
    b = f'box-shadow:inset 0 0 0 5px {border};' if border else ''
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{d}px;height:{d}px;transform:rotate({rot}deg)">{ring}'
            f'<div style="position:absolute;inset:0;border-radius:50%;background:{bg};color:{fg};{b}display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">{inner}</div></div>')
def emblem():
    return ('<div style="font-size:14px;font-weight:700;letter-spacing:.2em">· EST. 2019 · CALIDAD ·</div>'
            '<div style="font-family:serif;font-style:italic;font-size:44px;line-height:1">Mi Negocio</div>'
            '<div style="font-size:12px;letter-spacing:.1em;margin-top:4px">PRODUCTOS ARTESANALES DE<br>ELABORACIÓN PROPIA Y ENVÍOS</div>'
            '<div style="font-size:13px;margin-top:4px">★ ★ ★ ★ ★</div>')
N1 = 6
C1 = [('negro', f'''{K(130, 'TUTORIAL · REGALOS DE FIN DE AÑO', VERDE)}
{sticker(560, 230, 400, CREMA, NEGRO, f'<div class="d" style="font-size:150px">M</div><div style="font-size:26px;font-weight:700;letter-spacing:.14em">GRACIAS</div>', rot=-8)}
{H(730, 'El sticker de tu <span class="hl">packaging</span>, en 3 pasos.', 108)}
{P(1080, 'Para que cada regalo que sale de tu local lleve tu marca →', 38, GRIS_D)}{sig(True, 1, N1)}'''),
 ('crema', f'''{BIGN(1, NEGRO)}{K(130, 'PASO 1', VERDE_TXT)}
<div class="d" style="position:absolute;left:96px;right:300px;top:200px;font-size:84px">Usá la versión simple de tu logo.</div>
{sticker(130, 520, 340, '#FFFFFF', NEGRO, emblem(), border='#D9D3C5')}
{sticker(610, 520, 340, NEGRO, CREMA, '<div class="d" style="font-size:170px">M</div>')}
<div style="position:absolute;left:96px;width:410px;top:930px;text-align:center;font-size:36px;line-height:1.3"><b>✕ Completo</b><br><span class="gris">A 5 cm no se lee nada.</span></div>
<div style="position:absolute;left:576px;width:410px;top:930px;text-align:center;font-size:36px;line-height:1.3"><b>✓ Simple</b><br><span class="gris">Se reconoce de lejos.</span></div>
{P(1120, 'Inicial, símbolo o nombre corto. Sin slogans ni letra chiquita.', 36, GRIS)}{sig(False, 2, N1)}'''),
 ('crema', f'''{BIGN(2, NEGRO)}{K(130, 'PASO 2', VERDE_TXT)}
<div class="d" style="position:absolute;left:96px;right:300px;top:200px;font-size:84px">Un color de fondo y una frase corta.</div>
{sticker(80, 560, 280, NEGRO, CREMA, '<div style="font-size:40px;font-weight:800;line-height:1.1">Gracias<br>por elegirnos</div>', cut=False, rot=-6)}
{sticker(400, 520, 280, VERDE, NEGRO, '<div style="font-size:40px;font-weight:800">@tunegocio</div>', cut=False, rot=4)}
{sticker(720, 580, 280, '#FFFFFF', NEGRO, '<div style="font-size:40px;font-weight:800;line-height:1.1">Hecho<br>a mano</div>', cut=False, rot=-3, border=NEGRO)}
{P(940, 'Usá el color principal de tu marca. Siempre el mismo: así te reconocen en la bolsa, en la caja y en Instagram.', 38)}
{P(1130, 'Ejemplos ilustrativos.', 28, GRIS)}{sig(False, 3, N1)}'''),
 ('negro', f'''{BIGN(3, CREMA)}{K(130, 'PASO 3', VERDE)}
<div class="d" style="position:absolute;left:96px;right:300px;top:200px;font-size:84px">Probalo en tamaño real antes de pedir 500.</div>
<div style="position:absolute;left:96px;right:96px;top:560px;height:110px;background:{CREMA};border-radius:14px">
 {''.join(f'<div style="position:absolute;left:{30+i*84}px;top:0;width:3px;height:{50 if i % 5 == 0 else 30}px;background:{NEGRO}"></div><div style="position:absolute;left:{22+i*84}px;top:58px;font-size:24px;font-weight:700;color:{NEGRO}">{i}</div>' for i in range(11))}</div>
{sticker(108, 700, 420, VERDE, NEGRO, '<div class="d" style="font-size:150px">M</div><div style="font-size:30px;font-weight:800">5 cm</div>', cut=False)}
<div style="position:absolute;left:600px;right:96px;top:740px;font-size:40px;line-height:1.35">
 <div style="margin-bottom:26px"><b class="vd">✓</b> Imprimilo en una hoja.</div><div style="margin-bottom:26px"><b class="vd">✓</b> Pegalo en tu bolsa o caja.</div><div><b class="vd">✓</b> Miralo a un metro.</div></div>
{P(1160, 'Si no lo leés, tu cliente tampoco.', 40, GRIS_D)}{sig(True, 4, N1)}'''),
 ('crema', f'''{K(130, 'DÓNDE LO USÁS', VERDE_TXT)}
{H(200, 'Un sticker, cuatro lugares.', 92)}
{''.join(f'<div style="position:absolute;left:{96 + (k % 2)*454}px;top:{400 + (k // 2)*380}px;width:434px;height:350px;background:#FFFFFF;border-radius:30px">'
         f'<div style="position:absolute;left:50%;top:42%;transform:translate(-50%,-50%);{shape}"></div>'
         f'<div style="position:absolute;left:50%;top:42%;transform:translate(-50%,-50%);width:70px;height:70px;border-radius:50%;background:{VERDE}"></div>'
         f'<div style="position:absolute;left:0;right:0;bottom:26px;text-align:center;font-size:34px;font-weight:800">{name}</div></div>'
         for k, (name, shape) in enumerate([('La bolsa', f'width:170px;height:200px;background:{NEGRO};border-radius:10px 10px 18px 18px'),
                                            ('La caja', f'width:220px;height:150px;background:{NEGRO};border-radius:12px'),
                                            ('La tarjeta de gracias', f'width:230px;height:140px;background:{CREMA};border:5px solid {NEGRO};border-radius:12px'),
                                            ('El sobre', f'width:230px;height:150px;background:{CREMA};border:5px solid {NEGRO};border-radius:8px')]))}
{sig(False, 5, N1)}'''),
 ('negro', f'''<div style="position:absolute;left:96px;top:150px">{mark_svg(CREMA, 120)}</div>
{H(380, '¿Tu logo no entra en un sticker?', 112)}
{P(720, 'Lo simplificamos. Logo, paleta y piezas de tu marca listas para imprimir. Branding para negocios.', 42, GRIS_D)}
<div style="position:absolute;left:96px;top:960px"><span class="pill" style="background:{VERDE};color:{NEGRO};font-size:42px;padding:24px 46px"><b>Consultanos</b> · Trabajemos juntos</span></div>
{P(1110, 'Guardalo para tu próximo pedido de stickers · Seguinos para más', 32, GRIS_D)}{sig(True, 6, N1)}''')]

# ---------------- JUEVES 17/12 · Branding · CHECKLIST GUARDABLE: 5 propósitos 2027 para tu marca (post-its) ----------------
PROP = [('Un solo logo en todos lados.', 'Borrá las versiones viejas del celu, del Canva y de la imprenta.'),
        ('Una paleta de 3 colores.', 'Uno principal, uno de apoyo y uno para destacar. Y no salirse.'),
        ('Fotos con la misma luz.', 'Mismo fondo, misma hora, mismo estilo. El feed se ordena solo.'),
        ('Una bio que diga qué hacés y dónde.', '“Pastelería en Caballito · Pedidos por WhatsApp”. Sin vueltas.'),
        ('Web y redes con la misma cara.', 'Mismo logo, colores, horarios y teléfono en todos lados.')]
def postit(n, top, left, rot, t, s, bg='#FFFFFF', fg=NEGRO):
    return (f'<div style="position:absolute;left:{left}px;top:{top}px;width:700px;min-height:330px;background:{bg};color:{fg};transform:rotate({rot}deg);'
            f'padding:44px 48px;box-shadow:0 18px 30px rgba(0,0,0,.25)">'
            f'<div style="position:absolute;left:50%;top:-26px;width:160px;height:50px;margin-left:-80px;background:rgba(242,236,221,.6);transform:rotate(-3deg)"></div>'
            f'<div style="display:flex;gap:24px;align-items:flex-start"><div style="flex:none;width:64px;height:64px;border:5px solid {fg};border-radius:12px"></div>'
            f'<div><div class="k" style="font-size:26px;color:{GRIS}">PROPÓSITO {n}</div><div style="font-size:52px;font-weight:800;line-height:1.1;margin-top:8px">{t}</div>'
            f'<div style="font-size:34px;color:{GRIS};margin-top:16px;line-height:1.3">{s}</div></div></div></div>')
N2 = 5
C2 = [('crema', f'''{K(130, 'CHECKLIST · GUARDALO', VERDE_TXT)}
<div class="d o" style="position:absolute;left:60px;top:190px;font-size:420px;color:{NEGRO};letter-spacing:-.05em">2027</div>
{H(660, '5 propósitos para tu <span class="hl">marca</span>.', 116)}
{P(960, 'Los que sí se pueden cumplir antes de marzo. Marcalos a medida que los hacés →', 40, GRIS)}{sig(False, 1, N2)}'''),
 ('negro', f'''{postit(1, 170, 96, -2, *PROP[0])}{postit(2, 640, 284, 2.5, *PROP[1])}{sig(True, 2, N2)}'''),
 ('negro', f'''{postit(3, 170, 284, 2, *PROP[2])}{postit(4, 640, 96, -2.5, *PROP[3])}{sig(True, 3, N2)}'''),
 ('crema', f'''{postit(5, 150, 190, -1.5, *PROP[4], bg=NEGRO, fg=CREMA)}
{K(640, 'TU LISTA PARA 2027', VERDE_TXT)}
<div style="position:absolute;left:96px;right:96px;top:700px;font-size:40px;line-height:1.2">
 {''.join(f'<div style="display:flex;align-items:center;gap:22px;padding:18px 0;border-top:3px solid #D9D3C5"><span style="flex:none;width:44px;height:44px;border:4px solid {NEGRO};border-radius:10px"></span><b>{t}</b></div>' for t, _ in PROP)}</div>
{sig(False, 4, N2)}'''),
 ('negro', f'''<div style="position:absolute;left:96px;top:150px">{mark_svg(CREMA, 120)}</div>
{H(380, '¿Arrancamos 2027 con tu marca <span class="hl">ordenada</span>?', 104)}
{P(760, 'Logo, paleta, tipografías y piezas para redes y web. Branding para negocios.', 42, GRIS_D)}
<div style="position:absolute;left:96px;top:960px"><span class="pill" style="background:{CREMA};color:{NEGRO};font-size:42px;padding:24px 46px"><b>Consultanos</b> · Trabajemos juntos</span></div>
{P(1110, 'Guardalo y mandáselo a alguien con negocio · Seguinos para más', 32, GRIS_D)}{sig(True, 5, N2)}''')]

# ---------------- SÁBADO 19/12 · Community manager · MITO VS. VERDAD: Instagram en las fiestas (sellos MITO + curva de retención) ----------------
def stamp(left, top, rot, color, size=90, txt='MITO'):
    return (f'<div style="position:absolute;left:{left}px;top:{top}px;transform:rotate({rot}deg);border:8px solid {color};color:{color};border-radius:18px;padding:6px 30px;'
            f'font-family:Inter Display;font-weight:900;font-size:{size}px;letter-spacing:.08em;opacity:.92">{txt}</div>')
def mito(n, m, v, extra='', src=''):
    return f'''{K(130, f'MITO {n} DE 3', VERDE_TXT)}
<div style="position:absolute;left:96px;right:96px;top:200px;background:#FFFFFF;border-radius:32px;padding:50px 48px 60px">
 <div class="d" style="font-size:68px;color:{GRIS};text-decoration:line-through;text-decoration-thickness:6px;text-decoration-color:{NEGRO}">“{m}”</div></div>
{stamp(700, 380, -8, NEGRO, 64)}
<div style="position:absolute;left:96px;right:96px;top:{560}px;background:{NEGRO};color:{CREMA};border-radius:32px;padding:44px 48px">
 <div class="k" style="color:{VERDE};font-size:26px">LA VERDAD</div><div style="font-size:46px;font-weight:700;margin-top:18px;line-height:1.28">{v}</div>{extra}</div>
{P(1150, src, 26, GRIS) if src else ''}'''
curve = ('<svg width="788" height="140" viewBox="0 0 788 210" preserveAspectRatio="none" style="margin-top:20px;display:block">'
         '<line x1="0" y1="190" x2="788" y2="190" stroke="#3A3A3E" stroke-width="3"/>'
         f'<path d="M0,20 C40,20 70,150 120,160 S400,175 788,182" fill="none" stroke="{VERDE}" stroke-width="8"/>'
         '<line x1="120" y1="0" x2="120" y2="190" stroke="#A8A29A" stroke-width="3" stroke-dasharray="8 8"/>'
         '<text x="132" y="34" fill="#A8A29A" font-size="26" font-family="Inter" font-weight="700">3 s</text></svg>')
N3 = 6
C3 = [('negro', f'''{stamp(520, 170, -9, CREMA, 110)}{stamp(130, 330, 6, '#5A5A5E', 80)}{stamp(600, 430, 14, VERDE, 70)}
{H(700, '3 mitos de Instagram en las <span class="hl">fiestas</span>.', 112)}
{P(1060, '¿Cuántos te creíste? Deslizá →', 40, GRIS_D)}{sig(True, 1, N3)}'''),
 ('crema', mito(1, 'En diciembre nadie mira Instagram.', '86 de cada 100 investigan en internet antes de comprar. Y el 39&nbsp;% compra hasta una semana antes de Navidad. Es el mes para estar.',
                src='Deloitte, compras de fin de año 2026, y Naranja X (vía Forbes Argentina, 5/12/2026).') + sig(False, 2, N3)),
 ('crema', mito(2, 'Si no me ven, es culpa del algoritmo.', 'Mirá la tasa de omisión de cada reel: cuánta gente se va en los primeros 3 segundos. Si es alta, cambiá el arranque.', curve,
                'Curva de ejemplo. En nuestros reels de diciembre: 65 a 85&nbsp;%.') + sig(False, 3, N3)),
 ('crema', mito(3, 'En las fiestas hay que publicar 5 veces por día.', 'Constancia le gana a cantidad: una publicación por día que sirva, más historias. Mejor algo útil que cinco saludos.',
                src='Lo que hacemos en TriWeb: publicamos todos los días.') + sig(False, 4, N3)),
 ('negro', f'''{K(130, 'RESUMEN PARA GUARDAR', VERDE)}
<div style="position:absolute;left:96px;right:96px;top:220px">
 {''.join(f'<div style="padding:34px 0;border-top:3px solid #2A2A2E"><div style="font-size:36px;color:{GRIS_D};text-decoration:line-through">{a}</div><div style="font-size:50px;font-weight:800;margin-top:10px">{b}</div></div>'
          for a, b in [('Nadie mira en diciembre', 'Es cuando más te buscan.'), ('Es culpa del algoritmo', 'Mirá los primeros 3 segundos.'), ('5 posts por día', 'Uno por día, que sirva.')])}</div>
{sig(True, 5, N3)}'''),
 ('crema', f'''<div style="position:absolute;left:96px;top:150px">{mark_svg(NEGRO, 120)}</div>
{H(380, 'Tu Instagram, al día en las fiestas.', 112)}
{P(760, 'Lo pensamos, lo diseñamos y lo publicamos todos los días. Community manager para negocios.', 42, GRIS)}
<div style="position:absolute;left:96px;top:980px"><span class="pill" style="background:{NEGRO};color:{CREMA};font-size:42px;padding:24px 46px"><b style="color:{VERDE}">Consultanos</b> · Trabajemos juntos</span></div>
{P(1120, 'Mandáselo a quien lleva tus redes · Seguinos para más', 32, GRIS)}{sig(False, 6, N3)}''')]

# ---------------- HISTORIAS (1080 × 1920), una por día, cada una con un layout distinto ----------------
dots_s = ''.join(f'<div style="position:absolute;left:{(i % 10)*72}px;top:{(i // 10)*72}px;width:56px;height:56px;border-radius:28px;background:{VERDE if i < 86 else "#2A2A2E"}"></div>' for i in range(100))
ST = {
 'lun-86': ('negro', f'''<div style="position:absolute;left:186px;top:330px;width:712px;height:712px">{dots_s}</div>
   {H(1100, '86 de cada 100 te buscan antes de comprarte.', 92)}{NOTE(GRIS_D, '¿Qué encuentran? En el reel de hoy ↑')}'''),
 'mar-sticker': ('crema', f'''{sticker(290, 380, 500, NEGRO, CREMA, '<div class="d" style="font-size:200px">M</div><div style="font-size:30px;font-weight:700;letter-spacing:.14em">GRACIAS</div>', rot=-6)}
   {H(1020, 'Tu sticker de packaging, en 3 pasos.', 100)}{NOTE(GRIS)}'''),
 'mie-senal': ('negro', f'''<div style="position:absolute;left:96px;right:96px;top:420px">{'<div style="background:' + CREMA + ';color:' + NEGRO + ';border-radius:40px;padding:34px 40px"><div style="font-size:28px;color:' + GRIS + ';font-weight:700">MENSAJES · ahora</div><div style="font-size:50px;font-weight:800;margin-top:8px">“Hola, ¿precio?”</div><div style="font-size:38px;color:#3A3835">Es la consulta número 23 de hoy.</div></div>'}</div>
   {H(860, '¿Te llegan señales y no las ves?', 104)}{NOTE(GRIS_D, 'Todas las señales, en el reel de hoy ↑')}'''),
 'jue-2027': ('crema', f'''<div class="d o" style="position:absolute;left:40px;top:300px;font-size:440px;color:{NEGRO}">2027</div>
   {postit(1, 760, 190, -3, 'Un solo logo en todos lados.', 'Y 4 propósitos más.')}{NOTE(GRIS, 'La lista completa, en el post de hoy ↑')}'''),
 'vie-ticket': ('crema', f'''<div style="position:absolute;left:250px;width:580px;top:330px;background:#FFFFFF;padding:40px 40px 50px">
   <div class="k" style="font-size:26px;color:{GRIS};text-align:center">TICKET · AGUINALDO</div><div class="d" style="font-size:76px;text-align:center;margin:16px 0">¿Gasto o inversión?</div>
   <div style="border-top:4px dashed #D9D3C5;padding-top:20px;font-size:40px;display:flex;justify-content:space-between"><span>TOTAL</span><b>?</b></div></div>
   {H(1000, 'Hoy se cobra el aguinaldo.', 104)}{NOTE(GRIS, 'Los dos tickets, en el reel de hoy ↑')}'''),
 'sab-mito': ('negro', f'''{stamp(300, 420, -10, CREMA, 170)}
   {H(900, '“En diciembre nadie mira Instagram.”', 96)}{NOTE(GRIS_D, '3 mitos y la verdad, en el post de hoy ↑')}'''),
 'dom-40': ('negro', f'''<div class="d o" style="position:absolute;left:96px;top:330px;font-size:330px;color:{CREMA}">40</div>
   <div class="d" style="position:absolute;left:540px;top:460px;font-size:170px;color:{VERDE};white-space:nowrap">→ 12 s</div>
   {H(900, 'Así editamos un reel, paso a paso.', 104)}{NOTE(GRIS_D, 'En el reel de hoy ↑')}'''),
 'sticker-encuesta-google': ('negro', f'''{H(420, '¿Tu negocio aparece en Google cuando te buscan?', 110)}
   {P(940, 'Votá ↓ (sí / no / no sé)', 40, GRIS_D)}
   <div style="position:absolute;left:140px;right:140px;top:1060px;height:300px;border:4px dashed #3A3A3E;border-radius:40px;display:flex;align-items:center;justify-content:center;font-size:30px;color:#4A4A4E">sticker de encuesta</div>'''),
 'sticker-pregunta-2027': ('crema', f'''{H(420, '¿Qué te frena para tener tu <span class="hl">web</span> en 2027?', 100)}
   {P(900, 'Contanos ↓ y te respondemos en historias', 40, GRIS)}
   <div style="position:absolute;left:140px;right:140px;top:1040px;height:280px;border:4px dashed #CFC8B8;border-radius:40px;display:flex;align-items:center;justify-content:center;font-size:30px;color:#B5AE9E">sticker de pregunta</div>'''),
}

if __name__ == '__main__':
    pairs = []
    for name, slides in (('sticker-packaging-3-pasos', C1), ('propositos-2027-marca', C2), ('mitos-instagram-fiestas', C3)):
        for i, (cls, inner) in enumerate(slides, 1):
            h = OUT / f'{name}-{i}.html'; h.write_text(page(inner, cls=cls, extra_css=XX)); pairs.append((h, OUT / f'triweb-{name}-{i:02d}.png'))
    for name, (cls, inner) in ST.items():
        h = OUT / f'h-{name}.html'; h.write_text(story(inner, cls).replace('</style>', XX + '</style>', 1)); pairs.append((h, OUT / f'triweb-historia-{name}.png'))
    render(pairs); print('ok', len(pairs))
