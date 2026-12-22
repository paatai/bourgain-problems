# Floating point sanity checks (NOT part of any proof).  Averaged Lyapunov exponent at E=0 over the skew shift
#   x_j = x + j y + binom(j,2) omega,   finite n, mean over random (x,y), +- standard error over the samples.
# (1/n) E log||M_n|| is an UPPER bound for L (subadditivity), up to sampling error.
import numpy as np
rng=np.random.default_rng(1)
gold=(np.sqrt(5)-1)/2
def lyap(pot,om,E,n,S,seed=0):
    r=np.random.default_rng(seed); x=r.random(S); y=r.random(S)
    a=np.ones(S); b=np.zeros(S); c=np.zeros(S); d=np.ones(S); lg=np.zeros(S)     # M = [[a,b],[c,d]]
    for j in range(n):
        v=pot(x,y); t=E-v
        a,b,c,d=t*a-c,t*b-d,a,b
        x=(x+y)%1.; y=(y+om)%1.
        if j%16==15:
            s=np.sqrt(a*a+b*b+c*c+d*d); lg+=np.log(s); a/=s;b/=s;c/=s;d/=s
    lg+=np.log(np.sqrt(a*a+b*b+c*c+d*d)); L=lg/n
    return L.mean(), L.std()/np.sqrt(S)
if __name__=="__main__":
    print("== A. Krueger's model (arXiv:1206.1362, r=2): V(n)=g(cos 2pi x_n - cos 2pi x_{n+1}), E=0. Claimed there: L=(1/2)log(1+g^2) (Cor 2.3), L>=(1/4)log(1+g^2) (Thm 1.1)")
    for g in (0.3,0.5,0.8):
        P=lambda x,y,g=g: g*(np.cos(2*np.pi*x)-np.cos(2*np.pi*(x+y)))
        for name,om in (("0",0.),("gold/20000",gold/20000),("gold/2000",gold/2000),("gold/200",gold/200),("gold/20",gold/20),("gold",gold)):
            out=[]
            for n in (2000,20000,100000):
                m,s=lyap(P,om,0.,n,200); out.append("n=%d: %.5f+-%.5f"%(n,m,s))
            print("g=%.1f omega=%-11s 1/2log=%.4f 1/4log=%.4f | "%(g,name,.5*np.log(1+g*g),.25*np.log(1+g*g))+"  ".join(out),flush=True)
    print("== B. V(n)=2 lam cos 2pi x_n, E=0, omega=p/q: claim L=0 for q odd, lam<0.324/q (q even: no claim)")
    for (p,q) in ((0,1),(1,3),(2,5),(1,2),(1,4)):
        for lam in (0.3/q,0.15/q):
            P=lambda x,y,lam=lam: 2*lam*np.cos(2*np.pi*x)
            out=[]
            for n in (2000,20000,100000):
                m,s=lyap(P,p/q,0.,n,200); out.append("n=%d: %.6f+-%.6f"%(n,m,s))
            print("omega=%d/%d lam=%.4f lam^2=%.5f | "%(p,q,lam,lam*lam)+"  ".join(out),flush=True)
