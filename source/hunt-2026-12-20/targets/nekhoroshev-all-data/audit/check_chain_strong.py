#!/usr/bin/env python3
"""
Audit of Theorem 4, free strengthening (remark of the auditor): the same chains, but with the other order of the choices.

  For theta in (0,1), B > 0, delta > 0:   first  r  with 4/(r^s-2) < delta   (then gamma = 1-2r^{-s} > 0 is fixed),
  then J so large that G = theta*M_J(r)^s - 1 > (B+2)*gamma; this is possible, because M_J(r)^2 >= 1+2J/(r(1+r)).
  Claim: ||u_0||_a <= eps and ||u(t)||_{theta a} >= eps^{-B} for some t <= eps^{-4-delta}.

All inequalities are checked in the variables L = log(1/eps), with the constants tau_0, c_1, kappa = 4J+4 left symbolic:
log T = log(tau_0 kappa^4) + 4 log E + 4 L,   log norm >= log(c_1/kappa) - L + a K^s G.
Printed: r, J, the exponent of 1/eps in T, the exponent of 1/eps in the norm, and the size of L that is needed if
tau_0 = 10^{-3}/(J+1), c_1 = (3 tau_0)^J/(2 J!)  (only an example of the order of magnitude).
"""
import math
def steps(r,goal):
    M=1.0; J=0
    while M<=goal: J+=1; M+=1/(r*(1+r*M))
    return J,M
bad=0
print("   s  theta     B  delta |      r        J      M_J   gamma      G     exponent in T  exponent of the norm   log10(1/eps_0) (example)")
for s in (1,.75,.5):
    for th in (.9,.5,.1):
        for B in (1,10):
            for de in (1,.1):
                r=(2+4/de*1.02)**(1/s); ga=1-2*r**(-s); goal=((1+(B+2)*ga*1.0001)/th)**(1/s)
                est=r*(r+1)*goal**2/2
                if est>3e7: J=math.ceil(est); M=goal; tag='<'                  # bound of the paper instead of the recursion
                else: J,M=steps(r,goal); tag='='
                G=th*M**s-1; eT=4+4*r**(-s)/ga; eN=G/ga-1
                ok=ga>0 and G>(B+2)*ga and 1/r<.5 and eT<4+de and eN>B
                # size of eps in an example: log T <= (4+delta) L and log norm >= B L, a = 1, q = 1
                kap=4*J+4; lt=math.log(1e-3/(J+1)); lc=J*(math.log(3)+lt)-math.lgamma(J+1)-math.log(2)
                C1=ga; L=max((lt+4*math.log(kap)+4*C1*r**(-s)/ga)/(4+de-eT),(math.log(kap)-lc)/(eN-B),1)
                for f in (1,3,1e3):
                    LL=f*L*1.000001; x=LL/ga; ok&=(lt+4*math.log(kap)+4*(LL+C1)*r**(-s)/ga+4*LL<=(4+de)*LL+1e-6*LL and lc-math.log(kap)-LL+x*G>=B*LL-1e-6*LL)
                    # conditions of Proposition 8 with x = a K^s: eta/rho, rho^3/eta, eta/rho^2
                    lE=x*r**(-s); lr=-LL-math.log(kap)-lE; le=-LL-math.log(kap)-x
                    ok&=(le-lr<=-LL*(1-1e-9) and 3*lr-le<=C1-LL*(1-1e-9) and le-2*lr<=math.log(kap)+1e-9*LL)
                bad+=not ok
                print("%5.2f %5.2f %5g %6g | %8.2f %s%9d %8.3g  %.4f %8.3g   %.4f %14.3f %22.3g %s"%(s,th,B,de,r,tag,J,M,ga,G,eT,eN,L/math.log(10),'' if ok else 'FAIL'))
print("failures:",bad)

# The conditions (K1), (K2) at rational points of the kind needed here (r fixed and large), exact integers.
import random
from fractions import Fraction as Fr
from check_chain_independent import part2
random.seed(5)
print("rational points near xi_j = 1 + r M_{j-1} with r fixed:")
for r in (7,43):
    for J in (1,2,3,4):
        for z in (Fr(0),Fr(1,random.choice([13,17,19,23,29]))):
            if z and J>3: continue
            M=Fr(1); xs=[]
            for j in range(J):
                x=(1+r*M+Fr(random.randrange(1,80),1000)).limit_denominator(40); xs.append(x); M+=M/(x*(x-1))
            part2(xs,z,"%s, r=%d, J=%d"%("odd/even" if z else "periodic",r,J))
