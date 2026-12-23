"""Audit 5C, test c1: Lemmas 10(b), 11 and 12 of Section 9 with 120 digits (own code).

The infinite lattice is replaced by a box B(0,N), N much larger than l (error eps^(N-l), invisible).  For two different
choices V_S, V_S' of the potential at the excited sites (V off S fixed) we compute xi, psi^(i), Phi, U, M, M_1, M_2 and test
  - orthogonality of the psi^(i), Lemma 11(a);
  - unitarity of (zeta,z) -> Phi zeta + U z, the FORMULA for M in the text against U^T H_B U - H_{B'};
  - all bounds of Lemma 12 divided by their right side without the constant C (so the printed numbers are the needed C);
  - the Lipschitz parts by the difference quotient in xi.
"""
import itertools
import random
import sys

import mpmath as mp

mp.mp.dps = 120


def ball(d, R):
    return [x for x in itertools.product(range(-R, R + 1), repeat=d) if sum(map(abs, x)) <= R]


def dist(x, y):
    return sum(abs(a - b) for a, b in zip(x, y))


def restrict(V, eps, pts):
    n = len(pts)
    H = mp.zeros(n, n)
    ix = {p: i for i, p in enumerate(pts)}
    for p, i in ix.items():
        H[i, i] = V[p]
        for k in range(len(p)):
            for s in (-1, 1):
                q = p[:k] + (p[k] + s,) + p[k + 1:]
                if q in ix:
                    H[i, ix[q]] = eps
    return H, ix


def eigen_data(V, eps, big, j):
    """fixed point E = V_j + eps <chi,f(E)>, f = -eps (K_j-E)^{-1} chi on the big box; psi = delta_j+f"""
    pts = [p for p in big if p != j]
    K, ix = restrict(V, eps, pts)
    chi = mp.zeros(len(pts), 1)
    for p, i in ix.items():
        if dist(p, j) == 1:
            chi[i] = 1
    E = mp.mpf(V[j])
    for it in range(60):
        A = K.copy()
        for i in range(len(pts)):
            A[i, i] -= E
        f = mp.lu_solve(A, -eps * chi)
        E1 = V[j] + eps * (chi.T * f)[0]
        done = abs(E1 - E) < mp.mpf(10) ** (-110)
        E = E1
        if done:
            break
    psi = {p: f[i] for p, i in ix.items()}
    psi[j] = mp.mpf(1)
    return E, psi


def func(A, g):
    w, Q = mp.eigsy(A)
    return Q * mp.diag([g(t) for t in w]) * Q.T


def lemma12(V, eps, big, S, l):
    d = len(S[0])
    B = [p for p in big if sum(map(abs, p)) <= l]
    Bp = [p for p in B if p not in S]
    b = len(S)
    data = [eigen_data(V, eps, big, j) for j in S]
    xi = [E for E, _ in data]
    P = lambda pts: mp.matrix([[data[i][1][p] for i in range(b)] for p in pts])
    A, F, Pb = P(S), P(Bp), P(big)
    full = Pb.T * Pb                                        # scalar products in the big box
    Gr = A.T * A + F.T * F
    Gm = func(Gr, lambda t: 1 / mp.sqrt(t))
    A1, F1 = A * Gm, F * Gm
    s = func(A1 * A1.T, mp.sqrt)
    o = s ** -1 * A1
    Fp = F1 * o.T
    g = (mp.eye(b) + s) ** -1
    D = mp.eye(len(Bp)) - Fp * g * Fp.T
    U_S, U_B = -Fp.T, D                                      # rows in S, rows in B'
    H_Bp, _ = restrict(V, eps, Bp)
    H_S, _ = restrict(V, eps, S)
    eX = mp.matrix([[eps if dist(p, j) == 1 else 0 for j in S] for p in Bp])
    HF = H_Bp * Fp
    M_text = Fp * H_S * Fp.T - Fp * eX.T * D - D * eX * Fp.T - Fp * g * HF.T - HF * g * Fp.T + Fp * g * (Fp.T * HF) * g * Fp.T
    # direct
    HB = lambda US, UB, VS, VB: US.T * (H_S * VS + eX.T * VB) + UB.T * (eX * VS + H_Bp * VB)
    M_dir = HB(U_S, U_B, U_S, U_B) - H_Bp
    M1 = HB(A1, F1, A1, F1) - mp.diag(xi)
    M2 = HB(U_S, U_B, A1, F1)
    uni = max(mp.norm(A1.T * A1 + F1.T * F1 - mp.eye(b), mp.inf),
              mp.norm(U_S.T * U_S + U_B.T * U_B - mp.eye(len(Bp)), mp.inf), mp.norm(A1.T * U_S + F1.T * U_B, mp.inf))
    nrm = [mp.sqrt(full[i, i]) for i in range(b)]
    dPhi = max([abs(A1[k, i] - A[k, i] / nrm[i]) for k in range(b) for i in range(b)]
               + [abs(F1[k, i] - F[k, i] / nrm[i]) for k in range(len(Bp)) for i in range(b)])
    orth = max([abs(full[i, k]) for i in range(b) for k in range(b) if i != k] + [0])
    return dict(xi=xi, uni=uni, Mdiff=mp.norm(M_text - M_dir, mp.inf), M=M_dir, M1=M1, M2=M2, U_S=U_S, U_B=U_B, dPhi=dPhi, orth=orth,
                A1=A1, F1=F1, Bp=Bp, HBp=H_Bp)


def report(d, S, l, N, eps, seed, delta):
    random.seed(seed)
    big = ball(d, N)
    V = {p: mp.mpf(random.uniform(-1, 1)) for p in big}
    for i, j in enumerate(S):                                # no exact resonance inside S, so all sites of S are good
        V[j] = mp.mpf(-0.8 + 1.6 * i / max(1, len(S) - 1) + 0.1 * random.uniform(-1, 1))
    for p in big:                                            # keep the neighbourhood of S away from resonance: gap 0.05
        if p not in S:
            while min(abs(V[p] - V[j]) for j in S) < 0.05:
                V[p] = mp.mpf(random.uniform(-1, 1))
    V2 = dict(V)
    for j in S:
        V2[j] = V[j] + mp.mpf(delta * random.uniform(-1, 1))
    eps = mp.mpf(eps)
    R, R2 = lemma12(V, eps, big, S, l), lemma12(V2, eps, big, S, l)
    Bp, b = R["Bp"], len(S)
    dS = [min(dist(p, j) for j in S) for p in Bp]
    dxi = sum(abs(a - c) for a, c in zip(R["xi"], R2["xi"]))
    dV = sum(abs(V[j] - V2[j]) for j in S)
    l11a = sum(abs((R["xi"][i] - V[S[i]]) - (R2["xi"][i] - V2[S[i]])) for i in range(b)) / (eps ** 1.5 * dV)
    n = len(Bp)
    e = mp.e
    cM = max(abs(R["M"][x, y]) * e ** (3 * dS[x] + 3 * dS[y]) for x in range(n) for y in range(n)) / eps
    cML = max(abs(R["M"][x, y] - R2["M"][x, y]) * e ** (3 * dS[x] + 3 * dS[y]) for x in range(n) for y in range(n)) / eps / dxi
    dM = R["M"] - R2["M"]
    op = mp.sqrt(mp.norm(dM, 1) * mp.norm(dM, mp.inf)) / eps / dxi
    one = mp.eye(n)
    cU = max(abs(R["U_B"][x, y] - one[x, y]) * e ** (3 * dS[x] + 3 * dS[y]) for x in range(n) for y in range(n)) / eps
    cUL = max(abs(R["U_B"][x, y] - R2["U_B"][x, y]) * e ** (3 * dS[x] + 3 * dS[y]) for x in range(n) for y in range(n)) / eps / dxi
    cUS = max(abs(R["U_S"][i, y]) * e ** (4 * dist(Bp[y], S[i])) for i in range(b) for y in range(n)) / mp.sqrt(eps)
    m1 = max(abs(t) for t in R["M1"])
    m2 = max(abs(t) for t in R["M2"])
    m1L = max(abs(t) for t in (R["M1"] - R2["M1"])) / dxi
    m2L = max(abs(t) for t in (R["M2"] - R2["M2"])) / dxi
    f = lambda t: mp.nstr(t, 2)
    print(f"d={d} b={b} l={l} N={N} eps={mp.nstr(eps, 2)} |dV_S|={f(dV)}: orth {f(R['orth'])}, unitary {f(R['uni'])}, formula for M {f(R['Mdiff'])}")
    print(f"   Lemma 11(a) const {f(l11a)};  M: {f(cM)}, Lip {f(cML)}, op-Lip {f(op)};  U-1: {f(cU)}, Lip {f(cUL)};  U_S: {f(cUS)}")
    print(f"   M1 {f(m1)}, Lip {f(m1L)};  M2 {f(m2)}, Lip {f(m2L)};  e^-3l = {f(e ** (-3 * l))};  Phi-phi {f(R['dPhi'])}, e^-5l = {f(e ** (-5 * l))}", flush=True)


if __name__ == "__main__":
    for eps in ("1e-4", "1e-6"):
        report(1, [(0,), (1,), (-2,)], 9, 20, eps, 1, 0.05)
    report(1, [(0,), (1,), (-2,)], 9, 20, "1e-6", 2, 1e-6)
    report(1, [(0,), (2,)], 9, 20, "1e-6", 3, 0.05)
    report(1, [(3,)], 12, 24, "1e-6", 4, 0.05)
    report(2, [(0, 0), (1, 0)], 4, 6, "1e-6", 5, 0.05)
    report(2, [(0, 0), (1, 0), (0, -1)], 4, 6, "1e-6", 6, 0.05)
