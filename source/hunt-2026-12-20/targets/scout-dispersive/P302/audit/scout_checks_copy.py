# Sanity checks for P302/CONSTRUCTOR.md (not part of any proof, except that the finite identities are exact integer checks).
import itertools, math, cmath
import numpy as np
from collections import Counter

print("== 1. character sums N_p(k) = sum_{l in F_p^d, |l|^2=0} e(k.l/p), d even, |k|^2=0 mod p")
def Np(p,d):
    # distribution of l on the cone, exact via counting k.l mod p
    cone=[l for l in itertools.product(range(p),repeat=d) if sum(x*x for x in l)%p==0]
    A=np.array(cone)
    res={}
    ks=[k for k in cone]
    import random
    random.seed(1)
    ks=[tuple([0]*d)]+random.sample(ks,min(12,len(ks)))
    out=[]
    for k in ks:
        c=Counter((A@np.array(k)%p).tolist())
        val=sum(c[j]*cmath.exp(2j*math.pi*j/p) for j in c)
        out.append((k,val.real,abs(val.imag)))
    return len(cone),out
for p,d in [(5,4),(13,4),(5,6)]:
    n,out=Np(p,d)
    pred=p**(d//2-1)*(p-1)
    ok=all(abs(v-(pred+(p**(d-1) if not any(k) else 0)))<1e-6*n and im<1e-6*n for k,v,im in out)
    print(p,d,"cone size",n,"formula",p**(d-1)+pred,"character sums ok:",ok, "lower bound (N-1)/p^{d/2} =",(pred-1)/p**(d/2))

print("== 2. densities: #{k mod p^2: |k|^2=0 mod p^2} for d=3 is p^4+p^3-p^2; #{k mod p:|k|^2=0} for d=4 is p^3+p^2-p")
for p in [3,5,7,11]:
    sq=np.zeros(p*p,dtype=object)
    for x in range(p*p): sq[x*x%(p*p)]+=1
    def conv(a,b,n):
        c=[0]*n
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y: c[(i+j)%n]+=x*y
        return c
    c3=conv(conv(sq,sq,p*p),sq,p*p)
    s1=[0]*p
    for x in range(p): s1[x*x%p]+=1
    c4=conv(conv(s1,s1,p),conv(s1,s1,p),p)
    print(p,c3[0]==p**4+p**3-p**2,c4[0]==p**3+p**2-p)

print("== 3. averaging lemma of Section 1: T^1, E=1, W>=0; error of e^{-itL}h versus e^{-itca}h, times m^2")
N=24
ks=np.arange(-N,N+1)
W={0:1.3,1:0.4,-1:0.4,2:-0.5,-2:-0.5,3:0.2,-3:0.2}   # symmetric real trigonometric polynomial (positivity not used)
What=np.array([[W.get(a-b,0.0) for b in ks] for a in ks])
i1=list(ks).index(1); im=list(ks).index(-1)
A=What[np.ix_([i1,im],[i1,im])]
w,v=np.linalg.eigh(A); a=w[-1]; h=np.zeros(len(ks)); h[[i1,im]]=v[:,-1]
c=1.7;t=2.1
for m in [2,4,8,16,32,64]:
    L=m*m*np.diag(ks**2-1.0)+c*What
    ww,vv=np.linalg.eigh(L)
    u=vv@(np.exp(-1j*t*ww)*(vv.T@h))
    print(m, np.linalg.norm(u-np.exp(-1j*t*c*a)*h)*m*m)

print("== 4. d=6, q_c=3: values of f_lambda at 2 pi l/p for |l|^2=0 mod p, p | lambda (exact theta coefficients)")
def f_at(l,p,lam,d):
    # coefficient of q^lam in prod_i sum_n e(n l_i/p) q^{n^2}
    poly=np.zeros(lam+1); poly[0]=1
    for li in l:
        th=np.zeros(lam+1)
        for n in range(-int(math.isqrt(lam)),math.isqrt(lam)+1):
            th[n*n]+=math.cos(2*math.pi*n*li/p)
        new=np.zeros(lam+1)
        for e in np.nonzero(th)[0]:
            new[e:]+=th[e]*poly[:lam+1-e]
        poly=new
    return poly[lam]
d=6
for p,lams in [(5,[5*k for k in (33,34,37,41)]),(13,[13*k for k in (11,17,19)])]:
    cone_l=[(1,2)+(0,)*(d-2)] if p==5 else [(2,3)+(0,)*(d-2)]
    l=cone_l[0]
    for lam in lams:
        r=f_at((0,)*d,1,lam,d); val=f_at(l,p,lam,d)
        pred=p**(d//2-1)*(p-1)/(p**(d-1)+p**(d//2-1)*(p-1))
        print(p,lam,"r_6 =",int(round(r)),"ratio f(l/p)/f(0) =",val/r,"cone average =",pred)
