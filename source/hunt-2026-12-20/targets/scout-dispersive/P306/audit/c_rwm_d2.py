# Referee's independent numerical check of Theorem 1 / Proposition 5 (P306) for d = 2. Evidence, not proof.
# P_l is evaluated by Hilb's formula P_l(cos th) = sqrt(th/sin th) J_0((l+1/2) th) + O(th^{1/2} l^{-3/2})
# (Szego Theorem 8.21.6 / 8.21.12), checked below against scipy's Legendre polynomials; so l can be large at no cost.
# Tested, separately in several base regions U (x uniform in U):
#   E[emp]   = mean over x in U of exp(i sum t_a psi^x(z_a))            (empirical, n sample points)
#   E[prop5] = mean over the same x of prod_j J_0(b_j(x))               (the right side of Proposition 5)
#   Gauss    = exp(-(1/2) sum t_a t_b J_0(|z_a-z_b|))                   (the random wave model)
# emp - prop5 must be of the size of the sampling error for large l;  prop5 - Gauss is the finite-N effect.
import sys, time
import numpy as np
from math import pi, sqrt, log, asin
from scipy.special import j0, eval_legendre
from scipy.stats import norm
np.seterr(all='ignore')
rng = np.random.default_rng(20261222)
T0 = time.time()

def zon(l, X, Y):
    """sum_j c P_l(<x,y_j>) is formed by the caller; here the n x N matrix P_l(<x,y_j>)"""
    t = np.clip(X@Y.T, -1, 1); sg = np.where(t < 0, (-1.0)**l, 1.0)
    # angle from the chord (accurate near 0)
    ch = np.sqrt(np.maximum(0, 2-2*np.abs(t))); th = 2*np.arcsin(np.minimum(1, ch/2))
    th = np.maximum(th, 1e-12)
    return sg*np.sqrt(th/np.sin(th))*j0((l+0.5)*th)

def poles(N):                                             # Corollary 3
    j = np.arange(1, N+1.0); t = 2*((j*sqrt(3)) % 1)-1; ph = 2*pi*((j*sqrt(2)) % 1); r = np.sqrt(1-t*t)
    return np.stack([r*np.cos(ph), r*np.sin(ph), t], 1)
def psi(l, X, Y, c):
    out = np.empty(len(X)); B = max(1, 4000000//len(Y))
    for i in range(0, len(X), B): out[i:i+B] = zon(l, X[i:i+B], Y)@c
    return sqrt(2*l+1)*out
def frame(X):
    a = np.array([0.31, -0.52, 0.795]); a /= np.linalg.norm(a)
    u = a-(X@a)[:, None]*X; u /= np.linalg.norm(u, axis=1)[:, None]
    return u, np.cross(X, u)
def shift(X, z, l):                                       # exp_x(lambda^{-1} e_x z)
    u, v = frame(X); r = np.hypot(*z)
    if r == 0: return X
    w = (z[0]*u+z[1]*v)/r; a = r/(l+0.5); return np.cos(a)*X+np.sin(a)*w
def cap(n, c, r):                                         # uniform in the cap of radius r about c
    c = np.asarray(c, float); c = c/np.linalg.norm(c); t = 1-(1-np.cos(r))*rng.random(n); p = 2*pi*rng.random(n)
    a = np.array([1., 0, 0]) if abs(c[0]) < .7 else np.array([0, 1., 0]); u = a-(a@c)*c; u /= np.linalg.norm(u); v = np.cross(c, u)
    s = np.sqrt(1-t*t); return t[:, None]*c+(s*np.cos(p))[:, None]*u+(s*np.sin(p))[:, None]*v
def band(n, nrm, h):                                      # |<x,nrm>| < h
    nrm = nrm/np.linalg.norm(nrm); t = h*(2*rng.random(n)-1); p = 2*pi*rng.random(n)
    a = np.array([1., 0, 0]) if abs(nrm[0]) < .7 else np.array([0, 1., 0]); u = a-(a@nrm)*nrm; u /= np.linalg.norm(u); v = np.cross(nrm, u)
    s = np.sqrt(1-t*t); return t[:, None]*nrm+(s*np.cos(p))[:, None]*u+(s*np.sin(p))[:, None]*v
A = 2/sqrt(pi)
def prop5(X, Y, c, Z, tests):
    """for every t in tests: prod_j J_0(b_j(x)), b_j = A |c_j| s^{-1/2} |sum t_a e^{i<z_a,omega_j>}|"""
    out = np.empty((len(tests), len(X))); B = max(1, 2000000//len(Y))
    for i in range(0, len(X), B):
        x = X[i:i+B]; u, v = frame(x); t = x@Y.T; s = np.sqrt(np.maximum(1e-30, 1-t*t)); o1 = (u@Y.T)/s; o2 = (v@Y.T)/s
        ex = [np.exp(1j*(z[0]*o1+z[1]*o2)) if z != (0.0, 0.0) else 1.0 for z in Z]; amp = A*np.abs(c)/np.sqrt(s)
        for m, tt in enumerate(tests):
            out[m, i:i+B] = np.prod(j0(amp*np.abs(sum(ta*e for ta, e in zip(tt, ex)))), axis=1)
    return out

print("accuracy of Hilb's formula against scipy eval_legendre, times l^{1/2} (amplitude of P_l is l^{-1/2}):")
for l in (300, 1000, 5000):
    th = pi*rng.random(4000); X = np.stack([np.sin(th), 0*th, np.cos(th)], 1); Y = np.array([[0, 0, 1.]])
    print("  l=%d  max error * l^(1/2) = %.1e" % (l, np.max(np.abs(zon(l, X, Y)[:, 0]-eval_legendre(l, np.cos(th))))*sqrt(l)))

Z = [(0.0, 0.0), (1.7, 0.6), (-2.0, 3.0)]
TESTS = [((1.0, 0, 0), "t=(1,0,0)"), ((2.0, 0, 0), "t=(2,0,0)"), ((1.0, 1.0, 0), "t=(1,1,0)"), ((1.5, -1.0, 0), "t=(1.5,-1,0)"), ((1.0, -1.0, 1.0), "t=(1,-1,1)")]
def J(z, w): return j0(np.hypot(z[0]-w[0], z[1]-w[1]))
def gauss(tt): return np.exp(-0.5*sum(a*b*J(z, w) for a, z in zip(tt, Z) for b, w in zip(tt, Z)))

def run(l, Y, c, X, label, full=True):
    n = len(X); V = [psi(l, shift(X, z, l), Y, c) for z in Z]; f = V[0]
    se = 1/sqrt(n)
    row = []; P5 = prop5(X, Y, c, Z, [tt for tt, _ in TESTS])
    for (tt, nm), p in zip(TESTS, P5):
        e = np.exp(1j*sum(a*v for a, v in zip(tt, V)))
        row.append((nm, e.mean(), p.mean(), gauss(tt), (e.real-p).std()*se))
    ks = np.sort(f); F = norm.cdf(ks); i = np.arange(1, n+1)/n; KS = max(np.max(i-F), np.max(F-i+1/n))
    two = [np.mean(f*V[1]), np.mean(f*V[2]), np.mean(V[1]*V[2])]; sd = [np.std(f*V[1])*se, np.std(f*V[2])*se, np.std(V[1]*V[2])*se]
    tw = [J(Z[0], Z[1]), J(Z[0], Z[2]), J(Z[1], Z[2])]
    quad = np.mean((f > 0) & (V[1] > 0)); qg = 0.25+asin(tw[0])/(2*pi)
    print("  %-34s mean %.4f m2 %.4f(%.4f)  two-point emp-J0: %s (se %.4f)  KS %.4f (95%% level %.4f)  P(++) %.4f/%.4f"
          % (label, f.mean(), np.mean(f*f), np.std(f*f)*se, ' '.join("%+.4f" % (a-b) for a, b in zip(two, tw)), max(sd), KS, 1.36*se, quad, qg))
    WORST.setdefault((l, len(Y)), []).append(max(abs((e-p).real) for nm, e, p, g, s in row)); print("      char. fn: " + '; '.join("%s emp-prop5 %+.4f%+.4fi (se %.4f), prop5-Gauss %+.4f" % (nm, (e-p).real, e.imag, s, p-g) for nm, e, p, g, s in row))
    sys.stdout.flush()

WORST = {}
n = 200000
def regions(Y):
    return [("whole sphere", cap(n, [0, 0, 1], pi)), ("cap r=0.2 about the pole y_1", cap(n, Y[0], 0.2)), ("cap r=0.3 about -y_2", cap(n, -Y[1], 0.3)),
            ("cap r=0.3 about (0,0,1)", cap(n, [0, 0, 1], 0.3)), ("cap r=0.15 about (.6,-.5,.3)", cap(n, [.6, -.5, .3], .15)),
            ("band 0.02 on circle y_1 y_2", band(n, np.cross(Y[0], Y[1]), 0.02))]
print("\nCorollary 3, equal weights")
for l, N in ((1000, 10), (10000, 10), (100000, 10), (1000000, 10), (100000, 100)):
    Y = poles(N); c = np.full(N, 1/sqrt(N)); print(" l = %d, N = %d   (n = %d points per region; %.0f s)" % (l, N, n, time.time()-T0))
    for lab, X in regions(Y): run(l, Y, c, X, lab)
print("\nlargest |Re(emp) - prop5| over the five tests, per region (sampling error about 0.001-0.0015 per entry):")
for (l, N), w in WORST.items(): print("  l = %7d N = %3d: %s" % (l, N, ' '.join("%.4f" % a for a in w)))
print("total time %.0f s" % (time.time()-T0))
