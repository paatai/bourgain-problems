# Lemma 19 of the printed paper, exactly as stated: c_0<=1/2, rho<=1/4, any q>=1.
# (a) number of intervals <= 2q+3, length <= 4 pi rho + 4 c_0^2; (b) kappa_1: bounds, conditions of Lemma 18 at kappa_1, pi-kappa_1 and at all end points between them;
# (c) sum of the N_0-measures <= c_0+4rho (the terms with C' eta/q: number of evaluations of Lemma 18 <= 6q); (d) N_lambda of the complement of [-2,2]\X for finite matrices.
import numpy as np, math
from scipy.linalg import eigvalsh_tridiagonal
rng=np.random.default_rng(3)
fr=lambda x: abs(x-round(x)); pi=math.pi
def union(iv):
    iv=sorted(iv); out=[]
    for a,b in iv:
        if out and a<=out[-1][1]+1e-13: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return out
bad=0; mx=[0,0,0]; n=0
for tr in range(20000):
    q=int(rng.integers(1,60)); rho=rng.uniform(1e-3,.25) if tr%3 else .25; c0=rng.uniform(1e-3,.5) if tr%5 else .5
    k0=math.asin(c0); iv=[(max(0,(j-rho)*pi/(2*q)),min(pi,(j+rho)*pi/(2*q))) for j in range(2*q+1)]
    U=union(iv+[(0,k0),(pi-k0,pi)])                         # in kappa; E=2cos kappa is monotone
    length=sum(2*math.cos(a)-2*math.cos(b) for a,b in U)
    if len(U)>2*q+3 or length>4*pi*rho+4*c0*c0+1e-12: bad+=1
    # kappa_1: smallest kappa>=arcsin c0 with ||2q kappa/pi||>=rho
    u=2*q*k0/pi; k1=k0 if fr(u)>=rho else (round(u)+rho)*pi/(2*q)
    if not (k1<=pi/2*c0+pi*rho/q+1e-12 and k1<=pi/6+pi/4+1e-12 and math.sin(k1)>=c0-1e-12 and fr(2*q*k1/pi)>=rho-1e-9 and fr(2*q*(pi-k1)/pi)>=rho-1e-9): bad+=1
    if k1/pi>c0/2+rho/q+1e-12: bad+=1
    mid=[(a,b) for a,b in iv if a>=k1-1e-12 and b<=pi-k1+1e-12]; rest=[(a,b) for a,b in iv if (a,b) not in mid]
    # every excluded interval is between +-2cos kappa_1 or inside the two end pieces [0,k1],[pi-k1,pi]
    if any(not(b<=k1+1e-12 or a>=pi-k1-1e-12) for a,b in rest): bad+=1
    if any(min(math.sin(a),math.sin(b))<c0-1e-9 for a,b in mid) or len(mid)>2*q-1: bad+=1
    S=2*k1/pi+sum((b-a)/pi for a,b in mid)
    if S>c0+4*rho+1e-12 or 2+2*len(mid)>6*q: bad+=1
    mx=[max(mx[0],len(U)/(2*q+3)),max(mx[1],length/(4*pi*rho+4*c0*c0)),max(mx[2],S/(c0+4*rho))]; n+=1
print("cases %d  violations %d   max of (number, length, N_0-sum)/(printed bound): %.3f %.3f %.3f"%(n,bad,*mx))
print("(d) direct count of eigenvalues, H on {1..n}, alpha=p/q+eta/q^2, A=5")
for p,q,eta in ((0,1,1e-2),(0,1,1e-3),(8,13,1e-2),(8,13,1e-3),(34,55,1e-2)):
    nn=int(min(60000,60*q/eta)); al=p/q+eta/q**2; k=np.arange(1,nn+1,dtype=np.int64); T=(k*(k-1)//2)
    phase=((T%(2*q))*p%q)/q+np.mod(T*(eta/q**2),1.0); lam=5*math.sqrt(eta/q); v=[]
    x,y=rng.random(2); V=lam*np.cos(2*pi*(y+np.mod(k*x,1)+phase)); ev=eigvalsh_tridiagonal(V,np.ones(nn-1))
    for rho,c0 in ((.02,.1),(.1,.2),(.25,.5)):
        k0=math.asin(c0); U=union([(max(0,(j-rho)*pi/(2*q)),min(pi,(j+rho)*pi/(2*q))) for j in range(2*q+1)]+[(0,k0),(pi-k0,pi)])
        inX=np.abs(ev)>2
        for a,b in U: inX|=(ev<=2*math.cos(a))&(ev>=2*math.cos(b))
        v.append("rho=%.2f c0=%.1f: %.4f <= %.4f"%(rho,c0,inX.mean(),4*rho+c0))
    print("  p/q=%d/%d eta=%.0e n=%d lambda=%.4f | "%(p,q,eta,nn,lam)+" | ".join(v),flush=True)
