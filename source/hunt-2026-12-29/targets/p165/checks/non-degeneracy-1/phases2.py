# Second case of Lemma 2.2 with the end points of the dyadic blocks (constants of C63). Evidence only.
import random
random.seed(5)
m1=m2=9
for p in (5,7,9,13):
    for _ in range(400000):
        ku=1.0; kb=ku*2**random.randint(4,9)
        a=random.uniform(.5,2)*ku*random.choice((1,-1)); b=random.uniform(.5,2)*kb*random.choice((1,-1))
        if random.random()<.3: a=.5*ku*random.choice((1,-1))
        if random.random()<.3: b=.5*kb*random.choice((1,-1))
        n=random.randint(0,p-2)
        o=[random.uniform(-1,1)*2*ku/(100*p) for _ in range(n)]; sg=[random.choice((1,-1)) for _ in o]
        r=sum(x*y for x,y in zip(o,sg)); q=sum(x*x*y for x,y in zip(o,sg))
        for (k,k1,up) in ((a,b,True),(b,a,False)):
            for conj in (1,-1):                 # +1: F, -1: conj F ; k' = conj*k + s1*n1 + r
                for s1 in (1,-1):
                    n1=s1*(k1-conj*k-r)
                    ph=abs(k1*k1-conj*k*k-s1*n1*n1-q)
                    two=(conj==-1 and s1==-1) or (conj==1 and ((up and s1==-1) or ((not up) and s1==1)))
                    if two: m2=min(m2,ph/kb**2)
                    else: m1=min(m1,ph/(kb*ku))
print("min phase/(kb ku) = %.3f ; min phase/kb^2 (two squares) = %.3f"%(m1,m2))
