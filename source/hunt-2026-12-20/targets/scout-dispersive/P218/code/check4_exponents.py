"""Exact check (fractions) of all exponent inequalities in Sections 3 to 6 of CONSTRUCTOR4.md.

Every quantity is written as (slow or bounded factor) * e^x with e = eps_nu; 'A <= B' for small e needs x_A > x_B
(strictly, if a slow factor or a constant has to be absorbed).
"""
from fractions import Fraction as Fr

J = 999
i = Fr(1, J+1)            # iota
g = Fr(6, 5)              # eps_{nu+1} = eps_nu^g
r = Fr(3, 8)              # r_nu
al = 8*i                  # small divisors
rho = 9*i                 # relative radius
ok = True


def check(name, left, right, strict=True):
    """exponent(left side) > exponent(right side)"""
    global ok
    res = left > right if strict else left >= right
    ok = ok and res
    print(('ok   ' if res else 'FAIL ')+name, float(left), '>' if strict else '>=', float(right))


for p in (1, 2, 3, 7, 50):
    M = (J+1)*p+1
    rp = (J+1)**2*p+1
    print('--- p =', p)
    # kap = 4 a (M-1), L_nu = 12/(5 kap) log(1/eps)
    fourakap = Fr(1, M-1)          # 4a/kap
    check('iota/p = 4a/kap', fourakap, i/p, strict=False)
    check('kap <= mu/8 (a = mu/(32 r_+)): 1/8 >= 4(M-1)/(32 r_+)', Fr(1, 8), Fr(4*(M-1), 32*rp), strict=False)
    check('4a(p-1) < mu/16', Fr(1, 16), Fr(4*(p-1), 32*rp))
    check('4a <= mu/(8 r_+)', Fr(1, 8*rp), Fr(4, 32*rp), strict=False)
    w2 = fourakap*Fr(12, 5)        # w_n^2 >= eps^w2 for |x_n| <= L_nu
    check('(3.1) w_n^2 >= eps^{3 iota}', 3*i, w2, strict=False)
    et = 2*fourakap*Fr(12, 5) + Fr(2, 2*M-1)   # eta_s >= eps^et for |x_s| <= 2 L_nu
    check('(3.1) eta_s >= eps^{6 iota/p}', 6*i/p, et, strict=False)
    check('(3.1) rho eta >= eps^{15 iota}', 15*i, rho+et, strict=False)
    check('r_0 <= delta', r*(2*M-1), 1)
    check('start: r_0^4 against eps_0', 4*r, 1)
    check('measure: (2M-1) iota >= 2p', (2*M-1)*i, 2*p, strict=False)
    check('eps_0^{3/5} <= delta^{2p+1}', Fr(3, 5)*(2*M-1), 2*p+1)
    # Section 5
    check('correction < twist: 1/4-15i > 6i', Fr(1, 4)-15*i, 6*i)
    check('measure of a zone: 8i-p*et > i', al-p*et, i)

print('--- independent of p')
HS = Fr(1, 4)-3*i                                      # entries of Qh
check('dg: 1-15i minus rho > 1-25i', 1-15*i-rho, 1-25*i)
check('Qh Lipschitz: 1/4-4i-rho > 1/4-14i', Fr(1, 4)-4*i-rho, Fr(1, 4)-14*i)
check('dQh: 1/4-3i-15i > 1/4-19i', HS-15*i, Fr(1, 4)-19*i)
check('rho_nu <= al/(slow)', rho, al)
check('F0', 1-al, 1-9*i)
check('F1', 1-2*i-al, 1-12*i)
check('added term in P2', 2*r-al, 0)
check('F2', 1-3*i-al, 1-12*i)
F = 1-12*i
check('dF/dth against y-distance', F-i, 15*i)
check('dF/dy against sig', F-15*i, 0)
check('dF/dz against r w: 2(r w) exponent', F, 2*r+3*i)
step = min(F-i-6*i, F-15*i, F-r-3*i)                   # |Phi-id|_*
check('|Phi-id|_* <= eps^{3/5}', step, Fr(3, 5))
check('min radius is r', r, rho)
check('|DPhi-1| <= eps^{1/5}', Fr(3, 5)-r, Fr(1, 5))
check('P>=3', 1+3*r*(g-1), g)
check('tail in k', Fr(2), g)
check('Er', 1+2*r-13*i, Fr(3, 2))
G = 1-i
br = min(G+F-15*i-i, G+F-2*r-3*i)
check('bracket >= 5/4-17i', br, Fr(5, 4)-17*i, strict=False)
check('bracket against eps_{nu+1}', Fr(5, 4)-17*i, g)
check('6(b) normal modes: 5/12(1-14i)+3/4 > 1.1', Fr(5, 12)*(1-14*i)+Fr(3, 4), Fr(11, 10))
check('6(c): 4r > 1', 4*r, 1)
check('r_{nu+1} <= r_nu/4, rho_{nu+1} <= rho_nu/8', (g-1)*rho, 0)
check('X_P: 5/8-3i > 3/5', 1-r-3*i, Fr(3, 5))
check('frequencies', 1-16*i, al)
sig = sum(Fr(5, 20*(n+1)**2) for n in range(2000))
print('sum of 5 sig_nu (2000 terms) =', float(sig), '< 1/2 (limit pi^2/24 = 0.4112)')
print('ALL OK' if ok else 'SOMETHING FAILS')
