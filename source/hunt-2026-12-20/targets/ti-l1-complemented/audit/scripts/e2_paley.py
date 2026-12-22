"""Item E for Theorem 8 and Remark 8.1 (level sets {max supp gamma in E}) in (Z/p)^N.

The reduced LP is set up independently of the constructor's formula: after averaging over the unitriangular group the
measure is uniform on each orbit {x : first non-zero coordinate = j} (j = 1..N, and j = N+1 for x = 0), and the mean of a
character of level n over the orbit j is 1 (n < j), -1/(p-1) (n = j), 0 (n > j).

Part A  full LP on the group == reduced exact LP, for ALL E (p = 2, 3, 5, small N), both values of epsilon.
Part B  exact LP for ALL E in {1..N}, N <= 11, p = 2: value versus the bound (1/4) #{j <= N-1 : j in E, j+1 not in E}
        used in the proof, value versus the formula sum |t_j - t_{j+1}| + |t_{N+1}|, and the smallest value for each
        number of switches (it must grow with the number of switches, otherwise Theorem 8 is false).
Part C  even levels / odd levels / sparse levels for larger N, exact.
"""
import itertools
from fractions import Fraction as Fr
from multiprocessing import Pool

import numpy as np

from e1_radial import full_qc
from lp_tools import exact_qc


def reduced_rows(p, N):
    a = Fr(-1, p - 1)
    R = {0: [Fr(1)] * (N + 1)}
    for n in range(1, N + 1):
        R[n] = [Fr(1) if n < j else (a if n == j else Fr(0)) for j in range(1, N + 2)]
    return R


def qc_levels(p, N, E, eps):
    R = reduced_rows(p, N)
    ge = [n for n in range(1, N + 1) if n in E] + ([0] if eps else [])
    eq = [n for n in range(1, N + 1) if n not in E] + ([] if eps else [0])
    if not ge:
        return Fr(0), None
    return exact_qc(R, ge, eq)


def formula(p, N, m):
    """c(n) from the orbit masses, then the constructor's formula for the norm."""
    R = reduced_rows(p, N)
    c = [sum(r * v for r, v in zip(R[n], m)) for n in range(N + 1)]
    t = [None, c[0]]
    for j in range(1, N + 1):
        t.append((t[j] + (p - 1) * c[j]) / p)
    return sum(abs(t[j] - t[j + 1]) for j in range(1, N + 1)) + abs(t[N + 1])


def full_matrix(p, N):
    base = np.array([[np.exp(2j * np.pi * a * b / p) for b in range(p)] for a in range(p)])
    M = np.array([[1.0 + 0j]])
    for _ in range(N):
        M = np.kron(M, base)
    lev = np.array([max([i + 1 for i, v in enumerate(t) if v], default=0) for t in itertools.product(range(p), repeat=N)])
    return M, lev


def part_A():
    for p, N in [(2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (3, 2), (3, 3), (5, 2)]:
        M, lev = full_matrix(p, N)
        worst, cnt = 0.0, 0
        for r in range(0, N + 1):
            for E in itertools.combinations(range(1, N + 1), r):
                for eps in (0, 1):
                    if not E and not eps:
                        continue
                    inA = np.isin(lev, E) | ((lev == 0) & (eps == 1))
                    v, _ = qc_levels(p, N, set(E), eps)
                    worst = max(worst, abs(full_qc(M, inA) - float(v)))
                    cnt += 1
        print(f"  p={p} N={N}: {cnt} sets, max |full LP - reduced exact LP| = {worst:.2e}")
        assert worst < 1e-7


def work_B(args):
    N, E, eps = args
    v, m = qc_levels(2, N, set(E), eps)
    if m is not None:
        assert formula(2, N, m) == v
    s = sum(1 for j in E if j <= N - 1 and j + 1 not in E)
    return N, E, eps, v, s


def part_B(pool, Nmax=11):
    for N in range(2, Nmax + 1):
        jobs = [(N, E, eps) for r in range(0, N + 1) for E in itertools.combinations(range(1, N + 1), r) for eps in (0, 1) if r or eps]
        res = pool.map(work_B, jobs, chunksize=16)
        assert all(4 * v >= s for _, _, _, v, s in res)
        best = {}
        for _, E, eps, v, s in res:
            if s not in best or v < best[s][0]:
                best[s] = (v, E, eps)
        print(f"  N={N}: {len(res)} sets, qc >= switches/4 holds for all; min qc by number of switches: "
              + ", ".join(f"{s}: {best[s][0]}" for s in sorted(best)))
        if N == Nmax:
            for s in sorted(best):
                print(f"      switches={s}: minimum {float(best[s][0]):.4f} at E={best[s][1]}, eps={best[s][2]}")


def part_C():
    for p in (2, 3, 5):
        for name, f in [("even levels", lambda n: n % 2 == 0), ("odd levels", lambda n: n % 2 == 1),
                        ("squares", lambda n: int(round(n ** .5)) ** 2 == n), ("all but squares", lambda n: int(round(n ** .5)) ** 2 != n),
                        ("n >= 5 (cofinite)", lambda n: n >= 5), ("all but {3,7}", lambda n: n not in (3, 7))]:
            vals = [qc_levels(p, N, {n for n in range(1, N + 1) if f(n)}, 0)[0] for N in (4, 8, 16, 32)]
            print(f"  p={p} {name:18s} N=4,8,16,32: " + "  ".join(f"{float(v):.4f}" for v in vals))


if __name__ == "__main__":
    print("Part A: reduction by averaging")
    part_A()
    print("Part B: all level sets, p=2")
    with Pool(8) as pool:
        part_B(pool)
    print("Part C: families")
    part_C()
    print("DONE")
