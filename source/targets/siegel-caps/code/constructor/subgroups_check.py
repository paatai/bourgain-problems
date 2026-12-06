"""Evidence for Lemma 2(d) of CONSTRUCTOR.md (number of subgroups of a finite abelian p-group).

For A = Z/p^e1 + ... + Z/p^en (e1 <= ... <= en) we compute
  s_hnf   = #{upper-triangular Hermite normal forms G : D G^{-1} integral},  D = diag(p^ej)
            (= number of lattices Z^n <= L' <= D^{-1} Z^n = number of subgroups of A),
  s_brute = number of subgroups of A by closure enumeration (groups of order <= 64),
and compare with the bound (1+e)^n p^{Phi_n}, Phi_2 = e1, Phi_3 = e1+e2, Phi_4 = 2e1+e2+e3.
Run: python3 subgroups_check.py
"""
from fractions import Fraction
from itertools import product
import sys


def inv_upper(G):
    n = len(G)
    H = [[Fraction(0)] * n for _ in range(n)]
    for k in range(n):
        col = [Fraction(0)] * n
        col[k] = Fraction(1)
        for i in range(k):
            for r in range(n):
                col[r] -= G[i][k] * H[r][i]
        for r in range(n):
            H[r][k] = col[r] / G[k][k]
    return H


def count_hnf(p, es):
    """Column-by-column (stage) enumeration: h_k = p^{-l_k}(e_k - sum_{i<k} g_ik h_i) must
    satisfy D h_k integral; (D h_k)_k = p^{e_k - l_k} forces l_k <= e_k."""
    n = len(es)

    def rec(k, hs):
        if k == n:
            return 1
        total = 0
        for lk in range(es[k] + 1):
            for g in product(range(p ** lk), repeat=k):
                col = [Fraction(0)] * n
                col[k] = Fraction(1)
                for i in range(k):
                    for r in range(n):
                        col[r] -= g[i] * hs[i][r]
                h = [c / p ** lk for c in col]
                if all((p ** es[r] * h[r]).denominator == 1 for r in range(n)):
                    total += rec(k + 1, hs + [h])
        return total

    return rec(0, [])


def count_brute(p, es):
    mods = [p ** x for x in es]
    elems = list(product(*[range(m) for m in mods]))

    def add(a, b):
        return tuple((x + y) % m for x, y, m in zip(a, b, mods))

    def join(H, g):
        K = set(H)
        frontier = list(H)
        while frontier:
            new = []
            for h in frontier:
                t = add(h, g)
                if t not in K:
                    K.add(t)
                    new.append(t)
            frontier = new
        return frozenset(K)

    zero = frozenset([tuple(0 for _ in mods)])
    subs = {zero}
    frontier = [zero]
    while frontier:
        new = []
        for H in frontier:
            for g in elems:
                if g not in H:
                    K = join(H, g)
                    if K not in subs:
                        subs.add(K)
                        new.append(K)
        frontier = new
    return len(subs)


def phi(es):
    n = len(es)
    return {1: 0, 2: es[0], 3: es[0] + es[1], 4: 2 * es[0] + es[1] + es[2] if n == 4 else 0}[n]


def main():
    rows = []
    cases = []
    for p in (2, 3):
        for n in (2, 3, 4):
            maxe = {2: 4, 3: 3, 4: 2}[n] if p == 2 else {2: 3, 3: 2, 4: 1}[n]
            for es in product(range(maxe + 1), repeat=n):
                if list(es) == sorted(es):
                    cases.append((p, list(es)))
    for p, es in cases:
        n = len(es)
        e = sum(es)
        s_h = count_hnf(p, es)
        s_b = count_brute(p, es) if p ** e <= 64 else None
        bound = (1 + e) ** n * p ** phi(es)
        rows.append((p, es, s_h, s_b, p ** phi(es), bound, s_h / bound))
        if s_b is not None and s_b != s_h:
            print("MISMATCH", p, es, s_h, s_b)
            sys.exit(1)
    print("p  type            s_hnf  s_brute  p^Phi   (1+e)^n p^Phi  ratio")
    for r in rows:
        print(f"{r[0]}  {str(r[1]):15s} {r[2]:6d}  {str(r[3]):7s} {r[4]:6d} {r[5]:12d}  {r[6]:.4f}")
    print("max s/((1+e)^n p^Phi) =", round(max(r[6] for r in rows), 4), "(Lemma 2(d) needs <= 1)")
    print("max s/p^Phi =", round(max(r[2] / r[4] for r in rows), 3))


if __name__ == "__main__":
    main()
