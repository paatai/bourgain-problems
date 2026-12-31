# Finite-dimensional toy of Lemma 5.2 (a), (b): signs, jumps, adjoints.
# Phase space C^n = R^{2n}; H0 diagonal; "O" = projector to low modes (smooth symbol allowed); nonlinearity N(u) = grad of real polynomial
import numpy as np
rng=np.random.default_rng(1)
n=6                                    # complex modes
lam=np.array([0.0,0.7,1.9,5.0,9.0,14.0])
Osym=np.array([1.0,1.0,0.4,0.0,0.0,0.0])   # symbol of O (smooth transition)
T=1.0; J=4; tj=np.linspace(0,T,J+1)
Nstep=8000; dt=T/Nstep; t=np.linspace(0,T,Nstep+1)
# quintic-type gradient nonlinearity in physical space with small coupling
m=16; x=2*np.pi*np.arange(m)/m; k=np.arange(-3,3)
E=np.exp(1j*np.outer(x,k))/np.sqrt(m)      # m x n , E^* E = I
lamb=lam
def ip(a,b): return np.real(np.vdot(b,a))
eps=0.6
def Fden(z): return np.abs(z)**6/6
def f(z): return np.abs(z)**4*z
def Vf(z): return 3*np.abs(z)**4
def Uf(z): return 2*np.abs(z)**2*z**2
def Nl(u): return eps*E.conj().T@f(E@u)
def DN(u,Z):
    z=E@u; Y=E@Z
    return eps*E.conj().T@(Vf(z)*Y+Uf(z)*np.conj(Y))
# "flat" nonlinearity: a different gradient nonlinearity (projected and slightly changed) : N^flat(w)=P f_2(Pw)
Pf=np.array([1,1,1,1,1,0.3])
def fb(z): return np.abs(z)**4*z+0.05*np.abs(z)**2*z
def Vfb(z): return 3*np.abs(z)**4+0.05*2*np.abs(z)**2
def Ufb(z): return 2*np.abs(z)**2*z**2+0.05*z**2
def Nb(u): return eps*Pf*(E.conj().T@fb(E@(Pf*u)))
def DNb(u,Z):
    z=E@(Pf*u); Y=E@(Pf*Z)
    return eps*Pf*(E.conj().T@(Vfb(z)*Y+Ufb(z)*np.conj(Y)))
def D3Fb(u,a,b,c,h=1e-5):
    # int D^3F^flat(Pu)[Pa,Pb,Pc] = < d/dh DNb(u+h b)a , c>
    return ip((DNb(u+h*b,a)-DNb(u-h*b,a))/(2*h),c)
S=lambda tau: np.exp(-1j*lamb*tau)
# --- integrators: iu' = lam u + N(u)  (exponential RK4 in interaction picture)
def flow(u0,rhs,ts):
    # solves i u' = lam u + rhs(t,u); returns array on ts
    U=np.zeros((len(ts),n),complex); U[0]=u0
    for i in range(len(ts)-1):
        h=ts[i+1]-ts[i]; tt=ts[i]; u=U[i]
        g=lambda tau,a: -1j*np.conj(S(tau))*rhs(tt+tau,S(tau)*a)
        k1=g(0,u);k2=g(h/2,u+h/2*k1);k3=g(h/2,u+h/2*k2);k4=g(h,u+h*k3)
        U[i+1]=S(h)*(u+h/6*(k1+2*k2+2*k3+k4))
    return U
r0=rng.normal(size=n)+1j*rng.normal(size=n); r0*=0.8
ustar=flow(r0,lambda t,u:Nl(u),t)
interp=lambda A: (lambda tt: A[int(round(tt/dt*2))//2] if abs(tt/dt-round(tt/dt))<1e-6 else 0.5*(A[int(np.floor(tt/dt))]+A[int(np.floor(tt/dt))+1]))
from scipy.interpolate import CubicSpline
def spl(A):
    cr=CubicSpline(t,A); return lambda tt: cr(tt)
# high-mode data e
e=np.zeros(n,complex); e[3:]=0.3*(rng.normal(size=3)+1j*rng.normal(size=3))
up=flow(r0+e,lambda t,u:Nl(u),t)
# backward solution Z' with source r', Z'(T)=ZT  (we allow Z'(T)!=0 -> put 0), driven by r'
rprime=(rng.normal(size=n)+1j*rng.normal(size=n))
upS=spl(up); usS=spl(ustar)
def back(us):
    # i Z' = lam Z + A_u Z + r, Z(T)=0 : integrate with reversed time  tau=T-t
    ts=t
    Z=np.zeros((Nstep+1,n),complex)
    for i in range(Nstep,0,-1):
        h=-dt; tt=t[i]; z=Z[i]
        g=lambda tau,a: -1j*np.conj(S(tau))*(DN(us(tt+tau),S(tau)*a)+rprime)
        k1=g(0,z);k2=g(h/2,z+h/2*k1);k3=g(h/2,z+h/2*k2);k4=g(h,z+h*k3)
        Z[i-1]=S(h)*(z+h/6*(k1+2*k2+2*k3+k4))
    return Z
Zp=back(upS)
# ubar: solution of (5.1) with slaved low modes: v = S e + G[N^flat(u*+v)-N^flat(u*)]
# on (t_{j-1},t_j): v solves the ODE; at t_j the O-part of the *Duhamel increment since t_{j-1}* is removed
def slaved(v0,rhs):
    V=np.zeros((Nstep+1,n),complex)     # value at t^+ (right limits), also store left limits at t_j
    left={}
    V[0]=v0
    step=Nstep//J
    a0=v0.copy(); t0=0.0
    for i in range(Nstep):
        h=dt; tt=t[i]; u=V[i]
        g=lambda tau,a: -1j*np.conj(S(tau))*rhs(tt+tau,S(tau)*a)
        k1=g(0,u);k2=g(h/2,u+h/2*k1);k3=g(h/2,u+h/2*k2);k4=g(h,u+h*k3)
        new=S(h)*(u+h/6*(k1+2*k2+2*k3+k4))
        if (i+1)%step==0:
            left[(i+1)//step]=new.copy()
            # increment since last t_j:  h_j = new - S(step*dt) V[t_{j-1}^+]
            j=(i+1)//step
            hj=new-S(step*dt)*V[(j-1)*step]
            new=new-Osym*hj
        V[i+1]=new
    return V,left
v,_=slaved(e,lambda tt,vv: Nb(usS(tt)+vv)-Nb(usS(tt)))
# piecewise smooth ubar: need spline on each interval with left limits
step=Nstep//J
def piece(V,left):
    pcs=[]
    for j in range(J):
        A=V[j*step:(j+1)*step+1].copy(); A[-1]=left[j+1]
        pcs.append(CubicSpline(t[j*step:(j+1)*step+1],A))
    def fun(tt,side=+1):
        j=min(int(np.floor(tt/(T/J)+(1e-9 if side>0 else -1e-9))),J-1); j=max(j,0)
        return pcs[j](tt)
    return fun,pcs
v,vl=slaved(e,lambda tt,vv: Nb(usS(tt)+vv)-Nb(usS(tt)))
vf,vp=piece(v,vl)
class Cur: pass
def slaved_lin(psi,vp_):
    V=np.zeros((Nstep+1,n),complex); left={}; V[0]=psi
    for i in range(Nstep):
        j=i//step; h=dt; tt=t[i]; u=V[i]
        ub=lambda s: usS(s)+vp_[j](s)
        g=lambda tau,a: -1j*np.conj(S(tau))*DNb(ub(tt+tau),S(tau)*a)
        k1=g(0,u);k2=g(h/2,u+h/2*k1);k3=g(h/2,u+h/2*k2);k4=g(h,u+h*k3)
        new=S(h)*(u+h/6*(k1+2*k2+2*k3+k4))
        if (i+1)%step==0:
            jj=(i+1)//step; left[jj]=new.copy()
            new=new-Osym*(new-S(step*dt)*V[(jj-1)*step])
        V[i+1]=new
    return V,left
psi=rng.normal(size=n)+1j*rng.normal(size=n)
ze,zl=slaved_lin(psi,vp); zf,zp=piece(ze,zl)
# time integrals by Simpson on each interval
from numpy import array
def integ(fun):       # fun(j,t)
    tot=0
    for j in range(J):
        ts=t[j*step:(j+1)*step+1]; vals=np.array([fun(j,s) for s in ts[::4]]); h=ts[4]-ts[0]
        w=np.ones(len(vals)); w[1:-1:2]=4; w[2:-1:2]=2
        tot+=h/3*np.dot(w,vals)
    return tot
ZpS=spl(Zp)
zlow=[Osym*Zp[j*step] for j in range(J+1)]     # z_j = O Z'(t_j)
Sz=lambda j,s: S(s-tj[j+1])*zlow[j+1]          # Sz(s)=S(s-t_{j+1}) z_{j+1} on [t_j,t_{j+1})
A=lambda j,s,Y: DNb(usS(s)+vp[j](s),Y)
P=-integ(lambda j,s: ip(Sz(j,s),A(j,s,zp[j](s))))
main=integ(lambda j,s: ip(DN(upS(s),ZpS(s))-A(j,s,ZpS(s)),zp[j](s)))
r_term=integ(lambda j,s: ip(rprime,zp[j](s)))
bd=ip(1j*Zp[0],psi)
print('Lemma 5.2(a):  P_psi =',P,'  rhs = <<(A_u'+"'"+'-A)Z,zeta>> + <<r,zeta>> + <iZ(0),psi> =',main+r_term+bd,'  diff',P-(main+r_term+bd))
# --- (b): derivative of P in direction e' : finite difference versus formula
def Pof(ee,zl_=zlow):
    v_,vl_=slaved(ee,lambda tt,vv: Nb(usS(tt)+vv)-Nb(usS(tt)))
    _,vp_=piece(v_,vl_)
    ze_,zl2=slaved_lin(psi,vp_); _,zp_=piece(ze_,zl2)
    return -integ(lambda j,s: ip(Sz(j,s),DNb(usS(s)+vp_[j](s),zp_[j](s))))
ep=np.zeros(n,complex); ep[3:]=rng.normal(size=3)+1j*rng.normal(size=3)
hh=1e-3
fd=(Pof(e+hh*ep)-Pof(e-hh*ep))/(2*hh)
xi,xil=slaved_lin(ep,vp); _,xp=piece(xi,xil)
# Z-tilde = (1-G^*A)^{-1} Sz : backward, on (t_{j-1},t_j): i Y'=lam Y + A Y ; at t_j from the right to the left:
# G^*H = D^* pi^2 H + K^* H ; low part restarts from 0 at each t_j (from the right end), high part from T
Yp=[None]*J
Yright=np.zeros(n,complex)            # accumulated (1-O)-Duhamel part at t_{j+1}^+  : value of D^*(pi1^2 A Y) at t_{j+1}
acc=np.zeros(n,complex)
for j in range(J-1,-1,-1):
    N0=step; ts=t[j*step:(j+1)*step+1]
    Y=np.zeros((N0+1,n),complex)
    # at s=t_{j+1}^-: Y = D^*(...)(t_{j+1}) + 0 + z_{j+1}
    Y[-1]=acc+zlow[j+1]
    for i in range(N0,0,-1):
        h=-dt; tt=ts[i]; z=Y[i]
        g=lambda tau,a: -1j*np.conj(S(tau))*A(j,tt+tau,S(tau)*a)
        k1=g(0,z);k2=g(h/2,z+h/2*k1);k3=g(h/2,z+h/2*k2);k4=g(h,z+h*k3)
        Y[i-1]=S(h)*(z+h/6*(k1+2*k2+2*k3+k4))
    Yp[j]=CubicSpline(ts,Y)
    # Duhamel increment on this interval (backward): inc = Y(t_j) - S(t_j-t_{j+1}) Y(t_{j+1}^-)
    inc=Y[0]-S(-step*dt)*Y[-1]
    acc=S(-step*dt)*acc+(1-Osym)*inc
form=-integ(lambda j,s: D3Fb(usS(s)+vp[j](s),Yp[j](s),xp[j](s),zp[j](s)))
print('Lemma 5.2(b):  finite difference',fd,'  formula',form,'  diff',fd-form)
