from slp import *
D=int(sys.argv[1]);tm=float(sys.argv[2]);seed=int(sys.argv[3]);tag=sys.argv[4]
rng=np.random.default_rng(seed);n=np.arange(1,D+1)
P1=S(D,Ny=100,Nq=12,useq=False);F1=S(D,Ny=300,useq=False);P=S(D,Ny=100,Nq=12);F=S(D,Ny=300,Nq=24)
t0=time.time();best=-9;cb=None;m=0
while time.time()-t0<tm:
    m+=1
    if cb is None or rng.uniform()<0.6:
        w=rng.uniform(0.02,0.1);A=rng.uniform(3,9);c=np.zeros(2*D);c[0::2]=-2*A*np.exp(-2*(np.pi*n*w)**2)
        c+=rng.normal(size=2*D)*rng.uniform(0.2,3)
        c,v1,i1=slp(P1,F1,c,0.5,iters=rng.integers(5,60),tmax=20,verbose=False);kind='new'
    else:
        c=cb+rng.normal(size=2*D)*rng.choice([0.2,0.5,1.0]);v1=0;kind='pert'
    c,v,i=slp(P,F,c,0.5,iters=80,tmax=60,verbose=False)
    # restart trust region
    for _ in range(3):
        c2,v2,i2=slp(P,F,c,0.2,iters=60,tmax=40,verbose=False)
        if v2>v+1e-4: c,v,i=c2,v2,i2
        else: break
    print(f"{m} {kind} v1 {v1:.4f} -> {v:.4f}",end=' ',flush=True)
    if v>best:
        best=v;cb=c;np.save(f'slpm_{tag}.npy',c)
        print(f"\nBEST t={time.time()-t0:.0f} gap {v:.5f} maxE2 {i[0]:.4f}@{i[1]:.4f} minE3 {i[2]:.4f}@{i[3]:.4f} eq {i[4]:.4f} {i[5]} norm {np.sqrt((c**2).sum()):.2f} c {np.round(c,2).tolist()}",flush=True)
