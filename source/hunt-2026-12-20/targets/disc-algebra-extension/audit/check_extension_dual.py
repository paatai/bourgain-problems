"""Referee check: lower bound for ALL extensions, by convex duality, for small n.

By parts (a), (b) of Step 2, an extension of norm K gives a functional Phi on C(T), Phi(z^k) = m_k, with
    m_k = rhohat(k) (k >= 0),   ||Phi|| <= K,   |m_k| <= K/lam  for all k,      lam = sqrt(m/N).
(The last bound is (2.4) applied to f = z^k.)  For a trigonometric polynomial f put b_k = -fhat(k) for k < 0. Then
    sum_{k>=0} fhat(k) rhohat(k) = Phi(f) + sum_{k<0} b_k m_k,  so
    K >= |sum_{k>=0} fhat(k) rhohat(k)| / ( ||f||_inf + sum_{k<0} |fhat(k)| / lam ).                        (*)
Every f gives a valid lower bound. We maximise over f (SOCP) and then re-evaluate (*) for the f found, with
||f||_inf <= max_grid / cos(pi d / M') on a fine grid of M' points (d = degree), so the printed bound does not rely on the
solver's accuracy (it is floating point, not interval arithmetic).

The norm of the operator on A into X_{m,N} is at most  max( ||rho||_{A^*}, lam max_{k>=0}|rhohat(k)| ),  and
||rho||_{A^*} <= ||rho + h||_1 for every h that A does not see; we minimise over h and evaluate the L^1 norm on a fine grid.
RATIO > 1 means: no extension with the same norm. The claim predicts growth of order n^{1/4} for large n.
"""
import sys
import time
import numpy as np
import cvxpy as cp


def rho_coeffs(n, base, kap):
    g1 = {0: 1.0 + 0j}
    g2 = {0: 1.0 + 0j}
    for j in range(1, n + 1):
        q = base ** j
        a, b = {}, {}
        for k, v in g1.items():
            for s, w in ((0, 1), (q, kap / 2), (-q, kap / 2)):
                a[k + s] = a.get(k + s, 0) + v * w
        for k, v in g2.items():
            for s, w in ((0, 1), (q, -0.5j * kap), (-q, 0.5j * kap)):
                b[k + s] = b.get(k + s, 0) + v * w
        g1, g2 = a, b
    r = {k: g1[k] - 1j * g2[k] for k in g1}
    r[0] -= 1 - 1j
    return {k: v for k, v in r.items() if abs(v) > 1e-14}


def evaluate(freqs, coef, M):
    a = np.zeros(M, dtype=complex)
    np.add.at(a, np.mod(freqs, M), coef)
    return np.fft.ifft(a) * M


def norm_on_A(r, D):
    """upper bound for ||rho||_{A^*}: functional f -> sum rhohat(k) fhat(k) has density sum_k rhohat(k) z^{-k}"""
    M = 4 * D
    x = 2 * np.pi * np.arange(M) / M
    neg = -np.arange(1, D + 1)
    kn = np.array([k for k in r if k >= 0])
    fixed = np.exp(-1j * np.outer(x, kn)) @ np.array([r[k] for k in kn]) if len(kn) else np.zeros(M)
    E = np.exp(-1j * np.outer(x, neg))
    v = cp.Variable(D, complex=True)
    pr = cp.Problem(cp.Minimize(cp.sum(cp.abs(fixed + E @ v)) / M))
    pr.solve(solver=cp.CLARABEL)
    fr = np.concatenate([-kn, -neg]).astype(int)
    co = np.concatenate([np.array([r[k] for k in kn]), v.value])
    return np.abs(evaluate(fr, co, 64 * D)).mean()


def lower_bound(r, D, lam):
    d = D
    M = 12 * d
    x = 2 * np.pi * np.arange(M) / M
    ks = np.arange(-d, d + 1)
    E = np.exp(1j * np.outer(x, ks))
    c = cp.Variable(2 * d + 1, complex=True)
    t = cp.Variable()
    rr = np.array([r.get(int(k), 0) if k >= 0 else 0 for k in ks])
    pr = cp.Problem(cp.Maximize(cp.real(rr @ c)),
                    [cp.abs(E @ c) <= t, t + cp.sum(cp.abs(c[:d])) / lam <= 1])
    pr.solve(solver=cp.CLARABEL)
    cv = c.value
    Mf = 64 * d
    sup = np.abs(evaluate(ks, cv, Mf)).max() / np.cos(np.pi * d / Mf)
    return abs(rr @ cv) / (sup + np.abs(cv[:d]).sum() / lam)


if __name__ == "__main__":
    base = 3
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for n in range(2, nmax + 1):
        D = sum(base ** j for j in range(1, n + 1))
        for kap in (n ** -0.25, 0.8, 1.0):
            t0 = time.time()
            r = rho_coeffs(n, base, kap)
            small = max(abs(v) for k, v in r.items() if k >= 0)
            a = norm_on_A(r, D)
            for name, lam in (("sqrt n", np.sqrt(n)), ("balanced", a / small)):
                K = lower_bound(r, D, lam)
                NA = max(a, lam * small)
                print(f"base {base} n={n} D={D} kappa={kap:.3f} lam={lam:.3f} ({name}): ||rho||_A*<={a:.4f} "
                      f"lam*max|rhohat|={lam*small:.4f}  K_ext>={K:.4f}  RATIO>={K/NA:.4f}  [{time.time()-t0:.0f}s]")
                sys.stdout.flush()
