"""Sanity checks for GROWTH-3.md (not used in the proof).

A. exact integers: closedness (C1) and the description (C2) of the relations of
   degree 2q+2 on a chain, q = 2, 3, 4, for Lambda and for Lambda u (-Lambda).
B. floating point: the resonant system for q = 3, 4 computed from the averages
   (generating functions) against a brute force sum over all relations.
C. floating point: transport along the chain (Proposition 5) for q = 2, 3, 4.
"""
import itertools, math, random, sys, time
from collections import Counter, defaultdict
import numpy as np

random.seed(3)
np.random.seed(3)
OK = True


def report(name, ok, extra=""):
    global OK
    OK = OK and ok
    print(("OK    " if ok else "FAIL  ") + name + ("  " + extra if extra else ""), flush=True)


def chain(D, st):
    """labels in the order M_0..M_J, then (alpha_r, beta_r, g_r)."""
    M = [D]
    low = []
    for s, t in st:
        m = M[-1]
        low.append((m + s * s - 2 * s * t, m + t * t - 2 * s * t, m - s * t))
        M.append(m + (s - t) ** 2)
    return M, low


def flat(M, low):
    return list(M) + [x for tr in low for x in tr]


def in_lattice(v, J):
    """v integer vector on the labels; is it an integer combination of the e^(r)?"""
    s = [0] * (J + 2)
    for r in range(J, -1, -1):
        s[r] = s[r + 1] + v[r]
    if s[0] != 0:
        return False
    for r in range(1, J + 1):
        a, b, g = v[J + 1 + 3 * (r - 1)], v[J + 2 + 3 * (r - 1)], v[J + 3 + 3 * (r - 1)]
        if a != -s[r] or b != -s[r] or g != 2 * s[r]:
            return False
    return True


# ---------- A. exact arithmetic ----------
def test_closed(q, J, symmetric, npoints, size):
    bad1 = bad2 = rel = 0
    for _ in range(npoints):
        while True:
            st = [(random.randint(-size, size), random.randint(-size, size)) for _ in range(J)]
            f = flat(*chain(random.randint(1, size * size), st))
            if len(set(f) | set(-x for x in f)) == 2 * len(f):
                break
        lab = {}
        for i, x in enumerate(f):
            lab[x] = (i, 1)
            if symmetric:
                lab[-x] = (i, -1)
        modes = list(lab)
        left = defaultdict(list)
        # all relations with q+1 left entries, q right entries in the set and one free entry
        L = [(sum(c), sum(x * x for x in c), c) for c in itertools.combinations_with_replacement(modes, q + 1)]
        R = [(sum(c), sum(x * x for x in c), c) for c in itertools.combinations_with_replacement(modes, q)]
        LS = np.array([x[0] for x in L], dtype=object)
        ls = np.array([x[0] for x in L], dtype=np.int64)
        lq = np.array([x[1] for x in L], dtype=np.int64)
        for (rs, rq, rc) in R:
            n = ls - rs
            hit = np.nonzero(n * n == lq - rq)[0]
            for h in hit:
                nn = int(n[h])
                rel += 1
                if nn not in lab:
                    bad1 += 1
                    continue
                vp = [0] * len(f)
                vm = [0] * len(f)
                for x in L[h][2]:
                    i, sg = lab[x]
                    (vp if sg == 1 else vm)[i] += 1
                for x in rc + (nn,):
                    i, sg = lab[x]
                    (vp if sg == 1 else vm)[i] -= 1
                if not (in_lattice(vp, J) and in_lattice(vm, J)):
                    bad2 += 1
    return rel, bad1, bad2


def part_A():
    for (q, J, sym, npt, size) in [(2, 1, False, 20, 3000), (2, 2, False, 10, 3000), (2, 1, True, 10, 3000), (2, 2, True, 3, 3000),
                                   (3, 1, False, 20, 3000), (3, 2, False, 6, 3000), (3, 1, True, 3, 3000),
                                   (4, 1, False, 10, 3000), (4, 2, False, 2, 3000)]:
        rel, b1, b2 = test_closed(q, J, sym, npt, size)
        report(f"A q={q} J={J} symmetric={sym}: {npt} random points, {rel} relations", b1 == 0 and b2 == 0, f"(C1) exceptions {b1}, (C2) exceptions {b2}")


# ---------- B. resonant system from generating functions ----------
def lattice_vectors(q, J):
    """all v in the lattice with sum |v| <= 2q+2, for q <= 4"""
    n = 4 * J + 1
    out = [np.zeros(n, int)]
    E = []
    for r in range(1, J + 1):
        v = np.zeros(n, int)
        v[r] = 1
        v[r - 1] = -1
        v[J + 1 + 3 * (r - 1)] = -1
        v[J + 2 + 3 * (r - 1)] = -1
        v[J + 3 + 3 * (r - 1)] = 2
        E.append(v)
    cand = list(E) + [E[i] + E[i + 1] for i in range(J - 1)]
    for v in cand:
        if np.abs(v).sum() <= 2 * q + 2:
            out += [v, -v]
    return out


class Resonant:
    """i a' = E[|w|^{2q} w e^{-i theta_l}], one copy (nu = 1)"""

    def __init__(self, q, J):
        self.q, self.J = q, J
        self.n = 4 * J + 1
        self.vs = []
        for v in lattice_vectors(q, J):
            supp = np.nonzero(v)[0]
            self.vs.append((supp, v[supp], int(np.abs(v).sum()) // 2))
        self.N = q + 2
        self.fact = [math.factorial(i) for i in range(2 * q + 6)]

    def ser(self, I, s):
        """coefficients in y of sum_m (I y)^m / (m! (m+s)!)"""
        return np.array([[x ** m / (self.fact[m] * self.fact[m + s]) for m in range(self.N)] for x in np.atleast_1d(I)])

    def dser(self, I, s):
        """derivative with respect to I"""
        return np.array([[0.0] + [m * x ** (m - 1) / (self.fact[m] * self.fact[m + s]) for m in range(1, self.N)] for x in np.atleast_1d(I)])

    def mul(self, a, b):
        return np.convolve(a, b)[: self.N]

    def inv(self, a):
        b = np.zeros(self.N)
        b[0] = 1 / a[0]
        for k in range(1, self.N):
            b[k] = -np.dot(a[1 : k + 1], b[k - 1 :: -1][: k]) / a[0]
        return b

    def rhs(self, a):
        q, N = self.q, self.N
        I = np.abs(a) ** 2
        B0 = self.ser(I, 0)
        dB0 = self.dser(I, 0)
        P = np.zeros(N)
        P[0] = 1
        for i in range(self.n):
            P = self.mul(P, B0[i])
        iB0 = [self.inv(B0[i]) for i in range(self.n)]
        lg = [self.mul(dB0[i], iB0[i]) for i in range(self.n)]
        const = self.fact[q + 1] ** 2 / (q + 1)
        # H = const * sum_v mon_v [y^{q+1-|v|/2}] P * prod_{supp} B_{|v|}/B_0
        g = np.zeros(self.n, complex)  # dH/d conj(a)
        Qtot = np.zeros(N, complex)
        for supp, val, hv in self.vs:
            if hv > q + 1:
                continue
            mon = 1.0 + 0j
            for i, vi in zip(supp, val):
                mon *= a[i] ** vi if vi > 0 else np.conj(a[i]) ** (-vi)
            S = P.copy()
            for i, vi in zip(supp, val):
                S = self.mul(self.mul(S, iB0[i]), self.ser(I[i], abs(vi))[0])
            shifted = np.zeros(N, complex)
            shifted[hv:] = S[: N - hv] * mon
            Qtot += shifted
            top = q + 1 - hv
            for i, vi in zip(supp, val):
                # correction of the I_i-derivative: replace log-derivative of B_0 by that of B_|v|
                Bs = self.ser(I[i], abs(vi))[0]
                dBs = self.dser(I[i], abs(vi))[0]
                corr = self.mul(S, self.mul(dBs, self.inv(Bs)) - lg[i])[top]
                g[i] += const * corr * mon * a[i]
                if vi < 0:
                    dm = mon / np.conj(a[i]) * (-vi) if a[i] != 0 else self._dmon(a, supp, val, i)
                    g[i] += const * dm * S[top]
        for i in range(self.n):
            g[i] += const * np.convolve(Qtot, lg[i])[q + 1] * a[i]
        return g

    def _dmon(self, a, supp, val, i0):
        mon = 1.0 + 0j
        for i, vi in zip(supp, val):
            if i == i0:
                mon *= (-vi) * np.conj(a[i]) ** (-vi - 1)
            else:
                mon *= a[i] ** vi if vi > 0 else np.conj(a[i]) ** (-vi)
        return mon


def brute(q, f, a):
    """sum over all relations with entries in the set, by multisets"""
    idx = range(len(f))
    fac = math.factorial
    L = []
    for c in itertools.combinations_with_replacement(idx, q + 1):
        cnt = Counter(c)
        mult = fac(q + 1)
        for k in cnt.values():
            mult //= fac(k)
        L.append((sum(f[i] for i in c), sum(f[i] ** 2 for i in c), mult * np.prod([a[i] for i in c])))
    ls = np.array([x[0] for x in L], dtype=np.int64)
    lq = np.array([x[1] for x in L], dtype=np.int64)
    lv = np.array([x[2] for x in L])
    pos = {x: i for i, x in enumerate(f)}
    out = np.zeros(len(f), complex)
    outside = 0.0
    for c in itertools.combinations_with_replacement(idx, q):
        cnt = Counter(c)
        mult = fac(q)
        for k in cnt.values():
            mult //= fac(k)
        n = ls - sum(f[i] for i in c)
        hit = np.nonzero(n * n == lq - sum(f[i] ** 2 for i in c))[0]
        val = mult * np.prod([np.conj(a[i]) for i in c])
        for h in hit:
            nn = int(n[h])
            if nn in pos:
                out[pos[nn]] += lv[h] * val
            else:
                outside += abs(lv[h] * val)
    return out, outside


def part_B():
    for q, J in [(2, 1), (2, 2), (3, 1), (3, 2), (4, 1), (4, 2)]:
        st = [(random.randint(-3000, 3000), random.randint(-3000, 3000)) for _ in range(J)]
        f = flat(*chain(random.randint(1, 10**6), st))
        a = np.random.randn(len(f)) + 1j * np.random.randn(len(f))
        b, outside = brute(q, f, a)
        r = Resonant(q, J).rhs(a)
        err = np.abs(b - r).max() / np.abs(b).max()
        report(f"B q={q} J={J}: averages against the sum over all relations", err < 1e-11 and outside == 0, f"relative difference {err:.1e}, outside {outside}")


# ---------- C. transport ----------
def gamma(q, J, nu=1):
    """value of kappa_{j,j-1} at I = 1: (q+1) sum_{|m|=q-2} q!^2/((m+rho)!(m+rho')!)"""
    N = 3 * J * nu
    fac = math.factorial
    # series: modes alpha, beta contribute sum_m x^m/((m+1)! m!), g: sum_m x^m/(m!(m+2)!), others: sum x^m/m!^2
    K = q - 1
    al = [1 / (fac(m + 1) * fac(m)) for m in range(K)]
    gg = [1 / (fac(m) * fac(m + 2)) for m in range(K)]
    ot = [1 / fac(m) ** 2 for m in range(K)]
    P = [1.0] + [0.0] * (K - 1)
    for ser, times in [(al, 2), (gg, 1), (ot, N - 3)]:
        for _ in range(times):
            P = list(np.convolve(P, ser)[:K])
    return (q + 1) * fac(q) ** 2 * P[q - 2]


def law_defects(J, a, R):
    """defects of the conservation laws at one point: d/dt|a_l|^2 = 2 Im(conj(a_l) R_l), no time step involved"""
    d = 2 * (np.conj(a) * R).imag
    size = np.abs(2 * np.conj(a) * R).max()
    dT = np.array([d[r : J + 1].sum() for r in range(J + 1)])  # d/dt of T_r = sum_{j>=r} |z_j|^2, r = 0..J
    al, be, gg = d[J + 1 :: 3], d[J + 2 :: 3], d[J + 3 :: 3]
    low = max(np.abs(al + dT[1:]).max(), np.abs(be + dT[1:]).max(), np.abs(gg - 2 * dT[1:]).max())
    return abs(dT[0]) / size, low / size, np.abs(d).max() / size


def part_L():
    """conservation laws for the vector field, amplitudes random and of size 1 (all modes)"""
    for q, J in [(2, 1), (2, 2), (3, 1), (3, 2), (4, 1), (4, 2)]:
        worst = [0.0, 0.0]
        moved = 0.0
        for _ in range(3):
            st = [(random.randint(-3000, 3000), random.randint(-3000, 3000)) for _ in range(J)]
            f = flat(*chain(random.randint(1, 10**6), st))
            a = np.random.randn(len(f)) + 1j * np.random.randn(len(f))
            h, l, m = law_defects(J, a, brute(q, f, a)[0])
            worst = [max(worst[0], h), max(worst[1], l)]
            moved = max(moved, m)
        report(f"L q={q} J={J}: laws for the sum over all relations", max(worst) < 1e-12 and moved > 1e-3, f"mass of the high modes {worst[0]:.1e}, low modes {worst[1]:.1e}; largest single change {moved:.1e}")
    for q, J in [(2, 40), (3, 20), (4, 20)]:
        S = Resonant(q, J)
        a = np.random.randn(S.n) + 1j * np.random.randn(S.n)
        h, l, m = law_defects(J, a, S.rhs(a))
        report(f"L q={q} J={J}: laws for the averages", max(h, l) < 1e-12 and m > 1e-6, f"mass of the high modes {h:.1e}, low modes {l:.1e}; largest single change {m:.1e}")


def integrate(q, J, eta, steps, frame):
    """RK4 on [0, J/(8 gamma)].  frame=1: only the common frequency of the low modes is removed (first two runs);
    frame=2: also a common frequency of the high modes.  Real diagonal terms do not change d/dt|a_l|^2."""
    S = Resonant(q, J)
    a = np.zeros(S.n, complex)
    a[0] = eta
    a[J + 1 :] = 1
    gam = gamma(q, J)
    r0 = S.rhs(a)
    om = np.full(S.n, (r0[J + 1] / a[J + 1]).real)
    w0 = abs((r0[0] / a[0]).real - om[0])
    if frame == 2:
        om[: J + 1] = (r0[0] / a[0]).real
    F = lambda x: -1j * (S.rhs(x) - om * x)
    T = J / (8 * gam)  # five times the time of Proposition 5
    h = T / steps
    line = []
    for i in range(steps):
        k1 = F(a)
        k2 = F(a + h / 2 * k1)
        k3 = F(a + h / 2 * k2)
        k4 = F(a + h * k3)
        a = a + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if (i + 1) % (steps // 5) == 0:
            z2 = np.abs(a[: J + 1]) ** 2
            line.append(round(float((np.arange(J + 1) * z2).sum() / eta**2), 3))
    z2 = np.abs(a[: J + 1]) ** 2
    Tr = np.array([z2[r:].sum() for r in range(1, J + 1)])
    low = max(np.abs(np.abs(a[J + 1 :: 3]) ** 2 - (1 - Tr)).max(), np.abs(np.abs(a[J + 2 :: 3]) ** 2 - (1 - Tr)).max(), np.abs(np.abs(a[J + 3 :: 3]) ** 2 - (1 + 2 * Tr)).max())
    return line, z2.sum() / eta**2 - 1, low, gam, w0, h


def part_S():
    """step size test for the frame of the first two runs: RK4 damps e^{-iwt} by the factor 1-(wh)^6/144 per step"""
    q, J = 3, 20
    prev = None
    for steps in (250, 500, 1000):
        line, mass, low, gam, w0, h = integrate(q, J, 0.1 / J, steps, 1)
        pred = -steps * (w0 * h) ** 6 / 72
        ratio = "" if prev is None else f", ratio to the previous step size {prev / mass:.1f} (order five: 32)"
        report(f"S q={q} J={J} steps={steps}: mass of the high modes, relative change", 0.5 < mass / pred < 2, f"{mass:.3e}, predicted from the damping of RK4 {pred:.3e}{ratio}")
        prev = mass


def part_C(maxtime=900):
    t0 = time.time()
    for q, J, eta in [(2, 40, 0.1 / 40), (3, 20, 0.1 / 20), (3, 40, 0.1 / 40), (4, 20, 0.1 / 20), (4, 40, 0.1 / 40)]:
        if time.time() - t0 > maxtime:
            print("time limit, rest of part C skipped")
            break
        steps = 40 * J
        line, mass, low, gam, w0, h = integrate(q, J, eta, steps, 2)
        report(f"C q={q} J={J}: mean of j at t = (1,2,3,4,5) J/(40 gamma)", line[0] >= J / 160 and low < 1e-7 and abs(mass) < 1e-6,
               f"{line}, bound J/160 = {J/160}, gamma = {gam:.4g}, mass of the high modes (relative) {mass:.1e}, low modes {low:.1e}, steps {steps}")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "ABLSC"
    if "A" in which:
        part_A()
    if "B" in which:
        part_B()
    if "L" in which:
        part_L()
    if "S" in which:
        part_S()
    if "C" in which:
        part_C()
    print("ALL OK" if OK else "SOME CHECK FAILED")
