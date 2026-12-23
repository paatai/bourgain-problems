"""
Audit of BYPRODUCTS-2.md, definition of "k-connected". One core.
(a)  x_eps != 0 for all eps != 0 in {-1,0,1}^k                      (as in BYPRODUCTS-2)
(a') x_eps != 0 for all eps != 0 in {-1,0,1}^k with sigma(eps) = 0   (translation invariant)
(b)  x_eps not in D for sigma(eps) = 1, |eps| >= 3
S1: in F_2^n: (a)+(b) = CHZZ, Remark 1 ("linearly independent"); (a')+(b) = CHZZ, Definition 1 ("affinely independent"), k-1 in place of k.
S2: Definition 1 and Remark 1 of CHZZ are not the same for the same k; shifts by 1 only.
S3: (a)+(b) is not translation invariant, (a')+(b) is.
S4: (a') alone gives ||P||_1 <= 2 and #{x_i+x_j=x_l+x_m} <= 5k^2, also when (a) fails; mu*P = sum e_{x_j}.
"""
import itertools, random, math
from functools import reduce
import numpy as np

random.seed(2); np.random.seed(2)
xor = lambda S: reduce(lambda a, b: a ^ b, S, 0)

def rank_f2(v):
    v = list(v); r = 0
    while v:
        p = v.pop()
        if p:
            r += 1; b = p & -p
            v = [q ^ p if q & b else q for q in v]
    return r

EPS = {k: [e for e in itertools.product((-1, 0, 1), repeat=k)] for k in range(1, 6)}

def conn(D, k, add, zero, aff):
    """k-connected; add(eps, xs) = x_eps; aff: use (a')"""
    D = set(D)
    for xs in itertools.combinations(sorted(D), k):
        ok = True
        for e in EPS[k]:
            if not any(e): continue
            s = sum(e); m = sum(map(abs, e))
            if (s == 0 or not aff) and add(e, xs) == zero: ok = False; break
            if s == 1 and m >= 3 and add(e, xs) in D: ok = False; break
        if ok: return False
    return True

f2 = lambda e, xs: xor(x for a, x in zip(e, xs) if a)

def chzz(D, k, affine):
    """k-affine connected (k+1 vectors b_0..b_k); affine: Definition 1, else Remark 1"""
    D = set(D)
    for bs in itertools.combinations(sorted(D), k + 1):
        r = rank_f2([b ^ bs[0] for b in bs[1:]]) == k if affine else rank_f2(bs) == k + 1
        if r and not any(xor(S) in D for m in range(3, k + 2, 2) for S in itertools.combinations(bs, m)):
            return False
    return True

# S1, S2
c = diff = 0
for n in (2, 3, 4):
    for t in range(200):
        pr = random.choice((.2, .4, .6))
        D = [x for x in range(1 << n) if random.random() < pr]
        for k in (1, 2, 3, 4):
            a, a1 = conn(D, k, f2, 0, False), conn(D, k, f2, 0, True)
            r, d = chzz(D, k - 1, False), chzz(D, k - 1, True)
            assert a == r and a1 == d; c += 1
            diff += (r != d)
            assert (not a1) or a                     # (a')-connected => (a)-connected
            assert (not a) or conn(D, k + 1, f2, 0, True)  # (a)-connected => (a')-connected with k+1
print("S1: both identities hold in", c, "cases")
D = [1, 2, 3]
print("S2: Definition 1 and Remark 1 of CHZZ differ in", diff, "of these cases; example D = {x, y, x+y}, k = 2: Definition 1:",
      chzz(D, 2, True), " Remark 1:", chzz(D, 2, False))

# S3
bad = 0
for (mods, trials) in (((2, 2, 2, 2), 150), ((3, 3, 3), 150), ((13,), 150), ((4, 4), 150), ((2, 9), 150)):
    els = list(itertools.product(*[range(q) for q in mods]))
    zero = tuple(0 for _ in mods)
    ad = lambda e, xs: tuple(sum(a * x[i] for a, x in zip(e, xs)) % q for i, q in enumerate(mods))
    for t in range(trials):
        D = random.sample(els, random.randint(2, 8)); z = random.choice(els)
        D2 = [tuple((a + b) % q for a, b, q in zip(x, z, mods)) for x in D]
        for k in (2, 3):
            assert conn(D, k, ad, zero, True) == conn(D2, k, ad, zero, True)
            bad += conn(D, k, ad, zero, False) != conn(D2, k, ad, zero, False)
print("S3: (a')+(b) is translation invariant in all cases; (a)+(b) changed under a translation in", bad, "cases")
D = [1, 2, 3]; D2 = [x ^ 4 for x in D]
print("    example in F_2^3: D = {x, y, x+y} is 3-connected with (a):", conn(D, 3, f2, 0, False), "; D + z:", conn(D2, 3, f2, 0, False))

# S4
def run(mods, xs):
    k = len(xs); N = int(np.prod(mods))
    ad = lambda e: tuple(sum(a * x[i] for a, x in zip(e, xs)) % q for i, q in enumerate(mods))
    zero = tuple(0 for _ in mods)
    a = all(ad(e) != zero for e in itertools.product((-1, 0, 1), repeat=k) if any(e))
    a1 = all(ad(e) != zero for e in itertools.product((-1, 0, 1), repeat=k) if any(e) and sum(e) == 0)
    if not a1: return None
    P = np.zeros(mods, complex); F = np.zeros(mods, complex); out = set()
    for e in itertools.product((-1, 0, 1), repeat=k):
        if sum(e) == 1:
            m = sum(map(abs, e)); P[ad(e)] += 2 * .5 ** m
            if m >= 3: out.add(ad(e))
    for x in xs: F[x] += 1
    nP = np.mean(abs(np.fft.ifftn(P) * N)); f = np.fft.ifftn(F) * N
    E = round(np.mean(abs(f) ** 4)); n1 = np.mean(abs(f))
    assert nP <= 2 + 1e-9 and E <= 5 * k * k and n1 >= math.sqrt(k / 5)
    nD = None
    if not any(x in out for x in xs):
        ind = np.zeros(mods)
        for y in itertools.product(*[range(q) for q in mods]):
            if y not in out and random.random() < .5: ind[y] = 1
        for x in xs: ind[x] = 1
        assert np.allclose(ind * P, F)
        nD = np.sum(abs(np.fft.fftn(ind))) / N
        assert nD >= math.sqrt(k / 20)
    return a, nP, E / k ** 2, n1 / math.sqrt(k), nD

st = {True: [0, 0, 0, 9, 0], False: [0, 0, 0, 9, 0]}
def note(r):
    if r is None: return
    s = st[r[0]]; s[0] += 1; s[1] = max(s[1], r[1]); s[2] = max(s[2], r[2]); s[3] = min(s[3], r[3]); s[4] += r[4] is not None
for t in range(12):
    for mods, k in (((2,) * 7, 5), ((3,) * 6, 5), ((1021,), 5), ((4,) * 5, 5)):
        xs = [tuple(random.randrange(q) for q in mods) for _ in range(k)]
        note(run(mods, xs))
        # make (a) fail in a way that (a') allows: sigma(eps) != 0
        ys = list(xs)
        if set(mods) == {2}: ys[2] = tuple((a + b) % 2 for a, b in zip(xs[0], xs[1]))
        elif t % 2: ys[1] = tuple(-a % q for a, q in zip(xs[0], mods))
        else: ys[0] = tuple(0 for _ in mods)
        note(run(mods, ys))
print("S4: (a) holds:", st[True][0], "configurations, max||P||_1 = %.3f, max E/k^2 = %.2f, min||f||_1/sqrt k = %.3f, with D: %d" % tuple(st[True][1:]))
print("    only (a') holds:", st[False][0], "configurations, max||P||_1 = %.3f, max E/k^2 = %.2f, min||f||_1/sqrt k = %.3f, with D: %d" % tuple(st[False][1:]))
