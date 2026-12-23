#!/usr/bin/env python3
"""Numerical inequalities of Section 12 of the LaTeX version of the P128 paper
(sha256 of the .tex 91e9a0cf...), checked with interval arithmetic (mpmath.iv).

Every line is "left <= right"; the script fails if one of them is not certified.
Only numerical constants are checked here, not the arguments.
"""
from mpmath import iv, mpf

iv.dps = 40
I = iv.mpf
two = I(2)
PI = iv.pi


def p2(a, b):
    """2^(a/b) as an interval"""
    return iv.exp(iv.log(two) * I(a) / I(b))


def geo(a, b, start):
    """sum_{n>=start} 2^(-a n / b)"""
    q = p2(-a, b)
    return (q ** start) / (1 - q)


tests = []


def le(name, left, right):
    left, right = I(left), I(right)
    tests.append((name, left, right, left.b <= right.a))


zeta2 = PI ** 2 / 6
delta = I(1) / 32

# --- 12.1, 12.3 (part (b))
c1 = I(1) / 1080
ebar = I(10) ** -4
le("12.3: 10^-4 <= 1/400", ebar, I(1) / 400)
le("12.3: 10^-4 <= c_1/4", ebar, c1 / 4)
le("12.3: 0.49 <= (1-ebar)/2", I("0.49"), (1 - ebar) / 2)
le("L48: 2/(1-ebar) <= 2.1", 2 / (1 - ebar), I("2.1"))
le("L48: 2.1*tau/100 <= tau/40", I("2.1") / 100, I(1) / 40)
le("L48: 1/9 <= 0.49/4", I(1) / 9, I("0.49") / 4)
le("L48: 1/40+1/4 <= 1", I(1) / 40 + I(1) / 4, 1)
le("L48(3): 1/3 <= 0.49-0.125", I(1) / 3, I("0.49") - I("0.125"))
le("L50: e <= 3", iv.e, 3)
le("L51: c_0^3/(100*0.49) <= 1/100 for c_0<=0.7", I("0.7") ** 3 / (100 * I("0.49")), I(1) / 100)

# --- 12.4 (parameters)
le("12.4: 2^(-1/32) <= 1-0.02", p2(-1, 32), 1 - I("0.02"))
le("(P2): 2^delta+0.02 <= 2^(2 delta)", p2(1, 32) + I("0.02"), p2(1, 16))
le("12.4: 0.45 <= 0.49", I("0.45"), I("0.49"))

# --- 12.5 (groups, separation)
le("L52(a): 0.51/0.49 -> m <= 3 r/L", 1 + I("0.51") / I("0.49"), 3)
le("L52(b): 1.01*sum 2^(-15n/16) <= 3", I("1.01") * geo(15, 16, 0), 3)
le("L52(b): 6*sum_{n>=1} 2^(-3n/16) <= 50", 6 * geo(3, 16, 1), 50)
le("L53 T0 central: sum 2^(-(1/2-delta)n) <= 3", geo(15, 32, 1), 3)
le("L53 T0 other: 2 zeta(2)/0.45^2 <= 17", 2 * zeta2 / I("0.45") ** 2, 17)
le("L53 T0 other: 17*sum 2^(-(1-3delta)n) <= 20", 17 * geo(29, 32, 1), 20)
le("L53 T1: 4 zeta(2)/0.81 <= 9", 4 * zeta2 / I("0.81"), 9)
le("L53 T2: 2^(-3/16) <= 0.88", p2(-3, 16), I("0.88"))
le("L53 T2: 0.1 <= 1-0.88-0.01", I("0.1"), 1 - I("0.88") - I("0.01"))
le("L53 T2: 0.04 <= 0.1*0.49", I("0.04"), I("0.1") * I("0.49"))
le("L53 T2: 12*sum_{n>=1} 2^(-3n/16) <= 90", 12 * geo(3, 16, 1), 90)

# --- 12.6 (good points)
le("(X1): 2*(1+2*400) <= 1700", 2 * (1 + 2 * I(400)), 1700)
le("(X2),(X4): 2*sum 2^(-15n/16) <= 4.4", 2 * geo(15, 16, 0), I("4.4"))
le("(X3): 1+2*400 <= 801", 1 + 2 * I(400), 801)
le("(X3): 0.4 <= 0.49-1/800", I("0.4"), I("0.49") - I(1) / 800)
le("(X1)-(X4): 3/20+2/40 <= 1/5", 3 * I(5) / 100 + I(5) / 100, I("0.2") + I(10) ** -30)
le("(12.xprime): 0.008 <= 0.01-1/800", I("0.008"), I("0.01") - I(1) / 800)
le("(12.xprime): 1/200 <= 0.008", I(1) / 200, I("0.008"))
A = I(208) ** 2
le("(near): 8 <= A^(1/2)/26", 8, I(208) / 26)
le("(near): 676/A <= 1/2", 676 / A, I(1) / 2)
le("(near): 676 <= 700", 676, 700)
le("(U37): 1/25 <= 0.49/12", I(1) / 25, I("0.49") / 12)
le("(U37): 1/8+0.1/4 <= 0.3", I(1) / 8 + I("0.1") / 4, I("0.3"))

# --- 12.7, 12.8, 12.9
Ac0 = A ** -3
le("12.9: A^-3 <= 10^-13", Ac0, I(10) ** -13)
le("L52: 50*A*c_0 <= 1/2", 50 * Ac0, I(1) / 2)
le("L52(c): (6+1/100)*A*c_0 <= 0.98-1/2", (6 + I(1) / 100) * Ac0, I("0.48"))
le("L55, L56: 100*A*c_0 <= 0.04", 100 * Ac0, I("0.04"))
le("L56(b): 3+1/200 <= 3.1", 3 + I(1) / 200, I("3.1"))
le("L56(b): A*c_0 <= 1/10", Ac0, I(1) / 10)
le("P57: 1/(1-0.6) <= 2.5", 1 / (1 - I("0.6")), I("2.5") + I(10) ** -30)
le("(X3): 10*c_0 <= 1/40", 10 * A ** -4, I(1) / 40)

# --- 12.10 (length of T \ G_k)
le("12.10: 12*sum_{n>=1} 2^(-n/4) <= 72", 12 * geo(1, 4, 1), 72)
total = 72 * p2(1, 16) * geo(3, 16, 0) + 72
le("12.10: 72*2^(1/16)*sum_{n>=0} 2^(-3n/16) + 72 <= 700", total, 700)

ok = True
for name, l, r, good in tests:
    ok &= bool(good)
    print(f"{'ok  ' if good else 'FAIL'} {name:58s} {float(mpf(l.b)):.6g} <= {float(mpf(r.a)):.6g}")
print(f"\n{sum(bool(t[3]) for t in tests)} of {len(tests)} inequalities certified")
print("value in 12.10:", float(mpf(total.b)))
raise SystemExit(0 if ok else 1)
