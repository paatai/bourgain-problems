# exact check of the identity behind the toral example, and a numerical Lyapunov exponent
from fractions import Fraction
import math, random
# identity: p_{n+1}+p_{n-1}=4p_n with A=[[2,1],[3,2]]
import sympy as sp
x,y=sp.symbols('x y',real=True)
A=sp.Matrix([[2,1],[3,2]])
v=sp.Matrix([x,y])
p1=(A*v)[0]; pm=(A.inv()*v)[0]
expr=sp.sin(2*sp.pi*p1)+sp.sin(2*sp.pi*pm)-4*sp.cos(2*sp.pi*x)*sp.cos(2*sp.pi*y)*sp.sin(2*sp.pi*x)
print('identity:',sp.simplify(sp.expand_trig(expr)))
# numerics with exact rational orbit modulo a big prime
P=(1<<127)-1
def lyap(E,lam,n=400000,seed=1):
    random.seed(seed)
    a=random.randrange(P); b=random.randrange(P)
    u,w=1.0,0.3; s=0.0
    for k in range(n):
        ca=math.cos(2*math.pi*(a/P)); cb=math.cos(2*math.pi*(b/P))
        V=lam*ca*cb
        u,w=(E-V)*u-w,u
        if k%20==19:
            r=math.hypot(u,w); s+=math.log(r); u/=r; w/=r
        a,b=(2*a+b)%P,(3*a+2*b)%P
    return s/n
for E in (0.0,0.02,0.05,0.1,0.3,1.0):
    print('lam=4 E=',E,'L=',round(lyap(E,4.0),6))
for lam in (3.0,3.5,3.9,4.0,4.1,4.5,5.0):
    print('E=0 lam=',lam,'L=',round(lyap(0.0,lam),6))
