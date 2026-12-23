# predictions for odd/even data, q=3, J=1 (second order of the cubic normal form: h_6=-(lam^2/2) sum_{a!=b} I_a^2 I_b/(a-b)^2)
import sys, math
lam,mu,rho=map(float,sys.argv[1:4]); x=list(map(int,sys.argv[4:7])); m0,m1=map(int,sys.argv[7:9]); g_coef=312.0
X=x+[-t for t in x]
def om(n,I):
    s=0.0
    for b,Ib in I.items():
        if b!=n: s+=2*I.get(n,0.0)*Ib/(n-b)**2+Ib*Ib/(n-b)**2
    return -(lam**2/2)*s
def F(nu):
    I={t:rho**2 for t in X}
    I[x[1]]=I[-x[1]]=rho**2*(1+nu)
    w=lambda n: lam*(2*sum(I.values())-I.get(n,0.0))+om(n,I)
    return w(m1)-w(m0)+2*w(x[0])-w(x[1])-w(x[2])
g=g_coef*mu*rho**6
# tuned nu by bisection / Newton
nu=0.0
for _ in range(50): nu-=F(nu)/(lam*rho**2)
print('F(0)=%.4e  g=%.4e  F/2g=%.3f  tuned nu=%.6f'%(F(0),g,F(0)/2/g,nu))
for v in [0.0,nu,2*nu]:
    f=F(v); r=math.sqrt(4*g*g+f*f); print('nu=%.6f  max|u_m1|/eta=%.4f at t=%.1f'%(v,2*g/r,math.pi/r))
