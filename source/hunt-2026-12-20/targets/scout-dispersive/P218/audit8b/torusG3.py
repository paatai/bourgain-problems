# Audit of Theorem G: the second alternative (tau) of Prop. 40 on complete tori.  Chains with V_2 = V_3 + delta, |delta| <= 1e-3 << eps: for k = e_2 - e_3 (and others) all speeds D_x are small.
from torusG import *
import warnings; warnings.filterwarnings('ignore')
if __name__ == "__main__":
    t0 = time.time(); rng = np.random.default_rng(2); kk = np.array([k for k in itertools.product(range(-3, 4), repeat=N) if any(k)])
    for p, ro in ((1, .005), (2, .01), (3, .03)):
        low = []; cnt = []; res = []; ex = None; bad = 0
        for tr in range(40):
            V = rng.uniform(-1, 1, N); V[2] = V[1] + rng.uniform(-1e-3, 1e-3)
            try: H, E, phi, psi = setup(.02, V)
            except AssertionError: continue
            I0 = np.array([ro, .1*ro, .08*ro, .12*ro, .09*ro])
            try: C, ch = twist(E, phi, I0, p)
            except np.linalg.LinAlgError: ch = 1.
            if ch > 1e-14: bad += 1; continue
            res.append(np.abs(C - (p + 1 - p * np.eye(N)) * Tp(phi, p)).max()); D = kk @ (phi**2).T; kap = np.abs(kk).max(1); n0 = (np.abs(kk) == kap[:, None]).argmax(1)
            tw = np.abs((kk @ C)[np.arange(len(kk)), n0]) / kap; vv = np.abs(D).max(1) / kap; sel = vv < 1 / (4 * 5**p); cnt.append(sel.sum())
            if sel.any(): i = np.where(sel)[0][tw[sel].argmin()]; low.append(tw[i] * 5**p); ex = (kk[i].tolist(), float(vv[i]), float(tw[i]))
        print("p = %d: %d chains (%d more without a converged torus); median error of the difference quotients %.1e; k with |k_n| <= 3 and all |D_x| < kap/(4 5^p): %d in total; for them |Delta^p d|/kap >= %.2f/5^p (Prop. 40: >= (1/3)/5^p); last example: k = %s, max|D_x|/kap = %.1e, |Delta^p d|/kap = %.3f (%.0f s)" % (p, len(res), bad, np.median(res), sum(cnt), min(low), *ex, time.time() - t0), flush=True)
