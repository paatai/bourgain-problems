# Remark 2.1a (i): is the part of low waves with high time frequencies O(M^{-B}) ? Spectrum in time of a_k(t)=exp(it(k^2+V0)) u_k(t), |k|<=2
import numpy as np, scipy.fft as sf, sys
L=8; theta=int(sys.argv[1]); T=0.4; W=1; rng=np.random.default_rng(int(sys.argv[2]))
K=theta*L; N=sf.next_fast_len(6*K+8); n=np.arange(-K,K+1); k=n/L; idx=n%N
def phys(a):
    b=np.zeros(N,complex); b[idx]=a; return sf.ifft(b)*N
spec=lambda f: sf.fft(f)[idx]/N
f=lambda z:(np.abs(z)**4)*z
var=2/(2*np.pi*L)/(1+k**2); u=np.sqrt(var/2)*(rng.normal(size=k.size)+1j*rng.normal(size=k.size))
A=1+k**2; h=.004; Ex=np.exp(-A*h); ph=(1-Ex)/A; sg=np.sqrt((1-np.exp(-2*A*h))/A/(2*np.pi*L)); V0=[]
for i in range(1000):
    u=Ex*u-ph*spec(f(phys(u)))+sg*(rng.normal(size=k.size)+1j*rng.normal(size=k.size))
    if i>300: V0.append(np.mean(3*np.abs(phys(u))**4))
V0=np.mean(V0); dt=0.6/theta**2; m=int(np.ceil(T/dt)); dt=T/m; E=np.exp(-1j*(k**2+V0)*dt/2)
r=lambda a: spec(f(phys(a)))-V0*a
sel=np.abs(k)<=2; rec=np.zeros((m+1,sel.sum()),complex); rec[0]=u[sel]; y=u
for i in range(1,m+1):
    a=y;k1=-1j*r(a); a2=E*(a+dt/2*k1); k2=-1j*r(a2); a3=E*a+dt/2*k2; k3=-1j*r(a3); a4=E*E*a+dt*E*k3; k4=-1j*r(a4)
    y=E*E*a+dt/6*(E*E*k1+2*E*(k2+k3)+k4); rec[i]=y[sel]
t=np.arange(m+1)*dt; a=rec*np.exp(1j*np.outer(t,k[sel]**2+V0))
x=t/T; win=np.where((x>0)&(x<1),np.exp(4-1/np.maximum(x*(1-x),1e-9)),0)
S=np.abs(np.fft.fft(a*win[:,None],axis=0)*dt)**2; om=np.abs(np.fft.fftfreq(m+1,dt)*2*np.pi)
print('theta',theta,'steps',m); prev=None
for j in range(6,18):
    b=(om>=2**j)&(om<2**(j+1))
    if 2**(j+1)>np.pi/dt or b.sum()==0: break
    amp=np.sqrt(S[b].sum()/(S.sum()/ (a.shape[1]) )/a.shape[1])      # relative L2-in-time amplitude of the band
    print('  Omega=2^%2d  relative size of modulation ~Omega: %.2e  local slope %s'%(j,amp,'' if prev is None else '%.2f'%np.log2(amp/prev))); prev=amp
