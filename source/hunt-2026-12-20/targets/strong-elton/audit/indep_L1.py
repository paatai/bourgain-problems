"""Auditor's independent checks for Theorem 1, Lemmas A-C, Propositions 3 and 4 of CONSTRUCTOR.md.

Written without using the constructor's scripts. Vectors are integer columns X[:, i] of an m x n matrix, normalised
by their l_1 norm N_i, i.e. unit vectors of l_1^m. LPs (HiGHS, floating point) are used only to FIND candidates; every
inequality that is reported as "exact" is then verified in rational arithmetic (fractions.Fraction):
  gamma_hi  = E||sum l_i eps_i x_i||_1 / |l|_1 for an explicit rational l >= 0   (so RS constant gamma* <= gamma_hi)
  alpha_lo  = min_i int rho_i |x_i| for an explicit rational rho >= 0, sum_i rho_i <= 1   (so alpha* >= alpha_lo)
Lemma A + Lemma B say alpha* >= gamma*^2; the script certifies the stronger alpha_lo >= gamma_hi^2.
"""
import itertools
import math
import random
import sys
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix


# ---------------------------------------------------------------- basic exact quantities
def signs(n):
    return [(1,) + s for s in itertools.product((1, -1), repeat=n - 1)]


def exact_rad(X, N, l):
    """E || sum l_i eps_i x_i ||_1 exactly, l rational."""
    n = len(N)
    den = 1
    for i in range(n):
        q = F(l[i]) / N[i]
        den = den * q.denominator // math.gcd(den, q.denominator)
    c = [int(F(l[i]) / N[i] * den) for i in range(n)]
    tot = 0
    for row in X:
        v = [c[i] * row[i] for i in range(n)]
        for s in signs(n):
            tot += abs(sum(a * b for a, b in zip(s, v)))
    return F(tot, den * 2 ** (n - 1))


def rs_constant(X, N):
    """(float LP optimum, exact upper bound gamma_hi, the rational l attaining it)."""
    m, n = len(X), len(N)
    S = signs(n)
    A = np.array([[X[t][i] / N[i] for i in range(n)] for t in range(m)])
    nu = m * len(S)
    M = lil_matrix((2 * nu, n + nu))
    k = 0
    for s in S:
        for t in range(m):
            r = np.array(s) * A[t]
            for i in range(n):
                if r[i]:
                    M[2 * k, i] = r[i]
                    M[2 * k + 1, i] = -r[i]
            M[2 * k, n + k] = -1.0
            M[2 * k + 1, n + k] = -1.0
            k += 1
    c = np.concatenate([np.zeros(n), np.ones(nu) / len(S)])
    Aeq = lil_matrix((1, n + nu))
    for i in range(n):
        Aeq[0, i] = 1.0
    res = linprog(c, A_ub=M.tocsr(), b_ub=np.zeros(2 * nu), A_eq=Aeq.tocsr(), b_eq=[1.0], bounds=[(0, None)] * (n + nu),
                  method="highs")
    best, arg = None, None
    cands = [[F(1)] * n]
    for D in (12, 120, 10 ** 4, 10 ** 7):
        cands.append([max(F(0), F(float(v)).limit_denominator(D)) for v in res.x[:n]])
    for l in cands:
        s = sum(l)
        if s == 0:
            continue
        g = exact_rad(X, N, l) / s
        if best is None or g < best:
            best, arg = g, l
    return res.fun, best, arg


def assignment(X, N):
    """(float LP optimum, exact lower bound alpha_lo, rational rho[t][i])."""
    m, n = len(X), len(N)
    A = np.array([[abs(X[t][i]) / N[i] for i in range(n)] for t in range(m)])
    nv = m * n + 1
    M = np.zeros((m + n, nv))
    for t in range(m):
        M[t, t * n:(t + 1) * n] = 1.0
    for i in range(n):
        for t in range(m):
            M[m + i, t * n + i] = -A[t, i]
        M[m + i, -1] = 1.0
    c = np.zeros(nv)
    c[-1] = -1.0
    res = linprog(c, A_ub=M, b_ub=np.concatenate([np.ones(m), np.zeros(n)]), bounds=[(0, None)] * nv, method="highs")
    best, arg = None, None
    for D in (12, 120, 10 ** 4, 10 ** 7):
        rho = []
        for t in range(m):
            r = [max(F(0), F(float(res.x[t * n + i])).limit_denominator(D)) for i in range(n)]
            s = sum(r)
            rho.append([v / s for v in r] if s > 1 else r)
        a = min(sum(rho[t][i] * abs(X[t][i]) for t in range(m)) / N[i] for i in range(n))
        if best is None or a > best:
            best, arg = a, rho
    return res.x[-1], best, arg


def random_matrix(rng, m, n, dens, top):
    while True:
        X = [[rng.randint(1, top) * rng.choice((1, -1)) if rng.random() < dens else 0 for _ in range(n)]
             for _ in range(m)]
        N = [sum(abs(X[t][i]) for t in range(m)) for i in range(n)]
        if all(N):
            return X, N


# ---------------------------------------------------------------- test 1: Lemmas A + B, exact certificates
def t1_job(seed):
    rng = random.Random(seed)
    worst, bad, cnt = F(0), 0, 0
    keybad, keycnt = 0, 0
    for _ in range(60):
        n, m = rng.randint(2, 6), rng.randint(2, 6)
        X, N = random_matrix(rng, m, n, rng.choice((0.35, 0.6, 1.0)), rng.choice((1, 3, 9)))
        _, g, _ = rs_constant(X, N)
        _, a, rho = assignment(X, N)
        cnt += 1
        if a < g * g:
            bad += 1
            print("NOT CERTIFIED", X, float(g * g), float(a), flush=True)
        worst = max(worst, g * g / a)
        # key estimate of Section 5 on random subsets A and random rational l, exactly
        d = [sum(rho[t][i] * abs(X[t][i]) for t in range(m)) / N[i] for i in range(n)]
        for _ in range(5):
            A = [i for i in range(n) if rng.random() < 0.7] or [0]
            l = {i: F(rng.randint(-5, 5)) for i in A}
            lhs = sum(abs(sum(l[i] * X[t][i] / N[i] for i in A)) for t in range(m))
            rhs = sum(abs(l[i]) * (d[i] - sum(sum(rho[t][j] * abs(X[t][i]) for t in range(m)) / N[i]
                                                for j in A if j != i)) for i in A)
            keycnt += 1
            keybad += lhs < rhs
    return cnt, bad, worst, keycnt, keybad


def climb_job(seed):
    """Hill climbing: try to push gamma_hi^2 / alpha_lo above 1 for systems that do not contain a private vector."""
    rng = random.Random(seed)
    n, m = rng.choice(((3, 3), (3, 4), (4, 4), (4, 5), (5, 5)))
    X, N = random_matrix(rng, m, n, 1.0, 6)

    def score(X, N):
        return rs_constant(X, N)[1] ** 2 / assignment(X, N)[1]
    s = score(X, N)
    for _ in range(150):
        t, i = rng.randrange(m), rng.randrange(n)
        Y = [r[:] for r in X]
        Y[t][i] += rng.choice((-3, -1, 1, 3))
        M = [sum(abs(Y[a][b]) for a in range(m)) for b in range(n)]
        if not all(M) or max(abs(v) for r in Y for v in r) > 12:
            continue
        v = score(Y, M)
        if v >= s:
            X, N, s = Y, M, v
    return s, X


# ---------------------------------------------------------------- test 2: explicit examples
def graph_system(N, edges):
    X = [[0] * len(edges) for _ in range(N)]
    for k, (u, v) in enumerate(edges):
        X[u][k], X[v][k] = 1, -1
    return X, [2] * len(edges)


def lower_const(X, N, A):
    """min ||sum_A l_i x_i||_1 over |l|_1 = 1 (float, one LP per sign orthant)."""
    m, a = len(X), len(A)
    B = np.array([[X[t][i] / N[i] for i in A] for t in range(m)])
    best = 1.0
    for s in signs(a):
        BB = B * np.array(s)
        M = np.block([[BB, -np.eye(m)], [-BB, -np.eye(m)]])
        c = np.concatenate([np.zeros(a), np.ones(m)])
        Aeq = np.concatenate([np.ones(a), np.zeros(m)])[None, :]
        res = linprog(c, A_ub=M, b_ub=np.zeros(2 * m), A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)] * (a + m), method="highs")
        best = min(best, res.fun)
    return best


def min_good_parts(X, N, beta):
    n = len(N)
    good = {}
    for r in range(1, n + 1):
        for A in itertools.combinations(range(n), r):
            mask = sum(1 << i for i in A)
            if all(good.get(mask ^ (1 << i), True) for i in A):
                good[mask] = lower_const(X, N, A) >= beta - 1e-9
            else:
                good[mask] = False
    f = {0: 0}
    for mask in range(1, 1 << n):
        low, best, sub = mask & -mask, n, mask
        while sub:
            if sub & low and good[sub]:
                best = min(best, 1 + f[mask ^ sub])
            sub = (sub - 1) & mask
        f[mask] = best
    return f[(1 << n) - 1]


def examples():
    out = []
    K = lambda N: graph_system(N, list(itertools.combinations(range(N), 2)))
    C = lambda r: graph_system(r, [(i, (i + 1) % r) for i in range(r)])
    fano = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
    fx = [[int(p in L) for L in fano] for p in range(7)]
    sun = [[1] * 5] + [[int(i == j) for i in range(5)] for j in range(5)]
    sys_ = [("K_3 = C_3", *K(3)), ("K_4", *K(4)), ("C_5", *C(5)), ("4 copies of one vector", [[1] * 4], [1] * 4),
            ("sunflower (e_0+e_i)/2, i<=5", sun, [2] * 5), ("Fano lines, 1_L/3", fx, [3] * 7)]
    for name, X, N in sys_:
        gf, g, _ = rs_constant(X, N)
        af, a, _ = assignment(X, N)
        ok = a >= g * g
        parts = min_good_parts(X, N, float(g * g / 4))
        out.append(f"  {name:28s} n={len(N):2d}  gamma={str(g):8s} (LP {gf:.6f})  alpha={str(a):6s} (LP {af:.6f})  "
                   f"alpha>=gamma^2: {ok}  min #classes that are gamma^2/4-good: {parts}  bound ceil(8/gamma^2)="
                   f"{math.ceil(8 / (g * g))}")
    return out


# ---------------------------------------------------------------- test 3: Lemma C with exact Perron vector
def perron(W):
    n = len(W)
    # solve u (W - I) = 0, sum u = 1, exactly
    M = [[W[i][j] - (1 if i == j else 0) for i in range(n)] + [F(0)] for j in range(n - 1)] + [[F(1)] * n + [F(1)]]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        M[c] = [v / M[c][c] for v in M[c]]
        for r in range(n):
            if r != c and M[r][c]:
                M[r] = [a - M[r][c] * b for a, b in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]


def t3_job(seed):
    rng = random.Random(seed)
    worst = F(0)
    for _ in range(40):
        n, t = rng.randint(3, 14), rng.randint(2, 6)
        W = []
        for i in range(n):
            r = [0 if j == i else (rng.randint(1, 3) if rng.random() < 0.8 else rng.randint(1, 60)) for j in range(n)]
            s = sum(r)
            W.append([F(v, s) for v in r])
        u = perron(W)
        assert all(v > 0 for v in u) and all(sum(u[i] * W[i][j] for i in range(n)) == u[j] for j in range(n))
        S = [[u[i] * W[i][j] + u[j] * W[j][i] for j in range(n)] for i in range(n)]
        c = [rng.randrange(t) for _ in range(n)]
        moved = True
        while moved:
            moved = False
            for i in range(n):
                cost = [sum(S[i][j] for j in range(n) if j != i and c[j] == s) for s in range(t)]
                s = min(range(t), key=lambda a: cost[a])
                if cost[s] < cost[c[i]]:
                    c[i], moved = s, True
        load = max(sum(W[i][j] for j in range(n) if j != i and c[j] == c[i]) for i in range(n))
        assert load <= F(2, t)
        worst = max(worst, load * t / 2)
    return worst


# ---------------------------------------------------------------- test 4: Prop 3 and a simpler example
def abs_moment(d):
    return F(sum(math.comb(d, k) * abs(d - 2 * k) for k in range(d + 1)), 2 ** d)


def prop3():
    out, ok = [], True
    for d in range(1, 400):
        g = abs_moment(d) / d                      # exact RS constant of the K_{d+1} system (edge-transitive)
        ok &= 3 * d * g * g >= 1                    # g >= 1/sqrt(3d)
        ok &= g * g * 2 * d >= 1                    # d copies of one unit vector: g >= 1/sqrt(2d) (Szarek constant)
        if d in (1, 2, 3, 4, 5, 9, 25, 99, 399):
            out.append(f"  d={d:3d}: gamma={float(g):.6f}, 1/sqrt(3d)={1 / math.sqrt(3 * d):.6f}; K_(d+1) needs "
                       f"{math.ceil((d + 1) / 2):3d} parts, parts*gamma^2={float(F(math.ceil(F(d + 1, 2))) * g * g):.4f}; "
                       f"d copies of one vector need {d:3d} parts, parts*gamma^2={float(d * g * g):.4f}")
    return ok, out


def prop3_lp():
    """K_4, K_5: LP value of the RS constant equals E|S_d|/d."""
    out = []
    for N in (3, 4, 5):
        X, M = graph_system(N, list(itertools.combinations(range(N), 2)))
        gf, g, _ = rs_constant(X, M)
        out.append(f"  K_{N}: LP {gf:.9f}, exact upper bound {g}, E|S_{N - 1}|/{N - 1} = {abs_moment(N - 1) / (N - 1)}")
    return out


# ---------------------------------------------------------------- test 5: Prop 4
def prop4(rng):
    bad = 0
    for _ in range(4000):
        n = rng.randint(1, 11)
        c = np.array([rng.randint(-20, 20) for _ in range(n)], dtype=np.int64)
        S = np.array([0], dtype=np.int64)
        for v in c:
            S = np.concatenate([S + v, S - v])
        p, q = int(c[c > 0].sum()), int(-c[c < 0].sum())
        bad += int(np.abs(S).sum()) > max(p, q) * 2 ** n
    worst = -1.0
    for _ in range(4000):                           # complex coefficients: 2 E|sum eps c| <= |sum c| + sum |c|
        n = rng.randint(2, 11)
        c = np.array([complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n)])
        if rng.random() < 0.5:
            c -= c.mean()
        S = np.array([0j])
        for v in c:
            S = np.concatenate([S + v, S - v])
        worst = max(worst, 2 * np.abs(S).mean() - abs(c.sum()) - np.abs(c).sum())
    return bad, worst


def main():
    with ProcessPoolExecutor(8) as ex:
        r = list(ex.map(t1_job, range(1000, 1048)))
        print(f"[1] Lemmas A+B: {sum(x[0] for x in r)} random integer systems, exact certificate alpha_lo >= gamma_hi^2 "
              f"missing in {sum(x[1] for x in r)}; max gamma_hi^2/alpha_lo = {float(max(x[2] for x in r)):.6f}")
        print(f"    key estimate of Section 5, exact: {sum(x[3] for x in r)} instances, violations {sum(x[4] for x in r)}")
        c = list(ex.map(climb_job, range(40)))
        s, X = max(c, key=lambda z: z[0])
        print(f"    hill climbing (40 runs): largest gamma_hi^2/alpha_lo = {float(s):.6f} at X = {X}")
        print("[2] explicit examples")
        for line in examples():
            print(line)
        w = list(ex.map(t3_job, range(2000, 2032)))
        print(f"[3] Lemma C: {32 * 40} random stochastic matrices, exact Perron vector and exact local search: own-class "
              f"out-weight <= 2/t always; max (load)/(2/t) = {float(max(w)):.4f}")
    ok, out = prop3()
    print(f"[4] Prop 3: gamma(K_(d+1)) = E|S_d|/d >= 1/sqrt(3d) and >= 1/sqrt(2d) exactly for d < 400: {ok}")
    print("\n".join(out))
    print("\n".join(prop3_lp()))
    bad, worst = prop4(random.Random(5))
    print(f"[5] Prop 4: E|sum eps c| <= max(p,q), 4000 random integer vectors, exact: violations {bad}; complex version "
          f"2E|sum eps c| <= |sum c| + sum|c|: largest (lhs - rhs) = {worst:.2e}")


if __name__ == "__main__":
    sys.exit(main())
