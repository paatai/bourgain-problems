# Audit of CONSTRUCTOR-2-edges.md: numerical test of formulas (3.3)-(3.8), Lemma 1 (algebra), (6.2), (6.4), Lemma 5 (commutator).
# Nothing from the author's programs is used.
import numpy as np
rng=np.random.default_rng(1)
e=lambda t: np.exp(2j*np.pi*t)
def smooth(t):            # smooth step 0 -> 1 on [0,1]
    t=np.clip(t,0,1); a=np.where(t>0,np.exp(-1/np.maximum(t,1e-300)),0); b=np.where(t<1,np.exp(-1/np.maximum(1-t,1e-300)),0); return a/(a+b)
vth=lambda s: 1-smooth(np.abs(s)-1)      # 1 on [-1,1], support [-2,2]
def data(p,q,eta,mu,x,y,K,tau):
    eps=eta/q**2; al=p/q+eps; lam=np.pi*mu*np.sqrt(q)*eps
    xi=q*x+(q-1)*p/2; m=np.arange(q)
    u=e(m*x+((m*(m-1)//2*p)%q)/q)
    b=lambda k: np.sum(u*e(-m*(xi+k)/q))/q
    cK=0.5-(xi+K)/(q*eps); return eps,al,lam,b,cK
out=[]
for (p,q) in [(0,1),(1,2),(1,3),(2,5),(5,13),(34,89),(100,317)]:
  for eta in (1e-2,1e-3):
    mu=4.0; x,y=rng.random(2); tau=0.37; K=int(rng.integers(-5,5))
    eps,al,lam,b,cK=data(p,q,eta,mu,x,y,K,tau)
    ell=1/(q*eps); J=np.arange(-((q-1)//2) if q%2 else -(q//2)+1,q//2+1); assert len(J)==q
    n0=int(np.floor(cK)); R=int(0.75*ell)
    # sample: whole range if small, otherwise blocks of length 4q+... around several places
    if 2*R<400000: blocks=[np.arange(n0-R,n0+R+1)]
    else:
        L=6*q+2000; blocks=[np.arange(c,c+L) for c in (n0-R,n0-int(0.5*ell),n0-int(3*S0) if False else n0-L//2,n0+int(0.3*ell),n0+R-L)]
    beta=np.array([b(K+j) for j in J]); err_beta=np.max(np.abs(np.abs(beta)-q**-0.5))
    S=eta**-0.25
    gam=e(y-eps*cK**2/2)
    LamT=lambda X: lam/2*(np.exp(-tau)*gam*X+np.exp(tau)*np.conj(gam*X))
    r=dict(e33=0,e34=0,e37=0,Q=0,g=0,P2=0,PP2=0,w=0,B=0)
    for n in blocks:
        nn=np.append(n,n[-1]+1)                      # one more point for P(n+1)
        # exact phases: theta_n = y + n x + n(n-1)/2 (p/q+eps)
        N=nn.astype(object); tr=np.array([ (int(v)*(int(v)-1)//2*p)%q for v in nn])/q
        th=y+nn*x+tr+nn*(nn-1.0)/2*eps
        d=nn-cK
        psi=lambda j: eps/2*d**2+((nn*j)%q)/q
        s=np.zeros(len(nn),complex); P=np.zeros(len(nn),complex)
        for j,bj in zip(J,beta):
            f=e(psi(j)); s+=bj*f
            if j!=0:
                om=eps*(d+0.5)+j/q                   # psi_j(n+1)-psi_j(n)
                P+=bj*f/(e(om)-1)
        r['e33']=max(r['e33'],np.max(np.abs(e(th)-gam*s)))
        V=lam*np.cos(2*np.pi*th+1j*tau); sn=np.sqrt(np.pi*eps)*d
        b0=beta[list(J).index(0)]; phK=np.angle(gam*b0)
        VK=LamT(b0*e(psi(0))); r['e34']=max(r['e34'],np.max(np.abs(VK-np.pi*eps*mu*np.cos(sn**2+phK+1j*tau)))/eps)
        nz=[ (j,bj) for j,bj in zip(J,beta) if j!=0]
        sj=s-b0*e(psi(0)); Q=(P[1:]-P[:-1])-sj[:-1]
        r['Q']=max(r['Q'],np.max(np.abs(Q))/(q**1.5*eps))
        c2=np.convolve(np.abs(P)**2,np.ones(q),'valid'); r['P2']=max(r['P2'],np.max(c2)/q**2)
        om0=eps*(d+0.5); a0=np.zeros(len(nn),complex); far=np.abs(sn)>=S-np.sqrt(np.pi*eps); a0[far]=1/(e(om0[far])-1)
        cP=LamT(P+(1-vth(sn/S))*b0*a0*e(psi(0)))
        g=V[:-1]-(cP[1:]-cP[:-1])
        bd=eps*((np.abs(sn[:-1])<=2*S)+eta+S**-2)
        r['g']=max(r['g'],np.max(np.abs(g)/bd))
        c3=np.convolve(np.abs(cP)**2,np.ones(q),'valid'); r['PP2']=max(r['PP2'],np.max(c3)/(q*eps*(eta+S**-2)))
        # Lemma 1: w(n)=(1+B_n)w(n-1) with a random solution
        k=0.7; a=k*np.sqrt(np.pi*eps); G=a*a+g
        M=min(len(n)-2,20000); ph=np.zeros(M+2,complex); ph[0]=1; ph[1]=1+0.3j*a
        for i in range(1,M+1): ph[i+1]=2*ph[i]-ph[i-1]+(V[i]+a*a)*ph[i]
        Dp=ph[1:]-ph[:-1]; i=np.arange(1,M)
        Z=Dp-cP[1:M+2]*ph[1:]; w=np.array([a*ph[1:],Z])     # w(n), index n = 0..M
        pp=cP[i+1]; Gi=G[i]
        B=np.array([[Gi+pp,a+0*Gi],[(Gi-pp*Gi-pp**2)/a,-pp]])
        lhs=w[:,i]; rhs=w[:,i-1]+np.einsum('abn,bn->an',B,w[:,i-1])
        r['w']=max(r['w'],np.max(np.abs(lhs-rhs)/np.max(np.abs(w[:,i]),axis=0)))
        Bp=B-a*np.array([[0,1],[1,0]])[:,:,None]; nb=np.linalg.norm(Bp.transpose(2,0,1),2,axis=(1,2)); 
        r['B']=max(r['B'],np.max(nb/(eps+np.abs(g[i])/np.sqrt(eps)+np.abs(pp)+np.abs(pp)**2/np.sqrt(eps))))
    print(f"p/q={p}/{q} eta={eta:g}: | |beta|-q^-1/2 | {err_beta:.1e}; (3.3) {r['e33']:.1e}; (3.4)/eps {r['e34']:.1e}; |Q|/(q^1.5 eps) {r['Q']:.2f}; block|P|^2/q^2 {r['P2']:.3f}; |g|/bound {r['g']:.2f}; block|calP|^2/bound {r['PP2']:.2f}; Lemma 1 recursion {r['w']:.1e}; ||B'||/bound {r['B']:.2f}")
# (6.2), (6.4), Lemma 5
N=400
for t in range(3):
    f=np.zeros(N,complex); f[50:350]=rng.normal(size=300)+1j*rng.normal(size=300)
    rho=rng.normal()*0.3; vt=rng.random(N); chi=rng.random(N)
    Lr=lambda f: 2*f-np.exp(-rho)*np.roll(f,-1)-np.exp(rho)*np.roll(f,1)
    D=lambda f: np.roll(f,-1)-f
    ip=lambda a,b: np.vdot(a,b)            # <a,b>=sum conj(a) b ; the real parts below do not depend on the convention
    l=ip(f,Lr(f)).real; r_=np.cosh(rho)*np.sum(np.abs(D(f))**2)-2*(np.cosh(rho)-1)*np.sum(np.abs(f)**2)
    l4=ip(vt**2*f,Lr(f)).real; r4=ip(vt*f,Lr(vt*f)).real-np.sum((np.roll(f,-1)*np.conj(f)).real*D(vt)*(np.exp(rho)*np.roll(vt,-1)-np.exp(-rho)*vt))
    c=Lr(chi*f)-chi*Lr(f); Dc=D(chi); Df=D(f)
    c2=-np.exp(-rho)*Dc*Df-np.exp(rho)*np.roll(Dc,1)*np.roll(Df,1)+(np.exp(rho)*np.roll(Dc,1)-np.exp(-rho)*Dc)*f
    print('(6.2)',abs(l-r_)/abs(l),' (6.4)',abs(l4-r4)/abs(l4),' commutator',np.max(np.abs(c-c2)))
