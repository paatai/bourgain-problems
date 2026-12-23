"""floating point: ranges over phi of the eigenvalues e_1<e_2<... of h_{mu,phi} (even and odd ones alternate)"""
import numpy as np, sys
import check_gaps as cg
mu=float(sys.argv[1]); nph=int(sys.argv[2]); kmin=float(sys.argv[3]); S=8.0
P=np.linspace(0,2*np.pi,nph+1)[:-1]
def dec(k):
    if 18/k>40: return cg.dec_angle(mu,k,P,S)
    n=len(P); s=40.0; y=np.ones(n); dy=-k*np.ones(n); g=lambda s,u:(mu*np.cos(s*s+P)+k*k)*u
    while s>S+1e-12:
        h=-min(0.02/(1+0.3*s),s-S)
        k1u=dy;k1v=g(s,y);k2u=dy+h/2*k1v;k2v=g(s+h/2,y+h/2*k1u);k3u=dy+h/2*k2v;k3v=g(s+h/2,y+h/2*k2u);k4u=dy+h*k3v;k4v=g(s+h,y+h*k3u)
        y=y+h/6*(k1u+2*k2u+2*k3u+k4u); dy=dy+h/6*(k1v+2*k2v+2*k3v+k4v); s+=h
        m=np.abs(y)+np.abs(dy); y=y/m; dy=dy/m
    return cg.angle(mu,S,P,y,dy)
ks=np.exp(np.linspace(np.log(2.0),np.log(kmin),int(sys.argv[4])))
D=[]
for k in ks:
    d=dec(k); u,du=cg.even_odd(mu,k,P,S)
    D.append([np.sin(d-cg.angle(mu,S,P,u[m],du[m]))*np.array(1.0) for m in (0,1)])
D=np.array(D)
E=[]
for i in range(len(P)):
    z=[]
    for m in (0,1):
        for j in range(len(ks)-1):
            a,b=D[j,m,i],D[j+1,m,i]
            # a true zero (not a jump by pi of an arctan2 branch): |a|,|b| small
            if a*b<0:
                f=a/(a-b); z.append((-(ks[j]*(ks[j+1]/ks[j])**f)**2,m))
    z.sort(); E.append(z)
nmin=min(len(z) for z in E)
for r in range(nmin):
    v=[z[r][0] for z in E]; par=set(z[r][1] for z in E)
    print('e_%d'%(r+1),'min %.6g max %.6g'%(min(v),max(v)),'parity',par)
