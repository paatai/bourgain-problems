# Checks every displayed formula of CHANGES.md, Change 3 ((S.1)-(S.8), N(m,t), the two symmetries), typed in from the text and not from cert4d.py. NOT part of the proof.
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(11); mx=lambda *v: max(float(np.max(np.abs(x))) for x in v)
n=20000
g=np.abs(rng.normal(size=n))+.05; a,b,c,d,e,h=rng.normal(size=(6,n)); k=-a/g
# (S.1) from 3.2 with f=0
gp,ap,bp,cp,dp=b,c+2*k*b,d-2*k*a,e+3*k*d,h-3*k*c
X2,Y2,X3,Y3,X4,Y4=2*a,2*b,4*c,4*d+g,8*(e+a),8*h+4*b
r1=mx(gp-Y2/2,2*ap-(X3/2-X2*Y2/g),2*bp-((Y3-g)/2+X2**2/g),4*cp-((X4-X2)/2-1.5*X2*Y3/g),4*dp+gp-((Y4-Y2)/2+1.5*X2*X3/g))
print('S.1',r1)
# (S.2) trig identities
t=np.linspace(0,2*np.pi,1001); C,S=np.cos(t),np.sin(t); D=lambda p,q:(1j)**(p+q)*C**p*S**q
print('S.2',mx(abs(2*D(2,0)-(-1-np.cos(2*t))),abs(2*D(1,1)+np.sin(2*t)),abs(4*D(3,0)-(-3j*C-1j*np.cos(3*t))),abs(4*D(2,1)+D(0,1)+1j*np.sin(3*t)),abs(8*(D(4,0)+D(2,0))-(-1+np.cos(4*t))),abs(8*D(3,1)+4*D(1,1)-np.sin(4*t))))
# phi_2 original and (S.6)
def phi2(g,a,b,c,d):
    Q=3*(g+2*d)**2+3*d**2+36*a**2+4*b**2+48*c**2; return 2*(5*(a*b+c*d)-c*np.sqrt(Q))/Q
q=12*(g+Y3)**2+3*(g-Y3)**2+144*X2**2+16*Y2**2+48*X3**2; s=np.sqrt(q); B=40*X2*Y2+10*X3*(Y3-g)
print('S.6',mx(phi2(g,a,b,c,d)-(B-2*X3*s)/q), 'min q/|J|^2',(q/(g**2+X2**2+Y2**2+X3**2+Y3**2)).min())
# (S.3),(S.8) against complex step
eps=1e-30; dphi=phi2(g+1j*eps*gp,a+1j*eps*ap,b+1j*eps*bp,c+1j*eps*cp,d+1j*eps*dp).imag/eps
v=(g*Y2,g*X3-2*X2*Y2,g*(Y3-g)+2*X2**2,-X2*(g+3*Y3),3*X2*X3-g*Y2)
F=B/q-X3/s; DB=40*(v[1]*Y2+X2*v[2])+10*(v[3]*(Y3-g)+X3*(v[4]-v[0])); Dq=24*(g+Y3)*(v[0]+v[4])+6*(g-Y3)*(v[0]-v[4])+288*X2*v[1]+32*Y2*v[2]+96*X3*v[3]
M=-X2+(DB-2*s*v[3]-F*Dq)/q; P=g*(10*(Y3-g)-2*s-96*F*X3)/q; R=g*(10*X3-F*(18*g+30*Y3))/q
lhs=k+dphi; rhs=(M+P*X4+R*Y4)/(2*g); print('S.3/S.8 rel',mx((lhs-rhs)/(1+abs(lhs))))
# N formula
I=lambda x:5*x/16+15*np.sin(2*x)/64+3*np.sin(4*x)/64+np.sin(6*x)/192
def N(m,t): x=np.arctan2(abs(m),t); return 2*abs(m)*I(x)+t/3*np.cos(x)**6
er=0
for m,tt in rng.uniform(0,2,(40,2)):
    z=-np.arctan2(m,tt); fn=lambda w:np.cos(w)**5*abs(m*np.cos(w)+tt*np.sin(w)); er=max(er,abs(quad(fn,-np.pi/2,z,epsabs=1e-13)[0]+quad(fn,z,np.pi/2,epsabs=1e-13)[0]-N(m,tt)))
print('N',er)
# (S.5) by Monte Carlo over the four angles, and symmetry test on the whole p1 range
def V(th,ch,p1,p2):
    g=np.cos(th);x2=np.sin(th)*np.cos(ch)*np.cos(p1);y2=np.sin(th)*np.cos(ch)*np.sin(p1);x3=np.sin(th)*np.sin(ch)*np.cos(p2);y3=np.sin(th)*np.sin(ch)*np.sin(p2)
    v=(g*y2,g*x3-2*x2*y2,g*(y3-g)+2*x2**2,-x2*(g+3*y3),3*x2*x3-g*y2);q=12*(g+y3)**2+3*(g-y3)**2+144*x2**2+16*y2**2+48*x3**2;s=np.sqrt(q);B=40*x2*y2+10*x3*(y3-g);F=B/q-x3/s
    DB=40*(v[1]*y2+x2*v[2])+10*(v[3]*(y3-g)+x3*(v[4]-v[0]));Dq=24*(g+y3)*(v[0]+v[4])+6*(g-y3)*(v[0]-v[4])+288*x2*v[1]+32*y2*v[2]+96*x3*v[3]
    return -x2+(DB-2*s*v[3]-F*Dq)/q,g*(10*(y3-g)-2*s-96*F*x3)/q,g*(10*x3-F*(18*g+30*y3))/q
from scipy.stats import qmc
u=qmc.Sobol(4,seed=1).random_base2(22); th,ch,p1,p2=u[:,0]*np.pi/2,u[:,1]*np.pi/2,u[:,2]*np.pi/2,u[:,3]*2*np.pi
w=np.cos(th)*np.sin(th)**3*np.sin(ch)*np.cos(ch); con=24/(np.sqrt(2)*np.pi**3); vol=(np.pi/2)**3*2*np.pi
M,P,R=V(th,ch,p1,p2); print('S.5 phi_2',con*vol*np.mean(w*N(M,np.hypot(P,R))))
print('S.5 phi=0',con*vol*np.mean(w*5*np.pi/16*np.sin(th)*np.cos(ch)*np.cos(p1)),1/np.sqrt(2)/np.pi)
M1,P1,R1=V(th,ch,p1+np.pi,p2); M2,P2,R2=V(th,ch,-p1,np.pi-p2); print('symmetries',mx(M1+M,P1-P,R1-R,M2-M,P2-P,R2+R))
print('sums rounding',(24832+16129)*2.0**-53, 97*256,127*127)
