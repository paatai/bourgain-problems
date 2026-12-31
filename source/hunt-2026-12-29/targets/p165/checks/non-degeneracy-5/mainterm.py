#!/usr/bin/env python3
"""Numerical test of the main term of Section 7 (the sum (7.5)+(7.6)+(7.8)) in a two-scale model.

u = sum_n u_n(t,y) exp(i n M x), y = x/M.  Dispersion (nM+m/M)^2 = n^2M^2 + 2nm + m^2/M^2.
Quintic case p=5 (q=2): f=|u|^4u, V=3|u|^4, U=2u^3 ubar, S=f_zzz=6 ubar^2.
Background p = plane wave (|p| const, so V(p)=V_0 as in the text up to (T2)); z = n=0 mode of the backward
solution of iZ_t+Z_xx = Df(u)Z + r, Z(T)=0, with a forcing r in the n=0 sector only.
Hidden waves: n=3 (e'), n=6 (e_1), n=-2 (v_2).  Prediction for the n=7 part of Z(0):
   Z_7(0) = i int_0^T S(-t)[ {D_zS(p)+i(a6+a3+a_{-2}-a7)S(p)} u_6 u_3 u_{-2} ](t) dt,
   a_i(t,y) = int_t^T v'(s,y+2i(s-t)) ds,  v'=2Re(V_z(p) z).
(P_psi = <i Z_7(0),psi>, D(P1-P0) = -B_0.)"""
import numpy as np, sys, time
def run(M, T=0.5, dt=None, eps=3e-3, Nx=32, Ny=16, kap=1, verbose=True):
    n = np.fft.fftfreq(Nx, 1.0/Nx); m = np.fft.fftfreq(Ny, 1.0/Ny)
    n2, m2 = np.meshgrid(n, m, indexing="ij")
    om = n2**2*M**2 + 2*n2*m2 + m2**2/M**2
    y = 2*np.pi*np.arange(Ny)/Ny
    p0 = 0.9*np.exp(0.4j); V0 = 3*abs(p0)**4
    F = lambda g: np.fft.fft2(g)/(Nx*Ny); Fi = lambda g: np.fft.ifft2(g)*(Nx*Ny)
    f = lambda u: np.abs(u)**4*u
    def Df(u, Z):
        a2 = np.abs(u)**2
        return 3*a2**2*Z + 2*a2*u**2*np.conj(Z)
    # initial data
    amp = {3: 1+0.5*np.exp(1j*y)-0.3j*np.exp(-1j*y), 6: 0.7-0.4j*np.exp(1j*y)+0.2*np.exp(2j*y), -2: 1j+0.6*np.exp(-1j*y)}
    U0 = np.zeros((Nx, Ny), complex)
    U0[0, kap] = p0
    for k, g in amp.items(): U0[k % Nx, :] += eps*np.fft.fft(g)/Ny
    def rf(t):                      # forcing, n=0 sector, slow modes in y
        R = np.zeros((Nx, Ny), complex)
        R[0, 0] = 1.3*np.cos(5*t)+0.4j; R[0, 1] = 0.8j*np.sin(3*t)+0.5; R[0, 2] = -0.6+0.9j*np.cos(2*t); R[0, -1 % Ny] = 0.7*np.exp(2j*t); R[0, 3] = 0.5j
        return R
    if dt is None: dt = 0.25/(M**2*Nx**2/4)
    J = int(np.ceil(T/dt)); dt = T/J
    def rhsu(t, a):
        e = np.exp(-1j*om*t); return -1j*np.conj(e)*F(f(Fi(e*a)))
    def rhs2(t, a, b):
        e = np.exp(-1j*om*t); u = Fi(e*a); Z = Fi(e*b)
        return -1j*np.conj(e)*F(f(u)), -1j*np.conj(e)*(F(Df(u, Z))+rf(t))
    a = U0.copy(); t = 0.0
    for j in range(J):
        k1 = rhsu(t, a); k2 = rhsu(t+dt/2, a+dt/2*k1); k3 = rhsu(t+dt/2, a+dt/2*k2); k4 = rhsu(t+dt, a+dt*k3)
        a = a+dt/6*(k1+2*k2+2*k3+k4); t += dt
    b = np.zeros_like(a); h = -dt
    every = max(1, J//2000); J = J  # store z on a coarse grid
    ts, zs = [t], [np.zeros(Ny, complex)]
    for j in range(J):
        k1, l1 = rhs2(t, a, b); k2, l2 = rhs2(t+h/2, a+h/2*k1, b+h/2*l1); k3, l3 = rhs2(t+h/2, a+h/2*k2, b+h/2*l2); k4, l4 = rhs2(t+h, a+h*k3, b+h*l3)
        a = a+h/6*(k1+2*k2+2*k3+k4); b = b+h/6*(l1+2*l2+2*l3+l4); t += h
        if (j+1) % every == 0 or j == J-1:
            ts.append(t); zs.append((np.exp(-1j*om[0]*t)*b[0]).copy())
    err_u = np.abs(a-U0).max()
    Z7 = b[7]                       # Fourier coefficients in y of the n=7 part at t=0
    # ---- prediction
    ts = np.array(ts[::-1]); zs = np.array(zs[::-1]); K = len(ts)
    p = np.array([p0*np.exp(1j*kap*y - 1j*(kap**2/M**2+abs(p0)**4)*s) for s in ts])
    z = np.array([np.fft.ifft(q)*Ny for q in zs])
    vp = 2*np.real(6*p*np.conj(p)**2*z)
    vph = np.fft.fft(vp, axis=1)/Ny
    w = np.zeros(K); d = np.diff(ts); w[:-1] += d/2; w[1:] += d/2
    def alpha(i):                   # int_t^T v'(s,y+2i(s-t)) ds, trapezoidal rule, mode by mode
        G = vph*np.exp(2j*i*np.outer(ts, m)); cum = np.zeros_like(G)
        inc = (G[1:]+G[:-1])/2*d[:, None]; cum[:-1] = np.cumsum(inc[::-1], axis=0)[::-1]
        return np.real(np.fft.ifft(cum*np.exp(-2j*i*np.outer(ts, m)), axis=1)*Ny)
    al = {i: alpha(i) for i in (6, 3, -2, 7)}
    def free(i):
        g = np.fft.fft(eps*amp[i])/Ny
        return np.array([np.fft.ifft(g*np.exp(-1j*(2*i*m+m**2/M**2)*s))*Ny*np.exp(-1j*V0*s) for s in ts])
    prod = free(6)*free(3)*free(-2)
    S = 6*np.conj(p)**2; DS = 12*np.conj(p)*np.conj(z)
    def back(co):
        G = np.fft.fft(co*prod, axis=1)/Ny*np.exp(1j*(14*np.outer(ts, m)+m[None, :]**2/M**2*ts[:, None]))*np.exp(1j*V0*ts)[:, None]
        return 1j*np.einsum("t,tm->m", w, G)
    terms = {"DzS": back(DS), "a6": back(1j*al[6]*S), "a3": back(1j*al[3]*S), "a-2": back(1j*al[-2]*S), "a7": back(1j*al[7]*S)}
    pred = terms["DzS"]+terms["a6"]+terms["a3"]+terms["a-2"]-terms["a7"]
    nm = lambda g: np.linalg.norm(g)
    if verbose:
        print("M=%d dt=%.2e steps=%d reversibility=%.1e" % (M, dt, J, err_u))
        print("  |Z7|/eps^3 = %.5f, |pred|/eps^3 = %.5f, relative error = %.2e" % (nm(Z7)/eps**3, nm(pred)/eps**3, nm(Z7-pred)/nm(Z7)))
        print("  sizes of the five terms / eps^3:", {k: round(float(nm(v)/eps**3), 4) for k, v in terms.items()})
        # least squares fit of the five coefficients
        B = np.array([terms[k] for k in ("DzS", "a6", "a3", "a-2", "a7")]).T
        A = np.vstack([B.real, B.imag]); r = np.concatenate([Z7.real, Z7.imag])
        co, *_ = np.linalg.lstsq(A, r, rcond=None)
        print("  least squares coefficients of (DzS,i a6 S,i a3 S,i a-2 S,i a7 S):", np.round(co, 3), " cond=%.1e" % np.linalg.cond(A))
    return nm(Z7-pred)/nm(Z7)
if __name__ == "__main__":
    for M in [int(s) for s in sys.argv[1:]] or [6, 12]:
        t0 = time.time(); run(M); print("  (%.0f s)" % (time.time()-t0))
