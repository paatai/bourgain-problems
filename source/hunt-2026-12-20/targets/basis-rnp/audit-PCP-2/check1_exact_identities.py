"""
Exact check of (2.2)-(2.4) of PCP-PARTIAL-2.md and of the matrix identities used in (B).
Numbers of the form r*2^{j/2} are kept as pairs: all Haar functions are used in the
UNNORMALISED form H_I = 1_left - 1_right, h_I = 2^{j/2} H_I, so that every integral is rational:
   c_j = 2^{j/2} * int_0^t H_{I_j}
   q_ji = 2^{(i+j)/2} * int_0^t H_{I_j} H_{I_i}
We compare squares, which are rational.
Independent of checks-C/check_haar_lemma.py (not read before this was written).
"""
from fractions import Fraction as Fr
import sys

def H(I, u):
    """value of unnormalised Haar function H_I at the atom u (atom = [u,u+1) 2^{-h})"""
    j, r, h = I
    L = 2 ** (h - j)
    a = r * L
    if not (a <= u < a + L):
        return 0
    return 1 if u < a + L // 2 else -1

def check(h):
    n = 2 ** h
    D = [(j, r, h) for j in range(h) for r in range(2 ** j)]     # order: level, then left to right
    pos = {I: k for k, I in enumerate(D)}
    assert len(D) == n - 1
    # orthonormality of 1, h_I
    for I in D:
        assert sum(H(I, u) for u in range(n)) == 0
        assert Fr(2 ** I[0] * sum(H(I, u) ** 2 for u in range(n)), n) == 1
    for a in range(len(D)):
        for b in range(a):
            assert sum(H(D[a], u) * H(D[b], u) for u in range(n)) == 0
    maxc = Fr(0); maxq = Fr(0); cnt = 0
    for r in range(1, n):
        t = Fr(r, n)
        chain = [I for I in D if I[1] * 2 ** (h - I[0]) < r < (I[1] + 1) * 2 ** (h - I[0])]
        # one for each level 0..s, nested, increasing in the order of D
        lev = [I[0] for I in chain]
        assert lev == list(range(len(chain))) and len(chain) >= 1
        for a in range(1, len(chain)):
            assert chain[a][1] // 2 == chain[a - 1][1]          # nested
            assert pos[chain[a - 1]] < pos[chain[a]]
        S = set(chain)
        # truncation of a basis vector: 1_{[0,t)} * 1 and 1_{[0,t)} h_K for all K in D
        for K in [None] + D:
            f = [1 if K is None else H(K, u) for u in range(n)]
            g = [f[u] if u < r else 0 for u in range(n)]
            jK = 0 if K is None else K[0]
            # coefficient 0
            c0 = Fr(sum(g), n)                                  # times 2^{jK/2}
            if K is None:
                assert c0 == t
            elif K not in S:
                assert c0 == 0
            else:
                assert c0 >= 0
                sq = c0 * c0 * 2 ** jK                          # c_j^2
                assert sq <= Fr(1, 4 * 2 ** jK)                 # c_j <= 2^{-j/2}/2
                maxc = max(maxc, sq * 4 * 2 ** jK)
            for I in D:
                q = Fr(sum(g[u] * H(I, u) for u in range(n)), n)    # times 2^{(jK+jI)/2}
                jI = I[0]
                cnt += 1
                if K is None:
                    if I not in S:
                        assert q == 0
                    else:
                        assert q >= 0 and q * q * 2 ** jI <= Fr(1, 4 * 2 ** jI)
                    continue
                if I not in S or K not in S:
                    # diagonal with theta in {0,1}
                    if I != K:
                        assert q == 0
                    else:
                        assert q * 2 ** jI in (0, 1)
                else:
                    if I == K:
                        assert 0 <= q * 2 ** jI <= 1
                    else:
                        sq = q * q * 2 ** (jI + jK)
                        assert sq <= Fr(1, 4 * 2 ** abs(jI - jK))
                        maxq = max(maxq, sq * 4 * 2 ** abs(jI - jK))
        # (B): 1_J w
    for u in range(n):
        for I in D:
            q = Fr(H(I, u), n)
            inside = I[1] * 2 ** (h - I[0]) <= u < (I[1] + 1) * 2 ** (h - I[0])
            assert (abs(q) == Fr(1, n)) == inside and (q == 0) == (not inside)
    return cnt, float(maxc), float(maxq)

for h in range(1, 7):
    print("h =", h, "entries checked, max c_j^2/(bound^2), max q^2/(bound^2):", check(h)); sys.stdout.flush()

# numerical constants
s = sum
r2 = 2 ** 0.5
print("sum 2^{-j/2}, j>=0      =", 1 / (1 - 1 / r2), "< 3.42")
print("sum 2^{-d/2}, d>=1      =", 1 / r2 / (1 - 1 / r2), "< 2.42")
print("sum 2^{-d/4}, d>=1      =", 2 ** -.25 / (1 - 2 ** -.25), "< 5.29")
print("sum 2^{-3d/4}, d>=1     =", 2 ** -.75 / (1 - 2 ** -.75), "< 1.47")
print("sum_{j<h} 2^{j/2}/2^{h/2} <", 1 / (r2 - 1), "< 2.42; sqrt(2.42) =", 2.42 ** .5)
print("fourth vector: sqrt(3.42/4) =", (3.42 / 4) ** .5, "<= 1")
print("N(b') coefficient: 2+8*2.42 =", 2 + 8 * 2.42, "<= 22; first+second/third H: 1+3.38 =", 1 + .5 * (5.29 + 1.47))
print("(A) total: a_0: 2+4C <= 6C; N: 7+22 = 29; H: 5.  (B): 18C+10 <= 28C. Sum 57C; 34*57 =", 34 * 57)
