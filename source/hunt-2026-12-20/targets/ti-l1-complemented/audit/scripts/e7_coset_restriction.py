"""Check of the coset reduction in AUDIT.md, Appendix A.2 (exact, combinatorial).

q = 2: Lambda_D = {w_S : |S| in D}.  If D is cofinite in a parity class and d' >= 1 is the largest missing level of that class, let
R = {w_S : S contains {1,...,d'-1}, |S| = d' mod 2}.  Claim: R is a coset of a subgroup K of index 2^{d'}, and R minus Lambda_D is
exactly {w_{[d'-1] u {j}} : j >= d'}.
q >= 3: Lambda_D = {chi : |supp chi| in D}, D cofinite in N_0, d' >= 1 the largest missing level, R = {chi : chi_i = 1 for i < d'}
(a fixed nontrivial character written as the residue 1).  Claim: R is a coset of a subgroup of index q^{d'-1}, and R minus Lambda_D
is {chi in R : exactly one further coordinate is nonzero}, together with the single point with no further coordinate if d'-1 is missing.
"""
from itertools import product, combinations

CUT = 6                                    # D is arbitrary below CUT, and empty or full in each class from CUT on


def q2(N):
    done = 0
    for bits in product((0, 1), repeat=CUT):
        for tail in ("evens", "odds", "all"):
            full = {"evens": (0,), "odds": (1,), "all": (0, 1)}[tail]
            inD = lambda k: bool(bits[k]) if k < CUT else (k % 2 in full)
            for par in full:
                missing = [k for k in range(1, CUT) if k % 2 == par and not inD(k)]
                if not missing:
                    continue
                d = max(missing)
                B = frozenset(range(1, d))
                Gamma = [frozenset(c) for r in range(N + 1) for c in combinations(range(1, N + 1), r)]
                R = [S for S in Gamma if B <= S and len(S) % 2 == d % 2]
                K = {S ^ R[0] for S in R}
                assert all((a ^ b) in K for a in list(K)[:40] for b in list(K)[:40]) and len(Gamma) == len(R) * 2 ** d
                assert {S for S in R if not inD(len(S))} == {B | {j} for j in range(d, N + 1)}
                done += 1
    print(f"q=2, N={N}: {done} cases (D, class) verified")


def qbig(q, N):
    done = 0
    for bits in product((0, 1), repeat=CUT - 2):
        inD = lambda k: bool(bits[k]) if k < CUT - 2 else True
        missing = [k for k in range(1, CUT - 2) if not inD(k)]
        if not missing:
            continue
        d = max(missing)
        Gamma = list(product(range(q), repeat=N))
        R = [c for c in Gamma if all(c[i] == 1 for i in range(d - 1))]
        assert len(Gamma) == len(R) * q ** (d - 1)
        supp = lambda c: sum(1 for v in c if v)
        want = {c for c in R if supp(c) == d} | ({c for c in R if supp(c) == d - 1} if not inD(d - 1) else set())
        assert {c for c in R if not inD(supp(c))} == want
        assert all(sum(1 for v in c[d - 1:] if v) <= 1 for c in want)
        done += 1
    print(f"q={q}, N={N}: {done} cases D verified")


q2(9)
qbig(3, 7)
qbig(4, 5)
qbig(5, 5)
print("DONE")
