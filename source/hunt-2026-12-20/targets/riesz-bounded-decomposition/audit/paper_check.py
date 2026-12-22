"""Tests of the new arguments in papers/p168-bounded-riesz-decompositions.tex (tests, not proofs). One thread.

1. Constants of Lemmas 16 and 18 (exact or directed arithmetic).
2. Section 3: the packing estimate (3.6) and the bound sum alpha_Q <= 16 int V (Step 5), in exact integers, on random
   multifractal measures on a dyadic tree in the plane.
3. Lemma 13, Step 3: supremum of |G_k| + P_k/4 over all sequences omega (value iteration on a grid).
4. Lemmas 16(d) and 18(b): exact sampling of t under the measure w_n dt. With x_l = frac(8^l t) we have
   x_l = (digit + x_{l+1})/8, and under w_n dt the digit has the probability (1 + delta cos 2 pi x_l)/8, because the sum of
   cos(2 pi (e+x)/8) over e = 0..7 is 0. So the backward chain is exact.
"""
import math
import os
from fractions import Fraction

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

rng = np.random.default_rng(20261222)


def constants():
    print("1. constants")
    print("   2 pi (12/11)(8/7) =", 2 * math.pi * 12 / 11 * 8 / 7, "<= 8")
    print("   e^(2/3) =", math.exp(2 / 3), "<= 2")
    bad = [k for k in range(200) if Fraction(13, 11) ** (k + 1) > Fraction(3, 2) * 8 ** k]
    print("   (13/11)^(k+1) <= (3/2) 8^k fails for k in", bad)
    print("   2 pi 6/7 =", 2 * math.pi * 6 / 7, ">= 5")
    q = math.sqrt(2) * math.exp(-2)
    print("   sum (sqrt2 e^-2)^m =", q / (1 - q), "< 1/4")
    x = np.linspace(-1 / 12, 1 / 12, 200001)
    print("   max of sqrt(1+x) - (1+x/2-x^2/8+x^3/16) =", np.max(np.sqrt(1 + x) - (1 + x / 2 - x ** 2 / 8 + x ** 3 / 16)))
    for d in (1 / 12, 1 / 40, 1e-3):
        L = math.ceil(32 / d ** 2)
        print("   delta = %.4f: (1-delta^2/16)^L e^2 = %.6f (<= 1), L delta^2 = %.4f (<= 33)" % (d, (1 - d * d / 16) ** L * math.exp(2), L * d * d))


def tree_measure(depth, p):
    """Random multiplicative cascade with integer weights; level[i] has shape (2^i, 2^i)."""
    lev = np.array([[1]], dtype=object)
    for _ in range(depth):
        n = lev.shape[0]
        w = rng.choice([0, 1, 2, 4, 8], size=(2 * n, 2 * n), p=p).astype(object)
        lev = np.kron(lev, np.ones((2, 2), dtype=object)) * w
    out = [lev]
    while out[-1].shape[0] > 1:
        a = out[-1]
        out.append(a[0::2, 0::2] + a[1::2, 0::2] + a[0::2, 1::2] + a[1::2, 1::2])
    return out[::-1]


def packing(trials=300, depth=6):
    """d = 2. theta(Q) = mu(Q)/l(Q). Unit: finest side = 1."""
    worst_pack, worst_V, used = Fraction(0), Fraction(0), 0
    N = 2 ** depth
    for _ in range(trials):
        p = rng.dirichlet([1.0, 1.5, 1.0, 0.6, 0.3])
        mu = tree_measure(depth, p)
        if mu[0][0, 0] == 0:
            continue
        side = [N >> i for i in range(depth + 1)]
        # class k: 2^k <= mu/l < 2^(k+1)
        cls = []
        for i in range(depth + 1):
            c = np.full(mu[i].shape, -10 ** 6, dtype=object)
            for idx, m in np.ndenumerate(mu[i]):
                if m > 0:
                    fr = Fraction(int(m), side[i])
                    k = fr.numerator.bit_length() - fr.denominator.bit_length()
                    while Fraction(2) ** k > fr:
                        k -= 1
                    while Fraction(2) ** (k + 1) <= fr:
                        k += 1
                    c[idx] = k
            cls.append(c)
        k0 = cls[0][0, 0]
        # (3.6) with K = the top cube
        for i in range(depth + 1):
            cnt = int(np.sum(cls[i] == k0))
            total = cnt * side[i] ** 2
            worst_pack = max(worst_pack, Fraction(total * 2 ** i, 2 * N * N))
        # Step 5 with random beta_Q (heavy tails), P = top cube
        S = Fraction(0)
        V = np.zeros((N, N))
        for i in range(depth + 1):
            mask = (cls[i] == k0).astype(float)
            beta = 2.0 ** np.round(rng.normal(0, 3, size=mask.shape) + rng.choice([0, i]), 3) * mask
            S += Fraction(float(np.sum(beta)) * side[i] ** 2)
            V = np.maximum(V, np.kron(beta, np.ones((side[i], side[i]))))
        worst_V = max(worst_V, S / Fraction(float(np.sum(V))))
        used += 1
    print("2. packing: %d random measures, depth %d" % (used, depth))
    print("   max of (sum |Q|) / (2 2^-i |K|) = %.4f (claim <= 1)" % float(worst_pack))
    print("   max of (sum alpha_Q) / (int V)  = %.4f (claim <= 16)" % float(worst_V))


def recursion():
    """sup of |G| after a step, over all omega in [0, eta]. State: (|G|, P). Worst case: f_k has the sign of G_k, |f_k| = omega_k."""
    print("3. recursion of Lemma 13: sup(|G_k| + P_k/4)")
    for s in (0.3, 0.5, 1.0, 2.0):
        a = 2 ** (-s / 2)
        eps = (1 - a) / 5
        for eta in (0.05, 0.2):
            Pmax = eta / (2 ** (s / 2) - 1)
            if Pmax > 1:
                continue
            P = np.linspace(0, Pmax * 1.0001, 1201)
            om = np.concatenate([np.geomspace(1e-7, eta, 260), [0.0]])
            g = np.zeros_like(P)  # g(P) = largest |G| reachable with this P (upper envelope, linear interpolation)
            zeta = lambda u: np.clip(2 * u - 1, 0, 1) ** 2 * (3 - 2 * np.clip(2 * u - 1, 0, 1))
            for _ in range(4000):
                new = g.copy()
                for o in om:
                    with np.errstate(divide="ignore", invalid="ignore"):
                        z = np.where(P > 0, zeta(o / (eps * P)), 1.0)
                    G1 = o + (1 - 2 * z * o) * g
                    P1 = a * (P + o)
                    # value at grid points from the graph (P1 increasing in P)
                    v = np.interp(P, P1, G1, left=-1, right=-1)
                    new = np.maximum(new, v)
                if np.max(new - g) < 1e-10:
                    break
                g = new
            print("   s = %.1f, eta = %.2f: sup = %.4f (claim <= 1)" % (s, eta, float(np.max(g + P / 4))))


def riesz(delta=1 / 12, J=4, samples=4000):
    L = math.ceil(32 / delta ** 2)
    n = L * J
    print("4. Riesz product: delta = 1/12, L = %d, J = %d, n = %d, samples = %d (exact sampling under w_n dt)" % (L, J, n, samples))
    x = rng.random(samples)            # x_n
    logs = np.zeros(samples)           # log(w_n / w_l) going down in l
    block = np.zeros((J + 1, samples)) # log(w_n / W_i)
    running_min = np.zeros(samples)    # min over l of log(w_n/w_l) => log(w_n / w^*)
    e = np.arange(8)[:, None]
    table = {}
    for l in range(n, 0, -1):
        # x is x_l at this point for l = n; the factor with index l uses cos(2 pi x_l)
        if l < n:
            c = np.cos(2 * np.pi * (e + x[None, :]) / 8)
            cum = np.cumsum((1 + delta * c) / 8, axis=0)
            dig = (rng.random(samples)[None, :] > cum).sum(axis=0)
            dig = np.minimum(dig, 7)
            x = (dig + x) / 8
        else:
            # x_n has the density 1 + delta cos(2 pi x): rejection
            while True:
                y = rng.random(samples)
                keep = rng.random(samples) * (1 + delta) <= 1 + delta * np.cos(2 * np.pi * y)
                x = np.where(keep, y, np.nan)
                while np.isnan(x).any():
                    m = np.isnan(x)
                    y = rng.random(m.sum())
                    k = rng.random(m.sum()) * (1 + delta) <= 1 + delta * np.cos(2 * np.pi * y)
                    x[np.where(m)[0][k]] = y[k]
                break
        logs = logs + np.log1p(delta * np.cos(2 * np.pi * x))
        running_min = np.minimum(running_min, logs)   # log(w_n / w_{l-1})
        if (l - 1) % L == 0:
            block[(l - 1) // L] = logs
        if (n - l + 1) in (L // 8, L // 2, L, 2 * L, 4 * L):
            table[n - l + 1] = ((logs - running_min).mean(), (logs - running_min).std() / math.sqrt(samples), logs.mean())
    ok = []
    for i in range(1, J + 1):
        good = np.ones(samples, dtype=bool)
        for i1 in range(1, i):
            good &= (block[i1] - block[i]) / math.log(2) >= i - i1   # log2(W_i / W_i1)
        ok.append(good.mean())
    print("   w-mass of E_1..E_%d: %s (claim >= 0.75)" % (J, np.round(ok, 3)))
    # Stopping at the first interval with mean > lam gives |{w# > lam}| <= P_w(w# > lam)/lam, so int w# dt <= 1 + E_w[log w#].
    # With w#/6 <= w^* <= 6 w# this gives int w^* dt <= 6 (1 + log 6 + E_w[log w^*]). The variable log w^* has light tails.
    # (The direct mean of w^*/w_n under w_n dt has a tail 1/x and is not reliable for many factors.)
    print("   E_w[log w^*] and E_w[log w_m] for m factors (law of the last m factors of w_n under w_n dt):")
    for m, (v, se, u) in table.items():
        print("      delta^2 m = %6.2f   E_w log w^* = %7.3f +- %.3f   E_w log w_m = %7.3f   (delta^2 m)/4 = %6.2f"
              % (delta ** 2 * m, v, se, u, delta ** 2 * m / 4))

if __name__ == "__main__":
    constants()
    packing()
    recursion()
    riesz()
