#!/usr/bin/env python3
"""Auditor's check of every numerical claim in the proof of Theorem K (CONSTRUCTOR.md, section 7A).

Interval arithmetic (mpmath.iv, 50 digits). Written from the statement, without using the constructor's code.
Each line prints the claim and PASS/FAIL; the two monotonicity claims that are used for all M or all m are
checked at the left end point and by the sign of a derivative bound that is printed next to them.
"""
from mpmath import iv, mp

iv.dps = 50
mp.dps = 50
W0 = iv.mpf(32) / 3
pi, e = iv.pi, iv.e
ok_all = True


def lo(x):
    return mp.mpf(iv.mpf(x).a)


def hi(x):
    return mp.mpf(iv.mpf(x).b)


def check(name, lhs, rel, rhs):
    global ok_all
    L, R = iv.mpf(lhs), iv.mpf(rhs)
    ok = hi(L) <= lo(R) if rel == "<=" else (hi(L) < lo(R) if rel == "<" else lo(L) >= hi(R))
    ok_all &= bool(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {mp.nstr(mp.mpf(L.mid), 12)} {rel} {mp.nstr(mp.mpf(R.mid), 12)}")


# K2: T_hat(0) = 1/8, phi_hat(0) = (1/2)(1/8)^2, phi(1/2) = int T^2 = 1/12, W0 = (1/12)/(1/128)
from fractions import Fraction as Fr
phi0 = Fr(1, 2) * Fr(1, 8) ** 2
intT2 = 2 * Fr(1, 8) * Fr(1, 3)          # 2 int_0^{1/8} (1-8s)^2 ds
print("phi_hat(0) =", phi0, " phi(1/2) =", intT2, " W0 =", intT2 / phi0, "(claimed 32/3)")
ok_all &= intT2 / phi0 == Fr(32, 3)
# direct summation of w(a) = (sin(pi a/16)/(pi a/16))^4 with the tail bound 2 (16/pi)^4 / (3 N^3)
N = 4000
s = iv.mpf(1)
for a in range(1, N + 1):
    x = pi * a / 16
    s += 2 * (iv.sin(x) / x) ** 4
tail = 2 * (16 / pi) ** 4 / (3 * iv.mpf(N) ** 3)
print("sum_{|a|<=4000} w(a) in", mp.nstr(lo(s), 15), "+ [0,", mp.nstr(hi(tail), 5), "]; 32/3 =", mp.nstr(mp.mpf(32) / 3, 15))
ok_all &= lo(s) <= mp.mpf(32) / 3 <= hi(s + tail)

# Step (1): (2/3)(16/pi)^4 <= 449 and 449/4096 < 1/8
c1 = iv.mpf(2) / 3 * (16 / pi) ** 4
check("(1) (2/3)(16/pi)^4 <= 449", c1, "<=", 449)
check("(1) 449/4096 < 1/8", iv.mpf(449) / 4096, "<", iv.mpf(1) / 8)

# Step (2): for M >= 27: 1 + sqrt((pi/2) log(8 M W0)) <= 2 M^(1/3).
# d/dM of the left side is (pi/4)/(M sqrt(...)), of the right side (2/3) M^(-2/3); ratio decreasing in M, so compare at 27.
g = lambda M: iv.sqrt(pi / 2 * iv.log(8 * iv.mpf(M) * W0))
check("(2) 1 + sqrt(2 pi l) <= 2 M^(1/3) at M = 27", 1 + g(27), "<=", 2 * iv.mpf(27) ** (iv.mpf(1) / 3))
check("(2) derivative at M = 27", pi / 4 / (27 * g(27)), "<=", iv.mpf(2) / 3 * iv.mpf(27) ** (-iv.mpf(2) / 3))
m01 = (60 * W0) ** 6
print("m_0(1) = 640^6 =", 640 ** 6, " log2 =", mp.nstr(mp.log(640 ** 6, 2), 8))
check("(2) K <= log m: 6 log W0 >= 1", 6 * iv.log(W0), ">=", 1)
# A <= 16 (m log m)^(1/3) + 1 < m for m >= 640^6: compare at m_0(1); m^(2/3)/(log m)^(1/3) is increasing
m = iv.mpf(640) ** 6
check("(2) 16 (m log m)^(1/3) + 1 < m at m_0(1)", 16 * (m * iv.log(m)) ** (iv.mpf(1) / 3) + 1, "<", m)
check("(2) 18 sqrt(e)/60 < 1/2", 18 * iv.sqrt(e) / 60, "<", iv.mpf(1) / 2)

# Step (3): e^{1/4} - 1 + A 2^{-m} < 0.29
check("(3) e^(1/4) - 1 + 1e-6 < 0.29", iv.exp(iv.mpf(1) / 4) - 1 + iv.mpf(10) ** -6, "<", iv.mpf("0.29"))

# Step (4)
check("(4) 6 log2 m <= sqrt m at m = 2^14", 6 * 14, "<=", iv.sqrt(iv.mpf(2) ** 14))
check("(4) derivative: 6/(m ln2) <= 1/(2 sqrt m) at 2^14", 6 / (iv.mpf(2) ** 14 * iv.log(2)), "<=", 1 / (2 * iv.sqrt(iv.mpf(2) ** 14)))
# m^(1/4) >= (60 K^(1/3) W0^K)^(3/2) >= 60^(3/2) W0^(3K/2) >= 2 (2e)^K : at K = 1 and ratio W0^(3/2) >= 2e
check("(4) 60^(3/2) W0^(3/2) >= 2 (2e)", iv.mpf(60) ** (iv.mpf(3) / 2) * W0 ** (iv.mpf(3) / 2), ">=", 4 * e)
check("(4) ratio W0^(3/2) >= 2e", W0 ** (iv.mpf(3) / 2), ">=", 2 * e)
check("(4) 2 e M <= m^3: 2 e log m <= m^2 at m_0(1)", 2 * e * iv.log(m), "<=", m ** 2)
# p_s <= min(1/2, s^(-1/2)) for even s >= 2 : exact for s <= 400, and C(2t,t) <= 4^t/sqrt(pi t) in general
from math import comb
worst = max((Fr(comb(s_, s_ // 2), 2 ** s_) ** 2 * s_, s_) for s_ in range(2, 401, 2))
print("(4) max over even s <= 400 of s p_s^2 =", mp.nstr(mp.mpf(worst[0].numerator) / worst[0].denominator, 10), "at s =", worst[1], "(<= 1 needed; limit 2/pi)")
ok_all &= worst[0] <= 1

# Step (5)
check("(5) 1 - 0.29 - 0.01 > 0", 1 - iv.mpf("0.29") - iv.mpf("0.01"), ">=", iv.mpf("0.7") - iv.mpf(10) ** -40)

# Step (6)
check("(6) 60^6 <= W0^10.4", 6 * iv.log(60), "<=", iv.mpf("10.4") * iv.log(W0))
print("(6) 7 log W0 =", mp.nstr(mp.mpf((7 * iv.log(W0)).mid), 10), "; W0^17.4 = 2^", mp.nstr(mp.mpf((iv.mpf("17.4") * iv.log(W0) / iv.log(2)).mid), 8))
check("(6) 10.4/7 <= 1.5", iv.mpf("10.4") / 7, "<=", iv.mpf("1.5"))
check("(6) (150.6 - log 2)/33.2 - 0.75 >= 150.6/40", (iv.mpf("150.6") - iv.log(2)) / iv.mpf("33.2") - iv.mpf("0.75"), ">=", iv.mpf("150.6") / 40)
check("(6) 7 log W0 <= 16.6", 7 * iv.log(W0), "<=", iv.mpf("16.6"))

# Smallest powers of two allowed by m_0(K) (what the theorem gives for a prescribed ratio K + 1)
print("K, least k with 2^k >= m_0(K), ratio K+1 proved there; ratio (k+2)/2 of the doubling sets at the same k:")
for K in range(1, 8):
    val = 6 * (mp.log(60) + mp.log(K) / 3 + K * mp.log(mp.mpf(32) / 3)) / mp.log(2)
    k = int(mp.ceil(val))
    print(f"   K={K}: k={k}, |E|/m = {K + 1};  doubling: {(k + 2) / 2}")
print("ALL PASS" if ok_all else "SOME CHECK FAILED")
