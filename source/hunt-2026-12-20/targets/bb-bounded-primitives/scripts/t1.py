# Lemma 1 for the smooth kernel of Part I, n=2, l=1: sum_j |int Psi(H_j*omega)| for cascades of point masses
import numpy as np, sys
rng=np.random.default_rng(1)
h=0.02
g1=np.arange(-5.2,5.2,h)+h/2
X,Y=np.meshgrid(g1,g1,indexing='ij')
def D2(xx,yy):
    t=xx*xx+yy*yy
    m=t<1
    s=np.where(m,1-t,0.0)
    gp=-5*s**4; gpp=20*s**3
    c=6/np.pi   # int (1-t)^5 = pi/6
    a11=c*(2*gp+4*gpp*xx*xx); a22=c*(2*gp+4*gpp*yy*yy); a12=c*4*gpp*xx*yy
    return a11,a12,a22
a11,a12,a22=D2(X,Y)
phi=-(a11+a22)
def cA(r):
    th=(np.abs(a11)**2+np.abs(a12)**2)**(r/2)   # |D^2psi e1|^r
    return th.sum()/ (np.abs(phi)**r).sum()
def ej(pts,v,r,c):
    u1=np.zeros_like(X);u2=np.zeros_like(X);w1=np.zeros_like(X);w2=np.zeros_like(X)
    for (px,py),(v1,v2) in zip(pts,v):
        b11,b12,b22=D2(X-px,Y-py)
        p=-(b11+b22)
        u1+=p*v1;u2+=p*v2
        w1-=b11*v1+b12*v2;w2-=b12*v1+b22*v2
    return (c*(u1*u1+u2*u2)**(r/2)-(w1*w1+w2*w2)**(r/2)).sum()*h*h
def total(N,m,r,c,seed):
    rg=np.random.default_rng(seed)
    a=rg.uniform(0,2*np.pi,N); d=rg.uniform(0,2*np.pi,N) if seed%2 else np.zeros(N)
    y=np.stack([np.cos(a),np.sin(a)],1)*(2.0**(-np.arange(1,N+1)))[:,None]
    v=np.stack([np.cos(d),np.sin(d)],1)*m[:,None]
    S=0
    for j in range(-2,N+4):
        idx=[i for i in range(N) if (i+1)>=j-2]
        # points far below grid resolution are merged at the origin
        near=[i for i in idx if (i+1)<=j+12]; far=[i for i in idx if (i+1)>j+12]
        pts=[y[i]*2.0**j for i in near]; vv=[v[i] for i in near]
        if far: pts.append(np.zeros(2)); vv.append(v[far].sum(0))
        if len(pts)<2: continue
        S+=abs(ej(pts,vv,r,c))
    return S/m.sum()**r
for r in (1.2,1.5,2.0,3.0,6.0):
    c=cA(r)
    print('r',r,'c_A',round(c,5),'lower bound (l/n)^r',round(0.5**r,5),flush=True)
    for N in (5,10,20,40,80):
        eq=np.ones(N)/N
        geo=0.9**np.arange(N); geo/=geo.sum()
        out=[total(N,w,r,c,sd) for w in (eq,geo) for sd in (0,1,2,3)]
        bad=total(N,eq,r,1.05*c,0)
        print('  N',N,'equal',[round(x,3) for x in out[:4]],'geometric',[round(x,3) for x in out[4:]],'| control A*1.05:',round(bad,3),flush=True)
