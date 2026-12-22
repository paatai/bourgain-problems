"""continuation in D from a saved start"""
import numpy as np, sys, time
from cont3 import *
start=sys.argv[1];Ds=[int(x) for x in sys.argv[2].split(',')];tmax=float(sys.argv[3]);seed=int(sys.argv[4]);Rhi=float(sys.argv[5]);tag=sys.argv[6];k=2
rng=np.random.default_rng(seed);c0=np.load(start);t0=time.time()
for D in Ds:
    P=C3(D,k=k,T=3.2,Nq=16);F=C3(D,k=k,T=3.2,Ny=400,Nq=40);best=-9;t1=time.time();n=0;cb=None
    while time.time()-t1<tmax/len(Ds):
        c=np.zeros(2*D);m=min(len(c0),2*D);c[:m]=c0[:m]
        if n>0 and cb is not None: c=cb.copy()
        sc=np.sqrt((c**2).mean())
        c+=rng.normal(size=2*D)*sc*(0.03 if n==0 else rng.choice([0.05,0.15,0.3]))
        c,R=optimise(P,c,F,Rhi=Rhi,rounds=3 if n==0 else 2,it=30);n+=1
        nn=np.sqrt((c**2).sum());v=R['gapall']/nn
        if v>best:
            best=v;cb=c.copy();np.save(f'c3b_{tag}_D{D}.npy',c)
            print(f"t={time.time()-t0:.0f} n={n} D={D} rel {v:.5f} gapall {R['gapall']:.4f} gap {R['gap']:.4f} maxE2 {R['maxE2']:.3f}@{R['y2']:.3f} minE3 {R['minE3']:.3f}@{R['y3']:.3f} eq {[float(x) for x in R['eq'].values()]} norm {nn:.1f} c {np.round(c,2).tolist()}",flush=True)
    c0=cb
