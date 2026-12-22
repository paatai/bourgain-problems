"""Audit 5B, item F: the boundary terms of Lemma 8 for one stage, d = 1, Lam = [-R,R], one excited site j.

F solves the homological equation for a right side Y that saturates the weights w_m (exponent am).  Then the four parts of the norm
|{Gam,F}|_{w}, Gam = 2 eps Re sum conj(z_x) z_x' over the two boundary bonds, are computed for w = 1, w = exp(a dist) with
a = am - 2^{-m-2} (text), and, as a control, for a = am (no decrease of the exponent: the bound must fail then).
Everything is linear/quadratic in z, with one Fourier mode k, so the majorant norm is an explicit finite sum.
"""
import sys
import time

import mpmath as mp
import numpy as np

mp.mp.dps = 50                       # the weights reach e^{40}: double precision is not enough
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)


def diag(A):
    E, U = mp.eigsy(mp.matrix(A.tolist()))
    return np.array([E[i] for i in range(len(E))]), np.array(U.tolist())


def run(R, am, amp, eps=1e-3, r=1e-3):
    j = R // 5
    pts = np.array([x for x in range(-R, R + 1) if x != j])
    n = len(pts)
    dist = np.abs(pts - j)
    V = rng.uniform(-1, 1, 2 * R + 1)
    ex = np.vectorize(lambda t: mp.exp(mp.mpf(float(t))), otypes=[object])
    mpf = np.vectorize(lambda t: mp.mpf(float(t)), otypes=[object])
    H0 = mpf(np.diag(V[pts + R]) + eps * (np.abs(pts[:, None] - pts[None, :]) == 1))
    wm = ex(am * dist)
    W2 = np.outer(wm, wm)
    sg = rng.choice([-1, 1], (n, n))
    M = mpf(eps ** 1.5 * (np.triu(sg) + np.triu(sg, 1).T)) / W2
    kom = mp.mpf(rng.uniform(-3, 3))
    k = 3
    Yv = mpf(r * rng.choice([-1, 1], n)) / wm
    Ym = mpf(rng.choice([-1, 1], (n, n))) / W2
    A = H0 + M
    mu, U = diag(A)
    g = U.dot(U.T.dot(Yv) / (mu - kom))
    B = U.dot(U.T.dot(Ym).dot(U) / (np.subtract.outer(mu, mu) - kom)).dot(U.T)
    res = -kom * B + A.dot(B) - B.dot(A) - Ym
    assert max(abs(res * W2).ravel()) < 1e-10
    ab = np.vectorize(abs, otypes=[object])
    fr = max((ab(g) * wm / r).max(), (ab(B) * W2).max())
    out = []
    for a in (0.0, amp, am):
        w = ex(a * dist)
        t = [mp.mpf(0)] * 4
        for x, xp in ((-R, -R - 1), (R, R + 1)):
            i = int(np.where(pts == x)[0][0])
            wp = mp.exp(a * abs(xp - j))
            q = eps * (ab(B[i]) + ab(B[:, i]))
            c0 = eps * abs(g[i])
            t[1] += k * (c0 * r / wp + (q * r / wp * r / w).sum()) / r ** 2
            t[2] = max(t[2], (wp / r) * (c0 + (q * r / w).sum()), ((w / r) * q * r / wp).max())
            t[3] = max(t[3], (wp * w * q).max())
        out.append(float(max(t) / fr))
    return out


t0 = time.time()
for am, m in ((.75, 1), (.625, 2)):
    for R in (10, 15, 20, 25):
        amp = am - 2. ** (-m - 2)
        res = np.array([run(R, am, amp) for _ in range(3)])
        D = R - R // 5
        print(f"m={m} R={R}: |{{Gam,F}}|/(eps|F|), max of 3 samples: w=1: {res[:,0].max()/1e-3:.1e}, w=w_(m+1): {res[:,1].max()/1e-3:.1e} "
              f"[e^(-2^(-m-2) D) = {np.exp(-2.**(-m-2)*D):.1e}]; control w=w_m: {res[:,2].max()/1e-3:.1e}", flush=True)
print(f"{time.time()-t0:.0f} s")
