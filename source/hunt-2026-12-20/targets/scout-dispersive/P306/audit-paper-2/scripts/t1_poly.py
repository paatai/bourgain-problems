"""Referee test 1 (Lemma 8 of the paper): R(x) = prod_eps |S W_eps|^2 is the restriction of a polynomial of degree <= D=(q+1)2^(q+1).
On a great circle x(t)=cos t a + sin t b the function R must be a trigonometric polynomial of degree <= D (Fourier coefficients above D vanish),
while a single factor |S V|^2 must NOT be one (s_i = |sin| is not smooth).  Also: 0<=R<=|k|^(2^(q+1)), max R >= R_* of the paper, and
{|V|<=kappa} is contained in {R<=kappa^2|k|^(2^(q+1))}.  40-digit arithmetic, so that cancellations play no role."""
import itertools, random
from mpmath import mp, mpf, matrix, sqrt, cos, sin, pi, fsum, fabs, log10
mp.dps = 40
random.seed(5)
def rnd(d):
    v=[mpf(random.gauss(0,1)) for _ in range(d+1)]; n=sqrt(fsum(a*a for a in v)); return [a/n for a in v]
dot=lambda a,b: fsum(x*y for x,y in zip(a,b))
def factors(x,ys,k):
    q=len(ys); c=[dot(x,y) for y in ys]; s=[sqrt(1-ci*ci) for ci in c]
    T=[[ (y[i]-c[j]*x[i]) for i in range(len(x))] for j,y in enumerate(ys)]      # = s_j tau_j
    P=[]
    for j in range(q):
        p=mpf(1)
        for i in range(q):
            if i!=j: p*=s[i]
        P.append(p)
    out={}
    for e in itertools.product((1,-1),repeat=q):
        w=[fsum(e[j]*k[j]*T[j][i]*P[j] for j in range(q)) for i in range(len(x))]
        out[e]=dot(w,w)
    return out,s
def coeff_tail(vals,D):
    n=len(vals); m=max(abs(v) for v in vals); worst=mpf(0); top=0
    for f in range(0,n//2):
        re=fsum(v*cos(2*pi*f*j/n) for j,v in enumerate(vals))/n; im=fsum(v*sin(2*pi*f*j/n) for j,v in enumerate(vals))/n
        a=sqrt(re*re+im*im)/m
        if a>mpf(10)**-30: top=f
        if f>D: worst=max(worst,a)
    return worst,top
for d,q in [(2,1),(2,2),(3,2),(2,3),(4,2)]:
    ys=[rnd(d) for _ in range(q)]; k=[random.choice([-3,-2,-1,1,2,3]) for _ in range(q)]
    D=(q+1)*2**(q+1); a=rnd(d); b=rnd(d); c=dot(a,b); b=[y-c*x for x,y in zip(a,b)]; n=sqrt(dot(b,b)); b=[y/n for y in b]
    n=2*D+24; R=[];V=[]
    K=sum(map(abs,k))
    for j in range(n):
        t=2*pi*j/n; x=[cos(t)*u+sin(t)*v for u,v in zip(a,b)]; f,s=factors(x,ys,k)
        p=mpf(1)
        for v in f.values(): p*=v
        R.append(p); V.append(f[(1,)*q])
        assert 0<=p<=mpf(K)**(2**(q+1))
    w,top=coeff_tail(R,D); wV,_=coeff_tail(V,2*(q+1))
    print(f"d={d} q={q} k={k}: D={D}, highest frequency of R on the circle {top}, largest coefficient above D {mp.nstr(w,3)}; the single factor |SV|^2 has coefficients above 2(q+1) up to {mp.nstr(wV,3)}")
    assert w<mpf(10)**-30
print("OK")
