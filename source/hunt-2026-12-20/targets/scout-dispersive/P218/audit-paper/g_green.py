"""Lemma 14 of the paper, Monte Carlo:  E |<delta_x,(A-z)^{-1} delta_y>|^{-t} <= e^{C n log(n+1)},
A = H_Lam with V_y replaced by K_0 = 3 W_1, uniformly in Im z > 0 and in Lam.
t = 0.4, so that the variance is finite.  d = 1 (intervals, |Lam| = n+1 ... 40) and d = 2 (boxes).
Also Lemma 15 for n = 1..4 in d = 1: probability that a normalized eigenfunction has |psi(y)|^2 >= h and |psi(x)|^2 <= theta.
Fixed seed, one core.
"""
import numpy as np

rng = np.random.default_rng(23)


def lap(shape):
    n = int(np.prod(shape))
    idx = np.arange(n).reshape(shape)
    A = np.zeros((n, n))
    for ax in range(len(shape)):
        a = np.take(idx, range(shape[ax] - 1), axis=ax).ravel()
        b = np.take(idx, range(1, shape[ax]), axis=ax).ravel()
        A[a, b] = A[b, a] = 1.0
    return A


t = 0.4
print("(1/n) log E|G(x,y)|^{-t}, t = 0.4; maximum over E in {-1.2,-0.4,0,0.7} and Im z in {1e-1,1e-3,1e-6}")
for eps in (1.0, 0.3):
    for shape, x, ys in (((12,), 0, range(1, 9)), ((40,), 3, range(1, 9)), ((4, 4), 0, (1, 5, 6, 10, 11, 15)), ((5, 5), 12, (13, 18, 19, 24))):
        A0 = eps * lap(shape)
        n = A0.shape[0]
        W1 = 1 + 2 * len(shape) * eps
        S = 4000 if n <= 16 else 1500
        out = []
        for yy in ys:
            y = x + yy if len(shape) == 1 else yy
            cx, cy = np.unravel_index(x, shape), np.unravel_index(y, shape)
            dist = sum(abs(int(p) - int(q)) for p, q in zip(cx, cy))
            V = rng.uniform(-1, 1, (S, n))
            V[:, y] = 3 * W1
            best = 0
            for E in (-1.2, -0.4, 0.0, 0.7):
                for eta in (1e-1, 1e-3, 1e-6):
                    M = A0[None] + (V[:, :, None] - E - 1j * eta) * np.eye(n)[None]
                    rhs = np.zeros((S, n, 1), complex)
                    rhs[:, y, 0] = 1
                    g = np.linalg.solve(M, rhs)[:, x, 0]
                    best = max(best, np.mean(np.abs(g) ** -t))
            out.append((dist, np.log(best) / dist))
        print(f"  eps={eps} Lam={shape} x={x}: " + "  ".join(f"n={a}: {b:.2f}" for a, b in out))

print("Lemma 15, d = 1, Lam = 14 sites, eps = 0.5: P(|psi(y)|^2 >= h, |psi(x)|^2 <= theta), h = 0.2, against C (theta/h)^{0.45}/h")
S = 40000
n = 14
V = rng.uniform(-1, 1, (S, n))
ev, U = np.linalg.eigh(0.5 * lap((n,))[None] + V[:, :, None] * np.eye(n)[None])
P = U ** 2
h = 0.2
for k in (1, 2, 3, 4):
    y, x = 6, 6 + k
    row = []
    for th in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
        pr = np.mean(np.any((P[:, y, :] >= h) & (P[:, x, :] <= th), axis=1))
        row.append((th, pr, pr * h / (th / h) ** 0.45))
    print(f"  distance {k}: " + "  ".join(f"theta={a:.0e}: P={b:.4f} (C>={c:.2f})" for a, b, c in row))
