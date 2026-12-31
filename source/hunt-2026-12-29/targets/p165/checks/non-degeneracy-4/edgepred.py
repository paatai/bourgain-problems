# own second derivation of the size of the edge part of s: first Duhamel iterate, coefficient V-V0 frozen on the scale of the fast phase 2 j kappa.
# E|s_edge|^2 = sum_kappa sum_j p(k)^2 (1-p(k)p(k-j))^2 |V_j|^2 E|u_{k-j}|^2 |int_0^t exp(2 i j k t')dt'|^2 ; |V_j|^2 measured in the Gibbs sample. No fit parameter.
import numpy as np, scipy.fft as sf, sys
L=32; theta=128; K=theta*L; N=sf.next_fast_len(6*K+8); n=np.arange(-K,K+1); k=n/L; idx=n%N; rng=np.random.default_rng(5)
def phys(a):
    b=np.zeros(N,complex); b[idx]=a; return sf.ifft(b)*N
spec=lambda f: sf.fft(f)[idx]/N
var=2/(2*np.pi*L)/(1+k**2); u=np.sqrt(var/2)*(rng.normal(size=k.size)+1j*rng.normal(size=k.size))
A=1+k**2; h=.004; Ex=np.exp(-A*h); ph=(1-Ex)/A; sg=np.sqrt((1-np.exp(-2*A*h))/A/(2*np.pi*L)); G=np.zeros(k.size); V0=[]; c=0
for i in range(6000):
    z=phys(u); u=Ex*u-ph*spec(np.abs(z)**4*z)+sg*(rng.normal(size=k.size)+1j*rng.normal(size=k.size))
    if i>400 and i%20==0:
        V=spec(3*np.abs(phys(u))**4+0j); V0.append(V[K].real); V[K]=0; G+=np.abs(V)**2; c+=1
G/=c; v0=np.mean(V0); G[K]=np.var(V0); print('V0',v0,' |V_j|^2*L near 0:',(G[K-2:K+3]*L).round(4))
def flat(q,Lam):
    x=np.clip(q-Lam,0,1); g=lambda y: np.where(y>0,np.exp(-1/np.maximum(y,1e-12)),0); return g(1-x)/(g(1-x)+g(x))
J=np.arange(-20*L,20*L+1); GJ=G[K+J]
def pred(Lam,t):
    kap=np.arange(int((Lam-.5)*L),int((Lam+1)*L)+1)/L; tot=0.
    for q in kap:
        l=q-J/L; ok=l>0
        ph_=2*(J/L)*q; I=np.where(np.abs(ph_)>1e-9,(2-2*np.cos(ph_*t))/np.where(np.abs(ph_)>1e-9,ph_,1)**2,t*t)
        p=flat(q,Lam); tot+=np.sum(ok*p**2*(1-p*flat(np.abs(l),Lam))**2*GJ*2/(2*np.pi*L)/(1+l**2)*I)
    return 2*tot                      # two edges +-Lam
for T in (0.2,0.1):
    ts=np.linspace(T/2,T,9); P=[np.sqrt(np.mean([pred(Lam,t) for t in ts])) for Lam in (8,16,32,64)]
    print('T=%.1f predicted edge part of s (Lam=8,16,32,64):'%T,' '.join('%.2e'%a for a in P),'  P*Lam^{3/2}:',' '.join('%.3f'%(a*b**1.5) for a,b in zip(P,(8,16,32,64))))
