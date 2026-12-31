"""Semana del 4 al 10/1/2027: 4 reels nuevos, cada uno con layout, ritmo y música propios.
A (lun 4/1) tutorial 3 pasos "Rutina de enero para tu web": app de gimnasio, aro-cronómetro que se llena, series que se completan con golpe · rock de estadio (stomp-stomp-clap)
B (mar 5/1, TRIAL_REEL) meme "Ahora no, mi amor" (Not right now, honey): foto recortada de playa que se abre y revela el celular lleno de mensajes · lounge de vibráfono con scratch
C (jue 7/1) error común + corrección: tu logo en la foto de perfil (pantalla partida ASÍ NO / ASÍ SÍ con barrido, lupa al tamaño real) · merengue
D (sáb 9/1) detrás de escena: así nace una web, del WhatsApp al "publicado" (un solo navegador que se va armando: wireframe dibujado → diseño → online) · afrobeat
El gancho se ve completo desde el primer cuadro."""
import sys, pathlib
for p in ('', '/semana4', '/semana5', '/semana6', '/semana7', '/semana8', '/semana9', '/semana10', '/semana11'): sys.path.insert(0, '/home/claude/triweb' + p)
from kit import *
import reels9 as R9
OUT = pathlib.Path('/home/claude/triweb/semana12/out'); OUT.mkdir(parents=True, exist_ok=True)
R9.OUT = OUT
JS12 = """<script>
const _r12=render;
render=function(t){_r12(t);
 document.querySelectorAll('[data-zo]').forEach(el=>{const [a,d,s0,ox,oy]=el.dataset.zo.split(',').map(Number),p=ease((t-a)/d);
   el.style.transformOrigin=ox+'% '+oy+'%'; el.style.transform=`scale(${s0+(1-s0)*p})`;});
 document.querySelectorAll('[data-vis]').forEach(el=>{const [a,b]=el.dataset.vis.split(',').map(Number); el.style.opacity=(t>=a&&t<b)?1:0;});
 document.querySelectorAll('[data-fillc]').forEach(el=>{const a=+el.dataset.fillc,p=ease((t-a)/.35); el.style.opacity=p;});
 document.querySelectorAll('[data-bounce]').forEach(el=>{const ts=el.dataset.bounce.split(';').map(Number); let s=1;
   ts.forEach(a=>{const u=t-a; if(u>=0&&u<.25) s=Math.max(s,1+.18*Math.sin(Math.PI*u/.25));}); el.style.transform=`scale(${s})`;});
 document.querySelectorAll('[data-dr]').forEach(el=>{const [a,d]=el.dataset.dr.split(',').map(Number),L=el.getTotalLength(); el.style.strokeDasharray=L; el.style.strokeDashoffset=L*(1-cl((t-a)/d));});
 document.querySelectorAll('[data-gx]').forEach(el=>{const a=+el.dataset.gx,p=ease((t-a)/.3); el.style.transformOrigin='left center'; el.style.transform=`scaleX(${Math.max(0,p)})`;});
 document.querySelectorAll('[data-bubble]').forEach(el=>{const a=+el.dataset.bubble,p=back((t-a)/.25);
   el.style.opacity=t>=a?1:0; el.style.transform=`scale(${Math.max(0,p)})`;});
};
render(0);
</script>"""
def scene(inner, bg=NEGRO):
    h = R9.scene('<style>.d{line-height:1.06}.hl{display:inline-block;line-height:1;padding:0 .12em .05em} .o{color:transparent;-webkit-text-stroke:6px currentColor} [data-bubble]{opacity:0;transform-origin:0 100%}</style>' + inner, bg)
    i = h.rfind('</div></body>'); return h[:i] + JS12 + h[i:]
cta_block = R9.cta_block

# ===== A · Lunes 4/1 · Web · TUTORIAL 3 PASOS: rutina de enero para tu web · app de gimnasio · rock de estadio 132 bpm · 15.5 s =====
B_A = 60/132
EJ = [('Buscate en Google como cliente.', 'Escribí tu rubro + tu barrio. ¿Aparecés con nombre, fotos y horario?', 'Si no, hay que cargar tu ficha y enlazarla a tu web.'),
      ('Abrí tu web en el celu, sin wifi.', 'Contá hasta 3. ¿Ya se ve lo importante?', 'Si no, sobran fotos pesadas o pasos de más.'),
      ('Leé tu primera línea en voz alta.', '¿Dice qué hacés y dónde, sin vueltas?', 'Si no, cambiala hoy: es lo primero que se lee.')]
TA = [2.6, 5.9, 9.2]
def ring(a, b, size=300):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 360 360" style="position:absolute;right:96px;top:300px">'
            f'<circle cx="180" cy="180" r="160" fill="none" stroke="#2A2A2E" stroke-width="26"/>'
            f'<circle data-ring="{a},{b},100" cx="180" cy="180" r="160" fill="none" stroke="{VERDE}" stroke-width="26" stroke-linecap="round" transform="rotate(-90 180 180)" style="stroke-dasharray:0 1005"/></svg>')
def ejercicio(i, a, b):
    t, s, fix = EJ[i]
    reps = ''.join(f'<div style="flex:1;height:30px;border-radius:15px;background:#2A2A2E;overflow:hidden"><div data-gx="{a+.9+k*.55:.2f}" style="transform:scaleX(0);height:30px;background:{CREMA};border-radius:15px"></div></div>' for k in range(3))
    hits = ';'.join(f'{a+.9+k*.55+.3:.2f}' for k in range(3))
    return (f'<div data-scene="{a},{b}" style="position:absolute;inset:0">'
            f'<div class="k" style="position:absolute;left:96px;top:300px;color:{VERDE}">EJERCICIO {i+1} DE 3</div>'
            f'<div class="k" style="position:absolute;left:96px;top:350px;color:{GRIS_D}">10 MIN · SIN GIMNASIO</div>'
            f'{ring(a, b-.2)}'
            f'<div class="d" style="position:absolute;right:96px;top:300px;width:300px;height:300px;display:flex;align-items:center;justify-content:center;font-size:110px;color:{CREMA}" data-bounce="{hits}">{i+1}</div>'
            f'<div class="d" data-punch="{a}" style="position:absolute;left:96px;right:96px;top:650px;font-size:96px">{t}</div>'
            f'<div style="position:absolute;left:96px;right:96px;top:1000px;display:flex;gap:18px">{reps}</div>'
            f'<div style="position:absolute;left:96px;right:96px;top:1050px;display:flex;justify-content:space-between;font-size:26px;color:{GRIS_D};font-weight:700;letter-spacing:.1em"><span>SERIE 1</span><span>SERIE 2</span><span>SERIE 3</span></div>'
            f'<div data-in="{a+.6}" style="position:absolute;left:96px;right:96px;top:1140px;font-size:46px;line-height:1.3;color:{CREMA}">{s}</div>'
            f'<div data-in="{a+1.6}" style="position:absolute;left:96px;right:96px;top:1330px;font-size:38px;line-height:1.3;color:{GRIS_D}">{fix}</div></div>')
rA = scene(f'''
<div data-scene="0,{TA[0]}" style="position:absolute;inset:0">
 <div class="k" style="position:absolute;left:96px;top:300px;color:{VERDE}">DÍA 1 · ENERO</div>
 <div class="d" style="position:absolute;left:96px;right:96px;top:370px;font-size:150px">Rutina de enero para tu <span class="hl">web</span>.</div>
 <div style="position:absolute;left:96px;right:96px;top:900px;display:flex;gap:20px">
  <div style="flex:1;background:#1C1C1F;border-radius:26px;padding:34px"><div class="d" style="font-size:96px">3</div><div style="font-size:30px;color:{GRIS_D};margin-top:8px">ejercicios</div></div>
  <div style="flex:1;background:#1C1C1F;border-radius:26px;padding:34px"><div class="d" style="font-size:96px">10′</div><div style="font-size:30px;color:{GRIS_D};margin-top:8px">en total</div></div>
  <div style="flex:1;background:#1C1C1F;border-radius:26px;padding:34px"><div class="d" style="font-size:96px">0</div><div style="font-size:30px;color:{GRIS_D};margin-top:8px">pesos</div></div></div>
 <div class="c" data-in="1.2" style="top:1240px;font-size:44px;color:{GRIS_D}">Guardala y hacela hoy ↓</div></div>
{"".join(ejercicio(i, a, TA[i+1] if i < 2 else 12.5) for i, a in enumerate(TA))}
<div data-cover="12.5" style="position:absolute;inset:0;background:{CREMA}"></div>
<div class="c d" data-punch="12.65" data-shake="12.65" style="top:320px;font-size:112px;color:{NEGRO}">¿Alguno no pasó? La <span class="hl">entrenamos</span> nosotros.</div>
<div class="c" data-in="13.0" style="top:760px;font-size:42px;color:{GRIS};line-height:1.4">Diseño web para negocios: que aparezca, abra rápido y diga qué hacés. Planes en triweb.com.ar</div>
{cta_block(13.2, NEGRO, GRIS, NEGRO, CREMA, 1040)}
''', NEGRO)

# ===== B · Martes 5/1 · TRIAL_REEL · Web · MEME "Ahora no, mi amor" · foto recortada que se abre · lounge de vibráfono 96 bpm · 12 s =====
playa = (f'<div style="position:absolute;inset:0;background:linear-gradient(#F2ECDD 0%,#F2ECDD 55%,#8FB7B0 55%,#6E9E98 72%,#E4D3B0 72%,#D9C49C 100%)">'
         f'<div style="position:absolute;left:640px;top:120px;width:180px;height:180px;border-radius:90px;background:#F2C76B"></div>'
         + ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:8px;border-radius:4px;background:rgba(255,255,255,.55)"></div>' for x, y, w in ((80, 560, 220), (420, 610, 160), (700, 580, 240), (200, 660, 180)))
         + f'<div style="position:absolute;left:260px;top:520px;width:16px;height:420px;background:#6F6A60;transform:rotate(8deg);transform-origin:50% 0"></div>'
           f'<div style="position:absolute;left:60px;top:420px;width:460px;height:200px;border-radius:230px 230px 0 0;background:repeating-linear-gradient(90deg,{CREMA} 0 76px,#22C55E 76px 152px)"></div>'
           f'<div style="position:absolute;left:520px;top:820px;width:330px;height:60px;border-radius:30px;background:#B08B5A"></div>'
           f'<div style="position:absolute;left:560px;top:760px;width:120px;height:90px;border-radius:12px;background:{CREMA};transform:rotate(-6deg)"></div></div>')
MSJ = ['¿Están abiertos en enero?', '¿Precio?', 'Hola, ¿hacen envíos?', '¿Abren el sábado?', '¿Precio??', '¿Tienen web?', 'Hola!!! ¿Siguen trabajando?', '¿Cuánto sale?']
burb = ''.join(f'<div data-bubble="{3.4+i*.22:.2f}" style="position:absolute;left:{[40, 300, 80, 280, 60, 340, 40, 280][i]}px;top:{120+i*118}px;background:#FFFFFF;color:{NEGRO};border-radius:28px 28px 28px 6px;padding:20px 30px;font-size:34px;font-weight:600;box-shadow:0 8px 20px rgba(0,0,0,.18);white-space:nowrap">{m}</div>' for i, m in enumerate(MSJ))
celu = (f'<div style="position:absolute;left:190px;top:330px;width:700px;height:1240px;border-radius:70px;background:#1C1C1F;padding:26px">'
        f'<div style="position:relative;width:648px;height:1188px;border-radius:50px;overflow:hidden;background:#E4DFD2">'
        f'<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;transform:scale(.6);transform-origin:0 0">{playa}</div>'
        f'<div style="position:absolute;left:0;right:0;top:0;height:90px;display:flex;align-items:center;justify-content:space-between;padding:0 44px;font-size:28px;font-weight:700;color:{NEGRO}"><span>10:00</span><span>4G ▮▮▮</span></div>'
        f'{burb}'
        f'<div data-sticker="5.6" data-rot="-6" style="position:absolute;left:330px;top:40px;background:{NEGRO};color:{CREMA};font-weight:900;font-size:40px;padding:14px 28px;border-radius:40px">37 sin leer</div>'
        f'</div></div>')
rB = scene(f'''
<div style="position:absolute;inset:0;background:{NEGRO}"></div>
<div data-zo="2.4,.9,2.1,44,34" style="position:absolute;inset:0">{celu}
 <div data-in="3.2" style="position:absolute;left:96px;right:96px;top:1600px;font-size:34px;color:{GRIS_D};text-align:center">Tu celu en enero.</div></div>
<div data-vis="0,2.4" style="position:absolute;left:0;right:0;top:330px;text-align:center"><span class="k" style="background:{NEGRO};color:{CREMA};padding:14px 24px;border-radius:12px">MIS VACACIONES DE ENERO</span></div>
<div data-vis="0,2.4" class="c d" style="top:1180px;font-size:110px;color:{NEGRO};text-align:center;text-shadow:0 0 30px rgba(242,236,221,.7)">Desconexión total.</div>
<div data-vis="3.2,6.6" class="c d" data-punch="3.2" data-shake="3.25" style="top:150px;font-size:80px;color:{CREMA};text-align:center">Ahora no, mi amor.</div>
<div data-cover="6.6" style="position:absolute;inset:0;background:{CREMA}"></div>
<div data-vis="6.6,9.6" style="position:absolute;inset:0">
 <div class="c k" data-in="6.8" style="top:300px;color:{VERDE_TXT}">LO QUE TU WEB PUEDE CONTESTAR POR VOS</div>
 ''' + ''.join(f'<div data-fly="{7.0+i*.35:.2f},600,0" style="position:absolute;left:96px;right:96px;top:{400+i*190}px;background:#FFFFFF;border-radius:26px;padding:30px 40px;display:flex;justify-content:space-between;align-items:center;color:{NEGRO}"><span style="font-size:44px;font-weight:700">{q}</span><span style="font-size:34px;color:{GRIS}">{r}</span></div>' for i, (q, r) in enumerate([('Horario de enero', 'arriba de todo'), ('Precios', 'una sección'), ('Envíos y zonas', 'con mapa'), ('WhatsApp', 'mensaje ya armado'), ('“¿Tienen web?”', 'sí ✓')])) + f'''</div>
<div data-cover="9.6" style="position:absolute;inset:0;background:{NEGRO}"></div>
<div class="c d" data-punch="9.75" data-shake="9.75" style="top:320px;font-size:110px;color:{CREMA}">Vos de vacaciones. Tu web, <span class="hl">atendiendo</span>.</div>
<div class="c" data-in="10.0" style="top:760px;font-size:42px;color:{GRIS_D};line-height:1.4">Webs para negocios. Mirá cómo trabajamos en triweb.com.ar</div>
{cta_block(10.2, CREMA, GRIS_D, CREMA, NEGRO, 1000)}
''', CREMA)

# ===== C · Jueves 7/1 · Branding · ERROR COMÚN + CORRECCIÓN: tu logo en la foto de perfil · pantalla partida con barrido · merengue 130 bpm · 14.5 s =====
LOGO_H = lambda fs=64, w=900: (f'<div style="display:flex;align-items:center;gap:22px;width:{w}px;justify-content:center">'
                               f'<div style="width:{fs*1.6}px;height:{fs*1.6}px;border-radius:{fs*.8}px;background:#B08B5A;flex:none"></div>'
                               f'<div style="font-family:DejaVu Serif;font-size:{fs}px;letter-spacing:.06em;color:{NEGRO};white-space:nowrap">PANADERÍA ESPIGA</div></div>')
def perfil(inner, bg='#FFFFFF', size=360):
    return (f'<div style="width:{size}px;height:{size}px;border-radius:{size//2}px;background:{bg};overflow:hidden;display:flex;align-items:center;justify-content:center;border:6px solid #3A3A3E;flex:none">{inner}</div>')
iso_good = f'<div style="width:220px;height:220px;border-radius:110px;background:{CREMA};display:flex;align-items:center;justify-content:center;font-family:Inter Display;font-weight:800;font-size:150px;color:{NEGRO}">E</div>'
iso_thin = f'<div style="font-family:DejaVu Serif;font-size:48px;letter-spacing:.3em;color:#CFC8B8;text-align:center;line-height:1.3">PANADERÍA<br>ESPIGA<br><span style="font-size:22px">artesanal desde siempre · masa madre</span></div>'
ERR = [('Logo horizontal en un círculo.', perfil(f'<div style="transform:scale(.95)">{LOGO_H()}</div>'), 'Usá la versión corta: símbolo o inicial, centrada.', perfil(iso_good, '#B08B5A')),
       ('Letras finitas y una frase abajo.', perfil(iso_thin, '#FFFFFF'), 'A 110 px solo se lee lo grueso. Sacá la frase.', perfil(f'<div style="font-family:Inter Display;font-weight:800;font-size:96px;color:{NEGRO};letter-spacing:-.03em">Espiga</div>', '#FFFFFF')),
       ('Fondo blanco sobre fondo blanco.', perfil(f'<div style="font-family:Inter Display;font-weight:800;font-size:150px;color:#E9E5DB">E</div>', '#FFFFFF'), 'Poné el color de tu marca de fondo.', perfil(f'<div style="font-family:Inter Display;font-weight:800;font-size:170px;color:{CREMA}">E</div>', '#B08B5A'))]
TC = [2.4, 6.2, 10.0]
def split(i, a, b):
    e, bad, fix, good = ERR[i]
    return (f'<div data-scene="{a},{b}" style="position:absolute;inset:0">'
            f'<div style="position:absolute;left:0;right:0;top:0;height:960px;background:{NEGRO}"></div>'
            f'<div class="k" style="position:absolute;left:96px;top:290px;color:{GRIS_D}">ERROR {i+1} DE 3 · ASÍ NO</div>'
            f'<div class="d" data-punch="{a}" style="position:absolute;left:96px;width:520px;top:350px;font-size:64px;color:{CREMA}">{e}</div>'
            f'<div data-pop="{a+.15}" style="position:absolute;right:80px;top:330px">{bad}</div>'
            f'<div data-pop="{a+.5}" style="position:absolute;left:96px;top:800px;width:90px;height:90px;border-radius:45px;background:#3A3A3E;color:{CREMA};font-size:60px;font-weight:900;display:flex;align-items:center;justify-content:center">✕</div>'
            f'<div data-wipe="{a+1.5}" style="position:absolute;left:0;right:0;top:960px;height:960px;background:{CREMA}">'
            f'<div class="k" style="position:absolute;left:96px;top:60px;color:{VERDE_TXT}">ASÍ SÍ</div>'
            f'<div class="d" style="position:absolute;left:96px;width:520px;top:120px;font-size:60px;color:{NEGRO}">{fix}</div>'
            f'<div data-pop="{a+1.85}" data-shake="{a+1.85}" style="position:absolute;right:80px;top:60px">{good}</div>'
            f'<div data-pop="{a+2.1}" style="position:absolute;left:96px;top:470px;width:90px;height:90px;border-radius:45px;background:{VERDE};color:{NEGRO};font-size:56px;font-weight:900;display:flex;align-items:center;justify-content:center">✓</div></div></div>')
LOGO_SMALL = f'<div style="transform:scale(.33)">{LOGO_H()}</div>'
# gancho: el perfil de Instagram con el logo cortado, a tamaño real (lupa)
gancho = (f'<div style="position:absolute;left:96px;right:96px;top:760px;height:560px;background:#FFFFFF;border-radius:30px;padding:40px;color:{NEGRO}">'
          f'<div style="display:flex;align-items:center;gap:40px">{perfil(LOGO_SMALL, "#FFFFFF", 150)}'
          f'<div style="display:flex;gap:44px;font-size:30px;text-align:center"><div><b style="font-size:38px">214</b><br>posts</div><div><b style="font-size:38px">1.020</b><br>seguidores</div><div><b style="font-size:38px">180</b><br>seguidos</div></div></div>'
          f'<div style="font-size:30px;font-weight:700;margin-top:26px">panaderia.espiga</div><div style="font-size:28px;color:{GRIS};margin-top:6px">Perfil de ejemplo</div>'
          f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:30px">' + ''.join(f'<div style="height:150px;background:{c}"></div>' for c in ('#E4DFD2', '#CFC8B8', '#D9D3C5')) + '</div></div>'
          f'<div style="position:absolute;left:96px;top:745px;width:230px;height:230px;border:10px solid {VERDE};border-radius:115px"></div>')
rC = scene(f'''
<div data-scene="0,{TC[0]}" style="position:absolute;inset:0">
 <div class="k" style="position:absolute;left:96px;top:300px;color:{GRIS_D}">EL ERROR MÁS COMÚN DE INSTAGRAM</div>
 <div class="d" style="position:absolute;left:96px;right:96px;top:360px;font-size:118px">Tu logo no entra en tu <span class="hl">foto de perfil</span>.</div>
 {gancho}
 <div class="c" data-in="1.0" style="top:1400px;font-size:40px;color:{GRIS_D}">3 errores y cómo arreglarlos ↓</div></div>
{"".join(split(i, a, TC[i+1] if i < 2 else 12.0) for i, a in enumerate(TC))}
<div data-cover="12.0" style="position:absolute;inset:0;background:{NEGRO}"></div>
<div class="c d" data-punch="12.15" data-shake="12.15" style="top:320px;font-size:112px;color:{CREMA}">Tu marca, en <span class="hl">todos</span> los tamaños.</div>
<div class="c" data-in="12.45" style="top:700px;font-size:42px;color:{GRIS_D};line-height:1.4">Branding con versión horizontal, corta y para perfil. Marca de ejemplo.</div>
{cta_block(12.6, CREMA, GRIS_D, CREMA, NEGRO, 980)}
''', NEGRO)

# ===== D · Sábado 9/1 · Web · DETRÁS DE ESCENA: así nace una web (del WhatsApp al "publicado") · un navegador que se arma · afrobeat 108 bpm · 16 s =====
TD = [2.4, 5.0, 8.0, 11.0]  # mensaje, preguntas, wireframe, diseño ; 13.4 publicado
def rect(x, y, w, h, a, r=14):
    L = 2*(w+h)
    return f'<path data-dr="{a:.2f},.5" d="M{x} {y} h{w} v{h} h{-w} Z" fill="none" stroke="{CREMA}" stroke-width="5" stroke-linejoin="round" style="stroke-dasharray:{L};stroke-dashoffset:{L}"/>'
WF = [(40, 40, 230, 40), (560, 40, 200, 40), (40, 130, 720, 250), (40, 410, 340, 200), (420, 410, 340, 200), (40, 640, 720, 90)]
wire = (f'<svg width="800" height="760" style="position:absolute;left:0;top:0">' + ''.join(rect(x, y, w, h, TD[2]+.2+i*.3) for i, (x, y, w, h) in enumerate(WF)) +
        f'<line data-dr="{TD[2]+.5:.2f},.4" x1="40" y1="130" x2="760" y2="380" stroke="#6F6A60" stroke-width="4"/><line data-dr="{TD[2]+.5:.2f},.4" x1="760" y1="130" x2="40" y2="380" stroke="#6F6A60" stroke-width="4"/></svg>')
diseno = (f'<div data-fillc="{TD[3]+.2}" style="position:absolute;inset:0;opacity:0;background:{CREMA};color:{NEGRO}">'
          f'<div style="position:absolute;left:40px;top:40px;display:flex;align-items:center;gap:12px;font-family:Inter Display;font-weight:800;font-size:34px"><div style="width:40px;height:40px;border-radius:10px;background:{NEGRO}"></div>Taller Sur</div>'
          f'<div style="position:absolute;left:560px;top:40px;width:200px;height:48px;border-radius:24px;background:{NEGRO};color:{CREMA};font-size:22px;font-weight:700;display:flex;align-items:center;justify-content:center">Turnos</div>'
          f'<div style="position:absolute;left:40px;top:130px;width:720px;height:250px;border-radius:14px;background:#1C1C1F;color:{CREMA};padding:36px"><div style="font-family:Inter Display;font-weight:800;font-size:54px;line-height:1">Service y frenos<br>en Lanús.</div><div style="margin-top:22px;display:inline-block;background:{VERDE};color:{NEGRO};font-weight:800;font-size:24px;padding:12px 26px;border-radius:24px">Pedí turno por WhatsApp</div></div>'
          f'<div style="position:absolute;left:40px;top:410px;width:340px;height:200px;border-radius:14px;background:#E4DFD2;padding:26px;font-size:26px;font-weight:700">Service<br><span style="font-weight:400;color:{GRIS}">qué incluye</span></div>'
          f'<div style="position:absolute;left:420px;top:410px;width:340px;height:200px;border-radius:14px;background:#E4DFD2;padding:26px;font-size:26px;font-weight:700">Frenos<br><span style="font-weight:400;color:{GRIS}">qué incluye</span></div>'
          f'<div style="position:absolute;left:40px;top:640px;width:720px;height:90px;border-radius:14px;background:{NEGRO};color:{GRIS_D};font-size:22px;display:flex;align-items:center;padding-left:30px">Horarios · Cómo llegar · WhatsApp</div></div>')
nav = (f'<div style="position:absolute;left:140px;top:640px;width:800px;height:830px;border-radius:30px;background:#1C1C1F;overflow:hidden;border:4px solid #3A3A3E">'
       f'<div style="height:70px;background:#2A2A2E;display:flex;align-items:center;gap:12px;padding:0 24px">' + ''.join('<div style="width:16px;height:16px;border-radius:8px;background:#6F6A60"></div>' for _ in range(3)) +
       f'<div style="margin-left:16px;flex:1;height:38px;border-radius:19px;background:#1C1C1F;font-size:22px;color:{GRIS_D};display:flex;align-items:center;padding-left:22px">tallersur.com.ar <span data-in="{13.4}" style="margin-left:12px;color:{VERDE}">● en línea</span></div></div>'
       f'<div style="position:relative;height:760px">{wire}{diseno}</div></div>')
chat = (f'<div style="position:absolute;left:140px;top:640px;width:800px">'
        f'<div data-bubble="{TD[0]+.2}" style="display:inline-block;background:#FFFFFF;color:{NEGRO};border-radius:30px 30px 30px 6px;padding:26px 34px;font-size:40px;font-weight:600">Hola, quiero una web para mi taller 🔧</div>'
        f'<div style="font-size:24px;color:{GRIS_D};margin-top:12px">10:14</div></div>')
preg = ''.join(f'<div data-bubble="{TD[1]+.2+i*.55:.2f}" style="position:absolute;right:140px;top:{640+i*150}px;background:{VERDE};color:{NEGRO};border-radius:30px 30px 6px 30px;padding:24px 32px;font-size:36px;font-weight:700;transform-origin:100% 100%">{q}</div>' for i, q in enumerate(['¿Qué hacés y en qué zona?', '¿Quién es tu cliente ideal?', '¿Qué querés que haga: llamar, escribir, pedir turno?']))
cap = lambda a, b, k, t: (f'<div data-scene="{a},{b}" style="position:absolute;inset:0"><div class="k" style="position:absolute;left:96px;top:290px;color:{VERDE}">{k}</div>'
                          f'<div class="d" data-words="{a},.09" style="position:absolute;left:96px;right:96px;top:350px;font-size:88px">{t}</div></div>')
rD = scene(f'''
<div data-scene="0,{TD[0]}" style="position:absolute;inset:0">
 <div style="position:absolute;inset:0;background:{CREMA}"></div>
 <div class="k" style="position:absolute;left:96px;top:300px;color:{VERDE_TXT}">DETRÁS DE ESCENA · TRIWEB</div>
 <div class="d" style="position:absolute;left:96px;right:96px;top:360px;font-size:136px;color:{NEGRO}">Así nace una web. Del <span class="hl">WhatsApp</span> al “publicado”.</div>
 <div style="position:absolute;left:96px;right:96px;top:1080px;display:flex;gap:14px">''' + ''.join(f'<div style="flex:1;height:12px;border-radius:6px;background:{"#CFC8B8"}"></div>' for _ in range(5)) + f'''</div>
 <div class="c" style="top:1130px;font-size:30px;color:{GRIS};display:flex;justify-content:space-between"><span>mensaje</span><span>preguntas</span><span>boceto</span><span>diseño</span><span>online</span></div></div>
{cap(TD[0], TD[1], '1 · EL MENSAJE', 'Todo empieza con un mensaje.')}
<div data-vis="{TD[0]},{TD[1]}">{chat}</div>
{cap(TD[1], TD[2], '2 · LAS PREGUNTAS', 'Antes de diseñar, preguntamos.')}
<div data-vis="{TD[1]},{TD[2]}">{preg}</div>
{cap(TD[2], TD[3], '3 · EL BOCETO', 'Primero, cajas. Qué va y en qué orden.')}
{cap(TD[3], 13.4, '4 · EL DISEÑO', 'Después, tu marca: colores, textos y fotos.')}
{cap(13.4, 14.0, '5 · ONLINE', 'Y sale al mundo.')}
<div data-vis="{TD[2]},13.9">{nav}</div>
<div data-sticker="13.0" data-rot="-7" data-shake="13.0" style="position:absolute;left:600px;top:560px;background:{VERDE};color:{NEGRO};font-weight:900;font-size:56px;padding:16px 36px;border-radius:18px;z-index:3">Publicado ✓</div>
<div data-cover="13.9" style="position:absolute;inset:0;background:{CREMA};z-index:4"></div>
<div style="position:relative;z-index:5">
<div class="c d" data-punch="14.05" data-shake="14.05" style="top:320px;font-size:112px;color:{NEGRO}">¿Arrancamos la tuya con un <span class="hl">mensaje</span>?</div>
<div class="c" data-in="14.3" style="top:740px;font-size:42px;color:{GRIS};line-height:1.4">Ejemplo ilustrativo. Mirá planes y proyectos en triweb.com.ar</div>
{cta_block(14.5, NEGRO, GRIS, NEGRO, CREMA, 980)}</div>
''', NEGRO)

REELS = {'rutina-enero-web': (rA, 15.5, 1.0), 'ahora-no-mi-amor': (rB, 12.0, 1.0), 'logo-foto-perfil': (rC, 14.5, 1.0), 'asi-nace-una-web': (rD, 16.0, 1.0)}
R9.REELS = REELS
if __name__ == '__main__':
    if sys.argv[1:2] == ['snap']:
        T = {'rutina-enero-web': [0, 3.5, 4.5, 7.5, 11.0, 15.0], 'ahora-no-mi-amor': [0, 2.8, 3.4, 5.9, 8.6, 11.5],
             'logo-foto-perfil': [0, 3.0, 4.6, 8.6, 11.5, 14.0], 'asi-nace-una-web': [0, 3.2, 6.6, 9.8, 12.2, 13.5, 15.5]}
        for n in (sys.argv[2:] or REELS): R9.snap(n, T[n])
    else:
        for n in (sys.argv[1:] or REELS): R9.make(n)
