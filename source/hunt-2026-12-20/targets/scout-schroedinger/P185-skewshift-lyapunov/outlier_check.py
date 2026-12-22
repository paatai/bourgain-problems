# Which samples (x,y) of lyap_check.py (seed 0, 200 samples) carry the non-decaying mean at omega = p/q?   Then a scan in y.
import numpy as np
def Ln(x,y,om,lam,ns,E=0.):
    x=x.copy(); y=np.array(y,float).copy(); S=len(x)
    a=np.ones(S); b=np.zeros(S); c=np.zeros(S); d=np.ones(S); lg=np.zeros(S); out={}
    for j in range(max(ns)):
        t=E-2*lam*np.cos(2*np.pi*x); a,b,c,d=t*a-c,t*b-d,a,b
        x=(x+y)%1.; y=(y+om)%1.
        if j%16==15 or j+1 in ns:
            s=np.sqrt(a*a+b*b+c*c+d*d); lg+=np.log(s); a/=s;b/=s;c/=s;d/=s
        if j+1 in ns: out[j+1]=lg/(j+1)
    return out
r=np.random.default_rng(0); X=r.random(200); Y=r.random(200)
for (p,q,lam) in ((0,1,0.3),(1,3,0.1),(2,5,0.06)):
    o=Ln(X,Y,p/q,lam,(2000,20000,100000)); L=o[100000]; i=np.argsort(-L)[:4]
    print("omega=%d/%d lam=%.3f: largest samples"%(p,q,lam))
    for k in i:
        # distance of 2*q*y to the integers measures the resonance  2 rho = 1/2 in (q y)Z + Z to first order (y near an odd multiple of 1/(2q))
        print("   y=%.8f  dist(y,(2k+1)/(2q))=%.2e  L_n (n=2000,20000,100000) = %.5f %.5f %.5f"%(Y[k],abs((q*Y[k]-.5+.5)%1-.5)/q,o[2000][k],o[20000][k],L[k]))
    print("   mean without the largest sample: %.6f; second largest %.5f"%(np.delete(L,i[0]).mean(),L[i[1]]))
print("scan: omega=0, lam=0.3, y=1/2+delta, max over 40 values of x of L_n")
xs=np.arange(40)/40
for de in (1e-2,3e-3,1e-3,3e-4,1e-4,3e-5,1e-5,1e-6):
    o=Ln(xs,np.full(40,.5+de),0.,0.3,(2000,20000,200000)); print("   delta=%.0e  "%de+"  ".join("n=%d: %.5f"%(n,v.max()) for n,v in o.items()),flush=True)
