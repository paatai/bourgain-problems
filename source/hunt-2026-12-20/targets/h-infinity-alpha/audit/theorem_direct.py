"""Direct check of the Theorem of CONSTRUCTOR.md for f_m = n*1_{I_m} (audit of P022).

For given n and delta_1 compute (numerically) the smallest possible value of

   sup :  || sum_m |1 - psi_m| ||_infinity          (condition (iii) of Theorem 3)
   L1  :  int sum_m |1 - psi_m| dm                  (what the proof bounds from below)

over all H^infty functions with |phi_m| + |psi_m| <= 1 and <f_m, phi_m> = delta_1.

Reduction to one pair.  The constraints are convex and invariant under the
rotations by 2 pi k/n and under f -> conj f(conj z).  Averaging over this group
does not increase either quantity, so one may take phi_m(z) = phi(z/zeta_m),
psi_m(z) = psi(z/zeta_m) with real Taylor coefficients.  (phi_m may first be
multiplied by a unimodular constant; only <f_m, phi_m> = delta_1 is used.)

The restriction to polynomials makes the computed values upper bounds for the
true minima; the solver output is made feasible a posteriori on a fine grid.
A computed value below the claimed lower bound would refute the theorem.
"""
import sys
import time
import warnings
import numpy as np
import cvxpy as cp

warnings.filterwarnings("ignore")
C0 = np.pi / 2 + np.log(2)


def claimed(n, d1):
    return d1 * (np.log(n) - np.log(1 + np.pi)) / C0


def solve_pair(n, d1, mode, D, L):
    """L = number of grid points per arc; N = n*L points on the circle."""
    N = n * L
    half = N // 2
    th = 2 * np.pi * np.arange(half + 1) / N
    k = np.arange(D + 1)
    C, S = np.cos(np.outer(th, k)), np.sin(np.outer(th, k))
    fold = lambda j: min(j % N, N - j % N)
    lin = np.concatenate([[1.0], n * np.sin(k[1:] * np.pi / n) / (np.pi * k[1:])])   # n*int_I z^k dm, I centred at 1
    h, f = cp.Variable(D + 1), cp.Variable(D + 1)             # h = 1 - psi, f = phi
    e0 = np.zeros(D + 1)
    e0[0] = 1
    T, p, q = cp.Variable(half + 1), cp.Variable(half + 1), cp.Variable(half + 1)
    one_minus_h_re = 1 - C @ h
    cons = [cp.SOC(T, cp.vstack([C @ h, S @ h]), axis=0),
            cp.SOC(p, cp.vstack([C @ f, S @ f]), axis=0),
            cp.SOC(q, cp.vstack([one_minus_h_re, S @ h]), axis=0),
            p + q <= 1, lin @ f == d1]
    R = np.zeros((L // 2 + 1, half + 1))
    for l in range(L // 2 + 1):
        for m in range(n):
            R[l, fold(l + m * L)] += 1
    if mode == "sup":
        a = cp.Variable()
        prob = cp.Problem(cp.Minimize(a), cons + [R @ T <= a])
    else:
        w = np.full(half + 1, 2.0 / N)
        w[0] = 1.0 / N
        if N % 2 == 0:
            w[-1] = 1.0 / N
        prob = cp.Problem(cp.Minimize(n * w @ T), cons)
    # Clarabel sometimes stalls on these degenerate problems; any solver will do, since
    # its output is only used as a candidate and is checked and repaired below.
    for solver, kw in ((cp.CLARABEL, {}), (cp.ECOS, {"max_iters": 200}),
                       (cp.CLARABEL, {"tol_gap_abs": 1e-6, "tol_gap_rel": 1e-6, "tol_feas": 1e-6}),
                       (cp.SCS, {"eps": 1e-5, "max_iters": 20000})):
        try:
            prob.solve(solver=solver, **kw)
            if h.value is not None and prob.status in ("optimal", "optimal_inaccurate"):
                break
        except cp.error.SolverError:
            continue
    hh, ff = h.value, f.value
    # a posteriori: fine grid, exact feasibility
    r = 8
    tf = 2 * np.pi * np.arange(N * r) / (N * r)
    hv = np.zeros(N * r, complex)
    fv = np.zeros(N * r, complex)
    for idx in np.array_split(np.arange(N * r), 32):
        E = np.exp(1j * np.outer(tf[idx], k))
        hv[idx], fv[idx] = E @ hh, E @ ff
    viol = (np.abs(fv) + np.abs(1 - hv)).max()
    s = max(1.0, viol)                        # divide phi and psi by s
    psi, phi = (1 - hv) / s, fv / s
    got = (lin @ ff) / s                      # achieved <f_m, phi_m>
    tot = np.abs(1 - psi).reshape(n, L * r).sum(axis=0)
    val = tot.max() if mode == "sup" else tot.mean()
    return val, got, viol, prob.status


def main():
    d1s = [0.05, 0.25]
    print("value  = smallest ||sum|1-psi_m||| found (sup norm) or smallest int sum|1-psi_m| (L1), polynomials of degree D")
    print("claim  = delta_1 (log n - log(1+pi))/(pi/2+log 2) for the delta_1 actually achieved after the repair")
    print(f"{'delta_1':>8} {'n':>4} {'D':>4} | {'sup value':>10} {'L1 value':>9} {'claim':>8} | {'sup/delta_1':>11} {'L1/delta_1':>10} {'(2/pi)log n+0.991':>18} | {'viol':>8} {'sec':>5}")
    for d1 in d1s:
        X = []
        for n in [2, 3, 4, 6, 8, 12, 16, 24, 32, 48]:
            t0 = time.time()
            D = max(24, 7 * n)
            L = int(np.ceil(3.2 * D / n / 2) * 2)
            v1, g1, vi1, s1 = solve_pair(n, d1, "sup", D, L)
            v2, g2, vi2, s2 = solve_pair(n, d1, "L1", D, L)
            c = claimed(n, max(g1, g2))
            flag = "ok" if min(v1, v2) >= c else "VIOLATION"
            X.append((np.log(n), v1 / g1, v2 / g2))
            print(f"{d1:>8} {n:>4} {D:>4} | {v1:>10.5f} {v2:>9.5f} {c:>8.4f} | {v1/g1:>11.4f} {v2/g2:>10.4f} {2/np.pi*np.log(n)+0.991:>18.4f} | {max(vi1,vi2)-1:>8.1e} {time.time()-t0:>5.1f}  {flag} [{s1},{s2}]", flush=True)
        X = np.array(X)[3:]
        print(f"   slope against log n (n >= 6): sup/delta_1 {np.polyfit(X[:,0],X[:,1],1)[0]:.3f},  L1/delta_1 {np.polyfit(X[:,0],X[:,2],1)[0]:.3f}")


if __name__ == "__main__":
    main()
