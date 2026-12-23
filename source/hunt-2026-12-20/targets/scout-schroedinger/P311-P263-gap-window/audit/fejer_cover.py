"""Check of the sentence added in version 3 at the end of the proof of Theorem 3(b).
(1) min of Phi_N/N on [-1/N, 1/N]; the claim is Phi_N >= cN there.
(2) nu(I) <= (1/(c N)) sup p for arcs of length 2/N, and nu(I) <= C sup p |I| for all arcs with |I| >= 2 exp(-x), N = floor(exp(x)),
    also for the arcs with 2 exp(-x) <= |I| < 2/N, tested with random atomic pi-periodic probability measures (worst case for the bound)."""
import numpy as np
rng = np.random.default_rng(1)

def fejer(N, t):
    t = np.asarray(t, float)
    s = np.sin(t / 2)
    out = np.full(t.shape, float(N))
    ok = np.abs(s) > 1e-12
    out[ok] = (np.sin(N * t[ok] / 2) / s[ok]) ** 2 / N
    return out

print("(1) min Phi_N/N on [-1/N,1/N]:")
for N in (1, 2, 3, 5, 10, 100, 1000, 10**5):
    t = np.linspace(-1 / N, 1 / N, 20001)
    print(f"  N={N:6d}  {fejer(N, t).min() / N:.6f}   ((23/24)^2 = {(23/24)**2:.6f})")

print("(2) largest value of nu(I)/(sup p |I|) over arcs, by range of |I| (|I| = r * 2exp(-x)); densities w.r.t. d theta/2pi")
for x in (2.3, 3.7, 4.999, 6.05):
    N = int(np.floor(np.exp(x)))
    L0 = 2 * np.exp(-x)
    worst = {}
    for trial in range(60):
        n = rng.integers(1, 6)
        a = rng.uniform(0, np.pi, n) if trial % 2 else (rng.uniform(0, np.pi) + rng.uniform(0, 6 / N, n)) % np.pi
        w = rng.dirichlet(np.ones(n))
        pts = np.concatenate([a, a + np.pi]); wts = np.concatenate([w, w]) / 2
        grid = np.unique(np.concatenate([np.linspace(0, 2 * np.pi, 40 * N, endpoint=False), pts]))
        p = sum(wi * fejer(N, grid - pi) for wi, pi in zip(wts, pts))
        sup = p.max()
        for r in (1.0, (2 / N) / L0 * 0.999, (2 / N) / L0, 1.5, 3, 10, 0.9 * 2 * np.pi / L0):
            ell = r * L0
            if ell > 2 * np.pi: continue
            best = 0.0
            for s in pts:                       # arcs that start at an atom are the worst ones
                d = (pts - s) % (2 * np.pi)
                best = max(best, wts[d <= ell + 1e-13].sum())
            worst[round(r, 4)] = max(worst.get(round(r, 4), 0), best / (sup * ell))
    print(f"  x={x}: N={N}, (2/N)/(2exp(-x))={(2/N)/L0:.4f}: ", ", ".join(f"r={float(k):.4g}: {float(v):.3f}" for k, v in sorted(worst.items())))
print("    proof: nu(I) <= #arcs * sup p/(cN), #arcs = ceil(|I|N/2) <= 2N|I|, c = 0.918, so the ratio is at most 2/c = 2.18")
bad = [x for x in np.linspace(1, 60, 5000) for r in (1, 1.001, 1.5, 2, 5)
       if np.ceil(r * np.exp(-x) * np.floor(np.exp(x)) - 1e-12) > 4 * r * np.exp(-x) * np.floor(np.exp(x))]
print("(3) ceil(|I|N/2) <= 2N|I| for |I| = r*2exp(-x), 1 <= x <= 60: exceptions", len(bad))
