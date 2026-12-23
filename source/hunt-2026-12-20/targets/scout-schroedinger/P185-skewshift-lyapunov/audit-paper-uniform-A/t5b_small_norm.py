# Are the large relative errors of t5 caused by a small norm of T_K or by a large absolute error?
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audit-bulk", "B")); sys.dont_write_bytecode=True
import numpy as np
from math import pi
from own_cell import Case, nrm
rng=np.random.default_rng(778); A=5.0
for q,p in ((13,8),(144,89),(1597,987)):
    R=[]
    for i in range(400 if q<1000 else 200):
        r=0.1+0.3*rng.random(); h=int(q*(0.25+0.5*rng.random())); kap=pi*(h+r)/q
        c=Case(p,q,1e-2/q**2,A,kap=kap).random(rng,0.4); L=c.limit(); s=A/(2*np.sin(kap)); R.append((nrm(c.Tex-L)/nrm(L),nrm(L),nrm(c.Tex-L),s,nrm(c.Tex)))
    R=np.array(R); o=np.argsort(R[:,0]); b=R[:,0]>5
    print("q=%d: median of |T_K| = %.2f, of |P-T_K| = %.2f; for relative error > 5 (%d of %d): median of |T_K| = %.2f, of |P-T_K| = %.2f; corr(log rel, log|T_K|) = %.2f, corr(log rel, log|P-T_K|) = %.2f; quantiles of rel. error 50%% %.2f 90%% %.2f 99%% %.2f"%(q,np.median(R[:,1]),np.median(R[:,2]),b.sum(),len(R),np.median(R[b,1]),np.median(R[b,2]),np.corrcoef(np.log(R[:,0]),np.log(R[:,1]))[0,1],np.corrcoef(np.log(R[:,0]),np.log(R[:,2]))[0,1],*np.quantile(R[:,0],[.5,.9,.99])))
    for k in o[-3:]: print("    rel %.2f |T_K| %.3f |P-T_K| %.3f s %.2f |P| %.3f"%tuple(R[k]))
