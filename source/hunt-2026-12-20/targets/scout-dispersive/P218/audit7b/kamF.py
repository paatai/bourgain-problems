# Audit of Theorem F, three independent tests.
# (1) Prop. 29, the KAM step with two radii, exact polynomial algebra (2 angles, 3 normal modes): P^high of size 1 at the radius rb, P^low of size e at the radius r = e rb/3.
# (2) Prop. 30(e): the coefficients of I_n I_n' and y_l I_n after the rotation, with the monomials of A (active, alpha != beta) taken out before the rotation.
# (3) (12.6): exact majorant norm of M o Op for random monomials M against the right hand side.
import os, sys, math
sys.dont_write_bytecode = True
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
src = open('../audit5/kamstep.py').read(); exec(src[:src.index('# ---- (2.1)-(2.3)')])

# ------------------------------------------------------------------ (1)
O2, O3 = (0,) * b, (0,) * n
def e_(i, m): return tuple(int(j == i) for j in range(m))
om = np.array([.7310, -.4127]); Om = np.array([.3391, -.8217, 1.1733])
N0 = {(O2, e_(i, b), O3, O3): om[i] for i in range(b)}; N0.update({(O2, O2, e_(a, n), e_(a, n)): Om[a] for a in range(n)})
def normal(m): return m[0] == O2 and m[2] == m[3]
def dvs(m): return -sum(m[0][i] * om[i] for i in range(b)) + sum((m[2][a] - m[3][a]) * Om[a] for a in range(n))
def cut(f, D, K): return {m: v for m, v in f.items() if deg(m) <= D and ab(m[0]) <= K and abs(v) > 1e-60}
w = [1., 3., 10.]; rb, s = .3, .9; res = []
H0 = randP(4, 2, 1., s, rb, w); H0 = {m: v for m, v in H0.items() if deg(m) >= 3}; c = 1 / Nrm(H0, s, rb, w); H0 = {m: c * v for m, v in H0.items()}
L0 = randP(2, 2, 1., s, rb, w)
print("(1) |P^high| = %.2f at rb = %.1f, degrees 3 and 4, %d monomials" % (Nrm(H0, s, rb, w), rb, len(H0)))
for e in (1e-2, 1e-3, 1e-4, 1e-5):
    r = e * rb / 3; eta = (2 * e)**.3
    Lo = {m: v * r**(2 - deg(m)) * rb**(deg(m) - 2) for m, v in L0.items()}; c = e / Nrm(Lo, s, r, w); Lo = {m: c * v for m, v in Lo.items()}     # |P^low|_{s,r,w} = e
    F = {m: -v / (1j * dvs(m)) for m, v in Lo.items() if not normal(m)}; Rn = {m: v for m, v in Lo.items() if normal(m)}
    S = add((1, N0), (1, Lo), (1, H0)); t = S
    for j in range(1, 4): t = {m: v / j for m, v in cut(br(t, F), 5, 6).items()}; S = add((1, S), (1, t))
    Pp = add((1, S), (-1, N0), (-1, Rn)); low2 = {m: v for m, v in Pp.items() if deg(m) <= 2}; hi = add((1, {m: v for m, v in Pp.items() if deg(m) >= 3}), (-1, H0))
    res.append((Nrm(low2, s / 2, r, w), Nrm(low2, s / 2, eta * r, w), Nrm(hi, s / 2, .8 * rb, w), Nrm(F, s / 2, r, w), Nrm(F, s / 2, rb, w)))
    print("  e = %.0e, r = %.0e: |F|_r = %.1e, |F|_rb = %.1e; |P_+^low| = %.1e at r, %.1e at eta r (claim <= eh^{5/4} = %.1e); |P_+^high-P^high|_{.8rb} = %.1e (claim <= eh^{0.85} = %.1e)" % ((e, r) + res[-1][3:] + (res[-1][0], res[-1][1], (2 * e)**1.25, res[-1][2], (2 * e)**.85)), flush=True)
print("  exponents (last decade): P_+^low at r: %.2f, at eta r: %.2f; P_+^high-P^high: %.2f" % tuple(math.log10(res[-2][i] / res[-1][i]) for i in (0, 1, 2)))

# ------------------------------------------------------------------ (2)
def quartic(A, a, bb, cc, dd): return np.einsum('xa,xb,xc,xd->abcd', A[:, a], A[:, bb], A[:, cc], A[:, dd])
def test30e(eps, ell, L=14, seed=3, res_pair=False):
    """chain: ring B_m = {0..2L-1}, ring B_{m+1} = {2L..6L-1}; out_m: centre within ell of the boundary, active if the distance is > ell/2; in_{m+1}: within ell."""
    g = np.random.default_rng(seed); Nn = 6 * L; V = g.uniform(-1, 1, Nn); cut_ = 2 * L
    if res_pair: V[cut_] = V[cut_ - 1] + eps / 5                                              # two resonant sites at the shell
    H = np.diag(V) + eps * (np.eye(Nn, k=1) + np.eye(Nn, k=-1)); W = np.zeros((Nn, Nn)); e = np.zeros(Nn)
    for I in (np.arange(cut_), np.arange(cut_, Nn)): e[I], W[np.ix_(I, I)] = np.linalg.eigh(H[np.ix_(I, I)])
    cen = np.abs(W).argmax(0); dp = cut_ - cen; dm = cen - cut_ + 1
    out = np.where((cen < cut_) & (dp <= ell))[0]; inn = np.where((cen >= cut_) & (dm <= ell))[0]; act = dp[out] > ell / 2; S = np.where((cen < cut_) & (dp > ell))[0]
    D = np.concatenate([1e-6 * g.uniform(-1, 1, len(out)), np.zeros(len(inn))]); Y = np.concatenate([out, inn]); mu, eta = np.linalg.eigh(W[:, Y].T @ H @ W[:, Y] + np.diag(D)); mu0, eta0 = np.linalg.eigh(W[:, Y].T @ H @ W[:, Y])
    psi = W[:, Y] @ eta0; x1 = np.arange(cut_); no = len(out)
    Q = quartic(W[x1], out, out, out, out)                                                    # sum_x psi_a psi_b psi_c psi_d, z_a z_b conj(z_c) conj(z_d)
    m = np.zeros(Q.shape, bool); ia = np.where(act)[0]
    for a in ia:
        for b1 in ia:
            for c1 in ia:
                for d1 in ia:
                    if sorted((a, b1)) != sorted((c1, d1)): m[a, b1, c1, d1] = True
    eo = eta[:no]
    def diagC(T4):                                                                            # C_nn' = d^2/dI dI' of the terms I_n I_n' of (lam/2) sum T4 q q qb qb (lam = 1)
        R = np.einsum('abcd,an,bk,cn,dk->nk', T4, eo, eo, eo, eo); R2 = np.einsum('abcd,an,bk,ck,dn->nk', T4, eo, eo, eo, eo); C = R + R2; return C * (1 - .5 * np.eye(len(C)))
    full = diagC(Q); wA = diagC(np.where(m, Q, 0.)); psiD = W[:, Y] @ eta; x2 = np.arange(cut_, Nn); Tp = (psiD[x2]**2).T @ psiD[x2]**2; outer = 2 * Tp * (1 - .5 * np.eye(len(Tp)))
    T = (psi**2).T @ psi**2; C = full - wA + outer; err = np.abs(C - 2 * T * (1 - .5 * np.eye(len(T)))).max()
    ly = np.abs(2 * (W[:, S]**2).T @ W[:, out]**2 @ eo**2 - 2 * (W[:, S]**2).T @ psi**2).max()
    naive = np.abs(diagC(Q) - diagC(np.where(np.einsum('abcd->abcd', np.array([[[[sorted((a, b1)) != sorted((c1, d1)) for d1 in range(no)] for c1 in range(no)] for b1 in range(no)] for a in range(no)])), Q, 0.)) + outer - 2 * T * (1 - .5 * np.eye(len(T)))).max()
    return no, act.sum(), len(inn), np.abs(wA).max(), err, ly, naive
print("(2) out_m modes, active ones, in_{m+1} modes; max contribution of A to C_nn'; max|C_nn'-2(1-delta/2)T_nn'|; the same for C_ln; for comparison: error if ALL monomials alpha != beta (also inactive ones) were removed before the rotation")
for eps, ell, rp in ((.02, 4, True), (.02, 8, True), (.1, 4, True), (.1, 8, True), (.1, 8, False), (.1, 12, True)):
    print("  eps = %.2f, ell = %2d, resonant pair %s: %d %d %d; %.1e; %.1e; %.1e; %.1e" % ((eps, ell, rp) + test30e(eps, ell, res_pair=rp)), flush=True)

# ------------------------------------------------------------------ (3)
def test126(trials=20000):
    g = np.random.default_rng(5); worst = -math.inf; wn = None
    for _ in range(trials):
        lrho = -g.uniform(200, 5000); rho_f = .0026; Str = -.1 * lrho; ell = g.uniform(20, 400); t = g.choice([0., 1., 1.5]); lr = lrho * g.choice([1., 310., g.uniform(1, 310)]); lrf = rho_f * lrho
        nl, nc, na = int(g.integers(0, 4)), int(g.integers(0, 8)) * int(g.integers(0, 3)), int(g.integers(0, 5)); D = 2 * nl + nc + na
        if D < 1: continue
        k = g.integers(-3, 4, 2) * (g.random() < .7); sig = np.array([3., 3.]); sp = np.array([40., 40.]); h = np.where(g.random(3) < .5, g.uniform(0, ell, 3), 0.); lw = t * h
        ls = g.integers(0, 2, nl); cs = g.integers(0, 2, nc); as_ = g.integers(0, 3, na); lq = math.log(3) + .4 * lrho; lQ = math.log(50.)
        # exact majorants (logarithms): |q_c| <= (2 rho+r^2)^{1/2} e^{Str}; dq/dtheta the same; dq/dy <= (1/2)(rho-r^2)^{-1/2}e^{Str}
        lqe = .5 * (math.log(2) + lrho + math.log1p(math.exp(2 * lr - lrho) / 2)) + Str; ldy = math.log(.5) - .5 * (lrho + math.log1p(-math.exp(2 * lr - lrho))) + Str
        base = ((sp - 2 * sig) * np.abs(k)).sum() + 2 * nl * lr + nc * lqe + na * lr - lw[as_].sum(); T = []
        for i in range(2):
            c1 = (ls == i).sum()
            if c1: T.append(math.log(c1) + base - 2 * lr)
            if k[i]: T.append(math.log(abs(k[i])) + base - 2 * lr)
            c2 = (cs == i).sum()
            if c2: T += [math.log(c2) + base - lqe + ldy, math.log(c2) + base - 2 * lr]
        ca = np.bincount(as_, minlength=3)
        for a in range(3):
            if ca[a]:
                T.append(math.log(ca[a]) + base - lr + lw[a] - lr + lw[a])
                for a2 in range(3):
                    mm = ca[a] * (ca[a2] - (a == a2))
                    if mm > 0: T.append(math.log(mm) + base - 2 * lr + 2 * lw[a] + 2 * lw[a2])
        if not T: continue
        so = np.sort(lw[as_])[::-1]; lom = max(sum(so[:u]) - sum(so[u:]) for u in range(0, 3)) if na else 0.
        rhs = lQ + 2 * math.log(D + 1e-9) + nc * (lq - lrf) + (2 * nl + na - 2) * (lr - lrf) + (sp * np.abs(k)).sum() + (D - 2) * lrf + lom
        q = max(T) - rhs
        if q > worst: worst = q; wn = (nl, nc, na, k.tolist(), t)
    return worst, wn
v, wn = test126(); print("(3) (12.6): largest log(lhs/rhs) over 20000 random monomials = %.2f (must be <= 0), at (|l|, nu, j, k, t) = %s" % (v, wn))
