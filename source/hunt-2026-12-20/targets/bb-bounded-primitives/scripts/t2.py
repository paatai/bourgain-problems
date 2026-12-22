# Lemma B (homogeneous truncated kernel), n=2, l=1: |int Psi(S)|/M^r for cascades, uniform in the number of scales?
import numpy as np
def run(N,m,r,seed,ns=4_000_000,fac=1.0):
    rg=np.random.default_rng(seed)
    s=2-2/r
    th=np.linspace(0,2*np.pi,200001)[:-1]
    q1=(1-(2-s)*np.cos(th)**2)/s; q2=(-(2-s)*np.cos(th)*np.sin(th))/s
    cA=np.mean((q1*q1+q2*q2)**(r/2))*fac
    a=rg.uniform(0,2*np.pi,N); d=rg.uniform(0,2*np.pi,N)
    y=0.5*np.stack([np.cos(a),np.sin(a)],1)*(2.0**(-np.arange(N)))[:,None]
    v=np.stack([np.cos(d),np.sin(d)],1)*m[:,None]
    eps=2.0**(-N-4); L=np.log(1/eps)
    tot=0;tot2=0;U=0;n=0
    chunk=200_000
    for _ in range(ns//chunk):
        i=rg.integers(0,N,chunk); rho=eps**rg.uniform(0,1,chunk); t=rg.uniform(0,2*np.pi,chunk)
        off=np.stack([rho*np.cos(t),rho*np.sin(t)],1)
        u=np.zeros((chunk,2));w=np.zeros((chunk,2));dens=np.zeros(chunk)
        for k in range(N):
            z=(y[i]-y[k])+off
            z[i==k]=off[i==k]
            R2=(z*z).sum(1); R=np.sqrt(R2)
            on=(R>eps)&(R<1)
            dens+=np.where(on,1/(2*np.pi*L*np.maximum(R2,1e-300)),0)/N
            ker=np.where(on,np.maximum(R,1e-300)**(-2/r),0)
            e=z/np.maximum(R,1e-300)[:,None]
            vk=v[k]
            u+=ker[:,None]*vk
            w+=ker[:,None]*(vk-(2-s)*e*(e@vk)[:,None])/s
        A=cA*(u*u).sum(1)**(r/2); B=(w*w).sum(1)**(r/2)
        f=(A-B)/dens
        tot+=f.sum();tot2+=(f*f).sum();U+=(A/dens).sum();n+=chunk
    M=m.sum(); mean=tot/n; sd=np.sqrt((tot2/n-mean**2)/n)
    return mean/M**r, sd/M**r, U/n/M**r
for r in (1.25,1.5,3.0,5.0):
    print('r',r,flush=True)
    for N in (5,10,20,40):
        eq=np.ones(N)/N
        res=[run(N,eq,r,sd) for sd in (1,2,3)]
        print('  N',N,' int Psi:',[f'{a:.3f}+-{b:.3f}' for a,b,_ in res],' int A(u):',[round(c,1) for *_,c in res],flush=True)
