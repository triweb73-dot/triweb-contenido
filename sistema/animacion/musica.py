"""Música original de "La semilla": house juguetón de marimba, 120 bpm, 6 compases, sincronizada golpe a golpe. Las colas dan la vuelta para que el loop no se corte."""
import sys, pathlib
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
SR = 48000; DUR = 12; n = SR*DUR; L = np.zeros(n); R = np.zeros(n); DL = np.zeros(n); DR = np.zeros(n)
rng = np.random.default_rng(73)
T = lambda d: np.arange(int(d*SR))/SR
hz = lambda m: 440*2**((m-69)/12)
def flt(x, f, k='low'): return sosfilt(butter(2, f, k, fs=SR, output='sos'), x)
def put(x, t, g=.3, pan=0, send=0.):
    i = (int(t*SR)+np.arange(len(x))) % n; a, b = np.sqrt((1-pan)/2), np.sqrt((1+pan)/2)
    np.add.at(L, i, x*g*a*1.41); np.add.at(R, i, x*g*b*1.41)
    if send: np.add.at(DL, i, x*g*send*a); np.add.at(DR, i, x*g*send*b)
def fade(x, a=.002, r=.01):
    x = x.copy(); k, q = int(a*SR), int(r*SR); x[:k] *= np.linspace(0, 1, k); x[-q:] *= np.linspace(1, 0, q); return x
def marimba(m, d=.5): t = T(d); f = hz(m); return fade(np.sin(2*np.pi*f*t)*np.exp(-t*9)+.35*np.sin(2*np.pi*3.93*f*t)*np.exp(-t*28)+.12*np.sin(2*np.pi*9.2*f*t)*np.exp(-t*60))
def kick(): t = T(.32); return fade(np.sin(2*np.pi*(48*t+110/28*(1-np.exp(-28*t))))*np.exp(-t*11)+.25*rng.normal(size=len(t))*np.exp(-t*400))
def noise(d, f, k, dec): t = T(d); return fade(flt(rng.normal(size=len(t)), f, k)*np.exp(-t*dec))
def clap(): return sum(np.pad(noise(.2, [900, 5000], 'band', 24), (int(o*SR), int(.03*SR)-int(o*SR))) for o in (0, .012, .024))
def bass(m, d): t = T(d); f = hz(m); return fade(flt(np.tanh(2*np.sin(2*np.pi*f*t)+.6*np.sin(4*np.pi*f*t)), 700)*np.exp(-t*3), .004, .02)
def pad(ms, d): t = T(d); x = sum(np.sin(2*np.pi*hz(m)*t+k)+.4*np.sin(2*np.pi*hz(m)*1.004*t) for k, m in enumerate(ms))/len(ms); return x*np.sin(np.pi*t/d)**.7
def boing(m, up, d=.45): t = T(d); f = hz(m)*(1+up*t/d+.05*np.sin(2*np.pi*9*t)*np.exp(-6*t)); return fade(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7))
def whoosh(d, rise=True):
    t = T(d); x = rng.normal(size=len(t)); a = flt(x, [300, 1200], 'band'); b = flt(x, [2000, 7000], 'band'); p = t/d if rise else 1-t/d
    return fade((a*(1-p)+b*p)*(p**2 if rise else p**1.5)*1.4, .01, .02)
def pop(m): t = T(.09); return fade(np.sin(2*np.pi*np.cumsum(hz(m)*(1+1.2*t/.09))/SR)*np.exp(-t*30))
def click(): return fade(noise(.03, 2500, 'high', 160)+.8*np.sin(2*np.pi*1900*T(.03))*np.exp(-T(.03)*180), .0005, .005)
# armonía por compás (2 s): Am7 Fmaj7 C G | Fmaj7 -> C (llegada)
CH = [(45, [57, 64, 67, 72]), (41, [57, 60, 64, 69]), (48, [55, 60, 64, 71]), (43, [55, 59, 62, 69]), (41, [57, 60, 64, 67]), (48, [60, 64, 67, 71])]
for i, (r, c) in enumerate(CH): put(pad(c, 2.4), i*2-.15, .11, 0, .3)
# 0-2: rebotes
for h, m in ((.5, 57), (1, 64), (1.5, 69)): put(kick(), h, .55); put(boing(m, .6), h+.03, .26, 0, .5); put(marimba(m+12), h+.11, .3, 0, .5)
put(whoosh(.5), 1.6, .22, 0, .2); put(whoosh(.5, False), 2.05, .1)
# batería
for q in range(4, 24):
    t = q*.5
    if 8 <= t < 8.3 or t == 9.5 or t >= 11.5: continue
    if not (8 <= t < 10): put(kick(), t, .6)
    if q % 2 and t > 3 and not (8 <= t < 10): put(clap(), t, .2, 0, .15)
for k in range(16, 92):
    t = k*.125
    if 8 <= t < 8.5: continue
    put(noise(.05, 7000, 'high', 90 if k % 4 != 2 else 35), t, (.13 if k % 4 == 2 else .05)*(1 if t >= 3 else .6), .25*(-1)**k)
for i in range(1, 6):
    r = CH[i][0]
    if i == 4: continue
    for o, g in ((0, .4), (.375, .28), (.75, .34), (1.25, .3), (1.5, .34)):
        if i*2+o < 11.4: put(bass(r-12 if r > 45 else r, .28), i*2+o, g)
# melodía
pat = [0, 2, 3, 1, 2, 3, 1, 2]
for i in range(1, 6):
    c = CH[i][1]
    for k, p in enumerate(pat):
        t = i*2+k*.25+(.125 if k % 3 == 2 else 0)
        if t < 11.3 and not 8 <= t < 8.3: put(marimba(c[p]+12), t, .2, .35*(-1)**k, .35)
# efectos sincronizados
for k, t in enumerate((2.2, 2.25, 2.3, 2.45, 2.86, 2.93, 3.0, 3.2)): put(pop(76+[0, 2, 4, 7, 9, 12, 14, 16][k]), t, .16, .1*(k % 3-1), .3)
put(click(), 3.5, .6); put(whoosh(.5, False), 3.5, .26); put(whoosh(.35), 3.72, .12)
for t in (4.5, 5, 5.5): put(click(), t, .4); put(whoosh(.22, False), t, .22)
put(whoosh(.45), 5.9, .2)
for k in range(8): put(pop([72, 74, 76, 79, 81, 84, 86, 88][k]), 6.5+k*.125, .2, [0, 0, .6, -.6, -.4, .4, .6, -.6][k], .4)
for k, m in enumerate((72, 76, 79, 84)): put(marimba(m+12, .8), 7.5+k*.03, .22, 0, .6)
put(whoosh(.33), 7.97, .3)
# 8.3-9.5: la línea se enrolla (subida)
for k in range(10): put(marimba(65+[0, 2, 4, 7, 9, 12, 14, 16, 19, 21][k]), 8.375+k*.125, .15+.014*k, .5*np.sin(k*1.3), .5)
put(whoosh(1.2), 8.35, .24)
t = T(.45); put(fade(np.sin(2*np.pi*np.cumsum(1500*np.exp(-t*3))/SR)*.6), 9.55, .12, 0, .3)  # caída
# 10: la semilla encaja
put(kick(), 10, .5); tt = T(1.2); put(fade(np.sin(2*np.pi*(38*tt+4*(1-np.exp(-9*tt))))*np.exp(-tt*3.5), .002, .1), 10, .5)
put(noise(1.4, 4500, 'high', 3.2), 10, .16, 0, .3)
for k, m in enumerate((60, 67, 72, 76, 79, 84, 88)): put(marimba(m, 1.2), 10+k*.012, .2, .2*(k-3)/3, .6)
put(boing(69, .8), 11.08, .22, 0, .5); put(whoosh(.7), 11.1, .2)
for k, m in enumerate((88, 84, 79, 76)): put(marimba(m), 11.25+k*.125, .15, .3*(-1)**k, .5)
# eco corchea con puntillo, circular
for g, d in ((.5, .375), (.26, .75), (.13, 1.125)): L += g*np.roll(DR, int(d*SR)); R += g*np.roll(DL, int(d*SR))
x = np.c_[L, R]; x = x/np.abs(x).max()*2.4; x = np.tanh(x)*.84
out = pathlib.Path(sys.argv[1]); wavfile.write(out, SR, (x*32767).astype(np.int16))
