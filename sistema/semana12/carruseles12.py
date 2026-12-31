"""Semana del 4/1/2027: checklist "Lo que los Reyes le dejan a tu marca" (mié 6/1, cajas de regalo con moño, muestras de tamaños, paleta y tipos),
quiz "¿Qué web necesita tu negocio?" (vie 8/1, respuestas con ● ■ ▲ y tabla de resultados), dato útil "Lo que Instagram mira para mostrarte a gente nueva"
(dom 10/1, barras de señal que se llenan) e historias. Esquemas de láminas nuevos. Nudo nuevo vía kit.mark_svg."""
import sys, pathlib
for p in ('', '/semana5'): sys.path.insert(0, '/home/claude/triweb' + p)
from kit import *
from carruseles5 import sig, X, story, NOTE
OUT = pathlib.Path('/home/claude/triweb/semana12/out/feed'); OUT.mkdir(parents=True, exist_ok=True)
P = lambda top, txt, size=46, color=None, extra='': f'<div style="position:absolute;left:96px;right:96px;top:{top}px;font-size:{size}px;line-height:1.35;{f"color:{color};" if color else ""}{extra}">{txt}</div>'
K = lambda top, txt, color: f'<div class="k" style="position:absolute;left:96px;right:96px;top:{top}px;color:{color}">{txt}</div>'
H = lambda top, txt, size=104, color=None: f'<div class="d" style="position:absolute;left:96px;right:96px;top:{top}px;font-size:{size}px;{f"color:{color};" if color else ""}">{txt}</div>'
XX = X + ' .d{line-height:1.06}.hl{display:inline-block;line-height:1;padding:0 .12em .05em}'
CTA = lambda top, bg, fg: f'<div style="position:absolute;left:96px;top:{top}px"><span class="pill" style="background:{bg};color:{fg};font-size:42px;padding:24px 46px"><b>Consultanos</b> · Trabajemos juntos</span></div>'

# ---------------- MIÉRCOLES 6/1 · Branding · CHECKLIST GUARDABLE: lo que los Reyes le dejan a tu marca ----------------
def gift(l, t, w, h, box, rib, lid_up=0, label=''):
    bow = (f'<div style="position:absolute;left:{w/2-70}px;top:-62px;width:70px;height:56px;border:14px solid {rib};border-radius:40px 40px 10px 40px;transform:rotate(-20deg)"></div>'
           f'<div style="position:absolute;left:{w/2}px;top:-62px;width:70px;height:56px;border:14px solid {rib};border-radius:40px 40px 40px 10px;transform:rotate(20deg)"></div>')
    return (f'<div style="position:absolute;left:{l}px;top:{t}px;width:{w}px;height:{h}px">'
            f'<div style="position:absolute;left:0;top:{60}px;width:{w}px;height:{h-60}px;background:{box};border-radius:14px"></div>'
            f'<div style="position:absolute;left:{w/2-14}px;top:60px;width:28px;height:{h-60}px;background:{rib}"></div>'
            f'<div style="position:absolute;left:-14px;top:{-lid_up}px;width:{w+28}px;height:70px;background:{box};filter:brightness(.92);border-radius:12px;transform:rotate({-8 if lid_up else 0}deg)">'
            f'<div style="position:absolute;left:{w/2}px;top:0;width:28px;height:70px;background:{rib}"></div>{bow}</div>'
            f'{f"<div style=position:absolute;left:0;right:0;top:{h/2+10}px;text-align:center;font-size:30px;font-weight:800;letter-spacing:.1em;color:{rib}>{label}</div>" if label else ""}</div>')
box_ = lambda txt, dark=False: (f'<div style="display:flex;align-items:center;gap:22px;font-size:40px;margin-top:22px">'
                                f'<div style="width:46px;height:46px;border:5px solid {CREMA if dark else NEGRO};border-radius:10px;flex:none"></div>{txt}</div>')
mk = lambda s, bg='#B08B5A', fg=CREMA: f'<div style="width:{s}px;height:{s}px;border-radius:{s/2}px;background:{bg};color:{fg};font-family:Inter Display;font-weight:800;font-size:{s*.62}px;display:flex;align-items:center;justify-content:center">E</div>'
N1 = 6
C1 = [
 ('negro', f'''{K(170, '6 DE ENERO · GUARDALO', GRIS_D)}{H(230, 'Lo que los Reyes le <span class="hl">dejan</span> a tu marca.', 112)}
{gift(110, 760, 260, 300, '#2A2A2E', CREMA)}{gift(410, 700, 280, 360, CREMA, VERDE)}{gift(730, 790, 240, 270, '#2A2A2E', CREMA)}
{P(1130, '3 regalos que no cuestan plata: cuestan una tarde de orden.', 36, GRIS_D)}{sig(True, 1, N1)}'''),
 ('crema', f'''{K(170, 'REGALO 1 DE 3', VERDE_TXT)}{H(230, 'Un logo que se lea en chiquito.', 96)}
<div style="position:absolute;left:96px;right:96px;top:560px;height:360px;background:#FFFFFF;border-radius:28px;display:flex;align-items:flex-end;justify-content:space-around;padding:50px">
 <div style="text-align:center">{mk(220)}<div style="font-size:26px;color:{GRIS};margin-top:16px">cartel</div></div>
 <div style="text-align:center">{mk(110)}<div style="font-size:26px;color:{GRIS};margin-top:16px">perfil</div></div>
 <div style="text-align:center">{mk(44)}<div style="font-size:26px;color:{GRIS};margin-top:16px">sello</div></div></div>
<div style="position:absolute;left:96px;right:96px;top:960px">{box_('Versión horizontal y versión corta.')}{box_('Se entiende a 1 cm de alto.')}</div>{sig(False, 2, N1)}'''),
 ('negro', f'''{K(170, 'REGALO 2 DE 3', GRIS_D)}{H(230, 'Una paleta fija. Siempre la misma.', 96)}
<div style="position:absolute;left:96px;right:96px;top:560px;height:360px;display:flex;gap:16px">
 <div style="flex:2;background:#B08B5A;border-radius:24px;padding:28px;display:flex;flex-direction:column;justify-content:flex-end;font-size:28px;font-weight:700">Principal<br><span style="font-weight:400;opacity:.8">#B08B5A</span></div>
 <div style="flex:1;background:#5A3E2B;border-radius:24px;padding:22px;display:flex;flex-direction:column;justify-content:flex-end;font-size:24px;font-weight:700">Apoyo</div>
 <div style="flex:1;background:#E9DFC9;color:{NEGRO};border-radius:24px;padding:22px;display:flex;flex-direction:column;justify-content:flex-end;font-size:24px;font-weight:700">Apoyo</div>
 <div style="flex:1;background:#2A2A2E;border:3px solid #3A3A3E;border-radius:24px;padding:22px;display:flex;flex-direction:column;justify-content:flex-end;font-size:24px;font-weight:700">Neutro</div></div>
<div style="position:absolute;left:96px;right:96px;top:960px">{box_('Anotá los códigos de color.', True)}{box_('Usalos en posts, web y local.', True)}</div>{sig(True, 3, N1)}'''),
 ('crema', f'''{K(170, 'REGALO 3 DE 3', VERDE_TXT)}{H(230, 'Dos tipografías. No cinco.', 96)}
<div style="position:absolute;left:96px;right:96px;top:520px;display:flex;gap:20px">
 <div style="flex:1;background:#FFFFFF;border-radius:28px;padding:40px"><div style="font-size:24px;color:{GRIS};font-weight:700;letter-spacing:.1em">TÍTULOS</div><div class="d" style="font-size:150px;margin-top:10px">Aa</div><div style="font-size:28px;color:{GRIS}">gruesa, con carácter</div></div>
 <div style="flex:1;background:#FFFFFF;border-radius:28px;padding:40px"><div style="font-size:24px;color:{GRIS};font-weight:700;letter-spacing:.1em">TEXTOS</div><div style="font-family:Inter;font-size:150px;margin-top:10px;font-weight:400">Aa</div><div style="font-size:28px;color:{GRIS}">simple, que se lea</div></div></div>
<div style="position:absolute;left:96px;right:96px;top:960px">{box_('Una para títulos, otra para textos.')}{box_('Las mismas en Canva y en la web.')}</div>{sig(False, 4, N1)}'''),
 ('crema', f'''{K(170, 'ANTES DE QUE PASEN LOS REYES', VERDE_TXT)}{H(230, 'Tildá lo que ya tenés:', 96)}
<div style="position:absolute;left:96px;right:96px;top:420px">{"".join(box_(x) for x in ('Logo en versión horizontal.', 'Logo en versión corta (perfil).', 'Los códigos de tus colores.', 'Tus 2 tipografías, con nombre.', 'Todo eso en una carpeta.', 'Una persona que lo cuida.'))}</div>
{P(1060, 'Si tildaste menos de 4, tu marca está esperando regalos. Guardá esta lista.', 36, GRIS)}{sig(False, 5, N1)}'''),
 ('negro', f'''{gift(96, 250, 260, 300, CREMA, VERDE, 70)}
{H(600, '¿Te faltó algún <span style="white-space:nowrap"><span class="hl">regalo</span>?</span> Lo armamos.', 92)}
{P(900, 'Branding para negocios: logo en todas sus versiones, paleta, tipografías y una guía para usarlos.', 38, GRIS_D)}
{CTA(1100, CREMA, NEGRO)}{P(1205, 'Seguinos para más.', 28, GRIS_D)}{sig(True, 6, N1)}''')]

# ---------------- VIERNES 8/1 · Web · QUIZ: ¿qué web necesita tu negocio? ----------------
def shape(s, size=64, c=NEGRO):
    if s == 'c': return f'<div style="width:{size}px;height:{size}px;border-radius:{size/2}px;background:{c};flex:none"></div>'
    if s == 's': return f'<div style="width:{size}px;height:{size}px;border-radius:8px;background:{c};flex:none"></div>'
    return f'<div style="width:0;height:0;border-left:{size/2}px solid transparent;border-right:{size/2}px solid transparent;border-bottom:{size*.88:.0f}px solid {c};flex:none"></div>'
QZ = [('¿Qué querés que haga el cliente cuando entra?', ['Que te escriba por WhatsApp.', 'Que conozca tu empresa y servicios.', 'Que compre o reserve solo.']),
      ('¿Cuántas cosas vendés?', ['Un producto o servicio estrella.', 'Varios servicios distintos.', 'Un catálogo, con precios y stock.']),
      ('¿Cada cuánto cambia lo que mostrás?', ['Casi nunca.', 'Cada tanto: novedades, trabajos.', 'Todos los días: precios, turnos, pedidos.']),
      ('¿Qué te come más tiempo hoy?', ['Responder lo mismo por mensaje.', 'Explicar quiénes son y qué hacen.', 'Planillas y turnos a mano.'])]
dots = lambda i, dark: ('<div style="position:absolute;left:96px;top:120px;display:flex;gap:12px">' +
                        ''.join(f'<div style="width:{60 if k == i else 16}px;height:16px;border-radius:8px;background:{(CREMA if dark else NEGRO) if k <= i else ("#3A3A3E" if dark else "#D9D3C5")}"></div>' for k in range(4)) + '</div>')
def qslide(i):
    q, ops = QZ[i]; dark = i % 2 == 1; fg = CREMA if dark else NEGRO; card = '#1C1C1F' if dark else '#FFFFFF'
    rows = ''.join(f'<div style="display:flex;align-items:center;gap:34px;background:{card};border-radius:26px;padding:40px 44px;margin-top:22px">{shape(s, 60, fg)}<div style="font-size:42px;font-weight:600;line-height:1.25">{o}</div></div>' for s, o in zip('cst', ops))
    return ('negro' if dark else 'crema', f'''{dots(i, dark)}{K(170, f'PREGUNTA {i+1} DE 4', GRIS_D if dark else VERDE_TXT)}{H(230, q, 84)}
<div style="position:absolute;left:96px;right:96px;top:560px">{rows}</div>{P(1150, 'Anotá tu figura y pasá →', 32, GRIS_D if dark else GRIS)}{sig(dark, i+2, 7)}''')
RES = [('c', 'Landing page', 'Una sola página, un objetivo y un botón a WhatsApp. Ideal para un servicio estrella.'),
       ('s', 'Web institucional', 'Varias secciones: quiénes son, servicios, trabajos y contacto.'),
       ('t', 'Tienda online o sistema web', 'Catálogo, turnos o pedidos, con un panel para que vos lo manejes.')]
C2 = [('negro', f'''{K(170, 'QUIZ · 4 PREGUNTAS', GRIS_D)}{H(230, '¿Qué web necesita tu <span class="hl">negocio</span>?', 120)}
<div style="position:absolute;left:96px;right:96px;top:760px;display:flex;gap:60px;align-items:flex-end">{shape('c', 150, CREMA)}{shape('s', 150, CREMA)}{shape('t', 160, CREMA)}</div>
{P(1000, 'Respondé con una figura por pregunta. Al final, contá cuál se repite.', 38, GRIS_D)}{sig(True, 1, 7)}''')] + [qslide(i) for i in range(4)] + [
 ('crema', f'''{K(170, 'RESULTADO · ¿QUÉ FIGURA SE REPITE MÁS?', VERDE_TXT)}
<div style="position:absolute;left:96px;right:96px;top:250px">''' + ''.join(f'<div style="display:flex;gap:40px;align-items:center;border-top:4px solid {NEGRO};padding:40px 0">{shape(s, 110)}<div><div class="d" style="font-size:66px">{n}</div><div style="font-size:34px;color:{GRIS};margin-top:12px;line-height:1.3">{d}</div></div></div>' for s, n, d in RES) +
 f'''</div>{sig(False, 6, 7)}'''),
 ('negro', f'''<div style="position:absolute;left:96px;top:250px;display:flex;gap:30px;align-items:flex-end">{shape('c', 90, CREMA)}{shape('s', 90, CREMA)}{shape('t', 96, CREMA)}</div>
{H(440, '¿Te dio <span class="hl">empate</span>? Lo vemos juntos.', 110)}
{P(780, 'Contanos qué hace tu negocio y te decimos qué web te conviene. Planes y proyectos en triweb.com.ar (link en la bio).', 38, GRIS_D)}
{CTA(1030, CREMA, NEGRO)}{P(1140, 'Mandáselo a alguien que está por hacer su web.', 28, GRIS_D)}{sig(True, 7, 7)}''')]

# ---------------- DOMINGO 10/1 · Community manager · DATO ÚTIL: lo que Instagram mira para mostrarte a gente nueva ----------------
def signal(n, size=260, c=NEGRO, off='#D9D3C5'):
    w = size/5
    return (f'<div style="display:flex;gap:{w/3:.0f}px;align-items:flex-end;height:{size}px">' +
            ''.join(f'<div style="width:{w:.0f}px;height:{size*(k+1)/3:.0f}px;border-radius:{w/4:.0f}px;background:{c if k < n else off}"></div>' for k in range(3)) + '</div>')
def senal(i, dark, t, s, how):
    fg, mut = (CREMA, GRIS_D) if dark else (NEGRO, GRIS)
    return ('negro' if dark else 'crema', f'''{K(170, f'SEÑAL {i} DE 3', GRIS_D if dark else VERDE_TXT)}
<div style="position:absolute;right:96px;top:150px">{signal(i, 220, fg, '#3A3A3E' if dark else '#D9D3C5')}</div>
{H(420, t, 110)}{P(700, s, 42, mut)}
<div style="position:absolute;left:96px;right:96px;top:920px;border-left:10px solid {fg};padding:10px 0 10px 40px"><div class="k" style="color:{mut}">QUÉ HACER</div><div style="font-size:44px;font-weight:700;line-height:1.3;margin-top:14px">{how}</div></div>{sig(dark, i+1, 6)}''')
C3 = [('crema', f'''{K(170, 'DICHO POR INSTAGRAM', VERDE_TXT)}{H(230, 'Lo que Instagram mira para mostrarte a <span class="hl">gente nueva</span>.', 104)}
<div style="position:absolute;left:96px;top:760px">{signal(3, 320)}</div>
{P(1110, '3 señales que suman y 2 cosas que no. Guardalo.', 38, GRIS)}{sig(False, 1, 6)}'''),
      senal(1, True, 'Tiempo de visualización.', 'Cuánto de tu reel mira la gente antes de pasar.', 'Arrancá con la frase en el segundo 0. Sin intro ni logo.'),
      senal(2, False, 'Me gusta.', 'Cuántos de los que lo ven le dan me gusta.', 'Mostrá algo que se disfrute: trabajo real, el antes y el después.'),
      senal(3, True, 'Envíos.', 'Cuántos lo mandan por mensaje a otra persona.', 'Pensá cada post para alguien: “mandáselo a tu socio”.'),
      ('crema', f'''{K(170, '2 COSAS QUE NO SUMAN', VERDE_TXT)}
<div style="position:absolute;left:96px;right:96px;top:250px;background:#FFFFFF;border-radius:28px;padding:50px">
 <div class="d" style="font-size:76px;text-decoration:line-through;text-decoration-thickness:8px">30 hashtags</div>
 <div style="font-size:38px;color:{GRIS};margin-top:20px;line-height:1.35">Describen el tema, pero no te dan alcance. Usá pocos y precisos.</div></div>
<div style="position:absolute;left:96px;right:96px;top:690px;background:#FFFFFF;border-radius:28px;padding:50px">
 <div class="d" style="font-size:76px;text-decoration:line-through;text-decoration-thickness:8px">Reels de 4 minutos</div>
 <div style="font-size:38px;color:{GRIS};margin-top:20px;line-height:1.35">Los de más de 3 minutos no se recomiendan a quien no te sigue.</div></div>
{P(1120, 'Fuentes: Adam Mosseri, jefe de Instagram (enero de 2025), y Centro de ayuda de Instagram.', 26, GRIS)}{sig(False, 5, 6)}'''),
      ('negro', f'''<div style="position:absolute;left:96px;top:250px">{signal(3, 200, CREMA, '#3A3A3E')}</div>
{H(500, 'Redes que trabajan con las <span class="hl">señales</span> correctas.', 100)}
{P(890, 'Community manager para negocios: plan del mes, reels que se miran enteros y respuestas a tus mensajes.', 38, GRIS_D)}
{CTA(1070, CREMA, NEGRO)}{P(1175, 'Seguinos para más.', 28, GRIS_D)}{sig(True, 6, 6)}''')]

# ---------------- HISTORIAS (1080×1920; nada importante en los 340 px inferiores) ----------------
ST = {
 'lun-rutina': ('negro', f'''<svg width="420" height="420" viewBox="0 0 360 360" style="position:absolute;left:330px;top:330px"><circle cx="180" cy="180" r="160" fill="none" stroke="#2A2A2E" stroke-width="26"/><circle cx="180" cy="180" r="160" fill="none" stroke="{VERDE}" stroke-width="26" stroke-linecap="round" transform="rotate(-90 180 180)" style="stroke-dasharray:670 1005"/><text x="180" y="215" text-anchor="middle" font-family="Inter Display" font-weight="800" font-size="110" fill="{CREMA}">10′</text></svg>
 {H(900, 'Rutina de enero para tu web. 3 ejercicios.', 104)}{NOTE(GRIS_D, 'En el reel de hoy ↑')}'''),
 'mar-playa': ('crema', f'''<div style="position:absolute;left:96px;right:96px;top:300px;height:640px;border-radius:30px;overflow:hidden;background:linear-gradient(#F2ECDD 0 50%,#8FB7B0 50% 72%,#E4D3B0 72%)"><div style="position:absolute;left:600px;top:70px;width:150px;height:150px;border-radius:75px;background:#F2C76B"></div><div style="position:absolute;left:120px;top:180px;width:400px;height:170px;border-radius:200px 200px 0 0;background:repeating-linear-gradient(90deg,{CREMA} 0 66px,{VERDE} 66px 132px)"></div><div style="position:absolute;left:310px;top:340px;width:14px;height:260px;background:#6F6A60"></div></div>
 {H(1010, 'Vacaciones de enero: ¿y los mensajes?', 104)}{NOTE(GRIS, 'Mirá el reel ↑')}'''),
 'mie-regalo': ('negro', f'''{gift(340, 420, 400, 440, CREMA, VERDE, 80)}{H(1010, '3 regalos para tu marca este 6 de enero.', 100)}{NOTE(GRIS_D, 'Checklist en el post ↑')}'''),
 'jue-perfil': ('crema', f'''<div style="position:absolute;left:290px;top:360px;width:500px;height:500px;border-radius:250px;background:#FFFFFF;border:8px solid {NEGRO};overflow:hidden;display:flex;align-items:center;justify-content:center"><div style="font-family:DejaVu Serif;font-size:110px;letter-spacing:.06em;white-space:nowrap">PANADERÍA ESPIGA</div></div>{H(960, '¿Tu logo entra en tu foto de perfil?', 104)}{NOTE(GRIS, '3 errores y cómo arreglarlos, en el reel ↑')}'''),
 'vie-quiz': ('negro', f'''<div style="position:absolute;left:120px;top:480px;display:flex;gap:80px;align-items:flex-end">{shape('c', 200, CREMA)}{shape('s', 200, CREMA)}{shape('t', 210, CREMA)}</div>{H(860, '¿Qué web necesita tu negocio? Hacé el quiz.', 104)}{NOTE(GRIS_D, '4 preguntas, en el post ↑')}'''),
 'sab-boceto': ('negro', f'''<svg width="888" height="700" style="position:absolute;left:96px;top:300px"><rect x="4" y="4" width="880" height="692" rx="30" fill="#1C1C1F" stroke="#3A3A3E" stroke-width="4"/>''' + ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="{CREMA}" stroke-width="5"/>' for x, y, w, h in ((50, 50, 260, 50), (630, 50, 210, 50), (50, 140, 790, 260), (50, 430, 380, 200), (460, 430, 380, 200))) + f'''</svg>{H(1080, 'Así nace una web, del WhatsApp al publicado.', 96)}{NOTE(GRIS_D, 'Detrás de escena en el reel ↑')}'''),
 'dom-senal': ('crema', f'''<div style="position:absolute;left:330px;top:360px">{signal(3, 420)}</div>{H(900, 'Las 3 señales que mira Instagram.', 110)}{NOTE(GRIS, 'Guardá el post de hoy ↑')}'''),
 'sticker-encuesta-quiz': ('negro', f'''{H(420, '¿Qué te salió en el quiz?', 130)}{P(860, 'Votá ↓ (landing / web / tienda o sistema)', 40, GRIS_D)}<div style="position:absolute;left:140px;right:140px;top:1040px;height:300px;border:4px dashed #3A3A3E;border-radius:40px;display:flex;align-items:center;justify-content:center;font-size:30px;color:#6F6A60">sticker de encuesta</div>'''),
 'sticker-pregunta-reyes': ('crema', f'''{H(420, '¿Qué regalo le falta a tu <span class="hl">marca</span>?', 110)}{P(900, 'Contanos ↓', 40, GRIS)}<div style="position:absolute;left:140px;right:140px;top:1040px;height:280px;border:4px dashed #CFC8B8;border-radius:40px;display:flex;align-items:center;justify-content:center;font-size:30px;color:#8A8477">sticker de pregunta</div>'''),
}
if __name__ == '__main__':
    pairs = []
    for name, sl in (('reyes-para-tu-marca', C1), ('quiz-que-web-necesitas', C2), ('senales-instagram', C3)):
        for i, (cls, inner) in enumerate(sl, 1):
            h = OUT / f'{name}-{i}.html'; h.write_text(page(inner, cls=cls, extra_css=XX)); pairs.append((h, OUT / f'triweb-{name}-{i:02d}.png'))
    for name, (cls, inner) in ST.items():
        h = OUT / f'h-{name}.html'; h.write_text(story(inner, cls).replace('</style>', XX + '</style>', 1)); pairs.append((h, OUT / f'triweb-historia-{name}.png'))
    render(pairs); print('ok', len(pairs))
