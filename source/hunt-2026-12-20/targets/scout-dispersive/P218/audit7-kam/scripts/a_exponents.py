"""Theorem F: recomputation of all exponents of Section 12.
Unit: log rho_m = -1 (exponents of rho_m), so log rho_{m+1} = -Ab, Ab = A^beta >= 1e7. A quantity rho_m^u rho_{m+1}^v is the number u+Ab*v.
Every "loss" that the text hides (powers of R, numerical constants, exp(R^{beta/2})) is given the size rho_m^{-delta}, delta = 1/1000 per use
(for quantities of stage m+1 : rho_{m+1}^{-delta}); margin = (left exponent) - (right exponent) must be > 0."""
from fractions import Fraction as F
from math import log, ceil
J=1300; dl=F(1,1000)
def run(Ab,verbose=True):
    Ab=F(Ab); ok=True; rows=[]
    def chk(name,lhs,rhs,unit=1):   # claim: rho^lhs <= rho^rhs, i.e. lhs >= rhs (in exponents of rho_m)
        nonlocal ok
        m=F(lhs)-F(rhs); rows.append((name,float(m))); ok&=(m>=0)
    r=Ab                                      # exponent of rho_{m+1}
    N=1
    while F(6,5)**N<10*Ab: N+=1
    r0=F(11,10); rf=20*J+2
    # radii of the normal form: rhob_{2J+3} = (1-sig)^{2J} rho_m^{10*2J+1.1} >= r_f
    chk("rhob_{2J+3} >= r_f (loss 7/8)", rf, 10*2*J+r0+dl)
    chk("r_f >= rho_{m+1}^{0.005}", F(5,1000)*r, rf)
    chk("K: P^high at R^C r_0: degree 3", r0-1-3*dl, 0)
    chk("quartic at r_0", 2*r0-dl,0)
    # step D
    for D in (3,4,2*J+2):
        chk("chi_%d at rhob' <= rho_m^3.5"%D, 10*(D-2)-6-3*dl, F(35,10))
        chk("f of Lemma 5' <= rho_m^3.4 (D=%d)"%D, 10*(D-2)-6-5*dl, F(34,10))
    chk("chi_3 <= rho_m^190 r", 200-1-6-4*dl,190)
    chk("P^sm,1: r_f^-3 rho^1900 <= rho^1800 (also 4^(2J) losses)", 1900*r-3*rf-10*dl,1800*r)
    chk("loss of 2J steps <= r_f^-3", 3*rf, 2*10*2*J+10*dl)
    chk("kap_4 <= rho_m^300", 199+190-5*dl,300)
    # Lemma 31
    q=F(4,10)*r
    chk("q_*/r_f <= rho^0.39", q-rf-dl*r, F(39,100)*r)
    chk("Lemma 31 (E) at r=rho^310: <= rho^366", (q-rf-dl)*(2*J-2)-2*310*r+0-20*dl*r, 366*r)
    chk("Lemma 31 (E) at r=rho: <= rho^980", (q-rf-dl)*(2*J-2)-2*r-20*dl*r, 980*r)
    chk("P^sm,1 o Op at rho^310 <= rho^1100", 1800*r-620*r-20*dl*r,1100*r)
    chk("(A),(B),(D>=2) at rho: <= rho^1.95", 2*(r-rf)-10*dl*r, F(195,100)*r)
    chk("3rho/r_f^2 <= 1/2", r-2*rf-dl,0)
    chk("second order in Lemma 31(c) <= rho^1.9", 2*(r-2*rf)-10*dl*r, F(19,10)*r)
    chk("rho/r_f^4 <= rho^0.75", r-4*rf-10*dl*r, F(75,100)*r)
    chk("quartic with nu>=2: r_f^-2 (q_*/r_f)^2 <= rho^0.76", 2*(q-rf)-2*rf-10*dl*r, F(76,100)*r)
    chk("(D) |delta_{m+1}|: r_f^-2 rho <= rho^0.95", r-2*rf-10*dl*r, F(95,100)*r)
    # KAM steps
    chk("P°low rho^360 <= e=rho^300", 360,300)
    chk("r=rho^310 <= e rhob = rho^301", 310,301)
    chk("end: eh_N <= rho_{m+2}^2990 (in units of rho_{m+1}: 299.9 (6/5)^N)", F(2999,10)*F(6,5)**N, 2990*Ab)
    chk("change of P^high: eh^0.85 <= rho^250", F(85,100)*300-dl*10,250)
    chk("twist error rho*rho_m^0.6 <= rho rho_m^0.55", F(6,10)-10*dl, F(55,100))
    chk("err rho^1.9 against rho rho_m^0.55", F(19,10)*r, r+F(55,100))
    # (c)->Prop30(e)
    chk("rho_m^0.7 -> rho_m^0.65", F(7,10)-10*dl,F(65,100)); chk("|D| R^C <= rho_m^0.9", F(95,100)-10*dl,F(9,10))
    # Prop 33/34
    chk("(12.8): rho_{q+1}^0.9 <= rho_q rho_{q-1}^0.4 (units rho_q, rho_{q-1}=rho_q^{1/Ab})", F(9,10)*Ab-10*dl, 1+F(4,10)/Ab)
    chk("measure: rho_m^3/rho_m <= rho_m", 2-10*dl,1)
    # 12.7
    chk("chi_*: 2(r_*/r_f)^2 <= rho_m^180 rho_{m+1}^0.5", r-2*rf-10*dl, 180+r/2)
    chk("chi_*: rho_m^190 r_*", 190+r/2-10*dl, 180+r/2)
    chk("(12.9) y: r_*^2 chi_* <= rho^1.4", r+180+r/2-10*dl, F(14,10)*r)
    chk("(12.9) z: <= rho^0.49", r/2-dl*r, F(49,100)*r)
    chk("t_0 |theta'-theta| <= 1/4", 180+r/2-F(4,10)*r-10*dl,0)
    chk("t_0 |y'| <= rho_m^2/4", F(14,10)*r-F(4,10)*r-10*dl,2)
    chk("t_0 |z'| <= rho_m/2", F(49,100)*r-F(4,10)*r-10*dl,1)
    chk("(12.12): rho_{q-1}^0.3 R^C <= rho_{q-1}^0.2", F(3,10)-10*dl,F(2,10))
    chk("(12.12): rho_{q-1}^-3 rho_q^1.4 <= rho_{q-1}^0.2 rho_q^0.5", F(14,10)*r-3-10*dl, F(2,10)+r/2)
    chk("(12.12): |U-U_q| <= rho_q^10 (units rho_q)", F(3,10)*Ab-10*dl,10)
    chk("independence: rho_{m+1}^0.9 << rho_m^3", F(9,10)*r,3+1)
    if verbose:
        for n,m in rows: print("%-86s margin %14.4g %s"%(n,m,"" if m>=0 else "   <<<<<< FAILS"))
    return ok,N
ok,N=run(10**7); print("A^beta = 1e7: N =",N," all OK:",ok)
print("larger A^beta:",[ (Ab,run(Ab,False)) for Ab in (10**7+1,2*10**7,10**8,10**10)])
# smallest A^beta for which all inequalities hold
lo,hi=10**4,10**7
while hi-lo>1:
    mid=(lo+hi)//2
    if run(mid,False)[0]: hi=mid
    else: lo=mid
print("smallest A^beta with all inequalities:",hi)
