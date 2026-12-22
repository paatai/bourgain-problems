# Checks of formulas AS PRINTED in papers/p218-almost-periodic-solutions-small-hopping.tex (version f6a93f2a...).
# A: homological equation (4.7)-(4.11) with the bracket (3.2), exact polynomial arithmetic, random data.
# B: Lemma 3, Lemma 4 (rotation, matrix M^[j]) in d = 1 and d = 2, random data.
# C: explicit constants and scales of Section 5.1 and of (E3), symbolic exponents, for d = 1..6, m = 1..60.
# D: Section 1.5(5): rho_1 < 10^(-10000), rho_1 is the largest rho_m.
# One core, about ten seconds.
import itertools, math
import numpy as np

rng = np.random.default_rng(20261222)

# ---------- A ----------
b, n = 2, 3
zero = lambda q: (0,) * q


def add(P, key, c):
    if c != 0:
        P[key] = P.get(key, 0) + c
        if abs(P[key]) < 1e-300:
            del P[key]


def inc(t, i, s=1):
    t = list(t); t[i] += s
    return tuple(t)


def dth(P, i):
    return {(k, l, a, c): 1j * k[i] * v for (k, l, a, c), v in P.items() if k[i]}


def dy(P, i):
    return {(k, inc(l, i, -1), a, c): l[i] * v for (k, l, a, c), v in P.items() if l[i]}


def dz(P, x):
    return {(k, l, inc(a, x, -1), c): a[x] * v for (k, l, a, c), v in P.items() if a[x]}


def dzb(P, x):
    return {(k, l, a, inc(c, x, -1)): c[x] * v for (k, l, a, c), v in P.items() if c[x]}


def mul(P, Q, f=1.0, out=None):
    out = {} if out is None else out
    for (k, l, a, c), v in P.items():
        for (k2, l2, a2, c2), v2 in Q.items():
            key = (tuple(np.add(k, k2)), tuple(np.add(l, l2)), tuple(np.add(a, a2)), tuple(np.add(c, c2)))
            key = tuple(tuple(int(q) for q in t) for t in key)
            out[key] = out.get(key, 0) + f * v * v2
    return out


def bracket(F, G):
    out = {}
    for i in range(b):
        mul(dth(F, i), dy(G, i), 1.0, out)
        mul(dy(F, i), dth(G, i), -1.0, out)
    for x in range(n):
        mul(dz(F, x), dzb(G, x), -1j, out)
        mul(dzb(F, x), dz(G, x), 1j, out)
    return out


def quad(P, k, A, B, vec=None):
    """insert (u,A,v) with u,v in {z,zb}: A = 'zz','zzb','zbzb'"""
    e = lambda x: inc(zero(n), x)
    for x in range(n):
        for y in range(n):
            if A == 'zz':
                key = (k, zero(b), tuple(np.add(e(x), e(y)).tolist()), zero(n))
            elif A == 'zzb':
                key = (k, zero(b), e(x), e(y))
            else:
                key = (k, zero(b), zero(n), tuple(np.add(e(x), e(y)).tolist()))
            P[key] = P.get(key, 0) + B[x, y]


def lin(P, k, which, h):
    for x in range(n):
        e = inc(zero(n), x)
        key = (k, zero(b), e, zero(n)) if which == '+' else (k, zero(b), zero(n), e)
        P[key] = P.get(key, 0) + h[x]


worst = 0.0
worst_struct = 0.0
for trial in range(20):
    H0 = rng.normal(size=(n, n)); H0 = (H0 + H0.T) / 2
    M = 0.05 * rng.normal(size=(n, n)); M = (M + M.T) / 2
    Hh = H0 + M
    om = rng.uniform(-2, 2, size=b)
    N = {}
    for i in range(b):
        add(N, (zero(b), inc(zero(b), i), zero(n), zero(n)), om[i])
    quad(N, zero(b), 'zzb', Hh.T)      # <z,Hh z> = sum conj(z_x) Hh_xy z_y = (z, Hh^T zb)
    R, F = {}, {}
    ks = [k for k in itertools.product(range(-3, 4), repeat=b)]
    done = set()
    I = np.eye(n)
    for k in ks:
        mk = tuple(-q for q in k)
        s = sum(k)
        kw = float(np.dot(k, om))
        if k in done:
            continue
        done.add(k); done.add(mk)
        data = {}
        if s == 0:
            r0 = rng.normal(); ri = rng.normal(size=b); Y = rng.normal(size=(n, n))
            if k == mk:
                Y = (Y + Y.T) / 2
            data[k] = dict(R0=r0, Ri=ri, Ypm=Y)
            data[mk] = dict(R0=r0, Ri=ri, Ypm=Y.T)
        if abs(s) == 1:
            kp = k if s == 1 else mk
            km = tuple(-q for q in kp)
            h = rng.normal(size=n)
            data[kp] = dict(hp=h); data[km] = dict(hm=h)
        if abs(s) == 2:
            kp = k if s == 2 else mk
            km = tuple(-q for q in kp)
            Y = rng.normal(size=(n, n)); Y = (Y + Y.T) / 2
            data[kp] = dict(Ypp=Y); data[km] = dict(Ymm=Y)
        for kk, D in data.items():
            w = float(np.dot(kk, om))
            nz = any(kk)
            if 'R0' in D:
                add(R, (kk, zero(b), zero(n), zero(n)), D['R0'])
                if nz: add(F, (kk, zero(b), zero(n), zero(n)), 1j * D['R0'] / (-w))
                for i in range(b):
                    add(R, (kk, inc(zero(b), i), zero(n), zero(n)), D['Ri'][i])
                    if nz: add(F, (kk, inc(zero(b), i), zero(n), zero(n)), 1j * D['Ri'][i] / (-w))
            for name, tag, s1, s2 in (('Ypp', 'zz', 1, 1), ('Ypm', 'zzb', 1, -1), ('Ymm', 'zbzb', -1, -1)):
                if name in D:
                    quad(R, kk, tag, D[name])
                    if nz:
                        L = -w * np.kron(I, I) + s1 * np.kron(Hh, I) + s2 * np.kron(I, Hh)   # row-major vec
                        B = np.linalg.solve(L, D[name].reshape(-1)).reshape(n, n)
                        quad(F, kk, tag, 1j * B)
            for name, tag, s1 in (('hp', '+', 1), ('hm', '-', -1)):
                if name in D:
                    lin(R, kk, tag, D[name])
                    g = np.linalg.solve(-w * I + s1 * Hh, D[name])
                    lin(F, kk, tag, 1j * g)
    E = bracket(N, F)
    for key, v in R.items():
        if any(key[0]):
            E[key] = E.get(key, 0) + v
    scale = max(abs(v) for v in F.values())
    worst = max(worst, max(abs(v) for v in E.values()) / scale)
    # reality at real points: coefficient(-k,l,a',a) = conj(coefficient(k,l,a,a')), gauge invariance, imaginary coefficients
    for (k, l, a, c), v in F.items():
        mk = tuple(-q for q in k)
        worst_struct = max(worst_struct, abs(F.get((mk, l, c, a), 0) - np.conj(v)) / scale, abs(v.real) / scale)
        if abs(v) > 0:
            assert sum(k) == sum(a) - sum(c)
print("A  max |{N,F}+R-[R]| / max|F| =", worst, "   reality / imaginary coefficients:", worst_struct)

# ---------- B ----------


def box(d, ell):
    pts = [p for p in itertools.product(range(-ell, ell + 1), repeat=d) if sum(map(abs, p)) <= ell]
    return pts


# eps = 3e-7 satisfies q <= e^(-5) for D_0 = 1/2, d = 1, 2
for d, ell in ((1, 12), (2, 5)):
    pts = box(d, ell); idx = {p: i for i, p in enumerate(pts)}
    j = idx[(0,) * d]
    bad = 0; worstB = [0.0] * 6; tries = 0
    for trial in range(40):
        eps = 3e-7 * rng.choice([-1, 1])
        V = rng.uniform(-1, 1, size=len(pts))
        H = np.diag(V)
        for p in pts:
            for c in range(d):
                q = inc(p, c)
                if q in idx:
                    H[idx[p], idx[q]] = H[idx[q], idx[p]] = eps
        oth = [i for i in range(len(pts)) if i != j]
        HB1 = H[np.ix_(oth, oth)]
        E = rng.uniform(-1, 1)
        dist0 = np.array([sum(map(abs, pts[i])) for i in oth])
        chi = (dist0 == 1).astype(float)
        G = np.linalg.inv(HB1 - E * np.eye(len(oth)))
        P = np.array([pts[i] for i in oth])
        dxy = np.abs(P[:, None, :] - P[None, :, :]).sum(-1)
        good = np.all(np.abs(G) <= abs(eps) ** (-0.25) * (1 + dist0[:, None] + dist0[None, :]) ** (4 * d + 4) * np.exp(-8.0 * dxy) + 1e-13)
        if not good:
            bad += 1; continue
        f = -eps * G @ chi
        vj = E - eps * chi @ f
        H[j, j] = vj
        c = (1 + f @ f) ** -0.5
        phi = np.zeros(len(pts)); phi[j] = c; phi[oth] = c * f
        W = np.zeros((len(pts), len(oth)))
        W[j, :] = -c * f
        W[oth, :] = np.eye(len(oth)) - c * c / (1 + c) * np.outer(f, f)
        O = np.column_stack([phi, W])
        Mj = -eps * c / (1 + c) * (np.outer(f, chi) + np.outer(chi, f)) + (c / (1 + c)) ** 2 * (vj - E) * np.outer(f, f)
        T = O.T @ H @ O
        T0 = np.zeros_like(T); T0[0, 0] = E; T0[1:, 1:] = HB1 + Mj
        worstB[0] = max(worstB[0], np.abs(O.T @ O - np.eye(len(pts))).max())
        worstB[1] = max(worstB[1], np.abs(T - T0).max())
        worstB[2] = max(worstB[2], np.abs(H @ phi - E * phi).max())
        worstB[3] = max(worstB[3], (np.abs(f) * np.exp(6.0 * dist0)).max() / abs(eps) ** 0.5)
        worstB[4] = max(worstB[4], (np.abs(Mj) * np.exp(5.0 * (dist0[:, None] + dist0[None, :]))).max() / abs(eps) ** 1.5)
        worstB[5] = max(worstB[5], abs(vj - E) / abs(eps) ** 1.5)
        tries += 1
    print("B  d=%d: good %d, not good %d; |O^T O-1|=%.1e, |O^T H O - diag(E,H'+M)|=%.1e, |H phi-E phi|=%.1e; constants in |f|, |M|, |v-E|: %.2g %.2g %.2g"
          % (d, tries, bad, *worstB))

# ---------- C ----------
ok = True
for d in range(1, 7):
    k0 = 400
    k1 = 3 * d + 3
    kap = k0 * (k1 + 1)
    ok &= kap >= 100 * (2 * d + 5)
    for th in ("A", 1, 2, 5):
        r_lo = r_hi = None
        # everything as exponents of L: R_m = L^(2^m), beta_m = R_m^(-kap b_m); use logs in units of log L / kap
        log_r = None
        for m in range(1, 61):
            bm = m if th == "A" else min(m, th)
            bm1 = m + 1 if th == "A" else min(m + 1, th)
            be = -(2.0 ** m) * bm            # log beta_m in units kap*log L
            be1 = -(2.0 ** (m + 1)) * bm1
            ok &= 4 * be <= be1 <= 2 * be
            nm = min(nu for nu in range(0, 40) if be * 1.25 ** nu <= 2 * be1)
            ok &= 1 <= nm <= 10
            bn = be * 1.25 ** nm
            ok &= 2.5 * be1 < bn <= 2 * be1
            if log_r is None:
                log_r = 2 * be
            ok &= 6 * be <= log_r <= 1.8 * be
            prod = sum(0.3 * be * 1.25 ** nu for nu in range(nm))
            ok &= abs(prod - 1.2 * (bn - be)) < 1e-9 * abs(be)
            log_rho = 4 / 3 * log_r
            ok &= 8 * be <= log_rho <= 2.4 * be
            new = log_r + prod
            ok &= 4 / 3 * new < log_rho         # rho_{m+1}^0 < rho_m^0
            # (E3): exponent 2d+1+2b_m-kap*b_m/100 <= -2 ; Q_m <= beta^(-1/k0) up to sigma: (k1+1)*k0*b_m >= k1*k0
            ok &= 2 * d + 1 + 2 * bm - kap * bm / 100 <= -2
            ok &= kap * bm >= k0 * (k1 + 1)
            sm1, sm = 0.75 + 2.0 ** (-m - 1), 0.75 + 2.0 ** (-m - 2)
            ok &= abs((sm1 - sm) - 16 * 2.0 ** (-m - 6)) < 1e-15
            log_r = new
print("C  scales, n_m, r_m, rho_m, exponent of (E3), strip widths for d=1..6, m=1..60, Theorems A and B (b=1,2,5):", ok)

# ---------- D ----------
d = 1
kap = 400 * (3 * d + 4)
for L in (40, 1000):
    lg = math.log10(2) - (8 / 3) * kap * 2 * math.log10(L)
    print("D  d=1, kappa_0=400, L=%d: log10(rho_1) <= %.0f" % (L, lg))
