# Audit of Theorem G, test of (13.2), (13.5), (12.12) for p = 2, 3 on COMPLETE tori: chain of 5 sites, ring 1 = {1,2}, ring 2 = {3,4,5}, shell pair 2|3.
# i u' = H u + f(|u|^2) u, f(t) = lam t^p + g t^{p+1}.  u = sum_k u(k) e^{-ik.theta}, sum k = 1, k in Z^5 (pseudo-spectral grid on T^4, gauge reduced), all 5 modes excited.
# The torus is computed for PRESCRIBED actions I_n = sum_k k_n |u(k)|^2 (= rho_n tau_n of the text).  Then p-th divided differences of omega_n in one tau_{n0} at p+1 points of [1,2], compared with
# lam rho^p (p+1 - p delta) T^{(p)}_{n n0}, T^{(p)}_{n n0} = sum_x psi_n^2 psi_{n0}^{2p}.
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np, time, sys, itertools
from scipy.integrate import solve_ivp
import scipy.fft as sf
N = 5; shape = (16, 8, 8, 8); axg = (1, 2, 3, 4)
ks = list(np.meshgrid(*[np.round(np.fft.fftfreq(s, 1/s)).astype(int) for s in shape], indexing='ij')); K = np.stack([1 - sum(ks)] + ks)
mask = (np.abs(K).sum(0) <= 11) & np.all([np.abs(k) < s // 2 for k, s in zip(ks, shape)], axis=0)
def e_index(n): return tuple(0 for _ in range(N-1)) if n == 0 else tuple(1 if i == n - 1 else 0 for i in range(N-1))
SEL = np.array([mask.copy() for _ in range(N)])
for n in range(N): SEL[(n,) + e_index(n)] = False
EI = [(n,) + e_index(n) for n in range(N)]
def setup(eps, V, r1=2):
    H = np.diag(V) + eps * (np.eye(N, k=1) + np.eye(N, k=-1)); E, phi = np.linalg.eigh(H)
    e1, p1 = np.linalg.eigh(H[:r1, :r1]); e2, p2 = np.linalg.eigh(H[r1:, r1:]); o1 = int(np.argmax(np.abs(p1[-1]))); i2 = int(np.argmax(np.abs(p2[0])))
    P1 = np.zeros((N, r1)); P1[:r1] = p1; P2 = np.zeros((N, N-r1)); P2[r1:] = p2; h = P1[:, o1] @ H @ P2[:, i2]
    mu, eta = np.linalg.eigh(np.array([[e1[o1], h], [h, e2[i2]]]))
    psi = np.array([P1[:, i] for i in range(r1) if i != o1] + [P1[:, o1] * eta[0, c] + P2[:, i2] * eta[1, c] for c in range(2)] + [P2[:, i] for i in range(N-r1) if i != i2]).T
    order = [int(np.argmax(np.abs(phi.T @ psi[:, n]))) for n in range(N)]; assert len(set(order)) == N
    phi = phi[:, order]; E = E[order]; phi = phi * np.sign((phi * psi).sum(0)); return H, E, phi, psi
def torus(E, phi, I0, p, lam=1.0, g=0.0, it=80, start=None):
    """torus with prescribed actions I0; unknowns: Fourier coefficients in the eigenbasis (real), frequencies, amplitudes"""
    T1 = (phi**2).T @ (phi**2)
    w = np.zeros((N,) + shape); a = np.sqrt(I0); om = E.copy()
    if start is not None: w, om, a = start[0].copy(), start[1].copy(), start[2] * np.sqrt(I0) / np.sqrt(start[3])
    for n in range(N): w[EI[n]] = a[n]
    # renormalized divisors: first order derivative of the mean field, by finite evaluation below
    x = np.concatenate([w[SEL], om, a]); hx, hg = [], []; best = 9.; stall = 0
    sh = None
    for i in range(it):
        w[SEL] = x[:-2*N]; om = x[-2*N:-N]; a = x[-N:]
        for n in range(N): w[EI[n]] = a[n]
        u = sf.fftn(np.tensordot(phi, w, 1), axes=axg); r = np.abs(u)**2
        F = np.tensordot(phi.T, sf.ifftn((lam * r**p + g * r**(p+1)) * u, axes=axg), 1).real
        if sh is None: m = (lam * (p+1) * r**p + g * (p+2) * r**(p+1)).mean(axes_mean); sh = (phi**2).T @ m          # d(f(|u|^2)u)/du averaged
        kom = np.tensordot(om, K, 1); omn = np.array([E[n] + F[EI[n]] / a[n] for n in range(N)])
        G = np.array([(F[j] - sh[j] * w[j]) / np.where(SEL[j], kom - E[j] - sh[j], 1.) for j in range(N)])
        In = (K * (w**2).sum(0)).reshape(N, -1).sum(1); an = np.sqrt(np.maximum(I0 - (In - a**2), .25 * I0))
        gg = np.concatenate([G[SEL], omn, an]); f = gg - x; ch = np.abs(f).max()
        if ch < best * .5: best = ch; stall = 0
        else: stall += 1
        if ch < 2e-17 or (stall > 5 and best < 2e-15): break
        hx.append(x); hg.append(gg); hx = hx[-7:]; hg = hg[-7:]
        if len(hx) > 1:
            dF = np.array([(hg[l+1] - hx[l+1]) - (hg[l] - hx[l]) for l in range(len(hx) - 1)]).T; dG = np.array([hg[l+1] - hg[l] for l in range(len(hx) - 1)]).T
            sc = np.linalg.norm(dF, axis=0) + 1e-300; x = gg - dG @ (np.linalg.lstsq(dF / sc, f, rcond=1e-9)[0] / sc)
        else: x = gg
    return om, w, a, best, i
axes_mean = (1, 2, 3, 4)
def Tp(psi, p): return (psi**2).T @ (psi**(2*p))
def divided(ts, vals):
    v = [np.array(z) for z in vals]
    for l in range(1, len(ts)): v = [(v[i+1] - v[i]) / (ts[i+l] - ts[i]) for i in range(len(v) - 1)]
    return v[0]
def twist(E, phi, I0, p, lam=1.0, g=0.0):
    """matrix C[n,n0] = p-th divided difference of omega_n in I_{n0} (points I_{n0} = I0_{n0}*t, t in [1,2])"""
    ts = 1 + np.arange(p+1) / p; C = np.zeros((N, N)); st = None; worst = 0
    for n0 in range(N):
        vals = []
        for t in ts:
            I = I0.copy(); I[n0] *= t; om, w, a, ch, i = torus(E, phi, I, p, lam, g, start=st); st = (w, om, a, I); worst = max(worst, ch); vals.append(om)
        C[:, n0] = divided(ts * I0[n0], vals)
    return C, worst
if __name__ == "__main__":
    np.set_printoptions(linewidth=180, precision=4, suppress=False); t0 = time.time()
    CASES = (("near resonance V_2 = V_3+0.004 in the shell", 0.02, [.93, .214, .210, -.75, .55]), ("no resonance", 0.03, [.93, -.35, .21, -.85, .55]))
    for name, eps, V in CASES:
        H, E, phi, psi = setup(eps, np.array(V)); print("\n### %s, eps = %.2f, V = %s; ||psi_n-phi_n|| <= %.1e" % (name, eps, V, np.linalg.norm(psi - phi, axis=0).max()))
        print("modes: 1 = S^(1); 2,3 = shell; 4,5 = ring 2.  psi_n^2:\n", psi**2)
        for p in (2, 3):
            for g in (0., 3.):
                Mpsi = (p + 1 - p * np.eye(N)) * Tp(psi, p); Mphi = (p + 1 - p * np.eye(N)) * Tp(phi, p)
                for ro in ((.04, .02, .01) if p == 2 else (.12, .06, .03)):
                    I0 = np.array([ro, .05 * ro, .04 * ro, .06 * ro, .045 * ro]); C, ch = twist(E, phi, I0, p, 1., g)
                    print("p = %d, f = t^%d + %g t^%d, I_old = %.3f, I_new = %.4f..: p-th difference quotient of omega_n in I_n0 minus (p+1-p delta)T^(p): max over n: by column n0 %s | with phi_n: max %.1e, with psi_n: max %.1e (last change %.0e, %.0f s)" % (p, p, g, p+1, ro, .04*ro, " ".join("%.1e" % v for v in np.abs(C - Mphi).max(0)), np.abs(C - Mphi).max(), np.abs(C - Mpsi).max(), ch, time.time() - t0), flush=True)
                if g == 0.: print("  difference quotients at the smallest actions:\n", C, "\n  (p+1-p delta) T^(p)(psi):\n", Mpsi, flush=True)
