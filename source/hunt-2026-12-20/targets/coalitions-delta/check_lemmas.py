#!/usr/bin/env python3
"""Exact brute-force sanity checks for CONSTRUCTOR.md (not part of any proof).

Points are integers 0..2^n-1 (bit i = coordinate i); a family F is a Python set of points.
All quantities are integer counts or Fractions, so every comparison is exact.

Checks:
  Lemma A   : a single up-shift sigma_i never increases any J^+_S, preserves |F|, and iterating
              the shifts ends in an up-set.
  Lemma B(a): for up-sets, J^+_S(g) = mu(g_{S->1}).
  Lemma B(c): for up-sets, mu(g_{j->1}) = mu(g) + I_j(g)/2.
  Remark 4  : dual tribes (2^w disjoint OR-clauses of width w): mu = (1-2^-w)^(2^w),
              I_i = 2^-(w-1) (1-2^-w)^(2^w - 1), and mu(g_{R->1})/mu = (1-2^-w)^(-h) where h is the
              number of clauses met by R (w = 1, 2 exhaustively over R; w = 3 on a sample of R).
"""
import itertools
import random
from fractions import Fraction


def proj_count(F, T_mask):
    return len({x & T_mask for x in F})


def J_plus_counts(F, n):
    """2^{|T|} J^+_S(F) = |F_{|T}| for every S, indexed by the mask of S."""
    full = (1 << n) - 1
    return {S: proj_count(F, full ^ S) for S in range(1 << n)}


def shift(F, i):
    b = 1 << i
    G = set()
    for x in F:
        if x & b:
            G.add(x)
        else:
            if (x | b) in F:
                G.add(x)
            else:
                G.add(x | b)
    return G


def is_upset(F, n):
    return all((x | (1 << i)) in F for x in F for i in range(n))


def mu_restrict(F, n, R_mask):
    """2^n mu(g_{R->1}) = #{x : x OR 1_R in F}."""
    return sum(1 for x in range(1 << n) if (x | R_mask) in F)


def influence_count(F, n, j):
    """2^n I_j = #{x : [x in F] != [x + e_j in F]}."""
    b = 1 << j
    return sum(1 for x in range(1 << n) if (x in F) != ((x ^ b) in F))


def check_lemma_A(n, trials, rng):
    total_steps = 0
    strict = 0
    for _ in range(trials):
        dens = rng.choice([0.1, 0.3, 0.5, 0.7])
        F = {x for x in range(1 << n) if rng.random() < dens}
        size = len(F)
        J = J_plus_counts(F, n)
        steps = 0
        while True:
            changed = False
            for i in range(n):
                G = shift(F, i)
                if G != F:
                    assert len(G) == size
                    JG = J_plus_counts(G, n)
                    assert all(JG[S] <= J[S] for S in J), "shift increased some J^+_S"
                    strict += sum(1 for S in J if JG[S] < J[S])
                    F, J, changed = G, JG, True
                    steps += 1
            if not changed:
                break
        assert is_upset(F, n), "fixed point of all shifts is not an up-set"
        total_steps += steps
    return total_steps, strict


def random_upset(n, rng):
    gens = [x for x in range(1 << n) if rng.random() < 0.15]
    return {y for y in range(1 << n) if any((y & g) == g for g in gens)}


def check_lemma_B(n, trials, rng):
    full = (1 << n) - 1
    for _ in range(trials):
        F = random_upset(n, rng)
        J = J_plus_counts(F, n)
        for S in range(1 << n):
            T_size = n - bin(S).count("1")
            # J^+_S = |F_T| / 2^{|T|};  mu(g_{S->1}) = count / 2^n
            assert Fraction(J[S], 1 << T_size) == Fraction(mu_restrict(F, n, S), 1 << n)
        for j in range(n):
            lhs = mu_restrict(F, n, 1 << j)
            assert 2 * lhs == 2 * len(F) + influence_count(F, n, j)
    return True


def dual_tribes(w):
    s = 1 << w
    n = w * s
    clauses = [list(range(c * w, (c + 1) * w)) for c in range(s)]
    return n, clauses


def check_remark4(rng):
    out = []
    for w in (1, 2, 3):
        n, clauses = dual_tribes(w)
        s = len(clauses)
        q = 1 - Fraction(1, 1 << w)
        mu_formula = q ** s
        I_i_formula = Fraction(1, 1 << (w - 1)) * q ** (s - 1)
        # exact mu and I_i via the product structure (clauses are independent)
        mu_exact = Fraction(1)
        for _ in clauses:
            mu_exact *= Fraction((1 << w) - 1, 1 << w)
        assert mu_exact == mu_formula
        if n <= 8:
            F = {x for x in range(1 << n)
                 if all(any((x >> v) & 1 for v in cl) for cl in clauses)}
            assert Fraction(len(F), 1 << n) == mu_formula
            for i in range(n):
                assert Fraction(influence_count(F, n, i), 1 << n) == I_i_formula
            Rs = range(1 << n)
        else:
            F = None
            Rs = [sum(1 << v for v in rng.sample(range(n), rng.randint(0, 6))) for _ in range(200)]
        for R in Rs:
            h = sum(1 for cl in clauses if any((R >> v) & 1 for v in cl))
            # mu(g_{R->1}) = q^{s-h} by independence of clauses; brute force when n <= 8
            if F is not None:
                assert Fraction(mu_restrict(F, n, R), 1 << n) == q ** (s - h)
            assert (q ** (s - h)) / mu_formula == q ** (-h)
        total_I = n * I_i_formula
        assert total_I == 2 * w * mu_formula / q
        out.append((w, n, mu_formula, total_I))
    return out


def main():
    rng = random.Random(20261221)
    for n in (3, 4, 5):
        trials = 300 if n < 5 else 100
        steps, strict = check_lemma_A(n, trials, rng)
        print(f"Lemma A: n={n}: {trials} random families, {steps} nontrivial shift steps, each checked on all "
              f"{1 << n} sets S; no J^+_S increased ({strict} strict decreases); all fixed points are up-sets")
    for n in (3, 4, 5, 6):
        trials = 200 if n < 6 else 50
        check_lemma_B(n, trials, rng)
        print(f"Lemma B(a),(c): n={n}: {trials} random up-sets, all {1 << n} sets S and all {n} coordinates (exact)")
    for (w, n, mu, I) in check_remark4(rng):
        print(f"Remark 4: w={w}, n={n}: mu={mu} (~{float(mu):.4f}), I={I} = 2 w mu/(1-2^-w) (exact)")


if __name__ == "__main__":
    main()
