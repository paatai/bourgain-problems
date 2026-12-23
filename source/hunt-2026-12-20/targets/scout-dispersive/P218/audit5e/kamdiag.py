# Audit of Prop. 24 (diagonal normal part, also the terms z_a conj z_b with k = 0 are removed) and of (11.6).
# Algebra of audit5/kamstep.py: 2 angles, 3 normal modes, polynomials in (theta,y,z,zb) with finitely many k.
src = open('../audit5/kamstep.py').read(); exec(src[:src.index('# ---- (2.1)-(2.3)')])
import time
t0 = time.time()
def mono(k, l, al, be): return (tuple(k), tuple(l), tuple(al), tuple(be))
def e_(i, m): return tuple(int(j == i) for j in range(m))
O2, O3 = (0,) * b, (0,) * n
om = np.array([.7310, -.4127]); Om = np.array([.3391, -.8217, 1.1733])
N0 = {mono(O2, e_(i, b), O3, O3): om[i] for i in range(b)}; N0.update({mono(O2, O2, e_(a, n), e_(a, n)): Om[a] for a in range(n)})

def normal(m): return m[0] == O2 and m[2] == m[3]
def dvs(m): return -sum(m[0][i] * om[i] for i in range(b)) + sum((m[2][a] - m[3][a]) * Om[a] for a in range(n))
def cut(f, D, K): return {m: v for m, v in f.items() if deg(m) <= D and ab(m[0]) <= K and abs(v) > 1e-40}

w = [1., 3., 10.]; r, s = .3, .9; res = []
P1 = randP(4, 2, 1., s, r, w)
for e in (1., 1e-1, 1e-2):
    P = {m: e * v for m, v in P1.items()}; R = {m: v for m, v in P.items() if deg(m) <= 2}; Rn = {m: v for m, v in R.items() if normal(m)}
    F = {m: -v / (1j * dvs(m)) for m, v in R.items() if not normal(m)}
    hom = add((1, br(N0, F)), (1, R), (-1, Rn)); h0 = max(map(abs, hom.values()), default=0.) / e
    k0 = [m for m in F if m[0] == O2]; assert all(sum(m[2]) == 1 == sum(m[3]) and m[2] != m[3] for m in k0)
    rl = max(abs(v.real) for v in F.values()) / max(map(abs, F.values()))                      # F has imaginary coefficients (P real ones)
    T = add((1, N0), (1, P)); S = dict(T); t = T
    for j in range(1, 5):
        t = cut(br(t, F), 6, 8); t = {m: v / j for m, v in t.items()}; S = add((1, S), (1, t))
    Pp = add((1, S), (-1, N0), (-1, Rn)); low2 = {m: v for m, v in Pp.items() if deg(m) <= 2}
    im = max(abs(v.imag) for v in Pp.values()) / max(map(abs, Pp.values())); ga = all(sum(m[0]) == sum(m[2]) - sum(m[3]) for m in Pp)
    # the formula P_+ = int_0^1 {(1-t)[R]+tR,F}oX_F^t dt + (P-R)oX_F^1, series: int t^j/j! dt = 1/(j+1)!, int t^{j+1}/j! dt = 1/(j!(j+2))
    A = br(Rn, F); B = br(add((1, R), (-1, Rn)), F); X = add((1., P), (-1., R)); Q = dict(X); t = X
    for j in range(1, 5): t = {m: v / j for m, v in cut(br(t, F), 6, 8).items()}; Q = add((1, Q), (1, t))
    ta, tb, fj = A, B, 1.
    for j in range(0, 4):
        fj *= max(j, 1); Q = add((1, Q), (1 / (fj * (j + 1)), ta), (1 / (fj * (j + 2)), tb)); ta, tb = cut(br(ta, F), 6, 8), cut(br(tb, F), 6, 8)
    df = add((1, cut(Pp, 4, 4)), (-1, cut(Q, 4, 4))); dq = max(map(abs, df.values()), default=0.)
    res.append((Nrm(low2, s / 2, r, w), Nrm(F, s / 2, r, w)))
    print("e=%.0e: {N0,F}+R-[R] = %.0e e, terms with k=0 in F: %d, real part of F %.0e, |F| = %.1e, |P_+ of degree <= 2| = %.1e, imaginary part of P_+ %.0e, gauge invariant %s, difference to the integral formula %.0e" % (e, h0, len(k0), rl, res[-1][1], res[-1][0], im, ga, dq), flush=True)
print("P_+ (degree <= 2) scales like e^%.2f, e^%.2f; F like e^%.2f" % (math.log10(res[0][0] / res[1][0]), math.log10(res[1][0] / res[2][0]), math.log10(res[0][1] / res[1][1])))

# ---- (11.6): f homogeneous of degree D in q_n^±; q_0, q_1 opened (q = (rho tau+y)^{1/2} e^{-i theta}), z_0, z_1, z_2 shell modes with centres and weights w(a) = exp(max(ell-d,0)).
# exact majorant norms: |q_n| <= Q0 = (2rho+r^2)^{1/2}e^{st}, |dq_n/dtheta| = the same majorant, |dq_n/dy| <= (1/2)(rho-r^2)^{-1/2}e^{st}(1+...).
def test116(trials=4000):
    g = np.random.default_rng(4); worst = -math.inf
    for _ in range(trials):
        Rm = 10**g.uniform(1, 3); rho = math.exp(-g.uniform(5, 60)); st = -.1 * math.log(rho); rr = min(rho**g.uniform(.5, 6), .5 * rho**.5); ell = g.uniform(2, 12)
        q = 3 * rho**.4; c = np.concatenate([g.uniform(ell, 3 * ell, 2), g.uniform(0, 1.0 * ell, 3)])      # distance of the centre to the outer boundary (one-dimensional)
        ww = np.concatenate([[1, 1], np.exp(np.maximum(ell - c[2:], 0))]); D = int(g.integers(2, 6)) * 2; idx = g.integers(0, 5, D)
        if g.random() < .3: idx[1:] = g.integers(2, 5, D - 1)
        if g.random() < .2: rr = min(rr, .5 * rho**.5)
        diam = c[idx].max() - c[idx].min(); Q0 = math.sqrt(2 * rho + rr**2) * math.exp(st); size = np.where(np.arange(5) < 2, Q0, rr / ww); cnt = np.bincount(idx, minlength=5)
        lp = np.log(size)[idx].sum(); terms = []
        for a in range(5):
            if not cnt[a]: continue
            if a < 2: terms += [math.log(cnt[a]) + lp - math.log(Q0) + st - .5 * math.log(rho - rr**2), math.log(cnt[a]) + lp - 2 * math.log(rr)]
            else:
                terms.append(math.log(cnt[a]) + lp - math.log(size[a]) + math.log(ww[a] / rr))
                for a2 in range(2, 5):
                    m2 = cnt[a] * (cnt[a2] - (a2 == a))
                    if m2 > 0: terms.append(math.log(m2) + lp - math.log(size[a]) - math.log(size[a2]) + math.log(ww[a] * ww[a2]))
        rhs = 2 * math.log(D) - 2 * math.log(rr) + (D - 2) * math.log(q) + 2 * diam
        worst = max(worst, max(terms) - rhs)
    return worst
print("(11.6), 4000 random monomials with weights: largest log(lhs/rhs) = %.2f (must be <= 0)" % test116())
print("time %.0f s" % (time.time() - t0))
