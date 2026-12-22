#!/usr/bin/env python3
"""psi(0)^{-2} = 1+F(E) (Lemma 1 of CONSTRUCTOR4) on random finite matrices with 60 digits (part D of algebra.py had one
case out of 1800 outside a relative tolerance 1e-6 in double precision: psi(0)^2 ~ 1e-12, ill-conditioned)."""
import random
import mpmath as mp
mp.mp.dps = 60
random.seed(7)
worst = mp.mpf(0)
small = mp.mpf(1)
for trial in range(60):
    L, c = 9, 4
    eps = mp.mpf(random.uniform(0.02, 1.5)) * random.choice([-1, 1])
    V = [mp.mpf(random.uniform(-1, 1)) for _ in range(L)]
    H = mp.matrix(L, L)
    for i in range(L):
        H[i, i] = V[i]
        if i:
            H[i, i - 1] = H[i - 1, i] = eps
    oth = [i for i in range(L) if i != c]
    Hp = mp.matrix(L - 1, L - 1)
    for a, i in enumerate(oth):
        for b, j in enumerate(oth):
            Hp[a, b] = H[i, j]
    E, U = mp.eigsy(H)
    ep, up = mp.eigsy(Hp)
    chi = [mp.mpf(1 if i in (c - 1, c + 1) else 0) for i in oth]
    for j in range(L):
        F = eps**2 * sum((sum(up[a, k] * chi[a] for a in range(L - 1)))**2 / (ep[k] - E[j])**2 for k in range(L - 1))
        r = abs(U[c, j]**2 * (1 + F) - 1)
        worst = max(worst, r)
        small = min(small, U[c, j]**2)
print('540 eigenpairs, smallest psi(0)^2 =', mp.nstr(small, 5), '; max |psi(0)^2 (1+F(E)) - 1| =', mp.nstr(worst, 5))
assert worst < mp.mpf(10)**-25
print('OK')
