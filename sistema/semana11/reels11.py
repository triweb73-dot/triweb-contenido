"""Semana del 28/12/2026 al 3/1/2027: 4 reels nuevos, cada uno con layout, ritmo y música propios.
A (lun 28/12) mito vs. verdad · Día de los Inocentes: citas entre comillas + sello "¡INOCENTE!" que golpea + verdad en barra negra · polka de circo
B (mié 30/12, TRIAL_REEL) meme "Things I'm leaving behind in 2026": objetos de marca que caen en una caja de mudanza "2026" que se cierra · surf rock
C (jue 31/12) comparación "Vision board vs. realidad": pantalla dividida, polaroids con cinta (izq.) vs. tarjetas negras (der.) · neo-soul
D (dom 3/1) tutorial 3 pasos: tu primer reel de 2027 sin mostrar la cara · visor de cámara con REC, números gigantes con contorno y zoom · batucada
El gancho se ve completo desde el primer cuadro."""
import sys, pathlib
for p in ('', '/semana4', '/semana5', '/semana6', '/semana7', '/semana8', '/semana9', '/semana10'): sys.path.insert(0, '/home/claude/triweb' + p)
from kit import *
import reels9 as R9
OUT = pathlib.Path('/home/claude/triweb/semana11/out'); OUT.mkdir(parents=True, exist_ok=True)
R9.OUT = OUT
JS11 = """<script>
const _r11=render;
render=function(t){_r11(t);
 document.querySelectorAll('[data-drop]').forEach(el=>{const [a,b]=el.dataset.drop.split(',').map(Number),p=back((t-a)/.3),q=cl((t-b)/.45);
   el.style.opacity=(t>=a&&q<1)?1:0; el.style.transform=`translateY(${q*q*820}px) rotate(${q*14*(+el.dataset.r||1)}deg) scale(${Math.max(0,p)*(1-.35*q)})`;});
 document.querySelectorAll('[data-lid]').forEach(el=>{const a=+el.dataset.lid,p=ease((t-a)/.3); el.style.transform=`rotate(${(1-p)*(+el.dataset.dir)*118}deg)`;});
 document.querySelectorAll('[data-vgrow]').forEach(el=>{const [a,d,h]=el.dataset.vgrow.split(',').map(Number); el.style.height=(h*ease((t-a)/d))+'px';});
 document.querySelectorAll('[data-blink]').forEach(el=>{el.style.opacity=(Math.floor(t*2.2)%2)?.25:1;});
 document.querySelectorAll('[data-clock]').forEach(el=>{const s=Math.max(0,t-(+el.dataset.clock)); el.textContent='00:'+String(Math.floor(s)).padStart(2,'0');});
};
render(0);
</script>"""
def scene(inner, bg=NEGRO):
    h = R9.scene('<style>.d{line-height:1.08}.hl{display:inline-block;line-height:1;padding:0 .12em .05em} .o{color:transparent;-webkit-text-stroke:6px currentColor}</style>' + inner, bg)
    i = h.rfind('</div></body>'); return h[:i] + JS11 + h[i:]
cta_block = R9.cta_block

# ===== A · Lunes 28/12 · Web · MITO vs. VERDAD (Día de los Inocentes) · citas + sello · polka de circo 120 bpm · 15.5 s =====
MITOS = [('Con Instagram alcanza.', 'Instagram es prestado. Tu web es tuya y Google la encuentra.'),
         ('La web se hace una vez y listo.', 'Precios, horarios y fotos cambian. Tu web también.'),
         ('Google te encuentra solo.', 'Solo si tu web dice qué hacés y en qué zona.'),
         ('Con que sea linda, alcanza.', 'Tiene que tener un botón para escribirte.')]
TA = [2.4, 5.1, 7.8, 10.5]
def mito(i, q, v, a, b):
    return (f'<div data-scene="{a},{b}" style="position:absolute;inset:0">'
            f'<div class="c k" style="top:270px;color:{GRIS}">TE DIJERON · {i+1} DE 4</div>'
            f'<div data-punch="{a}" style="position:absolute;left:80px;right:80px;top:350px;height:620px;background:#FFFFFF;border-radius:28px;box-shadow:0 26px 50px rgba(0,0,0,.14);padding:70px 70px">'
            f'<div class="d" style="font-size:230px;line-height:.6;color:{NEGRO};opacity:.12">“</div>'
            f'<div class="d" style="font-size:104px;color:{NEGRO};margin-top:-30px">{q}</div></div>'
            f'<div data-sticker="{a+.75}" data-rot="-11" data-shake="{a+.75}" style="position:absolute;left:300px;top:820px;border:12px solid {NEGRO};color:{NEGRO};background:{CREMA};font-weight:900;font-size:96px;padding:12px 40px;border-radius:18px;letter-spacing:.02em">¡INOCENTE!</div>'
            f'<div data-in="{a+1.2}" style="position:absolute;left:80px;right:80px;top:1060px;background:{NEGRO};color:{CREMA};border-radius:28px;padding:50px 60px">'
            f'<div class="k" style="color:{VERDE};margin-bottom:16px">LA VERDAD</div><div style="font-size:54px;font-weight:700;line-height:1.25">{v}</div></div></div>')
rA = scene(f'''
<div data-scene="0,{TA[0]}" style="position:absolute;inset:0">
 <div class="c k" style="top:300px;color:{GRIS}">28 DE DICIEMBRE · DÍA DE LOS INOCENTES</div>
 <div class="c d" style="top:370px;font-size:132px;color:{NEGRO}">4 cosas que te dijeron de tu web.</div>
 <div class="c d" style="top:820px;font-size:132px;color:{NEGRO}"><span class="hl">Todas</span> falsas.</div></div>
{"".join(mito(i, q, v, TA[i], TA[i+1] if i < 3 else 13.2) for i, (q, v) in enumerate(MITOS))}
<div data-cover="13.2" style="position:absolute;inset:0;background:{NEGRO}"></div>
<div class="c d" data-punch="13.35" data-shake="13.35" style="top:330px;font-size:108px;color:{CREMA}">Hoy, que no te <span class="hl">la cuenten</span>.</div>
<div class="c" data-in="13.7" style="top:700px;font-size:42px;color:{GRIS_D};line-height:1.4">Webs para negocios que se ven, se encuentran y venden. Mirá cómo trabajamos en triweb.com.ar</div>
{cta_block(13.9, CREMA, GRIS_D, CREMA, NEGRO, 1010)}
''', CREMA)

# ===== B · Miércoles 30/12 · TRIAL_REEL · Branding · MEME "Lo que dejo en 2026" · caja de mudanza · surf rock 160 bpm · 13 s =====
def obj_pixel():
    cells = ''.join(f'<div style="width:40px;height:40px;background:{c}"></div>' for c in
                    (['#3A3A3E', '#8A8477', '#3A3A3E', '#CFC8B8', '#8A8477', '#3A3A3E', '#CFC8B8', '#3A3A3E', '#8A8477'] * 3)[:36])
    return f'<div style="display:grid;grid-template-columns:repeat(6,40px);gap:0;border:6px solid {CREMA}">{cells}</div>'
def obj_fonts():
    fs = [("'DejaVu Serif'", 'italic', 400), ('Inter', 'normal', 900), ("'DejaVu Sans Mono'", 'normal', 400), ("cursive", 'normal', 400), ("'DejaVu Sans'", 'normal', 700), ("'DejaVu Serif'", 'normal', 700)]
    return ('<div style="display:grid;grid-template-columns:repeat(3,110px);gap:12px">' +
            ''.join(f'<div style="height:110px;background:{CREMA};color:{NEGRO};border-radius:14px;display:flex;align-items:center;justify-content:center;font-family:{f};font-style:{s};font-weight:{w};font-size:60px">Aa</div>' for f, s, w in fs) + '</div>')
def obj_perfil():
    return (f'<div style="width:300px;height:300px;border-radius:150px;background:{CREMA};overflow:hidden;position:relative">'
            f'<div style="position:absolute;left:-60px;top:110px;white-space:nowrap;font-family:Inter Display;font-weight:800;font-size:90px;color:{NEGRO}">MI NEGOCIO S.R.L.</div></div>')
def obj_colores():
    return ('<div style="display:flex;gap:14px;flex-wrap:wrap;width:420px">' +
            ''.join(f'<div style="width:90px;height:90px;border-radius:14px;background:{c}"></div>' for c in ('#C9C3B5', '#6F6A60', '#FFFFFF', '#3A3A3E', '#A8A29A', '#E4DFD2', '#8A8477', '#2A2A2E')) + '</div>')
def obj_plantilla():
    return (f'<div style="width:330px;height:300px;background:#E4DFD2;border-radius:16px;padding:30px;color:{NEGRO};position:relative">'
            f'<div style="font-size:22px;font-weight:700;letter-spacing:.1em;color:#8A8477">PLANTILLA #4521</div>'
            f'<div style="font-family:cursive;font-size:62px;margin-top:20px;line-height:1">Gran oferta!!</div>'
            f'<div style="height:14px;background:#C9C3B5;margin-top:26px;width:80%"></div>'
            f'<div style="position:absolute;right:20px;bottom:20px;font-size:22px;color:#8A8477">(la usan 30.000 cuentas más)</div></div>')
ITEMS = [('El logo pixelado.', obj_pixel()), ('Seis tipografías distintas.', obj_fonts()), ('La foto de perfil cortada.', obj_perfil()),
         ('Un color distinto en cada post.', obj_colores()), ('La plantilla que usa todo el mundo.', obj_plantilla())]
TB = [1.9, 3.7, 5.5, 7.3, 9.1]
itemsB = ''
for i, ((t, o), a) in enumerate(zip(ITEMS, TB)):
    itemsB += (f'<div data-scene="{a},{a+1.8}" style="position:absolute;inset:0"><div class="c d" data-punch="{a}" style="top:300px;font-size:92px;text-align:center">{t}</div></div>'
               f'<div data-drop="{a+.05},{a+1.35}" data-r="{1 if i % 2 else -1}" style="position:absolute;left:0;right:0;top:560px;height:480px;display:flex;align-items:center;justify-content:center;z-index:2"><div style="transform:scale(1.75)">{o}</div></div>')
caja = (f'<div style="position:absolute;left:190px;top:1180px;width:700px;height:420px;z-index:3">'
        f'<div data-lid="10.95" data-dir="-1" style="position:absolute;left:0;top:0;width:350px;height:40px;background:#B08B5A;transform-origin:0 50%;border-radius:6px"></div>'
        f'<div data-lid="11.0" data-dir="1" style="position:absolute;right:0;top:0;width:350px;height:40px;background:#9C7A4E;transform-origin:100% 50%;border-radius:6px"></div>'
        f'<div style="position:absolute;left:0;top:30px;width:700px;height:390px;background:#C49A64;border-radius:10px;display:flex;align-items:center;justify-content:center">'
        f'<div style="border:8px solid {NEGRO};color:{NEGRO};font-family:Inter Display;font-weight:800;font-size:150px;padding:0 40px;border-radius:14px;transform:rotate(-3deg)">2026</div></div></div>')
rB = scene(f'''
<div data-scene="0,{TB[0]}" style="position:absolute;inset:0">
 <div class="c k" style="top:310px;color:{GRIS_D}">POV: ORDENÁS TU MARCA ANTES DEL BRINDIS</div>
 <div class="c d" style="top:380px;font-size:120px">Lo que mi marca deja en <span class="hl">2026</span>.</div></div>
{itemsB}{caja}
<div data-sticker="11.2" data-rot="8" data-shake="11.2" style="position:absolute;left:560px;top:1120px;background:{VERDE};color:{NEGRO};font-weight:900;font-size:58px;padding:14px 34px;border-radius:16px;z-index:4">CERRADO</div>
<div data-cover="11.7" style="position:absolute;inset:0;background:{CREMA};z-index:5"></div>
<div class="c d" data-punch="11.85" data-shake="11.85" style="top:320px;font-size:110px;color:{NEGRO};z-index:6">En 2027: una marca que se <span class="hl">reconozca</span>.</div>
<div class="c" data-in="12.1" style="top:720px;font-size:42px;color:{GRIS};line-height:1.4;z-index:6">Aunque no leas el nombre. Branding para negocios.</div>
<div style="position:relative;z-index:6">{cta_block(12.2, NEGRO, GRIS, NEGRO, CREMA, 960)}</div>
''', NEGRO)

# ===== C · Jueves 31/12 · Web · COMPARACIÓN "Vision board vs. realidad" · pantalla dividida · neo-soul 88 bpm · 15 s =====
PARES = [('Que me encuentren en Google.', 'Aparecés en la página 3.'), ('Que me escriban sin vueltas.', 'El botón lleva a un número viejo.'),
         ('Vender mientras duermo.', 'La web dice “en construcción”.')]
TC = [2.6, 5.6, 8.6]
def polaroid(txt, rot, i):
    ph = ['linear-gradient(160deg,#CFC8B8,#A8A29A)', 'linear-gradient(200deg,#E4DFD2,#8A8477)', 'linear-gradient(120deg,#D9D3C5,#6F6A60)'][i]
    return (f'<div style="width:400px;background:#FFFFFF;padding:22px 22px 30px;box-shadow:0 18px 34px rgba(0,0,0,.2);transform:rotate({rot}deg);position:relative">'
            f'<div style="position:absolute;left:140px;top:-26px;width:130px;height:46px;background:rgba(34,197,94,.55);transform:rotate(-4deg)"></div>'
            f'<div style="height:250px;background:{ph}"></div><div style="font-family:cursive;font-size:42px;line-height:1.1;color:{NEGRO};margin-top:22px">{txt}</div></div>')
def real(txt):
    return (f'<div style="width:400px;background:#1C1C1F;border:3px solid #3A3A3E;border-radius:22px;padding:36px 34px;color:{CREMA}">'
            f'<div class="k" style="color:{GRIS_D};font-size:24px">EN REALIDAD</div><div class="d" style="font-size:62px;margin-top:16px">{txt}</div></div>')
paresC = ''.join(f'<div data-scene="{a},{TC[i+1] if i < 2 else 11.8}" style="position:absolute;inset:0">'
                 f'<div data-fly="{a},-500,0" style="position:absolute;left:60px;top:520px">{polaroid(l, -3 if i % 2 else 3, i)}</div>'
                 f'<div data-fly="{a+1.1},500,0" data-shake="{a+1.1}" style="position:absolute;left:620px;top:600px">{real(r)}</div>'
                 f'<div class="d" data-in="{a}" style="position:absolute;left:0;width:540px;top:1240px;text-align:center;font-size:40px;color:{GRIS}">{i+1}/3</div></div>' for i, ((l, r), a) in enumerate(zip(PARES, TC)))
rC = scene(f'''
<div style="position:absolute;left:540px;top:0;width:540px;height:1920px;background:{NEGRO}"></div>
<div style="position:absolute;left:0;top:0;width:540px;height:1920px;background:{CREMA};background-image:radial-gradient(#D9D3C5 2px,transparent 2px);background-size:34px 34px"></div>
<div style="position:absolute;left:0;width:540px;top:300px;text-align:center" class="k"><span style="color:{GRIS}">VISION BOARD 2026</span></div>
<div style="position:absolute;left:540px;width:540px;top:300px;text-align:center" class="k"><span style="color:{GRIS_D}">LA REALIDAD</span></div>
<div data-scene="0,{TC[0]}" style="position:absolute;inset:0">
 <div class="d" style="position:absolute;left:60px;width:440px;top:400px;font-size:96px;color:{NEGRO}">Tu web, como la soñaste…</div>
 <div class="d" style="position:absolute;left:600px;width:440px;top:400px;font-size:96px;color:{CREMA}">…y como <span class="hl">quedó</span>.</div>
 <div style="position:absolute;left:60px;width:960px;top:1000px;font-size:40px;color:{GRIS};text-align:center"></div></div>
{paresC}
<div data-cover="11.8" style="position:absolute;inset:0;background:{CREMA}"></div>
<div class="c d" data-punch="11.95" data-shake="11.95" style="top:320px;font-size:112px;color:{NEGRO}">Que 2027 se parezca a la <span class="hl">izquierda</span>.</div>
<div class="c" data-in="12.3" style="top:720px;font-size:42px;color:{GRIS};line-height:1.4">Webs para negocios que aparecen, responden y venden. Planes en triweb.com.ar</div>
{cta_block(12.5, NEGRO, GRIS, NEGRO, CREMA, 960)}
''', NEGRO)

# ===== D · Domingo 3/1 · Edición de video · TUTORIAL 3 PASOS: tu primer reel de 2027 sin mostrar la cara · visor de cámara · batucada 100 bpm · 15.5 s =====
def visor(inner, rec=True):
    corners = ''.join(f'<div style="position:absolute;{v}:40px;{h}:40px;width:70px;height:70px;border-{v}:8px solid {CREMA};border-{h}:8px solid {CREMA}"></div>' for v in ('top', 'bottom') for h in ('left', 'right'))
    grid = ''.join(f'<div style="position:absolute;left:{x}%;top:0;bottom:0;width:2px;background:rgba(242,236,221,.25)"></div><div style="position:absolute;top:{x}%;left:0;right:0;height:2px;background:rgba(242,236,221,.25)"></div>' for x in (33.3, 66.6))
    r = (f'<div style="position:absolute;left:70px;top:70px;display:flex;align-items:center;gap:14px;font-size:34px;font-weight:800;color:{CREMA}"><div data-blink="1" style="width:30px;height:30px;border-radius:15px;background:{VERDE}"></div>REC <span data-clock="0">00:00</span></div>') if rec else ''
    return f'<div style="position:absolute;left:90px;top:720px;width:900px;height:860px;border-radius:40px;overflow:hidden;background:#1C1C1F">{inner}{grid}{corners}{r}</div>'
manos = (f'<div style="position:absolute;left:250px;top:330px;width:400px;height:300px;background:#C49A64;border-radius:12px"></div>'
         f'<div style="position:absolute;left:250px;top:330px;width:400px;height:60px;background:#B08B5A;border-radius:12px 12px 0 0"></div>'
         f'<div data-left="0,10;1.2,40;2.4,10;3.6,40" style="position:absolute;top:350px;width:260px;height:44px;background:{CREMA};opacity:.9;border-radius:8px"></div>'
         f'<div data-left="0,48;1.2,18;2.4,48;3.6,18" style="position:absolute;top:240px;width:220px;height:160px;background:#8A8477;border-radius:80px 80px 40px 40px"></div>'
         f'<div style="position:absolute;left:0;right:0;bottom:120px;text-align:center;font-size:34px;color:{GRIS_D}">tomas de 2 segundos: tus manos, tu producto</div>')
gancho = manos.replace('tomas de 2 segundos: tus manos, tu producto', '') + (f'<div style="position:absolute;left:60px;right:60px;top:150px;background:{CREMA};color:{NEGRO};border-radius:18px;padding:26px 30px;font-family:Inter Display;font-weight:800;font-size:64px;line-height:1.05">Así embalamos 40 pedidos en una mañana</div>')
cortes = (f'<div style="position:absolute;left:60px;right:60px;top:560px;height:150px;display:flex;gap:10px">' +
          ''.join(f'<div data-in="{10.3+i*.3:.2f}" style="flex:1;background:{["#8A8477", "#C49A64", "#6F6A60", "#A8A29A", "#B08B5A"][i]};border-radius:12px"></div>' for i in range(5)) + '</div>'
          f'<div style="position:absolute;left:60px;right:60px;top:760px;height:60px;display:flex;justify-content:space-between">' +
          ''.join(f'<div style="width:14px;height:{60 if i % 2 == 0 else 30}px;background:{VERDE if i % 2 == 0 else "#3A3A3E"};border-radius:7px"></div>' for i in range(11)) + '</div>'
          f'<div style="position:absolute;left:0;right:0;top:860px;text-align:center;font-size:34px;color:{GRIS_D}">cada corte, en un golpe de la música</div>')
def paso(n, a, b, t, s, inner):
    return (f'<div data-scene="{a},{b}" style="position:absolute;inset:0">'
            f'<div class="d o" data-kb="{a},{b},1.25,1" style="position:absolute;right:60px;top:230px;font-size:330px;line-height:.8;color:{VERDE};transform-origin:100% 0">{n}</div>'
            f'<div class="d" data-punch="{a}" style="position:absolute;left:96px;width:620px;top:250px;font-size:72px">{t}</div>'
            f'<div data-in="{a+.3}" style="position:absolute;left:96px;width:700px;top:{250+ (100 if len(t) < 22 else 180)}px;font-size:36px;color:{GRIS_D};line-height:1.3">{s}</div>'
            f'<div data-zk="{a},.9;{a+.35},1">{visor(inner)}</div></div>')
rD = scene(f'''
<div data-scene="0,2.6" style="position:absolute;inset:0">
 <div class="c d" style="top:300px;font-size:96px">Tu primer reel de 2027, <span class="hl">sin mostrar la cara</span>.</div>
 <div class="c" style="top:660px;font-size:44px;color:{GRIS_D}">En 3 pasos. Guardalo.</div>
 {visor('', True)}</div>
{paso(1, 2.6, 6.3, 'Grabá tus manos.', 'Cinco tomas de 2 segundos haciendo lo que hacés: armar, cortar, embalar, servir.', manos)}
{paso(2, 6.3, 10.0, 'La frase, arriba, desde el 0.', 'Grande y corta: lo que va a ver o aprender.', gancho)}
{paso(3, 10.0, 12.6, 'Cortá en el golpe.', 'Cada toma cambia cuando pega la música.', cortes)}
<div data-cover="12.6" style="position:absolute;inset:0;background:{CREMA}"></div>
<div class="c d" data-punch="12.75" data-shake="12.75" style="top:320px;font-size:110px;color:{NEGRO}">Y si no tenés tiempo, lo <span class="hl">editamos</span> nosotros.</div>
<div class="c" data-in="13.1" style="top:810px;font-size:42px;color:{GRIS};line-height:1.4">Edición de reels para negocios.</div>
{cta_block(13.3, NEGRO, GRIS, NEGRO, CREMA, 1000)}
''', NEGRO)

REELS = {'inocentes-web': (rA, 15.5, 1.0), 'lo-que-dejo-en-2026': (rB, 13.0, 1.0), 'vision-board-vs-realidad': (rC, 15.0, 1.0), 'primer-reel-2027': (rD, 15.5, 1.0)}
R9.REELS = REELS
if __name__ == '__main__':
    if sys.argv[1:2] == ['snap']:
        T = {'inocentes-web': [0, 3.0, 4.2, 7.0, 12.0, 14.8], 'lo-que-dejo-en-2026': [0, 2.4, 4.0, 5.9, 7.6, 9.4, 10.7, 11.4, 12.7],
             'vision-board-vs-realidad': [0, 3.5, 6.0, 7.2, 10.2, 14.5], 'primer-reel-2027': [0, 3.5, 7.0, 11.4, 15]}
        for n in (sys.argv[2:] or REELS): R9.snap(n, T[n])
    else:
        for n in (sys.argv[1:] or REELS): R9.make(n)
