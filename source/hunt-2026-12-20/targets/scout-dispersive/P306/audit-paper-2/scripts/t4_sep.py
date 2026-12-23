"""Referee test 4: (a) separation of the points of Corollary 3 up to N=6000 (claim: min(|y_i-y_j|,|y_i+y_j|) >= 1/(5N)), and of the third coordinates
(|t_i-t_j| >= 2/(5N), |t_i+t_j| >= 1/(5N)); ||m sqrt3|| >= 1/(5m) for m <= 10^6.
(b) Lemma 8 on S^2, q=2, k=(1,-1),(2,1), separation rho: sigma{|V|<=kappa} against kappa/rho (true size) and the paper's bound C(kappa/|k|)^(1/D_n)/rho."""
import numpy as np
from math import isqrt, sqrt, pi
from scipy.spatial import cKDTree
worst=1e9
for k in range(1,200001):
    f=isqrt(3*k*k); # floor(k sqrt3) exactly; k sqrt3 - f = (3k^2-f^2)/(k sqrt3+f)
    a=(3*k*k-f*f)/(k*sqrt(3)+f); a=min(a,1-a); worst=min(worst,a*5*k)
print("min over m<=200000 of 5m*||m sqrt3|| =",worst); assert worst>=1
N=6000; j=np.arange(1,N+1); frac=np.array([(3*k*k-isqrt(3*k*k)**2)/(k*sqrt(3)+isqrt(3*k*k)) for k in range(1,N+1)])
t=2*frac-1; ph=2*pi*((j*sqrt(2))%1); Y=np.c_[np.sqrt(1-t*t)*np.cos(ph),np.sqrt(1-t*t)*np.sin(ph),t]
res=[]; rt=[]; rs=[]
for n in (2,3,5,10,30,100,300,1000,3000,6000):
    P=np.r_[Y[:n],-Y[:n]]; T=cKDTree(P); d,i=T.query(P,k=3)
    dd=np.where(i[:,1]==(np.arange(2*n)+n)%(2*n),d[:,2],d[:,1])      # exclude the own antipode
    s=np.sort(t[:n]); u=np.abs(s[:,None]+s[None,:]) if n<=3000 else None
    res.append(round(5*n*dd.min(),2)); rt.append(round(5*n*np.diff(s).min()/2,2))
    if u is not None: np.fill_diagonal(u,9); rs.append(round(5*n*u.min(),2))
print("5N*sep:",res); print("5N/2*min|t_i-t_j|:",rt); print("5N*min|t_i+t_j|:",rs)
assert min(res)>=1 and min(rt)>=1 and min(rs)>=1
rng=np.random.default_rng(3); x=rng.standard_normal((4000000,3)); x/=np.linalg.norm(x,axis=1)[:,None]
for rho in (1.,.1,.01):
    y1=np.array([1.,0,0]); y2=np.array([np.cos(rho),np.sin(rho),0])
    def tau(y):
        g=x@y; v=y-g[:,None]*x; return v/np.linalg.norm(v,axis=1)[:,None]
    t1,t2=tau(y1),tau(y2)
    for k in ((1,-1),(2,1)):
        V=np.linalg.norm(k[0]*t1+k[1]*t2,axis=1)
        print(f"rho={rho} k={k}: sigma(|V|<=kappa)*rho/kappa for kappa=.1,.01,.001:",[round((V<=ka).mean()*rho/ka,3) for ka in (.1,.01,.001)]," min|V|=%.4f"%V.min())
