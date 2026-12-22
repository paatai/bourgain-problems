import sympy as sp
x,y=sp.symbols('x y',real=True)
def U(m,c):
    if m==-1: return sp.Integer(0)
    if m<-1: return -U(-m-2,c)
    return sp.chebyshevu(m,c)
mats=[[[2,1],[3,2]],[[-2,1],[3,-2]],[[3,1],[8,3]],[[1,2],[1,3]],[[5,2],[2,1]],[[-1,2],[1,-3]],[[1,4],[1,5]],[[-7,2],[3,-1]]]
for M in mats:
    A=sp.Matrix(M); assert A.det()==1; t=A.trace(); assert t%2==0
    v=sp.Matrix([x,y]); p1=(A*v)[0]; pm=(A.inv()*v)[0]
    th0=2*sp.pi*x; th1=2*sp.pi*p1
    a=2*U(int(t)//2-1,sp.cos(th0))*sp.cos(th1-sp.Rational(t,2)*th0)
    e=sp.sin(2*sp.pi*p1)+sp.sin(2*sp.pi*pm)-a*sp.sin(th0)
    # exact check through exponentials
    X,Y=sp.symbols('X Y')
    ex=sp.expand(e.rewrite(sp.exp).subs({x:sp.log(X)/(2*sp.pi*sp.I),y:sp.log(Y)/(2*sp.pi*sp.I)}))
    ex=sp.simplify(sp.powsimp(sp.expand(ex),force=True))
    vals=[complex(e.subs({x:0.1234+0.17*k,y:0.777-0.29*k}).evalf()) for k in range(4)]
    print(M,'trace',t,'max num err',max(abs(z) for z in vals),'symbolic',ex)
