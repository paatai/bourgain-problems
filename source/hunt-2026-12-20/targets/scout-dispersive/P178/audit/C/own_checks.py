# Audit C: own small checks (independent of P178/code/checks.py)
import os; os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import splu
rng=np.random.default_rng(5)

# 1. radial vortex f(r)e^{i th}, eps=1, finite volumes in x=log-like grid, Newton; integrals per unit length
def vortex(R,n):
    s=np.linspace(0,np.arcsinh(R),n+1); r=np.sinh(s)                       # r_0=0, fine near 0
    rm=(r[1:]+r[:-1])/2; h=np.diff(r); f=r/np.sqrt(r*r+2); f[-1]=np.sqrt(1-1/R**2)
    w=np.zeros(n+1); w[1:-1]=(rm[1:]**2-rm[:-1]**2)/2                      # cell masses int r dr
    for _ in range(60):
        k=rm/h; F=np.zeros(n+1); F[1:-1]=k[:-1]*(f[1:-1]-f[:-2])-k[1:]*(f[2:]-f[1:-1])+w[1:-1]*(f[1:-1]/r[1:-1]**2-f[1:-1]*(1-f[1:-1]**2))
        d=np.ones(n+1); d[1:-1]=k[:-1]+k[1:]+w[1:-1]*(1/r[1:-1]**2-1+3*f[1:-1]**2); lo=np.zeros(n); up=np.zeros(n); lo[:-1]=-k[:-1]; up[1:]=-k[1:]
        x=splu(diags([lo,d,up],[-1,0,1]).tocsc()).solve(-F); f=f+x
        if abs(x).max()<1e-13: break
    fm=(f[1:]+f[:-1])/2; fp=np.diff(f)/h; z=1-fm**2; m=rm*h
    A=np.sum(np.sqrt(z)*(fp**2+fm**2/rm**2)*m); B=np.sum((2*fm*fp)**2/np.sqrt(z)*m); D=np.sum(fm**2*z**1.5*m); J=np.sum(fm*fp*h); V=np.sum(z**2/4*m)
    return 2*np.pi*np.array([A,B,D,J,V])
for n in (4000,16000):
    A,B,D,J,V=vortex(500.,n); print(f"vortex n={n}: int zeta^.5|grad u|^2={A:.5f} (author 6.71880)  int|Ju|={J:.6f} (pi={np.pi:.6f})  int V={V:.6f} (pi/2={np.pi/2:.6f})  identity B/2+2D-2A={B/2+2*D-2*A:.2e}  B/(4A)={B/4/A:.4f}")
print("limits for one line through the centre: QD ->",A/(2*np.pi)," QC -> 0.25")

# 2. Lemma 1 (a): competitor on random smooth traces rho e^{i phi} on the unit sphere (t=1), exact in spherical harmonics (phi) and quadrature (shell)
from scipy.special import lpmv, gammaln
def Ylm(L,th,ph):
    out=[]
    for l in range(L+1):
        for m in range(-l,l+1):
            a=abs(m); c=np.sqrt((2*l+1)/(4*np.pi)*np.exp(gammaln(l-a+1)-gammaln(l+a+1))); P=c*lpmv(a,l,np.cos(th))
            out.append((l,P*(np.sqrt(2)*np.cos(m*ph) if m>0 else np.sqrt(2)*np.sin(a*ph) if m<0 else 1)))
    return out
x,wx=np.polynomial.legendre.leggauss(40); ph=2*np.pi*(np.arange(80)+.5)/80; TH,PH=np.meshgrid(np.arccos(x),ph,indexing='ij'); WW=np.outer(wx,np.full(80,2*np.pi/80))
L=12; Y=Ylm(L,TH,PH); dt=1e-5; Yt=Ylm(L,TH+dt,PH); Yp=Ylm(L,TH,PH+dt); Y2=[(b[1]-a[1])/dt for a,b in zip(Y,Yt)]; Y3=[(b[1]-a[1])/dt/np.sin(TH) for a,b in zip(Y,Yp)]; ls=np.array([l for l,_ in Y])
worst=0
for trial in range(1500):
    p=rng.uniform(0,3); c=rng.normal(size=len(ls))*(1.+ls)**-p*rng.choice([.1,1,10,100,1000]); q=rng.normal(size=len(ls))*(1.+ls)**-rng.uniform(0,3)
    if trial%4==0: c[ls!=1]=0                                              # l=1 only: the extremal case
    rho=sum(a*y[1] for a,y in zip(q,Y)); top=rng.choice([1.,rng.uniform(.9,1),.9001]); amp=(top-.9)/(rho.max()-rho.min()+1e-12)*rng.choice([1,.1,.01]); rho=top-amp*(rho.max()-rho); eps=10**rng.uniform(-3,np.log10(1/75))
    gp=sum(a*g for a,g in zip(c,Y2)),sum(a*g for a,g in zip(c,Y3)); gr=[amp*sum(a*g for a,g in zip(q,Yg)) for Yg in (Y2,Y3)]
    Tp=gp[0]**2+gp[1]**2; Tr=gr[0]**2+gr[1]**2; V=(1-rho**2)**2/(4*eps**2); Fp=np.sum(WW*(.5*(Tr+rho**2*Tp)+V))          # lower bound of F'(1): no radial part
    inner=.5*np.sum(ls*c**2)*(1-eps); sh=0
    for lam,wl in zip(*np.polynomial.legendre.leggauss(8)):
        la=(lam+1)/2; R=1-eps+eps*la; md=1-la+la*rho; sh+=wl/2*eps*np.sum(WW*R**2*(.5*((1-rho)**2/eps**2+(la**2*Tr+md**2*Tp)/R**2)+(1-md**2)**2/(4*eps**2)))
    worst=max(worst,(inner+sh)/Fp)
print("Lemma 1 (a): max over 1500 random traces of E(v;B_t)/(t F'(t)) (radial part of F' dropped, eps<=t/75):",worst," claimed < 2/3")
