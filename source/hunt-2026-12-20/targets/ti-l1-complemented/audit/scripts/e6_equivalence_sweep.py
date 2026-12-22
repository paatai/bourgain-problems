"""Item E: exhaustive test of the equivalences (3) <=> (4) <=> (5) of Theorems 3, 8, 9 on all "small" parameter sets.

For a subset Lambda of a countable locally finite group, exhausted by finite subgroups F_N, put
    I_N = || sum_{gamma in Lambda & F_N} gamma ||_1   (norm of the idempotent multiplier 1_{Lambda & F_N}).
Lambda is in the coset ring (equivalently L^1_Lambda is complemented) iff sup_N I_N < infinity.
qc_N <= I_N is the quasi-Cohen constant of Lambda & F_N (linear program); Lambda is quasi-Cohen iff sup_N qc_N < infinity.

Part A  q = 2, D = D0 + tail, D0 in {0..5}, tail in {nothing, evens >= 6, odds >= 6, all >= 6}: all 256 sets.
Part B  q = 3, D0 in {0..4}, same tails from 5 on: all 128 sets.
Part C  level sets, p = 2, 3: E0 in {1..6}, same tails from 7 on, eps = 0, 1: 512 sets for each p.
I_N is exact (integers); the qc_N lower bounds are exact (rational dual certificates).
"""
from fractions import Fraction as Fr
from itertools import combinations
from math import comb
from multiprocessing import Pool

from e1_radial import rows_for
from lp_tools import certified_lower_qc, exact_qc

TAILS = {"none": lambda k: False, "even": lambda k: k % 2 == 0, "odd": lambda k: k % 2 == 1, "all": lambda k: True}


def subsets(xs):
    xs = list(xs)
    return [set(c) for r in range(len(xs) + 1) for c in combinations(xs, r)]


def kraw(q, N):
    """K[k][j] = sum of the characters of weight k at a point with j non-zero coordinates."""
    K = [[1] * (N + 1), [N * (q - 1) - q * j for j in range(N + 1)]]
    for k in range(1, N):
        K.append([(((N - k) * (q - 1) + k - q * j) * K[k][j] - (q - 1) * (N - k + 1) * K[k - 1][j]) // (k + 1) for j in range(N + 1)])
    for k in (0, 1, N // 2, N):
        for j in (0, 1, N // 3, N):
            assert K[k][j] == sum((-1) ** m * (q - 1) ** (k - m) * comb(j, m) * comb(N - j, k - m) for m in range(k + 1))
    return K


def idem_norm(q, N, K, inD):
    ks = [k for k in range(N + 1) if inD(k)]
    return Fr(sum(comb(N, j) * (q - 1) ** j * abs(sum(K[k][j] for k in ks)) for j in range(N + 1)), q ** N)


def level_norm(p, N, E, eps):
    """|| sum_{level in E} gamma ||_1 on (Z/p)^N, directly from the orbit decomposition."""
    tot, s = Fr(0), eps
    for j in range(1, N + 1):
        c = 1 if E(j) else 0
        tot += Fr(p - 1, p ** j) * abs(s - c * p ** (j - 1))
        s += c * (p - 1) * p ** (j - 1)
    return tot + Fr(abs(s), p ** N)


def job(a):
    q, D0, tail, cut, N = a
    inD = lambda k: (k in D0) if k < cut else TAILS[tail](k)
    ge = [k for k in range(N + 1) if inD(k)]
    if not ge:
        return a, Fr(0)
    eq = [k for k in range(N + 1) if not inD(k)]
    lo = certified_lower_qc(rows_for(q, N), ge, eq)[0]
    if lo is None:      # the floating solver failed: use the exact simplex
        lo = exact_qc(rows_for(q, N), ge, eq)[0]
    return a, lo


def class_bound(missing, ks):
    """Norm of an explicit nu with moments prod_{m in missing} (r^k - r^m)^2 / min, k in the class ks (one parity class, or all k).
    For k > max(missing) every factor increases with k, so the minimum over the class is attained at some k <= max(missing) + 2."""
    if not missing:
        return Fr(1)
    best = None
    for r in (Fr(1, 2), Fr(2, 3), Fr(3, 4), Fr(4, 5), Fr(7, 8)):
        val = lambda k: _prod((r ** k - r ** m) ** 2 for m in missing)
        low = min(val(k) for k in ks(max(missing) + 2) if k not in missing)
        norm = _prod((1 + r ** m) ** 2 for m in missing) / low
        best = norm if best is None else min(best, norm)
    return best


def _prod(it):
    p = Fr(1)
    for v in it:
        p *= v
    return p


def explicit_upper(q, cut, D0, t):
    """||nu|| for an explicit finite measure nu on [-1,1] (q = 2) or [0,1] (q >= 3) with moments >= 1 on D and 0 off D."""
    if q == 2:
        tot = Fr(0)
        for par, name in ((0, "even"), (1, "odd")):
            cls = [k for k in range(cut) if k % 2 == par]
            if t in (name, "all"):
                tot += class_bound([k for k in cls if k not in D0], lambda top, par=par: range(par, top + 1, 2))
            else:
                assert not [k for k in cls if k in D0 and k > 0]
                tot += 1 if (par == 0 and 0 in D0) else 0        # delta_0
        return tot
    if t == "all":
        return class_bound([k for k in range(cut) if k not in D0], lambda top: range(top + 1))
    return Fr(int(0 in D0))


def sweep(q, cut, NI, NQ, cohen, quasi, pool):
    fams = [(frozenset(D0), t) for D0 in subsets(range(cut)) for t in TAILS]
    Ks = {N: kraw(q, N) for N in NI}
    I = {f: [idem_norm(q, N, Ks[N], lambda k: (k in f[0]) if k < cut else TAILS[f[1]](k)) for N in NI] for f in fams}
    Q = {(a[1], a[2], a[4]): v for a, v in pool.imap_unordered(job, [(q, f[0], f[1], cut, N) for f in fams for N in NQ], chunksize=4)}
    qc = {f: [Q[(f[0], f[1], N)] for N in NQ] for f in fams}
    C = [f for f in fams if cohen(*f)]
    S = [f for f in fams if quasi(*f)]
    assert set(C) <= set(S)
    notC, notS = [f for f in fams if f not in C], [f for f in fams if f not in S]
    print(f"  q={q}: {len(fams)} sets D;  (3) holds for {len(C)};  predicted quasi-Cohen {len(S)}")
    print(f"    (3) holds : max I_N over N in {NI} = {float(max(max(I[f]) for f in C)):.4f}")
    print(f"    (3) fails : min over D of I_N, N in {NI}: " + ", ".join(f"{float(min(I[f][i] for f in notC)):.3f}" for i in range(len(NI)))
          + f";  min of I_{NI[-1]}/I_{NI[-2]} = {float(min(I[f][-1] / I[f][-2] for f in notC)):.3f}")
    print(f"    not quasi-Cohen : min over D of the lower bound for qc_N, N in {NQ}: " + ", ".join(f"{float(min(qc[f][i] for f in notS)):.3f}" for i in range(len(NQ)))
          + f";  min of qc_{NQ[-1]}/qc_{NQ[-2]} = {float(min(qc[f][-1] / qc[f][-2] for f in notS)):.3f}")
    up = {f: explicit_upper(q, cut, *f) for f in S}
    assert all(lo <= up[f] for f in S for lo in qc[f])
    print(f"    quasi-Cohen : max qc_{NQ[-1]} lower bound = {float(max(qc[f][-1] for f in S)):.2f};  explicit measures give a bound valid for"
          f" ALL N for each of the {len(S)} sets (largest such bound {float(max(up.values())):.0f}), never contradicted by a lower bound")
    between = [f for f in S if f not in C]
    print(f"    quasi-Cohen and not Cohen: {len(between)} sets, all with a missing level d' >= 1 in a cofinite class: "
          + str(all(any((k not in f[0]) and k >= 1 and TAILS[f[1]](k if q == 2 else 0) for k in range(cut)) for f in between)))
    return I, qc


def cohen2(D0, t):
    ev, od = D0 & {0, 2, 4}, D0 & {1, 3, 5}
    return ((t in ("even", "all")) and {2, 4} <= ev or (t in ("none", "odd")) and ev <= {0}) and \
           ((t in ("odd", "all")) and od == {1, 3, 5} or (t in ("none", "even")) and not od)


def quasi2(D0, t):
    ev, od = D0 & {0, 2, 4}, D0 & {1, 3, 5}
    return (t in ("even", "all") or ev <= {0}) and (t in ("odd", "all") or not od)


def cohen3(D0, t):
    return (t == "none" and D0 <= {0}) or (t == "all" and {1, 2, 3, 4} <= D0)


def quasi3(D0, t):
    return (t == "none" and D0 <= {0}) or t == "all"


if __name__ == "__main__":
    with Pool(8) as pool:
        print("Part A: Theorem 3")
        sweep(2, 6, [12, 24, 48, 96, 192], [12, 24, 48], cohen2, quasi2, pool)
        print("Part B: Theorem 9")
        sweep(3, 5, [12, 24, 48, 96], [6, 12, 24], cohen3, quasi3, pool)
    print("Part C: Theorem 8 and Remark 8.1")
    for p in (2, 3):
        NI = [12, 24, 48, 96]
        good, bad = [], []
        for E0 in subsets(range(1, 7)):
            for t in TAILS:
                for eps in (0, 1):
                    v = [level_norm(p, N, lambda j: (j in E0) if j < 7 else TAILS[t](j), eps) for N in NI]
                    (good if t in ("none", "all") else bad).append(v)
        print(f"  p={p}: E finite or cofinite ({len(good)} sets): max I_N = {float(max(max(v) for v in good)):.4f};"
              f"  E infinite and co-infinite ({len(bad)} sets): min I_N, N in {NI}: "
              + ", ".join(f"{float(min(v[i] for v in bad)):.3f}" for i in range(len(NI))))
    print("DONE")
