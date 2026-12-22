# Audit C, test 2b.  Axially symmetric minimizers (n=0) in the cylinder for data that are DANGEROUS for Theorem B and for the Main Theorem:
#  kinks:  g = exp(i psi), psi = 2 pi * (number of kinks passed), each kink a jump of 2 pi smoothed at scale delta (as a map to S^1 g is 1 away from
#          the layers of width delta; vortex ring near the wall if delta << eps^{1/3}, phase jump kept if delta >> eps^{1/3});
#  waves:  g = exp(i A cos(z/ell)), ell between eps and 16 eps (energy of the data concentrated at the scale ell);
#  up/down kinks (dipoles at distance b).
# Output as in numaxi.py.  Claim to be tested: TB/(1+g2), Z/(1+g2), J/(1+g2), V/(1+g2) stay bounded, J <= Z.
import os; os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, sys, time
import numaxi as N
lim=float(sys.argv[1]); rng=np.random.default_rng(11)
st=lambda s,d: 2*np.arctan2(s,d)+np.pi                       # 0 -> 2 pi, width d
for eps,nr in ((.04,80),(.02,160),(.01,300)):
    A=N.Axi(nr,2*nr,eps,0); R,Z=np.meshgrid(A.r,A.z,indexing='ij'); fam=[]
    side=lambda f: np.exp(1j*f(Z))*1.0                       # data depending on z only
    # decay of the phase to 0 inside is left to the minimization; boundary values are all that counts
    for d in (1,eps**(-1/3),.3/eps):                         # delta/eps
        fam.append((f"1 kink, delta={d*eps:.3f}",side(lambda z: st(z,d*eps))))
        fam.append((f"4 kinks, delta={d*eps:.3f}",side(lambda z: sum(st(z-a,d*eps) for a in (-.6,-.2,.2,.6)))))
    fam.append((f"16 kinks, delta=eps",side(lambda z: sum(st(z-a,eps) for a in np.linspace(-.9,.9,16)))))
    for b in (2*eps,8*eps,.5): fam.append((f"dipole b={b:.2f}, delta=eps",side(lambda z: st(z-b/2,eps)-st(z+b/2,eps))))
    fam.append(("top/bottom kink at r=.5",np.exp(1j*st(R-.5,eps))))
    for m in (1,2,4,8,16): fam.append((f"exp(4i cos(z/ell)), ell={m}eps",side(lambda z: 4*np.cos(z/(m*eps)))))
    if eps<.015: fam=[fam[i] for i in (0,2,4,6,9,10,13)]
    for name,g in fam:
        if time.time()-N.T0>lim: print("time limit"); sys.exit()
        g=g.astype(complex); best=None
        for u0 in ([g.copy()] if eps>.015 else [])+[.1*np.exp(2j*np.pi*rng.uniform(size=g.shape)),.99*np.ones_like(g)]:
            u,En,it=A.solve(g,u0)
            if best is None or En<best[1]: best=(u,En,it)
        N.report(name,A,g,*best)
