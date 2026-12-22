#!/usr/bin/env python3
"""
Audit of Theorem 4 (paper, Section 8): the transfer along a chain in the complete resonant system

    i v_n' = -lam |v_n|^2 v_n + mu * sum_res v_{n1} conj(v_{n2}) v_{n3} conj(v_{n4}) v_{n5}

(the normal form without the remainder R; the coefficients of non-trivial resonances are exactly mu, those of the trivial
ones differ from mu by O(1/k^2), which is neglected here).

The modes are ACTUAL integers of the kind used in the proof: a rational point close to xi_j = 1 + r M_{j-1}, r slightly
above 2^{1/s}, multiplied by the common denominator.  The set of modes is S = X, the high modes m_0..m_J, and every mode
that is reached from them by a resonant 5-tuple (one generation).  ALL resonant 5-tuples in this set are found by brute
force from the integers and are kept, also those with several high modes.

Data: |v| = rho on X, |v| = eta at (+-)m_0, eta = (4J+4) rho^2 (the extreme case of Proposition 8), random phases.
Prediction: |v_{m_J}| = eta (6 mu tau)^J / J!, tau = rho^4 t.  Proposition 8 claims at least half of (3 mu tau_0)^J/J!.
"""
import sys, math, random, itertools
from fractions import Fraction as Fr
import numpy as np

def chain(xi):
    M=[Fr(1)]; al=[]; be=[]
    for x in xi:
        al.append(M[-1]/(x-1)); be.append(-M[-1]/x); M.append(M[-1]+al[-1]+be[-1])
    return al,be,M

def rational_point(J,s,eps,zeta,maxden,rng):
    """rational xi_j near 1 + r M_{j-1} with r = 2^{1/s}(1+eps); a small random shift makes the point generic"""
    r=2**(1/s)*(1+eps); xi=[]
    for j in range(J):
        M=chain(xi)[2][-1] if xi else Fr(1)
        t=1+r*float(M)*(1+rng.uniform(0,.02))
        xi.append(Fr(t).limit_denominator(maxden))
    return xi

def resonances(S):
    """all (n1<=n3<=n5),(n2<=n4) from S with the value n and the multiplicity; returns those with n^2 right"""
    S=sorted(S); out=[]
    tr=[(a+b+e,a*a+b*b+e*e,a,b,e,(1 if a==b==e else 3 if (a==b or b==e) else 6)) for a,b,e in itertools.combinations_with_replacement(S,3)]
    pr=[(g+d,g*g+d*d,g,d,(1 if g==d else 2)) for g,d in itertools.combinations_with_replacement(S,2)]
    for A,A2,a,b,e,mo in tr:
        for B,B2,g,d,me in pr:
            n=A-B
            if n*n==A2-B2: out.append((a,b,e,g,d,n,mo*me))
    return out

def run(J,s,sym,lam,rho,tau_end,seed,kappa=None,verbose=True,gens=1):
    rng=random.Random(seed); zeta=Fr(0) if not sym else Fr(rng.randint(2,9),100)
    for trial in range(60):
        xi=rational_point(J,s,.03,zeta,12 if J>2 else 40,rng); al,be,M=chain(xi)
        low=[Fr(0)]+[v for p in zip(al,be) for v in p]; low=[v+zeta for v in low]; high=[v+zeta for v in M]
        D=math.lcm(*[v.denominator for v in low+high])
        X=[int(v*D) for v in low]; H=[int(v*D) for v in high]
        if sym: X=X+[-v for v in X]; H2=H+[-v for v in H]
        else: H2=H[:]
        if len(set(X))<len(X): continue
        Xs=set(X); R0=resonances(set(X)|set(H2))
        # structure of the tuples with exactly one entry outside X (over ALL n1..n5 in X and one high mode) and of (K1)
        bad=0; upd=0
        for a,b,e,g,d,n,mu_ in R0:
            o=[y for y in (a,b,e,g,d) if y not in Xs]
            if len(o)==0 and n not in Xs: bad+=1
            if len(o)==1:
                if n in Xs: bad+=1
                elif n!=o[0]:
                    i=[abs(h) for h in H].index(abs(o[0])) if abs(o[0]) in H else None
                    if i is None or abs(n) not in H or abs(H.index(abs(n))-i)!=1 or n*o[0]<0: bad+=1
                    else: upd+=mu_
        if bad==0: break
    else: raise SystemExit("no generic point found")
    S=set(X)|set(H2); new=set(n for *_,n,mu_ in R0)-S
    if gens and new: S|=new
    R=resonances(S) if (gens and new) else R0
    R=[t for t in R if t[5] in S]
    L=sorted(S); ix={n:i for i,n in enumerate(L)}
    T=np.array([[ix[t[0]],ix[t[1]],ix[t[2]],ix[t[3]],ix[t[4]],ix[t[5]]] for t in R]); W=np.array([t[6] for t in R],float)
    N=len(L)
    def f(v):
        p=W*v[T[:,0]]*v[T[:,1]]*v[T[:,2]]*np.conj(v[T[:,3]]*v[T[:,4]])
        F=np.bincount(T[:,5],p.real,N)+1j*np.bincount(T[:,5],p.imag,N)
        return -1j*(-lam*np.abs(v)**2*v+F)
    kap=4*J+4 if kappa is None else kappa
    eta=kap*rho**2; v=np.zeros(N,complex)
    sg=1 if sym!='odd' else -1
    for i in range(len(low)):
        ph=np.exp(2j*math.pi*rng.random()); v[ix[X[i]]]=rho*ph
        if sym: v[ix[-X[i]]]=sg*rho*ph
    ph=np.exp(2j*math.pi*rng.random()); v[ix[H[0]]]=eta*ph
    if sym: v[ix[-H[0]]]=sg*eta*ph
    om=max(abs(lam)*rho**2*(1+kap**2*rho**2),200*rho**4); Tend=tau_end/rho**4
    nst=max(400,int(Tend*om/.04)); dt=Tend/nst; marks={int(nst*q):q for q in (.125,.25,.5,1)}
    if verbose:
        print("J=%d s=%g %-8s lam=%g rho=%g eta/rho^2=%g: modes X %d, high %d, new %d, denominators %d; tuples %d; single-high links %d; xi=%s zeta=%s; steps %d"%
              (J,s,sym or 'periodic',lam,rho,kap,len(X),len(H2),len(new),D,len(R),upd,','.join(map(str,xi)),zeta,nst))
    m0=np.sum(np.abs(v)**2); res=[]
    for k in range(1,nst+1):
        k1=f(v);k2=f(v+dt/2*k1);k3=f(v+dt/2*k2);k4=f(v+dt*k3);v=v+dt/6*(k1+2*k2+2*k3+k4)
        if k in marks:
            tau=k*dt*rho**4
            q=[abs(v[ix[H[j]]])/(eta*(6*tau)**j/math.factorial(j)) for j in range(J+1)]
            lowdev=max(abs(abs(v[ix[x]])/rho-1) for x in X); newmax=max([abs(v[ix[n]]) for n in new] or [0])/eta
            res.append((tau,q)); 
            if verbose: print("   tau=%.5f  |v_mj|/(eta (6tau)^j/j!) = %s   low modes changed by %.1e, new modes/eta %.1e, mass drift %.0e"%
                              (tau,' '.join('%.4f'%y for y in q),lowdev,newmax,abs(np.sum(np.abs(v)**2)/m0-1)))
    return res

if __name__=="__main__":
    print("The Proposition needs a ratio of at least 2^{-J-1} at j = J.\n")
    for J in (1,2,3,4):
        for lam in (0,1,-1):
            run(J,1,None,lam,.004,.2/(4*J+4)**2*4,100+J)
    print()
    for J in (2,3): run(J,.5,None,1,.004,.8/(4*J+4)**2,200+J)
    print()
    for sym in ('odd','even'):
        for J in (1,2): run(J,1,sym,1,.004,.8/(4*J+4)**2,300+J)
