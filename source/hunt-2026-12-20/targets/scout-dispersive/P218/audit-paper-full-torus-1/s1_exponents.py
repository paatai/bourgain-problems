"""Exponent bookkeeping for Sections 2-9 of v02.tex (audit of the printed text, own script).

Every quantity is written as rho^e with rho = rho_m = exp(-R_m^alpha) < 1, so "X <= Y" means e_X >= e_Y.
rho_+ = rho^a with a = A^alpha in [10^7, 2*10^7].
Powers R_{m+2}^C (with constants 2, 8, C ...) are replaced by rho^(-dl), dl = 1/1000 (this is (eq:negl)).
Exponentials exp(-c nu ell_m) are smaller than every power of rho_{m+2}; they get the exponent BIG.
In every inequality the slack must be larger than dl or, for inequalities without a factor R^C, positive.
The scales of the KAM recursion are checked with exact logarithms.
"""
from fractions import Fraction as F
import math

dl = F(1, 1000)
J = 1300
ok = True
rows = []


def le(name, lhs, rhs, line):
    """rho^lhs <= rho^rhs  <=>  lhs >= rhs."""
    global ok
    good = lhs >= rhs
    ok &= good
    rows.append((line, name, float(lhs - rhs), good))


for a in (F(10**7), F(2 * 10**7)):
    BIG = 10 * a * a  # exp(-c nu ell_m) <= rho_{m+2}^C
    rfin = F(20 * J + 2)
    rini = F(11, 10)
    p = a  # exponent of rho_+
    # --- Section 5
    le("5.x r_fin >= rho_+^0.005", F(5, 1000) * p, rfin, 886)
    le("K: P>=3 part  R^C rho^0.1 <= 1/2", rini - 1 - dl, F(0), 877)
    le("K: quartic part R^C r_i^2 <= 1/2", 2 * rini - dl, F(0), 877)
    le("P^sm: P<=2 part R^C rho_+^2000 <= rho_+^1900", 2000 * p - dl, 1900 * p, 877)
    le("P^sm: P^bd part", BIG - 2 * (rini - 1) - dl, 2000 * p, 877)
    le("bar r_{2J+3} >= r_fin", rfin, F(10) * 2 * J + rini + dl, 906)
    le("inverse divisor k!=0: R^C rho^-6 L_m <= rho^-6.1", -6 - 2 * dl, F(-61, 10), 915)
    le("inverse divisor k=0: R^C <= rho^-6.1", -dl, F(-61, 10), 915)
    for D in (3, 4, 5, 2 * J + 2):
        le(f"chi_{D} at radius rho^10 bar r_D: 2 rho^(10(D-2)-6.1) <= rho^3.5", F(10) * (D - 2) - F(61, 10) - dl, F(35, 10), 918)
    le("ff <= rho^3.4", F(35, 10) - dl, F(34, 10), 918)
    le("16 ff <= rho", F(34, 10) - dl, F(1), 923)
    le("chi_3: rho^-6.1 R^C r/rho rho^200 <= rho^190 r", F(-61, 10) - dl - 1 + 200, F(190), 929)
    le("(d): (4 rho^-20)^(2J) rho^-1.8 <= r_fin^-3", -F(20) * 2 * J - F(18, 10) - 2 * J * F(1, 1000), -3 * rfin, 931)
    le("(d): reduction bar r_{2J+3} -> r_fin", 2 * (20 * J + rini + dl) - 2 * rfin, F(-18, 10), 931)
    le("P^sm,1: r_fin^-3 rho_+^1900 <= rho_+^1800", 1900 * p - 3 * rfin, 1800 * p, 931)
    le("P^ex,1", BIG - 3 * rfin - dl, F(0), 931)
    le("varkappa_4 <= rho^300 (coefficients)", 190 + rfin + (200 - 1 + rfin) - dl - 2 * rfin, F(300), 955)
    le("a_nn': errors rho^0.7 R^C <= rho^0.65", F(7, 10) - dl, F(65, 100), 966)
    le("rho^0.65 + rho^0.9 <= rho^0.6", F(65, 100) - dl, F(6, 10), 966)
    # --- Section 6
    qs = F(4, 10) * p - dl
    le("q_*/r_fin <= rho_+^0.39", qs - rfin, F(39, 100) * p, 985)
    le("rho_+/r_fin^2 <= rho_+^0.98", p - 2 * rfin, F(98, 100) * p, 985)
    le("(A),(B): (rho_+/r_fin)^2 R^C <= rho_+^1.95", 2 * (p - rfin) - dl, F(195, 100) * p, 1084)
    le("(C): r^-2 e^{-nu l/4} at rho_+^310", BIG - 620 * p - dl, 365 * p, 1064)
    le("(E): rho_+^(0.39*2598) R^C (2604)^2 <= rho_+^990", F(39, 100) * 2598 * p - dl, 990 * p, 1066)
    le("(E) at rho_+^310: 990-620 >= 370", 990 * p - 620 * p, 370 * p, 1066)
    le("(E) at rho_+", 990 * p - 2 * p, 988 * p, 1066)
    le("P^sm,1 o Op at rho_+^310", 1800 * p - 620 * p - dl, 1100 * p, 1068)
    le("(C)+(E)+P^sm at rho_+^310 <= rho_+^365", 370 * p - dl, 365 * p, 1084)
    le("(C)+(E)+P^sm at rho_+ <= rho_+^900", 988 * p - dl, 900 * p, 1084)
    le("err_n: (3rho_+/r_fin^2)^2 R^C <= rho_+^1.9", 2 * (p - 2 * rfin) - dl, F(19, 10) * p, 1086)
    le("(b) y|z|^2, g>=3: r_fin^-2 rho_+/r_fin^2", p - 4 * rfin - dl, F(9, 10) * p, 1090)
    le("(b) quartic, j'>=2: r_fin^-2 (q_*/r_fin)^2", 2 * (qs - rfin) - 2 * rfin - dl, F(75, 100) * p, 1092)
    # --- KAM steps: first step hypotheses
    le("r_0 <= e_0 bar r_0", 310 * p, 301 * p, 1108)
    le("Q,L,sigma: hat e_0 <= (sigma/(QL))^kappa0 (powers of R and exp(R^(alpha/2)))", 300 * p - dl, dl * p, 1121)
    le("second divisor condition: hat e^(1/100) <= g/4", 3 * p - dl, 2 * dl, 1126)
    # --- Prop Em
    le("(a) rho_{m+2}^2990 <= rho_{m+2}^2000", 2990 * a * p, 2000 * a * p, 1136)
    le("(c) hat e_0^0.85 <= rho_+^250", F(85, 100) * 300 * p - dl, 250 * p, 1138)
    le("(c) degree 3: rho_+^800+rho_+^250 <= rho_+^200", 250 * p - dl, 200 * p, 1138)
    le("(c) degree 4 coefficients: rho_+^-2 rho_+^250 <= rho_+^247", 248 * p - dl, 247 * p, 1138)
    le("(c) rho_+^0.75 -> rho_+^0.7", F(75, 100) * p - dl, F(7, 10) * p, 1138)
    le("(d) |delta|: R^C r_fin^-2 rho_+ <= rho_+^0.95", p - 2 * rfin - dl, F(95, 100) * p, 1143)
    le("(d) twist0: rho^0.6 -> rho^0.55", F(6, 10) - dl, F(55, 100), 1147)
    le("(d) twist0: 2 rho_+^1.9 <= rho_+ rho^0.55 /2", F(19, 10) * p - dl, p + F(55, 100), 1147)
    le("lemma newfreq: rho^0.95 R^C <= rho^0.9", F(95, 100) - dl, F(9, 10), 861)
    le("lemma newfreq twist: rho rho_{m-1}^0.55.. (a units of m-1)", F(55, 100) - dl, F(1, 2), 865)
    # --- Section 7 (q'=q-1 or q; units rho_{q'-1})
    le("speed V: R^d rho^0.9 <= rho^0.8", F(9, 10) - dl, F(8, 10), 1203)
    le("speed V: rho^0.8 + exp <= rho^0.7", F(8, 10) - dl, F(7, 10), 1207)
    le("Case 1: rho_{q'-1}^0.7 << 1/|B_q|", F(7, 10), 2 * dl, 1225)
    le("speed tau: rho_{q-1}^(1/2) R^C <= rho_{q-1}^0.4", F(1, 2) - dl, F(4, 10), 1216)
    le("speed tau: rho_{q+1}^0.8 <= rho_q^2 (units rho_q)", F(8, 10) * a, F(2), 1217)
    le("measure: gamma: rho^(300/100) = rho^3", F(300, 100), F(3), 1237)
    le("measure: R^C rho^2 <= 1/R_m", F(2) - dl, dl, 1246)
    # --- Section 8
    cplus = 120 + p / 2
    le("c_{m+1}: rho^190 r_*", 190 + p / 2 - dl, cplus, 1280)
    le("c_{m+1}: (r_*/r_fin)^2", p - 2 * rfin - dl, cplus, 1280)
    le("moves y: r_*^2 c <= rho_+^1.4", p + cplus - dl, F(14, 10) * p, 1287)
    le("moves z: R^C rho_+^0.5 <= rho_+^0.49", p / 2 - dl, F(49, 100) * p, 1287)
    le("z' in D_m: rho_+^0.49 <= rho/2", F(49, 100) * p, 1 + dl, 1289)
    le("zeta: theta: rho_+^-0.4 c", cplus - F(4, 10) * p, dl, 1298)
    le("zeta: y: rho_+^(1.4-0.4) <= rho^2/4", p, 2 + dl, 1298)
    le("zeta: z: rho_+^0.09 <= rho/2", F(9, 100) * p, 1 + dl, 1298)
    le("rational independence rho_{m+1}^0.9 << rho_m^3", F(9, 10) * p, 3 + dl, 1311)
    le("(almost): C|S| rho_+^0.9 <= rho_+^0.8", F(9, 10) * p - dl, F(8, 10) * p, 1321)
    le("(toUq): R^C rho_{q+1}^0.4 <= rho_q^10", F(4, 10) * p - dl, F(10), 1331)
    # units: rho = rho_{q-1}, rho_+ = rho_q ; rho_{q-2} = rho^(1/a)
    u = F(1) / a
    le("qprime: 8 rho_{q-1}^120 rho_q <= rho_q^(1/2) O(rho_q^1/2)", 120 + p - dl, p, 1335)
    le("claim f_a^1: 8 rho_{q-2}^120 rho_{q-1} + rho_{q-1}^201 <= rho_{q-2}^115 rho_{q-1}", 120 * u + 1 - dl * u, 115 * u + 1, 1347)
    le("claim f_a^1: second", F(201), 115 * u + 1, 1347)
    le("Cauchy z: rho_{q-2}^115 -> 110", 115 * u - dl * u, 110 * u, 1349)
    le("diff 1: R^C rho_{q-2}^110 rho_q^1/2 <= rho_{q-2}^108 rho_q^1/2", 110 * u + p / 2 - dl * u, 108 * u + p / 2, 1351)
    le("diff 2: R^C c_q", 120 + p / 2 - dl * u, 108 * u + p / 2, 1351)
    le("diff 3: R^C rho_{q-1}^-2 rho_q^1.4", -2 + F(14, 10) * p - dl * u, 108 * u + p / 2, 1351)
    le("eta-eta0: rho_{q-1}^0.95 R^C <= rho_{q-1}^0.9", F(95, 100) - dl * u, F(9, 10), 1356)
    le("all errors <= rho_{q-2}^105 rho_q^1/2", 108 * u - dl * u, 105 * u, 1356)
    # --- Section 9
    le("(b) 2 rho_{m-1}^0.9 + exp <= rho_{m-1}^0.5", F(9, 10) - dl, F(1, 2), 1424)

print(f"{len(rows)} inequalities, all true: {ok}")
worst = sorted(rows, key=lambda r: r[2])[:12]
print("smallest slacks (exponent of rho_m, or of the unit used in the line):")
for r in worst:
    print(f"  l.{r[0]:5d}  slack {r[2]:.6g}   {r[1]}")

# KAM recursion with exact logs: x_j = log(1/hat e_j) in units of log(1/rho_+) =: Lp (large)
print("\nKAM recursion: hat e_{j+1} = 2 hat e_j^(5/4), hat e_0 = 2 rho_+^300; N = min n with (6/5)^n >= 10 A^alpha")
for Aal in (1e7, 2e7):
    N = math.ceil(math.log(10 * Aal) / math.log(1.2))
    for Lp in (1e3, 1e10, 1e30):
        x = 300 * Lp - math.log(2)
        good = True
        rj = 310 * Lp
        rb = Lp
        Nst = N + 2 * J + 1
        sig = 1 / (16 * Nst * 4)
        for j in range(N):
            e_j = x + math.log(2)
            good &= rj >= e_j + rb  # r_j <= e_j bar r_j
            xn = 1.25 * x - math.log(2)
            good &= xn >= 1.2 * x
            rj = rj + 0.3 * x
            rb = rb - math.log(1 - sig)
            x = xn
        good &= rj >= x + math.log(2) + rb
        print(f"  A^al={Aal:.0e} N={N} N_*={Nst} log(1/rho_+)={Lp:.0e}: hat e_N = rho_(m+2)^{x/(Aal*Lp):.4g} (needs >= 2990: {x >= 2990*Aal*Lp}); r_j<=e_j rbar_j: {good}; (1-sigma)^N_* >= 7/8: {(1-1/(16*Nst))**Nst >= 7/8}")
print("strip loss: sum_j 2 N_* s/(8 N_* j^2) = s*(1/4)*pi^2/6 =", math.pi**2 / 24, "<= 0.4125")
