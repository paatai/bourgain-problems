# Audit of Lemma 21: Birkhoff normal form in a ring, exact polynomial arithmetic (floating point coefficients), V fixed.
# Ring = N sites on a line; "active" = given subset.  K = H_2 + K_4;  chi_j = sum i/((al-be).E) K'_{al be} q^al qb^be;  K^{(j+1)} = exp(ad chi_j) K^{(j)}, ad f = {f,chi},
# {F,G} = -i sum (F_q G_qb - F_qb G_q).  Truncated at degree 2*imax.
# Checks: (1) after step J no monomial of degree <= 2J with active variables only and al != be;  (2) Z_4 = (lam/2) sum (2T - delta T) I I';  (3) coefficients real, chi_j imaginary;
# (4) the bounds |||{f,g}||| <= D D' |||f||| |||g||| and (11.2);  (5) |||K_{2i}|||^{1/(i-1)} against G;  (6) flow: the numerical flow of the ring equation started at Phi^B(q) against Phi^B(q(t)),
# q_n(t) = q_n exp(-i t dZ/dI_n): the difference must have order 2J+1 in the amplitude.
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import itertools, math, time
import numpy as np

class Ring:
    def __init__(s, N, eps, lam, seed, active):
        rng = np.random.default_rng(seed); s.N, s.lam = N, lam; H = np.diag(rng.uniform(-1, 1, N)) + eps * (np.eye(N, k=1) + np.eye(N, k=-1)); s.H = H
        s.E, s.W = np.linalg.eigh(H); s.c = np.abs(s.W).argmax(0); s.act = [n for n in range(N) if s.c[n] in active]; s.T = (s.W**2).T @ (s.W**2)
    def deg(s, m): return sum(m)
    def diam(s, m): c = [s.c[n] for n in range(s.N) if m[n] + m[s.N + n]]; return max(c) - min(c) if c else 0
    def norm(s, f, D=None): return sum(abs(v) * math.exp(3 * s.diam(m)) for m, v in f.items() if D is None or sum(m) == D)
    def K4(s):
        f = {}; N = s.N
        for n1, n2, n3, n4 in itertools.product(range(N), repeat=4):
            m = [0] * (2 * N); m[n1] += 1; m[n2] += 1; m[N + n3] += 1; m[N + n4] += 1; m = tuple(m)
            f[m] = f.get(m, 0) + s.lam / 2 * (s.W[:, n1] * s.W[:, n2] * s.W[:, n3] * s.W[:, n4]).sum()
        return f
    def H2(s):
        f = {}
        for n in range(s.N): m = [0] * (2 * s.N); m[n] = m[s.N + n] = 1; f[tuple(m)] = s.E[n]
        return f
    def br(s, f, g, Dmax):
        r = {}; N = s.N
        for a, x in f.items():
            da = sum(a)
            for b, y in g.items():
                if da + sum(b) - 2 > Dmax: continue
                for n in range(N):
                    c = a[n] * b[N + n] - a[N + n] * b[n]
                    if c:
                        m = [p + q for p, q in zip(a, b)]; m[n] -= 1; m[N + n] -= 1; m = tuple(m); r[m] = r.get(m, 0) - 1j * c * x * y
        return r
    def expad(s, f, chi, Dmax, log=None):
        r = dict(f); t = f; l = 0
        while t:
            l += 1; t = s.br(t, chi, Dmax); t = {m: v / l for m, v in t.items() if v}
            if log is not None: log.append((l, t))
            for m, v in t.items(): r[m] = r.get(m, 0) + v
        return r
    def isact(s, m): return all(n in s.act for n in range(s.N) if m[n] + m[s.N + n])

def add(f, g):
    r = dict(f)
    for m, v in g.items(): r[m] = r.get(m, 0) + v
    return r

def ev(poly, z):                                                     # poly in (q, qb), z = q, qb = conj q
    w = np.concatenate([z, z.conj()]); return sum(v * np.prod([w[i]**e for i, e in enumerate(m) if e]) for m, v in poly.items())

def main(N, eps, lam, seed, active, J, imax):
    s = Ring(N, eps, lam, seed, active); K = add(s.H2(), s.K4()); chis = []; worst112 = 0
    for j in range(2, J + 1):
        Kp = {m: v for m, v in K.items() if sum(m) == 2 * j and s.isact(m) and m[:N] != m[N:]}
        chi = {m: 1j * v / sum((m[n] - m[N + n]) * s.E[n] for n in range(N)) for m, v in Kp.items()}; chis.append(chi); X = s.norm(chi)
        for i in range(2, imax + 1):                                 # (11.2) for the homogeneous parts of K
            f = {m: v for m, v in K.items() if sum(m) == 2 * i}; nf = s.norm(f); log = []; s.expad(f, chi, 2 * imax, log)
            for l, t in log:
                if t: worst112 = max(worst112, s.norm(t) / ((4 * j * j * X)**l * math.comb(i + l - 1, l) * nf))
        K = s.expad(K, chi, 2 * imax)
    bad = max([abs(v) for m, v in K.items() if 4 <= sum(m) <= 2 * J and s.isact(m) and m[:N] != m[N:]] + [0]); imag = max(abs(complex(v).imag) for v in K.values())
    e4 = 0
    for a in range(N):
        for b in range(a, N):
            m = [0] * (2 * N); m[a] += 1; m[b] += 1; m[N + a] += 1; m[N + b] += 1
            if a in s.act and b in s.act: e4 = max(e4, abs(K.get(tuple(m), 0) - (lam / 2) * (4 * s.T[a, b] if a != b else s.T[a, a])))
    G = [s.norm(K, 2 * i)**(1 / (i - 1)) for i in range(2, imax + 1)]
    div = min(abs(sum((m[n] - m[N + n]) * s.E[n] for n in range(N))) for c in chis for m in c)
    print("N=%d eps=%.2f active=%s J=%d: non-resonant rest of degree <= 2J %.1e, imaginary part %.1e, Z_4 error %.1e, (11.2) ratio max %.2f, smallest divisor %.1e, G_i = %s" % (N, eps, [int(s.c[n]) for n in s.act], J, bad, imag, e4, worst112, div, ["%.1e" % g for g in G]), flush=True)
    # (6) dynamics
    q1 = []
    for n in range(N):
        m = [0] * (2 * N); m[n] = 1; f = {tuple(m): 1.0}
        for chi in chis: f = s.expad(f, chi, 2 * J + 1)
        q1.append(f)
    Z = {m: complex(v).real for m, v in K.items() if 2 <= sum(m) <= 2 * J and m[:N] == m[N:]}; rng = np.random.default_rng(1); ph = np.exp(1j * rng.uniform(0, 2 * np.pi, N)); am = np.sqrt(1 + rng.random(N))
    if len(s.act) < N: return
    W, E = s.W, s.E; res = []
    for a in (.04, .02, .01):
        z0 = a * am * ph; I = np.abs(z0)**2; om = np.zeros(N)
        for m, v in Z.items():
            for n in range(N):
                if m[n]: om[n] += v * m[n] * np.prod([I[k]**(m[k] - (k == n)) for k in range(N)])
        Phi = lambda z: np.array([ev(f, z) for f in q1]); q = Phi(z0); T = 20.; ns = 8000; h = T / ns
        F = lambda t, c: -1j * np.exp(1j * E * t) * (W.T @ (lam * np.abs(W @ (np.exp(-1j * E * t) * c))**2 * (W @ (np.exp(-1j * E * t) * c))))
        c = q.astype(complex); t = 0.
        for _ in range(ns):
            k1 = F(t, c); k2 = F(t + h / 2, c + h / 2 * k1); k3 = F(t + h / 2, c + h / 2 * k2); k4 = F(t + h, c + h * k3); c = c + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); t += h
        res.append(np.abs(np.exp(-1j * E * T) * c - Phi(z0 * np.exp(-1j * om * T))).max())
    print("   dynamics, T = 20: error at amplitudes .04, .02, .01: %s; orders %s (expected 2J+1 = %d until the rounding level)" % (["%.1e" % r for r in res], ["%.2f" % math.log2(res[i] / res[i + 1]) for i in range(2)], 2 * J + 1), flush=True)

def brtest(trials=300):
    rng = np.random.default_rng(3); s = Ring(4, .1, 1., 1, range(4)); w = 0; wx = 0
    for _ in range(trials):
        D = int(rng.integers(1, 5)); E = int(rng.integers(1, 5)); fg = []
        for deg in (D, E):
            f = {}
            for _ in range(int(rng.integers(1, 5))): m = [0] * 8; [m.__setitem__(i, m[i] + 1) for i in rng.integers(0, 8, deg)]; f[tuple(m)] = rng.normal()
            fg.append(f)
        w = max(w, s.norm(s.br(fg[0], fg[1], 99)) / (D * E * s.norm(fg[0]) * s.norm(fg[1])))
    a = {(4, 0, 0, 0, 0, 0, 0, 0): 1.}; b = {(0, 0, 0, 0, 3, 0, 0, 0): 1.}; print("bracket bound: largest ratio in %d random pairs %.2f, for q^4 and qb^3 %.2f (must be <= 1)" % (trials, w, s.norm(s.br(a, b, 99)) / 12))

brtest(); t0 = time.time()
main(3, .1, 1., 5, range(3), 2, 4); main(3, .1, 1., 5, range(3), 3, 5); main(3, .3, -1., 6, range(3), 3, 5); main(4, .1, 1., 7, range(4), 2, 3); main(4, .1, 1., 7, range(4), 3, 4); main(5, .1, 1., 8, [1, 2, 3], 3, 3)
print("time %.0f s" % (time.time() - t0))
