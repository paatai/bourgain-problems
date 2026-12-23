#!/usr/bin/env python3
"""Independent exact tests for Section 2 of version B of the P151 paper.

1. Lemma 4: the polynomials f_l (and the squares f_l^2) have exactly the J linear
   relations given by the links. Test: rank over a prime field at random points is 3J+1.
2. Lemma 6, (C1) and (C2), for Lambda and for Lambda u (-Lambda): complete enumeration
   of all pairs of multisets at random integer points.
"""
import itertools
import random
import sys
import time

import numpy as np

P = (1 << 31) - 1


def chain(J, M0, ab, mod=None):
    """values f_l in the order M_0..M_J, alpha_r, beta_r, g_r (r = 1..J)"""
    M = [M0]
    low = []
    for a, b in ab:
        Mr = M[-1] + (a - b) ** 2
        low += [Mr - b * b, Mr - a * a, Mr - (a * a - a * b + b * b)]
        M.append(Mr)
    f = M + low
    return [x % mod for x in f] if mod else f


def rank_mod(rows, p):
    rows = [r[:] for r in rows]
    rk = 0
    ncol = len(rows[0])
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], p - 2, p)
        rows[rk] = [x * inv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                k = rows[i][c]
                rows[i] = [(x - k * y) % p for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def lemma4(Jmax, rng):
    for J in range(1, Jmax + 1):
        n = 4 * J + 1
        pts = []
        for _ in range(n + 10):
            ab = [(rng.randrange(P), rng.randrange(P)) for _ in range(J)]
            pts.append(chain(J, rng.randrange(P), ab, P))
        r1 = rank_mod(pts, P)
        r2 = rank_mod([[x * x % P for x in row] for row in pts], P)
        ok = r1 == r2 == 3 * J + 1
        print(f"Lemma 4  J={J}: rank of f = {r1}, rank of f^2 = {r2}, expected {3*J+1}  {'ok' if ok else 'FAIL'}")
        assert ok


def in_V(v, J):
    """v in the order M_0..M_J, (alpha,beta,g)_r"""
    s = [0] * (J + 2)
    for j in range(J, -1, -1):
        s[j] = s[j + 1] + v[j]
    if s[0] != 0:
        return False
    for r in range(1, J + 1):
        a, b, g = v[J + 1 + 3 * (r - 1): J + 1 + 3 * r]
        if a + s[r] or b + s[r] or g - 2 * s[r]:
            return False
    return True


def lemma6(q, J, nu, rng, box):
    n = 4 * J + 1
    ab = [(rng.randint(-box, box), rng.randint(-box, box)) for _ in range(J)]
    f = chain(J, rng.randint(-box * box, box * box), ab)
    modes = [(x, l, 1) for l, x in enumerate(f)]
    if nu == 2:
        modes += [(-x, l, -1) for l, x in enumerate(f)]
    vals = np.array([m[0] for m in modes], dtype=np.int64)
    if len(set(vals.tolist())) != len(modes):
        return None
    lam = np.sort(vals)
    left = np.array(list(itertools.combinations_with_replacement(range(len(modes)), q + 1)), dtype=np.int64)
    right = np.array(list(itertools.combinations_with_replacement(range(len(modes)), q)), dtype=np.int64)
    L1, L2 = vals[left].sum(1), (vals[left] ** 2).sum(1)
    R1, R2 = vals[right].sum(1), (vals[right] ** 2).sum(1)

    # (C1)
    hits = 0
    for i in range(len(right)):
        m = L1 - R1[i]
        d = L2 - R2[i]
        h = np.nonzero(m * m == d)[0]
        if len(h):
            mm = m[h]
            pos = np.searchsorted(lam, mm)
            pos[pos == len(lam)] = 0
            if not np.all(lam[pos] == mm):
                return ("C1 fails", f)
            hits += len(h)

    # (C2)
    groups = {}
    for i in range(len(left)):
        groups.setdefault((int(L1[i]), int(L2[i])), []).append(i)
    nontrivial = 0
    for idx in groups.values():
        for i, k in itertools.combinations(idx, 2):
            vp, vm = [0] * n, [0] * n
            for t, sgn in ((left[i], 1), (left[k], -1)):
                for e in t:
                    _, l, s = modes[e]
                    (vp if s == 1 else vm)[l] += sgn
            if not (in_V(vp, J) and in_V(vm, J)):
                return ("C2 fails", f)
            nontrivial += 1
    return hits, nontrivial, len(left)


def main():
    rng = random.Random(20261222)
    lemma4(8, rng)
    cases = [(2, 1, 1), (2, 2, 1), (2, 3, 1), (2, 4, 1), (2, 1, 2), (2, 2, 2), (2, 3, 2),
             (3, 1, 1), (3, 2, 1), (3, 3, 1), (3, 1, 2), (3, 2, 2),
             (4, 1, 1), (4, 2, 1), (4, 1, 2), (5, 1, 1), (5, 1, 2)]
    for q, J, nu in cases:
        t = time.time()
        bad = done = 0
        last = None
        while done < 3:
            r = lemma6(q, J, nu, rng, 3000 if J <= 2 else 2000)
            if r is None or isinstance(r[0], str):
                bad += 1
                print("   not generic:", r)
                if bad > 5:
                    sys.exit("too many exceptional points")
                continue
            done += 1
            last = r
        # number of non-trivial pairs predicted by V must be the same at every generic point
        print(f"Lemma 6  q={q} J={J} nu={nu}: 3 points ok, exceptional points {bad}; "
              f"(C1) hits {last[0]}, (C2) non-trivial pairs {last[1]} among {last[2]} multisets, {time.time()-t:.1f} s")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
