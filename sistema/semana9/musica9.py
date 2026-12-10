"""Música original semana del 14/12: jazz swing (A), synth-pop ochentoso (B), jersey club (C), breakbeat (D).
Géneros que no se usaron en semanas anteriores. Sincronizada con los golpes de cada reel; normalizada a -14 LUFS en mux()."""
import sys
for p in ('/home/claude/triweb/audio', '/home/claude/triweb/semana3', '/home/claude/triweb/semana9'): sys.path.insert(0, p)
import numpy as np
from scipy.io import wavfile
from musica import *
from musica_variada import finish, fx_layer, snare, keys

def ride(dur=0.35):
    n = rng.standard_normal(int(SR*dur)); return hp(n, 6000)*env(len(n), 0.001, 0.12)*0.6

def upright(note, dur):
    t = t_(dur); f = midi(note)
    x = np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*2*f*t); return lp(x, 900)*env(len(t), 0.004, dur*0.6)

def piano(notes, dur):
    t = t_(dur); x = sum(np.sin(2*np.pi*midi(n)*t) + 0.25*np.sin(2*np.pi*2*midi(n)*t) for n in notes)
    return x*np.exp(-t*4)/len(notes)

def jazz(dur, whooshes=(), end=None, hits=()):
    """140 bpm swing: walking bass, ride con swing, piano comping en ii-V-I (Dm7 G7 Cmaj7 A7)."""
    beat = 60/140; L = int((dur+2)*SR); m = np.zeros(L)
    prog = [([38, 41, 45, 43], [62, 65, 69, 72]), ([43, 47, 50, 49], [59, 62, 65, 69]), ([36, 40, 43, 45], [60, 64, 67, 71]), ([45, 44, 43, 40], [61, 64, 67, 70])]
    for bar in range(int(dur/(4*beat))+1):
        t0 = bar*4*beat; walk, ch = prog[bar % 4]
        for q in range(4):
            t = t0 + q*beat
            if end and t >= end: break
            add(m, upright(walk[q], beat*0.95), t, 0.5)
            add(m, ride(), t, 0.10);
            if q % 2: add(m, ride(0.15), t + beat*0.66, 0.07); add(m, hat(), t, 0.05)
            if q in (1, 3): add(m, piano(ch, beat*0.5), t + (beat*0.66 if q == 3 else 0), 0.16)
        if bar % 2 == 0 and (not end or t0 < end): add(m, kick()*0.5, t0, 0.2)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

def gated(dur=0.22):
    n = rng.standard_normal(int(SR*dur)); g = np.ones(len(n)); g[int(SR*0.16):] = 0
    return bp(n, 800, 9000)*g*0.8 + snare()[:len(n)]*0.6

def synthpop(dur, whooshes=(), end=None, hits=()):
    """118 bpm: bombo 4x4, caja gated en 2 y 4, bajo en corcheas, arpegio de sierra (F-G-Em-Am)."""
    beat = 60/118; L = int((dur+2)*SR); m = np.zeros(L)
    prog = [(41, [65, 69, 72]), (43, [67, 71, 74]), (40, [64, 67, 71]), (45, [69, 72, 76])]
    for bar in range(int(dur/(4*beat))+1):
        t0 = bar*4*beat; root, ch = prog[bar % 4]
        for e in range(8):
            t = t0 + e*beat/2
            if end and t >= end: break
            if e % 2 == 0: add(m, kick(), t, 0.42)
            if e in (2, 6): add(m, gated(), t, 0.3)
            add(m, hat(), t + beat/4, 0.04)
            add(m, lp(saw(midi(root), beat*0.45), 500)*env(int(SR*beat*0.45), 0.003, 0.15), t, 0.22)
            n = ch[e % 3] + (12 if e >= 6 else 0)
            add(m, lp(saw(midi(n), beat*0.4, 0.004), 3200)*env(int(SR*beat*0.4), 0.002, 0.12), t, 0.06)
        if not end or t0 < end: add(m, pad(ch, 4*beat), t0, 0.06)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

def squeak(pitch=1800, dur=0.09):
    t = t_(dur); f = pitch*(1 + 0.6*t/dur); return np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(t), 0.002, 0.05)*0.5

def jersey(dur, whooshes=(), end=None, hits=()):
    """140 bpm jersey club: patrón de bombo 1, 2, 3-y, 4, 4-y (tresillos al final), muestra de "cama" que chirría, palmas, acorde menor cortado."""
    beat = 60/140; L = int((dur+2)*SR); m = np.zeros(L)
    kpat = [0, 1, 2.5, 3, 3.33, 3.66]
    chords = [[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 55, 59]]
    for bar in range(int(dur/(4*beat))+1):
        t0 = bar*4*beat
        if end and t0 >= end: break
        for k in kpat:
            if not end or t0 + k*beat < end: add(m, kick(), t0 + k*beat, 0.45)
        for q in (1, 3): add(m, clap(), t0 + q*beat, 0.22)
        for s in range(8): add(m, hat(), t0 + s*beat/2 + beat/4, 0.035)
        add(m, squeak(), t0 + 1.5*beat, 0.15); add(m, squeak(2200), t0 + 3.5*beat, 0.12)
        ch = chords[bar % 4]
        for q in (0, 0.75, 2):
            add(m, hp(keys(ch, beat*0.3), 250), t0 + q*beat, 0.16)
        add(m, lp(bass(ch[0]-24, beat*1.5), 300), t0, 0.35)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

def breakbeat(dur, whooshes=(), end=None, hits=()):
    """125 bpm breakbeat: bombo en 1 y 2-y, caja en 2 y 4 con fantasmas, bajo reese, stab de órgano."""
    beat = 60/125; s16 = beat/4; L = int((dur+2)*SR); m = np.zeros(L)
    kicks = [0, 6, 10]; snares = [4, 12]; ghosts = [7, 15]
    roots = [38, 38, 41, 36]
    for bar in range(int(dur/(16*s16))+1):
        t0 = bar*16*s16
        if end and t0 >= end: break
        for k in kicks: add(m, kick(), t0 + k*s16, 0.5)
        for s in snares: add(m, snare(), t0 + s*s16, 0.36)
        for g in ghosts: add(m, snare(), t0 + g*s16, 0.08)
        for h in range(16): add(m, hat(h % 4 == 2), t0 + h*s16, 0.03 if h % 2 else 0.05)
        r = roots[bar % 4]
        add(m, lp(saw(midi(r), 4*beat*0.9, 0.006), 380)*env(int(SR*4*beat*0.9), 0.01, 1.2), t0, 0.3)
        for q in (1.5, 3.5): add(m, hp(keys([r+24, r+27, r+31], beat*0.25), 400), t0 + q*beat, 0.14)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

if __name__ == '__main__':
    import reels9 as R
    O = R.OUT
    jobs = {
      'te-buscan-86': lambda: jazz(14.0, whooshes=[2.8, 5.1, 7.3], end=9.95, hits=[0.7, 3.45, 5.65, 7.85]),
      'dame-una-senal': lambda: synthpop(12.5, whooshes=[2.5], end=9.45, hits=[2.9, 4.5, 6.1, 7.7]),
      'aguinaldo-tickets': lambda: jersey(15.0, whooshes=[2.4, 2.6, 4.6], end=10.4, hits=[0.7, 7.0]),
      'de-40-tomas-a-12-segundos': lambda: breakbeat(16.0, whooshes=[2.4, 6.2, 10.2], end=12.95, hits=[0.35, 4.6, 8.2]),
    }
    for name, fn in jobs.items():
        if len(sys.argv) > 1 and name not in sys.argv[1:]: continue
        wav = O/name/'musica.wav'; wavfile.write(wav, SR, fn())
        mux(O/name/'video.mp4', wav, O/name/f'triweb-{name}.mp4'); print('ok', name)
