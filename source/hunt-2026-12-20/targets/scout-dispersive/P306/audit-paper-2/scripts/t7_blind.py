"""Referee test 7: the steps of BLIND-STRONG.md that its author names as the places where an error is most likely.
(A) Lemma 5, Step 2: P_e = prod_eta S<Xi_eta,e> restricted to great circles is a trigonometric polynomial of degree <= 2^q(q+1) (a product of 2^q factors, no squares).
(B) Lemma 5, Step 3: with t = 2^(-m-2) rho/(5m) there is ONE angle al with |<Xi_eta(x_0),e>| >= 2^(-q-2) for ALL signs eta (clusters down to rho = 1e-4).
(C) Lemma 5, Step 1: |{t: |T(t)| <= delta |T(0)|}| <= 12 pi Dg delta^(1/(2Dg)) for trigonometric polynomials T of degree Dg (T(0) need not be the maximum).
(D) Lemma 9(b): E[1/|D_0|; closure D_0 in B_r] <= nu_2 for the planar field: not repeated here (their value 0.056 +- 0.002 for 4 pi E[..], my own nodal counts 0.053-0.058)."""
import numpy as np, itertools, mpmath as mp
rng=np.random.default_rng(7)
def rot(v): return v/np.linalg.norm(v)
def dist(a,b): return 2*np.arctan2(np.linalg.norm(a-b),np.linalg.norm(a+b))
# (A)
mp.mp.dps=40
for d in (2,3):
    for q in (1,2,3):
        Dg=2**q*(q+1); n=4*Dg+8
        Y=[rot(rng.standard_normal(d+1)) for _ in range(q)]; k=[int(a) for a in rng.integers(1,4,q)]
        o=rot(rng.standard_normal(d+1)); v=rng.standard_normal(d+1); v=rot(v-(v@o)*o); e=rot(rng.standard_normal(d+1))
        Ym=[[mp.mpf(float(a)) for a in y] for y in Y]; Ym=[[a/mp.sqrt(sum(b*b for b in y)) for a in y] for y in Ym]
        om=[mp.mpf(float(a)) for a in o]; no=mp.sqrt(sum(a*a for a in om)); om=[a/no for a in om]
        vm=[mp.mpf(float(a)) for a in v]; ip=sum(a*b for a,b in zip(vm,om)); vm=[a-ip*b for a,b in zip(vm,om)]; nv=mp.sqrt(sum(a*a for a in vm)); vm=[a/nv for a in vm]
        em=[mp.mpf(float(a)) for a in e]; vals=[]
        for i in range(n):
            t=2*mp.pi*i/n; x=[mp.cos(t)*a+mp.sin(t)*b for a,b in zip(om,vm)]
            ex=sum(a*b for a,b in zip(x,em)); xy=[sum(a*b for a,b in zip(x,y)) for y in Ym]; s=[mp.sqrt(1-a*a) for a in xy]; ey=[sum(a*b for a,b in zip(em,y)) for y in Ym]
            pr=mp.mpf(1)
            for eta in itertools.product((1,-1),repeat=q):
                pr*=sum(eta[j]*k[j]*mp.fprod(s[i2] for i2 in range(q) if i2!=j)*(ey[j]-xy[j]*ex) for j in range(q))
            vals.append(pr)
        co=[abs(sum(vals[i]*mp.expj(-2*mp.pi*i*f/n) for i in range(n))/n) for f in range(n//2+1)]; M=max(co)
        hi=max(f for f in range(len(co)) if co[f]>1e-25*M); print(f"(A) d={d} q={q}: bound {Dg}, highest frequency {hi}, max coefficient above the bound {mp.nstr(max(co[Dg+1:])/M,3)}"); assert hi<=Dg
# (B)
worst=9e9; c=0
for d in (2,3):
    for q in (2,3,4,5):
        for rho0 in (1.,.1,1e-2,1e-4):
            for rep in range(8):
                base=rot(rng.standard_normal(d+1)); Y=[]
                while len(Y)<q:
                    y=rot(base+rho0*2*q*rng.uniform(-1,1,d+1))*rng.choice([-1,1])
                    if all(min(dist(y,z),dist(y,-z))>=rho0*.5 for z in Y): Y.append(y)
                rho=min([1.]+[min(dist(a,b),dist(a,-b)) for a,b in itertools.combinations(Y,2)]); k=rng.integers(1,4,q)*rng.choice([-1,1],q); m=int(np.abs(k).sum()); t=2.**(-m-2)*rho/(5*m)
                Q=np.linalg.svd(Y[0][None,:])[2][1:]; e,e2=Q[0],Q[1]; best=0
                for al in np.linspace(0,np.pi,2001):
                    v=np.cos(al)*e+np.sin(al)*e2; x=np.cos(t)*Y[0]+np.sin(t)*v; g=[-np.sin(t)*Y[0]+np.cos(t)*v]
                    for y in Y[1:]:
                        u=y-(x@y)*x; g.append(-u/np.linalg.norm(u))
                    p=[gg@e for gg in g]; best=max(best,min(abs(sum(eta[j]*k[j]*p[j] for j in range(q))) for eta in itertools.product((1,-1),repeat=q)))
                worst=min(worst,best/2.**(-q-2)); c+=1
print("(B)",c,"cases, min over cases of max_al min_eta |<Xi,e>| / 2^(-q-2) =",round(worst,3)); assert worst>=1
# (C)
w=0
for Dg in (1,2,3,6):
    for rep in range(60):
        a=rng.standard_normal(Dg+1); b=rng.standard_normal(Dg+1)
        if rep%2: a=a*10.**(-np.arange(Dg+1)*rng.uniform(0,2))
        th=np.linspace(0,2*np.pi,200001); T=sum(a[j]*np.cos(j*th)+b[j]*np.sin(j*th) for j in range(Dg+1))
        for de in (.3,.1,1e-2,1e-3,1e-5): w=max(w,(np.abs(T)<=de*abs(T[0])).mean()*2*np.pi/(12*np.pi*Dg*de**(1/(2*Dg))))
print("(C) largest ratio measure/bound:",round(w,4)); assert w<=1
