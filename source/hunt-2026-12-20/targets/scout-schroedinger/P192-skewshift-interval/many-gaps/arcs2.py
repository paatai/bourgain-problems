import numpy as np
from arcs import psi, ES
ph=np.linspace(0,2*np.pi,2881)
for mu in [4.0,4.25,4.5,4.75,5.0]:
    out=[]
    for S in [10.,12.,16.,20.]:
        d,nu=psi(mu,ph,S)
        a=np.sort(d.ravel()); g=np.diff(np.r_[a,a[0]+np.pi]); i=np.argmax(g)
        out.append((S,float(round(g[i]/2,5)),float(round(((a[i]+g[i]/2)%np.pi),5)),float(round(ES(mu,S),4)),'beta',float(round((a[i]+g[i]/2+nu*np.log(S))%np.pi,5))))
    print(mu,round(float(nu),5),out,flush=True)
