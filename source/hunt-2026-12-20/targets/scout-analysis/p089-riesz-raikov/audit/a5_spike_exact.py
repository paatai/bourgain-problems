# Audit of P089, script A5: the one-stage example of Section 4.2 with its exact finite parameters
# (A4(e) uses the limit law b -> infinity).  phi(2^{qD} x) depends only on digit group q of x, so x is simulated
# by independent digit groups; a group is a "hit" with probability p = 2^(-2b).
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
rng = np.random.default_rng(5)


def params(h):
    a = int(np.log2(h)); l = h * h
    b = a + 1
    while 2 ** (2 * (b - a)) < 2 * 2 ** l:
        b += 1
    return a, l, b, 2 ** b, 2.0 ** (-2 * b), 2 ** (2 * (b - a))


# weights: w_s = #{(r,q): r+q = s, 1<=r<=N, 1<=q<=L}/N, checked by brute force on small cases
for N, L in ((1, 4), (2, 4), (3, 16), (8, 16)):
    s = np.add.outer(np.arange(1, N + 1), np.arange(1, L + 1)).ravel()
    w = np.bincount(s, minlength=N + L + 1) / N
    assert np.all(w <= 1) and abs(w.sum() - L) < 1e-9 and np.all(w[N + 1:L + 2] == 1)

# h = 2: every term F(2^m x) computed from the digit groups, all N (not only the ends of blocks)
h = 2; a, l, b, H, p, L = params(h)
T = 20000
mx = np.zeros(T); mn = np.full(T, np.inf); tot = np.zeros(T); cnt = 0; sq = 0.0; end_ok = np.zeros(T, bool)
for i in range(1, l + 1):
    N = 2 ** i
    g = H * (rng.random((T, N + L + 1)) < p) - H * p        # phi on the digit groups of block i
    c = np.cumsum(g, axis=1)
    for r in range(1, N + 1):
        F = (c[:, r + L] - c[:, r]) / np.sqrt(L)             # groups r+1, ..., r+L
        mn = np.minimum(mn, F); sq += (F ** 2).mean()
        tot += F; cnt += 1
        mx = np.maximum(mx, np.abs(tot / cnt))
    end_ok |= tot / cnt >= h / 2 - 1 / h - 1e-12
print("h = %d: L = %d, H = %d, p = %.2e, exponents %d <= 2^(h^2+1) = %d" % (h, L, H, p, cnt, 2 ** (l + 1)))
print("       |F|_2^2 = %.4f (exact 1-p = %.4f), min F = %.4f >= -1/h = %.4f" % (sq / cnt, 1 - p, mn.min(), -1 / h))
print("       P(A_N F >= h/2-1/h at the end of some block) = %.3f (proved: > 0.2)" % end_ok.mean())
print("       |max |A_N F| |_2 = %.3f >= 5^(-1/2)(h/2-1/h) = %.3f" % (np.sqrt((mx ** 2).mean()), (h / 2 - 1 / h) / np.sqrt(5)))

# h = 4: sparse simulation of the hits, averages at the ends of the blocks
h = 4; a, l, b, H, p, L = params(h)
T = 20000
tot = np.zeros(T); cnt = 0; mx = np.zeros(T); ok = np.zeros(T, bool); low = 0.0
for i in range(1, l + 1):
    N = 2 ** i
    k = rng.binomial(N + L - 1, p, size=T)                   # number of hits among the groups s = 2, ..., N+L
    S = np.full(T, -H * p * L)
    for t in np.nonzero(k)[0]:
        s = rng.integers(2, N + L + 1, size=k[t])
        S[t] += H * (np.minimum.reduce([s - 1, np.full(k[t], N), N + L + 1 - s, np.full(k[t], L)]) / N).sum()
    B = S / np.sqrt(L)
    low = min(low, B.min())
    tot += N * B; cnt += N
    ok |= tot / cnt >= h / 2 - 1 / h - 1e-12
    mx = np.maximum(mx, np.abs(tot / cnt))
print("h = %d: L = %d, H = %d, p = %.2e, exponents %d <= 2^(h^2+1) = %d" % (h, L, H, p, cnt, 2 ** (l + 1)))
print("       lowest block mean = %.4f >= -1/h = %.4f" % (low, -1 / h))
print("       P(A_N F >= h/2-1/h at the end of some block) = %.3f (proved: > 0.2)" % ok.mean())
print("       |max |A_N F| |_2 >= %.3f >= 5^(-1/2)(h/2-1/h) = %.3f" % (np.sqrt((mx ** 2).mean()), (h / 2 - 1 / h) / np.sqrt(5)))
