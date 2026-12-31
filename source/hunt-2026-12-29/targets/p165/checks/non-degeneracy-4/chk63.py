# brute force for (6.3): integers, two big factors k,l (conjugated to each other), m<=2q others
import random, math
random.seed(5)
def run(p,c6inv,c8inv,trials=200000):
    Lam=10**40
    worst=(1e99,None); cnt=0
    for _ in range(trials):
        m=random.randint(1,p-1)
        kbig=int(Lam*10**random.uniform(-math.log10(c6inv),0.3))
        k=random.choice([1,-1])*kbig
        # others: log-uniform sizes and signs
        n=[random.choice([1,-1])*int(10**random.uniform(0,40)) for _ in range(m)]
        s=[random.choice([1,-1]) for _ in range(m)]
        l=k+sum(a*b for a,b in zip(n,s))       # k - l + sum s n = 0
        if abs(l)*c6inv<Lam: continue
        if sum(1 for a in n if abs(a)*c6inv>=Lam)>0: continue      # exactly two big factors
        d=abs(k-l)
        if d==0: continue
        j0=2**(d.bit_length()-1)
        thr2=j0*Lam/(c8inv**2)
        large=sum(1 for a in n if a*a>=thr2)
        if large>=2: continue
        phase=abs(k*k-l*l+sum(b*a*a for a,b in zip(n,s)))
        r=phase/(j0*Lam); cnt+=1
        if r<worst[0]: worst=(r,(k,l,n,s,large))
    return worst[0]*c6inv,cnt,worst[1][-1] if worst[1] else None
for p in (5,7,9):
    print('p',p,'min phase/(c6 j0 Lam) over admissible samples, count, #large in the worst case:',run(p,10**3,10**5))
