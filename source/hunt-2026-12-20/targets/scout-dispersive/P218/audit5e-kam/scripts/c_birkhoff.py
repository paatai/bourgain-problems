#!/usr/bin/env python3
"""AUDIT5E-KAM, script c: Lemma 21 and Lemma 22 on an explicit ring (exact polynomial algebra, no reuse of older code).
Chain of 6 sites; S = {1,2,3} (opened), a = 4 active shell mode, 0 and 5 not active.  J = 3 (chi_2, chi_3), all terms up to degree 8.
Checks: structure of Z and R, formula for Z_4, real coefficients, h_n = 0 for n not active, growth of |||.|||, H o Phi^B against
numerical flows, omega^0 = E+Z', and the size of the parts of P' in Lemma 22(a) as r and the actions vary."""
import itertools
import numpy as np
from scipy.integrate import solve_ivp

lam, eps = 0.7, 0.05
N, S, ACT, NON = 6, [1, 2, 3], [1, 2, 3, 4], [0, 5]
V = np.array([0.83, -0.31, -0.285, 0.47, 0.05, -0.77])                    # V_1 - V_2 < eps: a resonant pair in S
H = np.diag(V) + eps * (np.eye(N, k=1) + np.eye(N, k=-1))
E, psi = np.linalg.eigh(H)
x = np.abs(psi).argmax(0)
if len(set(x)) < N:                                                       # give the two members of a resonant pair different numbers
    from scipy.optimize import linear_sum_assignment
    r_, c_ = linear_sum_assignment(-psi ** 2); perm = c_
else:
    perm = np.argsort(x)
E, psi = E[perm], psi[:, perm]; x = np.arange(N)
print("E =", E.round(4), "\npsi^2 (rows = sites):\n", (psi ** 2).round(4))
DEGMAX = 8


# polynomials: dict (alpha tuple, beta tuple) -> complex
def bracket(F, G):
    """{F,G} = -i sum (F_q G_qb - F_qb G_q)"""
    o = {}
    for (a, b), f in F.items():
        da = sum(a) + sum(b)
        for (c, d), g in G.items():
            if da + sum(c) + sum(d) - 2 > DEGMAX:
                continue
            fg = -1j * f * g
            for n in range(N):
                w = a[n] * d[n] - b[n] * c[n]
                if w:
                    A = list(map(sum, zip(a, c))); B = list(map(sum, zip(b, d))); A[n] -= 1; B[n] -= 1
                    key = (tuple(A), tuple(B)); o[key] = o.get(key, 0) + w * fg
    return {k: v for k, v in o.items() if abs(v) > 1e-15}


def add(F, G, s=1.0):
    o = dict(F)
    for k, v in G.items():
        o[k] = o.get(k, 0) + s * v
    return o


def lie(F, chi):
    out, t, fact = dict(F), F, 1.0
    for l in range(1, 9):
        t = bracket(t, chi); fact *= l
        if not t:
            break
        out = add(out, t, 1 / fact)
    return out


def unit(n):
    return tuple(int(i == n) for i in range(N))


zero = (0,) * N
H2 = {(unit(n), unit(n)): complex(E[n]) for n in range(N)}
K4 = {}
for n1, n2, n3, n4 in itertools.product(range(N), repeat=4):
    c = lam / 2 * (psi[:, n1] * psi[:, n2] * psi[:, n3] * psi[:, n4]).sum()
    key = (tuple(np.add(unit(n1), unit(n2)).tolist()), tuple(np.add(unit(n3), unit(n4)).tolist()))
    K4[key] = K4.get(key, 0) + c
deg = lambda k: sum(k[0]) + sum(k[1])
diam = lambda k, extra=(): (lambda P: max(P) - min(P))([n for n in range(N) if k[0][n] + k[1][n] > 0] + list(extra))
tri = lambda F, D, mu=3.0, extra=(): sum(abs(v) * np.exp(mu * diam(k, extra)) for k, v in F.items() if deg(k) == D)
K = add(H2, K4); chis = []; J = 3; mind = {}
print("|||K_4||| = %.3g" % tri(K, 4))
for j in range(2, J + 1):
    chi = {}
    for (a, b), v in K.items():
        if deg((a, b)) == 2 * j and a != b and all(a[n] + b[n] == 0 for n in NON):
            dv = np.dot(np.subtract(a, b), E); mind[j] = min(mind.get(j, 9), abs(dv)); chi[(a, b)] = 1j * v / dv
    chis.append(chi); K = lie(K, chi)
    print(f"step j={j}: {len(chi)} monomials, smallest divisor {mind[j]:.3g}, |||chi_j||| = {tri(chi, 2*j):.3g};", " ".join(f"|||K_{D}|||={tri(K, D):.3g}" for D in (4, 6, 8)))
ok = True
T = (psi ** 2).T @ (psi ** 2)
for (a, b), v in K.items():
    D = deg((a, b)); non = any(a[n] + b[n] for n in NON)
    if D <= 2 * J and D > 2 and not non:
        ok &= a == b or abs(v) < 1e-13                                     # only functions of I
    ok &= abs(v.imag) < 1e-12 * max(1, abs(v)) and sum(a) == sum(b)
z4err = 0.0
for n, m in itertools.combinations_with_replacement(ACT, 2):
    k = tuple(np.add(unit(n), unit(m)).tolist()); want = lam / 2 * (T[n, n] if n == m else 2 * (2 * T[n, m]))
    z4err = max(z4err, abs(K[(k, k)] - want))
print("structure (a), reality, gauge invariance:", ok, "; error in the formula for Z_4: %.1e" % z4err)
ok &= z4err < 1e-13
# (b): q_n o Phi^B
q = [dict({(unit(n), zero): 1.0 + 0j}) for n in range(N)]
qP = []
for n in range(N):
    f = q[n]
    for chi in chis:
        f = lie(f, chi)
    qP.append(f)
print("(b): number of terms of h_n, n = 0..5:", [len(f) - 1 for f in qP], "; |||h_{n,3}|||, |||h_{n,5}|||:", [(round(float(tri(f, 3, extra=(n,))), 2), round(float(tri(f, 5, extra=(n,))), 1)) for n, f in enumerate(qP) if n in ACT])
ok &= all(len(qP[n]) == 1 for n in NON)


# numerical flows (q and qb independent)
def grad(chi):
    A = np.array([k[0] for k in chi]); B = np.array([k[1] for k in chi]); c = np.array(list(chi.values()))
    return A, B, c


def flow(G, z):
    A, B, c = G; D = np.hstack([A, B])

    def rhs(t, u):
        v = u[:2 * N] + 1j * u[2 * N:]
        P = np.power(v[None, :], D); full = []
        g = np.zeros(2 * N, complex)
        for i in range(2 * N):
            m = D[:, i] > 0
            g[i] = (c[m] * D[m, i] * np.power(v[i], D[m, i] - 1) * np.prod(np.delete(P[m], i, 1), axis=1)).sum()
        d = np.concatenate([-1j * g[N:], 1j * g[:N]])
        return np.concatenate([d.real, d.imag])
    s = solve_ivp(rhs, (0, 1), np.concatenate([z.real, z.imag]), rtol=1e-13, atol=1e-16, method="DOP853")
    return s.y[:2 * N, -1] + 1j * s.y[2 * N:, -1]


def ev(F, z):
    return sum(v * np.prod(np.power(z[:N], k[0])) * np.prod(np.power(z[N:], k[1])) for k, v in F.items())


Hfull = lambda z: (z[N:] @ (E * z[:N])) + lam / 2 * ((psi @ z[:N]) ** 2 * (psi @ z[N:]) ** 2).sum()
rng = np.random.default_rng(5); w0 = rng.normal(size=N) + 1j * rng.normal(size=N); w0 /= np.linalg.norm(w0)
G = [grad(c) for c in chis]
errs = []
for size in (0.08, 0.04, 0.02):
    z = np.concatenate([size * w0, size * w0.conj()]); y = z
    for g in reversed(G):                                                  # Phi^B = X_{chi_2} o X_{chi_3}
        y = flow(g, y)
    errs.append((abs(Hfull(y) - ev(K, z)), max(abs(y[n] - ev(qP[n], z)) for n in range(N))))
print("H o Phi^B - polynomial of degree <= 8, |q| = .08, .04, .02:", ["%.1e" % e[0] for e in errs], "orders %.1f, %.1f (expected 10);" % tuple(np.log2(errs[i][0] / errs[i + 1][0]) for i in (0, 1)),
      "q_n o Phi^B:", ["%.1e" % e[1] for e in errs])
ok &= np.log2(errs[0][0] / errs[1][0]) > 9


# Lemma 22(a): open S, classify the terms of P' by (y,z)-degree
def opened(F, rho, L=3):
    """list of (type, theta-vector, l, za, zb, coeff): q_n^a qb_n^b = sum_l binom((a+b)/2,l) (rho tau)^{(a+b)/2-l} y^l e^{-i(a-b)theta}"""
    from math import comb
    from scipy.special import binom
    o = {}
    for (a, b), v in F.items():
        ch = [[(l, binom((a[n] + b[n]) / 2, l) * (rho * tau[n]) ** ((a[n] + b[n]) / 2 - l)) for l in range(L + 1) if binom((a[n] + b[n]) / 2, l) != 0] for n in S]
        for combo in itertools.product(*ch):
            l = tuple(c[0] for c in combo); co = v * np.prod([c[1] for c in combo])
            key = (tuple(b[n] - a[n] for n in S), l, tuple(a[n] for n in range(N) if n not in S), tuple(b[n] for n in range(N) if n not in S))
            o[key] = o.get(key, 0) + co
    return o


tau = {1: 1.3, 2: 1.8, 3: 1.1}
other = [n for n in range(N) if n not in S]
for rho in (1e-3, 1e-4):
    O = opened(K, rho); I0 = np.array([rho * tau[n] if n in S else 0 for n in range(N)])
    # omega^0, Omega^0 from Z (all monomials with alpha = beta, active)
    Zmon = {k: v for k, v in K.items() if k[0] == k[1] and deg(k) > 2 and deg(k) <= 2 * J and not any(k[0][n] for n in NON)}
    Zp = [sum(v * k[0][n] * np.prod([I0[l] ** (k[0][l] - (l == n)) for l in range(N) if k[0][l] - (l == n) > 0 or (k[0][l] > 0 and l != n)] or [1.0]) for k, v in Zmon.items() if k[0][n] > 0) for n in range(N)]
    lin4 = lam * (2 * T @ I0 - np.diag(T) * I0)
    print(f"rho={rho:g}: Z_n/rho = {np.round(np.real(np.array(Zp))[ACT]/rho, 5)}, first order lam((2T-diag T)I^0)_n/rho = {np.round(lin4[ACT]/rho, 5)}")
    low = {}
    for (kt, l, za, zb), v in O.items():
        d2 = 2 * sum(l) + sum(za) + sum(zb)
        if d2 > 2 or (kt == (0, 0, 0) and l == (0, 0, 0) and za == (0,) * 3 and zb == (0,) * 3):
            continue
        if kt == (0, 0, 0) and za == zb:                                    # normal form terms
            ref = (E[S] + np.real(np.array(Zp))[S]) @ np.array(l) + (E[other] + np.real(np.array(Zp))[other]) @ np.array(za); v = v - ref
        has_non = any(za[other.index(n)] + zb[other.index(n)] for n in NON)
        low.setdefault((d2, "with a non-active variable" if has_non else "active only"), []).append(abs(v))
    for k in sorted(low):
        print(f"   terms of P' of degree {k[0]} in (y^(1/2),z), {k[1]}: {len(low[k])} terms, largest coefficient {max(low[k]):.2e}")
print("(terms 'active only' of degree <= 2 come only from the tail i > J: they must scale like rho^4, rho^3 (deg 0, 1, 2) and not like rho)")
print("ALL OK" if ok else "FAILURE")
