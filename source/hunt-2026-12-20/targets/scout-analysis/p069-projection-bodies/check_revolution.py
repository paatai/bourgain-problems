# Numerical ILLUSTRATION ONLY (not used in any proof).
# Bodies of revolution K={(y,z): |y|<=1, |z|<=f(|y|)} in R^n, m=n-1, slope p=-f', belt half-height b=f(1).
# Checks: (i) the formulas for Pi K, Pi^2 K of CONSTRUCTOR-2 on the ball and on consistency identities,
#         (ii) inequality (3.1) with K = ball, (iii) orbits of the normalised map: Petty product and distance to the ball.
import numpy as np
from math import gamma as G, pi
rng=np.random.default_rng(0)
kap=lambda d: pi**(d/2)/G(d/2+1)
def lawU(m,NU=400):
    # quantiles (midpoints) of U=|omega_1| on S^{m-1}
    q=(np.arange(NU)+0.5)/NU
    if m==2: return np.sin(q*pi/2)
    if m==3: return q
    x=np.linspace(0,1,200001); d=(1-x**2)**((m-3)/2); c=np.concatenate([[0],np.cumsum((d[1:]+d[:-1])/2)]); c/=c[-1]
    return np.interp(q,c,x)
class Body:   # base radius 1 ; p given at midpoints of a grid in v=|y|^m (uniform measure)
    def __init__(s,p,b,m): s.p=np.array(p,float); s.b=b; s.m=m
def data(K,U):
    m=K.m; km=kap(m); N=len(K.p); gam=m*km*U.mean()
    X=(K.p[:,None]*U[None,:]).ravel(); X.sort(); w=km/len(X)
    # t(s)=|{|X|<s}|, R(t)=b*gam+int |X| 1{|X|>s}
    tail=np.concatenate([np.cumsum((X*w)[::-1])[::-1],[0.0]])
    R=K.b*gam+tail          # R at t_j=j*w
    return X,w,R,gam
def vol(K):
    m=K.m; km=kap(m); N=len(K.p); r=((np.arange(N)+0.5)/N)**(1/m)
    return 2*km*K.b+2/m*km*np.mean(K.p*r)
def volPi(K,U):
    X,w,R,gam=data(K,U); m=K.m
    f=R**m; return kap(m)*2*w*np.sum((f[1:]+f[:-1])/2)
def P(K,U): return volPi(K,U)/vol(K)**K.m
def Pi2(K,U,ngrid=1500):
    """returns normalised Pi^2K, and raw data"""
    m=K.m; km=kap(m); X,w,R,gam=data(K,U)
    Rm=((R[1:]+R[:-1])/2)**(m-1)*w
    cum=np.concatenate([[0],np.cumsum(Rm)])
    pos=X[X>0]; smin=max(pos.min(),1e-12*pos.max()) if len(pos) else 1; smax=X.max() if len(pos) else 1
    s=np.exp(np.linspace(np.log(smin*1e-2),np.log(smax*1e5),ngrid))
    rho=np.zeros(ngrid)
    for u in U: rho+=u*cum[np.searchsorted(X,s*u,side='left')]
    rho*=m*km/len(U)
    rinf=m*km*U.mean()*cum[-1]
    H=km*R[0]**m; belt=km*(K.b*gam)**m
    r0=m*km*U.mean()*(w*np.sum(X==0))*R[0]**(m-1)
    return s,rho,rinf,H,belt
def normalise(s,rho,rinf,H,belt,m,N):
    v=(np.arange(N)+0.5)/N; r=v**(1/m)*rinf
    p=np.interp(r,rho,s); 
    p[r<=rho[0]]=0
    return Body(p*rinf/H,belt/H,m)
if __name__=="__main__":
    for n in (3,4,5):
        m=n-1; U=lawU(m); N=600; km=kap(m)
        v=(np.arange(N)+0.5)/N; r=v**(1/m)
        e=(np.arange(N+1)/N)**(1/m); f0=np.sqrt(np.maximum(1-e**2,0)); ball=Body((f0[:-1]-f0[1:])/np.diff(e),0.0,m)   # cell averages of the slope
        s,rho,rinf,H,belt=Pi2(ball,U)
        c=km**n
        err=np.max(np.abs(rho/c-s/np.sqrt(1+s**2)))
        PB=km**n*kap(n)/kap(n)**m
        print(f"n={n}: ball: max|rho''(s)/c - s/sqrt(1+s^2)|={err:.3e}, base radius/c={rinf/c:.4f}, half-height/c={H/c:.4f}; P(ball) formula {PB:.4f} numeric {P(ball,U):.4f}; P(cylinder)={P(Body(np.zeros(N)+0,1.0,m),U):.4f}")
        # consistency: half-height = belt + int p'' dr
        for trial in range(3):
            p=np.cumsum(rng.exponential(size=N)*rng.random(N)**rng.integers(0,8)); p[:rng.integers(0,N//2)]=0
            K=Body(p/p.mean(),rng.random(),m)
            s,rho,rinf,H,belt=Pi2(K,U)
            f=belt+np.sum((s[1:]+s[:-1])/2*np.diff(rho))
            print(f"   consistency half-height: direct {H:.4f}, belt+int p''dr {f:.4f}")
        # (3.1) with K=ball (c computed from the discretised ball: c=|Pi K|/|K|)
        X,w,RB,gam=data(ball,U); cc=volPi(ball,U)/vol(ball); worst=9e9
        for trial in range(300):
            k=rng.integers(0,3)
            if k==0: p=np.cumsum(rng.exponential(size=N)*rng.random(N)**rng.integers(0,12))
            elif k==1: p=np.where(r>rng.random(),1.0,0)+1e-12
            else: p=r**(3*rng.random())/(1-r**2)**(0.9*rng.random())
            M=Body(p/p.mean(),rng.random()*(rng.random()<.5),m)
            RM=data(M,U)[2]
            lhs=2*w*np.sum(((RM*RB**(m-1))[1:]+(RM*RB**(m-1))[:-1])/2)
            worst=min(worst,lhs/(cc/km*vol(M)))
        eq=2*w*np.sum(((RB**m)[1:]+(RB**m)[:-1])/2)/(cc/km*vol(ball))
        print(f"   (3.1), K=ball: min of lhs/rhs over 300 random M: {worst:.5f} (theory >=1); M=ball: {eq:.5f}")
        # orbits
        for name,K in {"near cylinder, flat top+belt":Body(np.where(r>0.995,1.0,0),0.99,m),"double cone":Body(np.ones(N),0.0,m),
                       "truncated cone":Body(np.where(r>0.6,1.0,0),0.2,m)}.items():
            out=[P(K,U)]; d=[]
            for it in range(14):
                K=normalise(*Pi2(K,U),m,N); out.append(P(K,U))
                fK=K.b+np.array([np.sum((K.p*np.diff(e))[i:]) for i in range(0,N,20)])
                d.append(np.max(np.abs(fK-f0[:-1][::20])))
            print(f"   orbit from {name}: P:",np.round(out,3)[[0,1,2,3,5,8,11,14]],"sup|f-f_ball|:",np.round(d,3)[[0,2,5,8,11,13]])
