# Illustration for Remark 2.1a (i).  Quintic NLS (p=5) on T_L with (truncated) Gaussian data E|u_n|^2=2/(1+n^2).
# rho = P_{j0}(product of waves <= y).  High part = chi(|D_t|>Omega) of eta(t)*rho, eta a smooth bump inside [0,T]
# (so the kink at t=0,T from the extension by free waves is NOT seen; only the interior effect is measured).
# Control: the same quantity for the free evolution of the same data.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
L=8; nmax=64; Ngrid=4096
n=np.fft.fftfreq(Ngrid,1.0/Ngrid)/L
x=np.arange(Ngrid)*2*np.pi*L/Ngrid
mask=np.abs(n)<=nmax
g=(rng.normal(size=Ngrid)+1j*rng.normal(size=Ngrid))/np.sqrt(1+n**2)*mask   # E|g|^2=2/(1+n^2)
uh0=g/np.sqrt(2*np.pi*L)*Ngrid      # numpy normalisation: u(x)=ifft(uh)
T=1.0; dt=1.0/20000; steps=int(round(T/dt)); every=2
def smooth_low(k,m):                 # 1 for |k|<=m, 0 for |k|>=2m
    t=np.clip((np.abs(k)/m-1),0,1); 
    f=lambda s: np.where(s>0,np.exp(-1/np.maximum(s,1e-12)),0)
    return f(1-t)/(f(1-t)+f(t))
y=2.0; j0=0.5
lowy=smooth_low(n,y); pj=smooth_low(n,j0)-smooth_low(n,j0/2)
half=np.exp(-1j*n**2*dt/2)
def run(nl):
    uh=uh0.copy(); out={'u':[], 'mass':[], 'quart':[]}
    for s in range(steps+1):
        if s%every==0:
            v=np.fft.ifft(uh*lowy)
            out['u'].append(v[::16].copy())
            m=np.abs(v)**2
            out['mass'].append(np.fft.ifft(np.fft.fft(m)*pj)[::16].copy())
            out['quart'].append(np.fft.ifft(np.fft.fft(m*m)*pj)[::16].copy())
        uh=uh*half
        if nl:
            u=np.fft.ifft(uh); u=u*np.exp(-1j*np.abs(u)**4*dt); uh=np.fft.fft(u)*mask
        uh=uh*half
    return {k:np.array(v) for k,v in out.items()}
A=run(True); F=run(False)
nt=A['u'].shape[0]; t=np.arange(nt)*dt*every
s=(t/T-0.5)*2
eta=np.where(np.abs(s)<1,np.exp(1-1/np.maximum(1-s**2,1e-12)),0)
tau=np.fft.fftfreq(nt,dt*every)*2*np.pi
def high(f,Om):
    fh=np.fft.fft(f*eta[:,None],axis=0)*(1-smooth_low(tau,Om))[:,None]
    return np.abs(np.fft.ifft(fh,axis=0)).max()
print("sup of rho (full): NLS", {k:round(float(np.abs(v).max()),3) for k,v in A.items()})
print("Omega   |  u_{<=y}: NLS, free |  P_j0|u_y|^2: NLS, free |  P_j0|u_y|^4: NLS, free")
for Om in [50,100,200,400,800,1600,3200]:
    print("%6d "%Om,"  ".join("%.2e %.1e |"%(high(A[k],Om),high(F[k],Om)) for k in ('u','mass','quart')))
