#!/usr/bin/env python3
"""n = 6, p = 3: does || K_k ||_3 see the primes dividing k in the way the proof says?

Data: ||K_k||_3^3 for all k <= 420 (lpnorm.c, G = 84, theta = 0 and 1) and for a few larger k (G = 138).
  shape(k) = ||K_k||_3^3 k^3 / r_6(k)^3     (first factor of the mechanism: mass near the rational points)
  rho(k)   = ||K_k||_3^2 / ||K_k||_2^2       (a lower bound for ||P_k||_{2->3}^2)

Model for odd squarefree k: shape(k) = c(k mod 8) * prod_{s | k} T_s as k -> infinity, T_s = A(k)/A(1), where for M = s^2
  A(k) = sum_{l mod M} |S_M(l;k)/S_M(0;k)|^3,   S_M(l;k) = sum_{b mod M, |b|^2 = k mod M} e(l.b/M).
Completing squares as in (4.1) of the claim gives Kloosterman sums:
  l = s l' (l' mod s):  S_s(l';k) = chi s^2 Kl(k, |l'|^2/4; s) for l' != 0  (with the singular point b = 0 mod s removed if s | k);
  l primitive mod s^2:  S_M(l;k) = s^4 Kl(k, |l|^2/4; s^2).
Since T_s = 1 + 1/s + O(s^{-3/2}), the product over s | k is unbounded.  The regression below fits
  log shape = c_{k mod 8} + b k^{-3/4} + g log(prod_{s | k} T_s);  the model predicts g = 1.
"""
import math, os, sys
import numpy as np
from sympy import factorint, primerange

HERE = os.path.dirname(os.path.abspath(__file__))


def rd(f):
    d = {}
    for line in open(os.path.join(HERE, "out", f)):
        a = line.split()
        if len(a) == 4:
            d[int(a[0])] = (round(float(a[1])), float(a[2]))
    return d


def A(s, k, level2=True):
    """sum over l mod s^2 (or mod s) for k = 1 or k = s."""
    chi = 1 if s % 4 == 1 else -1  # (-1/s)^3
    e = np.exp(2j * np.pi * np.arange(s) / s)
    inv = np.array([0] + [pow(a, -1, s) for a in range(1, s)])
    a = np.arange(1, s)
    q4 = pow(4, -1, s)

    def N(c):  # #{b in F_s^6 : |b|^2 = c}
        return s**5 + chi * s**2 * ((s - 1) if c % s == 0 else -1)

    def kl(k, c):
        return e[(-a * k - inv[a] * q4 * c) % s].sum().real

    sing = 1 if (level2 and k % s == 0) else 0  # b = 0 mod s does not solve |b|^2 = s mod s^2
    D = N(k) - sing
    tot = 1.0
    for c in range(s):
        tot += (N(c) - (c == 0)) * abs((chi * s**2 * kl(k, c) - sing) / D) ** 3
    if level2:
        if k % s == 0:
            for c in range(s):
                tot += (N(0) - 1) * s**5 * abs(kl(k // s, c) / D) ** 3
        else:
            M = s * s
            e2 = np.exp(2j * np.pi * np.arange(M) / M)
            u = np.array([x for x in range(M) if x % s])
            ui = np.array([pow(int(x), -1, M) for x in u])
            q4 = pow(4, -1, M)
            for c in u:
                tot += N(int(c)) * s**5 * abs(e2[(-u * k - ui * (q4 * int(c) % M)) % M].sum().real / (s * D)) ** 3
    return tot


T = {s: float(A(s, s, s < 40) / A(s, 1, s < 40)) for s in primerange(3, 420)}
print("A(1), A(s) for M = s^2 (to compare with out/localfac_n6_p3.txt):",
      {s: (round(float(A(s, 1)), 6), round(float(A(s, s)), 6)) for s in (3, 5, 7, 11)})
print("T_s:", {s: round(T[s], 5) for s in (3, 5, 7, 11, 13, 17, 19, 23, 101, 401)})
print("s (T_s - 1):", {s: round(s * (T[s] - 1), 3) for s in (3, 5, 7, 11, 13, 17, 19, 23, 101, 401)})

d0, d1 = rd("n6_p3_all_G84_theta0.txt"), rd("n6_p3_all_G84_theta1.txt")
ks = sorted(set(d0) & set(d1))
assert all(d0[k][0] == d1[k][0] for k in ks)
print(f"\nk = 1..{max(ks)}: relative difference of the two grids: max over k >= 50: "
      f"{max(abs(d0[k][1] / d1[k][1] - 1) for k in ks if k >= 50):.1e}")
E = {k: (d0[k][0], (d0[k][1] + d1[k][1]) / 2) for k in ks}


def shape(r, e, k):
    return e * k**3 / r**3


def model(k):
    v = 1.0
    for s in factorint(k):
        v *= T[s]
    return v


sel = [k for k in ks if k >= 100 and k % 2 and all(j == 1 for j in factorint(k).values())]
y = np.array([math.log(shape(*E[k], k)) for k in sel])
cl = [1, 3, 5, 7]
X = np.array([[float(k % 8 == c) for c in cl] + [k**-0.75, math.log(model(k))] for k in sel])
co, res, rk, sv = np.linalg.lstsq(X, y, rcond=None)
fit = X @ co
X0 = X[:, :-1]
fit0 = X0 @ np.linalg.lstsq(X0, y, rcond=None)[0]
s2 = ((y - fit) ** 2).sum() / (len(y) - X.shape[1])
se = math.sqrt(s2 * np.linalg.inv(X.T @ X)[-1, -1])
print(f"regression over {len(sel)} odd squarefree k in [100,{max(ks)}]: g = {co[-1]:.3f} +- {se:.3f} (model: 1);"
      f"  residual rms {np.sqrt(((y-fit)**2).mean()):.4f}, without the factor {np.sqrt(((y-fit0)**2).mean()):.4f}")

print("\nlarger k (G = 138, mean of theta = 0, 1 where both exist):")
b0, b1 = rd("n6_p3_G138_theta0.txt"), rd("n6_p3_G138_theta1.txt")
if os.path.exists(os.path.join(HERE, "out", "n6_p3_G138b_theta0.txt")):
    b0.update(rd("n6_p3_G138b_theta0.txt"))
B = {k: (b0[k][0], (b0[k][1] + b1[k][1]) / 2 if k in b1 else b0[k][1]) for k in b0}
print("  relative difference of the two grids:", f"{max(abs(b0[k][1] / b1[k][1] - 1) for k in b1):.1e}")
for k in sorted(B, key=lambda k: (k % 8, len(factorint(k)) == 1, k)):
    r, e = B[k]
    print(f"  k={k:5d} = {'*'.join(f'{q}^{j}' if j > 1 else str(q) for q, j in factorint(k).items()):12s} (k mod 8 = {k%8})  r_6={r:9d}  "
          f"r_6/k^2={r/k**2:8.4f}  shape={shape(r,e,k):.5f}  rho={e**(2/3)/r:.4f}")
for k in sorted(B):
    pr = [q for q in B if q % 8 == k % 8 and len(factorint(q)) == 1 and q in factorint(q)]
    if len(factorint(k)) > 1 and pr:
        ms = np.mean([shape(*B[q], q) for q in pr])
        mr = np.mean([B[q][1] ** (2 / 3) / B[q][0] for q in pr])
        f = factorint(k)
        mod = f"{model(k):.4f}" if all(j == 1 for j in f.values()) else "-"
        print(f"  k={k}: shape / mean over the primes {sorted(pr)} = {shape(*B[k],k)/ms:.4f} (model, k -> infinity: {mod});"
              f"  rho / mean = {B[k][1]**(2/3)/B[k][0]/mr:.4f}")
