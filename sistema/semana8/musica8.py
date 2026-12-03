"""Música original semana del 7/12: pop navideño con cascabeles (A), phonk (B), cuarteto (C), reggae one drop (D).
Sincronizada con los golpes de cada reel; normalizada a -14 LUFS en mux()."""
import sys
for p in ('/home/claude/triweb/audio', '/home/claude/triweb/semana3', '/home/claude/triweb/semana7', '/home/claude/triweb/semana8'): sys.path.insert(0, p)
import numpy as np
from scipy.io import wavfile
from musica import *
from musica_variada import finish, fx_layer, snare, keys, b808

def sleigh(dur=0.12):
    n = rng.standard_normal(int(SR*dur)); return bp(n, 5000, 12000)*env(len(n), 0.001, 0.05)

def glock(note, dur=0.6):
    t = t_(dur); f = midi(note)
    return (np.sin(2*np.pi*f*t) + 0.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*12))*np.exp(-t*5)

def navidad(dur, whooshes=(), end=None, hits=()):
    """116 bpm, cascabeles en corcheas, bombo 4x4, palmas en 2 y 4, bajo en negras y melodía original de glockenspiel (C-Am-F-G)."""
    beat = 60/116; L = int((dur+2)*SR); m = np.zeros(L)
    prog = [(36, [60, 64, 67]), (33, [57, 60, 64]), (29, [57, 60, 65]), (31, [59, 62, 67])]
    mel = [[76, 79, 81, 79], [76, 72, 74, 76], [77, 76, 74, 72], [74, 71, 74, 79]]
    for bar in range(int(dur/(4*beat))+1):
        t0 = bar*4*beat; root, ch = prog[bar % 4]
        for q in range(4):
            t = t0 + q*beat
            if end and t >= end: break
            add(m, kick(), t, 0.45)
            if q % 2: add(m, clap(), t, 0.2)
            add(m, sleigh(), t, 0.07); add(m, sleigh(), t + beat/2, 0.11)
            add(m, lp(bass(root, beat*0.8), 420), t, 0.36)
            add(m, glock(mel[bar % 4][q], 0.7), t, 0.12)
        if not end or t0 < end: add(m, pad(ch, 4*beat), t0, 0.08)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

def cowbell(note, dur=0.25):
    t = t_(dur); f = midi(note)
    x = np.sign(np.sin(2*np.pi*f*t)) + np.sign(np.sin(2*np.pi*f*1.48*t)); return bp(x, 500, 4000)*np.exp(-t*14)*0.5

def phonk(dur, whooshes=(), end=None, hits=()):
    """140 bpm (medio tiempo), 808 con glide, cencerro en melodía de 16avos, hats en tresillos y caja en el 3."""
    beat = 60/140; s16 = beat/4; L = int((dur+2)*SR); m = np.zeros(L)
    cb = [73, 73, 76, 73, 71, 73, 68, 71, 73, 73, 76, 78, 76, 73, 71, 68]
    for bar in range(int(dur/(4*beat))+1):
        t0 = bar*4*beat
        for i in range(16):
            t = t0 + i*s16
            if end and t >= end: break
            if i in (0, 10): add(m, kick(), t, 0.55); add(m, b808(37 if bar % 2 == 0 else 35, beat*1.4), t, 0.4)
            if i == 8: add(m, snare(), t, 0.32)
            add(m, cowbell(cb[i]), t, 0.12 if i % 2 == 0 else 0.07)
        for k in range(12):
            tt = t0 + k*beat/3
            if not end or tt < end: add(m, hat(), tt, 0.05)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

def guira(dur=0.07):
    n = rng.standard_normal(int(SR*dur)); return hp(n, 5000)*env(len(n), 0.002, 0.03)

def cuarteto(dur, whooshes=(), end=None, hits=()):
    """'Tunga-tunga' cordobés a 128 bpm: bajo en el tiempo, acorde de piano a contratiempo, güira en corcheas y bombo leve (Am-Dm-G-C)."""
    beat = 60/128; L = int((dur+2)*SR); m = np.zeros(L)
    prog = [(45, [69, 72, 76]), (38, [69, 74, 77]), (43, [67, 71, 74]), (36, [67, 72, 76])]
    riff = [81, 79, 77, 76, 77, 76, 74, 72]
    for bar in range(int(dur/(4*beat))+1):
        t0 = bar*4*beat; root, ch = prog[bar % 4]
        for q in range(4):
            t = t0 + q*beat
            if end and t >= end: break
            add(m, lp(bass(root - (0 if q % 2 == 0 else -7), beat*0.45), 450), t, 0.42)
            add(m, kick(), t, 0.3)
            add(m, keys(ch, beat*0.35), t + beat/2, 0.16)
            add(m, guira(), t, 0.05); add(m, guira(), t + beat/2, 0.08)
        if bar % 2 == 1 and (not end or t0 < end):
            for k, n in enumerate(riff): add(m, pluck(n, 0.18), t0 + k*beat/2, 0.07)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

def reggae(dur, whooshes=(), end=None, hits=()):
    """One drop a 80 bpm: bombo y rim en el 3, 'skank' de órgano a contratiempo, bajo melódico y hats suaves (G-Em-C-D)."""
    beat = 60/80; L = int((dur+2)*SR); m = np.zeros(L)
    prog = [(43, [67, 71, 74]), (40, [67, 71, 76]), (36, [64, 67, 72]), (38, [66, 69, 74])]
    for bar in range(int(dur/(4*beat))+1):
        t0 = bar*4*beat; root, ch = prog[bar % 4]
        for q in range(4):
            t = t0 + q*beat
            if end and t >= end: break
            if q == 2: add(m, kick(), t, 0.5); add(m, hp(snare(), 1500), t, 0.18)
            add(m, hp(keys(ch, beat*0.22), 300), t + beat/2, 0.2)
            add(m, hat(), t + beat/2, 0.04); add(m, hat(), t + beat*0.83, 0.03)
            add(m, lp(bass(root - 12 + [0, 0, 7, 5][q], beat*0.7), 300), t + (0 if q != 1 else beat/2), 0.5)
    return finish(m + fx_layer(L, whooshes, end, hits), dur)

if __name__ == '__main__':
    import reels8 as R
    O = R.OUT
    jobs = {
      'querido-papa-noel': lambda: navidad(13.0, whooshes=[2.3, 4.2, 6.1, 8.0], end=10.05, hits=[1.05, 2.6, 4.5, 6.4, 8.3]),
      'google-23': lambda: phonk(14.0, whooshes=[2.4, 7.0, 7.4], end=10.75, hits=[0.1, 1.2, 6.6, 8.1]),
      'caso-dalinger-reel': lambda: cuarteto(16.0, whooshes=[2.2, 9.0], end=12.15, hits=[3.0, 3.9, 6.5, 10.0]),
      'vacaciones-checklist': lambda: reggae(16.0, whooshes=[2.4, 4.2, 6.0, 7.8, 9.6], end=12.15, hits=[2.9, 4.7, 6.5, 8.3, 10.1]),
    }
    for name, fn in jobs.items():
        if len(sys.argv) > 1 and name not in sys.argv[1:]: continue
        wav = O/name/'musica.wav'; wavfile.write(wav, SR, fn())
        mux(O/name/'video.mp4', wav, O/name/f'triweb-{name}.mp4'); print('ok', name)
