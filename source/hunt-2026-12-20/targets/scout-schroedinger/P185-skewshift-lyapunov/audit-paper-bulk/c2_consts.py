# small exact/50-digit checks for Corollary 2, Corollary 16, "Limits of Theorem 3"
from mpmath import mp, mpf, log, exp, atan, pi, acos, sqrt, findroot, asin, cos, sin
mp.dps=30
# (1) threshold lambda^2 Lambda^15 <= 4
r=findroot(lambda L: 15*log(L)-2*L-log(4), 22.7); print("root of lambda^2 Lambda^15 = 4: lambda =", mp.nstr(exp(-r),8), " value at 0.2:", mp.nstr(mpf('0.04')*log(5)**15,6), " only critical point of lambda^2 Lambda^15 at lambda = e^{-7.5} =",mp.nstr(exp(-7.5),5))
# (2) 0.17, 0.11, 0.1
print("arctan(2)/(2 pi) =", mp.nstr(atan(2)/(2*pi),8), " times log 2 =", mp.nstr(atan(2)/(2*pi)*log(2),8), " 0.1*log2 =", mp.nstr(log(2)/10,6), " room for the error:", mp.nstr(mpf('0.11')-log(2)/10,5))
# m_0(t)/t minimum over E in [-2,2], t in (0,1]
from mpmath import quad
def m0(E,t): return quad(lambda k: t*t/((E-2*cos(k))**2+t*t), [0, acos(E/2) if abs(E)<2 else 0, pi])/pi
mm=min((m0(mpf(E)/10,mpf(t)/10)/(mpf(t)/10),E,t) for E in range(-19,20,3) for t in range(1,11,3)); print("min m_0(t)/t on a grid:", mp.nstr(mm[0],6), "at 10E,10t =",mm[1:])
# (3) constant C in (6.1): N_0 of an interval of length lambda is at most sqrt(lambda)/2, two end points -> C = 1
w=max((acos(1-mpf(l)/2)/pi/sqrt(mpf(l)),l) for l in ['0.0001','0.01','0.1','1','2','4']); print("max N_0(2-l,2)/sqrt(l) =", mp.nstr(w[0],6), "at l =", w[1])
# (4) measure of O_n cap [0,1]: with C=1, eps_n(q) <= 1/(q (70+n)^2 (2n(2q+3))^4)
for n in (1,70,1000):
    s=sum(2*mpf(q+1)/(q*mpf(70+n)**2*mpf(2*n*(2*q+3))**4) for q in range(1,4000)); print("n =",n," |O_n cap [0,1]| <=", mp.nstr(s,5))
print("exponent: |alpha-p/q| < q^{-5} for infinitely many p/q -> Hausdorff dimension <= 2/5 (Jarnik-Besicovitch)")
