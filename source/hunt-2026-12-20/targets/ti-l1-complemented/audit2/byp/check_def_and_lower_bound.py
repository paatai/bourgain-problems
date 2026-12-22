"""
Audit of BYPRODUCTS-2.md, Theorem C. One core.
T1: in F_2^n the definition "k-connected" is the definition of CHZZ (Remark 1) with k-1 in place of k.
T2: second part of Theorem C in finite abelian groups: for x_1..x_k with (a)
      energy  E = #{x_i+x_j = x_l+x_m} <= 5k^2 - 4k,   ||sum e_{x_j}||_1 >= sqrt(k/5),   ||P||_1 <= 2,
    and for D with (a), (b):  mu * P = sum e_{x_j} when mu^ = 1_D, and ||1_D||_A >= sqrt(k/20).
"""
import itertools, random, math
import numpy as np

random.seed(1); np.random.seed(1)

# ---------- T1
def k_conn_byprod_F2(D, k):
    D = set(D)
    for xs in itertools.permutations(sorted(D), k) if k <= 2 else itertools.combinations(sorted(D), k):
        ok = True
        for eps in itertools.product((-1, 0, 1), repeat=k):
            if not any(eps):
                continue
            s = 0
            for e, x in zip(eps, xs):
                if e: s ^= x
            if s == 0: ok = False; break
            if sum(eps) == 1 and sum(map(abs, eps)) >= 3 and s in D: ok = False; break
        if ok: return False
    return True

def rank_f2(v):
    v = list(v); r = 0
    while v:
        p = v.pop()
        if p:
            r += 1; b = p & -p
            v = [q ^ p if q & b else q for q in v]
    return r

def affine_conn_chzz(D, k):
    """for all linearly independent b_0..b_k in D there is S, |S|>1 odd, with sum in D"""
    D = set(D)
    for bs in itertools.combinations(sorted(D), k + 1):
        if rank_f2(bs) < k + 1: continue
        if not any(__import__('functools').reduce(lambda a, b: a ^ b, S) in D
                   for m in range(3, k + 2, 2) for S in itertools.combinations(bs, m)):
            return False
    return True

cnt = 0
for n in (2, 3, 4):
    N = 1 << n
    for t in range(150):
        D = [x for x in range(N) if random.random() < random.choice((.2, .4, .6))]
        for k in (1, 2, 3, 4):
            a = k_conn_byprod_F2(D, k); b = affine_conn_chzz(D, k - 1)
            assert a == b, (n, D, k, a, b); cnt += 1
print("T1: definitions agree (k-connected = (k-1)-affine connected) in", cnt, "cases")

# ---------- T2
class Grp:
    def __init__(s, mods):
        s.m = tuple(mods); s.N = int(np.prod(mods))
    def rnd(s): return tuple(random.randrange(q) for q in s.m)
    def comb(s, eps, xs):
        return tuple(sum(e * x[i] for e, x in zip(eps, xs)) % q for i, q in enumerate(s.m))
    def delta(s, d):
        a = np.zeros(s.m, complex)
        for x, c in d.items(): a[x] += c
        return a
    def func(s, d):  # function on the dual group with Fourier coefficients d
        return np.fft.ifftn(s.delta(d)) * s.N

def cond_a(G, xs):
    z = tuple(0 for _ in G.m)
    # equivalent: all subset sums are different
    S = {z}
    for x in xs:
        T = {tuple((a + b) % q for a, b, q in zip(s, x, G.m)) for s in S}
        if S & T: return False
        S |= T
    return True

worst = [9e9, 0, 0, 9e9]
tests = 0
for mods, k in (((3,)*6, 5), ((3,)*7, 6), ((2,)*8, 7), ((4, 4, 4, 4), 6), ((729,), 6), ((1021,), 7), ((2, 3, 5, 7, 4), 6), ((3, 3, 3, 9, 9), 6)):
    G = Grp(mods); got = 0; tries = 0
    while got < 6 and tries < 40000:
        tries += 1
        xs = [G.rnd() for _ in range(k)]
        if not cond_a(G, xs): continue
        got += 1; tests += 1
        f = G.func({x: 1 for x in xs})
        n1, n2, n4 = [np.mean(abs(f) ** p) for p in (1, 2, 4)]
        E = round(n4)
        assert abs(n2 - k) < 1e-8 and E <= 5 * k * k - 4 * k
        assert n1 >= math.sqrt(k / 5) - 1e-9
        P = {}; sums = {}
        for eps in itertools.product((-1, 0, 1), repeat=k):
            if sum(eps) == 1:
                y = G.comb(eps, xs); m = sum(map(abs, eps))
                P[y] = P.get(y, 0) + 2 * 0.5 ** m
                if m >= 3: sums[y] = 1
        p = G.func(P); nP = np.mean(abs(p)); assert nP <= 2 + 1e-9
        worst[0] = min(worst[0], n1 / math.sqrt(k)); worst[1] = max(worst[1], E / k ** 2); worst[2] = max(worst[2], nP)
        # D contains the x_j and no x_eps with sigma=1, |eps|>=3 (possible iff no x_j is such a sum)
        if any(x in sums for x in xs): continue
        ind = np.zeros(G.m)
        for y in itertools.product(*[range(q) for q in G.m]):
            if y not in sums and random.random() < 0.5: ind[y] = 1
        for x in xs: ind[x] = 1
        prod = ind * G.delta(P)
        assert np.allclose(prod, G.delta({x: 1 for x in xs}))
        normD = np.sum(abs(np.fft.fftn(ind))) / G.N
        assert normD >= math.sqrt(k / 20)
        worst[3] = min(worst[3], normD / math.sqrt(k))
print("T2:", tests, "configurations; min ||f||_1/sqrt k = %.3f (bound %.3f), max E/k^2 = %.3f (bound 5), max ||P||_1 = %.3f (bound 2), min ||1_D||/sqrt k = %.3f (bound %.3f)"
      % (worst[0], 1 / math.sqrt(5), worst[1], worst[2], worst[3], 1 / math.sqrt(20)))

# an extremal type for the energy: 2x_i = x_l + x_m really occurs under (a)
G = Grp((1021,)); best = 0
for t in range(20000):
    k = 5; xs = [G.rnd() for _ in range(2)]
    a, d = xs[0][0], xs[1][0]
    ys = [(a,), ((a + d) % 1021,), ((a - d) % 1021,)] + [G.rnd() for _ in range(k - 3)]
    if len(set(ys)) == k and cond_a(G, ys):
        E = round(np.mean(abs(G.func({y: 1 for y in ys})) ** 4)); best = max(best, E)
print("T2b: energy with a solution 2x_1 = x_2 + x_3, k = 5:", best, "> 2k^2-k =", 45, ": so the count 5k^2 needs the cases with a double element")
