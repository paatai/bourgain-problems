# Sign check of one averaging step in the coordinates of the note (P141), three modes n = 0, 1, -1, d = 1:
#   u_n = sqrt(y_n/lambda_n) e^{i theta_n},  H = sum y_n + g F,  F = int |w|^4/2 dx,  w = sum v_n u_n e^{inx},
#   theta_n' = lambda_n dH/dy_n,  y_n' = -lambda_n dH/dtheta_n,
#   chi = sum_{k != 0} g F_k/(i k.lambda) e^{ik.theta},  Phi = time-one map of chi.
# Checks: (1) the Hamiltonian ODE in (y,theta) agrees with u_n' = i dH/d(conj u_n); (2) H o Phi - (sum y + g[F]) = O(g^2);
# (3) det D Phi = 1; (4) sum y_n/lambda_n and sum n y_n/lambda_n are preserved by Phi exactly.
import itertools, math, cmath, random
import numpy as np
modes=[0,1,-1]; N=3
random.seed(5)
lam=np.array([1.3,2.7,2.1]); v=np.array([1.0,0.8,0.6])
mon=[]   # list of (coef, exponents of u, exponents of ubar)
for a,b,c,d in itertools.product(range(N),repeat=4):
    if modes[a]+modes[b]==modes[c]+modes[d]:
        mon.append((0.5*v[a]*v[b]*v[c]*v[d],(a,b),(c,d)))
def F_u(u):
    return sum(co*u[a]*u[b]*np.conj(u[c])*np.conj(u[d]) for co,(a,b),(c,d) in mon).real
def dF_ubar(u):
    r=np.zeros(N,complex)
    for co,(a,b),(c,d) in mon:
        r[c]+=co*u[a]*u[b]*np.conj(u[d]); r[d]+=co*u[a]*u[b]*np.conj(u[c])
    return r
terms={}   # k -> list of (coef, exponent vector of sqrt(y))
for co,(a,b),(c,d) in mon:
    k=[0]*N; e=[0]*N
    for j in (a,b): k[j]+=1; e[j]+=1
    for j in (c,d): k[j]-=1; e[j]+=1
    pref=co/math.sqrt(lam[a]*lam[b]*lam[c]*lam[d])
    terms.setdefault(tuple(k),[]).append((pref,tuple(e)))
def val(e,y): return math.prod(y[j]**(e[j]/2) for j in range(N))
def dval(e,y,m): return 0. if e[m]==0 else (e[m]/2)*val(e,y)/y[m]
def series(y,th,which,g):
    """value, d/dy, d/dtheta of F ('F'), of the mean ('mean') or of chi ('chi')"""
    f=0; fy=np.zeros(N,complex); ft=np.zeros(N,complex)
    for k,L in terms.items():
        zero=all(x==0 for x in k)
        if which=='mean' and not zero: continue
        if which=='chi':
            if zero: continue
            c=g/(1j*np.dot(k,lam))
        else: c=g
        ph=cmath.exp(1j*np.dot(k,th))
        for p,e in L:
            vv=val(e,y); f+=c*p*vv*ph
            for m in range(N):
                fy[m]+=c*p*dval(e,y,m)*ph; ft[m]+=c*p*vv*ph*1j*k[m]
    return complex(f).real,fy.real,ft.real
def flow_chi(y,th,g,steps=40):
    z=np.concatenate([y,th]); h=1/steps
    def X(z):
        _,fy,ft=series(z[:N],z[N:],'chi',g); return np.concatenate([-lam*ft,lam*fy])
    for _ in range(steps):
        k1=X(z);k2=X(z+h/2*k1);k3=X(z+h/2*k2);k4=X(z+h*k3); z=z+h/6*(k1+2*k2+2*k3+k4)
    return z[:N],z[N:]
def H(y,th,g): return y.sum()+series(y,th,'F',g)[0]
y=np.array([0.7,1.1,0.4]); th=np.array([0.3,2.0,4.4]); g=0.2
u=np.sqrt(y/lam)*np.exp(1j*th)
print("F in both coordinates:",F_u(u),series(y,th,'F',1.0)[0])
_,fy,ft=series(y,th,'F',g)
yd=-lam*ft; thd=lam*(1+fy)
ud=1j*(lam*u+g*dF_ubar(u))
ud2=u*(yd/(2*y)+1j*thd)
print("(1) max difference of the two vector fields:",abs(ud-ud2).max())
mx=[]
for g in (0.04,0.02,0.01,0.005):
    worst=0
    for t in range(20):
        y=np.array([random.uniform(.3,2) for _ in range(N)]); th=np.array([random.uniform(0,6.28) for _ in range(N)])
        Y,T=flow_chi(y,th,g)
        worst=max(worst,abs(H(Y,T,g)-(y.sum()+series(y,th,'mean',g)[0])))
    mx.append(worst); print("(2) g=",g," max |H o Phi - (sum y + g[F])| =",worst," /g^2 =",worst/g**2)
g=0.05; y=np.array([0.7,1.1,0.4]); th=np.array([0.3,2.0,4.4]); J=np.zeros((2*N,2*N)); h=1e-5
for j in range(2*N):
    z=np.concatenate([y,th]); zp=z.copy(); zm=z.copy(); zp[j]+=h; zm[j]-=h
    J[:,j]=(np.concatenate(flow_chi(zp[:N],zp[N:],g))-np.concatenate(flow_chi(zm[:N],zm[N:],g)))/(2*h)
print("(3) det D Phi =",np.linalg.det(J))
Y,T=flow_chi(y,th,g)
print("(4) mass and momentum before/after:",(y/lam).sum(),(Y/lam).sum(),(np.array(modes)*y/lam).sum(),(np.array(modes)*Y/lam).sum(),"  change of y:",Y-y)
