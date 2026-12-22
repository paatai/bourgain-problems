"""Are Theorems 1 and 5 compatible on the Theorem 5 systems?  Checks that do not use Theorem 1.

Written by the auditor.

(a) Direct 3-fold lower bound.  With p_n = a_n + b_n, q_n = a_n - b_n,
      sum a_n f_n^{x3} + b_n g_n^{x3}
        = 2^{-3/2} sum_n [ p_n (uuu + uvv + vuv + vvu) + q_n (vvv + vuu + uvu + uuv) ].
    If x', theta x' in U: take y = 0, those x', x'' = theta x', and x, y', y'' uniform.
      Everything averages out except q_n v_n(0) x'_n x''_n = q_n theta_n.
    If x, x', theta x x' in U: take those, and y, y', y'' uniform.  What is left is p_n theta_n.
    So if for EVERY theta such points exist, the norm is >= 2^{-3/2} max(|p|_1, |q|_1)
      >= 2^{-5/2} (|a|_1 + |b|_1): the system is 3-fold Sidon with constant 4 sqrt2 (real coefficients).
    Existence for every theta in {-1,1}^N is verified exhaustively (exact integer Walsh-Hadamard
    convolutions) for L = 3, 4.  The identity itself is tested exactly on random integer data.
(b) p = |U| / 2^N: exact for L <= 4, sampled for L = 5..12, together with the proved lower bound N/t
    for the 2-fold constant.
(c) {f_n} alone is not uniformly Sidon: a_n = sum_{d in D} w_n(d) with D a set with distinct sums.
"""
import math
import numpy as np


def wht(a):
    a = a.copy()
    h = 1
    n = len(a)
    while h < n:
        a = a.reshape(-1, 2, h)
        a = np.concatenate([a[:, 0] + a[:, 1], a[:, 0] - a[:, 1]], axis=1).reshape(-1)
        h *= 2
    return a


def walsh(L):
    N = 2 ** L - 1
    return np.array([[(-1) ** bin(n & y).count("1") for y in range(N + 1)] for n in range(1, N + 1)], dtype=np.int64)


def U_indicator(L):
    N = 2 ** L - 1
    W = walsh(L)
    t = math.sqrt(2 * N * math.log(4 * N + 4))
    codes = np.arange(2 ** N)
    X = 1 - 2 * ((codes[:, None] >> np.arange(N)) & 1)
    return (np.abs(X @ W).max(axis=1) <= t).astype(np.int64), t


ok = True
for L in (3, 4):
    N = 2 ** L - 1
    ind, t = U_indicator(L)
    size = int(ind.sum())
    F = wht(ind)
    two = wht(F * F) // 2 ** N                      # #{x : x in U, theta x in U}
    # third power needs big integers for L = 4: (2^15)^3 = 2^45 fits in int64, times 2^15 = 2^60 fits
    three = wht(F * F * F) // 2 ** N                # #{(x,x') : x, x', theta x x' in U}
    good = two.min() > 0 and three.min() > 0
    ok &= bool(good) and int(two.sum()) == size ** 2 and int(three.sum()) == size ** 3
    print(f"(a) L={L}: |U|={size}, p={size / 2 ** N:.6f}, min over all {2 ** N} theta: "
          f"#pairs={int(two.min())}, #triples={int(three.min())} -> 3-fold constant <= 4 sqrt2: {bool(good)}")
    # exact test of the two pairings on random integer data
    rng = np.random.default_rng(L)
    W = walsh(L)
    U = np.array([1 - 2 * ((c >> np.arange(N)) & 1) for c in np.nonzero(ind)[0]])
    for trial in range(20):
        a, b = rng.integers(-5, 6, N), rng.integers(-5, 6, N)
        th = np.where(rng.integers(0, 2, N) == 1, 1, -1)
        sf = lambda x, y: x + W[:, y]
        sg = lambda x, y: x - W[:, y]
        cand = [x for x in U if ind[sum(((1 - th * x) // 2)[i] << i for i in range(N))]]
        xp = cand[0]; xpp = th * xp
        # average over x in U and y', y'' in Y (y = 0); by multilinearity use the averages of each factor
        mx = U.sum(axis=0); my = W.sum(axis=1)
        assert not mx.any() and not my.any()
        # E[(u+v)] at (x uniform, y=0) = v(0) = 1;  E over y' of (u'+v') = x'
        val = (a * W[:, 0] * xp * xpp).sum() + (b * (-W[:, 0]) * xp * xpp).sum()
        ok &= val == ((a - b) * th).sum()
        # brute force for the same average (only over a random subset of x is not allowed: use all of U)
        if L == 3 and trial < 5:
            tot = 0
            for x in U:
                s0f, s0g = sf(x, 0), sg(x, 0)
                for y1 in range(N + 1):
                    for y2 in range(N + 1):
                        tot += (a * s0f * sf(xp, y1) * sf(xpp, y2)).sum() + (b * s0g * sg(xp, y1) * sg(xpp, y2)).sum()
            ok &= tot == size * (N + 1) ** 2 * ((a - b) * th).sum()
        if L == 3 and trial < 5:
            x1 = x2 = None
            for x in U:
                for x_ in U:
                    x3 = th * x * x_
                    if ind[sum(((1 - x3) // 2)[i] << i for i in range(N))]:
                        x1, x2 = x, x_
                        break
                if x1 is not None:
                    break
            x3 = th * x1 * x2
            tot = 0
            for y in range(N + 1):
                for y1 in range(N + 1):
                    for y2 in range(N + 1):
                        tot += (a * sf(x1, y) * sf(x2, y1) * sf(x3, y2)).sum() + (b * sg(x1, y) * sg(x2, y1) * sg(x3, y2)).sum()
            ok &= tot == (N + 1) ** 3 * ((a + b) * th).sum()
print("    pairings with p and q verified in integers:", bool(ok))

print("(b)  L      N        t       N/t (2-fold constant >=)   p (sampled)")
rng = np.random.default_rng(0)
for L in range(3, 13):
    N = 2 ** L - 1
    t = math.sqrt(2 * N * math.log(4 * N + 4))
    M = 4000 if L <= 9 else 1000
    X = np.zeros((M, N + 1)); X[:, 1:] = rng.choice([-1.0, 1.0], size=(M, N))
    h = 1
    while h <= N:
        X = X.reshape(M, -1, 2, h)
        X = np.concatenate([X[:, :, 0] + X[:, :, 1], X[:, :, 0] - X[:, :, 1]], axis=2).reshape(M, -1)
        h *= 2
    mx = np.abs(X).max(axis=1)
    p = (mx <= t).mean()
    ok &= p >= 0.5
    print(f"    {L:2d} {N:6d} {t:9.2f} {N / t:10.3f} {'':16s} {p:.4f}   (median of max|S_x| = {np.median(mx):.0f})")
for L in (16, 20, 30, 40):
    N = 2 ** L - 1
    print(f"    {L:2d}  proved lower bound N/t = {math.sqrt(N / (2 * math.log(4 * N + 4))):.1f}   (RS constant <= 4 sqrt2 = 5.657 for every L)")

print("(c) Sidon constant of (f_n) alone, lower bound sqrt2 ((N+1) sqrt(m/3) - m) / (m t + N + 1), best m <= 2^(L/2):")
for L in (10, 20, 30, 40, 60):
    N = 2 ** L - 1
    t = math.sqrt(2 * N * math.log(4 * N + 4))
    f = lambda m: math.sqrt(2) * ((N + 1) * math.sqrt(m / 3) - m) / (m * t + N + 1)
    ms = range(1, int(2 ** (L / 2)) + 1) if L <= 30 else [int(N / t * x) for x in (0.5, 0.8, 1, 1.2, 1.5)]
    m = max(ms, key=f)
    print(f"    L={L}: m={m}, Sidon constant of (f_n) >= {f(m):.2f}")
print("ALL CHECKS PASSED:", bool(ok))
