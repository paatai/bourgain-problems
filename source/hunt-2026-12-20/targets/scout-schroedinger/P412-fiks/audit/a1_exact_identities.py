# AUDIT (independent of the constructor's scripts).  Exact integer / rational arithmetic only.
#
# 1. In the ORIGINAL form (all hoppings +1, potentials V1(n)+V2(m), interaction f(n-m)) with V2(m) = -V1(m+j):
#    ell_j(psi) = sum_n (-1)^n psi(n, n-j)   satisfies   ell_j(H^k psi) = f(j)^k ell_j(psi)   exactly, d = 1.
# 2. The same in the form (1) of CONSTRUCTOR.md for d = 2 (lattice Z^2 x Z^2) with random V, W, W(n,n) = 0.
# 3. Control: with V2(m) = -V1(m+j) broken at one site, or with j replaced by j+1, the identity fails.
# 4. Generic commutator identity J H J^* A = [h,A] + W o A + u Pi A  on random integer matrices with finite support.
import random, itertools
from collections import defaultdict
random.seed(20261222)

def apply_H_1d(psi, V1, V2, f):
    out = defaultdict(int)
    for (n, m), a in psi.items():
        if a == 0: continue
        for e in (1, -1):
            out[(n+e, m)] += a
            out[(n, m+e)] += a
        out[(n, m)] += (V1(n) + V2(m) + f(n-m)) * a
    return out

def ell(psi, j):
    return sum((-1)**(n % 2) * a for (n, m), a in psi.items() if n - m == j)

def test_1d(j, breakit=None, K=9):
    Vtab = defaultdict(lambda: None)
    def V1(n):
        if Vtab[n] is None: Vtab[n] = random.randint(-7, 7)
        return Vtab[n]
    def V2(m):
        v = -V1(m + j)
        if breakit == 'site' and m == 0: v += 1
        return v
    ftab = {r: random.randint(-5, 5) for r in range(-60, 61)}
    if ftab[j] == 0: ftab[j] = 3
    f = lambda r: ftab.get(r, 0)
    jj = j + 1 if breakit == 'line' else j
    psi = defaultdict(int)
    for _ in range(12):
        psi[(random.randint(-4, 4), random.randint(-4, 4))] += random.randint(-3, 3)
    psi[(0, -jj)] += 1
    e0 = ell(psi, jj); ok = True; uu = f(jj); cur = psi; vals = [e0]
    for k in range(1, K+1):
        cur = apply_H_1d(cur, V1, V2, f)
        ek = ell(cur, jj); vals.append(ek)
        ok &= (ek == uu**k * e0)
    return ok, uu, vals

print('1. original form, d=1, lines j = -3..3 (20 random samples each), exact:',
      all(test_1d(j)[0] for j in range(-3, 4) for _ in range(20)))
print('   sample:', test_1d(2))
print('3. control, one site of V2 changed: identity holds in',
      sum(test_1d(0, 'site')[0] for _ in range(50)), 'of 50 samples')
print('   control, wrong line (j+1):       identity holds in',
      sum(test_1d(0, 'line')[0] for _ in range(50)), 'of 50 samples')

# ---- d = 2, form (1)
def test_2d(K=4):
    Vt = {}; Wt = {}
    def V(n):
        return Vt.setdefault(n, random.randint(-6, 6))
    def W(n, m):
        return 0 if n == m else Wt.setdefault((n, m), random.randint(-6, 6))
    u = random.choice([-3, -2, -1, 1, 2, 3])
    E = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    psi = defaultdict(int)
    pts = list(itertools.product(range(-1, 2), repeat=2))
    for _ in range(10):
        psi[(random.choice(pts), random.choice(pts))] += random.randint(-3, 3)
    psi[((0, 0), (0, 0))] += 1
    L = lambda p: sum((-1)**((n[0]+n[1]) % 2) * a for (n, m), a in p.items() if n == m)
    e0 = L(psi); cur = psi; ok = True
    for k in range(1, K+1):
        out = defaultdict(int)
        for (n, m), a in cur.items():
            if a == 0: continue
            for e in E:
                out[((n[0]+e[0], n[1]+e[1]), m)] += a
                out[(n, (m[0]+e[0], m[1]+e[1]))] += a
            out[(n, m)] += (V(n) - V(m) + W(n, m) + (u if n == m else 0)) * a
        cur = out
        ok &= (L(cur) == u**k * e0)
    return ok
print('2. form (1), d=2, random V, W (10 samples), exact:', all(test_2d() for _ in range(10)))

# ---- commutator form, finitely supported integer matrices inside a big box (support never reaches the boundary)
def comm_test(N=11):
    V = [random.randint(-6, 6) for _ in range(N)]
    u = random.randint(1, 5)
    W = [[0 if n == m else random.randint(-6, 6) for m in range(N)] for n in range(N)]
    psi = [[random.randint(-4, 4) if 2 <= n < N-2 and 2 <= m < N-2 else 0 for m in range(N)] for n in range(N)]
    g = lambda M, n, m: M[n][m] if 0 <= n < N and 0 <= m < N else 0
    H = [[g(psi, n+1, m)+g(psi, n-1, m)+g(psi, n, m+1)+g(psi, n, m-1)
          + (V[n]-V[m]+W[n][m]+(u if n == m else 0))*psi[n][m] for m in range(N)] for n in range(N)]
    A = [[(-1)**m*psi[n][m] for m in range(N)] for n in range(N)]
    h = [[(V[n] if n == m else 0)+(1 if abs(n-m) == 1 else 0) for m in range(N)] for n in range(N)]
    mul = lambda X, Y: [[sum(X[i][k]*Y[k][j] for k in range(N)) for j in range(N)] for i in range(N)]
    hA, Ah = mul(h, A), mul(A, h)
    R = [[hA[n][m]-Ah[n][m]+W[n][m]*A[n][m]+(u*A[n][m] if n == m else 0) for m in range(N)] for n in range(N)]
    L = [[(-1)**m*H[n][m] for m in range(N)] for n in range(N)]
    return L == R
print('4. J H J^* A = [h,A] + W o A + u Pi A, exact, 30 samples:', all(comm_test() for _ in range(30)))
