"""Place 10, part 3: the contraction constant in the Kunz-Souillard method is uniform over all laws with density <= D0 on [-V,V].
T_j = K_j U, K_j = convolution with r_j, (Uf)(x) = |x|^{-1} f(1/x) (unitary on L^2(R)). P = projection on |k| <= kappa.
In Fourier variables P U P has the kernel M(kl): (2/pi)K_0(2 sqrt(kl)) for kl > 0, -Y_0(2 sqrt|kl|) for kl < 0. It contains no law.
If theta = ||P U P|| <= 1/4 and s = sup_j sup_{|k|>=kappa}|rhat_j(k)| < 1, then ||K_j U K_{j-1}||^2 <= 1-(1-s^2)/4:
 f = f1+f2 (Pf = f1), h = K_{j-1}f, g = Uh: ||h||^2 <= 1-(1-s^2)|f2|^2, |Pg| <= theta|f1|+|f2|, ||K_j g||^2 <= s^2|g|^2+(1-s^2)|Pg|^2;
 |f2|^2 >= 1/4: first bound; |f2|^2 < 1/4: |Pg| <= 1/4+1/2 = 3/4, so 1-(7/16)(1-s^2).
(1) kernel against direct quadrature, (2) ||PUP|| (discretized) and its Hilbert-Schmidt norm, (3) kappa with norm <= 1/4,
(4) s for eps = 0.5, 1, 2 with D0 = 0.5..2, V = 1 and the resulting (very pessimistic) rate mu per site,
(5) direct discretization of T_E for the uniform law: spectral radius against the Monte Carlo rate of g2_slopes."""
import numpy as np
from scipy.special import k0,y0
from scipy.integrate import quad
def M(k,l):
    p=k*l; a=2*np.sqrt(np.abs(p)); return np.where(p>0,(2/np.pi)*k0(a),-y0(a))
# (1) quadrature of (1/pi) int_0^oo cos(kx-l/x)dx/x with x = sqrt|l/k| e^t, smooth damping
def Mq(k,l):
    c=np.sqrt(abs(k*l)); sg=np.sign(k*l); t=np.linspace(-9,9,4000001); w=np.exp(-(np.abs(t)/6.0)**14)
    arg=c*(np.exp(t)-sg*np.exp(-t)); return np.sum(np.cos(arg)*w)*(t[1]-t[0])/np.pi
print("(1) kernel:",["%.5f/%.5f"%(M(k,l),Mq(k,l)) for k,l in ((.3,.4),(1,.7),(.3,-.4),(1,-.7))])
def norm(kap,n=1200):
    # Gauss-Legendre in u=log|k| handles the logarithmic singularity
    x,w=np.polynomial.legendre.leggauss(n); a,b=np.log(1e-12),np.log(kap); u=(b-a)/2*x+(a+b)/2; w=w*(b-a)/2; k=np.exp(u); W=np.sqrt(w*k)
    A=(M(k[:,None],k[None,:])*W[:,None])*W[None,:]; B=(M(k[:,None],-k[None,:])*W[:,None])*W[None,:]
    N=np.block([[A,B],[B,A]]); return np.linalg.norm(N,2),np.linalg.norm(N)
print("(2) kappa, ||PUP||, HS norm:")
for kap in (1.0,0.5,0.2,0.1,0.05,0.02): print("   %5.2f  %.4f  %.4f"%((kap,)+norm(kap)))
lo,hi=0.001,1.0
for _ in range(40):
    mid=np.sqrt(lo*hi)
    if norm(mid,400)[0]<=0.25: lo=mid
    else: hi=mid
kap=lo; print("(3) kappa = %.4f gives ||PUP|| = %.4f"%(kap,norm(kap)[0]))
def sup_rhat(k,D0,V,nphi=200,nx=8001):
    x=np.linspace(-V,V,nx); dx=x[1]-x[0]; m=int(round((1/D0)/dx)); best=0
    for phi in np.linspace(0,2*np.pi,nphi,endpoint=False): best=max(best,np.sort(np.cos(k*x-phi))[::-1][:m].sum()*dx*D0)
    return best
print("(4) rate from the bound; V/eps has density <= eps*D0 on [-V/eps,V/eps]")
for eps in (0.5,1.0,2.0):
    for D0 in (0.55,1.0,2.0):
        ks=np.concatenate([np.geomspace(kap,40,60)]); s=max(sup_rhat(k,eps*D0,1/eps) for k in ks)
        N2=1-(1-s*s)/4; print("   eps=%.1f D0=%.2f: 1-s = %.2e, mu >= %.2e per site"%(eps,D0,1-s,-0.25*np.log(N2)))
# (5) T_E on a log grid, uniform law on [-1,1], eps=1: (T_E f)(x) = int r(E-x-1/y)|y|^{-1}f(y)dy
def specrad(E,n=1500,big=1e4):
    u=np.linspace(-np.log(big),np.log(big),n); du=u[1]-u[0]; x=np.concatenate([-np.exp(u)[::-1],np.exp(u)]); W=np.sqrt(np.abs(x)*du)
    # average r over the cell in y to reduce the discretization error
    A=np.zeros((2*n,2*n))
    for sh in np.linspace(-.5,.5,9)[:-1]+1/16:
        y=x*np.exp(sh*du); A+=(np.abs(E-x[:,None]-1/y[None,:])<=1)*0.5/np.abs(y[None,:])/8
    A=W[:,None]*A*W[None,:]
    v=np.ones(2*n)/np.sqrt(2*n); r=0
    for _ in range(400): w=A@v; r=np.linalg.norm(w); v=w/r
    return r
rr=[(E,specrad(E)) for E in (0,0.5,1.0,1.5,2.0,2.5)]
print("(5) eps = 1, uniform law: -log(spectral radius of T_E):"," ".join("E=%.1f: %.4f"%(E,-np.log(r)) for E,r in rr))
