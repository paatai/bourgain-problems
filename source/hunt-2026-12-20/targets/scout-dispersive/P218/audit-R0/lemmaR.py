# Independent tests of Lemma R (remark R0 of AUDIT2.md), written without using audit2/k_onestep.py.
# T1  exact, mod p: every minor of the principal pivot transform Z' on K is +- a minor of Z divided by det Z_KK,
#     det Z'[I,J] = +- det Z[(I-K)u(K-J),(J-K)u(K-I)]/det Z_KK ; principal minors go to principal minors ; Z'_ij = +-Z'_ji.
# T2  exact, mod p: for random Lam (with holes), all x != y connected in Lam, all K in N: the coefficient of prod V_v,
#     v in (F-path)u(N-K), in det M' is +- eps^n det Z_KK, for an ARBITRARY symmetric Z and arbitrary V on the path and on K.
# T3  hostile choice of Z: sup over complex symmetric Z (sizes 1e-8..1e8, singular, nearly singular, optimized) of the conditional
#     expectation E|g|^{-t}, g = det M'/det M, t = 0.45 (finite variance).  Lemma R says: bounded by one constant.
# T4  P( some eigenfunction has |psi(y)|^2 >= h and |psi(x)|^2 <= theta ) at distance n = 1,2,3: slope in theta (Lemma R gives every a < 1/2).
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import random, math, sys
from itertools import combinations, product
import numpy as np
p = 2 ** 31 - 1
random.seed(5); rng = np.random.default_rng(5)


def detp(A):
    A = [[a % p for a in r] for r in A]; n = len(A); d = 1
    for c in range(n):
        q = next((r for r in range(c, n) if A[r][c]), None)
        if q is None: return 0
        if q != c: A[c], A[q] = A[q], A[c]; d = -d
        d = d * A[c][c] % p; iv = pow(A[c][c], p - 2, p)
        for r in range(c + 1, n):
            f = A[r][c] * iv % p
            if f:
                A[r] = [(a - f * b) % p for a, b in zip(A[r], A[c])]
    return d % p


def sub(A, I, J): return [[A[i][j] for j in J] for i in I]


def invp(A):
    n = len(A); B = [[a % p for a in A[i]] + [int(i == j) for j in range(n)] for i in range(n)]
    for c in range(n):
        q = next(r for r in range(c, n) if B[r][c]); B[c], B[q] = B[q], B[c]
        iv = pow(B[c][c], p - 2, p); B[c] = [b * iv % p for b in B[c]]
        for r in range(n):
            if r != c and B[r][c]:
                f = B[r][c]; B[r] = [(a - f * b) % p for a, b in zip(B[r], B[c])]
    return [r[n:] for r in B]


def mul(A, B): return [[sum(a * b for a, b in zip(r, c)) % p for c in zip(*B)] for r in A] if A and B else []


def T1():
    n_id = n_pr = 0
    for k in (1, 2, 3, 4):
        for rep in range(6):
            Z = [[0] * k for _ in range(k)]
            for i in range(k):
                for j in range(i, k): Z[i][j] = Z[j][i] = random.randrange(p) if rep else random.randrange(3)
            for r in range(k + 1):
                for K in combinations(range(k), r):
                    dK = detp(sub(Z, K, K)) if K else 1
                    if dK == 0: continue
                    R = [i for i in range(k) if i not in K]; W = [[0] * k for _ in range(k)]
                    Ai = invp(sub(Z, K, K)) if K else []
                    AiB = mul(Ai, sub(Z, K, R)) if K and R else []
                    CAi = mul(sub(Z, R, K), Ai) if K and R else []
                    CAB = mul(CAi, sub(Z, K, R)) if K and R else []
                    for a, i in enumerate(K):
                        for b, j in enumerate(K): W[i][j] = Ai[a][b]
                        for b, j in enumerate(R): W[i][j] = -AiB[a][b] % p
                    for a, i in enumerate(R):
                        for b, j in enumerate(K): W[i][j] = CAi[a][b]
                        for b, j in enumerate(R): W[i][j] = (Z[i][j] - (CAB[a][b] if K else 0)) % p
                    for i in range(k):
                        for j in range(k): assert W[i][j] in (W[j][i], -W[j][i] % p)
                    Ks = set(K); idK = pow(dK, p - 2, p); seen = set()
                    for s in range(k + 1):
                        for I in combinations(range(k), s):
                            for J in combinations(range(k), s):
                                I2 = tuple(sorted((set(I) - Ks) | (Ks - set(J)))); J2 = tuple(sorted((set(J) - Ks) | (Ks - set(I))))
                                assert len(I2) == len(J2); seen.add((I2, J2))
                                lhs = detp(sub(W, I, J)) if s else 1; rhs = (detp(sub(Z, I2, J2)) if I2 else 1) * idK % p
                                assert lhs in (rhs, -rhs % p); n_id += 1
                                if I == J: assert I2 == J2; n_pr += 1
                    assert len(seen) == math.comb(2 * k, k)
    print(f"T1: {n_id} minors of pivot transforms (sizes 1-4): identity exact; the map of index pairs is a bijection; {n_pr} principal minors go to principal minors")


def nb(v): return [v[:i] + (v[i] + s,) + v[i + 1:] for i in range(len(v)) for s in (1, -1)]


def geometry(S, x, y):
    S = set(S); prev = {x: None}; todo = [x]
    for v in todo:
        for w in nb(v):
            if w in S and w not in prev: prev[w] = v; todo.append(w)
    if y not in prev: return None
    P = [y]
    while P[-1] != x: P.append(prev[P[-1]])
    P.reverse(); F = list(P)
    for v in P[:-1]:
        for w in nb(v):
            if w in S and w not in F: F.append(w)
    N = []
    for v in F:
        for w in nb(v):
            if w in S and w not in F and w not in N: N.append(w)
    return P, F, N


def T2():
    cases = coefs = 0; far = 0; bdry = 0; yN = 0; empty = 0
    for d, L, reps in ((1, 9, 60), (2, 4, 90), (2, 6, 40), (3, 3, 40)):
        for _ in range(reps):
            box = list(product(range(L), repeat=d)); dens = random.choice((0.5, 0.7, 1.0)); S = [v for v in box if random.random() < dens]
            if len(S) < 2: continue
            x, y = random.sample(S, 2); g = geometry(S, x, y)
            if g is None: continue
            P, F, N = g; n = len(P) - 1; U = F + N; f = len(F); k = len(N)
            if k > 6: N = N[:]; 
            eps = random.randrange(1, p); z = random.randrange(p); idx = {v: i for i, v in enumerate(U)}
            Z = [[0] * k for _ in range(k)]
            for i in range(k):
                for j in range(i, k): Z[i][j] = Z[j][i] = random.randrange(p)
            def M(V):
                A = [[0] * (f + k) for _ in range(f + k)]
                for i, v in enumerate(U):
                    A[i][i] = (V[i] - z) % p if i < f else (V[i] + Z[i - f][i - f]) % p
                    for w in nb(v):
                        j = idx.get(w)
                        if j is not None and (i < f or j < f): A[i][j] = eps
                for i in range(k):
                    for j in range(k):
                        if i != j: A[f + i][f + j] = Z[i][j]
                return A
            rows = [i for i in range(f + k) if U[i] != y]; cols = [i for i in range(f + k) if U[i] != x]
            subsets = [K for r in range(k + 1) for K in combinations(range(k), r)]; random.shuffle(subsets)
            for K in subsets[:4]:
                T = [i for i in range(f) if U[i] not in P] + [f + i for i in range(k) if i not in K]
                if len(T) > 9: continue
                base = [random.randrange(p) for _ in U]          # arbitrary values on the path and on K
                for i in range(f + k):
                    if i not in T: pass
                co = 0
                # coefficient of prod_T V in a polynomial that is affine in each variable, at V = 0 on the path and K (constant term there)
                b0 = [0 if (U[i] in P or (i >= f and (i - f) in K)) else base[i] for i in range(f + k)]
                for m in range(1 << len(T)):
                    V = list(b0)
                    for a, i in enumerate(T): V[i] = (m >> a) & 1
                    s = -1 if (len(T) - bin(m).count('1')) % 2 else 1
                    co += s * detp(sub(M(V), rows, cols))
                rhs = pow(eps, n, p) * (detp(sub(Z, K, K)) if K else 1) % p
                assert co % p in (rhs, -rhs % p); coefs += 1
            cases += 1; far = max(far, n); empty += (k == 0)
            bdry += any(w not in set(S) for w in nb(x)); yN += any(w in N for w in nb(y))
    print(f"T2: {cases} random sets, d <= 3, distance up to {far}; {coefs} coefficients = +- eps^n det Z_KK (exact). x next to the boundary or a hole: {bdry}; y with neighbours in N: {yN}; N empty: {empty}")


def T3():
    t = 0.45
    configs = {
        'd=1, Lam={x,y}': ([(0,), (1,)], (0,), (1,)),
        'd=1, path of 3, x at the end': ([(0,), (1,), (2,)], (0,), (1,)),
        'd=1, path of 3, x in the middle': ([(0,), (1,), (2,)], (1,), (2,)),
        'd=1, n=1, bulk': ([(i,) for i in range(-6, 7)], (0,), (1,)),
        'd=1, n=3, bulk': ([(i,) for i in range(-6, 9)], (0,), (3,)),
        'd=2, n=1, corner of a square': (list(product(range(3), repeat=2)), (0, 0), (0, 1)),
        'd=2, n=2, corner of a square': (list(product(range(4), repeat=2)), (0, 0), (1, 1)),
    }
    for name, (S, x, y) in configs.items():
        P, F, N = geometry(S, x, y); f, k = len(F), len(N); U = F + N; idx = {v: i for i, v in enumerate(U)}
        for eps in (0.1, 1.0):
            W = 1.0; K0 = 3 * (W + 2 * len(x) * eps); ns = 20000
            V = rng.uniform(-W, W, (ns, f + k)); V[:, idx[y]] = K0
            base = np.zeros((f + k, f + k), complex)
            for v in U:
                for w in nb(v):
                    if w in idx and (idx[v] < f or idx[w] < f): base[idx[v], idx[w]] = eps
            rows = [i for i in range(f + k) if U[i] != y]; cols = [i for i in range(f + k) if U[i] != x]
            def val(Z, z, m=ns):
                M = np.repeat(base[None], m, 0); r = np.arange(f + k); M[:, r, r] += V[:m]; M[:, r[:f], r[:f]] -= z
                if k: M[:, f:, f:] += Z
                sc = 1.0
                if k:                                       # scale rows of N to avoid overflow; does not change the quotient
                    s = np.maximum(1, np.abs(Z).max(1)); M[:, f:, :] /= s[None, :, None]
                a = np.abs(np.linalg.det(M)); b = np.abs(np.linalg.det(M[:, rows][:, :, cols]))
                b = np.maximum(b, 1e-300)
                return float(np.mean((a / b) ** t))
            best = 0; bz = None
            tries = 1 if k == 0 else 120
            for _ in range(tries):
                z = complex(rng.uniform(-W - 2 * eps, W + 2 * eps), 10 ** rng.uniform(-8, 0)); Z = np.zeros((k, k), complex)
                if k:
                    kind = rng.integers(4); q = rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k)) * (rng.random() < .7)
                    if kind == 0: Z = q * 10 ** rng.uniform(-8, 8)
                    elif kind == 1: Z = q * 10 ** rng.uniform(-6, 6, (k, k))
                    elif kind == 2: c = q[:, :1] * 10 ** rng.uniform(-3, 5, (k, 1)); Z = c @ c.T + q * 10 ** rng.uniform(-9, 0)
                    else: Z = np.fliplr(np.diag(10 ** rng.uniform(-3, 7, k))) + 0j
                    Z = (Z + Z.T) / 2
                v = val(Z, z, 2000)
                if v > best: best, bz = v, (Z, z)
            Z, z = bz; best = val(Z, z)
            if k:
                st = 0.5
                for _ in range(120):                        # hill climbing in the size of the entries
                    D = 1 + st * (rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k))); D = (D + D.T) / 2
                    Y = Z * D; zz = complex(np.clip(z.real + st * rng.normal() * .3, -W - 2 * eps, W + 2 * eps), z.imag)
                    v = val(Y, zz, 4000)
                    if v > val(Z, z, 4000): Z, z = Y, zz
                    else: st = max(0.05, st * 0.97)
                best = max(best, val(Z, z))
            print(f"T3: {name:34s} eps={eps}: |F|={f} |N|={k}  largest E|g|^(-0.45) over Z found: {best:9.3f}")
        sys.stdout.flush()


def T4():
    L = 40; eps = 0.6; reps = 40000
    ths = [10 ** -e for e in (2, 3, 4, 5, 6)]; h = 0.05; y = L // 2
    cnt = {n: np.zeros(len(ths)) for n in (1, 2, 3)}
    off = eps * (np.eye(L, k=1) + np.eye(L, k=-1)); done = 0
    while done < reps:
        b = 2000; V = rng.uniform(-1, 1, (b, L)); H = off[None] + V[:, :, None] * np.eye(L)[None]
        psi2 = np.linalg.eigh(H)[1] ** 2; big = psi2[:, y, :] >= h
        for n in cnt:
            for i, th in enumerate(ths): cnt[n][i] += np.any(big & (psi2[:, y - n, :] <= th), axis=1).sum()
        done += b
    for n in cnt:
        P = cnt[n] / reps; sl = [math.log10(P[i] / P[i + 1]) if P[i + 1] > 0 else float('nan') for i in range(len(ths) - 1)]
        print(f"T4: d=1, 40 sites, eps={eps}, h={h}, distance {n}: P for theta=1e-2..1e-6: " + ' '.join(f'{x:.5f}' for x in P) + '   slopes ' + ' '.join(f'{x:.2f}' for x in sl))


if __name__ == '__main__':
    T1(); T2(); sys.stdout.flush(); T3(); T4()
