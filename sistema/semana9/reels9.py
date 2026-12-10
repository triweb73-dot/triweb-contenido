"""Semana del 14/12: 4 reels nuevos, cada uno con layout, ritmo y música propios.
A dato útil 86 de cada 100 (grilla de 100 puntos que se encienden + resultados de búsqueda que entran de costado)
B POV "dame una señal" (pantalla bloqueada con reloj y notificaciones que caen) · C aguinaldo: dos tickets que se imprimen (comparación)
D detrás de escena de edición: 40 tomas → 6 → línea de tiempo con cabezal → celular con subtítulos.
Aprendizaje aplicado: el gancho se ve completo desde el primer cuadro (la tasa de salteo de los reels anteriores fue 65-85 %)."""
import sys, pathlib, subprocess, shutil
for p in ('', '/semana4', '/semana5', '/semana6', '/semana7', '/semana8'): sys.path.insert(0, '/home/claude/triweb' + p)
from kit import *
import reels8 as R8

OUT = pathlib.Path('/home/claude/triweb/semana9/out'); OUT.mkdir(parents=True, exist_ok=True)
FPS = 30
JS9 = """<script>
const _r8=render;
render=function(t){_r8(t);
 document.querySelectorAll('[data-dot]').forEach(el=>{const a=+el.dataset.dot,p=ease((t-a)/.18);
   el.style.background=t>=a?'%V':'#2A2A2E'; el.style.transform=`scale(${t>=a?1+.5*(1-p):1})`;});
 document.querySelectorAll('[data-print]').forEach(el=>{const [a,d]=el.dataset.print.split(',').map(Number),p=cl((t-a)/d);
   el.style.clipPath=`inset(0 0 ${100-p*100}% 0)`; el.style.opacity=t>=a?1:0;});
 document.querySelectorAll('[data-dim]').forEach(el=>{const a=+el.dataset.dim,p=ease((t-a)/.25);
   el.style.opacity=1-.88*p; el.style.transform=`scale(${1-.25*p})`;});
 document.querySelectorAll('[data-glow]').forEach(el=>{const a=+el.dataset.glow,p=ease((t-a)/.25);
   el.style.boxShadow=`0 0 0 ${p*8}px %V`;});
};
render(0);
</script>""".replace('%V', VERDE)

def scene(inner, bg=NEGRO):
    h = R8.scene(inner, bg); i = h.rfind('</div></body>')
    return h[:i] + JS9 + h[i:]
cta_block = R8.cta_block

# ===== A · Lunes 14/12 · Web · DATO ÚTIL: 86 de cada 100 investigan en internet antes de comprar (Deloitte 2026) · jazz swing 140 bpm · 14 s =====
dots = ''
order = list(range(100))
for i in range(100):
    r, c = divmod(i, 10)
    a = 0.7 + i*0.017 if i < 86 else None
    dots += (f'<div {f"data-dot={a:.3f}" if a else ""} style="position:absolute;left:{c*66}px;top:{r*66}px;width:52px;height:52px;border-radius:26px;background:#2A2A2E"></div>')
def result(url, title, desc, dim=False):
    return (f'<div style="background:#FFFFFF;color:{NEGRO};border-radius:36px;padding:50px 50px">'
            f'<div style="font-size:34px;color:{GRIS}">{url}</div>'
            f'<div style="font-size:66px;font-weight:800;margin-top:14px;line-height:1.1;color:{GRIS if dim else NEGRO}">{title}</div>'
            f'<div style="font-size:42px;color:{GRIS};margin-top:16px;line-height:1.3">{desc}</div></div>')
RES = [(2.9, 5.1, result('google.com', 'Sin resultados', 'No encontramos “tu negocio + tu barrio”.', True), 'Le compra a otro', CREMA, NEGRO),
       (5.1, 7.3, result('instagram.com › tunegocio', 'Último post: hace 8 meses', 'Sin precios. Sin horarios. “Escribinos por privado”.', True), 'Duda', CREMA, NEGRO),
       (7.3, 9.8, result('tunegocio.com.ar', 'Precios · Horarios · WhatsApp', 'Todo a un clic, desde el celular.'), 'Te escribe', VERDE, NEGRO)]
resA = ''
for a, b, card, verdict, sbg, sfg in RES:
    resA += (f'<div data-slide="{a},{b}" data-x="96" style="position:absolute;top:640px;width:888px">{card}</div>'
             f'<div data-sticker="{a+.55:.2f}" data-rot="-6" data-out="{b}" data-shake="{a+.55:.2f}" style="position:absolute;left:480px;top:1150px;background:{sbg};color:{sfg};font-weight:900;font-size:64px;padding:16px 40px;border-radius:20px;white-space:nowrap">{verdict}</div>')
rA = scene(f'''
<div data-scene="0,2.8" style="position:absolute;inset:0">
 <div class="c k" style="top:250px;color:{VERDE}">DATO ÚTIL · COMPRAS DE FIN DE AÑO</div>
 <div class="c d" style="top:320px;font-size:96px">De cada 100 clientes,</div>
 <div class="c d" style="top:430px;font-size:96px"><span class="hl">86 te buscan</span> en internet antes de comprar.</div>
 <div style="position:absolute;left:213px;top:760px;width:654px;height:654px">{dots}</div>
 <div class="c" data-in="2.0" style="top:1460px;font-size:28px;color:{GRIS_D}">Deloitte, estudio de compras de fin de año 2026 (vía Forbes Argentina, 5/12/2026).</div></div>
<div data-scene="2.8,9.8" style="position:absolute;inset:0">
 <div class="c d" style="top:300px;font-size:110px">¿Y qué <span class="hl">encuentran</span>?</div>
 {resA}
 <div class="c" data-in="3.2" style="top:1460px;font-size:28px;color:#5A5A5E">Ejemplos ilustrativos.</div></div>
<div data-cover="9.8" style="position:absolute;inset:0;background:{CREMA}"></div>
<div class="c d" data-punch="9.95" data-shake="9.95" style="top:330px;font-size:108px;color:{NEGRO}">Que te encuentren con todo <span class="hl">listo</span>.</div>
<div class="c" data-in="10.3" style="top:720px;font-size:40px;color:{GRIS};line-height:1.4">Diseño web para negocios. Planes en triweb.com.ar</div>
{cta_block(10.5, NEGRO, GRIS, NEGRO, CREMA, 1000)}
''', NEGRO)

# ===== B · Miércoles 16/12 · TRIAL_REEL · Web · POV / MEME "dame una señal" · pantalla bloqueada con notificaciones · synth-pop 118 bpm · 12.5 s =====
def notif(app, icon_bg, title, body, icon_txt):
    return (f'<div style="background:rgba(242,236,221,.96);color:{NEGRO};border-radius:40px;padding:28px 34px;display:flex;gap:26px;align-items:flex-start">'
            f'<div style="flex:none;width:92px;height:92px;border-radius:24px;background:{icon_bg};display:flex;align-items:center;justify-content:center;color:{CREMA if icon_bg == NEGRO else NEGRO};font-size:44px;font-weight:900">{icon_txt}</div>'
            f'<div style="flex:1"><div style="display:flex;justify-content:space-between;font-size:26px;color:{GRIS};font-weight:700;letter-spacing:.06em"><span>{app}</span><span>ahora</span></div>'
            f'<div style="font-size:42px;font-weight:800;margin-top:6px">{title}</div><div style="font-size:34px;color:#3A3835;margin-top:4px;line-height:1.25">{body}</div></div></div>')
NOT = [(2.6, notif('MENSAJES', NEGRO, '“Hola, ¿precio?”', 'Es la consulta número 23 de hoy.', '23')),
       (4.2, notif('GOOGLE', '#FFFFFF', '0 resultados', 'para el nombre de tu negocio.', 'G')),
       (5.8, notif('MENSAJES', NEGRO, '“¿Tienen web?”', 'Quiero ver el catálogo antes de ir.', '?')),
       (7.4, notif('TU COMPETENCIA', VERDE, 'Publicó: “¡Web nueva!”', 'Ya muestra precios y turnos online.', '!'))]
notB = ''.join(f'<div data-fly="{a},0,-500" data-shake="{a+.3:.2f}" style="position:absolute;left:70px;right:70px;top:{600+i*235}px">{n}</div>' for i, (a, n) in enumerate(NOT))
rB = scene(f'''
<div style="position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 0%, #1E1E21 0%, {NEGRO} 70%)"></div>
<div class="c" style="top:200px;text-align:center;font-size:30px;font-weight:600;color:{GRIS_D}">miércoles 16 de diciembre</div>
<div class="c" style="top:240px;text-align:center;font-size:230px;font-weight:300;letter-spacing:-.04em;color:{CREMA};line-height:1">16:16</div>
<div data-scene="0,2.5" style="position:absolute;inset:0">
 <div class="c" style="top:620px"><span class="pill" style="background:{CREMA};color:{NEGRO};font-size:34px">POV</span></div>
 <div class="c d" style="top:730px;font-size:112px">Universo, dame una <span class="hl">señal</span> de que necesito una web.</div></div>
<div data-scene="2.5,9.3" style="position:absolute;inset:0">{notB}</div>
<div data-cover="9.3" style="position:absolute;inset:0;background:{CREMA}"></div>
<div class="c d" data-punch="9.45" data-shake="9.45" style="top:340px;font-size:124px;color:{NEGRO}">Ok. Era una <span class="hl">señal</span>.</div>
<div class="c" data-in="9.8" style="top:640px;font-size:40px;color:{GRIS};line-height:1.4">Te asesoramos gratis. Una landing está lista en 7 días hábiles (triweb.com.ar).</div>
{cta_block(10.0, NEGRO, GRIS, NEGRO, CREMA, 960)}
''', NEGRO)

# ===== C · Viernes 18/12 · Web · COMPARACIÓN (promo de la semana): aguinaldo, gasto vs. inversión · dos tickets que se imprimen · jersey club 140 bpm · 15 s =====
def tick_rows(rows, line):
    return ''.join(f'<div style="display:flex;justify-content:space-between;gap:12px;padding:16px 0;border-top:3px dashed {line};font-size:36px;line-height:1.25">'
                   f'<span>{a}</span><b style="flex:none">{b}</b></div>' for a, b in rows)
def ticket(left, title, rows, total, dark, a):
    bg, fg, mu, line = (NEGRO, CREMA, GRIS_D, '#3A3A3E') if dark else ('#FFFFFF', NEGRO, GRIS, '#D9D3C5')
    tot_c = VERDE if dark else GRIS
    return (f'<div data-print="{a},1.6" style="position:absolute;left:{left}px;top:560px;width:430px;background:{bg};color:{fg};padding:36px 30px 44px;'
            f'clip-path:inset(0 0 100% 0);{"box-shadow:0 0 0 4px #2A2A2E;" if dark else ""}">'
            f'<div class="k" style="font-size:24px;color:{mu};text-align:center">TICKET · AGUINALDO</div>'
            f'<div class="d" style="font-size:60px;text-align:center;margin:14px 0 22px">{title}</div>{tick_rows(rows, line)}'
            f'<div style="border-top:5px solid {fg};margin-top:14px;padding-top:18px;font-size:30px;font-weight:700;color:{mu}">TOTAL</div>'
            f'<div class="d" style="font-size:58px;color:{tot_c};margin-top:6px">{total}</div></div>')
rC = scene(f'''
<div data-scene="0,2.4" style="position:absolute;inset:0">
 <div class="c k" style="top:280px;color:{VERDE_TXT}">VIERNES 18/12</div>
 <div class="c d" style="top:350px;font-size:128px;color:{NEGRO}">Hoy cobrás el aguinaldo.</div>
 <div class="c d" data-punch=".7" data-shake=".7" style="top:720px;font-size:128px;color:{NEGRO}">¿Lo <span style="text-decoration:line-through;text-decoration-thickness:10px">gastás</span> o lo <span class="hl">invertís</span>?</div></div>
<div data-scene="2.4,10.4" style="position:absolute;inset:0">
 <div class="c d" style="top:300px;font-size:84px;color:{NEGRO}">Dos tickets. Elegí uno.</div>
 <div style="position:absolute;left:96px;right:96px;top:540px;height:14px;background:{NEGRO};border-radius:7px"></div>
 {ticket(96, 'LO QUE SE VA', [('Algo que dura', '30 días'), ('El mes que viene', 'otra vez'), ('Lo que queda', 'nada')], 'Se terminó el 31/12', False, 2.6)}
 {ticket(554, 'LO QUE QUEDA', [('Tu web, online', '365 días'), ('Te encuentran en', 'Google'), ('Precios y WhatsApp', 'a un clic')], 'Trabaja todo 2027', True, 4.6)}
 <div data-sticker="7.0" data-rot="5" data-shake="7.0" style="position:absolute;left:640px;top:1440px;background:{VERDE};color:{NEGRO};font-weight:900;font-size:46px;padding:14px 34px;border-radius:18px">Este ✓</div></div>
<div data-cover="10.4" style="position:absolute;inset:0;background:{NEGRO}"></div>
<div class="c k" data-in="10.5" style="top:290px;color:{VERDE}">DISEÑO WEB PARA NEGOCIOS</div>
<div class="c" data-in="10.6" style="top:360px;display:flex;flex-direction:column;gap:26px">
 <div style="background:#1E1E21;border-radius:28px;padding:30px 40px"><div style="font-size:32px;color:{GRIS_D};font-weight:600">Landing page</div><div class="d" style="font-size:84px;color:{CREMA}">7 días hábiles</div></div>
 <div style="background:#1E1E21;border-radius:28px;padding:30px 40px"><div style="font-size:32px;color:{GRIS_D};font-weight:600">Rediseño de tu web</div><div class="d" style="font-size:84px;color:{CREMA}">desde $197.000*</div></div></div>
<div class="c" data-in="10.9" style="top:850px;font-size:28px;color:{GRIS_D};line-height:1.35">*Precio publicado en triweb.com.ar al 2/11/2026. Mirá los actualizados en la web.</div>
{cta_block(11.1, CREMA, GRIS_D, VERDE, NEGRO, 1010)}
''', CREMA)

# ===== D · Domingo 20/12 · Edición de video · DETRÁS DE ESCENA / PROCESO: de 40 tomas a 12 segundos · breakbeat 125 bpm · 16 s =====
KEEP = {3, 9, 14, 22, 27, 35}
thumbs = ''
for i in range(40):
    r, c = divmod(i, 8)
    shade = ['#2A2A2E', '#3A3A3E', '#232326', '#333336'][(i*7) % 4]
    attr = f'data-glow="{4.6:.2f}"' if i in KEEP else f'data-dim="{2.8 + (i*13 % 34)*0.05:.2f}"'
    thumbs += (f'<div {attr} style="position:absolute;left:{c*114}px;top:{r*168}px;width:100px;height:154px;border-radius:14px;background:{shade};'
               f'display:flex;align-items:flex-end;padding:8px;font-size:18px;font-weight:700;color:{GRIS_D}">{i+1:02d}</div>')
clips = ''
W = [150, 110, 170, 120, 140, 98]
x = 0
for k, w in enumerate(W):
    clips += (f'<div data-pop="{6.6 + k*.25:.2f}" style="position:absolute;left:{x}px;top:0;width:{w-8}px;height:150px;border-radius:14px;'
              f'background:{VERDE if k == 0 else "#3A3A3E"};color:{NEGRO if k == 0 else CREMA};font-size:22px;font-weight:800;padding:10px">{["Gancho", "Producto", "Detalle", "Manos", "Local", "Cierre"][k]}</div>')
    x += w
beats = ''.join(f'<div data-pop="{8.2 + j*.24:.2f}" style="position:absolute;left:{j*111}px;top:-40px;width:6px;height:250px;background:{CREMA};opacity:.0;border-radius:3px"></div>' for j in range(8))
wave = ''.join(f'<div style="position:absolute;left:{j*22}px;bottom:0;width:12px;height:{20 + (j*37 % 70)}px;background:#5A5A5E;border-radius:6px"></div>' for j in range(40))
rD = scene(f'''
<div data-scene="0,2.4" style="position:absolute;inset:0">
 <div class="d o" style="position:absolute;left:96px;top:300px;font-size:290px;color:{CREMA}">40</div>
 <div class="c d" style="top:620px;font-size:120px">tomas.</div>
 <div class="d" data-punch=".35" data-shake=".35" style="position:absolute;left:96px;top:820px;font-size:290px;color:{VERDE}">12</div>
 <div class="c d" data-punch=".35" style="top:1140px;font-size:120px">segundos.</div>
 <div class="c" data-in="1.2" style="top:1340px;font-size:44px;color:{GRIS_D}">Así editamos un reel ↓</div></div>
<div data-scene="2.4,6.2" style="position:absolute;inset:0">
 <div class="c k" style="top:250px;color:{VERDE}">PASO 1 · ELEGIR</div>
 <div class="c d" style="top:310px;font-size:84px">De <span data-count="2.8,4.6,40,6">40</span> tomas quedan las mejores.</div>
 <div style="position:absolute;left:84px;top:560px;width:912px;height:840px">{thumbs}</div></div>
<div data-scene="6.2,10.2" style="position:absolute;inset:0">
 <div class="c k" style="top:250px;color:{VERDE}">PASO 2 · ORDENAR AL RITMO</div>
 <div class="c d" style="top:310px;font-size:84px">El gancho primero. Cada corte, en un golpe.</div>
 <div style="position:absolute;left:96px;right:96px;top:720px;height:560px;background:#18181A;border-radius:30px"></div>
 <div style="position:absolute;left:150px;top:800px;width:780px;height:150px">{clips}</div>
 <div style="position:absolute;left:150px;top:800px;width:780px;height:150px">{beats}</div>
 <div style="position:absolute;left:150px;top:1010px;width:880px;height:110px">{wave}</div>
 <div data-left="6.4,13.9;10.0,85" style="position:absolute;top:760px;width:8px;height:400px;margin-left:-4px;background:{VERDE};border-radius:4px"></div>
 <div class="c" data-in="8.2" style="top:1330px;font-size:40px;color:{GRIS_D}">De 40 minutos de video a 12 segundos que se miran enteros.</div></div>
<div data-scene="10.2,12.8" style="position:absolute;inset:0">
 <div class="c k" style="top:250px;color:{VERDE}">PASO 3 · TEXTO Y MARCA</div>
 <div style="position:absolute;left:300px;top:340px;width:480px;height:850px;border-radius:56px;background:#111;padding:14px;box-shadow:0 0 0 4px #2A2A2E">
  <div style="position:relative;width:100%;height:100%;border-radius:44px;overflow:hidden;background:linear-gradient(160deg,#3A3A3E,#18181A)">
   <div data-kb="10.2,12.8,1,1.12" style="position:absolute;left:60px;top:220px;width:330px;height:330px;border-radius:50%;background:#2A2A2E"></div>
   <div class="d stw" data-words="10.5,.14" style="position:absolute;left:20px;right:20px;top:470px;font-size:44px;color:{NEGRO};text-align:center">Lo más pedido del año</div>
   <div data-pop="11.6" style="position:absolute;right:26px;top:26px">{mark_svg(CREMA, 64)}</div></div></div>
 <div class="c" data-in="11.0" style="top:1260px;font-size:40px;color:{GRIS_D};text-align:center">Subtítulos grandes, colores de tu marca, música.</div></div>
<div data-cover="12.8" style="position:absolute;inset:0;background:{CREMA}"></div>
<div class="c d" data-punch="12.95" data-shake="12.95" style="top:340px;font-size:116px;color:{NEGRO}">Vos grabás. Nosotros <span class="hl">editamos</span>.</div>
<div class="c" data-in="13.3" style="top:740px;font-size:40px;color:{GRIS};line-height:1.4">Mandanos tus tomas y las convertimos en reels con tu marca.</div>
{cta_block(13.5, NEGRO, GRIS, NEGRO, CREMA, 1000)}
''', NEGRO)

REELS = {  # nombre: (html, duración, segundo de portada)
    'te-buscan-86': (rA, 14.0, 2.5),
    'dame-una-senal': (rB, 12.5, 0.5),
    'aguinaldo-tickets': (rC, 15.0, 1.5),
    'de-40-tomas-a-12-segundos': (rD, 16.0, 1.5),
}

def make(name):
    html, secs, cover = REELS[name]
    d = OUT / name; fr = d / 'frames'; shutil.rmtree(fr, ignore_errors=True); fr.mkdir(parents=True)
    h = d / 'reel.html'; h.write_text(html)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto(h.resolve().as_uri()); pg.wait_for_timeout(900)
        for i in range(int(secs * FPS)):
            pg.evaluate(f'render({i/FPS})')
            pg.screenshot(path=str(fr / f'{i:04d}.jpg'), type='jpeg', quality=90, clip={'x': 0, 'y': 0, 'width': 1080, 'height': 1920})
        b.close()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(fr / '%04d.jpg'),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-crf', '20', '-movflags', '+faststart', str(d / 'video.mp4')], check=True)
    shutil.copy(fr / f'{int(FPS*cover):04d}.jpg', d / f'triweb-{name}-portada.jpg')
    for s in [x/2 for x in range(0, int(secs*2))]:
        shutil.copy(fr / f'{int(s*FPS):04d}.jpg', d / f'check-{s:04.1f}.jpg')
    shutil.rmtree(fr); print('ok', name)

def snap(name, times):
    """Capturas rápidas para revisar el diseño sin renderizar todo el video."""
    html = REELS[name][0]; d = OUT / name; d.mkdir(parents=True, exist_ok=True); h = d / 'reel.html'; h.write_text(html)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto(h.resolve().as_uri()); pg.wait_for_timeout(900)
        for t in times:
            pg.evaluate(f'render({t})'); pg.screenshot(path=str(d / f'snap-{t:04.1f}.jpg'), type='jpeg', quality=80)
        b.close()

if __name__ == '__main__':
    if sys.argv[1:2] == ['snap']:
        for n in REELS: snap(n, [0, 1.5, 3.5, 6.0, 8.5, 11.0, 13.8])
    else:
        for n in (sys.argv[1:] or REELS): make(n)
