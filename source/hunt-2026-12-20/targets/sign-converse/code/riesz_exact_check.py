"""Checks for Theorem 2' (the Riesz product at sign witnesses, t = 1) and Proposition E (sec. 3 of CONSTRUCTOR.md).

(1) c_0 = (1/pi) int_0^pi log(1 + sin phi) dphi by mpmath quadrature (30 digits) against 4G/pi - log 2
    (G = Catalan's constant), and delta_0 = log 2 - c_0.
(2) The two identities used in the proof, for sets of integers (characters y -> e^{2 pi i a y}), t = 1, u = -i:
    sum over all eps of B(eps) = 4^n (exact integers), and |p_eps(y)|^2 <= (n+1)|Sigma(A)| B(eps) at random points
    (floats; a sanity check, not a proof).
(3) Theorem 2'(a): sum over patterns eps of sup over witnesses of prod_a (1 + |sin(2 pi a y)|) versus
    (n+1) 2^n |Sigma(A)|. The sup over each cell is replaced by a max over 33 interior sample points (floats), so
    the left side printed is a LOWER bound for the true one; a sanity check, not a proof.
(4) Proposition E: H(mu_A) from exact cell lengths (entropy1d.pattern_measures), compared with
    log|Sigma(A)| >= H(mu_A) - delta_0 n - log(n+1).
"""
import random
from math import sin, cos, pi, log, gcd
from fractions import Fraction

from mpmath import mp, quad, catalan, log as mlog, sin as msin, pi as mpi

from signs1d import subset_sum_counts, patterns
from entropy1d import pattern_measures, entropy


def constants():
    mp.dps = 30
    c0 = quad(lambda p: mlog(1 + msin(p)), [0, mpi]) / mpi
    closed = 4 * catalan / mpi - mlog(2)
    print("c_0 (quadrature)    =", c0)
    print("4G/pi - log 2       =", closed)
    print("delta_0 = log2 - c_0 =", mlog(2) - c0, "  = %.6f log 2" % float((mlog(2) - c0) / mlog(2)))
    print("chord bound (2/pi) log 2 =", 2 * mlog(2) / mpi)
    return float(c0)


def walsh_and_cs(A, trials=200, seed=1):
    n = len(A)
    subsets = []
    for mask in range(1 << n):
        s = sum(A[j] for j in range(n) if mask >> j & 1)
        subsets.append((bin(mask).count("1"), s, mask))
    sigma = len({s for _, s, _ in subsets})
    groups = {}
    for k, s, mask in subsets:
        groups.setdefault((k, s), []).append(mask)

    def eps_S(eps, mask):
        v = 1
        for j in range(n):
            if mask >> j & 1:
                v *= eps[j]
        return v

    allB = 0
    Bval = {}
    for e in range(1 << n):
        eps = [1 - 2 * (e >> j & 1) for j in range(n)]
        B = sum(sum(eps_S(eps, m) for m in ms) ** 2 for ms in groups.values())
        Bval[e] = B
        allB += B
    assert allB == 4 ** n, (allB, 4 ** n)
    rng = random.Random(seed)
    worst = 0.0
    for _ in range(trials):
        e = rng.randrange(1 << n)
        eps = [1 - 2 * (e >> j & 1) for j in range(n)]
        y = rng.random()
        p = complex(1, 0)
        for j, a in enumerate(A):
            z = complex(cos(2 * pi * a * y), sin(2 * pi * a * y))
            p *= 1 + (-1j) * eps[j] * z
        worst = max(worst, abs(p) ** 2 / ((n + 1) * sigma * Bval[e]))
    return sigma, worst


def theorem2a_lhs(A, samples=33):
    n = len(A)
    flips = {}
    for j, a in enumerate(A):
        for k in range(1, 2 * a):
            g = gcd(k, 2 * a)
            key = (k // g, 2 * a // g)
            flips[key] = flips.get(key, 0) | (1 << j)
    keys = sorted(flips, key=lambda pq: pq[0] / pq[1])
    best = {}
    mask = 0
    bounds = [pq[0] / pq[1] for pq in keys] + [1.0]
    masks = []
    for key in keys:
        masks.append(mask)
        mask ^= flips[key]
    masks.append(mask)
    for left_mask, right, left in zip(masks, bounds, [0.0] + bounds[:-1]):
        for i in range(1, samples + 1):
            y = left + (right - left) * i / (samples + 1)
            v = 1.0
            for a in A:
                v *= 1 + abs(sin(2 * pi * a * y))
            if v > best.get(left_mask, 0.0):
                best[left_mask] = v
    return sum(best.values()), len(best)


def main():
    c0 = constants()
    d0 = log(2) - c0
    sets = {
        "{2^j : j < 8}": [2 ** j for j in range(8)],
        "{1..8}": list(range(1, 9)),
        "B = {1,11,12,13,85,98,99,197}": [1, 11, 12, 13, 85, 98, 99, 197],
        "B_9 = {71,88,159,247,297,368,385,439,682}": [71, 88, 159, 247, 297, 368, 385, 439, 682],
        "{3^j : j < 8}": [3 ** j for j in range(8)],
        "{1,2,3,5,8,13,21,34}": [1, 2, 3, 5, 8, 13, 21, 34],
    }
    print()
    print("(2) Walsh identity sum_eps B(eps) = 4^n (exact) and max |p|^2/((n+1)|Sigma| B) at 200 random points:")
    for name, A in sets.items():
        sigma, worst = walsh_and_cs(A)
        print("  %-42s n=%d |Sigma|=%d  sum B = 4^n OK  max ratio %.4f (must be <= 1)" % (name, len(A), sigma, worst))
        assert worst <= 1 + 1e-9
    print()
    print("(3) Theorem 2'(a): sampled LHS = sum_eps max prod(1+|sin|) (lower bound) vs RHS = (n+1) 2^n |Sigma|:")
    for name, A in sets.items():
        n = len(A)
        sigma = len(subset_sum_counts(A))
        lhs, npat = theorem2a_lhs(A)
        assert npat == len(patterns(A))
        rhs = (n + 1) * 2 ** n * sigma
        print("  %-42s |V|=%4d  LHS>=%.1f  RHS=%d  ratio %.4f" % (name, npat, lhs, rhs, lhs / rhs))
        assert lhs <= rhs
    print()
    print("(4) Proposition E: log|Sigma| >= H(mu) - delta_0 n - log(n+1)   (H from exact cell lengths):")
    for name, A in sets.items():
        n = len(A)
        sigma = len(subset_sum_counts(A))
        H = entropy(pattern_measures(A))
        bound = H - d0 * n - log(n + 1)
        print("  %-42s H/(n log 2)=%.4f  log|Sigma|=%.3f  bound=%.3f" % (name, H / (n * log(2)), log(sigma), bound))
        assert log(sigma) >= bound
    print()
    print("all checks passed")


if __name__ == "__main__":
    main()
