import numpy as np, sys
from gram import *
np.set_printoptions(precision=2,suppress=True,linewidth=170)
# heights: h[k] = height rank of the letter at time k; order list from highest
def order_from_heights(h): return [int(i) for i in np.argsort(-np.array(h))]
cases={'grid9':(9,[2,5,8,1,4,7,0,3,6],3),'grid9b':(9,[6,3,0,7,4,1,8,5,2],3),'vdc8':(8,[0,4,2,6,1,5,3,7],5),'grid7':(7,[0,3,6,2,5,1,4],5),
 'mid9':(9,[0,2,4,6,8,7,5,3,1],3),'valley9':(9,[8,6,4,2,0,1,3,5,7],3)}
for name,(N,h,m) in cases.items():
    nat=list(range(N)); b,u,r,G=Lam(N,m,[nat,nat[::-1],order_from_heights(h)],rounds=10,iters=800,tol=1e-3)
    print(name,'heights',h,'m',m,'Lambda %.4f (%.4f)'%(b,u),r); print(G,flush=True)
