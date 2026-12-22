# AI-generated (Cursor agent, audit of P185).  Arbitrary precision (gmpy2/MPFR), one core.  Independent of the constructor's scripts.
#
# Zero-energy cocycles:  A_j = [[-V_j,-1],[1,0]],  M_n = A_{n-1}...A_0.
# Precision: P >= n*arcsinh(max|V|/2)/ln2 + 2 log2(n) + 60 bits.  Since ||A_j|| <= exp(arcsinh(max|V|/2)), the absolute error of M_n is then
# below 2^-40 or so, while ||M_n|| >= 1.  So every printed sample value of (1/n) log||M_n|| is correct to all printed digits.
# usage: python3 hp_check.py A | B | E | K | R
import gmpy2, math, sys, time, random
from gmpy2 import mpfr, mpc
LN2=math.log(2)
def setp(n,vmax): P=int(n*math.asinh(vmax/2)/LN2+2*math.log2(n)+60); gmpy2.get_context().precision=P; return P
def cis(t): s,c=gmpy2.sin_cos(2*gmpy2.const_pi()*t); return mpc(c,s)
def rnd(rng,P): return mpfr(rng.getrandbits(P))/gmpy2.exp2(P)
def lognorm(a,b,c,d):
    h=a*a+b*b+c*c+d*d; r=h*h-4; r=gmpy2.sqrt(r) if r>0 else mpfr(0)
    return float(gmpy2.log((h+r)/2))/2
class Prod:
    def __init__(s): s.a,s.b,s.c,s.d=mpfr(1),mpfr(0),mpfr(0),mpfr(1)
    def step(s,V): s.a,s.b,s.c,s.d=-V*s.a-s.c,-V*s.b-s.d,s.a,s.b
    def ln(s): return lognorm(s.a,s.b,s.c,s.d)
    def det(s): return float(s.a*s.d-s.b*s.c-1)

def rational(p,q,lam,x,y,marks,every=0):
    """f = 2 cos 2 pi x, omega = p/q, phases x + j y + C(j,2) p/q computed exactly mod 1 in the last term."""
    Z=[cis(mpfr(k)/q) for k in range(q)]; u=cis(x); w=cis(y); M=Prod(); out=[]; mx=0.0
    for j in range(marks[-1]):
        M.step(2*lam*(u*Z[(j*(j-1)//2*p)%q]).real); u=u*w
        if every and (j+1)%every==0: mx=max(mx,M.ln())
        if j+1 in marks: out.append(M.ln()/(j+1))
    return out,mx,M.det()

def secA():
    print("A. Theorem A, p/q=1/3, f=2cos(2 pi x), lambda=0.11 < 0.3313/3=0.11045.  (1/n) log||M_n(x,y)||; mean over 3 values of x; max of log||M_m||, m<=n")
    for name,mk,marks in (("y=sqrt2-1",lambda:gmpy2.sqrt(mpfr(2))-1,(1000,5000,20000)),
                          ("y=(sqrt5-1)/2",lambda:(gmpy2.sqrt(mpfr(5))-1)/2,(1000,5000,20000)),
                          ("y=1/6+sqrt2/2000",lambda:mpfr(1)/6+gmpy2.sqrt(mpfr(2))/2000,(1000,5000,20000)),
                          ("y=1/6+sqrt2/20000",lambda:mpfr(1)/6+gmpy2.sqrt(mpfr(2))/20000,(1000,5000,20000,60000))):
        t0=time.time(); P=setp(marks[-1],0.22); lam=mpfr(11)/100; R=[]; MX=0; D=0
        for x in (mpfr(0),mpfr(1)/7,mpfr(2)/5):
            o,mx,det=rational(1,3,lam,x,mk(),marks,50); R.append(o); MX=max(MX,mx); D=max(D,abs(det))
        print("  %-18s bits=%d  "%(name,P)+"  ".join("n=%d: %.7f"%(m,sum(r[i] for r in R)/len(R)) for i,m in enumerate(marks))+"  max log||M||=%.2f  |det-1|=%.0e (%.0fs)"%(MX,D,time.time()-t0),flush=True)

def secE():
    print("E. even q: p/q=1/2, f=2cos(2 pi x).  L_{1/2}(y) against the second-order prediction lambda^2/(2|cos 2 pi y|)")
    for lam100 in (5,10):
        for name,mk in (("sqrt2-1",lambda:gmpy2.sqrt(mpfr(2))-1),("(sqrt5-1)/2",lambda:(gmpy2.sqrt(mpfr(5))-1)/2),("sqrt3-1",lambda:gmpy2.sqrt(mpfr(3))-1)):
            t0=time.time(); lamf=lam100/100; n=20000; P=setp(n,2*lamf); lam=mpfr(lam100)/100; y=mk()
            o,_,det=rational(1,2,lam,mpfr(1)/7,y,(n//2,n)); a=2*o[1]-o[0]
            print("  lambda=%.2f y=%-12s bits=%d  growth rate on [n/2,n]: %.6f   prediction %.6f  (%.0fs)"%(lamf,name,P,a,lamf**2/(2*abs(math.cos(2*math.pi*float(y)))),time.time()-t0),flush=True)

def kr_sample(g,om,n,marks,rng,P):
    z=cis(rnd(rng,P)); w=cis(rnd(rng,P)); zeta=cis(om); M=Prod(); out=[]
    for j in range(n):
        z1=z*w; w=w*zeta; M.step(g*(z.real-z1.real)); z=z1
        if j+1 in marks: out.append(M.ln()/(j+1))
    return out,abs(M.det())

def secB():
    n=4000; marks=(1000,2000,4000); K=100
    print("B. model of arXiv:1206.1362, r=2, E=0:  V=g(cos 2 pi x_j - cos 2 pi x_{j+1}).  n=%d, %d random starting points; mean +- standard error"%(n,K))
    print("   columns: n=1000, 2000, 4000 | rate on [2000,4000] | 1/4 log(1+g^2) (lower bound of Thm 1.1) | 1/2 log(1+g^2) (value in Cor. 2.3)")
    for g10 in (3,5,8,10):
        for name,mk in (("golden mean",lambda:(gmpy2.sqrt(mpfr(5))-1)/2),("1/(50+golden)",lambda:1/(50+(gmpy2.sqrt(mpfr(5))-1)/2)),("1/(1000+golden)",lambda:1/(1000+(gmpy2.sqrt(mpfr(5))-1)/2))):
            t0=time.time(); gf=g10/10; P=setp(n,2*gf); g=mpfr(g10)/10; om=mk(); rng=random.Random(20261222+g10); R=[]; D=0
            for s in range(K): o,det=kr_sample(g,om,n,marks,rng,P); R.append(o); D=max(D,det)
            def ms(v): m=sum(v)/len(v); return m,math.sqrt(sum((u-m)**2 for u in v)/(len(v)-1)/len(v))
            q=[ms([r[i] for r in R]) for i in range(3)]; rate=ms([2*r[2]-r[1] for r in R])
            print("   g=%.1f %-16s bits=%d  %s | %.5f+-%.5f | %.5f | %.5f | |det-1|<=%.0e (%.0fs)"%(gf,name,P,"  ".join("%.5f+-%.5f"%v for v in q),rate[0],rate[1],.25*math.log(1+gf*gf),.5*math.log(1+gf*gf),D,time.time()-t0),flush=True)

def secK():
    n=4000; marks=(1000,2000,4000); K=200; gf=0.5; P=setp(n,2*gf); lam=mpfr(1)/2; om=(gmpy2.sqrt(mpfr(5))-1)/2; zeta=cis(om); rng=random.Random(3); R=[]; t0=time.time()
    for s in range(K):
        z=cis(rnd(rng,P)); w=cis(rnd(rng,P)); M=Prod(); o=[]
        for j in range(n):
            M.step(2*lam*z.real); z=z*w; w=w*zeta
            if j+1 in marks: o.append(M.ln()/(j+1))
        R.append(o)
    v=[2*r[2]-r[1] for r in R]; m=sum(v)/K; e=math.sqrt(sum((u-m)**2 for u in v)/(K-1)/K); q=sum(r[2] for r in R)/K
    print("K. benchmark in high precision: f=2cos(2 pi x), lambda=1/2, golden mean, bits=%d, n=%d, %d starting points: mean %.5f, rate on [n/2,n] %.5f+-%.5f (Kielstra-Lemm, double precision, n=30000: 0.08071) (%.0fs)"%(P,n,K,q,m,e,time.time()-t0),flush=True)

def secR():
    n=20000; marks=(5000,10000,20000); K=40
    print("R. cosine model f=2cos(2 pi x), lambda=0.1, E=0, omega near 1/3 (Theorem B(i)) and near 1/2, high precision.  n=%d, %d starting points"%(n,K))
    phi=lambda:(gmpy2.sqrt(mpfr(5))-1)/2
    for name,mk in (("golden mean",phi),("1/3+golden/100",lambda:mpfr(1)/3+phi()/100),("1/3+golden/1000",lambda:mpfr(1)/3+phi()/1000),("1/3+golden/10000",lambda:mpfr(1)/3+phi()/10000),("1/2+golden/1000",lambda:mpfr(1)/2+phi()/1000),("1/2+golden/10000",lambda:mpfr(1)/2+phi()/10000)):
        t0=time.time(); P=setp(n,0.2); lam=mpfr(1)/10; om=mk(); rng=random.Random(185); zeta=cis(om); R=[]
        for s in range(K):
            z=cis(rnd(rng,P)); w=cis(rnd(rng,P)); M=Prod(); o=[]
            for j in range(n):
                M.step(2*lam*z.real); z=z*w; w=w*zeta
                if j+1 in marks: o.append(M.ln()/(j+1))
            R.append(o)
        def ms(v): m=sum(v)/len(v); return m,math.sqrt(sum((u-m)**2 for u in v)/(len(v)-1)/len(v))
        q=[ms([r[i] for r in R]) for i in range(3)]; rate=ms([2*r[2]-r[1] for r in R])
        print("   omega=%-17s bits=%d  %s | rate on [n/2,n] %.5f+-%.5f  (%.0fs)"%(name,P,"  ".join("n=%d: %.5f+-%.5f"%((m,)+v) for m,v in zip(marks,q)),rate[0],rate[1],time.time()-t0),flush=True)

if __name__=="__main__":
    for s in sys.argv[1:]: {"A":secA,"B":secB,"E":secE,"K":secK,"R":secR}[s]()
