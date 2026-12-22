# Nodal domain counts for the explicit functions of P306 (illustration only, no proof depends on it).
import numpy as np, sys
from math import pi
from scipy.special import eval_legendre
rng = np.random.default_rng(306)
def poles(N):
    j = np.arange(1, N+1); t = 2*((j*np.sqrt(3)) % 1)-1; ph = 2*pi*((j*np.sqrt(2)) % 1)
    r = np.sqrt(1-t*t)
    return np.stack([r*np.cos(ph), r*np.sin(ph), t], 1)
print("number of nodal domains on S^2 (grid labelling), divided by l^2")
from scipy.ndimage import label
def count(vals):
    # vals on grid theta x phi (phi periodic); poles: merge first and last rows
    tot = 0
    for sgn in (1, -1):
        lab, k = label(sgn*vals > 0)
        par = list(range(k+1))
        def find(a):
            while par[a] != a: par[a] = par[par[a]]; a = par[a]
            return a
        for i in range(vals.shape[0]):
            a, b = lab[i, 0], lab[i, -1]
            if a and b: par[find(a)] = find(b)
        for row in (0, -1):
            ids = [a for a in lab[row] if a]
            for a in ids[1:]: par[find(a)] = find(ids[0])
        tot += len({find(a) for a in range(1, k+1)})
    return tot
def grid(l, res):
    nt = res*l; th = (np.arange(nt)+.5)*pi/nt; ph = np.arange(2*nt)*2*pi/(2*nt)
    T, P = np.meshgrid(th, ph, indexing='ij')
    return np.stack([np.sin(T)*np.cos(P), np.sin(T)*np.sin(P), np.cos(T)], -1)
for l, N in ((60, 40), (100, 10), (100, 20), (100, 40), (100, 80), (101, 80), (103, 80), (150, 20), (150, 40), (200, 20), (200, 40), (260, 30)):
    tab = eval_legendre(l, np.cos(np.linspace(0, pi, 60*l+1)))
    ev = lambda c: np.interp(np.arccos(np.clip(c, -1, 1)), np.linspace(0, pi, 60*l+1), tab)
    G = grid(l, 7); sh = G.shape[:2]; g = G.reshape(-1, 3)
    v = np.zeros(len(g))
    for y in poles(N): v += ev(g@y)
    c = count(v.reshape(sh)); Yp = poles(N); norm2 = np.sum(ev(Yp@Yp.T))/N
    # comparison: random spherical harmonic with the same number of random poles and Gaussian weights
    z = rng.normal(size=(4*l, 3)); z /= np.linalg.norm(z, axis=1)[:, None]; w = np.zeros(len(g))
    for y in z: w += rng.normal()*ev(g@y)
    print("  l=%d N=%d: ||psi||^2 = %.3f explicit %.4f   random spherical harmonic %.4f   (numerical value of the constant in the literature: about 0.059)" % (l, N, norm2, c/l**2, count(w.reshape(sh))/l**2)); sys.stdout.flush()
