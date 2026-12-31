# random + adversarial test of the phase claims in the proof of Lemma 2.2 (all cases) and Lemma 2.6 (ii).
import random
random.seed(1)
def dy(lab): # frequency in dyadic block lab: lab/2<=|n|<=2lab, random sign
    return random.choice([-1,1])*random.uniform(lab/2,2*lab)
def test(p,N=400000):
    c=(100*p)**-2
    m=p-1
    r1=r2=r3=r4=1e9
    cnt=[0,0,0,0]
    for _ in range(N):
        k=2.0**random.randint(6,20)
        # first case V part (i): y1^2<=c k j0 , sum of sigma n = j, |j|~j0
        j0=2.0**random.uniform(-0.5*__import__('math').log2(k), __import__('math').log2(20*k))
        ymax=(c*k*j0)**0.5
        K=dy(k); s=[random.choice([-1,1]) for _ in range(m)]
        n=[random.uniform(-2*ymax,2*ymax)*random.choice([1,1e-1,1e-2]) for _ in range(m)]
        # adjust the last one such that |j| in [j0/2,2j0] if possible
        J=random.choice([-1,1])*random.uniform(j0/2,2*j0)
        rest=sum(a*b for a,b in zip(s[:-1],n[:-1]))
        last=(J-rest)*s[-1]
        if abs(last)<=2*ymax:
            n[-1]=last
            kp=K+J
            if k/16<=abs(kp)<=16*k:
                ph=abs(kp*kp-K*K-sum(a*b*b for a,b in zip(s,n)))
                r1=min(r1,ph/(k*j0)); cnt[0]+=1
        # U part: all y<=k/(100p)
        n=[random.uniform(-2*k/(100*p),2*k/(100*p)) for _ in range(m)]
        kp=-K+sum(a*b for a,b in zip(s,n))
        ph=abs(kp*kp+K*K-sum(a*b*b for a,b in zip(s,n)))
        r2=min(r2,ph/k**2); cnt[1]+=1
        # second case: k_ (small), kb (big) ; F at frequency kin, output kout ; one big wave n1 with sign s1, others <= ku/(100p)
        ku=2.0**random.randint(4,12); kb=ku*2.0**random.randint(4,10)
        up=random.random()<0.5
        kin=dy(ku) if up else dy(kb); 
        kout=dy(kb) if up else dy(ku)
        sg=random.choice([1,-1]) # F or conj F
        oth=[random.uniform(-2*ku/(100*p),2*ku/(100*p)) for _ in range(m-1)]
        so=[random.choice([-1,1]) for _ in range(m-1)]
        r=sum(a*b for a,b in zip(so,oth))
        s1=random.choice([-1,1])
        n1=s1*(kout-sg*kin-r)
        ph=abs(kout**2-sg*kin**2-s1*n1**2-sum(a*b*b for a,b in zip(so,oth)))
        r3=min(r3,ph/(kb*ku)); cnt[2]+=1
    return r1,r2,r3,cnt
for p in (5,7,9,13): print(p,test(p,150000))
