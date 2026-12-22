# Audit of Theorem G: two stages of the scheme (13.5 - 13.7) in exact polynomial algebra, p = 2 and 3.
# Chain with 6 sites.  Ring 1 = {1,2,3}: mode 1 is opened, 2 waits and is active, 3 waits and is inactive (it sits at the boundary).  Ring 2 = {4,5,6}: modes 4, 5 belong to the shell block, 6 is a pure ring mode.
# Stage 1: Birkhoff normal form (only monomials in the active modes 1, 2 are removed), opening of mode 1, KAM steps.  Checked: (c1), (c2), (c3).
# Stage 2: rotation of the shell block {2,3,4,5}, normal form of degree 3..2p+2 around the torus.  Checked: Prop. 38 (b'), (e), size of chi_D for D <= 2p+1.  Own code, own bracket.
import os; os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np, itertools, math, time, sys
from collections import defaultdict
# monomial = (k, l, al, be); k, l tuples for the angles, al, be for the normal modes; bracket {f,g} = f_th g_y - f_y g_th - i (f_z g_zb - f_zb g_z)
deg = lambda m: 2 * sum(m[1]) + sum(m[2]) + sum(m[3])
low = lambda t, i: t[:i] + (t[i] - 1,) + t[i+1:]
plus = lambda a, b: tuple(x + y for x, y in zip(a, b))
def br(f, g, Dmax):
    r = defaultdict(float); b = len(next(iter(f))[0]); n = len(next(iter(f))[2])
    def prod(A, B, c):
        B = sorted(B, key=lambda t: deg(t[0])); dB = [deg(t[0]) for t in B]
        for m, v in A:
            dm = deg(m)
            for (q, w), dq in zip(B, dB):
                if dm + dq > Dmax: break
                r[(plus(m[0], q[0]), plus(m[1], q[1]), plus(m[2], q[2]), plus(m[3], q[3]))] += c * v * w
    # coefficients are kept in the form f = sum coef, F = i * (real coef): f_th = i k f, so all numbers stay real if one factor i is taken out
    for i in range(b):
        fy = [((m[0], low(m[1], i), m[2], m[3]), m[1][i] * v) for m, v in f.items() if m[1][i]]; gy = [((m[0], low(m[1], i), m[2], m[3]), m[1][i] * v) for m, v in g.items() if m[1][i]]
        prod([(m, m[0][i] * v) for m, v in f.items() if m[0][i]], gy, 1.); prod(fy, [(m, m[0][i] * v) for m, v in g.items() if m[0][i]], -1.)
    for x in range(n):
        fz = [((m[0], m[1], low(m[2], x), m[3]), m[2][x] * v) for m, v in f.items() if m[2][x]]; fb = [((m[0], m[1], m[2], low(m[3], x)), m[3][x] * v) for m, v in f.items() if m[3][x]]
        gz = [((m[0], m[1], low(m[2], x), m[3]), m[2][x] * v) for m, v in g.items() if m[2][x]]; gb = [((m[0], m[1], m[2], low(m[3], x)), m[3][x] * v) for m, v in g.items() if m[3][x]]
        prod(fz, gb, -1.); prod(fb, gz, 1.)
    return {m: v for m, v in r.items() if abs(v) > 1e-26}          # this is {f,g}/i
def lin(*fs):
    r = defaultdict(float)
    for c, f in fs:
        for m, v in f.items(): r[m] += c * v
    return {m: v for m, v in r.items() if abs(v) > 1e-26}
def step(K, om, Om, sel, Dmax, jmax=4):
    """remove the monomials with sel(m): F = i f, {N0,F} = -K'; returns K o X_F^1 + (N0 o X_F^1 - N0) and f.   {N0, i f m} = i^2 dvs f m = -dvs f m, dvs = -k.om+(al-be).Om; so f = v/dvs"""
    Kp = {m: v for m, v in K.items() if sel(m)}
    if not Kp: return K, {}
    f = {m: v / (-np.dot(m[0], om) + np.dot(np.subtract(m[2], m[3]), Om)) for m, v in Kp.items()}
    R = lin((1, K), (-1, Kp)); a = K; c = Kp
    for j in range(1, jmax + 1):
        if a: a = {m: -v for m, v in br(a, f, Dmax).items()}       # {., i f} = i * i * br = -br
        if c: c = {m: -v for m, v in br(c, f, Dmax).items()}
        R = lin((1, R), (1 / math.factorial(j), a or {}), (-1 / math.factorial(j + 1), c or {}))
        if not a: break
    return R, f
def form(A, p, n, coef, b):
    """coef * sum_x |sum_n A[x,n] q_n|^{2p+2}"""
    al = [a for a in itertools.product(range(p + 2), repeat=n) if sum(a) == p + 1]; mult = {a: math.factorial(p+1) / np.prod([math.factorial(i) for i in a]) for a in al}
    P = np.array([mult[a] * np.prod(A**np.array(a), axis=1) for a in al]); G = coef * P @ P.T; o = (0,) * b
    return {(o, o, al[i], al[j]): G[i, j] for i in range(len(al)) for j in range(len(al)) if abs(G[i, j]) > 1e-26}
def mulp(f, g):
    r = defaultdict(float)
    for a, v in f.items():
        for c, w in g.items(): r[plus(a, c)] += v * w
    return r
def linsub(f, B, nnew):
    """z_a = sum_c B[a,c] q_c"""
    r = defaultdict(float); n = B.shape[0]; e = [tuple(int(i == c) for i in range(nnew)) for c in range(nnew)]; o = (0,) * nnew; cache = {}
    def pw(al):
        if al not in cache:
            P = {o: 1.}
            for a in range(n):
                for _ in range(al[a]): P = mulp(P, {e[c]: B[a, c] for c in range(nnew) if B[a, c] != 0})
            cache[al] = P
        return cache[al]
    for m, v in f.items():
        for a1, v1 in pw(m[2]).items():
            for a2, v2 in pw(m[3]).items(): r[(m[0], m[1], a1, a2)] += v * v1 * v2
    return {m: v for m, v in r.items() if abs(v) > 1e-26}
binom = lambda a, i: np.prod([(a - j) / (j + 1) for j in range(i)]) if i else 1.
isact = lambda m: m[0] == (0,) * len(m[0]) and m[2] == m[3]
def run(p, eps, V, rho, g=0., NF=3, verbose=True):
    t0 = time.time(); H = np.diag(V) + eps * (np.eye(6, k=1) + np.eye(6, k=-1)); I1, I2 = np.arange(3), np.arange(3, 6)
    def eig(I):
        E, W = np.linalg.eigh(H[np.ix_(I, I)]); P = np.abs(W).argmax(0); o = np.argsort(P); return E[o], W[:, o]
    E1, W1 = eig(I1); E2, W2 = eig(I2)
    # ---- stage 1: Birkhoff normal form in q_1, q_2, q_3 (degree 2pj+2, j = 1..NF), only monomials without q_3
    Dm = 2 * p * (NF + 1) + 2; K = lin((1, form(W1, p, 3, 1 / (p + 1), 0)), (g, form(W1, p + 1, 3, 1 / (p + 2), 0))) if g else form(W1, p, 3, 1 / (p + 1), 0)
    degs = range(2 * p + 2, 2 * p * NF + 3, 2)
    for D in degs: K, _ = step(K, np.zeros(0), E1, lambda m: deg(m) == D and m[2][2] + m[3][2] == 0 and m[2] != m[3], Dm)
    # ---- opening of mode 1: q_1 = (rho+y)^{1/2} e^{-i theta}
    D2 = 2 * p + 4; P = defaultdict(float)
    for m, v in K.items():
        a, c = m[2][0], m[3][0]; rest = deg(m) - a - c
        for l in range(0, (D2 - rest) // 2 + 1): P[((c - a,), (l,), m[2][1:], m[3][1:])] += v * binom((a + c) / 2, l) * rho**((a + c) / 2 - l)
    P = dict(P); om = E1[:1].copy(); Om = E1[1:].copy(); lo = []
    for it in range(6):                                                                        # KAM steps
        nl = {m: v for m, v in P.items() if deg(m) <= 2 and isact(m)}
        for m, v in nl.items():
            if m[1] == (1,): om += v
            for a in range(2):
                if m[2][a] == 1: Om[a] += v
        P = {m: v for m, v in P.items() if m not in nl}; lo.append(max([abs(v) for m, v in P.items() if deg(m) <= 2] + [0.]))
        if lo[-1] < 1e-18: break
        P, _ = step(P, om, Om, lambda m: deg(m) <= 2, D2, 3)
    Ph = {m: v for m, v in P.items() if 3 <= deg(m) <= 2 * p + 2}
    if verbose: print("p = %d, eps = %.3f, rho = %.0e, V = %s, f = t^p%s\n  stage 1: normal form up to degree %d, %d monomials; P^low during the KAM steps: %s" % (p, eps, rho, V, " + %g t^{p+1}" % g if g else "", degs[-1], len(K), " ".join("%.0e" % x for x in lo)))
    for D in range(3, 2 * p + 2):
        z = [abs(v) for m, v in Ph.items() if deg(m) == D and isact(m) and m[2][1] == 0]; e = [abs(v) for m, v in Ph.items() if deg(m) == D and not isact(m) and m[2][1] + m[3][1] == 0]; q3 = [abs(v) for m, v in Ph.items() if deg(m) == D and m[2][1] + m[3][1] > 0]
        if verbose: print("  (c1) D = %d: largest coefficient of Z_D (functions of the actions, active modes) %.1e; of the other monomials in the active modes %.1e; of the monomials with the inactive boundary mode %.1e" % (D, max(z + [0.]), max(e + [0.]), max(q3 + [0.])))
    # (c2), (c3): coefficients of degree 2p+2 with k = 0, |l| <= 1
    F6 = form(W1[:, 1:], p, 2, 1 / (p + 1), 1); F4 = {}
    for x in range(3): F4 = lin((1, F4), ((p + 1) * W1[x, 0]**2, form(W1[x:x+1, 1:], p - 1, 2, 1., 1)))
    tgt = {m: v for m, v in F6.items() if not (m[2][1] + m[3][1] == 0 and m[2] != m[3])}; tgt.update({(m[0], (1,), m[2], m[3]): v for m, v in F4.items() if not (m[2][1] + m[3][1] == 0 and m[2] != m[3])})
    got = {m: v for m, v in Ph.items() if deg(m) == 2 * p + 2 and m[0] == (0,) and m[1][0] <= 1}; er = max(abs(got.get(m, 0.) - tgt.get(m, 0.)) for m in set(got) | set(tgt))
    if verbose: print("  (c2), (c3): largest coefficient %.2f, largest error %.1e = %.1e rho = %.1e rho^p" % (max(abs(v) for v in tgt.values()), er, er / rho, er / rho**p))
    # ---- stage 2
    B0 = np.diag(np.concatenate([E1[1:], E2[:2]])); gm = eps * np.outer(W1[2, 1:], W2[0, :2]); B0[:2, 2:] = gm; B0[2:, :2] = gm.T; Dd = np.concatenate([Om - E1[1:], np.zeros(2)])
    def srt(M):
        mu, eta = np.linalg.eigh(M); o = list(range(4)); return mu, eta * np.sign(eta[np.abs(eta).argmax(0), range(4)])
    mu0, eta0 = srt(B0); mu, eta = srt(B0 + np.diag(Dd))
    def full(et):
        A = np.zeros((6, 5)); A[:3, :4] = W1[:, 1:] @ et[:2]; A[3:, :4] = W2[:, :2] @ et[2:]; A[3:, 4] = W2[:, 2]; return A
    psi, psiD = full(eta0), full(eta); Rot = np.zeros((2, 5)); Rot[:, :4] = eta[:2]
    K = lin((1, linsub(Ph, Rot, 5)), (1, form(psiD[3:], p, 5, 1 / (p + 1), 1))); OmN = np.concatenate([mu, E2[2:]]); chi = {}
    for D in range(3, 2 * p + 3):
        K, f = step(K, om, OmN, lambda m: deg(m) == D and m[1][0] <= 1 and not isact(m), 2 * p + 2)
        chi[D] = (len(f), max([abs(v) for v in f.values()] + [0.]))
    if verbose: print("  stage 2: shell block, eta^0(a,c)^2 for the waiting modes:", np.array2string(eta0[:2]**2, precision=5, suppress_small=False).replace("\n", ""), "\n  chi_D (number of monomials, largest coefficient):", "; ".join("D = %d: %d, %.1e" % ((D,) + chi[D]) for D in chi))
    bad = [m for m, v in K.items() if deg(m) <= 2 * p + 1 and m[2][4] + m[3][4] > 0]; e5 = lambda n, q: tuple(q if i == n else 0 for i in range(5))
    C = np.zeros((6, 5)); ps = np.zeros((6, 6)); ps[:3, 0] = W1[:, 0]; ps[:, 1:] = psi
    for n0 in range(5):
        C[0, n0] = K.get(((0,), (1,), e5(n0, p), e5(n0, p)), 0.)
        for n in range(5):
            a = plus(e5(n0, p), e5(n, 1)); C[n + 1, n0] = K.get(((0,), (0,), a, a), 0.) * (p + 1 if n == n0 else 1)
    T = (ps**2).T @ psi**(2 * p); Fac = (p + 1) * np.ones((6, 5)); Fac[1:, :] -= p * np.eye(5); er = np.abs(C - Fac * T)
    if verbose: print("  (b'): %d monomials of degree <= %d with the pure ring mode 6; (e): max|C_{n n0}-(p+1-p delta)T^(p)| = %.1e = %.1e rho = %.1e rho^p (row of the old mode %.1e; largest entry %.2f)  (%.0f s)" % (len(bad), 2 * p + 1, er.max(), er.max() / rho, er.max() / rho**p, er[0].max(), (Fac * T).max(), time.time() - t0), flush=True)
    return dict(om=om, Om=OmN, K=K, C=C, psi=ps, H=H, er=er.max())
if __name__ == "__main__":
    Vres = [.93, -.41, .214, .210, -.75, .55]; Vno = [.93, -.41, .21, -.85, .55, .02]
    for V in (Vres, Vno):
        for rho in (1e-2, 1e-3, 1e-4): run(2, .02, V, rho)
    run(2, .02, Vres, 1e-3, g=3.)
    for NF in (1, 2, 3): print("--- length of the first normal form: NF = %d" % NF); run(2, .02, Vres, 1e-2, NF=NF)
    for rho in (3e-2, 3e-3): run(3, .02, Vres, rho, NF=2)
