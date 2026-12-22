"""Audit check of Section 3 (Proposition 1) with multiprecision numbers.

Follows Steps 1-6 literally: iterated commutators, base-R digits, correction step, base net, Solovay-Kitaev.
Words are not stored letter by letter; each word is a pair (matrix, length), built by the group operations of the text.
Matrices are stored as W-1 (difference to the identity) so that nothing is lost by cancellation.

Printed:
  Step 1: |log w_k/(n_1..n_k s^k) - Z_k| / s^(1-tau1)   (should stay bounded when s -> 0), length/(2^(k+1) R)  (should be <= 1)
  Step 2: |log w - tV| / (s^k + s^(1-tau1)|t|)          (bounded), length/(k 2^(k+1) R)  (<= 1), and t at the end of the allowed range
  Step 3: gain  log|g w^-1 - 1|/log s - rho             (should be >= 1/4), and the condition 2 s^rho <= c_j (Rs)^j/2
  Step 5: eps_{i+1}/eps_i^(3/2)                          (bounded), length ratio (<= 5)
  Step 6: length / ( s^-tau1 (log(1/delta)/log(1/s))^A )
"""
import mpmath as mp, random, sys
mp.mp.dps = 1500
random.seed(7)
X = mp.matrix([[0, 1], [0, 0]]); Y = mp.matrix([[0, 0], [1, 0]]); H = mp.matrix([[1, 0], [0, -1]])
I2 = mp.eye(2)


def nrm(a):
    """operator norm of a real 2x2 matrix"""
    a11, a12, a21, a22 = a[0, 0], a[0, 1], a[1, 0], a[1, 1]
    e, f, g, h = (a11 + a22) / 2, (a11 - a22) / 2, (a21 + a12) / 2, (a21 - a12) / 2
    return mp.sqrt(e * e + h * h) + mp.sqrt(f * f + g * g)


class W:
    """group element: m = matrix minus identity, n = word length"""
    def __init__(s, m, n): s.m, s.n = m, n
    def __mul__(a, b): return W(a.m + b.m + a.m * b.m, a.n + b.n)
    def inv(a):  # inverse of 1+m in SL_2 : adj(1+m) - 1
        m = a.m
        return W(mp.matrix([[m[1, 1], -m[0, 1]], [-m[1, 0], m[0, 0]]]), a.n)


def comm(a, b):
    """[a,b] = 1 + (ab-ba) a^-1 b^-1 with the formula of the text"""
    ai, bi = a.inv(), b.inv()
    k = a.m * b.m - b.m * a.m
    r = (I2 + ai.m) * (I2 + bi.m)
    return W(k * r, 2 * a.n + 2 * b.n)


def log1p(m):
    """log(1+m), |m| small"""
    out = mp.zeros(2); p = m.copy(); k = 1
    while nrm(p) > mp.mpf(10) ** (-mp.mp.dps + 5) and k < 4000:
        out += p * (mp.mpf((-1) ** (k + 1)) / k); p = p * m; k += 1
    return out


def expm1(a):
    out = mp.zeros(2); p = a.copy(); k = 1
    while nrm(p) > mp.mpf(10) ** (-mp.mp.dps + 5) and k < 4000:
        out += p; k += 1; p = p * a / k
    return out


def seq(first, k):
    o = {'X': 'Y', 'Y': 'X'}; s = [first]
    while len(s) < k: s.append(o[s[-1]])
    return s


def basic(first, ns, s):
    V = {'X': X, 'Y': Y}; L = seq(first, len(ns))
    w = W(V[L[0]] * (ns[0] * s), ns[0]); Z = V[L[0]].copy()
    for j in range(1, len(ns)):
        w = comm(w, W(V[L[j]] * (ns[j] * s), ns[j]))
        Z = Z * V[L[j]] - V[L[j]] * Z
    return w, Z


def step2(kind, k, t, s, R):
    """kind X,Y (k odd) or H (k even)"""
    if t == 0: return W(mp.zeros(2), 0)
    if t < 0: return step2(kind, k, -t, s, R).inv()
    ck = 2 ** ((k - 1) // 2)
    n = int(mp.floor(t / (ck * s ** k)))
    assert n < R ** k
    w = W(mp.zeros(2), 0); i = 0
    first = 'X' if kind in ('X', 'H') else 'Y'
    while n > 0:
        d = n % R; n //= R
        if d:
            ns = [d] + [R] * i + [1] * (k - 1 - i)
            random.shuffle(ns)
            b, Z = basic(first, ns, s)
            assert nrm(Z - {'X': X, 'Y': Y, 'H': H}[kind] * ck) == 0
            w = w * b
        i += 1
    assert i <= k
    return w


def step3(g, rho, s, R, tau1):
    """g = W with |g.m| <= s^rho; returns word w"""
    k = int(mp.ceil(rho + mp.mpf(1) / 2)); k += (k % 2 == 0)
    L = log1p(g.m)
    for j in (k, k + 1):
        cj = 2 ** ((j - 1) // 2)
        assert 2 * s ** rho <= cj * (R * s) ** j / 2, ('range', j, rho)
    x, y, h = L[0, 1], L[1, 0], L[0, 0]
    return step2('X', k, x, s, R) * step2('Y', k, y, s, R) * step2('H', k + 1, h, s, R), k


def basenet(g, M, s, R, tau1, rho0, verbose=False):
    rho = mp.mpf(rho0); word = W(mp.zeros(2), 0); cur = g; gains = []
    while rho < M + 1:
        w, k = step3(cur, rho, s, R, tau1)
        new = cur * w.inv()
        e = nrm(new.m)
        gains.append(float(mp.log(e) / mp.log(s) - rho))
        word = w * word; cur = new; rho += mp.mpf(1) / 4
    return word, gains


def sk(g, i, M, s, R, tau1, rho0, stat):
    """word w_i of Step 5"""
    if i == 0:
        w, gains = basenet(g, M, s, R, tau1, rho0); stat['gain'] = min(stat.get('gain', 9), min(gains)); return w
    wi = sk(g, i - 1, M, s, R, tau1, rho0, stat)
    De = g * wi.inv()
    D = log1p(De.m)
    # unit vector x with <Dx,x>=0
    a, b, c = D[0, 0], D[0, 1], D[1, 0]           # <Dx,x> = a cos2t + (b+c)/2 sin2t
    th = mp.atan2(-a, (b + c) / 2) / 2
    K = mp.matrix([[mp.cos(th), -mp.sin(th)], [mp.sin(th), mp.cos(th)]])
    D1 = K.T * D * K
    x, y = D1[0, 1], D1[1, 0]
    nd = nrm(D)
    assert abs(D1[0, 0]) < nd * mp.mpf(10) ** (-200)
    P = K * H * K.T * mp.sqrt(nd); Q = K * (X * (x / 2) - Y * (y / 2)) * K.T / mp.sqrt(nd)
    assert nrm(P * Q - Q * P - D) < nd * mp.mpf(10) ** (-200) and nrm(Q) <= mp.sqrt(nd)
    a0, b0 = W(expm1(P), 0), W(expm1(Q), 0)
    assert max(nrm(a0.m), nrm(b0.m)) <= s ** rho0, 'a0,b0 outside the ball'
    aa, bb = sk(a0, i - 1, M, s, R, tau1, rho0, stat), sk(b0, i - 1, M, s, R, tau1, rho0, stat)
    return comm(aa, bb) * wi


def err(g, w):
    return nrm(g.m - w.m)


print("Step 1: k, max over random n_i of |log w_k/(prod s^k) - Z_k|/s^(1-tau1), max length/(2^(k+1)R)")
for tau1 in (mp.mpf(1) / 2, mp.mpf(1) / 4):
    for e in (10, 20, 40):
        s = mp.mpf(10) ** (-e); R = int(mp.floor(s ** (-tau1)))
        row = []
        for k in (2, 3, 5, 8, 12):
            m1 = m2 = 0
            for _ in range(6):
                ns = [random.choice([1, R, random.randint(1, R)]) for _ in range(k)]
                w, Z = basic(random.choice('XY'), ns, s); pr = mp.mpf(1)
                for a in ns: pr *= a * s
                m1 = max(m1, nrm(log1p(w.m) / pr - Z) / s ** (1 - tau1)); m2 = max(m2, mp.mpf(w.n) / (2 ** (k + 1) * R))
            row.append(f"k={k}: {mp.nstr(m1, 3)}, {mp.nstr(m2, 3)}")
        print(f" tau1={float(tau1)} s=1e-{e} R={R:.1e}  " + " | ".join(row), flush=True)

print("Step 2: |log w - tV|/(s^k+s^(1-tau1)|t|), length/(k 2^(k+1) R), t up to the end of the range")
for tau1 in (mp.mpf(1) / 2, mp.mpf(1) / 4):
    for e in (10, 20, 40):
        s = mp.mpf(10) ** (-e); R = int(mp.floor(s ** (-tau1)))
        row = []
        for k in (3, 6, 9, 14):
            m1 = m2 = 0; ck = 2 ** ((k - 1) // 2); tmax = ck * (R * s) ** k / 2
            for kind in (('X', 'Y') if k % 2 else ('H',)):
                for t in (tmax, -tmax * mp.mpf(random.random()), ck * s ** k * mp.mpf('0.7'), tmax * s, s ** k * 12345):
                    w = step2(kind, k, t, s, R)
                    V = {'X': X, 'Y': Y, 'H': H}[kind]
                    m1 = max(m1, nrm(log1p(w.m) - V * t) / (s ** k + s ** (1 - tau1) * abs(t))); m2 = max(m2, mp.mpf(w.n) / (k * 2 ** (k + 1) * R))
            row.append(f"k={k}: {mp.nstr(m1, 3)}, {mp.nstr(m2, 3)}")
        print(f" tau1={float(tau1)} s=1e-{e}  " + " | ".join(row), flush=True)

print("Steps 3-6: random g with |g-1| = s^rho0")
A = mp.log(5) / mp.log(mp.mpf(3) / 2)
for tau1, e, imax in ((mp.mpf(1) / 2, 20, 3), (mp.mpf(1) / 2, 40, 2), (mp.mpf(1) / 3, 30, 2), (mp.mpf(1) / 4, 40, 1)):
    mp.mp.dps = int(e * (8 / tau1 + 3) * mp.mpf(3) / 2 * mp.mpf(1.5) ** imax) + 500   # precision needed for eps_imax
    tau1 = mp.mpf(1) / int(mp.nint(1 / tau1))
    s = mp.mpf(10) ** (-e); R = int(mp.floor(s ** (-tau1))); rho0 = 4 / tau1; M = 2 * rho0 + 1
    p, q, r = [mp.mpf(random.gauss(0, 1)) for _ in range(3)]
    Mx = mp.matrix([[p, q], [r, -p]]); g = W(expm1(Mx / nrm(Mx) * s ** rho0 * mp.mpf('0.999')), 0)
    stat = {}; prev = None; out = []
    for i in range(imax + 1):
        w = sk(g, i, M, s, R, tau1, rho0, stat); er = err(g, w)
        eps_i = er
        delta = er
        bound = s ** (-tau1) * (mp.log(1 / delta) / mp.log(1 / s)) ** A
        txt = f"i={i}: log_s(err)={float(mp.log(er) / mp.log(s)):.3f}, length/(5^i R)={mp.nstr(mp.mpf(w.n) / (mp.mpf(5) ** i * R), 4)}, length/bound={mp.nstr(w.n / bound, 4)}"
        if prev is not None: txt += f", err/prev^1.5={mp.nstr(er / prev ** 1.5, 3)}"
        prev = er; out.append(txt)
    print(f" tau1={float(tau1):.3f} rho0={float(rho0):.1f} M={float(M):.1f} s=1e-{e}: smallest gain in Step 3 = {stat['gain']:.3f} (needs >= 0.25)")
    for t in out: print("    " + t, flush=True)
