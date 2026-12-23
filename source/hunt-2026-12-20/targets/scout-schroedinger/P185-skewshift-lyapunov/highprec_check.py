# Is the plateau L_n ~ 0.12-0.19 near y = 1/2 (double precision) real or a rounding artefact?  Same products in multiprecision.
# omega=p/q, V=2 lam cos 2pi x_j, E=0, y irrational (offset sqrt(2)*1e-9 added).  Phases by exact rotation recurrences at working precision.
import gmpy2, sys, time, math
from gmpy2 import mpfr, mpc
def run(p,q,lam,y0,x0,bits,ns):
    gmpy2.get_context().precision=bits
    y=mpfr(repr(y0))+gmpy2.sqrt(mpfr(2))*mpfr('1e-9'); x=mpfr(repr(x0))
    tp=2*gmpy2.const_pi()
    e=gmpy2.exp(mpc(0,1)*tp*x); w=gmpy2.exp(mpc(0,1)*tp*y); u=gmpy2.exp(mpc(0,1)*tp*mpfr(p)/q)
    a,b,c,d=mpfr(1),mpfr(0),mpfr(0),mpfr(1); lam=mpfr(repr(lam)); out=[]; mx=0.
    for j in range(max(ns)):
        t=-2*lam*e.real; a,b,c,d=t*a-c,t*b-d,a,b
        e=e*w; w=w*u
        if j%200==199 or j+1 in ns:
            g=float(gmpy2.log(gmpy2.sqrt(a*a+b*b+c*c+d*d))); mx=max(mx,g)
            if j+1 in ns: out.append((j+1,g/(j+1)))
    det=float(abs(a*d-b*c-1))
    return out,mx,det
for (p,q,lam,y0,x0,ns) in ((0,1,.3,.501,.1,(2000,20000,60000)),(0,1,.3,.5003,.1,(2000,20000,60000)),(0,1,.3,.49997282,.1,(2000,20000,110000,220000)),
                           (1,3,.1,.49997282,.1,(2000,20000,110000,220000)),(1,3,.1,.58332005,.1,(2000,20000,110000,220000)),(2,5,.06,.49997282,.1,(2000,20000,110000,220000))):
    for bits in (53,16000):
        t0=time.time(); out,mx,det=run(p,q,lam,y0,x0,bits,ns)
        print("omega=%d/%d lam=%.3f y=%.8f bits=%5d | "%(p,q,lam,y0,bits)+"  ".join("n=%d: %.6f"%o for o in out)+" | max log||M_n||=%.1f, |det-1|=%.1e (%.0fs)"%(mx,det,time.time()-t0),flush=True)
