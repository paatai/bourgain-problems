"""Audit, part 4: Proposition 2.1(b) for LARGE N, exact lowest direction, high precision; and a direct minimisation.

The matrix of the Levi form of P_delta is   Diag(d) - c1 a a* - c2 g g* + c3 e e*   (a, g, e = conjugated gradients of
A, of A - (A/m) m, and of E), so "M - t Diag(w) > 0" can be decided in O(N) operations by the inertia of a 3 x 3 matrix
(Haynsworth): no eigenvector is guessed, all directions v are covered.
For each point the largest t with  L_P(v) >= t A D m^{-3/2} for all v  is found by bisection.  Claim: t >= 9.8479.

(1) cross-check of this O(N) routine against the dense matrix from a2_levi.py (automatic differentiation), N <= 12;
(2) random and structured points, N up to 1000;
(3) direct minimisation of t over z and delta (Nelder-Mead from many starts), N = 1, 2, 3, 5.
Usage: python3 a4_levi_largeN.py SEED
"""
import sys
import random
import mpmath as mp
import numpy as np
from scipy.optimize import minimize

mp.mp.dps = 50
rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)


def data(r, th, delta):
    """everything from the angles; 1 - cos and sin are computed from th/2, so that th ~ 1e-20 is harmless"""
    N = len(r)
    s = [mp.sin(t / 2) for t in th]
    q = [2 * x * x for x in s]                       # 1 - cos
    a = [(1 + 3 * x) / 4 for x in q]                 # (4 - 3c)/4
    m = mp.fsum(x * x for x in r)
    A = mp.fsum(r[j] ** 2 * q[j] for j in range(N))
    R = mp.fsum(r[j] ** 2 * (1 - 2 * mp.sin(th[j]) ** 2) for j in range(N))
    E = R + 8 * A * A / m
    al, be, ee = [], [], []
    for j in range(N):
        sn = mp.sin(th[j])
        c = 1 - q[j]
        # e^{-i th}(1 - c/2) - 1/2 :  real part c - c^2/2 - 1/2 = -(1-c)^2/2,  imaginary part -(1 - c/2) sin th
        x = r[j] * mp.mpc(-q[j] ** 2 / 2, -(1 - c / 2) * sn)
        b = r[j] * mp.mpc(c, -sn)
        al.append(x)
        be.append(b)
        ee.append(mp.conj(b) + 8 * ((2 * A / m) * x - (A / m) ** 2 * b))
    ga = [al[j] - (A / m) * be[j] for j in range(N)]
    S = A + delta
    rE = mp.sqrt(E)
    d = [4000 * a[j] / (2 * mp.sqrt(S)) - (4 / rE) * ((2 * A / m) * a[j] - (A / m) ** 2) for j in range(N)]
    c1 = 4000 / (4 * S * mp.sqrt(S))
    c2 = (4 / rE) * 2 / m
    c3 = 1 / (4 * E * rE)
    return dict(N=N, a=a, m=m, A=A, E=E, d=d, U=(al, ga, ee), c=(c1, c2, -c3))




def negative_count(D, t, w):
    """number of negative eigenvalues of  Diag(d - t w) - U S U*  (S = diag(c)), via Haynsworth:
       In(Diag) + In(S^{-1} - U* Diag^{-1} U) = In(S^{-1}) + In(M)"""
    N = D['N']
    x = [D['d'][j] - t * w[j] for j in range(N)]
    neg_diag = sum(1 for y in x if y < 0)
    U, c = D['U'], D['c']
    G = mp.matrix(3, 3)
    for i in range(3):
        for k in range(3):
            G[i, k] = -mp.fsum(U[i][j] * mp.conj(U[k][j]) / x[j] for j in range(N))
        G[i, i] += 1 / c[i]
    G = (G + G.H) / 2
    # scale to avoid huge condition numbers (congruence does not change the inertia)
    sc = [1 / mp.sqrt(abs(1 / c[i])) for i in range(3)]
    for i in range(3):
        for k in range(3):
            G[i, k] = G[i, k] * sc[i] * sc[k]
    ev = mp.eigh(G, eigvals_only=True)
    neg_G = sum(1 for y in ev if y < 0)
    neg_S = sum(1 for y in c if y < 0)
    return neg_diag + neg_G - neg_S


def best_t(D):
    """largest t with M - t q Diag(a) >= 0, q = A m^{-3/2}"""
    q = D['A'] / (D['m'] * mp.sqrt(D['m']))
    w = [q * x for x in D['a']]
    lo, hi = mp.mpf(0), mp.mpf(20000)
    if negative_count(D, lo, w) > 0:
        return mp.mpf(-1)
    while hi - lo > mp.mpf('1e-8') * hi:
        mid = (lo + hi) / 2
        if negative_count(D, mid, w) == 0:
            lo = mid
        else:
            hi = mid
    return lo


def g():
    return mp.mpf(rnd.gauss(0, 1))


def lam_min_positive(D):
    """is the lowest ordinary eigenvalue positive?  returns True/False (inertia at t = 0)"""
    return negative_count(D, mp.mpf(0), [mp.mpf(1)] * D['N']) == 0


def cloud(kind, N):
    if kind == 'generic angles':
        th = [mp.pi * (2 * mp.mpf(rnd.random()) - 1) for _ in range(N)]
        r = [abs(g()) + mp.mpf('1e-9') for _ in range(N)]
    elif kind == 'near cone':
        e = mp.mpf(10) ** (-rnd.uniform(1, 20))
        th = [e * g() for _ in range(N)]
        r = [abs(g()) + mp.mpf('1e-9') for _ in range(N)]
    elif kind == 'near cone, one big outlier angle':
        e = mp.mpf(10) ** (-rnd.uniform(1, 10))
        th = [e * g() for _ in range(N)]
        th[0] = mp.pi * mp.mpf(rnd.random())
        r = [mp.mpf(1)] * N
        r[0] = mp.mpf(10) ** (-rnd.uniform(-2, 10))
    elif kind == 'power-law moduli':
        p = rnd.uniform(0.3, 2)
        th = [mp.pi * (2 * mp.mpf(rnd.random()) - 1) * rnd.choice([1, mp.mpf('1e-3'), mp.mpf('1e-8')]) for _ in range(N)]
        r = [mp.mpf(j + 1) ** (-p) for j in range(N)]
    elif kind == 'A = m/4 exactly on average':
        x = [mp.mpf(rnd.random()) for _ in range(N)]
        mean = mp.fsum(x) / N
        q = [y / (4 * mean) for y in x]
        th = [2 * mp.asin(mp.sqrt(min(y, mp.mpf(2)) / 2)) * rnd.choice([-1, 1]) for y in q]
        r = [mp.mpf(1)] * N
    elif kind == 'negative cone':
        e = mp.mpf(10) ** (-rnd.uniform(0, 15))
        th = [mp.pi - e * abs(g()) for _ in range(N)]
        r = [abs(g()) + mp.mpf('1e-9') for _ in range(N)]
    elif kind == 'half cone, half negative':
        e = mp.mpf(10) ** (-rnd.uniform(1, 15))
        th = [(e * g() if j % 2 else mp.pi - e * abs(g())) for j in range(N)]
        s = mp.mpf(10) ** (-rnd.uniform(0, 5))
        r = [(mp.mpf(1) if j % 2 else s) for j in range(N)]
    return r, th


if __name__ == '__main__':
    # (1) cross-check with automatic differentiation
    sys.argv = [sys.argv[0], '99']
    import a2_levi as ad
    dev = mp.mpf(0)
    for _ in range(25):
        N = rnd.choice([1, 2, 3, 5, 8, 12])
        r, th = cloud('generic angles', N)
        m = mp.fsum(x * x for x in r)
        delta = m * mp.mpf(10) ** (-rnd.uniform(0, 12))
        D = data(r, th, delta)
        z = [r[j] * mp.expjpi(th[j] / mp.pi) for j in range(N)]
        o = ad.analyse(z, delta)
        dev = max(dev, abs(best_t(D) / o['mu'] - 1))
    print("cross-check O(N) routine vs dense AD matrix: max relative deviation", mp.nstr(dev, 3))
    # (2) large N
    kinds = ['generic angles', 'near cone', 'near cone, one big outlier angle', 'power-law moduli',
             'A = m/4 exactly on average', 'negative cone', 'half cone, half negative']
    for kind in kinds:
        row = []
        for N, reps in ((30, 12), (200, 5), (1000, 2)):
            lo = mp.inf
            ok = True
            for _ in range(reps):
                r, th = cloud(kind, N)
                m = mp.fsum(x * x for x in r)
                A = mp.fsum(r[j] ** 2 * 2 * mp.sin(th[j] / 2) ** 2 for j in range(N))
                delta = rnd.choice([m, min(A, m), m * mp.mpf(10) ** (-rnd.uniform(0, 40))])
                D = data(r, th, delta)
                lo = min(lo, best_t(D))
                ok = ok and lam_min_positive(D)
            row.append("N=%d: %s%s" % (N, mp.nstr(lo, 6), "" if ok else " NOT POSITIVE"))
        print("%-36s min t: " % kind + "   ".join(row), flush=True)
    # (3) minimisation of t
    mp.mp.dps = 30

    def obj(x, N):
        r = [mp.mpf(10) ** mp.mpf(float(max(min(y, 6), -12))) for y in x[:N]]
        th = [mp.mpf(float(y)) for y in x[N:2 * N]]
        if any(abs(mp.sin(t / 2)) < mp.mpf('1e-14') for t in th):
            return 1e5
        m = mp.fsum(y * y for y in r)
        delta = m * mp.mpf(10) ** (-abs(mp.mpf(float(x[2 * N]))))
        return float(best_t(data(r, th, delta)))
    for N, starts in ((1, 12), (2, 14), (3, 10), (5, 5)):
        best = None
        for s in range(starts):
            x0 = np.concatenate([[rnd.uniform(-2, 0) for _ in range(N)],
                                 [rnd.choice([rnd.uniform(-3.1, 3.1), 3.0, 0.3, 1.0]) for _ in range(N)], [rnd.uniform(0, 3)]])
            res = minimize(obj, x0, args=(N,), method='Nelder-Mead', options=dict(maxfev=260, xatol=1e-4, fatol=1e-4))
            if best is None or res.fun < best[0]:
                best = (res.fun, res.x)
        x = best[1]
        print("N=%d: smallest t found by minimisation %.5f   at log10 r = %s, theta = %s, log10(delta/m) = %.3f" % (
            N, best[0], np.round(x[:N] - max(x[:N]), 3), np.round(x[N:2 * N], 4), -abs(x[2 * N])), flush=True)
