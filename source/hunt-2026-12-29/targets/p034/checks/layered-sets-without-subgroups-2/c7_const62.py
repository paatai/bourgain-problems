from fractions import Fraction as Fr
# Prop 6.2, constants (exact): k0=|A0|/q0, d=C6 q0, K0=k0/C6, s0=tau^2/(16 C6 C7), s1=s0/4
import random
random.seed(2)
for _ in range(1000):
    tau=Fr(random.randint(1,100),100); C6=Fr(random.randint(1,50)); C7=Fr(random.randint(1,50)); q0=random.randint(1,30); k0=Fr(random.randint(10,10000)); A0=k0*q0
    s0=tau**2/(16*C6*C7); s1=s0/4
    qH=2/tau**2*s0*C6*q0
    Ae=k0*2*C7*qH
    assert Ae==A0/4
    A=A0-Ae; D=2*C6*q0; K=A/D
    assert A>=Fr(3,4)*A0 and K>=Fr(3,8)*k0/C6
    assert s1/K<=Fr(2,3)*s0/(k0/C6)       # s/K <= (8/3)(s0/4)/K0 < s0/K0
    assert A0*C6*q0<=A*D                 # (|A0| d) <= |A| D
    qA=A/k0; assert D<=Fr(8,3)*C6*qA and D>=2*C6*qA*1  # comparability
print('constants of 6.2 ok')
