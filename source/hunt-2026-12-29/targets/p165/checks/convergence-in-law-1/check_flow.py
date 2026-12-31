"""Flow tests for [C] (evidence, not proof).
 A. conservation of ||u|| and H_theta for (S_theta) as written (signs, factors);
 B. Lemma 2: size of the linearised flow with the observed modes reset to 0 at the times t_j, against the free linearised flow,
    in L^2 (a), H^s (b), H^{-s} (c); forward and backward (d);
 C. the duality used in Lemma 2 (c), with a last short interval;
 D. (N*) <-> G = L L^* >= theta^{-2 sigma}: derivative of C_j with respect to the hidden data (finite differences of the nonlinear jump flow)
    against the right side built from Z_Y of (0.2)."""
import sys
import numpy as np
from check_sec1_lib import m, s_of, heat, dz, dzb, ev

class Sys:
    def __init__(self, p, L, th, V0):
        self.p, self.L, self.th, self.V0 = p, L, th, V0
        self.K = int(round(th * L))
        self.idx = np.arange(-self.K, self.K + 1); self.n = self.idx / L; self.nn = len(self.n)
        self.M = int(2 ** np.ceil(np.log2((p + 1) * self.K + 2)))
        self.dx = 2 * np.pi * L / self.M
        self.c = np.sqrt(2 * np.pi * L)
        self.mm = m(self.n / th)
        s = s_of(th)
        self.F = heat({((p + 1) // 2, (p + 1) // 2): 1.0 / (p + 1)}, s)
        self.f = {k: 2 * c for k, c in dzb(self.F).items()}
        self.V = dz(self.f); self.U = dzb(self.f)
        # radial polynomials in rho = |z|^2: F, f = z*fr, V = Vr, U = z^2 * Ur
        self.Fr = {a: c for (a, b), c in self.F.items()}
        self.fr = {b: c for (a, b), c in self.f.items()}
        self.Vr = {a: c for (a, b), c in self.V.items()}
        self.Ur = {b: c for (a, b), c in self.U.items()}
    def pol(self, P, r):
        out = np.zeros_like(r)
        for k in range(max(P), -1, -1):
            out = out * r + P.get(k, 0.0)
        return out
    def phys(self, a):
        g = np.zeros((self.M,) + a.shape[1:], complex); g[self.idx % self.M] = a
        return np.fft.ifft(g, axis=0) * self.M / self.c
    def coef(self, g):
        return (np.fft.fft(g, axis=0) * self.dx / self.c)[self.idx % self.M]
    def Nu(self, u):
        w = self.phys(self.mm * u); r = abs(w) ** 2
        return -1j * (self.V0 * (1 - self.mm ** 2) * u + self.mm * self.coef(w * self.pol(self.fr, r)))
    def H(self, u):
        w = self.phys(self.mm * u); r = abs(w) ** 2
        return 0.5 * np.sum(self.n ** 2 * abs(u) ** 2) + 0.5 * self.V0 * np.sum((1 - self.mm ** 2) * abs(u) ** 2) + np.sum(self.pol(self.Fr, r)) * self.dx
    def pot(self, u):
        w = self.phys(self.mm * u); r = abs(w) ** 2
        return self.pol(self.Vr, r), w ** 2 * self.pol(self.Ur, r)
    def Av(self, pot, v):
        V, U = pot
        mm = self.mm[:, None] if v.ndim == 2 else self.mm
        if v.ndim == 2: V, U = V[:, None], U[:, None]
        pv = self.phys(mm * v)
        return self.V0 * (1 - mm ** 2) * v + mm * self.coef(V * pv + U * np.conj(pv))

def sample(S, seed, steps=3000, b=0.35):
    rng = np.random.default_rng(seed)
    G = lambda: (rng.normal(size=S.nn) + 1j * rng.normal(size=S.nn)) / np.sqrt(1 + S.n ** 2)
    W = lambda u: S.H(u) - 0.5 * np.sum(S.n ** 2 * abs(u) ** 2)
    u = 0.3 * G(); w = W(u); acc = 0
    for _ in range(steps):
        u2 = np.sqrt(1 - b * b) * u + b * G(); w2 = W(u2)
        if np.log(rng.uniform()) < w - w2: u, w, acc = u2, w2, acc + 1
    return u, acc / steps

def ifrk4(E, G1, G2, G3, v, dt):
    ex = E if v.ndim == 1 else E[:, None]
    k1 = G1(v); k2 = G2(ex * (v + dt / 2 * k1)); k3 = G2(ex * v + dt / 2 * k2); k4 = G3(ex ** 2 * v + dt * ex * k3)
    return ex ** 2 * v + dt / 6 * (ex ** 2 * k1 + 2 * ex * (k2 + k3) + k4)

def trajectory(S, u0, T, steps):
    """u at the times k*T/(2*steps)"""
    h = T / (2 * steps); E = np.exp(-1j * S.n ** 2 * h / 2)
    us = [u0]
    for _ in range(2 * steps): us.append(ifrk4(E, S.Nu, S.Nu, S.Nu, us[-1], h))
    return us

def realify(A):
    return np.vstack([A.real, A.imag])

def basis(S, sel):
    k = np.where(sel)[0]; B = np.zeros((S.nn, 2 * len(k)), complex)
    B[k, np.arange(len(k))] = 1; B[k, len(k) + np.arange(len(k))] = 1j
    return B

def lin_norms(S, us, T, steps, J, N, s, forward=True, reset=True):
    """sup over t of the norm of the linearised flow (hidden data -> v(t)) in L^2, H^s, H^{-s}; reset Pv = 0 at t_j."""
    dt = T / steps * (1 if forward else -1); E = np.exp(-1j * S.n ** 2 * dt / 2)
    P = np.abs(S.n) <= N
    pots = [S.pot(u) for u in us]
    if not forward: pots = pots[::-1]
    v = basis(S, ~P if reset else np.ones(S.nn, bool))
    sel = ~P if reset else np.ones(S.nn, bool)
    wt = (1 + S.n ** 2) ** 0.5
    wi = np.concatenate([wt[sel], wt[sel]])
    out = np.zeros(3)
    per = steps // J
    for k in range(steps):
        g = lambda i: (lambda x: -1j * S.Av(pots[2 * k + i], x))
        v = ifrk4(E, g(0), g(1), g(2), v, dt)
        if (k + 1) % max(1, steps // 64) == 0 or (k + 1) % per == 0:
            for j, e in enumerate((0, s, -s)):
                A = realify(v * wt[:, None] ** e) / wi[None, :] ** e
                out[j] = max(out[j], np.linalg.norm(A, 2))
        if reset and (k + 1) % per == 0: v[P] = 0
    return out

V0tab = {3: 1.3334, 5: 2.0514, 7: 3.0}

def testAB(p, L, th, T, seed):
    S = Sys(p, L, th, V0tab[p]); u0, acc = sample(S, seed)
    steps = 4096
    us = trajectory(S, u0, T, steps)
    print(f"p={p} L={L} theta={th} seed={seed}: acceptance {acc:.2f}, sup|u| {max(abs(S.phys(u)).max() for u in us[::64]):.2f}, "
          f"mass drift {abs(np.sum(abs(us[-1])**2)-np.sum(abs(u0)**2)):.1e}, H drift {abs(S.H(us[-1])-S.H(u0)):.1e} (H={S.H(u0):.2f})", flush=True)
    s = 0.45
    print("   free linearised flow       (L2,Hs,H-s):", np.round(lin_norms(S, us, T, steps, 1, -1, s, True, False), 2), flush=True)
    for N in (1, 2, 4, 8):
        J = min(steps, int(2 ** np.ceil(np.log2(max(1, T * N ** 4)))))
        f = lin_norms(S, us, T, steps, J, N, s); b = lin_norms(S, us, T, steps, J, N, s, forward=False)
        print(f"   N={N} J={J}: observed modes reset, forward {np.round(f, 2)}  backward {np.round(b, 2)}", flush=True)

def testC(p, L, th, T, N, J, seed):
    S = Sys(p, L, th, V0tab[p]); u0, _ = sample(S, seed, 1500); rng = np.random.default_rng(seed + 99)
    steps = 64 * J; us = trajectory(S, u0, T, steps); pots = [S.pot(u) for u in us]
    P = np.abs(S.n) <= N; dt = T / steps; per = steps // J
    kstar = int(per * (J - 1) + per * 0.37)           # t_* inside the last interval
    r = lambda: (rng.normal(size=S.nn) + 1j * rng.normal(size=S.nn)) / (1 + S.n ** 2)
    g0, g1, g2 = r(), r(), r(); gf = lambda t: g0 + g1 * np.cos(3 * t) + g2 * np.sin(5 * t)
    psi = r()
    ip = lambda a, b: np.real(np.sum(a * np.conj(b)))
    E = np.exp(-1j * S.n ** 2 * dt / 2); v = np.zeros(S.nn, complex)
    for k in range(kstar):
        G = lambda i: (lambda x: -1j * (S.Av(pots[2 * k + i], x) + gf((k + i / 2) * dt)))
        v = ifrk4(E, G(0), G(1), G(2), v, dt)
        if (k + 1) % per == 0: v[P] = 0
    lhs = ip(1j * v, psi)
    # backward Z from t_*, PZ(t_j^-) = 0
    Eb = np.exp(1j * S.n ** 2 * dt / 2); Z = psi.copy(); integral = 0.0
    def step(k, Z):
        G = lambda i: (lambda x: -1j * S.Av(pots[2 * k + 2 - i], x))
        return ifrk4(Eb, G(0), G(1), G(2), Z, -dt)
    for k in range(kstar - 1, -1, -1):
        Zr = Z; Zl = step(k, Zr)
        # Simpson with the midpoint obtained by a half step (order 4)
        Eh = np.exp(1j * S.n ** 2 * dt / 4)
        # half step from the right with potentials interpolated: use u at the half time by one small RK step on quarter grid
        # (cheap and accurate enough: cubic Hermite)
        dZ = lambda kk, X: -1j * (S.n ** 2 * X + S.Av(pots[2 * kk], X))
        Zm = 0.5 * (Zl + Zr) + dt / 8 * (dZ(k, Zl) - dZ(k + 1, Zr))
        integral += dt / 6 * (ip(gf(k * dt), Zl) + 4 * ip(gf((k + .5) * dt), Zm) + ip(gf((k + 1) * dt), Zr))
        Z = Zl
        if k % per == 0 and k > 0: Z = Z.copy(); Z[P] = 0
    print(f"C. p={p} L={L} theta={th} N={N} J={J}: <iv(t*),psi> = {lhs:.9f}, int <g,Z> = {integral:.9f}", flush=True)

def testD(p, L, th, T, N, Kc, J, eps, seed):
    S = Sys(p, L, th, V0tab[p]); u0, _ = sample(S, seed, 1500); rng = np.random.default_rng(seed + 7)
    per = 200; dt = T / (J * per); P = np.abs(S.n) <= N; Pc = (np.abs(S.n) > N) & (np.abs(S.n) <= Kc)
    ip = lambda a, b: np.real(np.sum(a * np.conj(b)))
    rn = lambda sel: (rng.normal(size=S.nn) + 1j * rng.normal(size=S.nn)) * sel
    hs = dt / 2; E = np.exp(-1j * S.n ** 2 * hs / 2)
    xi = [rn(P) for _ in range(J + 1)]; hp = u0 * (~P); y = [u0 * P + eps * xi[0]]
    def flow(hp, xi, y, store=False, define=False):
        """jump flow u[y,h]; returns C_j; if define, the y_j (j>=1) are chosen as y_j = C_j + jumps of size 0.1"""
        u = y[0] - eps * xi[0] + hp; Cs = []; hist = []
        for j in range(1, J + 1):
            seg = [u]
            for _ in range(2 * per): seg.append(ifrk4(E, S.Nu, S.Nu, S.Nu, seg[-1], hs))
            hist.append(seg); u = seg[-1]
            C = u * P + eps * xi[j]; Cs.append(C)
            if define: y.append(C + 0.1 * rn(P) * jumpsize)
            if j < J: u = u * (~P) + y[j] - eps * xi[j]
        return (Cs, hist) if store else Cs
    for jumpsize in (0.0, 1.0):
        y2 = [y[0]]
        Cs, hist = flow(hp, xi, y2, store=True, define=True)
        Y = [rn(P) for _ in range(J)]; a = rn(Pc); al = [rn(P) for _ in range(J + 1)]
        h = 1e-5
        Cp = flow(hp + h * a, [x + h * b for x, b in zip(xi, al)], y2); Cm = flow(hp - h * a, [x - h * b for x, b in zip(xi, al)], y2)
        fd = sum(ip((c1 - c2) / (2 * h), Yj) for c1, c2, Yj in zip(Cp, Cm, Y))
        # Z_Y
        Eb = np.exp(1j * S.n ** 2 * dt / 2); Z = np.zeros(S.nn, complex); val = 0.0; jumps2 = 0; obs2 = 0
        for j in range(J, 0, -1):
            Zp = Z; Zm = (~P) * Zp + 1j * Y[j - 1]
            val += eps * ip(1j * al[j], P * (Zm - Zp)); jumps2 += np.sum(abs(P * (Zm - Zp)) ** 2); obs2 += np.sum(abs(P * Zm) ** 2)
            Z = Zm; seg = hist[j - 1]; pots = [S.pot(u) for u in seg]
            for k in range(per - 1, -1, -1):
                G = lambda i: (lambda x: -1j * S.Av(pots[2 * k + 2 - i], x))
                Z = ifrk4(Eb, G(0), G(1), G(2), Z, -dt)
        val += ip(1j * a, Z) - eps * ip(1j * al[0], P * Z)
        print(f"D. p={p} L={L} theta={th} N={N} K={Kc} J={J} jumps {jumpsize}: D_a Psi_Y finite diff. {fd:.8f}, by (3.6)/(0.2) {val:.8f};"
              f"  braces of (N*) {np.sum(abs(Pc*Z)**2)+eps**2*np.sum(abs(P*Z)**2)+eps**2*jumps2:.4f}, left side {obs2:.4f}", flush=True)

if __name__ == "__main__":
    which = sys.argv[1]
    if which == "D":
        testD(3, 1, 8.0, 1.0, 1.0, 4.0, 4, 0.5, 1); testD(5, 2, 8.0, 1.0, 1.5, 4.0, 3, 0.4, 2); testD(7, 1, 12.0, 0.5, 2.0, 6.0, 5, 0.3, 3)
    if which == "C":
        testC(3, 1, 8.0, 1.0, 1.0, 8, 1); testC(5, 1, 12.0, 1.0, 2.0, 16, 2); testC(7, 2, 8.0, 0.5, 2.0, 8, 3)
    if which == "AB":
        p = int(sys.argv[2]); th = float(sys.argv[3]); L = int(sys.argv[4])
        for seed in (1, 2, 3): testAB(p, L, th, 1.0, seed)
