# Sections 2 and 3 of the paper as printed: own numerical test of every formula (floating point, evidence only).
# Written from the printed text (frozen tex), not from the programs of the author.
import numpy as np, sys
from math import gcd
rng=np.random.default_rng(5)
e=lambda t: np.exp(2j*np.pi*np.asarray(t))
def dT(x): return np.abs(x-np.round(x))
S3=np.diag([1.0,-1.0]).astype(complex)
D=lambda c: np.diag([np.exp(1j*c),np.exp(-1j*c)])
worst={}
def rec(k,v): worst[k]=max(worst.get(k,0.0),float(v))

def setup(p,q,eps,A,rho_target,k0,xs,ys,tau):
    varrho=rho_target; kk=k0; kappa=np.pi*(kk+varrho)/q
    lam=A*np.sqrt(q*eps); s=A/(2*np.sin(kappa)); ell=1/(q*eps); alpha=p/q+eps
    return dict(p=p,q=q,eps=eps,A=A,varrho=varrho,kk=kk,kappa=kappa,lam=lam,s=s,ell=ell,x=xs,y=ys,tau=tau,E=2*np.cos(kappa),th=kappa/np.pi)

def theta_n(P,n):   # exact splitting of the quadratic phase, n small enough for double precision
    n=np.asarray(n,dtype=np.int64); t=(n*(n-1)//2)
    return P['y']+np.mod(n*P['x'],1)+np.mod((t%P['q'])*P['p'],P['q'])/P['q']+t*P['eps']
def beta(P,j):
    q,p=P['q'],P['p']; n=np.arange(q); return np.sum(e(p*n*(n-q)/(2*q)-n*j/q))/q
def cK(P,K): return 0.5-(P['xi']+K)/(P['q']*P['eps'])
def J(q): return [j for j in range(-q,q+1) if -q/2<j<=q/2]
def psi(P,K,j,n): return P['eps']/2*(n-cK(P,K))**2+n*j/P['q']
def b(P,j): return np.angle(P['be'][j%P['q']])
def Gam(P,K): return 2*np.pi*(P['y']-P['eps']/2*cK(P,K)**2)+b(P,K)
def V(P,n): return P['lam']*np.cos(2*np.pi*theta_n(P,n)+1j*P['tau'])
def W(P,n):
    v=V(P,n)/(2*np.sin(P['kappa'])); return 1j*v*np.array([[1,e(-P['th']*n)],[-e(P['th']*n),-1]])

for (p,q) in [(0,1),(1,2),(1,3),(2,5),(3,8),(5,7)]:
    for trial in range(3):
        eps=1e-5; A=3.0; kk=int(rng.integers(0,q)); varrho=rng.uniform(0.1,0.4); tau=rng.uniform(-1,1)
        P=setup(p,q,eps,A,varrho,kk,rng.uniform(),rng.uniform(),tau); P['xi']=q*P['x']+(q-1)*p/2
        P['be']={j:beta(P,j) for j in range(q)}
        # l*L_* = s^2/4
        rec('ell L_* = s^2/4',abs(P['ell']*P['lam']**2/(4*(4-P['E']**2))-P['s']**2/4)/P['s']**2)
        # periodicity of beta, modulus, (2.5), (2.6)
        for j in range(-q,2*q):
            rec('beta periodic',abs(beta(P,j)-P['be'][j%q])); rec('|beta|=q^-1/2',abs(abs(beta(P,j))-q**-.5))
            for r in range(-2,3): rec('(2.5) beta shift',abs(beta(P,j-p*r)-beta(P,j)*e(r*j/q-p*r*(r-q)/(2*q))))
        r=[r for r in range(q) if (p*r-kk)%q==0][0]
        for j in range(q):
            d=b(P,j+kk)+b(P,j-kk)-2*b(P,j)+2*np.pi*r*kk/q; rec('(2.6) second difference',abs(np.exp(1j*d)-1))
        # Fourier inversion and (2.4)
        n=rng.integers(-300,300,40)
        lhs=e(n*P['x']+(n*(n-1)//2)*p/q); rhs=sum(P['be'][j]*e(n*(P['xi']+j)/q) for j in range(q)); rec('Fourier inversion',np.max(np.abs(lhs-rhs)))
        for K in (0,1,-2):
            lhs=e(theta_n(P,n)); rhs=e(P['y']-eps/2*cK(P,K)**2)*sum(P['be'][(K+j)%q]*e(psi(P,K,j,n)) for j in J(q)); rec('(2.4) chirps',np.max(np.abs(lhs-rhs)))
            zK=Gam(P,K)+1j*tau
            vn=V(P,n)/(2*np.sin(P['kappa'])); rhs=P['s']*np.sqrt(eps)/2*sum(np.exp(1j*sg*(zK+b(P,K+j)-b(P,K)))*e(sg*psi(P,K,j,n)) for j in J(q) for sg in (1,-1)); rec('(2.7) v_n',np.max(np.abs(vn-rhs))/np.max(np.abs(vn)))
            # (2.10): z_K^+ + z_K^- = 2 z_K + chi', chi' independent of K,x,y,tau
            ck=cK(P,K); zp=zK+b(P,K-kk)-b(P,K)+2*np.pi*P['varrho']/q*ck-np.pi*P['varrho']**2*P['ell']/q; zm=zK+b(P,K+kk)-b(P,K)-2*np.pi*P['varrho']/q*ck-np.pi*P['varrho']**2*P['ell']/q
            chi=-2*np.pi*r*kk/q-2*np.pi*P['varrho']**2*P['ell']/q; rec('(2.10) phase sum',abs(np.exp(1j*(zp+zm-2*zK-chi))-1))
            # phases at n_+, n_-
            jp=[j for j in J(q) if (j+kk)%q==0][0]; jm=[j for j in J(q) if (j-kk)%q==0][0]
            nplus=ck-P['varrho']*P['ell']; nminus=ck+P['varrho']*P['ell']
            m=np.round(ck)+rng.integers(-200,200,20)
            rec('phase at n_+',np.max(np.abs(e(psi(P,K,jp,m)+P['th']*m)-e(eps/2*(m-nplus)**2+P['varrho']/q*ck-P['varrho']**2*P['ell']/(2*q)))))
            rec('phase at n_-',np.max(np.abs(e(psi(P,K,jm,m)-P['th']*m)-e(eps/2*(m-nminus)**2-P['varrho']/q*ck-P['varrho']**2*P['ell']/(2*q)))))
        # interaction picture (2.3)
        ps=[1.0+0j,0.3-0.2j]  # psi(0), psi(1)
        for m in range(1,60): ps.append((P['E']-V(P,m))*ps[m]-ps[m-1])
        def u(m): return np.linalg.solve(np.array([[np.exp(1j*P['kappa']*m),np.exp(-1j*P['kappa']*m)],[np.exp(1j*P['kappa']*(m+1)),np.exp(-1j*P['kappa']*(m+1))]]),np.array([ps[m],ps[m+1]]))
        for m in range(1,58): rec('(2.3) W_n',np.max(np.abs(u(m)-(np.eye(2)+W(P,m))@u(m-1)))/np.max(np.abs(u(m)))); 
        rec('det(1+W)=1',abs(np.linalg.det(np.eye(2)+W(P,17))-1))
        # list of resonances: near n_bullet the only terms with small ||phi-dot|| are the printed ones; (2.8)
        ck=cK(P,0)
        for (pt,name) in ((ck-P['varrho']*P['ell'],'+'),(ck,'0'),(ck+P['varrho']*P['ell'],'-')):
            m=np.round(pt)+1; om=eps*(m-0.5-ck); res=[]
            for j in J(q):
                for sg in (1,-1):
                    for vs in (0,-1,1):
                        f=sg*(om+j/q)+vs*(kk+P['varrho'])/q
                        if dT(f)<20*eps: res.append((j,sg,vs))
            jp=[j for j in J(q) if (j+kk)%q==0][0]; jm=[j for j in J(q) if (j-kk)%q==0][0]
            exp_={'+':{(jp,1,1),(jp,-1,-1)},'0':{(0,1,0),(0,-1,0)},'-':{(jm,1,-1),(jm,-1,1)}}[name]
            if set(res)!=exp_: print('RESONANCE LIST DIFFERS',p,q,kk,varrho,name,res,exp_)
        rho=2*min(P['varrho'],0.5-P['varrho'])
        mm=np.arange(int(np.ceil(ck-P['ell']/2+1e-9)),int(np.floor(ck+P['ell']/2))+1); rr=np.minimum.reduce([np.abs(mm-ck),np.abs(mm-ck-P['varrho']*P['ell']),np.abs(mm-ck+P['varrho']*P['ell'])])
        sel=rr>=eps**-.5; worst_ratio=1e9
        for j in J(q):
            for sg in (1,-1):
                for vs in (0,-1,1):
                    f=sg*(eps*(mm-0.5-ck)+j/q)+vs*(kk+P['varrho'])/q; worst_ratio=min(worst_ratio,np.min((dT(f)/(eps*rr))[sel]))
        rec('(2.8): (rho/5)/min ratio  (must be <1)',rho/5/worst_ratio)
for k,v in worst.items(): print('%-45s max error %.2e'%(k,v))
