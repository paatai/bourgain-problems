"""Tools to produce singular elements of V = span(N^1..N^r) exactly.

For an integer vector x != 0, the c in Q^r with N_c x = 0 (N_c = sum_s c_s N^s) form the
nullspace of the n x r matrix A_x = [N^1 x | ... | N^r x]; every such N_c is singular.
"""
import random

from exact_la import ZERO, matvec, transpose, nullspace, rank, rref, primitive_integer_vector, lin_comb


def kernel_coefficients(N, x):
    """Basis of {c : sum_s c_s N^s x = 0}, as primitive integer vectors."""
    cols = [matvec(Ns, x) for Ns in N]          # r vectors of length n
    A = transpose(cols)                          # n x r
    return [primitive_integer_vector(v) for v in nullspace(A)]


def singular_span(N, xs):
    """Rank of the span of all singular elements N_c obtained from the kernel vectors xs,
    together with the list of (x, c) pairs."""
    pairs = []
    for x in xs:
        for c in kernel_coefficients(N, x):
            pairs.append((list(x), c))
    rk = rank([c for _, c in pairs]) if pairs else 0
    return rk, pairs


def random_int_vectors(n, count, lo=-2, hi=2, seed=1):
    rng = random.Random(seed)
    out = []
    while len(out) < count:
        v = [rng.randint(lo, hi) for _ in range(n)]
        if any(v):
            out.append(v)
    return out


def small_vectors(n):
    """Standard basis vectors, then e_i + e_j, e_i - e_j (deterministic, small height first)."""
    out = []
    for i in range(n):
        out.append([1 if k == i else 0 for k in range(n)])
    for i in range(n):
        for j in range(i + 1, n):
            out.append([1 if k in (i, j) else 0 for k in range(n)])
            out.append([1 if k == i else (-1 if k == j else 0) for k in range(n)])
    return out


def choose_independent(pairs, r):
    """Greedily choose r pairs with linearly independent coefficient vectors (prefers early pairs)."""
    chosen = []
    vecs = []
    for x, c in pairs:
        if rank(vecs + [c]) > len(vecs):
            vecs.append(c)
            chosen.append((x, c))
            if len(chosen) == r:
                break
    return chosen
