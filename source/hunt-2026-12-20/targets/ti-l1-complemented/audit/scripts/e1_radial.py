"""Item E for Theorems 3 and 9 (radial / Hamming-radial sets), F_q^N with q = 2, 3, 4, 5.

Averaging over the coordinate permutations (and coordinatewise multiplications by F_q^*) turns
qc(Lambda_D & F_N) into the LP: min sum_j |m_j|  s.t.  sum_j m_j h_{N,j}(k) >= 1 (k in D), = 0 (k not in D), k <= N,
where h_{N,j}(k) = E prod_{l<=k} chi_l(X_l), X uniform on {#nonzero = j}.

Part A  reduction check: LP on the full group = reduced exact LP, for ALL D (small N, q = 2, 3, 4, 5).
Part B  exact values for ALL D, q = 2, N <= 8: which D have constant 1, and the smallest constant > 1.
Part C  growth in N for test families; dichotomy predicted by Theorem 3 / Theorem 9 after the sharpening
          q = 2 : quasi-Cohen iff (D & even is <= {0} or cofinite in the evens) and (D & odd is empty or cofinite in the odds)
          q >= 3: quasi-Cohen iff D <= {0} or D cofinite.
        Lower bounds are exact (rational dual certificates).
Part D  Lemma 3.4: for the quasi-Cohen, non-Cohen families, the smallest ||nu|| with moments 0 on D' - {d'} and 1 at d'
        (finite truncation, exact rational solution with few atoms), i.e. the c_0 hypothesis really holds.
"""
import itertools
import random
import sys
from fractions import Fraction as Fr
from math import comb
from multiprocessing import Pool

import numpy as np
from scipy.optimize import linprog

from lp_tools import certified_lower_qc, exact_qc, float_qc


def hrow(q, N, k):
    a = Fr(-1, q - 1)
    pw = [a ** m for m in range(k + 1)]
    out = []
    for j in range(N + 1):
        s = sum(comb(j, m) * comb(N - j, k - m) * pw[m] for m in range(max(0, k - (N - j)), min(j, k) + 1))
        out.append(Fr(s) / comb(N, k))
    return out


_cache = {}


def rows_for(q, N):
    if (q, N) not in _cache:
        _cache[(q, N)] = {k: hrow(q, N, k) for k in range(N + 1)}
    return _cache[(q, N)]


# ---------------------------------------------------------------- Part A
def chars(q, N):
    """character table of (additive group of F_q)^N as a complex matrix [character][point], with support sizes"""
    if q in (2, 3, 5):
        base = np.array([[np.exp(2j * np.pi * a * b / q) for b in range(q)] for a in range(q)])
    elif q == 4:
        r = np.array([[1, 1], [1, -1]], dtype=complex)
        base = np.kron(r, r)
    M = np.array([[1.0 + 0j]])
    for _ in range(N):
        M = np.kron(M, base)
    supp = np.array([sum(1 for v in t if v) for t in itertools.product(range(q), repeat=N)])
    return M, supp


def full_qc(M, inA):
    """LP over real measures on the group (enough for symmetric A)."""
    n = M.shape[0]
    C = np.conj(M)
    G = C[inA].real
    E = np.vstack([C[~inA].real, C[~inA].imag, C[inA].imag])
    E = E[np.abs(E).max(axis=1) > 1e-12]
    res = linprog(np.ones(2 * n), A_ub=np.hstack([-G, G]), b_ub=-np.ones(G.shape[0]),
                  A_eq=np.hstack([E, -E]) if len(E) else None, b_eq=np.zeros(len(E)) if len(E) else None,
                  bounds=(0, None), method="highs")
    assert res.status == 0
    return res.fun


def part_A():
    for q, N in [(2, 3), (2, 4), (2, 5), (2, 6), (3, 2), (3, 3), (4, 2), (4, 3), (5, 2)]:
        M, supp = chars(q, N)
        R = rows_for(q, N)
        worst, cnt = 0.0, 0
        for r in range(1, N + 2):
            for D in itertools.combinations(range(N + 1), r):
                v_full = full_qc(M, np.isin(supp, D))
                v_red, _ = exact_qc(R, list(D), [k for k in range(N + 1) if k not in D])
                worst = max(worst, abs(v_full - float(v_red)))
                cnt += 1
        print(f"  q={q} N={N}: {cnt} sets D, max |full LP - reduced exact LP| = {worst:.2e}")
        assert worst < 1e-6


# ---------------------------------------------------------------- Part B
def is_coset(D, N):
    """is {S subset [N] : |S| in D} a coset of a subgroup of (Z/2)^N ?"""
    els = [s for s in range(2 ** N) if bin(s).count("1") in D]
    base = els[0]
    st = {e ^ base for e in els}
    return all((a ^ b) in st for a in st for b in st)


def work_B(args):
    N, D = args
    R = rows_for(2, N)
    v, _ = exact_qc(R, list(D), [k for k in range(N + 1) if k not in D])
    return N, D, v


def part_B(pool, Nmax=8):
    for N in range(2, Nmax + 1):
        jobs = [(N, D) for r in range(1, N + 2) for D in itertools.combinations(range(N + 1), r)]
        res = pool.map(work_B, jobs, chunksize=8)
        ones = [D for _, D, v in res if v == 1]
        assert all(is_coset(D, N) for D in ones)
        assert sorted(ones) == sorted(D for _, D, v in res if is_coset(D, N))
        m = min(v for _, D, v in res if v != 1)
        arg = [D for _, D, v in res if v == m]
        big = max(v for _, D, v in res)
        argb = [D for _, D, v in res if v == big]
        print(f"  N={N}: value 1 exactly for the cosets D={ones}")
        print(f"        smallest value > 1: {m} = {float(m):.4f} at D={arg[:3]}; largest: {float(big):.4f} at D={argb[:2]}")


# ---------------------------------------------------------------- Part C
def fam(name, k, rnd={}):
    if name == "3N0":
        return k % 3 == 0
    if name == "4N0":
        return k % 4 == 0
    if name == "powers2":
        return k >= 1 and k & (k - 1) == 0
    if name == "co-powers2(m>=1)":
        return not (k >= 2 and k & (k - 1) == 0)
    if name == "blocks[4^m,2*4^m]":
        m = 1
        while m <= k:
            if m <= k <= 2 * m:
                return True
            m *= 4
        return False
    if name == "squares":
        return int(round(k ** 0.5)) ** 2 == k
    if name == "co-squares>=4":
        return not (k >= 4 and int(round(k ** 0.5)) ** 2 == k)
    if name == "even+{1}":
        return k % 2 == 0 or k == 1
    if name == "{1}":
        return k == 1
    if name == "{0,1,2}":
        return k <= 2
    if name == "odd":
        return k % 2 == 1
    if name == "even":
        return k % 2 == 0
    if name == "even-{0}":
        return k % 2 == 0 and k > 0
    if name.startswith("random"):
        if (name, k) not in rnd:
            rnd[(name, k)] = random.Random(f"{name}:{k}").random() < 0.5
        return rnd[(name, k)]
    if name.startswith("N0-"):
        return k not in eval(name[3:])
    if name.startswith("even-"):
        return k % 2 == 0 and k not in eval(name[5:])
    if name.startswith("odd-"):
        return k % 2 == 1 and k not in eval(name[4:])
    raise ValueError(name)


def work_C(args):
    q, name, N = args
    R = rows_for(q, N)
    ge = [k for k in range(N + 1) if fam(name, k)]
    eq = [k for k in range(N + 1) if not fam(name, k)]
    lo, val = certified_lower_qc(R, ge, eq)
    return q, name, N, (None if lo is None else float(lo)), val


def part_C(pool):
    Ns = [6, 12, 24, 48]  # beyond this the values of the bad families exceed double precision (exponential growth)
    not_qc2 = ["3N0", "4N0", "powers2", "co-powers2(m>=1)", "blocks[4^m,2*4^m]", "squares", "co-squares>=4", "even+{1}",
               "{1}", "{0,1,2}", "random1", "random2", "random3"]
    qc2 = ["N0-{1}", "N0-{2}", "N0-{1,2,3}", "even", "odd", "even-{0}", "even-{2}", "even-{4}", "odd-{1}", "odd-{3}"]
    not_qcq = ["3N0", "powers2", "co-powers2(m>=1)", "squares", "co-squares>=4", "even", "odd", "even+{1}", "{1}", "{0,1,2}", "random1"]
    qcq = ["N0-{1}", "N0-{2}", "N0-{1,2,3}", "N0-{0}"]
    for q, bad, good in [(2, not_qc2, qc2), (3, not_qcq, qcq), (4, not_qcq, qcq), (5, not_qcq, qcq)]:
        for label, names in [("predicted NOT quasi-Cohen (must grow)", bad), ("predicted quasi-Cohen (must stay bounded)", good)]:
            jobs = [(q, n, N) for n in names for N in Ns]
            res = {(r[1], r[2]): r for r in pool.map(work_C, jobs, chunksize=1)}
            print(f"  q={q}, {label}; exact lower bounds at N={Ns} (floating LP value at the last N)")
            for n in names:
                vals = [res[(n, N)][3] for N in Ns]
                last = res[(n, Ns[-1])][4]
                print(f"    {n:22s} " + "  ".join("  --  " if v is None else f"{v:12.3f}" for v in vals)
                      + ("   (LP failed)" if last is None else f"   ({last:.3f})"))


def uniform_upper(q, name):
    """An explicit finite measure nu = sum w_i delta_{eps_i} (rational) with moments 0 on D' and >= 1 on D, for ALL k.
    By Lemma 3.1 this gives qc(Lambda_D) <= ||nu|| for the infinite set.  Found by exact LP with constraints k <= K and
    k = infinity (separately for each parity); the remaining k are checked exactly up to 400 and by a tail bound."""
    K, m = 14, 8
    lo = -1 if q == 2 else Fr(-1, q - 1)
    grid = [Fr(i, m) for i in range(-m, m + 1) if Fr(i, m) >= lo]
    inD = lambda k: fam(name, k)
    parity = {p: inD(200 + p) for p in (0, 1)}     # cofinite or absent in each parity class
    rows, ge, eq = {}, [], []
    # if a parity class is absent from D, use measures symmetric (resp. antisymmetric) under eps -> -eps
    if q == 2 and not all(parity.values()):
        sg = 1 if parity[0] else -1
        pos = [g for g in grid if g > 0] + ([Fr(0)] if sg == 1 else [])
        atoms = [(g, sg) for g in pos]
        mom = lambda at, k: (at[0] ** k + at[1] * (-at[0]) ** k) / 2
    else:
        atoms = [(g, 0) for g in grid]
        mom = lambda at, k: at[0] ** k
    for k in range(K + 1):
        if q == 2 and not parity[k % 2] and not all(parity.values()) and not inD(k):
            continue                                # moment vanishes identically by symmetry
        rows[k] = [mom(at, k) for at in atoms]
        (ge if inD(k) else eq).append(k)
    for p in (0, 1):
        if parity[p]:
            key = ("inf", p)
            rows[key] = [Fr(100, 101) * (mom(at, p) if abs(at[0]) == 1 else 0) for at in atoms]
            ge.append(key)
    v, w = exact_qc(rows, ge, eq)
    if v is None:
        return None
    for k in range(401):
        mk = sum(wi * mom(at, k) for wi, at in zip(w, atoms) if wi != 0)
        assert (mk >= 1) if inD(k) else (mk == 0), (name, k, float(mk))
    big = max([abs(at[0]) for at in atoms if abs(at[0]) < 1])
    assert v * big ** 400 < Fr(1, 101)              # so moments stay >= 1 for all k > 400 as well
    return v


# ---------------------------------------------------------------- Part D
def solve_exact(A, b):
    n = len(A)
    M = [list(r) + [bb] for r, bb in zip(A, b)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        M[c] = [v / M[c][c] for v in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [v - f * w for v, w in zip(M[r], M[c])]
    return [r[-1] for r in M]


def part_D():
    # q = 2: D' finite in the parity class of d'; symmetric atoms +-r kill the other parity.
    for q, Dp in [(2, {2}), (2, {1}), (2, {2, 4}), (2, {1, 3, 5}), (2, {2, 3}), (3, {1}), (3, {2}), (3, {1, 2, 3}), (5, {2, 4})]:
        for dp in sorted(Dp):
            cls = sorted(k for k in Dp if q > 2 or k % 2 == dp % 2)
            atoms = [Fr(1), Fr(1, 2), Fr(1, 3), Fr(1, 4), Fr(1, 5)][:len(cls)]
            w = solve_exact([[a ** k for a in atoms] for k in cls], [Fr(int(k == dp)) for k in cls])
            norm = sum(abs(v) for v in w)
            # nu = sum w_i (delta_{a_i} + (-1)^{dp} delta_{-a_i})/2 for q = 2;  sum w_i delta_{a_i} for q >= 3
            for k in range(0, 40):
                mom = sum(v * (a ** k if q > 2 else (a ** k + (-1) ** dp * (-a) ** k) / 2) for v, a in zip(w, atoms))
                if k in Dp:
                    assert mom == int(k == dp)
            print(f"  q={q}, D'={sorted(Dp)}, d'={dp}: nu with {len(atoms)} atoms (pairs), ||nu|| = {norm}")


if __name__ == "__main__":
    print("Part A: reduction by averaging (all D)")
    part_A()
    with Pool(8) as pool:
        print("Part B: exact values, q=2, all D")
        part_B(pool)
        sys.stdout.flush()
        print("Part C: growth in N")
        part_C(pool)
    print("Part C2: explicit rational measures nu proving qc(Lambda_D) <= ||nu|| for the infinite sets predicted quasi-Cohen")
    for q, names in [(2, ["N0-{1}", "N0-{2}", "N0-{1,2,3}", "even", "odd", "even-{0}", "even-{2}", "even-{4}", "odd-{1}", "odd-{3}"]),
                     (3, ["N0-{1}", "N0-{2}", "N0-{1,2,3}", "N0-{0}"]), (4, ["N0-{1}", "N0-{2}", "N0-{0}"]), (5, ["N0-{1}", "N0-{2}", "N0-{0}"])]:
        for n in names:
            v = uniform_upper(q, n)
            print(f"  q={q} D={n:12s} ||nu|| = {'not found on this grid' if v is None else f'{float(v):.4f}'}")
    print("Part D: the c_0 hypothesis of Lemma 3.4 for quasi-Cohen non-Cohen D")
    part_D()
    print("DONE")
