"""Block estimates at all intermediate scales (route to a version of Lemma 1 that is uniform in q). Referee B, floating point, not a proof.
For subintervals I of length N=2^j<=q:  r1(N)=max |X_I|/(delta (N/q)^{1/2}),  r2(N)=max |XX_I|/(delta^2 N/q),  r3(N)=max |P_I-1-X_I-XX_I|/(delta^3 (N/q)^{3/2}).
If r1, r2 grow at most like a power of log(q/N), the discrete sewing lemma gives |P_I-1-X_I-XX_I| <= C delta^3 (N/q)^{3/p}, 2<p<3."""
import numpy as np, numba as nb
from math import gcd, pi
@nb.njit(cache=True)
def scales(q, p, eps, s, tau, M, seed, J):
    np.random.seed(seed); out = np.zeros((J + 1, 3)); av = np.zeros((J + 1, 3)); cnt = 0
    am = s * np.sqrt(q * eps); d = am * np.sqrt(q)
    for i in range(M):
        x = np.random.random(); y = np.random.random(); vt = 0.1 + 0.8 * np.random.random(); n0 = np.random.randint(0, q); cnt += 1
        P = np.eye(2, dtype=np.complex128); X = np.zeros((2, 2), dtype=np.complex128); XX = np.zeros((2, 2), dtype=np.complex128); j = 0
        for k in range(1, 2 ** J + 1):
            n = n0 + k
            th = y + n * x + ((n * (n - 1) // 2 * p) % q) / q + 0.5 * eps * n * (n - 1)
            v = am * np.cos(2 * pi * th + 1j * tau); e = np.exp(-2j * pi * vt * n)
            W = np.empty((2, 2), dtype=np.complex128)
            W[0, 0] = 1j * v; W[0, 1] = 1j * v * e; W[1, 0] = -1j * v / e; W[1, 1] = -1j * v
            XX += W @ X; X += W; P += W @ P
            if k == 2 ** j:
                R = P - X - XX; R[0, 0] -= 1; R[1, 1] -= 1; t = k / q
                r = np.array([np.sqrt((np.abs(X) ** 2).sum()) / (d * t ** 0.5), np.sqrt((np.abs(XX) ** 2).sum()) / (d * d * t), np.sqrt((np.abs(R) ** 2).sum()) / (d ** 3 * t ** 1.5)])
                out[j] = np.maximum(out[j], r); av[j] += r; j += 1
    return out, av / cnt
eta, s = 1e-3, 2.5
for q, p, name in [(10946, 6765, "golden"), (10946, 3995, "random"), (10946, 1, "p=1"), (46368, 28657, "golden"), (46368, 12343, "random")]:
    assert gcd(p, q) == 1
    J = int(np.log2(q)); o, a = scales(q, p, eta / q ** 2, s, 0.3, 600, 5, J)
    print(f"q={q} p={p} ({name}); j = {list(range(J + 1))}")
    for i, nm in enumerate(("r1", "r2", "r3")):
        print("  ", nm, "max ", " ".join("%5.2f" % t for t in o[:, i])); print("  ", nm, "mean", " ".join("%5.2f" % t for t in a[:, i]), flush=True)
