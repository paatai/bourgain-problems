# Audit of the paper p027 (version sha256 f1f1e1cf...): does the new bound of order n^{1/2}/(1+log n) for w_n
# contradict a known upper bound? Known: Acta 152, Theorem 2.5: an operator T on A extends with norm at most
# C ||T|| log(pi_2(T)/||T||); Corollary 2.6(i): C log(rank) ||T||; Remark 7(1) of the paper: n^{1/2} ||T||.
# Here pi_2(w_n) <= sup{ ||w_n(f)|| : ||f||_2 <= 1, f in A } = max( S_n, n^{1/2} max_{k>=0}|rhohat(k)| ),
# S_n^2 = sum_{k>=0} |rhohat(k)|^2. Exact count: for |eps| = m odd, sigma(eps) = -1 there are C(n,m) C(m,(m-1)/2) words,
# and the largest non-zero digit is +1 in the fraction (m-1)/(2m) of them (then k(eps) > 0).
from math import comb
from itertools import product
import mpmath as mp
mp.mp.dps = 60


def I(p, nu):
    fej = lambda k: max(mp.mpf(0), 1 - mp.mpf(abs(k)) / nu)
    if (p + 1) % 2:
        return mp.mpf(0)
    s = mp.fsum(comb(p, r) * (-1) ** r * (fej(p - 2 * r + nu) - fej(p - 2 * r - nu))
                for r in range(p + 1) if abs(p - 2 * r) <= 2 * nu)
    return s * (-1) ** ((p + 1) // 2) / mp.mpf(2) ** (p + 1)


def nu_of(n):
    nu = 1
    while 4 ** nu < n:
        nu += 1
    return nu


def S2(n):
    nu = nu_of(n)
    return mp.fsum(mp.mpf(comb(n, m) * comb(m, (m - 1) // 2) * (m - 1)) / (2 * m) * mp.mpf(4) ** (1 - m) * I(m, nu) ** 2
                   for m in range(3, n + 1, 2) if m > nu)


for n in range(3, 10):                       # brute force check of the count
    nu = nu_of(n)
    b = mp.fsum((mp.mpf(2) ** (1 - sum(map(abs, e))) * I(sum(map(abs, e)), nu)) ** 2
                for e in product((-1, 0, 1), repeat=n)
                if sum(e) == -1 and sum(x * 4 ** (j + 1) for j, x in enumerate(e)) >= 0)
    assert abs(b - S2(n)) < mp.mpf(10) ** -40, (n, b, S2(n))
print("count formula agrees with brute force for n = 3..9")
print("%6s %4s %14s %16s %14s %16s %18s" % ("n", "nu", "log S_n", "log S_n / n", "2 sqrt(n)", "log rank <=", "lower bound (3.5)"))
for n in (10, 50, 100, 200, 400, 800):
    L = mp.log(S2(n)) / 2
    print("%6d %4d %14s %16s %14s %16s %18s" % (n, nu_of(n), mp.nstr(L, 6), mp.nstr(L / n, 5), mp.nstr(2 * mp.sqrt(n), 5),
          mp.nstr(n * mp.log(3), 5), mp.nstr((mp.sqrt(n) / (2 * nu_of(n)) - 4) / 3, 5)))
print("log(3/2)/2 =", mp.nstr(mp.log(1.5) / 2, 6))
