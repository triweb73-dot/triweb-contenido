"""Música original semana del 28/12: polka de circo (A), surf rock (B), neo-soul (C), batucada (D). Géneros sin uso previo.
Sincronizada con los cambios de escena (whooshes) y los golpes (hits); -14 LUFS con limitador."""
import sys
for p in ('/home/claude/triweb/audio', '/home/claude/triweb/semana3', '/home/claude/triweb/semana10', '/home/claude/triweb/semana11'): sys.path.insert(0, p)
import numpy as np
from scipy.io import wavfile
from musica import *
from musica_variada import finish, fx_layer, snare, keys
from musica10 import mux, upb

def tuba(note, dur):
    t = t_(dur); f = midi(note); x = np.sin(2*np.pi*f*t) + .5*np.sin(4*np.pi*f*t) + .3*np.sin(6*np.pi*f*t)
    return lp(x, 700)*env(len(t), .01, dur*.5)
def calliope(note, dur):
    t = t_(dur); f = midi(note); vib = 1 + .006*np.sin(2*np.pi*6*t)
    x = np.sin(2*np.pi*f*vib*t) + .4*np.sin(4*np.pi*f*vib*t) + .2*np.sign(np.sin(2*np.pi*f*t))*.3
    return x*env(len(t), .01, dur*.7)
def polka(dur, whooshes=(), end=None, hits=()):
    """120 bpm en 2/4: tuba en el tiempo, acorde en el contratiempo, melodía de calíope. F C7 F C7 / Bb F C7 F."""
    b = 60/120; L = int((dur+2)*SR); m = np.zeros(L)
    prog = [(41, [65, 69, 72]), (36, [64, 67, 70]), (41, [65, 69, 72]), (36, [64, 67, 70]), (46, [65, 70, 74]), (41, [65, 69, 72]), (36, [64, 67, 70]), (41, [65, 69, 72])]
    mel = [[77, 76, 77, 81], [79, 76, 72, 76], [77, 81, 84, 81], [79, 76, 79, 77], [74, 77, 82, 77], [81, 77, 72, 77], [79, 76, 72, 70], [69, 72, 77, 77]]
    for bar in range(int(dur/(2*b))+1):
        t0 = bar*2*b
        if end and t0 >= end: break
        root, ch = prog[bar % 8]
        for q in range(2):
            t = t0+q*b
            add(m, tuba(root if q == 0 else root+7, b*.45), t, .5); add(m, kick(), t, .3)
            add(m, organ_ch(ch, b*.3), t+b/2, .22); add(m, snare(), t+b/2, .14)
        for k, n in enumerate(mel[bar % 8]):
            if not end or t0+k*b/2 < end: add(m, calliope(n, b*.45), t0+k*b/2, .13)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)
def organ_ch(notes, dur):
    t = t_(dur); return sum(np.sin(2*np.pi*midi(n)*t) + .3*np.sin(4*np.pi*midi(n)*t) for n in notes)/len(notes)*env(len(t), .003, dur*.5)

def trem_gtr(note, dur, rate=14):
    t = t_(dur); f = midi(note); x = lp(saw(f, dur) + .6*saw(f*2.003, dur), 3200)
    x = x*(.55+.45*np.sign(np.sin(2*np.pi*rate*t)))*env(len(x), .004, dur*.9)
    d = int(.11*SR); y = x.copy(); y[d:] += .35*x[:-d]; return y
def surf(dur, whooshes=(), end=None, hits=()):
    """160 bpm: guitarra con trémolo picado y reverb de resorte, bajo galopante, batería con caja en 2 y 4. Em C D B7."""
    b = 60/160; L = int((dur+2)*SR); m = np.zeros(L)
    prog = [(40, [64, 67, 71]), (36, [64, 67, 72]), (38, [66, 69, 74]), (35, [63, 66, 71])]
    lead = [[76, 76, 74, 76, 79, 76, 74, 71], [72, 72, 71, 72, 76, 72, 71, 67], [74, 74, 72, 74, 78, 74, 72, 69], [71, 75, 78, 75, 71, 75, 78, 83]]
    for bar in range(int(dur/(4*b))+1):
        t0 = bar*4*b
        if end and t0 >= end: break
        root, ch = prog[bar % 4]
        for q in range(4):
            t = t0+q*b
            add(m, upb(root, b*.4), t, .4); add(m, upb(root, b*.3), t+b*.5, .25); add(m, upb(root+12, b*.3), t+b*.75, .2)
            add(m, kick(), t, .4 if q in (0, 2) else .15)
            if q in (1, 3): add(m, snare(), t, .32)
            add(m, hat(), t+b/2, .07)
        for k, n in enumerate(lead[bar % 4]):
            if not end or t0+k*b/2 < end: add(m, trem_gtr(n, b*.5), t0+k*b/2, .1)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

def rhodes(notes, dur):
    t = t_(dur); x = sum(np.sin(2*np.pi*midi(n)*t + .8*np.sin(2*np.pi*midi(n)*t)*np.exp(-t*4)) for n in notes)/len(notes)
    return x*(1+.15*np.sin(2*np.pi*4.5*t))*env(len(t), .008, dur*.9)
def neosoul(dur, whooshes=(), end=None, hits=()):
    """88 bpm con swing: Rhodes con acordes de séptima y novena, bajo redondo, batería suave con hats arrastrados. Dm9 G13 Cmaj9 A7."""
    b = 60/88; L = int((dur+2)*SR); m = np.zeros(L)
    prog = [(38, [53, 57, 60, 64]), (43, [53, 59, 64, 65]), (36, [52, 55, 59, 62]), (33, [55, 59, 61, 64])]
    for bar in range(int(dur/(4*b))+1):
        t0 = bar*4*b
        if end and t0 >= end: break
        root, ch = prog[bar % 4]
        add(m, rhodes(ch, b*2.2), t0, .3); add(m, rhodes(ch, b*1.4), t0+b*2.5, .22)
        add(m, upb(root, b*1.4), t0, .45); add(m, upb(root+7, b*.6), t0+b*1.5, .3); add(m, upb(root+12, b*.8), t0+b*3, .3)
        for q in range(4):
            t = t0+q*b
            if q in (0, 2): add(m, kick(), t, .38)
            if q == 2: add(m, kick(), t+b*.66, .2)
            if q in (1, 3): add(m, snare(), t+.02, .2)
            add(m, hat(), t, .06); add(m, hat(), t+b*.66, .04)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

def surdo(dur=.6, f=58):
    t = t_(dur); return np.sin(2*np.pi*f*t*(1+.4*np.exp(-t*20)))*np.exp(-t*5)
def tamborim():
    t = t_(.08); return bp(np.random.randn(len(t)), 1800, 6000)*np.exp(-t*60)*.6 + np.sin(2*np.pi*900*t)*np.exp(-t*50)
def agogo(note):
    t = t_(.25); f = midi(note); return (np.sin(2*np.pi*f*t) + .5*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*14)
def batucada(dur, whooshes=(), end=None, hits=()):
    """100 bpm: surdos en 2 (grave en el 2 y el 4), caixa en semicorcheas, tamborim sincopado, agogô y un bajo con pad."""
    b = 60/100; L = int((dur+2)*SR); m = np.zeros(L); rng = np.random.default_rng(3)
    tam = [0, 3, 6, 8, 11, 14]
    for bar in range(int(dur/(4*b))+1):
        t0 = bar*4*b
        if end and t0 >= end: break
        add(m, pad([57, 60, 64] if bar % 2 == 0 else [55, 59, 62], 4*b), t0, .08)
        for q in range(4):
            t = t0+q*b
            add(m, surdo(.6, 52 if q % 2 else 62), t, .55 if q % 2 else .35)
            add(m, upb(33 if bar % 2 == 0 else 31, b*.5), t, .25)
        for s16 in range(16):
            t = t0+s16*b/4
            if end and t >= end: break
            add(m, snare(), t, .09 if s16 % 4 else .16)
            if s16 in tam: add(m, tamborim(), t, .18)
            if s16 in (0, 2, 5, 8, 10, 13): add(m, agogo(84 if s16 % 4 == 0 else 79), t, .07)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

if __name__ == '__main__':
    import reels11 as R
    jobs = {'inocentes-web': lambda: polka(15.5, whooshes=[2.4, 5.1, 7.8, 10.5], end=13.35, hits=[3.15, 5.85, 8.55, 11.25]),
            'lo-que-dejo-en-2026': lambda: surf(13.0, whooshes=[1.9, 3.7, 5.5, 7.3, 9.1], end=11.85, hits=[3.25, 5.05, 6.85, 8.65, 10.45, 11.2]),
            'vision-board-vs-realidad': lambda: neosoul(15.0, whooshes=[2.6, 5.6, 8.6], end=11.95, hits=[3.7, 6.7, 9.7]),
            'primer-reel-2027': lambda: batucada(15.5, whooshes=[2.6, 6.3, 10.0], end=12.75, hits=[10.3, 11.5])}
    for n, fn in jobs.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
        w = R.OUT/n/'musica.wav'; wavfile.write(w, SR, fn()); mux(R.OUT/n/'video.mp4', w, R.OUT/n/f'triweb-{n}.mp4'); print('ok', n)
