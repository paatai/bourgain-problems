#!/usr/bin/env python3
"""End-to-end run of the scheme of CONSTRUCTOR4-frozen-1350.md on a small system (floating point; a test of the
bookkeeping, not a proof).  p = 1, chain of 4 sites, fixed hopping, two tangential modes S = {s1,s2}, two normal modes.
 1. Birkhoff normal form with J = 1 (one generating function), Hamiltonian kept up to degree DMAX in (q,qt).
 2. Coordinates of Section 3 around y0.  A_0 = {s1,s2,n1};  A_1 = A_2 = ... = {s1,s2,n1,n2}: the mode n2 enters in Step 6.
 3. KAM steps exactly with the formulas of Section 4: g, Qh, operators L_0..L_5, Phi_nu = time-one map of F_nu,
    Psi_{nu+1} = Psi_nu o Phi_nu, and the normal form (4.1) of the text (Z(I(y)), d_nZ, sums of g_nu', Qh_nu').
 4. Checks at every step: k = 0 terms, Hermitian Qh, size of P_nu, and at the end U(th + t om) against a direct
    integration of (NLS) on the chain.
"""
import itertools
import math
import sys
import time
import numpy as np
from scipy.integrate import solve_ivp

np.set_printoptions(linewidth=170, precision=6)
t00 = time.time()
lam, hop = 1.0, 0.12
V = np.array([0.93, -1.27, 1.71, -0.38])
nm = 4
CASE = sys.argv[1] if len(sys.argv) > 1 else "F"
H0 = np.diag(V) + hop * (np.eye(nm, k=1) + np.eye(nm, k=-1))
if CASE == "1":          # S = {one mode}: site 1 is disconnected (its mode stays exactly 0), the chain is 0-2-3
    H0 = np.diag(V).astype(float)
    for a_, b_ in ((0, 2), (2, 3)):
        H0[a_, b_] = H0[b_, a_] = hop
E, U = np.linalg.eigh(H0)
psi = U.T                                   # psi[n,x]
T = np.einsum('ax,bx,cx,dx->abcd', psi, psi, psi, psi)
# order of the modes: S = two modes, then normal modes
sites = np.abs(psi).argmax(1)
perm = [int(np.nonzero(sites == s)[0][0]) for s in (0, 1, 2, 3)]
E, psi = E[perm], psi[perm]
T = np.einsum('ax,bx,cx,dx->abcd', psi, psi, psi, psi)
print("eigenvalues (s1,s2,n1,n2):", E, " max psi^2:", (psi ** 2).max(1))
y0 = np.array([0.030, 0.022])
DMAX = 12

# ------------------------------------------------------------------ polynomials in (q,qt): dict (i1..i4,j1..j4)->c


def pbr(G, F, dmax):
    """{G,F} = -i sum_n (G_qn F_qtn - G_qtn F_qn)"""
    out = {}
    Fl = [(m, c, sum(m)) for m, c in F.items()]
    for mg, cg in G.items():
        sg = sum(mg)
        for mf, cf, sf in Fl:
            if sg + sf - 2 > dmax:
                continue
            for n in range(nm):
                w = mg[n] * mf[nm + n] - mg[nm + n] * mf[n]
                if w:
                    t = [x + y for x, y in zip(mg, mf)]
                    t[n] -= 1; t[nm + n] -= 1
                    t = tuple(t)
                    out[t] = out.get(t, 0) - 1j * w * cg * cf
    return {m: c for m, c in out.items() if abs(c) > 1e-18}


def padd(*L):
    out = {}
    for s, F in L:
        for m, c in F.items():
            out[m] = out.get(m, 0) + s * c
    return out


Pq = {}
for a, b, c, d in itertools.product(range(nm), repeat=4):
    m = [0] * 8
    m[a] += 1; m[b] += 1; m[nm + c] += 1; m[nm + d] += 1
    m = tuple(m)
    Pq[m] = Pq.get(m, 0) + lam / 2 * T[a, b, c, d]
Z1, F1q = {}, {}
for m, c in Pq.items():
    if m[:nm] == m[nm:]:
        Z1[m] = c
    else:
        F1q[m] = 1j * c / sum(E[n] * (m[n] - m[nm + n]) for n in range(nm))
print("smallest divisor of the first normal form step:", min(abs(sum(E[n] * (m[n] - m[nm + n]) for n in range(nm))) for m in F1q))
# (H0+P)oPhi = H0 + Z1 + sum_{i>=1} [ ad^i P / i! + ad^i (Z1-P)/(i+1)! ]
R = {}
adP, adZP = Pq, padd((1, Z1), (-1, Pq))
i = 1
while 4 + 2 * i <= DMAX:
    adP, adZP = pbr(adP, F1q, DMAX), pbr(adZP, F1q, DMAX)
    R = padd((1, R), (1 / math.factorial(i), adP), (1 / math.factorial(i + 1), adZP))
    i += 1
print("normal form done, terms in R:", len(R), " time %.1f" % (time.time() - t00))

# ------------------------------------------------------------------ functions of (y,th,z,zt) around y0
KM, MY, DZ = 6, 3, 4          # |k_s| <= KM, order in Y = y-y0, degree in (z,zt)
rk, rm, rz = 4 * KM + 1, 2 * MY + 1, 2 * DZ + 1
# key: k1 (offset), m1, m2, a1, a2, b1, b2;  k2 is determined by gauge invariance k1+k2 = |a|-|b|
W = np.array([rm * rm * rz ** 4, rm * rz ** 4, rz ** 4, rz ** 3, rz ** 2, rz, 1], dtype=np.int64)
exps = []
for a1, a2, b1, b2 in itertools.product(range(DZ + 1), repeat=4):
    if a1 + a2 + b1 + b2 > DZ:
        continue
    for k1 in range(-KM, KM + 1):
        k2 = a1 + a2 - b1 - b2 - k1
        if abs(k2) > KM:
            continue
        for m1 in range(MY + 1):
            for m2 in range(MY + 1 - m1):
                exps.append((k1, k2, m1, m2, a1, a2, b1, b2))
EX = np.array(exps, dtype=np.int64)
NT = len(EX)
key = (EX[:, [0, 2, 3, 4, 5, 6, 7]] * W).sum(1)
OFF = 2 * KM * W[0]
table = np.full(rk * W[0], -1, dtype=np.int32)
table[key + OFF] = np.arange(NT)
index = {e: i for i, e in enumerate(exps)}
deg = EX[:, 4:].sum(1)
ordY = EX[:, 2] + EX[:, 3]
k0 = (EX[:, 0] == 0) & (EX[:, 1] == 0)
print("terms in a function:", NT)


def deriv(f, var):
    """list of (key, coeff) of a derivative; var = ('th',s), ('y',s), ('z',n), ('zt',n)"""
    kind, i = var
    if kind == 'th':
        c = 1j * EX[:, i] * f
        k = key
    else:
        col = {'y': 2, 'z': 4, 'zt': 6}[kind] + i
        c = EX[:, col] * f
        k = key - W[col - 1]
    nz = np.nonzero(np.abs(c) > 1e-22)[0]
    return k[nz], c[nz]


def bracket(G, F):
    out = np.zeros(NT, dtype=complex)
    pairs = [(('th', s), ('y', s), 1.0) for s in range(2)] + [(('y', s), ('th', s), -1.0) for s in range(2)] + \
            [(('z', n), ('zt', n), -1j) for n in range(2)] + [(('zt', n), ('z', n), 1j) for n in range(2)]
    for vg, vf, s in pairs:
        kg, cg = deriv(G, vg)
        kf, cf = deriv(F, vf)
        if len(kg) == 0 or len(kf) == 0:
            continue
        if len(kf) > len(kg):
            kg, cg, kf, cf = kf, cf, kg, cg
        for kk, cc in zip(kf, cf):
            t = kg + kk + OFF
            good = (t >= 0) & (t < len(table))
            idx = np.where(good, table[np.where(good, t, 0)], -1)
            ok = idx >= 0
            np.add.at(out, idx[ok], s * cc * cg[ok])
    return out


def halfpow(e, y):
    """Taylor coefficients of y^{e/2} at y up to order MY"""
    c, out = 1.0, []
    for m in range(MY + 1):
        out.append(c * y ** (e / 2 - m) / math.factorial(m))
        c *= (e / 2 - m)
    return out


def to_coord(F, modes):
    """polynomial in q restricted to the given modes (0,1 tangential; 2,3 normal) -> array"""
    out = np.zeros(NT, dtype=complex)
    lost = 0.0
    for m, c in F.items():
        if any(m[n] + m[nm + n] and n not in modes for n in range(nm)):
            continue
        a1, a2, b1, b2 = m[2], m[3], m[nm + 2], m[nm + 3]
        k1, k2 = m[nm] - m[0], m[nm + 1] - m[1]
        h1, h2 = halfpow(m[0] + m[nm], y0[0]), halfpow(m[1] + m[nm + 1], y0[1])
        for m1 in range(MY + 1):
            for m2 in range(MY + 1 - m1):
                j = index.get((k1, k2, m1, m2, a1, a2, b1, b2))
                if j is None:
                    if a1 + a2 + b1 + b2 <= DZ:
                        lost = max(lost, abs(c * h1[0] * h2[0]))
                    continue
                out[j] += c * h1[m1] * h2[m2]
    return out, lost


H0q = {tuple(1 if x in (n, nm + n) else 0 for x in range(8)): E[n] for n in range(nm)}
Hq = padd((1, H0q), (1, Z1), (1, R))


def normal_form_Z(modes):
    """E.y + Z(I(y)) + sum_{n normal in modes} (E_n + d_nZ(I(y))) z_n zt_n  as an array (here Z = Z_1, exact in Y: quadratic)"""
    out = np.zeros(NT, dtype=complex)
    S = np.einsum('ax,bx->ab', psi ** 2, psi ** 2)
    # Z_1 = (lam/2)[ sum T_nn I_n^2 + 4 sum_{n<m} T_nm I_n I_m ]
    has = [1.0 if s in modes else 0.0 for s in (0, 1)]          # S_nu: I(y) has the entries y_s, s in S_nu, only
    y0_full = y0
    h = lambda y: E[0] * y[0] * has[0] + E[1] * y[1] * has[1] + lam / 2 * (S[0, 0] * y[0] ** 2 * has[0] + S[1, 1] * y[1] ** 2 * has[1] + 4 * S[0, 1] * y[0] * y[1] * has[0] * has[1])
    out[index[(0,) * 8]] = h(y0)
    out[index[(0, 0, 1, 0, 0, 0, 0, 0)]] = has[0] * (E[0] + lam * (S[0, 0] * y0[0] + 2 * S[0, 1] * y0[1] * has[1]))
    out[index[(0, 0, 0, 1, 0, 0, 0, 0)]] = has[1] * (E[1] + lam * (S[1, 1] * y0[1] + 2 * S[0, 1] * y0[0] * has[0]))
    out[index[(0, 0, 2, 0, 0, 0, 0, 0)]] = has[0] * lam / 2 * S[0, 0]
    out[index[(0, 0, 0, 2, 0, 0, 0, 0)]] = has[1] * lam / 2 * S[1, 1]
    out[index[(0, 0, 1, 1, 0, 0, 0, 0)]] = has[0] * has[1] * lam * 2 * S[0, 1]
    for n in modes:
        if n < 2:
            continue
        e = [0, 0]; e[n - 2] = 1
        out[index[(0, 0, 0, 0, *e, *e)]] += E[n] + 2 * lam * (S[0, n] * y0[0] * has[0] + S[1, n] * y0[1] * has[1])
        out[index[(0, 0, 1, 0, *e, *e)]] += 2 * lam * S[0, n] * has[0]
        out[index[(0, 0, 0, 1, *e, *e)]] += 2 * lam * S[1, n] * has[1]
    return out


def conj_ok(f):
    """reality: coefficient of (-k,m,b,a) is the conjugate"""
    worst = 0
    for i in np.nonzero(np.abs(f) > 1e-14)[0]:
        k1, k2, m1, m2, a1, a2, b1, b2 = EX[i]
        j = index[(-k1, -k2, m1, m2, b1, b2, a1, a2)]
        worst = max(worst, abs(f[i] - np.conj(f[j])))
    return worst


Ylist = [(m1, m2) for m1 in range(MY + 1) for m2 in range(MY + 1 - m1)]


def series(f, k, ab):
    """Y-series of the coefficient of e^{ik.th} z^a zt^b"""
    return {m: f[index[(*k, *m, *ab)]] if (*k, *m, *ab) in index else 0.0 for m in Ylist}


def solve_series(Lser, bser, n):
    """solve L(Y) x(Y) = b(Y) as power series"""
    L0inv = np.linalg.inv(Lser[(0, 0)])
    x = {}
    for m in sorted(Ylist, key=sum):
        rhs = np.array(bser[m], dtype=complex)
        for m2 in Ylist:
            if m2 != (0, 0) and m2[0] <= m[0] and m2[1] <= m[1]:
                rhs = rhs - Lser[m2] @ x[(m[0] - m2[0], m[1] - m2[1])]
        x[m] = L0inv @ rhs
    return x


minv = {}


def kam_step(N, P, modes, nu, Kcut):
    """returns F, Nh following Step 3"""
    norm = [n for n in modes if n >= 2]
    nn = len(norm)
    e = {n: tuple(1 if j == n - 2 else 0 for j in range(2)) for n in norm}
    z2 = (0, 0)
    # om_s and Q as Y-series from N
    Qs = {m: np.array([[N[index[(0, 0, *m, *e[b], *e[a])]] for b in norm] for a in norm], dtype=complex).reshape(nn, nn) for m in Ylist}
    hs = {m: N[index[(0, 0, *m, 0, 0, 0, 0)]] for m in Ylist}
    oms = [{m: (m[s] + 1) * hs.get((m[0] + (s == 0), m[1] + (s == 1)), 0.0) for m in Ylist} for s in range(2)]
    herm = max(np.abs(Q - Q.conj().T).max() for Q in Qs.values()) if nn else 0
    low = (deg <= 2) & (np.abs(EX[:, 0]) + np.abs(EX[:, 1]) <= Kcut)
    # k = 0 terms of degree <= 2
    bad = [tuple(EX[i]) for i in np.nonzero(k0 & (deg <= 2) & (np.abs(P) > 0))[0] if EX[i, 4:6].sum() != EX[i, 6:8].sum()]
    assert not bad
    Nh = np.where(k0 & (deg <= 2), P, 0)
    Qh = np.array([[P[index[(0, 0, 0, 0, *e[b], *e[a])]] for b in norm] for a in norm]).reshape(nn, nn)
    F = np.zeros(NT, dtype=complex)
    ks = sorted({(int(EX[i, 0]), int(EX[i, 1])) for i in np.nonzero(low & ~k0 & (np.abs(P) > 1e-20))[0]})
    kom = lambda k: {m: k[0] * oms[0][m] + k[1] * oms[1][m] for m in Ylist}
    mind = {i: 1e9 for i in range(6)}
    Id = np.eye(nn)
    # degree 0
    for k in ks:
        if sum(k) == 0:
            kk = kom(k)
            b = series(P, k, (0, 0, 0, 0))
            x = solve_series({m: np.array([[1j * kk[m]]]) for m in Ylist}, {m: [b[m]] for m in Ylist}, 1)
            mind[0] = min(mind[0], abs(kk[(0, 0)]))
            for m in Ylist:
                F[index[(*k, *m, 0, 0, 0, 0)]] = x[m][0]
    # degree 1
    for k in ks:
        kk = kom(k)
        if sum(k) == 1 and nn:
            b = {m: [-1j * series(P, k, (*e[n], 0, 0))[m] for n in norm] for m in Ylist}
            L = {m: kk[m] * Id - Qs[m].T for m in Ylist}
            mind[1] = min(mind[1], np.abs(np.linalg.eigvals(L[(0, 0)])).min())
            x = solve_series(L, b, nn)
            for m in Ylist:
                for j, n in enumerate(norm):
                    F[index[(*k, *m, *e[n], 0, 0)]] = x[m][j]
        if sum(k) == -1 and nn:
            b = {m: [-1j * series(P, k, (0, 0, *e[n]))[m] for n in norm] for m in Ylist}
            L = {m: kk[m] * Id + Qs[m] for m in Ylist}
            mind[2] = min(mind[2], np.abs(np.linalg.eigvals(L[(0, 0)])).min())
            x = solve_series(L, b, nn)
            for m in Ylist:
                for j, n in enumerate(norm):
                    F[index[(*k, *m, 0, 0, *e[n])]] = x[m][j]
    # P' = P2 + {<zt,Qz>,F0}: the added term - sum_s <zt,dQ/dy_s z> dF0/dth_s
    quadN = np.where(k0 & (deg == 2), N, 0)
    F0 = np.where(deg == 0, F, 0)
    Pp = np.where(deg == 2, P, 0) + bracket(quadN, F0)
    for k in ks:
        if not nn:
            break
        kk = kom(k)
        s = sum(k)
        if s not in (2, 0, -2):
            continue
        pos = [(i, j) for i in range(nn) for j in range(nn)]

        def coef(i, j, m):
            """entry (i,j) of A', B', C'"""
            ei, ej = e[norm[i]], e[norm[j]]
            ss = tuple(a + b for a, b in zip(ei, ej))
            if s == 2:
                return (2 if i == j else 1) * series(Pp, k, (*ss, 0, 0))[m]
            if s == -2:
                return (2 if i == j else 1) * series(Pp, k, (0, 0, *ss))[m]
            return series(Pp, k, (*ej, *ei))[m]
        L = {}
        for m in Ylist:
            Q = Qs[m]
            left, right = {2: (-Q.T, -Q), 0: (Q, -Q), -2: (Q, Q.T)}[s]
            # vec with index (i,j): (left X)_{ij} = sum left_{ii'} X_{i'j};  (X right)_{ij} = sum X_{ij'} right_{j'j}
            L[m] = kk[m] * np.eye(nn * nn) + np.kron(left, Id) + np.kron(Id, right.T)
        b = {m: [-1j * coef(i, j, m) for i, j in pos] for m in Ylist}
        which = {2: 4, 0: 3, -2: 5}[s]
        mind[which] = min(mind[which], np.abs(np.linalg.eigvals(L[(0, 0)])).min())
        x = solve_series(L, b, nn * nn)
        for m in Ylist:
            for (i, j), val in zip(pos, x[m]):
                ei, ej = e[norm[i]], e[norm[j]]
                ss = tuple(a + b for a, b in zip(ei, ej))
                if s == 2:
                    F[index[(*k, *m, *ss, 0, 0)]] += val / 2
                elif s == -2:
                    F[index[(*k, *m, 0, 0, *ss)]] += val / 2
                else:
                    F[index[(*k, *m, *ej, *ei)]] += val
    # check (4.7) inside the truncation (orders <= MY-1 in Y are exact)
    res = bracket(N, F) + np.where(low, P, 0) - Nh
    r47 = np.abs(res[(deg <= 2) & (ordY <= MY - 1)]).max()
    print(f"  step {nu}: Q Hermitian defect {herm:.1e}; Qh Hermitian defect {np.abs(Qh-Qh.conj().T).max():.1e}; |k0 terms| {np.abs(Nh).max():.2e}; "
          f"(4.7) residual in degree <= 2: {r47:.1e}; F real defect {conj_ok(F):.1e}; smallest |eigenvalue| of L_0..L_5: " + " ".join(f"{v:.3g}" for v in mind.values() if v < 1e9))
    return F, Nh


def lie(Hf, F, nmax=7):
    out, term = Hf.copy(), Hf
    for n in range(1, nmax + 1):
        term = bracket(term, F)
        out = out + term / math.factorial(n)
        if np.abs(term).max() < 1e-19:
            break
    return out


scaleY = y0.min()
r = 0.02


def size(P, dmax=2):
    """weighted size: Y ~ 0.05 y0, |z| ~ r"""
    w = np.abs(P) * (0.05 * y0[0]) ** EX[:, 2] * (0.05 * y0[1]) ** EX[:, 3] * r ** deg
    return w[deg <= dmax].sum(), w[deg > dmax].sum()


# ---- the iteration --------------------------------------------------------------------------------------------
if CASE == "1":          # S = {0}: the normal mode 2 is there from the start, the normal mode 3 enters at step 1
    A = [[0, 2], [0, 2, 3], [0, 2, 3], [0, 2, 3]]
elif CASE == "F":        # S = {0,1} from the start, the normal mode 3 enters at step 1
    A = [[0, 1, 2], [0, 1, 2, 3], [0, 1, 2, 3], [0, 1, 2, 3]]
elif CASE == "I":        # case (I): the TANGENTIAL mode 1 enters at step 1, the normal mode 3 at step 2
    A = [[0, 2], [0, 1, 2], [0, 1, 2, 3], [0, 1, 2, 3], [0, 1, 2, 3]]
print("configuration", CASE, A)
Fs = []
gQ = np.zeros(NT, dtype=complex)            # sum of g_nu' + <zt,Qh_nu' z>
cache = {}
for nu in range(len(A)):
    Hc, lost = to_coord(Hq, A[nu])
    G = Hc
    for F in Fs:                             # H_nu o Psi_nu = H_nu o Phi_0 o ... o Phi_{nu-1}
        G = lie(G, F)
    N = normal_form_Z(A[nu]) + gQ
    P = G - N
    s_low, s_high = size(P)
    print(f"nu = {nu}: modes {A[nu]}, |P_nu|: degree <= 2: {s_low:.3e}, degree 3-4: {s_high:.3e};  P real defect {conj_ok(P):.1e}; lost by the cut in k: {lost:.1e}; time {time.time()-t00:.0f}s")
    if nu == len(A) - 1:
        break
    F, Nh = kam_step(N, P, A[nu], nu, 2 * KM)
    Fs.append(F)
    gQ = gQ + Nh
Qfin = np.array([[N[index[(0, 0, 0, 0, *((1, 0) if b == 0 else (0, 1)), *((1, 0) if a == 0 else (0, 1)))]] for b in range(2)] for a in range(2)])
print("final Q(y0) =\n", Qfin)
om = np.array([N[index[(0, 0, 1, 0, 0, 0, 0, 0)]], N[index[(0, 0, 0, 1, 0, 0, 0, 0)]]]).real
print("frequencies om =", om, "  E_s =", E[:2], "  om-E =", om - E[:2])

# ---- the torus ------------------------------------------------------------------------------------------------


def grad_eval(f, x):
    """derivatives of f at x = (Y1,Y2,th1,th2,z1,z2,zt1,zt2) (complex)"""
    Y1, Y2, th1, th2, zz1, zz2, zz3, zz4 = x
    nz = np.nonzero(np.abs(f) > 1e-20)[0]
    ex, c = EX[nz], f[nz]
    ph = np.exp(1j * (ex[:, 0] * th1 + ex[:, 1] * th2))
    vals = [Y1, Y2, zz1, zz2, zz3, zz4]
    pw = [np.array([v ** j for j in range(MY + DZ + 1)]) for v in vals]
    cols = [pw[i][ex[:, 2 + i]] for i in range(6)]
    full = c * ph
    prod = [np.ones(len(nz), dtype=complex)]
    for i in range(6):
        prod.append(prod[-1] * cols[i])
    suf = [np.ones(len(nz), dtype=complex)]
    for i in reversed(range(6)):
        suf.append(suf[-1] * cols[i])
    suf = suf[::-1]
    gr = np.zeros(8, dtype=complex)
    for i in range(6):
        e = ex[:, 2 + i]
        dcol = np.where(e > 0, e * pw[i][np.maximum(e - 1, 0)], 0)
        gr[[0, 1, 4, 5, 6, 7][i]] = (full * prod[i] * dcol * suf[i + 1]).sum()
    allp = full * prod[6]
    gr[2] = (1j * ex[:, 0] * allp).sum()
    gr[3] = (1j * ex[:, 1] * allp).sum()
    return gr


def flow(F, x):
    """time-one map of X_F: th' = F_y, y' = -F_th, z' = -i F_zt, zt' = i F_z"""
    def rhs(t, u):
        x = u[:8] + 1j * u[8:]
        g = grad_eval(F, x)
        dx = np.array([-g[2], -g[3], g[0], g[1], -1j * g[6], -1j * g[7], 1j * g[4], 1j * g[5]])
        return np.concatenate([dx.real, dx.imag])
    s = solve_ivp(rhs, (0, 1), np.concatenate([x.real, x.imag]), rtol=1e-12, atol=1e-15, method='DOP853')
    return s.y[:8, -1] + 1j * s.y[8:, -1]


def poly_grad_qt(F, q):
    out = np.zeros(nm, dtype=complex)
    qb = q.conj()
    for m, c in F.items():
        for n in range(nm):
            if m[nm + n]:
                v = c * m[nm + n]
                for a in range(nm):
                    v *= q[a] ** m[a] * qb[a] ** (m[nm + a] - (a == n))
                out[n] += v
    return out


def birkhoff(q):
    def rhs(t, u):
        d = -1j * poly_grad_qt(F1q, u[:nm] + 1j * u[nm:])
        return np.concatenate([d.real, d.imag])
    s = solve_ivp(rhs, (0, 1), np.concatenate([q.real, q.imag]), rtol=1e-12, atol=1e-15, method='DOP853')
    return s.y[:nm, -1] + 1j * s.y[nm:, -1]


def torus(th):
    x = np.zeros(8, dtype=complex)
    x[2:4] = th
    for F in reversed(Fs):                   # Psi(x) = Phi_0(Phi_1(...Phi_{nu}(x)))
        x = flow(F, x)
    y = y0 + x[:2]
    q = np.array([np.sqrt(y[0]) * np.exp(-1j * x[2]), np.sqrt(y[1]) * np.exp(-1j * x[3]), x[4], x[5]])
    if CASE == "1":
        q[1] = 0
    real_defect = max(np.abs(x[4:6] - x[6:8].conj()).max(), np.abs(x[:4].imag).max())
    return birkhoff(q), real_defect


def nls(t, u):
    v = u[:nm] + 1j * u[nm:]
    d = -1j * (H0 @ v + lam * np.abs(v) ** 2 * v)
    return np.concatenate([d.real, d.imag])


th = np.array([0.7, 2.1])
qq, rd = torus(th)
u0 = psi.T @ qq
print("reality defect on the torus:", rd, "  |q| at t=0:", np.abs(qq), "  y0^(1/2) =", np.sqrt(y0))
worst = 0
for t in (1.0, 7.0, 50.0, 300.0):
    s = solve_ivp(nls, (0, t), np.concatenate([u0.real, u0.imag]), rtol=1e-13, atol=1e-15, method='DOP853')
    ut = s.y[:nm, -1] + 1j * s.y[nm:, -1]
    qt_, _ = torus(th + t * om)
    err = np.abs(psi.T @ qt_ - ut).max()
    lin = np.abs(psi.T @ np.array([np.sqrt(y0[0]) * np.exp(-1j * (th[0] + t * om[0])), (CASE != "1") * np.sqrt(y0[1]) * np.exp(-1j * (th[1] + t * om[1])), 0, 0]) - ut).max()
    print(f"t = {t:6.1f}: |U(th+t om) - u(t)| = {err:.2e}   (without the maps Phi, Psi: {lin:.2e})")
    worst = max(worst, err)
print("total time %.0f s" % (time.time() - t00))
print("ALL OK" if worst < 1e-7 else "LARGE ERROR")
