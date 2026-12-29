"""Saca la línea central del Nudo (logo2) para poder animarlo como un solo trazo continuo. Escribe curva.json."""
import re, sys, json, pathlib
import numpy as np
AQUI = pathlib.Path(__file__).parent
sys.path.insert(0, str(AQUI.parent/'logo2'))
from nudo_nuevo import KNOT
def poly(d): return np.array([[float(a) for a in m] for m in re.findall(r'[ML]([\d.]+) ([\d.]+)', d)])
def dens(p, n=600):
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; u = np.linspace(0, s[-1], n)
    return np.c_[np.interp(u, s, p[:, 0]), np.interp(u, s, p[:, 1])]
P = [poly(x) for x in KNOT.split('Z') if x.strip()]
def near(p, q): return int(np.argmin(np.hypot(*(p-np.array(q)).T)))
# (esquinas del extremo inicial y final de cada pieza): borde A de a0 a a1, borde B de b0 a b1
C = [((543, 800), (842, 489), (606.8, 752), (756, 455)),
     ((516, 471), (649, 898), (527, 551), (712, 840.6)),
     ((818, 639), (370, 551), (747, 597.5), (399, 635))]
def arc(p, i, j):
    f = p[i:j+1] if i <= j else np.r_[p[i:], p[:j+1]]
    g = p[j:i+1][::-1] if j <= i else np.r_[p[j:], p[:i+1]][::-1]
    L = lambda a: np.hypot(*np.diff(a, axis=0).T).sum()
    return f, g
mids, W = [], []
for p, (a0, a1, b0, b1) in zip(P, C):
    ia, ja, ib, jb = [near(p, q) for q in (a0, a1, b0, b1)]
    A = next(e for e in arc(p, ia, ja) if not any((e == p[ib]).all(1))); B = next(e for e in arc(p, ib, jb) if not any((e == p[ia]).all(1)))
    A, B = dens(A), dens(B); m = []
    for a in A[25:-25]:
        d = np.hypot(*(B-a).T); k = d.argmin()
        if 8 < k < 591: m.append((a+B[k])/2); W.append(d[k])
    mids.append(np.array(m))
ring = np.r_[mids[0], mids[2], mids[1]]
# curva cerrada suave: serie de Fourier por mínimos cuadrados, con el parámetro reajustado por longitud
z = ring[:, 0]+1j*ring[:, 1]; s = np.r_[0, np.cumsum(abs(np.diff(z)))]; tot = s[-1]+abs(z[0]-z[-1]); u = s/tot
ks = np.arange(-14, 15); c = np.linalg.lstsq(np.exp(2j*np.pi*np.outer(u, ks)), z, rcond=None)[0]
uu = np.linspace(0, 1, 6001); zz = np.exp(2j*np.pi*np.outer(uu, ks))@c
ss = np.r_[0, np.cumsum(abs(np.diff(zz)))]; ss /= ss[-1]
N = 480; k = np.interp(np.linspace(0, 1, N+1), ss, uu); q = np.exp(2j*np.pi*np.outer(k, ks))@c
cs = np.array([626.5, 629.])  # centro óptico de la semilla
print('error medio', abs(np.exp(2j*np.pi*np.outer(u, ks))@c-z).mean(), 'ancho', np.median(W), 'puntos', len(z))
# altura: +1 en el centro de cada pieza (pasa por arriba), -1 en las uniones (pasa por abajo)
L = [len(mids[i]) for i in (0, 2, 1)]
json.dump({'nudo': [[round(float(a.real-cs[0]), 2), round(float(a.imag-cs[1]), 2)] for a in q], 'ancho': float(np.median(W)),}, open(AQUI/'curva.json', 'w'))
