"""Monte Carlo under mu_{theta,L} (importance weights w.r.t. the Gaussian) for the scalings (1.11), (1.12), (1.9)(L^1 part),
and of the mean Xi(theta).  p = 3, 5; L = 1, 2, 4."""
import numpy as np
from check_sec1_lib import *

rng = np.random.default_rng(7)

def radial_V0(p, rmax=6.0, n=3000):
    # H = -1/2 Lap + r^2/2 + r^{p+1}/(p+1), radial ground state, symmetric discretisation on r_i = (i+1/2) h
    from scipy.linalg import eigh_tridiagonal
    h = rmax / n
    r = (np.arange(n) + 0.5) * h
    rp = np.arange(1, n) * h
    d = np.zeros(n)
    d[:-1] += rp / r[:-1]; d[1:] += rp / r[1:]
    d = 0.5 * d / h**2 + r**2 / 2 + r**(p + 1) / (p + 1)
    e = -0.5 * rp / np.sqrt(r[:-1] * r[1:]) / h**2
    w, v = eigh_tridiagonal(d, e, select='i', select_range=(0, 1))
    psi2 = v[:, 0]**2
    return (p + 1) / 2 * np.sum(psi2 * r**(p - 1)) / np.sum(psi2), w

for p in (3, 5):
    V0, w = radial_V0(p)
    print("p", p, "V_0 =", V0, "eigenvalues", w)
    for L in (1, 4):
        for th in (8, 16, 32, 64):
            nmax = th
            K = int(nmax * L)
            idx = np.arange(-K, K + 1); n = idx / L
            M = 1
            while M < (p + 3) * K: M *= 2
            ns = 40000 if th * L <= 64 else 12000
            s = s_of(th); e = e_of(th)
            F = heat({((p + 1) // 2, (p + 1) // 2): 1.0 / (p + 1)}, s); f = {k: 2 * c for k, c in dzb(F).items()}
            V = dz(f); U = dzb(f)
            mm = m(n / th); mt = dtheta_m(n, th)
            dx = 2 * np.pi * L / M
            acc = []
            for block in range(ns // 1000):
                u = (rng.normal(size=(1000, len(n))) + 1j * rng.normal(size=(1000, len(n)))) / np.sqrt(1 + n**2)
                def fld(c):
                    a = np.zeros((1000, M), complex)
                    a[:, idx % M] = c
                    return np.fft.ifft(a, axis=1) * M / np.sqrt(2 * np.pi * L)
                w = fld(mm * u); wp = fld(mt * u)
                Fw = np.real(ev(F, w)); logw = -np.sum(Fw, 1) * dx - 0.5 * V0 * np.sum((1 - mm**2) * abs(u)**2, 1)
                Q = np.sum(np.real((ev(f, w) - V0 * w) * np.conj(wp)), 1) * dx - e * np.sum(np.real(ev(V, w)), 1) * dx
                G = ev(U, w) * np.conj(wp) - e * ev(dz(U), w)
                Gh = np.fft.fft(G, axis=1) / M * np.sqrt(2 * np.pi * L)      # Fourier coefficients
                low = np.abs(np.fft.fftfreq(M, 1.0 / M) / L) <= 2
                g1 = np.sum(abs(Gh[:, low])**2, 1) / (2 * np.pi * L)          # E |P_{<=2} Gamma|^2
                lam = np.abs(np.fft.fftfreq(M, 1.0 / M) / L)
                hi = (lam > th / 8) & (lam <= th / 4)
                g2 = np.sum(abs(Gh[:, hi])**2, 1) / (2 * np.pi * L)
                acc.append(np.stack([logw, Q, g1, g2, np.mean(np.real(ev(V, w)), 1)], 1))
            A = np.concatenate(acc)
            W = np.exp(A[:, 0] - A[:, 0].max()); W /= W.sum()
            ess = 1 / np.sum(W**2)
            mQ = np.sum(W * A[:, 1]); vQ = np.sum(W * (A[:, 1] - mQ)**2)
            print(f"  L={L} th={th:3d} ESS={ess:8.0f}  sd(Q)*th^2.5/L^.5 = {np.sqrt(vQ)*th**2.5/np.sqrt(L):8.4f}"
                  f"   rms P_<=2 Gamma_U *th^2.5 = {np.sqrt(np.sum(W*A[:,2]))*th**2.5:7.4f}"
                  f"   rms P_th/8 Gamma_U *th^2.5/(th/8)^.5 = {np.sqrt(np.sum(W*A[:,3]))*th**2.5/np.sqrt(th/8):7.4f}"
                  f"   Xi = {np.sum(W*A[:,4]):.4f}")
