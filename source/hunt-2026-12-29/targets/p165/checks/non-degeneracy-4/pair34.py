# Numerical test of the cancellation behind Lemma 3.4 / case (E) of 6.5: Z = linearised flow started from low modes only (Z_h(0)=0; time reversed setting)
import numpy as np, scipy.fft as sf, sys, time
L=int(sys.argv[1]); Lams=[int(a) for a in sys.argv[2].split(',')]; T=float(sys.argv[3]); seed=int(sys.argv[4]); W=int(sys.argv[5])
rng=np.random.default_rng(seed); theta=4*max(Lams)
class Grid:
    def __init__(s,kmax):
        s.K=kmax*L; s.N=sf.next_fast_len(6*s.K+8); s.n=np.arange(-s.K,s.K+1); s.k=s.n/L; s.idx=s.n%s.N
    def phys(s,a):
        b=np.zeros(s.N,complex); b[s.idx]=a; return sf.ifft(b,workers=W)*s.N
    def spec(s,f): return sf.fft(f,workers=W)[s.idx]/s.N
G=Grid(theta); k=G.k; var=2/(2*np.pi*L)/(1+k**2)
def f(z): a=np.abs(z)**2; return a*a*z
u=np.sqrt(var/2)*(rng.normal(size=k.size)+1j*rng.normal(size=k.size))
A=(1+k**2); h=0.004; Ex=np.exp(-A*h); ph=(1-Ex)/A; sg=np.sqrt((1-np.exp(-2*A*h))/A/(2*np.pi*L)); V0=[]
for i in range(1200):
    u=Ex*u-ph*G.spec(f(G.phys(u)))+sg*(rng.normal(size=k.size)+1j*rng.normal(size=k.size))
    if i>400 and i%10==0: V0.append(np.mean(3*np.abs(G.phys(u))**4))
V0=np.mean(V0)
Z=np.where(np.abs(k)<=1,1.0,0.0)*(rng.normal(size=k.size)+1j*rng.normal(size=k.size)); Z/=np.sqrt(np.sum(np.abs(Z)**2))   # rms of Z(0)=1
def rhs(y):
    zu=G.phys(y[0]); zz=G.phys(y[1]); a=np.abs(zu)**2
    Fu=G.spec(a*a*zu)-V0*y[0]; FZ=G.spec(3*a*a*zz+2*a*zu*zu*np.conj(zz))-V0*y[1]
    return np.array([Fu,FZ])
dt=0.8/theta**2; n=int(np.ceil(T/dt)); dt=T/n; E=np.exp(-1j*(k**2+V0)*dt/2); y=np.array([u,Z]); t0=time.time()
def flat(kabs,Lam):
    x=np.clip(kabs-Lam,0,1); g=lambda y: np.where(y>0,np.exp(-1/np.maximum(y,1e-12)),0); return g(1-x)/(g(1-x)+g(x))
acc={Lam:np.zeros(6) for Lam in Lams}; cnt=0
for i in range(1,n+1):
    a=y;k1=-1j*rhs(a); a2=E*(a+dt/2*k1); k2=-1j*rhs(a2); a3=E*a+dt/2*k2; k3=-1j*rhs(a3); a4=E*E*a+dt*E*k3; k4=-1j*rhs(a4)
    y=E*E*a+dt/6*(E*E*k1+2*E*(k2+k3)+k4)
    if i>=n//2 and i%(n//16)==0:
        cnt+=1
        for Lam in Lams:
            q=1-flat(np.abs(k),Lam); hh=G.phys(q*y[0]); Zh=G.phys(q*y[1]); pr=np.conj(hh)*Zh
            sp=sf.fft(pr)/G.N; fr=sf.fftfreq(G.N,1/G.N)/L; low=np.abs(fr)<=1; sp=np.where(low,sp,0); z=sf.ifft(sp)*G.N
            acc[Lam]+=np.array([np.mean((2*z.real)**2),np.mean((2*z.imag)**2),np.mean(np.abs(Zh)**2),np.mean(np.abs(hh)**2),np.mean(np.abs(2*pr.real)**2),0])
print(f'L={L} theta={theta} T={T} seed={seed} steps={n} V0={V0:.3f} time {time.time()-t0:.0f}s  rms Z(T)={np.sqrt(np.sum(np.abs(y[1])**2)):.3f}')
R=[]
for Lam in Lams:
    v=np.sqrt(acc[Lam]/cnt); R.append(v); print('  Lam %3d  rms P_{<=1} 2Re(conj h Z_h) %.3e   rms P_{<=1} 2Im %.3e  ratio %.3f   rms Z_h %.3e  rms h %.3e  rms 2Re (all freq) %.3e'%(Lam,v[0],v[1],v[0]/v[1],v[2],v[3],v[4]))
R=np.array(R); x=np.log(Lams)
print('  slopes: Re %.2f  Im %.2f  Z_h %.2f  h %.2f'%tuple(np.polyfit(x,np.log(R[:,j]),1)[0] for j in range(4)))
