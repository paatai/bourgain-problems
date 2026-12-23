# Second audit of Theorem U: Fact 1.1, Lemma 1.2, Lemma 1.3 by brute force.
import math, random, numpy as np
from u1_weyl_sup import digits_of, Mclass
random.seed(5)
def conv(d):
    P, Q = [0], [1]; p0, q0, p1, q1 = 1, 0, 0, 1
    for a in d: p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0; P.append(p1); Q.append(q1)
    return P, Q
bad = 0; tot = 0
for q in range(2, 260):                                         # Fact 1.1, both expansions
    for p in range(1, q):
        if math.gcd(p, q) > 1: continue
        d = digits_of(p, q)
        for e in ([d] + ([d[:-1] + [d[-1] - 1, 1]] if d[-1] >= 2 else [])):
            P, Q = conv(e); assert Q[-1] == q
            r = np.arange(1, q) * p % q; r = np.minimum(r, q - r); m = np.minimum.accumulate(r)
            for i in range(len(e)):
                n = Q[i + 1] - 1
                if n >= 1: tot += 1; bad += 2 * Q[i + 1] * int(m[n - 1]) < q
print("Fact 1.1: %d cases (all p/q with q < 260, both expansions, all i), violations: %d" % (tot, bad))
worst = {}; w3 = 0; ncase = 0
for _ in range(4000):
    q = random.choice([random.randint(1, 60), random.randint(60, 3000)]); p = 0
    if q > 1:
        while math.gcd(p, q) > 1 or p == 0: p = random.randrange(1, q)
    d = digits_of(p, q)
    if d and d[-1] >= 2 and max([a / (1 + j)**2 for j, a in enumerate(reversed(d))]) > Mclass(d): d = d[:-1] + [d[-1] - 1, 1]       # the expansion that gives the smaller M
    P, Q = conv(d); eta = random.choice([1/64, 1/64, 1e-3]); al = p / q + eta / q**2
    L = random.choice([random.randint(1, 8 * q + 1), min(8*q+1, random.choice(Q)), min(8*q+1, max(1, random.choice(Q) - 1)), 8 * q + 1]); s = random.randint(-4 * q, 4 * q + 1 - L)
    i = max(j for j in range(len(Q)) if Q[j] <= L); a = 1 if L >= q else 1 + d[i]
    x = np.sort(np.array([(h * p % q) / q + h * eta / q**2 for h in range(s, s + L)]) % 1.); De = min(.5, 2**random.uniform(0, math.log2(L) if L > 1 else 0) / L); De = random.choice([1 / L, De])
    y = np.concatenate([x, x + 1, x + 2]); cnt = (np.searchsorted(y, x + 2 * De + 1e-15, side='right') - np.arange(L)).max() if De < .5 else L      # best window of length 2 Delta over all shifts gamma
    cnt = min(cnt, L); ncase += 1; v = cnt / (a * L * De); key = "L >= q" if L >= q else "L < q"
    if v > worst.get(key, (0,))[0]: worst[key] = (v, p, q, L, De * L, int(cnt), a)
    M = max([a / (1 + j)**2 for j, a in enumerate(reversed(d))] + [1.])
    if L < q: w3 = max(w3, a / (M * (1 + math.log(q / L))**2))
print("Lemma 1.2: %d random cases, sup over gamma; largest count/(a(L) L Delta): %s" % (ncase, worst)); print("Lemma 1.3: largest a(L)/(M Lambda(L)^2) = %.3f (claimed <= 6)" % w3)
