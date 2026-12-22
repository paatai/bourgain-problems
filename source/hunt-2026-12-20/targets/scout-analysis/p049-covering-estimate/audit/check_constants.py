"""P049 audit: rigorous check of every numerical constant used in CONSTRUCTOR.md.

Interval arithmetic (mpmath.iv) or exact rationals; no floating point comparison decides anything
except in the last block, which is a numerical evaluation of the constant in Stein-Stromberg, Theorem 3.
"""
from fractions import Fraction as Fr

from mpmath import iv, mp, mpf, gammainc, gamma

iv.dps = 40
mp.dps = 30


def ok(name, cond):
    print(f"{'OK ' if cond else 'BAD'} {name}")
    assert cond, name


e = iv.exp(1)

# Lemma 1 and part (A): (1+3/n)^n < e^3, (1+2/n)^n < e^2
ok("(1+3/n)^n < e^3 for n = 1..5000 (all n: log(1+x) < x)",
   all((iv.mpf(n + 3) / n) ** n < e ** 3 for n in range(1, 5001)))
ok("(1+2/n)^n < e^2 for n = 1..5000 (all n: log(1+x) < x)",
   all((iv.mpf(n + 2) / n) ** n < e ** 2 for n in range(1, 5001)))

ok("5 + e^2 < 13", 5 + e ** 2 < 13)
ok("K_1 = 2 e^3 W > 40 for W >= 1", 2 * e ** 3 > 40)
ok("18 K_1 + 1 <= 19 K_1 = 38 e^3 W", 2 * e ** 3 >= 1)
print("    38 e^3 =", (38 * e ** 3).mid, "  5+e^2 =", (5 + e ** 2).mid)

# e^t - 1 <= 2t on [0,1]: convex function minus linear function, so only the end points matter
ok("e - 1 <= 2", e - 1 <= 2)

# Lemma 3, step 1 (exact)
for n in range(2, 400):
    D = n * n + 2 * n
    L = 4 * n * D
    assert Fr(n * 2 * D, L) == Fr(1, 2)
    assert n * L == 4 * n ** 4 + 8 * n ** 3 <= 8 * n ** 4
    # (n+2) r < D for r < n
    assert (n + 2) * n == D
ok("n*2D/L = 1/2, nL = 4n^4+8n^3 <= 8n^4, (n+2)n = D for n = 2..399 (polynomial identities)", True)


def h(n):
    return iv.mpf(n) ** (1 - n) * iv.log(8 * iv.mpf(n) ** 4)


ok("eta^{-1} log|Y| <= h(2) = 2^{-1} log 128 < 3", h(2) < 3)
ok("h decreasing for n = 2..300", all(h(n + 1) < h(n) for n in range(2, 300)))
# all n: h(n+1)/h(n) <= (1/(n+1)) (n/(n+1))^{n-1} * log(8(n+1)^4)/log(8n^4) < (1/3) * 2
print("    h(2), h(3), h(4) =", h(2).mid, h(3).mid, h(4).mid)
ok("8 K_1 + 3 <= 9 K_1", 2 * e ** 3 > 3)

# Stein-Stromberg, Theorem 3.  For the Euclidean ball B and the heat kernel p_s(x) = (4 pi s)^{-n/2} exp(-|x|^2/4s)
#     chi_B / m(B) <= a_n(T) * (1/T) int_0^T p_s ds   pointwise,
#     a_n(T) = Gamma(n/2+1) / (u Gamma(n/2-1, u)),   u = 1/(4T),
# (the kernel on the right is radially decreasing, so the value at |x| = 1 decides) and the Hopf maximal ergodic theorem gives
#     C_{1,infty}(B) <= a_n(T) for every T > 0.
# SS take T = 1/n and "n large".  Here: all n, T = 1/n and the best T.


def a(n, u):
    return gamma(mpf(n) / 2 + 1) / (u * gammainc(mpf(n) / 2 - 1, u))


def best(n):
    # golden section on log u for u*Gamma(n/2-1,u) (unimodal in practice; any u gives a valid upper bound)
    lo, hi = mpf(10) ** -3, mpf(n) + 5
    g = (mp.sqrt(5) - 1) / 2
    x1, x2 = hi - g * (hi - lo), lo + g * (hi - lo)
    f1, f2 = a(n, x1), a(n, x2)
    for _ in range(80):
        if f1 < f2:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - g * (hi - lo)
            f1 = a(n, x1)
        else:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + g * (hi - lo)
            f2 = a(n, x2)
    return min(f1, f2)


print("\nStein-Stromberg Theorem 3: upper bounds a_n for the Euclidean weak (1,1) constant")
print("   n    a_n(T=1/n)   a_n/n     best T: a_n   a_n/n")
ns = [1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 50, 100, 200, 500, 1000, 3000]
sup1 = sup2 = mpf(0)
for n in ns:
    v1, v2 = a(n, mpf(n) / 4), best(n)
    print(f"{n:5d} {float(v1):12.4f} {float(v1 / n):8.4f} {float(v2):14.4f} {float(v2 / n):8.4f}")
for n in range(1, 301):
    v = a(n, mpf(n) / 4)
    sup1 = max(sup1, v / n)
print("sup_{n<=300} a_n(1/n)/n =", float(sup1))
# n >= 6: a_n(1/n) = (n-2)/P(X > n/4), X ~ Gamma(s), s = n/2-1; median(X) > s - 1/3 >= n/4 (Chen-Rubin), so a_n <= 2(n-2).
ok("s - 1/3 >= n/4 for s = n/2-1 and all n >= 6", all(Fr(n, 2) - 1 - Fr(1, 3) >= Fr(n, 4) for n in range(6, 1000)))
print("Hence C_{1,infty}(Euclidean ball) <= 2.51 n for n <= 5 (table) and <= 2(n-2) for n >= 6: SS's 'n large' is harmless.")
print("\nALL CONSTANT CHECKS PASSED")
