"""Isogeny type and [SGV] Proposition 8 (auditor's Issue 2).

[SGV] prove Prop. 8 for groups that are DIRECT products of quasi-simple groups (their assumption (A0)). For a closure that is not
simply connected, H_p can be only a central product, e.g. H_p = SL(2,p) o SL(2,p) for SO(4). The repair in AUDIT-C.md pulls measures
back along iota: G~ -> H with central kernel Z:   mu~(x) = mu(iota(x))/|Z|.  Checked here on G~ = SL(2,5) x SL(2,5) -> G~/{+-(1,1)}:

 (1) ||mu~||_2^2 = ||mu||_2^2/|Z|,  mu~ * nu~ = (mu * nu)~
 (2) for a proper subgroup H~ of G~ the image iota(H~) is proper, and mu~(g H~) <= mu(iota(g) iota(H~))
 (3) H = G~/Z is not isomorphic to a direct product of two non-trivial groups that are quasi-simple: its centre has order 2 while
     each non-abelian normal quasi-simple subgroup SL(2,5) already contains it (so the two factors meet in the centre).
"""
import itertools
import numpy as np

rng = np.random.default_rng(5)
p = 5
EL = [(a, b, c, d) for a, b, c, d in itertools.product(range(p), repeat=4) if (a * d - b * c) % p == 1]
IX = {x: i for i, x in enumerate(EL)}
n = len(EL)
mul1 = np.array([[IX[((a * e + b * g) % p, (a * f + b * h) % p, (c * e + d * g) % p, (c * f + d * h) % p)] for (e, f, g, h) in EL] for (a, b, c, d) in EL])
neg = np.array([IX[tuple(-z % p for z in x)] for x in EL])
one = IX[(1, 0, 0, 1)]
inv1 = np.array([int(np.nonzero(mul1[i] == one)[0][0]) for i in range(n)])

# G~ = pairs, index i*n+j ; Z = {1, (-1,-1)}
Nn = n * n
zed = lambda g: neg[g // n] * n + neg[g % n]
allg = np.arange(Nn)
rep = np.minimum(allg, zed(allg))          # representative of the coset g Z
classes, iota = np.unique(rep, return_inverse=True)
nH = len(classes)
assert nH == Nn // 2


def mulG(g, h):
    return mul1[g // n, h // n] * n + mul1[g % n, h % n]


def conv_G(mu, nu):
    out = np.zeros(Nn)
    for g in np.nonzero(mu)[0]:
        out[mulG(g, allg)] += mu[g] * nu
    return out


def conv_H(mu, nu):
    out = np.zeros(nH)
    for g in np.nonzero(mu)[0]:
        t = iota[mulG(classes[g], classes)]
        np.add.at(out, t, mu[g] * nu)
    return out


pull = lambda mu: mu[iota] / 2.0
err = 0
for trial in range(6):
    mu = np.zeros(nH)
    nu = np.zeros(nH)
    s1, s2 = rng.integers(nH, size=60), rng.integers(nH, size=200)
    mu[s1] += rng.random(60)
    nu[s2] += rng.random(200)
    mu /= mu.sum()
    nu /= nu.sum()
    a, b = conv_G(pull(mu), pull(nu)), pull(conv_H(mu, nu))
    err = max(err, abs(a - b).max(), abs((pull(mu) ** 2).sum() - (mu ** 2).sum() / 2))
print(f"(1) identities hold up to {err:.1e}")
assert err < 1e-14


def closure(gens):
    seen = np.zeros(Nn, dtype=bool)
    front = np.array([one * n + one])
    seen[front] = True
    while len(front):
        new = np.unique(np.concatenate([mulG(g, front) for g in gens]))
        front = new[~seen[new]]
        seen[front] = True
    return np.nonzero(seen)[0]


cnt = prop = 0
sizes = {}
for trial in range(3000):
    r = rng.integers(4)
    if r == 0:
        gens = list(rng.integers(Nn, size=2))
    elif r == 1:                                   # twisted graph {(x, +-c x c^-1)}
        c = rng.integers(n)
        xs = rng.integers(n, size=2)
        gens = [x * n + (mul1[mul1[c, x], inv1[c]] if rng.random() < .7 else neg[mul1[mul1[c, x], inv1[c]]]) for x in xs]
    elif r == 2:                                   # factor and an element of the other factor
        xs = rng.integers(n, size=2)
        gens = [x * n + one for x in xs] + [one * n + rng.integers(n)]
    else:
        gens = [rng.integers(Nn)]
    H = closure([int(g) for g in gens])
    cnt += 1
    if len(H) == Nn:
        continue
    prop += 1
    im = np.unique(iota[H])
    assert len(im) < nH, "image of a proper subgroup is everything"
    mu = rng.random(nH) ** 8
    mu /= mu.sum()
    g = int(rng.integers(Nn))
    lhs = pull(mu)[mulG(g, H)].sum()
    rhs = mu[np.unique(iota[mulG(g, H)])].sum()
    assert lhs <= rhs + 1e-15 and Nn // len(H) <= 2 * (nH // len(im))
    sizes[len(H)] = sizes.get(len(H), 0) + 1
print(f"(2) {cnt} random subgroups, {prop} proper: images are proper, mu~(gH~) <= mu(iota(gH~)), [G~:H~] <= |Z| [H:iota(H~)]")
print(f"    orders of the proper subgroups met: {sorted(sizes)}")
cen = [h for h in range(nH) if all(iota[mulG(classes[h], g)] == iota[mulG(g, classes[h])] for g in [IX[(1, 1, 0, 1)] * n + one, IX[(1, 0, 1, 1)] * n + one, one * n + IX[(1, 1, 0, 1)], one * n + IX[(1, 0, 1, 1)]])]
f1 = {int(iota[x * n + one]) for x in range(n)}
f2 = {int(iota[one * n + x]) for x in range(n)}
print(f"(3) |H|={nH}, |Z(H)|={len(cen)}, images of the two factors have orders {len(f1)}, {len(f2)} and meet in {len(f1 & f2)} elements: central, not direct, product")
assert len(cen) == 2 and len(f1 & f2) == 2
