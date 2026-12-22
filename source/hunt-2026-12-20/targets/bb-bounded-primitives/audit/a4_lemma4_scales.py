# Audit of P210, script 4: the interaction of the scales in Lemma 4, i.e. (6.6)-(6.10).
# Part A (n = 1, exact): mu = sum m_k delta_{z_k}; in the variable x 2^i the functions b_i and Z are piecewise constant,
#   b(t) = mu(t - E_0),  Z(t) = sum_{k>=1} 2^{k/r} mu(t - E_k),  E_k = {2^{-k-1} < |u| <= 2^{-k}},
#   I_i = int D(b,Z) dt,  D(a,b) = min(a,b) max(a,b)^{r-1},   R_i = int a_i^{r-2} T_i dmu.
#   Checked: I_i <= C R_i with C independent of the measure, and sum I_i <= C M^r; and (6.8)-(6.10) for every source y.
# Part B (n = 2,...,6): the two shell estimates behind (6.9) and (6.10) for one source z at distance d from y.
import numpy as np
from math import pi, gamma
KM = 46

def scale_quantities(p, m, r):
    """p positions at the current scale (spread <= about 4), m masses.  returns I, R, and worst constants in (6.8)-(6.10)"""
    lev = 2.0 ** (-np.arange(0, KM + 1))
    br = np.unique(np.concatenate([(p[:, None] + lev[None]).ravel(), (p[:, None] - lev[None]).ravel(), p]))
    keep = np.diff(br) > 0; lo = br[:-1][keep]; hi = br[1:][keep]; x = (lo + hi) / 2; w = hi - lo
    u = np.abs(x[:, None] - p[None]); u = np.maximum(u, 1e-300)
    k = np.floor(-np.log2(u) + 1e-12).astype(int)                     # u in E_k  <=>  2^{-k-1} < u <= 2^{-k}
    b = ((k == 0) * m).sum(1); Z = (((k >= 1) & (k <= KM)) * 2.0 ** (np.clip(k, 0, KM) / r) * m).sum(1)
    Dv = np.minimum(b, Z) * np.maximum(b, Z) ** (r - 1); I = (Dv * w).sum()
    q = np.abs(p[:, None] - p[None]); near = q <= 2; a = (near * m).sum(1); T = (near * np.minimum(1, q) * m).sum(1)
    R = (m * a ** (r - 2) * T)[m > 0].sum()
    inE = (k == 0)                                                    # x in y + E_0
    c8 = c9 = c10 = 0
    for y in range(len(p)):
        if m[y] <= 0 or T[y] <= 1e-13 * a[y] or a[y] ** (r - 2) * T[y] < 1e-250: continue
        s = inE[:, y]
        c8 = max(c8, ((a[y] - b[s]) * w[s]).sum() / T[y]); c9 = max(c9, (Z[s] * w[s]).sum() / T[y])
        if r > 2: c10 = max(c10, (Z[s] ** (r - 1) * w[s]).sum() / (a[y] ** (r - 2) * T[y]))
    return I, R, c8, c9, c10

def run(z, m, r, N):
    M = m.sum(); S = 0; SR = 0; worst = 0; C = np.zeros(3)
    for i in range(-3, N + 3):
        p = z * 2.0 ** i; far = np.abs(p) < 2.0 ** (-KM + 6)
        pp = np.append(p[~far], 0.0); mm = np.append(m[~far], m[far].sum())
        order = np.argsort(pp); pp = pp[order]; mm = mm[order]; ok = mm > 0; pp = pp[ok]; mm = mm[ok]
        # split into clusters with gaps > 2 (different clusters do not see each other)
        cut = np.where(np.diff(pp) > 2)[0] + 1
        for c in np.split(np.arange(len(pp)), cut):
            if len(c) < 2: continue
            I, R, c8, c9, c10 = scale_quantities(pp[c], mm[c], r)
            if R < 1e-250: continue                                       # underflow of a^{r-2} T for r = 15 (terms below 1e-250 M^r)
            S += I; SR += R; worst = max(worst, I / R); C = np.maximum(C, [c8, c9, c10])
    return S / M ** r, SR / M ** r / (4 * max(1, 1 / (r - 1))), worst, C

if __name__ == '__main__':
    rng = np.random.default_rng(3)
    print('Part A: n=1, exact.  S = sum_i int D(M_i,W_i) dx / M^r')
    for r in (1.05, 1.2, 1.5, 1.9, 2.0, 2.5, 4.0, 8.0, 15.0):
        for N in (5, 10, 20, 40, 80):
            res = []
            for sgn in (1, -1):
                for c in (np.ones(N), rng.uniform(1, 2, N)):
                    z = c * float(1) * np.array([float(sgn) ** i for i in range(1, N + 1)]) * 2.0 ** (-np.arange(1, N + 1))
                    for m in (np.ones(N), 0.9 ** np.arange(N), 0.5 ** np.arange(N), 2.0 ** np.arange(N) / 2.0 ** N, 1. / np.arange(1, N + 1), rng.exponential(size=N) ** 3):
                        S, SR, wo, C = run(z, m / m.sum(), r, N); res.append((S, SR, wo, *C))
            # Cantor type measures: 2^k atoms
            for depth in ((4, 6, 8) if N == 20 else ()):
                th = 1 / 3.; z = np.zeros(1); m = np.ones(1)
                for q in range(depth):
                    w = rng.uniform(.2, .8); z = np.concatenate([z, z + th ** q * .66]); m = np.concatenate([m * w, m * (1 - w)])
                S, SR, wo, C = run(z - z.mean(), m, r, 16); res.append((S, SR, wo, *C))
            res = np.array(res).max(0)
            print('  r=%5.2f N=%2d  max S=%8.3f  sumR/bound(4.6)=%.3f  max I_i/R_i=%8.3f  constants (6.8) %.2f (6.9) %.2f (6.10) %.2f' % (r, N, *res), flush=True)
    print('Part B: shell integrals, y=0, R=1/2, E={1/2<|x|<=1}, z at distance d.  f9 = int_{E,|x-z|<=1/2}|x-z|^{-n/r}dx/min(1,2d), f10 = same with power n(r-1)/r')
    for n in (2, 3, 4, 6):
        sph = 2 * pi ** ((n - 1) / 2) / gamma((n - 1) / 2)
        for s in (0.3, 1.0, n / 2., n - 1.0, n - 0.3):
            r = n / (n - s); out = []
            for d in (0.75, 0.4, 0.2, 0.05, 0.01, 0.001):
                # polar coordinates about z: x = z + rho*omega, |x|^2 = d^2+rho^2+2 d rho cos > 1/4
                nr = 4000; rho = 0.5 * (np.arange(nr) + .5) / nr
                if d < .5: rho = (0.5 - d) + d * (np.arange(nr) + .5) / nr; dr = d / nr
                else: dr = 0.5 / nr
                al = (np.arange(2000) + .5) * pi / 2000; ca = np.cos(al)[None]
                X2 = d * d + rho[:, None] ** 2 + 2 * d * rho[:, None] * ca
                ang = sph * (((X2 > .25) & (X2 <= 1)) * np.sin(al)[None] ** (n - 2)).sum(1) * pi / 2000
                f9 = (rho ** (n - 1 - n / r) * ang).sum() * dr / min(1, 2 * d); f10 = (rho ** (n - 1 - n * (r - 1) / r) * ang).sum() * dr / min(1, 2 * d)
                out.append((f9, f10))
            print('  n=%d s=%.1f r=%.2f  f9:' % (n, s, r), ['%.2f' % x[0] for x in out], ' f10:', ['%.2f' % x[1] for x in out], flush=True)
