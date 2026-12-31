# Steps 1-3 of the proof of Theorem 1 with an explicit sequential maximal coupling; exact law on mu_4^X, floating point
import itertools, random, math
import numpy as np
rng=np.random.default_rng(5); random.seed(5)
mu4=np.array([1,1j,-1,-1j])
def chars(ns):
    els=np.array(list(itertools.product(*[range(n) for n in ns])))
    return els,np.exp(2j*np.pi*sum(np.outer(els[:,c],els[:,c])/ns[c] for c in range(len(ns))))
worst1=0; worst2=0; cnt=0
for it in range(150):
    ns=random.choice([(2,2,2),(8,),(5,),(4,2),(7,),(3,3)])
    els,M=chars(ns); N=len(els); n=random.randint(1,3)
    X=list(rng.choice(N,size=n,replace=False))
    j=rng.exponential(size=N)**random.choice([.3,1,2]); j/=j.mean()
    Jh=np.conj(M)@j/N
    W=list(itertools.product(range(4),repeat=n)); idx={w:i for i,w in enumerate(W)}
    P=np.ones((len(W),N))
    for i,w in enumerate(W):
        for a,x in zip(w,X): P[i]*=1+np.real(np.conj(mu4[a])*M[x])
    phi=(P*j).mean(axis=1); p=phi/4**n
    assert abs(p.sum()-1)<1e-12
    D=float(sum(a*math.log(b) for a,b in zip(p,phi) if a>1e-15))
    # sequential maximal coupling
    def cond(prefix):
        t=np.array([sum(p[idx[prefix+(a,)+r]] for r in itertools.product(range(4),repeat=n-len(prefix)-1)) for a in range(4)])
        return t/t.sum() if t.sum()>0 else np.full(4,.25)
    gamma={((),()):1.0}
    for i in range(n):
        new={}
        for (w,V),m in gamma.items():
            if m<=0: continue
            a=cond(w); b=np.full(4,.25); mn=np.minimum(a,b); t=(a-mn).sum()
            for s in range(4):
                new[(w+(s,),V+(s,))]=new.get((w+(s,),V+(s,)),0)+m*mn[s]
            if t>1e-15:
                for s in range(4):
                    for r in range(4):
                        v=m*(a-mn)[s]*(b-mn)[r]/t
                        if v>0: new[(w+(s,),V+(r,))]=new.get((w+(s,),V+(r,)),0)+v
        gamma=new
    m1=np.zeros(len(W)); m2=np.zeros(len(W)); eps=np.zeros(n)
    for (w,V),m in gamma.items():
        m1[idx[w]]+=m; m2[idx[V]]+=m
        for i in range(n): eps[i]+=m*(w[i]!=V[i])
    assert np.allclose(m1,p,atol=1e-12) and np.allclose(m2,4.0**-n,atol=1e-12)
    bound=math.sqrt(n/2*max(D,0)); assert eps.sum()<=bound+1e-9
    if bound>1e-6: worst1=max(worst1,eps.sum()/bound)
    # I(b,x)
    Th=np.array([[ (np.conj(M[b])*P[i]*j).mean() for b in range(N)] for i in range(len(W))])
    for i,x in enumerate(X):
        I=np.zeros(N,complex)
        for (w,V),m in gamma.items():
            if phi[idx[w]]>1e-14: I+=m*mu4[V[i]]*Th[idx[w]]/phi[idx[w]]
        target=np.array([.5*(np.conj(M[b])*M[x]*j).mean() for b in range(N)])
        dev=np.abs(I-target).max(); assert dev<=2*eps[i]+1e-9
        if eps[i]>1e-9: worst2=max(worst2,dev/(2*eps[i]))
    cnt+=1
print("cases",cnt,": sum eps/(n D/2)^(1/2) max =",round(worst1,4),"; |I-J^/2|/(2 eps) max =",round(worst2,4))
