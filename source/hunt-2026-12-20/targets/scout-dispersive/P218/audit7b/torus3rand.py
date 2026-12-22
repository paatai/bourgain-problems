# Audit of Theorem F: tori of full dimension for RANDOM potentials.  Chains with 9 sites, three rings {1,2,3}, {4,5,6}, {7,8,9}, V_x uniform in [-1,1], all 9 modes excited.
# For every V: bijection psi_n <-> eigenfunctions, torus by the solver of torus3.py, comparison with a direct integration, frequency map against lam(2T-diag T) for the exact eigenfunctions.
import os, sys, time
sys.dont_write_bytecode = True
src = open('torus3.py').read(); exec(src[:src.index('eps = 0.02;')])
def one(V, eps, amp, rng, twist=False):
    H = np.diag(V) + eps * (np.eye(n, k=1) + np.eye(n, k=-1)); E0, P0 = np.linalg.eigh(H); rings = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]; W = np.zeros((n, n)); e = np.zeros(n)
    for r in rings:
        a, v = np.linalg.eigh(H[np.ix_(r, r)]); free = list(r)
        for i in np.argsort(-np.abs(v).max(0)): c = max(free, key=lambda x: abs(v[r.index(x), i])); free.remove(c); W[np.ix_(r, [c])] = v[:, [i]]; e[c] = a[i]
    Ho = H.copy()
    for r in rings: Ho[np.ix_(r, r)] = 0
    psi = W.copy()
    for (a, b) in ((2, 3), (5, 6)): g = W[:, a] @ Ho @ W[:, b]; mu, eta = np.linalg.eigh(np.array([[e[a], g], [g, e[b]]])); psi[:, [a, b]] = W[:, [a, b]] @ eta
    j = np.abs(P0.T @ psi).argmax(0); bij = sorted(j) == list(range(n)); dist = np.sqrt(np.maximum(2 - 2 * np.abs(P0.T @ psi).max(0), 0)).max()
    if not bij: j = np.arange(n)
    phi = P0[:, j] * np.sign((P0[:, j] * psi).sum(0) + 1e-300); E = E0[j]; p = np.repeat(amp, 3) * rng.uniform(1, 1.41, n)
    with np.errstate(all='ignore'):
        try: om, w, I, ch, it = torus(E, phi, p)
        except Exception: return bij, dist, None
    if not np.isfinite(ch) or ch > 1e-12: return bij, dist, None
    Tm = 300.; te = np.array([0., 150., 300.]); u0 = phi @ w.sum(1)
    s = solve_ivp(lambda t, y: -1j * (H @ y + lam * np.abs(y)**2 * y), (0, Tm), u0.astype(complex), method='DOP853', rtol=1e-13, atol=1e-17, t_eval=te)
    err = np.abs(phi.T @ (s.y[:, -1] - phi @ (w @ np.exp(-1j * (Kset @ om) * Tm)))); rel = (err / p).max(); tw = np.nan
    if twist:
        dO = np.zeros((n, n)); dI = np.zeros((n, n))
        for c in range(n): q = p.copy(); q[c] *= 1.05; o2, w2, I2, ch2, i2 = torus(E, phi, q); dO[:, c] = o2 - om; dI[:, c] = I2 - I
        T = (phi**2).T @ phi**2; tw = np.abs(dO @ np.linalg.inv(dI) - lam * (2 * T - np.diag(np.diag(T)))).max()
    return bij, dist, (rel, np.abs(np.abs(w[np.arange(n), unit]) / np.sqrt(I) - 1).max(), tw, np.diff(np.sort(E)).min())
for eps, amp in ((.05, (.03, .003, .0003)), (.05, (.01, 1e-4, 1e-6)), (.02, (.03, .003, .0003))):
    rng = np.random.default_rng(100); t0 = time.time(); R = [one(rng.uniform(-1, 1, n), eps, np.array(amp), rng, twist=(i < 12)) for i in range(60)]
    ok = [r[2] for r in R if r[2] is not None]; good = [r for r in ok if r[0] < 1e-3]
    print("eps = %.2f, amplitudes of the rings %s, 60 random V: psi_n <-> eigenfunctions bijective in %d; torus found in %d; of these relative error (error of mode n / amplitude of mode n) at t = 300 below 1e-3 in %d (median %.0e); there |coef/I^{1/2}-1| <= %.1e; twist error (first 12): median %.1e, max %.1e; %.0f s" % (
        eps, amp, sum(r[0] for r in R), len(ok), len(good), np.median([r[0] for r in ok]), max(r[1] for r in good), np.nanmedian([r[2] for r in good]), np.nanmax([r[2] for r in good]), time.time() - t0), flush=True)
