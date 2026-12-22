#!/usr/bin/env python3
"""Tables for AUDIT.md from the raw outputs in out/.

1. n = 3 (p = 6) and n = 4 (p = 4): exact integers E(k) = ||K_k||_p^p (exact_energy.c, counting; lpnorm.c, exact quadrature),
   rho(k) = ||K_k||_p^2 / ||K_k||_2^2 = E^{2/p} / r_n(k), a lower bound for ||P_k||_{2->p}^2.
2. Averaged kernels (avgkernel.c): Q_M(X) / Q_1(X) against the limit Lambda(M) of Lemma 3.
"""
import glob, os
from sympy import factorint

HERE = os.path.dirname(os.path.abspath(__file__))


def fac(k):
    return "*".join(f"{q}^{j}" if j > 1 else str(q) for q, j in factorint(k).items()) or "1"


def rows(f):
    for line in open(os.path.join(HERE, "out", f)):
        a = line.split()
        if a and a[0].isdigit():
            yield [float(x) for x in a]


for n, p, files in ((4, 4, ("n4_p4_exact.txt", "n4_p4_quadrature.txt")), (3, 6, ("n3_p6_exact.txt", "n3_p6_quadrature.txt"))):
    ex = {int(a[0]): (int(a[1]), int(a[2])) for a in rows(files[0])}
    qu = {int(a[0]): (int(round(a[1])), round(a[2])) for a in rows(files[1])}
    both = sorted(set(ex) & set(qu))
    assert all(ex[k] == qu[k] for k in both)
    print(f"n = {n}, p = {p}: the exact counts and the (exact) quadrature agree for k in {both}")
    qu.update(ex)
    many = [k for k in sorted(qu) if k in (1, 3, 15, 105, 315, 945, 1155, 3465, 10395, 15015, 9, 441, 3969, 11025, 53361) and not (n == 4 and k in (9, 441))]
    for name, ks in (("many small primes", many), ("other k", [k for k in sorted(qu) if k not in many])):
        print(f"  {name}")
        for k in ks:
            r, E = qu[k]
            print(f"    k={k:6d} = {fac(k):14s} r={r:7d}  r/k^{n/2-1:g}={r/k**(n/2-1):8.4f}  E={E:<16d} rho={E**(2/p)/r:.4f}{'  (counted)' if k in ex else ''}")

LAM = {3: {9: 1.2650364, 25: 1.1819721, 225: 1.2650364 * 1.1819721}, 4: {3: 1.2453771, 5: 1.1902297, 15: 1.4822849, 105: 1.4822849 * 1.1526879},
       6: {3: 1.0145444, 5: 1.1009639, 15: 1.1169767}}
print("\nAveraged kernels: Q_M(X)/Q_1(X), limit Lambda(M)")
for n in (3, 4, 6):
    for f in sorted(glob.glob(os.path.join(HERE, "out", f"avgkernel_n{n}_*.txt"))):
        Q1 = None
        for a in rows(os.path.basename(f)):
            X, M, Q = int(a[0]), int(a[1]), a[-1]
            if M == 1:
                Q1 = Q
            else:
                print(f"  n={n}  X={X:5d}  M={M:4d}  Q_1={Q1:.5f}  Q_M={Q:.5f}  Q_M/Q_1={Q/Q1:.5f}   Lambda(M)={LAM[n][M]:.5f}")
