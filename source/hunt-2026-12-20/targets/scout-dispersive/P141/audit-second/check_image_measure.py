"""Second audit of P141: Lemma 3(ii) and the size of the image of a set, 3 modes -1,0,1, H = g|z|^4/2.

K = {c <= y_n <= C, theta arbitrary}, Phi = time-one map of chi (one averaging step).
Two independent estimates of m(Phi(K)), m = prod e^{-y} dy dtheta/2pi:
  A) change of variables, m(Phi(K)) = int_K exp(-(sum y o Phi - sum y)) dm,
  B) hit or miss: a sample z of m is in Phi(K) if and only if Phi^{-1}(z) is in K.
Compared with exp(-kappa) m(K), kappa = max over the sample of sum |y_n o Phi - y_n|.
"""
import itertools
import math

import numpy as np

rng = np.random.default_rng(99)
modes = [-1, 0, 1]
v = np.exp(-np.abs(np.array(modes, float)))
lam = np.array([2.31830988618379, 1.57721566490153, 2.70710678118654])


def terms(g):
    out = {}
    for a, b, c, d in itertools.product(range(3), repeat=4):
        if modes[a] + modes[b] == modes[c] + modes[d]:
            q = [0] * 3
            r = [0] * 3
            for i in (a, b):
                q[i] += 1
                r[i] += 1
            for i in (c, d):
                q[i] += 1
                r[i] -= 1
            k = (tuple(q), tuple(r))
            out[k] = out.get(k, 0) + 0.5 * g * v[a] * v[b] * v[c] * v[d]
    res = []
    for (q, r), c in out.items():
        if any(r):
            res.append((c / np.dot(r, lam), np.array(q), np.array(r)))
    return res


def field(y, th, T):
    dy = np.zeros_like(y)
    dt = np.zeros_like(th)
    for c, q, r in T:
        a = c * np.prod((y / lam) ** (q / 2.0), axis=1)
        ph = th @ r
        s, co = np.sin(ph), np.cos(ph)
        dy -= (a * co)[:, None] * (lam * r)[None, :]
        dt += (a * s)[:, None] * (lam * q / 2.0)[None, :] / y
    return dy, dt


def flow(y, th, T, t, steps=60):
    h = t / steps
    for _ in range(steps):
        a1, b1 = field(y, th, T)
        a2, b2 = field(y + h / 2 * a1, th + h / 2 * b1, T)
        a3, b3 = field(y + h / 2 * a2, th + h / 2 * b2, T)
        a4, b4 = field(y + h * a3, th + h * b3, T)
        y = y + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        th = th + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
    return y, th


if __name__ == "__main__":
    c, C = 0.1, 2.5
    pc = math.exp(-c) - math.exp(-C)
    mK = pc ** 3
    N = 400000
    print("m(K) = %.6f" % mK)
    print("    g     kappa    exp(-kappa)m(K)   A) change of var.    B) hit or miss      statistical error of B")
    for g in (0.3, 0.1, 0.03):
        T = terms(g)
        # A: sample of m restricted to K
        U = rng.uniform(size=(N // 4, 3))
        y = -np.log(math.exp(-c) - U * pc)
        th = rng.uniform(0, 2 * math.pi, size=(N // 4, 3))
        y1, th1 = flow(y, th, T, 1.0)
        kap = np.abs(y1 - y).sum(1).max()
        A = mK * np.exp(-(y1 - y).sum(1)).mean()
        # B: sample of m; go back.  points with a small y_n may leave the region y > 0: they are not in Phi(K)
        z = rng.exponential(size=(N, 3))
        ph = rng.uniform(0, 2 * math.pi, size=(N, 3))
        keep = (z > c / 4).all(1)
        with np.errstate(all="ignore"):
            w, _ = flow(z[keep], ph[keep], T, -1.0)
        inside = ((w >= c) & (w <= C)).all(1)
        B = inside.sum() / N
        print("  %5.2f   %.4f     %.6f          %.6f            %.6f            %.6f"
              % (g, kap, math.exp(-kap) * mK, A, B, math.sqrt(B * (1 - B) / N)))
        print("           min over K of y_n o Phi: %.4f (has to be > c/4 = %.4f for method B)" % (y1.min(), c / 4))
