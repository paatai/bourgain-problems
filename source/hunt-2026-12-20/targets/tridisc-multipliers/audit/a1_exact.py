"""Exact checks for the audit of CONSTRUCTOR.md (P046). Integers and fractions only, no floating point.

1. exponents of Lemma 2, step 4, and of Theorem B
2. the covering of Z_+^3 in Corollary C, for several c
3. Lemma 1 (iii) and the identity (I-T12)(I-T13)(I-T23) = 0 on Lambda_c, with psi replaced by an exact piecewise linear psi
"""
import itertools
import random
from fractions import Fraction as Fr

random.seed(1)

# ---------------------------------------------------------------- 1. exponents
bad = 0
for _ in range(20000):
    p = 1 + Fr(random.randint(1, 400), random.randint(1, 100))
    q = p + Fr(random.randint(1, 400), random.randint(1, 100))
    theta = (1 / p - 1 / q) / (1 - 1 / q)          # 1/p = theta + (1-theta)/q
    pp, qq = p / (p - 1), q / (q - 1)              # p', q'
    s = 1 / (1 / p - 1 / q)
    # Lam = B^x G^y with Lam^(1-1/q) = B^(-1/q) G
    x, y = (-1 / q) * qq, qq
    first = (1 / p + x * (1 - 1 / p), y * (1 - 1 / p))      # B^(1/p) Lam^(1-1/p)
    second = (1 / s - x / s, 1 - y / s)                     # B^(1/s) Lam^(-1/s) G
    ok = (0 < theta < 1 and s > p > 1 and qq / pp == 1 - theta
          and first == second == (theta, 1 - theta) and s == p * q / (q - p))
    bad += not ok
print("1. exponents of Lemma 2: failures", bad, "of 20000")
p, q, theta = Fr(4, 3), Fr(2), Fr(1, 2)
print("   Theorem B: 1/p = theta + (1-theta)/q for p=4/3, q=2, theta=1/2:", 1 / p == theta + (1 - theta) / q)
# (c0 S^(2/3)) <= (C L^(1/2) S^(1/4))^(4/3) = C' L^(2/3) S^(1/3)  =>  S^(1/3) <= C'' L^(2/3)  =>  S <= C''' L^2
print("   powers after averaging:", Fr(1, 2) * p, Fr(1, 4) * p, "-> S exponent", Fr(2, 3) - Fr(1, 4) * p, "L exponent", Fr(1, 2) * p,
      "-> S <= C L^", (Fr(1, 2) * p) / (Fr(2, 3) - Fr(1, 4) * p))


# ---------------------------------------------------------------- 2. covering
def comparable(a, b, c):
    return a >= 1 and b >= 1 and c * b <= a and c * a <= b


def in_Lambda(n, c):
    return any(comparable(n[i], n[j], c) for i, j in ((0, 1), (0, 2), (1, 2)))


def in_Sigma(n, c):
    return min(n) >= 1 and not any(comparable(n[i], n[j], c) for i, j in ((0, 1), (0, 2), (1, 2)))


R = 48
for c in (Fr(1), Fr(1, 2), Fr(1, 3), Fr(1, 10)):
    lam = sig = both = miss_text = miss_planes = 0
    ex = None
    for n in itertools.product(range(R + 1), repeat=3):
        L, S = in_Lambda(n, c), in_Sigma(n, c)
        lam += L
        sig += S
        both += L and S
        nz = sum(v > 0 for v in n)
        if not (L or S or nz <= 1):
            miss_text += 1
            ex = ex or n
        if not (L or S or min(n) == 0):
            miss_planes += 1
    print(f"2. c={c}: |Lambda|={lam} |Sigma|={sig} overlap={both}; not covered by 'Lambda, Sigma, <=1 nonzero coordinate': {miss_text}"
          f" (first {ex}); not covered by 'Lambda, Sigma, coordinate planes': {miss_planes}")


# ---------------------------------------------------------------- 3. algebra of the symbols
def psi(num, den, c):
    """piecewise linear, 1 on [c,1/c], 0 outside [c/2,2/c]; exact"""
    r = Fr(num, den)
    if c <= r <= 1 / c:
        return Fr(1)
    if r <= c / 2 or r >= 2 / c:
        return Fr(0)
    return (r - c / 2) / (c / 2) if r < c else (2 / c - r) / (1 / c)


def a(n, i, j, c):
    return psi(n[i], n[j], c) if n[i] >= 1 and n[j] >= 1 else Fr(0)


bad3 = bad4 = 0
R = 14
for c in (Fr(1), Fr(1, 2), Fr(1, 4)):
    for n in itertools.product(range(-3, R + 1), repeat=3):
        inK = all(v >= 0 for v in n)
        for (i, j), k in (((0, 1), 2), ((0, 2), 1), ((1, 2), 0)):
            aij = a(n, i, j, c)
            bad3 += (aij * inK != aij * (n[k] >= 0))
        if inK and in_Lambda(n, c):
            prod = (1 - a(n, 0, 1, c)) * (1 - a(n, 0, 2, c)) * (1 - a(n, 1, 2, c))
            tele = a(n, 0, 1, c) + (1 - a(n, 0, 1, c)) * a(n, 0, 2, c) + (1 - a(n, 0, 1, c)) * (1 - a(n, 0, 2, c)) * a(n, 1, 2, c)
            bad4 += (prod != 0) or (tele != 1)
print("3. Lemma 1 (iii): failures", bad3, "; (I-T12)(I-T13)(I-T23)=0 and the telescoping sum = 1 on Lambda_c: failures", bad4)

# ---------------------------------------------------------------- 4. how large is the uncovered set Sigma_c?
for c in (Fr(1, 2), Fr(1, 3)):
    for R in (100, 1000, 4000):
        cnt = 0
        for x in range(1, R + 1):                       # n_i = x > n_j = y > n_k = z with y < c x, z < c y; 6 orders
            ymax = (c.numerator * x - 1) // c.denominator
            # sum over y <= ymax of #{z >= 1: z < c y} = sum of (num*y-1)//den, exact
            a_, b_ = c.numerator, c.denominator
            if a_ == 1:
                q_, r_ = divmod(max(ymax - 1, 0), b_)   # sum_{t=0}^{ymax-1} t//b
                cnt += b_ * q_ * (q_ - 1) // 2 + q_ * (r_ + 1)
        print(f"4. c={c}, cube [1,{R}]^3: |Sigma_c|/R^3 = {6*cnt/R**3:.5f}   (limit c^3 = {float(c**3):.5f})")
for M in (20, 100, 1000):
    m = 1                                               # c = 1/2: dyadic boxes (k1,k2,k3) with some |ki-kj| <= m can meet Lambda_c
    tot = (M + 1) ** 3
    # number of (k1,k2,k3) in [0,M]^3 with min |ki-kj| <= m = tot - 6*C(M+1-2m, 3)
    n_ = M + 1 - 2 * m
    far = n_ * (n_ - 1) * (n_ - 2)
    print(f"   dyadic cube [0,{M}]^3, c=1/2: share of the boxes that can meet Lambda_c = {(tot-far)/tot:.4f}")
