"""Auditor A, Lemma 5.1: k such that p_k/q_k is in C_14 and q_k^2 |alpha - p_k/q_k| < 1/K0, for random alpha with 60000 bits (exact integers).
The condition on alpha - p_k/q_k is tested directly, not through a_{k+1}.  Also the reduction alpha -> -alpha: p/q in C_M implies (q-p)/q in C_{M+1} (random check)."""
import random, math
rng = random.Random(4); M = 14
def cf(a, b):
    o = []
    while a: o.append(b // a); a, b = b % a, a
    return o
B = 60000; tot = 0; cnt = {10: 0, 100: 0, 1000: 0}; largest_gap = {10: 0, 100: 0, 1000: 0}; b_bad = 0; r1 = 0
for rep in range(3):
    N = rng.getrandbits(B) | 1; D = 1 << B; a = cf(N, D); K = int(.45 * len(a)); p0, q0, p1, q1 = 1, 0, 0, 1; last = {k: 0 for k in cnt}
    for k in range(1, K):
        c = a[k - 1]; p0, q0, p1, q1 = p1, q1, c * p1 + p0, c * q1 + q0       # p1/q1 = p_k/q_k
        good = all(a[k - 1 - j] <= M * (1 + j)**2 for j in range(min(k, 4000))); tot += 1; b_bad += not good; d = abs(N * q1 - p1 * D) * q1      # q_k^2 |alpha - p_k/q_k| = d / D
        for K0 in cnt:
            if good and d * K0 < D: cnt[K0] += 1; largest_gap[K0] = max(largest_gap[K0], k - last[K0]); last[K0] = k
print("convergents tested: %d; not in C_14: %.4f (bound of the proof: %.3f)" % (tot, b_bad / tot, 4 * math.pi**2 / (6 * M)))
for K0 in cnt: print("K0 = %4d: share of good k = %.5f, 1/(K0 log 2) = %.5f, bound of the proof 1/(32 K0) = %.5f, longest waiting time %d" % (K0, cnt[K0] / tot, 1 / (K0 * math.log(2)), 1 / (32 * K0), largest_gap[K0]))
bad = 0; n = 0
def need(d): return max(d[len(d) - 1 - j] / (1 + j)**2 for j in range(len(d)))
def best(p, q):         # smallest M over the two expansions
    d = cf(p, q); alt = d[:-1] + [d[-1] - 1, 1] if d[-1] > 1 else d
    return min(need(d), need(alt))
for i in range(200000):
    q = rng.randrange(2, 5000); p = rng.randrange(1, q)
    if math.gcd(p, q) > 1: continue
    n += 1; bad += best(q - p, q) > best(p, q) + 1 + 1e-12
print("reduction alpha -> -alpha: %d random p/q, violations of M -> M+1: %d" % (n, bad))
