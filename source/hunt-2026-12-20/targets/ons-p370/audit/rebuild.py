#!/usr/bin/env python3
"""Independent rebuild of the construction in
L. Eriksson, "A uniformly bounded subgaussian orthonormal system with no finite Sidon cover
(Bourgain-Lewko Problem 10.4)", AIRR working paper ARR-2026-2BW50K12FP9PRBJT v1 (15 Dec 2026;
AI-developed, unrefereed), Sections 2-5.

Written from the text of the paper only (refs/paper_v1.txt), not from the author's exact.py.
Integer and Fraction arithmetic throughout.  The only transcendental step (psi_2 test) uses
mpmath interval arithmetic, so every printed inequality is a rigorous enclosure.

Paper notation, (4)-(6): integers s, r >= 1, h >= 0, B >= 1, D = r*h, B^2 >= s*D, p = s/(s+1) = A^-2.
Vertices: words over {1..r} of length 0..D.  A history at a word w of depth d is the seed
z in {0..s} together with the signs at the d strict ancestors, root first.  It is stored as the
integer  row = z*2^d + sum_u bit_u 2^(d-1-u),  bit_u = 0 for sign +1 and 1 for sign -1, so that
increasing row is exactly the paper's order "seed first, signs read from the root, +1 before -1".
H_w = the first s*2^d safe histories (||S(w)||_2^2 < B^2);  X_w = 1_{H_w} eps_w;
S(wj) = S(w) + X_w e_j;  phi_w = A X_w.
"""
import random
import sys
import time
from fractions import Fraction as Fr
from itertools import product
from math import gcd, isqrt

import mpmath
from mpmath import iv

iv.dps = 40


def ceil_sqrt(n):
    return 0 if n <= 0 else isqrt(n - 1) + 1


class Tree:
    """One finite tree of the construction, built breadth by breadth from the definition."""

    def __init__(self, s, r, h, B, rule="first"):
        assert s >= 1 and r >= 1 and h >= 0 and B >= 1
        self.s, self.r, self.h, self.B, self.D = s, r, h, B, r * h
        self.p = Fr(s, s + 1)
        self.rule = rule
        self.H = {}            # word -> tuple of 0/1 over rows: membership in H_w
        self.levels = []       # levels[d] = list of words of depth d, lexicographic
        self.log = {"vertices": 0, "terminal": 0, "unsafe_rows": 0, "max_sup_S": 0,
                    "feasible": True}
        self._build()

    def _build(self):
        s, r, B = self.s, self.r, self.B
        state = {(): [(0,) * r] * (s + 1)}         # word -> list over rows of S(w)
        for d in range(self.D + 2):
            words = sorted(state)
            nrows = (s + 1) << d
            for w in words:
                rows = state[w]
                assert len(rows) == nrows
                # Lemma 2 at every word, terminal states included
                energy = sum(sum(x * x for x in st) for st in rows)
                assert Fr(energy, nrows) == self.p * d, ("energy identity fails", w)
                sup = max(max(abs(x) for x in st) for st in rows)
                assert sup <= B, ("sup bound fails", w)
                self.log["max_sup_S"] = max(self.log["max_sup_S"], sup)
            if d == self.D + 1:
                self.log["terminal"] += len(words)
                break
            self.levels.append(words)
            new_state = {}
            for w in words:
                rows = state[w]
                safe = [i for i, st in enumerate(rows) if sum(x * x for x in st) < B * B]
                self.log["unsafe_rows"] += nrows - len(safe)
                need = s << d
                if len(safe) < need:
                    self.log["feasible"] = False
                    raise ValueError(f"(5) infeasible at word {w}: {len(safe)} safe < {need}")
                if self.rule == "first":
                    chosen = safe[:need]
                elif self.rule == "last":
                    chosen = safe[-need:]
                else:  # any other admissible choice: a seeded random subset of the safe rows
                    rnd = random.Random(hash((self.rule, w)) & 0xFFFFFFFF)
                    chosen = rnd.sample(safe, need)
                mask = [0] * nrows
                for i in chosen:
                    mask[i] = 1
                assert Fr(sum(mask), nrows) == self.p          # P(H_w) = p exactly
                assert all(sum(x * x for x in rows[i]) < B * B for i in chosen)  # H_w in safe set
                self.H[w] = tuple(mask)
                self.log["vertices"] += 1
                for j in range(1, r + 1):
                    child = []
                    for i, st in enumerate(rows):
                        for e in (1, -1):                      # child row 2i (+1), 2i+1 (-1)
                            x = mask[i] * e
                            child.append(st[:j - 1] + (st[j - 1] + x,) + st[j:])
                    new_state[w + (j,)] = child
            state = new_state

    @property
    def vertices(self):
        return [w for lev in self.levels for w in lev]

    # Forward evaluation from a full outcome, independent of the stored states.
    def X(self, w, z, eps):
        i = z
        for u in range(len(w)):
            i = 2 * i + (0 if eps[w[:u]] == 1 else 1)
        return eps[w] if self.H[w][i] else 0

    def S_from_X(self, w, z, eps):
        st = [0] * self.r
        for u in range(len(w)):
            st[w[u] - 1] += self.X(w[:u], z, eps)
        return st


def full_cube(T):
    """All (s+1)*2^|V| equally likely outcomes of one tree: yields (z, eps, X-vector)."""
    V = T.vertices
    for z in range(T.s + 1):
        for signs in product((1, -1), repeat=len(V)):
            eps = dict(zip(V, signs))
            yield z, eps, [T.X(w, z, eps) for w in V]


def check_full_cube(T, name):
    """Exact Gram matrix, means, values, eta-bijection, S recomputed from X; small trees only."""
    V = T.vertices
    n = len(V)
    N = (T.s + 1) << n
    gram = [[0] * n for _ in range(n)]
    mean = [0] * n
    images = {z: set() for z in range(T.s + 1)}
    for z, eps, x in full_cube(T):
        for a in range(n):
            mean[a] += x[a]
            if x[a]:
                for b in range(n):
                    gram[a][b] += x[a] * x[b]
        # S recomputed from X along each path: H_w must lie in the safe set
        for w, xw in zip(V, x):
            if xw:
                st = T.S_from_X(w, z, eps)
                assert sum(c * c for c in st) < T.B * T.B
            assert abs(xw) <= 1
        # eta_w = (2*1_H - 1) eps_w, X = (eps+eta)/2
        eta = tuple((1 if xw else -1) * eps[w] for w, xw in zip(V, x))
        assert all(2 * xw == eps[w] + et for w, xw, et in zip(V, x, eta))
        images[z].add(eta)
    for z in images:
        assert len(images[z]) == 1 << n          # eps -> eta is a bijection of {+-1}^V for each seed
    assert not any(mean)                          # E X_w = 0
    for a in range(n):
        for b in range(n):
            assert Fr(gram[a][b], N) * Fr(T.s + 1, T.s) == (1 if a == b else 0)   # E phi_a phi_b = delta
    # every prefix of the (depth, lex) order is closed under ancestors (martingale order)
    pos = {w: k for k, w in enumerate(V)}
    assert all(pos[w[:u]] < pos[w] for w in V for u in range(len(w)))
    print(f"  {name}: full cube of {N} outcomes, |V|={n}: Gram = identity (exact), means 0, "
          f"values in {{-A,0,A}}, eta bijective for each seed, H_w inside safe set")


def check_gram_pairwise(T, name, max_pairs=None, seed=1):
    """Exact E[X_v X_w] by enumerating only the variables the pair depends on."""
    V = T.vertices
    pairs = [(v, w) for a, v in enumerate(V) for w in V[a:]]
    if max_pairs is not None and len(pairs) > max_pairs:
        rnd = random.Random(seed)
        pairs = rnd.sample(pairs, max_pairs)
    for v, w in pairs:
        U = sorted({v[:u] for u in range(len(v) + 1)} | {w[:u] for u in range(len(w) + 1)},
                   key=lambda t: (len(t), t))
        tot = 0
        for z in range(T.s + 1):
            for signs in product((1, -1), repeat=len(U)):
                eps = dict(zip(U, signs))
                tot += T.X(v, z, eps) * T.X(w, z, eps)
        val = Fr(tot, (T.s + 1) << len(U)) * Fr(T.s + 1, T.s)
        assert val == (1 if v == w else 0), (v, w, val)
    print(f"  {name}: exact E[phi_v phi_w] = delta_vw on {len(pairs)} pairs (pairwise enumeration)")


def lemma3_select(colors, r, h):
    """Paper's rule: follow the coloring; stop when a color reaches h+1 readings.
    colors[u] is the color read at path vertex w_u.  Returns (i, list of path indices)."""
    count = [0] * (r + 1)
    picked = {i: [] for i in range(1, r + 1)}
    for u, c in enumerate(colors):
        count[c] += 1
        picked[c].append(u)
        if count[c] == h + 1:
            return c, picked[c]
    raise AssertionError("pigeonhole failed")


def check_lemma3_paths(T, name):
    """All r^(D+1) color sequences along the coloring-following path (every coloring of the tree
    induces one of them).  For each, sup over all seeds and signs of |sum_{v in L} X_v| <= B."""
    s, r, h, B, D = T.s, T.r, T.h, T.B, T.D
    worst = 0
    nseq = 0
    for colors in product(range(1, r + 1), repeat=D + 1):
        nseq += 1
        i, L = lemma3_select(colors, r, h)
        assert len(L) == h + 1 and all(colors[u] == i for u in L)
        path = [()]
        for c in colors[:-1]:
            path.append(path[-1] + (c,))
        assert all(len(path[u]) == u <= D for u in L)          # distinct depths, inside the tree
        t = L[-1] + 1
        masks = [T.H[path[u]] for u in range(t)]
        Lset = set(L)
        for z in range(s + 1):
            for signs in product((1, -1), repeat=t):
                row, tot, coord = z, 0, 0
                for u in range(t):
                    x = signs[u] if masks[u][row] else 0
                    if u in Lset:
                        tot += x
                    if colors[u] == i:
                        coord += x          # identity (7): S_i(w_t) collects color-i increments
                    row = 2 * row + (0 if signs[u] == 1 else 1)
                assert coord == tot
                worst = max(worst, abs(tot))
                assert abs(tot) <= B
    print(f"  {name}: Lemma 3 on all {nseq} color sequences (= all colorings along the path): "
          f"|L| = h+1 = {h + 1}, max |sum_L X| = {worst} <= B = {B}")
    return worst


def check_lemma3_literal(T, name):
    """Literally every coloring chi: V -> [r] of a tiny tree, sup over the full outcome cube."""
    V = T.vertices
    outcomes = list(full_cube(T))
    idx = {w: k for k, w in enumerate(V)}
    worst = 0
    count = 0
    for chi in product(range(1, T.r + 1), repeat=len(V)):
        count += 1
        colors, w = [], ()
        while True:
            c = chi[idx[w]]
            colors.append(c)
            cnt = colors.count(c)
            if cnt == T.h + 1:
                break
            w = w + (c,)
        path = [()]
        for c in colors[:-1]:
            path.append(path[-1] + (c,))
        L = [path[u] for u in range(len(colors)) if colors[u] == colors[-1]]
        assert len(L) == T.h + 1 and len(set(L)) == T.h + 1
        assert all(chi[idx[v]] == colors[-1] for v in L)
        m = max(abs(sum(x[idx[v]] for v in L)) for _, _, x in outcomes)
        worst = max(worst, m)
        assert m <= T.B
    print(f"  {name}: Lemma 3 on literally all {count} colorings of the tree: max |sum_L X| = {worst} <= B")


def psi2_expectation(xs, coeffs):
    """Rigorous interval for E exp(3|sum a X|^2 / (8 ||a||^2)) over equally likely outcomes xs.
    The exponent is invariant under scaling a, so the rational coefficients are scaled to integers."""
    den = 1
    for c in coeffs:
        for q in (c.real_part, c.imag_part):
            den = den * q.denominator // gcd(den, q.denominator)
    ra = [int(c.real_part * den) for c in coeffs]
    ia = [int(c.imag_part * den) for c in coeffs]
    nrm2 = sum(a * a + b * b for a, b in zip(ra, ia))
    mult = {}
    for x in xs:
        re = sum(a * xi for a, xi in zip(ra, x))
        im = sum(b * xi for b, xi in zip(ia, x))
        key = re * re + im * im
        mult[key] = mult.get(key, 0) + 1
    mult = {Fr(3 * k, 8 * nrm2): v for k, v in mult.items()}
    tot = iv.mpf(0)
    for q, k in mult.items():
        tot += k * iv.exp(iv.mpf(q.numerator) / iv.mpf(q.denominator))
    return tot / len(xs)


class Cx:
    def __init__(self, re, im=Fr(0)):
        self.real_part, self.imag_part = Fr(re), Fr(im)


def worst_real_direction(xs, n, restarts=30, iters=400, seed=0):
    """Heuristic (floating point) ascent for sup over unit a of E exp(3 (a.X)^2 / 8)."""
    import numpy as np
    M = np.array(xs, dtype=float)
    rng = np.random.default_rng(seed)
    best, best_a = 0.0, None
    for _ in range(restarts):
        a = rng.normal(size=n)
        a /= np.linalg.norm(a)
        lr = 0.5
        for _ in range(iters):
            y = M @ a
            w = np.exp(3 * y * y / 8)
            f = w.mean()
            g = (w * (3 * y / 4)) @ M / len(xs)
            g -= (g @ a) * a
            a2 = a + lr * g
            a2 /= np.linalg.norm(a2)
            y2 = M @ a2
            if np.exp(3 * y2 * y2 / 8).mean() >= f:
                a = a2
            else:
                lr /= 2
        f = np.exp(3 * (M @ a) ** 2 / 8).mean()
        if f > best:
            best, best_a = f, a.copy()
    return best, best_a


def check_psi2(xs, n, name, seed=0, n_random=40):
    rnd = random.Random(seed)
    worst_hi = mpmath.mpf(0)
    tests = 0
    families = []
    families.append(("all ones", [Cx(1)] * n))
    families.append(("single coordinate", [Cx(1)] + [Cx(0)] * (n - 1)))
    for _ in range(n_random):
        families.append(("random real", [Cx(Fr(rnd.randint(-50, 50), 7)) for _ in range(n)]))
    for _ in range(n_random):
        families.append(("random complex",
                         [Cx(Fr(rnd.randint(-50, 50), 7), Fr(rnd.randint(-50, 50), 7)) for _ in range(n)]))
    fbest, abest = worst_real_direction(xs, n, seed=seed)
    families.append(("ascent maximiser (rationalised)",
                     [Cx(Fr(round(float(c) * 10 ** 6), 10 ** 6)) for c in abest]))
    for label, a in families:
        if all(c.real_part == 0 and c.imag_part == 0 for c in a):
            continue
        val = psi2_expectation(xs, a)
        assert val.b <= 2, (label, val)
        tests += 1
        worst_hi = max(worst_hi, val.b)
    # actual psi_2 norm of the worst direction found, for comparison with sqrt(8/3)
    import numpy as np
    M = np.array(xs, dtype=float)
    y = M @ abest
    lo, hi = 0.5, 3.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if np.exp((y / mid) ** 2).mean() <= 2:
            hi = mid
        else:
            lo = mid
    print(f"  {name}: {tests} coefficient families, rigorous sup of E exp(3|sum aX|^2/(8|a|^2)) "
          f"<= {mpmath.nstr(worst_hi, 12)} <= 2;  ascent max {fbest:.6f};  "
          f"psi2 norm of worst unit direction ~ {hi:.4f} (claimed bound sqrt(8/3) = {(8 / 3) ** 0.5:.4f})")


def obstruction_numbers():
    print("Sidon-ratio bound A*max{1,ceil(sqrt(s r (m-1)))}/m from (3) (exact squares, printed as floats):")
    for s in (1, 2, 5):
        for r in (1, 2, 3, 5):
            row = []
            for m in (1, 2, 10, 100, 10 ** 4, 10 ** 6, 10 ** 8):
                Bm = max(1, ceil_sqrt(s * r * (m - 1)))
                sq = Fr(s + 1, s) * Fr(Bm * Bm, m * m)       # (A B_m / m)^2
                row.append(f"{float(sq) ** 0.5:.3g}")
            print(f"   s={s} r={r}: m=1,2,10,1e2,1e4,1e6,1e8 -> " + ", ".join(row))
    tests = 0
    for s in (1, 2, 3, 7, 10 ** 6):
        for r in range(1, 12):
            for k in (1, 2, 3, 50, 10 ** 9):
                t = 2 * k * s * r + 1
                h, B = t * t, s * r * t
                assert B >= 1 and B * B >= s * r * h                    # (4)
                assert Fr(k * k * (s + 1), s) * B * B < (h + 1) ** 2     # (k A B)^2 < (h+1)^2
                tests += 1
    print(f"   'avoid the limit' block t=2ksr+1, h=t^2, B=srt: (4) and kAB < h+1 verified exactly in {tests} cases")


def negative_controls():
    print("Negative controls (to show the checks are not vacuous):")
    # (a) violating B^2 >= sD can make (5) infeasible
    bad = []
    for (s, r, h, B) in ((1, 1, 9, 2), (1, 2, 4, 2), (2, 1, 6, 2), (1, 1, 20, 3)):
        try:
            Tree(s, r, h, B)
            bad.append(f"({s},{r},{h},{B}) feasible anyway")
        except ValueError as e:
            bad.append(f"({s},{r},{h},{B}) B^2<sD: {e}")
    for b in bad:
        print("   " + b)
    # (b) a monochromatic set NOT chosen by the path rule can have large sup: a whole level
    T = Tree(1, 3, 1, 2)
    lev = T.levels[1]
    best = 0
    for z in range(T.s + 1):
        for signs in product((1, -1), repeat=1 + len(lev)):
            eps = dict(zip([()] + lev, signs))
            best = max(best, abs(sum(T.X(w, z, eps) for w in lev)))
    print(f"   tree (1,3,1,2): the 3 depth-1 vertices (one color under a constant coloring) reach "
          f"|sum X| = {best}; the path rule picks a set with sum <= B instead")


def product_check(T1, T2, name):
    """Independent product of two trees: cross-tree Gram entries and psi_2 for mixed sums."""
    o1 = [x for _, _, x in full_cube(T1)]
    o2 = [x for _, _, x in full_cube(T2)]
    n1, n2 = len(o1[0]), len(o2[0])
    xs = [a + b for a in o1 for b in o2]
    N = len(xs)
    for i in range(n1):
        for j in range(n1, n1 + n2):
            assert sum(x[i] * x[j] for x in xs) == 0
    for i in range(n1 + n2):
        assert Fr(sum(x[i] * x[i] for x in xs), N) == T1.p
    print(f"  {name}: product of two trees, {N} outcomes: cross-tree Gram entries 0, norms exact")
    check_psi2(xs, n1 + n2, name + " (mixed sums)", seed=7, n_random=15)


def main():
    t0 = time.time()
    print(f"python {sys.version.split()[0]}, mpmath {mpmath.__version__}")
    print("Worked example of Section 3 (r=2, h=2, readings 1,2,2,1,2):")
    i, L = lemma3_select((1, 2, 2, 1, 2), 2, 2)
    path = [()]
    for c in (1, 2, 2, 1):
        path.append(path[-1] + (c,))
    sel = ["".join(map(str, path[u])) or "(root)" for u in L]
    print(f"   color {i}, selected vertices {sel} (paper: 1, 12, 1221), "
          f"terminal word {''.join(map(str, path[-1] + (2,)))} (paper: 12212)")
    assert i == 2 and sel == ["1", "12", "1221"]

    print("A. Tiny trees: full outcome cube, every coloring, rigorous psi_2 tests")
    for (s, r, h, B) in ((1, 2, 1, 2), (2, 2, 1, 2), (1, 2, 1, 3), (3, 2, 1, 3), (1, 3, 0, 1),
                         (1, 1, 6, 3), (1, 1, 6, 5), (2, 1, 5, 4), (1, 1, 12, 4)):
        T = Tree(s, r, h, B)
        name = f"(s,r,h,B)=({s},{r},{h},{B})"
        print(f" {name}: {T.log}")
        check_full_cube(T, name)
        check_lemma3_paths(T, name)
        if r ** len(T.vertices) <= 5000:
            check_lemma3_literal(T, name)
        xs = [x for _, _, x in full_cube(T)]
        check_psi2(xs, len(T.vertices), name, seed=s * 100 + r * 10 + h, n_random=20)

    print("B. Moderate trees: exact pairwise Gram entries and Lemma 3 over all colorings")
    for (s, r, h, B, pairs) in ((1, 2, 2, 2, None), (1, 2, 3, 3, 150), (2, 2, 2, 3, None),
                                (1, 3, 1, 2, None), (1, 3, 2, 3, 150), (4, 2, 2, 4, None),
                                (1, 2, 4, 3, 12), (1, 4, 1, 2, 1500)):
        T = Tree(s, r, h, B)
        name = f"(s,r,h,B)=({s},{r},{h},{B})"
        print(f" {name}: {T.log}")
        check_gram_pairwise(T, name, max_pairs=pairs)
        check_lemma3_paths(T, name)

    print("C. Robustness: other admissible choices of H_w (last safe rows; random safe rows)")
    for rule in ("last", "random-1", "random-2"):
        for (s, r, h, B) in ((1, 2, 1, 2), (1, 2, 2, 2), (2, 2, 2, 3), (1, 3, 1, 2)):
            T = Tree(s, r, h, B, rule=rule)
            name = f"rule={rule} ({s},{r},{h},{B})"
            check_gram_pairwise(T, name)
            check_lemma3_paths(T, name)

    print("D. Inequality (3): blocks (r, m-1, max{1, ceil(sqrt(s r (m-1)))})")
    for s in (1, 2):
        for r in (1, 2, 3):
            for m in range(1, 6):
                if r * (m - 1) > 8:
                    continue
                Bm = max(1, ceil_sqrt(s * r * (m - 1)))
                T = Tree(s, r, m - 1, Bm)
                w = check_lemma3_paths(T, f"s={s} r={r} m={m} B_m={Bm}")
                assert w <= Bm

    print("E. Product of two independent trees")
    product_check(Tree(1, 1, 3, 2), Tree(1, 2, 1, 2), "(1,1,3,2) x (1,2,1,2)")
    product_check(Tree(2, 1, 4, 3), Tree(2, 2, 1, 2), "(2,1,4,3) x (2,2,1,2)")

    obstruction_numbers()
    negative_controls()
    print(f"ALL CHECKS PASSED in {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
