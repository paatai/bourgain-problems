#!/usr/bin/env python3
"""Exact certificate that some rationals x are NOT congruent mod 1 to y + z (or to y alone) with
y, z rationals in (0,1) whose standard continued fractions have all partial quotients <= A.

Let T = R_A u C_A u {0} (C_A = irrationals in (0,1) with partial quotients <= A).  For N >= 1,
    T  subset of  S_N u R_{<=N} u {0},
where S_N = union over words w in {1..A}^N of the closed intervals
    J(w) = { [0; a_1, ..., a_N + t] : t in [m', M'] },   m' <= m_A = min C_A,  M' >= M_A = max C_A,
(every element of R_A of length > N, and every element of C_A, has tail t in [m_A, M_A]),
and R_{<=N} = elements of R_A of length <= N.  Hence x is certified non-representable if
    x notin S_N + S_N + Z,   x notin (R_{<=N} u {0}) + S_N + Z,   x notin (R_{<=N} u {0}) + (R_{<=N} u {0}) + Z.
All arithmetic is exact (fractions.Fraction); m', M' are rational bounds.

Semigroup convention ("semi"): summands may also have last partial quotient A+1
(= [.., A, 1]).  Then tails of long elements lie in [1/(A+1), (A+1)/(A+2)] (attained by [0; A+1]
and [0; 1, A+1]), which contains [m_A, M_A]; short rationals get last partial quotient <= A+1.

Usage: python3 two_summand_obstruction.py A N QMAX [strict|semi]
  certifies / refutes every reduced b/q in (0,1) with q <= QMAX (prints the certified ones).
"""
import sys
import math
from bisect import bisect_right
from fractions import Fraction as Fr

BOUNDS = {2: (Fr(3660, 10000), Fr(7321, 10000)), 3: (Fr(2637, 10000), Fr(7913, 10000)),
          4: (Fr(2071, 10000), Fr(8285, 10000))}
SEMI = len(sys.argv) > 4 and sys.argv[4] == "semi"
if SEMI:
    BOUNDS = {A: (Fr(1, A + 1), Fr(A + 1, A + 2)) for A in (2, 3, 4)}


def words(A, N):
    if N == 0:
        yield ()
        return
    for w in words(A, N - 1):
        for a in range(1, A + 1):
            yield w + (a,)


def convergents(w):
    p, pp, q, qp = 0, 1, 1, 0  # p_0/q_0 = 0/1, p_{-1}/q_{-1} = 1/0
    for a in w:
        p, pp = a * p + pp, p
        q, qp = a * q + qp, q
    return p, pp, q, qp


def cylinders(A, N):
    lo_t, hi_t = BOUNDS[A]
    out = []
    for w in words(A, N):
        p, pp, q, qp = convergents(w)
        e1 = Fr(p + pp * lo_t) / (q + qp * lo_t)
        e2 = Fr(p + pp * hi_t) / (q + qp * hi_t)
        out.append((min(e1, e2), max(e1, e2)))
    out.sort()
    merged = []
    for a, b in out:
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    return merged


def short_rationals(A, N):
    res = set()
    for n in range(1, N + 1):
        for w in words(A, n):
            if w[-1] < 2:
                continue
            p, _, q, _ = convergents(w)
            res.add(Fr(p, q))
            if SEMI:
                p, _, q, _ = convergents(w[:-1] + (w[-1] + 1,))
                res.add(Fr(p, q))
    return res


def make_member(merged):
    starts = [a for a, _ in merged]

    def interval_meets(lo, hi):
        i = bisect_right(starts, hi) - 1
        return i >= 0 and merged[i][1] >= lo

    def point_in(x):
        return interval_meets(x, x)
    return interval_meets, point_in


def certify(x, merged, interval_meets, point_in, R0):
    for n in (0, 1):
        for (a, b) in merged:
            if interval_meets(x + n - b, x + n - a):
                return False
        for r in R0:
            if point_in(x + n - r):
                return False
            if (x + n - r) in R0:
                return False
    return True


def main():
    A, N, QMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    merged = cylinders(A, N)
    R0 = short_rationals(A, N) | {Fr(0)}
    im, pi = make_member(merged)
    print("A=%d N=%d: S_N has %d merged intervals; %d short rationals" % (A, N, len(merged), len(R0) - 1))
    cert = []
    for q in range(2, QMAX + 1):
        for b in range(1, q):
            if math.gcd(b, q) != 1:
                continue
            x = Fr(b, q)
            if certify(x, merged, im, pi, R0):
                cert.append(x)
    print("certified non-representable (mod 1, two summands, PQ <= %d), q <= %d: %d" % (A, QMAX, len(cert)))
    print(" ".join("%d/%d" % (c.numerator, c.denominator) for c in cert))


if __name__ == "__main__":
    main()
