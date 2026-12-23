"""Auditor's check of every numerical inequality in Section 4 (Theorem A) and in the isotropic version of
Theorem B, for ALL d >= 2049.

Set R8 := 8^r.  By the choice r = floor(log_8(sqrt(d)/12)):  1 <= R8 <= sqrt(d)/12, i.e. 144*64^r <= d < 144*64^(r+1).
eps = 2^(-r-1), rho = 4^r.  Everything below is either exact in integers at the worst d of each r-block (the smallest d;
monotonicity in d is stated), or an interval-arithmetic value at d = 2049 plus a sign of a derivative.
"""
from fractions import Fraction as F
from math import comb, isqrt
from mpmath import iv, mp, mpf

iv.dps = 40


def lo(x):
    return x.a


def hi(x):
    return x.b


ok = []


def rec(name, cond):
    ok.append((name, bool(cond)))
    print(("ok   " if cond else "FAIL ") + name)


# blocks: r = 0..60, smallest d in the block
blocks = [(r, max(2049, 144 * 64 ** r)) for r in range(0, 61)]

# --- Step 1 -------------------------------------------------------------------------------------------------
rec("r >= 0 for d >= 2049 (12^2 = 144 <= d)", 144 <= 2049)
rec("3 k_s^2 <= d for s <= r (k_r = 8^r)", all(3 * 64 ** r <= d for r, d in blocks))
rec("4 k_(s-1) = k_s/2 is an integer >= 4 for s >= 1", 8 % 2 == 0)
rec("(2d+1)^(k/2) <= (3d)^(k/2) <= (d/k)^k  <=>  3k^2 <= d; exact N(d,k/2) <= C(d,k) at k=8,64,512, smallest admissible d",
    all(sum(2 ** j * comb(d, j) * comb(k // 2, j) for j in range(k // 2 + 1)) <= comb(d, k)
        for k, d in ((8, 144 * 64), (64, 144 * 64 ** 2), (512, 144 * 64 ** 3))))
rec("kappa~(2^s K) = k_s/d <= d^(-1/2): k_r^2 <= d", all(64 ** r <= d for r, d in blocks))
# r+1 >= c log d : on the block, d < 144*64^(r+1)
c = min(iv.mpf(r + 1) / iv.log(iv.mpf(144 * 64 ** (r + 1))) for r, _ in blocks)
print("     inf over blocks r<=60 of (r+1)/log(d) >=", lo(c), " (limit 1/log 64 =", 1 / mp.log(64), ")")
rec("r+1 >= 0.1 log d on all blocks (block r: (r+1)/(log 144 + (r+1) log 64) is increasing in r)", lo(c) > mpf('0.1'))

# --- Step 2 -------------------------------------------------------------------------------------------------
rec("rho/eps = 2*8^r <= sqrt(d)/6  <=> 144*64^r <= d", all(4 * 64 ** r * 36 <= d for r, d in blocks))
g0 = iv.mpf(3) / 16 * iv.sqrt(12)
print("     (F1): sqrt(d) g(0) >= (3/16) sqrt(12) =", g0)
rec("(F1) section volume >= 0.6", lo(g0) > mpf('0.6'))
# the true value: Irwin-Hall density at 0 times sqrt(d)
vals = []
for d in range(2, 61):
    g = F(sum((-1) ** k * comb(d, k) * F(d - 2 * k, 2) ** (d - 1) for k in range(d // 2 + 1)))
    fac = 1
    for i in range(2, d):
        fac *= i
    g = g / fac
    vals.append((g * g * d >= 1))
rec("(F1) exact control, d = 2..60: central section of the unit cube orthogonal to (1,...,1) has volume >= 1", all(vals))
rec("|K_1| >= eps^d: 1.2 * 2^d >= d^(3/2) for all d >= 2 (checked 2..64, then ratio grows)",
    all(F(36, 25) * 4 ** d >= d ** 3 for d in range(2, 65)))
two_pi_e = 2 * iv.pi * iv.e
rec("(d/(d+2))/(2 pi e) >= 1/35 for d >= 2 (increasing in d)", lo(iv.mpf(2) / 4 / two_pi_e) > hi(1 / iv.mpf(35)))
rec("16^r < d/(140*4^r): 140*64^r < d (d >= 144*64^r)", all(140 * 64 ** r < d for r, d in blocks))
rec("max(2^r, d eps^2) = d eps^2: 4*8^r <= d", all(4 * 8 ** r <= d for r, d in blocks))
rec("rho/d <= eps/4: rho/(eps d) <= 1/(6 sqrt d) <= 1/4", 36 * 2049 >= 16)
eta = iv.mpf(1) / 4 + iv.mpf(1) / 100 + 1 / (6 * iv.sqrt(iv.mpf(2049)))
print("     eta/eps <=", hi(eta))
rec("eta <= 0.3 eps", hi(eta) < mpf('0.3'))
ex = 2 * iv.sqrt(iv.mpf(2) / 3)
print("     2 sqrt(2/3) =", ex)
rec("2 sqrt(d rho/eta) <= 1.64 d^(3/4)", hi(ex) < mpf('1.64'))
D = iv.mpf(2049)
G = iv.log(50) - iv.log(D) / 2 + D * iv.log(iv.mpf(6) / 10) + iv.mpf('1.64') * iv.exp(iv.log(D) * 3 / 4) - iv.log(iv.mpf(6) / 10)
print("     log of (50/sqrt d) 0.6^d exp(1.64 d^(3/4)) / 0.6 at d=2049:", G)
der = iv.log(iv.mpf(6) / 10) + iv.mpf('1.23') * iv.exp(-iv.log(D) / 4)
print("     derivative bound log 0.6 + 1.23 d^(-1/4) at d=2049:", der)
rec("|W_0| <= 0.6 eps^(d-1) at d = 2049 and the exponent decreases for d >= 2049", hi(G) < 0 and hi(der) < 0)
# smallest d for which this particular inequality holds (information only)
d0 = next(d for d in range(2, 5000) if all(
    mp.log(50) - mp.log(e) / 2 + e * mp.log(mpf('0.6')) + mpf('1.64') * mpf(e) ** 0.75 - mp.log(mpf('0.6')) < 0 for e in range(d, d + 40)))
print("     (information) that inequality holds from d =", d0)
rec("d^2 eps^2/2048 > d eps^2  <=>  d > 2048", 2049 > 2048)
rec("P(|phi| <= y0) <= 16 y0/(d eps) = 1/2 at y0 = d eps/32", F(16, 32) == F(1, 2))

# --- isotropic version of Theorem B: r = floor(sqrt(d)/12), eps = 1/2, rho = r/t_r <= r ------------------------
rB = lambda d: isqrt(d // 144)
test = list(range(2049, 6000)) + [144 * k * k + e for k in range(4, 2000) for e in (-1, 0, 1) if 144 * k * k + e >= 2049]
rec("r <= (d+1)/3, 2r <= sqrt(d)/6, r^2 < d/140, r <= d/4, r >= 3 (all consequences of 144 r^2 <= d)",
    all(3 * rB(d) <= d + 1 and 144 * rB(d) ** 2 <= d and 140 * rB(d) ** 2 < d and 4 * rB(d) <= d and rB(d) >= 3 for d in test))
print("ALL OK" if all(v for _, v in ok) else "SOME FAIL")
