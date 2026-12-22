"""Can Lemma 1 (P185, Theorem D) be uniform in q?  Test of the 'block lemma'. Referee B, floating point, not a proof.

Blocks of N <= q consecutive steps, eta = q^2 eps fixed, s fixed, delta := s sqrt(eta) = (lambda/(2 sin kappa)) sqrt(q).
P = prod_{n<=N}(1+W_n), X = sum W_n, XX = sum_{m<n} W_n W_m.
 R1 = sup_N |X|/delta,  R2 = sup_N |XX|/delta^2,  R3 = sup_N |P-1-X-XX|/delta^3    (sup over N <= q and over random starts)
If R1, R2, R3 stay bounded as q grows, then the proof of Lemma 1 works with blocks of length q as steps
(1/eta blocks per cell, remainder delta^3/eta = s^3 sqrt(eta) per cell)."""
import sys
from math import gcd, pi

import numba as nb
import numpy as np


@nb.njit(cache=True)
def block(q, p, eps, s, vt, x, y, tau):
    """sup over N<=q of the three normalized quantities; phases with exact integers mod 2q for the rational part"""
    d = s * np.sqrt(q * q * eps)
    am = s * np.sqrt(q * eps)                      # lambda/(2 sin kappa)
    P = np.eye(2, dtype=np.complex128); X = np.zeros((2, 2), dtype=np.complex128); XX = np.zeros((2, 2), dtype=np.complex128)
    r1 = r2 = r3 = 0.0
    for n in range(1, q + 1):
        th = y + n * x + ((n * (n - 1) // 2 * p) % q) / q + 0.5 * eps * n * (n - 1)
        v = am * np.cos(2 * pi * th + 1j * tau)
        e = np.exp(-2j * pi * vt * n)
        W = np.empty((2, 2), dtype=np.complex128)
        W[0, 0] = 1j * v; W[0, 1] = 1j * v * e; W[1, 0] = -1j * v / e; W[1, 1] = -1j * v
        XX += W @ X
        X += W
        P += W @ P
        R = P - X - XX
        R[0, 0] -= 1; R[1, 1] -= 1
        a = np.sqrt((np.abs(X) ** 2).sum()) / d
        b = np.sqrt((np.abs(XX) ** 2).sum()) / d ** 2
        c = np.sqrt((np.abs(R) ** 2).sum()) / d ** 3
        r1 = max(r1, a); r2 = max(r2, b); r3 = max(r3, c)
    return r1, r2, r3


@nb.njit(cache=True)
def many(q, p, eps, s, tau, M, seed, lo, hi):
    np.random.seed(seed)
    out = np.empty((M, 3))
    for i in range(M):
        out[i] = np.array(block(q, p, eps, s, lo + (hi - lo) * np.random.random(), np.random.random(), np.random.random(), tau))
    return out


def cf(p, q):
    a = []
    while q:
        a.append(p // q); p, q = q, p % q
    return a


if __name__ == "__main__":
    s = 2.5; eta = float(sys.argv[1]) if len(sys.argv) > 1 else 1e-3
    M = 400
    print(f"s={s} eta={eta} delta={s * np.sqrt(eta):.4f}; kappa/pi uniform in (0.1,0.9), x,y uniform, {M} blocks; maximum (mean) of R1, R2, R3")
    fib = [13, 34, 89, 233, 610, 1597, 4181, 10946]
    for q in fib:
        ps = [("golden", fib[fib.index(q) - 1] if fib.index(q) else 8), ("p=1", 1), ("q/2", (q - 1) // 2 if gcd((q - 1) // 2, q) == 1 else (q - 3) // 2), ("random", 0)]
        rng = np.random.default_rng(q)
        for name, p in ps:
            if name == "golden":            # denominators F_k, numerators F_{k-1}
                a, b = 1, 1
                while b < q: a, b = b, a + b
                p = a
            if name == "random":
                p = int(rng.integers(1, q))
                while gcd(p, q) > 1: p = int(rng.integers(1, q))
            if gcd(p, q) > 1: continue
            o = many(q, p, eta / q ** 2, s, 0.3, M if q < 5000 else 150, 3, 0.1, 0.9)
            mx, me = o.max(0), o.mean(0)
            print(f" q={q:6d} {name:7s} p={p:5d} cf={str(cf(p, q))[:40]:40s} R1 {mx[0]:6.2f} ({me[0]:5.2f})   R2 {mx[1]:6.2f} ({me[1]:5.2f})   R3 {mx[2]:6.2f} ({me[2]:5.2f})", flush=True)
