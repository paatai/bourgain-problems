"""Vertex certificates for the construction of Theorem K (sec. 7A of CONSTRUCTOR.md): E = {h_1..h_m} u {r_1..r_M}
subset {-1,1}^m, h_i the rows of the Sylvester-Hadamard matrix H_m, r_f random sign vectors.

Sufficient condition (Lemma K1 of CONSTRUCTOR.md): E is sign-shattered in T^m if every b in {0,1}^M is the pattern
(floor(<r_f, y>/m) mod 2)_f of some y in Y := H Z^m / 2m Z^m with <r_f, y> != 0 mod m for all f (u = y/m is then a
vertex of the Hadamard arrangement at which all r-forms are non-integral). All arithmetic is in integers, so a
positive answer is an exact certificate that E is shattered, hence V(m) >= m + M.

m = 8: Y (2^8 * 8^4 = 1048576 elements) is enumerated completely (breadth-first search over the columns of H mod 16).
m = 16: y = H z mod 32 with z uniform in (Z/32)^16 is uniform on Y; sampled points give a lower bound for the set of
patterns hit, so a full hit is still a certificate.
These small cases only illustrate Lemma K1 (V(8) >= 24 and V(16) >= 48 already follow from V(4) >= 12 by
superadditivity); Theorem K is asymptotic and does not use this script.
Usage: python3 kl_hadamard_check.py 40   (40 = number of batches of 10^6 sampled points per M for m = 16)
"""
import sys
import numpy as np


def sylvester(m):
    H = np.array([[1]], dtype=np.int64)
    while H.shape[0] < m:
        H = np.block([[H, H], [H, -H]])
    return H


def enumerate_Y(H, mod):
    m = H.shape[0]
    gens = [tuple(int(v) % mod for v in H[:, j]) for j in range(m)]
    start = tuple([0] * m)
    seen = {start}
    frontier = [start]
    while frontier:
        new = []
        for y in frontier:
            for g in gens:
                t = tuple((a + b) % mod for a, b in zip(y, g))
                if t not in seen:
                    seen.add(t)
                    new.append(t)
        frontier = new
    return np.array(sorted(seen), dtype=np.int64)


def patterns_hit(Y, R, m):
    vals = (Y @ R.T) % (2 * m)
    generic = np.all(vals % m != 0, axis=1)
    bits = (vals[generic] >= m).astype(np.int64)
    weights = (1 << np.arange(R.shape[0], dtype=np.int64))
    codes = bits @ weights
    return len(np.unique(codes)), int(generic.sum())


def run_m8():
    m = 8
    H = sylvester(m)
    Y = enumerate_Y(H, 2 * m)
    print("m = 8: |Y| =", len(Y), "(expected 2^m m^(m/2) =", 2 ** m * m ** (m // 2), ")")
    assert len(Y) == 2 ** m * m ** (m // 2)
    for M in (8, 10, 12, 14, 16, 18, 20):
        best = None
        for seed in range(20):
            rng = np.random.default_rng(1000 * M + seed)
            R = rng.choice(np.array([-1, 1], dtype=np.int64), size=(M, m))
            hit, ngen = patterns_hit(Y, R, m)
            if best is None or hit > best[0]:
                best = (hit, seed, ngen)
            if hit == 2 ** M:
                break
        hit, seed, ngen = best
        status = "SHATTERED (certificate)" if hit == 2 ** M else "not certified"
        print("  M = %2d: best of <= 20 random R: %d of 2^M = %d patterns hit (seed %d, %d generic vertices) %s; "
              "|E|/m = %.3f" % (M, hit, 2 ** M, seed, ngen, status, (m + M) / m))
        if hit == 2 ** M:
            rng = np.random.default_rng(1000 * M + seed)
            R = rng.choice(np.array([-1, 1], dtype=np.int64), size=(M, m))
            print("    rows r_f:", [list(map(int, r)) for r in R])


def run_m16(max_batches, Ms, batch=1000000):
    m = 16
    H = sylvester(m)
    print("m = 16: batches of %d uniform points of Y (|Y| = 2^16 16^8), at most %d batches per M" % (batch, max_batches))
    for M in Ms:
        rng = np.random.default_rng(5000 + M)
        R = rng.choice(np.array([-1, 1], dtype=np.int64), size=(M, m))
        seen = np.zeros(2 ** M, dtype=bool)
        weights = (1 << np.arange(M, dtype=np.int64))
        zr = np.random.default_rng(7 + M)
        used = 0
        for _ in range(max_batches):
            Z = zr.integers(0, 2 * m, size=(batch, m), dtype=np.int64)
            Y = (Z @ H.T) % (2 * m)
            vals = (Y @ R.T) % (2 * m)
            generic = np.all(vals % m != 0, axis=1)
            codes = (vals[generic] >= m).astype(np.int64) @ weights
            seen[codes] = True
            used += batch
            if seen.all():
                break
        hit = int(seen.sum())
        status = "SHATTERED (certificate)" if hit == 2 ** M else "not certified"
        print("  M = %2d: %d of 2^M = %d patterns hit after %d sampled points %s; |E|/m = %.3f"
              % (M, hit, 2 ** M, used, status, (m + M) / m))
        if hit == 2 ** M:
            print("    rows r_f:", [list(map(int, r)) for r in R])


if __name__ == "__main__":
    run_m8()
    max_batches = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    run_m16(max_batches, (16, 20, 24))
