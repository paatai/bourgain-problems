"""Referee check of Lemma B in exact arithmetic (no floating point for the coefficients).

The products g_1, g_2 are expanded from the definitions of cos and sin, with coefficients in Z[i][kappa/2].
A coefficient is stored as {power r of (kappa/2) : (re, im)} with integers re, im.  Independent of the closed
formula used in the claim.
"""
import sys
import numpy as np


def add(d, k, r, z):
    e = d.setdefault(k, {})
    a = e.get(r, (0, 0))
    e[r] = (a[0] + z[0], a[1] + z[1])
    if e[r] == (0, 0):
        del e[r]
        if not e:
            del d[k]


def mul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def product(n, base, plus, minus):
    """prod_j (1 + (kappa/2)(plus e^{i b^j x} + minus e^{-i b^j x}))"""
    d = {0: {0: (1, 0)}}
    for j in range(1, n + 1):
        new = {}
        for k, e in d.items():
            for r, z in e.items():
                add(new, k, r, z)
                add(new, k + base ** j, r + 1, mul(z, plus))
                add(new, k - base ** j, r + 1, mul(z, minus))
        d = new
    return d


def rho(n, base):
    # cos y = (e^{iy}+e^{-iy})/2 ; sin y = (e^{iy}-e^{-iy})/(2i) = (-i/2)e^{iy} + (i/2)e^{-iy}
    g1 = product(n, base, (1, 0), (1, 0))
    g2 = product(n, base, (0, -1), (0, 1))
    out = {}
    for k, e in g1.items():
        for r, z in e.items():
            add(out, k, r, z)
    for k, e in g2.items():
        for r, z in e.items():
            add(out, k, r, mul((0, -1), z))
    add(out, 0, 0, (-1, 1))          # minus (1 - i)
    return g1, g2, out


for base in (4, 3):
    for n in range(1, 10):
        g1, g2, R = rho(n, base)
        D = sum(base ** j for j in range(1, n + 1))
        assert len(g1) == 3 ** n and len(g2) == 3 ** n          # unique representations
        assert max(map(abs, g1)) == D
        assert 0 not in R                                       # rhohat(0) = 0
        for j in range(1, n + 1):
            assert base ** j not in R                           # rhohat(b^j) = 0
            assert R[-base ** j] == {1: (2, 0)}                 # rhohat(-b^j) = 2 (kappa/2) = kappa
        worst = 0
        rest = 0
        for k, e in R.items():
            assert len(e) == 1                                  # one monomial c (kappa/2)^r
            (r, z), = e.items()
            c2 = z[0] ** 2 + z[1] ** 2
            assert c2 <= 4
            if k >= 0:
                assert r >= 2
                if r == 2:
                    worst = max(worst, c2)
            if k < 0 and -k not in [base ** j for j in range(1, n + 1)]:
                assert r >= 2
                rest = max(rest, c2 if r == 2 else 0)
        # so |rhohat(k)| <= 2 (kappa/2)^2 = kappa^2/2 for k >= 0 (kappa <= 1); exact value sqrt(worst) kappa^2/4
        print(f"base {base} n={n}: 3^n={3**n} distinct frequencies, degree D={D}, #supp rhohat={len(R)}, "
              f"#supp in k>=0: {sum(1 for k in R if k >= 0)}, "
              f"max_(k>=0)|rhohat| = sqrt({worst}) * kappa^2/4, all assertions hold")

# L^1 norm of rho and of the Riesz products, plain quadrature
for n in range(1, 10):
    D = sum(4 ** j for j in range(1, n + 1))
    M = 8 * D
    kap = n ** -0.25
    x = 2 * np.pi * np.arange(M) / M
    a = np.ones(M)
    b = np.ones(M)
    for j in range(1, n + 1):
        a *= 1 + kap * np.cos(4 ** j * x)
        b *= 1 + kap * np.sin(4 ** j * x)
    r = a - 1j * b - (1 - 1j)
    print(f"n={n}: kappa={kap:.4f} min g1={a.min():.2e} min g2={b.min():.2e} mean g1={a.mean():.12f} "
          f"||rho||_1={np.abs(r).mean():.4f} (claim <= 4, sharp trivial bound 2+sqrt2={2+2**.5:.4f})")
    sys.stdout.flush()
