# AUDIT (independent code): the exceptional set as the point spectrum of ONE self-adjoint operator.
#
# u is exceptional iff G A = u Q A has a solution A = D + R with R = QA != 0.  Put K = span{ G D : D diagonal } (inside ran Q).
# The Pi-component of the equation is Pi G R = 0, i.e. R is orthogonal to K; the Q-component says (G_Q - u) R = - G D, which lies in K.
# So R is an eigenvector, with eigenvalue u, of the compression C of G to M = ran Q ominus K.  C does not depend on u.
# This proves countability a second time (eigenvectors of a self-adjoint C for different u are orthogonal), and it shows again that
# the set depends on (V, W) only.
#
# Part 1: exact integer arithmetic, N x N matrices, N = 3, 4.  For the pencil G - uQ (symmetric, kernel contains the identity matrix)
#   u is exceptional iff c(u) = 0, where c(u) is the determinant of G - uQ with the row and column (0,0) removed.
#   We check c(u) = const * det(B^T G B - u B^T B), B = integer basis of M, at more than deg + 1 integer points.
# Part 2: floating point, N = 7 with the data of the constructor's exceptional_check.py: list of the (N-1)^2 values.
import numpy as np, itertools, random
from fractions import Fraction

def det_int(M):
    """exact determinant of an integer matrix (Bareiss)"""
    A = [row[:] for row in M]; n = len(A); sign = 1; prev = 1
    for k in range(n-1):
        if A[k][k] == 0:
            for i in range(k+1, n):
                if A[i][k] != 0:
                    A[k], A[i] = A[i], A[k]; sign = -sign; break
            else:
                return 0
        for i in range(k+1, n):
            for j in range(k+1, n):
                A[i][j] = (A[i][j]*A[k][k]-A[i][k]*A[k][j])//prev
            A[i][k] = 0
        prev = A[k][k]
    return sign*A[n-1][n-1]

def build(N, V, W):
    idx = {(i, j): i*N+j for i in range(N) for j in range(N)}
    G = [[0]*(N*N) for _ in range(N*N)]
    for i in range(N):
        for j in range(N):
            a = idx[i, j]
            G[a][a] = V[i]-V[j]+(W[i][j] if i != j else 0)
            for e in (-1, 1):                       # (hA)_{ij} = A_{i+-1,j}+...,  (Ah)_{ij} = A_{i,j+-1}+...
                if 0 <= i+e < N: G[a][idx[i+e, j]] += 1
                if 0 <= j+e < N: G[a][idx[i, j+e]] -= 1
    return idx, G

def part1(N, seed):
    rnd = random.Random(seed)
    V = [rnd.randint(-4, 4) for _ in range(N)]
    W = [[0]*N for _ in range(N)]
    for i in range(N):
        for j in range(N):
            if i != j: W[i][j] = rnd.randint(-3, 3)
    idx, G = build(N, V, W)
    n = N*N
    assert all(G[a][b] == G[b][a] for a in range(n) for b in range(n))
    diag = [idx[i, i] for i in range(N)]; off = [a for a in range(n) if a not in diag]
    # K is spanned by the N-1 vectors f_s with entries 1 at (s,s+1) and -1 at (s+1,s) up to a common sign: check with G D
    for s in range(N):
        col = [G[a][diag[s]] for a in range(n)]
        assert all(col[d] == 0 for d in diag)
    # integer basis of M: e_{(i,j)} for |i-j| > 1, and the vector orthogonal to GD in each pair {(s,s+1),(s+1,s)}
    B = []
    for i in range(N):
        for j in range(N):
            if abs(i-j) > 1:
                v = [0]*n; v[idx[i, j]] = 1; B.append(v)
    for s in range(N-1):
        # (G e_{ss}) at (s,s+1) and (s+1,s)
        p, q = G[idx[s, s+1]][diag[s]], G[idx[s+1, s]][diag[s]]
        v = [0]*n; v[idx[s, s+1]] = q; v[idx[s+1, s]] = -p; B.append(v)
    for v in B:
        assert all(sum(v[a]*G[a][d] for a in range(n)) == 0 for d in diag)      # orthogonal to K
    assert len(B) == (N-1)**2
    GB = [[sum(G[a][b]*v[b] for b in range(n) if v[b]) for a in range(n)] for v in B]
    BGB = [[sum(w[a]*gb[a] for a in range(n) if w[a]) for gb in GB] for w in B]
    BB = [[sum(x*y for x, y in zip(v, w)) for v in B] for w in B]
    keep = [a for a in range(n) if a != diag[0]]
    ratios = set(); m = len(B)
    for u in range(-(m+3)//2, (m+3)//2+2):
        c = det_int([[G[a][b]-(u if (a == b and a not in diag) else 0) for b in keep] for a in keep])
        d = det_int([[BGB[i][j]-u*BB[i][j] for j in range(m)] for i in range(m)])
        if d == 0 or c == 0:
            assert d == 0 and c == 0
        else:
            ratios.add(Fraction(c, d))
    return len(ratios) == 1, ratios

print('1. exact: c(u) = const * det(C - u) on M, random integer V, W:',
      all(part1(N, s)[0] for N in (3, 4) for s in range(6)), ' sample constant:', part1(4, 0)[1])

N = 7; lam = 1.3; om = (np.sqrt(5)-1)/2; th = 0.217
def compress(V, W):
    idx, G = build(N, list(V), W); G = np.array(G, float)
    d = [idx[i, i] for i in range(N)]; off = [a for a in range(N*N) if a not in d]
    K = G[np.ix_(off, d)]; U, S, _ = np.linalg.svd(K); r = int((S > 1e-10).sum()); M = U[:, r:]
    GQ = G[np.ix_(off, off)]
    return np.linalg.eigvalsh(M.T@GQ@M), np.linalg.eigvalsh(GQ), np.linalg.eigvalsh(G)
V = 2*lam*np.cos(2*np.pi*(np.arange(N)*om+th)); W0 = [[0]*N for _ in range(N)]
c, gq, g = compress(V, W0)
print(f'2. N={N}, constructor data: {len(c)} = (N-1)^2 values, of which |u|<1e-9: {(np.abs(c)<1e-9).sum()}, others: {(np.abs(c)>1e-9).sum()}')
print('   largest |u| =', np.abs(c).max(), ' max sigma(G_Q) =', gq.max(), ' ||G|| =', np.abs(g).max())
rng = np.random.default_rng(0)
ok = True
for _ in range(200):
    V = rng.uniform(-3, 3, N); W = rng.uniform(-2, 2, (N, N)); c, gq, g = compress(V, W)
    ok &= (c.min() >= gq.min()-1e-9) and (c.max() <= gq.max()+1e-9) and (gq.max() <= g.max()+1e-9) and (gq.min() >= g.min()-1e-9)
print('   200 random (V, W): exceptional set inside [min,max] sigma(G_Q), inside [min,max] sigma(G):', bool(ok))
