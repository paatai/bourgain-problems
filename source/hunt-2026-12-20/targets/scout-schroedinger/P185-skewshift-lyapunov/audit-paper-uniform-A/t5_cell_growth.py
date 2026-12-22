# More samples for the sentence of Section 11 "its maximum is at most 10.4, 1.48, 0.281, without growth in q".
# Same quantity and same class Case (audit-bulk/B/own_cell.py) as in the author's test_cell_uniform.py, other seed, 60 samples per line, s fixed by A=5.
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audit-bulk", "B"))
sys.dont_write_bytecode=True
import numpy as np
from math import pi, gcd
from own_cell import Case, nrm
rng=np.random.default_rng(777); A=5.0; t0=time.time()
rows=[(13,8),(144,89),(1597,987),(4181,2584),(4857,3050),(14652,13361),(17711,10946),(23809,876)]
for eta,ns in ((1e-2,60),(1e-3,16)):
    for q,p in rows:
        if eta<5e-3 and q>5000: ns2=8
        else: ns2=ns
        err=[]
        for i in range(ns2):
            r=0.1+0.3*rng.random(); h=int(q*(0.25+0.5*rng.random())); kap=pi*(h+r)/q
            c=Case(p,q,eta/q**2,A,kap=kap).random(rng,0.4); L=c.limit(); err.append(nrm(c.Tex-L)/nrm(L))
        e=np.sort(err)
        print("eta=%.0e q=%6d p=%6d n=%3d  median %.3f  90%% quantile %.3f  max %.3f   share>5: %.2f  [%.0f s]"%(eta,q,p,ns2,np.median(e),np.quantile(e,.9),e[-1],np.mean(e>5),time.time()-t0),flush=True)
