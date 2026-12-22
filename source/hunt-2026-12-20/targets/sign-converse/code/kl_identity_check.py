"""Sanity checks (floating point; NOT used in any proof) of the two identities in the proof of Theorem K
(sec. 7A of CONSTRUCTOR.md), for m = 8 and a few random choices of the rows r_1..r_M:

 (1) Lemma K3: Gamma^perp = {xi in Z^M : H R^T xi = 0 mod 2m} and
         Omega(R) + 1 = sum_{xi in Gamma^perp} prod_f w(xi_f) = E_{y in Y} prod_f P(<r_f, y>/m),
     w(a) = (sin(pi a/16)/(pi a/16))^4, P(t) = sum_a w(a) e^{i pi a t} = 16 B(8t) (B the cubic B-spline
     box*box*box*box, t reduced to [-1, 1)). Left side: direct summation over |xi_f| <= XI (the truncation error is
     at most M W_0^(M-1) * 448.5/XI^3, printed), with Gamma^perp computed from its definition, i.e. by testing
     sum_f xi_f gamma_f = 0 in R/2Z against every element gamma of Gamma (Gamma obtained by enumerating Y); the
     number of xi found is compared with the criterion of Lemma K3(i). Right side: full enumeration of
     Y = H Z^m / 2m Z^m.
 (2) Lemma K2: sum_{gamma in Gamma} Phi_b(gamma) >= |Gamma| phi^(0)^M (1 - Omega(R)) for every b in {0,1}^M, where
     Gamma = {(<r_f, y>/m mod 2)_f : y in Y} and Phi_b(gamma) = prod_f phi(gamma_f - b_f); in the normalization
     128^M Phi_b(gamma) = prod_f P(gamma_f - b_f - 1/2) and 128^M phi^(0)^M = 1.
 (3) Lemma K3 (average over R): E_R Omega(R) = E_{y in Y} Z(y)^M - 1 with Z(y) = sum_a w(a) prod_j cos(pi a y_j/m);
     the left side is estimated by the mean over random R (Monte Carlo), the right side is exact up to truncation.
Usage: python3 kl_identity_check.py
"""
import itertools
import math
import numpy as np

from kl_hadamard_check import sylvester, enumerate_Y

W0 = 32.0 / 3.0


def bspline4(u):
    u = np.abs(u)
    out = np.zeros_like(u, dtype=float)
    a = u <= 1
    b = (u > 1) & (u < 2)
    out[a] = 2.0 / 3.0 - u[a] ** 2 + u[a] ** 3 / 2.0
    out[b] = (2.0 - u[b]) ** 3 / 6.0
    return out


def P(t):
    t = np.mod(np.asarray(t, dtype=float) + 1.0, 2.0) - 1.0
    return 16.0 * bspline4(8.0 * t)


def w(a):
    a = np.asarray(a, dtype=float)
    x = np.pi * a / 16.0
    out = np.ones_like(x)
    nz = a != 0
    out[nz] = (np.sin(x[nz]) / x[nz]) ** 4
    return out


def omega_direct(Y, H, R, m, XI, chunk=200000):
    """Truncated sum over Gamma^perp \\ {0}; Gamma^perp tested against all of Gamma (definition) and against
    the criterion H R^T xi = 0 mod 2m of Lemma K3(i). Returns (sum, #xi by definition, #xi by K3(i))."""
    M = R.shape[0]
    gamma = np.unique((Y @ R.T) % (2 * m), axis=0)
    rng = np.arange(-XI, XI + 1, dtype=np.int64)
    grids = np.meshgrid(*([rng] * M), indexing="ij")
    XIS = np.stack([g.ravel() for g in grids], axis=1)
    XIS = XIS[np.any(XIS != 0, axis=1)]
    HR = H @ R.T
    total, n_def, n_k3 = 0.0, 0, 0
    for s in range(0, len(XIS), chunk):
        X = XIS[s:s + chunk]
        in_def = np.all((gamma @ X.T) % (2 * m) == 0, axis=0)
        in_k3 = np.all((HR @ X.T) % (2 * m) == 0, axis=0)
        n_def += int(in_def.sum())
        n_k3 += int(in_k3.sum())
        if np.any(in_def != in_k3):
            raise AssertionError("Gamma^perp criterion of Lemma K3(i) disagrees with the definition")
        total += float(np.sum(np.prod(w(X[in_def]), axis=1)))
    return total, n_def, n_k3


def omega_formula(Y, R, m):
    vals = (Y @ R.T) % (2 * m)
    return float(np.mean(np.prod(P(vals / m), axis=1))) - 1.0


def poisson_check(Y, R, m, omega):
    M = R.shape[0]
    vals = np.unique((Y @ R.T) % (2 * m), axis=0)
    G = len(vals)
    worst = None
    for b in itertools.product((0, 1), repeat=M):
        s = float(np.sum(np.prod(P(vals / m - np.array(b) - 0.5), axis=1)))
        ratio = s / G
        if worst is None or ratio < worst:
            worst = ratio
    return G, worst, 1.0 - omega


def Zfun(Y, m, amax=200000):
    # c(a, y) = prod_j cos(pi a y_j / m) depends only on a mod 2m, so the a-sum is folded into residues mod 2m.
    a = np.arange(-amax, amax + 1)
    wa = w(a)
    wres = np.array([wa[(a % (2 * m)) == r].sum() for r in range(2 * m)])
    Z = np.zeros(len(Y))
    for r in range(2 * m):
        Z += wres[r] * np.prod(np.cos(np.pi * r * Y / m), axis=1)
    return Z


def main():
    m = 8
    H = sylvester(m)
    Y = enumerate_Y(H, 2 * m)
    print("m = 8, |Y| =", len(Y))
    print("W_0 = sum_a w(a): numeric %.10f, exact 32/3 = %.10f" % (float(np.sum(w(np.arange(-20000, 20001)))), W0))
    print("P(0) = %.10f (should be W_0); min of P on a grid: %.3e" % (float(P(0.0)), float(np.min(P(np.linspace(-1, 1, 10001))))))
    rs = np.random.default_rng(2026)
    print("(1) Omega(R): direct truncated sum over Gamma^perp versus the average over Y; (2) Poisson bound")
    for M, XI in ((1, 400), (2, 120), (3, 60)):
        for trial in range(3):
            R = rs.choice(np.array([-1, 1], dtype=np.int64), size=(M, m))
            od, n_def, n_k3 = omega_direct(Y, H, R, m, XI)
            of = omega_formula(Y, R, m)
            tail = M * W0 ** (M - 1) * 448.5 / XI ** 3
            G, worst, lower = poisson_check(Y, R, m, of)
            print("  M = %d trial %d: direct (|xi_f| <= %d; %d nonzero xi in Gamma^perp by definition, %d by K3(i))"
                  " = %.6f, formula = %.6f, truncation <= %.1e;"
                  " |Gamma| = %d, min_b sum_Gamma 128^M Phi_b/|Gamma| = %.6f >= 1 - Omega = %.6f: %s"
                  % (M, trial, XI, n_def, n_k3, od, of, tail, G, worst, lower,
                     "OK" if worst >= lower - 1e-9 else "FAIL"))
    print("(3) E_R Omega = E_y Z(y)^M - 1")
    Z = Zfun(Y, m)
    print("  Z(y) in [%.6f, %.6f] (should lie in [0, W_0])" % (float(Z.min()), float(Z.max())))
    for M in (1, 2, 3):
        exact = float(np.mean(Z ** M)) - 1.0
        samples = []
        for _ in range(400):
            R = rs.choice(np.array([-1, 1], dtype=np.int64), size=(M, m))
            samples.append(omega_formula(Y, R, m))
        samples = np.array(samples)
        print("  M = %d: E_y Z^M - 1 = %.5f; mean of Omega over 400 random R = %.5f +- %.5f"
              % (M, exact, float(samples.mean()), float(2 * samples.std() / math.sqrt(len(samples)))))


if __name__ == "__main__":
    main()
