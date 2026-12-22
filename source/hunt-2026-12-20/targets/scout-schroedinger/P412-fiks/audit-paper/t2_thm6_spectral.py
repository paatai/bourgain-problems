"""Theorem 6, inequalities (2.12) mu([u-e,u+e]) <= (C0 e/2)^{1/2}  and  ||Abar_T||^2 <= (4/3) C0^{1/2} T^{-1/2}.
Opposite potentials, dense diagonalisation in the strip |n-m|<=L, n in [-N,N].
[s-,s+] is computed from G_Q in the same strip and also replaced by [-4-2lam, 4+2lam] (Theorem 2(c))."""
import numpy as np, scipy.linalg as sl
from common import strip, GOLD
rng = np.random.default_rng(7)
def case(name, u, N=110, L=5, lam=None, th=.137, V=None, om=GOLD, bound=None):
    H, n1, n2, idx = strip(N, L, lam, om, th, th + .5, u, V=V)
    off = np.nonzero(n1 != n2)[0]
    from scipy.sparse.linalg import eigsh
    GQ = H[off][:, off]
    sp_ = eigsh(GQ, k=1, which='LA', return_eigenvectors=False)[0]; sm = eigsh(GQ, k=1, which='SA', return_eigenvectors=False)[0]
    e, U = sl.eigh(H.toarray())
    out = []
    for (a, b, tag) in ((sm, sp_, 'strip'), (-bound, bound, 'thm2c')):
        dist = max(a - u, u - b); C0 = (abs(u) + max(abs(a), abs(b))) * (1 + 2 * 2 ** .5 / dist)
        w1 = w2 = 0
        for k in range(-30, 31, 6):
            p = U[idx(k, k)] ** 2; d = np.abs(e - u); o = np.argsort(d); cum = np.cumsum(p[o]); dd = d[o]
            m = dd > 1e-6                                   # below: finite-size atom of mass 1/(2N+1)
            w1 = max(w1, (cum[m] / np.sqrt(C0 * dd[m] / 2)).max())
            for T in np.geomspace(1, 1e5, 60):
                x = d * T / 2; Phi2 = np.where(x < 1e-8, 1, (np.sin(x) / np.where(x < 1e-8, 1, x)) ** 2)
                w2 = max(w2, (Phi2 @ p) / (4 / 3 * C0 ** .5 * T ** -.5))
        out.append(f"[{tag}: s-={a:+.3f} s+={b:+.3f} C0={C0:7.2f} max mu/bound={w1:.3f} max ||Abar||^2/bound={w2:.3f}]")
    print(f"{name:30s} u={u:+.2f} ", *out, flush=True)
case("cos lam=2.5", 12., lam=2.5, bound=9)
case("cos lam=2.5", -12., lam=2.5, bound=9)
case("cos lam=2.5 near threshold", 9.2, lam=2.5, bound=9)
case("cos lam=0.3", 5., lam=.3, bound=4.6)
case("cos lam=6", 17., lam=6, bound=16)
R = rng.uniform(-3, 3, 4001)
case("random V in [-3,3]", 14., V=lambda n: R[n + 2000], bound=10)
case("random V in [-3,3]", 10.3, V=lambda n: R[n + 2000], bound=10)
B = np.where(rng.random(4001) < .5, -3., 3.)
case("random V = +-3 (Bernoulli)", 11., V=lambda n: B[n + 2000], bound=10)
case("V=0", 8., V=lambda n: 0. * n, bound=4)
case("V=0", 4.2, V=lambda n: 0. * n, bound=4)
