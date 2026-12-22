"""Audit 5B, test 6: the opening (Lemma 4, Lemma 7) and KAM steps (Proposition 6) carried out on real polynomials.

d = 1, box Lam, modes opened at the sites of S in balls of radius 2.  The Hamiltonian  <u,Hu> + lam/2 sum |u_x|^4  is
written in the variables (theta,y,z,zbar) after the opening maps, as a list of monomials (power series in y cut at order
YMAX).  Then the homological equation {N,F}+R=[R] is solved with the full, non-diagonal matrix A = H_0 + M, and
(N+P)o X_F^1 is computed by the Lie series.  Checks:
  * [R] contains only y_i and conj(z_x) z_y (gauge invariance);
  * {N,F} + R - [R] = 0;
  * (N+P) o X_F^1 = N + [R] + P_+ with P_+ given by the integral formula of the text;
  * size of |P_+|_{s-sig, eta r} against e^{1.25}, e = |P|_{s,r}, eta = e^{0.3}, both weights.
"""
import math
import sys

import numpy as np

rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 3)
YMAX = 3
eps = 0.01
lam = 1.0
CUT = 1e-17


class Ring:
    def __init__(self, b, X):
        self.b, self.X = b, X
        self.D = 2 * b + 2 * X
        self.h = rng.integers(1, 2 ** 62, self.D, dtype=np.int64) | 1

    def norm_weights(self, E, s, r, w):
        b, X = self.b, self.X
        lw = np.concatenate((np.zeros(b), np.full(b, 2 * math.log(r)), math.log(r) - np.log(w), math.log(r) - np.log(w)))
        return np.exp(s * np.abs(E[:, :b]).sum(1) + E @ lw)


class P:
    __slots__ = ("R", "E", "c")

    def __init__(self, R, E, c):
        self.R, self.E, self.c = R, E, c

    def compress(self, floor=0.0):
        if len(self.c) == 0:
            return self
        key = (self.E.astype(np.int64) * self.R.h[None, :]).sum(1)
        _, idx, inv = np.unique(key, return_index=True, return_inverse=True)
        c = np.zeros(len(idx), complex)
        np.add.at(c, inv, self.c)
        E = self.E[idx]
        ok = np.abs(c) > floor
        ok &= E[:, self.R.b:2 * self.R.b].sum(1) <= YMAX
        return P(self.R, E[ok], c[ok])

    def __add__(self, o):
        return P(self.R, np.vstack((self.E, o.E)), np.concatenate((self.c, o.c))).compress()

    def scale(self, a):
        return P(self.R, self.E, a * self.c)

    def __sub__(self, o):
        return self + o.scale(-1)

    def d(self, i):
        """derivative in variable i (theta: factor i k)"""
        e = self.E[:, i]
        ok = e != 0
        if i < self.R.b:
            return P(self.R, self.E[ok], 1j * e[ok] * self.c[ok])
        E = self.E[ok].copy()
        E[:, i] -= 1
        return P(self.R, E, e[ok] * self.c[ok])

    def __mul__(self, o):
        n, m = len(self.c), len(o.c)
        if n == 0 or m == 0:
            return P(self.R, np.zeros((0, self.R.D), np.int16), np.zeros(0, complex))
        E = (self.E[:, None, :] + o.E[None, :, :]).reshape(n * m, -1)
        return P(self.R, E, np.outer(self.c, o.c).reshape(-1)).compress()


def zero(R):
    return P(R, np.zeros((0, R.D), np.int16), np.zeros(0, complex))


def bracket(F, G):
    R = F.R
    b, X = R.b, R.X
    parts = []
    for i in range(b):
        parts.append(F.d(i) * G.d(b + i))
        parts.append((F.d(b + i) * G.d(i)).scale(-1))
    for x in range(X):
        parts.append((F.d(2 * b + x) * G.d(2 * b + X + x)).scale(-1j))
        parts.append((F.d(2 * b + X + x) * G.d(2 * b + x)).scale(1j))
    E = np.vstack([p.E for p in parts])
    c = np.concatenate([p.c for p in parts])
    return P(R, E, c).compress()


def nrm(Q, s, r, w):
    return float((np.abs(Q.c) * Q.R.norm_weights(Q.E, s, r, w)).sum()) if len(Q.c) else 0.0


def semi(Q, s, r, w):
    R = Q.R
    b, X = R.b, R.X
    if len(Q.c) == 0:
        return 0.0
    W = np.abs(Q.c) * R.norm_weights(Q.E, s, r, w)
    E = Q.E.astype(float)
    a = (W @ E[:, b:2 * b]).max() / r ** 2
    t = (W @ np.abs(E[:, :b])).max() / r ** 2
    ww = np.concatenate((w, w))
    Z = E[:, 2 * b:]
    f = (W @ Z * ww * ww).max() / r ** 2
    sec = (Z.T * W) @ Z - np.diag(W @ Z)
    g = (sec * np.outer(ww * ww, ww * ww)).max() / r ** 2
    return max(a, t, f, g)


def prune(Q, s, r, w, tol):
    W = np.abs(Q.c) * Q.R.norm_weights(Q.E, s, r, w) / r ** 2 * np.max(w) ** 0
    ok = W > tol
    return P(Q.R, Q.E[ok], Q.c[ok])


def sqrt_series(s, rho):
    out, b = [], 1.0
    for n in range(YMAX + 1):
        out.append(b * rho ** (s - n))
        b *= (s - n) / (n + 1)
    return out


def build(Lam, S, V, rho):
    """Hamiltonian after all opening maps, as a polynomial; returns ring, H_0, M, xi, polynomial, X sites, max ball"""
    b = len(S)
    Xs = [x for x in Lam if x not in S]
    ix = {x: i for i, x in enumerate(Xs)}
    R = Ring(b, len(Xs))
    n = len(Lam)
    pos = {x: i for i, x in enumerate(Lam)}
    V = dict(V)
    xi = []
    # u_x = sum_i zeta_i * PH[x,i] + sum_y UU[x,y] z_y   (real coefficients)
    PH = np.zeros((n, b))
    UU = np.zeros((n, len(Xs)))
    for x in Xs:
        UU[pos[x], ix[x]] = 1.0
    M = np.zeros((len(Xs), len(Xs)))
    for i, j in enumerate(S):
        Bp = [x for x in range(j - 2, j + 3) if x != j]
        m = len(Bp)
        HB = np.diag([V[x] for x in Bp]) + np.array([[eps if abs(x - y) == 1 else 0.0 for y in Bp] for x in Bp])
        chi = np.array([1.0 if abs(x - j) == 1 else 0.0 for x in Bp])
        # E := the eigenvalue near V_j: iterate v(E) = V_j
        E = V[j]
        for _ in range(60):
            f = -eps * np.linalg.solve(HB - E * np.eye(m), chi)
            E = V[j] + eps * chi @ f
        xi.append(E)
        c = (1 + f @ f) ** -.5
        PH[pos[j], i] = c
        for x, fx in zip(Bp, f):
            PH[pos[x], i] = c * fx
        for y, fy in zip(Bp, f):
            UU[pos[j], ix[y]] = -c * fy
            for x, fx in zip(Bp, f):
                UU[pos[x], ix[y]] -= c * c / (1 + c) * fx * fy
        MM = -(eps * c / (1 + c)) * (np.outer(f, chi) + np.outer(chi, f)) + (c / (1 + c)) ** 2 * (V[j] - E) * np.outer(f, f)
        for y1, a in enumerate(Bp):
            for y2, a2 in enumerate(Bp):
                M[ix[a], ix[a2]] += MM[y1, y2]
    H0 = np.diag([V[x] for x in Xs]) + np.array([[eps if abs(x - y) == 1 else 0.0 for y in Xs] for x in Xs])
    # polynomials zeta_i^a zetabar_i^bb handled through (half) powers: represent u_x and ubar_x with formal zeta, zetabar,
    # then convert.  Formal ring: exponents (za_i, zb_i) stored in the theta and y slots.
    def lin(x, bar):
        E, c = [], []
        for i in range(b):
            if PH[pos[x], i] != 0:
                e = np.zeros(R.D, np.int16)
                e[(b if bar else 0) + i] = 1
                E.append(e); c.append(PH[pos[x], i])
        for y in range(len(Xs)):
            if UU[pos[x], y] != 0:
                e = np.zeros(R.D, np.int16)
                e[2 * b + (len(Xs) if bar else 0) + y] = 1
                E.append(e); c.append(UU[pos[x], y])
        return P(R, np.array(E, np.int16), np.array(c, complex))

    global YMAX
    save, YMAX = YMAX, 10 ** 6
    tot = zero(R)
    for x in Lam:
        u, ub = lin(x, 0), lin(x, 1)
        tot = tot + (ub * u).scale(V[x])
        n2 = ub * u
        tot = tot + (n2 * n2).scale(lam / 2)
        if x + 1 in pos:
            tot = tot + (ub * lin(x + 1, 0)).scale(eps) + (lin(x + 1, 1) * u).scale(eps)
    YMAX = save
    # convert zeta^a zetabar^bb -> (rho+y)^{(a+bb)/2} e^{-i(a-bb)theta}
    Es, cs = [tot.E], [tot.c]
    for i in range(b):
        nE, nc = [], []
        for E, c in zip(Es, cs):
            a, bb = E[:, i].copy(), E[:, b + i].copy()
            for q in np.unique(a + bb):
                ser = sqrt_series(q / 2, rho[i])
                sel = (a + bb) == q
                for nn in range(YMAX + 1):
                    if ser[nn] == 0:
                        continue
                    E2 = E[sel].copy()
                    E2[:, i] = -(a[sel] - bb[sel])
                    E2[:, b + i] = nn
                    nE.append(E2); nc.append(c[sel] * ser[nn])
        Es, cs = [np.vstack(nE)], [np.concatenate(nc)]
    Q = P(R, Es[0], cs[0]).compress()
    return R, H0, M, np.array(xi), Q, Xs


def normal_form(R, om, A):
    E, c = [], []
    for i in range(R.b):
        e = np.zeros(R.D, np.int16); e[R.b + i] = 1
        E.append(e); c.append(om[i])
    for x in range(R.X):
        for y in range(R.X):
            if A[x, y] != 0:
                e = np.zeros(R.D, np.int16)
                e[2 * R.b + R.X + x] += 1
                e[2 * R.b + y] += 1
                E.append(e); c.append(A[x, y])
    return P(R, np.array(E, np.int16), np.array(c, complex))


def split(Q):
    """degree <= 2 part with k = 0 (returned as omega^, M^, constant) and with k != 0"""
    R = Q.R
    b, X = R.b, R.X
    deg = 2 * Q.E[:, b:2 * b].sum(1) + Q.E[:, 2 * b:].sum(1)
    k0 = np.abs(Q.E[:, :b]).sum(1) == 0
    low = deg <= 2
    om = np.zeros(b); Mh = np.zeros((X, X)); const = 0
    bad = 0.0
    for e, c in zip(Q.E[low & k0], Q.c[low & k0]):
        if e[b:].sum() == 0:
            const = c
        elif e[b:2 * b].sum() == 1:
            om[np.argmax(e[b:2 * b])] = c.real
        else:
            zz, zb = e[2 * b:2 * b + X], e[2 * b + X:]
            if zz.sum() == 1 and zb.sum() == 1:
                Mh[np.argmax(zb), np.argmax(zz)] = c.real
            else:
                bad = max(bad, abs(c))
        bad = max(bad, abs(c.imag))
    sel = low & ~k0
    return om, Mh, const, P(R, Q.E[sel], Q.c[sel]), P(R, Q.E[~low], Q.c[~low]), bad


def homological(R, om, A, Rk):
    """F with {N,F} + Rk = 0; returns F and the smallest divisor (also over the mixed set with the eigenvalues in pool)"""
    b, X = R.b, R.X
    mu, Phi = np.linalg.eigh(A)
    out_E, out_c = [], []
    dmin = 1e9
    ks = np.unique(Rk.E[:, :b], axis=0)
    for k in ks:
        sel = (Rk.E[:, :b] == k).all(1)
        E, c = Rk.E[sel], Rk.c[sel]
        kom = float(k @ om)
        zz, zb = E[:, 2 * b:2 * b + X].sum(1), E[:, 2 * b + X:].sum(1)
        # no z: -i kom F + R = 0
        s = (zz + zb) == 0
        if s.any():
            out_E.append(E[s]); out_c.append(c[s] / (1j * kom)); dmin = min(dmin, abs(kom))
        for (p, q) in ((1, 0), (0, 1)):
            s = (zz == p) & (zb == q)
            if not s.any():
                continue
            g = np.zeros(X, complex)
            off = 2 * b if p else 2 * b + X
            g[np.argmax(E[s][:, off:off + X], axis=1)] = c[s]
            sg = 1 if p else -1
            den = -kom + sg * mu
            dmin = min(dmin, np.abs(den).min())
            sol = Phi @ ((Phi.T @ (1j * g)) / den)          # i(-kom + sg A) F + g = 0
            e = np.zeros((X, R.D), np.int16)
            e[:, :b] = k
            e[np.arange(X), off + np.arange(X)] = 1
            out_E.append(e); out_c.append(sol)
        for (p, q) in ((2, 0), (0, 2), (1, 1)):
            s = (zz == p) & (zb == q)
            if not s.any():
                continue
            Y = np.zeros((X, X), complex)
            for e, cc in zip(E[s], c[s]):
                if p == 1:
                    Y[np.argmax(e[2 * b:2 * b + X]), np.argmax(e[2 * b + X:])] += cc
                else:
                    t = e[2 * b:2 * b + X] if p == 2 else e[2 * b + X:]
                    i = np.flatnonzero(t)
                    if len(i) == 1:
                        Y[i[0], i[0]] += cc
                    else:
                        Y[i[0], i[1]] += cc / 2; Y[i[1], i[0]] += cc / 2
            s1, s2 = (1, 1) if p == 2 else ((-1, -1) if q == 2 else (1, -1))
            den = -kom + s1 * mu[:, None] + s2 * mu[None, :]
            dmin = min(dmin, np.abs(den).min())
            B = Phi @ ((Phi.T @ (1j * Y) @ Phi) / den) @ Phi.T
            e = np.zeros((X * X, R.D), np.int16)
            e[:, :b] = k
            I, J = np.divmod(np.arange(X * X), X)
            o1 = 2 * b if p >= 1 else 2 * b + X
            o2 = 2 * b if p == 2 else 2 * b + X
            np.add.at(e, (np.arange(X * X), o1 + I), 1)
            np.add.at(e, (np.arange(X * X), o2 + J), 1)
            out_E.append(e); out_c.append(B.reshape(-1))
    return P(R, np.vstack(out_E), np.concatenate(out_c)).compress(), dmin


def run(b, steps):
    if b == 1:
        Lam, S = list(range(-4, 5)), [0]
    else:
        Lam, S = list(range(-5, 7)), [-2, 3]
    V = {x: rng.uniform(-1, 1) for x in Lam}
    if b == 1:
        V[0] = 0.31
    else:
        V[-2], V[3] = 0.41, -0.57
    r = 1e-4
    rho = [r ** (4 / 3)] * b
    R, H0, M, xi, Q, Xs = build(Lam, S, V, rho)
    dist = np.array([min(abs(x - j) for j in S) for x in Xs])
    ws = {"1": np.ones(len(Xs)), "w": np.exp(0.75 * dist)}
    om, A = xi.copy(), H0 + M
    N = normal_form(R, om, A)
    Pm = (Q - N).compress(1e-22)
    s, sig = 1.0, 2.0 ** -7
    print(f"b={b}: |X|={len(Xs)}, xi={np.round(xi,6)}, xi-V_j={xi-np.array([V[j] for j in S])}, monomials of P: {len(Pm.c)}")
    # Lemma 4: the quadratic part of P must be only T and the g terms: print the largest k=0 coupling left in P
    om0, M0, c0, _, _, bad = split(Pm)
    print(f"   k=0 part of P: |omega^|={np.abs(om0).max():.1e}, max|M^|={np.abs(M0).max():.1e} (nonlinear origin, ~ lam*rho={lam*rho[0]:.1e}); terms violating the gauge rule: {bad:.1e}")
    for st in range(steps):
        e = max(semi(Pm, s, r, w) for w in ws.values())
        omh, Mh, const, Rk, high, bad = split(Pm)
        F, dmin = homological(R, om, A, Rk)
        E0 = np.linalg.eigvalsh(H0)
        res = bracket(N, F) + Rk
        fF = max(semi(F, s, r, w) for w in ws.values())
        rN = np.abs(res.c).max() if len(res.c) else 0
        # Lie series of the full Hamiltonian
        tot = Pm
        ad1, ad2 = N, Pm
        rr = [r] + [0]
        for nn in range(1, 6):
            ad1 = bracket(ad1, F)
            ad2 = prune(bracket(ad2, F), s, r, ws["w"], 1e-22)
            ad1 = prune(ad1, s, r, ws["w"], 1e-22)
            tot = tot + ad1.scale(1 / math.factorial(nn)) + ad2.scale(1 / math.factorial(nn))
        hatN = normal_form(R, omh, Mh)
        Pp = tot - hatN
        # integral formula of the text
        Rtot = Rk + hatN
        br = hatN
        ar = Rtot
        alt = zero(R)
        bh = high
        alt = alt + high
        for nn in range(0, 5):
            br = prune(bracket(br, F), s, r, ws["w"], 1e-22)
            ar = prune(bracket(ar, F), s, r, ws["w"], 1e-22)
            bh = prune(bracket(bh, F), s, r, ws["w"], 1e-22)
            alt = alt + br.scale(1 / (math.factorial(nn) * (nn + 1) * (nn + 2))) + ar.scale(1 / (math.factorial(nn) * (nn + 2))) + bh.scale(1 / math.factorial(nn + 1))
        df = Pp - alt
        eta = e ** 0.3
        ep = max(semi(Pp, s - sig, eta * r, w) for w in ws.values())
        ed = max(semi(df, s - sig, eta * r, w) for w in ws.values())
        print(f"   step {st+1}: e=|P|={e:.3e}, min divisor {dmin:.3f}, |F|={fF:.2e}, residual of the homological eq. {rN:.1e}, gauge/real violation {bad:.1e}")
        print(f"           |P_+|_(s-sig,eta r) = {ep:.3e} = e^{math.log(ep)/math.log(e):.3f} (text: <= e^1.25); difference to the integral formula {ed:.1e};"
              f" |omega^|={np.abs(omh).max():.1e}, |M^|={np.abs(Mh).max():.1e}; monomials {len(Pp.c)}")
        om = om + omh
        A = A + Mh
        N = normal_form(R, om, A)
        s, r = s - sig, eta * r
        Pm = prune(Pp, s, r, ws["w"], 1e-19)
    return om


run(1, 3)
if len(sys.argv) > 1 and sys.argv[1] == "2":
    run(2, 2)
