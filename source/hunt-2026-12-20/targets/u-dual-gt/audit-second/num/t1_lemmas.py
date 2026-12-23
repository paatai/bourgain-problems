# Independent numerical test of Lemmas 5, 6 and of the kernel facts (4.6). Own code.
import numpy as np, time
t0=time.time()
from scipy.special import fresnel
# Lemma 5, g=1: sup over intervals of |int_I e^{i pi u^2}|
u=np.linspace(-60,60,240001); S,C=fresnel(np.sqrt(2)*u); E=(C+1j*S)/np.sqrt(2)   # int_0^u e^{i pi s^2} ds
from scipy.spatial import ConvexHull
P=np.c_[E.real,E.imag]; H=P[ConvexHull(P).vertices]; D=np.hypot(H[:,None,0]-H[None,:,0],H[:,None,1]-H[None,:,1]).max()
print("Lemma 5: sup_I |int_I e^{i pi u^2}| =",round(D,4),"(claimed <=3)")
def sigma(y):
    y=(np.asarray(y)+0.25)%1.0-0.25
    return np.where(y<=0.25,0.5*y*y,1/16-0.5*(y-0.5)**2)
print("Lemma 6: lambda | max|h^|*sqrt(lam) (<=6) | A-norm/sqrt(lam) (<=2) | sup_K,y |P_<=K h| (<=5) | same for the jump phase e(lam y^2/2)")
def one(phase,lam,m,ks=None):
    y=np.arange(m)/m; h=np.exp(2j*np.pi*lam*phase(y)); c=np.fft.fft(h)/m
    k=np.fft.fftfreq(m,1/m).astype(int); o=np.argsort(k); k=k[o]; c=c[o]
    # partial sums at m points for many K: use cumulative sums in blocks
    B=int(min(m//2-1,2*abs(lam)+50)); idx=np.where(abs(k)<=B)[0]
    ys=np.arange(0,1,1/257); best=0
    base=(c[k<-B][:,None]*0).sum(0) if False else 0
    # tail below -B is small; include it exactly through a phase matrix on few points
    Etail=np.exp(2j*np.pi*np.outer(ys,k[k<-B]))@c[k<-B] if (k<-B).sum()<20000 else 0
    cur=Etail+0*ys; 
    for s in range(0,len(idx),400):
        I=idx[s:s+400]; M=np.exp(2j*np.pi*np.outer(ys,k[I]))*c[I]; CS=cur[:,None]+np.cumsum(M,1); best=max(best,abs(CS).max()); cur=CS[:,-1]
    return abs(c).max(),abs(c).sum(),best
jump=lambda y: 0.5*(((np.asarray(y)+0.5)%1.0)-0.5)**2
for lam in (4,-4,4.7,10,-33.3,100,500.5,2000,-8000):
    m=2**15 if abs(lam)<3000 else 2**16
    a,b,c=one(sigma,lam,m); a2,b2,c2=one(jump,lam,m)
    print(f" {lam:8} | {a*abs(lam)**.5:.3f} | {b/abs(lam)**.5:.3f} | {c:.3f} | {c2:.3f}")
print("Kernel: L | X_L | X_L-(4/pi^2)log(2L+1) | int chi H (=1/3) | max|chi| | sup|P_<=K chi|/X_L (<=5) | X_{L+1}-X_L")
prev=None
for L in (1,2,3,5,10,30,100,400,1000):
    m=2**17; t=(np.arange(m)+0.5)/m
    DL=np.sin(np.pi*(2*L+1)*t)/np.sin(np.pi*t); X=abs(DL).mean()
    DL1=np.sin(np.pi*(2*L+3)*t)/np.sin(np.pi*t); X1=abs(DL1).mean()
    k=np.fft.fftfreq(m,1/m); V=np.clip(2-abs(k)/L,0,1); 
    chi=np.fft.ifft(np.fft.fft(np.sign(DL))*V)/3
    c=np.fft.fft(chi)/m*np.exp(-1j*np.pi*k/m)  # coefficients with the half-step shift
    K=np.arange(-2*L+1,2*L); cc=np.array([c[int(j)] for j in K]); ys=np.linspace(0,1,1025)[:-1] if L<=100 else np.r_[np.linspace(-3/L,3/L,301),np.linspace(0,1,301)[:-1]]
    ps=0; cur=np.zeros(len(ys),complex)
    for s in range(0,len(K),500):
        CS=cur[:,None]+np.cumsum(np.exp(2j*np.pi*np.outer(ys,K[s:s+500]))*cc[s:s+500],1); ps=max(ps,abs(CS).max()); cur=CS[:,-1]
    print(f" {L:5d} | {X:.4f} | {X-4/np.pi**2*np.log(2*L+1):.4f} | {(chi*DL).mean().real/X:.5f} | {abs(chi).max():.4f} | {ps/X:.4f} | {X1-X:.4f} ; 1+log4L={1+np.log(4*L):.3f} <= 5X={5*X:.3f}")
print("time %.0fs"%(time.time()-t0))
