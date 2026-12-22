# Rigorous upper bound for A = (2/pi^2) * int_{X,Y>=0, X^2+Y^2<=1} Psi(mh,th) dX dY, formulas (6.10)-(6.12) of CONSTRUCTOR.md.
#   Psi(m,t) = t(2t^2+3m^2)/(t^2+m^2) + 3|m| arctan(|m|/t),   G = sqrt(1-X^2-Y^2),   P = 1+5X^2,
#   mh = X ( 1 - kappa G (6-5G^2) / P^(3/2) ),
#   th = kappa sqrt( Y^2 (12X^2-G^2)^2 + (9X^2+G^2)(G^2+6X^2)^2 ) / P^(3/2),      kappa = 2/5.
# Ball arithmetic: Arb through python-flint.  Y = sqrt(1-X^2) v, so (X,v) runs over [0,1]^2, dX dY = sqrt(1-X^2) dX dv.
# Psi is nondecreasing in |m| and in t (Lemma 6), so on every cell only upper bounds of |mh|, th and sqrt(1-X^2) are needed.
# Usage: python3 cert2d.py n [kappa]      (kappa = 0 is a test: the result must be a little larger than 1/pi = 0.3183099)
import sys
from flint import arb, fmpq, ctx
ctx.prec = 53
n = int(sys.argv[1])
kappa = arb(fmpq(*map(int, sys.argv[2].split("/")))) if len(sys.argv) > 2 else arb(fmpq(2, 5))

def cell(i):                                      # ball that contains [i/n,(i+1)/n]; arb(0.5,0.5) is the ball [0,1]
    return arb(i)/n + arb(0.5, 0.5)/n

def root(x):                                      # encloses sqrt(u) for all u >= 0 in the ball x
    lo, hi = x.lower(), x.upper()
    return (lo.sqrt() if lo > 0 else arb(0)).union(hi.sqrt())

def Psi(m, t):                                    # upper bound of Psi on the box: evaluate at the upper end points
    m = arb(abs(m).upper()); t = arb(t.upper())
    return t*(2*t*t + 3*m*m)/(t*t + m*m) + 3*m*arb.atan2(m, t)

tot = arb(0)
for i in range(n):
    X = cell(i); X2 = X**2; c2 = 1 - X2; c = root(c2); P32 = root(1 + 5*X2)**3
    for j in range(n):
        v = cell(j); Y2 = c2*v**2; G2 = c2*(1 - v**2); G = root(G2)
        m = X*(1 - kappa*G*(6 - 5*G2)/P32)
        t = kappa*root(Y2*(12*X2 - G2)**2 + (9*X2 + G2)*(G2 + 6*X2)**2)/P32
        tot += arb((c*Psi(m, t)).upper())
A = 2/arb.pi()**2*tot/n**2
print("n =", n, " kappa =", kappa, " A <=", A.upper().str(10), "  N/n <= A/sqrt2 <=", (A/arb(2).sqrt()).upper().str(10),
      "  c_LS <=", (A/(4*arb(2).sqrt()*arb.pi())).upper().str(10))
