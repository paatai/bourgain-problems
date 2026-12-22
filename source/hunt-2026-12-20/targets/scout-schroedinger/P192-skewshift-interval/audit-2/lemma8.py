# test of Lemma 8 (floating point): eigenvalues of A_K/(pi eps) against eigenvalues of h_{mu,phi_K}, several q; also the exact formulas (5) of the claim
import numpy as np, sys
from scipy.linalg import eigh_tridiagonal
from math import gcd
rng=np.random.default_rng(5)
def smooth(t):   # C^infty cut-off: 1 on |t|<=2/3, 0 for |t|>=3/4
    t=np.abs(t); u=np.clip((0.75-t)/(0.75-2/3),0,1); f=lambda z:np.where(z>0,np.exp(-1/np.maximum(z,1e-300)),0); return f(u)/(f(u)+f(1-u))
def h_eigs(mu,phi,L=60,H=0.004):   # 2nd order finite differences with Richardson
    def ev(H):
        s=np.arange(-L+H,L-H/2,H); return eigh_tridiagonal(2/H**2+mu*np.cos(s*s+phi),-np.ones(len(s)-1)/H**2,select='v',select_range=(-6,-1e-3))[0]
    a,b=ev(H),ev(H/2); m=min(len(a),len(b)); return (4*b[:m]-a[:m])/3
for q,p in ((1,0),(2,1),(3,1),(5,2),(8,3)):
    for eta in (1e-3,1e-4,1e-5):
        if q/eta>9e5: continue
        worst=0; cnt=set()
        for t in range(4):
            mu=rng.uniform(1.75,4.75); x,y=rng.uniform(size=2); eps=eta/q**2; al=p/q+eps; lam=np.pi*mu*np.sqrt(q)*eps; K=int(rng.integers(-3,4))
            xi=q*x+(q-1)*p/2; l=1/(q*eps); c=.5-(xi+K)/(q*eps)
            n=np.arange(int(np.floor(c-.75*l))-3,int(np.ceil(c+.75*l))+4)
            m=n.astype(object)   # exact phases: use longdouble arithmetic
            nl=n.astype(np.longdouble); ph=np.longdouble(y)+nl*np.longdouble(x)+(n*(n-1)//2%q)*p/np.longdouble(q)+nl*(nl-1)/2*np.longdouble(eps); ph=ph-np.floor(ph)
            V=lam*np.cos(2*np.pi*ph.astype(float))
            nn=np.arange(q); b=np.exp(2j*np.pi*(nn*x+nn*(nn-1)*p/(2*q))); beta=np.mean(b*np.exp(-2j*np.pi*nn*(xi+K)/q))
            pc=np.longdouble(y)-np.longdouble(eps)*np.longdouble(c)**2/2; phi=2*np.pi*float(pc-np.floor(pc))+np.angle(beta)
            assert abs(abs(beta)-q**-.5)<1e-12
            z=smooth((n-c)/l)
            # extend with free tails: box larger by 8/sqrt(1e-3)/sqrt(pi eps)
            T=int(200/np.sqrt(np.pi*eps)); d=np.concatenate([np.full(T,2.),2+z*V,np.full(T,2.)])
            e=eigh_tridiagonal(d,-np.ones(len(d)-1),select='v',select_range=(-6*np.pi*eps,-1e-3*np.pi*eps))[0]/(np.pi*eps)
            h=h_eigs(mu,phi); r=min(len(e),len(h)); k=[i for i in range(r) if h[i]<-0.01]
            if k: worst=max(worst,np.abs(e[k]-h[k]).max())
            cnt.add((len(e),len(h)))
        print('q=%d eta=%.0e  largest |eig(A_K)/(pi eps) - eig(h)| for eig(h)<-0.01: %.2e   eta^(1/4)=%.3f  eta=%.0e  (numbers of eig. below -1e-3: %s)'%(q,eta,worst,eta**.25,eta,sorted(cnt)),flush=True)
