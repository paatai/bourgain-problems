"""AUDITOR1: Lemma 2(d) of CONSTRUCTOR.md via Birkhoff's formula (independent of the HNF count used there).

The number of subgroups of type mu in an abelian p-group of type lambda (partitions, primes = conjugates) is
    prod_{i>=1} p^{mu'_{i+1} (lambda'_i - mu'_i)} * [lambda'_i - mu'_{i+1} choose mu'_i - mu'_{i+1}]_p
(Birkhoff 1935; see L. M. Butler, Mem. AMS 539 (1994), Lemma 1.4.1).  s_p(e) = sum over mu subset lambda.
The formula is first validated against a brute-force closure enumeration of all subgroups of small groups.
Then Lemma 2(d), s_p <= (1+e)^n p^{Phi_n}, is checked for every type with e_j <= EMAX, n = 2, 3, 4,
p = 2, 3, 5, 7, where Phi_2 = e_1, Phi_3 = e_1 + e_2, Phi_4 = 2 e_1 + e_2 + e_3 (e ascending).
Run: python3 subgroups_birkhoff.py
"""
import itertools
from functools import lru_cache


def gauss_binom(a, b, p):
    if b < 0 or b > a:
        return 0
    num = den = 1
    for i in range(b):
        num *= p ** (a - i) - 1
        den *= p ** (i + 1) - 1
    return num // den


def conj(part, length):
    return [sum(1 for x in part if x >= i) for i in range(1, length + 2)]


def partitions_inside(lam):
    """All partitions mu with mu_i <= lam_i (lam weakly decreasing)."""
    def rec(i, bound):
        if i == len(lam):
            yield ()
            return
        for v in range(min(bound, lam[i]), -1, -1):
            for rest in rec(i + 1, v):
                yield (v,) + rest
    yield from rec(0, lam[0] if lam else 0)


@lru_cache(maxsize=None)
def num_subgroups_lam(lam, p):
    lam = tuple(x for x in lam if x > 0)
    if not lam:
        return 1
    L = lam[0]
    lc = conj(lam, L)
    tot = 0
    for mu in partitions_inside(lam):
        mc = conj(mu, L)
        term = 1
        for i in range(L):
            a, m, m1 = lc[i], mc[i], mc[i + 1]
            term *= p ** (m1 * (a - m)) * gauss_binom(a - m1, m - m1, p)
        tot += term
    return tot


def num_subgroups(e, p):
    return num_subgroups_lam(tuple(sorted(e, reverse=True)), p)


def brute_subgroups(e, p):
    mods = [p ** x for x in e]
    elems = list(itertools.product(*[range(m) for m in mods]))

    def add(a, b):
        return tuple((x + y) % m for x, y, m in zip(a, b, mods))

    def close(S, g):
        S = set(S)
        frontier = [g]
        if g in S:
            return frozenset(S)
        new = set(S)
        while frontier:
            h = frontier.pop()
            if h in new:
                continue
            for s in list(new):
                pass
            new.add(h)
            for s in list(new):
                t = add(s, h)
                if t not in new:
                    frontier.append(t)
        return frozenset(new)

    zero = tuple(0 for _ in e)
    found = {frozenset([zero])}
    todo = [frozenset([zero])]
    while todo:
        H = todo.pop()
        for g in elems:
            if g in H:
                continue
            K = close(H, g)
            if K not in found:
                found.add(K)
                todo.append(K)
    return len(found)


def phi(e):
    e = sorted(e)
    n = len(e)
    if n == 2:
        return e[0]
    if n == 3:
        return e[0] + e[1]
    return 2 * e[0] + e[1] + e[2]


def main():
    tests = [((1, 1), 2), ((2, 1), 2), ((1, 1, 1), 2), ((2, 2), 2), ((3, 1), 2), ((2, 1, 1), 2), ((1, 1, 1, 1), 2),
             ((2, 2, 1), 2), ((3, 2), 2), ((1, 1), 3), ((2, 1), 3), ((1, 1, 1), 3), ((2, 2), 3), ((1, 1), 5),
             ((2, 1, 1, 1), 2), ((3, 3), 2), ((2, 2, 2), 2)]
    ok = True
    for e, p in tests:
        b, f = brute_subgroups(e, p), num_subgroups(e, p)
        ok &= b == f
        print(f"  validate type {e} p={p}: brute={b} birkhoff={f}")
    print("Birkhoff formula validated against brute force:", ok)
    EMAX = {2: 12, 3: 10, 4: 8}
    for n in (2, 3, 4):
        for p in (2, 3, 5, 7):
            worst, worst_e, worst_poly, worst_poly_e, cnt = 0.0, None, 0.0, None, 0
            for e in itertools.combinations_with_replacement(range(EMAX[n] + 1), n):
                s = num_subgroups(e, p)
                tot = sum(e)
                bound = (1 + tot) ** n * p ** phi(e)
                r = s / bound
                cnt += 1
                if r > worst:
                    worst, worst_e = r, e
                rp = s / p ** phi(e)
                if rp > worst_poly:
                    worst_poly, worst_poly_e = rp, e
            print(f"n={n} p={p}: {cnt} types (e_j <= {EMAX[n]}); max s/((1+e)^n p^Phi) = {worst:.4f} at {worst_e};"
                  f" max s/p^Phi = {worst_poly:.2f} at {worst_poly_e}")
    print("sharpness of Phi_4 (s_p((Z/p^k)^4) / p^{4k}):",
          [round(num_subgroups((k, k, k, k), 3) / 3 ** (4 * k), 3) for k in range(1, 6)])


if __name__ == "__main__":
    main()
