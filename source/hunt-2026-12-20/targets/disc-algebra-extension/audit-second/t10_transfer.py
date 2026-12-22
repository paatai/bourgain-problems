"""AI-generated (second audit of P027). Written after the first verdict: do the certificates of t6 (discrete circle Z_L, L = 32768) hold on T?
Fejer means of the t6 data are trigonometric polynomials p, g on T. The bounds (1) and (2) of t10_circle.py are then valid on T.
Result: no quotient above 1. So t4-t6 say nothing about T. Last lines: where the energy of the discrete solution is."""
import numpy as np

for eps in (0.25, 0.18):
    q = np.load(f"t6_best_eps{eps}.npz"); cr = q["rho"].astype(complex); F0 = q["F0"].astype(complex); L = len(F0)
    k = np.fft.fftfreq(L, 1 / L).astype(int); cF = np.fft.fft(F0) / L
    for R in (1024, 4096, 16384):
        w = np.maximum(1 - np.abs(k) / R, 0); M = 64 * R; best = 0
        big = lambda c: np.fft.ifft(np.bincount(k % M, weights=c.real, minlength=M) + 1j * np.bincount(k % M, weights=c.imag, minlength=M)) * M
        p, g = w * cr, w * cF; pos = k >= 0
        l1 = np.abs(big(p)).mean() / (1 - (np.pi * R / M) ** 2 / 2); sup = np.abs(big(g)).max() / np.cos(np.pi * R / M)
        up = max(l1, np.abs(p[pos]).max() / eps); lo = abs(np.vdot(p[pos], g[pos])) / (sup + eps * np.abs(g[~pos]).sum())
        print(f"eps={eps} degree<{R:6d}: ||w|| <= {up:.4f}, every extension >= {lo:.4f}, quotient on T >= {lo/up:.4f}", flush=True)
    e = np.abs(cr) ** 2; f = np.abs(cF) ** 2; top = np.abs(k) > 3 * L // 8
    print(f"   share of the energy at |k| > 3L/8 (top quarter of the frequencies): kernel {e[top].sum()/e.sum():.3f}, test function {f[top].sum()/f.sum():.3f}")
