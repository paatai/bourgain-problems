"""N = 2, unit disc, g fixed, eps -> 0. Tests of Proposition 1 and Theorem 2 (a), (b), (d).
Lam(g) = pi |deg g|. Columns: E/k, int V, int|grad|u||^2, int|Ju|, zeta^.25, zeta^.5, zeta^1, p=2.5, p=4 (with eps^{p-2}), weighted energy B, E({d<eps}), E({d<4eps}), min|u|.
Data of degree 0 with phi in H^{1/2} unbounded (iterated logarithm): |u| -> 1 in H^1 is expected, slowly."""
import numpy as np, time
from gl2d import Disc
T0 = time.time(); eps_list = (0.1, 0.05, 0.025, 0.0125)
def wrap(t): return (t+np.pi) % (2*np.pi)-np.pi
def ll(t): return np.log(1+np.log(np.pi*np.e/np.maximum(np.abs(wrap(t)), 1e-9)))
def step(t, w):
    x = np.clip(wrap(t)/w+0.5, 0, 1); return 2*np.pi*x*x*(3-2*x)
data = {
 'deg 1: exp(i th)': (1, lambda t: np.exp(1j*t)),
 'deg 2: exp(2i th)': (2, lambda t: np.exp(2j*t)),
 'deg 4: exp(4i th)': (4, lambda t: np.exp(4j*t)),
 'deg 1: step of width 0.5': (1, lambda t: np.exp(1j*step(t, 0.5))),
 'deg 0: steps +-2pi, width 0.5, distance 2': (0, lambda t: np.exp(1j*(step(t, 0.5)-step(t-2.0, 0.5)))),
 'deg 0: exp(4i cos th)': (0, lambda t: np.exp(4j*np.cos(t))),
 'deg 0: exp(6i loglog(1/th))': (0, lambda t: np.exp(6j*ll(t+1e-3))),
 'deg 1: exp(i th + 6i loglog(1/th))': (1, lambda t: np.exp(1j*t+6j*ll(t+1e-3))),
}
D = {e: Disc(e) for e in eps_list}
for name, (deg, f) in data.items():
    print(f"{name}   Lam = {np.pi*deg:.3f}", flush=True)
    prev = None
    for e in eps_list:
        if time.time()-T0 > 1050: print('time'); break
        d = D[e]; g = f(d.th); u, E, it, res = d.best(g, 3 if e > 0.03 else 2, seed=1, tol=1e-5); q = d.quantities(u, g); k = np.log(1/e)
        print(f"  eps={e:6.4f} |g|^2={q['n2']:7.2f} E/k={E/k:7.3f} | V {q['V']:6.3f} M {q['M']:6.3f} J {q['J']:6.3f} z.25 {q['z0.25']:7.3f} z.5 {q['z0.5']:7.3f} z1 {q['z1']:6.3f} p2.5 {q['p2.5']:7.3f} p4 {q['p4']:6.3f} | B {q['B']:7.3f} L1 {q['L1']:6.3f} L4 {q['L4']:6.3f} | min|u| {np.abs(u).min():5.3f} it {it}", flush=True)
print('time', round(time.time()-T0))
