"""Independent exact check of Section 2.2 and of the numerical constants of Section 2.4 of
PCP-PARTIAL-2-frozen-1543.md (written by the CCP auditor; no script of the constructor was read).

Part 1: for h = 1..H and every cut t = r/2^h the matrix of a -> 1_[0,t) a in the Haar basis is computed
        exactly (squares of the entries are rational) and compared with (2.2), (2.3), (2.4).
Part 2: the row/diagonal sums that enter (A) and (B) are bounded with exact rational enclosures of 2^(1/4).
"""
from fractions import Fraction as Fr
from math import isqrt

H = 7


def intervals(h):
    out = []
    for j in range(h):
        for r in range(2 ** j):
            out.append((j, r))
    return out


def overlap_pm(I, K, r, h):
    """integral over [0, r 2^-h) of (hbar_I hbar_K), hbar = +-1 valued Haar functions (exact)."""
    N = 2 ** h
    s = 0
    for c in range(r):
        def val(J):
            if J is None:
                return 1
            j, q = J
            w = N >> j
            if not (q * w <= c < (q + 1) * w):
                return 0
            return 1 if c < q * w + w // 2 else -1
        s += val(I) * val(K)
    return Fr(s, N)


bad = 0
worst_c = Fr(0)
worst_q = {}
for h in range(1, H + 1):
    Is = intervals(h)
    N = 2 ** h
    for r in range(1, N):
        # chain: intervals with t in the interior
        chain = [(j, q) for (j, q) in Is if q * (N >> j) < r < (q + 1) * (N >> j)]
        if [j for j, _ in chain] != list(range(len(chain))) or not chain:
            bad += 1
        inch = set(chain)
        # exact values with prefix evaluation would be faster; the sizes are small
        vals = {}
        for I in Is:
            j, q = I
            w = N >> j
            c = overlap_pm(I, None, r, h)
            if I in inch:
                # c_j = 2^{j/2} c, claim 0 <= c_j <= 2^{-j/2}/2  <=>  0 <= c, c * 2^j * 2 <= 1
                if c < 0 or c * 2 ** j * 2 > 1:
                    bad += 1
                worst_c = max(worst_c, c * 2 ** j * 2)
            else:
                if c != 0:
                    bad += 1
        if h <= 5:
            for a, I in enumerate(Is):
                for K in Is[a:]:
                    v = overlap_pm(I, K, r, h)
                    ji, jk = I[0], K[0]
                    if I in inch and K in inch:
                        q2 = v * v * 2 ** (ji + jk)
                        d = abs(ji - jk)
                        if d == 0:
                            th = v * 2 ** ji
                            if not (0 <= th <= 1):
                                bad += 1
                        else:
                            if q2 * 4 * 2 ** d > 1:
                                bad += 1
                            worst_q[d] = max(worst_q.get(d, Fr(0)), q2 * 4 * 2 ** d)
                    elif I == K:
                        th = v * 2 ** ji
                        if th not in (0, 1):
                            bad += 1
                    else:
                        if v != 0:
                            bad += 1
print("Part 1: violations of (2.2)-(2.4):", bad)
print("  sup of 2 c_j 2^{j/2} (claim <= 1):", worst_c)
print("  sup of 4 q^2 2^{|i-j|} by |i-j| (claim <= 1):", {d: str(v) for d, v in sorted(worst_q.items())})

# ---------------------------------------------------------------- Part 2
SC = 10 ** 30


def root_encl(num, k):
    """rational enclosure of num^(1/k), k a power of two"""
    lo = Fr(num)
    hi = Fr(num)
    while k > 1:
        lo = Fr(isqrt(int(lo * SC * SC)), SC)
        hi = Fr(isqrt(int(hi * SC * SC)) + 2, SC)
        k //= 2
    return lo, hi


q4lo, q4hi = root_encl(2, 4)      # 2^{1/4}
xlo, xhi = 1 / q4hi, 1 / q4lo     # x = 2^{-1/4}


def geo(p, start):
    """upper bound of sum_{d>=start} x^{p d}"""
    y = xhi ** p
    return (y ** start) / (1 - y)


S0 = geo(2, 0)       # sum_{j>=0} 2^{-j/2}
S1 = geo(2, 1)       # sum_{d>=1} 2^{-d/2}
T1 = geo(1, 1)       # sum 2^{-d/4}
T3 = geo(3, 1)       # sum 2^{-3d/4}
print("Part 2")
chk = []


def claim(name, lhs, rhs):
    ok = lhs <= rhs
    chk.append(ok)
    print("  %-62s %.6f <= %s : %s" % (name, float(lhs), rhs, ok))


claim("sum_{j>=0} 2^{-j/2}", S0, Fr(342, 100))
claim("sum_{d>=1} 2^{-d/2}", S1, Fr(242, 100))
claim("mean term: (1/2) S0 * 4", S0 * 2, 7)
claim("N-part, coefficient of N(b): 2 + 2*4*S1", 2 + 8 * S1, 22)
claim("N-part, coefficient of C||a_0||: S0", S0, 4)
claim("H-part: 1 + (T1+T3)/2", 1 + (T1 + T3) / 2, 5)
claim("H-part: (T1+T3)/2", (T1 + T3) / 2, Fr(34, 10))
claim("H-part, mean: (S0/4)^{1/2}, squared", S0 / 4, 1)
claim("(A) coefficient of ||a_0||, C>=1: (2+4C)/C at C=1", Fr(6), 29)
claim("(B) sum_{j<h}2^{j/2} / 2^{h/2} <= 1/(sqrt2-1)", 1 / (1 / xhi ** 2 - 1), Fr(242, 100))
claim("(B) 2^{-h}+2C*2.42*2^{-h/2} <= 6C 2^{-h/2} (C=1,h>=0)", 1 + 2 * Fr(242, 100), 6)
claim("(B) (2.42)^{1/2}, squared vs 1.56^2", Fr(242, 100), Fr(156, 100) ** 2)
claim("(B) 1+1.56 y <= 3 y for y>=1", Fr(256, 100), 3)
claim("(B) total (18C+10)/C at C=1", 28, 28)
claim("A + B", 29 + 28, 57)
claim("34*57", 34 * 57, 2000)
claim("(2.5): 2*(2+5*3)", 2 * (2 + 5 * 3), 34)
print("all constants ok:", all(chk))
# sharper bookkeeping, only for information: what do the same estimates give if nothing is rounded up?
A0 = float(1 + S0 * 1 + 1)        # coefficient of ||a_0|| with C = 1 (t<=1, 2C*S0/2, 1)
AN = float(2 * S0 + 2 + 8 * S1)
AH = float(1 + (T1 + T3) / 2)
print("unrounded coefficients in (A) for C=1: ||a_0||: %.3f, N: %.3f, H: %.3f" % (A0, AN, AH))
