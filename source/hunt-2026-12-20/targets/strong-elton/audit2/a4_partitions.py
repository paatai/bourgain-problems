#!/usr/bin/env python3
"""AUDIT2, check 4: search for a partition that violates (b), without using Lemma 4.4.

For a tree (M, h, B) call a set L of h+1 vertices BAD if sup_omega |sum_{w in L} x_w(omega)| <= B. The supremum is
computed from the definition (enumeration of the signs of all vertices that matter). Then a SAT solver is asked for a
map V -> [M] without monochromatic bad set. (b) says that there is none as soon as B < beta (h+1). As a control the
same question is asked with one colour more, or with the bound B-1, where a good colouring may exist.
"""
import itertools
import os
from fractions import Fraction as Fr

from pysat.solvers import Cadical153

HERE = os.path.dirname(os.path.abspath(__file__))


def words(M, D):
    layer = [()]
    V = [()]
    for _ in range(D):
        layer = [w + (j,) for w in layer for j in range(M)]
        V += layer
    return V


def supnorm(L, M, B):
    """sup over all sign choices of |sum_{w in L} x_w|; L any set of words. Enumerates the signs of the union of the
    root paths of L."""
    need = sorted({w[:t] for w in L for t in range(len(w) + 1)}, key=len)
    Lset = set(L)
    best = 0

    # depth-first over the needed vertices in order of length, carrying states of the needed vertices
    index = {w: i for i, w in enumerate(need)}
    k = len(need)
    states = [None] * k
    states[0] = (0,) * M

    def rec(i, acc, left):
        nonlocal best
        if abs(acc) + left <= best:
            return
        if i == k:
            best = max(best, abs(acc))
            return
        w = need[i]
        S = states[i]
        opened = sum(a * a for a in S) < B * B
        inL = w in Lset
        for e in ((1, -1) if opened else (0,)):
            for j in range(M):
                c = index.get(w + (j,))
                if c is not None:
                    t = list(S)
                    t[j] += e
                    states[c] = tuple(t)
            rec(i + 1, acc + (e if inL else 0), left - (1 if inL else 0))

    rec(0, 0, len(L))
    return best


def colourable(V, bad, M):
    var = {(w, c): i + 1 for i, (w, c) in enumerate(itertools.product(V, range(M)))}
    with Cadical153() as s:
        for w in V:
            s.add_clause([var[w, c] for c in range(M)])
        for L in bad:
            for c in range(M):
                s.add_clause([-var[w, c] for w in L])
        ok = s.solve()
        if not ok:
            return None
        model = set(s.get_model())
        return {w: next(c for c in range(M) if var[w, c] in model) for w in V}


def main():
    out = []

    def log(s):
        print(s, flush=True)
        out.append(s)

    log("Partitions without monochromatic bad set (bad: h+1 vertices whose sum has sup norm <= bound)")
    # all subsets, small tree
    for (M, h, B) in [(2, 1, 2), (2, 2, 2), (2, 2, 3)]:
        D = M * h
        V = words(M, D)
        allsets = list(itertools.combinations(V, h + 1))
        sup = {L: supnorm(L, M, B) for L in allsets}
        bad = [L for L in allsets if sup[L] <= B]
        res = colourable(V, bad, M)
        res_more = colourable(V, bad, M + 1)
        bad_less = [L for L in allsets if sup[L] <= B - 1]
        res_less = colourable(V, bad_less, M)
        log(f"M={M} h={h} B={B} (n={len(V)}), all {len(allsets)} sets of size {h+1}: {len(bad)} are bad."
            f" {M}-colouring avoiding them: {'FOUND (b) VIOLATED' if res else 'none (UNSAT), as (b) says'};"
            f" control with {M+1} colours: {'found' if res_more else 'none'};"
            f" control with bound B-1: {len(bad_less)} sets, {'found' if res_less else 'none'}")
        assert res is None
    # only chains (subsets of a root path); this is enough for a refutation and is what Lemma 4.4 uses
    for (M, h, B) in [(2, 3, 2), (2, 3, 3), (2, 4, 3), (3, 2, 2), (3, 2, 3), (4, 1, 3)]:
        D = M * h
        V = words(M, D)
        bad = []
        tot = 0
        cache = {}
        for w in V:
            anc = [w[:t] for t in range(len(w))]
            for sub in itertools.combinations(anc, h):
                L = sub + (w,)
                tot += 1
                # the supremum depends only on the word up to renaming of colours; no renaming is used here
                if supnorm(L, M, B) <= B:
                    bad.append(L)
        res = colourable(V, bad, M)
        res_more = colourable(V, bad, M + 1)
        log(f"M={M} h={h} B={B} (n={len(V)}), {tot} chains of size {h+1}: {len(bad)} are bad (ratio <= {Fr(B, h+1)})."
            f" {M}-colouring avoiding them: {'FOUND (b) VIOLATED' if res else 'none (UNSAT), as (b) says'};"
            f" control with {M+1} colours: {'found' if res_more else 'none'}")
        assert res is None
    open(os.path.join(HERE, "a4_partitions.out"), "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
