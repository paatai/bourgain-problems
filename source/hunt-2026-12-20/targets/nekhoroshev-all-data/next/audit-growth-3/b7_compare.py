# Proposition 6 for q=3 (and q=4): direct integration of (4.1) against the resonant system (2.2), in the norm of the proposition:
# err(t) = sum_m |V_m(t) - rho a_m(rho^{2q} t)|, all modes m, V_m = e^{i k^2 m^2 t} U_m.
# The resonant system is integrated from the list of ALL relations found by brute force (no use of (C1),(C2),(2.5)).
import itertools, subprocess, sys, numpy as np
from collections import Counter, defaultdict
from math import factorial as fac
from scipy.integrate import solve_ivp
from b5lib import chain
def relations(q,modes):
    L=[(sum(modes[i] for i in c),sum(modes[i]**2 for i in c),c) for c in itertools.combinations_with_replacement(range(len(modes)),q+1)]
    out=[]; pos={m:i for i,m in enumerate(modes)}
    for c in itertools.combinations_with_replacement(range(len(modes)),q):
        rs=sum(modes[i] for i in c); rq=sum(modes[i]**2 for i in c); w=fac(q)
        for v in Counter(c).values(): w//=fac(v)
        for ls,lq,lc in L:
            n=ls-rs
            if n*n==lq-rq:
                assert n in pos, "not closed"
                wl=fac(q+1)
                for v in Counter(lc).values(): wl//=fac(v)
                out.append((pos[n],w*wl,lc,c))
    return out
def solve(q,mu,modes,a0,times):
    R=relations(q,modes); idx=np.array([r[0] for r in R]); w=np.array([r[1] for r in R],float); L=np.array([r[2] for r in R]); C=np.array([r[3] for r in R])
    n=len(modes)
    def f(t,y):
        a=y[:n]+1j*y[n:]; v=w*np.prod(a[L],axis=1)*np.prod(np.conj(a)[C],axis=1)
        d=-1j*mu*(np.bincount(idx,v.real,n)+1j*np.bincount(idx,v.imag,n)); return np.concatenate([d.real,d.imag])
    s=solve_ivp(f,(0,times[-1]),np.concatenate([np.real(a0),np.imag(a0)]),method='DOP853',rtol=1e-11,atol=1e-13,t_eval=times)
    return s.y[:n].T+1j*s.y[n:].T, len(R)
def run(q,mu,mu2,k,D,st,eta,rho,tau_max,G,dt,nout,sym=0,sigmas=(6,10)):
    f=chain(D,st); J=len(st); modes=f[:]; a0=[0.0]*(J+1)+[1.0]*(3*J); a0[0]=eta
    if sym: modes+=[-x for x in f]; a0+=[sym*x for x in a0]
    T=tau_max/rho**(2*q)
    args=[ '/tmp/b7',str(q),repr(mu),repr(mu2),str(k),str(G),repr(dt),repr(T),str(nout)]
    for m,a in zip(modes,a0):
        if a: args+=[str(m),repr(rho*a),'0']
    args+=['--']+[str(m) for m in modes]
    out=subprocess.run(args,capture_output=True,text=True).stdout.split('\n'); drift=[l for l in out if l.startswith('#')][0].split()[-1]
    X=np.array([[float(x) for x in l.split()] for l in out if l and l[0]!='#']); t=X[:,0]; V=X[:,1:-1:2]+1j*X[:,2:-1:2]; rest=X[:,-1]
    A,nr=solve(q,mu,modes,np.array(a0),rho**(2*q)*t); err=np.abs(V-rho*A).sum(axis=1)+rest; mod=np.abs(np.abs(V)-rho*np.abs(A)).max()/rho
    hs=lambda W,s: np.sqrt((np.abs(W)**2*(np.array(modes,float)**2)[None,:]**s).sum(axis=1))
    gr=[(max(hs(V,s))/hs(V,s)[0],max(hs(A,s))/hs(A,s)[0]) for s in sigmas]
    print(f"q={q} mu={mu} mu2={mu2} k={k} modes {f}{' odd' if sym==-1 else ' even' if sym==1 else ''} eta={eta} rho={rho}: T={T:.4g}, sup_t err/rho = {err.max()/rho:.3e}, sup | |U_m|/rho-|a_m| | = {mod:.2e}; |z_J/eta|^2 max: PDE {max(np.abs(V[:,J])**2)/(rho*eta)**2:.4f} resonant {max(np.abs(A[:,J])**2)/eta**2:.4f}; growth of H^s "+", ".join(f"s={s}: {g[0]:.3f} ({g[1]:.3f})" for s,g in zip(sigmas,gr))+f"; mass drift {drift}",flush=True)
    return err.max()/rho
if __name__=="__main__":
    J1=(25,[(4,7)])
    print("# pure power |u|^6 u, one link; expected err/rho = O(rho^6)")
    e=[run(3,1.0,0.0,1,*J1,0.1,r,0.04,256,0.001,200) for r in (0.35,0.3,0.25,0.2)]
    print("  orders:",[round(float(np.log(e[i]/e[i+1])/np.log(r0/r1)),2) for i,(r0,r1) in enumerate(((.35,.3),(.3,.25),(.25,.2)))])
    print("# focusing sign"); run(3,-1.0,0.0,1,*J1,0.1,0.25,0.04,256,0.001,200)
    print("# with a term |u|^8 u; expected err/rho = O(rho^2)")
    e=[run(3,1.0,1.0,1,*J1,0.1,r,0.04,256,0.001,200) for r in (0.3,0.25,0.2)]
    print("  orders:",[round(float(np.log(e[i]/e[i+1])/np.log(r0/r1)),2) for i,(r0,r1) in enumerate(((.3,.25),(.25,.2)))])
