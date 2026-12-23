# Audit of Theorem G: numerical tests of the new lemmas.  (1) Lemma 36 (a)-(d); (2) Lemma 23' (second order remainder, all divided differences up to order p); (3) Lemma 28(b) in the strong form;
# (4) (13.6): exponent sp+g against 4 Sig for random monomials; (5) Lemma 37: spread of the terms of a bracket.
import numpy as np, itertools, math
rng = np.random.default_rng(0)
def dd(ts, v):
    v = list(v)
    for l in range(1, len(ts)): v = [(v[i+1] - v[i]) / (ts[i+l] - ts[i]) for i in range(len(v) - 1)]
    return v[0]
def star(ts, F, p):
    """tau-part of |F|^* on the finite set ts: sum over i <= p of the maximal i-th divided difference (all subsets)"""
    return sum(max(abs(dd([ts[j] for j in c], [F[j] for j in c])) for c in itertools.combinations(range(len(ts)), i + 1)) for i in range(p + 1))
print("(1) Lemma 36 on random finite sets Pi in [1,2] with 7 points, random functions (also very rough ones)")
for p in (1, 2, 3, 4):
    ra = rb = rc = 0.
    for tr in range(400):
        ts = np.sort(rng.uniform(1, 2, 7)); sm = rng.uniform(0, 1) < .5
        f = (np.polyval(rng.normal(size=5), ts) if sm else rng.normal(size=7)); g = (np.polyval(rng.normal(size=5), ts) if not sm else rng.normal(size=7))
        ra = max(ra, star(ts, f * g, p) / (star(ts, f, p) * star(ts, g, p))); h = f * 1.; h[np.abs(h) < .05] = .05; a = 1 / np.abs(h).min()
        rb = max(rb, star(ts, 1 / h, p) / (a * (1 + a * star(ts, h, p))**p))
        i = rng.integers(1, 9); rc = max(rc, star(ts, ts**i, p) / 3.**i)
    # (d): sets E = {|F| <= delta}, F = polynomial of degree p with leading coefficient c (extremal: Chebyshev) and F = c t^p + lower + small non-polynomial part
    rd = 0.
    for tr in range(300):
        c = 1.; F = np.poly(rng.uniform(.9, 2.1, p)); de = 10**rng.uniform(-8, -1); cuts = [1., 2.]
        for sg in (1, -1): r = np.roots(F - np.append(np.zeros(p), sg * de)); cuts += [z.real for z in r if abs(z.imag) < 1e-9 and 1 < z.real < 2]
        cuts = np.sort(cuts); mid = (cuts[1:] + cuts[:-1]) / 2; meas = np.diff(cuts)[np.abs(np.polyval(F, mid)) <= de].sum(); rd = max(rd, meas / ((2*p + 1) * ((p + 1) * de / c)**(1 / p)))   # exact measure from the roots of F = +-delta
    ch = np.polynomial.chebyshev.Chebyshev.basis(p, domain=[1, 2]); lead = 2.**(2 * p - 1); rd = max(rd, 1. / ((2*p + 1) * ((p + 1) / lead)**(1 / p)))
    print("  p = %d: (a) ratio <= %.3f, (b) ratio <= %.3f, (c) ratio <= %.3f, (d) ratio <= %.3f   (claims: all <= 1)" % (p, ra, rb, rc, rd))
print("(2) Lemma 23': B = B0 + diag(D(tau)), n = 6, D_a = del * random polynomial/sine functions of tau; remainders divided by del^2 (should stay bounded)")
B0 = np.diag(np.sort(rng.uniform(-1, 1, 6))) + .05 * (lambda A: A + A.T)(rng.normal(size=(6, 6))); mu0, e0 = np.linalg.eigh(B0); print("   smallest gap of B0: %.3f" % np.diff(mu0).min())
co = rng.normal(size=(6, 4)); ts = np.linspace(1, 2, 7)
for p in (2, 3):
    for de in (1e-1, 3e-2, 1e-2, 3e-3):
        Ds = np.array([[co[a, 0] + co[a, 1] * t + co[a, 2] * t**p + co[a, 3] * np.sin(3 * t + a) for a in range(6)] for t in ts]); Ds *= de / np.abs(Ds).max(); r1 = r2 = 0.
        M = []; Et = []
        for D in Ds: mu, e = np.linalg.eigh(B0 + np.diag(D)); M.append(mu); Et.append(e * np.sign((e * e0).sum(0)))
        M = np.array(M); Et = np.array(Et); deS = max(star(ts, Ds[:, a], p) for a in range(6))
        for c in range(6):
            r1 = max(r1, star(ts, M[:, c] - mu0[c] - Ds @ e0[:, c]**2, p)); r2 = max(r2, max(star(ts, Et[:, a, c] - e0[a, c], p) for a in range(6)))
        print("   p = %d, del = |D|^* = %.1e: |mu-mu0-sum eta0^2 D|^*/del^2 = %.2f, |eta-eta0|^*/del = %.2f" % (p, deS, r1 / deS**2, r2 / deS))
print("(4) (13.6): random monomials of K_new at a site x in a ring with ell = 40, R = 400: maximal value of (sp + g - 4 Sig) and of sp + g - 2 Sig")
ell, R = 40., 400.; hh = lambda x: max(ell - (R - x), 0.); worst = -1e9; worst2 = -1e9; wm = -1e9
for tr in range(200000):
    i2 = 2 * rng.integers(2, 6); x = R - rng.uniform(0, 80); xs = np.clip(x + rng.normal(size=i2) * rng.choice([1, 5, 30]), 0, R); hs = np.array([hh(z) for z in xs]); Sig = np.abs(xs - x).sum()
    sp = hs.max() - hs.min(); s = np.sort(hs)[::-1]; tot = hs.sum(); g = max(2 * (s[0] + s[1]) - tot, 2 * s[0] - tot); worst = max(worst, sp + max(g, 0) - 4 * Sig); worst2 = max(worst2, sp + max(g, 0) - 2 * Sig)
    k = rng.integers(1, i2); hs2 = hs.copy(); hs2[:k] = 0; Sig2 = np.abs(xs[k:] - x).sum(); sp2 = hs2.max() - hs2.min(); s = np.sort(hs2)[::-1]; g2 = max(2 * (s[0] + s[1]) - hs2.sum(), 0)          # some factors are shell modes at the inner boundary
    if hh(x) == 0: worst = max(worst, sp2 + g2 - 4 * Sig2)
    else: wm = max(wm, sp2 + g2 - 4 * Sig2)
print("   without shell modes, or with h(x) = 0: max(sp+g-4Sig) = %.2e, max(sp+g-2Sig) = %.2e (claim: <= 0); with inner shell modes and h(x) > 0: max(sp+g-4Sig) = %.1f <= 3 ell = %.0f << R/2 = %.0f" % (worst, worst2, wm, 3 * ell, R / 2))
print("(5) Lemma 37: random pairs of monomials with a common value of h: max of sp(union) - sp(M) - sp(M'):", end=" ")
w = -1e9
for tr in range(200000):
    A = rng.uniform(0, 40, rng.integers(0, 6)); B = rng.uniform(0, 40, rng.integers(0, 6)); c = rng.choice([0., rng.uniform(0, 40)]); A = np.append(A, c); B = np.append(B, c); U = np.concatenate([A, B]); w = max(w, np.ptp(U) - np.ptp(A) - np.ptp(B))
print("%.1e (claim: <= 0)" % w)
