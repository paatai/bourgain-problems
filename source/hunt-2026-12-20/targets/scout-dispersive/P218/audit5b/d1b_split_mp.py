"""Paper on Theorem D (cd97b694), Lemma 5, INSIDE the range of the lemma (q = 2d(1+4D_0)|eps|^(1/2) <= e^-5).
d1_split.py used larger eps, where only the algebra is tested. Here: 160 digits, no cut-off for small entries,
all estimates (MW), (Wj), (X), (trunc) with their weights, and their Lipschitz constants in V_{S'}.
V uniform on [0,1], so D_0 = 1: the range is |eps| <= 4.5e-7 (d=1), 1.1e-7 (d=2)."""
import itertools, random, time
from mpmath import mp, mpf, matrix, eigsy, sqrt, exp, eye, diag
mp.dps = 160
rnd = random.Random(11)

def sites(d, R): return [x for x in itertools.product(range(-R, R+1), repeat=d) if sum(map(abs, x)) <= R]
def dist(x, y): return sum(abs(a-b) for a, b in zip(x, y))
def ham(S, V, eps):
    n = len(S); H = matrix(n, n)
    for i in range(n):
        H[i, i] = V[S[i]]
        for k in range(i):
            if dist(S[i], S[k]) == 1: H[i, k] = H[k, i] = eps
    return H
def sub(A, r, c):
    B = matrix(len(r), len(c))
    for i, a in enumerate(r):
        for k, b in enumerate(c): B[i, k] = A[a, b]
    return B
def power(A, p):
    E, Q = eigsy(A); n = A.rows
    return Q*diag([E[i]**p for i in range(n)])*Q.T

def build(Lam, B, Sp, V, eps):
    n = len(Lam); ix = {s: i for i, s in enumerate(Lam)}; H = ham(Lam, V, eps); E, U = eigsy(H)
    Psi = matrix(n, len(Sp)); xi = []; phi = matrix(n, len(Sp))
    for c, j in enumerate(Sp):
        m = max(range(n), key=lambda a: abs(U[ix[j], a])); xi.append(E[m])
        s = 1 if U[ix[j], m] > 0 else -1
        for i in range(n): Psi[i, c] = U[i, m]/U[ix[j], m]; phi[i, c] = s*U[i, m]
    b = [ix[s] for s in B]; al = list(range(len(Sp))); X0 = sub(Psi, b, al); HB = sub(H, b, b)
    X = X0*power(X0.T*X0, mpf(-1)/2)
    ib = {s: i for i, s in enumerate(B)}; s = [ib[j] for j in Sp]; r = [i for i in range(len(B)) if i not in s]
    A = sub(X, s, al); F1 = sub(X, r, al); T = power(A*A.T, mpf(1)/2); O = T**-1*A; F = F1*O.T
    Q = (eye(len(s))+T)**-1; Er = eye(len(r))-F*Q*F.T
    W = matrix(len(B), len(r))
    for a, i in enumerate(s):
        for k in range(len(r)): W[i, k] = -F[k, a]
    for a, i in enumerate(r):
        for k in range(len(r)): W[i, k] = Er[a, k]
    M = W.T*HB*W-sub(HB, r, r); M1 = X.T*HB*X-diag(xi); M2 = W.T*HB*X
    return dict(X=X, W=W, M=M, M1=M1, M2=M2, xi=xi, Xphi=X-sub(phi, b, al)), s, r

def quantities(Z, s, r, B, Sp, eps, th):
    """maxima of |entry| * weight / size for each estimate; Z contains the matrices or their difference quotients"""
    P = [B[i] for i in r]; ds = [min(dist(x, j) for j in Sp) for x in P]; q = {}
    wt = lambda a, c: exp(dist(P[a], P[c])+2*ds[a]+2*ds[c])
    R = range(len(r)); J = range(len(Sp)); BB = range(len(B))
    q['M'] = max(abs(Z['M'][a, c])*wt(a, c) for a in R for c in R)/eps
    q['W-1'] = max(abs(Z['W'][r[a], c]-Z.get('one', 0)*(a == c))*wt(a, c) for a in R for c in R)/eps
    q['W_j'] = max(abs(Z['W'][s[l], c])*exp(4*dist(Sp[l], P[c])) for l in J for c in R)/sqrt(eps)
    q['X-1'] = max(abs(Z['X'][x, l]-Z.get('one', 0)*(x == s[l]))*exp(4*dist(B[x], Sp[l])) for x in BB for l in J)/sqrt(eps)
    if th:
        q['X-phi'] = max(abs(Z['Xphi'][x, l])*exp(4*dist(B[x], Sp[l])) for x in BB for l in J)/th
        q['M2'] = max(abs(Z['M2'][a, l])*exp(4*dist(P[a], Sp[l])) for a in R for l in J)/th
        q['M1'] = max(abs(Z['M1'][a, l])*exp(4*dist(Sp[a], Sp[l])) for a in J for l in J)/th
    return q

for d, R, RB, eps in [(1, 8, 8, '4e-7'), (1, 8, 6, '4e-7'), (1, 8, 6, '1e-9'), (2, 3, 3, '1e-7'), (2, 3, 2, '1e-7')]:
    t0 = time.time(); eps = mpf(eps); Lam = sites(d, R); B = [x for x in Lam if sum(map(abs, x)) <= RB]
    V = {x: mpf(rnd.random()) for x in Lam}
    inner = [x for x in B if sum(map(abs, x)) <= (RB if RB == R else RB-1)]
    Sp = [j for j in inner if all(abs(V[j]-V[y]) > (0.03 if dist(j, y) <= 2 else 0.001) for y in Lam if y != j)]
    if len(Sp) == len(B): Sp = Sp[1:]
    out = [x for x in Lam if x not in B]; th = exp(-min(dist(x, j) for x in out for j in Sp)) if out else 0
    Z, s, r = build(Lam, B, Sp, V, eps); n = len(B); U = matrix(n, n)
    for i in range(n):
        for c in range(len(s)): U[i, c] = Z['X'][i, c]
        for c in range(len(r)): U[i, len(s)+c] = Z['W'][i, c]
    un = max(abs(v) for v in U.T*U-eye(n)); q = quantities(dict(Z, one=1), s, r, B, Sp, eps, th)
    if not th: q['M1,M2 (must be 0)'] = max([abs(v) for v in Z['M1']]+[abs(v) for v in Z['M2']])
    h = mpf(10)**-20; lip = {}
    for i in range(len(Sp)):
        V2 = dict(V); V2[Sp[i]] += h; Y, _, _ = build(Lam, B, Sp, V2, eps)
        D = {k: (Y[k]-Z[k])/h for k in ('X', 'W', 'M', 'M1', 'M2', 'Xphi')}
        for k, v in quantities(D, s, r, B, Sp, eps, th).items(): lip[k] = max(lip.get(k, 0), v)
        ev = eigsy(D['M'], eigvals_only=True); lip['M (op)'] = max(lip.get('M (op)', 0), max(abs(e) for e in ev)/eps)
    f = lambda q: '  '.join(f'{k} {mp.nstr(v, 3)}' for k, v in q.items())
    print(f"d={d} |Lam|={len(Lam)} |B|={n} |S'|={len(s)} eps={mp.nstr(eps, 2)} theta={mp.nstr(mpf(th), 3)}: unitary {mp.nstr(un, 2)}  ({time.time()-t0:.0f} s)")
    print('   sup:', f(q)); print('   Lip:', f(lip), flush=True)
