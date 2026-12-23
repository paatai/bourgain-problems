# Independent symbolic check of Lemma 3 and Lemma 4 (all identities), sympy
import sympy as sp
s,ph,mu,k,nu=sp.symbols('s varphi mu k nu',positive=True)
th=s**2+ph
v=mu*sp.cos(th)
w=mu*sp.sin(th)/(2*s)-mu*sp.cos(th)/(4*s**3)+mu**2*sp.sin(2*th)/(32*s**3)
m=(-mu*sp.cos(th)/4+mu**2*sp.sin(2*th)/32)/s**3
r=(sp.Rational(3,4)*mu*sp.cos(th)-sp.Rational(7,32)*mu**2*sp.sin(2*th)+mu**3/32*sp.sin(th)*sp.sin(2*th))/s**4+m**2
print('Lemma 3(a):',sp.simplify(sp.expand_trig(sp.expand(sp.diff(w,s)+w**2-v-mu**2/(8*s**2)-r))))
lead=-mu*sp.cos(th)/(4*s**2)
print('Lemma 3(b):',sp.simplify(sp.diff(lead,s)-3*mu*sp.cos(th)/(4*s**3)+mu**2*sp.sin(2*th)/(32*s**3)-w))
x=sp.symbols('x')
print('max of 2 sin^2|cos|:',sp.simplify((2*(1-x**2)*x).subs(x,1/sp.sqrt(3))),' 4/(3 sqrt3)=',sp.simplify(4/(3*sp.sqrt(3))))
# Lemma 3(c), generic functions
y=sp.Function('y')(s); W=sp.Function('W')(s); Ph=sp.Function('Ph')(s); vv=sp.Function('vv')(s)
g=sp.exp(-Ph)*y; P=sp.exp(Ph)*(sp.diff(y,s)-W*y)
dg=sp.diff(g,s).subs(sp.diff(Ph,s),W)
print('g\' :',sp.simplify(dg-sp.exp(-2*Ph)*P))
dP=sp.diff(P,s).subs(sp.diff(y,s,2),(vv+k**2)*y).subs(sp.diff(Ph,s),W)
print('P\' :',sp.simplify(dP+sp.exp(2*Ph)*(sp.diff(W,s)+W**2-vv-k**2)*g))
# logarithmic variable, angle equation
a,R,x1,x2=sp.symbols('a R x1 x2')
# g' = P/a, P' = -a (mu^2/(8 s^2)+R-k^2) g ; x1=g/sqrt s, x2=(sP-g/2)/sqrt s ; t=log s
G,PP=sp.symbols('G PP')
gp=PP/a; Pp=-a*(mu**2/(8*s**2)+R-k**2)*G
def D(expr): return s*(sp.diff(expr,s)+sp.diff(expr,G)*gp+sp.diff(expr,PP)*Pp)
X1=G/sp.sqrt(s); X2=(s*PP-G/2)/sp.sqrt(s)
nu2=mu**2/8-sp.Rational(1,4)
rhs1=x2+(1/a-1)*(x2+x1/2)
rhs2=-nu2*x1-(a-1)*mu**2/8*x1-a*s**2*R*x1+a*k**2*s**2*x1-sp.Rational(1,2)*(1/a-1)*(x2+x1/2)
print('x1\':',sp.simplify(D(X1)-rhs1.subs({x1:X1,x2:X2})),' x2\':',sp.simplify(D(X2)-rhs2.subs({x1:X1,x2:X2})))
num=sp.expand(rhs1*x2-x1*rhs2)
want=x2**2+nu2*x1**2-a*k**2*s**2*x1**2+(1/a-1)*(x2+x1/2)**2+(a-1)*mu**2/8*x1**2+a*s**2*R*x1**2
print('angle:',sp.simplify(num-want))
# limit equation solved by sqrt(z) K_{i nu}(z)
print('E_S for the four rows:')
from mpmath import mp,mpf,sqrt,exp
mp.dps=30
def ES(mu,S):
    mu=mpf(mu);S=mpf(S);nu=sqrt(mu**2/8-mpf(1)/4)
    c1=mpf(3)/4*mu+mpf(7)/32*mu**2+mu**3/(24*sqrt(3)); c2=mpf(3)/4*mu+mu**2/64; c3=(mu/4+mu**2/32)**2
    F=mu/(4*S**2)+c2/S**4
    return nu,F,exp(2*F)/nu*((mu**3/16+c1)/(2*S**2)+(c2*mu**2/4+c3)/(4*S**4))
for mu_,S_,g_,q_ in [(2,8,mpf(1)/16,'0.04898'),(3,8,mpf('0.07'),'0.05656'),(4,10,mpf('0.05'),'0.04676'),(mpf(9)/2,16,mpf('0.025'),'open')]:
    n_,F_,E_=ES(mu_,S_); print(mu_,S_,'nu=',mp.nstr(n_,10),'F_S=',mp.nstr(F_,8),'E_S=',mp.nstr(E_,10),'claimed below',q_,' gamma=',mp.nstr(g_,6),'E_S<gamma',E_<g_)
