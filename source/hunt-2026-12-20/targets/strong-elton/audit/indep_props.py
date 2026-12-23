"""Auditor's independent checks for Propositions 6, 9, 11, 12, 13 and for Theorem 1 with n much larger than the number of
classes (CONSTRUCTOR.md). Written without using the constructor's scripts. "exact" = integers or Fractions.
"""
import itertools
import math
import random
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull


# ---------------------------------------------------------------- [1] Theorem 1 when n >> number of classes
def big_theorem1(n, weight, seed):
    """Signed-pair systems: coordinates are the pairs {i<j} of [n], x_i = (1/D) sum_{j != i} +-w(i-j) e_{ij}, sign + if i < j
    and - if i > j, w > 0 symmetric on Z_n, D = sum_k w(k). By hand: ||x_i||_1 = 1; E||sum l_i eps_i x_i||_1 = (1/D)
    sum_{i<j} w(i-j) max(|l_i|,|l_j|) >= |l|_1/2 with equality for l = (1,..,1), so the RS constant is exactly 1/2 and
    t = 32; sum_i x_i = 0, so [n] is not beta-good for any beta > 0. With rho_i = 1/2 on the coordinates of x_i:
    d_i = 1/2 >= gamma^2, w_ij = w(i-j)/(2D). The goodness constant of A is min over nonempty B in A of
    w(B, complement of B)/(D |B|) (coarea formula), computed exactly by enumeration for small classes."""
    rng = random.Random(seed)
    w = [0] + [weight(min(k, n - k), n) for k in range(1, n)]
    D = sum(w)
    W = np.array([[w[(i - j) % n] for j in range(n)] for i in range(n)], dtype=np.int64)
    assert (W == W.T).all() and (W.sum(1) == D).all() and min(w[1:]) > 0
    t = 32
    c = np.array([rng.randrange(t) for _ in range(n)])
    moved = True
    while moved:                                    # W symmetric with constant row sums: the Perron vector is constant
        moved = False
        for i in range(n):
            cost = np.bincount(c, weights=W[i], minlength=t)
            s = int(cost.argmin())
            if cost[s] < cost[c[i]]:
                c[i], moved = s, True
    own = [int(W[i][c == c[i]].sum()) for i in range(n)]
    load = F(max(own), 2 * D)                        # own-class out-weight sum w_ij
    cert = F(1, 2) - load
    assert load <= F(1, 2) * F(2, t) and cert >= F(1, 16)
    sizes = np.bincount(c, minlength=t)
    true = None
    for s in range(t):
        A = np.flatnonzero(c == s)
        if 0 < len(A) <= 16:
            sub = W[np.ix_(A, A)]
            m = len(A)
            B = ((np.arange(1, 1 << m)[:, None] >> np.arange(m)) & 1).astype(np.int64)
            inner = ((B @ sub) * B).sum(1)
            g = min(1 - F(int(x), D * int(k)) for x, k in {(int(x), int(k)) for x, k in zip(inner, B.sum(1))})
            true = g if true is None else min(true, g)
    return (f"  n={n}: t={t}; class sizes {sizes.min()}..{sizes.max()}; max own-class load {float(load):.5f} (allowed "
            f"{float(F(1, 2) * F(2, t)):.5f}); every class certified {float(cert):.4f}-good by the key estimate (Theorem 1 claims "
            f"0.0625); smallest true goodness constant over classes with <= 16 elements: "
            + (f"{float(true):.4f}" if true is not None else "none that small"))


# ---------------------------------------------------------------- [2] Prop 6: point-line identity
def plane(q):
    pts = []
    for v in itertools.product(range(q), repeat=3):
        nz = next((x for x in v if x), None)
        if nz == 1:
            pts.append(v)
    L = np.array([[int(sum(a * b for a, b in zip(p, l)) % q == 0) for p in pts] for l in pts], dtype=np.int64)
    return L


def prop6():
    out = []
    for q in (2, 3, 5, 7, 11):
        L = plane(q)
        n = q * q + q + 1
        assert L.shape == (n, n) and (L.sum(0) == q + 1).all() and (L.sum(1) == q + 1).all()
        # q(q+1) e_p = (q+1) sum_{L ni p} 1_L - sum_L 1_L
        M = (q + 1) * (L.T @ L) - np.ones((n, 1), dtype=np.int64) @ L.sum(0)[None, :]
        ok = (M == q * (q + 1) * np.eye(n, dtype=np.int64)).all()
        coef = max(abs(F(1, q) - F(1, q * (q + 1))), F(1, q * (q + 1)))
        out.append(f"  q={q}: identity exact: {ok}; largest coefficient {coef} <= 2/q: {coef <= F(2, q)}")
    primes_powers = [q for q in range(2, 400) if len({p for p in range(2, q + 1) if q % p == 0 and all(p % d for d in range(2, p))}) == 1]
    b = lambda q: 2 * math.sqrt(2 * math.log(8 * (q * q + q + 1))) * math.sqrt(q + 1) / q
    first = next(q for q in primes_powers if all(b(r) < 1 for r in primes_powers if r >= q))
    out.append(f"  bound 2t sqrt(q+1)/q on gamma'^2 is below 1 only from q = {first} on (n = {first ** 2 + first + 1}); at q=101: {b(101):.4f}")
    return out


# ---------------------------------------------------------------- [3] Prop 9 exhaustively
def prop9(n, masks=None):
    pts = list(itertools.product((-1, 1), repeat=n))
    N = len(pts)
    neg = [pts.index(tuple(-v for v in p)) for p in pts]
    if masks is None:
        half = [i for i in range(N) if i < neg[i]]
        S = np.zeros(1 << len(half), dtype=np.int64)
        for k, i in enumerate(half):
            bit = (np.arange(1 << len(half)) >> k) & 1
            S |= bit * ((1 << i) | (1 << neg[i]))
        S = S[1:]
    else:
        S = masks
    size = np.array([bin(int(s)).count("1") for s in S]) if n <= 5 else None
    sh = {0: np.ones(len(S), bool)}
    for A in range(1, 1 << n):
        idx = [i for i in range(n) if A >> i & 1]
        ok = np.ones(len(S), bool)
        for tau in itertools.product((-1, 1), repeat=len(idx)):
            pm = sum(1 << k for k, p in enumerate(pts) if all(p[i] == v for i, v in zip(idx, tau)))
            ok &= (S & pm) != 0
        sh[A] = ok
    f = {0: np.zeros(len(S), np.int64)}
    for A in range(1, 1 << n):
        low = A & -A
        best = np.full(len(S), 99, dtype=np.int64)
        sub = A
        while sub:
            if sub & low:
                best = np.where(sh[sub], np.minimum(best, 1 + f[A ^ sub]), best)
            sub = (sub - 1) & A
        f[A] = best
    full = (1 << n) - 1
    nshat = sum(sh[A].astype(np.int64) for A in range(1 << n))
    pajor = bool((nshat >= size).all())
    bound = 4 * np.floor(np.log2(N / size) + 1e-12).astype(int) + 2
    dense = 2 * size > N
    two = np.zeros(len(S), bool)
    for A in range(1 << n):
        two |= sh[A] & sh[full ^ A]
    return (f"  n={n}: {len(S)} symmetric sets S; Pajor count holds: {pajor}; (a) delta>1/2 => A, A^c both shattered: "
            f"{bool(two[dense].all())} ({int(dense.sum())} sets); (b) min #shattered classes <= bound: {bool((f[full] <= bound).all())}; "
            f"largest min #classes by |S|: " + ", ".join(f"{int(z)}:{int(f[full][size == z].max())}" for z in sorted(set(size)))
            )


# ---------------------------------------------------------------- [4] Props 11 and 12 on random symmetric polytopes
def poly_job(seed):
    rng = np.random.default_rng(seed)
    out = dict(n11=0, bad11=0, dense=0, q=0, n12=0, bad12=0, dense12=0, minq=9.0)
    for _ in range(12):
        n = int(rng.integers(3, 5))
        k = int(rng.integers(n + 1, 14))
        V = rng.integers(-6, 7, size=(k, n)) / 6.0
        mode = rng.integers(3)
        if mode == 0:                               # mostly corners: large volume
            V = np.sign(V + 1e-3 + rng.normal(size=V.shape) * 1e-2)
            V *= np.where(rng.random(V.shape) < 0.25, rng.integers(0, 7, size=V.shape) / 6.0, 1.0)
        elif mode == 1:
            V = np.sign(V + 0.01)
        for i in range(n):                          # unit vectors: max |y_i| = 1
            V[rng.integers(k), i] = 1.0
        W = np.vstack([V, -V])
        if np.linalg.matrix_rank(V) < n:
            continue
        vol = ConvexHull(W).volume / 2 ** n
        pats = {}

        def corner(A, sig, beta, margin):
            """margin=False: beta*sig in P_A K; margin=True: some y in K with sig_i y_i >= beta on A."""
            M = (W[:, A] * np.array(sig)).T
            if margin:
                r = linprog(np.zeros(len(W)), A_ub=-M, b_ub=-beta * np.ones(len(A)) + 1e-9, A_eq=np.ones((1, len(W))), b_eq=[1.0], method="highs")
            else:
                r = linprog(np.zeros(len(W)), A_eq=np.vstack([M, np.ones(len(W))]), b_eq=np.concatenate([beta * np.ones(len(A)), [1.0]]), method="highs")
            return r.status == 0

        def good(A, beta):
            key = (A, beta)
            if key not in pats:
                pats[key] = all(corner(list(A), s, beta, False) for s in itertools.product((1, -1), repeat=len(A)))
            return pats[key]

        def minparts(beta):
            f = {0: 0}
            for mask in range(1, 1 << n):
                low, best, sub = mask & -mask, n + 1, mask
                while sub:
                    if sub & low and good(tuple(i for i in range(n) if sub >> i & 1), beta):
                        best = min(best, 1 + f[mask ^ sub])
                    sub = (sub - 1) & mask
                f[mask] = best
            return f[(1 << n) - 1]
        full = list(range(n))
        q = np.mean([corner(full, s, 0.5, False) for s in itertools.product((1, -1), repeat=n)])
        out["n11"] += 1
        out["minq"] = min(out["minq"], q - (2 * vol - 1))
        bound = 4 * math.floor(math.log(1 / vol) / math.log(4 / 3) + 1e-12) + 2
        out["bad11"] += minparts(0.5) > bound or q < 2 * vol - 1 - 1e-9
        out["dense"] += vol > 0.75
        for beta in (0.5, 1.0):
            d = np.mean([corner(full, s, beta, True) for s in itertools.product((1, -1), repeat=n)])
            if d == 0:
                continue
            out["n12"] += 1
            out["dense12"] += d > 0.5
            out["bad12"] += minparts(beta) > 4 * math.floor(math.log2(1 / d) + 1e-12) + 2
    return out


# ---------------------------------------------------------------- [5] Prop 13, main inequality, exact
def prop13_job(seed):
    rng = random.Random(seed)
    checked, bad, tight = 0, 0, None
    for _ in range(60):
        n = rng.randint(2, 6)
        cube = list(itertools.product((-1, 1), repeat=n))
        ind = {e: k for k, e in enumerate(cube)}
        amp = rng.choice((0, 1, 5, 20, 60))
        T = np.zeros((len(cube), n), dtype=np.int64)
        for e in cube:
            if e[0] == 1:
                k, kk = ind[e], ind[tuple(-v for v in e)]
                for i in range(n):
                    T[k, i] = 100 * e[i] + rng.randint(-amp, amp)
                    T[kk, i] = -T[k, i]
        E = np.array(cube)
        num = len(cube)
        g = [int((E[:, i] * T[:, i]).sum()) for i in range(n)]             # 2^n * E[eps_i T_i]
        flip = [[ind[tuple(-v if j == b else v for b, v in enumerate(e))] for e in cube] for j in range(n)]
        l = [[int(np.abs(T[:, i] - T[flip[j], i]).max()) for j in range(n)] for i in range(n)]
        for A in range(1, 1 << n):
            idx = [i for i in range(n) if A >> i & 1]
            cost = {i: sum(l[i][j] for j in idx if j != i) for i in idx}
            for sig in itertools.product((-1, 1), repeat=len(idx)):
                sel = np.all(E[:, idx] == np.array(sig), axis=1)
                y = T[sel].sum(0)
                for i, s in zip(idx, sig):          # sigma_i E_nu T_i >= E[eps_i T_i] - sum_{j in A, j != i} l_ij
                    lhs = F(int(s * y[i]), int(sel.sum()))
                    rhs = F(g[i], num) - cost[i]
                    checked += 1
                    bad += lhs < rhs
                    tight = lhs - rhs if tight is None else min(tight, lhs - rhs)
    return checked, bad, tight


def main():
    print("[1] Theorem 1 with n much larger than the number of classes (exact certificates)")
    for n, f, seed in ((321, lambda k, n: 1, 1), (401, lambda k, n: n // k, 2), (401, lambda k, n: 1 + n * n // k ** 2, 3),
                       (1001, lambda k, n: n // k, 4)):
        print(big_theorem1(n, f, seed))
    print("[2] Proposition 6")
    print("\n".join(prop6()))
    print("[3] Proposition 9(a),(b): all symmetric sign sets")
    for n in (2, 3, 4, 5):
        print(prop9(n))
    with ProcessPoolExecutor(8) as ex:
        r = list(ex.map(poly_job, range(64)))
        s = lambda k: sum(x[k] for x in r)
        print(f"[4] Props 11, 12 (LP, floating point): {s('n11')} random symmetric polytopes in dimension 3-4 ({s('dense')} with "
              f"vol > 3/4 of the cube): violations of Prop 11 or of q >= 2d-1: {s('bad11')}, min of q-(2d-1) = {min(x['minq'] for x in r):.4f}; "
              f"Prop 12: {s('n12')} instances ({s('dense12')} with d > 1/2), violations {s('bad12')}")
        p = list(ex.map(prop13_job, range(100, 116)))
        print(f"[5] Prop 13, sigma_i E_nu T_i >= E[eps_i T_i] - sum_(j in A, j != i) l_ij, exact: {sum(x[0] for x in p)} instances, "
              f"violations {sum(x[1] for x in p)}, smallest slack {min(x[2] for x in p)}")


if __name__ == "__main__":
    main()
