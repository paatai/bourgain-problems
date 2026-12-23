# Tests for remark R5 of AUDIT2.md (AI-generated, evidence only except where "exact" is printed).
#  (a) exact: Pi_c(t) = prod over ordered m-tuples I of different indices of (k.E_I(t) - c), H_t = H_0 + t P_y,
#      is a polynomial in t of degree <= m (n-1)(n-2)...(n-m+1)
#  (b) Monte Carlo: E sum_I |sum_j k_j psi_{i_j}(y)^2| 1{|k.E_I - c_0| <= eta} <= 2 eta rho m (n-1)!/(n-m)!
#  (c) Monte Carlo: nested intervals, E X1 (X2-1)(X3-2) <= prod (rho |A_j| n)
#  (d) Monte Carlo: P( prod_{j>=2} |E_1-E_j| <= p for some m-tuple ), slope in p
#  (e) constants of Lemma 3: size of kap_3 / (kap_1 pi_0) as a function of m
#  (f) potentials with a reflection symmetry: gap and largest minor for a pair in two equal wells
import itertools, math
import numpy as np
from mpmath import mp, mpf, matrix, eigsy, nint, fprod

rng = np.random.default_rng(20261222)


def part_a():
    print("(a) degree of Pi_c in t; exact integers (integer matrices, 80 digits, then rounded)")
    mp.dps = 80
    cases = [(3, 2, (1, -1), 1), (4, 2, (1, -1), 0), (4, 2, (2, 3), 5), (5, 2, (1, -1), 2), (4, 3, (1, 1, -2), 1), (4, 3, (1, 1, 1), 0)]
    for n, m, k, c in cases:
        H0 = rng.integers(-3, 4, size=(n, n))
        H0 = H0 + H0.T
        bound = m * math.prod(range(n - m + 1, n))
        vals, err = [], mpf(0)
        for t in range(-(bound + 3) // 2, (bound + 3) // 2 + 3):
            A = matrix(n, n)
            for i in range(n):
                for j in range(n):
                    A[i, j] = mpf(int(H0[i, j]) + (t if i == j == 0 else 0))
            E = eigsy(A, eigvals_only=True)
            p = fprod([sum(kj * E[i] for kj, i in zip(k, I)) - c for I in itertools.permutations(range(n), m)])
            err = max(err, abs(p - nint(p)))
            vals.append(int(nint(p)))
        order, diff = 0, vals[:]
        while any(diff):
            diff = [b - a for a, b in zip(diff, diff[1:])]
            order += 1
            if not diff:
                break
        print(f"  n={n} m={m} k={k} c={c}: points {len(vals)}, degree {order-1 if diff else 'not determined'}, bound {bound}, distance to integers {float(err):.1e}")


def box(kind):
    if kind[0] == "path":
        n = kind[1]
        A = np.zeros((n, n))
        for i in range(n - 1):
            A[i, i + 1] = A[i + 1, i] = 1
        return A
    a, b = kind[1:]
    n = a * b
    A = np.zeros((n, n))
    for i in range(a):
        for j in range(b):
            if i + 1 < a:
                A[i * b + j, (i + 1) * b + j] = A[(i + 1) * b + j, i * b + j] = 1
            if j + 1 < b:
                A[i * b + j, i * b + j + 1] = A[i * b + j + 1, i * b + j] = 1
    return A


def part_b():
    print("(b) left side / right side of the one-parameter estimate (uniform law on [-1,1], rho = 1/2)")
    for kind, eps, y, k, c0, eta in [(("path", 5), .5, 2, (1, -1), 0.7, .02), (("path", 6), .5, 0, (1, -1), 1.0, .02),
                                     (("path", 6), .5, 2, (1, 1, -2), 0.3, .02), (("path", 6), .5, 2, (1, 1, -1, -1), 0.0, .02),
                                     (("rect", 2, 3), .5, 1, (1, -1), 1.0, .02), (("rect", 2, 3), .3, 1, (1, 1, -1, -1), 0.1, .02), (("path", 2), .5, 0, (1, -1), 1.0, .02)]:
        A = eps * box(kind)
        n, m = len(A), len(k)
        T = np.array(list(itertools.permutations(range(n), m)))
        S = 40000
        E, U = np.linalg.eigh(A[None] + np.einsum('si,ij->sij', rng.uniform(-1, 1, (S, n)), np.eye(n)))
        w = U[:, y, :] ** 2
        f = sum(kj * E[:, T[:, j]] for j, kj in enumerate(k))
        g = sum(kj * w[:, T[:, j]] for j, kj in enumerate(k))
        s = (np.abs(g) * (np.abs(f - c0) <= eta)).sum(1)
        rhs = 2 * eta * .5 * m * math.prod(range(n - m + 1, n))
        print(f"  {kind} eps={eps} y={y} k={k} c0={c0}: {s.mean()/rhs:.4f} +- {s.std()/S**.5/rhs:.4f}")


def part_c():
    print("(c) nested intervals: left side / right side")
    for kind, eps, lens in [(("path", 8), .5, (.1, .2, .4)), (("path", 8), .2, (.2, .2, .2)), (("rect", 3, 3), .3, (.05, .3, .6)), (("path", 3), .5, (.1, .2, .4))]:
        A = eps * box(kind)
        n, S, best = len(A), 60000, (0, 0)
        E = np.linalg.eigvalsh(A[None] + np.einsum('si,ij->sij', rng.uniform(-1, 1, (S, n)), np.eye(n)))
        for c in np.linspace(-1.2, 1.2, 13):
            X = [(np.abs(E - c) <= l / 2).sum(1) for l in lens]
            v = np.where(X[0] >= 1, X[0] * (X[1] - 1) * (X[2] - 2), 0)
            assert v.min() >= 0
            best = max(best, (v.mean() / math.prod(.5 * l * n for l in lens), c))
        print(f"  {kind} eps={eps} lengths={lens}: largest quotient {best[0]:.3f} (centre {best[1]:.1f})")


def part_d():
    print("(d) P(min over m-tuples of prod_{j>=2}|E_1-E_j| <= p), path with 12 sites, eps = 0.5, 200000 samples")
    A, n, S = .5 * box(("path", 12)), 12, 200000
    E = np.linalg.eigvalsh(A[None] + np.einsum('si,ij->sij', rng.uniform(-1, 1, (S, n)), np.eye(n)))
    G = np.sort(np.abs(E[:, :, None] - E[:, None, :]), axis=2)[:, :, 1:]
    for m in (2, 3, 4, 5):
        q = np.prod(G[:, :, :m - 1], axis=2).min(1)
        ps = np.quantile(q, [.0003, .003, .03])
        pr = [np.mean(q <= p) for p in ps]
        print(f"  m={m}: p = " + ", ".join(f"{p:.2e}" for p in ps) + "; slopes " + ", ".join(f"{math.log(pr[i+1]/pr[i])/math.log(ps[i+1]/ps[i]):.2f}" for i in range(2)))


def part_e():
    print("(e) Lemma 3, d = 1: p = sum t_i g_i, g_i = A_l^2 or A_l B_l; largest sum|t_i| in 300 random cases")
    # sum_j w_j g_i(e_j), w_1 = 1: the smallest possible maximum over i is >= prod|e_1-e_j| / sum_i |t_i|, p = sum t_i g_i
    for m in (2, 3, 4, 6, 8, 10, 12, 16, 20):
        r0, worst = math.ceil((m + 1) / 2), 0
        for _ in range(300):
            v, e = rng.uniform(-2, 2, 2 * r0 + 3), rng.uniform(-3, 3, m)
            P = np.polynomial.polynomial
            def chain(start):
                a, b, out = np.array([0.]), np.array([1.]), {start: np.array([1.])}
                for i in range(start, r0 + 1):
                    a, b = b, P.polysub(P.polymul(np.array([-v[i], 1.]), b), a)
                    out[i + 1] = b
                return out
            Y1, Y2 = chain(1), chain(2)
            gs = [P.polymul(Y1[1], Y1[1])]
            for l in range(2, r0 + 1):
                gs += [P.polymul(Y1[l], Y2[l]), P.polymul(Y1[l], Y1[l])]
            p = np.array([1.])
            for x in e[1:]:
                p = P.polymul(p, np.array([-x, 1.]))
            tot, rem = 0., p.copy()
            for i in range(m - 1, -1, -1):
                t = rem[i] if i < len(rem) else 0.
                tot += abs(t)
                rem = P.polysub(rem, t * gs[i])
                rem = np.pad(rem, (0, max(0, m - len(rem))))
            worst = max(worst, tot)
        print(f"  m={m:2d}: log(max sum|t_i|) = {math.log(worst):6.2f}, divided by m: {math.log(worst)/m:.2f}, by m^2: {math.log(worst)/m**2:.3f}")


def part_f():
    print("(f) path with 24 sites, V symmetric about the middle, two equal wells at distance R; even and odd sector diagonalized separately")
    h, A = 12, .5 * box(("path", 12))
    for R in (3, 5, 7, 9, 11, 13, 15):
        rows = []
        for _ in range(200):
            v = rng.uniform(-1, 1, h)
            v[h - 1 - (R - 1) // 2] = -2.5
            B = np.zeros((h, h)); B[-1, -1] = .5
            (Ee, Ue), (Eo, Uo) = np.linalg.eigh(A + np.diag(v) + B), np.linalg.eigh(A + np.diag(v) - B)
            a, b = Ue[:, 0] ** 2 / 2, Uo[:, 0] ** 2 / 2
            rows.append((abs(Ee[0] - Eo[0]), np.abs(np.outer(a, b) - np.outer(b, a)).max()))
        g, d = np.median(np.array(rows), axis=0)
        print(f"  R={R:2d}: median gap {g:.2e}, median minor {d:.2e}, log(minor)/log(gap) = {math.log(d)/math.log(g):.2f}")


part_a(); part_b(); part_c(); part_d(); part_e(); part_f()
