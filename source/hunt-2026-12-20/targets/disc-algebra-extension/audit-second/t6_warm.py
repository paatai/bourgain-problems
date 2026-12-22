# AI-generated (second audit of P027). Growth of the certified ratio K+(F)/K(F) with the degree, for fixed eps, warm starts:
# F0(z^4) has the same ratio at the next n (dilation), so the values are non-decreasing by construction;
# the question is whether they really increase.  See t5_alternate.py for the two steps and the meaning of "certified".
import numpy as np, sys, time
from t4_kfunctional import solve
from t5_alternate import stepB

eps = float(sys.argv[1]); nmax = int(sys.argv[2]); iters = int(sys.argv[3]); seeds = int(sys.argv[4])
rng = np.random.default_rng(1)
def ratio(F0, rc, pos, eps):
    cF = np.fft.fft(F0) / len(F0)
    return abs(np.vdot(np.where(pos, rc, 0), np.where(pos, cF, 0))) / (np.max(np.abs(F0)) + eps * np.sum(np.abs(cF[~pos])))
def climb(F0, L, rounds):
    k = np.fft.fftfreq(L, 1 / L).astype(int); pos = k >= 0; neg = ~pos
    best, bF, bc, hist = 0, F0, None, []
    for r in range(rounds):
        cF = np.fft.fft(F0) / L
        F = np.fft.ifft(np.where(pos, cF, 0)) * L
        lp, upb, cr = solve(F, eps, pos, iters, 1.0)
        ra = ratio(F0, cr, pos, eps)
        if ra > best: best, bF, bc = ra, F0, cr
        rb, F1, l1 = stepB(cr, eps, neg, eps * max(1, ra), iters, F0.copy())
        hist.append(rb)
        if rb > best: best, bF, bc = rb, F1, cr
        F0 = F1
        if r > 3 and hist[-1] - hist[-4] < 2e-3: break
    # independent certificate
    l1 = np.mean(np.abs(np.fft.ifft(bc) * L)); s = np.max(np.abs(bc[pos])) / eps
    cert = ratio(bF, bc, pos, eps) / max(1, l1, s)
    return cert, bF, bc
print("eps", eps, "  (eps = n^(-1/2) corresponds to n =", round(1 / eps ** 2, 1), ")", flush=True)
F0 = None
for n in range(2, nmax + 1):
    t0 = time.time(); L = 8 * 4 ** n; t = 2 * np.pi * np.arange(L) / L
    cands = []
    starts = [] if F0 is None else [np.tile(F0, 4)]
    for s in range(seeds if n <= 4 else 1):
        base = np.zeros(L, complex) if F0 is None else np.tile(F0, 4)
        pert = sum((rng.normal() + 1j * rng.normal()) * np.exp(1j * m * t) for m in list(range(-6, 7)) + [-4 ** j for j in range(1, n + 1)])
        x = base + (1 if F0 is None else 0.4) * pert / np.max(np.abs(pert))
        starts.append(x / np.maximum(1, np.abs(x) / 1.0))
    for x in starts:
        cands.append(climb(x, L, 14 if n < 6 else 8))
    cands.sort(key=lambda c: -c[0]); cert, F0, bc = cands[0]
    print(f"  n={n}  L={L:6d}  certified ratio {cert:.4f}   (all starts: {[round(float(c[0]),3) for c in cands]})  {time.time()-t0:.0f} s", flush=True)
np.savez_compressed(f"t6_best_eps{eps}.npz", F0=F0.astype(np.complex64), rho=bc.astype(np.complex64))
