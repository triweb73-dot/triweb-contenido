"""Semana del 21/12: 4 reels nuevos, cada uno con layout, ritmo y música propios.
A tutorial horarios especiales de Google (tablero de solapas que giran) · B trial "según un estudio que me acabo de inventar" (paper académico con gráficos)
C arbolito de marca (árbol que se arma de abajo hacia arriba) · D error + corrección en el celular nuevo (celular que pasa de mal a bien)."""
import sys, pathlib
for p in ('', '/semana4', '/semana5', '/semana6', '/semana7', '/semana8', '/semana9'): sys.path.insert(0, '/home/claude/triweb' + p)
from kit import *
import reels9 as R9
OUT = pathlib.Path('/home/claude/triweb/semana10/out'); OUT.mkdir(parents=True, exist_ok=True)
R9.OUT = OUT
JS10 = """<script>
const _r9=render;
render=function(t){_r9(t);
 document.querySelectorAll('[data-flap]').forEach(el=>{const a=+el.dataset.flap,u=(t-a)/.36,[f,b]=el.children;
   const on=u>=.5; f.style.visibility=on?'hidden':'visible'; b.style.visibility=on?'visible':'hidden';
   el.style.transform=(u>0&&u<1)?`scaleY(${Math.max(.04,Math.abs(1-2*u))})`:'none';});
 document.querySelectorAll('[data-growx]').forEach(el=>{const [a,d,w]=el.dataset.growx.split(',').map(Number); el.style.width=(w*ease((t-a)/d))+'px';});
 document.querySelectorAll('[data-dash]').forEach(el=>{const [a,d]=el.dataset.dash.split(',').map(Number),L=el.getTotalLength(); el.style.strokeDasharray=L; el.style.strokeDashoffset=L*(1-cl((t-a)/d));});
 document.querySelectorAll('[data-rise]').forEach(el=>{const a=+el.dataset.rise,p=back((t-a)/.45); el.style.opacity=t>=a?1:0; el.style.transform=`translateY(${(1-p)*-420}px)`;});
 document.querySelectorAll('[data-tap]').forEach(el=>{const a=+el.dataset.tap,u=(t-a); el.style.opacity=(u>-.5&&u<.6)?1:0; el.style.transform=`translateY(${u<0?-u*260:0}px) scale(${u>=0&&u<.15?.8:1})`;});
 document.querySelectorAll('[data-hide]').forEach(el=>{el.style.opacity=t<+el.dataset.hide?1:0;});
};
render(0);
</script>"""
def scene(inner, bg=NEGRO):
    h = R9.scene('<style>.d{line-height:1.08}.hl{display:inline-block;line-height:1;padding:0 .12em .05em} #frame>div:not([data-cover]){margin-top:64px}</style>' + inner, bg); i = h.rfind('</div></body>'); return h[:i] + JS10 + h[i:]
cta_block = R9.cta_block

# ===== A · Lunes 21/12 · Web · TUTORIAL 3 PASOS: horarios especiales en Google · tablero de solapas · ska 152 bpm · 15.5 s =====
DIAS = [('JUE 24', 'Hasta las 14', 6.5), ('VIE 25', 'Cerrado', 7.3), ('JUE 31', 'Hasta las 14', 8.1), ('VIE 1', 'Cerrado', 8.9)]
def flap_row(i, d, v, a):
    cell = lambda txt, bg, fg, fs: (f'<div style="position:absolute;inset:0;background:{bg};color:{fg};border-radius:20px;display:flex;align-items:center;justify-content:center;'
                                    f'font-family:Inter Display;font-weight:800;font-size:{fs}px;letter-spacing:-.02em"><div style="position:absolute;left:0;right:0;top:50%;height:4px;margin-top:-2px;background:{NEGRO};opacity:.45"></div><span style="position:relative">{txt}</span></div>')
    return (f'<div style="position:absolute;left:96px;top:{720+i*168}px;width:340px;height:146px">{cell(d, "#232326", CREMA, 70)}</div>'
            f'<div data-flap="{a}" style="position:absolute;left:456px;top:{720+i*168}px;width:528px;height:146px">{cell("?", "#232326", CREMA, 110)}{cell(v, CREMA, NEGRO, 66)}</div>')
board = ''.join(flap_row(i, *r) for i, r in enumerate(DIAS))
def step(a, b, n, t, s):
    return (f'<div data-slide="{a},{b}" data-x="96" style="position:absolute;top:270px;width:888px;display:flex;gap:34px;align-items:flex-start">'
            f'<div class="d" style="flex:none;width:130px;height:130px;border-radius:65px;background:{VERDE};color:{NEGRO};font-size:90px;display:flex;align-items:center;justify-content:center">{n}</div>'
            f'<div><div class="d" style="font-size:74px;line-height:1.04">{t}</div><div style="font-size:38px;color:{GRIS_D};line-height:1.3;margin-top:18px">{s}</div></div></div>')
rA = scene(f'''
<div data-scene="0,2.6" style="position:absolute;inset:0">
 <div class="c d" style="top:270px;font-size:136px">El 24, ¿abrís?</div>
 <div class="c d" style="top:440px;font-size:92px">Google <span class="hl">no lo sabe</span>.</div></div>
<div data-scene="0,10.1" style="position:absolute;inset:0">{board}<div class="c" style="top:1410px;font-size:30px;color:#6F6A60">Horarios de ejemplo.</div></div>
{step(2.6, 4.5, 1, 'Abrí tu ficha de Google.', 'Perfil de Empresa → Editar → Información → Horario.')}
{step(4.5, 6.4, 2, 'Entrá a “Horarios especiales”.', 'Agregá la fecha del feriado.')}
{step(6.4, 10.1, 3, 'Cargá la hora o marcá “Cerrado”.', 'Guardá. Confirmalo aunque abras como siempre.')}
<div data-scene="10.1,12.3" style="position:absolute;inset:0">
 <div class="c k" style="top:470px;color:{VERDE}">OJO CON LAS VACACIONES</div>
 <div class="c d" data-punch="10.2" data-shake="10.2" style="top:550px;font-size:116px">¿Cerrás 7 días o más?</div>
 <div class="c d" data-punch="11.0" data-shake="11.0" style="top:860px;font-size:80px;color:{GRIS_D}">Ahí va “Cerrado temporalmente”, no horario especial.</div></div>
<div data-cover="12.3" style="position:absolute;inset:0;background:{CREMA}"></div>
<div class="c d" data-punch="12.45" data-shake="12.45" style="top:330px;font-size:112px;color:{NEGRO}">Y en tu web, el <span class="hl">mismo</span> horario.</div>
<div class="c" data-in="12.8" style="top:720px;font-size:40px;color:{GRIS};line-height:1.4">Webs que podés actualizar vos. Mirá los planes en triweb.com.ar</div>
{cta_block(13.0, NEGRO, GRIS, NEGRO, CREMA, 960)}
''', NEGRO)

# ===== B · Martes 22/12 · TRIAL_REEL · Web · MEME "según un estudio que me acabo de inventar" · paper con gráficos · pizzicato de documental 112 bpm · 13 s =====
def bar(label, a, w, col):
    return (f'<div style="margin-top:30px"><div style="font-size:34px;font-weight:700;margin-bottom:12px">{label}</div>'
            f'<div style="height:74px;width:760px;background:#F1EEE6;border-radius:8px"><div data-growx="{a},.6,{w}" style="height:74px;width:0;background:{col};border-radius:8px"></div></div></div>')
paper_head = (f'<div style="display:flex;justify-content:space-between;font-size:24px;font-weight:700;letter-spacing:.08em;color:{GRIS};border-bottom:4px solid {NEGRO};padding-bottom:18px">'
              f'<span>REVISTA DE COSAS QUE YA SABÍAS</span><span>VOL. 1</span></div>')
P_ = lambda inner, rot=0: f'<div style="position:absolute;left:80px;top:270px;width:920px;height:1180px;background:#FFFFFF;color:{NEGRO};padding:56px 64px;box-shadow:0 30px 60px rgba(0,0,0,.18);transform:rotate({rot}deg)">{paper_head}{inner}</div>'
rB = scene(f'''
<div data-scene="0,3.0" style="position:absolute;inset:0">{P_(f"""
 <div class="d" style="font-size:104px;margin-top:50px">Los que ponen los precios en su web duermen mejor.</div>
 <div style="font-size:54px;margin-top:56px;line-height:1.25;font-weight:600">Según un estudio que <span class="hl">me acabo de inventar</span>.</div>
 <div style="margin-top:60px;display:flex;flex-direction:column;gap:16px">{"".join(f'<div style="height:12px;width:{w}px;background:#E4DFD2;border-radius:6px"></div>' for w in (780, 740, 790, 700, 520))}</div>""", -1.5)}</div>
<div data-scene="3.0,6.0" style="position:absolute;inset:0">{P_(f"""
 <div style="font-size:30px;font-weight:700;color:{GRIS};margin-top:44px">FIGURA 1</div>
 <div class="d" style="font-size:84px;margin-top:10px">Horas de sueño</div>
 {bar('Precios en la web', 3.3, 730, VERDE)}{bar('“Precio por privado”', 3.9, 250, NEGRO)}{bar('“Te paso info 😊”', 4.5, 90, NEGRO)}
 <div style="font-size:30px;color:{GRIS};margin-top:56px">Muestra: nosotros, un martes.</div>""", 1)}</div>
<div data-scene="6.0,8.9" style="position:absolute;inset:0">{P_(f"""
 <div style="font-size:30px;font-weight:700;color:{GRIS};margin-top:44px">FIGURA 2</div>
 <div class="d" style="font-size:84px;margin-top:10px">Paz mental</div>
 <svg width="792" height="520" viewBox="0 0 792 520" style="margin-top:30px"><path d="M4,0 V500 H790" fill="none" stroke="{NEGRO}" stroke-width="6"/>
  <path data-dash="6.2,1.5" d="M10,440 C120,470 220,420 400,430 C470,430 480,120 560,90 S700,50 780,40" fill="none" stroke="{VERDE}" stroke-width="14"/>
  <line x1="410" y1="20" x2="410" y2="500" stroke="{GRIS}" stroke-width="3" stroke-dasharray="10 10"/><text x="30" y="60" font-size="32" font-weight="700" font-family="Inter" fill="{GRIS}">acá subió su web →</text></svg>""", -1)}
 <div data-sticker="7.6" data-rot="-9" data-shake="7.6" style="position:absolute;left:240px;top:1210px;border:10px solid {NEGRO};background:{CREMA};color:{NEGRO};font-weight:900;font-size:76px;padding:16px 40px;border-radius:20px">FUENTE: CONFIÁ</div></div>
<div data-cover="8.9" style="position:absolute;inset:0;background:{NEGRO}"></div>
<div class="c k" data-in="9.1" style="top:290px;color:{GRIS_D}">ESTO SÍ ES EN SERIO</div>
<div class="c d" data-punch="9.05" data-shake="9.05" style="top:360px;font-size:100px;color:{CREMA}">Si el precio está en tu web, nadie tiene que <span class="hl">preguntártelo</span>.</div>
{cta_block(9.9, CREMA, GRIS_D, CREMA, NEGRO, 1010)}
''', CREMA)

# ===== C · Jueves 24/12 · Branding · DETRÁS DE ESCENA / PROCESO: el arbolito de una marca, de abajo hacia arriba · vals de cajita musical · 14 s =====
def capa(top, w_top, w_bot, h, bg, inner, a):
    ins = (w_bot - w_top)/2/w_bot*100
    return (f'<div data-rise="{a}" style="position:absolute;left:{540-w_bot/2}px;top:{top}px;width:{w_bot}px;height:{h}px"><div style="width:100%;height:100%;background:{bg};'
            f'clip-path:polygon({ins}% 0,{100-ins}% 0,100% 100%,0 100%);display:flex;align-items:center;justify-content:center;gap:26px">{inner}</div></div>')
pal = ''.join(f'<div style="width:84px;height:84px;border-radius:42px;background:{c};border:5px solid {NEGRO}"></div>' for c in (NEGRO, '#FFFFFF', '#A8A29A', CREMA))
pz = (f'<div style="width:70px;height:120px;border:6px solid {CREMA};border-radius:14px"></div><div style="width:150px;height:96px;border:6px solid {CREMA};border-radius:10px;padding:10px"><div style="height:12px;background:{CREMA};width:70%"></div><div style="height:12px;background:{CREMA};width:45%;margin-top:10px"></div></div>'
      f'<div style="width:96px;height:120px;border:6px solid {CREMA};border-radius:6px 6px 14px 14px;position:relative"><div style="position:absolute;left:22px;top:-34px;width:40px;height:34px;border:6px solid {CREMA};border-bottom:none;border-radius:20px 20px 0 0"></div></div><div style="width:140px;height:84px;background:{CREMA};border-radius:8px"></div>')
def arbol(ts):
    t0, t1, t2, t3, t4 = ts
    return (f'<div data-rise="{t0}" style="position:absolute;left:440px;top:1340px;width:200px;height:110px;background:#3A3A3E;border-radius:0 0 16px 16px;display:flex;align-items:center;justify-content:center;font-size:44px;font-weight:800;color:{CREMA}">idea</div>'
            + capa(1120, 560, 900, 205, '#2A2A2E', pz, t1) + capa(935, 380, 680, 170, CREMA, pal, t2)
            + capa(770, 220, 460, 150, '#FFFFFF', f'<span class="d" style="font-size:120px;color:{NEGRO}">Aa</span>', t3)
            + f'<div data-rise="{t4}" style="position:absolute;left:430px;top:540px;width:220px;height:220px">{mark_svg(CREMA, 220)}</div>')
CT = [(3.0, 'Abajo de todo, la idea.', 'Qué hacés, para quién y por qué vos.'), (4.8, 'Las piezas.', 'Web, posteos, bolsa, tarjeta.'), (6.6, 'Los colores.', 'Pocos y siempre los mismos.'),
      (8.4, 'La letra.', 'Una. Dos como mucho.'), (10.0, 'Y en la punta, el logo.', 'Lo que se ve primero. No lo que sostiene.')]
txtC = ''.join(f'<div data-scene="{a},{CT[i+1][0] if i < 4 else 11.7}" style="position:absolute;inset:0"><div class="c d" data-punch="{a}" style="top:250px;font-size:92px">{t}</div><div class="c" style="top:{366}px;font-size:42px;color:{GRIS_D}">{s}</div></div>' for i, (a, t, s) in enumerate(CT))
nieve = ''.join(f'<div style="position:absolute;left:{(i*263) % 1060}px;top:{200 + (i*397) % 1450}px;width:{8 + i % 3*4}px;height:{8 + i % 3*4}px;border-radius:50%;background:#3A3A3E"></div>' for i in range(26))
rC = scene(f'''{nieve}
<div data-scene="0,2.8" style="position:absolute;inset:0"><div class="c d" style="top:250px;font-size:104px;text-align:center">Mi tipo de <span class="hl">arbolito</span>.</div>
 <div data-hide="2.8">{arbol((-1,)*5)}</div></div>
<div data-scene="2.8,11.7" style="position:absolute;inset:0">{arbol([c[0]+.1 for c in CT])}</div>{txtC}
<div data-cover="11.7" style="position:absolute;inset:0;background:{CREMA}"></div>
<div class="c d" data-punch="11.85" style="top:340px;font-size:136px;color:{NEGRO}">Felices fiestas.</div>
<div class="c" data-in="12.2" style="top:660px;font-size:44px;color:{GRIS};line-height:1.4">Que en 2027 tu marca se sostenga sola. Branding para negocios.</div>
{cta_block(12.4, NEGRO, GRIS, NEGRO, CREMA, 960)}
''', NEGRO)

# ===== D · Viernes 25/12 · Web · ERROR COMÚN + CORRECCIÓN: tu web en un celular recién estrenado · celular que pasa de mal a bien · future bass 144 bpm · 15.5 s =====
def phone(inner, extra=''):
    return (f'<div style="position:absolute;left:250px;top:600px;width:580px;height:900px;border-radius:72px;background:{NEGRO};padding:18px;{extra}">'
            f'<div style="position:relative;width:100%;height:100%;border-radius:56px;overflow:hidden;background:#FFFFFF;color:{NEGRO}">{inner}<div style="position:absolute;left:192px;top:18px;width:160px;height:40px;border-radius:20px;background:{NEGRO}"></div></div></div>')
tiny = (f'<div style="padding:90px 24px 0"><div style="display:flex;justify-content:space-between;font-size:10px;color:#555"><b>MI NEGOCIO</b><span>Inicio · Empresa · Productos · Servicios · Novedades · Contacto</span></div>'
        f'<div style="height:120px;background:#D9D3C5;margin-top:10px"></div><div style="display:flex;gap:10px;margin-top:10px">' +
        ''.join(f'<div style="flex:1;font-size:8px;line-height:1.35;color:#555">{"Somos una empresa con amplia trayectoria dedicada a brindar soluciones integrales a nuestros clientes. " * 5}</div>' for _ in range(3)) + '</div></div>')
def good(btn=True, big=True, pop=False):
    return (f'<div style="padding:100px 40px 0"><div style="font-size:30px;font-weight:800">Mi Negocio</div><div class="d" style="font-size:76px;margin-top:34px">Tortas por encargo en Caballito.</div>'
            f'<div style="font-size:34px;color:{GRIS};margin-top:22px;line-height:1.3">Desde 48 h de anticipación.</div>'
            + (f'<div style="margin-top:40px;background:{VERDE};border-radius:28px;font-size:42px;font-weight:800;text-align:center;padding:36px 0">Pedir por WhatsApp</div>' if btn else
               f'<div style="margin-top:60px;font-size:16px;color:#555;text-decoration:underline">contacto &nbsp; pedidos &nbsp; consultas</div>') + '<div style="display:flex;gap:18px;margin-top:34px"><div style="flex:1;height:260px;border-radius:20px;background:#E9E3D4"></div><div style="flex:1;height:260px;border-radius:20px;background:#D9D3C5"></div></div></div>')
popup = (f'<div style="position:absolute;inset:0;background:rgba(11,11,12,.6)"></div><div style="position:absolute;left:30px;right:30px;top:190px;height:540px;background:{CREMA};border-radius:24px;padding:40px;text-align:center">'
         f'<div style="position:absolute;right:16px;top:12px;font-size:16px;color:#888">x</div><div class="d" style="font-size:62px;margin-top:40px">¡ESPERÁ! Suscribite a nuestro newsletter</div><div style="height:74px;border:3px solid #BBB;margin-top:40px"></div></div>')
dedo = lambda a, l, t: f'<div data-tap="{a}" style="position:absolute;left:{l}px;top:{t}px;width:130px;height:130px;border-radius:65px;background:rgba(11,11,12,.28);border:6px solid {NEGRO}"></div>'
def err(a, m, b, n, bad_t, ok_t, bad, ok, ded=''):
    return (f'<div data-scene="{a},{b}" style="position:absolute;inset:0">{phone(bad)}<div data-wipe="{m}" style="position:absolute;inset:0;background:{CREMA}">{phone(ok)}</div>{ded}'
            f'<div data-scene="{a},{m}" style="position:absolute;inset:0"><div class="c k" style="top:250px;color:{GRIS}">ERROR {n} DE 3</div><div class="c d" data-punch="{a}" data-shake="{a}" style="top:310px;font-size:96px;color:{NEGRO}">{bad_t}</div></div>'
            f'<div data-scene="{m},{b}" style="position:absolute;inset:0"><div class="c k" style="top:250px;color:{VERDE_TXT}">✓ ASÍ SÍ</div><div class="c d" data-punch="{m}" style="top:310px;font-size:96px;color:{NEGRO}">{ok_t}</div></div></div>')
rD = scene(f'''
<div data-scene="0,2.6" style="position:absolute;inset:0"><div class="c d" style="top:240px;font-size:96px;color:{NEGRO}">Hoy alguien estrena celular. ¿Así ve tu <span class="hl">web</span>?</div>{phone(tiny)}
 <div data-sticker="1.1" data-rot="-7" data-shake="1.1" style="position:absolute;left:150px;top:1240px;background:{NEGRO};color:{CREMA};font-weight:900;font-size:60px;padding:16px 36px;border-radius:20px">🔍 zoom, zoom…</div></div>
{err(2.6, 4.2, 5.6, 1, 'Letra de hormiga.', 'Que se lea sin zoom.', tiny, good())}
{err(5.6, 7.4, 8.8, 2, 'Links que no le pegás.', 'Un botón del tamaño del pulgar.', good(btn=False), good(), dedo(6.6, 520, 1210) + dedo(8.0, 475, 1170))}
{err(8.8, 10.4, 11.8, 3, 'Un cartel que tapa todo.', 'Primero, lo que vino a buscar.', good() + popup, good())}
<div data-cover="11.8" style="position:absolute;inset:0;background:{NEGRO}"></div>
<div class="c d" data-punch="11.95" data-shake="11.95" style="top:320px;font-size:116px;color:{CREMA}">Abrí tu web en el celu. <span class="hl">Ahora</span>.</div>
<div class="c" data-in="12.4" style="top:720px;font-size:42px;color:{GRIS_D};line-height:1.4">¿Encontraste alguno de los 3? Mandanos el link y te asesoramos gratis.</div>
{cta_block(12.7, CREMA, GRIS_D, CREMA, NEGRO, 980)}
''', CREMA)

REELS = {'horario-especial-google': (rA, 15.5, 1.0), 'estudio-inventado': (rB, 13.0, 1.0), 'arbolito-de-marca': (rC, 14.5, 1.0), 'celular-nuevo': (rD, 15.5, 2.0)}
R9.REELS = REELS
if __name__ == '__main__':
    if sys.argv[1:2] == ['snap']:
        T = {'horario-especial-google': [0, 3.5, 5.5, 9.6, 11.6, 14.5], 'estudio-inventado': [0, 5.5, 8.5, 12], 'arbolito-de-marca': [0, 4, 7.5, 11.3, 14], 'celular-nuevo': [0, 2, 3.5, 5, 6.6, 8.2, 9.8, 11.2, 14.5]}
        for n in (sys.argv[2:] or REELS): R9.snap(n, T[n])
    else:
        for n in (sys.argv[1:] or REELS): R9.make(n)
