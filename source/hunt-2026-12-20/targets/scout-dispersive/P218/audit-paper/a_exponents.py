"""Exact check (rational arithmetic, sympy) of the exponents printed in
p218-eigenvalues-anderson-model-nonresonance.tex.  Audit of the written paper.
Every line prints OK or FAIL.  No floating point numbers are used for a decision.
"""
from fractions import Fraction as F
from itertools import product
import sympy as sp

bad = 0


def check(name, cond):
    global bad
    if not cond:
        bad += 1
    print(("OK   " if cond else "FAIL ") + name)


m, nu = sp.symbols("m nu", positive=True)

# ---------------------------------------------------------------- Lemma 16
print("--- Lemma 16 (cube)")
# number of parameters 2q = 2m(2+2dL0^{d-1}) <= 8dm r^{d-1}S^{d-1};
# exponent nu S^d/16 - 2q >= 1 for nu S >= 144 d m r^{d-1};  L0 = rS <= C m^{d+1}
ok_q = ok_e = ok_L = True
worst = 0
for d in range(1, 5):
    for mm in list(range(1, 13)) + [25, 60, 200]:
        r0 = (mm + 2) // 2          # ceil((m+1)/2)
        r = 2 * r0 + 1
        assert r <= mm + 3 and 2 * r0 >= mm + 1 and 2 * r0 - 1 <= mm + 1
        for v in (F(1, 100), F(1, 7), F(1, 2), F(1)):
            S = -(-(144 * d * mm * r ** (d - 1)) // v)      # smallest integer
            S = int(S)
            L0 = r * S
            q = mm * (2 + 2 * d * L0 ** (d - 1))
            ok_q &= 2 * q <= 8 * d * mm * r ** (d - 1) * S ** (d - 1)
            ok_e &= v * F(S) ** d / 16 - 2 * q >= 1
            ratio = F(L0) / F(mm) ** (d + 1) * v
            worst = max(worst, ratio)
            ok_L &= L0 >= mm + 2
check("2q <= 8dm r^(d-1) S^(d-1)", ok_q)
check("exponent nu S^d/16 - 2q >= 1", ok_e)
check("L0 >= m+2 (Lipschitz constant uses m <= L0)", ok_L)
print("     max of nu L0/m^(d+1) over the tested d <= 4, m <= 200:", worst, "(finite, attained at m = 1)")
# (zeta/eta3)^{1/4} <= e^{Cm^2} zeta^{nu/8}: 1-1/(1+nu) = nu/(1+nu) >= nu/2 for nu <= 1
check("nu/(1+nu) >= nu/2 for 0<nu<=1", sp.simplify(nu / (1 + nu) - nu / 2 - nu * (1 - nu) / (2 * (1 + nu))) == 0)

# ---------------------------------------------------------------- Proposition 20
print("--- Proposition 20 (linear forms, finite volume)")
# h_* = n^{-1}(n^{-2}u)^{2+nu},  kappa = ((Cn)^{-m}u)^{1+2nu}
n_h = sp.expand(-(1 + 2 * (2 + nu)))
u_h = 2 + nu
n_k = sp.expand(-m * (1 + 2 * nu))
u_k = 1 + 2 * nu
check("1/(h_* kappa) = n^{5+2nu+m(1+2nu)} u^{-3-3nu}",
      sp.expand(-(n_h + n_k) - (5 + 2 * nu + m * (1 + 2 * nu))) == 0 and sp.expand(u_h + u_k - (3 + 3 * nu)) == 0)
check("probability of (1): n * n * (n h_*)^{1/(2+nu)} = u",
      sp.simplify(2 + (n_h + 1) / (2 + nu)) == 0 and sp.simplify(u_h / (2 + nu)) == 1)
check("probability of (2): (1+2nu)(1-nu) >= 1 iff nu <= 1/2",
      sp.factor((1 + 2 * nu) * (1 - nu) - 1) == sp.factor(nu * (1 - 2 * nu)))
okn = oku = okn2 = True
for v in [F(i, 200) for i in range(1, 101)]:
    for mm in range(1, 40):
        lhs = (5 + 2 * v + mm * (1 + 2 * v)) * (1 + v)
        okn &= lhs <= (mm + 5) * (1 + 4 * v)
        okn2 &= mm + (mm + 5) * (1 + 4 * v) == 2 * mm + 5 + 4 * v * (mm + 5)
        oku &= (3 + 3 * v) * (1 + v) <= 3 + 9 * v
check("n-exponent of 1/zeta_0 at most (m+5)(1+4nu), nu <= 1/2", okn)
check("total n-exponent m+(m+5)(1+4nu) = 2m+5+4nu(m+5)", okn2)
check("u-exponent (3+3nu)(1+nu) <= 3+9nu", oku)

# ---------------------------------------------------------------- Theorem 3 (iv), (i), (ii)
print("--- Theorem 3")
s = sp.symbols("s", positive=True)
# (iv): u = X^s, X = n^beta eta:  X u^{1-1/s} = X^{s}
check("(iv) X * (X^s)^{1-1/s} = X^s", sp.simplify(1 + s * (1 - 1 / s) - s) == 0)
okiv = True
for mm in range(1, 30):
    for ss in [F(1, 4) - F(1, 10 ** j) for j in range(2, 7)] + [F(1, 9), F(1, 5)]:
        for extra in (F(1), F(1, 10), F(1, 1000)):
            beta = 2 * mm + 5 + extra
            v = min(F(1, 2), (1 / ss - 4) / 9, extra / (4 * (mm + 5)))
            okiv &= v > 0 and 3 + 9 * v <= 1 / ss - 1 and 2 * mm + 5 + 4 * v * (mm + 5) <= beta
check("(iv) a choice of nu exists for every s<1/4 and beta>2m+5", okiv)
v = F(1, 2)
check("(ii) at nu=1/2: n^{4m+15}, u^{-7.5} >= u^{-8}",
      all(2 * mm + 5 + 4 * v * (mm + 5) == 4 * mm + 15 for mm in range(1, 50)) and 3 + 9 * v == F(15, 2))
# (i): the condition tau_* > d(2m+5): choose nu with d beta < tau_*, then nu' small
oki = True
for d in range(1, 5):
    for mm in range(1, 12):
        for case in (0, 1):
            if case == 1 and mm < 3:
                continue
            b = mm if case == 0 else mm - 2
            for e1, e2, ss in product((F(1), F(1, 50)), (F(1), F(1, 50)), (F(1, 5), F(1, 4) - F(1, 10 ** 4))):
                tau = b - 1 + e1
                taus = d * (2 * mm + 5) + e2
                v = min(F(1, 2), (1 / ss - 4) / 18, e2 / (8 * d * (mm + 5)))
                beta = 2 * mm + 5 + 4 * v * (mm + 5)
                s1 = 1 / (4 + 9 * v)
                vp = min((tau - b + 1) / (2 * beta), (taus - d * beta) / (2 * beta), (1 - ss / s1) / beta) / 1
                oki &= v > 0 and vp > 0 and ss < s1 and d * beta < taus
                oki &= -(tau - b + 1) + beta * vp < 0 and -(taus - d * beta) + beta * vp < 0
                oki &= s1 * (1 - beta * vp) >= ss
                oki &= beta >= 2 and b - 1 - tau >= -tau - 1      # n^2 zeta <= C q
check("(i) all exponents summable for tau>b-1, tau_*>d(2m+5), s<1/4 (b=m and b=m-2)", oki)
# (ii) bookkeeping: 2^m <= (2M)^m,  2M <= 4|k|(1+X),  4^m <= e^{2 m^{d+1} log(m+1)}
check("(ii) 4^m <= (m+1)^(2 m^2) (d=1, the worst case)", all(4 ** mm <= (mm + 1) ** (2 * mm * mm) for mm in range(1, 60)))
check("(ii) sum over m and dyadic M of 4g 2^-m/M is 8g", F(4) * sum(F(1, 2 ** i) for i in range(1, 400)) * sum(F(1, 2 ** i) for i in range(0, 400)) <= 8)
# m log Z = m log m + m log(Z/m) <= m log m + Z <= 2Z needs m log m <= m^{d+1} log(m+1): m^m <= (m+1)^{m^2}
check("(ii) m log m <= m^2 log(m+1) (d=1, the worst case), so m log Z <= 2Z", all(mm ** mm <= (mm + 1) ** (mm * mm) for mm in range(1, 60)))
# (ii) the constant: 8 g^{1/A} <= C g^{1/C} and the smaller event, with C = 3A+8
check("(ii) C=3A+8: C>=8, C>=A, C>=3A", all(3 * A + 8 >= max(8, A, 3 * A) for A in range(1, 1000)))

# ---------------------------------------------------------------- (6.1), Theorem 4
print("--- (6.1) and Theorem 4")
ok61 = ok43 = True
for mm in range(1, 30):
    for j in range(1, 7):
        ss = F(1, mm * mm + mm + 1) * (1 - F(1, 10 ** j))
        v = F(1, 2)
        while not (mm * (1 + v) * (mm + 1 + 2 * mm * v) <= 1 / ss - 1 and mm * (1 + v) * (3 + v) <= 3 * mm + 1):
            v /= 2
            assert v > F(1, 10 ** 12)
        # (i): h = 1/n, kappa = u: exponent of n m(1+nu)(3+nu) <= 3m+1; of u: m(1+nu)(2+nu+m-1) <= 1/s-1
        ok61 &= mm * (1 + v) * (2 + v + mm - 1) <= 1 / ss - 1
        # infinite volume: kappa = u^{1+2nu}: 2+nu+(1+2nu)(m-1) <= m+1+2 m nu
        ok43 &= 2 + v + (1 + 2 * v) * (mm - 1) <= mm + 1 + 2 * mm * v
        ok43 &= (1 + 2 * v) * (1 - v) >= 1
check("(6.1) solvable for every s<1/(m^2+m+1); u-exponent in Theorem 4(i)", ok61)
check("u-exponent for kappa=u^{1+2nu} (Section 7) covered by (6.1); kappa^{1-nu}<=u", ok43)
check("Theorem 4(ii): m + 3m+1 = 4m+1", all(mm + 3 * mm + 1 == 4 * mm + 1 for mm in range(1, 9)))

# ---------------------------------------------------------------- Theorem 5 (iii), Prop. 6
print("--- Theorem 5(iii), Proposition 6")
ok5 = okold = True
for d in range(1, 6):
    for mm in range(1, 15):
        t0 = d * mm * (mm * mm + mm + 1)
        for e in (F(1), F(1, 100), F(1, 10 ** 5)):
            taus = t0 + e
            # an s<1/(m^2+m+1) with s tau_* > dm must exist, and none if tau_* = t0
            ss = (F(d * mm) / taus + F(1, mm * mm + mm + 1)) / 2
            ok5 &= ss < F(1, mm * mm + mm + 1) and ss * taus > d * mm
        okold &= t0 < d * mm ** 3 + d * mm ** 2 + (4 * d + 3) * mm
check("(iii) s tau_*>dm possible with s<1/(m^2+m+1) iff tau_*>dm(m^2+m+1)", ok5)
check("     this is weaker than the audited condition dm^3+dm^2+(4d+3)m", okold)
check("Prop 6: tau_r = 2dr(4r^2+2r+1)+1 > dm'(m'^2+m'+1) for m'<=2r",
      all(2 * d * r * (4 * r * r + 2 * r + 1) + 1 > d * k * (k * k + k + 1) for d in range(1, 6) for r in range(1, 20) for k in range(1, 2 * r + 1)))
check("Prop 6 with Theorem 3(i): d(4r+5)+1 > d(2m'+5) for m'<=2r",
      all(d * (4 * r + 5) + 1 > d * (2 * k + 5) for d in range(1, 6) for r in range(1, 20) for k in range(1, 2 * r + 1)))
check("(iv) |k'| >= (1+|k|)/2 for (k,s1,s2) != 0",
      all(max(k, t) >= F(1 + k, 2) for k in range(0, 50) for t in range(0, 3) if (k, t) != (0, 0)))
print("     comparison for m = 1: Theorem 5 needs tau_*>3d, Theorem 3 needs tau_*>7d; for m >= 2:")
print("     ", [(mm, mm * (mm * mm + mm + 1), 2 * mm + 5) for mm in range(1, 6)], "(m, coefficient of d in Thm 5, in Thm 3)")
check("DHP comparison: 1/(m^2+m+1) > 1/(2m(m+1)) for m>=2", all(F(1, mm * mm + mm + 1) > F(1, 2 * mm * (mm + 1)) for mm in range(2, 60)))

# ---------------------------------------------------------------- Theorem 7
print("--- Theorem 7")
ok7 = True
for p in range(1, 5):
    for M in range(1, 12):
        K = max(1, -(-M // (2 * p)))
        ok7 &= 2 * p * (K + 1) + 1 - M >= 2 * p + 1
        for N in range(1, 12):
            K3 = -(-(N + 2 * M) // (2 * p))
            ok7 &= 2 * p * (K3 + 1) + 1 >= N + 1                                 # residual, room for the constant
            ok7 &= 2 * p + 2 * p * (K3 + 1) + 1 - 2 * M >= N + 2 * p + 1           # first term of the comparison
            ok7 &= 2 * p * (K3 + 1) + 1 - M >= N + 2 * p + 1                       # second term
check("(i), (iii): powers of delta", ok7)
# (ii): lam = lam0 [y]^{-sigma'} is the worst case.  Exponents of lam0^{1/2p}, [y], C4R0 are followed exactly.
ok72 = True
for p in range(1, 5):
    for M in range(1, 9):
        for Sg in (F(3), F(17, 2), F(100)):                 # Sg = sigma_* + A_0 + 1
            sigp = 2 * p * (M + 1) * Sg
            # delta <= lam^{1/2p} [y]^{Sg} (C4R0):  exponent of [y]
            ok72 &= -sigp / (2 * p) + Sg == -M * Sg and -M * Sg <= 0
            # delta^{M1} <= lam^{M+1} ([y]^{Sg}C4R0)^{2p(M+1)} <= lam^M  iff  lam <= [y]^{-sigma'}(C4R0)^{-2p(M+1)}
            ok72 &= 2 * p * (M + 1) * Sg == sigp
check("(ii): delta <= delta_0 [y]^{-M(sigma_*+A_0+1)} and delta^{M_1} <= |lam|^M", ok72)
check("(ii): powers of [y]: A_0 + (A_0+1) = 2A_0+1", all(a + a + 1 == 2 * a + 1 for a in range(5)))
# Prop. 27: degrees
okd = True
for p in range(1, 5):
    for K in range(1, 6):
        for k in range(1, K + 1):
            okd &= all((2 * p * (k - j) + 1) - 1 + (2 * p * j + 1) == 2 * p * k + 1 for j in range(1, k))
        okd &= min(2 * p * l + 2 * p * j + 1 for l in range(K + 1) for j in range(1, K + 1) if l + j > K) == 2 * p * (K + 1) + 1
check("Prop 27: degrees of the kernels and of the remainder", okd)

print("number of failures:", bad)
