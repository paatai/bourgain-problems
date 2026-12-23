"""Variant of Proposition 4, independent of the paper's choice (own test of the auditor, an AI agent).
G=(Z/3)^n x (Z/3)^b, Phi_j(x,y)=e(x_j/3) prod_i e(v_ij y_i^2/3), v_ij in {1,-1}; X=3^(b/2).
|Phi_j^|<=1/X, and for beta in {-1,0,1}^n: ||Phi^beta||_A = 3^((b-r)/2), r=#{i: <v_i,beta>=0 mod 3}.
So sum_j |int f Re Phi_j| <= 2(1+1/X+E)||f||_Z, E=sum_{|beta|>=2} 2^-|beta| 3^(-r/2), and ||Q||<=4(1+1/X+E), ||J||<=1.
The Gauss sum values are checked directly; E is computed by complete enumeration of all beta."""
import numpy as np, itertools, time
w=np.exp(2j*np.pi/3)
for s in range(3):
    psi=np.array([w**((s*y*y)%3) for y in range(3)]); c=np.fft.fft(psi)/3
    print("s=%d |coeff|="%s,np.round(abs(c),6)," A-norm=%.6f"%abs(c).sum()," (sqrt3=%.6f)"%3**.5)
def betas(n):
    g=np.array(list(itertools.product((-1,0,1),repeat=n)),dtype=np.int16); return g
rng=np.random.default_rng(3)
for n in (2,3,4,6,8,10,12):
    g=betas(n); wt=np.abs(g).sum(1); sel=wt>=2; gs=g[sel]; ws=wt[sel]
    for b in (4*n,6*n,8*n,10*n):
        best=None
        for tr in range(3):
            v=rng.choice([-1,1],size=(b,n)).astype(np.int16)
            r=np.zeros(len(gs),dtype=np.int32)
            for i in range(b): r+=((gs@v[i])%3==0)
            E=float((2.0**(-ws)*3.0**(-r/2)).sum())
            if best is None or E<best[0]: best=(E,int(r.min()))
        X=3.0**(b/2); Q=4*(1+1/X+best[0])
        print("n=%2d b=%3d X=3^%.0f  min r=%2d  E=%.4f  ||Q||<=%.3f  | sup norm only: ||Q|| about 2*E|sum th_j Re Phi_j| ~ %.2f"%(n,b,b/2,best[1],best[0],Q,2*np.sqrt(n/np.pi)))
# expectation bound: P(<v,beta>=0 mod 3)=(1+2(-1/2)^m)/3 for |beta|=m, so E over v of E = sum_m C(n,m)(1-p_m(1-3^-.5))^b
from math import comb
for n in (2,5,10,20,40,80):
    b=1
    f=lambda b:sum(comb(n,m)*(1-(1+2*(-.5)**m)/3*(1-3**-.5))**b for m in range(2,n+1))
    while f(b)>.5: b+=1
    print("n=%3d: smallest b with mean of E <= 1/2: %d  (b/n=%.2f)"%(n,b,b/n))
