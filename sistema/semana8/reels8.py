"""Semana del 7/12: 4 reels nuevos, cada uno con layout, ritmo y música propios.
A "Querido Papá Noel, mi talle es…" (etiquetas de ropa que cuelgan y se balancean) · B dato de Google: 23 % (gráfico de anillo que se llena)
C caso real Dalinger (capturas reales dentro de un celular con paneo y stickers de números) · D checklist de vacaciones (pasajes que se cortan por la línea punteada)."""
import sys, pathlib, subprocess, shutil
for p in ('', '/semana4', '/semana5', '/semana6', '/semana7'): sys.path.insert(0, '/home/claude/triweb' + p)
from kit import *
from reels4 import JS as JS4
from reels5 import JS_EXTRA
from reels6 import JS6
from reels7 import JS7, CSS as CSS7

OUT = pathlib.Path('/home/claude/triweb/semana8/out'); OUT.mkdir(parents=True, exist_ok=True)
FPS = 30
JS8 = """<script>
const _r7=render;
render=function(t){_r7(t);
 document.querySelectorAll('[data-swing]').forEach(el=>{const a=+el.dataset.swing,u=t-a;
   const ang=u<0?-70:u<.3?-70+70*ease(u/.3):18*Math.exp(-u*2.6)*Math.sin(u*9); el.style.transform=`rotate(${ang}deg)`; el.style.opacity=(t>=a?1:0)*out(el,t);});
 document.querySelectorAll('[data-ring]').forEach(el=>{const [a,b,v]=el.dataset.ring.split(',').map(Number),p=v*ease((t-a)/(b-a));
   el.style.strokeDasharray=`${p*10.05} 1005`;});
 document.querySelectorAll('[data-pan]').forEach(el=>{el.style.transform=`translateY(${kf(el.dataset.pan,t)}px)`;});
 document.querySelectorAll('[data-tear]').forEach(el=>{const a=+el.dataset.tear,p=ease((t-a)/.35);
   el.style.transform=`translate(${p*34}px,${p*16}px) rotate(${p*7}deg)`; el.style.opacity=1-cl((t-a-.25)/.3)*.0;});
 document.querySelectorAll('[data-fly]').forEach(el=>{const [a,dx,dy]=el.dataset.fly.split(',').map(Number),p=ease((t-a)/.45);
   el.style.transform=`translate(${(1-p)*dx}px,${(1-p)*dy}px) scale(${.6+.4*p})`; el.style.opacity=(t>=a?1:0)*out(el,t);});
};
render(0);
</script>"""
CSS = CSS7 + ' [data-swing],[data-fly]{opacity:0}'

def scene(inner, bg=NEGRO):
    return page(inner + JS4 + JS_EXTRA + JS6 + JS7 + JS8, 1080, 1920, '', extra_css=CSS + 'body{background:%s} #frame{background:%s;color:%s}' % (bg, bg, CREMA if bg == NEGRO else NEGRO))

def cta_block(a, fg, mut, pillbg, pillfg, top=1180):
    return (f'<div class="c" data-pop="{a}" style="top:{top}px;display:flex;align-items:center;justify-content:space-between">'
            f'<span class="pill" style="background:{pillbg};color:{pillfg};font-size:40px;padding:24px 44px"><b>Consultanos</b> · Trabajemos juntos</span>{mark_svg(fg, 116)}</div>'
            f'<div class="c" data-in="{a+.1}" style="top:{top+180}px;font-size:32px;color:{mut}">@triweb_73</div>')

# ===== A · Martes 08/12 (feriado) · Branding · POV / MEME DE TENDENCIA "Querido Papá Noel, mi talle es…" · etiquetas colgantes · pop navideño 116 bpm · 13 s =====
TALLES = [('S', 'Un logo que se lea hasta en chiquito.'),
          ('M', 'Los mismos colores en todo lo que publico.'),
          ('L', 'Una tipografía. No cinco.'),
          ('XL', 'Que me reconozcan sin leer mi nombre.')]
TT = [2.3, 4.2, 6.1, 8.0]
tagsA = ''
for i, ((s, w), a) in enumerate(zip(TALLES, TT)):
    b = TT[i+1] if i < 3 else 9.9
    dark = i == 3
    bg, fg, mu = (NEGRO, CREMA, GRIS_D) if dark else ('#FFFFFF', NEGRO, GRIS)
    tagsA += (f'<div data-scene="{a},{b}" style="position:absolute;inset:0">'
              f'<div data-swing="{a}" data-shake="{a+.3}" style="position:absolute;left:190px;top:420px;width:700px;height:1000px;transform-origin:350px -150px">'
              f'<div style="position:absolute;left:349px;top:-150px;width:3px;height:180px;background:{GRIS}"></div>'
              f'<div style="position:absolute;inset:0;background:{bg};color:{fg};border-radius:40px 40px 30px 30px;clip-path:polygon(25% 0,75% 0,100% 12%,100% 100%,0 100%,0 12%);padding:150px 70px 60px">'
              f'<div style="position:absolute;left:325px;top:40px;width:50px;height:50px;border-radius:25px;background:{CREMA};box-shadow:inset 0 0 0 6px {"#2A2A2E" if dark else "#D9D3C5"}"></div>'
              f'<div class="k" style="color:{mu};font-size:28px">TALLE</div>'
              f'<div class="d" style="font-size:300px;line-height:.9;margin-top:10px;{"color:" + VERDE if dark else ""}">{s}</div>'
              f'<div style="height:4px;background:{"#2A2A2E" if dark else "#E8E2D4"};margin:40px 0"></div>'
              f'<div style="font-size:58px;font-weight:800;line-height:1.12">{w}</div>'
              f'<div style="position:absolute;left:70px;bottom:50px;font-size:24px;font-weight:700;color:{mu};letter-spacing:.1em">100 % TU MARCA · NO ENCOGE</div></div>'
              f'</div></div>')
rA = scene(f'''
<div style="position:absolute;left:0;right:0;top:250px;height:14px;background:#C9C2B2;border-radius:7px"></div>
<div data-scene="0,2.3" style="position:absolute;inset:0">
 <div class="c d" data-words=".1,.16" style="top:420px;font-size:128px;color:{NEGRO}">Querido Papá Noel:</div>
 <div class="c d" data-punch="1.05" data-shake="1.05" style="top:760px;font-size:150px;color:{NEGRO}">mi talle es…</div>
 <div class="c" data-in="1.5" style="top:1120px;font-size:42px;color:{GRIS}">(lista de una marca que quiere crecer)</div></div>
{tagsA}
<div data-cover="9.9" style="position:absolute;inset:0;background:{NEGRO}"></div>
<div class="c d" data-punch="10.05" data-shake="10.05" style="top:380px;font-size:124px;color:{CREMA}">No viene en talles. Viene en <span class="hl">branding</span>.</div>
<div class="c" data-in="10.35" style="top:800px;font-size:42px;color:{GRIS_D};line-height:1.4">Logo, colores y tipografía que trabajan juntos.</div>
{cta_block(10.6, CREMA, GRIS_D, VERDE, NEGRO, 1020)}
''', CREMA)

# ===== B · Miércoles 09/12 · TRIAL_REEL · Web · DATO ÚTIL DE GOOGLE (23 %) · anillo que se llena + ficha vs. web · phonk 140 bpm · 14 s =====
def ficha(top, rows, bad=None, title='Tu ficha de Google', dark=False):
    bg, fg, mu = ('#1E1E21', CREMA, GRIS_D) if dark else ('#FFFFFF', NEGRO, GRIS)
    r = ''.join(f'<div style="display:flex;justify-content:space-between;padding:22px 0;border-top:3px solid {"#2A2A2E" if dark else "#EEE8DA"};font-size:38px">'
                f'<span style="color:{mu};font-weight:600">{k}</span><b>{v}</b></div>' for k, v in rows)
    return (f'<div style="position:absolute;left:96px;right:96px;top:{top}px;background:{bg};color:{fg};border-radius:36px;padding:36px 44px">'
            f'<div style="font-size:30px;font-weight:800;letter-spacing:.06em;margin-bottom:16px">{title}</div>{r}</div>')
rB = scene(f'''
<div data-scene="0,2.4" style="position:absolute;inset:0">
 <div class="c k" data-pop="0" style="top:300px;color:{VERDE}">DATO ÚTIL · GOOGLE</div>
 <div class="c d" data-punch=".1" data-shake=".1" style="top:380px;font-size:120px">La IA de Google ya habla de tu negocio.</div>
 <div class="c d" data-punch="1.2" data-shake="1.2" style="top:900px;font-size:120px;color:{VERDE}">¿Qué dice?</div></div>
<div data-scene="2.4,6.6" style="position:absolute;inset:0">
 <svg style="position:absolute;left:190px;top:330px" width="700" height="700" viewBox="0 0 400 400">
  <circle cx="200" cy="200" r="160" fill="none" stroke="#2A2A2E" stroke-width="44"/>
  <circle data-ring="2.5,4.0,23" cx="200" cy="200" r="160" fill="none" stroke="{VERDE}" stroke-width="44" stroke-dasharray="0 1005" transform="rotate(-90 200 200)"/></svg>
 <div class="d" style="position:absolute;left:190px;width:700px;top:560px;text-align:center;font-size:220px"><span data-count="2.5,4.0,0,23">0</span><span style="font-size:120px">%</span></div>
 <div class="c d" data-in="3.9" style="top:1100px;font-size:62px;line-height:1.1">de las respuestas de IA de Google usan datos de fichas de negocio.</div>
 <div class="c" data-in="4.4" style="top:1420px;font-size:28px;color:{GRIS_D}">Estudio de Adentity sobre AI Overviews y Modo IA (julio de 2026).</div></div>
<div data-scene="6.6,10.6" style="position:absolute;inset:0">
 <div class="c d" data-punch="6.6" data-shake="6.6" style="top:260px;font-size:92px">Si tu web dice una cosa y tu ficha otra…</div>
 <div data-fly="7.0,-700,0">{ficha(560, [('Horario', 'Lun a Vie 9 a 18'), ('WhatsApp', '11 5555-0000')], title='TU WEB', dark=True)}</div>
 <div data-fly="7.4,700,0">{ficha(950, [('Horario', 'Lun a Sáb 8 a 20'), ('WhatsApp', '11 4444-0000')], title='TU FICHA DE GOOGLE')}</div>
 <div data-sticker="8.1" data-rot="-8" data-shake="8.1" style="position:absolute;left:640px;top:820px;background:{CREMA};color:{NEGRO};font-weight:900;font-size:48px;padding:12px 30px;border-radius:16px">¿Cuál es?</div>
 <div class="c" data-in="8.6" style="top:1400px;font-size:44px;color:{GRIS_D}">…la IA duda. Y tu cliente también.</div>
 <div class="c" data-in="9.0" style="top:1500px;font-size:26px;color:#5A5A5E">Datos de ejemplo.</div></div>
<div data-cover="10.6" style="position:absolute;inset:0;background:{CREMA}"></div>
<div class="c k" data-in="10.7" style="top:300px;color:{VERDE_TXT}">QUÉ HACER HOY</div>
<div class="c d" data-punch="10.75" data-shake="10.75" style="top:370px;font-size:96px;color:{NEGRO}">Mismos horarios, servicios y teléfono en tu <span class="hl">web</span> y en tu ficha.</div>
<div class="c" data-in="11.1" style="top:850px;font-size:40px;color:{GRIS}">Diseño web para negocios · triweb.com.ar</div>
{cta_block(11.3, NEGRO, GRIS, NEGRO, CREMA, 1020)}
''', NEGRO)

# ===== C · Jueves 10/12 · Community manager · CASO REAL Dalinger (datos al 2/11/2026) · celular con capturas reales · cuarteto 128 bpm · 16 s =====
S8 = str(OUT) + '/'
def phone(inner, left=190, top=380, w=700, h=1240):
    return (f'<div style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;border-radius:70px;background:#111;padding:18px;box-shadow:0 0 0 4px #2A2A2E">'
            f'<div style="position:relative;width:100%;height:100%;border-radius:54px;overflow:hidden;background:#FFF">{inner}</div></div>')
rC = scene(f'''
<div data-scene="0,2.2" style="position:absolute;inset:0">
 <div class="c" data-pop="0" style="top:300px"><span class="pill" style="background:{VERDE};color:{NEGRO};font-size:34px">CASO REAL · COMMUNITY MANAGER</span></div>
 <div class="c d" data-words=".15,.11" style="top:430px;font-size:118px">Un año llevando el Instagram de una agencia de autos.</div></div>
<div data-in="2.2" data-out="12.0" style="position:absolute;inset:0">
 <div class="c k" style="top:240px;color:{GRIS_D}">DALINGER AUTOMOTORES · DATOS AL 2/11/2026</div>
 {phone(f'<div data-pan="2.2,0;9.0,0;9.8,-462"><img src="{S8}dal-perfil.png" style="width:100%;display:block"><img src="{S8}dal-feed-top.png" style="width:100%;display:block"></div>')}
 <div data-sticker="3.0" data-rot="-5" data-out="5.9" data-shake="3.0" style="position:absolute;left:60px;top:500px;background:{NEGRO};color:{CREMA};border:4px solid {VERDE};border-radius:28px;padding:22px 34px"><div class="d" style="font-size:96px">4.461</div><div style="font-size:30px;font-weight:700">seguidores</div></div>
 <div data-sticker="3.9" data-rot="4" data-out="5.9" data-shake="3.9" style="position:absolute;right:50px;top:860px;background:{CREMA};color:{NEGRO};border-radius:28px;padding:22px 34px"><div class="d" style="font-size:96px">1.582</div><div style="font-size:30px;font-weight:700">publicaciones</div></div>
 <div data-sticker="6.5" data-rot="-3" data-out="9.0" data-shake="6.5" style="position:absolute;left:50px;right:50px;top:1180px;background:{VERDE};color:{NEGRO};border-radius:28px;padding:26px 36px"><div class="d" style="font-size:100px">275,3 mil</div><div style="font-size:32px;font-weight:700">visualizaciones en los últimos 30 días</div></div>
 <div data-sticker="10.0" data-rot="3" data-out="12.0" data-shake="10.0" style="position:absolute;left:60px;right:60px;top:1450px;background:{NEGRO};color:{CREMA};border-radius:28px;padding:24px 34px;font-size:40px;font-weight:800;line-height:1.2">Cada auto con su placa: año, kilómetros, transmisión.</div>
</div>
<div data-cover="12.0" style="position:absolute;inset:0;background:{CREMA}"></div>
<div class="c k" data-in="12.1" style="top:300px;color:{VERDE_TXT}">EL PRIMER AÑO</div>
<div class="d o" data-punch="12.15" data-shake="12.15" style="position:absolute;left:70px;top:350px;font-size:280px;color:{NEGRO};-webkit-text-stroke:7px {NEGRO}">+1.500</div>
<div class="c d" data-in="12.4" style="top:700px;font-size:100px;color:{NEGRO}">seguidores <span class="hl">nuevos</span>.</div>
<div class="c" data-in="12.6" style="top:880px;font-size:38px;color:{GRIS}">Publicando todos los días, con diseño propio.</div>
{cta_block(12.8, NEGRO, GRIS, NEGRO, CREMA, 1040)}
''', NEGRO)

# ===== D · Domingo 13/12 · Web · CHECKLIST GUARDABLE: antes de irte de vacaciones · pasajes que se cortan · reggae 80 bpm · 16 s =====
ITEMS = [('Horario de vacaciones', 'Arriba de todo en tu web y en tu ficha de Google.'),
         ('Respuesta automática', 'En WhatsApp e Instagram: cuándo volvés y cómo pedir.'),
         ('Fecha de vuelta, bien clara', '“Volvemos el lunes 12/1.” Sin vueltas.'),
         ('Algo que siga vendiendo', 'Un catálogo o formulario que tome pedidos mientras no estás.'),
         ('Precios de enero cargados', 'Que nadie se entere del aumento por mensaje.')]
DT = [2.4, 4.2, 6.0, 7.8, 9.6]
def ticket(i, top, t, s):
    return (f'<div style="position:absolute;left:70px;right:70px;top:{top}px;height:200px">'
            f'<div style="position:absolute;left:0;width:700px;top:0;bottom:0;background:#FFFFFF;color:{NEGRO};border-radius:26px 0 0 26px;padding:28px 36px">'
            f'<div class="k" style="font-size:22px;color:{GRIS}">PASAJE {i+1:02d} · DESTINO: VACACIONES</div>'
            f'<div style="font-size:44px;font-weight:800;margin-top:10px">{t}</div><div style="font-size:28px;color:{GRIS};margin-top:6px;line-height:1.25">{s}</div></div>'
            f'<div style="position:absolute;left:700px;top:10px;bottom:10px;border-left:5px dashed #C9C2B2"></div>'
            f'<div data-tear="{DT[i]+.5:.2f}" style="position:absolute;left:705px;right:0;top:0;bottom:0;background:{VERDE};color:{NEGRO};border-radius:0 26px 26px 0;display:flex;flex-direction:column;align-items:center;justify-content:center">'
            f'<div class="d" style="font-size:90px">✓</div><div style="font-size:22px;font-weight:800;letter-spacing:.1em">LISTO</div></div></div>')
ticketsD = ''.join(f'<div data-swipe="{DT[i]}" data-shake="{DT[i]+.5:.2f}">{ticket(i, 420+i*230, *it)}</div>' for i, it in enumerate(ITEMS))
rD = scene(f'''
<div data-scene="0,2.4" style="position:absolute;inset:0">
 <div data-sticker="0" data-rot="-4" style="position:absolute;left:96px;top:330px;background:{VERDE};color:{NEGRO};font-weight:900;font-size:42px;padding:10px 28px;border-radius:14px;letter-spacing:.06em">GUARDALO</div>
 <div class="c d" data-words=".2,.1" style="top:470px;font-size:124px;color:{NEGRO}">Antes de irte de vacaciones, dejá esto listo.</div></div>
<div class="c k" data-in="2.4" data-out="12.0" style="top:290px;color:{VERDE_TXT}">CHECKLIST · 5 PASAJES</div>
<div data-out="12.0" style="position:absolute;inset:0">{ticketsD}</div>
<div data-cover="12.0" style="position:absolute;inset:0;background:{NEGRO}"></div>
<div class="c d" data-punch="12.15" data-shake="12.15" style="top:380px;font-size:116px;color:{CREMA}">Vos descansás. Tu <span class="hl">web</span> sigue atendiendo.</div>
<div class="c" data-in="12.45" style="top:820px;font-size:40px;color:{GRIS_D};line-height:1.4">Mandáselo a alguien que se va de vacaciones. Planes en triweb.com.ar</div>
{cta_block(12.7, CREMA, GRIS_D, VERDE, NEGRO, 1060)}
''', CREMA)

REELS = {  # nombre: (html, duración, segundo de portada)
    'querido-papa-noel': (rA, 13.0, 1.6),
    'google-23': (rB, 14.0, 4.6),
    'caso-dalinger-reel': (rC, 16.0, 4.5),
    'vacaciones-checklist': (rD, 16.0, 11.5),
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
    for s in [x/2 for x in range(1, int(secs*2))]:
        shutil.copy(fr / f'{int(s*FPS):04d}.jpg', d / f'check-{s:04.1f}.jpg')
    shutil.rmtree(fr); print('ok', name)

if __name__ == '__main__':
    for n in (sys.argv[1:] or REELS): make(n)
