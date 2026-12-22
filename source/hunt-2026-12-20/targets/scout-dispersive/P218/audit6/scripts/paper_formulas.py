"""Machine checks of formulas of the printed paper (version 16:09, sha256 cb08af3a...).
Written by the referee from the PDF only.  Part A and C are exact, part B is floating point.

A  all inequalities between exponents and constants, exact rationals, p = 1..60
B  the homological operators L_0..L_5: {N,F} computed from the bracket (5.1) by automatic
   differentiation of polynomials with random Hermitian Q, compared with -i e^{ik theta} L F
C  second derivatives of Z_1 in (3.12): the numbers p, p(p+1) in (10.3), (10.4), (10.7), and 2 lambda T_nm,
   lambda T_nn for p = 1
"""
from fractions import Fraction as F
import itertools, math, random, cmath

# ---------------------------------------------------------------- A
bad = []
def chk(name, cond, p):
    if not cond: bad.append((name, p))

J = 999
io = F(1, J + 1)
for p in range(1, 61):
    M = (J + 1) * p + 1
    rp = (J + 1) ** 2 * p + 1
    a = F(1, 32 * rp)                      # in units of mu
    ka = 4 * a * (M - 1)
    chk("kappa = 4ap/iota", ka == 4 * a * p / io, p)
    chk("kappa <= mu/8", ka <= F(1, 8), p)
    chk("largest index J+(J+1)J gives r <= r_+", (J + (J + 1) * J) * p + 1 <= rp, p)
    chk("(3.8): 2a <= mu/(16 r_+)", 2 * a <= F(1, 16 * rp), p)
    chk("Lemma 10: 4a <= mu/(8 r_+)", 4 * a <= F(1, 8 * rp), p)
    chk("4a/kappa = iota/p", 4 * a / ka == io / p, p)
    chk("4a < mu/16, 4a(p-1) < mu/16", 4 * a < F(1, 16) and 4 * a * (p - 1) < F(1, 16), p)
    chk("mu/4 >= kappa >= 5kappa/24", F(1, 4) >= ka >= 5 * ka / 24, p)
    chk("delta^2 = beta_0^{2/(2M-1)} >= beta_0^{iota/p}", F(2, 2 * M - 1) <= io / p, p)
    # (5.5)
    chk("w_n^2: 12 iota/(5p) <= 3 iota", F(12, 5) * io / p <= 3 * io, p)
    chk("eta_s: 24 iota/(5p)+iota/p <= 6 iota/p", F(24, 5) * io / p + io / p <= 6 * io / p, p)
    chk("rho eta: 9 iota+6 iota/p <= 15 iota", 9 * io + 6 * io / p <= 15 * io, p)
    # Lemma 11
    g = F(1, 200 * 3 ** p * math.factorial(p + 1))
    chk("(1-gamma)^{p+1} >= 0.99", (1 - g) ** (p + 1) >= F(99, 100), p)
    chk("(4.4): p(p+1)! 3^p gamma = p/200", math.factorial(p + 1) * 3 ** p * g == F(1, 200), p)
    chk("2*3^{p-1}+1 <= 3^p", 2 * 3 ** (p - 1) + 1 <= 3 ** p, p)
    chk("2^p <= 3^p (case F)", 2 * 2 ** (p - 1) <= 3 ** p, p)
    chk("1/200+1/100 <= 1/32", F(1, 200) + F(1, 100) <= F(1, 32), p)
    chk("0.99-0.01 >= 1/2, 1/2-3/32 >= 1/4", F(98, 100) >= F(1, 2) and F(1, 2) - F(3, 32) >= F(1, 4), p)
    chk("good => dominant: 8(p+1)gamma <= 1/50 <= 0.99", 8 * (p + 1) * g <= F(1, 50), p)
    chk("Lemma 18: 1/2-6/32 >= 1/4", F(1, 2) - F(6, 32) >= F(1, 4), p)
    # Section 7, 8
    chk("(2M-1) iota = 2p+iota", (2 * M - 1) * io == 2 * p + io, p)
    chk("beta_0^{3/5} <= delta^{2p+1}", F(3, 5) * (2 * M - 1) >= 2 * p + 1, p)
# exponents without p
chk("(6.3)", F(1, 4) - 3 * io > F(1, 4) - 4 * io and F(1, 4) - 18 * io > F(1, 4) - 19 * io, 0)
chk("(6.4)", 1 - 24 * io > 1 - 25 * io and F(1, 4) - 13 * io > F(1, 4) - 14 * io, 0)
chk("rho = alpha beta^iota", 9 * io == 8 * io + io, 0)
chk("added term in P': 3/4-8 iota > 0", F(3, 4) - 8 * io > 0, 0)
chk("F^[1]: 2 iota+8 iota <= 10 iota; F^[2]: 11 iota < 12 iota", 2 * io + 8 * io <= 10 * io and 3 * io + 8 * io < 12 * io, 0)
chk("flow stays inside: 1-12i-(3/4+3i) > 0", 1 - 12 * io - (F(3, 4) + 3 * io) > 0, 0)
chk("Phi-id: 1-12i-3/8-3i = 5/8-15i > 3/5", 1 - 12 * io - F(3, 8) - 3 * io == F(5, 8) - 15 * io > F(3, 5), 0)
chk("Phi-id: other components", min(1 - 19 * io, 1 - 27 * io) > F(5, 8) - 15 * io, 0)
chk("DPhi-1: 3/5-3/8 = 9/40 > 1/5", F(3, 5) - F(3, 8) == F(9, 40) > F(1, 5), 0)
chk("(6.13): 12 iota < 14 iota", 12 * io < 14 * io and 13 * io < 14 * io, 0)
chk("cubic part: 3*(3/8)*(1/5) = 9/40 > 1/5", 3 * F(3, 8) * F(1, 5) == F(9, 40) > F(1, 5), 0)
chk("E: 3/4+1-13i > 3/2", F(3, 4) + 1 - 13 * io > F(3, 2), 0)
chk("bracket, first part", 2 - 28 * io > F(5, 4) - 17 * io, 0)
chk("bracket, second part: 2-13i-3/4-3i > 5/4-17i, 1/4-17i > 1/5", 2 - 13 * io - F(3, 4) - 3 * io > F(5, 4) - 17 * io and F(1, 4) - 17 * io > F(1, 5), 0)
chk("Step 6(b): 5/12(1-14i)+3/4 > 1.1", F(5, 12) * (1 - 14 * io) + F(3, 4) > F(11, 10), 0)
chk("Step 6(c), start: 3/2 > 6/5", F(3, 2) > F(6, 5), 0)
chk("Section 7: 1/4-15i > 6i, 8i-6i > i", F(1, 4) - 15 * io > 6 * io and 2 * io > io, 0)
chk("8.2: 1-16i > 8i", 1 - 16 * io > 8 * io, 0)
chk("8.3: 5/8-3i > 3/5, 1-15i > 3/5", F(5, 8) - 3 * io > F(3, 5) and 1 - 15 * io > F(3, 5), 0)
print("A: violated inequalities:", bad if bad else "none", "(p = 1..60)")

# strips: 1/2 < varsigma
s = sum(5 / (20 * (n + 1) ** 2) for n in range(10 ** 6))
print("A: sum of 5 sigma_nu = %.6f, pi^2/24 = %.6f < 1/2" % (s, math.pi ** 2 / 24))

# ---------------------------------------------------------------- B
# polynomials in (z_1..z_N, zt_1..zt_N) times e^{ik theta}, one common k; y-dependence is frozen (d/dy terms of
# <zt,Qz> give the term E of (6.9) and are not tested here)
random.seed(1)
def rnd(): return complex(random.gauss(0, 1), random.gauss(0, 1))
def bracket_modes(N_, dN, dF):
    # -i sum_n (dN/dz_n dF/dzt_n - dN/dzt_n dF/dz_n)
    n = N_
    return -1j * sum(dN[i] * dF[n + i] - dN[n + i] * dF[i] for i in range(n))
mx = 0.0
for trial in range(200):
    n = random.randint(1, 4)
    Q = [[0] * n for _ in range(n)]
    for i in range(n):
        Q[i][i] = random.gauss(0, 1)
        for j in range(i):
            Q[i][j] = rnd(); Q[j][i] = Q[i][j].conjugate()
    kw = random.gauss(0, 1)                                   # k.omega
    z = [rnd() for _ in range(n)]; zt = [rnd() for _ in range(n)]
    dN = [sum(zt[i] * Q[i][m] for i in range(n)) for m in range(n)] + [sum(Q[i][m] * z[m] for m in range(n)) for i in range(n)]
    QT = [[Q[j][i] for j in range(n)] for i in range(n)]
    mul = lambda A, B: [[sum(A[i][l] * B[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
    quad = lambda u, X, v: sum(u[i] * X[i][j] * v[j] for i in range(n) for j in range(n))
    # {N,F} = -omega.dF/dtheta + modes ;  dF/dtheta_s = i k_s F
    # degree 1
    f = [rnd() for _ in range(n)]
    Fv = sum(f[i] * z[i] for i in range(n)); dF = f + [0] * n
    lhs = -1j * kw * Fv + bracket_modes(n, dN, dF)
    L = [kw * f[i] - sum(QT[i][j] * f[j] for j in range(n)) for i in range(n)]
    mx = max(mx, abs(lhs + 1j * sum(L[i] * z[i] for i in range(n))))
    Fv = sum(f[i] * zt[i] for i in range(n)); dF = [0] * n + f
    lhs = -1j * kw * Fv + bracket_modes(n, dN, dF)
    L = [kw * f[i] + sum(Q[i][j] * f[j] for j in range(n)) for i in range(n)]
    mx = max(mx, abs(lhs + 1j * sum(L[i] * zt[i] for i in range(n))))
    # <zt,Bz>
    B = [[rnd() for _ in range(n)] for _ in range(n)]
    dF = [sum(zt[i] * B[i][m] for i in range(n)) for m in range(n)] + [sum(B[i][m] * z[m] for m in range(n)) for i in range(n)]
    lhs = -1j * kw * quad(zt, B, z) + bracket_modes(n, dN, dF)
    QB, BQ = mul(Q, B), mul(B, Q)
    L = [[kw * B[i][j] + QB[i][j] - BQ[i][j] for j in range(n)] for i in range(n)]
    mx = max(mx, abs(lhs + 1j * quad(zt, L, z)))
    # 1/2<z,Az>, 1/2<zt,Czt>, symmetric
    A = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1): A[i][j] = A[j][i] = rnd()
    dF = [sum(A[m][j] * z[j] for j in range(n)) for m in range(n)] + [0] * n
    lhs = -1j * kw * quad(z, A, z) / 2 + bracket_modes(n, dN, dF)
    QTA, AQ = mul(QT, A), mul(A, Q)
    L = [[kw * A[i][j] - QTA[i][j] - AQ[i][j] for j in range(n)] for i in range(n)]
    mx = max(mx, abs(lhs + 1j * quad(z, L, z) / 2))
    dF = [0] * n + [sum(A[m][j] * zt[j] for j in range(n)) for m in range(n)]
    lhs = -1j * kw * quad(zt, A, zt) / 2 + bracket_modes(n, dN, dF)
    QA, AQT = mul(Q, A), mul(A, QT)
    L = [[kw * A[i][j] + QA[i][j] + AQT[i][j] for j in range(n)] for i in range(n)]
    mx = max(mx, abs(lhs + 1j * quad(zt, L, zt) / 2))
print("B: max |{N,F} + i L F| over 200 random samples, L_0..L_5: %.1e" % mx)

# ---------------------------------------------------------------- C
def multi(total, parts):
    if parts == 1: yield (total,); return
    for i in range(total + 1):
        for r in multi(total - i, parts - 1): yield (i,) + r
def mn(p1, i):
    c = math.factorial(p1)
    for v in i: c //= math.factorial(v)
    return c
def d2Z1(p, psi2, I, n, m):
    """d^2 Z_1/dI_n dI_m, lambda = 1, exact; psi2[mode][site] = psi^2"""
    modes, sites = len(psi2), len(psi2[0]); tot = F(0)
    for x in range(sites):
        for i in multi(p + 1, modes):
            e = list(i); c = F(mn(p + 1, i)) ** 2
            for l, v in enumerate(i): c *= psi2[l][x] ** v
            for l in (n, m):
                c *= e[l]; e[l] -= 1
                if c == 0: break
            if c == 0: continue
            for l, v in enumerate(e): c *= I[l] ** v
            tot += c
    return tot / (p + 1)
ok = 0
for p in (1, 2, 3, 4):
    for t in range(6):
        modes, sites = 4, 3
        psi2 = [[F(random.randint(0, 9), 13) for _ in range(sites)] for _ in range(modes)]
        y = F(random.randint(1, 9), 7)
        I = [y, F(0), F(0), F(0)]                                  # only mode 0 excited: no factor y_s with s != j
        tau = sum(psi2[0][x] ** (p + 1) for x in range(sites))
        T = sum(psi2[1][x] * psi2[0][x] ** p for x in range(sites))
        assert d2Z1(p, psi2, I, 0, 0) == p * y ** (p - 1) * tau     # (10.4) with equality
        assert d2Z1(p, psi2, I, 1, 0) == p * (p + 1) * y ** (p - 1) * T   # (10.7), first term
        # with a second excited mode: remainder bounded by p(p+1)! sum psi_n^2 psi_j^2[(X+X')^{p-1}-X^{p-1}]
        I2 = [y, F(0), F(random.randint(0, 9), 11), F(random.randint(0, 9), 17)]
        rest = d2Z1(p, psi2, I2, 1, 0) - p * (p + 1) * y ** (p - 1) * T
        bd = F(0)
        for x in range(sites):
            X = y * psi2[0][x]; X1 = I2[2] * psi2[2][x] + I2[3] * psi2[3][x]
            bd += psi2[1][x] * psi2[0][x] * ((X + X1) ** (p - 1) - X ** (p - 1))
        assert 0 <= rest <= p * math.factorial(p + 1) * bd
        if p == 1:
            assert d2Z1(1, psi2, I2, 1, 2) == 2 * sum(psi2[1][x] * psi2[2][x] for x in range(sites))
            assert d2Z1(1, psi2, I2, 1, 1) == sum(psi2[1][x] ** 2 for x in range(sites))
        ok += 1
print("C: second derivatives of Z_1 agree with (10.4), (10.7) and the case p = 1 of Lemma 10, exact in", ok, "samples, p = 1..4")
