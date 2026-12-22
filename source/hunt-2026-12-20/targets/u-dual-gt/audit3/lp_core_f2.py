# Independent finite model of the core mechanism of CONSTRUCTOR-3.md (auditor's script, NOT a proof).
#
# Real variant over F_2, in which the effect is visible for small n.  G = F_2^n x V_1 x ... x V_B, V_b = F_{q0}^{2m} with the
# hyperbolic quadratic form Q.  r_j(x,y) = (-1)^{x_j} prod_b chi(c_b(j) Q_b(y_b)), chi(a) = (-1)^{Tr a}, c_b(j) != 0.
#   |r_j| = 1,  |r_j^| = 1/X with X = prod q0^m = |V|^{1/2}   (flat),
#   r_S = prod_{j in S} r_j, |S| >= 2, is less flat: some block b has sum_{j in S} c_b(j) = 0.
# Norm to be computed:  ||g||_* = min ||g_1||_1 + ||g_2||_A / X  =  max { E f g : |f| <= 1, |f^| <= 1/X },  g = r_1 + ... + r_n.
# Riesz product bound (analogue of Step 3):  ||g||_* <= 1 + X^{-1} sum_{|S| != 1} ||r_S||_A.
# Trivial bound: ||g||_1 = E|r_1 + ... + r_n|  (1.5 for n = 3, 4; 1.875 for n = 5, 6).
# Exact reduction: average f over the product of the orthogonal groups O^+(2m, q0); the LP lives on the orbits {0}, {Q = z, y != 0}.
import itertools, sys, math
import numpy as np
from scipy.optimize import linprog

# --- arithmetic in F_2 and F_4 (elements 0,1,2=w,3=w^2) ---
ADD4 = [[a ^ b for b in range(4)] for a in range(4)]
LOG = {1: 0, 2: 1, 3: 2}; EXP = [1, 2, 3]
def mul(a, b, q0):
    if a == 0 or b == 0: return 0
    if q0 == 2: return 1
    return EXP[(LOG[a] + LOG[b]) % 3]
def inv(a, q0):
    return 1 if q0 == 2 else EXP[(-LOG[a]) % 3]
def tr(a, q0):                       # absolute trace to F_2
    if q0 == 2: return a
    return {0: 0, 1: 0, 2: 1, 3: 1}[a]
chi = lambda a, q0: (-1) ** tr(a, q0)

def block(q0, m):
    """orbits: index 0 = {0}, index 1+z = {y != 0, Q(y) = z}; returns weights |O|/|V| and the matrix T: f -> f^ on orbits"""
    q = q0; V = q ** (2 * m)
    size = [1] + [q ** (2*m-1) + q ** m - q ** (m-1) - 1] + [q ** (2*m-1) - q ** (m-1)] * (q - 1)
    assert sum(size) == V
    T = np.zeros((q + 1, q + 1))
    T[0, :] = np.array(size, float) / V
    for zk in range(q):              # k != 0 with Q*(k) = zk
        T[1 + zk, 0] = 1 / V
        for z in range(q):
            K = sum(chi(mul(c, z, q) ^ mul(zk, inv(c, q), q), q) for c in range(1, q))   # Kloosterman sum
            T[1 + zk, 1 + z] = (q ** (m-1) * K - (1 if z == 0 else 0)) / V
    # T is an involution up to the factor |V|: check
    assert np.allclose(T @ T * V, np.eye(q + 1))
    return np.array(size, float) / V, T

def brute_check(q0, m):
    """compare T with a direct computation on V = F_{q0}^{2m} (only for small sizes)"""
    q = q0; pts = list(itertools.product(range(q), repeat=2 * m))
    def Q(y):
        s = 0
        for i in range(m): s ^= mul(y[2*i], y[2*i+1], q)
        return s
    orb = lambda y: 0 if not any(y) else 1 + Q(y)
    w, T = block(q0, m); V = len(pts)
    D = np.zeros((q + 1, q + 1)); seen = {}
    for k in pts:
        row = np.zeros(q + 1)
        for y in pts:
            s = 0
            for a, b in zip(k, y): s ^= mul(a, b, q)
            row[orb(y)] += chi(s, q) / V
        o = orb(k)
        if o in seen: assert np.allclose(seen[o], row)
        seen[o] = row; D[o] = row
    assert np.allclose(D, T); return True

def model(n, blocks):
    """blocks: list of (q0, m, c) with c a tuple of n nonzero elements of F_{q0}"""
    X = math.prod(q0 ** m for q0, m, c in blocks)
    shapes = [2 ** n] + [q0 + 1 for q0, m, c in blocks]
    H = np.array([[(-1) ** bin(a & b).count("1") for b in range(2 ** n)] for a in range(2 ** n)], float) / 2 ** n
    W = [np.full(2 ** n, 2.0 ** (-n))]; Ts = [H]
    for q0, m, c in blocks:
        w, T = block(q0, m); W.append(w); Ts.append(T)
    r = []
    for j in range(n):
        f = np.array([(-1.0) ** ((x >> j) & 1) for x in range(2 ** n)])
        for q0, m, c in blocks:
            assert c[j] != 0
            f = np.multiply.outer(f, np.array([1.0] + [chi(mul(c[j], z, q0), q0) for z in range(q0)]))
        r.append(f)
    return X, shapes, W, Ts, r

def apply(Ts, f):
    for ax, T in enumerate(Ts):
        f = np.moveaxis(np.tensordot(T, f, axes=(1, ax)), 0, ax)
    return f

def Anorm(Ts, W, f):                 # sum over the dual group: orbit sizes are the same as for V
    F = apply(Ts, f); size = 1.0
    for ax, w in enumerate(W): size = np.multiply.outer(size, w / w[0]) if ax else w / w[0]
    return float((np.abs(F) * size).sum())

def run(n, blocks, solve=True):
    X, shapes, W, Ts, r = model(n, blocks)
    wt = W[0]
    for w in W[1:]: wt = np.multiply.outer(wt, w)
    assert abs(wt.sum() - 1) < 1e-12
    flat = max(np.abs(apply(Ts, f)).max() for f in r)
    assert abs(flat * X - 1) < 1e-9
    bound = 1.0
    for S in itertools.product((0, 1), repeat=n):
        if sum(S) == 1: continue
        f = np.ones(shapes)
        for j in range(n):
            if S[j]: f = f * r[j]
        a = Anorm(Ts, W, f)
        if sum(S) >= 2: assert a < X * 0.999, (S, a, X)
        bound += a / X
    g = sum(r); l1 = float((np.abs(g) * wt).sum())
    N = g.size
    val = float("nan")
    if solve:
        M = np.array([[1.0]])
        for T in Ts: M = np.kron(M, T)
        A = np.vstack([M, -M]) * X   # |f^| X <= 1
        res = linprog(-(g * wt).ravel() , A_ub=A, b_ub=np.ones(2 * N), bounds=[(-1, 1)] * N, method="highs")
        assert res.status == 0, res.message
        f = res.x.reshape(shapes); val = -res.fun
        # certificate from the dual: g*wt = (l1 part) + (A part)
        y = -res.ineqlin.marginals; nu = (y[:N] - y[N:])
        g2 = (A[:N].T @ nu); g1 = (g * wt).ravel() - g2
        dualval = np.abs(g1).sum() + np.abs(nu).sum()
        assert abs(dualval - val) < 1e-6 * max(1, val), (dualval, val)
        assert np.abs(f).max() <= 1 + 1e-9 and (np.abs(apply(Ts, f)) * X).max() <= 1 + 1e-7
    print(f"n={n} blocks={[(q0, m) for q0, m, c in blocks]} |G|=2^{n + sum(2*m*(1 if q0 == 2 else 2) for q0, m, c in blocks)} X={X:.4g} "
          f"variables={N}: LP norm of r_1+...+r_n = {val:.5f};  Riesz product bound = {bound:.5f};  L^1 norm = {l1:.4f}; A-norm/X = {n}", flush=True)
    return val, bound, l1

if __name__ == "__main__":
    for q0, m in ((2, 1), (2, 2), (2, 3), (4, 1), (4, 2)): brute_check(q0, m)
    print("orbit matrices agree with direct sums on F_2^2, F_2^4, F_2^6, F_4^2, F_4^4")
    for m1, m2 in ((1, 1), (2, 1), (3, 2), (5, 2), (6, 3), (8, 4), (10, 5)):   # larger X: solver tolerance
        v, b, l = run(3, [(2, m1, (1, 1, 1)), (4, m2, (1, 2, 3))])
        assert v <= min(b, l) + 1e-7
    for m1, m2 in ((3, 2),):   # (5,2), (6,3): too slow with this solver, stopped
        v, b, l = run(4, [(2, m1, (1, 1, 1, 1)), (4, m2, (1, 2, 3, 1)), (4, m2, (1, 2, 2, 3))])
        assert v <= min(b, l) + 1e-7
