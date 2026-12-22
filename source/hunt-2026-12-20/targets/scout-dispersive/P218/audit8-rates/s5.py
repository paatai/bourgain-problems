#!/usr/bin/env python3
"""Condition (S5) of Section 16 (losses in the strips).

L_m = sup_k (1+|k|)^{ek} prod_l (1+k_l^2 R_{q(l)}^{d+1})^{Ew} exp(-sum sigma_l |k_l|),  l in S^(1) u...u S^(m),
sigma_l = lambda_q a_{m-q+1}/10, a_j = delta/(8 N_* j^{1+delta}).
Section 12: ek = 2, Ew = 6;  Section 13: ek = p, Ew = p(p+1).
Because 1+|k| <= prod(1+|k_l|),   log L_m <= sum_q n_q * max(0, sup_{j>=1} g_q(j)),
g_q(j) = Ew log(1+j^2 R_q^{d+1}) + ek log(1+j) - sigma_q j.   (S5) wants log L_m <= lambda_m/C'.
Everything is done with logarithms: X = log R, Y = log R_q.
"""
import math, itertools, random
from mpmath import mp
mp.dps = 60

def sup_g(X, d, Ew, ek, sigma):
    """sup over integers j >= 1, X = log R (R^{d+1} j^2 >> 1)"""
    g = lambda j: Ew*((d+1)*X + 2*math.log(j)) + ek*math.log(1+j) - sigma*j
    best = g(1)
    js = (2*Ew+ek)/sigma if sigma > 0 else float('inf')
    if js > 1:
        for j in (max(1, math.floor(js)-1), max(1, math.floor(js)), math.ceil(js), math.ceil(js)+1):
            best = max(best, g(j))
    return best

# --- 1. brute force test of the splitting and of the closed form of 16.3 -------------------------------
def brute():
    random.seed(1); worst = 0; cnt = 0
    for _ in range(300):
        d = random.choice((1,2)); Ew = random.choice((2,6)); ek = random.choice((1,2))
        R = [random.uniform(3,6), random.uniform(20,60)]
        ring = [0,0,1,1]
        sig = [random.uniform(1,60), random.uniform(1,90)]
        K = range(0, 9)
        best = 0.0
        for k in itertools.product(K, repeat=4):
            v = ek*math.log(1+sum(k)) + sum(Ew*math.log(1+k[i]**2*R[ring[i]]**(d+1)) - sig[ring[i]]*k[i] for i in range(4))
            best = max(best, v)
        bound = 0.0
        for q in (0,1):
            m = max(Ew*math.log(1+j*j*R[q]**(d+1)) + ek*math.log(1+j) - sig[q]*j for j in range(1,200))
            bound += 2*max(0.0, m)
        assert best <= bound + 1e-9
        # closed form of 16.3 with C1 = max(Ew(d+1)+Ew*log2/log R.., 2Ew+ek)
        C1 = max(Ew*(d+1) + Ew, 2*Ew+ek)
        for q in (0,1):
            m = max(Ew*math.log(1+j*j*R[q]**(d+1)) + ek*math.log(1+j) - sig[q]*j for j in range(1,400))
            b = sig[q]; X = math.log(R[q])
            assert m <= max(C1*X + C1*math.log(1+j)- b*j for j in range(1,400)) + 1e-9
            if b >= 2*C1*X: assert m <= 0
            assert m <= C1*X + C1*math.log(1+C1/b) + 1e-9
        cnt += 1
    print("1. splitting of the sup over k, closed form of 16.3: %d random cases, no violation" % cnt)

# --- 2. case (1): lambda = X^kappa, X_m = a^m X_0 -------------------------------------------------------
def N_of(A1): return math.ceil(math.log(10*A1)/math.log(1.2) - 1e-12)

def setup(kappa, sec):
    if sec == 12: J, A0, Ew, ek = 1300, 1e7, 6, 2
    else:         J, A0, Ew, ek = 3000, 600020000.0, 2, 1
    a = max(2, math.ceil(A0**(1/kappa) - 1e-12)); A1 = float(a)**kappa
    Nst = N_of(A1) + 2*J + 1
    return a, A1, Nst, Ew, ek

def G1(Y, kappa, d, delta, a, Nst, Ew, ek, Cp):
    """ring q with log R_q = Y (mpmath number): max over the bad stages of
    log(C' n_q sup_j g_q(j)) - log lambda_m;  positive = (S5) violated by this ring alone"""
    Y = mp.mpf(Y)
    need = Ew*(d+1)*Y + ek*mp.log(2)
    j0 = (Y**kappa*delta/(80*Nst*need))**(mp.mpf(1)/(1+delta))   # bad as soon as m-q+1 > j0
    j0 = max(j0, mp.mpf(1))
    out = -mp.inf
    for fac in ('1e-9', '1e-6', '1e-3', '0.1', '1', '9'):
        jj = mp.ceil(j0*(1+mp.mpf(fac)) + mp.mpf('0.5'))         # j = m-q+1, integer
        sigma = Y**kappa*delta/(80*Nst*jj**(1+delta))
        best = -mp.inf
        js = (2*Ew+ek)/sigma
        for j in {1, max(1, int(mp.floor(js))), max(1, int(mp.floor(js))+1)}:
            best = max(best, Ew*((d+1)*Y + 2*mp.log(j)) + ek*mp.log(1+j) - sigma*j)
        if best <= 0: continue
        out = max(out, mp.log(Cp) + mp.log(2) + d*(Y+mp.log(2)) + mp.log(best) - kappa*((jj-1)*mp.log(a) + mp.log(Y)))
    return out

def threshold1(kappa, d, sec, Cp=1000.0):
    """largest Y_* = log R_q at which one ring violates (S5); returns log10(Y_*)"""
    a, A1, Nst, Ew, ek = setup(kappa, sec); delta = min(1.0, (kappa-2)/2)
    f = lambda y: G1(mp.power(10, y), kappa, d, delta, a, Nst, Ew, ek, Cp)
    y = max(8.0, 1.3*heur(kappa, d, sec) + 10)
    assert f(y) < 0
    step = 0.02 if y < 200 else 0.5
    while y > 0 and f(y) < 0: y -= step
    if y <= 0: return a, A1, Nst, 0.0
    lo, hi = y, y + step
    for _ in range(30):
        mid = (lo+hi)/2
        if f(mid) >= 0: lo = mid
        else: hi = mid
    return a, A1, Nst, hi

def heur(kappa, d, sec):
    a, A1, Nst, Ew, ek = setup(kappa, sec); delta = min(1.0, (kappa-2)/2)
    th = (1+delta)/(kappa-1)
    c = 80*Nst*Ew*(d+1)/delta
    # d*Y = kappa log a (Y^{kappa-1}/c)^{1/(1+delta)}
    return (math.log10(d/(kappa*math.log(a))) + math.log10(c)/(1+delta)) / (1/th-1)

if __name__ == "__main__":
    brute()
    print("\n2. case (1), lambda = (log R)^kappa, R_m = L^(a^m), C' = 1000. (S5) holds for log L >= X5;")
    print("   (S3) with C = 1e9 for log L >= X3, (S4) (nu = 1) for log L >= X4")
    print("   sec kappa      a    N_*  theta   d   log10 X5   (rough formula)   log10 X3   log10 X4")
    for sec in (12, 13):
        for kappa in (2.01, 2.05, 2.1, 2.2, 2.5, 3.0, 4.0, 6.0, 10.0):
            for d in ((1,3) if kappa in (2.1, 3.0) else (1,)):
                a, A1, Nst, t = threshold1(kappa, d, sec)
                delta = min(1.0,(kappa-2)/2); th = (1+delta)/(kappa-1)
                X3 = (a*a*1e9)**(1/(kappa-1))
                M = 300 if sec == 12 else 600
                x = 100.0
                for _ in range(200): x = 2*(2*kappa*math.log(a) + kappa*math.log(x) + math.log(100*M))
                txt = "%9.2f" % (t - math.log10(a))
                print("   %3d %5.2f %6d %6d %6.3f  %2d   %s   %12.2f   %9.2f  %9.2f" % (sec, kappa, a, Nst, th, d, txt, heur(kappa,d,sec)-math.log10(a), math.log10(X3), math.log10(x)))
    print("\n3. kappa <= 2: G(Y) = log(C' log L_m) - log lambda_m at the first bad stage of a ring with log R_q = Y (positive = (S5) violated)")
    for kappa, delta in ((2.0, 1.0), (2.0, 0.1), (2.0, 0.01), (1.9, 0.01), (1.5, 0.01), (1.0, 0.01)):
        a, A1, Nst, Ew, ek = setup(kappa, 12)
        print("   kappa = %.2f, a_j ~ j^(-1-%.2f):  " % (kappa, delta) + ", ".join("Y=1e%d: %s" % (e, mp.nstr(G1(mp.mpf(10)**e, kappa, 1, delta, a, Nst, Ew, ek, 1000.0), 3)) for e in (3, 6, 12, 24, 48, 200)))
    print("\n4. cases (2), (3): lambda = c R^beta, R_m = A^m L, delta = 1, d = 1")
    for name, c, beta, A, Nst, Ew, ek in (
            ("(2) beta = 1/2, Sec. 12", 1.0, 0.5, 1e14, None, 6, 2),
            ("(2) beta = 0.1, Sec. 12", 1.0, 0.1, 1e70, None, 6, 2),
            ("(3) c_0 = c_p/(20 A^2), Sec. 12", 1/(100*300*20*1e14), 1.0, 1e7, None, 6, 2),
            ("(3) c_0 = c_p/(20 A^2), Sec. 13, p = 1", 1/(100*600*20*600020000.0**2), 1.0, 600020000.0, 1, 2, 1)):
        A1 = A**beta; J = 1300 if Nst is None else 3000; Ns = N_of(A1)+2*J+1
        def G3(lR):
            lam = math.log(c)+beta*lR
            need = Ew*2*lR + ek*math.log(2)
            j = max(1.0, math.sqrt(math.exp(lam)/(80*Ns*need)))
            out = -1e300
            for jj in (j+1, j+2, j+10, 2*j+2, 10*j+10):
                s = sup_g(lR, 1, Ew, ek, math.exp(lam)/(80*Ns*jj*jj))
                if s <= 0: continue
                out = max(out, math.log(1000)+math.log(4)+lR+math.log(s)-lam-beta*(jj-1)*math.log(A))
            return out
        y = 690.0/beta if beta < 1 else 690.0
        while y > 1 and G3(y) < 0: y -= 0.01*max(1, y/100)
        print("   %-42s N_* = %d: (S5) for R_1 >= 10^%.1f, i.e. L >= 10^%.1f;  c = %.3g" % (name, Ns, y/math.log(10), y/math.log(10)-math.log10(A), c))
    print("\n5. rate of case (3): c_0 = c_p nu/(20 A^2) (allowed by the text) against nu/(20*8M*A) (enough by relations.py, part X)")
    for name, M, A, X in (("Section 12", 300, 1e7, 3800.0), ("Section 13, p = 1", 600, 600020000.0, 4800.0), ("Section 13, p = 2", 4800, 15360040000.0, 38400.0)):
        print("   %-18s c_0 <= %.3g nu   against   %.3g nu" % (name, 1/(100*M*20*A*A), 1/(20*X*A)))
