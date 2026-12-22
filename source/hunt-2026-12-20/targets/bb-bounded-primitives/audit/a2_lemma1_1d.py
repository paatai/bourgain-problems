# Audit of P210, script 2: Lemma 1 in dimension n = 1 with a general matrix kernel (E = R^2, F = R^2 + R^2).
#   H(x)v = (phi(x)v, Theta(x)v),  Psi(u,w) = A(u) - |w|^r,  A(v) = int|Theta(x)v|^r dx / int|phi|^r dx,
# so that (4.1) holds for every v.  phi and Theta are arbitrary smooth bumps (phi has nonzero mean), so this is a test of
# the abstract lemma, not of the Hodge kernel.  Measures: point masses v_i in R^2 at sigma_i 2^{-i}, i = 1..N.
# In the variable t = 2^j x:  e_j = | int Psi( sum_i H(t - 2^j z_i) v_i ) dt |.
# Computed: S = sum_j e_j / M^r;  R_j = int a_j^{r-2} T_j dmu (right side of (4.5)); max_j e_j/R_j; sum_j R_j against the
# explicit bound 4 max(1, 1/(r-1)) M^r of (4.6).  Then S is maximised over the v_i (adversarial search), and finally the
# cancellation is destroyed (A replaced by 1.05 A).
import numpy as np, sys, time
from scipy.optimize import minimize

h = 1 / 160.
t = np.arange(-3.2, 3.2 + h / 2, h)
D = 40                                   # atoms with 2^j|z| < 2^{-D} are lumped at 0

def bump(x):
    y = np.zeros_like(x); m = np.abs(x) < 1
    y[m] = np.exp(1 - 1 / (1 - x[m] ** 2)); return y

class Kernel:
    def __init__(self, seed):
        g = np.random.default_rng(seed)
        self.c = g.uniform(-1, 1, (2, 2)); self.d = g.uniform(-1.5, 1.5, (2, 2))
        self.om = g.uniform(1, 7, (2, 2)); self.de = g.uniform(0, 6, (2, 2)); self.p = g.uniform(0.3, 1, 2); self.q = g.uniform(1, 6)
    def phi(self, x): return bump(x) * (self.p[0] + self.p[1] * np.sin(self.q * x))
    def Th(self, x):
        b = bump(x); return np.array([[b * (self.c[a, e] + self.d[a, e] * np.cos(self.om[a, e] * x + self.de[a, e])) for e in range(2)] for a in range(2)])

class Prof:
    """A on the circle, tabulated, with derivative"""
    def __init__(self, K, r, fac=1.0, M=4096, up=16):
        x = np.arange(-1, 1 + h / 2, h); Th = K.Th(x); ph = K.phi(x)
        al = 2 * np.pi * np.arange(M) / M; v = np.stack([np.cos(al), np.sin(al)])
        W = np.einsum('aex,em->amx', Th, v)
        A = ((W ** 2).sum(0) ** (r / 2)).sum(1) / (np.abs(ph) ** r).sum()
        F = np.fft.rfft(A); k = np.arange(len(F)); L = M * up
        G = np.zeros(L // 2 + 1, complex); G[:len(F)] = F; dG = G * 1j * np.arange(len(G))
        self.A = np.fft.irfft(G, L) * up * fac; self.dA = np.fft.irfft(dG, L) * up * fac; self.L = L; self.r = r; self.min = A.min(); self.max = A.max()
    def __call__(self, u):
        rho = np.sqrt((u ** 2).sum(-1)); al = np.arctan2(u[..., 1], u[..., 0]) % (2 * np.pi)
        x = al / (2 * np.pi) * self.L; i = np.floor(x).astype(int) % self.L; f = x - np.floor(x); i1 = (i + 1) % self.L
        A = self.A[i] * (1 - f) + self.A[i1] * f; dA = self.dA[i] * (1 - f) + self.dA[i1] * f
        rr = rho ** (self.r - 1); val = A * rr * rho
        co = np.cos(al); si = np.sin(al)
        g = np.stack([rr * (self.r * A * co - dA * si), rr * (self.r * A * si + dA * co)], -1)
        return val, g

class Cascade:
    """positions sigma_i 2^{-i}; sign pattern of period 1 (all +) or alternating"""
    def __init__(self, K, N, alt):
        self.N = N; self.alt = alt; self.K = K
        ds = np.arange(-1, D + 1)
        self.js = np.arange(-14, N + 3)
        self.P = []
        for par in ((0, 1) if alt else (0,)):
            pos = [((-1.0) ** (d + par) if alt else 1.0) * 2.0 ** (-d) for d in ds] + [0.0]
            ph = np.array([K.phi(t - p) for p in pos]); Th = np.array([K.Th(t - p) for p in pos])
            self.P.append((ph, Th))
        self.ds = ds
    def windows(self, v, par=None):
        N = self.N; J = len(self.js); V = np.zeros((J, len(self.ds) + 1, 2))
        cs = np.vstack([np.cumsum(v[::-1], 0)[::-1], np.zeros((1, 2))])   # cs[i] = sum_{k>=i} v_k (0-based)
        for a, j in enumerate(self.js):
            i = j + self.ds - 1                                             # 0-based index of atom i = j+d
            ok = (i >= 0) & (i < N); V[a, :-1][ok] = v[i[ok]]
            i0 = min(max(j + D, 0), N); V[a, -1] = cs[i0]
        return V
    def adj(self, G):
        """adjoint of windows"""
        N = self.N; g = np.zeros((N, 2)); cum = np.zeros((N + 1, 2))
        for a, j in enumerate(self.js):
            i = j + self.ds - 1; ok = (i >= 0) & (i < N); np.add.at(g, i[ok], G[a, :-1][ok])
            i0 = min(max(j + D, 0), N); cum[i0] += G[a, -1]
        return g + np.cumsum(cum, 0)[:N]
    def e(self, v, A, grad=False):
        V = self.windows(v); J = len(self.js); out = np.zeros(J); GV = np.zeros_like(V)
        for par, (ph, Th) in enumerate(self.P):
            sel = np.arange(J) if not self.alt else np.where((self.js % 2) == par)[0]
            W = V[sel]
            u = np.einsum('jda,dt->jta', W, ph, optimize=True)
            w = np.einsum('jde,daet->jta', W, Th, optimize=True)
            a, ga = A(u); nw = np.sqrt((w ** 2).sum(-1)); val = (a - nw ** A.r).sum(1) * h
            out[sel] = val
            if grad:
                sg = np.sign(val)
                gw = -A.r * (np.maximum(nw, 1e-300) ** (A.r - 2))[..., None] * w
                GV[sel] = h * sg[:, None, None] * (np.einsum('jta,dt->jda', ga, ph, optimize=True) + np.einsum('jta,daet->jde', gw, Th, optimize=True))
        if grad: return np.abs(out), self.adj(GV)
        return np.abs(out)
    def R(self, v, r):
        m = np.sqrt((v ** 2).sum(1)); i = np.arange(1, self.N + 1); z = ((-1.0) ** i if self.alt else 1.0) * 2.0 ** (-i)
        dist = np.abs(z[:, None] - z[None, :]); out = []
        for j in self.js:
            q = dist * 2.0 ** j; near = q <= 2; a = (near * m).sum(1); T = (near * np.minimum(1, q) * m).sum(1)
            ok = m > 0; out.append((m[ok] * a[ok] ** (r - 2) * T[ok]).sum())
        return np.array(out)

def report(C, v, A):
    r = A.r; M = np.sqrt((v ** 2).sum(1)).sum(); e = C.e(v, A); R = C.R(v, r); ok = R > 1e-9 * R.max()
    return e.sum() / M ** r, (e[ok] / R[ok]).max(), R.sum() / M ** r / (4 * max(1, 1 / (r - 1)))

def adversary(C, A, starts, rng, it=150):
    best = (0, None); r = A.r; N = C.N
    def f(x):
        v = x.reshape(N, 2); m = np.sqrt((v ** 2).sum(1) + 1e-30); M = m.sum(); e, g = C.e(v, A, True); S = e.sum()
        if S <= 0: return 0., np.zeros_like(x)
        return -np.log(S) + r * np.log(M), (-g / S + r * v / m[:, None] / M).ravel()
    for s in range(starts):
        k = s % 4
        w = np.ones(N) if k == 0 else (0.9 ** np.arange(N) if k == 1 else rng.exponential(size=N) if k == 2 else 1. / np.arange(1, N + 1))
        an = rng.uniform(0, 2 * np.pi, N) if s % 2 else np.full(N, rng.uniform(0, 2 * np.pi))
        x = (w[:, None] * np.stack([np.cos(an), np.sin(an)], 1)).ravel(); x /= np.abs(x).sum()
        o = minimize(f, x, jac=True, method='L-BFGS-B', options=dict(maxiter=it))
        if np.exp(-o.fun) > best[0]: best = (np.exp(-o.fun), o.x.reshape(N, 2))
    return best

if __name__ == '__main__':
    rng = np.random.default_rng(5); t0 = time.time()
    # correctness of the gradient
    K = Kernel(1); A = Prof(K, 1.6); C = Cascade(K, 7, True); v = rng.normal(size=(7, 2)); e, g = C.e(v, A, True); dv = rng.normal(size=v.shape) * 1e-6
    print('gradient test (relative error):', abs(((C.e(v + dv, A).sum() - C.e(v - dv, A).sum()) / 2 - (g * dv).sum()) / (g * dv).sum()))
    # single point mass at arbitrary positions: (4.1) in the discretisation
    tst = [abs((lambda a, w: (a - ((w ** 2).sum(-1)) ** (A.r / 2)).sum() * h)(A(K.phi(t - p)[:, None] * np.array([.6, .8]))[0], np.einsum('aet,e->ta', K.Th(t - p), np.array([.6, .8])))) for p in (0, .1234567, .5, 1.777)]
    print('discretisation error of (4.1) for one mass:', ['%.1e' % x for x in tst])
    Ns = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else (5, 10, 20, 40, 80, 160)
    seeds = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else (1, 2, 3)
    rs = [float(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else (1.02, 1.1, 1.25, 1.6, 2.0, 3.0, 6.0, 12.0, 20.0)
    for seed in seeds:
        K = Kernel(seed)
        for r in rs:
            A = Prof(K, r); B = Prof(K, r, 1.05)
            print('kernel %d r=%.2f  min A=%.3g max A=%.3g' % (seed, r, A.min, A.max), flush=True)
            for N in Ns:
                res = []
                for alt in (False, True):
                    C = Cascade(K, N, alt)
                    for fam in range(6):
                        an = np.full(N, .7) if fam % 2 == 0 else rng.uniform(0, 2 * np.pi, N)
                        w = (np.ones(N), 0.93 ** np.arange(N), 1. / np.arange(1, N + 1))[fam // 2]
                        v = w[:, None] * np.stack([np.cos(an), np.sin(an)], 1); res.append(report(C, v, A))
                res = np.array(res)
                C = Cascade(K, N, False); v = np.tile([np.cos(.7), np.sin(.7)], (N, 1)) / N
                bad = C.e(v, B).sum()
                line = '   N=%3d families: max S=%8.3f max e_j/R_j=%7.3f max sum R_j/bound(4.6)=%.3f' % (N, res[:, 0].max(), res[:, 1].max(), res[:, 2].max())
                if N <= 80 and seed == 1:
                    adv = [adversary(Cascade(K, N, alt), A, 6 if N <= 20 else 4, rng, 120 if N <= 20 else 80) for alt in (False, True)]
                    rep = [report(Cascade(K, N, alt), adv[k][1], A) for k, alt in enumerate((False, True))]
                    line += ' | adversary: S=%8.3f e_j/R_j=%6.3f sumR/bound=%.3f' % (max(x[0] for x in rep), max(x[1] for x in rep), max(x[2] for x in rep))
                line += ' | 1.05A, equal aligned masses: %8.3f' % bad
                print(line, flush=True)
    print('time %.0f s' % (time.time() - t0))
