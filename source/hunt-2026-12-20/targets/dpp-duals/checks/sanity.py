"""Sanity checks (not part of the proof) for the tree norms X_L.

Norm: functions f on {0,1}^L, V_leaf = |f(leaf)|,
      V_s = (V_{s0}+V_{s1})/2 + eta_{|s|+1} |V_{s0}-V_{s1}|/2.
Everything here uses exact rational arithmetic unless the name says 'float'.
"""
from fractions import Fraction as F
import itertools, random, math

def eta(l): return F(1, 4*l)

def norm(f, m, L):
    """f: list of length 2^(L-m) (levels m+1..L), exact"""
    v = [abs(x) for x in f]
    for l in range(L, m, -1):
        e = eta(l)
        v = [(v[2*i]+v[2*i+1])/2 + e*abs(v[2*i]-v[2*i+1])/2 for i in range(len(v)//2)]
    assert len(v) == 1
    return v[0]

def all_tilts_norm(f, m, L):
    """max over extreme admissible measures (brute force), only for tiny L-m"""
    n = L-m
    nodes = [(d, i) for d in range(n) for i in range(2**d)]
    best = F(0)
    for signs in itertools.product((1, -1), repeat=len(nodes)):
        sg = dict(zip(nodes, signs))
        tot = F(0)
        for t in range(2**n):
            p = F(1)
            for d in range(n):
                i = t >> (n-d)
                bit = (t >> (n-d-1)) & 1
                e = eta(m+d+1)*sg[(d, i)]
                p *= (1+e)/2 if bit == 0 else (1-e)/2
            tot += p*abs(f[t])
        best = max(best, tot)
    return best

random.seed(1)
# 1. recursion = sup over admissible measures
for trial in range(60):
    m = random.randint(0, 3); n = random.randint(1, 3)
    f = [F(random.randint(-9, 9)) for _ in range(2**n)]
    assert norm(f, m, m+n) == all_tilts_norm(f, m, m+n)
print("1. recursion equals sup over admissible measures: ok (60 random tests, exact)")

# 2. Lemma 4 : ||f+g|| >= (1-4 eps_m)(||f||+||g||), f,g>=0
def eps2(m, L): return sum((eta(l)**2 for l in range(m+1, L+1)), F(0))
worst = {}
for trial in range(4000):
    m = random.randint(0, 12); n = random.randint(1, 7); L = m+n
    kind = random.random()
    if kind < .3:
        f = [F(random.randint(0, 9)) for _ in range(2**n)]; g = [F(random.randint(0, 9)) for _ in range(2**n)]
    elif kind < .6:
        S = [random.random() < .5 for _ in range(2**n)]
        f = [F(1) if s else F(0) for s in S]; g = [F(0) if s else F(1) for s in S]
    else:   # multiplicative cascades
        def casc():
            v = [F(1)]
            for l in range(n):
                w = []
                for x in v:
                    a = random.choice([F(1), F(1), F(1,2), F(1,4), F(0), F(3,4)])
                    if random.random() < .5: w += [x, x*a]
                    else: w += [x*a, x]
                v = w
            return v
        f, g = casc(), casc()
    A = norm(f, m, L)+norm(g, m, L)
    if A == 0: continue
    loss = 1 - norm([a+b for a, b in zip(f, g)], m, L)/A
    assert loss >= 0
    assert float(loss) <= 4*math.sqrt(float(eps2(m, L))) + 1e-12
    r = float(loss)/math.sqrt(float(eps2(m, L)))
    worst[m] = max(worst.get(m, 0), r)
print("2. Lemma 4: ok (4000 random pairs, exact); largest observed loss/eps_m by m:", {k: round(v, 3) for k, v in sorted(worst.items())})

# 3. Lemma 1(a),(b), combs: y_t = 1_t/||1_t||; || sum a_i y_{c_i} || >= (1-2 eta_1) sum a_i ; every n-set of leaves contains a comb with >= 1+log2 n leaves
def comb_of(leaves, n):
    """leaves: set of ints in [0,2^n); returns a comb"""
    cur = sorted(leaves); comb = []; d = 0
    while len(cur) > 1:
        bit = lambda t: (t >> (n-d-1)) & 1
        A = [t for t in cur if bit(t) == 0]; B = [t for t in cur if bit(t) == 1]
        if A and B:
            small, big = (A, B) if len(A) <= len(B) else (B, A)
            comb.append(random.choice(small)); cur = big
        d += 1
    return comb+cur
for trial in range(400):
    n = random.randint(2, 8)
    k = random.randint(1, 2**n)
    S = random.sample(range(2**n), k)
    C = comb_of(S, n)
    assert len(C) >= 1+math.log2(k)-1e-9
    a = [F(random.randint(0, 9)) for _ in C]
    f = [F(0)]*2**n
    one = [F(0)]*2**n; one[0] = F(1); c0 = norm(one, 0, n)
    for ai, ci in zip(a, C): f[ci] += ai/c0
    assert norm(f, 0, n) >= (1-2*eta(1))*sum(a)
print("3. Lemma 1(a),(b), combs: ok (400 random tests, exact)")

# 4. Lemma 2, law of large numbers (float): E || (1/n) sum y_{t_i} || for i.i.d. uniform leaves, L large
def norm_float_leaves(cnt, L):
    """cnt: dict leaf(int)->multiplicity ; normalised so that ||y_t||=1"""
    v = {t: float(c) for t, c in cnt.items()}
    for l in range(L, 0, -1):
        e = 1/(4*l); w = {}
        for t, x in v.items():
            p = t >> 1
            w.setdefault(p, []).append(x)
        v = {p: (xs[0] if len(xs) == 1 else sum(xs)-2*e/(1+e)*min(xs)) for p, xs in w.items()}
    return v[0]
L = 60
for n in (1, 10, 100, 1000, 10000, 100000):
    reps = 3 if n >= 10000 else 20
    s = 0
    for _ in range(reps):
        cnt = {}
        for _ in range(n):
            t = random.getrandbits(L); cnt[t] = cnt.get(t, 0)+1
        s += norm_float_leaves(cnt, L)/n
    m = int(.5*math.log2(n)) if n > 1 else 0
    Pi = math.prod(1+1/(4*l) for l in range(1, m+1))
    print("4. n=%7d  mean ||avg|| = %.4f   bound 2/Pi_m = %.4f" % (n, s/reps, 2/Pi))
