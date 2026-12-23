"""Referee test 6 (Lemma 8, lower bound for max R; uniformity in the separation).  For clusters of q poles with separation rho (q=2..6, d=2,3) and random k:
is there a unit vector u with |a_eps - eps_1 k_1 u| >= eta for all signs, eta = 2^-q (d=2) or 2^-q/2 (d=3), and does the point x at distance t = eta rho/(6|k|)
in direction u satisfy |W_eps(x)| >= eta/2 for all eps and S(x) >= (t/2)(rho/3)^(q-1), as claimed?  40 digits near the poles are not needed: tau_j is computed stably."""
import numpy as np, itertools
rng=np.random.default_rng(1)
def rot(v): return v/np.linalg.norm(v)
def dist(a,b): return 2*np.arctan2(np.linalg.norm(a-b),np.linalg.norm(a+b))
def sep(Y): return min([1.]+[min(dist(a,b),dist(a,-b)) for a,b in itertools.combinations(Y,2)])
def tau(x,y):
    v=y-(x@y)*x; v-=(v@x)*x; s=np.linalg.norm(v); return v/s,s
worst=1e9; wS=1e9; cases=0
for d in (2,3):
    for q in (2,3,4,5,6):
        for rho0 in (1.,.1,1e-2,1e-3,1e-4):
            for rep in range(6):
                base=rot(rng.standard_normal(d+1)); Y=[]
                while len(Y)<q:
                    y=rot(base+rho0*2*q*rng.uniform(-1,1,d+1)); y=y*rng.choice([-1,1])
                    if all(min(dist(y,z),dist(y,-z))>=rho0*.5 for z in Y): Y.append(y)
                rho=sep(Y); k=rng.integers(1,5,q)*rng.choice([-1,1],q); K=np.abs(k).sum(); eta=2.**-q/(1 if d==2 else 2)
                y1=Y[0]; t=eta*rho/(6*K); T=[tau(y1,y)[0] for y in Y[1:]]
                # orthonormal basis of y1^perp
                Q=np.linalg.svd(y1[None,:])[2][1:]
                if d==2: an=np.arange(4000)*2*np.pi/4000; U=np.c_[np.cos(an),np.sin(an)]@Q
                else: g=rng.standard_normal((6000,3)); U=(g/np.linalg.norm(g,axis=1)[:,None])@Q
                m=np.full(len(U),9e9)
                for e in itertools.product((1,-1),repeat=q-1):          # eps_1=+1 is enough: |W| is even in eps
                    a=sum(e[i]*k[i+1]*T[i] for i in range(q-1)); m=np.minimum(m,np.linalg.norm(a-k[0]*U,axis=1))
                u=U[np.argmax(m)]; assert m.max()>=eta
                good=U[m>=eta]; u=good[np.argmin(m[m>=eta])]                # the worst admissible u, not the best one
                x=np.cos(t)*y1+np.sin(t)*u; tt=[(np.sin(t)*y1-np.cos(t)*u)]+[tau(x,y)[0] for y in Y[1:]]; S=np.sin(t)*np.prod([tau(x,y)[1] for y in Y[1:]])
                w=min(np.linalg.norm(k[0]*tt[0]+sum(e[i]*k[i+1]*tt[i+1] for i in range(q-1))) for e in itertools.product((1,-1),repeat=q-1))
                worst=min(worst,w/(eta/2)); wS=min(wS,S/((t/2)*(rho/3)**(q-1))); cases+=1
print(cases,"cases; min over cases of min_eps|W_eps(x)|/(eta/2) =",worst,"; min of S(x)/((t/2)(rho/3)^(q-1)) =",wS)
assert worst>=1 and wS>=1
