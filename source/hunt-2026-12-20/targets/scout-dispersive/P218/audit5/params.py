# Own check of all "for L >= L_0" inequalities of Sections 3-5 of CONSTRUCTOR5, in natural logarithms, with explicit constants.
# Every unnamed constant C of the text is replaced by CC = 1e8 (powers of |Lam| etc. are written out).
import math
LCC = math.log(1e8)
def lse(*a):
    m = max(a); return m + math.log(sum(math.exp(x - m) for x in a))
def check(d, L, theoremB=None, p=1, llam=math.log(10.), eps=1e-20, D0=.5, V=1., k0=None, k1=None, kap=None, mmax=9, verbose=False):
    k1 = k1 or 2.5 * d + 4; k0 = k0 or 12000.; kap = kap or max(k0 * (k1 + 1), 100 * (2 * d + 8))
    I = 2 * V + 2; bad = []
    b = lambda m: m if theoremB is None else min(m, theoremB)
    lR = lambda m: 2. ** m * math.log(L)                                   # log R_m
    R = lambda m: math.exp(min(lR(m), 700))
    le = lambda m: -kap * b(m) * lR(m)                                     # log e_m
    lLam = lambda m: d * (lR(m) + math.log(3.)) + math.log(2.)            # log |Lam_m^+| <= log 2(3R)^d
    lQ = lambda m: k1 * lR(m)
    ls = lambda m: -(m + 6) * math.log(2.)
    lr = {1: 2 * le(1)}; sums = {'N1': [], 'w': [], 'dd': [], 'P': [], 'A': []}
    def req(name, m, ok):
        if not ok: bad.append((name, m))
    for m in range(1, mmax + 1):
        lCpsi = math.log(1 + D0 * I) + 2.5 * lLam(m) + 2 * lR(m)
        req('Q', m, lQ(m) >= lse(0, math.log(b(m)), math.log(2.) + lLam(m), lCpsi, math.log(I)))
        req('e<=(sig/Q)^k0', m, le(m) <= k0 * (ls(m) - lQ(m)))
        nu = 0
        while le(m) * 1.25 ** nu > 2 * le(m + 1): nu += 1
        n = nu; lenu = [le(m) * 1.25 ** i for i in range(n + 1)]
        req('1<=n<=10', m, 1 <= n <= 10); req('e^2.5<e_n', m, 2.5 * le(m + 1) < lenu[n] <= 2 * le(m + 1))
        req('n sig <= s-s', m, n <= 16)
        lr[m + 1] = lr[m] + .3 * sum(lenu[:n]); assert abs(lr[m + 1] - (lr[m] + 1.2 * (lenu[n] - le(m)))) < 1e-9 * abs(lr[m + 1])
        req('(4.1)', m, 6 * le(m) <= lr[m] <= 1.8 * le(m))
        # Prop. 6 with its constants: K^2 Q^C gam^-6 e <= e^.9 with C = 20; P_+ <= e^1.25
        for x in lenu[:n]:
            lK = -ls(m) + math.log(-x)
            req('F', m, LCC + 2 * lK + 20 * lQ(m) + .94 * x <= .9 * x); req('Q^(k0/100)F', m, k0 / 100 * lQ(m) + .9 * x <= .8 * x)
            req('f<=1/2', m, LCC + lQ(m) - 2 * ls(m) + .9 * x <= math.log(.5))
            req('P+', m, lse(LCC + lQ(m) - 2 * ls(m) + 2 * lK + 20 * lQ(m) + 1.34 * x, 1.4 * x, 1.3 * x) <= 1.25 * x)
            req('L8 K Lam^2 p', m, LCC + lK + 2 * lLam(m) - k0 / 100 * lQ(m) <= 0)
            req('2K+1<=R', m, math.log(2 * math.exp(lK) + 1) <= lR(m))
            # (F3): sum over the <= R_m sets S_m
            sums['P'].append(lR(m) + b(m) * math.log(2 * D0) + math.log(84.) + 2 * lLam(m) + b(m) * lR(m) + x / 100 + (b(m) - 1) * math.log(I))
        lK0 = -ls(m) + math.log(-le(m)); req('independence', m, math.log(20.) + lK0 + le(m) < le(m) / 100)
        lrho = 4 / 3 * lr[m]
        if b(m) == m and (theoremB is None or m <= theoremB):
            req('L7 T', m, LCC + 3 * lLam(m) - lr[m] / 3 - 5 * R(m - 1) <= le(m) - math.log(8.))
            req('L7 Y', m, LCC + llam + lr[m] <= le(m) - math.log(8.))
            req('rho^(1/2)<=1/2', m, lrho + math.log(2.) <= math.log(.25))
            if m >= 2: req('N_i', m, math.floor(R(m - 1) / 40) >= 1)
        req('L7 rest', m, LCC + llam + 2 * p * lr[m] <= le(m) - math.log(8.))
        lv = -2. ** (-m - 3) * R(m)
        req('L8 e exp', m, 2. ** (-m - 4) * R(m) >= 1)
        req('L8 end', m, math.log(10 * 4. ** 10) - 12 * le(m + 1) + lv <= 2 * le(m + 1))
        sums['N1'].append(math.log(10.) + lQ(m) + le(m)); sums['w'].append(math.log(10.) + le(m)); sums['dd'].append(LCC + math.log(m) + math.log(2.) + .9 * le(m))
        sums['A'].append(lse(LCC + lrho, lLam(m) + 2 * lr[m])); sums['P'].append(-lR(m))
    req('sum N1', 0, lse(*sums['N1']) <= math.log(1 / 16)); req('sum omega', 0, lse(*sums['w']) <= math.log(eps / 2)); req('sum dd', 0, lse(*sums['dd']) <= math.log(.01))
    req('Prob', 0, lse(*sums['P']) <= math.log(4 / L)); req('C eps^1.5', 0, LCC + 1.5 * math.log(eps) <= math.log(.01))
    return bad, kap
for d, B in ((1, None), (2, None), (3, None), (1, 1), (1, 5), (3, 4)):
    first = None
    for j in range(2, 60):
        bad, kap = check(d, 2. ** j, B)
        if not bad:
            if first is None: first = j
        elif first is not None: print('NOT monotone', d, B, j, bad)
    print(f'd={d}, ' + ('Theorem A' if B is None else f'Theorem B, b={B}') + f': kap={kap:g}: all inequalities hold for L = 2^j, {first} <= j < 60, and m <= 9; failing at j={first - 1}: {sorted(set(x[0] for x in check(d, 2. ** (first - 1), B)[0]))}')
