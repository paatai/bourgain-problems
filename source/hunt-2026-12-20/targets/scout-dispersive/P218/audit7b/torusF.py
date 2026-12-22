# Audit of Theorem F: a full-dimensional torus of a short chain with two "rings" and an opened shell, computed directly (harmonic balance on T^6, gauge reduced to T^5).
# Sites 1..6, ring 1 = {1,2,3}, ring 2 = {4,5,6}. in/out modes at the interface 3|4 form the block, S^(1) = two modes of ring 1, S^(2) = 2 shell modes + 2 modes of ring 2.
# i u' = H u + lam |u|^2 u.  U(theta) = sum_k U^(k) e^{-ik.theta}, sum k = 1:  (k.omega - E_j) w_j(k) = lam F_j(k), w = coefficients in the eigenbasis of the chain; w_n(e_n) = p_n fixed.
# Tests: (1) d omega/d I (I = true actions of the torus) against lam (2T - diag T), T from the ring/shell functions psi_n of Section 12;  (2) (12.12): Q_n = <psi_n,U> = g_n(old angles) + rho_n^{1/2}(e^{-i theta_n}+h_n);
# (3) direct time integration against U(omega t).
import numpy as np, sys, time
from scipy.integrate import solve_ivp
N = 6; lam = 1.0
def setup(eps, V):
    adj = np.diag(np.ones(N-1), 1); adj = adj + adj.T; H = np.diag(V) + eps * adj
    E, phi = np.linalg.eigh(H)
    e1, p1 = np.linalg.eigh(H[:3, :3]); e2, p2 = np.linalg.eigh(H[3:, 3:])
    out1 = int(np.argmax(np.abs(p1[2]))); in2 = int(np.argmax(np.abs(p2[0])))
    P1 = np.zeros((N, 3)); P1[:3] = p1; P2 = np.zeros((N, 3)); P2[3:] = p2
    B = np.array([[e1[out1], P1[:, out1] @ H @ P2[:, in2]], [P1[:, out1] @ H @ P2[:, in2], e2[in2]]]); mu, eta = np.linalg.eigh(B)
    psi = [P1[:, i] for i in range(3) if i != out1] + [P1[:, out1] * eta[0, c] + P2[:, in2] * eta[1, c] for c in range(2)] + [P2[:, i] for i in range(3) if i != in2]
    Ex = [e1[i] for i in range(3) if i != out1] + list(mu) + [e2[i] for i in range(3) if i != in2]
    psi = np.array(psi).T
    order = [int(np.argmax(np.abs(phi.T @ psi[:, n]))) for n in range(N)]; assert len(set(order)) == N
    phi = phi[:, order]; E = E[order]
    for n in range(N):
        if phi[:, n] @ psi[:, n] < 0: phi[:, n] *= -1
    return H, E, phi, psi, np.array(Ex)
shape = (16, 6, 6, 6, 6); ax = (0, 1, 2, 3, 4)
ks = list(np.meshgrid(*[np.round(np.fft.fftfreq(s, 1/s)).astype(int) for s in shape], indexing='ij'))
K = np.stack([1 - sum(ks)] + ks)                                     # K[n] = k_n on the grid; k_1 from the gauge
mask = (np.abs(K).sum(0) <= 9) & (np.abs(K[2:]).sum(0) <= 3)
def e_index(n): return tuple(0 for _ in range(5)) if n == 0 else tuple(1 if i == n - 1 else 0 for i in range(5))
def torus(H, E, phi, p, it=120, tol=3e-16, om0=None):
    """fixed point with renormalized divisors E_j + 2 lam sum_l T_jl p_l^2 (- lam T_jj p_j^2 not used) and Anderson acceleration"""
    Tc = (phi**2).T @ (phi**2); sh = 2 * lam * Tc @ p**2; Er = E + sh
    sel = np.array([mask.copy() for _ in range(N)])
    for n in range(N): sel[(n,) + e_index(n)] = False
    w = np.zeros((N,) + shape, complex); om = E.copy() if om0 is None else om0.copy(); hx = []; hg = []
    for n in range(N): w[(n,) + e_index(n)] = p[n]
    x = np.concatenate([w[sel], om]); best = 1e9; stall = 0
    for i in range(it):
        w[sel] = x[:-N]; om = x[-N:].real
        u = np.fft.fftn(np.tensordot(phi, w, 1), axes=(1, 2, 3, 4, 5)); F = np.tensordot(phi.T, np.fft.ifftn(lam * np.abs(u)**2 * u, axes=(1, 2, 3, 4, 5)), 1)
        om_new = np.array([E[n] + (F[(n,) + e_index(n)] / p[n]).real for n in range(N)]); kom = np.tensordot(om, K, 1)
        G = np.array([(F[j] - sh[j] * w[j]) / np.where(sel[j], kom - Er[j], 1.) for j in range(N)])
        g = np.concatenate([G[sel], om_new]); f = g - x; ch = np.abs(f).max()
        if ch < best * .5: best = ch; stall = 0
        else: stall += 1
        if ch < tol or (stall > 6 and best < 1e-13): break
        hx.append(x); hg.append(g); hx = hx[-8:]; hg = hg[-8:]
        if len(hx) > 1:
            dF = np.array([(hg[l+1] - hx[l+1]) - (hg[l] - hx[l]) for l in range(len(hx) - 1)]).T; dG = np.array([hg[l+1] - hg[l] for l in range(len(hx) - 1)]).T
            sc = np.linalg.norm(dF, axis=0) + 1e-300; c = np.linalg.lstsq(dF / sc, f, rcond=1e-10)[0] / sc; x = g - dG @ c
        else: x = g
    I = np.array([(K[n] * (np.abs(w)**2).sum(0)).sum() for n in range(N)])
    return om, w, I, ch, i
def T_of(psi): return (psi**2).T @ (psi**2)
if __name__ == "__main__":
    np.set_printoptions(linewidth=200, precision=4, suppress=False); t0 = time.time()
    for name, eps, V in (("near resonance V_3 = V_4+0.004 in the shell", 0.02, [0.93, -0.52, 0.2140, 0.2100, -0.95, 0.63]), ("no resonance in the shell", 0.05, [0.93, -0.52, 0.30, -0.13, -1.05, 0.63])):
        H, E, phi, psi, Ex = setup(eps, np.array(V)); T = T_of(psi); M0 = lam * (2 * T - np.diag(np.diag(T)))
        print("\n### %s, eps = %.2f, V = %s" % (name, eps, V)); print("modes 1,2: S^(1); 3,4: shell; 5,6: ring 2.  psi_n^2 (columns = modes):\n", psi**2)
        print("max |E_n(ring/shell) - E_n(chain)| = %.1e, max ||psi_n - phi_n|| = %.1e" % (np.abs(Ex - E).max(), np.linalg.norm(psi - phi, axis=0).max()))
        for po, pn in ((0.04, 0.008), (0.02, 0.004), (0.01, 0.002)):
            p = np.array([po, 1.2*po, pn, 1.1*pn, .9*pn, 1.3*pn]); om, w, I, ch, i = torus(H, E, phi, p); dO = np.zeros((N, N)); dI = np.zeros((N, N))
            for n in range(N):
                q = p.copy(); q[n] *= 1.05; o2, w2, I2, c2, i2 = torus(H, E, phi, q, om0=om); q[n] = p[n] * .95; o3, w3, I3, c3, i3 = torus(H, E, phi, q, om0=om); dO[:, n] = o2 - o3; dI[:, n] = I2 - I3
            M = dO @ np.linalg.inv(dI)
            print("amplitudes old %.3f, new %.3f: %d iterations, last change %.1e, |I_n/p_n^2 - 1| <= %.1e;  max |d omega/dI - lam(2T-diag T)| = %.2e (all), %.2e (columns of the shell modes); asymmetry of d omega/dI %.1e" % (po, pn, i, ch, np.abs(I/p**2-1).max(), np.abs(M - M0).max(), np.abs((M - M0)[:, 2:4]).max(), np.abs(M - M.T).max()), flush=True)
        print("d omega/dI at the smallest amplitudes:\n", M, "\nlam(2T-diag T):\n", M0)
        # (12.12): tiny new amplitudes, so that the forced part is larger than rho_n^{1/2}
        p = np.array([0.04, 0.05, 2e-6, 3e-6, 2.5e-6, 1.5e-6]); om, w, I, ch, i = torus(H, E, phi, p)
        W = np.tensordot(psi.T @ phi, w, 1); newk = np.abs(K[2:]).sum(0)
        print("tiny new amplitudes 1.5e-6 .. 3e-6 (last change %.1e):" % ch)
        for n in range(2, 6):
            c = W[(n,) + e_index(n)]; g = np.abs(W[n][newk == 0]).sum(); W2 = np.abs(W[n]).copy(); W2[newk == 0] = 0; W2[e_index(n)] = 0
            print("  mode %d (%s): rho_n^{1/2} = I_n^{1/2} = %.4e, coefficient at e^{-i theta_n}: %.4e, ratio - 1 = %.1e; forced part g_n (l^1 of coefficients, old angles only) = %.2e = %.1f rho_n^{1/2}; rest h_n: %.1e rho_n^{1/2}" % (n+1, "shell" if n < 4 else "ring 2", I[n]**.5, abs(c), abs(c)/I[n]**.5 - 1, g, g/I[n]**.5, W2.sum()/I[n]**.5))
        # direct integration
        p = np.array([0.04, 0.05, 0.004, 0.006, 0.005, 0.003]); om, w, I, ch, i = torus(H, E, phi, p)
        def U(th): return phi @ np.array([(w[j] * np.exp(-1j * np.tensordot(th, K, 1))).sum() for j in range(N)])
        th0 = np.array([.3, 1.1, 2.2, -.7, .5, 1.9]); u0 = U(th0); Tm = 3000.
        sol = solve_ivp(lambda t, u: -1j * (H @ u + lam * np.abs(u)**2 * u), (0, Tm), u0, method='DOP853', rtol=1e-12, atol=1e-15, t_eval=[Tm/4, Tm/2, Tm])
        print("direct integration, new amplitudes 3e-3 .. 6e-3: |u(t) - U(theta+omega t)| at t = %s: %s" % (list(sol.t), [float("%.1e" % np.linalg.norm(sol.y[:, i] - U(th0 + om * t))) for i, t in enumerate(sol.t)]), " (%.0f s)" % (time.time() - t0), flush=True)
