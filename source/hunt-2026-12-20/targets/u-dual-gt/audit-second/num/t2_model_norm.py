# Independent consistency test in the finite model Z_X(G) (Section 2), NOT using the Riesz product decomposition:
# the norm of G_theta = sum theta_j Re Phi_j as a functional on Z_X(G) = {|f|<=1, X|f^|<=1} is computed by convex optimization
# (Douglas-Rachford with exact projections; the dual iterate gives a certified upper bound ||g1||_1 + X^{-1}||g2||_A, g1+g2=G).
# G = (Z/3)^b, Phi_j(y) = prod_i e(v^(i)_j y_i^2/3), v^(i) random in {-1,1}^n, X = 3^{b/2}. If the paper is right, the norm stays bounded for all n
# although the L^1 norm (= norm on C(G)) grows like sqrt(n).
import numpy as np, itertools, time, sys
rng=np.random.default_rng(5)
def setup(n,b,tries=40):
    B=np.array([c for c in itertools.product((-1,0,1),repeat=n)],dtype=np.int8) if n<=10 else None
    best=None
    for _ in range(tries):
        v=rng.choice([-1,1],size=(b,n)); v[:,0]=1
        Z=((B@v.T.astype(np.int16))%3==0).sum(1) ; w=abs(B).sum(1)
        ub=(2.0**-w*3.0**(-Z/2))[w>=2].sum()
        if best is None or ub<best[0]: best=(ub,v)
    return best
def phis(v):
    b,n=v.shape; y2=np.array([0,1,1]); shape=(3,)*b
    out=[]
    for j in range(n):
        ph=np.zeros(shape,dtype=np.int16)
        for i in range(b): ph=ph+(v[i,j]*y2).reshape([3 if k==i else 1 for k in range(b)])
        out.append(np.exp(2j*np.pi*(ph%3)/3))
    return out
def norm(G,X,b,it=400):
    m=G.size; F=lambda f: np.fft.fftn(f)/m; Fi=lambda c: np.fft.ifftn(c)*m
    # maximize Re mean(f conj G) s.t. |f|<=1, |f^|<=1/X.  DR on indicator functions + linear term
    P1=lambda f: f/np.maximum(1,abs(f))
    P2=lambda f: Fi((lambda c: c/np.maximum(1,X*abs(c)))(F(f)))
    z=np.zeros_like(G); g=1.0; lo=0; up=np.inf
    for k in range(it):
        x=P1(z+g*G); y=P2(2*x-z); z=z+y-x
        if k%20==19 or k==it-1:
            # feasible point: scale y into the ball
            s=max(abs(y).max(),1.0); lo=max(lo,(y*np.conj(G)).mean().real/s)
            # dual certificate: g2 = (2x-z_old - y)/g is normal to the second set
            u=(z+g*G-P1(z+g*G))/g; g1=u; g2=G-g1; up=min(up,abs(g1).mean()+abs(F(g2)).sum()/X)
    return lo,up
t0=time.time()
print(" n  b |G|       X      | L1 norm of G_theta | Riesz-product bound 1+X^-1+sum | exact norm in Z_X* : lower, upper")
for n,bs in ((2,(2,4,8)),(4,(6,8,10,12)),(6,(8,10,12)),(8,(8,10,12)),(10,(10,12))):
    for b in bs:
        ub,v=setup(n,b,40 if n<=8 else 10); Ph=phis(v); X=3**(b/2)
        r=[]
        for rep in range(1 if n>=8 else 2):
            th=rng.choice([-1,1],size=n); G=sum(t*p.real for t,p in zip(th,Ph)).astype(complex)
            lo,up=norm(G,X,b,200 if b>=12 else 400); r.append((abs(G).mean(),lo,up))
        r=np.array(r); print(f"{n:2d} {b:2d} {3**b:8d} {X:8.1f} | {r[:,0].max():.3f} | {1+1/X+ub:.3f} | {r[:,1].max():.4f}, {r[:,2].max():.4f}   ({time.time()-t0:.0f}s)",flush=True)
