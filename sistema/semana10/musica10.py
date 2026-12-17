"""Música original semana del 21/12: ska (A), pizzicato de documental (B), vals de cajita musical (C), future bass (D). Géneros sin uso previo."""
import sys
for p in ('/home/claude/triweb/audio', '/home/claude/triweb/semana3', '/home/claude/triweb/semana10'): sys.path.insert(0, p)
import subprocess
import numpy as np
from scipy.io import wavfile
from musica import *
from musica_variada import finish, fx_layer, snare, keys

def organ(notes, dur):
    t = t_(dur); x = sum(np.sin(2*np.pi*midi(n)*t) + .5*np.sin(4*np.pi*midi(n)*t) + .25*np.sin(6*np.pi*midi(n)*t) for n in notes)/len(notes)
    return x*env(len(t), .003, .07)
def brass(note, dur):
    t = t_(dur); x = lp(saw(midi(note), dur, .003) + saw(midi(note), dur, -.003), 2400); return x*env(len(x), .02, dur*.8)*.5
def ska(dur, whooshes=(), end=None, hits=()):
    """152 bpm: guitarra/órgano en todos los contratiempos, bajo caminante, melodía de vientos. C Am F G."""
    b = 60/152; L = int((dur+2)*SR); m = np.zeros(L)
    prog = [(36, [60, 64, 67], [0, 4, 7, 4]), (33, [60, 64, 69], [0, 3, 7, 3]), (41, [60, 65, 69], [0, 4, 7, 4]), (43, [59, 62, 67], [0, 4, 7, 11])]
    mel = [[(0, 72), (1.5, 76), (2, 79), (3, 76)], [(0, 76), (1.5, 72), (2, 69)], [(0, 69), (1, 72), (2, 77), (3, 76)], [(0, 74), (1, 71), (2, 67)]]
    for bar in range(int(dur/(4*b))+1):
        t0 = bar*4*b
        if end and t0 >= end: break
        root, ch, w = prog[bar % 4]
        for q in range(4):
            t = t0+q*b
            if end and t >= end: break
            add(m, upb(root+w[q], b*.9), t, .42); add(m, organ(ch, .12), t+b/2, .30); add(m, hat(), t+b/2, .08)
            if q in (0, 2): add(m, kick(), t, .42)
            else: add(m, snare(), t, .28)
        if bar % 8 >= 2 or bar >= 8:
            for q, n in mel[bar % 4]:
                if not end or t0+q*b < end: add(m, brass(n, b*.8), t0+q*b, .13)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)
def upb(note, dur):
    t = t_(dur); f = midi(note); return lp(np.sin(2*np.pi*f*t) + .35*np.sin(4*np.pi*f*t), 900)*env(len(t), .004, dur*.6)
def pizz(note, dur=.4):
    t = t_(dur); f = midi(note); x = sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+6*k))/k for k in range(1, 6)); return x*np.minimum(1, t/.002)
def pizzicato(dur, whooshes=(), end=None, hits=()):
    """112 bpm: cuerdas en pizzicato, contrabajo y triángulo; gracioso, en Sol mayor."""
    b = 60/112; L = int((dur+2)*SR); m = np.zeros(L)
    prog = [(43, [67, 71, 74]), (45, [69, 72, 76]), (38, [66, 69, 72]), (43, [67, 71, 74])]
    mel = [[79, None, 78, 79, 83, None, 79, None], [81, None, 80, 81, 84, None, 81, None], [78, 79, 81, None, 74, None, 78, None], [79, None, 74, None, 71, None, 67, None]]
    for bar in range(int(dur/(4*b))+1):
        t0 = bar*4*b; root, ch = prog[bar % 4]
        for e in range(8):
            t = t0+e*b/2
            if end and t >= end: break
            if e in (0, 4): add(m, pizz(root if e == 0 else root+7 if root < 45 else root-5, .6), t, .55)
            if e in (2, 6):
                for n in ch: add(m, pizz(n), t, .14)
            n = mel[bar % 4][e]
            if n: add(m, pizz(n), t, .34)
            if e % 4 == 2: add(m, hat(True), t, .03)
            if e == 6 and bar % 2: add(m, pop(79), t+b/4, .12)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)
def box(note, dur=1.6):
    t = t_(dur); f = midi(note); return (np.sin(2*np.pi*f*t)*np.exp(-t*3.2) + .45*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*7) + .2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*14))
def vals(dur, whooshes=(), end=None, hits=()):
    """3/4 a 132 bpm: cajita musical con melodía propia, pad suave y cascabel. F Dm Bb C."""
    b = 60/132; L = int((dur+2)*SR); m = np.zeros(L)
    prog = [(53, [65, 69, 72]), (50, [65, 69, 74]), (58, [65, 70, 74]), (48, [64, 67, 72])]
    mel = [[84, 81, 77], [86, None, 81], [82, 86, 89], [88, 84, None], [81, 84, 89], [86, 81, 77], [79, 82, 86], [84, None, None]]
    for bar in range(int(dur/(3*b))+1):
        t0 = bar*3*b; root, ch = prog[bar % 4]
        add(m, pad(ch, 3*b+.3), t0, .13); add(m, upb(root-12, b*1.6), t0, .34)
        for q in (1, 2):
            for n in ch: add(m, box(n, .6), t0+q*b, .055)
        for q, n in enumerate(mel[bar % 8]):
            if n: add(m, box(n), t0+q*b, .26)
        if bar >= 2:
            for q in range(3): add(m, hat(), t0+q*b, .06 if q else .1)
    fx = fx_layer(L, whooshes, None, hits)
    if end:
        for i, n in enumerate((77, 81, 84, 89)): add(fx, box(n, 2.5), end+i*.07, .4)
    return finish(m + fx, dur)
def future(dur, whooshes=(), end=None, hits=()):
    """144 bpm half-time: acordes de supersaw con wobble, 808 y caja en el 3. Dm9 Bbmaj7 F C."""
    b = 60/144; L = int((dur+2)*SR); m = np.zeros(L)
    prog = [(38, [65, 69, 72, 76]), (34, [65, 70, 74, 77]), (41, [65, 69, 72, 79]), (36, [64, 67, 72, 76])]
    for bar in range(int(dur/(4*b))+1):
        t0 = bar*4*b
        if end and t0 >= end: break
        root, ch = prog[bar % 4]; d = 4*b; t = t_(d)
        x = sum(saw(midi(n), d, dt) for n in ch for dt in (-.006, 0, .006))/12
        wob = .25+.75*np.abs(np.sin(np.pi*t/(b/(1 if bar % 2 == 0 else 1.5)*1)))
        drop = bar >= 1
        if end: x = x*(np.arange(len(x))/SR+t0 < end)
        add(m, lp(x, 5200 if drop else 1400)*(wob if drop else .8), t0, .42)
        if drop:
            for q in (0, 1.5, 2.75):
                if not end or t0+q*b < end: add(m, kick(), t0+q*b, .5)
            if not end or t0+2*b < end: add(m, snare(), t0+2*b, .42); add(m, clap(), t0+2*b, .2)
            s = t_(b*1.4); add(m, np.tanh(1.6*np.sin(2*np.pi*midi(root)*s))*env(len(s), .004, b*1.1), t0, .34)
            for h in range(16):
                if not end or t0+h*b/4 < end: add(m, hat(h == 14), t0+h*b/4, .07 if h % 2 == 0 else .035)
        for k, n in enumerate((ch[3]+12, ch[2]+12, ch[1]+12, ch[2]+12)):
            if not end or t0+(k+.5)*b < end: add(m, pluck(n, .25), t0+(k+.5)*b, .10)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

def mux(video, wav, out):
    """-14 LUFS con limitador de picos (loudnorm solo dejaba picos por encima de 0 dBFS)."""
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(video), '-i', str(wav), '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-af', 'loudnorm=I=-14:TP=-2:LRA=7,aresample=44100,alimiter=limit=0.74:level=false', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-shortest', str(out)], check=True)

if __name__ == '__main__':
    import reels10 as R
    jobs = {'horario-especial-google': lambda: ska(15.5, whooshes=[2.6, 4.5, 6.4], end=12.45, hits=[6.7, 7.5, 8.3, 9.1, 10.2, 11.0]),
            'estudio-inventado': lambda: pizzicato(13.0, whooshes=[3.0, 6.0], end=9.05, hits=[7.6]),
            'arbolito-de-marca': lambda: vals(14.5, whooshes=[2.9, 4.8, 6.6, 8.4, 10.0], end=11.85),
            'celular-nuevo': lambda: future(15.5, whooshes=[4.2, 7.4, 10.4], end=11.95, hits=[1.1, 2.6, 5.6, 8.8])}
    for n, fn in jobs.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
        w = R.OUT/n/'musica.wav'; wavfile.write(w, SR, fn()); mux(R.OUT/n/'video.mp4', w, R.OUT/n/f'triweb-{n}.mp4'); print('ok', n)
