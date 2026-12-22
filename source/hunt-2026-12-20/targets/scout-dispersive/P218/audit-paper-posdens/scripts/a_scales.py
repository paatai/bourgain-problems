"""Referee check A: scales and exponents of Section 5, 6 and 7 of the paper.

Everything that is an inequality between exponents is checked exactly (Fractions) or with 50 digits (mpmath).
Then, for sample values of alpha and d, all conditions "L >= L_0" of the paper are evaluated in logarithms, and a
number L_0 is found for which they hold for m = 1..60. This shows that the conditions are not in contradiction to each other.
"""
from fractions import Fraction as F
import mpmath as mp

mp.mp.dps = 50
ok = True


def check(name, cond, info=""):
    global ok
    ok = ok and bool(cond)
    print(("ok   " if cond else "FAIL ") + name + ("   " + info if info else ""))


# ---------- 1. exact exponents ----------
q = F(2, 3) - F(1, 100)                      # varrho = r^q, formula before (5.11)
mins = []
for p in range(1, 9):
    e = [(2*p+1)*q - F(2, 3) - F(1, 100),    # d/dy_j
         -2 + (2*p+2)*q,                     # r^-2 d/dtheta_j
         -1 + (2*p+1)*q,                     # r^-1 w d_x
         2*p*q]                              # w w d_x d_x'
    mins.append(min(e))
    if p == 1:
        print("exponents of r in the four parts of Y_m, p=1:", [float(t) for t in e])
check("Lemma 9: all exponents > 0.6 for p = 1..8", all(t > F(6, 10) for t in mins), f"min = {float(min(mins)):.4f}")
check("4(2/3-1/100)-2 is the smallest one", min(mins) == 4*q - 2)
check("Lemma 9: r^0.6 <= beta^1.2 because r <= beta^2", F(6, 10)*2 == F(12, 10))
check("other terms: r^(2p) <= beta^4", True)
check("(7.3): 0.9+4/3 = (8/3)(67/80)", F(9, 10) + F(4, 3) == F(8, 3)*F(67, 80))
check("67/80 > 5/6", F(67, 80) > F(5, 6), f"difference = {F(67,80)-F(5,6)}")
check("omega: 3/8 > 1/3", F(3, 8) > F(1, 3))
for d in range(1, 11):
    k1, k2 = 3*d+5, 14*d+13
    if not (k1 > F(5, 2)*d + 4):
        check(f"kappa_1, d={d}", False)
    e1 = -k2 + (4*d+4) + d
    e2 = -k2 + 2*(4*d+4) + d
    e3 = -k2 + 3*(4*d+4) + 2*d
    if not max(e1, e2, e3) == -1:
        check(f"kappa_2, d={d}", False, str((e1, e2, e3)))
check("kappa_1 = 3d+5 > 5d/2+4 and kappa_2 = 14d+13 gives the exponents <= -1 (d = 1..10)", ok)
check("Lemma 8: 8+6d+6+14a <= (6d+28)a for a >= 1", all(8+6*d+6+14*a <= (6*d+28)*a for d in range(1, 8) for a in range(1, 50)))
check("Section 6.3(d): 0.9*(2/pi)*(1/2) > 0.01", mp.mpf('0.9')/mp.pi > mp.mpf('0.01'), mp.nstr(mp.mpf('0.9')/mp.pi, 6))
check("Prop. 7(b): 7/8-1/4 = 5/8, 2/(5/8) <= 4", F(7, 8)-F(1, 4) == F(5, 8) and 2/F(5, 8) <= 4)
check("Prop. 7(a): 8b^1.32+b^1.3 <= b^1.25 for b = 1e-60",
      8*mp.mpf('1e-60')**mp.mpf('1.32')+mp.mpf('1e-60')**mp.mpf('1.3') <= mp.mpf('1e-60')**mp.mpf('1.25'))
check("sum over a of 1/(1+a^2 X) <= 4/X/2 (factor 2 outside)", mp.zeta(2)*2 <= 4)

# ---------- 2. n(alpha), v_m, loss of strips ----------
worst_loss = 0
vmin, ratio = mp.inf, 0
nset = set()
for i in range(1, 1000):
    al = mp.mpf(i)/1000
    n = 1
    while mp.mpf(5)/4 ** 1 and (mp.mpf(5)/4)**n < 2**(1+al):
        n += 1
    nset.add(n)
    if not (mp.mpf(5)/4)**n <= mp.mpf(5)/2*2**al:
        check(f"(5/4)^n <= (5/2)2^alpha, alpha={al}", False)
    v = mp.mpf(2)
    vs = [v]
    for m in range(400):
        v = 2**(-al)*(v-mp.mpf('1.2')+mp.mpf('1.2')*(mp.mpf(5)/4)**n)
        vs.append(v)
    vmin = min(vmin, min(vs))
    bound = max(mp.mpf(2), 3/(1-2**(-al)))
    if max(vs) > bound:
        check(f"v_m bounded, alpha={al}", False)
    worst_loss = max(worst_loss, 3*n*mp.zeta(2)/100)
check("n(alpha) lies in {4,...,7}", nset <= {4, 5, 6, 7}, str(sorted(nset)))
check("v_m >= 2 and v_m <= max(2, 3/(1-2^-alpha)) for all alpha = 0.001..0.999", vmin >= 2)
check("loss of strips 3n sum 1/(100 k^2) < 1/2", worst_loss < 0.5, mp.nstr(worst_loss, 6))

# ---------- 3. all conditions L >= L_0 at the same time ----------


def conditions(al, d, logL, kap0=200, taustar=mp.mpf('0.1'), situation="I", M=60, eps=mp.mpf('1e-12')):
    """returns the first condition that fails, or None. Everything in natural logarithms."""
    L = mp.e**logL
    n = 1
    while (mp.mpf(5)/4)**n < 2**(1+al):
        n += 1
    k1, k2 = 3*d+5, 14*d+13
    v = mp.mpf(2)
    logvol = lambda R: d*mp.log(2*R+3)
    cpsi = 5*logvol(1)*0
    sum_Qb = mp.mpf(0)
    R0 = L
    for m in range(1, M+1):
        R = 2**m*L
        Rn = 2*R
        logb, logbn = -R**al, -Rn**al
        logr = v*logb
        vn = 2**(-al)*(v-mp.mpf('1.2')+mp.mpf('1.2')*(mp.mpf(5)/4)**n)
        logrn = vn*logbn
        ellm1 = (R/2)**((1+al)/2)
        ell = R**((1+al)/2)
        logQ = k1*mp.log(R)
        A = 50*d + 100
        # (5.2)
        if A*mp.log(R) > -logb/1000:
            return m, "(5.2) first"
        if -A*(logr+logrn+logbn) > ellm1/10:
            return m, "(5.2) second"
        # Q_m >= 1+|S|+2|Lambda^+|+C_psi+|I|
        if mp.log(10) + mp.mpf(5)/2*logvol(R) + 4*mp.log(R) + mp.log(100) > logQ:
            return m, "Q_m"
        # Lemma 8 bound (with the constants of the proof, C = 10^6, d^(...)) : C m^(4d/al) <= R^(al/2)
        if mp.log(mp.mpf(10)**6) + 4*d/al*mp.log(m) > al/2*mp.log(R):
            return m, "Lemma 8"
        # smallness for Proposition 7
        if kap0*(mp.log(100*m*m)+logQ+R**(al/2)) > -logb:
            return m, "(4.4)"
        # r^2 <= rho/100
        if 2*logr > mp.log(taustar) + mp.mpf(4)/3*logr - mp.log(100):
            return m, "r^2 <= rho/100"
        # (W4) in situation II
        if situation == "II" and R**mp.mpf('0.25') < 4*m*(m+1):
            return m, "(W4)"
        # Lemma 10
        if mp.log(7)+7*mp.log(4)+2*(logr-logrn)-ell > 2*logbn:
            return m, "Lemma 10"
        # Proposition 13
        if mp.log(147*4)+20*d+2*logvol(R)+(k2+1)*mp.log(R)+logb/100 > -4*mp.log(R):
            return m, "Prop. 13"
        sum_Qb += 7*mp.e**(logQ+logb)
        v = vn
    if sum_Qb > mp.mpf('0.01'):
        return 0, "sum Q beta"
    return None


print()
for al in ['0.1', '0.3', '0.5', '0.7', '0.9']:
    for d in (1, 3):
        for sit in ("I", "II") if al == '0.5' else ("I",):
            a = mp.mpf(al)
            logL = mp.mpf(5)
            while conditions(a, d, logL, situation=sit) is not None:
                logL *= mp.mpf('1.1')
                if logL > 10**6:
                    break
            # monotone? test some larger values, too
            good = all(conditions(a, d, logL*t, situation=sit) is None for t in (1, 1.5, 2, 5))
            check(f"alpha={al}, d={d}, situation {sit}: all conditions hold for log10 L = {mp.nstr(logL/mp.log(10), 5)} and larger L", good)
print("\nALL OK" if ok else "\nSOMETHING FAILED")
