"""Audit 5B, test 3: majorant norms, computed exactly from the coefficients (no estimates used).

part 1  Lemma 5 (iii): ratio |{G,F}|_{tau+kap} * kap*sig / (N |G|_tau |F|_0) for random polynomials.
part 2  Lemma 5 (v)  : Lie series against numerical integration of the flow at complex points; the bracket
        and the sign conventions of Section 2; Taylor formula used for the new Hamiltonian.
part 3  Lemma 7      : the four parts of the norm of Y_m = sum_{x in B_m} g(|z^_x|^2), for p = 1,2,3 and both weights,
        including the Lipschitz constant in xi_m (coefficients at two energies). Expected size rho^{p-1/4}.
part 4  Lemma 7      : the four parts of T_m against e^{-5l} r^{-1/3}.
"""
import itertools
import math
import sys

import numpy as np

rng = np.random.default_rng(77)

# ---------------------------------------------------------------- polynomials in (theta, y, z, zbar)
# key = (k tuple, l tuple, alpha tuple, beta tuple)


def add(P, key, c):
    if c != 0:
        P[key] = P.get(key, 0) + c


def unit(n, i, v=1):
    t = [0] * n
    t[i] = v
    return tuple(t)


def tadd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def mul(P, Q, c=1):
    R = {}
    for (k, l, a, b), u in P.items():
        for (k2, l2, a2, b2), v in Q.items():
            add(R, (tadd(k, k2), tadd(l, l2), tadd(a, a2), tadd(b, b2)), c * u * v)
    return R


def acc(R, P, c=1):
    for key, u in P.items():
        add(R, key, c * u)


def dth(P, i):
    return {key: 1j * key[0][i] * u for key, u in P.items() if key[0][i]}


def dy(P, i):
    R = {}
    for (k, l, a, b), u in P.items():
        if l[i]:
            add(R, (k, tadd(l, unit(len(l), i, -1)), a, b), l[i] * u)
    return R


def dz(P, x, bar):
    R = {}
    for (k, l, a, b), u in P.items():
        t = b if bar else a
        if t[x]:
            t2 = tadd(t, unit(len(t), x, -1))
            add(R, (k, l, a, t2) if bar else (k, l, t2, b), t[x] * u)
    return R


def bracket(F, G, nb, nx):
    R = {}
    for i in range(nb):
        acc(R, mul(dth(F, i), dy(G, i)))
        acc(R, mul(dy(F, i), dth(G, i)), -1)
    for x in range(nx):
        acc(R, mul(dz(F, x, 0), dz(G, x, 1)), -1j)
        acc(R, mul(dz(F, x, 1), dz(G, x, 0)), 1j)
    return R


def nrm(P, s, r, w):
    t = 0.0
    for (k, l, a, b), u in P.items():
        v = abs(u) * math.exp(s * sum(map(abs, k))) * r ** (2 * sum(l))
        for x in range(len(w)):
            v *= (r / w[x]) ** (a[x] + b[x])
        t += v
    return t


def seminorm(P, s, r, w, nb):
    nx = len(w)
    out = [0.0, 0.0, 0.0, 0.0]
    for i in range(nb):
        out[0] = max(out[0], nrm(dy(P, i), s, r, w))
        out[1] = max(out[1], nrm(dth(P, i), s, r, w) / r ** 2)
    for x in range(nx):
        for bar in (0, 1):
            D = dz(P, x, bar)
            out[2] = max(out[2], w[x] * nrm(D, s, r, w) / r)
            for x2 in range(nx):
                for bar2 in (0, 1):
                    out[3] = max(out[3], w[x] * w[x2] * nrm(dz(D, x2, bar2), s, r, w))
    return max(out), out


def rnd_poly(nb, nx, terms, kmax, deg, scale_r, w, lowdeg=None):
    """random gauge invariant polynomial; coefficients scaled to be comparable in the norm"""
    P = {}
    for _attempt in range(20 * terms):
        if len(P) >= terms:
            break
        a = [0] * nx
        b = [0] * nx
        l = [0] * nb
        for _ in range(rng.integers(0, deg + 1)):
            c = rng.integers(0, 3)
            if c == 0:
                a[rng.integers(nx)] += 1
            elif c == 1:
                b[rng.integers(nx)] += 1
            else:
                l[rng.integers(nb)] += 1
        m = 2 * sum(l) + sum(a) + sum(b)
        if lowdeg is not None and m > lowdeg:
            continue
        k = [int(v) for v in rng.integers(-kmax, kmax + 1, nb)]
        k[0] += sum(a) - sum(b) - sum(k)
        if not any(k) and m == 0:
            continue
        size = scale_r ** (2 - m) * math.exp(-0.7 * sum(map(abs, k)))
        for x in range(nx):
            size *= w[x] ** (a[x] + b[x])
        add(P, (tuple(k), tuple(l), tuple(a), tuple(b)), size * rng.normal())
    return P


print("part 1: Lemma 5 (iii)")
worst = 0
for rep in range(400):
    nb, nx = int(rng.integers(1, 3)), int(rng.integers(1, 4))
    N = 1 + nb + 2 * nx
    w = np.exp(rng.uniform(0, 3, nx))
    r = 10 ** rng.uniform(-3, 0)
    s = rng.uniform(0.5, 1)
    sig = rng.uniform(0.02, 0.25)
    n = int(rng.integers(1, 5))
    kap = sig / (2 * n)
    tau = sig / 2 + kap * int(rng.integers(0, n))
    G = rnd_poly(nb, nx, int(rng.integers(1, 12)), 6, 6, r, w)
    F = rnd_poly(nb, nx, int(rng.integers(1, 12)), 6, 2, r, w)
    B = bracket(G, F, nb, nx)
    if not B:
        continue
    lhs = seminorm(B, s - tau - kap, (1 - tau - kap) * r, w, nb)[0]
    g = seminorm(G, s - tau, (1 - tau) * r, w, nb)[0]
    f = seminorm(F, s, r, w, nb)[0]
    worst = max(worst, lhs * kap * sig / (N * g * f))
print(f"  largest ratio (= constant C of (iii)) over 400 random cases: {worst:.3f}")

print("part 2: Lie series against the flow; Taylor formula")
nb, nx = 1, 2
w = np.ones(2)
r = 0.5
F = {}
for (k, a, b, c) in [((1,), (1, 0), (0, 0), .3), ((2,), (1, 1), (0, 0), .2), ((1,), (0, 0), (0, 0), 0), ((-1,), (0, 0), (0, 1), .25)]:
    # real function, gauge invariant, purely imaginary coefficients as for the F of Proposition 6
    if c:
        add(F, (k, (0,), a, b), 1j * c)
        add(F, (tuple(-t for t in k), (0,), b, a), -1j * c)
G = {((0,), (1,), (0, 0), (0, 0)): 1.0, ((0,), (0,), (1, 0), (0, 1)): .7, ((0,), (0,), (0, 1), (1, 0)): .7,
     ((1,), (1,), (1, 0), (0, 0)): .4, ((-1,), (1,), (0, 0), (1, 0)): .4}


def ev(P, th, yy, z, zb):
    t = 0j
    for (k, l, a, b), u in P.items():
        v = u * np.exp(1j * k[0] * th) * yy ** l[0]
        for x in range(2):
            v *= z[x] ** a[x] * zb[x] ** b[x]
        t += v
    return t


Fy, Fth = dy(F, 0), dth(F, 0)
Fz = [dz(F, x, 0) for x in range(2)]
Fzb = [dz(F, x, 1) for x in range(2)]


def vf(q):
    th, yy, z, zb = q[0], q[1], q[2:4], q[4:6]
    e = lambda P: ev(P, th, yy, z, zb)
    return np.array([e(Fy), -e(Fth), -1j * e(Fzb[0]), -1j * e(Fzb[1]), 1j * e(Fz[0]), 1j * e(Fz[1])])


lam_scale = 0.05
F = {k: v * lam_scale for k, v in F.items()}
Fy, Fth = dy(F, 0), dth(F, 0)
Fz = [dz(F, x, 0) for x in range(2)]
Fzb = [dz(F, x, 1) for x in range(2)]
q0 = np.array([.3 + .1j, .05 + .02j, .2 - .1j, -.1 + .15j, .12 + .3j, .2j])
q = q0.copy()
nst = 400
h = 1.0 / nst
for _ in range(nst):
    k1 = vf(q); k2 = vf(q + h / 2 * k1); k3 = vf(q + h / 2 * k2); k4 = vf(q + h * k3)
    q = q + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
flow = ev(G, q[0], q[1], q[2:4], q[4:6])
ad = G
ser = 0j
for n in range(0, 9):
    ser += ev(ad, q0[0], q0[1], q0[2:4], q0[4:6]) / math.factorial(n)
    ad = bracket(ad, F, 1, 2)
print(f"  G(X_F^1) by RK4 {flow:.12f}, by the Lie series {ser:.12f}, difference {abs(flow-ser):.1e}")

print("part 3: Lemma 7, Y_m, exact norms (d=1, l=3, eps=1e-4)")


def ball_objects(E, V, eps, l):
    xs = [x for x in range(-l, l + 1) if x != 0]
    n = len(xs)
    H = np.diag([V[x] for x in xs]).astype(float)
    for i in range(n):
        for j in range(n):
            if abs(xs[i] - xs[j]) == 1:
                H[i, j] = eps
    chi = np.array([1.0 if abs(x) == 1 else 0.0 for x in xs])
    f = -eps * np.linalg.solve(H - E * np.eye(n), chi)
    c = (1 + f @ f) ** (-.5)
    # rows: x in B (first j, then xs); v_x = zeta*ph[x] + sum_y U[x,y] z_y
    ph = np.concatenate(([c], c * f))
    U = np.vstack((-c * f, np.eye(n) - c ** 2 / (1 + c) * np.outer(f, f)))
    return np.array(xs), ph, U


def binser(s, t):
    """sum_n |binom(s,n)| t^n"""
    tot, b = 0.0, 1.0
    for n in range(200):
        tot += abs(b) * t ** n
        b *= (s - n) / (n + 1)
        if b == 0:
            break
    return tot


def powers(U, deg):
    """list over q=0..deg of dict: monomial alpha -> vector over x of the coefficient of z^alpha in h_x^q"""
    nX, n = U.shape
    out = [{tuple([0] * n): np.ones(nX)}]
    for q in range(deg):
        new = {}
        for a, vec in out[-1].items():
            for y in range(n):
                a2 = tadd(a, unit(n, y))
                new[a2] = new.get(a2, 0) + vec * U[:, y]
        out.append(new)
    return out


def Y_parts(p, E, V, eps, l, r, rho, w_of, s=1.0):
    dE = 1e-6
    xs, ph, U = ball_objects(E, V, eps, l)
    _, ph2, U2 = ball_objects(E + dE, V, eps, l)
    n = len(xs)
    w = np.array([w_of(abs(x)) for x in xs])
    P1, P2 = powers(U, p + 1), powers(U2, p + 1)
    t = r ** 2 / rho
    parts = np.zeros(4)
    # accumulate: norm of d/dy, d/dtheta, d_x, d_x d_x' as sums over monomials
    dzs = np.zeros((2, n))
    dd = np.zeros((2 * n, 2 * n))
    for a in range(p + 2):
        for b in range(p + 2):
            bc = math.comb(p + 1, a) * math.comb(p + 1, b)
            sh = (a + b) / 2
            A1, A2 = P1[p + 1 - a], P2[p + 1 - a]
            B1, B2 = P1[p + 1 - b], P2[p + 1 - b]
            f0 = rho ** sh * binser(sh, t) * math.exp(s * abs(a - b))
            f1 = abs(sh) * rho ** (sh - 1) * binser(sh - 1, t) * math.exp(s * abs(a - b)) if sh else 0.0
            keysA, keysB = list(A1), list(B1)
            MA1 = np.array([A1[k] for k in keysA]) * ph ** (a + b)
            MA2 = np.array([A2[k] for k in keysA]) * ph2 ** (a + b)
            MB1 = np.array([B1[k] for k in keysB])
            MB2 = np.array([B2[k] for k in keysB])
            co1 = bc * MA1 @ MB1.T
            co2 = bc * MA2 @ MB2.T
            co = np.abs(co1) + np.abs(co2 - co1) / dE      # |.|^* = sup + Lip
            KA, KB = np.array(keysA), np.array(keysB)
            mA = np.prod((r / w) ** KA, axis=1)
            mB = np.prod((r / w) ** KB, axis=1)
            W = co * np.outer(mA, mB)
            tot = W.sum()
            parts[0] += f1 * tot
            parts[1] += abs(a - b) * f0 * tot / r ** 2
            ea = W.sum(1) @ KA       # sum over monomials of alpha_x * weight
            eb = W.sum(0) @ KB
            dzs[0] += f0 * ea * (w / r) * w / r
            dzs[1] += f0 * eb * (w / r) * w / r
            K = np.hstack((np.repeat(KA, len(KB), axis=0), np.tile(KB, (len(KA), 1)))).astype(float)
            WW = W.reshape(-1)
            sec = (K.T * WW) @ K - np.diag(WW @ K)          # alpha_i alpha_j - delta alpha_i
            ww = np.concatenate((w, w))
            dd += f0 * sec * np.outer(ww, ww) * np.outer(ww, ww) / r ** 2
    parts[2] = dzs.max()
    parts[3] = dd.max()
    return parts / (p + 1)


eps = 1e-4
l = 3
V = {x: rng.uniform(-1, 1) for x in range(-l, l + 1)}
E = 0.377
for p in (1, 2, 3):
    ll = l if p < 3 else 2
    for name, wf in (("w=1     ", lambda q: 1.0), ("w=e^.75|", lambda q: math.exp(.75 * q))):
        rows = []
        for r in (1e-3, 1e-5, 1e-7, 1e-9):
            rho = r ** (4 / 3)
            rows.append(Y_parts(p, E, V, eps, ll, r, rho, wf))
        rows = np.array(rows)
        ex = np.log(rows[-1] / rows[-2]) / np.log(1e-2)
        ratio = rows.max(1) / np.array([(r ** (4 / 3)) ** (p - .25) for r in (1e-3, 1e-5, 1e-7, 1e-9)])
        print(f"  p={p} {name} exponents in r of (d_y, d_theta/r^2, w d_x/r, ww d_xd_x'): "
              + " ".join(f"{e:.3f}" for e in ex)
              + f" | text: {4*p/3:.3f} {4*(p+.5)/3-1:.3f} {4*(p+.5)/3-1:.3f} {4*p/3:.3f} | max part / rho^(p-1/4): "
              + " ".join(f"{q:.3g}" for q in ratio))

print("part 4: T_m (d=1): the four parts times e^{+5l} r^{1/3} should stay bounded in l and r")
for l in (3, 5, 8, 12):
    V = {x: rng.uniform(-1, 1) for x in range(-l, l + 1)}
    for r in (1e-6, 1e-12):
        rho = r ** (4 / 3)
        xs, ph, U = ball_objects(E, V, eps, l)
        n = len(xs)
        a = .75
        w = np.exp(a * np.abs(xs))
        wo = math.exp(a * (l + 1))
        z0 = rho ** .5 * binser(.5, r * r / rho) * math.e
        z1 = .5 * rho ** -.5 * binser(-.5, r * r / rho) * math.e
        out = np.zeros(4)
        for side in (-l, l):
            i = list(xs).index(side)
            phx = abs(ph[i + 1])
            lin = np.abs(U[i + 1] - np.eye(n)[i])
            out[0] = max(out[0], 0) + 2 * eps * z1 * phx * r / wo
            out[1] += 2 * eps * z0 * phx * r / wo / r ** 2
            out[2] = max(out[2], eps * wo / r * (z0 * phx + (lin * r / w).sum()), (eps * w / r * lin * r / wo).max())
            out[3] = max(out[3], (eps * wo * w * lin).max())
        print(f"  l={l:2d} r={r:.0e}: parts*e^(5l)*r^(1/3): " + " ".join(f"{q*math.exp(5*l)*r**(1/3):.2e}" for q in out))
