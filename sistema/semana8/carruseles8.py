"""Semana del 7/12: error común del finde largo con cartel ABIERTO/CERRADO (lun), landing antes de Navidad con diagrama de Gantt (vie),
quiz de paletas por rubro con franjas de color (sáb) e historias. Esquemas de láminas nuevos. Nudo nuevo vía kit.mark_svg."""
import sys, pathlib
sys.path.insert(0, '/home/claude/triweb'); sys.path.insert(0, '/home/claude/triweb/semana5')
from kit import *
from carruseles5 import sig, X, story, NOTE
OUT = pathlib.Path('/home/claude/triweb/semana8/out/feed'); OUT.mkdir(parents=True, exist_ok=True)
P = lambda top, txt, size=46, color=None, extra='': f'<div style="position:absolute;left:96px;right:96px;top:{top}px;font-size:{size}px;line-height:1.35;{f"color:{color};" if color else ""}{extra}">{txt}</div>'
K = lambda top, txt, color: f'<div class="k" style="position:absolute;left:96px;top:{top}px;color:{color}">{txt}</div>'
H = lambda top, txt, size=104, color=None: f'<div class="d" style="position:absolute;left:96px;right:96px;top:{top}px;font-size:{size}px;{f"color:{color};" if color else ""}">{txt}</div>'
XX = X

# ---------------- LUNES 07/12 · Web · ERROR COMÚN + CORRECCIÓN: finde largo (cartel colgante) ----------------
def sign(left, top, w, txt, bg, fg, rot=0, sub=''):
    return (f'<div style="position:absolute;left:{left}px;top:{top}px;width:{w}px;transform:rotate({rot}deg);transform-origin:50% -80px">'
            f'<svg style="position:absolute;left:0;top:-110px" width="{w}" height="120"><polyline points="{w*.18},115 {w/2},8 {w*.82},115" fill="none" stroke="{GRIS}" stroke-width="5"/>'
            f'<circle cx="{w/2}" cy="10" r="10" fill="{GRIS}"/></svg>'
            f'<div style="background:{bg};color:{fg};border-radius:30px;padding:40px 30px;text-align:center;box-shadow:inset 0 0 0 6px {"#2A2A2E" if bg == NEGRO else "#D9D3C5"}">'
            f'<div class="d" style="font-size:{int(w/5.2)}px;letter-spacing:.02em">{txt}</div>'
            + (f'<div style="font-size:{int(w/19)}px;font-weight:700;margin-top:10px">{sub}</div>' if sub else '') + '</div></div>')
def err_fix(n, err, why, fix):
    return f'''{K(120, f'ERROR {n} DE 3', VERDE_TXT)}
<div style="position:absolute;left:96px;right:96px;top:200px;background:#FFFFFF;border-radius:32px;padding:44px 48px">
 <div style="display:flex;align-items:center;gap:18px"><span style="width:64px;height:64px;border-radius:32px;background:{NEGRO};color:{CREMA};display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:800">✕</span>
 <span class="k" style="color:{GRIS};font-size:26px">EL ERROR</span></div>
 <div class="d" style="font-size:64px;margin-top:24px;text-decoration:line-through;text-decoration-thickness:6px;text-decoration-color:{GRIS}">{err}</div>
 <div style="font-size:36px;color:{GRIS};margin-top:20px;line-height:1.35">{why}</div></div>
<div style="position:absolute;left:96px;right:96px;top:{720}px;background:{NEGRO};color:{CREMA};border-radius:32px;padding:44px 48px">
 <div style="display:flex;align-items:center;gap:18px"><span style="width:64px;height:64px;border-radius:32px;background:{VERDE};color:{NEGRO};display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:800">✓</span>
 <span class="k" style="color:{GRIS_D};font-size:26px">LA CORRECCIÓN</span></div>
 <div style="font-size:48px;font-weight:800;margin-top:24px;line-height:1.2">{fix}</div></div>'''
N1 = 6
C1 = [('negro', f'''{sign(560, 250, 420, 'ABIERTO', CREMA, NEGRO, 8, '¿o no?')}
{K(150, 'FINDE XL · 5 AL 8/12', VERDE)}
{H(640, 'Finde largo: tu cliente te busca y <span class="hl">no sabe</span> si abrís.', 104)}
{P(1090, '3 errores que cuestan ventas y cómo corregirlos hoy →', 38, GRIS_D)}{sig(True, 1, N1)}'''),
 ('crema', err_fix(1, 'Horarios de siempre', 'Tu web y tu ficha de Google dicen “Lun a Vie 9 a 18”. Llegan el lunes 7 y está cerrado.',
                   'Un aviso arriba de todo con los días especiales. Y el mismo horario en tu ficha de Google.') + sig(False, 2, N1)),
 ('crema', err_fix(2, 'Mensajes sin respuesta', 'Te escriben el sábado, contestás el miércoles. Para ese día ya le compró a otro.',
                   'Respuesta automática en WhatsApp e Instagram: cuándo volvés y cómo dejar el pedido.') + sig(False, 3, N1)),
 ('crema', err_fix(3, 'Una web que solo muestra', 'Si la única forma de comprarte es hablar con vos, el finde largo no vendés.',
                   'Un catálogo o formulario que tome pedidos mientras descansás.') + sig(False, 4, N1)),
 ('negro', f'''{K(140, 'PLANTILLA PARA COPIAR', VERDE)}{H(200, 'Pegala en tu web, tu ficha y tu WhatsApp.', 80)}
<div style="position:absolute;left:96px;right:96px;top:480px;background:{CREMA};color:{NEGRO};border-radius:36px 36px 36px 10px;padding:50px 54px;font-size:46px;line-height:1.38;font-weight:600">
“Este finde largo cerramos el lunes 7 y el martes 8. Volvemos el miércoles 9 a las [hora]. Dejanos tu pedido por acá y te respondemos primero.”</div>
{P(1100, 'Guardalo para el próximo feriado.', 38, GRIS_D)}{sig(True, 5, N1)}'''),
 ('crema', f'''{sign(640, 220, 340, 'ABIERTO', NEGRO, CREMA, -6, '24/7 en tu web')}
<div style="position:absolute;left:96px;top:150px">{mark_svg(NEGRO, 150)}</div>
{H(560, '¿Cambiar un horario te lleva <span class="hl">una semana</span>?', 100)}
{P(880, 'Hacemos webs que podés actualizar vos. Una landing page está lista en 7 días hábiles (dato de triweb.com.ar al 2/11/2026).', 40, GRIS)}
<div style="position:absolute;left:96px;top:1090px"><span class="pill" style="background:{NEGRO};color:{CREMA};font-size:40px;padding:24px 46px"><b style="color:{VERDE}">Consultanos</b> · Trabajemos juntos</span></div>
{sig(False, 6, N1)}'''),
]

# ---------------- VIERNES 11/12 · Web · DETRÁS DE ESCENA / PROCESO (promo de la semana): tu landing antes de Navidad (Gantt) ----------------
DAYS = ['L 14', 'M 15', 'M 16', 'J 17', 'V 18', 'L 21', 'M 22']
BARS = [('Asesoramiento gratis y textos', 0, 1, '#FFFFFF', NEGRO), ('Diseño', 1, 3, NEGRO, CREMA), ('Revisás y ajustamos', 4, 2, '#FFFFFF', NEGRO), ('¡Online!', 6, 1, VERDE, NEGRO)]
def gantt(top):
    cw = 888/7
    head = ''.join(f'<div style="position:absolute;left:{i*cw:.0f}px;width:{cw:.0f}px;top:0;text-align:center;font-size:26px;font-weight:800;color:{GRIS}">{d}</div>'
                   f'<div style="position:absolute;left:{i*cw:.0f}px;top:50px;height:620px;border-left:3px {"solid" if i == 5 else "dashed"} #D9D3C5"></div>' for i, d in enumerate(DAYS))
    bars = ''.join(f'<div style="position:absolute;left:{min(s*cw, 888-560):.0f}px;width:560px;white-space:nowrap;top:{80+i*150}px;font-size:30px;font-weight:800;{"text-align:right" if s*cw > 888-560 else ""}">{t}</div>'
                   f'<div style="position:absolute;left:{s*cw+6:.0f}px;width:{n*cw-12:.0f}px;top:{125+i*150}px;height:70px;border-radius:20px;background:{bg};{"box-shadow:inset 0 0 0 3px #D9D3C5" if bg == "#FFFFFF" else ""}"></div>'
                   for i, (t, s, n, bg, fg) in enumerate(BARS))
    return f'<div style="position:absolute;left:96px;width:888px;top:{top}px;height:680px">{head}{bars}</div>'
N2 = 5
C2 = [('negro', f'''{K(150, 'DETRÁS DE ESCENA · LANDING PAGE', VERDE)}
{H(230, '¿Web nueva antes de Navidad? <span class="hl">Todavía</span> llegás.', 112)}
<div class="d o" style="position:absolute;left:80px;top:760px;font-size:300px;line-height:1;color:{CREMA};-webkit-text-stroke:5px {CREMA}">22/12</div>
{P(1130, 'Así se arma en 7 días hábiles →', 38, GRIS_D)}{sig(True, 1, N2)}'''),
 ('crema', f'''{K(120, 'EJEMPLO DE CALENDARIO', VERDE_TXT)}{H(180, 'Arrancamos el lunes 14. Online el martes 22.', 72)}
{gantt(420)}{P(1130, 'Los días exactos los confirmamos con vos.', 30, GRIS)}{sig(False, 2, N2)}'''),
 ('crema', f'''{K(120, 'QUÉ NECESITAMOS DE VOS', VERDE_TXT)}{H(180, 'Menos de lo que creés.', 92)}
<div style="position:absolute;left:96px;right:96px;top:420px;display:grid;grid-template-columns:1fr 1fr;gap:24px">''' + ''.join(
    f'<div style="background:#FFFFFF;border-radius:30px;padding:36px;height:270px"><div class="d" style="font-size:72px;color:{VERDE_TXT}">{i+1}</div>'
    f'<div style="font-size:40px;font-weight:800;margin-top:12px">{a}</div><div style="font-size:28px;color:{GRIS};margin-top:8px;line-height:1.3">{b}</div></div>'
    for i, (a, b) in enumerate([('Tu logo', 'Si no tenés, también lo hacemos.'), ('Tus fotos', 'Las del celu sirven.'),
                                ('Tu WhatsApp', 'Para el botón de contacto.'), ('Qué hacés', '3 frases. El resto lo escribimos juntos.')])) + f'''</div>
{sig(False, 3, N2)}'''),
 ('negro', f'''{K(140, 'PRECIOS PUBLICADOS EN TRIWEB.COM.AR AL 2/11/2026', GRIS_D)}
<div style="position:absolute;left:96px;right:96px;top:240px;border-bottom:3px solid #2A2A2E;padding-bottom:50px">
 <div style="font-size:36px;font-weight:700;color:{GRIS_D}">Landing page</div><div class="d" style="font-size:150px;margin-top:10px">7 días <span style="color:{VERDE}">hábiles</span></div></div>
<div style="position:absolute;left:96px;right:96px;top:640px">
 <div style="font-size:36px;font-weight:700;color:{GRIS_D}">Rediseño de tu web</div><div class="d" style="font-size:150px;margin-top:10px">desde $197.000</div></div>
{P(1040, 'Mirá los planes actualizados en triweb.com.ar (link en la bio).', 36, GRIS_D)}{sig(True, 4, N2)}'''),
 ('crema', f'''<div style="position:absolute;left:96px;top:150px">{mark_svg(NEGRO, 150)}</div>
{H(380, 'Escribinos este finde. El lunes <span class="hl">arrancamos</span>.', 108)}
{P(740, 'Diseño web para negocios. Te asesoramos gratis antes de empezar.', 42, GRIS)}
<div style="position:absolute;left:96px;top:930px"><span class="pill" style="background:{NEGRO};color:{CREMA};font-size:42px;padding:26px 50px"><b style="color:{VERDE}">Consultanos</b> · Trabajemos juntos</span></div>
{P(1090, 'Mandáselo a alguien que necesita web antes de las fiestas', 34, GRIS)}{sig(False, 5, N2)}'''),
]

# ---------------- SÁBADO 12/12 · Branding · QUIZ: adiviná el rubro por los colores (franjas) ----------------
PAL = [(['#7A8F6A', '#EADFC8', '#C26B4A'], ['Estudio contable', 'Vivero', 'Gomería'], 'B', 'Vivero', 'Verdes de hoja y terracota: tierra, plantas, macetas.'),
       (['#1F2A44', '#8A94A6', '#FFFFFF'], ['Estudio jurídico', 'Heladería', 'Jardín de infantes'], 'A', 'Estudio jurídico', 'Azul profundo y gris: seriedad, confianza, calma.'),
       (['#F4C6D0', '#5A3A2E', '#FFF6EC'], ['Ferretería', 'Taller mecánico', 'Pastelería'], 'C', 'Pastelería', 'Rosa y chocolate: dulce, artesanal, para regalar.'),
       (['#111111', '#F5C400', '#FFFFFF'], ['Spa', 'Ferretería', 'Florería'], 'B', 'Ferretería', 'Negro y amarillo: fuerte, visible, herramienta.')]
def stripes(cols, top, h=520):
    return (f'<div style="position:absolute;left:96px;right:96px;top:{top}px;height:{h}px;display:flex;border-radius:36px;overflow:hidden;box-shadow:inset 0 0 0 3px rgba(0,0,0,.06)">'
            + ''.join(f'<div style="flex:{f};background:{c}"></div>' for c, f in zip(cols, (6, 3, 1))) + '</div>')
N3 = 7
C3 = [('negro', f'''{K(150, 'QUIZ · BRANDING', VERDE)}
<div style="position:absolute;left:96px;right:96px;top:240px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px">''' + ''.join(
    f'<div style="height:300px;border-radius:24px;display:flex;flex-direction:column;overflow:hidden">' + ''.join(f'<div style="flex:{f};background:{c}"></div>' for c, f in zip(p[0], (6, 3, 1))) + '</div>' for p in PAL) + f'''</div>
{H(620, 'Adiviná el rubro solo por los <span class="hl">colores</span>.', 112)}
{P(1110, '4 paletas. Anotá tus respuestas y mirá el final →', 38, GRIS_D)}{sig(True, 1, N3)}'''),
] + [('crema', f'''{K(120, f'PALETA {i+1} DE 4', VERDE_TXT)}{stripes(cols, 190)}
{H(760, '¿De qué rubro es?', 80)}
<div style="position:absolute;left:96px;right:96px;top:880px;display:flex;flex-direction:column;gap:18px">''' + ''.join(
    f'<div style="background:#FFFFFF;border-radius:999px;padding:22px 34px;font-size:38px;font-weight:700;display:flex;gap:22px;align-items:center">'
    f'<span style="width:54px;height:54px;border-radius:27px;background:{NEGRO};color:{CREMA};display:flex;align-items:center;justify-content:center;font-size:30px">{L}</span>{o}</div>'
    for L, o in zip('ABC', opts)) + f'''</div>{sig(False, i+2, N3)}''') for i, (cols, opts, *_r) in enumerate(PAL)] + [
 ('negro', f'''{K(140, 'RESPUESTAS', VERDE)}''' + ''.join(
    f'<div style="position:absolute;left:96px;right:96px;top:{220+i*210}px;display:flex;gap:30px;align-items:center">'
    f'<div style="flex:none;width:170px;height:170px;border-radius:26px;overflow:hidden;display:flex">' + ''.join(f'<div style="flex:{f};background:{c}"></div>' for c, f in zip(cols, (6, 3, 1))) + '</div>'
    f'<div><div style="font-size:44px;font-weight:800">{i+1}. {L}) {name}</div><div style="font-size:30px;color:{GRIS_D};margin-top:8px;line-height:1.3">{why}</div></div></div>'
    for i, (cols, _o, L, name, why) in enumerate(PAL)) + f'''
{P(1090, '¿Cuántas acertaste? Contanos en los comentarios. Paletas de ejemplo: no hay una regla fija.', 32, GRIS_D)}{sig(True, 6, N3)}'''),
 ('crema', f'''<div style="position:absolute;left:96px;top:150px">{mark_svg(NEGRO, 150)}</div>
{H(380, 'Tus colores también <span class="hl">hablan</span>. ¿Qué dicen?', 108)}
{P(740, 'Armamos la paleta, el logo y las piezas de tu marca para que digan lo que querés.', 42, GRIS)}
<div style="position:absolute;left:96px;top:960px"><span class="pill" style="background:{NEGRO};color:{CREMA};font-size:42px;padding:26px 50px"><b style="color:{VERDE}">Consultanos</b> · Trabajemos juntos</span></div>
{P(1110, 'Mandáselo a alguien que está por hacer su marca · Seguinos para más', 34, GRIS)}{sig(False, 7, N3)}'''),
]

# ---------------- HISTORIAS (1 por día, 13:00) + 2 con sticker para subir a mano ----------------
ST = {
 'lun-cartel': ('negro', f'''{sign(250, 520, 580, 'CERRADO', CREMA, NEGRO, -5, 'lunes 7 y martes 8')}
   {H(1000, '¿Tus clientes saben que hoy cerrás?', 100)}{NOTE(GRIS_D, '3 errores del finde largo, en el post de hoy ↑')}'''),
 'mar-talle': ('crema', f'''<div style="position:absolute;left:290px;top:400px;width:500px;height:560px;background:{NEGRO};color:{CREMA};clip-path:polygon(25% 0,75% 0,100% 12%,100% 100%,0 100%,0 12%);border-radius:30px;padding:110px 50px">
   <div class="k" style="color:{GRIS_D};font-size:24px">TALLE</div><div class="d" style="font-size:240px;line-height:.9;color:{VERDE}">XL</div></div>
   {H(1040, 'Querido Papá Noel: mi talle es…', 100)}{NOTE(GRIS, 'Terminá de leer la carta en el reel ↑')}'''),
 'mie-23': ('negro', f'''<svg style="position:absolute;left:240px;top:380px" width="600" height="600" viewBox="0 0 400 400"><circle cx="200" cy="200" r="160" fill="none" stroke="#2A2A2E" stroke-width="44"/>
   <circle cx="200" cy="200" r="160" fill="none" stroke="{VERDE}" stroke-width="44" stroke-dasharray="231 1005" transform="rotate(-90 200 200)"/></svg>
   <div class="d" style="position:absolute;left:240px;width:600px;top:580px;text-align:center;font-size:180px">23%</div>
   {H(1040, '¿De dónde saca datos la IA de Google?', 96)}{NOTE(GRIS_D, 'La respuesta, en el reel de hoy ↑')}'''),
 'jue-1500': ('crema', f'''<div class="d o" style="position:absolute;left:70px;top:440px;font-size:250px;line-height:1;color:{NEGRO};-webkit-text-stroke:6px {NEGRO}">+1.500</div>
   {H(780, 'seguidores en un año. Caso real.', 104)}{NOTE(GRIS, 'Cómo lo hicimos, en el reel de hoy ↑')}'''),
 'vie-calendario': ('negro', f'''<div class="d o" style="position:absolute;left:80px;top:420px;font-size:280px;line-height:1;color:{CREMA};-webkit-text-stroke:5px {CREMA}">22/12</div>
   {H(780, 'Tu web, online antes de Navidad.', 108)}{NOTE(GRIS_D, 'El calendario, en el post de hoy ↑')}'''),
 'sab-paleta': ('crema', f'''{stripes(PAL[2][0], 380, 560)}
   {H(1020, '¿De qué rubro es esta marca?', 104)}{NOTE(GRIS, 'Jugá el quiz en el post de hoy ↑')}'''),
 'dom-pasaje': ('negro', f'''<div style="position:absolute;left:96px;right:96px;top:480px;height:300px">
   <div style="position:absolute;left:0;width:640px;top:0;bottom:0;background:#FFFFFF;color:{NEGRO};border-radius:30px 0 0 30px;padding:40px 44px">
   <div class="k" style="font-size:24px;color:{GRIS}">DESTINO: VACACIONES</div><div style="font-size:54px;font-weight:800;margin-top:16px;line-height:1.1">¿Tu web se queda atendiendo?</div></div>
   <div style="position:absolute;left:640px;top:14px;bottom:14px;border-left:6px dashed #C9C2B2"></div>
   <div style="position:absolute;left:646px;right:0;top:0;bottom:0;background:{VERDE};border-radius:0 30px 30px 0;display:flex;align-items:center;justify-content:center" class="d"><span style="font-size:110px;color:{NEGRO}">✓</span></div></div>
   {H(900, '5 cosas para dejar listas antes de irte.', 100)}{NOTE(GRIS_D, 'La checklist, en el reel de hoy ↑')}'''),
 'sticker-encuesta-finde-largo': ('negro', f'''{H(420, '¿Abrís el finde largo?', 124)}
   {P(880, 'Votá ↓ (sí, abro / cierro / solo online)', 40, GRIS_D)}
   <div style="position:absolute;left:140px;right:140px;top:1000px;height:300px;border:4px dashed #3A3A3E;border-radius:40px;display:flex;align-items:center;justify-content:center;font-size:30px;color:#4A4A4E">sticker de encuesta</div>'''),
 'sticker-pregunta-papa-noel': ('crema', f'''{H(420, '¿Qué le pedís a Papá Noel para tu <span class="hl">negocio</span>?', 96)}
   {P(860, 'Contanos ↓ y te respondemos en historias con una idea', 40, GRIS)}
   <div style="position:absolute;left:140px;right:140px;top:1020px;height:280px;border:4px dashed #CFC8B8;border-radius:40px;display:flex;align-items:center;justify-content:center;font-size:30px;color:#B5AE9E">sticker de pregunta</div>'''),
}

if __name__ == '__main__':
    pairs = []
    for name, slides in (('finde-largo-errores', C1), ('landing-antes-de-navidad', C2), ('quiz-colores-rubro', C3)):
        for i, (cls, inner) in enumerate(slides, 1):
            h = OUT / f'{name}-{i}.html'; h.write_text(page(inner, cls=cls, extra_css=XX)); pairs.append((h, OUT / f'triweb-{name}-{i:02d}.png'))
    for name, (cls, inner) in ST.items():
        h = OUT / f'h-{name}.html'; h.write_text(story(inner, cls).replace('</style>', XX + '</style>', 1)); pairs.append((h, OUT / f'triweb-historia-{name}.png'))
    render(pairs); print('ok', len(pairs))
