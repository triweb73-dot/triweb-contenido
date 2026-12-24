"""Semana del 28/12: checklist "Tu web, lista para 2027" (mar 29/12, ventanas de navegador con aro marcando el problema + barra de progreso),
dato útil "Instagram y la IA sin etiqueta" (vie 1/1, diagrama de flujo + dos columnas), proyecto Sura "Anatomía de una marca" (sáb 2/1, imágenes reales
con cotas de plano) e historias. Esquemas de láminas nuevos. Nudo nuevo vía kit.mark_svg."""
import sys, pathlib
for p in ('', '/semana5'): sys.path.insert(0, '/home/claude/triweb' + p)
from kit import *
from carruseles5 import sig, X, story, NOTE
OUT = pathlib.Path('/home/claude/triweb/semana11/out/feed'); OUT.mkdir(parents=True, exist_ok=True)
SURA = pathlib.Path('/home/claude/triweb/sura/src')
img = lambda n: (SURA / n).resolve().as_uri()
P = lambda top, txt, size=46, color=None, extra='': f'<div style="position:absolute;left:96px;right:96px;top:{top}px;font-size:{size}px;line-height:1.35;{f"color:{color};" if color else ""}{extra}">{txt}</div>'
K = lambda top, txt, color: f'<div class="k" style="position:absolute;left:96px;right:96px;top:{top}px;color:{color}">{txt}</div>'
H = lambda top, txt, size=104, color=None: f'<div class="d" style="position:absolute;left:96px;right:96px;top:{top}px;font-size:{size}px;{f"color:{color};" if color else ""}">{txt}</div>'
XX = X + ' .d{line-height:1.06}.hl{display:inline-block;line-height:1;padding:0 .12em .05em} .o{-webkit-text-fill-color:transparent;color:inherit}'
CTA = lambda top, bg, fg: f'<div style="position:absolute;left:96px;top:{top}px"><span class="pill" style="background:{bg};color:{fg};font-size:42px;padding:24px 46px"><b>Consultanos</b> · Trabajemos juntos</span></div>'

# ---------------- MARTES 29/12 · Web · CHECKLIST GUARDABLE: tu web, lista para 2027 ----------------
def browser(inner, h=520, url='tunegocio.com.ar'):
    return (f'<div style="position:absolute;left:96px;right:96px;top:250px;height:{h}px;background:#FFFFFF;border-radius:26px;overflow:hidden;box-shadow:0 22px 44px rgba(0,0,0,.12);color:{NEGRO}">'
            f'<div style="height:70px;background:#E4DFD2;display:flex;align-items:center;gap:12px;padding:0 26px">' + ''.join('<div style="width:18px;height:18px;border-radius:9px;background:#A8A29A"></div>' for _ in range(3)) +
            f'<div style="margin-left:20px;flex:1;height:40px;border-radius:20px;background:#FFFFFF;font-size:22px;color:{GRIS};display:flex;align-items:center;padding-left:24px">{url}</div></div>'
            f'<div style="position:relative;height:{h-70}px">{inner}</div></div>')
ring = lambda l, t, w, h: f'<div style="position:absolute;left:{l}px;top:{t}px;width:{w}px;height:{h}px;border:8px solid {VERDE};border-radius:{h}px"></div>'
def prog(i, n=6, dark=False):
    return ('<div style="position:absolute;left:96px;right:96px;top:150px;display:flex;gap:12px">' +
            ''.join(f'<div style="flex:1;height:12px;border-radius:6px;background:{(CREMA if dark else NEGRO) if k < i else ("#3A3A3E" if dark else "#D9D3C5")}"></div>' for k in range(n)) + '</div>')
bars = lambda ws, c='#E4DFD2': ''.join(f'<div style="height:16px;width:{w}%;background:{c};border-radius:8px;margin-top:16px"></div>' for w in ws)
M = {
 'pie': f'<div style="padding:40px 50px">{bars((90, 70, 80))}</div><div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:{NEGRO};color:#A8A29A;font-size:30px;display:flex;align-items:center;justify-content:space-between;padding:0 50px"><span>© 2025 Mi Negocio</span><span>Términos · Contacto</span></div>{ring(30, 300, 340, 110)}',
 'wpp': f'<div style="padding:40px 50px"><div class="d" style="font-size:58px">Tortas por encargo</div>{bars((70, 50))}<div style="margin-top:44px;display:inline-block;background:#E4DFD2;border-radius:24px;padding:26px 50px;font-size:36px;font-weight:800">Escribinos por WhatsApp</div></div>{ring(24, 222, 560, 140)}',
 'horario': f'<div style="padding:40px 50px;font-size:34px;line-height:1.9"><b>Horarios</b><br>Lunes a viernes · 9 a 19<br>Sábados · 9 a 13<br><span style="color:{GRIS}">Enero: ¿?</span></div>{ring(24, 214, 330, 100)}',
 'promo': f'<div style="padding:40px 50px">{bars((80, 60))}</div><div style="position:absolute;left:50px;right:50px;top:150px;height:200px;background:{NEGRO};color:{CREMA};border-radius:18px;display:flex;align-items:center;justify-content:center;font-family:Inter Display;font-weight:800;font-size:64px">BLACK FRIDAY −30 %</div>{ring(26, 130, 784, 240)}',
 'form': f'<div style="padding:34px 50px;font-size:30px"><b>Contacto</b>' + ''.join(f'<div style="height:64px;border:3px solid #D9D3C5;border-radius:12px;margin-top:16px;padding-left:20px;display:flex;align-items:center;color:#A8A29A">{x}</div>' for x in ('Nombre', 'Email', 'Mensaje')) + f'<div style="margin-top:18px;display:inline-block;background:{NEGRO};color:{CREMA};border-radius:12px;padding:14px 36px;font-weight:800">Enviar</div></div>{ring(30, 330, 240, 100)}',
 'datos': f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;flex-direction:column;gap:26px"><div style="width:90px;height:90px;border-radius:45px;border:10px solid #D9D3C5;border-top-color:{NEGRO}"></div><div style="font-size:32px;color:{GRIS}">Cargando…</div><div style="font-size:26px;color:#A8A29A;font-weight:700">4G · 2 rayitas</div></div>',
}
CH = [('pie', 'Actualizá el año del pie de página.', 'Un “© 2025” le dice al cliente que nadie mira esa web.'),
      ('wpp', 'Tocá tu propio botón de WhatsApp.', '¿Abre el chat con el número de hoy? Probalo desde el celular.'),
      ('horario', 'Cargá los horarios de enero.', 'Vacaciones, horario de verano, feriados. Los mismos que en tu ficha de Google.'),
      ('promo', 'Sacá las promos vencidas.', 'Un cartel de Black Friday en enero hace dudar de todo lo demás.'),
      ('form', 'Mandate un mensaje de prueba.', 'Si no te llega a vos, tampoco te llega el del cliente.'),
      ('datos', 'Abrila en el celu, sin wifi.', 'Con datos móviles, como la mira tu cliente. Si tarda, se va antes de verla.')]
N1 = 8
C1 = [('negro', f'''{K(250, 'CHECKLIST PARA EL 2 DE ENERO', GRIS_D)}
<div class="d o" style="position:absolute;left:96px;top:330px;font-size:250px;color:{CREMA};-webkit-text-stroke:5px {CREMA}">© 2025</div>
<div style="position:absolute;left:80px;top:470px;width:900px;height:14px;background:{VERDE};transform:rotate(-6deg)"></div>
{H(640, '¿Tu web todavía vive en el año pasado?', 108)}
{P(1010, '6 chequeos de 10 minutos para arrancar 2027. Guardalo.', 44, GRIS_D)}{sig(True, 1, N1)}''')]
for i, (k, t, s) in enumerate(CH, 1):
    C1.append(('crema', f'''{prog(i)}{browser(M[k])}
<div class="d" style="position:absolute;left:96px;top:800px;font-size:130px;color:{VERDE_TXT}">{i:02d}</div>
{H(950, t, 66)}{P(1040 if len(t) < 30 else 1110, s, 36, GRIS)}{sig(False, i + 1, N1)}'''))
C1.append(('negro', f'''{prog(6, dark=True)}{H(250, 'Tu web, lista para 2027:', 92)}
<div style="position:absolute;left:96px;right:96px;top:470px">''' + ''.join(f'<div style="display:flex;gap:28px;align-items:center;padding:17px 0;border-bottom:2px solid #2A2A2E"><div style="flex:none;width:52px;height:52px;border:5px solid {CREMA};border-radius:10px"></div><div style="font-size:38px;font-weight:600">{t}</div></div>' for _, t, _s in CH) +
 f'''</div>{P(1040, '¿Falló alguno? Mandanos el link y te decimos cómo arreglarlo. Planes en triweb.com.ar', 34, GRIS_D)}{CTA(1150, CREMA, NEGRO)}{sig(True, 8, N1)}'''))

# ---------------- VIERNES 1/1 · Community manager · DATO ÚTIL: Instagram y el contenido hecho con IA sin etiqueta ----------------
box = lambda l, t, w, txt, bg, fg, fs=40: f'<div style="position:absolute;left:{l}px;top:{t}px;width:{w}px;background:{bg};color:{fg};border-radius:22px;padding:30px 34px;font-size:{fs}px;font-weight:700;line-height:1.25">{txt}</div>'
arrow = lambda l, t, h=70, c=NEGRO: f'<div style="position:absolute;left:{l}px;top:{t}px;width:8px;height:{h}px;background:{c}"></div><div style="position:absolute;left:{l-18}px;top:{t+h-6}px;width:0;height:0;border-left:22px solid transparent;border-right:22px solid transparent;border-top:28px solid {c}"></div>'
N2 = 5
FUENTE = 'Fuente: anuncio de Instagram del 2/12/2026 (TechCrunch).'
C2 = [('crema', f'''{K(250, 'CAMBIO DE INSTAGRAM · 2/12/2026', VERDE_TXT)}
{H(310, '¿Usás IA para tus fotos? Leé esto <span class="hl">antes</span> de publicar.', 100)}
<div style="position:absolute;left:250px;top:720px;width:580px;background:#FFFFFF;border-radius:26px;padding:22px;box-shadow:0 22px 44px rgba(0,0,0,.14);transform:rotate(-3deg)">
 <div style="display:flex;align-items:center;gap:14px;font-size:24px;font-weight:700"><div style="width:44px;height:44px;border-radius:22px;background:#D9D3C5"></div>tunegocio<span style="margin-left:auto;background:{NEGRO};color:{CREMA};border-radius:10px;padding:6px 14px;font-size:20px">Info de IA</span></div>
 <div style="height:300px;margin-top:18px;border-radius:14px;background:linear-gradient(150deg,#E4DFD2,#A8A29A)"></div></div>
{P(1150, 'Puede costarte alcance. En 5 láminas.', 40, GRIS)}{sig(False, 1, N2)}'''),
 ('crema', f'''{K(170, 'QUÉ CAMBIÓ', VERDE_TXT)}
{box(96, 240, 888, 'Una foto o un video hecho con IA que <u>parece real</u>…', '#FFFFFF', NEGRO, 46)}{arrow(536, 420)}
{box(96, 530, 888, '…publicado sin la etiqueta de IA…', '#FFFFFF', NEGRO, 46)}{arrow(536, 650)}
{box(96, 760, 888, 'deja de mostrarse a gente que no te sigue.', NEGRO, CREMA, 52)}
{P(1010, 'Y si una cuenta lo repite, <b>todo el perfil</b> puede dejar de aparecer en recomendaciones.', 38, GRIS)}{sig(False, 2, N2)}'''),
 ('crema', f'''{K(170, 'A QUÉ APLICA', VERDE_TXT)}{H(230, '¿Mi publicación entra?', 84)}
<div style="position:absolute;left:96px;width:430px;top:420px;height:700px;background:{NEGRO};color:{CREMA};border-radius:26px;padding:40px 36px">
 <div class="d" style="font-size:54px">Sí entra</div><div style="font-size:34px;line-height:1.4;margin-top:24px;color:{GRIS_D}">· Foto de producto hecha con IA que parece de verdad.<br><br>· Un local, un plato o una persona “fotografiados” con IA.<br><br>· Video realista generado.</div></div>
<div style="position:absolute;left:554px;width:430px;top:420px;height:700px;background:#FFFFFF;border-radius:26px;padding:40px 36px">
 <div class="d" style="font-size:54px">No entra</div><div style="font-size:34px;line-height:1.4;margin-top:24px;color:{GRIS}">· Ilustraciones y caricaturas.<br><br>· Arte digital claramente estilizado.<br><br>· Retoques menores con IA.</div></div>{sig(False, 3, N2)}'''),
 ('negro', f'''{K(170, 'QUÉ HACER', GRIS_D)}{H(230, 'Tres hábitos para 2027.', 92)}
<div style="position:absolute;left:96px;right:96px;top:450px">''' + ''.join(f'<div style="display:flex;gap:34px;align-items:flex-start;margin-bottom:56px"><div class="d o" style="flex:none;width:120px;font-size:130px;line-height:.85;-webkit-text-stroke:4px {CREMA}">{n}</div><div><div style="font-size:46px;font-weight:800;line-height:1.2">{t}</div><div style="font-size:34px;color:{GRIS_D};margin-top:10px;line-height:1.35">{s}</div></div></div>'
 for n, t, s in [(1, 'Si parece real, etiquetalo.', 'Activá la etiqueta de IA al publicar.'), (2, 'Si Instagram te avisa, no lo ignores.', 'Agregá la etiqueta o pedí una revisión.'), (3, 'Mostrá lo real.', 'Tu producto, tu local, tus manos. Es lo que más confianza da.')]) + f'''</div>{sig(True, 4, N2)}'''),
 ('crema', f'''<div style="position:absolute;left:96px;top:250px">{mark_svg(NEGRO, 170)}</div>
{H(500, 'Que tu Instagram crezca <span class="hl">sin sustos</span>.', 104)}
{P(800, 'Community manager para negocios: publicamos, respondemos y medimos. Guardá este post y mandáselo a quien te maneja las redes.', 38, GRIS)}
{CTA(1030, NEGRO, CREMA)}{P(1150, FUENTE + ' Seguinos para más.', 26, GRIS)}{sig(False, 5, N2)}''')]

# ---------------- SÁBADO 2/1 · Branding · PROYECTO REAL: anatomía de la marca Sura Arquitectura (cotas de plano sobre imágenes reales) ----------------
grid_bg = 'background-image:linear-gradient(#E4DFD2 2px,transparent 2px),linear-gradient(90deg,#E4DFD2 2px,transparent 2px);background-size:54px 54px'
def cota(x1, y1, x2, y2, lx, ly, txt, c=NEGRO, w=330):
    return (f'<svg style="position:absolute;left:0;top:0" width="1080" height="1350"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="3"/>'
            f'<circle cx="{x1}" cy="{y1}" r="10" fill="{VERDE}"/></svg>'
            f'<div style="position:absolute;left:{lx}px;top:{ly}px;width:{w}px;font-size:30px;font-weight:700;line-height:1.25;color:{c}">{txt}</div>')
pic = lambda n, l, t, w, h, pos='center', extra='': f'<div style="position:absolute;left:{l}px;top:{t}px;width:{w}px;height:{h}px;background:url({img(n)}) {pos}/cover;border-radius:18px;{extra}"></div>'
PAL = [('#3C4A1E', 'Oliva'), ('#323232', 'Grafito'), ('#804D1A', 'Cobre'), ('#959B84', 'Salvia')]
N3 = 7
C3 = [('negro', f'''{K(170, 'PROYECTO DE BRANDING · SURA ARQUITECTURA', GRIS_D)}
{pic('logo-negro.png', 96, 240, 888, 628)}
{H(910, 'Anatomía de una marca.', 112)}{P(1160, 'Qué hay adentro de un logo que funciona.', 42, GRIS_D)}{sig(True, 1, N3)}'''),
 ('crema', f'''<div style="position:absolute;inset:0;{grid_bg}"></div>{K(170, '01 · EL PUNTO DE PARTIDA', VERDE_TXT)}{H(230, 'Empezó con 4 palabras.', 92)}
{pic('moodboard.png', 96, 470, 888, 527)}
<div style="position:absolute;left:96px;right:96px;top:1040px;display:flex;gap:14px;flex-wrap:wrap">''' + ''.join(f'<span class="pill" style="background:{NEGRO};color:{CREMA};font-size:32px">{w}</span>' for w in ('Moderno', 'Orgánico', 'Profesional', 'Meticuloso')) + f'''</div>{sig(False, 2, N3)}'''),
 ('crema', f'''<div style="position:absolute;inset:0;{grid_bg}"></div>{K(170, '02 · CÓMO SE LEE EL LOGO', VERDE_TXT)}
{pic('logo-verde.png', 96, 240, 620, 438, 'center', 'border-radius:18px')}
{cota(420, 360, 760, 330, 770, 280, 'Un pájaro de línea fina: lo orgánico.', NEGRO, 220)}
{cota(330, 520, 760, 520, 770, 480, 'Una viga reticulada: la obra.', NEGRO, 220)}
{cota(400, 610, 760, 690, 770, 660, 'Letras con serifa: lo profesional.', NEGRO, 220)}
{H(830, 'Cada parte responde a una palabra.', 80)}{P(1050, 'Un logo no es un dibujo lindo: es una idea que se entiende sin explicarla.', 38, GRIS)}{sig(False, 3, N3)}'''),
 ('negro', f'''{K(170, '03 · LOS COLORES', GRIS_D)}{H(230, 'Cuatro colores, sacados del moodboard.', 88)}
<div style="position:absolute;left:96px;right:96px;top:520px;display:flex;gap:18px">''' + ''.join(f'<div style="flex:1"><div style="height:420px;border-radius:200px 200px 20px 20px;background:{c}"></div><div style="font-size:32px;font-weight:700;margin-top:20px">{n}</div><div style="font-size:24px;color:{GRIS_D};margin-top:4px">{c}</div></div>' for c, n in PAL) +
 f'''</div>{P(1110, 'Tierra, obra y naturaleza. Siempre los mismos cuatro.', 36, GRIS_D)}{sig(True, 4, N3)}'''),
 ('crema', f'''{K(170, '04 · LO QUE SE TOCA', VERDE_TXT)}{H(230, 'Papelería que se reconoce sin leer.', 84)}
{pic('papeleria.png', 96, 470, 888, 628)}{sig(False, 5, N3)}'''),
 ('crema', f'''{K(170, '05 · EN LA OBRA', VERDE_TXT)}{H(230, 'Y la misma marca, en la calle.', 84)}
{pic('cartel-obra.png', 96, 450, 436, 400)}{pic('casco.png', 548, 450, 436, 400)}{pic('local.png', 96, 866, 436, 380, 'center 30%')}{pic('tubo.png', 548, 866, 436, 380)}{sig(False, 6, N3)}'''),
 ('negro', f'''<div style="position:absolute;left:96px;top:250px">{mark_svg(CREMA, 170)}</div>
{H(500, 'Una marca es un <span class="hl">sistema</span>, no un dibujo.', 104)}
{P(890, 'Idea, logo, colores y aplicaciones. Branding para negocios, de la primera palabra a la obra. ¿Armamos el tuyo?', 38, GRIS_D)}
{CTA(1080, CREMA, NEGRO)}{P(1190, 'Seguinos para más.', 28, GRIS_D)}{sig(True, 7, N3)}''')]

# ---------------- HISTORIAS (1080×1920; nada importante en los 340 px inferiores) ----------------
ST = {
 'lun-inocente': ('crema', f'''<div style="position:absolute;left:150px;top:520px;border:16px solid {NEGRO};background:{CREMA};font-weight:900;font-size:130px;padding:20px 50px;border-radius:24px;transform:rotate(-9deg)">¡INOCENTE!</div>{H(900, '4 cosas que te dijeron de tu web. Todas falsas.', 100)}{NOTE(GRIS, 'En el reel de hoy ↑')}'''),
 'mar-2025': ('negro', f'''<div class="d o" style="position:absolute;left:96px;top:420px;font-size:250px;-webkit-text-stroke:5px {CREMA}">© 2025</div><div style="position:absolute;left:80px;top:560px;width:900px;height:16px;background:{VERDE};transform:rotate(-6deg)"></div>{H(860, '¿Tu web ya se enteró de que es 2027?', 104)}{NOTE(GRIS_D, '6 chequeos de 10 minutos, en el post ↑')}'''),
 'mie-caja': ('negro', f'''<div style="position:absolute;left:190px;top:520px;width:700px;height:420px;background:#C49A64;border-radius:10px;display:flex;align-items:center;justify-content:center"><div style="border:8px solid {NEGRO};color:{NEGRO};font-family:Inter Display;font-weight:800;font-size:150px;padding:0 40px;border-radius:14px;transform:rotate(-3deg)">2026</div></div>{H(1040, '¿Qué deja tu marca en 2026?', 110)}{NOTE(GRIS_D, 'Nuestra lista, en el reel ↑')}'''),
 'jue-split': ('crema', f'''<div style="position:absolute;left:540px;top:0;width:540px;height:1920px;background:{NEGRO}"></div><div class="d" style="position:absolute;left:60px;width:440px;top:560px;font-size:110px;color:{NEGRO}">Soñado</div><div class="d" style="position:absolute;left:600px;width:440px;top:560px;font-size:110px;color:{CREMA}">Real</div>
 <div style="position:absolute;left:96px;right:96px;top:900px;background:{NEGRO};color:{CREMA};border:4px solid {CREMA};border-radius:30px;padding:40px;font-family:Inter Display;font-weight:800;font-size:76px;line-height:1.05">Tu web 2026: vision board vs. realidad.</div>{NOTE(GRIS, 'Último reel del año ↑')}'''),
 'vie-2027': ('crema', f'''<div class="d o" style="position:absolute;left:70px;top:330px;font-size:330px;line-height:.9;-webkit-text-stroke:6px {NEGRO}">2027</div><div style="position:absolute;left:390px;top:700px">{mark_svg(NEGRO, 300)}</div>{H(1080, '¡Feliz año! Arrancamos con un dato útil.', 96)}{NOTE(GRIS, 'IA sin etiqueta = menos alcance. Post ↑')}'''),
 'sab-sura': ('negro', f'''<div style="position:absolute;left:96px;top:330px;width:888px;height:628px;background:url({img('logo-negro.png')}) center/cover;border-radius:24px"></div>{H(1030, 'Anatomía de una marca.', 112)}{NOTE(GRIS_D, 'Proyecto Sura Arquitectura, en el post ↑')}'''),
 'dom-rec': ('negro', f'''<div style="position:absolute;left:140px;top:340px;width:800px;height:640px;border-radius:40px;background:#1C1C1F"><div style="position:absolute;left:60px;top:60px;display:flex;align-items:center;gap:16px;font-size:40px;font-weight:800"><div style="width:34px;height:34px;border-radius:17px;background:{VERDE}"></div>REC 00:00</div>''' + ''.join(f'<div style="position:absolute;{v}:40px;{h}:40px;width:80px;height:80px;border-{v}:9px solid {CREMA};border-{h}:9px solid {CREMA}"></div>' for v in ('top', 'bottom') for h in ('left', 'right')) + f'''</div>{H(1060, 'Tu primer reel de 2027, sin mostrar la cara.', 100)}{NOTE(GRIS_D, '3 pasos, en el reel ↑')}'''),
 'sticker-encuesta-2027': ('negro', f'''{H(420, '¿Tu web ya dice 2027?', 130)}{P(860, 'Votá ↓ (sí / todavía no / no tengo web)', 40, GRIS_D)}<div style="position:absolute;left:140px;right:140px;top:1040px;height:300px;border:4px dashed #3A3A3E;border-radius:40px;display:flex;align-items:center;justify-content:center;font-size:30px;color:#6F6A60">sticker de encuesta</div>'''),
 'sticker-pregunta-2027': ('crema', f'''{H(420, '¿Qué le pedís a tu <span class="hl">marca</span> en 2027?', 110)}{P(900, 'Contanos ↓', 40, GRIS)}<div style="position:absolute;left:140px;right:140px;top:1040px;height:280px;border:4px dashed #CFC8B8;border-radius:40px;display:flex;align-items:center;justify-content:center;font-size:30px;color:#8A8477">sticker de pregunta</div>'''),
}
if __name__ == '__main__':
    pairs = []
    for name, sl in (('web-lista-2027', C1), ('ia-sin-etiqueta', C2), ('anatomia-sura', C3)):
        for i, (cls, inner) in enumerate(sl, 1):
            h = OUT / f'{name}-{i}.html'; h.write_text(page(inner, cls=cls, extra_css=XX)); pairs.append((h, OUT / f'triweb-{name}-{i:02d}.png'))
    for name, (cls, inner) in ST.items():
        h = OUT / f'h-{name}.html'; h.write_text(story(inner, cls).replace('</style>', XX + '</style>', 1)); pairs.append((h, OUT / f'triweb-historia-{name}.png'))
    render(pairs); print('ok', len(pairs))
