# Floating point test of (2.3)-(2.11), (3.3) and Lemma 5 of the paper: exact product over a cell against the product of the three model matrices.
import numpy as np, math
from fractions import Fraction
rng=np.random.default_rng(7)
def prod(M):                      # M[0] acts first
    while len(M)>1:
        if len(M)%2: M=np.concatenate([M,np.eye(2,dtype=complex)[None]])
        M=M[1::2]@M[0::2]
    return M[0]
s3=np.diag([1.0,-1.0])
def ode(B,T,N=40000):             # solution operator of u'=B(t)u from -T to T, midpoint exponentials of 4th order (Magnus)
    h=2*T/N; t=-T+h*(np.arange(N)+.5); c=math.sqrt(3)/6
    B1=B(t-c*h); B2=B(t+c*h); Om=h/2*(B1+B2)+math.sqrt(3)/12*h*h*(B2@B1-B1@B2)
    d=np.sqrt((-(Om[:,0,0]*Om[:,1,1]-Om[:,0,1]*Om[:,1,0])).astype(complex))
    ch=np.cosh(d); sh=np.where(abs(d)<1e-12,1,np.sinh(d)/np.where(abs(d)<1e-12,1,d))
    return prod(ch[:,None,None]*np.eye(2)+sh[:,None,None]*Om)
def run(p,q,k,rho,s,tau,eps,T,K,seed):
    r=np.random.default_rng(seed)
    a64=int((Fraction(p,q)+Fraction(eps))*2**64); X0=int(r.integers(0,2**63))*2+1; Y0=int(r.integers(0,2**63))*2+1
    e=float(Fraction(a64,2**64)-Fraction(p,q)); x=X0/2**64; y=Y0/2**64
    kap=math.pi*(k+rho)/q; A=2*s*math.sin(kap); lam=A*math.sqrt(q*e); ell=1/(q*e); vth=kap/math.pi
    xi=q*x+(q-1)*p/2; cK=.5-(xi+K)/(q*e)
    n=np.arange(math.floor(cK-ell/2)+1,math.floor(cK+ell/2)+1,dtype=np.int64)
    nn=[int(n[0])]; 
    N=n.astype(np.uint64); 
    half=np.where(n%2==0,(n//2)*(n-1),n*((n-1)//2)).astype(np.uint64)
    th=(np.uint64(Y0)+N*np.uint64(X0)+half*np.uint64(a64)).astype(np.float64)/2**64
    v=lam*np.cos(2*math.pi*th+1j*tau)/(2*math.sin(kap))
    # e(vth n): reduce with care
    ph=np.exp(2j*math.pi*np.mod(vth*(n-n[0]),1.0))*np.exp(2j*math.pi*((vth*int(n[0]))%1.0))
    W=np.empty((len(n),2,2),complex); W[:,0,0]=1+1j*v; W[:,0,1]=1j*v/ph; W[:,1,0]=-1j*v*ph; W[:,1,1]=1-1j*v
    Tex=prod(W)
    # Gauss sums
    j=np.arange(q)
    def beta(m): return sum(np.exp(2j*math.pi*((Fraction(p*u*(u-q),2*q)-Fraction(u*m,q))%1)) for u in range(q))/q
    b=lambda m: np.angle(beta(m)*math.sqrt(q))
    # exact phase of y - eps/2 c_K^2
    G=2*math.pi*(float((Fraction(Y0,2**64)-Fraction(e)/2*Fraction(cK)**2)%1))+b(K); z=G+1j*tau
    zp=z+b(K-k)-b(K)+2*math.pi*float(Fraction(rho)/q*Fraction(cK)%1)-math.pi*float((Fraction(rho)**2*Fraction(ell)/q)%2)
    zm=z+b(K+k)-b(K)-2*math.pi*float(Fraction(rho)/q*Fraction(cK)%1)-math.pi*float((Fraction(rho)**2*Fraction(ell)/q)%2)
    def Bp(t): M=np.zeros((len(t),2,2),complex); M[:,0,1]=.5j*s*np.exp(-1j*zp-1j*math.pi*t*t); M[:,1,0]=-.5j*s*np.exp(1j*zp+1j*math.pi*t*t); return M
    def Bm(t): M=np.zeros((len(t),2,2),complex); M[:,0,1]=.5j*s*np.exp(1j*zm+1j*math.pi*t*t); M[:,1,0]=-.5j*s*np.exp(-1j*zm-1j*math.pi*t*t); return M
    def B0(t): M=np.zeros((len(t),2,2),complex); f=.5j*s*(np.exp(1j*z+1j*math.pi*t*t)+np.exp(-1j*z-1j*math.pi*t*t)); M[:,0,0]=f; M[:,1,1]=-f; return M
    Up,U0,Um=ode(Bp,T),ode(B0,T),ode(Bm,T)
    u=(n-.5-cK)/ell; d=s*s/(8*ell)*(1/np.tan(math.pi*(rho-u))+1/np.tan(math.pi*(rho+u)))
    np_,n0,nm=cK-rho*ell,cK,cK+rho*ell; w=T/math.sqrt(e)
    reg=[n<np_-w,(n>np_+w)&(n<n0-w),(n>n0+w)&(n<nm-w),n>nm+w]; chi=[-d[g].sum() for g in reg]
    D=lambda c: np.diag([np.exp(1j*c),np.exp(-1j*c)])
    TK=D(chi[3])@Um@D(chi[2])@U0@D(chi[1])@Up@D(chi[0])
    aT=abs(Up[0,0]); 
    sp=(zp+zm-2*z).real%(2*math.pi)
    return np.linalg.norm(Tex-TK,2),np.linalg.norm(TK,2),aT/math.exp(s*s/8),sp,chi
for (p,q,k,rho) in [(0,1,0,.3),(1,2,1,.2),(2,5,1,.2),(3,7,2,.35)]:
    for eps,T in [(1e-6,8.),(1e-7,8.),(1e-7,16.),(1e-7,32.)]:
        out=[run(p,q,k,rho,1.6,.3,eps,T,K,100+K) for K in (0,1,3)]
        print('%d/%d k=%d rho=%.2f eps=%g T=%g'%(p,q,k,rho,eps,T),' err:',' '.join('%.4f'%o[0] for o in out),' norm:',' '.join('%.2f'%o[1] for o in out),' |a_T|/e^{s^2/8}: %.4f'%out[0][2],' z+ + z- - 2z:',' '.join('%.5f'%o[3] for o in out))
