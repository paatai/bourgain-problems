"""Referee check B: Lemmas 3, 4 and 5 of the paper (several good sites, splitting off their modes), 60 digits.

For a random potential on a box Lambda, a set S' of (also adjacent) sites and two parameter vectors V_S', V'_S' we compute
psi^(j), X, W, M, M_1, M_2 from the formulas in the proof of Lemma 5 and test
  - unitarity of (X,W), formula (2.13), formula for M in the proof,
  - the weighted bounds (2.14)-(2.17), with the Lipschitz parts (difference quotients),
  - Lemma 4(a): sum_j |(xi_j-V_j)-(xi_j'-V_j')| <= C eps^(3/2) |V-V'|, and the condition (N1).
The printed numbers "C" are (left side)/(right side without C). They must stay bounded when eps -> 0.
"""
import itertools
import random
import sys
import mpmath as mp

mp.mp.dps = 60


def ball(d, R):
    return [x for x in itertools.product(range(-R, R+1), repeat=d) if sum(map(abs, x)) <= R]


def dist(x, y):
    return sum(abs(a-b) for a, b in zip(x, y))


def ham(sites, V, eps):
    n = len(sites)
    H = mp.zeros(n)
    for i, x in enumerate(sites):
        H[i, i] = V[x]
        for j, y in enumerate(sites):
            if dist(x, y) == 1:
                H[i, j] = eps
    return H


def solve_mode(Lam, V, eps, j):
    """fixed point for E = V_j - eps^2 <chi, G chi>, i.e. v_j(E) = V_j; returns E and psi with psi_j = 1"""
    Y = [x for x in Lam if x != j]
    H = ham(Y, V, eps)
    chi = mp.matrix([mp.mpf(1) if dist(x, j) == 1 else mp.mpf(0) for x in Y])
    E = V[j]
    for _ in range(200):
        f = mp.lu_solve(H-E*mp.eye(len(Y)), -eps*chi)
        E2 = V[j]+eps*(chi.T*f)[0]
        if abs(E2-E) < mp.mpf(10)**(-55):
            break
        E = E2
    psi = {x: f[i] for i, x in enumerate(Y)}
    psi[j] = mp.mpf(1)
    return E2, psi


def sym_fun(A, fun):
    w, U = mp.eigsy(A)
    return U*mp.diag([fun(t) for t in w])*U.T


def objects(Lam, B, S, V, eps):
    xi, psi = {}, {}
    for j in S:
        xi[j], psi[j] = solve_mode(Lam, V, eps, j)
    Bp = [x for x in B if x not in S]
    order = list(S)+Bp
    b, n = len(S), len(order)
    X0 = mp.matrix(n, b)
    for i, x in enumerate(order):
        for c, j in enumerate(S):
            X0[i, c] = psi[j][x]
    G = X0.T*X0
    Gm = sym_fun(G, lambda t: 1/mp.sqrt(t))
    X = X0*Gm
    A = X[:b, :]
    F1 = X[b:, :]
    T = sym_fun(A*A.T, mp.sqrt)
    O = T**-1*A
    Fm = F1*O.T
    Q = (mp.eye(b)+T)**-1
    Em = mp.eye(n-b)-Fm*Q*Fm.T
    W = mp.matrix(n, n-b)
    W[:b, :] = -Fm.T
    W[b:, :] = Em
    HB = ham(order, V, eps)
    HBp = ham(Bp, V, eps)
    M = W.T*HB*W-HBp
    HS = ham(S, V, eps)
    K = mp.matrix(n-b, b)
    for i, x in enumerate(Bp):
        for c, j in enumerate(S):
            K[i, c] = 1 if dist(x, j) == 1 else 0
    HF = HBp*Fm
    Mform = (Fm*HS*Fm.T-eps*Fm*(Em*K).T-eps*(Em*K)*Fm.T-Fm*Q*HF.T-HF*Q*Fm.T+Fm*Q*(Fm.T*HF)*Q*Fm.T)
    M2 = W.T*HB*X
    M1 = X.T*HB*X-mp.diag([xi[j] for j in S])
    phi = mp.matrix(n, b)
    for c, j in enumerate(S):
        nn = mp.sqrt(sum(v*v for v in psi[j].values()))
        for i, x in enumerate(order):
            phi[i, c] = psi[j][x]/nn
    un = mp.matrix(n, n)
    un[:, :b] = X
    un[:, b:] = W
    return dict(xi=xi, psi=psi, X=X, W=W, M=M, M1=M1, M2=M2, phi=phi, order=order, Bp=Bp,
                e_unit=mp.mnorm(un.T*un-mp.eye(n), 'f'), e_form=mp.mnorm(M-Mform, 'f'),
                G=G, resid=max(abs(v) for v in (X.T*W)))


def opnorm(A):
    w = mp.eigsy(A, eigvals_only=True)
    return max(abs(t) for t in w)


def run(d, RL, RB, S, eps, seed):
    rnd = random.Random(seed)
    Lam, B = ball(d, RL), ball(d, RB)
    V = {x: mp.mpf(rnd.random())*2-1 for x in Lam}
    for c, j in enumerate(S):                       # well separated values at S, so that the sites are good
        V[j] = mp.mpf(-9+4*c)/10+mp.mpf(rnd.random())/100
    # keep the neighbours away from these values
    for x in Lam:
        if x not in S and min(abs(V[x]-V[j]) for j in S) < mp.mpf('0.12'):
            V[x] = V[x]+mp.mpf('0.27')
    V2 = dict(V)
    for j in S:
        V2[j] = V[j]+mp.mpf(rnd.random()-0.5)/1000
    a, a2 = objects(Lam, B, S, V, eps), objects(Lam, B, S, V2, eps)
    dV = sum(abs(V[j]-V2[j]) for j in S)
    theta = mp.mpf(0)
    if len(Lam) > len(B):
        theta = mp.e**(-min(dist(x, j) for x in Lam if x not in B for j in S))

    def star(u, v):
        return max(abs(u), abs(v))+abs(u-v)/dV
    order, Bp, b = a['order'], a['Bp'], len(S)
    dS = {x: min(dist(x, j) for j in S) for x in order}
    cM = max(star(a['M'][i, k], a2['M'][i, k])/(eps*mp.e**(-dist(x, y)-2*dS[x]-2*dS[y])) for i, x in enumerate(Bp) for k, y in enumerate(Bp))
    cW = max(star(a['W'][b+i, k]-(i == k), a2['W'][b+i, k]-(i == k))/(eps*mp.e**(-dist(x, y)-2*dS[x]-2*dS[y])) for i, x in enumerate(Bp) for k, y in enumerate(Bp))
    cWj = max(star(a['W'][c, k], a2['W'][c, k])/(mp.sqrt(eps)*mp.e**(-4*dist(y, j))) for c, j in enumerate(S) for k, y in enumerate(Bp))
    cX = max(star(a['X'][i, c]-(x == j), a2['X'][i, c]-(x == j))/(mp.sqrt(eps)*mp.e**(-4*dist(x, j))) for i, x in enumerate(order) for c, j in enumerate(S))
    cXrow = max(sum(abs(a['X'][i, c]-(i == c)) for c in range(b)) for i in range(b))/mp.sqrt(eps)
    cop = opnorm(a['M']-a2['M'])/(eps*dV)
    if theta:
        cphi = max(star(a['X'][i, c]-a['phi'][i, c], a2['X'][i, c]-a2['phi'][i, c])/(theta*mp.e**(-4*dist(x, j))) for i, x in enumerate(order) for c, j in enumerate(S))
        cM2 = max(star(a['M2'][i, c], a2['M2'][i, c])/(theta*mp.e**(-4*dist(x, j))) for i, x in enumerate(Bp) for c, j in enumerate(S))
        cM1 = max(star(a['M1'][l, c], a2['M1'][l, c])/(theta*mp.e**(-4*dist(k, j))) for l, k in enumerate(S) for c, j in enumerate(S))
    else:
        cphi, cM2, cM1 = (max(abs(t) for t in m) for m in (a['X']-a['phi'], a['M2'], a['M1']))
    c4 = sum(abs((a['xi'][j]-V[j])-(a2['xi'][j]-V2[j])) for j in S)/(eps**mp.mpf(1.5)*dV)
    n1 = max(sum(abs((a['xi'][j]-V[j])-(a2['xi'][j]-V2[j])) for j in S)/dV, opnorm(a['M']-a2['M'])/dV)
    f = lambda t: mp.nstr(t, 3)
    print(f"d={d} |Lam|={len(Lam)} |B|={len(B)} b={b} eps={f(eps)} seed={seed}: unitary {f(a['e_unit'])}, X^T W {f(a['resid'])}, "
          f"M-formula {f(a['e_form'])}")
    print(f"     C: M {f(cM)}, W {f(cW)}, W_j {f(cWj)}, X {f(cX)}, row {f(cXrow)}, op {f(cop)}, xi {f(c4)}; (N1) {f(n1)}; "
          + ("with cut-off, C: X-phi %s, M2 %s, M1 %s" % (f(cphi), f(cM2), f(cM1)) if theta else "B=Lam, absolute: X-phi %s, M2 %s, M1 %s" % (f(cphi), f(cM2), f(cM1))))
    sys.stdout.flush()
    return max(a['e_unit'], a['e_form'], a['resid'])


worst = mp.mpf(0)
for eps in (mp.mpf('1e-2'), mp.mpf('1e-4'), mp.mpf('1e-6'), mp.mpf('1e-8')):
    for seed in (1, 2):
        S = [(0,), (1,), (3,)]
        worst = max(worst, run(1, 12, 12, S, eps, seed))
        worst = max(worst, run(1, 16, 9, S, eps, seed))
    S = [(0, 0), (1, 0), (0, 1), (-1, 1)]
    worst = max(worst, run(2, 4, 4, S, eps, 5))
    worst = max(worst, run(2, 5, 4, S, eps, 5))
print("largest error in the identities:", mp.nstr(worst, 3))
