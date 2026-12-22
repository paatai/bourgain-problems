"""Sanity checks for PART2.md (not part of the proof).
1. Lemma 3: a_Q / (|Q| D(Q,W)^-3) for random W and grids; k_W is replaced by the model kernel D_W^{-2} smoothed on W.
2. Section 5.4: sum of sigma(R) over 'tops' <= ||sigma|| for random signed measures and random families of dyadic arcs."""
import numpy as np, random
rng=np.random.default_rng(1); random.seed(1)
two=2*np.pi
def dist(x,y):
    d=np.abs(x-y)%two
    return np.minimum(d,two-d)
def lemma3(w,om,J=13):
    n=2**J
    x=om+two*(np.arange(n)+.5)/n
    D=w+dist(x,0.0)
    k=1/D**2
    q=[];sumq=np.zeros(n)
    for j in range(J+1):
        m=2**j; L=two/m
        c=om+two*(np.arange(m)+.5)/m
        qq=L/(w+L+dist(c,0.0))**3
        q.append(qq); sumq+=np.repeat(qq,n//m)
    c1=0.5*np.min(k/sumq)
    f=k-c1*sumq
    rmin,rmax=np.inf,0
    prev=None; tot=np.zeros(n)
    for j in range(J+1):
        m=2**j
        i=f.reshape(m,-1).min(axis=1)
        a=c1*q[j]+(i if prev is None else i-np.repeat(prev,2))
        # beyond the resolution (|Q|<<w) only look at arcs with |Q|>=w/64
        if two/m>=w/64:
            r=a/q[j]; rmin=min(rmin,r.min()); rmax=max(rmax,r.max())
        tot+=np.repeat(a,n//m); prev=i
    return c1,rmin,rmax,np.max(np.abs(tot-k)/k)
print("Lemma 3: w, c1, min a/q, max a/q, rel. error of the representation")
for w in [1.5,.5,.1,.02,.005]:
    res=[lemma3(w,rng.uniform(0,two)) for _ in range(20)]
    print(w,["%.3g"%v for v in (min(r[0] for r in res),min(r[1] for r in res),max(r[2] for r in res),max(r[3] for r in res))])
# 2 tops
def tops_test(J=9):
    n=2**J
    s=rng.standard_t(1.5,size=n)*(rng.random(n)<rng.uniform(.05,1))
    S=[s.reshape(2**j,-1).sum(axis=1) for j in range(J+1)]
    pos=[(j,k) for j in range(J+1) for k in range(2**j) if S[j][k]>0]
    if not pos: return 0
    fam=set(random.sample(pos,max(1,int(len(pos)*rng.uniform(.02,1)))))
    T=set()
    for (j,k) in fam:
        best=(j,k); a,b=j,k
        while a>0:
            a,b=a-1,b//2
            if S[a][b]<=0: break
            if (a,b) in fam: best=(a,b)
        T.add(best)
    return sum(S[j][k] for j,k in T)/np.abs(s).sum()
print("Section 5.4: max over 3000 random trials of sum over tops / ||sigma|| =",max(tops_test() for _ in range(3000)))
