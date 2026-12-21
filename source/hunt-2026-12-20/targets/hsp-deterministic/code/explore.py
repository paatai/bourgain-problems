import sympy, random, math
from sympy import isprime, primitive_root, factorint

def gen_subgroup_generator(p, e, g):
    # g primitive root mod p; zeta = g^((p-1)/e) generates G_e of order e
    d=(p-1)//e
    zeta=pow(g,d,p)
    return zeta

def test_identities(p,e,g):
    # pick random s in F_p^*
    import random
    s=random.randrange(1,p)
    A0=pow(s,e,p)
    zeta=gen_subgroup_generator(p,e,g)
    # find z = some e-th root of A0: s is one; emulate "any root" by s*zeta^r
    r=random.randrange(0,e)
    z=(s*pow(zeta,r,p))%p
    assert pow(z,e,p)==A0
    # a defined by s=z*zeta^a => zeta^a = s/z => a = (-r) mod e
    # check reduction: Otilde(x)=O(z x)/A0 should equal (x+zeta^a)^e
    def O(x): return pow((x+s)%p,e,p)
    invA0=pow(A0,p-2,p)
    # a: s = z*zeta^a
    a=(-r)%e
    for _ in range(20):
        x=random.randrange(0,p)
        lhs=(O((z*x)%p)*invA0)%p
        rhs=pow((x+pow(zeta,a,p))%p,e,p)
        assert lhs==rhs,(x,lhs,rhs)
    # check query at zeta^b gives g(a-b)
    def gfun(c): return pow((1+pow(zeta,c%e,p))%p,e,p)
    for _ in range(20):
        b=random.randrange(0,e)
        val=(O((z*pow(zeta,b,p))%p)*invA0)%p
        assert val==gfun(a-b),(b,)
    # even symmetry g(c)=g(-c)
    for _ in range(min(e,50)):
        c=random.randrange(0,e)
        assert gfun(c)==gfun(-c)
    return True

def collision_stats(p,e,g):
    zeta=gen_subgroup_generator(p,e,g)
    gvals=[pow((1+pow(zeta,c,p))%p,e,p) for c in range(e)]
    from collections import Counter
    cnt=Counter(gvals)
    # classes under c ~ -c
    maxpre=max(cnt.values())
    distinct=len(cnt)
    # count collisions beyond {c,-c}: build map value->set of c, check if all within a +-pair
    val2cs={}
    for c,v in enumerate(gvals):
        val2cs.setdefault(v,[]).append(c)
    extra=0
    for v,cs in val2cs.items():
        # allowed classes: {c,-c mod e}; number of distinct classes present
        classes=set()
        for c in cs:
            classes.add(min(c,(-c)%e))
        if len(classes)>1:
            extra+= (len(classes)-1)  # extra distinct classes colliding
    return distinct, maxpre, extra, e

if __name__=="__main__":
    random.seed(1)
    tests=[]
    # a few primes
    import sympy
    for p in [1009,2003,10007,100003,1000003]:
        g=int(primitive_root(p))
        for e in sorted(set(factorint(p-1).keys())| {d for d in range(2,p-1) if (p-1)%d==0}):
            if e<2 or e> (p-1)//2: continue
            # limit to a sample of e values
            pass
    # structured sweep: for each p, test a range of e dividing p-1
    for p in [10007,100003,1000003,10000019]:
        if not isprime(p): 
            print("notprime",p); continue
        g=int(primitive_root(p))
        divs=sorted([d for d in range(2,(p-1)//2+1) if (p-1)%d==0])
        # sample up to ~12 divisors spread in log
        import numpy as np
        if len(divs)>14:
            idx=sorted(set(int(round(x)) for x in np.linspace(0,len(divs)-1,14)))
            divs=[divs[i] for i in idx]
        for e in divs:
            ok=test_identities(p,e,g)
            distinct,maxpre,extra,_=collision_stats(p,e,g)
            print(f"p={p} e={e} d={(p-1)//e} distinct={distinct}/{e} maxpre={maxpre} extraclasscoll={extra} ratio_e_over_sqrtp={e/ p**0.5:.3f}")
