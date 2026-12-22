# Audit of Theorem F: a torus of full dimension for a chain with THREE rings, 9 sites, 9 frequencies (sparse harmonic balance).
# ring 1 = {1,2,3}, ring 2 = {4,5,6}, ring 3 = {7,8,9}; shell blocks at 3|4 (nearly resonant sites) and 6|7 (nearly resonant sites); every mode is excited, the actions decrease from ring to ring.
# u_x(t) = sum_k u_x(k) e^{-i k.omega t}, k in Z^9, sum k = 1, |k|_1 <= 5; products are truncated at |l|_1 <= 4 for |u|^2.
import os, sys, itertools, time
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
from scipy.integrate import solve_ivp
n = 9; lam = 1.0; b21 = 21**np.arange(n, dtype=np.int64)

def forms(p, q):
    """k = sum of p unit vectors minus sum of q unit vectors, without cancellation"""
    r = set()
    for a in itertools.combinations_with_replacement(range(n), p):
        for c in itertools.combinations_with_replacement(range(n), q):
            if set(a) & set(c): continue
            v = [0] * n
            for i in a: v[i] += 1
            for i in c: v[i] -= 1
            r.add(tuple(v))
    return r
Kset = np.array(sorted(forms(1, 0) | forms(2, 1) | forms(3, 2)), dtype=np.int64); Lset = np.array(sorted(forms(0, 0) | forms(1, 1) | forms(2, 2)), dtype=np.int64)
code = Kset @ b21; o = np.argsort(code); Kset = Kset[o]; code = code[o]; M = len(code); cl = Lset @ b21
tab_l, tab_k2, tab_k = [], [], []
for i, c in enumerate(cl):
    t = code + c; j = np.searchsorted(code, t); j[j == M] = 0; ok = np.where(code[j] == t)[0]; tab_l.append(np.full(len(ok), i)); tab_k2.append(ok); tab_k.append(j[ok])
tab_l, tab_k2, tab_k = map(np.concatenate, (tab_l, tab_k2, tab_k)); unit = [int(np.where((Kset == np.eye(n, dtype=int)[j]).all(1))[0][0]) for j in range(n)]
print("M = %d vectors k, %d vectors l, %d pairs" % (M, len(cl), len(tab_l)), flush=True)

def cubic(u):
    f = np.empty_like(u)
    for x in range(n): r = np.bincount(tab_l, u[x][tab_k] * u[x][tab_k2], len(cl)); f[x] = np.bincount(tab_k, r[tab_l] * u[x][tab_k2], M)
    return f

def torus(E, phi, p, it=60, om=None):
    Tc = (phi**2).T @ (phi**2); sh = 2 * lam * Tc @ p**2; w = np.zeros((n, M)); om = E + sh if om is None else om.copy()
    sel = np.ones((n, M), bool); sel[np.arange(n), unit] = False; w[np.arange(n), unit] = p; best = 9; hx, hg = [], []; x = np.concatenate([w[sel], om])
    for i in range(it):
        w[sel] = x[:-n]; om = x[-n:]; F = lam * phi.T @ cubic(phi @ w); ko = Kset @ om; g = np.concatenate([((F - sh[:, None] * w) / np.where(sel, ko[None] - (E + sh)[:, None], 1.))[sel], E + F[np.arange(n), unit] / p]); f = g - x; ch = np.abs(f).max()
        if ch < 1e-17 or (i > 12 and ch < 1e-15): break
        hx.append(x); hg.append(g); hx, hg = hx[-6:], hg[-6:]
        if len(hx) > 1:
            dF = np.array([(hg[l + 1] - hx[l + 1]) - (hg[l] - hx[l]) for l in range(len(hx) - 1)]).T; dG = np.array([hg[l + 1] - hg[l] for l in range(len(hx) - 1)]).T; sc = np.linalg.norm(dF, axis=0) + 1e-300
            x = g - dG @ (np.linalg.lstsq(dF / sc, f, rcond=1e-10)[0] / sc)
        else: x = g
    return om, w, (Kset * (w**2).sum(0)[:, None]).sum(0), ch, i

eps = 0.02; V = np.array([.93, -.52, .214, .21, -.95, .447, .45, -.21, .78])
H = np.diag(V) + eps * (np.eye(n, k=1) + np.eye(n, k=-1)); E0, P0 = np.linalg.eigh(H)
# functions psi_n of the construction: ring operators, shell blocks {3,4}, {6,7}
rings = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]; W = np.zeros((n, n)); e = np.zeros(n)
for r in rings:
    a, v = np.linalg.eigh(H[np.ix_(r, r)])
    for i in range(3): c = r[np.abs(v[:, i]).argmax()]; W[np.ix_(r, [c])] = v[:, [i]]; e[c] = a[i]
Ho = H - np.block([[H[np.ix_(r, r)] if r is s else np.zeros((3, 3)) for s in rings] for r in rings]); psi = W.copy(); En = e.copy()
for (a, b) in ((2, 3), (5, 6)):
    Bl = np.array([[e[a], W[:, a] @ Ho @ W[:, b]], [W[:, a] @ Ho @ W[:, b], e[b]]]); mu, eta = np.linalg.eigh(Bl); En[[a, b]] = mu; psi[:, [a, b]] = W[:, [a, b]] @ eta
j = np.abs(P0.T @ psi).argmax(0); phi = P0[:, j] * np.sign((P0[:, j] * psi).sum(0)); E = E0[j]
print("eps = %.2f, V = %s; psi_n <-> eigenfunctions of H is a bijection: %s; max||psi_n-phi_n|| = %.1e, max|E_n-e_n| = %.1e" % (eps, V.tolist(), sorted(j) == list(range(n)), np.linalg.norm(psi - phi, axis=0).max(), np.abs(E - En).max()))
print("eigenvalues:", np.round(E, 5), "; smallest gap %.1e" % np.diff(np.sort(E)).min())
name = ["S1", "S1", "shell2", "shell2", "S2", "shell3", "shell3", "S3", "S3"]
T = (psi**2).T @ psi**2; C0 = lam * (2 * T - np.diag(np.diag(T)))
for p in (np.array([.03, .04, .008, .006, .007, .0015, .002, .001, .0018]), np.array([.03, .04, 2e-4, 3e-4, 2.5e-4, 2e-6, 3e-6, 1e-6, 2e-6])):
    t0 = time.time(); om, w, I, ch, it = torus(E, phi, p); print("\namplitudes %s: %d iterations, last change %.1e, |I_n/p_n^2-1| <= %.1e (%.0f s)" % (p.tolist(), it, ch, np.abs(I / p**2 - 1).max(), time.time() - t0), flush=True)
    dO = np.zeros((n, n)); dI = np.zeros((n, n))
    for c in range(n): q = p.copy(); q[c] *= 1.05; o2, w2, I2, ch2, i2 = torus(E, phi, q); dO[:, c] = o2 - om; dI[:, c] = I2 - I
    C = dO @ np.linalg.inv(dI); print("d omega/dI against lam(2T-diag T): max error %.1e; by column (mode n0): %s; asymmetry %.1e" % (np.abs(C - C0).max(), " ".join("%.0e" % v for v in np.abs(C - C0).max(0)), np.abs(C - C.T).max()))
    B = psi.T @ phi @ w                                                                        # Fourier coefficients of <psi_n, U(theta)>
    old = [None, None, [0, 1], [0, 1], [0, 1], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4]]
    for m in range(n):
        c = B[m, unit[m]]; new = [i for i in range(n) if old[m] is None or i not in old[m]]; r = np.abs(B[m]).copy(); r[unit[m]] = 0; dep = (Kset[:, new] != 0).any(1)
        print("  mode %d (%s): I^{1/2} = %.2e, coefficient/I^{1/2}-1 = %.1e; forced part g_n (old angles only) %.1f I^{1/2}; rest h_n %.1e I^{1/2}" % (m + 1, name[m], I[m]**.5, abs(c) / I[m]**.5 - 1, r[~dep].sum() / I[m]**.5, r[dep].sum() / I[m]**.5))
    u0 = phi @ w.sum(1); Tm = 2000.; te = np.linspace(0, Tm, 5); t0 = time.time()
    s = solve_ivp(lambda t, y: -1j * (H @ y + lam * np.abs(y)**2 * y), (0, Tm), u0.astype(complex), method='DOP853', rtol=1e-13, atol=1e-16, t_eval=te)
    err = [np.abs(s.y[:, i] - phi @ (w @ np.exp(-1j * (Kset @ om) * t))).max() for i, t in enumerate(te)]; print("direct integration: |u(t)-U(omega t)| at t = %s: %s (%.0f s)" % (te.tolist(), " ".join("%.0e" % v for v in err), time.time() - t0), flush=True)
