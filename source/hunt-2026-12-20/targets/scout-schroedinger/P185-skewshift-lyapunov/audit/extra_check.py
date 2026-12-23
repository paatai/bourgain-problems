# AI-generated (Cursor agent, audit of P185).  Independent of the constructor's scripts.
# 1. The matrix zL*-M of arXiv:1206.1362, formula (2.4), built directly for random Verblunsky coefficients: is it real for z=-1?
# 2. Exponent of the complex recursion (z L*-M) psi = 0, z=-1, and of its real part (= the Schroedinger operator of the preprint, E=0).
# 3. Constants: where do rigorous upper bounds for L_g(0) fall below 1/2 log(1+g^2) and 1/4 log(1+g^2)?
# 4. Benchmark against Kielstra-Lemm: golden mean, f=2cos, lambda=1/2, E=0: 0.08071 at n=30000.
import numpy as np, mpmath as mp, math, time
from numba import njit
from scipy.integrate import dblquad, quad
from scipy.optimize import brentq
from own_bounds import splitmix, frac64
TP=2*math.pi/2.0**64

def part1():
    rng=np.random.default_rng(1); N=10; lam=0.6; rho=math.sqrt(1-lam*lam); al=lam*np.exp(2j*np.pi*rng.random(N+1))
    L=np.zeros((N+2,N+2),complex); M=L.copy(); I=range(1,N)                # Theta_j acts on (j,j+1); L: j even, M: j odd
    for j in range(0,N+1):
        T=np.array([[np.conj(al[j]),rho],[rho,-al[j]]]); (L if j%2==0 else M)[j:j+2,j:j+2]=T
    z=-1; A=z*L.conj().T-M
    f=max(abs(A[j,j]-((z*al[j]+al[j-1]) if j%2==0 else (-z*np.conj(al[j-1])-np.conj(al[j])))) for j in I)
    print("1. formula (2.4) on the diagonal: max error %.1e;  off-diagonal entries + rho: %.1e;  max |Im A_jj| = %.3f (z=-1, |alpha|=%.1f): A is not real"%(f,max(abs(A[j,j+1]+rho) for j in I),max(abs(A[j,j].imag) for j in I),lam))

@njit
def rec(om,g,n,seed,real):
    s=np.uint64(seed); s,X=splitmix(s); s,Y=splitmix(s); lam=g/math.sqrt(1+g*g); rho=1/math.sqrt(1+g*g)
    p0=complex(0.6,0.3); p1=complex(-0.2,0.7); acc=0.0; e0=lam*complex(math.cos(TP*float(X)),math.sin(TP*float(X)))
    for j in range(1,n+1):
        X=X+Y; Y=Y+om; e1=lam*complex(math.cos(TP*float(X)),math.sin(TP*float(X))); d=e0-e1; e0=e1
        if real: d=complex(d.real,0.0)
        elif j%2==1: d=complex(d.real,-d.imag)
        p0,p1=p1,(d/rho)*p1-p0
        if j%64==0: q=math.sqrt(abs(p0)**2+abs(p1)**2); acc+=math.log(q); p0/=q; p1/=q
    return (acc+0.5*math.log(abs(p0)**2+abs(p1)**2))/n

def part2():
    phi=(mp.sqrt(5)-1)/2; n=200000; K=40
    print("2. r=2, E=0, z=-1: growth rate of solutions, n=%d, %d starting points, mean+-s.e. (double precision; estimates)"%(n,K))
    for g in (0.3,0.5,1.0,2.0):
        for name,om in (("golden",phi),("1/(50+golden)",1/(50+phi)),("1/(1000+golden)",1/(1000+phi))):
            r=[]
            for real in (False,True):
                v=np.array([rec(frac64(om),g,n,100+k,real) for k in range(K)]); r.append((v.mean(),v.std(ddof=1)/math.sqrt(K)))
            print("   g=%.1f %-16s complex matrix: %.5f+-%.5f   real part: %.5f+-%.5f  | 1/2 log(1+g^2)=%.5f  1/4 log(1+g^2)=%.5f"%(g,name,*r[0],*r[1],.5*math.log(1+g*g),.25*math.log(1+g*g)),flush=True)

def part3():
    h=lambda g:.5*math.log(1+g*g)
    J=lambda g:0.0 if g<=1 else 2*quad(lambda y:math.log(g*math.sin(math.pi*y)),math.asin(1/g)/math.pi,.5)[0]
    I=lambda g:4*dblquad(lambda s,t:math.asinh(g*math.sin(math.pi*s)*math.sin(math.pi*t)),0,.5,0,.5,epsabs=1e-10)[0]
    a=4/math.pi**2
    print("3. a=4/pi^2.  arcsinh(a g) = 1/2 log(1+g^2) at g=%.4f (closed form 2a/sqrt(1-4a^2) = %.4f)"%(brentq(lambda g:math.asinh(a*g)-h(g),.5,3),2*a/math.sqrt(1-4*a*a)))
    print("   I(g)=E log||A|| = double integral of arcsinh(g|sin sin|):  I = 1/2 log(1+g^2) at g=%.4f"%brentq(lambda g:I(g)-h(g),.3,3))
    print("   J(g)=int log^+(g sin pi y) dy (omega -> 0, r=2):  J = 1/4 log(1+g^2) at g*=%.4f"%brentq(lambda g:J(g)-h(g)/2,1.2,4))
    print("   g    I(g)     arcsinh(4g/pi^2)  J(g)     log((1+sqrt(1+g^2))/2)  log(g/2)   1/4log(1+g^2)  1/2log(1+g^2)")
    for g in (0.3,0.5,1,1.4,2,3,4,4.2,8): print("   %-4.1f %.5f  %.5f           %.5f  %.5f                 %8.5f   %.5f        %.5f"%(g,I(g),math.asinh(a*g),J(g),math.log((1+math.sqrt(1+g*g))/2),math.log(g/2),h(g)/2,h(g)))
    print("   log(g/2) >= 1/4 log(1+g^2) iff g >= sqrt(8+sqrt(80)) = %.4f"%math.sqrt(8+math.sqrt(80)))

@njit
def cosmodel(om,lam,n,K,seed):
    s=np.uint64(seed); m1=0.0; m2=0.0
    for k in range(K):
        s,X=splitmix(s); s,Y=splitmix(s); a=1.0;b=0.0;c=0.0;d=1.0;acc=0.0
        for j in range(n):
            t=-2*lam*math.cos(TP*float(X)); X=X+Y; Y=Y+om; a,b,c,d=t*a-c,t*b-d,a,b
            if j%64==63: q=math.sqrt(a*a+b*b+c*c+d*d); acc+=math.log(q); a/=q;b/=q;c/=q;d/=q
        v=(acc+0.5*math.log(a*a+b*b+c*c+d*d))/n; m1+=v; m2+=v*v
    m1/=K; return m1,math.sqrt((m2/K-m1*m1)/K)
def part4():
    phi=(mp.sqrt(5)-1)/2; print("4. benchmark f=2cos(2 pi x), lambda=1/2, golden mean, n=30000, 400 starting points: %.5f+-%.5f (Kielstra-Lemm: 0.08071)"%cosmodel(frac64(phi),.5,30000,400,5))
if __name__=="__main__": part1(); part2(); part3(); part4()
