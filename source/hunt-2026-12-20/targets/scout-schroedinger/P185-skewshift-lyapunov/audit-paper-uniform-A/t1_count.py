# Lemma 4 (count) and (3.1) of the printed paper, tested exactly as stated:
# J anywhere in [-4q,4q] with at most L integers, 1<=L<=9q, Delta>=1/L, 0<eta<=1/64, any real t.
# Printed: max over the trials of count/(M Lambda(L)^2 L Delta) and of (3.1)/(M Lambda(D)^2).
import numpy as np, math
rng=np.random.default_rng(20261222)
def rand_frac(M,qmax,extreme):
    # random member of C_M; digits a_{k-j} <= M(1+j)^2; extreme: digits near the bound
    while True:
        k=int(rng.integers(1,14)); dig=[]
        for j in range(k):
            b=int(math.floor(M*(1+j)**2))
            if extreme and rng.random()<0.5: a=b
            else: a=int(min(b,max(1,math.floor(1/rng.random()))))
            dig.append(a)            # dig[j]=a_{k-j}
        a=dig[::-1]
        p0,q0,p1,q1=1,0,0,1         # p_{-1},q_{-1},p_0,q_0
        for x in a: p0,q0,p1,q1=p1,q1,x*p1+p0,x*q1+q0
        if q1<=qmax and p1<q1: return p1,q1,a
Lam=lambda N,q:1+max(0.0,math.log(q/N))
def fr(z): return np.abs(z-np.rint(z))
worst=[0,None]; worst2=[0,None]; ntr=0
for M in (1,2,5,14):
    w=0; w2=0
    for tr in range(6000):
        p,q,a=rand_frac(M,6000,tr%2==0)
        eta=1/64 if tr%3==0 else rng.random()/64+1e-9
        eps=eta/q**2
        L=min(9*q,max(1.0,math.exp(rng.random()*math.log(9*q))))
        D0=1/L*(1 if tr%2 else math.exp(rng.random()*math.log(max(L,1.0001))))
        n=int(math.floor(L)); n=min(n,8*q+1)
        st=int(rng.integers(-4*q,4*q-n+2)); h=np.arange(st,st+n,dtype=np.int64)
        assert h[0]>=-4*q and h[-1]<=4*q
        x=((h*p)%q)/q+h*eps
        t=rng.random() if tr%5 else -float(x[rng.integers(0,n)])
        c=int(np.count_nonzero(fr(x+t)<=D0*(1+1e-12)))
        r=c/(M*Lam(L,q)**2*L*D0)
        if r>w: w=r
        if r>worst[0]: worst=[r,(M,p,q,a,L,D0,c)]
        D=max(1.0,min(2*q,math.exp(rng.random()*math.log(2*q))))
        n=min(int(math.floor(8*D)),8*q+1)
        st=int(rng.integers(-4*q,4*q-n+2)); h=np.arange(st,st+n,dtype=np.int64)
        x=((h*p)%q)/q+h*eps
        t=rng.random() if tr%5 else -float(x[rng.integers(0,n)])
        S=float(np.sum((1+D*fr(x+t))**-4.0)); r=S/(M*Lam(D,q)**2)
        if r>w2: w2=r
        if r>worst2[0]: worst2=[r,(M,p,q,a,D,S)]
        ntr+=1
    print("M=%2d  max count/(M Lam^2 L Delta)=%.3f   max (3.1)/(M Lam^2)=%.3f"%(M,w,w2),flush=True)
print("trials",ntr,"\nworst Lemma 4",worst,"\nworst (3.1)",worst2)
# Lemma 3 for all h, many fractions; and the bounds used in the proof of Lemma 4
bad=0;mn=9
for tr in range(1500):
    p,q,a=rand_frac(14,3000,tr%2==0); k=len(a)
    qs=[1]; pm,qm,pn,qn=1,0,0,1
    for x in a:
        pm,qm,pn,qn=pn,qn,x*pn+pm,x*qn+qm; qs.append(qn)
    for i in range(k):
        if qs[i+1]>1:
            h=np.arange(1,qs[i+1],dtype=np.int64); d=np.minimum((h*p)%q,(-h*p)%q)/q
            m=d.min()*2*qs[i+1]; mn=min(mn,m)
            if m<1-1e-12: bad+=1
    for L in np.exp(rng.random(20)*math.log(9*q)):
        i=max(j for j in range(k+1) if qs[j]<=L)
        if i<k:
            j=k-1-i
            if not (L/qs[i]<=2*14*(1+j)**2 and 1+j<=3*Lam(L,q)): bad+=1
        elif L/q>9*(1+1e-12): bad+=1
print("Lemma 3: min of 2q_{i+1}||h p/q|| =",mn," violations (Lemma 3, L/q_i, 1+j<=3Lam):",bad)
