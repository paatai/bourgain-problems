# Multiprecision value of (1/n) E log||M_n|| (an upper bound for L by subadditivity, up to sampling error) at E=0 for
#   V(n) = g (cos 2pi x_n - cos 2pi x_{n+1}),  x_n = x + n y + binom(n,2) omega   (arXiv:1206.1362, r=2).
import gmpy2, random, math, statistics as st
from gmpy2 import mpfr, mpc
def one(g,om,x,y,n):
    I=mpc(0,1); tp=2*gmpy2.const_pi(); e=gmpy2.exp(I*tp*x); w=gmpy2.exp(I*tp*y); u=gmpy2.exp(I*tp*om)
    a,b,c,d=mpfr(1),mpfr(0),mpfr(0),mpfr(1)
    for j in range(n):
        f=e*w; t=-g*(e.real-f.real); a,b,c,d=t*a-c,t*b-d,a,b; e=f; w=w*u
    assert abs(a*d-b*c-1)<mpfr('1e-50')
    return float(gmpy2.log(gmpy2.sqrt(a*a+b*b+c*c+d*d)))/n
gmpy2.get_context().precision=3000
random.seed(5); gold=(gmpy2.sqrt(mpfr(5))-1)/2; n=3000; S=60
P=[(mpfr(random.random()),mpfr(random.random())) for _ in range(S)]
for g in ('0.3','0.5','0.8'):
    for name,om in (('gold',gold),('gold/200',gold/200),('gold/2000',gold/2000)):
        v=[one(mpfr(g),om,x,y,n) for x,y in P]; G=float(g)
        print("g=%s omega=%-9s n=%d: (1/n)E log||M_n|| = %.4f +- %.4f   vs (1/2)log(1+g^2)=%.4f, (1/4)log(1+g^2)=%.4f"%(g,name,n,st.mean(v),st.stdev(v)/S**.5,.5*math.log(1+G*G),.25*math.log(1+G*G)),flush=True)
