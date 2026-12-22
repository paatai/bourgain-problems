import itertools, random
from fractions import Fraction as F
try:
    import sympy as sp
    s,t,M,c1,c2,c3,c4,e1,e2,e3,e4,p=sp.symbols('s t M c1 c2 c3 c4 e1 e2 e3 e4 p')
    MJ=M+(s-t)**2; al=M+s**2-2*s*t; be=M+t**2-2*s*t; g=M-s*t
    print("(1.2)", sp.expand(MJ+2*g-M-al-be)==0, sp.expand(MJ**2+2*g**2-M**2-al**2-be**2)==0)
    Q4=sp.expand(c1*(s-t)**4+c2*(s**2-2*s*t)**2+c3*(t**2-2*s*t)**2+c4*s**2*t**2)
    At,Ct,Bt=c1+c2,c1+c3,-2*(c1+c2+c3)-c4
    P=sp.Poly(Q4,s,t)
    print("Q4 coefficients", all(sp.expand(P.coeff_monomial(m)-v)==0 for m,v in [(s**4,At),(s**3*t,-4*At),(s**2*t**2,2*At+2*Ct-Bt),(s*t**3,-4*Ct),(t**4,Ct)]))
    lhs=sp.expand(c1*MJ**2+c2*al**2+c3*be**2+c4*g**2)
    rhs=sp.expand((c1+c2+c3+c4)*M**2+2*M*(At*s**2+Bt*s*t+Ct*t**2)+Q4)
    print("sum c f^2 = D + 2 M Q~ + Q4", sp.expand(lhs-rhs)==0)
    lin=sp.expand(e1*MJ+e2*al+e3*be+e4*g-(e1+e2+e3+e4)*M-((e1+e2)*s**2+(-2*(e1+e2+e3)-e4)*s*t+(e1+e3)*t**2))
    print("sum e f = N + Q", lin==0)
except ImportError:
    print("no sympy")
# brute force for J=1: all integer e,c on the labels (M0,M1,alpha,beta,g) with small entries and (sum e f)^2 = sum c f^2 identically
def polyvals(pt):
    s,t=pt
    m=1
    return (m, m+(s-t)**2, m+s*s-2*s*t, m+t*t-2*s*t, m-s*t)
pts=[(random.randint(-50,50),random.randint(-50,50)) for _ in range(12)]
V=[polyvals(q) for q in pts]
from collections import defaultdict
rng=range(-3,4)
sq=defaultdict(list)
for c in itertools.product(rng,repeat=5):
    sq[tuple(sum(a*b*b for a,b in zip(c,v)) for v in V)].append(c)
sols=set(); bad=0; n=0
fv=[tuple(v[i] for v in V) for i in range(5)]
for e in itertools.product(rng,repeat=5):
    S=tuple(sum(a*b for a,b in zip(e,v)) for v in V)
    for c in sq.get(tuple(x*x for x in S),[]):
        n+=1
        prop=[i for i in range(5) for q in range(-15,16) if tuple(q*y for y in fv[i])==S]
        if not prop: bad+=1
        if sum(c)==1:
            if not any(S==fv[i] or S==tuple(-y for y in fv[i]) for i in range(5)): bad+=1
            if c==e and not any(S==fv[i] for i in range(5)): bad+=1
print("J=1 brute force over |entries|<=3: identities found",n,"exceptions to Lemma 2",bad)
