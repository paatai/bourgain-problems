#!/usr/bin/env python3
"""
AUDITOR1, check A4: reverse constants K(Phi) of small systems, written independently of code/constructor.

For a real orthonormal system phi on a finite probability space (Omega, mu) (here uniform atoms):
  K(Phi) = max { Lambda(x) / int max_eps |sum_j phi_j(w) x_j(eps)| dmu(w) : x_j in l_inf(D) },
           Lambda(x) = 2^-n sum_eps sum_j eps_j x_j(eps)                       (TEST-VECTOR LP, "dual")
         = min { max_w E_eps |k(eps,w)| : int k(eps,.) phi_j dmu = eps_j }      (KERNEL LP, "primal")
(Lemma R / Levy criterion).  Both LPs are solved with HiGHS, then turned into CERTIFIED bounds:
  * lower bound: the LP test vectors are rounded to integers/Q and the ratio is evaluated with exact integers,
    p_j = sqrt(p_j^2) enclosed by mpmath intervals;
  * upper bound: the LP kernel is rounded to integers/Q and corrected by k += sum_j r_j(eps) phi_j(w), which
    restores the reproduction identities EXACTLY (orthonormality); the correction costs <= sum_j E|r_j|/p_j.
The real Sidon constant kappa_R is certified the same way (lower: rounded coefficient vector; upper: for each sign
pattern s a rounded measure nu with int phi_j dnu = s_j, corrected the same way).

Also tested:
  * Lemma ST for RANDOM stopping times (not walks): K <= 1/p_L^2;
  * Lemma C for random martingale-difference sequences d_k = omega_k g_k(omega_<k): K <= M/sigma^2;
  * Theorem A test-vector ratio <= K (consistency).
Tag: NUMERICAL (LP) turned into certified enclosures, except where the output says "float".
"""
import itertools
import sys
import time
from fractions import Fraction as Fr

import numpy as np
from mpmath import iv
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, csr_matrix, hstack, vstack

iv.dps = 30
Q = 10 ** 9


def walk_block(L, Tint, m):
    om = np.array(list(itertools.product([-1, 1], repeat=L)), dtype=np.int64)
    S = np.zeros(len(om), dtype=np.int64)
    F1 = np.zeros((len(om), L), dtype=np.int64)
    for k in range(L):
        v = (np.abs(S) <= Tint).astype(np.int64)
        F1[:, k] = om[:, k] * v
        S += F1[:, k]
    if m == 1:
        F, SL = F1, S[:, None]
    else:
        idx = np.array(list(itertools.product(range(len(om)), repeat=m)))
        F = np.concatenate([F1[idx[:, R]] for R in range(m)], axis=1)
        SL = np.stack([S[idx[:, R]] for R in range(m)], axis=1)
    return F, SL


def p2_exact(F):
    N = F.shape[0]
    return [Fr(int((F[:, j] ** 2).sum()), N) for j in range(F.shape[1])]


def iv_sqrt_frac(q):
    return iv.sqrt(iv.mpf(q.numerator) / iv.mpf(q.denominator))


def lp_test_vectors(Phi):
    """max Lambda(x) s.t. sum_w mu(w) s(w) <= 1, |sum_j phi_j(w) x_j(eps)| <= s(w).  Returns (value, x[eps, j])."""
    A, n = Phi.shape
    E = np.array(list(itertools.product([-1.0, 1.0], repeat=n)))
    NE = len(E)
    nx = NE * n
    # variable order: x(e, j) at e*n + j, then s(w) at nx + w
    rows, cols, vals = [], [], []
    r = 0
    for e in range(NE):
        for w in range(A):
            for sgn in (1.0, -1.0):
                for j in range(n):
                    if Phi[w, j] != 0:
                        rows.append(r); cols.append(e * n + j); vals.append(sgn * Phi[w, j])
                rows.append(r); cols.append(nx + w); vals.append(-1.0)
                r += 1
    rows.extend([r] * A); cols.extend(range(nx, nx + A)); vals.extend([1.0 / A] * A)
    r += 1
    Aub = coo_matrix((vals, (rows, cols)), shape=(r, nx + A)).tocsr()
    bub = np.zeros(r); bub[-1] = 1.0
    c = np.zeros(nx + A)
    c[:nx] = -(E / NE).reshape(-1)
    bounds = [(None, None)] * nx + [(0, None)] * A
    res = linprog(c, A_ub=Aub, b_ub=bub, bounds=bounds, method="highs")
    assert res.status == 0, res.message
    return -res.fun, res.x[:nx].reshape(NE, n), E


def lp_kernel(Phi, positive=False):
    A, n = Phi.shape
    E = np.array(list(itertools.product([-1.0, 1.0], repeat=n)))
    NE = len(E)
    nk = NE * A  # k(e, w) at e*A + w
    rows, cols, vals = [], [], []
    for e in range(NE):
        for j in range(n):
            nz = np.nonzero(Phi[:, j])[0]
            rows.extend([e * n + j] * len(nz)); cols.extend((e * A + nz).tolist()); vals.extend((Phi[nz, j] / A).tolist())
    Aeq1 = coo_matrix((vals, (rows, cols)), shape=(NE * n, nk)).tocsr()
    beq = E.reshape(-1)
    ri = np.repeat(np.arange(A), NE)
    ci = (np.arange(NE)[None, :] * A + np.arange(A)[:, None]).reshape(-1)
    Ain1 = coo_matrix((np.full(A * NE, 1.0 / NE), (ri, ci)), shape=(A, nk)).tocsr()
    tcol = csr_matrix(-np.ones((A, 1)))
    if positive:
        Aeq = hstack([Aeq1, csr_matrix((NE * n, 1))]).tocsr()
        Aub = hstack([Ain1, tcol]).tocsr()
        c = np.zeros(nk + 1); c[-1] = 1
        res = linprog(c, A_ub=Aub, b_ub=np.zeros(A), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * (nk + 1), method="highs")
        assert res.status == 0
        return res.fun, res.x[:nk].reshape(NE, A), E
    Aeq = hstack([Aeq1, -Aeq1, csr_matrix((NE * n, 1))]).tocsr()
    Aub = hstack([Ain1, Ain1, tcol]).tocsr()
    c = np.zeros(2 * nk + 1); c[-1] = 1
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(A), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * (2 * nk + 1), method="highs")
    assert res.status == 0, res.message
    k = res.x[:nk] - res.x[nk:2 * nk]
    return res.fun, k.reshape(NE, A), E


def certify_lower(F, p_iv, xopt, E):
    """K >= Lambda(x)/int max|...| with x_j(e) = p_j y_j(e), y = Y/Q integer-rounded."""
    A, n = F.shape
    pf = np.array([float(pi.mid) for pi in p_iv])
    Y = np.rint(xopt / pf[None, :] * Q).astype(np.int64)  # (NE, n)
    vals = F @ Y.T  # (A, NE) integers = Q * sum_j f_j(w) y_j(e)
    den = int(np.abs(vals).max(axis=1).sum())  # = Q * A * int max|.| dmu
    Cj = (E.astype(np.int64) * Y).sum(axis=0)  # sum_e e_j Y_j(e)
    NE = len(E)
    lam = sum(p_iv[j] * int(Cj[j]) for j in range(n)) / (NE * Q)
    return lam / (iv.mpf(den) / (Q * A))


def certify_upper(F, p_iv, kopt, E):
    """K <= max_w E|k~| + sum_j E_eps|r_j(eps)| / p_j with exact correction."""
    A, n = F.shape
    NE = len(E)
    K = np.rint(kopt * Q).astype(np.int64)  # (NE, A)
    mass = np.abs(K).sum(axis=0)  # per w: Q * NE * E|k~|
    base = iv.mpf(int(mass.max())) / (Q * NE)
    G = K @ F  # (NE, n): Q * sum_w k~ f_j
    corr = iv.mpf(0)
    for j in range(n):
        acc = iv.mpf(0)
        for e in range(NE):
            r = int(E[e, j]) - iv.mpf(int(G[e, j])) / (p_iv[j] * A * Q)
            acc += abs(r)
        corr += acc / NE / p_iv[j]
    return base + corr


def kappa_bounds(F, p_iv):
    A, n = F.shape
    pf = np.array([float(pi.mid) for pi in p_iv])
    Phi = F / pf[None, :]
    best_lo, best_hi = iv.mpf(0), iv.mpf(0)
    for s in itertools.product([1.0, -1.0], repeat=n - 1):
        s = np.array((1.0,) + s)
        # primal: max <s,a> s.t. |Phi a| <= 1   ->  certified lower bound via a_j = p_j b_j
        res = linprog(-s, A_ub=np.vstack([Phi, -Phi]), b_ub=np.ones(2 * A), bounds=[(None, None)] * n, method="highs")
        a = res.x
        B = np.rint(a / pf * Q).astype(np.int64)
        sup = int(np.abs(F @ B).max())
        l1 = sum(p_iv[j] * abs(int(B[j])) for j in range(n))
        lo = l1 / iv.mpf(sup)
        if lo.a > best_lo.a:
            best_lo = lo
        # dual: min ||nu||_1 s.t. sum_w nu(w) phi_j(w) = s_j
        Aeq = np.hstack([Phi.T, -Phi.T])
        res2 = linprog(np.ones(2 * A), A_eq=Aeq, b_eq=s, bounds=[(0, None)] * (2 * A), method="highs")
        nu = res2.x[:A] - res2.x[A:]
        N = np.rint(nu * Q).astype(np.int64)
        Gs = F.T @ N  # Q * sum_w nu f_j
        hi = iv.mpf(int(np.abs(N).sum())) / Q
        for j in range(n):
            r = s[j] - iv.mpf(int(Gs[j])) / (Q * p_iv[j])
            hi += abs(r) / p_iv[j]
        if hi.b > best_hi.b:
            best_hi = hi
    return best_lo, best_hi


def analyse(name, F, SL=None, L=None, m=None, kappa=True, positive=False, extra=None):
    t0 = time.time()
    p2 = p2_exact(F)
    p_iv = [iv_sqrt_frac(q) for q in p2]
    pf = np.array([float(pi.mid) for pi in p_iv])
    Phi = F / pf[None, :]
    G = Phi.T @ Phi / Phi.shape[0]
    assert np.allclose(G, np.eye(F.shape[1]))
    vd, xopt, E = lp_test_vectors(Phi)
    vp, kopt, _ = lp_kernel(Phi)
    lo = certify_lower(F, p_iv, xopt, E)
    hi = certify_upper(F, p_iv, kopt, E)
    line = "%-22s n=%2d  dual LP %.6f  primal LP %.6f  certified K in [%.6f, %.6f]" % (
        name, F.shape[1], vd, vp, float(lo.a), float(hi.b))
    out = {"K_lo": lo, "K_hi": hi}
    if positive:
        vpos, _, _ = lp_kernel(Phi, positive=True)
        line += "  K_+ (float) %.6f" % vpos
        out["K_plus"] = vpos
    if kappa:
        klo, khi = kappa_bounds(F, p_iv)
        line += "  kappa_R in [%.6f, %.6f]" % (float(klo.a), float(khi.b))
        out["kap_lo"], out["kap_hi"] = klo, khi
    if SL is not None:
        # Theorem A test vectors x_{R,k} = p_k e_R  (needs L, m)
        n = F.shape[1]
        En = np.array(list(itertools.product([-1.0, 1.0], repeat=n)))
        pk = pf[:L]
        rad = np.mean(np.max(np.abs(np.stack([En[:, R * L:(R + 1) * L] @ pk for R in range(m)], axis=1)), axis=1))
        phi = np.mean(np.max(np.abs(SL), axis=1))
        line += "  ThmA-test %.4f" % (rad / phi)
        assert rad / phi <= float(hi.b) + 1e-9
    if extra is not None:
        line += "  " + extra
    print(line + "  (%.0fs)" % (time.time() - t0), flush=True)
    return out


def random_stopping_block(L, rng, pstop=0.3):
    om = np.array(list(itertools.product([-1, 1], repeat=L)), dtype=np.int64)
    alive = np.ones(len(om), dtype=bool)
    F = np.zeros((len(om), L), dtype=np.int64)
    stop_rule = {}
    for k in range(L):
        F[:, k] = om[:, k] * alive
        # decide stopping at time k+1 (after observing omega_1..omega_{k+1}) by a random rule on prefixes
        if k < L - 1:
            for i in range(len(om)):
                key = tuple(om[i, :k + 1])
                if key not in stop_rule:
                    stop_rule[key] = rng.random() < pstop
                if stop_rule[key]:
                    alive[i] = False
    return F


def random_mds_block(L, rng, lo=0.5, hi=2.0):
    """d_k = omega_k g_k(omega_<k) on the uniform cube; returns (D, M, sigma2) with E d_k^2 = 1 (floats)."""
    om = np.array(list(itertools.product([-1, 1], repeat=L)), dtype=float)
    D = np.zeros((len(om), L))
    M, s2 = 0.0, 1e9
    for k in range(L):
        g = {}
        gv = np.zeros(len(om))
        for i in range(len(om)):
            key = tuple(om[i, :k])
            if key not in g:
                g[key] = rng.uniform(lo, hi)
            gv[i] = g[key]
        nrm = np.sqrt(np.mean(gv ** 2))
        gv /= nrm
        D[:, k] = om[:, k] * gv
        M = max(M, gv.max())
        s2 = min(s2, (gv ** 2).min())
    return D, M, s2


def lp_K_float(Phi):
    v, _, _ = lp_test_vectors(Phi)
    return v


def main():
    rng = np.random.default_rng(7)
    print("== Stopped-walk toys (CONSTRUCTOR Sec. 7.6 values: (3,1,1) 1.70711; (5,1,1) 2.41421; (6,4,1) 1.06455;"
          " (7,2,1) 1.43647; (8,3,1) 1.21600; (3,1,2) 1.70711; (4,1,2) 1.70711)")
    res = {}
    for (L, T, m) in [(3, 1, 1), (4, 1, 1), (5, 1, 1), (6, 1, 1), (6, 4, 1), (7, 2, 1), (8, 3, 1), (3, 1, 2)]:
        F, SL = walk_block(L, T, m)
        p2 = p2_exact(F)
        st = 1 / (p2[L - 1] ** m)
        r = analyse("walk (L,T,m)=(%d,%d,%d)" % (L, T, m), F, SL, L, m, kappa=(m == 1), positive=(L <= 6 and m == 1),
                    extra="1/p_L^{2m}=%.4f" % float(st))
        assert float(r["K_hi"].b) <= float(st) + 1e-9, "Lemma ST violated?"
        res[(L, T, m)] = r
    # Specific CONSTRUCTOR statements
    r = res[(8, 3, 1)]
    print("   (8,3): certified K < kappa_R : %s" % (r["K_hi"].b < r["kap_lo"].a))
    r = res[(5, 1, 1)]
    print("   (5,1): certified K > kappa_R : %s" % (r["K_lo"].a > r["kap_hi"].b))
    r = res[(6, 4, 1)]
    print("   (6,4): certified K < kappa_R : %s ;  K_+ (float) = %.5f vs kappa_R >= %.5f" % (
        r["K_hi"].b < r["kap_lo"].a, r["K_plus"], float(r["kap_lo"].a)))
    print()
    print("== Lemma ST for random stopping times (claim K <= 1/p_L^2)")
    for trial in range(6):
        L = 5 if trial < 4 else 6
        F = random_stopping_block(L, rng, pstop=0.25 + 0.1 * (trial % 3))
        p2 = p2_exact(F)
        if p2[-1] == 0:
            continue
        r = analyse("random tau L=%d #%d" % (L, trial), F, kappa=False, extra="1/p_L^2=%.4f" % float(1 / p2[-1]))
        assert float(r["K_hi"].b) <= float(1 / p2[-1]) + 1e-9
    print()
    print("== Lemma C for random MDS d_k = omega_k g_k(omega_<k) (claim K <= M/sigma^2)  [float LP]")
    for trial in range(6):
        L = 4 if trial < 3 else 5
        D, M, s2 = random_mds_block(L, rng)
        assert np.allclose(D.T @ D / D.shape[0], np.eye(L))
        K = lp_K_float(D)
        print("   L=%d #%d: K = %.5f  <=  M/sigma^2 = %.5f : %s" % (L, trial, K, M / s2, K <= M / s2 + 1e-7))
        assert K <= M / s2 + 1e-7
    return 0


if __name__ == "__main__":
    sys.exit(main())
