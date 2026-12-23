import os
os.environ.setdefault("OMP_NUM_THREADS","1"); os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import numpy as np, sys, time
from strongS import run
q=float(sys.argv[1])
for N in (4,8,16,32,64):
    t0=time.time(); M=3*N+3; best=0; tr={4:60,8:60,16:40,32:25,64:8}[N]
    vals=[]
    for amp in (1.0,4.0,8.0):
        R,x=run(N,M,q,tr//3 if tr>=3 else 1,seed=100*N+int(amp),amp=amp,maxiter=1500)
        vals.append(R)
        if R>best: best=R; np.save("b2_q%.2f_N%d.npy"%(q,N),x)
    print("q=%.2f N=%d M=%d best=%.4f  per-amp %s (%.0fs)"%(q,N,M,best,np.round(vals,3),time.time()-t0),flush=True)
