# Audit C: checks of the paper v1857.tex, Lemma 6.1 ((6.1), (6.4), (6.5)), Section 7.1 (covering) and Section 8.1
import os; os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import splu
from scipy.interpolate import CubicSpline
rng=np.random.default_rng(11)

# (6.1) random values: a=|grad rho|, b=rho|grad phi|, zeta=1-rho^2, |Ju|<=ab (worst case =ab)
z=rng.uniform(0,1,2000000)**rng.choice([1,4,8],2000000); tau=10**rng.uniform(-9,2,2000000); a=10**rng.uniform(-4,4,2000000); b=a*10**rng.uniform(-3,3,2000000)
b=np.where(rng.uniform(size=b.size)<.5,b,a*np.sqrt((1+tau)/(z+tau)))            # half of the values at the equality case of AM-GM
rhs=.5*np.sqrt(z+tau)*(a*a+b*b)+.125/np.sqrt(z+tau)*4*(1-z)*a*a
print("(6.1): min of (right side - (1+tau)^(1/2) ab)/(ab) over 2e6 random values:",((rhs-np.sqrt(1+tau)*a*b)/(a*b)).min(),"(claimed >= 0)")

# radial vortex f(r)e^{i th} (eps=1) as in own_checks.py; here it is a solution on R^2 x R
def vortex(R,n,bc=None):
    s=np.linspace(0,np.arcsinh(R),n+1); r=np.sinh(s); rm=(r[1:]+r[:-1])/2; h=np.diff(r); f=r/np.sqrt(r*r+2); f[-1]=np.sqrt(1-1/R**2) if bc is None else bc
    w=np.zeros(n+1); w[1:-1]=(rm[1:]**2-rm[:-1]**2)/2; k=rm/h
    for _ in range(80):
        F=np.zeros(n+1); F[1:-1]=k[:-1]*(f[1:-1]-f[:-2])-k[1:]*(f[2:]-f[1:-1])+w[1:-1]*(f[1:-1]/r[1:-1]**2-f[1:-1]*(1-f[1:-1]**2))
        d=np.ones(n+1); d[1:-1]=k[:-1]+k[1:]+w[1:-1]*(1/r[1:-1]**2-1+3*f[1:-1]**2); lo=np.zeros(n); up=np.zeros(n); lo[:-1]=-k[:-1]; up[1:]=-k[1:]
        x=splu(diags([lo,d,up],[-1,0,1]).tocsc()).solve(-F); f=f+x
        if abs(x).max()<1e-13: break
    return r,f
r,f=vortex(60.,40000); S=CubicSpline(r,f); S1=S.derivative()

def H(z,t): return 2/3*((z+t)**1.5-t**1.5)-np.sqrt(t)*z
def test(c,rad,eps):                                                   # cut-off chi(x)=eta(|x-c|/rad), eta=(1-t^2)^4 for t<1 (C^3), solution u(x)=f(|x|/eps)e^{i th}
    x,wx=np.polynomial.legendre.leggauss(700); t=(x+1)/2*rad; wt=wx/2*rad; m=900; al=2*np.pi*np.arange(m)/m
    X=c+t[:,None]*np.cos(al); Y=t[:,None]*np.sin(al); W=(wt*t)[:,None]*2*np.pi/m; R=np.hypot(X,Y); ff=S(R/eps); fp=S1(R/eps)/eps
    q=(t/rad)[:,None]**2*np.ones(m); chi=(1-q)**4; lap=(-8*(1-q)**3*2+48*q*(1-q)**2)/rad**2      # Laplacian of (1-|x|^2/rad^2)^4 in the plane
    ze=1-ff**2; G=fp**2+(ff/np.maximum(R,1e-300))**2; Gz=(2*ff*fp)**2; J=abs(ff*fp/np.maximum(R,1e-300)); V=ze**2/(4*eps**2); I=lambda g:np.sum(W*g)
    out=[]
    for tau in (eps**2,1e-6,.1):
        h=np.sqrt(ze+tau)-np.sqrt(tau); L=.25*I(chi*Gz/np.sqrt(ze+tau)); Rr=I(chi*h*G)-I(chi*h*ze*ff**2)/eps**2+.5*I(H(ze,tau)*lap)
        out.append(abs(L-Rr)/I(chi*h*G))
    lhs=I(chi*J); r1=I(chi*np.sqrt(ze)*G); r2=eps/2*I(chi*G); r3=eps/4*abs(lap).max()*I(V)
    return out,lhs,r1,r2,r3
print("(6.5), (6.4) for the vortex line u=f(|x'|/eps)e^{i th} (per unit length), cut-off (1-|x'-c|^2/rad^2)^4")
for eps in (.2,.05,.02):
    for c,rad in ((0,1),(.5,.8),(.3,.29),(.9,.5)):
        o,l,r1,r2,r3=test(c,rad,eps); print(f" eps={eps} c={c} rad={rad}: relative defect of (6.5) for tau=eps^2,1e-6,.1: {o[0]:.1e} {o[1]:.1e} {o[2]:.1e};  (6.4): {l:.4f} <= {r1:.4f}+{r2:.4f}+{r3:.4f} : {l<=r1+r2+r3}")
# a solution with zero Jacobian and large potential: u=tanh(x/(sqrt2 eps)); (6.5) in one dimension
eps=.05; x=np.linspace(-1,1,400001); dx=x[1]-x[0]; u=np.tanh(x/(np.sqrt(2)*eps)); up=(1-u*u)/(np.sqrt(2)*eps); q=(x-.1)**2/.8**2; chi=np.where(q<1,(1-q)**4,0); lap=np.where(q<1,-8*(1-q)**3+48*q*(1-q)**2,0)/.8**2; ze=1-u*u
for tau in (eps**2,1e-4):
    h=np.sqrt(ze+tau)-np.sqrt(tau); L=.25*np.sum(chi*(2*u*up)**2/np.sqrt(ze+tau))*dx; Rr=np.sum(chi*h*up**2-chi*h*ze*u*u/eps**2+.5*H(ze,tau)*lap)*dx; print(f" tanh wall, tau={tau:.1e}: left side of (6.5) {L:.8f}, right side {Rr:.8f}")

# Section 8.1: f(t)=e_eps, f'(t)=2 int V; radial minimizer in the unit disc with g=e^{i th} (times an interval: a vortex line, pi L=pi per unit length)
def disc(eps):
    r,f=vortex(1/eps,30000,1.); rm=(r[1:]+r[:-1])/2; hh=np.diff(r); fm=(f[1:]+f[:-1])/2; fp=np.diff(f)/hh; m=2*np.pi*rm*hh
    V=np.sum((1-fm**2)**2/4*m); return np.sum(.5*(fp**2+fm**2/rm**2)*m)+V,V
print("8.1: radial minimizer in the disc:  eps, e_eps, int V, central difference of f, 2 int V, two-sided inequality for (eps,2eps)")
for eps in (.2,.1,.05,.02,.01):
    d=1e-3; ep=disc(eps*np.exp(-d))[0]; em=disc(eps*np.exp(d))[0]; e0,V0=disc(eps); e2,V2=disc(2*eps); print(f" eps={eps}: e={e0:.5f} V={V0:.5f}  f'={(ep-em)/(2*d):.5f}  2V={2*V0:.5f}  {(1-.25)*V0:.4f} <= {e0-e2:.4f} <= {3*V2:.4f}")
print(" (limit of int V: pi/2 =",np.pi/2,")")

# 8.1: ||g_N||^2 for g_N=e^{iN alpha} on the unit sphere: sum over l of l |c_l|^2; lower bound of int|Ju| is pi L = 2 pi N
from scipy.special import gammaln
def norm2(N,Lmax):
    x,w=np.polynomial.legendre.leggauss(6000); s=np.sqrt(1-x*x); tot=0; mass=0                    # normalized associated Legendre functions by recurrence
    P0=np.exp(.5*(np.log((2*N+1)/2)-gammaln(2*N+1))+gammaln(2*N+1)-N*np.log(2)-gammaln(N+1)+N*np.log(s)); P1=np.sqrt(2*N+3)*x*P0
    for l,P in ((N,P0),(N+1,P1)): c=np.sum(w*P); tot+=l*2*np.pi*c*c; mass+=2*np.pi*c*c
    A,B=P0,P1
    for l in range(N+2,Lmax):
        al=np.sqrt((4*l*l-1)/(l*l-N*N)); be=np.sqrt(((l-1)**2-N*N)/(4*(l-1)**2-1)); A,B=B,al*(x*B-be*A); c=np.sum(w*B); tot+=l*2*np.pi*c*c; mass+=2*np.pi*c*c
    return tot,mass
print("8.1: g_N on the unit ball: N, ||g_N||^2/N (partial sum l<3000), part of the L^2 mass seen (4 pi = 1), pi L/||g_N||^2")
for N in (1,2,4,8,16,32,64):
    t_,m_=norm2(N,3000); print(f" N={N:3d}  {t_/N:8.4f}  {m_/(4*np.pi):.6f}  {2*np.pi*N/t_:.4f}")

# Section 7.1: the covering, tested in the ball and in a thin shell-like domain: overlap and covering radius
def cover(dist,pts,eps):
    d=dist(pts); P=pts[d>=4*eps]; r=dist(P)/2; order=rng.permutation(len(P)); C=[];Rr=[]
    for i in order:
        if len(C)==0 or np.all(np.linalg.norm(np.array(C)-P[i],axis=1)>=(np.array(Rr)+r[i])/10): C.append(P[i]);Rr.append(r[i])
    C=np.array(C);Rr=np.array(Rr); cov=0;ov=0
    for i in range(0,len(P),400):
        D=np.linalg.norm(P[i:i+400,None,:]-C[None],axis=2); cov=max(cov,(D/Rr).min(axis=1).max()); ov=max(ov,(D<Rr).sum(axis=1).max())
    return len(C),cov,ov
g=np.linspace(-1,1,41); Q=np.array(np.meshgrid(g,g,g)).reshape(3,-1).T; Q=Q+rng.uniform(-.02,.02,Q.shape); n=np.linalg.norm(Q,axis=1); ball=Q[n<1]; sh=Q[(n<1)&(n>.6)]
for nm,dst,p in (("ball",lambda y:1-np.linalg.norm(y,axis=1),ball),("shell .6<|x|<1",lambda y:np.minimum(1-np.linalg.norm(y,axis=1),np.linalg.norm(y,axis=1)-.6),sh)):
    k_,c_,o_=cover(dst,p,.01); print(f"7.1 covering, {nm}: {k_} balls, max over x of min |x-x_i|/r_i = {c_:.4f} (claimed <= 4/19 = {4/19:.4f}), max overlap {o_} (claimed <= 33^3)")
