# exact values of R(a) for b6 test
import random
from b5lib import *
random.seed(11)
for q,J,nu,eps in [(2,1,1,1),(2,3,1,1),(3,1,1,1),(3,2,1,1),(3,3,1,1),(4,1,1,1),(4,2,1,1),(4,3,1,1),(5,1,1,1),(5,2,1,1),(6,1,1,1),(2,2,2,-1),(3,1,2,-1),(3,2,2,1),(4,1,2,-1),(5,1,2,1)]:
    n=4*J+1; a=[(random.randint(-4,4),random.randint(-4,4)) for _ in range(n)]
    E1,E2=exponents(J,nu); terms=list(zip(E1,a))
    if nu==2: terms+=[(e,(eps*z[0],eps*z[1])) for e,z in zip(E2,a)]
    A1=power(terms,q+1); A0=power(terms,q); R=[average(A1,A0,E1[i]) for i in range(n)]
    print(q,J,nu); print(' '.join(f"{x} {y}" for x,y in a)); print(' '.join(f"{x} {y}" for x,y in R))
