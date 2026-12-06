#!/usr/bin/env python3
"""bdfkk-c0 numerics, part 1: exact checks of the line identity and of the BKT identity.

All arithmetic is exact (Python integers).  For a prime p, A subset of F_p and b in F_p^*,
    E(A, bA) = #{(x1, x2, y1, y2) in A x A x bA x bA : x1 + y1 = x2 + y2}
is computed in four independent ways:
  E1  brute force over (a1, a2, a3, a4) in A^4 of  a1 + b*a2 == a3 + b*a4   (only if |A| <= 14);
  E2  from the definition, with the set bA formed explicitly:
      sum_s r(s)^2,  r(s) = #{(x, y) in A x bA : x + y = s};
  E3  point-line incidences: sum_{c in F_p} |l_{b,c} cap (A x A)|^2,  l_{b,c} = {(x, y) : x + b*y = c},
      each |l_{b,c} cap (A x A)| counted by walking along the line (rows y in A, x = c - b*y);
  E4  difference function: sum_d D(d) * D(d / b),  D(d) = #{(a, a') in A^2 : a - a' = d}.
Checked statements:
  (L)   E1 = E2 = E3 = E4 for every tested b;
  (D)   the lines l_{b,c} (b in B, c in F_p) are pairwise distinct as point sets (p = 101 only);
  (S)   sum_{l in L_B} |l cap P| = |B| |A|^2  and  max_{l in L_B} |l cap P| <= |A|;
  (BKT) sum_{b in F_p^*} E(A, bA) = |A|^4 - 2|A|^3 + p |A|^2.
Run:  python3 identity_check.py   (deterministic: fixed random seed).
"""
import random
from math import isqrt

PRIMES = [101, 211, 503, 1009]
SEED = 20261205


def primitive_root(p):
    phi = p - 1
    fac, n, q = [], phi, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, phi // q, p) != 1 for q in fac):
            return g
    raise ValueError


def E_brute(A, b, p):
    cnt = 0
    for a1 in A:
        for a2 in A:
            s = (a1 + b * a2) % p
            for a3 in A:
                for a4 in A:
                    if (a3 + b * a4) % p == s:
                        cnt += 1
    return cnt


def E_sumset(A, b, p):
    bA = {(b * a) % p for a in A}
    assert len(bA) == len(A)
    r = {}
    for x in A:
        for y in bA:
            s = (x + y) % p
            r[s] = r.get(s, 0) + 1
    return sum(v * v for v in r.values())


def line_counts(A, b, p):
    """[|l_{b,c} cap (A x A)| for c in F_p], walking along each line."""
    Aset = set(A)
    out = []
    for c in range(p):
        k = 0
        for y in A:
            if (c - b * y) % p in Aset:
                k += 1
        out.append(k)
    return out


def diff_function(A, p):
    D = [0] * p
    for a in A:
        for a2 in A:
            D[(a - a2) % p] += 1
    return D


def E_diff(D, b, p):
    binv = pow(b, -1, p)
    return sum(D[d] * D[(d * binv) % p] for d in range(p) if D[d])


def test_sets(p, rng):
    g = primitive_root(p)
    r = isqrt(p)
    sets = []
    sets.append(("interval[1..10]", list(range(1, 11))))
    sets.append(("interval[1..sqrt p]", list(range(1, r + 1))))
    sets.append(("interval[1..p/4]", list(range(1, p // 4 + 1))))
    sets.append(("random(12)", rng.sample(range(p), 12)))
    sets.append(("random(sqrt p)", rng.sample(range(p), r)))
    sets.append(("random(p/3)", rng.sample(range(p), p // 3)))
    sets.append(("GP(10)", [pow(g, i, p) for i in range(10)]))
    sets.append(("GP(sqrt p)", [pow(g, i, p) for i in range(r)]))
    divs = [d for d in range(2, p - 1) if (p - 1) % d == 0]
    if divs:
        for d in sorted({min(divs, key=lambda d: abs(d - r)), (p - 1) // 2}):
            h = pow(g, (p - 1) // d, p)
            sets.append(("subgroup(order %d)" % d, sorted({pow(h, i, p) for i in range(d)})))
    sets.append(("AP-union", sorted(set(range(1, r + 1)) | set(range(p // 2, p // 2 + r)))))
    return sets, g


def main():
    rng = random.Random(SEED)
    all_ok = True
    print("p | set | |A| | #b tested | E1=E2=E3=E4 | lines sum/max ok | BKT lhs | BKT rhs | BKT ok")
    for p in PRIMES:
        sets, g = test_sets(p, rng)
        for name, A in sets:
            A = sorted(set(a % p for a in A))
            n = len(A)
            B = sorted(set(rng.sample(range(1, p), 8)) | {1, p - 1, 2, (p + 1) // 2, g})
            D = diff_function(A, p)
            ok_L = True
            ok_S = True
            for b in B:
                e2 = E_sumset(A, b, p)
                lc = line_counts(A, b, p)
                e3 = sum(k * k for k in lc)
                e4 = E_diff(D, b, p)
                vals = [e2, e3, e4]
                if n <= 14:
                    vals.append(E_brute(A, b, p))
                if len(set(vals)) != 1:
                    ok_L = False
                if sum(lc) != n * n or max(lc) > n:
                    ok_S = False
            lhs = sum(E_diff(D, b, p) for b in range(1, p))
            rhs = n ** 4 - 2 * n ** 3 + p * n ** 2
            ok_B = lhs == rhs
            all_ok &= ok_L and ok_S and ok_B
            print(f"{p} | {name} | {n} | {len(B)} | {ok_L} | {ok_S} | {lhs} | {rhs} | {ok_B}")
    p = 101
    B = list(range(1, p))
    lines = set()
    for b in B:
        for c in range(p):
            lines.add(frozenset(((c - b * y) % p, y) for y in range(p)))
    ok_D = len(lines) == len(B) * p
    all_ok &= ok_D
    print(f"(D) p={p}, B=F_p^*: distinct lines l_(b,c) = {len(lines)} = |B| p = {len(B) * p}: {ok_D}")
    print("ALL CHECKS PASSED" if all_ok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
