"""Numerical check of the parts of the paper that are new against the audited text: Sections 2.3 and 2.4 (Gauss sums, primitives, Lemma osc, Lemma far)
with random p/q, x, y, tau, eps, eta<=1/32.  Exact phases with Fractions where it matters is not needed: q<=400, |n| moderate."""
import numpy as np, math, random
from math import gcd
rng=np.random.default_rng(5); random.seed(5)
e=lambda t: np.exp(2j*np.pi*t)
mx=dict(expansion=0,beta=0,aj=0,daj=0,om=0,minus=1e9,Q=0,block=0,a0=0,da0=0,om0lo=1e9,om0hi=0,DP=0,VK=0,osc=0,far=0,g_far=0,g_near=0,prim_block=0)
for trial in range(160):
    q=random.choice([1,2,3,4,5,7,8,12,16,25,36,49,64,97,128,200]); p=random.choice([a for a in range(1,q+1) if gcd(a,q)==1])
    eta=10**random.uniform(-3.2,math.log10(1/32)); eps=eta/q**2; al=p/q+eps; mu=random.uniform(0.2,5); lam=np.pi*mu*math.sqrt(q)*eps
    x,y=rng.random(2); tau=random.uniform(-1,1); l=1/(q*eps)
    xi=q*x+(q-1)/2*p
    beta=np.array([np.mean([e(n*x+n*(n-1)*p/(2*q))*e(-n*(xi+j)/q) for n in range(q)]) for j in range(q)])
    mx['beta']=max(mx['beta'],abs(np.abs(beta)*math.sqrt(q)-1).max())
    K=-round(xi)+random.randint(-3,3)   # c_K within a few cells of 0, so that n^2 does not overflow
    cK=0.5-(xi+K)/(q*eps); J=[j for j in range(-q,q+1) if -q/2<j<=q/2]; assert len(J)==q
    # window W_K, thinned if long
    R=0.75*l+q; lo=math.ceil(cK-R); hi=math.floor(cK+R); 
    if hi-lo>60000: 
        c=random.choice([lo,hi-60000,int(cK)-30000]); n=np.arange(max(lo,c),min(hi,c+60000)+1)
    else: n=np.arange(lo,hi+1)
    u=n-cK
    th=y+n*x+(n*(n-1)//2 % (q*2))*0  # exact splitting: n(n-1)/2*alpha = n(n-1)/2 * p/q + n(n-1)/2*eps
    ph=(y+ (n*x)%1 + ((n*(n-1)//2)%q)*p/q + n*(n-1)/2*eps)%1
    gam=e((y-eps/2*cK**2)%1)
    psi=lambda j: (eps/2*u**2+((n%q)*j)/q)
    S=sum(beta[(K+j)%q]*e(psi(j)) for j in J)
    acc=max(1e-9, 1e-15*np.abs(n).max()**2*eps*50+1e-15*np.abs(n).max()*20)
    mx['expansion']=max(mx['expansion'],np.abs(e(ph)-gam*S).max())
    Lam=lambda X: lam/2*(math.exp(-tau)*gam*X+math.exp(tau)*np.conj(gam*X))
    # a_j
    P=np.zeros(len(n),complex); Q=np.zeros(len(n)-1,complex)
    for j in J:
        if j==0: continue
        om=eps*(u+.5)+j/q
        mx['om']=max(mx['om'],(np.abs(eps*(u+.5)).max())*8*q/7); mx['minus']=min(mx['minus'],((1-np.abs(om))*8*q/abs(j)).min(),(np.abs(om)*8*q/abs(j)).min())
        a=1/(e(om)-1); mx['aj']=max(mx['aj'],np.abs(a).max()*abs(j)/(2*q)); mx['daj']=max(mx['daj'],np.abs(np.diff(a)).max()*j*j/(8*np.pi*eps*q*q))
        P+=beta[(K+j)%q]*a*e(psi(j)); Q+=beta[(K+j)%q]*np.diff(a)*e(psi(j))[1:]
    if q>1:
        S1=sum(beta[(K+j)%q]*e(psi(j)) for j in J if j!=0)
        mx['DP']=max(mx['DP'],np.abs(np.diff(P)-Q-S1[:-1]).max()/q); mx['Q']=max(mx['Q'],np.abs(Q).max()/(q**1.5*eps))
        c=np.concatenate([[0],np.cumsum(np.abs(P)**2)]); mx['block']=max(mx['block'],(c[q:]-c[:-q]).max()/q**2)
    # V_K
    s=np.sqrt(np.pi*eps)*u; V0=Lam(beta[K%q]*e(psi(0))); phi=np.angle(gam*beta[K%q]); mx['VK']=max(mx['VK'],np.abs(V0-np.pi*eps*mu*np.cos(s**2+phi+1j*tau)).max()/(np.pi*eps*mu))
    # a_0
    if eps<1/2000:
        for SS in (1,2,5):
            m=(np.abs(s)>=SS-np.sqrt(np.pi*eps))&(np.abs(u)<=.75*l+1)
            if m.sum()>3:
                om0=eps*(u+.5); a0=np.where(m,1/(np.where(m,e(om0)-1,1)),0)
                mx['a0']=max(mx['a0'],np.abs(a0[m]).max()*SS*np.sqrt(eps)); mx['om0lo']=min(mx['om0lo'],(np.abs(om0[m])/(SS*np.sqrt(eps)/2)).min()); mx['om0hi']=max(mx['om0hi'],np.abs(om0[m]).max()*8/7)
                mm=m[:-1]&m[1:]; mx['da0']=max(mx['da0'],np.abs(np.diff(a0))[mm].max()*SS**2)
    # primitive with cut-off S, (eq:prim) and (eq:primblock)
    if eps<1/2000:
        for SS in (1,2,4):
            t=np.clip(2-np.abs(s)/SS,0,1); cut=1-t*t*(3-2*t); den=e(eps*(u+.5))-1; a0=np.where(cut>0,1/np.where(np.abs(den)>0,den,1),0)
            PK=Lam(P+cut*beta[K%q]*a0*e(psi(0))); Vt=Lam(S); g0=Vt[:-1]-np.diff(PK); ok=np.abs(u[:-1])<=.75*l
            near=np.abs(s[:-1])<=2*SS
            if (ok&~near).any(): mx['g_far']=max(mx['g_far'],np.abs(g0[ok&~near]).max()/(eps*(eta+SS**-2))/mu)
            if (ok&near).any(): mx['g_near']=max(mx['g_near'],np.abs(g0[ok&near]).max()/eps/mu)
            c=np.concatenate([[0],np.cumsum(np.where(np.abs(u)<=.75*l,np.abs(PK)**2,0))]); mx['prim_block']=max(mx['prim_block'],(c[q:]-c[:-q]).max()/(q*eps*(eta+SS**-2))/mu**2)
    # quadratic forms: Lemma osc and Lemma far, random smooth and rough test functions
    z=np.clip((0.75-np.abs(u)/l)/(0.75-2/3),0,1); z=z*z*(3-2*z)
    Vp=Lam(S)-V0
    for it in range(4):
        w=10**random.uniform(0,2.3); cc=random.uniform(n[0],n[-1]); k1,k2=[random.choice([0,random.uniform(-.5,.5),random.choice(J)/q+eps*(cc-cK)]) for _ in range(2)]
        f=np.exp(-((n-cc)/w)**2)*e(k1*(n-cc)); g=np.exp(-((n-cc)/w)**2)*e(k2*(n-cc))
        N=lambda h: math.sqrt((np.abs(np.diff(h))**2).sum())+math.sqrt(eps)*np.linalg.norm(h)
        if q>1: mx['osc']=max(mx['osc'],abs((z*Vp*f*g).sum())/(math.sqrt(eta)*N(f)*N(g))/mu)
        RR=random.choice([1,2,4,8]); h=f*np.clip(np.abs(s)/RR-1,0,1)   # support |s|>=RR
        if np.linalg.norm(h)>1e-3: mx['far']=max(mx['far'],abs((z*V0*np.abs(h)**2).sum())*RR/((np.abs(np.diff(h))**2).sum()+eps*np.linalg.norm(h)**2)/mu)
for k,v in mx.items(): print('%-12s %s'%(k,v))
