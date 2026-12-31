# Exact / high-precision tests for Prop 1, Lemma 4 (with T-T), quasi-independence, constants.
import itertools, random, math
from fractions import Fraction as Fr
from mpmath import mp, mpf, exp, log, cos, sin, pi, sqrt
mp.dps=40
random.seed(1)
class Grp:
    # finite abelian group prod Z/n_i (n_i=0 means Z)
    def __init__(s,ns): s.ns=ns; s.zero=tuple(0 for _ in ns)
    def r(s,v): return tuple((a%n if n else a) for a,n in zip(v,s.ns))
    def add(s,a,b): return s.r(tuple(x+y for x,y in zip(a,b)))
    def neg(s,a): return s.r(tuple(-x for x in a))
    def sub(s,a,b): return s.add(a,s.neg(b))
    def rnd(s,R=6): return s.r(tuple(random.randrange(n) if n else random.randint(-R,R) for n in s.ns))
def qind(G,B):
    # quasi-independent iff all 2^|B| subset sums distinct
    sums={G.zero}
    for b in B:
        new={G.add(x,b) for x in sums}
        if new & sums: return False
        sums|=new
    return True
def q(G,T):
    T=[t for t in set(T) if t!=G.zero]
    best=0
    # DFS keeping the subset sum sets
    def rec(i,sums,k):
        nonlocal best
        best=max(best,k)
        if k+len(T)-i<=best: return
        for j in range(i,len(T)):
            if k+len(T)-j<=best: return
            new={G.add(x,T[j]) for x in sums}
            if not (new&sums): rec(j+1,sums|new,k+1)
    rec(0,{G.zero},0)
    return best
# check: "all subset sums distinct" equals the definition with coefficients -1,0,1 (also with torsion)
for _ in range(300):
    G=Grp(random.choice([(2,2,2),(4,),(12,),(6,2),(0,),(0,2),(3,3)]))
    B=list({G.rnd() for _ in range(random.randint(1,4))})
    d=all(any(n)==False or G.r(tuple(sum(n[i]*B[i][c] for i in range(len(B))) for c in range(len(G.ns))))!=G.zero for n in itertools.product((-1,0,1),repeat=len(B)))
    assert d==qind(G,B),(G.ns,B)
# Lemma 4: procedure
worst=(0,0,0); mn=1
for it in range(400):
    G=Grp(random.choice([(2,)*5,(2,)*7,(4,4),(16,),(64,),(101,),(12,6),(0,),(0,0),(0,2),(0,2,2),(3,3,3)]))
    T=list({G.rnd() for _ in range(random.randint(1,9))})
    if all(t==G.zero for t in T): continue
    if random.random()<.3: T.append(G.zero)
    qq=q(G,T); S={G.zero}; J=0
    while True:
        c=[y for y in T if Fr(len(S|{G.add(s,y) for s in S}),len(S))>Fr(9,8)]
        if not c: break
        y=random.choice(c); S|={G.add(s,y) for s in S}; J+=1
    assert J<40*qq and len(S)<=(40*math.e)**qq
    hat=lambda chi: Fr(len(S&{G.add(s,chi) for s in S}),len(S))
    for t in T: assert hat(t)>=Fr(7,8)
    for t in T:
        for u in T:
            h=hat(G.sub(t,u)); mn=min(mn,h); assert h>=Fr(1,2)
    worst=(max(worst[0],J/qq),max(worst[1],math.log(len(S))/qq),qq)
print("Lemma 4 ok: max J/q, max log|S|/q:",worst[:2]," min sigma^ on T-T:",float(mn))
print("40*log(9/8)=",40*math.log(9/8)," 1+log40=",1+math.log(40)," 40e=",40*math.e," e^5=",math.e**5)
# Prop 1 in finite cyclic-type groups, with repetitions and 0
def rho(G,Y,b,R=12):
    f={G.zero:mpf(1)}
    w=[exp(-b*j*j) for j in range(R+1)]
    for y in Y:
        g={}
        for chi,v in f.items():
            for j in range(-R,R+1):
                k=G.add(chi,G.r(tuple(j*c for c in y))); g[k]=g.get(k,mpf(0))+v*w[abs(j)]
        f=g
    return f
err=mpf(0)
for it in range(40):
    G=Grp(random.choice([(2,2,2),(4,),(12,),(6,2),(3,3)]))
    b=random.choice([mpf(1)/2,log(2),mpf(2)])
    Y=[G.rnd() for _ in range(random.randint(1,4))]
    if random.random()<.5: Y.append(G.zero)
    if random.random()<.5: Y.append(Y[0])
    f=rho(G,Y,b); f0=f[G.zero]; th=sum(exp(-b*j*j) for j in range(-12,13))
    S=sum(f.values())/f0
    assert abs(S-th**len(Y)/f0)<mpf(10)**-25
    # density at every point of the dual group
    pts=list(itertools.product(*[range(n) for n in G.ns]))
    h=lambda s: sqrt(pi/b)*sum(exp(-(s+2*pi*l)**2/(4*b)) for l in range(-12,13))
    tot=mpf(0)
    for g in pts:
        val=sum(v*cos(2*pi*sum(mpf(c*x)/n for c,x,n in zip(chi,g,G.ns))) for chi,v in f.items())/f0
        pr=mpf(1)
        for y in Y: pr*=h(2*pi*sum(mpf(c*x)/n for c,x,n in zip(y,g,G.ns)))
        err=max(err,abs(val-pr/f0)); assert -mpf(10)**-20<=val<=S+mpf(10)**-20
        tot+=val
    assert abs(tot/len(pts)-1)<mpf(10)**-20
print("Prop 1 ok, max deviation of the two formulas for the density:",mp.nstr(err,3))
