"""Auditor A, Lemma 1.2: sup of #{h in J: ||h alpha + gamma|| <= Delta} / (a(L) L Delta) by brute force (random p/q, eta, J, Delta; gamma optimised), and Lemma 1.3, Fact 1.1 exactly."""
import random, math
from fractions import Fraction as Fr
import numpy as np
rng = random.Random(5)
def cfv(a):
    x = Fr(0)
    for c in reversed(a): x = 1 / (c + x)
    return x
def convq(a):
    q = [1, a[0]] if a else [1]
    for c in a[1:]: q.append(c * q[-1] + q[-2])
    return q
worst = 0; wf = 9; wl = 0; n = 0
for trial in range(4000):
    k = rng.randint(1, 9); a = [max(1, int(rng.choice([1, 1, 2, 3, 5, 12, 40]) * rng.random() + .5)) for _ in range(k)]; Q = convq(a); q = Q[-1]
    if q < 2 or q > 3000: continue
    x = cfv(a); p = x.numerator
    # Fact 1.1
    for i in range(k):
        if Q[i + 1] > 1: hs = np.arange(1, Q[i + 1]); r = (hs * p) % q; wf = min(wf, (np.minimum(r, q - r) / q).min() * 2 * Q[i + 1])
    M = max(a[k - 1 - j] / (1 + j)**2 for j in range(k)); M = max(M, 1)
    for _ in range(6):
        L = min(8 * q + 1, max(1, int(math.exp(rng.random() * math.log(8 * q + 1))))); i = max(j for j in range(k + 1) if Q[j] <= L); aL = 1 + a[i] if L < q else 1
        if L < q: wl = max(wl, aL / (6 * M * (1 + math.log(q / L))**2))
        s = rng.randint(-4 * q, 4 * q + 1 - L); eta = rng.choice([0, 1 / 64, 1 / 64 * rng.random()]); h = np.arange(s, s + L); pts = np.sort(((h * p % q) / q + h * eta / q**2) % 1.0); D = math.exp(rng.random() * math.log(L)) / L
        D = min(D, .5); e = np.concatenate([pts, pts + 1]); cnt = (np.searchsorted(e, pts + 2 * D + 1e-12, "right") - np.arange(len(pts))).max(); cnt = min(cnt, L); v = cnt / (aL * L * D); n += 1
        if v > worst: worst = v; w = (x, L, D, cnt, aL)
print("%d cases: sup count/(a(L) L Delta) = %.2f at %s;  min over Fact 1.1 of ||hp/q|| 2 q_{i+1} = %.3f (>= 1);  max a(L)/(6 M Lam^2) = %.3f (<= 1)" % (n, worst, w, wf, wl))
