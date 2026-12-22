"""Referee test 8: my counter of nodal domains (t5_nodal.py) on the parameters used by the two other agents.
AUDIT-PAPER.md, Section 7: l=40,N=13: 105 and l=100,N=21: 583.  BLIND-STRONG.md, Section 9 item 9: N/l^2 = 0.0608, 0.0603, 0.0592 (means over l=100..103,N=24; 160..163,N=48; 240..243,N=48)."""
import re,numpy as np
from math import sqrt
src=open('t5_nodal.py').read().split("F=field(40")[0]; exec(src)
for l,N,nt in ((40,13,700),(100,21,1200)):
    n,_=count(field(l,points(N),np.ones(N)/sqrt(N),nt)); print(f"l={l} N={N}: {n}",flush=True)
for ls,N,nt in ((range(100,104),24,1200),(range(160,164),48,1800),(range(240,244),48,2400)):
    r=[count(field(l,points(N),np.ones(N)/sqrt(N),nt))[0]/l**2 for l in ls]; print(f"l={ls[0]}..{ls[-1]} N={N}: "+", ".join(f"{a:.4f}" for a in r)+f"; mean {np.mean(r):.4f}",flush=True)
r=[count(field(l,points(30),np.ones(30)/sqrt(30),1200))[0]/l**2 for l in range(96,106)]; print("l=96..105 N=30: "+", ".join(f"{a:.4f}" for a in r)+f"; mean {np.mean(r):.4f}")
