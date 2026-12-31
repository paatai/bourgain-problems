#!/usr/bin/env python3
"""Test of the cancellation in Lemma 3.4 (sixth audit).  Free fast wave H (frequencies >= g), real slow potential v1'(t,x) with
frequencies <= m'.  Z_h(t) = i int_t^T S(t-s) v1'(s) S(s-t) H ds = i a H with a self-adjoint.
Measure || P_{<=j*} 2 Re( conj(H) i a H ) || for (i) v1' real, (ii) v1' with a random complex phase (a not self-adjoint),
and compare with sup|H|^2 * j* m' T.   Numerical evidence only."""
import numpy as np
rng=np.random.default_rng(1)
def run(L,g,mp,jstar,T=1.0,nt=4000,width=1.0,real=True):
    N=2**int(np.ceil(np.log2(8*g*L)))               # grid on [0,2 pi L)
    n=np.fft.fftfreq(N,1.0/N)/L                       # frequencies in Z/L
    dx=2*np.pi*L/N
    Hh=np.zeros(N,complex); sel=(n>=g)&(n<=g+width*g)
    Hh[sel]=(rng.normal(size=sel.sum())+1j*rng.normal(size=sel.sum()))
    H=np.fft.ifft(Hh); H/=np.sqrt(np.mean(abs(H)**2))
    # slow potential: free waves with frequencies <= mp, modulated in time
    ms=(abs(n)<=mp)
    v0=np.zeros(N,complex); v0[ms]=(rng.normal(size=ms.sum())+1j*rng.normal(size=ms.sum()))
    Hh=np.fft.fft(H)
    acc=np.zeros(N,complex); vn=0
    dt=T/nt
    for k in range(nt):
        tau=(k+.5)*dt
        v=np.fft.ifft(v0*np.exp(-1j*n**2*tau)*np.exp(1j*3*tau))
        v=2*v.real if real else 2*v
        if k==0: vn=np.sqrt(np.mean(abs(v)**2))
        w=np.fft.ifft(Hh*np.exp(-1j*n**2*tau))        # S(tau) H
        acc+=np.fft.fft(v*w)*np.exp(1j*n**2*tau)*dt   # S(-tau)[v S(tau)H]
    Z=1j*np.fft.ifft(acc)/vn
    E=2*(np.conj(H)*Z).real
    Eh=np.fft.fft(E); Eh[abs(n)>jstar]=0
    low=np.sqrt(np.mean(abs(np.fft.ifft(Eh))**2))
    full=np.sqrt(np.mean(E**2))
    return low,full,np.sqrt(np.mean(abs(Z)**2)),abs(H).max()
print(' L   g    m*     j*   | low part/|H|^2|Z| real v   | complex v   | j* m\' T')
for (L,g,mp,js) in [(32,64,0.25,0.5),(32,64,0.25,0.25),(32,64,0.125,0.25),(64,64,0.0625,0.25),(64,64,0.0625,0.125)]:
    a=run(L,g,mp,js,real=True); b=run(L,g,mp,js,real=False)
    print(f'{L:4d}{g:5d}{mp:8.4f}{js:8.4f} | {a[0]:.3e} (all freq. {a[1]:.2e}, |Z|={a[2]:.2e}) | {b[0]:.3e} (|Z|={b[2]:.2e}) | {js*mp:.3e}')
