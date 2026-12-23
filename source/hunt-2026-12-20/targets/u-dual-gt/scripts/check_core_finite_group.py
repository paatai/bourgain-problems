# Sanity check (NOT a proof) of the core, Proposition 5 in CONSTRUCTOR-3-ADDENDUM.md:
# exact A-norms of products of quadratic characters and the bound  X^{-1} sum_{|b|!=1} 2^{-|b|} ||Phi^b||_A.
import itertools, math, cmath
def blocks(n):
    out=[]
    for b in itertools.product((-1,0,1),repeat=n):
        if sum(map(abs,b))>=2 and tuple(-x for x in b) not in out: out.append(b)
    return out
def cvec(beta):
    n=len(beta); nz=[j for j in range(n) if beta[j]]; p,q=nz[0],nz[1]
    rest=sum(beta[j] for j in range(n) if j not in (p,q))
    for tau in (1,2):
        v=beta[q]*tau+rest
        if v!=0:
            c=[1]*n; c[q]=tau; c[p]=-beta[p]*v
            assert all(c) and sum(x*y for x,y in zip(c,beta))==0
            return c
    raise AssertionError
def Anorm1(s,p):   # A-norm of e(s y^2/p) on F_p, computed directly
    tot=0
    for k in range(p):
        tot+=abs(sum(cmath.exp(2j*math.pi*((s*y*y-k*y)%p)/p) for y in range(p)))/p
    return tot
p=31
for s in range(-3,4): print("p=31, s =",s,": A-norm",round(Anorm1(s,p),6),"  sqrt(p) =",round(math.sqrt(p),6))
for n in (2,3,4,5):
    Bl=blocks(n); C=[cvec(b) for b in Bl]; B=len(Bl); assert B==(3**n-1-2*n)//2
    mx=max(abs(x) for c in C for x in c)
    # exponent of p in ||Phi^b||_A / X is -(number of blocks with <c,b>=0)/2
    zeros={b:sum(1 for c in C if sum(x*y for x,y in zip(c,b))==0) for b in itertools.product((-1,0,1),repeat=n)}
    assert all(z>=1 for b,z in zeros.items() if sum(map(abs,b))>=2) and all(zeros[b]==0 for b in zeros if sum(map(abs,b))==1)
    for P in (10**3,10**4,10**6,10**8):
        S=sum(2.0**(-sum(map(abs,b)))*P**(-zeros[b]/2) for b in zeros if sum(map(abs,b))!=1)
        print("n",n,"B",B,"max|c|",mx,"p ~",P,": sum =",round(S,5))
