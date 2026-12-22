"""Audit stress test of Props. 5 and 6 at a "near atom" of the density of states (1D Bernoulli-Anderson model on a circle).

V = HEIGHT * sum_j omega_j 1_[j,j+1), P(omega_j=1) = p large.  A single free site (omega_j=0) in a sea of barriers has the bound state
energy E_*; the eigenvalue of a real configuration differs from E_* by about exp(-2 kappa * distance to the next free site).
So the mass A(eps) = E #[E_*-eps, E_*+eps] / M decays very slowly (a small power of eps): the worst place for Theorem 1 in this model.
Test at E = E_*:
(M) D/M = [E_s N(E_*+eps) - E N((E_*-eps)-)]/M  must be <= C * P(no raised site within distance c log(1/eps));
    printed with  q(eps) = exp(-2 s l), l = log(1/eps)/(2 kappa).
(T) [E N(E_*) - E_s N(E_*+eps)] / (M s sqrt(log 1/eps))  must stay bounded.
(The numerator of (T) plus (M) is, by definition, the mass of [E_*-eps,E_*) printed as "half".)
"""
import numpy as np, time
import mechanism_check as mc
from scipy.linalg import eigvalsh_tridiagonal
rng = np.random.default_rng(7)
PTS = 8
def pot(om, H): return np.repeat(om, PTS, axis=1) * H
def estar(H):
    W = 60; v = np.full((2 * W + 1) * PTS, float(H)); v[W * PTS:(W + 1) * PTS] = 0
    return eigvalsh_tridiagonal(2 * PTS**2 + v, -np.ones(len(v) - 1) * PTS**2, select="i", select_range=(0, 0))[0]
def run(H, p, M, S, ss, epss):
    Es = estar(H); kap = np.sqrt(H - Es)
    dx = 1 / PTS; off = -1 / dx**2; off2 = off**2
    om = rng.random((S, M)) < p; u = rng.random((S, M))
    e = np.array(epss)
    pts = np.concatenate([[Es], Es - e, Es + e])
    NH = mc.count_below(pot(om, H) + 2 / dx**2, off2, off, np.repeat(pts[None], S, 0)) / M
    k = len(e); A = (NH[:, 1 + k:] - NH[:, 1:1 + k]).mean(0); half = (NH[:, :1] - NH[:, 1:1 + k]).mean(0)
    print(f"\nHEIGHT={H}, p={p}, E_*={Es:.6f}, kappa={kap:.2f}, M={M}, samples={S}")
    print("  eps      :", "  ".join(f"{x:8.0e}" for x in e))
    print("  A(eps)   :", "  ".join(f"{x:8.4f}" for x in A), "   (mass of [E*-eps,E*+eps] per unit length)")
    print("  half     :", "  ".join(f"{x:8.4f}" for x in half), "   (mass of [E*-eps,E*))")
    for s in ss:
        om2 = om | (u < s / (1 - p))
        N2 = mc.count_below(pot(om2, H) + 2 / dx**2, off2, off, np.repeat(pts[None], S, 0)) / M
        D = (N2[:, 1 + k:] - NH[:, 1:1 + k]).mean(0)
        T = (NH[:, :1] - N2[:, 1 + k:]).mean(0) / (s * np.sqrt(np.log(1 / e)))
        q = np.exp(-2 * s * np.log(1 / e) / (2 * kap))
        print(f"  s={s:<5}(M) D/M:", "  ".join(f"{x:+8.4f}" for x in D), "   q(eps):", " ".join(f"{x:.2f}" for x in q))
        print(f"         (T)    :", "  ".join(f"{x:+8.3f}" for x in T))
if __name__ == "__main__":
    t = time.time(); mc.selftest()
    eps = [1e-1, 1e-2, 1e-3, 1e-4, 1e-6, 1e-8, 1e-10]
    run(10.0, 0.8, 4000, 60, [0.02, 0.05, 0.1, 0.15], eps)
    run(4.0, 0.8, 4000, 60, [0.02, 0.05, 0.1, 0.15], eps)
    run(30.0, 0.9, 4000, 60, [0.02, 0.05, 0.08], eps)
    run(3.0, 0.5, 4000, 60, [0.05, 0.1, 0.2, 0.25], eps)
    print(f"time {time.time()-t:.0f}s")
