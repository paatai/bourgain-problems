# Quadratic parts in the lemma on pair creation: short proof with values at three points; exact check with sympy.
from sympy import symbols, expand, Poly, Matrix
from itertools import product
x,y=symbols('x y')
psi=[x**2,x**2-y**2,-y**2-2*x*y,-y**2-x*y]
assert [[p.subs({x:X,y:Y}) for p in psi[1:]] for X,Y in ((1,0),(1,-1),(0,1))]==[[1,0,0],[0,1,0],[-1,-1,-1]]
assert expand(psi[1]*psi[2]-2*psi[1]*psi[3]-2*psi[2]*psi[3]+3*psi[3]**2)==0
assert expand(psi[0]-psi[1]-psi[2]+2*psi[3])==0
mon=[x**4,x**3*y,x**2*y**2,x*y**3,y**4]
rows=[[Poly(expand(q),x,y).coeff_monomial(m) for m in mon] for q in (psi[1]**2,psi[2]**2,psi[3]**2,psi[1]*psi[3],psi[2]*psi[3])]
assert Matrix(rows).det()!=0; print('det of the five products',Matrix(rows).det())
names={(0,0,0):'0',(1,1,0):'psi0',(1,0,1):'psi1',(0,1,1):'psi2',(0,0,1):'psi3'}
form=lambda t: expand(t[0]*psi[1]+t[1]*psi[2]+(t[2]-t[0]-t[1])*psi[3])
for t,nm in names.items(): assert form(t)==expand(0 if nm=='0' else psi[int(nm[3])])
ok=[]
for t in product((0,1),repeat=3):
    for s in product((0,1),repeat=3):
        p=t[0]+s[0]; p1=t[1]+s[1]; p2=t[2]-t[0]-t[1]+s[2]-s[0]-s[1]
        if expand(form(t)**2+form(s)**2-p*psi[1]**2-p1*psi[2]**2-p2*psi[3]**2)==0: ok.append((names.get(t,'BAD'),names.get(s,'BAD')))
        lin=(t[0]*(t[1]+t[2]-1)+s[0]*(s[1]+s[2]-1), t[1]*(t[0]+t[2]-1)+s[1]*(s[0]+s[2]-1))
        if lin==(0,0): assert t in names and s in names
print(len(ok),'pairs, all admissible:',all('BAD' not in q for q in ok)); print(sorted(set(tuple(sorted(q)) for q in ok)))
