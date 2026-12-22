"""Size of d for which the lower bounds in the proof of Theorem 1(ii) exceed 1.

Case A: bound (4.2) of the paper, 42 (1+log n)^(1/2) |U| >= n^(1/2)/(2(1+log n)) - 4 for d >= n 4^(n+1).
Case B: first function of Remark 7(2) with a = 2 n^(-1/6), n >= 64.
        |rho|_1 <= 2, coefficient a at -4^j, all others at most 2 (a/2)^3 = 2 n^(-1/2).
        Proposition 5 with M = 2, kappa = a: 3|V| >= n^(1/2) a - 4 = 2 n^(1/3) - 4.
        So 42 (1+log n)^(1/2) |U| >= 2 n^(1/3) - 4.
For case B we need the bound for ALL d >= D, so for all n >= n1; the quotient must be increasing in n.
"""
from mpmath import mp, mpf, log, sqrt, cbrt, floor
mp.dps = 40

def qA(n):
    n = mpf(n); L = 1 + log(n)
    return (sqrt(n)/(2*L) - 4)/(42*sqrt(L))

def qB(n):
    n = mpf(n); L = 1 + log(n)
    return (2*cbrt(n) - 4)/(42*sqrt(L))

def first(q, lo, hi):
    """smallest n in (lo, hi] with q(n) > 1, q increasing on [lo, hi]"""
    assert q(lo) <= 1 < q(hi)
    while hi - lo > 1:
        m = (lo + hi)//2
        if q(m) > 1: hi = m
        else: lo = m
    return hi

def logd(n):          # log of n 4^(n+1)
    return log(mpf(n)) + (n + 1)*log(mpf(4))

# coefficient condition in case B, exactly: 2 (a/2)^3 = 2 n^(-1/2) for a = 2 n^(-1/6); a <= 1 iff n >= 64
for n in (64, 1000, 533000):
    a = 2*mpf(n)**(-mpf(1)/6)
    assert abs(2*(a/2)**3 - 2/sqrt(mpf(n))) < mpf(10)**(-35) and a <= 1 + mpf(10)**(-35)
    assert abs(sqrt(mpf(n))*a - 2*cbrt(mpf(n))) < mpf(10)**(-30)

# monotonicity.  B: derivative of log((2x-4)) with x = n^(1/3), t = log n:
#   d/dt log(2 e^(t/3) - 4) = (1/3) * x/(x-2) >= 1/3   and   d/dt (1/2) log(1+t) = 1/(2(1+t)) < 1/3 for t > 1/2.
#   So qB is increasing for n >= 9 (x > 2).
# A: qA > 0 needs sqrt(n) > 8 L; d/dt log(sqrt(n)/(2L) - 4) >= 1/2 - 1/L, minus 1/(2L): positive for L > 3, that is n > e^2.
prev = None
for n in list(range(9, 3000)) + [int(1.1**k) for k in range(90, 220)]:
    v = qB(n)
    if prev is not None: assert v > prev, n
    prev = v

nB = first(qB, 64, 10**7)
nA = first(qA, 10**4, 10**9)
print("case A: first n with bound > 1:", nA, " log(n 4^(n+1)) =", mp.nstr(logd(nA), 8))
print("case B: first n with bound > 1:", nB, " log(n 4^(n+1)) =", mp.nstr(logd(nB), 8))
# for log d >= 8*10^5 the largest n with n 4^(n+1) <= d
D = mpf(8)*10**5
lo, hi = 1, 10**7
while hi - lo > 1:
    m = (lo + hi)//2
    if logd(m) <= D: lo = m
    else: hi = m
print("log d = 8*10^5: largest n with n 4^(n+1) <= d is", lo, " bound there:", mp.nstr(qB(lo), 6))
D = mpf(6)*10**7
lo, hi = 1, 10**9
while hi - lo > 1:
    m = (lo + hi)//2
    if logd(m) <= D: lo = m
    else: hi = m
print("log d = 6*10^7: largest n is", lo, " bound (4.2) there:", mp.nstr(qA(lo), 6))
