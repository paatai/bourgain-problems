# Audit of P210, script 3: Lemma 1 for the actual Hodge kernel of Section 5, l = 1, in dimension n = 3,...,10.
# Point masses v_i e_1 (v_i real) at sigma_i 2^{-i} e_1 on the x_1-axis.  By axial symmetry everything is a 2D integral in
# (t,rho), t = x_1, rho = |x'|, with weight |S^{n-2}| rho^{n-2}.
#   psi = G(|x|^2),  G(q) = exp(-1/(1-q)) normalised to int psi = 1,
#   phi = -Lap psi = -(2n G' + 4 q G''),   Theta e_1 = dd*(psi e_1) = -grad d_1 psi = -(2G'+4t^2 G'', 4 t rho G'').
# (n,s) contains the cases that were open on the sheet: p = n/s > 2, l = 1 <= n - p.
import numpy as np, time
from math import gamma, pi
from scipy.optimize import minimize

hh = 1 / 48.
t = np.arange(-3.2, 3.2 + hh / 2, hh); rho = (np.arange(int(round(1 / hh))) + .5) * hh
TT, RR = np.meshgrid(t, rho, indexing='ij'); D = 30

def G012(q):
    m = q < 1; e = np.zeros_like(q); e1 = np.zeros_like(q); e2 = np.zeros_like(q); y = 1 / (1 - q[m]); E = np.exp(-y)
    e[m] = E; e1[m] = -E * y ** 2; e2[m] = E * (y ** 4 - 2 * y ** 3); return e, e1, e2

class Kern:
    def __init__(self, n):
        self.n = n; sph = 2 * pi ** ((n - 1) / 2) / gamma((n - 1) / 2) if n > 2 else 2.0
        self.w = sph * RR ** (n - 2) * hh * hh
        self.c = 1 / (G012(TT ** 2 + RR ** 2)[0] * self.w).sum()
    def comps(self, p):
        x = TT - p; q = x * x + RR * RR; _, g1, g2 = G012(q)
        return self.c * np.stack([-(2 * self.n * g1 + 4 * q * g2), -(2 * g1 + 4 * x * x * g2), -4 * x * RR * g2])

class Casc:
    def __init__(self, K, N, alt):
        self.K = K; self.N = N; self.alt = alt; self.js = np.arange(-10, N + 3); self.ds = np.arange(-1, D + 1); self.P = []
        for par in ((0, 1) if alt else (0,)):
            pos = [((-1.0) ** (d + par) if alt else 1.0) * 2.0 ** (-d) for d in self.ds] + [0.0]
            self.P.append(np.array([K.comps(p) for p in pos]).reshape(len(pos), 3, -1))
        self.w = K.w.ravel()
    def windows(self, v):
        N = self.N; V = np.zeros((len(self.js), len(self.ds) + 1)); cs = np.append(np.cumsum(v[::-1])[::-1], 0)
        for a, j in enumerate(self.js):
            i = j + self.ds - 1; ok = (i >= 0) & (i < N); V[a, :-1][ok] = v[i[ok]]; V[a, -1] = cs[min(max(j + D, 0), N)]
        return V
    def adj(self, Gm):
        N = self.N; g = np.zeros(N); cum = np.zeros(N + 1)
        for a, j in enumerate(self.js):
            i = j + self.ds - 1; ok = (i >= 0) & (i < N); np.add.at(g, i[ok], Gm[a, :-1][ok]); cum[min(max(j + D, 0), N)] += Gm[a, -1]
        return g + np.cumsum(cum)[:N]
    def e(self, v, cA, r, grad=False):
        V = self.windows(v); out = np.zeros(len(self.js)); GV = np.zeros_like(V)
        for par, P in enumerate(self.P):
            sel = np.arange(len(self.js)) if not self.alt else np.where((self.js % 2) == par)[0]
            U = np.tensordot(V[sel], P, axes=(1, 0))                 # (J,3,points)
            au = np.abs(U[:, 0]); nw = np.sqrt(U[:, 1] ** 2 + U[:, 2] ** 2)
            val = ((cA * au ** r - nw ** r) * self.w).sum(1); out[sel] = val
            if grad:
                sg = np.sign(val)[:, None]
                g0 = cA * r * np.sign(U[:, 0]) * au ** (r - 1) * self.w * sg; fac = -r * np.maximum(nw, 1e-300) ** (r - 2) * self.w * sg
                GV[sel] = g0 @ P[:, 0].T + (fac * U[:, 1]) @ P[:, 1].T + (fac * U[:, 2]) @ P[:, 2].T
        return (np.abs(out), self.adj(GV)) if grad else np.abs(out)
    def R(self, v, r):
        m = np.abs(v); i = np.arange(1, self.N + 1); z = ((-1.0) ** i if self.alt else 1.0) * 2.0 ** (-i); dist = np.abs(z[:, None] - z[None]); out = []
        for j in self.js:
            q = dist * 2.0 ** j; near = q <= 2; a = (near * m).sum(1); T = (near * np.minimum(1, q) * m).sum(1); ok = m > 0
            out.append((m[ok] * a[ok] ** (r - 2) * T[ok]).sum())
        return np.array(out)

def constants(K, r):
    P = K.comps(0.0); nw = np.sqrt(P[1] ** 2 + P[2] ** 2)
    return (nw ** r * K.w).sum() / (np.abs(P[0]) ** r * K.w).sum()

def adversary(C, cA, r, starts, rng, it):
    N = C.N; best = (0, None)
    def f(v):
        M = np.sqrt(v * v + 1e-24).sum(); e, g = C.e(v, cA, r, True); S = e.sum()
        return -np.log(S) + r * np.log(M), -g / S + r * v / np.sqrt(v * v + 1e-24) / M
    for s in range(starts):
        w = (np.ones(N), 0.9 ** np.arange(N), 1. / np.arange(1, N + 1))[s % 3]; sg = np.ones(N) if s < 3 else rng.choice([-1, 1], N)
        o = minimize(f, w * sg / w.sum(), jac=True, method='L-BFGS-B', options=dict(maxiter=it))
        if np.exp(-o.fun) > best[0]: best = (np.exp(-o.fun), o.x)
    return best

if __name__ == '__main__':
    rng = np.random.default_rng(11); t0 = time.time()
    cases = ((4, 1.5), (6, 2.0), (5, 1.5), (6, 2.5), (10, 1.2), (3, 1.0), (4, 3.0), (3, 2.7))
    import sys
    if len(sys.argv) > 1: cases = [cases[int(i)] for i in sys.argv[1].split(',')]
    for n, s in cases:
        r = n / (n - s); p = n / s; K = Kern(n); cA = constants(K, r)
        # discretisation error for one mass off the grid
        P = K.comps(.0131); err = ((cA * np.abs(P[0]) ** r - np.sqrt(P[1] ** 2 + P[2] ** 2) ** r) * K.w).sum() / (cA * np.abs(P[0]) ** r * K.w).sum()
        print('n=%d s=%.2f p=%.3f r=%.4f  l=1 %s n-p=%.2f  A(e1)=%.5f >= (1/n)^r=%.5f  rel. discretisation error of (4.1) %.1e'
              % (n, s, p, r, '<=' if 1 <= n - p else '>', n - p, cA, n ** (-r), err), flush=True)
        unit = (np.abs(K.comps(0.)[0]) ** r * K.w).sum() * cA      # = int A(phi a): natural unit
        for N in (5, 10, 20, 40, 80):
            res = []
            for alt in (False, True):
                C = Casc(K, N, alt)
                for w in (np.ones(N), 0.93 ** np.arange(N), 1. / np.arange(1, N + 1)):
                    for sg in (np.ones(N), rng.choice([-1, 1], N)):
                        v = w * sg / w.sum(); e = C.e(v, cA, r); R = C.R(v, r); ok = R > 1e-9 * R.max()
                        res.append((e.sum() / unit, (e[ok] / R[ok]).max() / unit, R.sum() / (4 * max(1, 1 / (r - 1)))))
            res = np.array(res)
            line = '   N=%2d families: S=%7.3f e_j/R_j=%6.3f sumR/bound=%.3f' % (N, *res.max(0))
            if N <= 40:
                best = max(adversary(Casc(K, N, alt), cA, r, 6 if N <= 10 else 4, rng, 100 if N <= 20 else 60)[0] for alt in (False, True)); line += ' | adversary: S=%7.3f' % (best / unit)
            bad = Casc(K, N, False).e(np.ones(N) / N, 1.05 * cA, r).sum() / unit
            print(line + ' | 1.05A: S=%7.3f' % bad, flush=True)
    print('time %.0f s' % (time.time() - t0))
