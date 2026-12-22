"""Lemma 5.1: frequency of k with p_k/q_k in C_14 and a_{k+1}>=K0, for random digits (Gauss-Kuzmin chain simulated with exact rationals t). Not a proof."""
import random, math
rng = random.Random(1)
def digits(n):                      # continued fraction digits of a random number with enough bits
    from fractions import Fraction
    bits = int(3.5 * n) + 200
    a, b = rng.getrandbits(bits) | 1, 1 << bits
    out = []
    while len(out) < n and a:
        out.append(b // a); a, b = b % a, a
    return out
M = 14; n = 20000
a = digits(n)
for K0 in (10, 100, 1000):
    cnt = tot = 0
    for k in range(200, n - 1):
        ok = a[k] >= K0             # a[k] is a_{k+1}
        tot += 1
        if ok:
            good = all(a[k - 1 - j] <= M * (1 + j) ** 2 for j in range(0, k))
            cnt += good
    print(f"K0={K0}: fraction of k that are good = {cnt/tot:.5f};  1/(K0 log 2) = {1/(K0*math.log(2)):.5f};  lower bound of the proof 1/(32 K0) = {1/(32*K0):.5f}")
