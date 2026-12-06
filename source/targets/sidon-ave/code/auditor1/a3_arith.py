#!/usr/bin/env python3
"""
AUDITOR1, check A3: arithmetic in CONSTRUCTOR Thm A, Cor A', Prop D, Thm B (certified with mpmath interval
arithmetic `iv` at 50 digits; integer loops are exact).

  (1) c_A = (1-1/e)/(sqrt2 (theta+1)) = 0.167714..., asymptotic constant (1-1/e)/(sqrt2 theta) = 0.268437...,
      c_A/2 = 0.0838..., c_A/(2 sqrt(ln 2)) = 0.1007..., c_A/sqrt(ln 2) = 0.2015..., 1/(sqrt2(theta+1)) = 0.2653...
  (2) Theorem A inequality floor(theta sqrt L)+1 <= (theta+1) sqrt L for L >= 1 (trivial) and the full chain
      (1-e^{-1}) (L/sqrt2) / (floor(theta sqrt L)+1) >= c_A sqrt L, checked for L <= 10^5 (certified floor).
  (3) Cor A': for every integer n in [16, NMAX]: L = floor(log2(n)/2) >= 2, m = floor(n/L) >= 2^L, 2^{4L} >= n
      (i.e. L >= log2(n)/4), padding n - mL < L.  Plus the analytic step g(x) = 2x/log2 x - 1 - sqrt x >= 0 on
      [16, inf): g(16) = 3 and g' > 0 (checked on a certified grid + the elementary argument in AUDITOR1.md).
  (4) Prop D: B = floor(theta sqrt L)+1 <= A_* = (1-1/e) L/sqrt2 for 16 <= L <= 10^5, and the continuous bound
      theta sqrt L + 1 <= A_* for L >= 19; margin at L = 18.
  (5) Thm B: 2 exp(-(theta-1/4)^2/2) < 3/4 (certified); threshold kappa for q = 1/4 and the optimum over q.
"""
import sys
from math import isqrt

import mpmath
from mpmath import iv, mp

iv.dps = 50
mp.dps = 50

THETA = iv.sqrt(4 * iv.log(2))
E1 = 1 - iv.exp(-1)
SQ2 = iv.sqrt(2)


def cert_floor_theta_sqrtL(L):
    """floor(theta*sqrt(L)) = floor(sqrt(4 L ln2)), certified."""
    x = 4 * L * iv.log(2)
    k = isqrt(int(mpmath.floor(x.a)))
    while (k + 1) ** 2 <= x.a:
        k += 1
    assert k * k <= x.a and x.b < (k + 1) ** 2
    return k


def main():
    print("(1) constants (interval enclosures)")
    cA = E1 / (SQ2 * (THETA + 1))
    print("   theta            =", THETA)
    print("   c_A              =", cA, "  (CONSTRUCTOR 0.167714)")
    print("   asymptotic const =", E1 / (SQ2 * THETA), "  (CONSTRUCTOR 0.268437)")
    print("   c_A/2            =", cA / 2, "  (CONSTRUCTOR 0.0838)")
    print("   c_A/(2 sqrt ln2) =", cA / (2 * iv.sqrt(iv.log(2))), "  (CONSTRUCTOR 0.1007)")
    print("   c_A/sqrt ln2     =", cA / iv.sqrt(iv.log(2)), "  (CONSTRUCTOR 0.2015, Prop E sharpness)")
    print("   1/(sqrt2(theta+1))=", 1 / (SQ2 * (THETA + 1)), "  (CONSTRUCTOR 0.2653, kappa_R of one block)")
    print("   sqrt(1/ln 4)     =", iv.sqrt(1 / iv.log(4)), "  (CONSTRUCTOR 0.849, Prop Ch)")
    print("   sqrt(log2 n)/sqrt(ln n) = 1/sqrt(ln2) =", 1 / iv.sqrt(iv.log(2)), " (CONSTRUCTOR 1.2011)")
    assert (cA / (2 * iv.sqrt(iv.log(2)))).a > mpmath.mpf("0.1007")
    assert (cA / 2).a > mpmath.mpf("0.0838")
    print()

    LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
    print("(2) Theorem A chain for 1 <= L <= %d" % LMAX)
    worst = None
    for L in range(1, LMAX + 1):
        B = cert_floor_theta_sqrtL(L) + 1
        lhs = E1 * (iv.mpf(L) / SQ2) / B
        rhs = cA * iv.sqrt(L)
        assert lhs.a >= rhs.b, L
        r = (lhs / iv.sqrt(L)).a
        if worst is None or r < worst[0]:
            worst = (r, L)
    print("   (1-1/e)(L/sqrt2)/(floor(theta sqrtL)+1) >= c_A sqrt L holds; min ratio/sqrtL = %s at L=%d" % (
        mpmath.nstr(worst[0], 8), worst[1]))
    print()

    NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 2_000_000
    print("(3) Corollary A' for 16 <= n <= %d (exact integers)" % NMAX)
    for n in range(16, NMAX + 1):
        L = (n.bit_length() - 1) // 2  # = floor(log2(n)/2)
        m = n // L
        assert L >= 2 and m >= 2 ** L and 2 ** (4 * L) >= n and n - m * L < L, n
    print("   L>=2, m=floor(n/L) >= 2^L, L >= log2(n)/4, padding < L: all OK")
    # sample huge n
    for e in [30, 64, 100, 200, 500, 1000]:
        for n in [2 ** e - 1, 2 ** e, 2 ** e + 1, 3 * 2 ** (e - 1)]:
            L = (n.bit_length() - 1) // 2
            m = n // L
            assert m >= 2 ** L and 2 ** (4 * L) >= n
    print("   spot checks at n ~ 2^e, e in {30,...,1000}: OK")
    g16 = iv.mpf(2 * 16) / (iv.log(16) / iv.log(2)) - 1 - iv.sqrt(16)
    print("   g(16) = 2*16/log2(16) - 1 - sqrt(16) =", g16)
    # g'(x) = (2/log2 x)(1 - 1/ln x) - 1/(2 sqrt x) > 0 on [16, 1e12]: certified on a geometric grid of intervals
    x = mpmath.mpf(16)
    cnt = 0
    while x < mpmath.mpf(10) ** 12:
        x2 = x * mpmath.mpf("1.001")
        X = iv.mpf([x, x2])
        # lower bound of first term uses the right endpoint for 2/log2 and left endpoint for (1 - 1/ln x)
        t1_lo = (2 * iv.log(2) / iv.log(x2)) * (1 - 1 / iv.log(x))
        t2_hi = 1 / (2 * iv.sqrt(x))
        assert t1_lo.a > t2_hi.b
        x = x2
        cnt += 1
    print("   g'(x) > 0 certified on [16, 1e12] (%d grid cells); beyond 1e12: (2/log2 x)(1-1/ln x) >= 1.27/log2 x"
          " > 1/(2 sqrt x)" % cnt)
    print()

    print("(4) Proposition D: B <= A_* for L >= 16")
    for L in range(16, LMAX + 1):
        B = cert_floor_theta_sqrtL(L) + 1
        Astar = E1 * L / SQ2
        assert Astar.a >= B, L
    for L in [16, 17, 18, 19, 20]:
        B = cert_floor_theta_sqrtL(L) + 1
        Astar = E1 * L / SQ2
        cont = THETA * iv.sqrt(L) + 1
        print("   L=%d: B=%d, A_*=%s, theta sqrtL+1=%s, continuous bound holds: %s" % (
            L, B, mpmath.nstr(Astar.a, 6), mpmath.nstr(cont.b, 6), bool(cont.b <= Astar.a)))
    print("   B <= A_* certified for 16 <= L <= %d; continuous bound (and h' > 0) covers L >= 19" % LMAX)
    print("   L <= 15: c_A/2 * sqrt(15) =", (cA / 2) * iv.sqrt(15), " < 1")
    print()

    print("(5) Theorem B constants")
    q = 2 * iv.exp(-((THETA - iv.mpf(1) / 4) ** 2) / 2)
    print("   2 exp(-(theta-1/4)^2/2) =", q, "  < 3/4:", bool(q.b < 0.75))
    assert q.b < 0.75
    th = mpmath.sqrt(4 * mpmath.log(2))
    f = lambda kap: 2 * mpmath.exp(-((th - 4 / kap) ** 2) / 2) - mpmath.mpf(3) / 4
    kap = mpmath.findroot(f, 15)
    print("   threshold kappa (q = 1/4):", mpmath.nstr(kap, 8), " (CONSTRUCTOR 15.12)")
    kq = lambda qq: 1 / (qq * (th - mpmath.sqrt(2 * mpmath.log(2 / (1 - qq)))))
    best = min((kq(mpmath.mpf(i) / 10000), i / 10000) for i in range(1, 4000) if th > mpmath.sqrt(2 * mpmath.log(2 / (1 - mpmath.mpf(i) / 10000))))
    print("   optimum over q of kappa(q) = 1/(q (theta - sqrt(2 ln(2/(1-q))))):", mpmath.nstr(best[0], 8), "at q =", best[1],
          " (CONSTRUCTOR ~15.08)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
