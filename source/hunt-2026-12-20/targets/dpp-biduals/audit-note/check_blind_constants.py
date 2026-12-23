# Constants of the two reconstructions (own script).
from fractions import Fraction as F
from math import exp, log
ok = True

# 1. BLIND-NOTE.md (second proof), Sections 5.5, 5.6, (H1)
def r(n, L): return 1 + (2 ** (n + 2) * L + 2) * 2 ** (n / 2)
for eps in (0.99, 0.5, 0.1, 0.01, 1e-4):
    L = 2.5 * log(208 / eps); e1 = eps / 222
    n0 = 8
    while sum(r(n, L) * exp(-2 ** (n / 2)) for n in range(n0 + 1, 40)) > e1 / 2: n0 += 1
    eta0 = min(1 / 112, (e1 / 2) / (8 + 2 ** (n0 + 4) * L))
    tail = sum(2 ** (-n / 2) for n in range(n0 + 1, 400))
    total = eta0 / 4 + 1 / 4 + 4 * eta0 + (2 * eta0 + 1) * tail
    good = 26 * exp(-8 * L / 17) <= eps / 8 * (1 + 1e-12) and abs(eps / 2 + 111 * e1 - eps) < 1e-12 and total < 1 and tail <= 2.5 * 2 ** (-n0 / 2) and L >= 1
    ok &= good
    print("eps = %-6g L = %.2f, n_0 = %d, eta_0 = %.3g, bound for Z on the last window %.3f < 1: %s" % (eps, L, n0, eta0, total, good))
ok &= F(4, 112) + F(3, 16) < F(1, 4)                                  # worst case n_0 = 8, eta = 1/112
ok &= all(exp(k / 1000) - 1 <= 2 * k / 1000 for k in range(1001))
ok &= 1 - F(1, 8) - F(3, 24) == F(3, 4) and 1 + 1 + F(3, 24) == F(17, 8) and 3 + 26 * 2 == 55 and F(8, 17) >= F(2, 5)

# 2. BLIND-BETTING.md (first reconstruction), Sections 3.1-3.6 and 4, exact fractions
for C0 in (F(1), F(3, 2), F(7), F(1000)):
    for eta in (F(1), F(1, 3), F(1, 1000)):
        C = 10 * C0; B0 = 9 * C0; B = 12 * C0; xi = eta / 16; th = xi / (2 * B); kap = eta / (4 * C + 6)
        s1 = s2 = s3 = F(0)
        for l in range(1, 60):
            d = F(1, 2 ** l); q = F(1, 4 ** l) * kap * th; e = q * q; c = 1 / q
            a = e / (th * d) + 2 * B / (c * d)
            ok &= a == F(1, 8 ** l) * kap ** 2 * th + F(1, 2 ** l) * kap * xi and a <= F(1, 2 ** l) * kap
            s1 += 2 * c * e / (th * d); s2 += a; s3 += e
        ok &= s1 <= 2 * kap <= xi and s2 <= kap and s3 <= kap and kap <= F(1, 46)
        ok &= 8 * xi <= F(1, 2) and F(9, 2) + C0 * (4 + xi) <= B0 and B0 + 4 * xi <= C and B0 + xi <= B and B - xi >= B0
        ok &= 3 * C0 - 2 * xi >= 2 + 4 * xi and 4 * xi + (C + 2) * kap <= F(3, 4) * eta
ok &= all((l - 1) * F(1, 4 ** l) + F(1, 12) < F(1, 4) for l in range(1, 50))
print("first reconstruction: all inequalities between the constants hold")
print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
