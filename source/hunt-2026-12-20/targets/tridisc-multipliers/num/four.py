import numpy as np, time, sys, itertools
from dr import *
nat=[0,1,2,3]; p=[2,1,3,0]; q=[3,1,2,0]
for m in (5,6,7,8,10,12,16,24,32):
    h,c=constant(4,m,[nat,p,q],rounds=12,iters=1500)
    print(m,[tuple(np.round(x,4)) for x in h][0],[tuple(np.round(x,4)) for x in h][-1],np.round(c,3),flush=True)
