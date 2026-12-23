# Sanity check (NOT a proof) of the algebra in CONSTRUCTOR-3.md, Sections 5 and 6, on a toy instance.
# n = 2, two blocks beta = (1,1), (1,-1); c = (1,-1), (1,1); random trigonometric polynomials g_{i,j} of degree < R replace the chirps.
import numpy as np
rng=np.random.default_rng(1)
n,B,R=2,2,3
W=2*n*R; w=[W**(B-1-i) for i in range(B)]; S=n*R*W**B; m=[S*3**j for j in range(n)]
L=2; M=4*L
# g[i][j]: coefficients k=-(R-1)..R-1, sup norm <= 1
def rnd():
    c=rng.normal(size=2*R-1)+1j*rng.normal(size=2*R-1); return c/np.abs(c).sum()*1.3
g=[[rnd() for j in range(n)] for i in range(B)]
def supn(c):
    t=np.arange(4096)/4096; return np.abs(sum(ck*np.exp(2j*np.pi*(k-R+1)*t) for k,ck in enumerate(c))).max()
for i in range(B):
    for j in range(n): g[i][j]=g[i][j]/max(1,supn(g[i][j]))
def Phi(j):   # dict freq -> coeff (one variable)
    d={}
    for k1 in range(-R+1,R):
        for k2 in range(-R+1,R):
            f=m[j]+k1*w[0]+k2*w[1]; assert f not in d; d[f]=g[0][j][k1+R-1]*g[1][j][k2+R-1]
    return d
P=[Phi(j) for j in range(n)]
def conj(d): return {-k:np.conj(v) for k,v in d.items()}
def mul(a,b):
    r={}
    for k,v in a.items():
        for l,u in b.items(): r[k+l]=r.get(k+l,0)+v*u
    return r
def A(d): return sum(abs(v) for v in d.values())
# spectrum statements (5)(iii)
import itertools
Phib={}
for b in itertools.product((-1,0,1),repeat=n):
    d={0:1.0+0j}
    for j in range(n):
        if b[j]==1: d=mul(d,P[j])
        if b[j]==-1: d=mul(d,conj(P[j]))
    Phib[b]=d
    if any(b): assert abs(d.get(0,0))<1e-14, b
for j in range(n): assert abs(mul(P[j],P[j]).get(0,0))<1e-14
print("Lemma 5(iii) ok")
# grid
maxf=M*(sum(m)+2*n*R*W**B)+10*L
q=maxf+5*L
deg=2*q+2*M*max(m)
size=1
while size<2*deg+100: size*=2
print("q",q,"deg",deg,"fft size",size)
def ev(d,scale=1,shift=0):
    c=np.zeros(size,complex)
    for k,v in d.items(): c[(scale*k+shift)%size]+=v
    return np.fft.ifft(c)*size
t=np.arange(size)/size
D=ev({k:1.0 for k in range(-L,L+1)}).real
X=np.abs(D).mean(); H=D/X
F=lambda mm:{k:1-abs(k)/mm for k in range(-mm+1,mm)}
V={k:2*F(2*L).get(k,0)-F(L).get(k,0) for k in range(-2*L+1,2*L)}
sg=np.fft.fft(np.sign(D))/size
chi=ev({k:V[k]*sg[k%size]/3 for k in V})
print("X_L",X,"max|chi|",np.abs(chi).max(),"int chi H",(chi*H).mean())
PM=[ev(P[j],M) for j in range(n)]
E=np.exp(2j*np.pi*q*t)
Lam=lambda f:np.array([(f*np.conj(E)*H*PM[j].real).mean() for j in range(n)])
fj=[E*chi*PM[j] for j in range(n)]
G=np.array([Lam(f) for f in fj]).T
print("Lambda_i(f_j) =\n",np.round(G,12)); print("expected diagonal",[sum(abs(v)**2 for v in P[j].values())/6 for j in range(n)])
# random f in the span of analytic polynomials with energy near the relevant frequencies; check (6.5) term by term
def testf(kind):
    c=np.zeros(size,complex)
    if kind==0:
        idx=rng.integers(0,deg,4000); c[idx]=rng.normal(size=4000)+1j*rng.normal(size=4000)
    else:
        for b in Phib:
            for k in Phib[b]:
                for l in range(-2*L,2*L+1): c[(q+M*k+l)%size]+=rng.normal()+1j*rng.normal()
    return c
for kind in (0,1):
    c=testf(kind); f=np.fft.ifft(c)*size
    cs=np.cumsum(c)                       # S_k f(1)
    onept=np.abs(cs[:deg+M*4*max(m)] if deg+M*4*max(m)<size else cs).max()
    lam=Lam(f)
    for th in itertools.product((1,-1),repeat=n):
        Pth=np.ones(size)
        for j in range(n): Pth=Pth*(1+th[j]*PM[j].real)
        assert Pth.min()>-1e-12
        lhs=sum(th[j]*lam[j] for j in range(n))
        first=(f*np.conj(E)*H*Pth).mean()
        rest=0; bound=0
        for b,d in Phib.items():
            if sum(map(abs,b))==1: continue
            sgn=np.prod([th[j] for j in range(n) if b[j]]) if any(b) else 1
            I=sum(v*(cs[q-k*M+L]-cs[q-k*M-L-1]) for k,v in ((-kk,vv) for kk,vv in d.items()))/X if False else (f*np.conj(E)*H*ev(d,M)).mean()
            I2=sum(v*(cs[q-k*M+L]-cs[q-k*M-L-1]) for k,v in d.items())/X
            assert abs(I-I2)<1e-6*(1+abs(I)),(b,I,I2)
            rest+=sgn*2.0**(-sum(map(abs,b)))*I; bound+=2.0**(-sum(map(abs,b)))*2*A(d)/X*onept
        assert abs(lhs-(first-rest))<1e-6*(1+abs(lhs))
        assert abs(rest)<=bound
    print("kind",kind,"identity (6.5), (6.6) ok; |Lambda|",np.abs(lam))
# partial sums of f_j: formula of Step 1
for j in range(n):
    c=np.fft.fft(fj[j])/size; nz=np.nonzero(np.abs(c)>1e-12)[0]; assert nz.max()<size//2
    chc=np.fft.fft(chi)/size
    for K0 in rng.choice(nz,12):
        cc=c.copy(); cc[K0+1:]=0; ps=np.fft.ifft(cc)*size
        kap=int(round((K0-q)/M))
        low=ev({k:v for k,v in P[j].items() if k<kap},M)
        pc=ev({k:chc[k%size] for k in range(-2*L+1,2*L) if k<=K0-q-M*kap})
        form=E*(chi*low+P[j].get(kap,0)*np.exp(2j*np.pi*((kap*M)*t))*pc)
        assert np.abs(ps-form).max()<1e-8
print("Step 1 formula ok")
