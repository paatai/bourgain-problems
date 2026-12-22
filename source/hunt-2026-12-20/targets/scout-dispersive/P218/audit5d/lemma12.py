# Audit of Section 9, Lemmas 11 and 12, with 70 digits, d = 1. "Z" is replaced by the box [-70,70]; B = B(0,l), S inside B(0,l/4).
# psi^(i) = delta_{j_i}+f_{j_i}(xi_i) from the resolvent of H without the site j_i; Phi_0 = psi|_B, Gr, Phi, s, o, F', g, D, U, M (formula of the text), M_1, M_2.
# Checked: unitarity, the block form, |M_1|, |M_2| <= e^{-3l}, |Phi-phi| <= e^{-5l}, bounds for M, U; Lipschitz constants with respect to xi for a second V_S'.
import random
from mpmath import mp, mpf, matrix, eye, exp, sqrt, log, norm, eigsy, diag
mp.dps = 70
N = 70

def psi_of(V, eps, j):
    """fixed point E = V_j - eps^2 <chi,G(E)chi>, tridiagonal solves from the outside (continued fractions)"""
    E = V[j]
    for it in range(400):
        ratio = {}
        t = mpf(0)
        for x in range(-N, j):                      # left part: f_x = -eps f_{x+1}/(V_x-E+eps*ratio_{x-1})
            t = -eps / (V[x] - E + eps * t); ratio[x] = t
        t = mpf(0)
        for x in range(N, j, -1):
            t = -eps / (V[x] - E + eps * t); ratio[x] = t
        En = V[j] + eps * (ratio[j - 1] + ratio[j + 1])
        if abs(En - E) < mpf(10)**(-66): E = En; break
        E = En
    f = {j: mpf(1)}
    for x in range(j - 1, -N - 1, -1): f[x] = ratio[x] * f[x + 1]
    for x in range(j + 1, N + 1): f[x] = ratio[x] * f[x - 1]
    return E, f

def sqrtm(A):
    E, Q = eigsy(A); return Q * diag([sqrt(e) for e in E]) * Q.T

def construct(V, eps, S, l):
    B = list(range(-l, l + 1)); Bp = [x for x in B if x not in S]; b = len(S)
    H = lambda P, Q: matrix([[V[x] if x == y else (eps if abs(x - y) == 1 else mpf(0)) for y in Q] for x in P])
    PS = [psi_of(V, eps, j) for j in S]; xi = [e for e, _ in PS]
    A = matrix([[PS[i][1][x] for i in range(b)] for x in S]); F = matrix([[PS[i][1][x] for i in range(b)] for x in Bp])
    Gr = A.T * A + F.T * F; Gi = sqrtm(Gr)**-1
    A1 = A * Gi; F1 = F * Gi; s = sqrtm(A1 * A1.T); o = s**-1 * A1; Fp = F1 * o.T; g = (eye(b) + s)**-1
    D = eye(len(Bp)) - Fp * g * Fp.T
    order = list(S) + Bp; Phi = matrix(len(order), b); U = matrix(len(order), len(Bp))
    for i in range(b):
        for k in range(b): Phi[k, i] = A1[k, i]
        for k in range(len(Bp)): Phi[b + k, i] = F1[k, i]; U[i, k] = -Fp[k, i]
    for a in range(len(Bp)):
        for c in range(len(Bp)): U[b + a, c] = D[a, c]
    HB = H(order, order); HBp = H(Bp, Bp); HS = H(S, S)
    X = matrix([[eps if abs(x - j) == 1 else mpf(0) for j in S] for x in Bp])
    HF = HBp * Fp
    M = Fp * HS * Fp.T - Fp * X.T * D - D * X * Fp.T - Fp * g * HF.T - HF * g * Fp.T + Fp * g * (Fp.T * HF) * g * Fp.T
    M1 = Phi.T * HB * Phi - diag(xi); M2 = U.T * HB * Phi; R = U.T * HB * U - HBp - M
    un = max(norm(Phi.T * Phi - eye(b), mp.inf), norm(U.T * U - eye(len(Bp)), mp.inf), norm(U.T * Phi, mp.inf))
    phi = [{x: PS[i][1][x] / sqrt(sum(v * v for v in PS[i][1].values())) for x in PS[i][1]} for i in range(b)]
    dphi = max(abs(Phi[k, i] - phi[i][x]) for i in range(b) for k, x in enumerate(order))
    orth = max(abs(sum(PS[i][1][x] * PS[k][1][x] for x in range(-N, N + 1))) for i in range(b) for k in range(i)) if b > 1 else mpf(0)
    return dict(xi=xi, PS=PS, M=M, M1=M1, M2=M2, U=U, Phi=Phi, Bp=Bp, order=order, un=un, R=norm(R, mp.inf), dphi=dphi, orth=orth)

amax = lambda A: max(abs(A[i, j]) for i in range(A.rows) for j in range(A.cols))
def lg(x): return float(log(x)) if x > 0 else float('-inf')

if __name__ == "__main__":
    for seed, l, S, eps in ((1, 12, (-3, 1), mpf('1e-4')), (2, 16, (-4, 0, 1), mpf('1e-4')), (3, 20, (-5, -2, 2, 5), mpf('1e-5')), (4, 20, (0, 1, 2, 3, 4), mpf('1e-5'))):
        rnd = random.Random(seed); V = {x: mpf(rnd.uniform(-1, 1)) for x in range(-N, N + 1)}
        W = dict(V)
        for j in S: W[j] = mpf(rnd.uniform(-1, 1))
        o = construct(V, eps, S, l); q = construct(W, eps, S, l); b = len(S)
        dist = lambda x: min(abs(x - j) for j in S)
        dV = sum(abs(V[j] - W[j]) for j in S); dxi = sum(abs(a - c) for a, c in zip(o['xi'], q['xi']))
        print("seed %d, l=%d, S=%s, eps=%s: unitary %.0e, block form %.0e, psi orthogonal %.0e" % (seed, l, S, mp.nstr(eps, 2), o['un'], o['R'], o['orth']))
        print("   log|M_1| = %.0f, log|M_2| = %.0f (needed <= -3l = %d); log|Phi-phi| = %.0f (needed <= -5l = %d)" % (lg(amax(o['M1'])), lg(amax(o['M2'])), -3 * l, lg(o['dphi']), -5 * l))
        n = len(o['Bp']); wt = [exp(3 * dist(x)) for x in o['Bp']]
        m0 = max(abs(o['M'][a, c]) * wt[a] * wt[c] for a in range(n) for c in range(n)) / eps; dm = max(abs(o['M'][a, c] - q['M'][a, c]) * wt[a] * wt[c] for a in range(n) for c in range(n)) / (eps * dxi)
        u0 = max(abs(o['U'][b + a, c] - (a == c)) * wt[a] * wt[c] for a in range(n) for c in range(n)) / eps
        us = max(abs(o['U'][i, c]) * exp(4 * abs(o['Bp'][c] - S[i])) for i in range(b) for c in range(n)) / sqrt(eps)
        ps = max(abs(o['PS'][i][1][x] - (x == S[i])) * exp(6 * min(abs(x - S[i]), 40)) for i in range(b) for x in range(-N, N + 1)) / sqrt(eps)
        dps = max(abs(o['PS'][i][1][x] - q['PS'][i][1][x]) * exp(6 * min(abs(x - S[i]), 40)) for i in range(b) for x in range(-N, N + 1)) / (sqrt(eps) * dxi)
        dM1 = max(amax(o['M1'] - q['M1']), amax(o['M2'] - q['M2'])) / dxi
        print("   |d(xi-V)|/(eps^1.5 |dV|) = %.2g;  |M| e^{3dist+3dist}/eps = %.2g, Lipschitz %.2g;  |U-1| %.2g, |U_jy| %.2g;  |psi-delta| e^{6|x-j|}/eps^.5 = %.2g, Lipschitz %.2g;  log Lip(M_1,M_2) = %.0f"
              % (sum(abs((a - V[j]) - (c - W[j])) for a, c, j in zip(o['xi'], q['xi'], S)) / (eps**1.5 * dV), m0, dm, u0, us, ps, dps, lg(dM1)), flush=True)
