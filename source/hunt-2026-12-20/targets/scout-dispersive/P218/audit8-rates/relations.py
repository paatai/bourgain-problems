#!/usr/bin/env python3
"""Audit of Theorem I (Section 16): are all comparisons of scales in Sections 12 and 13
consequences of (S1)-(S4), (S6)?   Exact fractions, no floating point in the decisions.

Variables (everything is -log of a size):
  l0,l1,l2,l3 = lambda_m, ..., lambda_{m+3};   e0,e1 = nu*ell_m, nu*ell_{m+1}.
Relations used:
  (S2)  A0*l_j <= l_{j+1} <= A1*l_j   (A1 is free, only A1 >= A0; the row 'KAM-N' uses A1)
  (S4)  l_{j+2} <= c_p*e_j, c_p = 1/(100 M)
  (S3)  every fixed power R_{m+2}^C, every fixed constant, Q, 1/sig are <= exp(eta*l0), eta = 1/1000
  (S5)  every fixed power of L_m is <= exp(eta*l0) (for stage m; for stage m+1: exp(eta*l1))
A requirement is written  pos >= neg  with linear forms with coefficients >= 0.
It is implied for all admissible scales iff the form pos-neg stays >= 0 after the substitution
of the lower bounds from the top (l3, l2, l1); if a leading coefficient is negative the upper bound
A1 would be needed, and the script reports it.
"""
from fractions import Fraction as F
import itertools, sys

ETA = F(1, 1000)

def form(l0=0, l1=0, l2=0, l3=0, e0=0, e1=0):
    return [F(x) for x in (l0, l1, l2, l3, e0, e1)]

def minus(a, b):
    return [x - y for x, y in zip(a, b)]

def implied(diff, A0, M):
    """exact: is diff >= 0 for all l_{j+1} >= A0 l_j, e_j >= 100 M l_{j+2}?  returns (bool, needs_upper)"""
    l0, l1, l2, l3, e0, e1 = diff
    if e0 < 0 or e1 < 0:
        return False, True
    l2 += 100 * M * e0
    l3 += 100 * M * e1
    up = False
    for _ in range(1):
        if l3 < 0: up = True
        l2 += A0 * l3
        if l2 < 0: up = True
        l1 += A0 * l2
        if l1 < 0: up = True
        l0 += A0 * l1
    return (l0 >= 0 and not up), up

def ratio(pos, neg, A0, M):
    """smallest pos/neg over the corners t_j in {A0, 1000 A0}, e_j at the lower bound"""
    best = None
    for t in itertools.product((A0, 1000 * A0), repeat=3):
        l = [F(1), t[0], t[0] * t[1], t[0] * t[1] * t[2]]
        v = l + [100 * M * l[2], 100 * M * l[3]]
        p = sum(a * b for a, b in zip(pos, v)); n = sum(a * b for a, b in zip(neg, v))
        r = p / n if n else None
        if r is not None and (best is None or r < best): best = r
    return best

def rows12():
    J = 1300; M = 300; A0 = F(10**7); rf = 20 * J + 2      # r_f = rho_m^rf
    R = []
    def add(name, what, rel, pos, neg): R.append((name, what, rel, pos, neg))
    E = ETA
    add("L28(a) l.51", "delta << g_{m+1}: rho_m^{1/2}", "S3", form(l0=F(1,2)), form(l0=2*E))
    add("L28(a) l.51", "delta << g_{m+1}: e^{-4 nu ell_m}", "S3,S4", form(e0=4), form(l0=2*E))
    add("L28(b) l.52", "R^C e^{-2 nu ell_m}/g <= e^{-nu ell_m}", "S3,S4", form(e0=2), form(e0=1, l0=2*E))
    add("(12.4) l.100", "R^C rho_m^{0.1} <= 1", "S3", form(l0=F(1,10)), form(l0=E))
    add("(12.4) l.100", "P^low: rho_{m+1}^{2000} -> 1900", "S3", form(l1=2000), form(l1=1900, l0=E))
    add("(12.4) l.100", "P^bd: e^{-nu ell_m/2} rho_m^{-0.3} <= rho_{m+1}^{1900}", "S4", form(e0=F(1,2)), form(l1=1900, l0=F(3,10)+E))
    add("(12.4) l.100", "Y: e^{-2.5 nu ell_{m+1}} <= rho_{m+1}^{1900}", "S4", form(e1=F(5,2)), form(l1=1900, l0=E))
    add("P30 l.105", "r_f = rho_m^{26002} >= rho_{m+1}^{0.005}", "S2", form(l1=F(5,1000)), form(l0=rf))
    add("P30 step l.111", "rhob_{2J+3} = rho_m^{1.1+20J}(7/8) >= r_f", "-", form(l0=rf), form(l0=F(11,10)+20*J+E))
    add("P30(d) l.114", "r_f^{-3} rho_{m+1}^{1900} <= rho_{m+1}^{1800}", "S2", form(l1=100), form(l0=3*rf+E))
    add("P30(d) l.114", "r_f^{-3} e^{-2 nu ell_{m+1}} <= e^{-1.5 nu ell_{m+1}}", "S4", form(e1=F(1,2)), form(l0=3*rf+E))
    add("P30(e) l.115", "R^C e^{-nu ell_m} <= rho_m^{0.65}", "S4", form(e0=1), form(l0=F(65,100)+E))
    add("(12.6) l.136", "q_*/r_f <= rho^{0.39}", "S2", form(l1=F(4,10)), form(l1=F(39,100), l0=rf+E))
    add("L31(C) l.142", "(r_f/r)^2 e^{-nu ell/4} <= e^{-nu ell/5}, r >= rho^{310}", "S4", form(e1=F(1,20), l0=2*rf), form(l1=620, l0=E))
    add("L31(C) l.142", "e^{-nu ell_{m+1}/5} <= rho^{980}", "S4", form(e1=F(1,5)), form(l1=980))
    add("L31(E) l.143", "0.38*2598-620 >= 366", "-", form(l1=F(38,100)*2598), form(l1=620+366, l0=E))
    add("L31 l.144", "P^{sm,1}oOp: 1800-620 >= 1100", "-", form(l1=1800), form(l1=620+1100, l0=E))
    add("L31 l.144", "P^{e,2}: rho^{-2} e^{-1.5 nu ell} <= e^{-nu ell}", "S4", form(e1=F(1,2)), form(l1=2, l0=E))
    add("L31(D) l.147", "(rho/r_f)^2 <= rho^{1.95}", "S2", form(l1=2), form(l1=F(195,100), l0=2*rf+E))
    add("L31(c) l.149", "(3rho/r_f^2)^2 <= rho^{1.9}", "S2", form(l1=2), form(l1=F(19,10), l0=4*rf+E))
    add("L31(b) l.150", "rho/r_f^4 <= rho^{0.9}", "S2", form(l1=1), form(l1=F(9,10), l0=4*rf+E))
    add("L31(b) l.151", "r_f^{-2}(q_*/r_f)^2 <= rho^{0.76}", "S2", form(l1=F(78,100)), form(l1=F(76,100), l0=2*rf+E))
    add("KAM k=0 l.153", "g_{m+1} >= rho^{0.9}, eh_0^{1/100} = rho^3", "S3", form(l1=F(9,10)), form(l0=2*E))
    add("L32 l.159", "5^N R^C e^{-nu ell} <= e^{-nu ell/2}", "S3,S4", form(e1=1), form(e1=F(1,2), l0=E))
    add("P33 (V) l.177", "e^{-nu ell_{q'-1}} <= rho_{q'-1}^{0.7}", "S4", form(e0=1), form(l0=F(7,10)+E))
    add("P33 (V) l.183", "rho_{q'-1}^{0.7} <= R_q^{-C}, q <= (q'-1)+2", "S3 shift 2", form(l0=F(7,10)), form(l0=E))
    add("P33(tau) l.180", "R_{q+1}^C rho_{q-1}^{1/2} <= rho_{q-1}^{0.4}", "S3 shift 2", form(l0=F(1,10)), form(l0=E))
    add("P33(tau) l.180", "rho_{q''}^{0.9} <= rho_q^{1.5}, q'' > q", "S2", form(l1=F(9,10)), form(l0=F(3,2)+E))
    add("P34 l.187", "R_{m+1}^C rho_m^2 <= R_m^{-1}", "S3", form(l0=2), form(l0=2*E))
    add("(12.9) l.195", "chi_*: 2(r_*/r_f)^2 <= rho_m^{180} rho_{m+1}^{1/2}", "S2", form(l1=1), form(l1=F(1,2), l0=2*rf+180+E))
    add("(12.9) l.196", "|z'| <= rho_{m+1}^{0.49} <= rho_m/2", "S2,S3", form(l1=F(49,100)), form(l0=1+E))
    add("(12.11) l.200", "t_0 y': rho_{m+1}^{1.4-0.4} <= rho_m^2/4", "S2", form(l1=1), form(l0=2+E))
    add("(12.11) l.200", "t_0 z': rho_{m+1}^{0.49-0.4} <= rho_m/2", "S2", form(l1=F(9,100)), form(l0=1+E))
    add("(12.11) l.200", "t_0 theta': rho_m^{180} rho_{m+1}^{0.1} small", "S2", form(l1=F(1,10), l0=180), form(l0=E))
    add("Equation l.204", "e^{-nu ell_m/2} rho_m^{-3} <= rho_{m+1}^{1000}", "S4", form(e0=F(1,2)), form(l1=1000, l0=3+E))
    add("Independ. l.206", "rho_m^3 > 2|k|W_k rho_{m+1}^{0.9}, m large", "S2", form(l1=F(9,10)), form(l0=3+E))
    add("Fourier l.210", "R_q^C rho_{q+1}^{0.3} <= rho_q^{10}", "S2,S3", form(l1=F(3,10)), form(l0=10+E))
    add("Fourier l.215", "rho_{q-1}^{-3} rho_q^{1.4} <= rho_{q-1}^{0.2} rho_q^{1/2}", "S2", form(l1=F(14,10)), form(l1=F(1,2), l0=F(32,10)+E))
    add("Fourier l.215", "R_q^C rho_{q-1}^{0.3} <= rho_{q-1}^{0.2}", "S3", form(l0=F(3,10)), form(l0=F(2,10)+E))
    add("L35 l.229", "R_{m+1}^C e^{-4 nu ell_m} <= e^{-2 nu ell_m}", "S3,S4", form(e0=4), form(e0=2, l0=E))
    add("L35(b) l.230", "gap R_{m+1}^{-C} of (P4) >= e^{-nu ell_m}", "S3,S4", form(e0=1), form(l0=E))
    add("(v) l.233", "e^{-nu ell_m/3} <= rho_{m+1}^{1/2}/200", "S4", form(e0=F(1,3)), form(l1=F(1,2), l0=E))
    return R, A0, M

def rows13(p):
    P0 = (p+1)*(p+2); b0 = P0+4; M = 100*p*p*P0; J = 5*M; rf = 2*J*b0+2; A0 = F(10**4*p*rf)
    E = ETA; R = []
    def add(name, what, rel, pos, neg): R.append((name, what, rel, pos, neg))
    add("(13.4) l.46", "R^C e^{-nu ell_m} <= e^{-nu ell_m/2}", "S3,S4", form(e0=1), form(e0=F(1,2), l0=E))
    add("(13.6) l.77", "P^low: 4M -> 4M-1/2", "S3", form(l1=4*M), form(l1=4*M-F(1,2), l0=E))
    add("(13.6) l.77", "P^bd: e^{-nu ell_m/2} rho_m^{-0.3} <= rho_{m+1}^{4M-1/2}", "S4", form(e0=F(1,2)), form(l1=4*M-F(1,2), l0=F(3,10)+E))
    add("(13.6) l.77", "Y <= rho_{m+1}^{4M}", "S4", form(e1=F(5,2)), form(l1=4*M, l0=E))
    add("P38 l.84", "r_f = rho_m^{2Jb_0+2} >= rho_{m+1}^{1/(10^4 p)}", "S2", form(l1=F(1, 10**4*p)), form(l0=rf))
    add("P38 step l.92", "rhob_{2J+3} >= r_f", "-", form(l0=rf), form(l0=F(11,10)+2*J*b0+E))
    add("(13.8) l.91", "b_0-P_0-0.1 >= 3.5", "-", form(l0=b0), form(l0=P0+F(1,10)+F(7,2)))
    add("P38(c) l.96", "Z_DoRot: R^C e^{-nu ell_m} <= rho_m^{M/2}", "S4", form(e0=1), form(l0=F(M,2)+E))
    add("P38(c) l.96", "M/2-2p(P_0+1)-2pb_0 >= M/4", "-", form(l0=F(M,2)), form(l0=2*p*(P0+1)+2*p*b0+F(M,4)))
    add("P38(e) l.97", "M/2-2p(P_0+1)-4p^2b_0 >= 1", "-", form(l0=F(M,2)), form(l0=2*p*(P0+1)+4*p*p*b0+1))
    add("P38(d) l.92", "r_f^{-3}: 4M-1/2 -> 4M-1", "S2", form(l1=F(1,2)), form(l0=3*rf+E))
    add("P38(d) l.92", "r_f^{-3} e^{-2 nu ell} <= e^{-1.5 nu ell}", "S4", form(e1=F(1,2)), form(l0=3*rf+E))
    add("L39 l.114", "q_*/r_f <= rho^{0.39}", "S2", form(l1=F(4,10)), form(l1=F(39,100), l0=rf+E))
    add("L39(C) l.117", "(r_f/r)^2 e^{-nu ell/2} <= e^{-nu ell/4}, r >= rho^{M+10}", "S4", form(e1=F(1,4), l0=2*rf), form(l1=2*(M+10), l0=E))
    add("L39(C) l.117", "e^{-nu ell/4} <= rho^{2M}, rho^{M+60}", "S4", form(e1=F(1,4)), form(l1=max(2*M, M+60)))
    add("L39(E) l.118", "0.38(10M-2p) >= 3.7M", "-", form(l1=F(38,100)*(10*M-2*p)), form(l1=F(37,10)*M, l0=E))
    add("L39(E) l.118", "3.7M-2(M+10) >= M+60", "-", form(l1=F(37,10)*M), form(l1=2*(M+10)+M+60))
    add("L39 l.119", "P^{sm,1}oOp: 4M-1-2(M+10) >= M+60", "-", form(l1=4*M-1), form(l1=2*(M+10)+M+60, l0=E))
    add("L39 l.119", "P^{e,2}: rho^{-2} e^{-1.5 nu ell} <= e^{-nu ell}", "S4", form(e1=F(1,2)), form(l1=2, l0=E))
    add("L39(A,B,D) l.116", "(rho/r_f)^2 <= rho^{1.95}", "S2", form(l1=2), form(l1=F(195,100), l0=2*rf+E))
    add("L39(c) l.122", "3rho/r_f^2 <= rho^{0.96}", "S2", form(l1=1), form(l1=F(96,100), l0=2*rf+E))
    add("L39(c) l.122", "(3rho/r_f^2)^p <= rho^{p-0.04}", "S2", form(l1=p), form(l1=p-F(4,100), l0=2*p*rf+E))
    add("L39(c) l.122", "(3rho/r_f^2)^{p+1} <= rho^{p+0.9}", "S2", form(l1=p+1), form(l1=p+F(9,10), l0=2*(p+1)*rf+E))
    add("L39(b) l.125", "rho r_f^{-2p-2} <= rho^{0.9}", "S2", form(l1=1), form(l1=F(9,10), l0=(2*p+2)*rf+E))
    add("L39(b) l.126", "r_f^{-2p}(q_*/r_f)^2 <= rho^{0.76}", "S2", form(l1=F(78,100)), form(l1=F(76,100), l0=2*p*rf+E))
    add("KAM k=0 l.128", "g_{m+1} >= rho^{0.9}", "S3", form(l1=F(9,10)), form(l0=2*E))
    add("P40 l.137", "rho_{q''}^{0.4} <= rho_q^{p+1}", "S2", form(l1=F(4,10)), form(l0=p+1+E))
    add("P40 l.138", "R_{q+1}^C rho_{q-1}^{1/2} <= rho_{q-1}^{0.4}", "S3 shift 2", form(l0=F(1,10)), form(l0=E))
    add("P41 l.142", "KAM threshold: M/(50(p+1)) >= p+2", "-", form(l0=F(M, 50*(p+1))), form(l0=p+2))
    add("P41 l.144", "R_{m+1}^C rho_m^{2/p} <= R_m^{-1}", "S3", form(l0=F(2,p)), form(l0=2*E))
    q = max(2*p, 2)
    add("13.9 l.149", "2(r_*/r_f)^{2p} <= rho_m^{M/5} rho_{m+1}^{1/2}", "S2", form(l1=F(q,2)), form(l1=F(1,2), l0=q*rf+F(M,5)+E))
    add("13.9 l.149", "2p rho_m^{M/4} r_* <= rho_m^{M/5} rho_{m+1}^{1/2}", "S3", form(l0=F(M,4)), form(l0=F(M,5)+E))
    add("Independ. l.150", "0.9 A_0 > p+2", "S2", form(l1=F(9,10)), form(l0=p+2+E))
    add("Equation l.148", "e^{-nu ell_m/2} rho_m^{-3} <= rho_{m+1}^{1000}", "S4", form(e0=F(1,2)), form(l1=1000, l0=3+E))
    add("(v) l.148", "e^{-nu ell_m/3} <= rho_{m+1}^{1/2}/200", "S4", form(e0=F(1,3)), form(l1=F(1,2), l0=E))
    return R, A0, M

def rows44():
    """Corollary 44; index: l0 = lambda_{q-1}, l1 = lambda_q (first block); l0 = lambda_0 (last rows)"""
    E = ETA; R = []
    def add(name, what, rel, pos, neg): R.append((name, what, rel, pos, neg))
    add("44: h_n", "rho_q^{10-1/2} <= rho_{q-1}^{1/10}/3", "S2", form(l1=F(19,2)), form(l0=F(1,10)+E))
    add("44: h_n", "rho_{q-1}^{0.15} <= rho_{q-1}^{1/10}/3", "S3", form(l0=F(15,100)), form(l0=F(1,10)+E))
    add("44: g_n", "R_q^C 2rho_{q-1}^{0.9} <= rho_{q-1}^{0.8}", "S3", form(l0=F(9,10)), form(l0=F(8,10)+E))
    add("44: sum g_n", "rho_1^{1/2} <= rho_0^{1/5}", "S2", form(l1=F(1,2)), form(l0=F(1,5)+E))
    add("44: psi-phi", "R^C e^{-2 nu ell_0/3} <= rho_0^{1/5}", "S4", form(e0=F(2,3)), form(l0=F(1,5)+E))
    add("44: remark", "modes outside the first cube: rho_2^{1/2} R^C <= rho_0^{1/10} rho_1^{1/2}", "S2", form(l2=F(1,2)), form(l1=F(1,2), l0=F(1,10)+E))
    return R

def show(R, A0, M, title, verbose=True):
    print("\n== %s: A_0 = %s, M = %s" % (title, A0, M))
    bad = 0; worst = {}
    for name, what, rel, pos, neg in R:
        ok, up = implied(minus(pos, neg), A0, M)
        r = ratio(pos, neg, A0, M)
        if not ok: bad += 1
        worst[(name, what, rel)] = (ok, r)
        if verbose:
            print("%-16s %-68s %-10s %-4s room %.4g" % (name, what, rel, "ok" if ok else ("UP" if up else "NO"), float(r)))
    return bad, worst

if __name__ == "__main__":
    R, A0, M = rows12()
    b, _ = show(R, A0, M, "Section 12 (p = 1, J = 1300)")
    print("violations:", b)
    # number of KAM steps, the only place where the upper bound A_1 is used
    print("KAM-N Section 12: (6/5)^N >= 10 A_1 gives eh_N <= rho_{m+1}^{(300-0.001)*10*A_1} <= rho_{m+2}^{%s} (needed 2000)" % float((300-ETA)*10))
    R44 = rows44()
    b, _ = show(R44, A0, M, "Corollary 44 (constants of Section 12)")
    print("violations:", b)
    tot = 0; W = {}
    for p in range(1, 31):
        R, A0, M = rows13(p)
        b, w = show(R, A0, M, "Section 13, p = %d" % p, verbose=(p == 1))
        tot += b
        for k, (ok, r) in w.items():
            kk = k[:2]
            if kk not in W or r < W[kk][0]: W[kk] = (r, p)
        assert (M - ETA) * 10 > 9 * M >= 4 * M
    print("\nSection 13, p = 1..30: violations in total:", tot)
    print("smallest room over p = 1..30:")
    for k, (r, p) in W.items():
        print("   %-16s %-68s room %.4g (p = %d)" % (k[0], k[1], float(r), p))
    # How strong must (S4) be?  smallest X with: nu*ell_m >= X*lambda_{m+1} suffices everywhere
    print("\nAll comparisons of ell with lambda have shift <= 1.  Smallest X such that nu*ell_m >= X*lambda_{m+1} is enough")
    def X_needed(R, A0):
        X = F(0)
        for name, what, rel, pos, neg in R:
            d = minus(pos, neg)
            # stage m: e0 against l1,l0;  stage m+1: e1 against l1,l0 (e1 = nu ell_{m+1} >= X l2 >= X A0 l1)
            if d[4] > 0:   # e0
                need = max(F(0), -(d[1] + d[0] / A0)) / d[4]
                X = max(X, need)
            if d[5] > 0:   # e1 >= X*l2 >= X*A0*l1
                need = max(F(0), -(d[1] + d[0] / A0)) / d[5] / A0
                X = max(X, need)
        return X
    R, A0, M = rows12(); x = X_needed(R, A0)
    print("  Section 12: X = %.6g;  (S4) gives nu*ell_m >= 100 M lambda_{m+2} >= %.4g lambda_{m+1}: room %.4g" % (float(x), float(100*M*A0), float(100*M*A0/x)))
    for p in (1, 2, 3, 10, 30):
        R, A0, M = rows13(p); x = X_needed(R, A0)
        print("  Section 13, p = %2d: M = %d, J = %d, A_0 = %.5g, X = %.6g = %.3f M;  room %.4g" % (p, M, 5*M, float(A0), float(x), float(x/M), float(100*M*A0/x)))
    # geometry: R_{m-1} <= R_m/100, ell_m <= R_m/20, ell_{m-1} <= ell_m/2 (units of R_m)
    print("\nGeometry, in units of the outer radius (worst case R_{m-1} = R_m/100, ell_m = R_m/20):")
    r = F(1,100); l = F(1,20)
    G = [("out_m and in_m disjoint: 0.99 - 2 ell", 1 - r - 2*l, F(0)),
         ("L28(c): |x_a-x| for a inactive, dist(x,Lam_{m-1}) < 2 ell_m; 4*dist >= 1/2", 4*(1 - r - 2*l - l/2), F(1,2)),
         ("L28(c): e^{-R_m/2} <= e^{-ell_m}", F(1,2), l),
         ("L28(d): |x-x_a| >= R/2 if h(x) > 0, a in in_{m+1}", 1 - r - 2*l, F(1,2)),
         ("L28(d): e^{-R/2} <= e^{-3 ell/2}", F(1,2), 3*l/2),
         ("(13.6): 3 ell <= R/2", F(1,2), 3*l),
         ("L31(b), L39(b): two layers, distance of the centres", 1 - r - 2*l, F(1,2)),
         ("16.2: distance of the layers {d <= 2 ell} >= 0.79", 1 - r - 4*l, F(79,100)),
         ("L35(a), outer side: R_m-R_{m-1}-ell_m, 4*dist >= 2 ell_m", 4*(1 - r - l), 2*l),
         ("L35(a), inner side (units of R_{m-1}): 0.99-ell_{m-1}, 4*dist >= 2 ell_{m-1}", 4*(1 - r - l), 2*l)]
    for t, a, b in G:
        print("   %-80s %.4f >= %.4f  %s" % (t, float(a), float(b), "ok" if a >= b else "NO"))
    # the slip of 16.2
    print("\nText of 16.2: e^{-nu ell_m/2} <= rho_{m+1}^{5M}.  Section 12 has M = 300: 5M = %d, needed in (12.4): 1900 (+0.3 lambda_m): %s"
          % (5*300, "too weak as quoted" if 5*300 < 1900 else "ok"))
    print("(S4) gives rho_{m+2}^{50M} <= rho_{m+1}^{%.3g}" % float(50*300*10**7))

    # negative controls: the test must fail when a relation is too weak
    print("\nNegative controls (number of rows that fail):")
    def fails(R, A0, M):
        return [n for n, w, r, p, q in R if not implied(minus(p, q), A0, M)[0]]
    R, A0, M = rows12()
    for a in (F(52, 10)*10**6, F(51, 10)*10**6, F(10**6), F(10**5)):
        print("   Section 12 with A_0 = %.3g: %s" % (float(a), fails(R, a, M) or "none"))
    def implied1(diff, X, A0):      # only  nu*ell_m >= X*lambda_{m+1}  instead of (S4)
        l0, l1, l2, l3, e0, e1 = diff
        l1 += X*e0; l2 += X*e1
        if l2 < 0: return False
        l1 += A0*l2
        return l1 >= 0 and l0 + A0*l1 >= 0
    for X in (3801, 3800, 3000, 1000):
        print("   Section 12 with nu*ell_m >= %d lambda_{m+1} in the place of (S4): %s" % (X, [n for n, w, r, p, q in R if not implied1(minus(p, q), F(X), A0)] or "none"))
    print("   (S3) with shift 1 only (lambda_m >= C log R_{m+1}): the rows marked 'S3 shift 2' (l. 180, 183; Section 13 l. 138) are not covered")
