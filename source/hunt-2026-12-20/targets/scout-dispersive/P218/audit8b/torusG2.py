# Audit of Theorem G, second part of the tests on complete tori (uses torusG.py).
# (1) strong hierarchy I_new << I_old: the terms of lower degree I_old^{p-1} I_new are annihilated by the p-th difference; (2) ALL coefficients of degree p in the actions for p = 2 (test of (c2), (c3));
# (3) (12.12) for tiny new actions; (4) direct integration of the equation; (5) random V: (13.5) and the dichotomy of Prop. 40 with the measured difference quotients.
from torusG import *
import math
def Z0_coeff(psi, p, n, gam):
    """coefficient of I^gam, |gam| = p, in dZ_0/dI_n, Z_0 = mean over the phases of sum_x |sum psi_n q_n|^{2p+2}/(p+1)"""
    G = list(gam); G[n] += 1; c = (math.factorial(p+1) / np.prod([math.factorial(g) for g in G]))**2 / (p+1) * G[n]
    return c * (np.prod([psi[:, i]**(2 * G[i]) for i in range(N)], axis=0)).sum()
if __name__ == "__main__":
    t0 = time.time(); eps = .02; V = [.93, .214, .210, -.75, .55]; H, E, phi, psi = setup(eps, np.array(V)); print("chain: eps = %.2f, V = %s (near resonance in the shell)" % (eps, V))
    print("(1) hierarchy")
    for p, lev in ((2, ((.02, 1e-3), (.02, 1e-4), (.02, 2e-5), (.005, 1e-4))), (3, ((.06, 5e-3), (.06, 1e-3), (.02, 1e-3)))):
        Mphi = (p + 1 - p * np.eye(N)) * Tp(phi, p)
        for ro, rn in lev:
            I0 = np.array([ro, rn, .8*rn, 1.2*rn, .9*rn]); C, ch = twist(E, phi, I0, p); d = np.abs(C - Mphi)
            # size of the first difference quotient (lower degree terms) for comparison
            I1 = I0.copy(); I1[1] *= 2; o1 = torus(E, phi, I0, p)[0]; o2 = torus(E, phi, I1, p)[0]
            print("  p = %d, I_old = %.0e, I_new = %.0e: change of omega_1 if I_2 is doubled: %.1e = %.0f I_new^p; p-th difference quotients - formula, columns of the new modes: %s" % (p, ro, rn, abs(o2 - o1)[0], abs(o2 - o1)[0] / rn**p, " ".join("%.1e" % v for v in d[:, 1:].max(0))), flush=True)
    print("(2) p = 2: all second differences in (I_a, I_b), a <= b, against the coefficients of Z_0 (15 x 5 numbers)")
    for ro in (.02, .01, .005):
        I0 = np.array([ro, .1*ro, .08*ro, .12*ro, .09*ro]); err = []; h = .5
        base = {}
        def om(v):
            key = tuple(v)
            if key not in base: base[key] = torus(E, phi, I0 * (1 + h * np.array(v)), 2)[0]
            return base[key]
        for a in range(N):
            for b in range(a, N):
                ea = np.eye(N)[a]; eb = np.eye(N)[b]; z = np.zeros(N)
                D = (om(ea + eb) - om(ea) - om(eb) + om(z)) / (h**2 * I0[a] * I0[b]) / (2 if a == b else 1)
                g = np.zeros(N, int); g[a] += 1; g[b] += 1; ex = np.array([Z0_coeff(phi, 2, n, g) for n in range(N)]); err.append(np.abs(D - ex).max() )
        print("  I_old = %.3f: max error %.1e (largest coefficient %.2f)" % (ro, max(err), max(Z0_coeff(phi, 2, n, g_) for n in range(N) for g_ in [tuple(np.eye(N, dtype=int)[a] + np.eye(N, dtype=int)[b]) for a in range(N) for b in range(N)])), flush=True)
    print("(3) tiny new actions, Q_n = <psi_n, U>")
    newk = np.abs(K[1:]).sum(0)
    for p, ro in ((2, .04), (3, .12)):
        I0 = np.array([ro, 4e-12, 9e-12, 6e-12, 2e-12]); om_, w, a, ch, i = torus(E, phi, I0, p); W = np.tensordot(psi.T @ phi, w, 1)
        for n in range(1, N):
            c = W[EI[n]]; g = np.abs(W[n][newk == 0]).sum(); W2 = np.abs(W[n]).copy(); W2[newk == 0] = 0; W2[e_index(n)] = 0
            print("  p = %d mode %d (%s): I_n^{1/2} = %.2e, coefficient at e^{-i theta_n}/I_n^{1/2} - 1 = %.1e; forced part g_n = %.1e = %.1f I_n^{1/2}; rest h_n: %.1e I_n^{1/2}" % (p, n+1, "shell" if n < 3 else "ring 2", I0[n]**.5, abs(c)/I0[n]**.5 - 1, g, g/I0[n]**.5, W2.sum()/I0[n]**.5), flush=True)
    print("(4) direct integration")
    for p, I0, g in ((2, np.array([.04, 2e-3, 3e-3, 1e-3, 2e-3]), 0.), (3, np.array([.1, 1e-2, 2e-2, 1e-2, 5e-3]), 0.), (2, np.array([.03, 2e-3, 3e-3, 1e-3, 2e-3]), 3.)):
        om_, w, a, ch, i = torus(E, phi, I0, p, 1., g); th0 = np.array([.3, 1.1, 2.2, -.7, .5])
        U = lambda th: phi @ np.array([(w[j] * np.exp(-1j * np.tensordot(th, K, 1))).sum() for j in range(N)])
        Tm = 2000.; s = solve_ivp(lambda t, u: -1j * (H @ u + (np.abs(u)**(2*p) + g * np.abs(u)**(2*p+2)) * u), (0, Tm), U(th0), method='DOP853', rtol=1e-12, atol=1e-15, t_eval=[Tm/4, Tm/2, Tm])
        print("  p = %d, g = %.0f, actions %s: |u(t)-U(theta+omega t)| at t = %s: %s (nonlinear frequency shifts %s; %.0f s)" % (p, g, I0.tolist(), list(s.t), ["%.1e" % np.linalg.norm(s.y[:, i] - U(th0 + om_ * t)) for i, t in enumerate(s.t)], " ".join("%.1e" % v for v in om_ - E), time.time() - t0), flush=True)
    print("(5) random V in [-1,1]^5, eps = 0.03: measured difference quotients C[n,n0] and the dichotomy for all k with |k_n| <= 2")
    rng = np.random.default_rng(1); kk = np.array([k for k in itertools.product(range(-2, 3), repeat=N) if any(k)])
    for p, ro in ((2, .01), (3, .03)):
        res = []; low = []; fail = 0
        for tr in range(60):
            try: H, E, phi, psi = setup(.03, rng.uniform(-1, 1, N))
            except AssertionError: fail += 1; continue
            I0 = np.array([ro, .1*ro, .08*ro, .12*ro, .09*ro]); C, ch = twist(E, phi, I0, p)
            if ch > 1e-14: fail += 1; continue
            Mphi = (p + 1 - p * np.eye(N)) * Tp(phi, p); res.append(np.abs(C - Mphi).max())
            D = kk @ (phi**2).T; kap = np.abs(kk).max(1); n0 = (np.abs(kk) == kap[:, None]).argmax(1); tw = np.abs((kk @ C)[np.arange(len(kk)), n0]) / kap; vv = np.abs(D).max(1) / kap
            # Prop. 40 with |Bh_q| = 5: either max|D_x| >= kap/(4*5^p) or |Delta^p d| >= kap/(3*5^p)
            low.append((np.where(vv >= 1 / (4 * 5**p), 9., tw * 5**p)).min())
        print("  p = %d: %d potentials, %d without a converged torus; |C - (p+1-p delta)T^(p)|: median %.1e, 90%% %.1e, max %.1e; smallest |Delta^p d| 5^p/kap among the k with all |D_x| < kap/(4 5^p): %.2f (Prop. 40 claims >= 1/3; 9 = no such k) (%.0f s)" % (p, len(res), fail, np.median(res), np.quantile(res, .9), max(res), min(low), time.time() - t0), flush=True)
