"""Sanity check (not a proof) for CONSTRUCTOR-2.md, Sections 3 and 4, sigma(y)=e^{iy} or e^{-iy}.
 (i)   Step 2 (i):  iint F g - iint (R F) g = iint F eta P_delta g   for analytic polynomials g
 (ii)  Step 2 (ii): for Z in script-Z the slices (R Z)(x,.) have only y-frequencies >= 1
 (iii) ratio in (3.5): int K(x) dx / (delta iint |F|^2)^{1/2} for F on the strip
 (iv)  ratio in (3.7): (1-q) int S(x) dx / ||F||_1 for point masses F(t,y)=n*1{t=tau(y)}
The weight used here is w_x(y) = (1 + sum_J r^{-3/2} varpi_J)(y), i.e. comparable to delta^{-1} d(x,y)^{-3/2} + 1.
"""
import numpy as np
rng = np.random.default_rng(5)

def completion(h):
    n = len(h); c = np.fft.fft(h)/n; k = np.fft.fftfreq(n, 1/n)
    c[k < 0] = 0; c[k > 0] *= 2
    return np.fft.ifft(c)*n

def psi_half(n, delta, F):
    e = np.exp(2j*np.pi*np.arange(n)/n)
    u = np.abs(F).mean(axis=1); M = u.mean()/2
    U = M+(1/delta/(1+np.abs(e[:, None]-e[None, :])/delta)**2)@u/n
    A = completion(np.log(1+u/U))/2                   # log Psi^{1/2}
    c = np.fft.fft(A)/n; k = np.fft.fftfreq(n, 1/n); c[k < 0] = 0
    A_in = np.fft.ifft(c*(1-delta)**np.abs(k))*n       # its values on radius 1-delta
    return e, np.exp(A), np.exp(A_in)

def R(F, P12, delta):
    n = F.shape[0]; k = np.fft.fftfreq(n, 1/n)
    mult = np.where(k <= 0, 1-(1-delta)**np.abs(k), 0)
    return P12[:, None]*np.fft.ifft(np.fft.fft(F/P12[:, None], axis=0)*mult[:, None], axis=0)

n = 512
for sgn in (1, -1):
    for delta in (1/4, 1/16, 1/64):
        e = np.exp(2j*np.pi*np.arange(n)/n); sig = e if sgn == 1 else np.conj(e)
        dist = np.abs(e[:, None]-sig[None, :])
        Fj = np.exp(1j*np.cumsum(rng.normal(size=(n, n))*0.3, axis=0))*(dist < delta)/delta
        c = np.zeros((n, n), complex)
        for k in range(-20, 21):
            for l in range(-20, 21):
                if k >= 1 or l >= 1: c[k % n, l % n] = rng.normal()+1j*rng.normal()
        Z = np.fft.ifft2(c)*n*n; Z *= np.abs(Fj).mean()/np.abs(Z).mean()
        F = Fj+Z
        e, P12, P12in = psi_half(n, delta, F)
        RF, RZ, RFj = R(F, P12, delta), R(Z, P12, delta), R(Fj, P12, delta)
        eta = P12in/P12
        g = rng.normal(size=(12, 12))+1j*rng.normal(size=(12, 12))
        V = e[:, None]**np.arange(12)
        gv = V@g@V.T; Pg = (V*(1-delta)**np.arange(12))@g@V.T
        lhs = (F*gv).mean()-(RF*gv).mean(); rhs = (F*eta[:, None]*Pg).mean()
        cy = np.fft.fft(RZ, axis=1)/n; ky = np.fft.fftfreq(n, 1/n)
        w = 1+1/delta/(1+dist/delta)**1.5
        Kx = np.sqrt((np.abs(RFj)**2/w).mean(axis=1))
        print(f"sigma=e^({sgn:+d}iy) delta=1/{round(1/delta):<3d} (i) {abs(lhs-rhs)/abs(rhs):.1e} (ii) {np.abs(cy[:, ky <= 0]).max()/np.abs(cy).max():.1e}"
              f" sup|eta| {np.abs(eta).max():.2f} (iii) {Kx.mean()/np.sqrt(delta*(np.abs(Fj)**2).mean()):.2f}")
print()
n = 1024; idx = np.arange(n); e = np.exp(2j*np.pi*idx/n)
for name, tau in (("tau=y", idx), ("tau=y+1/8", (idx+n//8) % n), ("tau random", rng.integers(0, n, n)), ("tau=-y", (-idx) % n), ("tau const", 0*idx)):
    F = np.zeros((n, n), complex); F[tau, idx] = n*np.exp(-2j*np.pi*idx*200/n)
    row = []
    for delta in (1/4, 1/16, 1/64, 1/128):
        _, P12, _ = psi_half(n, delta, F); a = np.abs(R(F, P12, delta))
        w = 1+1/delta/(1+np.abs(e[:, None]-e[None, :])/delta)**1.5
        row.append([(1-q)*((a**q*w**(1-q)).mean(axis=1)**(1/q)).mean() for q in (0.8, 0.95)])
    print(f"(iv) {name:11s} " + "  ".join(f"1/{round(1/d)}: {r[0]:.2f} {r[1]:.2f}" for d, r in zip((1/4, 1/16, 1/64, 1/128), row)) + "   (q=.8, q=.95)")
