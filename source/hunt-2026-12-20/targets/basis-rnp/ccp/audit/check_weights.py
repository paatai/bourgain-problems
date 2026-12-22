"""Section 2 of the note `second.tex` with a general weight w^k (1 < w < 2) in place of (3/2)^k.
Own code of the auditor.  Only for the optional remark on the dimension of G.

f = x_0 + sum_I w^{k(I)} h_I x_I,  x_I = (2/w)^{k(I)} int h_I f.

Part 1 (exact, rational w): the matrix of the truncation f -> 1_[0,t) f in the coefficients (x_0, x_I) is computed
from the definition for all cuts, r <= RMAX, and compared with the bounds that replace (2.12) of the note:
   column x_0 -> x_{I_i}:   (2/w)^i c_i in [0, w^{-i}/2]
   row x_{I_i} -> x_0:      w^i c_i in [0, (w/2)^i/2]
   diagonal in [0,1];  d-th upper diagonal <= (w/2)^d/2;  d-th lower diagonal <= w^{-d}/2;  all other entries 0.
Part 2: the resulting constants
   A(w,C) = 2 + C w/(w-1) + 2/(2-w) + 2w/(2-w) + 2/(w-1)     (truncations; without the factor (1+eta)^3)
   |Lambda(1_Q x)| <= 2Cw/(2-w) w^{-r} |x|                      (atoms)
   condition for r: (w/sqrt2)^r >= 200 C w D^a/(2-w)            (a = 1: Auerbach basis; a = 1/2: John's ellipsoid)
   bc(G) <= A(w,C) (1+eta)^4 + 2.01*2.03,  dim G = 2^r D.
"""
from fractions import Fraction as Fr
from math import log, sqrt

RMAX = 5
bad = 0
entries = 0
for w in (Fr(3, 2), Fr(5, 3), Fr(37, 22), Fr(7, 4)):
    for r in range(1, RMAX + 1):
        n = 2 ** r
        Is = [(k, q) for k in range(r) for q in range(2 ** k)]

        def h(I):
            k, q = I
            s = n >> k
            return [0 if not q * s <= c < (q + 1) * s else (1 if c < q * s + s // 2 else -1) for c in range(n)]

        fun = {I: h(I) for I in Is}
        one = [1] * n
        for t in range(1, n):
            chain = {I: I[0] for I in Is if I[1] * (n >> I[0]) < t < (I[1] + 1) * (n >> I[0])}

            def ip(a, b):
                return Fr(sum(x * y for x, y in zip(a[:t], b[:t])), n)

            bad += not 0 <= ip(one, one) <= 1
            for I in Is:
                i = I[0]
                col = (2 / w) ** i * ip(fun[I], one)
                row = w ** i * ip(fun[I], one)
                if I in chain:
                    bad += not 0 <= col <= Fr(1, 2) / w ** i
                    bad += not 0 <= row <= Fr(1, 2) * (w / 2) ** i
                else:
                    bad += col != 0
                for K in Is:
                    j = K[0]
                    v = (2 / w) ** i * w ** j * ip(fun[I], fun[K])
                    entries += 1
                    if I == K:
                        bad += not 0 <= v <= 1
                        if I not in chain:
                            bad += v not in (0, 1)
                    elif I in chain and K in chain:
                        d = j - i
                        bad += abs(v) > (Fr(1, 2) * (w / 2) ** d if d > 0 else Fr(1, 2) / w ** (-d))
                    else:
                        bad += v != 0
            # atoms: coefficients of 1_Q x
        for c in range(n):
            for I in Is:
                v = (2 / w) ** I[0] * Fr(fun[I][c], n)
                inside = I[1] == c >> (r - I[0])
                bad += abs(v) != ((2 / w) ** I[0] * Fr(1, n) if inside else 0)
        for C in (1, 2, 10):
            s = Fr(1, n) * (1 + 2 * C * sum((2 / w) ** k for k in range(r)))
            bad += s > 2 * C * w / (2 - w) / w ** r
print("Part 1: entries compared %d, violations %d" % (entries, bad))

print("Part 2 (C = 1; for C >= 1 multiply the columns A and bc(G) by C)")
eta = 0.01
print("   w         A(w,1)   bc(G) <=   atom const   exponent p    dim G <= 2 (c C)^p D^(1+p) (Auerbach), c   John: D^(1+p/2)")
for name, w in (("3/2", 1.5), ("1.6", 1.6), ("5/3", 5 / 3), ("2^(3/4)", 2 ** 0.75), ("1.75", 1.75), ("1.9", 1.9)):
    A = 2 + w / (w - 1) + 2 / (2 - w) + 2 * w / (2 - w) + 2 / (w - 1)
    K = A * (1 + eta) ** 4 + 2.01 * 2.03
    p = log(2) / log(w / sqrt(2))
    c = 200 * w / (2 - w)
    print("   %-8s %8.3f  %8.3f   %8.3f     %7.3f      c = %8.1f, D^%.2f                               D^%.2f"
          % (name, A, K, 2 * w / (2 - w), p, c, 1 + p, 1 + p / 2))
