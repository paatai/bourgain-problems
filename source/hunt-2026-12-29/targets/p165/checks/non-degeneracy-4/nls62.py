# Numerical scaling test for Lemma 6.2 (quintic NLS, Gibbs data by Langevin sampling). Evidence only, no proof.
import numpy as np, scipy.fft as sf, sys, time
L=int(sys.argv[1]); Lams=[int(a) for a in sys.argv[2].split(',')]; T=float(sys.argv[3]); seed=int(sys.argv[4]); W=int(sys.argv[5]) if len(sys.argv)>5 else 2
rng=np.random.default_rng(seed)
theta=4*max(Lams)
def good(n):
    return sf.next_fast_len(n)
class Grid:
    def __init__(s,kmax):                      # modes n/L , |n|/L<=kmax ; dealiased for quintic: N>=6*kmax*L
        s.K=kmax*L; s.N=good(6*s.K+8); s.n=np.arange(-s.K,s.K+1); s.k=s.n/L; s.idx=s.n%s.N
    def phys(s,a):
        b=np.zeros(s.N,complex); b[s.idx]=a; return sf.ifft(b,workers=W)*s.N
    def spec(s,f): return sf.fft(f,workers=W)[s.idx]/s.N
G=Grid(theta)
k=G.k
var=2/(2*np.pi*L)/(1+k**2)                     # E|u_n|^2 of the Gaussian field
# ---- Langevin sampling of mu ~ exp(-int F) dGauss, F=|u|^6/6  (exponential Euler, small step)
def f(z): a=np.abs(z)**2; return a*a*z
u=np.sqrt(var/2)*(rng.normal(size=k.size)+1j*rng.normal(size=k.size))
A=(1+k**2); h=0.004; Ex=np.exp(-A*h); ph=(1-Ex)/A; sg=np.sqrt((1-np.exp(-2*A*h))/A/(2*np.pi*L))   # du=-Au dt - f dt + sqrt2 dW ; stationary var 2/(2 pi L A)
acc=[]; t0=time.time()
for i in range(1500):
    F=G.spec(f(G.phys(u)))
    u=Ex*u-ph*F+sg*(rng.normal(size=k.size)+1j*rng.normal(size=k.size))
    if i>=500 and i%10==0:
        z=np.abs(G.phys(u))**2; acc.append((np.mean(3*z*z),np.mean(z)))
acc=np.array(acc); V0=acc[:,0].mean(); 
print(f'L={L} theta={theta} T={T} seed={seed}: V0={V0:.4f} (+-{acc[:,0].std()/np.sqrt(20):.4f}) E|u|^2={acc[:,1].mean():.4f}  sampling {time.time()-t0:.0f}s',flush=True)
def flat(kabs,Lam):                            # smooth symbol 1 on |k|<=Lam, 0 on |k|>=Lam+1
    x=np.clip(kabs-Lam,0,1); 
    with np.errstate(divide='ignore',over='ignore'):
        g=lambda y: np.where(y>0,np.exp(-1/np.maximum(y,1e-12)),0)
        return g(1-x)/(g(1-x)+g(x))
class Sys: pass
def heatf(z,s):                                # exp(s Delta)(|z|^4 z), Delta=4 d dbar : |z|^4z+ s*24|z|^2z + s^2*96 z
    a=np.abs(z)**2; return (a*a+24*s*a+96*s*s)*z
systems=[]
for Lam in Lams:
    for kind in ('smooth+s','sharp+s','smooth,s=0'):
        S=Sys(); S.Lam=Lam; S.kind=kind; S.g=Grid(Lam+1); kk=S.g.k
        S.P=flat(np.abs(kk),Lam) if kind!='sharp+s' else (np.abs(kk)<=Lam+1e-9).astype(float)
        full=flat(np.abs(k),Lam) if kind!='sharp+s' else (np.abs(k)<=Lam+1e-9).astype(float)
        S.sp=0.25*np.sum((1-full)**2*var)
        S.s=S.sp if kind!='smooth,s=0' else 0.0
        S.off=G.K-S.g.K; S.a=u[S.off:S.off+2*S.g.K+1].copy()
        S.rhs=(lambda S: (lambda a: S.P*(S.g.spec(heatf(S.g.phys(S.P*a),S.s))-V0*S.P*a)))(S)
        S.k=kk; systems.append(S)
full=Sys(); full.a=u.copy(); full.k=k; full.rhs=lambda a: G.spec(f(G.phys(a)))-V0*a
allsys=[full]+systems
dt=0.8/theta**2; n=int(np.ceil(T/dt)); dt=T/n
for S in allsys:
    S.E=np.exp(-1j*(S.k**2+V0)*dt/2)
def step(S):
    a=S.a;E=S.E;r=S.rhs
    k1=-1j*r(a); a2=E*(a+dt/2*k1); k2=-1j*r(a2); a3=E*a+dt/2*k2; k3=-1j*r(a3); a4=E*E*a+dt*E*k3; k4=-1j*r(a4)
    S.a=E*E*a+dt/6*(E*E*k1+2*E*(k2+k3)+k4)
print('steps',n,'grid',G.N,flush=True)
M0=np.sum(np.abs(full.a)**2); t0=time.time(); marks={n//4,n//2,n}
for i in range(1,n+1):
    for S in allsys: step(S)
    if i in marks:
        print(f' t={i*dt:.4f} mass drift {np.sum(np.abs(full.a)**2)/M0-1:.1e} elapsed {time.time()-t0:.0f}s',flush=True)
        for kind in ('smooth+s','sharp+s','smooth,s=0'):
            row=[]
            for S in systems:
                if S.kind!=kind: continue
                d=S.P*(full.a[S.off:S.off+2*S.g.K+1]-S.a)
                lo=np.abs(S.k)<=S.Lam/2
                row.append((S.Lam,np.sqrt(np.sum(np.abs(d)**2)),np.sqrt(np.sum(np.abs(d[lo])**2))))
            row=np.array(row)
            sl=np.polyfit(np.log(row[:,0]),np.log(row[:,1]),1)[0] if len(row)>1 else float('nan')
            sl2=np.polyfit(np.log(row[:,0]),np.log(row[:,2]),1)[0] if len(row)>1 else float('nan')
            print('   %-11s'%kind,' rms s:',' '.join('%3d:%.3e'%(r[0],r[1]) for r in row),' slope %.2f'%sl,' | |k|<=Lam/2:',' '.join('%.3e'%r[2] for r in row),' slope %.2f'%sl2,flush=True)
