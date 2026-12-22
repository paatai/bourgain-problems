#!/usr/bin/env python3
"""Independent algebra checks for CONSTRUCTOR4 (frozen 13:50).
 A. homological equation (4.7): solve the three groups of equations exactly as written (L_0..L_5) with exact
    rational data and verify {N,F}+P_K = Nh+Er symbolically; also {th,y}=1 and the bracket of Section 3.
 B. Taylor formula of Step 5: (N+P)oPhi - N - Nh = P^+ to second order in F, as an identity of iterated brackets.
 C. formula (2.6), the diagonal and off-diagonal second derivatives of Z_1, inequality for the binomials.
 D. psi(0)^{-2} = 1+F(E) and the decoupling identity of the Green function on random finite matrices."""
import itertools
import random
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

random.seed(218)
I = sp.I

# ---------------------------------------------------------------- A
b, n = 2, 2
y = sp.symbols('y1:%d' % (b + 1), positive=True)
th = sp.symbols('t1:%d' % (b + 1), real=True)
z = sp.symbols('z1:%d' % (n + 1))
zt = sp.symbols('w1:%d' % (n + 1))


def br(G, F):
    s = sum(sp.diff(G, th[j]) * sp.diff(F, y[j]) - sp.diff(G, y[j]) * sp.diff(F, th[j]) for j in range(b))
    s += -I * sum(sp.diff(G, z[j]) * sp.diff(F, zt[j]) - sp.diff(G, zt[j]) * sp.diff(F, z[j]) for j in range(n))
    return s


# {th,y} from the (q,qt) bracket
q, qt = sp.symbols('q qt')
thq = sp.log(qt / q) / (2 * I)
yq = q * qt
val = sp.simplify(-I * (sp.diff(thq, q) * sp.diff(yq, qt) - sp.diff(thq, qt) * sp.diff(yq, q)))
print('A0 {th,y} =', val)
assert val == 1

rr = lambda: sp.Rational(random.randint(-9, 9), random.randint(3, 11))
rc = lambda: rr() + I * rr()
h = rr() * y[0] + rr() * y[1] + rr() * y[0]**2 + rr() * y[0] * y[1] + rr() * y[1]**2
q0 = rc()
Q = sp.Matrix([[rr() + rr() * y[0] + rr() * y[1], q0 * (1 + rr() * y[0]) + rc() * y[1]], [0, rr() + rr() * y[0] + rr() * y[1]]])
Q[1, 0] = sp.expand(sp.conjugate(Q[0, 1]))
Z = sp.Matrix(z)
W = sp.Matrix(zt)
N = h + (W.T * Q * Z)[0]
om = [sp.diff(h, y[j]) for j in range(b)]
# gauge-invariant random P^{low}: a few Fourier modes in each degree, coefficients depend on y (affine)
ry = lambda: rc() + rc() * y[0] + rc() * y[1]
P0 = {(1, -1): ry(), (2, -2): ry()}
P1z = {(1, 0): sp.Matrix([ry(), ry()]), (2, -1): sp.Matrix([ry(), ry()])}     # z: sum k = 1
P1w = {(-1, 0): sp.Matrix([ry(), ry()])}                                      # zt: sum k = -1
symm = lambda M: (M + M.T) / 2
P2zz = {(1, 1): symm(sp.Matrix(2, 2, lambda i, j: ry()))}                       # sum k = 2
P2wz = {(1, -1): sp.Matrix(2, 2, lambda i, j: ry())}                            # sum k = 0
P2ww = {(-2, 0): symm(sp.Matrix(2, 2, lambda i, j: ry()))}                      # sum k = -2
e = lambda k: sp.exp(I * (k[0] * th[0] + k[1] * th[1]))
Pl = sum(v * e(k) for k, v in P0.items()) + sum((v.T * Z)[0] * e(k) for k, v in P1z.items()) \
    + sum((v.T * W)[0] * e(k) for k, v in P1w.items()) \
    + sum((Z.T * v * Z)[0] / 2 * e(k) for k, v in P2zz.items()) + sum((W.T * v * Z)[0] * e(k) for k, v in P2wz.items()) \
    + sum((W.T * v * W)[0] / 2 * e(k) for k, v in P2ww.items())
gnu = rr() + rr() * y[0] * y[1]
Qh = sp.Matrix([[rr(), rc()], [0, rr()]])
Qh[1, 0] = sp.conjugate(Qh[0, 1])
Nh = gnu + (W.T * Qh * Z)[0]                     # the k = 0 part
kom = lambda k: k[0] * om[0] + k[1] * om[1]
F0 = {k: v / (I * kom(k)) for k, v in P0.items()}
Idn = sp.eye(n)
F1z = {k: (kom(k) * Idn - Q.T).LUsolve(-I * v) for k, v in P1z.items()}      # L_1 f = -i p
F1w = {k: (kom(k) * Idn + Q).LUsolve(-I * v) for k, v in P1w.items()}        # L_2 ft = -i pt
F0f = sum(v * e(k) for k, v in F0.items())
F1f = sum((v.T * Z)[0] * e(k) for k, v in F1z.items()) + sum((v.T * W)[0] * e(k) for k, v in F1w.items())
# added term: P' = P^{[2]} - sum_s <zt,(dQ/dy_s) z> dF0/dth_s  (goes into the zt z block, for all k of F0)
Bp = {k: v for k, v in P2wz.items()}
for k, v in F0.items():
    add = -sum((sp.diff(Q, y[s]) * (I * k[s]) * v for s in range(b)), sp.zeros(n))
    Bp[k] = Bp.get(k, sp.zeros(n)) + add


def solve_mat(L, rhs):
    X = sp.Matrix(n, n, sp.symbols('x0:%d' % (n * n)))
    eqs = list(L(X) - rhs)
    A, r = sp.linear_eq_to_matrix(eqs, list(X))
    s = A.LUsolve(r)
    return sp.Matrix(n, n, list(s))


F2zz = {k: solve_mat(lambda X, k=k: kom(k) * X - Q.T * X - X * Q, -I * v) for k, v in P2zz.items()}   # L_4
F2wz = {k: solve_mat(lambda X, k=k: kom(k) * X + Q * X - X * Q, -I * v) for k, v in Bp.items()}        # L_3
F2ww = {k: solve_mat(lambda X, k=k: kom(k) * X + Q * X + X * Q.T, -I * v) for k, v in P2ww.items()}    # L_5
F2f = sum((Z.T * v * Z)[0] / 2 * e(k) for k, v in F2zz.items()) + sum((W.T * v * Z)[0] * e(k) for k, v in F2wz.items()) \
    + sum((W.T * v * W)[0] / 2 * e(k) for k, v in F2ww.items())
F = F0f + F1f + F2f
Er = -sum((W.T * sp.diff(Q, y[s]) * Z)[0] * sp.diff(F1f + F2f, th[s]) for s in range(b))
# {N,F}+P_K = Nh+Er where the full low part is Nh+Pl and P^{low}_K contains the k = 0 part as well
lhs = br(N, F) + (Nh + Pl) - Nh - Er
worst = 0
for _ in range(6):
    sub = {y[0]: sp.Rational(random.randint(1, 20), 7), y[1]: sp.Rational(random.randint(1, 20), 7)}
    sub.update({t: sp.Rational(random.randint(-20, 20), 9) for t in th})
    sub.update({v: rc() for v in list(z) + list(zt)})
    worst = max(worst, abs(complex(sp.N(lhs.subs(sub), 40))))
print('A1 max |{N,F}+P_K-Nh-Er| at random points =', worst)
assert worst < 1e-25
for k, v in list(F2zz.items()) + list(F2ww.items()):
    d = sp.N((v - v.T).subs({y[0]: sp.Rational(3, 7), y[1]: sp.Rational(5, 7)}), 30)
    assert max(abs(complex(x)) for x in d) < 1e-20
print('A2 A_k, C_k symmetric: ok')

# ---------------------------------------------------------------- B
# formal: N, P^{low}_K =: L, Nh, Er with {N,F} = Nh+Er-L =: w.  exp(ad)(N+P)=N+w+P+{w/2+P,F}+...; compare with
# int_0^1 {(1-t)w+P, F}oPhi^t dt expanded to third order: coefficients of ad^k w and ad^k P
for k in range(1, 8):
    # from N: ad^{k+1}N/(k+1)! = ad^k w/(k+1)!;   from the integral: ad^{k} w int (1-t)t^{k-1}/(k-1)! dt
    c1 = Fr(1, int(sp.factorial(k + 1)))
    t = sp.symbols('t')
    c2 = sp.integrate((1 - t) * t**(k - 1) / sp.factorial(k - 1), (t, 0, 1))
    c3 = sp.integrate(t**(k - 1) / sp.factorial(k - 1), (t, 0, 1))
    assert sp.Rational(c1.numerator, c1.denominator) == c2 and c3 == sp.Rational(1, sp.factorial(k))
print('B  Taylor formula of Step 5: coefficients agree to order 7')

# ---------------------------------------------------------------- C
def multinom(al):
    r = sp.factorial(sum(al))
    for a in al:
        r /= sp.factorial(a)
    return r


for p in (1, 2, 3):
    # resonant part of |sum q_n psi_n|^{2p+2} at one site, 3 modes, against (2.6)
    m = 3
    qs = sp.symbols('q1:4')
    qts = sp.symbols('p1:4')
    ps = sp.symbols('s1:4')
    full = sp.Poly(sp.expand(sum(a * c for a, c in zip(qs, ps))**(p + 1) * sum(a * c for a, c in zip(qts, ps))**(p + 1)), *qs, *qts)
    res = sum(c * sp.prod([(qs[i] * qts[i])**mon[i] for i in range(m)]) for mon, c in full.terms() if mon[:m] == mon[m:])
    form = sum(multinom(al)**2 * sp.prod([(qs[i] * qts[i] * ps[i]**2)**al[i] for i in range(m)])
               for al in itertools.product(range(p + 2), repeat=m) if sum(al) == p + 1)
    assert sp.expand(res - form) == 0
    # binom^2 <= (p+1)! binom ; coefficientwise bound of the second derivatives
    for al in itertools.product(range(p + 2), repeat=m):
        if sum(al) == p + 1:
            assert multinom(al)**2 <= sp.factorial(p + 1) * multinom(al)
print('C1 formula (2.6) and binom^2 <= (p+1)! binom: ok for p = 1,2,3')

rng = np.random.default_rng(218)


def hess_Z1(psi, Iv, p, lam=1.0):
    """exact Hessian of Z_1 (2.6) by enumeration of multi-indices; psi: modes x sites"""
    k = psi.shape[0]
    w = psi**2
    H = np.zeros((k, k))
    from math import factorial
    for al in itertools.product(range(p + 2), repeat=k):
        if sum(al) != p + 1:
            continue
        c = factorial(p + 1)
        for a in al:
            c //= factorial(a)
        ww = np.prod(w**np.array(al)[:, None], axis=0).sum() * c * c * lam / (p + 1)
        for i in range(k):
            for j in range(k):
                a = list(al)
                f = a[i]
                a[i] -= 1
                if f == 0:
                    continue
                g = a[j]
                a[j] -= 1
                if g == 0:
                    continue
                H[i, j] += ww * f * g * np.prod(np.array(Iv)**np.array(a))
    return H


# matrix elements for p=1: 2 lam T_nm (n != m), lam T_nn
A = rng.standard_normal((4, 4))
psi, _ = np.linalg.qr(A)
psi = psi.T
T = (psi**2) @ (psi**2).T
H1 = hess_Z1(psi, np.ones(4), 1)
assert np.allclose(H1, 2 * T - np.diag(np.diag(T)))
print('C2 p=1: d_nd_mZ_1 = 2 lam T_nm, d_n^2 Z_1 = lam T_nn: ok')

# ---------------------------------------------------------------- D
bad = 0
for trial in range(200):
    L = 9
    eps = rng.uniform(0.05, 1.5) * rng.choice([-1, 1])
    V = rng.uniform(-1, 1, L)
    H = np.diag(V) + eps * (np.eye(L, k=1) + np.eye(L, k=-1))
    c = 4
    E, U = np.linalg.eigh(H)
    others = [i for i in range(L) if i != c]
    Hp = H[np.ix_(others, others)]
    chi = np.zeros(L - 1)
    chi[others.index(c - 1)] = 1
    chi[others.index(c + 1)] = 1
    ep, up = np.linalg.eigh(Hp)
    for j in range(L):
        Fval = eps**2 * np.sum((up.T @ chi)**2 / (ep - E[j])**2)
        lhs_, rhs_ = 1 / U[c, j]**2, 1 + Fval
        if abs(lhs_ - rhs_) > 1e-6 * lhs_:
            bad += 1
    zc = rng.uniform(-1, 1) + 0.3j
    G = np.linalg.inv(H - zc * np.eye(L))
    Gp = np.linalg.inv(Hp - zc * np.eye(L - 1))
    for yy in others:
        s = sum(Gp[others.index(c + d), others.index(yy)] for d in (-1, 1))
        assert abs(G[c, yy] + eps * G[c, c] * s) < 1e-10
print('D  psi(0)^{-2} = 1+F(E): violations', bad, 'of 1800;  G(x,y) = -eps G(x,x) sum_e G_{Lam minus x}(x+e,y): ok')
print("   (double precision; see lemma1_identity.py for the check with 60 digits)")
assert bad <= 2
print('ALL OK')
