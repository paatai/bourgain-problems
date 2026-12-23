# Audit 2 of P218 (CONSTRUCTOR2.md), checks for Lemma 2. Floating point; evidence, not proof. One core.
# (a) psi(x) = (K0 - V_y) psi(y) g(E), g = <x|(A-E)^{-1}|y>, A = H_Lam with V_y replaced by K0 = 3 W_1, for arbitrary finite sets Lam (x with 0..2d-1 further neighbours)
# (b) (2.1): g(z) det M(z) = +- det M'(z); row x of M' = (eps,...,eps); det M' multi-affine in the V_w with top coefficient eps, independent of V_x, V_y; Gam_{x.} = 0
# (c) weak type bound |{|F| > lam}| <= 4 nu(R)/lam for boundary values of F = int dnu/(r-z)
# (d) P( |psi(y)|^2 >= h, |psi(x)|^2 <= theta for some eigenfunction ) against theta/h
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np, itertools
rng = np.random.default_rng(20261222)

def build(sites, V, eps):
    idx = {s: i for i, s in enumerate(sites)}; n = len(sites); H = np.diag(np.array(V, float))
    for s, i in idx.items():
        for k in range(len(s)):
            t = list(s); t[k] += 1; t = tuple(t)
            if t in idx: H[i, idx[t]] = H[idx[t], i] = eps
    return H, idx

def random_set(d, side, p, x, y):
    S = [s for s in itertools.product(range(side), repeat=d) if s in (x, y) or rng.random() < p]
    return S

worst_a = worst_b = worst_c = 0.0; hist = {}; trials = 0
for d, side in ((1, 9), (2, 5), (3, 3)):
    for _ in range(400):
        eps = rng.choice([-1, 1]) * rng.uniform(0.2, 1.5); W = 1.0
        x = tuple(int(c) for c in rng.integers(0, side, d)); k = int(rng.integers(d)); y = list(x); y[k] += 1 if x[k] + 1 < side else -1; y = tuple(y)
        S = random_set(d, side, rng.uniform(0.3, 1.0), x, y); V = rng.uniform(-W, W, len(S)); H, idx = build(S, V, eps)
        W1 = W + 2 * d * abs(eps); K0 = 3 * W1; ix, iy = idx[x], idx[y]
        A = H.copy(); A[iy, iy] = K0
        E, U = np.linalg.eigh(H); EA = np.linalg.eigvalsh(A)
        for j in range(len(S)):
            if np.min(np.abs(EA - E[j])) < 1e-3: continue
            g = np.linalg.solve(A - E[j] * np.eye(len(S)), np.eye(len(S))[iy])[ix]
            worst_a = max(worst_a, abs(U[ix, j] - (K0 - V[iy]) * U[iy, j] * g))
        w = [idx[t] for t in idx if t != y and sum(abs(a - b) for a, b in zip(t, x)) == 1]; p = len(w); hist[(d, p)] = hist.get((d, p), 0) + 1
        UU = [ix, iy] + w; rest = [i for i in range(len(S)) if i not in UU]
        z = rng.uniform(-2, 2) + 1j * rng.uniform(0.05, 1)
        def blocks(AA):
            B = AA[np.ix_(rest, rest)]; F = AA[np.ix_(rest, UU)] / eps
            Gam = F.T @ np.linalg.solve(B - z * np.eye(len(rest)), F) if rest else np.zeros((len(UU),) * 2, complex)
            return AA[np.ix_(UU, UU)] - z * np.eye(len(UU)) - eps ** 2 * Gam, Gam
        M, Gam = blocks(A); g = np.linalg.inv(A - z * np.eye(len(S)))[ix, iy]
        Mp = np.delete(np.delete(M, 1, 0), 0, 1)               # without row y, without column x
        worst_b = max(worst_b, abs(abs(g * np.linalg.det(M)) - abs(np.linalg.det(Mp))) / max(1, abs(np.linalg.det(M))))
        assert np.allclose(Mp[0], eps) and np.allclose(Gam[0], 0) and np.allclose(Gam[:, 0], 0)
        A2 = A.copy(); A2[ix, ix] += 0.7; A2[iy, iy] += 0.3; M2, _ = blocks(A2); assert np.allclose(np.delete(np.delete(M2, 1, 0), 0, 1), Mp)
        # top coefficient: alternating sum of det M' over the 2^p shifts V_w -> V_w + b_w
        top = 0
        for b in itertools.product((0, 1), repeat=p):
            Q = Mp.copy()
            for i, bi in enumerate(b): Q[1 + i, 1 + i] += bi
            top += (-1) ** (p - sum(b)) * np.linalg.det(Q)
        worst_c = max(worst_c, abs(top - eps)); trials += 1
print('(a) largest error of psi(x) = (K0-V_y) psi(y) g(E): %.1e' % worst_a)
print('(b) largest relative error of |g det M| = |det M\'|: %.1e; top coefficient of det M\' minus eps: %.1e; random sets %d, (d,p) counts %s' % (worst_b, worst_c, trials, dict(sorted(hist.items()))))

# (c) weak type constant: point masses (Boole: exactly 2 nu/lam), semicircle densities, mixtures
r = np.linspace(-400, 400, 4000001); dr = r[1] - r[0]; best = 0
for _ in range(12):
    n = int(rng.integers(1, 6)); a = rng.uniform(-3, 3, n); m = rng.uniform(0.1, 1, n); R = rng.uniform(0.3, 2, n); kind = rng.random(n) < 0.5
    F = np.zeros_like(r, complex)
    for ai, mi, Ri, ki in zip(a, m, R, kind):
        if ki: F += mi / (ai - r + 1e-300)
        else:
            u = (r - ai) / Ri; sq = np.where(np.abs(u) <= 1, 1j * np.sqrt(np.maximum(1 - u ** 2, 0)), np.sign(u) * np.sqrt(np.maximum(u ** 2 - 1, 0)))
            F += mi * 2 / Ri * (-u + sq)              # Stieltjes transform of the semicircle law, boundary value from above
    assert F.imag.min() >= -1e-12
    for lam in (0.02, 0.05, 0.1, 0.3, 1, 3, 10): best = max(best, lam * dr * np.count_nonzero(np.abs(F) > lam) / m.sum())
print('(c) sup of lam |{|F| > lam}| / nu(R) in the examples: %.3f (bound 4; point masses give 2, one semicircle law gives values close to 4)' % best)

# (d) frequency of small neighbours
def freq(shape, eps, x, y, h, thetas, n):
    S = list(itertools.product(*[range(s) for s in shape])); cnt = np.zeros(len(thetas))
    H0, idx = build(S, np.zeros(len(S)), eps); ix, iy = idx[x], idx[y]
    for _ in range(n // 500):
        V = rng.uniform(-1, 1, (500, len(S))); HH = H0[None] + V[:, :, None] * np.eye(len(S))[None]
        _, U = np.linalg.eigh(HH); big = U[:, iy, :] ** 2 >= h; v = np.where(big, U[:, ix, :] ** 2, 9).min(axis=1)
        cnt += np.array([(v <= t).sum() for t in thetas])
    return cnt / n
th = np.array([1e-2, 1e-3, 1e-4, 1e-5])
for shape, eps, x, y in (((12,), 1.0, (5,), (6,)), ((12,), 0.3, (0,), (1,)), ((4, 4), 0.5, (1, 1), (1, 2)), ((3, 3, 3), 0.5, (1, 1, 1), (1, 1, 2))):
    for h in (0.3, 0.03):
        f = freq(shape, eps, x, y, h, th * h, 40000); s = np.log(f[1] / f[3]) / np.log(100) if f[3] > 0 else float('nan')
        print('(d) box %s eps %.1f h %.2f: P for theta/h = 1e-2..1e-5: %s   slope %.2f (Lemma 2: at least a = %.3f)' % (shape, eps, h, np.array2string(f, precision=4), s, min(4. ** -len(shape), 1 / (8 * len(shape) + 4))))
