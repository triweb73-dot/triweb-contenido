"""Música original semana del 4/1/2027: rock de estadio (A), lounge de vibráfono con scratch (B), merengue (C), afrobeat (D). Géneros sin uso previo.
Sincronizada con los cambios de escena (whooshes) y los golpes (hits); -14 LUFS con limitador (mux de musica10)."""
import sys
for p in ('/home/claude/triweb/audio', '/home/claude/triweb/semana3', '/home/claude/triweb/semana10', '/home/claude/triweb/semana12'): sys.path.insert(0, p)
import numpy as np
from scipy.io import wavfile
from musica import *
from musica_variada import finish, fx_layer, snare
from musica10 import mux, upb, brass

R = np.random.default_rng(12)
def noise(d): return R.standard_normal(int(d*SR))

# ---------- A · ROCK DE ESTADIO 132 bpm: stomp-stomp-clap, power chords distorsionados, bajo en corcheas. E5 C5 D5 A5 ----------
def stomp():
    t = t_(.35); body = np.sin(2*np.pi*np.cumsum(60 + 60*np.exp(-t/.03))/SR)*np.exp(-t*9)
    return body + .5*lp(noise(.35), 900)*np.exp(-t*25)
def power(root, dur):
    x = sum(saw(midi(n), dur, d) for n in (root, root+7, root+12) for d in (-.003, .003))/6
    x = np.tanh(x*6)/np.tanh(6); x = lp(x, 2800)
    return x*env(len(x), .004, dur*.85)
def rock(dur, whooshes=(), end=None, hits=()):
    b = 60/132; L = int((dur+2)*SR); m = np.zeros(L)
    prog = [40, 36, 38, 45]
    for bar in range(int(dur/(4*b))+1):
        t0 = bar*4*b
        if end and t0 >= end: break
        root = prog[bar % 4]
        for q in range(4):
            t = t0+q*b
            if q in (0, 2): add(m, stomp(), t, .7); add(m, stomp(), t+b/2, .6)
            else: add(m, clap(), t, .5); add(m, snare(), t, .25)
            for e in range(2): add(m, upb(root-12, b*.45), t+e*b/2, .35)
            add(m, hat(), t+b/2, .06)
        add(m, power(root+12, 2*b*.95), t0, .26); add(m, power(root+12, 2*b*.95), t0+2*b, .22)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

# ---------- B · LOUNGE DE ASCENSOR 96 bpm con vibráfono → frenada de cinta + scratch en la revelación → vuelve con batería ----------
def vib(note, dur=1.2):
    t = t_(dur); f = midi(note); x = np.sin(2*np.pi*f*t) + .25*np.sin(2*np.pi*f*4*t)*np.exp(-t*8)
    return x*(1+.35*np.sin(2*np.pi*5.5*t))*np.exp(-t*2.2)*env(len(t), .002, dur)
def lounge_bed(dur, drums=False, start_bar=0):
    b = 60/96; L = int((dur+1)*SR); m = np.zeros(L)
    prog = [(41, [64, 69, 72, 76]), (43, [65, 69, 72, 77]), (38, [62, 65, 69, 72]), (43, [62, 65, 71, 74])]  # Fmaj7 G Dm7 G7
    mel = [[81, 79, 76, 72], [77, 76, 74, 76], [74, 72, 69, 72], [74, 77, 79, 83]]
    for bar in range(int(dur/(4*b))+1):
        t0 = bar*4*b; root, ch = prog[(bar+start_bar) % 4]
        add(m, pad(ch, 4*b), t0, .07); add(m, upb(root-12, b*1.5), t0, .4); add(m, upb(root-5, b*1.5), t0+2*b, .32)
        for k, n in enumerate(mel[(bar+start_bar) % 4]): add(m, vib(n), t0+k*b + (.5*b if k % 2 else 0)*.0, .16)
        for q in range(4):
            add(m, hat(), t0+q*b+b*.66, .05 if drums else .03)
            if drums:
                if q in (0, 2): add(m, kick(), t0+q*b, .35)
                if q in (1, 3): add(m, snare(), t0+q*b, .18)
    return m
def tape_stop(x, d=.35):
    n = int(d*SR); seg = x[-n:]; sp = np.linspace(1, .05, n); idx = np.cumsum(sp); idx = idx[idx < n-1]
    y = np.interp(idx, np.arange(n), seg) * np.linspace(1, 0, len(idx)); return np.concatenate([x[:-n], y])
def scratch(d=.35):
    t = t_(d); f = 600 + 1400*np.abs(np.sin(2*np.pi*7*t)); x = bp(noise(d), 400, 4000)
    return x*np.abs(np.sin(2*np.pi*np.cumsum(f)/SR*.05))*np.exp(-t*3)
def lounge(dur, cut=3.2, back=3.45, whooshes=(), end=None, hits=()):
    L = int((dur+2)*SR); m = np.zeros(L)
    a = tape_stop(lounge_bed(cut+.1)[:int(cut*SR)]); m[:len(a)] += a
    add(m, scratch(), cut-.05, .9)
    bpart = lounge_bed(dur-back, drums=True, start_bar=2); add(m, bpart[:int((end-back)*SR) if end else len(bpart)], back, 1)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

# ---------- C · MERENGUE 130 bpm: tambora, güira en semicorcheas, acordeón, bajo tumbado. G D7 G C ----------
def tambora(slap=False):
    t = t_(.25); x = np.sin(2*np.pi*np.cumsum(140*(1+.3*np.exp(-t*30)))/SR)*np.exp(-t*14)
    return x + (bp(noise(.25), 1200, 5000)*np.exp(-t*40)*.8 if slap else 0)
def guira(acc=False):
    t = t_(.07); return bp(noise(.07), 4000, 11000)*np.exp(-t*(30 if acc else 60))
def acordeon(note, dur):
    t = t_(dur); f = midi(note)*(1+.004*np.sin(2*np.pi*5*t))
    x = lp(saw(f, dur, .002) + .6*np.sign(np.sin(2*np.pi*f*1.003*t)), 3000)
    return x*env(len(x), .01, dur*.8)*.5
def merengue(dur, whooshes=(), end=None, hits=()):
    b = 60/130; L = int((dur+2)*SR); m = np.zeros(L)
    prog = [(43, [67, 71, 74]), (38, [66, 69, 72]), (43, [67, 71, 74]), (36, [64, 67, 72])]
    mel = [[79, 78, 79, 81, 83, 81, 79, 74], [78, 76, 78, 79, 81, 79, 78, 74], [79, 81, 83, 86, 83, 81, 79, 78], [76, 79, 84, 83, 81, 79, 76, 74]]
    for bar in range(int(dur/(4*b))+1):
        t0 = bar*4*b
        if end and t0 >= end: break
        root, ch = prog[bar % 4]
        for s16 in range(16):
            t = t0+s16*b/4
            if end and t >= end: break
            add(m, guira(s16 % 4 == 0), t, .16 if s16 % 4 == 0 else .09)
        for q in range(4):
            t = t0+q*b
            add(m, tambora(q in (1, 3)), t, .45); add(m, tambora(), t+b*.75, .25) if q == 3 else None
            add(m, kick(), t, .3 if q in (0, 2) else .12)
        for e, off in enumerate((0, 1.5, 2, 3.5)): add(m, upb(root - (0 if e % 2 == 0 else 5), b*.4), t0+off*b, .4)
        for k, n in enumerate(mel[bar % 4]):
            if not end or t0+k*b/2 < end: add(m, acordeon(n, b*.45), t0+k*b/2, .14)
        for q in range(4): add(m, acordeon(ch[0], b*.2)+acordeon(ch[2], b*.2), t0+q*b+b/2, .06)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

# ---------- D · AFROBEAT 108 bpm: shekere, guitarra rítmica apagada, bajo sincopado, golpes de vientos. Dm7 G7 ----------
def shekere(acc=False):
    t = t_(.09); return bp(noise(.09), 2500, 9000)*np.exp(-t*(25 if acc else 45))
def mute_gtr(notes, dur=.12):
    t = t_(dur); return lp(sum(saw(midi(n), dur) for n in notes)/len(notes), 2200)*np.exp(-t*30)
def conga(f=220):
    t = t_(.3); return np.sin(2*np.pi*f*t*(1+.2*np.exp(-t*40)))*np.exp(-t*12)
def afrobeat(dur, whooshes=(), end=None, hits=()):
    b = 60/108; L = int((dur+2)*SR); m = np.zeros(L)
    prog = [(38, [62, 65, 69, 72]), (43, [62, 65, 67, 71])]
    bass_pat = [(0, 0), (.75, 0), (1.5, 7), (2.5, 10), (3.0, 12), (3.5, 10)]
    gtr = [.5, 1.25, 1.5, 2.5, 3.25, 3.5]
    for bar in range(int(dur/(4*b))+1):
        t0 = bar*4*b
        if end and t0 >= end: break
        root, ch = prog[(bar//2) % 2]
        for s16 in range(16):
            t = t0+s16*b/4
            if end and t >= end: break
            add(m, shekere(s16 % 4 == 2), t, .12)
        for q in range(4):
            add(m, kick(), t0+q*b, .38 if q in (0, 2) else .2)
            if q in (1, 3): add(m, snare(), t0+q*b, .16)
            add(m, conga(330 if q % 2 else 220), t0+q*b+b*.75, .15)
        for off, iv in bass_pat: add(m, upb(root+iv-12, b*.4), t0+off*b, .42)
        for off in gtr: add(m, mute_gtr([n+12 for n in ch[1:]]), t0+off*b, .2)
        if bar % 2 == 1:
            for k, n in enumerate((74, 72, 69)): add(m, brass(n, b*.35), t0+(2+k*.5)*b, .25)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

if __name__ == '__main__':
    import reels12 as RR
    jobs = {'rutina-enero-web': lambda: rock(15.5, whooshes=[2.6, 5.9, 9.2, 12.5], end=12.65, hits=[3.8, 4.35, 4.9, 7.1, 7.65, 8.2, 10.4, 10.95, 11.5]),
            'ahora-no-mi-amor': lambda: lounge(12.0, whooshes=[2.4, 6.6, 9.6], end=9.75, hits=[5.6]),
            'logo-foto-perfil': lambda: merengue(14.5, whooshes=[2.4, 6.2, 10.0, 12.0], end=12.15, hits=[4.25, 8.05, 11.85]),
            'asi-nace-una-web': lambda: afrobeat(16.0, whooshes=[2.4, 5.0, 8.0, 11.0, 13.4, 13.9], end=14.05, hits=[13.0])}
    for n, fn in jobs.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
        w = RR.OUT/n/'musica.wav'; wavfile.write(w, SR, fn()); mux(RR.OUT/n/'video.mp4', w, RR.OUT/n/f'triweb-{n}.mp4'); print('ok', n)
