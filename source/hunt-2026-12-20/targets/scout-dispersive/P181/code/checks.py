# Sanity checks for P181/CONSTRUCTOR.md (one core, < 1 min)
import numpy as np
from numpy import pi, sin, cos, exp, log
rng=np.random.default_rng(1)
# 1. constant of Step (4e): 4 sup F'^2 + sup F^2/(4 sin^2(phi/2)), F = al (min(phi,2pi-phi)-eta)_+, int F^2 = pi
for eta in [0,0.01,0.05,0.1]:
    al2=pi/(2*(pi-eta)**3/3)
    ph=np.linspace(max(eta,1e-6),pi,200001)
    q=4*al2+np.max(al2*(ph-eta)**2/(4*sin(ph/2)**2))
    print("eta",eta,"constant",q)
print("6/pi^2+3/8 =",6/pi**2+3/8)
# 2. density rho: total mass 1, formulas for I_1, I_2 (Step 3.1), th = 0.05
eta=0.1; th=0.05
al=np.sqrt(pi/(2*(pi-eta)**3/3))
F=lambda p: al*np.maximum(np.minimum(p,2*pi-p)-eta,0)
sig=lambda s: np.maximum(0,1-np.abs((s-(1-1.5*th))/(0.5*th)))/(0.5*th)   # tent on (1-2th,1-th), mass 1
def rho(a):
    w=a-1; ang=np.angle(-w)            # a-1 = s(e^{i phi}-1) = s*2 sin(phi/2)*i e^{i phi/2}
    ph=2*np.angle(w/1j); ph=np.mod(ph,2*pi)
    s=np.abs(w)/np.maximum(2*sin(ph/2),1e-300)
    ok=(s<1)&(s>0)
    return np.where(ok,sig(s)*F(ph)**2/(pi*np.maximum(s*(1-cos(ph)),1e-300)),0)
n=3000; g=(np.arange(n)+.5)/n*2-1; X,Y=np.meshgrid(g,g); A=X+1j*Y
R=rho(A); print("mass of rho",R.sum()*(2/n)**2,"support |a|<1:",np.abs(A[R>0]).max())
for ph in [0.5,1.5,3.0,4.5]:
    z=exp(1j*ph); s=(np.arange(400000)+.5)/400000
    r=rho(1+s*(z-1))
    I1=np.mean(r)*abs(z-1)**2; I2=np.mean(r*s**2)
    print("phi",ph,"I1",I1,"(2/pi)F^2",2/pi*F(ph)**2,"I2",I2,"F^2/(pi(1-cos))",F(ph)**2/(pi*(1-cos(ph))))
# 3. Lemma 3.2: average of |grad theta_a(W)|^2 over a, |W-a|>kap, against pi rho(W)|grad W|^2 log(1/kap)
W=1+(1-1.5*th)*(exp(1j*2.5)-1)   # inside the support
DW=np.array([0.3+0.7j,-0.2+0.5j]); g2=np.sum(abs(DW)**2)
for kap in [1e-1,1e-2,1e-3,1e-4]:
    r=np.exp(np.linspace(log(kap),log(2),4001)); b=np.linspace(0,2*pi,721)[:-1]
    RR,BB=np.meshgrid(r,b,indexing='ij'); a=W-RR*exp(1j*BB)
    e=exp(1j*BB); val=sum((np.real(np.conj(1j*e)*d))**2 for d in DW)
    integ=rho(a)*val      # |grad theta|^2 r^2 ; da = r dr db -> dr/r db
    tot=np.trapezoid(integ.mean(axis=1)*2*pi,np.log(r))
    print("kap",kap,"average/(pi rho |DW|^2)",tot/(pi*rho(np.array([W]))[0]*g2),"log(1/kap)",log(1/kap))
# 4. Pi_a: identity on S^1, modulus one
a=0.6*exp(0.7j); z=exp(1j*np.linspace(0,2*pi,9)); P=(z-a)*(1-np.conj(a)*z); print("Pi_a=id on S^1:",np.max(abs(P/abs(P)-z)))
