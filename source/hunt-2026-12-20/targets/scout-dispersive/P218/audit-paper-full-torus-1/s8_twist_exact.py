"""Exact test of the twist formula of Section 10 (own script, no torus theory used).

f(t) = lam t^p + mu t^(p+1), H = random Schroedinger operator on 6 sites, one mode n0 is excited:
u = e^{-i w t} phi,  H phi + f(phi^2) phi = w phi,  I = sum phi^2.
Then omega_{n0}(I) = w (= dEnergy/dI), and the other frequencies at I_n = 0 are w + Lambda_n, where Lambda_n are the
eigenvalues with positive signature of the linearization.  So omega_n(I_{n0}) is known exactly.
Claim (twistp): p-th divided difference of omega_n in tau (I = rho tau)  =  lam rho^p (p+1-p delta) T^(p)_{n n0} + smaller terms.
Printed: maximum over all n, n0 of the error divided by rho^p, for decreasing rho.
"""
import mpmath as mp
import random

mp.mp.dps = 60
random.seed(11)
N = 6
eps = mp.mpf("0.08")
while True:                       # a sample without nearly equal eigenvalues, so that rho = 0.01 is already small
    H = mp.matrix(N, N)
    for i in range(N):
        H[i, i] = mp.mpf(random.uniform(-1, 1))
        if i: H[i, i - 1] = H[i - 1, i] = eps
    E, Psi = mp.eigsy(H)
    if min(E[i + 1] - E[i] for i in range(N - 1)) > 0.2: break
print("eigenvalues", [round(float(x), 3) for x in E])


def ground(n0, I, f, df):
    phi = mp.matrix([mp.sqrt(I) * Psi[i, n0] for i in range(N)]); w = E[n0]
    for _ in range(50):
        r = H * phi
        R = mp.matrix(N + 1, 1); J = mp.matrix(N + 1, N + 1)
        for i in range(N):
            t = phi[i] ** 2
            R[i] = r[i] + (f(t) - w) * phi[i]
            for j in range(N): J[i, j] = H[i, j]
            J[i, i] += f(t) - w + 2 * df(t) * t
            J[i, N] = -phi[i]; J[N, i] = 2 * phi[i]
        R[N] = sum(phi[i] ** 2 for i in range(N)) - I
        d = mp.lu_solve(J, -R)
        for i in range(N): phi[i] += d[i]
        w += d[N]
        if mp.norm(d) < mp.mpf(10) ** (-55): break
    return phi, w


def freqs(n0, I, f, df):
    phi, w = ground(n0, I, f, df)
    M = mp.matrix(2 * N, 2 * N)
    for i in range(N):
        t = phi[i] ** 2
        for j in range(N):
            M[i, j] = H[i, j]; M[N + i, N + j] = -H[i, j]
        a = -w + f(t) + df(t) * t
        M[i, i] += a; M[N + i, N + i] -= a
        M[i, N + i] = df(t) * t; M[N + i, i] = -df(t) * t
    ev, vec = mp.eig(M)
    out = [None] * N
    out[n0] = w
    for k in range(2 * N):
        pa = sum(abs(vec[i, k]) ** 2 for i in range(N)); pb = sum(abs(vec[N + i, k]) ** 2 for i in range(N))
        if abs(pa - pb) < mp.mpf("1e-6") * (pa + pb) or pa < pb: continue
        ov = [abs(sum(vec[i, k] * Psi[i, n] for i in range(N))) ** 2 / pa for n in range(N)]
        n = max(range(N), key=lambda j: ov[j])
        if n != n0: out[n] = w + mp.re(ev[k])
    return out


def dd(ts, fs):
    d = list(fs)
    for i in range(1, len(ts)):
        d = [(d[j + 1] - d[j]) / (ts[j + i] - ts[j]) for j in range(len(d) - 1)]
    return d[0]


for p in (1, 2, 3):
    lam, mu = mp.mpf("-1.3"), mp.mpf("0.7")
    f = lambda t: lam * t ** p + mu * t ** (p + 1)
    df = lambda t: lam * p * t ** (p - 1) + mu * (p + 1) * t ** p
    ts = [1 + mp.mpf(j) / (p + 1) + mp.mpf("0.05") for j in range(p + 1)]
    line = []
    for k in (2, 3, 4):
        rho = mp.mpf(10) ** (-k)
        worst = worst2 = 0
        for n0 in range(N):
            W = [freqs(n0, rho * t, f, df) for t in ts]
            for n in range(N):
                T = sum(Psi[x, n] ** 2 * Psi[x, n0] ** (2 * p) for x in range(N))
                got = dd(ts, [w[n] for w in W]) / rho ** p
                worst = max(worst, abs(got - lam * (p + 1 - p * (n == n0)) * T))
                worst2 = max(worst2, abs(got - lam * (p + 1) * T) if n == n0 else 0)
        line.append(f"rho=1e-{k}: {float(worst):.1e} (without the term -p delta: {float(worst2):.2f})")
    print(f"p={p}: max error / rho^p  " + ";  ".join(line), flush=True)

# The case for which alternative (tau) is needed: two sites with equal V, k = (1,-1), K_x = psi_1(x)^2 - psi_2(x)^2 = 0.
# Claim: p-th divided difference of k.omega = lam rho^p [ (p+1) sum psi^{2p} K_x - p T ] = -p lam rho^p 2^{-p}, although E_1-E_2 does not move with V_1+V_2.
N = 2
H = mp.matrix([[mp.mpf("0.3"), eps], [eps, mp.mpf("0.3")]])
E, Psi = mp.eigsy(H)
for p in (1, 2, 3):
    f = lambda t: lam * t ** p + mu * t ** (p + 1)
    df = lambda t: lam * p * t ** (p - 1) + mu * (p + 1) * t ** p
    ts = [1 + mp.mpf(j) / (p + 1) + mp.mpf("0.05") for j in range(p + 1)]
    r = []
    for k in (3, 4, 5):
        rho = mp.mpf(10) ** (-k)
        W = [freqs(0, rho * t, f, df) for t in ts]
        r.append(float(dd(ts, [w[0] - w[1] for w in W]) / (-p * lam * rho ** p / 2 ** p)))
    print(f"dimer, p={p}: Delta^p(omega_1-omega_2)/(-p lam rho^p 2^-p) for rho=1e-3, 1e-4, 1e-5: " + ", ".join(f"{x:.5f}" for x in r))
