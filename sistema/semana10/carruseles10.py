"""Semana del 21/12: saludo de fiestas antes/después (mié, tarjetas), cambios de Navidad FAQ (sáb, respuestas gigantes), el 2026 de tu negocio en 5 números (dom, formas geométricas + espacios para completar) e historias."""
import sys, pathlib
for p in ('', '/semana5'): sys.path.insert(0, '/home/claude/triweb' + p)
from kit import *
from carruseles5 import sig, X, story, NOTE
OUT = pathlib.Path('/home/claude/triweb/semana10/out/feed'); OUT.mkdir(parents=True, exist_ok=True)
P = lambda top, txt, size=46, color=None, extra='': f'<div style="position:absolute;left:96px;right:96px;top:{top}px;font-size:{size}px;line-height:1.35;{f"color:{color};" if color else ""}{extra}">{txt}</div>'
K = lambda top, txt, color: f'<div class="k" style="position:absolute;left:96px;right:96px;top:{top}px;color:{color}">{txt}</div>'
H = lambda top, txt, size=104, color=None: f'<div class="d" style="position:absolute;left:96px;right:96px;top:{top}px;font-size:{size}px;{f"color:{color};" if color else ""}">{txt}</div>'
XX = X + ' .d{line-height:1.06}.hl{display:inline-block;line-height:1;padding:0 .12em .05em} .o{-webkit-text-fill-color:transparent;color:inherit}'
CTA = lambda top, bg, fg: f'<div style="position:absolute;left:96px;top:{top}px"><span class="pill" style="background:{bg};color:{fg};font-size:42px;padding:24px 46px"><b>Consultanos</b> · Trabajemos juntos</span></div>'
at = lambda l, t, inner, s=1, rot=0: f'<div style="position:absolute;left:{l}px;top:{t}px;transform:rotate({rot}deg) scale({s});transform-origin:0 0">{inner}</div>'

# ---------------- MIÉRCOLES 23/12 · Branding · ANTES / DESPUÉS: tu saludo de fiestas (marca inventada "Lumbre panadería") ----------------
gen = (f'<div style="width:620px;height:620px;background:#CFC8B8;color:#5E594F;position:relative;text-align:center;box-shadow:0 24px 40px rgba(0,0,0,.22)">'
       + ''.join(f'<div style="position:absolute;left:{l}px;top:{t}px;font-size:{s}px;opacity:.6">{c}</div>' for l, t, s, c in [(40, 40, 60, '❄'), (500, 60, 80, '✦'), (70, 440, 80, '✦'), (520, 430, 60, '❄'), (280, 30, 50, '✦'), (300, 520, 44, '❄')])
       + '<div style="position:absolute;left:30px;right:30px;top:170px;font-family:\'DejaVu Serif\',serif;font-style:italic;font-size:84px;line-height:1.1">¡Felices Fiestas!</div>'
       '<div style="position:absolute;left:80px;right:80px;top:390px;font-family:\'DejaVu Serif\',serif;font-style:italic;font-size:24px;line-height:1.4">Les desea a todos sus clientes y amigos un próspero año nuevo</div>'
       '<div style="position:absolute;right:20px;bottom:16px;font-size:15px">tu logo acá</div></div>')
brand = (f'<div style="width:620px;height:620px;background:{NEGRO};color:{CREMA};position:relative;box-shadow:0 24px 40px rgba(0,0,0,.28);overflow:hidden">'
         f'<div style="position:absolute;right:-110px;top:-150px;width:330px;height:330px;border-radius:50%;background:#E0A458"></div>'
         f'<div style="position:absolute;left:46px;top:44px;font-size:40px;font-weight:900;letter-spacing:-.03em">lumbre<span style="color:#E0A458">.</span></div>'
         f'<div class="d" style="position:absolute;left:46px;right:40px;top:200px;font-size:72px">Este año el pan dulce lo amasamos 412 veces.</div>'
         f'<div style="position:absolute;left:46px;right:46px;bottom:44px;font-size:27px;line-height:1.35;font-weight:600;color:#E0A458">Gracias por cada una. El 24 abrimos hasta las 14.</div></div>')
num = lambda n, l, t: f'<div style="position:absolute;left:{l}px;top:{t}px;width:76px;height:76px;border-radius:38px;background:{NEGRO};color:{CREMA};font-size:42px;font-weight:900;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 6px {CREMA}">{n}</div>'
li = lambda n, t, s, dark=False: (f'<div style="display:flex;gap:24px;align-items:flex-start;padding:16px 0"><div style="flex:none;width:56px;height:56px;border-radius:28px;background:{CREMA if dark else NEGRO};color:{NEGRO if dark else CREMA};font-size:32px;font-weight:900;display:flex;align-items:center;justify-content:center">{n}</div>'
                          f'<div style="font-size:38px;line-height:1.25;padding-top:4px"><b>{t}</b> <span style="color:{GRIS_D if dark else GRIS}">{s}</span></div></div>')
N1 = 6
def copia(t, l, txt):
    return (f'<div style="background:#FFFFFF;border-radius:26px;padding:32px 38px;margin-bottom:26px"><div class="k" style="font-size:24px;color:{VERDE_TXT}">{l}</div>'
            f'<div style="font-size:40px;font-weight:700;line-height:1.28;margin-top:10px">{txt}</div></div>')
C1 = [('crema', f'''{at(120, 130, gen, .8, -7)}{at(440, 250, brand, .8, 5)}
{H(850, 'Tu saludo de fiestas, ¿se nota que es <span class="hl">tuyo</span>?', 102)}{sig(False, 1, N1)}'''),
 ('crema', f'''{K(110, 'ANTES', GRIS)}{H(150, 'El que mandan todos.', 84)}{at(230, 290, gen)}{num(1, 190, 430)}{num(2, 190, 650)}{num(3, 866, 850)}
<div style="position:absolute;left:96px;right:96px;top:940px">{li(1, 'Plantilla.', 'La misma que usa otro negocio.')}{li(2, 'Frase de sobre.', 'Podría firmarla cualquiera.')}{li(3, 'El logo, escondido.', '¿Quién saluda?')}</div>{sig(False, 2, N1)}'''),
 ('crema', f'''{K(110, 'DESPUÉS', VERDE_TXT)}{H(150, 'El que solo mandás vos.', 84)}{at(230, 290, brand)}{num(1, 800, 330)}{num(2, 190, 560)}{num(3, 190, 800)}
<div style="position:absolute;left:96px;right:96px;top:940px">{li(1, 'Tus colores y tu logo.', 'Te reconocen.')}{li(2, 'Algo real de tu año.', 'Un número.')}{li(3, 'Un dato que sirve.', 'Tus horarios.')}</div>
<div style="position:absolute;right:96px;bottom:34px;font-size:22px;color:{GRIS}">Marca y número inventados para el ejemplo.</div>{sig(False, 3, N1)}'''),
 ('negro', f'''{K(130, 'LA RECETA', VERDE)}
<div class="d" style="position:absolute;left:96px;right:96px;top:220px;font-size:118px;line-height:1.12">Tu color<br>+ algo que pasó<br>+ un dato útil<br><span style="color:{GRIS_D}">= tu saludo.</span></div>
{P(860, 'Una sola imagen. La misma en el feed, en la historia y en el estado de WhatsApp.', 44, GRIS_D)}
{P(1060, 'Si no sabés qué contar: ¿cuál fue el pedido más raro del año?', 44)}{sig(True, 4, N1)}'''),
 ('crema', f'''{K(120, 'PARA COPIAR Y COMPLETAR', VERDE_TXT)}{H(170, '3 textos para hoy.', 92)}
<div style="position:absolute;left:96px;right:96px;top:310px">
{copia(0, 'CON NÚMERO', 'Este año hicimos ____ [pedidos / cortes / tortas]. Gracias por cada uno. Felices fiestas.')}
{copia(0, 'CON ANÉCDOTA', 'En 2026 nos pidieron ____ y lo hicimos. En 2027, ¿qué nos vas a pedir?')}
{copia(0, 'CON DATO ÚTIL', 'El 24 y el 31 abrimos hasta las ____. Volvemos el ____. Felices fiestas y gracias por elegirnos.')}</div>
{sig(False, 5, N1)}'''),
 ('negro', f'''<div style="position:absolute;left:96px;top:150px">{mark_svg(CREMA, 120)}</div>
{H(370, 'Si no tenés tus colores definidos, empezá por ahí.', 104)}
{P(800, 'Logo, paleta, tipografía y piezas listas para todo el año. Branding para negocios.', 42, GRIS_D)}
{CTA(980, VERDE, NEGRO)}{P(1120, 'Guardalo para hoy a la tarde · Seguinos para más', 32, GRIS_D)}{sig(True, 6, N1)}''')]

# ---------------- SÁBADO 26/12 · Web · PREGUNTA FRECUENTE: cambios de Navidad (Ley 24.240 y Disp. 954/2025) ----------------
def faq(i, n, q, big, txt, src, dark, extra='', bs=230):
    c, m = (CREMA, GRIS_D) if dark else (NEGRO, GRIS)
    return ('negro' if dark else 'crema', f'''<div style="position:absolute;left:96px;right:96px;top:110px;font-size:46px;font-weight:600;line-height:1.25;color:{m}">{q}</div>
<div class="d" style="position:absolute;left:88px;right:40px;top:270px;font-size:{bs}px;line-height:.95;letter-spacing:-.05em">{big}</div>
{P(640, txt, 46)}{extra}<div style="position:absolute;left:96px;right:96px;top:1190px;font-size:26px;color:{m}">{src}</div>{sig(dark, i, n)}''')
browser = (f'<div style="position:absolute;left:96px;right:96px;top:900px;height:230px;background:#FFFFFF;border-radius:24px;overflow:hidden;color:{NEGRO}"><div style="height:58px;background:#E4DFD2;display:flex;align-items:center;gap:10px;padding:0 22px">'
           + ''.join(f'<div style="width:16px;height:16px;border-radius:8px;background:#B5AE9E"></div>' for _ in range(3)) + '<div style="margin-left:14px;background:#FFF;border-radius:14px;padding:5px 20px;font-size:22px;color:#6F6A60">tutienda.com.ar</div></div>'
           f'<div style="display:flex;align-items:center;justify-content:space-between;padding:46px 34px"><b style="font-size:34px">Tu tienda</b><div style="background:{VERDE};font-size:32px;font-weight:800;border-radius:14px;padding:20px 30px">Botón de arrepentimiento</div></div></div>')
N2 = 7
C2 = [('verdebg', f'''<div style="position:absolute;left:96px;top:130px;background:{NEGRO};color:{CREMA};border-radius:44px 44px 44px 10px;padding:36px 46px;font-size:50px;font-weight:600;line-height:1.3">Hola! Me regalaron esto<br>y no me quedó 😅</div>
<div class="d" style="position:absolute;left:96px;right:60px;top:440px;font-size:196px;line-height:.95;letter-spacing:-.05em">¿Se puede cambiar?</div>
<div style="position:absolute;left:96px;right:96px;top:1060px;font-size:42px;font-weight:600;line-height:1.35">Qué contestar si tenés un negocio: local y web no son lo mismo →</div>
<div style="position:absolute;left:96px;bottom:66px;display:flex;align-items:center;gap:12px">{mark_svg(NEGRO, 44, seed=CREMA)}<span style="font-size:26px;font-weight:600">@triweb_73</span></div><div class="num" style="right:96px;bottom:74px">1/7</div>'''),
 faq(2, N2, 'Lo compraron en tu local y no gustó o no quedó.', 'Depende.', 'La ley no te obliga a cambiar por talle o gusto. Pero si anunciaste una política de cambios, la tenés que cumplir.<br><br><b>Escribila:</b> cuántos días, con ticket o sin, y qué no tiene cambio.', 'Ley 24.240 de Defensa del Consumidor, arts. 7 y 8.', False, bs=220),
 faq(3, N2, 'Lo compraron en tu web.', '10 días.', 'Corridos desde la entrega, para que quien compró se arrepienta sin dar explicaciones. El costo de devolverlo va por tu cuenta.<br><br><b>No corre</b> para perecederos, personalizados o productos ya usados.', 'Ley 24.240, art. 34 · Disp. 954/2025, art. 3 · CCyC, art. 1116.', True, bs=250),
 faq(4, N2, '¿Y qué tiene que tener tu web?', '1 botón.', 'A la vista apenas entran, sin pedir registro. Cuando alguien lo usa, tenés 24 horas para mandarle un código.', 'Disposición 954/2025, arts. 1 y 5.', False, browser, bs=250),
 faq(5, N2, '¿Y si vino fallado?', '6 meses.', 'De garantía legal si es nuevo. 3 meses si es usado. Vale para el local y para la web, y también para quien recibió el regalo.', 'Ley 24.240, art. 11.', True, bs=240),
 ('crema', f'''{K(120, 'COPIALO EN TU WEB Y EN TUS DESTACADAS', VERDE_TXT)}{H(180, 'Tu política de cambios en 4 líneas.', 88)}
<div style="position:absolute;left:96px;right:96px;top:420px;background:#FFFFFF;border-radius:30px;padding:46px 48px;font-size:42px;line-height:1.4">
<div>· Cambios hasta el <b>____</b>, con ticket o etiqueta.</div><div style="margin-top:24px">· En el local, de <b>____</b> a <b>____</b>.</div><div style="margin-top:24px">· Compras online: 10 días corridos para arrepentirte, desde este botón: <b>[link]</b>.</div><div style="margin-top:24px">· No tienen cambio: <b>____</b>.</div></div>
{P(1060, 'Escrita y a la vista, te ahorra la misma charla muchas veces.', 40, GRIS)}<div style="position:absolute;left:96px;top:1190px;font-size:26px;color:{GRIS}">Información general, no es asesoramiento legal.</div>{sig(False, 6, N2)}'''),
 ('negro', f'''<div style="position:absolute;left:96px;top:150px">{mark_svg(CREMA, 120)}</div>
{H(370, '¿Tu web tiene el botón?', 130)}
{P(740, 'Entrá desde el celu y fijate. Si no está, o no sabés, mandanos el link y te asesoramos gratis. Planes en triweb.com.ar (link en la bio).', 42, GRIS_D)}
{CTA(1000, CREMA, NEGRO)}{P(1130, 'Mandáselo a alguien que vende online · Seguinos para más', 32, GRIS_D)}{sig(True, 7, N2)}''')]

# ---------------- DOMINGO 27/12 · Community manager · CHECKLIST GUARDABLE: el 2026 de tu negocio en 5 números (para completar) ----------------
def arcs(cx, cy, r, n, c1, c2, w=1080, h=1350):
    return f'<svg style="position:absolute;inset:0" width="{w}" height="{h}">' + ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r*(n-i)/n:.0f}" fill="{c1 if i % 2 == 0 else c2}"/>' for i in range(n)) + '</svg>'
def stripes(x, y, w, h, n, c, skew=0):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:skewX({skew}deg);background:repeating-linear-gradient(90deg,{c} 0 {w/n/2}px,transparent {w/n/2}px {w/n}px)"></div>'
def checks(c): return ''.join(f'<div style="position:absolute;left:{(i % 8)*135}px;top:{(i//8)*135}px;width:135px;height:135px;background:{c}"></div>' for i in range(24) if (i + i//8) % 2 == 0)
def stairs(c): return ''.join(f'<div style="position:absolute;left:{i*180}px;top:{400-(i+1)*66}px;width:180px;height:{(i+1)*66}px;background:{c};opacity:{1 if i % 2 else .55}"></div>' for i in range(6))
tri = lambda c: ''.join(f'<div style="position:absolute;left:{i*216}px;top:{0 if i % 2 else 184}px;width:216px;height:216px;background:{c};clip-path:polygon(50% 0,100% 100%,0 100%)"></div>' for i in range(5))
def wr(i, n, dark, art, q, where, todo):
    c, m, b = (CREMA, GRIS_D, '#3A3A3E') if dark else (NEGRO, GRIS, NEGRO)
    return ('negro' if dark else 'crema', f'''<div style="position:absolute;left:0;top:0;width:1080px;height:400px;overflow:hidden">{art}</div>
{H(450, q, 88)}<div style="position:absolute;left:96px;right:96px;top:680px;height:130px;border:5px dashed {b};border-radius:24px;display:flex;align-items:center;padding:0 36px;font-size:36px;color:{m}">Completalo acá</div>
<div style="position:absolute;left:96px;right:96px;top:860px;font-size:40px;line-height:1.35"><b>Dónde mirar:</b> <span style="color:{m}">{where}</span></div>
<div style="position:absolute;left:96px;right:96px;top:1020px;font-size:40px;line-height:1.35"><b>Qué hacer en enero:</b> <span style="color:{m}">{todo}</span></div>{sig(dark, i, n)}''')
N3 = 8
Q = [('Tu publicación más vista', 'Panel profesional de Instagram, ordenada por visualizaciones.', 'Repetí ese tema con otro formato. Ya sabés que interesa.'),
     ('La pregunta que más te hicieron', 'tus chats de WhatsApp e Instagram. Buscá “precio”, “hacen”, “tienen”.', 'Respondela en tu web, en destacadas y en un reel.'),
     ('Tu mes más fuerte', 'tu caja, tu posnet o tus facturas.', 'Agendá la campaña del año que viene un mes antes de esa fecha.'),
     ('De dónde vino la mayoría', 'preguntá “¿cómo nos conociste?” a tus últimos 10 clientes.', 'Ponele más horas a ese canal. Y arreglá el que no trajo a nadie.'),
     ('Cuántos clientes volvieron', 'tu lista de pedidos: nombres que se repiten.', 'Escribiles primero a ellos. Ya confían en vos.')]
arts = [arcs(540, 400, 520, 8, CREMA, NEGRO, 1080, 400), checks(NEGRO), stairs(CREMA), tri(NEGRO), stripes(-60, 0, 1240, 400, 12, CREMA, -18)]
C3 = [('negro', f'''{arcs(1080, 0, 760, 9, CREMA, NEGRO)}
{K(720, '2026 · RESUMEN DEL AÑO', VERDE)}{H(770, 'El año de tu negocio, en <span class="hl">5 datos</span>.', 108)}{P(1130, 'Completalos hoy en 15 minutos →', 42, GRIS_D)}{sig(True, 1, N3)}''')]
C3 += [wr(k+2, N3, k % 2 == 0, arts[k], f'{k+1}. {q}', w[0].upper()+w[1:], t) for k, (q, w, t) in enumerate(Q)]
C3 += [('crema', f'''<div style="position:absolute;left:60px;right:60px;top:80px;bottom:150px;background:{NEGRO};color:{CREMA};border-radius:44px;overflow:hidden">{arcs(960, 0, 330, 5, CREMA, NEGRO, 960, 400)}
<div class="d" style="position:absolute;left:56px;top:70px;font-size:100px">Nuestro<br>2026</div>
<div style="position:absolute;left:56px;right:56px;top:370px">{''.join(f'<div style="padding:24px 0;border-top:3px solid #3A3A3E"><div style="font-size:30px;font-weight:700;color:{GRIS_D}">{q}</div><div style="height:52px"></div></div>' for q, *_ in Q)}</div>
<div style="position:absolute;left:56px;bottom:30px;font-size:28px;color:{GRIS_D}">Captura, completá y subilo a tu historia. Etiquetanos: @triweb_73</div></div>{sig(False, 7, N3)}'''),
 ('negro', f'''{stripes(-60, 1000, 1240, 60, 24, '#2A2A2E', -18)}<div style="position:absolute;left:96px;top:150px">{mark_svg(CREMA, 120)}</div>
{H(370, 'En 2027, que alguien los mire todos los meses.', 108)}
{P(770, 'Publicamos, respondemos y medimos. Community manager para negocios.', 42, GRIS_D)}
{CTA(1100, VERDE, NEGRO)}<div style="position:absolute;left:96px;top:920px;font-size:32px;color:{GRIS_D}">Guardalo para hoy · Seguinos para más</div>{sig(True, 8, N3)}''')]

# ---------------- HISTORIAS ----------------
fl = lambda t, v: f'<div style="display:flex;gap:18px;margin-bottom:18px"><div style="width:320px;background:#232326;border-radius:18px;font-size:60px;font-weight:800;padding:30px;text-align:center">{t}</div><div style="flex:1;background:#232326;border-radius:18px;font-size:70px;font-weight:800;padding:24px;text-align:center">{v}</div></div>'
ST = {
 'lun-horario': ('negro', f'''<div style="position:absolute;left:96px;right:96px;top:360px">{fl('JUE 24', '?')}{fl('VIE 25', '?')}{fl('JUE 31', '?')}</div>{H(880, '¿Ya le avisaste a Google si abrís?', 110)}{NOTE(GRIS_D, 'Cómo se carga, en el reel de hoy ↑')}'''),
 'mar-precio': ('crema', f'''{H(380, '“¿Precio?”', 190)}{H(620, '“¿Precio?”', 150, '#A8A29A')}{H(810, '“¿Precio?”', 110, '#C9C2B2')}{H(1080, '¿Y si ya estuviera en tu web?', 92)}{NOTE(GRIS, 'Es hora de dormir mejor.')}'''),
 'mie-saludo': ('crema', f'''{at(90, 330, gen, .85, -6)}{at(430, 620, brand, .85, 4)}{H(1200, '¿Cuál se nota que es tuyo?', 88)}{NOTE(GRIS, '3 textos para copiar, en el post de hoy ↑')}'''),
 'jue-fiestas': ('negro', f'''<div style="position:absolute;left:290px;top:380px">{mark_svg(CREMA, 500)}</div><div class="d" style="position:absolute;left:96px;right:96px;top:1000px;font-size:150px;text-align:center">Felices fiestas.</div>{NOTE(GRIS_D, '<div style="text-align:center">Gracias por leernos este año.</div>')}'''),
 'vie-celular': ('crema', f'''<div style="position:absolute;left:340px;top:310px;width:400px;height:640px;border-radius:60px;background:{NEGRO};padding:16px"><div style="height:100%;border-radius:46px;background:#FFF;padding:110px 30px;font-size:9px;color:#777;line-height:1.5">{'Somos una empresa con amplia trayectoria. ' * 12}</div></div>{H(1010, '¿Tu web se lee en el celu sin hacer zoom?', 100)}{NOTE(GRIS, '3 errores, en el reel de hoy ↑')}'''),
 'sab-cambio': ('verdebg', f'''<div class="d" style="position:absolute;left:96px;right:60px;top:400px;font-size:210px;line-height:.95">¿Tiene cambio?</div><div style="position:absolute;left:96px;right:96px;top:960px;font-size:56px;font-weight:700;line-height:1.3">En el local, depende.<br>En tu web, 10 días.</div>{NOTE(NEGRO, 'Todo explicado, en el post de hoy ↑')}'''),
 'dom-resumen': ('negro', f'''{arcs(1080, 200, 700, 8, CREMA, NEGRO, 1080, 1920)}{H(1000, 'El año de tu negocio, en 5 datos.', 120)}{NOTE(GRIS_D, 'Plantilla para completar, en el post ↑')}'''),
 'sticker-encuesta-24': ('negro', f'''{H(420, 'El 24, ¿tu negocio abre?', 130)}{P(860, 'Votá ↓ (todo el día / hasta el mediodía / cerrado)', 40, GRIS_D)}<div style="position:absolute;left:140px;right:140px;top:1040px;height:300px;border:4px dashed #3A3A3E;border-radius:40px;display:flex;align-items:center;justify-content:center;font-size:30px;color:#6F6A60">sticker de encuesta</div>'''),
 'sticker-pregunta-pedido-raro': ('crema', f'''{H(420, '¿Cuál fue el pedido más <span class="hl">raro</span> que te hicieron en 2026?', 104)}{P(900, 'Contanos ↓', 40, GRIS)}<div style="position:absolute;left:140px;right:140px;top:1040px;height:280px;border:4px dashed #CFC8B8;border-radius:40px;display:flex;align-items:center;justify-content:center;font-size:30px;color:#8A8477">sticker de pregunta</div>'''),
}
if __name__ == '__main__':
    pairs = []
    for name, sl in (('saludo-de-fiestas', C1), ('cambios-de-navidad', C2), ('resumen-2026', C3)):
        for i, (cls, inner) in enumerate(sl, 1):
            h = OUT / f'{name}-{i}.html'; h.write_text(page(inner, cls=cls, extra_css=XX)); pairs.append((h, OUT / f'triweb-{name}-{i:02d}.png'))
    for name, (cls, inner) in ST.items():
        h = OUT / f'h-{name}.html'; t = story(inner, cls).replace('</style>', XX + '</style>', 1)
        if cls == 'verdebg': t = t.replace(f'fill="{VERDE}"', f'fill="{CREMA}"').replace(f'color:{GRIS}">@', f'color:{NEGRO}">@')
        h.write_text(t); pairs.append((h, OUT / f'triweb-historia-{name}.png'))
    render(pairs); print('ok', len(pairs))
