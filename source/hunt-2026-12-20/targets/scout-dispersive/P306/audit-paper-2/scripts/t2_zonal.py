"""Referee test 2: (2.2), (2.3), the constant A_d, kappa_n > 0, and the bound (E) kernel.
p_l by the three-term recurrence of C_l^(alpha), alpha=(d-1)/2, normalised p_l(1)=1:
   p_{n+1} = ((2n+2a) x p_n - n p_{n-1})/(n+2a).      (from (n+1)C_{n+1} = 2(n+a)x C_n - (n+2a-1) C_{n-1})"""
import numpy as np
from math import lgamma, pi, exp, log
from scipy import integrate
def p(l,d,x):
    a=(d-1)/2; p0=np.ones_like(x); p1=x.copy()
    if l==0: return p0
    for n in range(1,l): p0,p1=p1,((2*n+2*a)*x*p1-n*p0)/(n+2*a)
    return p1
def Ml(l,d): return exp(log(2*l+d-1)+lgamma(l+d-1)-lgamma(l+1)-lgamma(d))
for d in (2,3,4,5,6):
    cd=1/integrate.quad(lambda t:np.sin(t)**(d-1),0,pi)[0]
    assert abs(cd-2**(1-d)*exp(lgamma(d)-2*lgamma(d/2)))<1e-10
    A=(2/(cd*pi))**.5; out=[]
    for l in (50,500,5000):
        th=np.linspace(1/l,pi-1/l,40001); lam=l+(d-1)/2
        lhs=Ml(l,d)**.5*p(l,d,np.cos(th)); rhs=A*np.sin(th)**(-(d-1)/2)*np.cos(lam*th-(d-1)*pi/4)
        err=np.abs(lhs-rhs)*np.sin(th)**((d-1)/2)/A*l*np.sin(th)
        dec=np.abs(p(l,d,np.cos(th)))*(l*np.sin(th))**((d-1)/2)
        out.append((round(err.max(),3),round(dec.max(),3)))
    print(f"d={d}: A_d={A:.5f}  (sup of l sin(th)*|error in (2.2)|, sup of (l sin)^((d-1)/2)|p_l|) for l=50,500,5000: {out}")
for d in (2,3,4,5):
    k=[integrate.quad(lambda t:p(n,d,np.array([np.cos(t)]))[0],0,pi,limit=400)[0] for n in range(0,13)]
    a=(d-1)/2
    ex=[pi*exp(2*(lgamma(n/2+a)-lgamma(a)-lgamma(n/2+1))-(lgamma(n+2*a)-lgamma(2*a)-lgamma(n+1))) if n%2==0 else 0 for n in range(13)]
    print(f"d={d}: integral of p_n(cos t) over [0,pi], n=0..12:",[round(v,5) for v in k]," max deviation from pi*a_(n/2)^2/C_n(1):",max(abs(u-v) for u,v in zip(k,ex)))
