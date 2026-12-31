# exact check of the map (kappa1,kappa2) -> (n,tau) -> (k,l) of Section 8, Step 2
from sympy import symbols, series, simplify, Rational, expand, Matrix, det
M,k1,k2,e=symbols('M k1 k2 e',positive=True)
K1,K2=e*k1,e*k2
n=4*M+K1+K2
tau=(6*M+K1)**2+(K2-2*M)**2
s=tau/n   # = l+k
k=(s-n)/2; l=(s+n)/2
ks=series(k,e,0,3).removeO(); ls=series(l,e,0,3).removeO()
print("k =",expand(ks)); print("l =",expand(ls))
J=Matrix([[1,1],[2*(6*M+k1),2*(k2-2*M)]])
print("Jacobian det =",expand(J.det()))
# resonance identity
print("36+9+4 =",36+9+4)
# sizes in units of W for R={|k1|<=W/50,|k2|<=W/400}
print("max|k-3M|/W on R:",Rational(1,4)/50+Rational(9,4)/400, float(Rational(1,4)/50+Rational(9,4)/400))
print("max|l-7M|/W on R:",Rational(3,4)/50+Rational(5,4)/400, float(Rational(3,4)/50+Rational(5,4)/400))
# phases of the list in 7.5 with k7=7: signs
import itertools
sol=[]
for s3 in (1,-1):
  for s6 in (1,-1):
    for sx in (1,-1):
      # k7 = s3*3 + s6*6 + sx*x
      x=(7-s3*3-s6*6)*sx
      ph=49-s3*9-s6*36-sx*x*x
      sol.append((s3,s6,sx,x,ph))
for t in sol: print(t)
