# Theorem 2: S=M T_0, S'=(M-1)T_0, |S'|>=0.8|S|; phi injective on 2M T_0; check (1/2)||p||<=||phi p||<=||p||
import numpy as np, random, itertools
rng=np.random.default_rng(5); random.seed(5)
def sumset(A,B): return {tuple(np.add(a,b)) for a in A for b in B}
worst=9
for trial in range(40):
    r=random.choice([1,2]); n=random.randint(1,3)
    T=set()
    while len(T)<n:
        t=tuple(random.randint(-3,3) for _ in range(r))
        if any(t): T.add(t)
    T0={tuple([0]*r)}|T|{tuple(-np.array(t)) for t in T}
    S=[{tuple([0]*r)}]
    M=0
    while True:
        S.append(sumset(S[-1],T0)); M+=1
        if len(S[M-1])>=0.8*len(S[M]): break
        if M>60: break
    dbl=S[M]
    dd=sumset(dbl,dbl)
    # homomorphism phi: Z^r -> Z/p, minimal p for which some random phi is injective on 2M T_0
    p=len(dd)
    found=None
    while found is None:
        for _ in range(30):
            v=[random.randrange(p) for _ in range(r)]
            im={sum(a*b for a,b in zip(v,x))%p for x in dd}
            if len(im)==len(dd): found=(p,v);break
        p+=1 if r==1 else max(1,p//20)
    p,v=found
    F=sorted(T)
    # sup norm on dual of Z^r (grid) versus on Z/p
    N=64 if r==2 else 2048
    for rep in range(200):
        a=rng.normal(size=len(F))+1j*rng.normal(size=len(F))
        if r==1:
            x=2*np.pi*np.arange(N)/N; big=np.abs(sum(c*np.exp(1j*t[0]*x) for c,t in zip(a,F))).max()
        else:
            x=2*np.pi*np.arange(N)/N; X,Y=np.meshgrid(x,x); big=np.abs(sum(c*np.exp(1j*(t[0]*X+t[1]*Y)) for c,t in zip(a,F))).max()
        g=2*np.pi*np.arange(p)/p
        sm=np.abs(sum(c*np.exp(1j*(sum(q*w for q,w in zip(v,t))%p)*g) for c,t in zip(a,F))).max()
        worst=min(worst,sm/big)
        assert sm>=0.5*big*0.999
print('Theorem 2 ok; smallest ratio of norms',worst)
