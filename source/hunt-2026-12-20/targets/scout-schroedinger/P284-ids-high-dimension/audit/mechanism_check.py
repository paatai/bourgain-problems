"""Audit test of the mechanism of Theorem 1 (CONSTRUCTOR.md, Section 6) in the 1D Bernoulli-Anderson model on a circle.

H = -d^2/dx^2 + sum_j omega_j u(x-j),  u = height * 1_[1/4,3/4],  omega_j in {0,1},  P(omega_j=1) = p = 1/2, on R/MZ,
finite differences with PTS points per unit length.  Changed law: P(omega_j=1) = p + s.
Eigenvalues are only counted: N(E) = number of negative pivots of the LDL^T factorization of H - E (periodic tridiagonal
matrix, last row split off, see count_below), vectorized over samples and energies.  This is exact up to rounding (Sylvester's law of inertia).

(M) monotone coupling (Prop. 5): for each sample, D_mono = N_{H'}(E+eps) - N_H((E-eps)-), H' >= H.  Prop. 5 says that D_mono <= C M (e^{-sL/4}+1/L) in the mean,
    for eps <= eps_L = exp(-C L^{4/3} log L), in particular D_mono <= 0 up to a small error if s >> log L / L.
(T) total variation coupling (Prop. 6):  E N_{H}(E) - E_s N(E+eps) <= C s r^{1/2} M,  r = C log(1/eps).
(X) the sum: E #[E-eps,E] <= (T)-term + (M)-term.
Everything is printed per unit length, as mean over samples (standard error in brackets) of the maximum over / at the given energies.
"""
import numpy as np, sys, time
rng = np.random.default_rng(2026)
PTS = 8; HEIGHT = 4.0; p = 0.5

def count_below(diag, off2, off, E):
    """number of eigenvalues < E of periodic tridiagonal matrices; diag: (S,n), E: (S or 1, k). Returns (S,k).
    Row n is split off: N = #(negative pivots of the chain 1..m), m = n-1, + 1 if the Schur complement of row n is negative.  The Schur complement
    is a_n - E - off^2 (G(1,1) + G(m,m) + 2 G(1,m)), G = (chain - E)^{-1}; G(m,m) from the forward sweep, G(1,1) from a backward sweep,
    G(1,m) from the determinant (log scale), so that nothing overflows."""
    n = diag.shape[1]; m = n - 1; tiny = 1e-14 * off2
    fix = lambda q: np.where(np.abs(q) < tiny, -tiny, q)
    piv = fix(diag[:, 0][:, None] - E); neg = (piv < 0).astype(np.int32); lg = np.log(np.abs(piv / off))
    for i in range(1, m):
        piv = fix(diag[:, i][:, None] - E - off2 / piv); neg += piv < 0; lg += np.log(np.abs(piv / off))
    b = fix(diag[:, m - 1][:, None] - E)
    for i in range(m - 2, -1, -1): b = fix(diag[:, i][:, None] - E - off2 / b)
    g1m = np.where(neg % 2 == 0, 1.0, -1.0) * np.exp(np.minimum(-lg, 600)) / abs(off)
    last = diag[:, n - 1][:, None] - E - off2 * (1 / b + 1 / piv + 2 * g1m)
    return neg + (last < 0)

def potential(om):
    prof = np.array([(PTS // 4) <= q < (3 * PTS // 4) for q in range(PTS)], float) * HEIGHT
    return (om[:, :, None] * prof[None, None, :]).reshape(om.shape[0], -1)

def selftest():
    M = 60; om = (rng.random((3, M)) < p).astype(float); V = potential(om); n = V.shape[1]; dx = 1 / PTS
    E = np.linspace(0.1, 12, 200)[None, :]
    N = count_below(2 / dx**2 + V, 1 / dx**4, -1 / dx**2, np.repeat(E, 3, 0))
    for q in range(3):
        A = np.diag(2 / dx**2 + V[q]); i = np.arange(n); A[i, (i + 1) % n] -= 1 / dx**2; A[i, (i - 1) % n] -= 1 / dx**2
        w = np.linalg.eigvalsh(A)
        assert np.array_equal(N[q], np.searchsorted(w, E[0], side="left")), (N[q], np.searchsorted(w, E[0]))
    print("self-test of the inertia count: passed")

def main(M, S, epss, ss, Es):
    dx = 1 / PTS; off = -1 / dx**2; off2 = off**2
    om = (rng.random((S, M)) < p); u = rng.random((S, M))
    Es = np.array(Es)
    base = potential(om.astype(float)) + 2 / dx**2
    grid = [Es] + [Es - e for e in epss]
    NH = count_below(base, off2, off, np.repeat(np.concatenate(grid)[None], S, 0)).reshape(S, len(grid), len(Es))
    print(f"\nM={M}, samples={S}, energies={list(Es)}, eps={epss}")
    print("mean N(E)/M:", np.round(NH[:, 0].mean(0) / M, 4))
    for q, e in enumerate(epss):
        print(f"  E#[E-{e:.0e},E)/M =", ["%.2e" % x for x in (NH[:, 0] - NH[:, q + 1]).mean(0) / M])
    for s in ss:
        # monotone coupling: a zero is raised with probability s/(1-p)
        om2 = om | (u < s / (1 - p))
        Hs = potential(om2.astype(float)) + 2 / dx**2
        gr2 = np.concatenate([Es + e for e in epss])
        N2 = count_below(Hs, off2, off, np.repeat(gr2[None], S, 0)).reshape(S, len(epss), len(Es))
        for q, e in enumerate(epss):
            Dm = N2[:, q] - NH[:, q + 1]              # should be <= 0 up to the error of Prop. 5
            Tt = NH[:, 0] - N2[:, q]                  # (T): E N(E) - E_s N(E+eps), per sample with the same coupling (same expectation)
            r = np.log(1 / e)
            print(f"  s={s:<6} eps={e:.0e}: (M) mean D/M = {['%+.1e' % x for x in Dm.mean(0)/M]}, P(D>0) = {(Dm>0).mean():.2f};"
                  f"  (T) [E N(E)-E_s N(E+eps)]/(M s r^(1/2)) = {['%+.2f' % x for x in Tt.mean(0)/(M*s*np.sqrt(r))]}")
        sys.stdout.flush()

if __name__ == "__main__":
    t = time.time(); selftest()
    main(M=2000, S=60, epss=[1e-2, 1e-4, 1e-6, 1e-8, 1e-10], ss=[0.02, 0.05, 0.1, 0.2], Es=[0.5, 1.0, 2.0, 4.0, 8.0])
    main(M=200, S=600, epss=[1e-4, 1e-6, 1e-8, 1e-10], ss=[0.05, 0.1, 0.2], Es=[0.5, 1.0, 2.0, 4.0, 8.0])
    print(f"time {time.time()-t:.0f}s")
