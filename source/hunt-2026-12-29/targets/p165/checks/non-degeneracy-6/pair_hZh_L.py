# Test of the cancellation of Lemma 3.4 in the full equation (p = 5 or 7) on the circle of length 2 pi L, Gaussian data.
# i u_t + u_xx = P_{<=K}(|u|^{2q} u), p=2q+1;  Z: linearised equation, Z(0)=0 (time reversed form of Z(T)=0), driven by a source in the modes |n|<=1.
# h=P_{>Lam}u, Z_h=P_{>Lam}Z.  Compared: the parts with frequencies |j|<=2 of 2Re(conj(h)Z_h) and of 2Im(conj(h)Z_h) (no cancellation expected in the second one).
import numpy as np, scipy.fft as sf, sys, time
L=int(sys.argv[1]); K=int(sys.argv[2]); T=float(sys.argv[3]); cdt=float(sys.argv[4]); B=int(sys.argv[5]); seed=int(sys.argv[6]); amp=float(sys.argv[7]); q=int(sys.argv[8]) if len(sys.argv)>8 else 2
Nx=(2*q+2)*K*L; Nx=sf.next_fast_len(Nx); idx=np.rint(np.fft.fftfreq(Nx,1.0/Nx)).astype(int); n=idx/L; mask=(np.abs(n)<=K)
rng=np.random.default_rng(seed)
g=(rng.normal(size=(B,Nx))+1j*rng.normal(size=(B,Nx)))
U=amp*g/np.sqrt(1+n**2)*mask/np.sqrt(2*np.pi*L)
Z=np.zeros_like(U)
low1=np.where(np.abs(n)<=1)[0]
r=np.zeros((B,Nx),complex); r[:,low1]=(rng.normal(size=(B,len(low1)))+1j*rng.normal(size=(B,len(low1))))/np.sqrt(2*len(low1))
dt=cdt/K**2; steps=int(round(T/dt)); half=np.exp(-1j*n**2*dt/2)*mask
def fwd(a): return sf.fft(a,axis=1,workers=4)/Nx
def inv(a): return sf.ifft(a,axis=1,workers=4)*Nx
t0=time.time()
for s in range(steps):
    U*=half; Z*=half
    u=inv(U); z=inv(Z)
    a2=u.real**2+u.imag**2; ph=np.exp(-1j*dt*a2**q)
    dre=2*q*a2**(q-1)*(u.real*z.real+u.imag*z.imag)
    z=(z-1j*dt*dre*u)*ph; u=u*ph
    U=fwd(u)*mask; Z=fwd(z)*mask-1j*dt*r
    U*=half; Z*=half
print(f"p={2*q+1} L={L} K={K} T={T} dt={dt:.2e} steps={steps} amp={amp} time={time.time()-t0:.0f}s sup|u|={np.abs(inv(U)).max():.2f} ||Z||={np.sqrt((np.abs(Z)**2).sum(axis=1)).mean():.2f}")
low=np.where(np.abs(n)<=2)[0]
nrm=lambda A: np.sqrt((np.abs(A)**2).sum(axis=1)*2*np.pi*L)
rms=lambda v: np.sqrt((v**2).mean())
Lam=4
while Lam<=K//2:
    m=(np.abs(n)>Lam); h=inv(U*m); zh=inv(Z*m); w=h.conj()*zh
    R=rms(nrm(fwd(2*w.real)[:,low])); I=rms(nrm(fwd(2*w.imag)[:,low]))
    print(f"  Lam={Lam:4d}  low Re={R:.3e}  low Im={I:.3e} (x Lam={I*Lam:.2f})  ratio={R/I:.2e}  ratio*Lam^(1/4)={R/I*Lam**0.25:.2e}")
    Lam*=2
