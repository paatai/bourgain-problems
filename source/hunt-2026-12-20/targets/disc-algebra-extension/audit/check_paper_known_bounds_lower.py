# Audit of the paper p027 (sha256 f1f1e1cf...). A contradiction with the known upper bounds C||T|| log rank(T) and
# C||T|| log(pi_2(T)/||T||) would need a SMALL rank or a SMALL 2-summing norm of w_n. So we need lower bounds for both.
# rank(w_n) = number of k >= 0 with rhohat(k) != 0 (deg rho < N/3, so the values on G_n determine rho*f).
# pi_2(w_n) >= S_n := (sum_{k>=0} |rhohat(k)|^2)^{1/2}: average a Pietsch measure over G_n and test f = sum_{k>=0} conj(rhohat(k)) z^k.
# I_m is computed exactly: nu 2^(m+1) I_m is an integer.
from math import comb, log, sqrt


def J(m, nu):                                  # integer nu 2^(m+1) |I_m| up to the sign
    if m % 2 == 0:
        return 0
    f = lambda k: max(0, nu - abs(k))
    return sum(comb(m, r) * (-1) ** r * (f(m - 2 * r + nu) - f(m - 2 * r - nu))
               for r in range(m + 1) if abs(m - 2 * r) <= 2 * nu)


def nu_of(n):
    nu = 1
    while 4 ** nu < n:
        nu += 1
    return nu


zeros = {nu: [m for m in range(nu + 1, 801) if m % 2 and J(m, nu) == 0] for nu in range(1, 7)}
print("odd m in (nu, 800] with I_m = 0, for nu = 1..6:", zeros)
for nu in range(1, 7):
    assert abs(J(1, nu)) * 2 * nu == nu * 4 and all(J(m, nu) == 0 for m in range(2, nu + 1))
print("I_1 = 1/(2 nu) and I_m = 0 for 2 <= m <= nu: ok for nu = 1..6")
print("%6s %3s %12s %14s %12s %24s %20s" % ("n", "nu", "log rank", "log rank / n", "log S_n", "1/(6nu)-4/(3 sqrt n)", "(3.5): lower bound"))
for n in (10, 50, 100, 200, 400, 800):
    nu = nu_of(n)
    cnt = lambda m: comb(n, m) * comb(m, (m - 1) // 2) * (m - 1) // (2 * m)
    rank = sum(cnt(m) for m in range(3, n + 1, 2) if m > nu and J(m, nu) != 0)
    # S_n^2 = sum cnt(m) (2^(1-m) |I_m|)^2 with |I_m| = |J|/(nu 2^(m+1)): common denominator nu^2 16^n
    num = sum(cnt(m) * J(m, nu) ** 2 * 16 ** (n - m) for m in range(3, n + 1, 2) if m > nu)
    logS = (log(num) - 2 * log(nu) - n * log(16)) / 2
    print("%6d %3d %12.3f %14.4f %12.3f %24.4f %20.4f" % (n, nu, log(rank), log(rank) / n, logS,
          1 / (6 * nu) - 4 / (3 * sqrt(n)), (sqrt(n) / (2 * nu) - 4) / 3))
f35 = lambda n: sqrt(n) / (2 * (1 + log(n))) - 4
f42 = lambda n: f35(n) - 42 * sqrt(1 + log(n))
def first(f, a, b):                            # f(a) <= 0 < f(b), f increasing on [a, b]
    while b - a > 1:
        c = (a + b) // 2
        a, b = (a, c) if f(c) > 0 else (c, b)
    return b
print("(3.5) positive from n =", first(f35, 100, 10 ** 6), "; max of f35 for n <= 100:", max(f35(n) for n in range(1, 101)))
m = first(f42, 10 ** 4, 10 ** 10)
print("(4.2) gives more than 1 from n =", m, ", log(n 4^(n+1)) =", log(m) + (m + 1) * log(4), "; max of f42 for n <= 10^4:", max(f42(n) for n in range(1, 10 ** 4 + 1)))

# Closed formula (derived by hand: the m-th difference of a piecewise linear function). With D(a) = sum_r (-1)^r C(m,r) (m-2r-a)_+
# one has nu 2^(m+1) I_m = +-2(2 D(nu) - D(2 nu)), and D(a) = 2(-1)^R C(m-2,R), R = (m-a)/2 - 1, for a = m mod 2,
# D(a) = (D(a-1) + D(a+1))/2 otherwise. This gives |D(2 nu)| < |2 D(nu)|, so I_m != 0 for every odd m > nu, and the lower bounds
#   nu odd:  |I_m| >= (8/(3 nu)) 2^(-m) C(m-2, (m-2-nu)/2);
#   nu even: |I_m| >= 4 nu 2^(-m) C(m-2, (m-1-nu)/2) / ((m-1+nu)(m-1+2 nu)).
# For m near n/3 and nu of order log n they are at least c n^(-C). So log S_n = (n/2) log(3/2) + O(log n), log rank = n log 3 + O(log n).
from fractions import Fraction as F


def Dsum(m, a):
    return sum((-1) ** r * comb(m, r) * max(0, m - 2 * r - a) for r in range(m + 1))


def Dcl(m, a):
    if (m - a) % 2:
        return F(Dcl(m, a - 1) + Dcl(m, a + 1), 2)
    R = (m - a) // 2 - 1
    return 2 * (-1) ** R * comb(m - 2, R) if R >= 0 else 0


for nu in range(1, 13):
    for m in range(nu + 1, 202):
        if m % 2 == 0:
            continue
        assert Dsum(m, nu) == Dcl(m, nu) and Dsum(m, 2 * nu) == Dcl(m, 2 * nu)
        assert abs(J(m, nu)) == 2 * abs(2 * Dcl(m, nu) - Dcl(m, 2 * nu)) and abs(Dcl(m, 2 * nu)) < abs(2 * Dcl(m, nu))
        I = F(abs(J(m, nu)), nu * 2 ** (m + 1))
        low = F(8 * comb(m - 2, (m - 2 - nu) // 2), 3 * nu * 2 ** m) if nu % 2 else F(4 * nu * comb(m - 2, (m - 1 - nu) // 2), 2 ** m * (m - 1 + nu) * (m - 1 + 2 * nu))
        assert I >= low > 0, (nu, m, I, low)
print("closed formula for I_m, I_m != 0 and its lower bound: ok for nu = 1..12 and all odd m with nu < m <= 201")
