#!/usr/bin/env python3
"""Every numerical inequality that I found in BLIND.md (sha256 6052cee8...),
Sections 2-9, with the constants of its Section 3, in interval arithmetic.

Only constants are checked here. The arguments were checked by hand (AUDIT.md, Section 8).
"""
from mpmath import iv, mpf

iv.dps = 160          # theta_* = 1e-60, tau = 1e-62, squares of them occur
I = iv.mpf
PI = iv.pi
log, exp = iv.log, iv.exp

b, kappa = I(10), I(1) / 20
K2, K = I(10) ** 6, I(10) ** 10
th, tau = I(10) ** -60, I(10) ** -62
sigma = 40 * tau
k1 = I(1) / 2500
delta = 3 * I(10) ** -6


def p2(a, c):
    return exp(log(I(2)) * I(a) / I(c))


def geo(a, c, start):
    """sum_{p >= start} 2^(-a p / c)"""
    q = p2(-a, c)
    return q ** start / (1 - q)


tests = []


def le(name, left, right, equality=False):
    """equality=True: both sides are the same rational number, so left <= right holds with '='"""
    left, right = I(left), I(right)
    good = left.b <= right.a or (equality and abs(mpf((left - right).b)) < mpf(10) ** -100)
    tests.append((name, left, right, good))


# Section 3
le("(k1)", 33 * tau, th)
le("(k2) (equality)", K ** 5 * th, I(10) ** -10, equality=True)
le("(k3)", 28 * 200 * K2, K)
le("(k4)", 10 * K2 * th, I(10) ** -2)
le("(k5)", 540 * (1602 * sigma + 765 / K2 ** 2), delta)
le("(k6)", 11 * tau ** 2 / k1 ** 2, 1)
le("(k7)", tau, I(10) ** -2)
le("(3.2): 30 tau + 3 tau <= theta_*", 33 * tau, th)
le("(3.3): 18 b^2 tau^2 <= 18 tau", 18 * b ** 2 * tau ** 2, 18 * tau)
le("(3.3): 18 (1+tau)^2 <= 20", 18 * (1 + tau) ** 2, 20)
le("(3.3): 18 + 20 <= 40", 38 * tau, sigma)

# Section 2
le("(2.4): (pi/4) sinh 1 <= 1", PI / 4 * (exp(I(1)) - exp(I(-1))) / 2, 1)

# Section 4
le("s_i: 2/(1-tau) <= 3", 2 / (1 - tau), 3)
le("(4.3): 1+tau <= 2^(1/8)", 1 + tau, p2(1, 8))
le("L1(a): 1 <= (1-tau) 2^(1/4)", 1, (1 - tau) * p2(1, 4))
le("L1(b): (K+1) theta_* <= 1/4", (K + 1) * th, I(1) / 4)
le("L1(b): 2^(-p) <= K theta_* forces p >= 4", K * th, p2(-4, 1))
le("L1(b): (4/3) 2^(-4/4) <= 1", I(4) / 3 * p2(-1, 1), 1)
rho = K * th
le("L2: 1/(1-rho^(3/4)) <= 2", 1 / (1 - exp(log(rho) * 3 / 4)), 2)
le("L2: 3 (K^5 theta_*)^(1/4) <= 1/100", 3 * exp(log(K ** 5 * th) / 4), I(1) / 100)
le("L2: 1/10 + 1/100 <= 1", I(1) / 10 + I(1) / 100, 1)
le("L3: 2 sum_{p>=1} 2^(-p/4) <= 11", 2 * geo(1, 4, 1), 11)
le("L3: 11 K theta_* <= 1/4", 11 * K * th, I(1) / 4)
le("L4: 2^(-1/4) + theta_* <= 0.85", p2(-1, 4) + th, I("0.85"))
le("L4: K theta_* + theta_* <= 0.01", K * th + th, I("0.01"))
le("L4(b1): 2/0.15 <= 14", 2 / I("0.15"), 14)
le("L4(b1): 14*11*2^(-5/8) <= 100", 14 * 11 * p2(-5, 8), 100)
le("L4(b2): (4/3)/0.15^2 <= 60", I(4) / 3 / I("0.15") ** 2, 60)
le("L4(b2): 2 sum (2l)^-2 <= 1", 2 * PI ** 2 / 24, 1)
le("L4(b2): 120 sum_{p>=1} 2^(-p/8) <= 1400", 120 * geo(1, 8, 1), 1400)
le("L4(b2): 60 sum_{p>=0} 2^(-7p/8) <= 140", 60 * geo(7, 8, 0), 140)
le("L4(b2): 1400/K^2 + 140 theta_*^2 <= 1/K", 1400 / K ** 2 + 140 * th ** 2, 1 / K)
le("L4(b): 100/K + 1/K <= 200/K", 101 / K, 200 / K)

# Section 5
le("L5: 0.24 <= ((1-tau)/2)^2", I("0.24"), ((1 - tau) / 2) ** 2)
le("L5: 0.11 <= 0.24 (1-tau)/2", I("0.11"), I("0.24") * (1 - tau) / 2)
le("L5(b): 1/4.1 <= ((1-tau)/2)^2", 1 / I("4.1"), ((1 - tau) / 2) ** 2)
le("L5(b): log 2 + 3 log 4.1 <= 5", log(I(2)) + 3 * log(I("4.1")), 5)
le("L6: log(20/0.49) <= 3.72", log(20 / I("0.49")), I("3.72"))
le("L6: 3.72 + 5 <= 9", I("3.72") + 5, 9)
le("L6: 1.2 <= log(10/3)", I("1.2"), log(I(10) / 3))
le("L6: 1/8 <= 1.2/9", I(1) / 8, I("1.2") / 9)

# Section 6
le("L7,0: 2/k1^2 + 2 sum (2l)^-2 <= 3/k1^2", 2 / k1 ** 2 + PI ** 2 / 12, 3 / k1 ** 2)
le("L7,0: 27 pi/8 <= 11", 27 * PI / 8, 11)
le("L7,0: k1 <= 0.15", k1, I("0.15"))
le("L7,1: 0.0049 <= 0.01 (1-tau)/2", I("0.0049"), I("0.01") * (1 - tau) / 2)
le("L7,1: 0.9 <= 1 - 1/20", I("0.9"), 1 - I(1) / 20)
le("L7,1: 2*0.01 + 2 theta_* <= 0.021", I("0.02") + 2 * th, I("0.021"))
le("L7,1: k1 <= 0.00049", k1, I("0.00049"))
le("L7,1: k1 <= 1/20 - 0.0105", k1, I(1) / 20 - I("0.0105"))
le("L7,1: 0.05 < 0.1", I("0.05"), I("0.1"))

# Section 7
le("L9: 1/100 + 1/20 <= 0.1", I(1) / 100 + I(1) / 20, I("0.1"))
le("L9: 100 theta_* <= 0.15", 100 * th, I("0.15"))
le("L9(a): 1/0.99^2 <= 1.1", 1 / I("0.99") ** 2, I("1.1"))
le("L9(a): (4/3)/0.81 <= 1.7", I(4) / 3 / I("0.81"), I("1.7"))
le("L9(a): 1.7 + 220/K <= 4", I("1.7") + 220 / K, 4)
le("L9(b): pi^2 e^4 <= 540", PI ** 2 * exp(I(4)), 540)

# Section 8
le("(8.2): pi^2/6 <= 2", PI ** 2 / 6, 2)
le("Case 1: 0.1 theta_* <= kappa/2", th / 10, kappa / 2)
le("Case 1: 540*402*40 tau <= 1/2", 540 * 402 * sigma, I(1) / 2)
le("Case 2(i): 0.6 <= 1 - 0.06/0.15", I("0.6"), 1 - (kappa + I("0.01")) / I("0.15"), equality=True)
le("Case 2(i): 10/0.6^2 <= 28", 10 / I("0.6") ** 2, 28)
le("Case 2(i): 28 K_2 200/K <= 1", 28 * K2 * 200 / K, 1)
le("Case 2(ii): 4*0.001 <= 1 - kappa", I("0.004"), 1 - kappa)
le("Case 2(ii): 1 + 1 + 2*0.1 <= 3", I("2.2"), 3)
le("Case 2(ii): kappa/2 <= kappa - 0.0015", kappa / 2, kappa - I("0.0015"))
le("Case 2(ii): 4/kappa^2 + 2 <= 1602 (equality)", 4 / kappa ** 2 + 2, 1602, equality=True)
le("Case 2(ii): 2 <= 0.049 K_2", 2, I("0.049") * K2)
le("Case 2(ii): 1/0.049^2 <= 420", 1 / I("0.049") ** 2, 420)
le("Case 2(ii): 420 sum_{p>=0} 2^(-3p/2) <= 765", 420 * geo(3, 2, 0), 765)
le("(iii): log 2 <= (1+log(1/delta))/8 - 1", log(I(2)), (1 + log(1 / delta)) / 8 - 1)

# Section 9
le("S9: sum_{p>=1} 2^(-p/4) <= 6", geo(1, 4, 1), 6)
le("S9: 24 sum_{p>=0} 2^(-p/8) <= 320", 24 * geo(1, 8, 0), 320)
le("S9: (4/3)*6*6 <= 50", 48, 50)
le("S9: 370 K theta_* tau <= 1/2", 370 * K * th * tau, I(1) / 2)
le("S9: 1/(1-tau) <= 2^(1/8)", 1 / (1 - tau), p2(1, 8))

ok = True
for name, l, r, good in tests:
    ok &= bool(good)
    print(f"{'ok  ' if good else 'FAIL'} {name:56s} {float(mpf(l.b)):.6g} <= {float(mpf(r.a)):.6g}")
print(f"\n{sum(bool(t[3]) for t in tests)} of {len(tests)} inequalities certified")
raise SystemExit(0 if ok else 1)
