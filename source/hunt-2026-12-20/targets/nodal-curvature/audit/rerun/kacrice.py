"""Code check: mean of K_phi over random spherical harmonics (standard Gaussian in the eigenspace) against the exact Kac-Rice value
      E[K_phi] = sqrt(2) * sqrt((l-1) l (l+1) (l+2)).
Derivation: on phi = 0 the Hessian is traceless with entries a, b of variance E(E-2)/8 (Bochner: int |Hess|^2 = E^2 - E for int phi^2 = 1),
independent of grad phi; |k_g| |grad phi| = |Hess(T,T)|, so the density is E|a| p_phi(0) = sqrt(E(E-2))/(2 sqrt(2) pi); multiply by 4 pi.
"""
import numpy as np
from math import pi, sqrt
from sphere import Y, mlen
from contour_tv import zero_set_tv

rng = np.random.default_rng(7)
for l, reps in ((3, 60), (6, 60), (10, 40)):
    ks = []
    for r in range(reps):
        # Pbar is normalised so that Pbar cos(m phi), Pbar sin(m phi) have equal L2 norms for m >= 1; for m = 0 the norm is larger by sqrt 2
        a = rng.normal(size=l + 1); b = rng.normal(size=l + 1); a[0] /= sqrt(2)
        y = Y(l, a, b)
        nt = 30 * l; nph = 2 * nt; d = 1e-5; o = 0.1234 * 2 * pi / nph
        ths = d + (pi - 2 * d) / nt * np.arange(nt + 1); phs = o + 2 * pi / nph * np.arange(nph + 1)
        m = np.arange(l + 1)[:, None]
        Cm = y.a[:, None] * np.cos(m * phs) + y.b[:, None] * np.sin(m * phs)
        gv = lambda i0, i1: y.legendre(ths[i0:i1 + 1])[:l + 1].T @ Cm
        ks.append(zero_set_tv(y, y.normal, d, pi - d, o, o + 2 * pi, nt, nph, metric_len=mlen, gridvals=gv, maxdepth=4)[:2])
    ks = np.array(ks)
    ex = sqrt(2) * sqrt((l - 1) * l * (l + 1) * (l + 2)); exl = 4 * pi * sqrt(l * (l + 1)) / (2 * sqrt(2))
    print(f"l={l}: mean K = {ks[:,0].mean():.3f} +- {ks[:,0].std()/sqrt(reps):.3f}, exact {ex:.3f};  mean length = {ks[:,1].mean():.3f} +- {ks[:,1].std()/sqrt(reps):.3f}, exact (Berard) {exl:.3f}", flush=True)
