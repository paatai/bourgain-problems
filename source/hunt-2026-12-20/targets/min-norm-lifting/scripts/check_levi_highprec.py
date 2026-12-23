"""High-precision check of Proposition 2.1(b), independent of check_levi_v2.py.

The Levi form of P_delta is computed in two ways for 1500 random or structured (z, v, delta), n <= 8:
second differences of P_delta on small circles in the complex line z + w v (uses only the definition of P_delta),
and the closed formulas of Section 2.3.  Also prints the two extreme ratios that (2.8) and (2.9) bound.
Usage: python3 check_levi_highprec.py DIGITS
The step is about 1e-15 min(|z_j|, delta^(1/2)), so the differences need far more than 40 digits: with 40 digits
rounding dominates and the finite-difference column is meaningless (large negative values).
"""
import numpy as np, mpmath as mp, sys
dps=int(sys.argv[1]); mp.mp.dps=dps
rng=np.random.default_rng(5)
def P(z,d):
    m=sum(abs(x)**2 for x in z); A=sum(abs(x)**2-abs(x)*mp.re(x) for x in z)
    R=mp.re(sum(x*x for x in z)); E=R+8*A*A/m
    return 4000*mp.sqrt(A+d)-mp.sqrt(E)
def closed(z,v,d):
    n=len(z); m=sum(abs(x)**2 for x in z)
    r=[abs(x) for x in z]; c=[mp.re(z[j])/r[j] for j in range(n)]
    A=sum(abs(x)**2-abs(x)*mp.re(x) for x in z); R=mp.re(sum(x*x for x in z)); E=R+8*A*A/m
    D=sum((4-3*c[j])/4*abs(v[j])**2 for j in range(n)); V=sum(abs(x)**2 for x in v)
    al=sum(r[j]*((mp.conj(z[j])/r[j])*(1-c[j]/2)-mp.mpf(1)/2)*v[j] for j in range(n))
    be=sum(mp.conj(z[j])*v[j] for j in range(n))
    dR=sum(z[j]*v[j] for j in range(n))
    LA2m=2*A/m*D+2/m*abs(al-A/m*be)**2-A*A/m**2*V
    dE=dR+8*(2*A/m*al-A*A/m**2*be)
    L1=(D-abs(al)**2/(2*(A+d)))/(2*mp.sqrt(A+d))
    L2=8*LA2m/(2*mp.sqrt(E))-abs(dE)**2/(4*E**mp.mpf(1.5))
    return 4000*L1-L2, L1, L2, A*D/m**mp.mpf(1.5)
worst=None; worstc=None; dev=mp.mpf(0); r1=None; r2=None
for trial in range(1500):
    n=int(rng.integers(1,9))
    ang=rng.standard_normal(n)*10.0**rng.uniform(-4,1)
    rad=np.abs(rng.standard_normal(n))*10.0**(rng.uniform(-3,0,size=n)*rng.integers(0,2))+1e-6
    z=[mp.mpf(float(rad[j]))*mp.expjpi(mp.mpf(float(ang[j]))/mp.pi) for j in range(n)]
    typ=rng.integers(0,4)
    if typ==0: v=[mp.mpc(*map(float,rng.standard_normal(2))) for _ in range(n)]
    elif typ==1: v=[mp.mpc(0,1)*mp.im(x) for x in z]
    elif typ==2: v=[x*mp.mpc(1,float(rng.standard_normal())) for x in z]
    else: v=[mp.mpc(1,0)*abs(x) for x in z]
    nv=mp.sqrt(sum(abs(x)**2 for x in v))
    if nv==0: continue
    v=[x/nv for x in v]
    m=sum(abs(x)**2 for x in z)
    d=m*mp.mpf(10)**(-float(rng.uniform(0,20)))
    eps=min(min(abs(x) for x in z),mp.sqrt(d))*mp.mpf(10)**(-15)
    avg=mp.mpf(0); K=8
    for k in range(K):
        w=mp.expjpi(mp.mpf(2*k)/K+mp.mpf(1)/7)*eps
        avg+=P([z[j]+w*v[j] for j in range(n)],d)
    L=(avg/K-P(z,d))/eps**2
    C,L1,L2,q=closed(z,v,d)
    dev=max(dev,abs(L-C)/(abs(4000*L1)+abs(L2)))
    s=mp.sqrt(m)
    worst=L*s if worst is None else min(worst,L*s)
    worstc=C*s if worstc is None else min(worstc,C*s)
    if q>0:
        r1=L1/q if r1 is None else min(r1,L1/q)
        r2=L2/q if r2 is None else max(r2,L2/q)
print('digits',dps)
print(' min over trials of |z|*L_P by finite differences:',mp.nstr(worst,8))
print(' min over trials of |z|*L_P by closed formula    :',mp.nstr(worstc,8))
print(' max relative deviation between the two          :',mp.nstr(dev,5))
print(' min L[(A+d)^(1/2)]/(A D m^(-3/2)) =',mp.nstr(r1,8),' proved lower bound sqrt(3)/28 =',mp.nstr(mp.sqrt(3)/28,8))
print(' max L[E^(1/2)]/(A D m^(-3/2))     =',mp.nstr(r2,8),' proved upper bound 168 sqrt 2 =',mp.nstr(168*mp.sqrt(2),8))
