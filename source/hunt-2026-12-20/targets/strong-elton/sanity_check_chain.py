"""Sanity check (not part of any proof) for the combinatorial core of Proposition 9(b) in CONSTRUCTOR.md.

All arithmetic is on Python integers. Sign vectors in {-1,1}^n are bitmasks (bit i set <=> s_i = -1); the
symmetrisation S u -S is applied first. For each test set S the script
  1. runs the greedy cut of the cutting lemma (threshold 1/2) along the order 0, 1, ..., n-1,
  2. splits every block with |P_B S| > 2^{|B|-1} into C and B \\ C, both shattered (Pajor + intersection),
  3. checks that every final set is shattered by S and that the number of sets is at most
     4 floor(log2(1/delta)) + 2, delta = |S|/2^n.
"""
import random
from itertools import combinations


def restrict_count(S, mask):
    return len({s & mask for s in S})


def popcount(x):
    return bin(x).count("1")


def shattered(S, mask):
    return restrict_count(S, mask) == 1 << popcount(mask)


def floor_log2_inverse_density(size, n):
    # largest k with 2^k <= 2^n / size, i.e. floor(log2(1/delta)) for delta = size / 2^n
    k = 0
    while (size << (k + 1)) <= (1 << n):
        k += 1
    return k


def greedy_cut(S, n):
    counts = [restrict_count(S, (1 << k) - 1) for k in range(n + 1)]  # |P_{D_k} S|
    blocks, a = [], 0
    while a < n:
        # d_b > d_a / 2  <=>  2 * counts[b] * 2^a > counts[a] * 2^b
        def dense(b):
            return 2 * counts[b] * (1 << a) > counts[a] * (1 << b)
        if dense(a + 1):
            b = max(bb for bb in range(a + 1, n + 1) if dense(bb))
            blocks.append(("type1", a, b))
        else:
            b = a + 1
            blocks.append(("type2", a, b))
        a = b
    return blocks


def split_dense_block(S, a, b):
    idx = list(range(a, b))
    full = sum(1 << i for i in idx)
    assert 2 * restrict_count(S, full) > (1 << len(idx))
    for r in range(len(idx) + 1):
        for C in combinations(idx, r):
            cm = sum(1 << i for i in C)
            if shattered(S, cm) and shattered(S, full ^ cm):
                return [cm, full ^ cm]
    raise AssertionError("no Pajor split found")


def check(S, n, label):
    S = set(S) | {s ^ ((1 << n) - 1) for s in S}
    blocks = greedy_cut(S, n)
    parts = []
    for kind, a, b in blocks:
        if kind == "type1":
            parts.extend(p for p in split_dense_block(S, a, b) if p)
        else:
            parts.append(1 << a)
    assert all(shattered(S, p) for p in parts)
    assert sum(parts) == (1 << n) - 1 and all(p & q == 0 for p in parts for q in parts if p != q)
    bound = 4 * floor_log2_inverse_density(len(S), n) + 2
    assert len(parts) <= bound
    m = len(blocks)
    assert m <= 2 * floor_log2_inverse_density(len(S), n) + 1
    print(f"{label}: n={n} |S u -S|={len(S)} blocks={m} shattered sets={len(parts)} bound={bound} ok")


def main():
    rng = random.Random(20261221)
    n = 10
    full = (1 << n) - 1
    check([0], n, "all-equal (S = {1...1})")
    for dens in [0.9, 0.6, 0.3, 0.1, 0.02, 0.005]:
        S = [s for s in range(1 << n) if rng.random() < dens] or [0]
        check(S, n, f"random density ~{dens}")
    slab = [s for s in range(1 << n) if abs(n - 2 * popcount(s)) <= 2]
    check(slab, n, "slab |sum s_i| <= 2")
    dup = [s for s in range(1 << n) if all(((s >> i) & 1) == ((s >> (i + n // 2)) & 1) for i in range(n // 2))]
    check(dup, n, "pair duplicates")
    sub = [s for s in range(1 << n) if popcount(s & 0b1111) % 2 == 0 and popcount(s & 0b1110000) <= 1]
    check(sub, n, "parity on 4 coords and weight <= 1 on 3 coords")
    for trial in range(40):
        k = rng.randint(1, 6)
        cols = rng.sample(range(n), k)
        pats = {rng.randrange(1 << k) for _ in range(rng.randint(1, 1 << (k - 1)))}
        S = [s for s in range(1 << n)
             if sum(((s >> c) & 1) << j for j, c in enumerate(cols)) in pats and rng.random() < 0.7] or [0]
        check(S, n, f"junta trial {trial}")


if __name__ == "__main__":
    main()
