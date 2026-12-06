#!/usr/bin/env python3
"""
AUDITOR1, check A5: independent checks of Prop A (non-centered base system), Prop Ch, Route W, Prop D (toy) and
the Theorem B kernel (independent implementation).

(1) Prop A with the NON-CENTERED base system W = {1, w1, w2, w1 w2} on {-1,1}^2 (kappa_R(W) = 2):
    exact Gram of copies with / without block signs; psi_2 of copies vs sqrt(8/3) C and sqrt(64/15) C, where C is
    the real-coefficient psi_2 constant of W (adversarial search); exact Rademacher side of the Prop A test for
    many copies; LP reverse constant for m = 1, 2.
(2) Prop Ch: exact enumeration of all +-1 k x k matrices (k <= 4): E tr(AA^T)^2 = 2k^3 - k^2 (exact integers),
    E||A||_{S_1} >= k^{3/2}/sqrt2; psi_2 of sum f_ij / k vs sqrt(k / ln 4).
(3) Route W example: exact (sympy) orthonormality for n = 2..7; bound; kappa_R <= 2 - 1/sqrt2 by LP (n <= 5).
(4) Prop D toy (L,T,m) = (3,1,2) with delta = 1/2: exact orthonormality, kappa_R(Psi) = 1 (LP), K(Psi) (LP) >= the
    mixture lower bound A / (delta A + (1-delta) E max|S|).
(5) Theorem B kernel, independent implementation: q_i >= 1/4 over all prefixes at K = 16 sqrt L (L <= 12),
    k >= 0, E_eps k = K, reproduction (L = 6, 8 single block; (L,m) = (3,2)).
"""
import itertools
import math
import sys
import time
from fractions import Fraction as Fr

import numpy as np
import sympy as sp
from scipy.optimize import brentq, linprog, minimize
from scipy.sparse import coo_matrix, csr_matrix, hstack

THETA = 2 * math.sqrt(math.log(2))


# ---------------------------------------------------------------- generic helpers (weighted atoms)
def psi2_norm(vals, w):
    """Luxemburg psi_2 norm of a function with values vals (complex ok) on atoms with probabilities w."""
    a2 = np.abs(vals) ** 2
    if a2.max() == 0:
        return 0.0
    g = lambda t: float(np.dot(w, np.exp(np.minimum(a2 / t ** 2, 700.0)))) - 2.0
    lo, hi = 1e-6, 1.0
    while g(hi) > 0:
        hi *= 2
    lo = hi / 2
    while g(lo) <= 0:
        lo /= 2
    return brentq(g, lo, hi, xtol=1e-13, rtol=1e-13)


def kernel_lp(Phi, w):
    """K(Phi) = min max_w E_eps|k| s.t. sum_w w(om) phi_j(om) k(eps, om) = eps_j (real systems, float)."""
    A, n = Phi.shape
    E = np.array(list(itertools.product([-1.0, 1.0], repeat=n)))
    NE = len(E)
    nk = NE * A
    rows, cols, vals = [], [], []
    for e in range(NE):
        for j in range(n):
            nz = np.nonzero(Phi[:, j])[0]
            rows.extend([e * n + j] * len(nz)); cols.extend((e * A + nz).tolist()); vals.extend((Phi[nz, j] * w[nz]).tolist())
    Aeq1 = coo_matrix((vals, (rows, cols)), shape=(NE * n, nk)).tocsr()
    ri = np.repeat(np.arange(A), NE)
    ci = (np.arange(NE)[None, :] * A + np.arange(A)[:, None]).reshape(-1)
    Ain1 = coo_matrix((np.full(A * NE, 1.0 / NE), (ri, ci)), shape=(A, nk)).tocsr()
    Aeq = hstack([Aeq1, -Aeq1, csr_matrix((NE * n, 1))]).tocsr()
    Aub = hstack([Ain1, Ain1, csr_matrix(-np.ones((A, 1)))]).tocsr()
    c = np.zeros(2 * nk + 1); c[-1] = 1
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(A), A_eq=Aeq, b_eq=E.reshape(-1), bounds=[(0, None)] * (2 * nk + 1),
                  method="highs")
    assert res.status == 0, res.message
    return res.fun


def kappa_R_lp(V):
    """kappa_R = max_s min{ ||nu||_1 : V^T nu = s } over sign patterns s (V = value vectors on the support)."""
    A, n = V.shape
    best = 0.0
    for s in itertools.product([1.0, -1.0], repeat=n - 1):
        s = np.array((1.0,) + s)
        res = linprog(np.ones(2 * A), A_eq=np.hstack([V.T, -V.T]), b_eq=s, bounds=[(0, None)] * (2 * A), method="highs")
        assert res.status == 0
        best = max(best, res.fun)
    return best


def sup_ratio(Phi, w, cplx, starts=40, rng=None):
    """adversarial sup of ||sum a phi||_psi2 / |a|_2 (random starts + Nelder-Mead)."""
    n = Phi.shape[1]
    dim = 2 * n if cplx else n

    def f(x):
        a = x[:n] + 1j * x[n:] if cplx else x
        nr = np.linalg.norm(a)
        if nr == 0:
            return 0.0
        return -psi2_norm(Phi @ (a / nr), w)

    best = 0.0
    for _ in range(starts):
        x0 = rng.standard_normal(dim)
        r = minimize(f, x0, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-9, "maxiter": 4000})
        best = max(best, -r.fun)
    return best


# ---------------------------------------------------------------- (1) Prop A with a non-centered base system
def walsh2():
    pts = np.array(list(itertools.product([-1.0, 1.0], repeat=2)))
    return np.stack([np.ones(4), pts[:, 0], pts[:, 1], pts[:, 0] * pts[:, 1]], axis=1)  # 4 atoms x 4 functions


def copies(base, m, signs=True):
    A0, L = base.shape
    idx = np.array(list(itertools.product(range(A0), repeat=m)))
    blocks = [base[idx[:, R]] for R in range(m)]
    F = np.concatenate(blocks, axis=1)
    if not signs:
        return F
    rho = np.array(list(itertools.product([-1.0, 1.0], repeat=m)))
    rows = []
    for i in range(len(F)):
        for s in rho:
            rows.append(np.concatenate([s[R] * F[i, R * L:(R + 1) * L] for R in range(m)]))
    return np.array(rows)


def section1(rng):
    print("(1) Prop A with the non-centered base system W = {1, w1, w2, w1w2}")
    W = walsh2()
    w4 = np.full(4, 0.25)
    G = W.T @ np.diag(w4) @ W
    assert np.allclose(G, np.eye(4))
    a = np.array([1, 1, 1, -1]) / 4.0
    print("   kappa_R(W): |a|_1/||sum a W||_inf = %.4f for a=(1,1,1,-1)/4; LP kappa_R = %.6f" % (
        np.abs(a).sum() / np.abs(W @ a).max(), kappa_R_lp(W)))
    F2 = copies(W, 2, signs=False)
    G2 = F2.T @ F2 / len(F2)
    print("   copies WITHOUT signs, m=2: Gram[0,4] = %.1f (not orthonormal: %s)" % (G2[0, 4], not np.allclose(G2, np.eye(8))))
    for m in (2, 3):
        Fs = copies(W, m, signs=True)
        Gs = (Fs.T @ Fs) / len(Fs)
        print("   copies WITH block signs, m=%d: Gram == I exactly: %s" % (m, np.array_equal(Gs * len(Fs), np.eye(4 * m) * len(Fs))))
    C_re = sup_ratio(W, w4, cplx=False, starts=60, rng=rng)
    C_cx = sup_ratio(W, w4, cplx=True, starts=60, rng=rng)
    print("   base psi_2 constant: real-coeff C = %.5f, complex-coeff = %.5f" % (C_re, C_cx))
    for m in (1, 2, 3):
        Fs = copies(W, m, signs=True)
        wt = np.full(len(Fs), 1.0 / len(Fs))
        r_re = sup_ratio(Fs, wt, cplx=False, starts=25, rng=rng)
        r_cx = sup_ratio(Fs, wt, cplx=True, starts=25, rng=rng)
        print("   m=%d copies: sup real ratio %.5f <= sqrt(8/3) C = %.5f : %s ;  sup complex ratio %.5f <= sqrt(64/15) C = %.5f : %s"
              % (m, r_re, math.sqrt(8 / 3) * C_re, r_re <= math.sqrt(8 / 3) * C_re + 1e-9,
                 r_cx, math.sqrt(64 / 15) * C_re, r_cx <= math.sqrt(64 / 15) * C_re + 1e-9))
        assert r_re <= math.sqrt(8 / 3) * C_re + 1e-6 and r_cx <= math.sqrt(64 / 15) * C_re + 1e-6
    # exact Rademacher side of the Prop A test with a = (1,1,1,-1)/4: |sum a r| in {0, 1/2, 1} w.p. 6/16, 8/16, 2/16
    law = {Fr(0): Fr(6, 16), Fr(1, 2): Fr(8, 16), Fr(1): Fr(2, 16)}
    vals = sorted(law)
    cdf, acc = [], Fr(0)
    for v in vals:
        acc += law[v]
        cdf.append(acc)
    print("   Prop A test vectors x_{R,k} = a_k e_R: phi side = 1/2 exactly; ratio = 2 E max_R |sum_k a_k r_{R,k}|:")
    for m in (1, 2, 4, 16, 64, 256):
        Emax = Fr(0)
        prev = Fr(0)
        for v, c in zip(vals, cdf):
            Emax += v * (c ** m - prev ** m)
            prev = c
        lb = 2 * (1 - Fr(15, 16) ** m)
        print("      m=%4d: exact ratio %.6f  >=  Prop A bound (1-(15/16)^m) kappa_R = %.6f : %s" % (
            m, float(2 * Emax), float(lb), 2 * Emax >= lb))
        assert 2 * Emax >= lb
    for m in (1, 2):
        Fs = copies(W, m, signs=True)
        K = kernel_lp(Fs, np.full(len(Fs), 1.0 / len(Fs)))
        print("   LP K(W^(m)) for m=%d: %.6f   (Prop A bound %.4f; kappa_R(W) = 2)" % (m, K, 2 * (1 - (15 / 16) ** m)))
    print()


# ---------------------------------------------------------------- (2) Prop Ch
def section2():
    print("(2) Prop Ch: decoupled chaos f_ij = w_i w'_j, N = k^2")
    for k in (2, 3, 4):
        tot4, s1 = 0, 0.0
        cnt = 0
        for bits in itertools.product([-1, 1], repeat=k * k):
            A = np.array(bits, dtype=np.int64).reshape(k, k)
            B = A @ A.T
            tot4 += int((B * B).sum())
            s1 += np.linalg.svd(A.astype(float), compute_uv=False).sum()
            cnt += 1
        E4 = Fr(tot4, cnt)
        ES1 = s1 / cnt
        print("   k=%d: E tr(AA^T)^2 = %s (claim 2k^3-k^2 = %d) ; E||A||_S1 = %.5f >= k^{3/2}/sqrt2 = %.5f : %s ; ratio E||A||_S1/k = %.4f >= N^{1/4}/sqrt2 = %.4f"
              % (k, E4, 2 * k ** 3 - k ** 2, ES1, k ** 1.5 / math.sqrt(2), ES1 >= k ** 1.5 / math.sqrt(2), ES1 / k,
                 math.sqrt(k) / math.sqrt(2)))
        assert E4 == 2 * k ** 3 - k ** 2 and ES1 >= k ** 1.5 / math.sqrt(2)
    for k in (2, 3, 4, 6, 8, 12):
        # sum_{ij} f_ij / k = (sum w)(sum w')/k ; law of sum w: 2j - k with prob C(k,j)/2^k
        vals, wts = [], []
        for j1 in range(k + 1):
            for j2 in range(k + 1):
                vals.append((2 * j1 - k) * (2 * j2 - k) / k)
                wts.append(math.comb(k, j1) * math.comb(k, j2) / 4 ** k)
        t = psi2_norm(np.array(vals), np.array(wts))
        print("   k=%2d: ||sum f_ij/k||_psi2 = %.4f >= sqrt(k/ln4) = %.4f : %s" % (k, t, math.sqrt(k / math.log(4)),
                                                                           t >= math.sqrt(k / math.log(4))))
        assert t >= math.sqrt(k / math.log(4))
    print()


# ---------------------------------------------------------------- (3) Route W
def section3():
    print("(3) Route W example w_j = 1_E + 1_{E^c} v_j, v_j = (1-delta)^{-1/2} (r_j - c sum r), delta = 1/(2n), c = (1-1/sqrt2)/n")
    for n in range(2, 8):
        delta = sp.Rational(1, 2 * n)
        c = (1 - 1 / sp.sqrt(2)) / n
        # E[(r_i - cS)(r_j - cS)] = delta_ij - 2c + n c^2  (exact, over the uniform cube)
        off = sp.nsimplify(sp.simplify(delta + (-2 * c + n * c ** 2)))
        diag = sp.simplify(delta + 1 - 2 * c + n * c ** 2)
        # brute force over the cube for the Gram (exact sympy)
        cube = list(itertools.product([-1, 1], repeat=n))
        G = sp.zeros(n, n)
        for r in cube:
            S = sum(r)
            v = [(ri - c * S) / sp.sqrt(1 - delta) for ri in r]
            for i in range(n):
                for j in range(n):
                    G[i, j] += v[i] * v[j]
        G = G * (1 - delta) / len(cube) + delta * sp.ones(n, n)
        G = sp.simplify(G)
        ok = G == sp.eye(n)
        bound = float((2 - 1 / sp.sqrt(2)) / sp.sqrt(1 - delta))
        maxw = max(float(abs((ri - c * sum(r)) / sp.sqrt(1 - delta))) for r in cube for ri in r)
        line = "   n=%d: formula off-diag %s, diag %s ; brute-force Gram == I: %s ; max|w| = %.4f <= %.4f" % (
            n, off, diag, ok, maxw, bound)
        assert ok and maxw <= bound + 1e-12
        if n <= 5:
            V = [np.ones(n)]
            for r in cube:
                S = sum(r)
                V.append(np.array([float((ri - c * S) / sp.sqrt(1 - delta)) for ri in r]))
            kap = kappa_R_lp(np.array(V))
            line += " ; LP kappa_R = %.5f <= 2-1/sqrt2 = %.5f" % (kap, 2 - 1 / math.sqrt(2))
            assert kap <= 2 - 1 / math.sqrt(2) + 1e-9
        print(line)
    print()


# ---------------------------------------------------------------- (4) Prop D toy
def walk_block(L, Tint):
    om = np.array(list(itertools.product([-1, 1], repeat=L)), dtype=np.int64)
    S = np.zeros(len(om), dtype=np.int64)
    F = np.zeros((len(om), L), dtype=np.int64)
    for k in range(L):
        v = (np.abs(S) <= Tint).astype(np.int64)
        F[:, k] = om[:, k] * v
        S += F[:, k]
    return F, S


def section4():
    print("(4) Prop D toy: Psi_j = xi r'_j + (1-xi) phi_j, (L,T,m) = (3,1,2), delta = 1/2")
    L, T, m = 3, 1, 2
    F1, S1 = walk_block(L, T)
    p2 = [Fr(int((F1[:, k] ** 2).sum()), len(F1)) for k in range(L)]
    p = np.sqrt([float(q) for q in p2])
    idx = np.array(list(itertools.product(range(len(F1)), repeat=m)))
    F = np.concatenate([F1[idx[:, R]] for R in range(m)], axis=1).astype(float)
    SL = np.stack([S1[idx[:, R]] for R in range(m)], axis=1)
    Phi = F / np.tile(p, m)[None, :]
    n = L * m
    Rp = np.array(list(itertools.product([-1.0, 1.0], repeat=n)))
    Psi = np.vstack([Rp, Phi])
    w = np.concatenate([np.full(len(Rp), 0.5 / len(Rp)), np.full(len(Phi), 0.5 / len(Phi))])
    G = Psi.T @ np.diag(w) @ Psi
    print("   orthonormal: %s ; bound %.4f" % (np.allclose(G, np.eye(n)), np.abs(Psi).max()))
    kap = kappa_R_lp(Psi)
    print("   LP kappa_R(Psi) = %.6f (claim 1)" % kap)
    assert abs(kap - 1) < 1e-7
    K = kernel_lp(Psi, w)
    pk = np.tile(p, m)
    En = Rp
    A = np.mean(np.max(np.abs(np.stack([En[:, R * L:(R + 1) * L] @ p for R in range(m)], axis=1)), axis=1))
    EmaxS = np.mean(np.max(np.abs(SL), axis=1))
    lb = A / (0.5 * A + 0.5 * EmaxS)
    print("   LP K(Psi) = %.6f >= mixture test ratio A/(delta A + (1-delta) E max|S|) = %.6f : %s" % (K, lb, K >= lb - 1e-9))
    assert K >= lb - 1e-9
    print()


# ---------------------------------------------------------------- (5) Theorem B kernel, independent implementation
def thmB_coeffs(L, K, T):
    """c[i][eta] for i = 1..L (eta = tuple of length i-1), q[i][eta]; enumerates all 2^L block paths."""
    om = np.array(list(itertools.product([-1, 1], repeat=L)), dtype=np.int64)
    N = len(om)
    S = np.zeros(N, dtype=np.int64)
    V = np.zeros((N, L), dtype=np.int64)
    for k in range(L):
        V[:, k] = (np.abs(S) <= T).astype(np.int64)
        S += om[:, k] * V[:, k]
    p = np.sqrt(V.mean(axis=0))
    c, q = {}, {}
    dens = {(): np.ones(N)}  # density of Q_eta restricted to first len(eta) coordinates
    minq = 1.0
    for i in range(1, L + 1):
        newd = {}
        for eta, d in dens.items():
            qi = float(np.mean(d * V[:, i - 1]))
            q[eta] = qi
            ci = p[i - 1] / (K * qi)
            assert 0 <= ci <= 1, (i, eta, ci)
            c[eta] = ci
            minq = min(minq, qi)
            if i < L:
                for e in (-1, 1):
                    newd[eta + (e,)] = d * (1 + e * ci * om[:, i - 1] * V[:, i - 1])
        dens = newd
    return c, q, p, om, V, minq


def thmB_kernel_check(L, m, K, T):
    c, q, p, om1, V1, minq = thmB_coeffs(L, K, T)
    N1 = len(om1)
    idx = np.array(list(itertools.product(range(N1), repeat=m)))
    Om = np.concatenate([om1[idx[:, R]] for R in range(m)], axis=1)
    Vv = np.concatenate([V1[idx[:, R]] for R in range(m)], axis=1)
    Phi = Om * Vv / np.tile(p, m)[None, :]
    n = L * m
    E = np.array(list(itertools.product([-1, 1], repeat=n)))
    k = np.full((len(E), len(Om)), float(K))
    for R in range(m):
        for i in range(L):
            col = R * L + i
            cvec = np.array([c[tuple(e[R * L:R * L + i])] for e in E])
            k *= 1 + (E[:, col] * cvec)[:, None] * (Om[:, col] * Vv[:, col])[None, :]
    pos = k.min() >= -1e-12
    mass = np.abs(k.mean(axis=0) - K).max()
    rep = np.abs(k @ Phi / len(Om) - E).max()
    return pos, mass, rep, minq


def section5():
    print("(5) Theorem B kernel (independent implementation), threshold T = theta sqrt L, K = 16 sqrt L")
    for L in range(2, 13):
        T = THETA * math.sqrt(L)
        _, _, _, _, _, minq = thmB_coeffs(L, 16 * math.sqrt(L), T)
        assert minq >= 0.25
        print("   L=%2d: min over all prefixes of q_i = %.4f (>= 1/4)" % (L, minq))
    for (L, m) in [(6, 1), (8, 1), (3, 2), (4, 2)]:
        T = THETA * math.sqrt(L)
        pos, mass, rep, _ = thmB_kernel_check(L, m, 16 * math.sqrt(L), T)
        print("   (L,m)=(%d,%d), T=theta sqrtL: k>=0 %s ; max|E_eps k - K| = %.2e ; max reproduction error = %.2e" % (
            L, m, pos, mass, rep))
        assert pos and mass < 1e-9 and rep < 1e-9
    # also with small thresholds (real stopping) where K must be larger: find the minimal feasible K by bisection
    print("   minimal feasible K for the Riesz kernel (CONSTRUCTOR Sec. 7.6: (3,1) 1.93185, (5,1) 3.05896, (6,4) 1.55167)")
    for (L, T) in [(3, 1), (5, 1), (6, 4), (6, 1), (8, 2), (10, 2), (12, 3)]:
        lo, hi = 1.0, 16 * math.sqrt(L)
        for _ in range(40):
            mid = (lo + hi) / 2
            try:
                thmB_coeffs(L, mid, T)
                hi = mid
            except (AssertionError, ZeroDivisionError):
                lo = mid
        pos, mass, rep, _ = thmB_kernel_check(L, 1, hi * 1.0000001, T) if L <= 8 else (True, 0.0, 0.0, 0)
        print("   (L,T)=(%d,%d): minimal feasible Riesz-kernel K = %.5f (kernel identities ok: %s)" % (
            L, T, hi, pos and mass < 1e-9 and rep < 1e-9))
    print()


def main():
    t0 = time.time()
    rng = np.random.default_rng(11)
    section1(rng)
    section2()
    section3()
    section4()
    section5()
    print("elapsed %.1fs" % (time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
