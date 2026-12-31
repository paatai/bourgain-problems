# Uses of Lemma 6.2 in Section 7.3: blocks s_kappa with kappa >> M (exponents of M; c_1 = 1/1000 etc. symbolic in c1; arithmetic only)
from fractions import Fraction as F
c1=F(1,1000)
L6=2-2*c1                                   # Lambda_6 = M^L6
target_d=-L6                                # bound of d and of r_Phi at R=M: Lambda_6^{-1}
target_HS=F(-7,4)                           # Lemma 7.3
def rng(a,b,n=400): return [a+(b-a)*F(i,n) for i in range(n+1)]
# (1) bound of ||s_kappa Z_k||_{L^2(R)}(M/R)^{1/2}, k~kappa: sup|s_kappa| ||Z_k||_(R) = kappa Lambda_6^{-3/2} kappa^{-1/2}
m1=max(k-F(3,2)*L6-k/2 for k in rng(F(1),L6))
print('d: s_kappa with Z_k, k~kappa : max exponent',float(m1),' target',float(target_d),' ok',m1<=target_d)
# with a wave of u of frequency ~kappa: sup|s_kappa| kappa^{-1/2} ||Z||_(R): the same number
# Z_k, k>>M, with a wave of u, s arbitrary: Lambda_6^{-1/2} k^{-1/2} k^{-1/2}
m2=max(-L6/2-k for k in rng(F(1),L6)); print('d: Z_k with u_k             : max exponent',float(m2),' ok',m2<=target_d)
# (2) Hilbert-Schmidt norm of <zeta, R s Z xi> on the ball R_M: (h2) M^{1/2} ||sZ||_{L^2(R_M)}
naive=F(1,2)+max(k/2-F(3,2)*L6 for k in rng(F(1),L6))
good =F(1,2)+max(k/2-F(3,2)*L6-F(1,2) for k in rng(F(1),L6))   # L^4 L^4 on the ball R_kappa: kappa^{1/2}Lambda_6^{-3/2} * M^{-1/2}
low  =F(1,2)+F(1,2)-F(3,2)*L6
print('HS, kappa<=M (text)          :',float(low),' ok',low<=target_HS)
print('HS, kappa>>M with sup|s|     :',float(naive),' ok',naive<=target_HS,' (not enough)')
print('HS, kappa>>M, L4.L4 on R_kappa:',float(good),' ok',good<=target_HS)
# (3) xi or zeta in the block f_k, region R_k, kappa>>k: (h2) k^{1/2} * kappa^{1/2}Lambda_6^{-3/2}M^{-1/2} * (kM)^{-1/2}
m3=max(k/2+q/2-F(3,2)*L6-F(1,2)-(k+1)/2 for k in rng(F(1),L6,60) for q in rng(k,L6,60))
print('HS, f_k, kappa>>k            :',float(m3),' ok',m3<=target_HS)
