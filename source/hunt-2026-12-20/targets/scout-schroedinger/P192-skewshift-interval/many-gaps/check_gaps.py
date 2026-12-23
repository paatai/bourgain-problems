"""floating point sanity check: eigenvalues of h_{mu,phi} near 0 via angle of decaying solution, common gaps, mu=2 and mu=4"""
import numpy as np
from scipy.special import loggamma
def even_odd(mu,k,P,S):
    n=len(P); u=np.vstack([np.ones(n),np.zeros(n)]); du=np.vstack([np.zeros(n),np.ones(n)]); s=0.0
    f=lambda s,u: (mu*np.cos(s*s+P)+k*k)*u
    while s<S-1e-12:
        h=min(0.02/(1+0.3*s),S-s)
        k1u=du; k1v=f(s,u); k2u=du+h/2*k1v; k2v=f(s+h/2,u+h/2*k1u)
        k3u=du+h/2*k2v; k3v=f(s+h/2,u+h/2*k2u); k4u=du+h*k3v; k4v=f(s+h,u+h*k3u)
        u=u+h/6*(k1u+2*k2u+2*k3u+k4u); du=du+h/6*(k1v+2*k2v+2*k3v+k4v); s+=h
    return u,du
def angle(mu,S,P,u,du):
    nu=np.sqrt(mu*mu/8-0.25); th=S*S+P
    w=mu*np.sin(th)/(2*S)-mu*np.cos(th)/(4*S**3)+mu**2*np.sin(2*th)/(32*S**3); Phi=-mu*np.cos(th)/(4*S*S)
    X1=nu*np.exp(-Phi)*u; X2=S*np.exp(Phi)*(du-w*u)-np.exp(-Phi)*u/2
    return np.arctan2(X1,X2)
def dec_angle(mu,k,P,S):
    # integrate decaying solution backward in s from s1 with k s1 ~ 18 using averaged system for s>40, exact ODE for s in [S,40]
    nu=np.sqrt(mu*mu/8-0.25)
    # averaged: t=log s, psi' = nu - k^2 s^2/nu sin^2 psi ; start at large ks with decaying: x2/x1 = -(ks)  => tan psi = -nu/(ks)
    t1=np.log(18/k); t0=np.log(40.0)
    psi=np.pi-np.arctan(nu/18.0); t=t1; f=lambda t,p: nu-np.exp(2*t)*k*k/nu*np.sin(p)**2
    h=1e-3
    n=int(np.ceil((t1-t0)/h)); h=(t1-t0)/n
    for i in range(n):
        a=f(t,psi); b=f(t-h/2,psi-h/2*a); c=f(t-h/2,psi-h/2*b); d=f(t-h,psi-h*c); psi-=h/6*(a+2*b+2*c+d); t-=h
    S1=40.0; th=S1*S1+P
    X1=np.sin(psi); X2=np.cos(psi); w=mu*np.sin(th)/(2*S1)-mu*np.cos(th)/(4*S1**3)+mu**2*np.sin(2*th)/(32*S1**3); Phi=-mu*np.cos(th)/(4*S1*S1)
    y=X1*np.exp(Phi)/nu; dy=np.exp(-Phi)*(X2+np.exp(-Phi)*y/2)/S1+w*y
    s=S1; g=lambda s,u: (mu*np.cos(s*s+P)+k*k)*u
    while s>S+1e-12:
        h=-min(0.02/(1+0.3*s),s-S)
        k1u=dy; k1v=g(s,y); k2u=dy+h/2*k1v; k2v=g(s+h/2,y+h/2*k1u)
        k3u=dy+h/2*k2v; k3v=g(s+h/2,y+h/2*k2u); k4u=dy+h*k3v; k4v=g(s+h,y+h*k3u)
        y=y+h/6*(k1u+2*k2u+2*k3u+k4u); dy=dy+h/6*(k1v+2*k2v+2*k3v+k4v); s+=h
    return angle(mu,S,P,y,dy)
if __name__=='__main__':
    P=np.linspace(0,2*np.pi,49)[:-1]
    for mu in (2.0,4.0):
        nu=np.sqrt(mu*mu/8-0.25); S=8.0
        print('mu',mu,'nu',nu)
        for k in [0.3,0.1,0.03,0.01,0.003,0.001]:
            d=dec_angle(mu,k,P,S)
            theta=nu*np.log(k*S/2)-np.imag(loggamma(1+1j*nu))
            dev=(d-theta+np.pi/2)%np.pi-np.pi/2
            print(k,'max |psi_dec - nu log(kS/2) + arg Gamma(1+i nu)| =',np.abs(dev).max())
