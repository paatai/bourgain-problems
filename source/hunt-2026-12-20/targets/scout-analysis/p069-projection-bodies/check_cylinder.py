# Sanity checks (numerics, NOT part of the proof) for the dynamics of K -> Pi K
# on symmetric bodies of revolution in R^3 near the cylinder.
# A body is represented by its surface area measure: masses w_i on circles with
# (r_i, z_i), r_i^2+z_i^2=1, listed by t=log(r/z) on a grid; alpha = mass of poles,
# beta = mass of equator.
import numpy as np
np.set_printoptions(precision=5, suppress=True, linewidth=150)
Nt=241; Tmax=24.0
tg=np.linspace(-Tmax,Tmax,Nt); dt=tg[1]-tg[0]
r=1/np.sqrt(1+np.exp(-2*tg)); z=1/np.sqrt(1+np.exp(2*tg))
Nth=400
th=(np.arange(Nth)+0.5)*2*np.pi/Nth
def deposit(out,t,w):
    x=np.clip((t+Tmax)/dt,0,Nt-1-1e-9); i=np.floor(x).astype(int); f=x-i
    np.add.at(out,i.ravel(),(w*(1-f)).ravel()); np.add.at(out,i.ravel()+1,(w*f).ravel())
def M(al,be,mu):
    """S_{Pi K} = M(S_K,S_K) for n=3, S_K=(al,be,mu)"""
    g=2/np.pi
    H=be+np.sum(r*mu)
    al2=g*be**2
    be2=2*al*H
    out=np.zeros(Nt)
    a=np.abs(np.sin(th))
    # equator x mu, twice
    for k in range(Nth):
        hor=z; ver=r*a[k]
        deposit(out,np.log(hor/ver),2*be*mu*np.hypot(hor,ver)/Nth)
    # mu x mu
    R1,R2=np.meshgrid(r,r,indexing='ij'); Z1,Z2=np.meshgrid(z,z,indexing='ij'); W=np.outer(mu,mu)
    for k in range(Nth):
        hor=np.sqrt(np.maximum((R1*Z2)**2+(R2*Z1)**2-2*R1*R2*Z1*Z2*np.cos(th[k]),1e-300)); ver=R1*R2*a[k]
        deposit(out,np.log(hor/ver),W*np.hypot(hor,ver)/Nth)
    return al2,be2,out
def normalise(al,be,mu):
    # linear map diag(p,p,q) acting on the vector measure so that vertical and horizontal first moments are 2pi and 4pi h
    h=np.sqrt(np.pi)/2
    Hz=al+np.sum(z*mu); Hr=be+np.sum(r*mu)
    q=2*np.pi/Hz; p=4*np.pi*h/Hr
    out=np.zeros(Nt)
    deposit(out,tg+np.log(p/q),mu*np.hypot(p*r,q*z))
    return al*q,be*p,out
def petty(al,be,mu):
    # |K| from S_K needs h_K; use |Pi K| = (1/3) int h_{Pi K} dS_{Pi K}, h_{Pi K}(u)=1/2 int |<u,x>| dS_K
    return None
if __name__=="__main__":
    h=np.sqrt(np.pi)/2
    al,be=2*np.pi,4*np.pi*h
    print("cylinder check: M gives", M(al,be,np.zeros(Nt))[:2], "expected", (4*np.pi*2*np.pi, 4*np.pi*4*np.pi*h))
    # ball check
    mu=4*np.pi*np.ones(Nt)*0
    # density of t for the uniform measure: z uniform on [0,1] => z=(1+e^{2t})^{-1/2}
    ed=np.concatenate([[-np.inf],(tg[1:]+tg[:-1])/2,[np.inf]])
    zz=1/np.sqrt(1+np.exp(2*ed)); mu=4*np.pi*(zz[:-1]-zz[1:])
    a2,b2,m2=M(0,0,mu); print("ball check: max rel dev of M(S_B)/pi^2 S_B in the bulk", np.max(np.abs(m2/(np.pi**2*mu)-1)[(tg>-4)&(tg<4)]))
    m=np.mean(np.sqrt(np.abs(np.sin(th)))); print("m=",m," sqrt(pi) m=",np.sqrt(np.pi)*m, " 2/sqrt(pi)=",2/np.sqrt(np.pi))
    # orbit from a small perturbation of the cylinder
    mu=np.zeros(Nt); mu[Nt//2]=1e-4
    st=normalise(al,be,mu)
    print(" k   alpha/2pi  beta/4pih  mass(mu)  int sqrt(rz)   ratio   mass(|t|<2)")
    prev=None
    for k in range(60):
        a0,b0,m0=st; J=np.sum(np.sqrt(r*z)*m0)
        print("%3d %9.6f %9.6f %9.6f %9.6f  %s  %9.6f"%(k,a0/(2*np.pi),b0/(4*np.pi*h),m0.sum()/(4*np.pi),J, "%.4f"%(J/prev) if prev else "  -   ", m0[np.abs(tg)<2].sum()))
        prev=J
        st=normalise(*M(*st))
