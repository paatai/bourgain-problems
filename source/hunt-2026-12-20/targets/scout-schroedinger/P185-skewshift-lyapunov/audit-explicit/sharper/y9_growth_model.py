# Lemma growth (exact growth at height h, both inequalities) on the model: products of N cells with random real shifts and phases, a perturbation of norm h0/100 in every cell,
# mean over y with a grid finer than h. Difference to 2 log|a| + m(h) + 2h - iota in units of h0 (the paper allows 1.1 for s >= 15).
import numpy as np, time
rng = np.random.default_rng(9); t0 = time.time()
def run(s, n, N=8, N0=2, adv=None):
    a = np.exp(s * s / 8); g = a**-2; b = np.sqrt(a * a - 1); iota = -np.log1p(-g); h0 = np.exp(-s * s / 16); e = lambda x: np.exp(1j * x)
    al1, be1, al3, be3, chi, phi0 = rng.uniform(0, 2 * np.pi, 6); c = rng.uniform(0, 2 * np.pi, N); d = rng.uniform(0, 2 * np.pi, N); y = np.arange(n) / n
    if adv:                                   # beta = pi - Phi(h) + adv[1] delta0 at h = adv[0] h0: then min|f| is about adv[1] delta0 (boundary of the hypothesis of the lemma)
        hh = adv[0] * h0; sg = (hh + iota / 2) / (s * np.sinh(hh)); Ph = 2 * s * np.cosh(hh) * np.sqrt(1 - sg * sg) + 2 * np.arcsin(sg); chi = 2 * phi0 - (np.pi - Ph + adv[1] * .5 * s * h0**2) - (-be1 + be3 - al1 - al3)
    k1 = np.exp(-iota) * e(-be1 + be3 - al1 - al3 + chi)
    def f(z): ze = s * np.cos(z + phi0); return np.exp(1j * ze) + k1 * np.exp(2j * z - 1j * ze)
    gr = [(np.abs(f(2 * np.pi * y + 1j * j * h0)).min(), j) for j in (1, 2, 3)]; mf, j = max(gr) if not adv else gr[adv[0] - 1]; h = j * h0; m = np.mean(np.log(np.abs(f(2 * np.pi * y + 1j * h)))); i2 = 0
    E = rng.normal(size=(N, 2, 2)) + 1j * rng.normal(size=(N, 2, 2)); E = np.array([M / np.linalg.norm(M, 2) for M in E]) * h0 / 100
    P = np.zeros((2, 2, n), complex); P[0, 0] = P[1, 1] = 1; lg = np.zeros(n); L = []
    for k in range(N):
        z = 2 * np.pi * y + 1j * h + c[k]; zp = z + d[k]; zm = 2 * z + chi - zp; ze = s * np.cos(z + phi0); Q = np.empty_like(P)
        for v in (0, 1):
            u1 = a * e(al1) * P[0, v] + b * np.exp(1j * be1 - 1j * zp) * P[1, v]; u2 = b * np.exp(-1j * be1 + 1j * zp) * P[0, v] + a * e(-al1) * P[1, v]; u1 = u1 * np.exp(1j * ze); u2 = u2 * np.exp(-1j * ze)
            Q[0, v] = a * e(al3) * u1 + b * np.exp(1j * be3 + 1j * zm) * u2 + E[k, 0, 0] * P[0, v] + E[k, 0, 1] * P[1, v]; Q[1, v] = b * np.exp(-1j * be3 - 1j * zm) * u1 + a * e(-al3) * u2 + E[k, 1, 0] * P[0, v] + E[k, 1, 1] * P[1, v]
        r = np.sqrt((np.abs(Q)**2).sum(axis=(0, 1))); P = Q / r; lg += np.log(r); L.append(lg.mean())
    gro = (L[N - 1] - L[N0 - 1]) / (N - N0); th = s * s / 4 + m + 2 * h - iota
    print('s=%.1f h=%d h0 (h0=%.2e) min|f|/delta0=%.2f  m(h)=%+.5f  growth - (2log a + m + 2h - iota) = %+.2e = %+.3f h0   %.0f s' % (s, j, h0, mf / (.5 * s * h0**2), m, gro - th, (gro - th) / h0, time.time() - t0))
for s, n in ((8, 2**14), (10, 2**15), (10, 2**15), (11, 2**17), (12, 2**18), (12, 2**18), (12, 2**18), (13, 2**20)): run(s, n)
print('boundary of the hypothesis: beta such that min|f| is about 1 to 3 delta0 on the chosen line')
for s, n, adv in ((10, 2**18, (1, 1.2)), (10, 2**18, (2, 1.2)), (10, 2**18, (3, 2.5)), (11, 2**19, (1, 1.2)), (11, 2**19, (3, 1.2)), (12, 2**21, (1, 1.2)), (12, 2**21, (2, 1.5))): run(s, n, adv=adv)
