# Remark in AUDIT-CONSTRUCTOR-2.md, Section 6: the first step of the method (projection R_-^x and passage to the slices)
# loses c log(1/delta) for EVERY outer function Psi, and also if the functional is carried exactly by the strip.
#   (i)  R_-^x(Psi^{-1/2}(x) P_rho(x-y)) = Psi^{-1/2}(rho e^{iy}) phi(y-x),  phi(s)=1/(1-rho e^{is})
#   (ii) I(Psi) = iint |Psi(x)|^{1/2} |Psi(rho e^{iy})|^{-1/2} |phi(y-x)| dx dy  >=  c int|phi|
#   (iii) int |phi_1|, phi_1 = R_- of the normalised indicator of |s|<delta
import numpy as np
rng=np.random.default_rng(47)
def k_(n): return np.fft.fftfreq(n,1/n)
def outer(logabs):
    n=len(logabs); c=np.fft.fft(logabs); k=k_(n); m=np.where(k>0,2.,0.); m[0]=1.; m[n//2]=0.
    return c/n*m                                   # Fourier coefficients (k>=0) of log Psi
def ev(c,r,s=1.):                                 # Psi^s(r e^{ix}); the power is taken in log Psi (Psi itself may wind around 0)
    n=len(c); k=k_(n); return np.exp(s*np.fft.ifft(c*np.where(k>=0,r**np.abs(k),0.)*n))
n=2048; x=2*np.pi*np.arange(n)/n; k=k_(n)
print("(i),(ii)  delta   max error of (i), smooth Psi   min over 40 functions Psi of I(Psi)/int|phi|     int|phi|")
for d in (1/4,1/16,1/64,1/128):
    rho=1-d; phi=1/(1-rho*np.exp(1j*x)); L1=np.mean(np.abs(phi)); worst=9e9; err=0.
    for it in range(40):
        kind=it%4
        if kind==0: la=rng.normal()*2*np.cos(x*rng.integers(1,8)+rng.uniform(0,6))
        elif kind==1: la=np.cumsum(rng.normal(size=n))*0.05; la-=np.linspace(0,1,n)*(la[-1]-la[0])
        elif kind==2: la=np.log1p(rng.uniform(1,400)*(np.abs(((x-rng.uniform(0,6)+np.pi)%(2*np.pi))-np.pi)<d*rng.uniform(.3,5)))
        else: la=rng.uniform(1,6)*(np.sin(x*rng.integers(1,60))>0)
        c=outer(la-la.min()); Psi1=ev(c,1.0); Psir=ev(c,rho)
        A=np.abs(Psi1)**.5; h=np.abs(Psir)**-.5
        conv=np.real(np.fft.ifft(np.fft.fft(A)*np.fft.fft(np.abs(phi))))/n   # int A(x)|phi(y-x)|dx (|phi| even)
        worst=min(worst,np.mean(conv*h)/L1)
        if kind==0:            # smooth log|Psi| only; the others are not resolved by the grid in (i)
            s=(x[:,None]-x[None,::64]); P=(1-rho**2)/np.abs(np.exp(1j*s)-rho)**2
            g=ev(c,1.0,-.5)[:,None]*P; G=np.fft.fft(g,axis=0); G[k>0]=0; lhs=np.fft.ifft(G,axis=0)
            rhs=ev(c,rho,-.5)[None,::64]/(1-rho*np.exp(-1j*s))
            err=max(err,np.max(np.abs(lhs-rhs))/np.max(np.abs(rhs)))
    print(f"          1/{int(1/d):<5d} {err:9.1e}                      {worst:6.3f}                                   {L1:6.3f}")
print("(iii) int|R_-(normalised indicator of |s|<delta)|:",end=' ')
N=2**20; s=2*np.pi*np.arange(N)/N; kk=k_(N)
for d in (2**-2,2**-4,2**-6,2**-8,2**-10):
    a=(np.abs(((s+np.pi)%(2*np.pi))-np.pi)<d).astype(float); a/=a.mean(); g=np.fft.fft(a); g[kk>0]=0
    print(f"{np.mean(np.abs(np.fft.ifft(g))):.2f}",end=' ')
print()
