"""Auditor's exact check of Lemma 1 (dyadic lattice-point lemma), rational arithmetic only.

K = conv( eps[-1,1]^d  u  U_{s=0..r} +-2^{-s} Delta_{k_s} ),  eps = 2^{-r-1}, 1 = k_0 < k_1 < ..., k_s >= 2k_{s-1}.
(The cube is the largest admissible U, so the lemma for it implies the lemma for every U.)

For every s the finite list of candidates z is justified by convexity of the norms: 2^s K lies in
{|z|_oo <= 2^s, |z|_1 <= L_s}, L_s = max over the vertices v of |2^s v|_1.  Sorted z suffice.
For each candidate the gauge is computed exactly (LP over y constant on the level sets of z) and compared with 2^s.
Checked: z in 2^s K  =>  z = +-1_A, |A| = k_s, or |z+|_1 <= 2k_{s-1} and |z-|_1 <= 2k_{s-1}  (k_{-1} = 0);
all +-1_A, |A| = k_s, do lie in 2^s K.  Also printed: the exact number of points of 2^s K cap Z^d and its
quotient by C(d,k_s) (the proof needs <= 3, and claims it only if 3 k_s^2 <= d and k_s = 8^s).
"""
import itertools
import sys
import time
from collections import Counter
from math import comb, factorial
from gmpy2 import mpq
from exactlp import maximize


def compositions(total, caps):
    if len(caps) == 1:
        if total <= caps[0]:
            yield (total,)
        return
    for i in range(min(total, caps[0]) + 1):
        for rest in compositions(total - i, caps[1:]):
            yield (i,) + rest


def gauge(z, ks):
    d, r = len(z), len(ks) - 1
    eps = mpq(1, 2 ** (r + 1))
    lev = sorted(Counter(z).items())
    n = [c for _, c in lev]
    rows = set()
    for j, k in enumerate(ks):
        for m in compositions(k, n):
            w = mpq(1, 2 ** j)
            rows.add(tuple(w * a for a in m))
            rows.add(tuple(-w * a for a in m))
    for e in itertools.product((1, -1), repeat=len(n)):
        rows.add(tuple(eps * a * b for a, b in zip(e, n)))
    rows = sorted(rows)
    return maximize(rows, [1] * len(rows), [v * c for v, c in lev])[0]


def gauge_full(z, ks):
    d, r = len(z), len(ks) - 1
    eps = mpq(1, 2 ** (r + 1))
    V = []
    for j, k in enumerate(ks):
        for S in itertools.combinations(range(d), k):
            v = [mpq(0)] * d
            for i in S:
                v[i] = mpq(1, 2 ** j)
            V.append(v)
            V.append([-x for x in v])
    for e in itertools.product((eps, -eps), repeat=d):
        V.append(list(e))
    return maximize(V, [1] * len(V), z)[0]


def candidates(d, M, L):
    """sorted integer vectors with |z|_oo <= M, 0 < |z|_1 <= L, sum z >= 0 (z -> -z)"""
    def parts(total, maxpart, maxlen):
        if total == 0:
            yield ()
            return
        if maxlen == 0:
            return
        for a in range(min(total, maxpart), 0, -1):
            for rest in parts(total - a, a, maxlen - 1):
                yield (a,) + rest
    for p in range(1, L + 1):
        for q in range(0, min(p, L - p) + 1):
            for P in parts(p, M, d):
                for Q in parts(q, M, d - len(P)):
                    if p == q and Q > P:
                        continue
                    yield P + tuple(-x for x in Q) + (0,) * (d - len(P) - len(Q))


def orbit(z):
    n = factorial(len(z))
    for c in Counter(z).values():
        n //= factorial(c)
    return n if sorted(z) == sorted(-x for x in z) else 2 * n


def run(d, ks, full=False):
    t0 = time.time()
    r = len(ks) - 1
    assert ks[0] == 1 and all(ks[i + 1] >= 2 * ks[i] for i in range(r)) and ks[-1] <= d
    out = []
    ntot = 0
    for s in range(r + 1):
        Ls = max([mpq(2 ** s, 2 ** j) * k for j, k in enumerate(ks)] + [mpq(2 ** s * d, 2 ** (r + 1))])
        Ls = int(Ls)
        km = ks[s - 1] if s else 0
        count, top, small = 1, 0, 0
        for z in candidates(d, 2 ** s, Ls):
            ntot += 1
            g = gauge(z, ks)
            if full:
                assert g == gauge_full(z, ks)
            zp = sum(x for x in z if x > 0)
            zm = -sum(x for x in z if x < 0)
            istop = set(z) <= {0, 1} and zp == ks[s]
            issmall = zp <= 2 * km and zm <= 2 * km
            if g <= 2 ** s:
                assert istop or issmall, ("LEMMA 1 FAILS", d, ks, s, z, g)
                count += orbit(z)
                top += istop
                small += (issmall and not istop)
            else:
                assert not istop
        assert top == 1
        out.append(f"s={s}: L_s={Ls}, |2^sK cap Z^d|={count}, /C(d,k_s)={float(mpq(count, comb(d, ks[s]))):.3f}, small types {small}")
    print(f"d={d} k={ks}{' (also full LP)' if full else ''}: {ntot} candidates, no violation  [{time.time()-t0:.0f}s]\n    " + "\n    ".join(out), flush=True)


if __name__ == "__main__":
    for d, ks in [(2, (1,)), (2, (1, 2)), (3, (1, 2)), (3, (1, 3)), (4, (1, 2)), (4, (1, 2, 4)), (4, (1, 4)),
                  (5, (1, 2, 4)), (5, (1, 2, 5)), (6, (1, 2, 4)), (6, (1, 3, 6))]:
        run(d, ks, full=True)
    for d, ks in [(7, (1, 2, 4)), (8, (1, 2, 4, 8)), (8, (1, 3, 7)), (9, (1, 2, 4, 8)), (9, (1, 2, 4)), (10, (1, 2, 5)), (10, (1, 3, 6)),
                  (12, (1, 2, 4, 8)), (12, (1, 3, 9)), (14, (1, 2, 6)), (12, (1, 8)), (16, (1, 8)), (20, (1, 8)), (30, (1, 8)), (40, (1, 8))]:
        run(d, ks)
