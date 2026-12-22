"""C_N^2 proxies for hierarchical (inflated) three-order configurations. Numerical experiment only."""
import numpy as np, itertools, sys, time
from opt import *
def inflate(outer, inners):
    # outer: list of orders on M groups; inners: list (per group) of list of orders on n_g letters
    sizes=[len(inn[0]) for inn in inners]; off=np.concatenate([[0],np.cumsum(sizes)])
    res=[]
    for i,o in enumerate(outer):
        L=[]
        for g in o:
            L+= [int(off[g]+k) for k in inners[g][i]]
        res.append(L)
    return res
cyc=[[0,1,2],[1,2,0],[2,0,1]]
acy=[[0,2,1],[1,0,2],[2,1,0]]
mix=[[0,1,2],[1,0,2],[2,0,1]]
types={'cyc':cyc,'acy':acy,'mix':mix}
if __name__=='__main__':
    m=int(sys.argv[1])
    for a in types:
        for b in types:
            o=inflate(types[a],[types[b]]*3)
            t=time.time()
            r=inradius(9,m,o,rounds=8,iters=400,tol=5e-3)
            print(m,a,b,'C^2>=%.4f up %.4f'%(r[0],r[2]),np.round(r[1],3),'%.0fs'%(time.time()-t),flush=True)
