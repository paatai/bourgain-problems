# Independent numerical checks for the paper p301-schroedinger-observability-rough-potentials (referee's program).
# One core. Finite sets of frequencies: the proofs of Lemma 10 and of (2.7), (5.1) hold word for word for compressions to a finite set.
import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"
import numpy as np, itertools, math, time
from fractions import Fraction as Fr
rng=np.random.default_rng(301)
t0=time.time()

def comps(pts,M,d):
    P=np.array(pts); idx={tuple(p):i for i,p in enumerate(P)}
    q=(P**2).sum(1)
    shifts=[k for k in itertools.product(range(-int(M),int(M)+1),repeat=d) if 0<sum(x*x for x in k)<=M*M]
    par=list(range(len(P)))
    def f(i):
        while par[i]!=i: par[i]=par[par[i]]; i=par[i]
        return i
    for i,p in enumerate(P):
        for k in shifts:
            j=idx.get(tuple(p+np.array(k)))
            if j is not None and j>i and abs(q[i]-q[j])<=M**d:
                a,b=f(i),f(j)
                if a!=b: par[a]=b
    return np.array([f(i) for i in range(len(P))])

def coeffs(d,deg,B,support=None):
    # real trigonometric polynomial of degree <= deg; returned as dict k->c, scaled so that sup norm on a fine grid is B
    c={}
    for k in itertools.product(range(-deg,deg+1),repeat=d):
        if sum(x*x for x in k)<=deg*deg and (support is None or support(k)):
            if k not in c:
                z=rng.normal()+1j*rng.normal()
                if all(x==0 for x in k): z=z.real
                c[k]=z; c[tuple(-x for x in k)]=np.conj(z)
    n=max(4*deg+1,32)
    a=np.zeros((n,)*d,complex)
    for k,z in c.items(): a[tuple(x%n for x in k)]+=z
    v=np.fft.ifftn(a)*n**d
    s=abs(v).max()
    return {k:z*B/s for k,z in c.items()}, s

def mat(P,c):
    idx={tuple(p):i for i,p in enumerate(P)}; A=np.zeros((len(P),len(P)),complex)
    for k,z in c.items():
        for i,p in enumerate(P):
            j=idx.get(tuple(p+np.array(k)))
            if j is not None: A[j,i]=z
    return A

print("== A. Lemma 10: (3.3), (3.4) for compressions to a finite set of frequencies")
def testnf(d,R,M,T,B,center):
    P=np.array([p for p in itertools.product(range(-R,R+1),repeat=d)])+np.array(center)
    lab=comps([tuple(p) for p in P],M,d)
    W,_=coeffs(d,int(M),B); Wm=mat(P,W)
    same=lab[:,None]==lab[None,:]
    D=np.where(same,Wm,0)
    q=(P**2).sum(1).astype(float); q-=q.min()
    S=np.where(~same & (abs(Wm)>0),Wm,0)
    dq=q[:,None]-q[None,:]
    S=np.where(~same & (abs(Wm)>0),Wm/np.where(dq==0,1,dq),0)
    comm=q[:,None]*S-S*q[None,:]
    err_comm=abs(comm-(Wm-D)).max()
    nS=np.linalg.norm(S,2); bS=3**(d/2)*B*M**(-d/2)
    bb,_=coeffs(d,3,1.0)
    # b^2
    b2={}
    for k,z in bb.items():
        for l,w in bb.items():
            m=tuple(x+y for x,y in zip(k,l)); b2[m]=b2.get(m,0)+z*w
    star=sum((1+math.sqrt(sum(x*x for x in k)))*abs(z) for k,z in b2.items())
    B2=mat(P,b2)
    l1,U1=np.linalg.eigh(np.diag(q)+Wm); l2,U2=np.linalg.eigh(np.diag(q)+D)
    ts=np.linspace(0,T,41); worst=0.
    # sup over f of ||(e^{-itH_W}-e^{-itH_D})|| for a few t, and quadratic form
    G=U1.conj().T@U2
    for t in ts[1::8]:
        X=(U1*np.exp(-1j*t*l1))@G@U2.conj().T-(U2*np.exp(-1j*t*l2))@U2.conj().T
        worst=max(worst,np.linalg.norm(X,2))
    b33=(2+2*T*B)*bS
    O=np.where(~same,B2,0)
    Ot=U2.conj().T@O@U2; dl=l2[:,None]-l2[None,:]
    I=np.where(abs(dl)<1e-9,T,(np.exp(1j*T*dl)-1)/np.where(abs(dl)<1e-9,1,1j*dl))
    n34=np.linalg.norm(Ot*I,2); b34=(2+2*T*B+T)*star/M
    print(f" d={d} box {2*R+1}^{d} centre {center} M={M} T={T} B={B}: clusters {len(set(lab))}, largest {np.bincount(lab).max()}, "
          f"[H0,S]-(W-D) {err_comm:.1e}, ||S||/bound {nS/bS:.3f}, (3.3) {worst/b33:.3f}, (3.4) {n34/b34:.3f}")
    assert err_comm<1e-9 and nS<=bS and worst<=b33 and n34<=b34
for d,R,M,T,B,cen in [(1,120,2,1.,2.,(50,)),(1,120,5,3.,1.,(0,)),(1,150,9,1.,4.,(200,)),
                      (2,12,2,1.,2.,(9,4)),(2,13,3,2.,1.,(40,17)),(2,13,4,1.,3.,(120,-77)),(2,13,5,1.,1.,(300,211)),
                      (3,4,2,1.,2.,(30,11,-7)),(3,4,3,1.,1.,(90,41,-37))]:
    testnf(d,R,M,T,B,cen)
print(f" time {time.time()-t0:.0f}s")

print("== B. Lemma 9: clusters of full rank lie near the origin (d=2, box |n_i|<=L; clusters that touch the edge of the box are ignored)")
for M,L in [(2,60),(3,110),(4,170)]:
    pts=[p for p in itertools.product(range(-L,L+1),repeat=2)]
    lab=comps(pts,M,2); P=np.array(pts)
    order=np.argsort(lab,kind="stable"); far=0; big=0; diam=0
    for g in np.split(order,np.flatnonzero(np.diff(lab[order]))+1):
        Q=P[g]
        if abs(Q).max()>L-M: continue
        rk=np.linalg.matrix_rank((Q-Q[0]).astype(float)) if len(Q)>1 else 0
        if rk==2: far=max(far,np.sqrt((Q**2).sum(1)).max()); big=max(big,len(Q))
        diam=max(diam,np.sqrt(((Q-Q[0])**2).sum(1)).max())
    print(f" M={M}: largest |n| in a cluster of rank 2: {far:.1f} (log_M = {math.log(far)/math.log(M) if far>0 else 0:.2f}); largest such cluster {big} points; largest distance inside a cluster {diam:.1f}")
print(f" time {time.time()-t0:.0f}s")

print("== C. Cut-offs (2.7)")
def step(x):
    x=np.clip(x,0,1); a=np.where(x>0,np.exp(-1/np.maximum(x,1e-12)),0); b=np.where(x<1,np.exp(-1/np.maximum(1-x,1e-12)),0); return a/(a+b)
th=lambda l: np.pi/2*step((l-1.25)/2.75)
c0=lambda l: np.cos(th(l)); ch=lambda l: np.cos(th(l))*np.sin(th(4*l))
lam=np.concatenate([np.linspace(-50,50,200001),10**np.linspace(-3,9,200001)])
for K in (0,1,3):
    s=c0(4.0**-K*lam)**2+sum(ch(4.0**-k*lam)**2 for k in range(K+1,40)); print(f" K={K}: max |sum-1| = {abs(s-1).max():.1e}")
l=np.linspace(-5,10,600001); on=abs(ch(l))>1e-12; print(f" support of chi in [{l[on].min():.4f},{l[on].max():.4f}], (5/16 = {5/16})")

print("== D. Exponents (exact)")
for d in range(1,9):
    pd=Fr(2*(d+2),d); assert Fr(1,2)==Fr(1,d+2)+1/pd
    kap=d*(2*d+1)+1; e=0
    for k in range(d): e=(e+1)*(kap+1)
    c=e; ad=(c+1)*(d-1)+2*c+d+3
    for s in (Fr(1,10),Fr(1,2),Fr(9,10)):
        dl=Fr(1,2*ad); eps=dl*s/(2*(d+2))
        assert dl*ad==Fr(1,2) and eps-dl*s/(d+2)==-eps
    r=Fr(d+2,2); assert 1-1/r-1/pd==1/pd           # borderline of Lemma 16 in the proof of Theorem 3
    if d<=4: print(f" d={d}: kappa={kap}, c={c}, a_d={ad}")
print(" Hoelder, delta*a_d=1/2, eps-delta*s/(d+2)=-eps, borderline r=(d+2)/2: all exact")

print("== E. Theorem 5 for rank 1 (d=2): smallest eigenvalue of the observability form, over lattices Z(p,q), cosets and random V in the class")
x=2*np.pi*np.arange(64)/64; X,Y=np.meshgrid(x,x,indexing="ij")
bump=np.exp(-1/np.maximum(1-((X-np.pi)**2+(Y-np.pi)**2)/1.0,1e-9))*(((X-np.pi)**2+(Y-np.pi)**2)<1.0)
bh=np.fft.fft2(bump**2)/64**2
T=1.0; res=[]
for (p,q) in [(1,0),(1,1),(2,1),(3,1),(3,2),(5,2),(7,3)]:
    n2=p*p+q*q; lo=1e9
    R=max(6,int(60/math.sqrt(n2))); j=np.arange(-R,R+1)
    for cls in range(n2):                       # P_L n_0 = (cls/n2)(p,q)
        for trial in range(3):
            vals=np.where(rng.random(4)<.5,-2.,2.)              # step function of p*x+q*y with values +-2
            v=np.repeat(vals,16); vh=np.fft.fft(v)/64
            H=np.diag(n2*(j+cls/n2)**2).astype(complex); G=np.zeros_like(H)
            for a in range(len(j)):
                for b in range(len(j)):
                    m=a-b
                    if abs(m)<32: H[a,b]+=vh[m%64]
                    if abs(m*p)<32 and abs(m*q)<32: G[a,b]=bh[(m*p)%64,(m*q)%64]
            H=(H+H.conj().T)/2; G=(G+G.conj().T)/2
            w,U=np.linalg.eigh(H); Gt=U.conj().T@G@U; dl=w[:,None]-w[None,:]
            I=np.where(abs(dl)<1e-9,T,(np.exp(1j*T*dl)-1)/np.where(abs(dl)<1e-9,1,1j*dl))
            lo=min(lo,np.linalg.eigvalsh((Gt*I+(Gt*I).conj().T)/2)[0])
    res.append(lo); print(f" (p,q)=({p},{q}): {n2} classes of cosets, smallest eigenvalue / (T*mean b^2) = {lo/(T*bh[0,0].real):.4f}")
print(" for long (p,q) the quotient tends to 1, as in Case 1 of the proof (b^2 is close to its mean on these lattices)")
print(f"total {time.time()-t0:.0f}s")
