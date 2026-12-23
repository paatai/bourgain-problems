from lslp import Lat
import numpy as np, sys
q=int(sys.argv[1]);lams=[float(x) for x in sys.argv[2].split(',')];Ny=int(sys.argv[3]);p=1
fr=[(0,1),(1,1),(1,2)]
P=Lat(p,q,2,1,fr,Ny)
for lam in lams:
    v,i=P.value(np.array([0,lam*p/q,0.0]))
    print(f"alpha=1/{q} lam/alpha={lam} amplitude {lam/q:.4f} gap/alpha {v*q:.4f}  top of band 2: (E+2)/alpha={(i[0]+2)*q:.4f} at x*2q={i[1][0]}, y={i[1][1]:.3f}; bottom of band 3: {(i[2]+2)*q:.4f} at x*2q={i[3][0]} y={i[3][1]:.3f}  gap {v:.6f}",flush=True)
