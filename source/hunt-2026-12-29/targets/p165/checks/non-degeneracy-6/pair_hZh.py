# Numerical test of the cancellation of Lemma 3.4 in the full quintic equation on the circle (L=1), Gaussian data.
# i u_t + u_xx = |u|^4 u (modes <= K), Z = solution of the linearised equation, Z(0)=0 (time reversed form of Z(T)=0),
# driven by a source in the modes |n|<=1.  h=P_{>Lam}u, Z_h=P_{>Lam}Z.  Low part of 2Re(conj(h) Z_h) against the trivial bound.
import numpy as np, scipy.fft as sf, sys, time
p=5; q=(p-1)//2
Nx=int(sys.argv[1]); T=float(sys.argv[2]); dt=float(sys.argv[3]); B=int(sys.argv[4]); seed=int(sys.argv[5])
K=Nx//6; n=np.fft.fftfreq(Nx,1.0/Nx); mask=(np.abs(n)<=K)
rng=np.random.default_rng(seed)
g=(rng.normal(size=(B,Nx))+1j*rng.normal(size=(B,Nx)))/np.sqrt(2)
amp=float(sys.argv[6]) if len(sys.argv)>6 else 1.0
U=amp*g/np.sqrt(1+n**2)*mask*np.sqrt(2)/np.sqrt(2*np.pi)   # coefficients of e^{inx}
Z=np.zeros_like(U)
r=np.zeros((B,Nx),complex)
for m,c in ((0,1.0),(1,0.8),(-1,0.6j)): r[:,m]=c
half=np.exp(-1j*n**2*dt/2)*mask
# source: i Z_t = ... + r  => Z += -i r dt
steps=int(round(T/dt)); t0=time.time()
def fwd(a): return sf.fft(a,axis=1,workers=8)/Nx
def inv(a): return sf.ifft(a,axis=1,workers=8)*Nx
Lams=[16,32,64,128,256]
for s in range(steps):
    U*=half; Z*=half
    u=inv(U); z=inv(Z)
    a2=(u*u.conj()).real; ph=np.exp(-1j*dt*a2**q)
    dre=2*q*a2**(q-1)*(u.conj()*z).real
    z=(z-1j*dt*dre*u)*ph; u=u*ph
    U=fwd(u)*mask; Z=fwd(z)*mask-1j*dt*r
    U*=half; Z*=half
print('time',time.time()-t0,'steps',steps,'sup|u|',np.abs(inv(U)).max(axis=1).round(2),'||Z||',np.sqrt((np.abs(Z)**2).sum(axis=1)).round(2))
for L in Lams:
    if L>K//2: continue
    m=(np.abs(n)>L)
    h=inv(U*m); zh=inv(Z*m)
    E=fwd(2*(h.conj()*zh).real); E1=fwd(2*(h.conj()*zh).imag)
    low=np.sqrt((np.abs(E[:,[0,1,2,-1,-2]])**2).sum(axis=1)); lowi=np.sqrt((np.abs(E1[:,[0,1,2,-1,-2]])**2).sum(axis=1))
    triv=2*np.sqrt((np.abs(U*m)**2).sum(axis=1)*(np.abs(Z*m)**2).sum(axis=1))
    rms=lambda v: np.sqrt((v**2).mean())
    print(f"Lam={L:4d}  trivial={rms(triv):.3e} (x Lam={rms(triv)*L:.2f})  low Re={rms(low):.3e} (x Lam^1.25={rms(low)*L**1.25:.2f}, x Lam^1.5={rms(low)*L**1.5:.2f})  low Im={rms(lowi):.3e} (x Lam={rms(lowi)*L:.2f})")
