# Numerical test of the re-derived Lemmas (functional Q with A,S,T; one-function telescoping), as they will stand in the paper.
import numpy as np, math
rng=np.random.default_rng(5)
def conf(kind,n):
    if kind==0: z=2*np.sqrt(rng.random(n))*np.exp(2j*np.pi*rng.random(n))
    elif kind==1: z=.3*np.sqrt(rng.random(n))*np.exp(2j*np.pi*rng.random(n))+.5
    elif kind==2: z=10**(-6*rng.random(n))*np.exp(2j*np.pi*rng.random(n))
    elif kind==3: z=np.repeat(1.5*np.sqrt(rng.random(max(1,n//4)))*np.exp(2j*np.pi*rng.random(max(1,n//4))),4)[:n]
    else: z=np.linspace(-1.9,1.9,n)+0j
    return z
def Lj(t,d,H):
    v=np.where(d<=t,2-d/t,t/np.maximum(d,1e-300)); w=np.where(d<=t,d/t,t/np.maximum(d,1e-300))
    return v.sum()+H*t,(w.sum()+H*t)/t
worst=0; ra=[9,9,9]; rb=0; intmax=0; cnt=0; cnta=0
for trial in range(4000):
    n=int(rng.integers(1,40)); zeta=conf(trial%5,n); n=len(zeta); H=max(1.0,n)*(1 if rng.random()<.5 else 10**(2*rng.random()))
    H_=H
    hc=H*rng.random()*np.exp(2j*np.pi*rng.random())*.6; hp=H*rng.random()*np.exp(2j*np.pi*rng.random())*.4
    for _ in range(6):
        if rng.random()<.5: z=1.5*math.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
        else:
            z=zeta[rng.integers(n)]+10**(-7*rng.random())*np.exp(2j*np.pi*rng.random())
        if abs(z)>=1.5 or np.min(abs(z-zeta))<1e-12: continue
        a=1/(z-zeta); A=abs(a).sum()+H; S=(abs(a)**2).sum()+H
        T=(abs(zeta[:,None]-zeta[None,:])*abs(a[:,None])**2*abs(a[None,:])**2).sum()
        Q=(T+H*S)/A+H
        rhs=2*H
        for j in range(n):
            t=abs(z-zeta[j]); L,Lp=Lj(t,abs(zeta[j]-zeta),H); rhs+=32*Lp/L/t
        worst=max(worst,Q/rhs); cnt+=1
        W=a.sum()+hc; Wp=-(a**2).sum()+hp; Yp=-Wp/W**2
        assert S<=A*A*(1+1e-12)
        if Q<.01*S:
            cnta+=1; ra=[min(ra[0],abs(W)/A),min(ra[1],abs(W)**2/S),min(ra[2],Yp.real)]
        rb=max(rb,abs(W)**2*abs(Yp.imag)/Q)
print('points',cnt,' max Q/rhs of (3.5):',worst)
print('Q<delta S at',cnta,'points; min |W|/A, |W|^2/S, Re Y\' :',ra,' max |W|^2|Im Y\'|/Q:',rb)
# telescoping identity by quadrature
for trial in range(5):
    n=int(rng.integers(1,30)); zeta=conf(trial,n); n=len(zeta); H=float(n); d=abs(zeta[0]-zeta)
    x=np.linspace(math.log(1e-12),math.log(3.5),200001); 
    val=[ (lambda LL: LL[1]*math.exp(s)/LL[0])(Lj(math.exp(s),d,H)) for s in x[::20]]
    I=np.trapezoid(val,x[::20]); L1=Lj(3.5,d,H)[0]; L0=Lj(1e-12,d,H)[0]
    print('int L\'/L dt =',round(I,6),' log ratio =',round(math.log(L1/L0),6),' bound log(n+2H) =',round(math.log(n+2*H),6))
