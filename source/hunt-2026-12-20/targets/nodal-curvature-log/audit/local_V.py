"""Theorem 3 with V = k^2 = 1/400 (the largest value that (S) allows), own code (audit/nodal_adaptive.c, mode J).  AI-generated (Grok Build).
u = Re sum_m c_m z^m 0F1(;m+1;-k^2|z|^2/4),  Delta u + k^2 u = 0.   K = total curvature in |z|<1, N = log m(8)/m(1),
n = number of zeros of 2 d_z (u/p) in |z|<2 (winding number), p = J_0(k|z|)/J_0(12k).   Compare with the same coefficients and k = 0."""
import numpy as np, subprocess, time
from scipy.special import hyp0f1, j0, j1
rng = np.random.default_rng(5)
def fields(c, k, z):
    q = k*k/4; X = -q*np.abs(z)**2; M = len(c) - 1; F = [hyp0f1(m+1, X) for m in range(M+2)]
    u = sum((c[m]*z**m*F[m]).real for m in range(M+1))
    G = sum(m*c[m]*z**(m-1)*F[m-1] for m in range(1, M+1)) + sum(np.conj(-q/(m+1)*c[m]*z**(m+1)*F[m+1]) for m in range(M+1)) - c[0]*q*np.conj(z)*F[1]
    return u, G                                            # G = u_x - i u_y
def data(c, k):
    t = np.exp(2j*np.pi*np.arange(4096)/4096); mm = lambda R: max(np.abs(fields(c, k, s*R*t)[0]).max() for s in np.linspace(.1, 1, 10))
    N = np.log(mm(8.0)/mm(1.0)); z = 2*t; u, G = fields(c, k, z); r = 2.0
    p = j0(k*r)/j0(12*k); dp = -k*j1(k*r)/j0(12*k)*np.conj(z)/r        # p_x - i p_y
    g = G/p - u*dp/p**2; a = np.angle(np.roll(g, -1)/g); return N, int(round(a.sum()/2/np.pi)), np.abs(a).max()
def KL(c, k, tol=.12):
    s = f"J {len(c)-1} {k!r} 1.0 16\n" + "".join(f"{float(x.real)!r} {float(x.imag)!r}\n" for x in c)
    o = subprocess.run(["timeout", "300", "/tmp/aud257/nodal", str(tol), "20"], input=s, capture_output=True, text=True).stdout.split(); return float(o[0]), float(o[1])
t0 = time.time(); best = {}
def nested(k, q=1/8):
    B = np.array([0j])
    for _ in range(k): B = np.concatenate([B*q - 1, B*q + 1])
    return B*.45
fam = []
for M in (3, 6, 12, 24):
    for s in (.5, 1., 2.): fam += [("random coefficients s=%.1f" % s, M, [(rng.normal(size=M+1) + 1j*rng.normal(size=M+1))*s**(-np.arange(M+1.)) for _ in range(5)])]
for m in (1, 2, 3, 4): fam += [("nested pairs", 2**m, [np.poly(nested(m))[::-1]*np.exp(1j*rng.uniform(0, 6.28)) for _ in range(4)])]
for M in (4, 8, 16, 24): fam += [("random zeros in D_1", M, [np.poly(np.sqrt(rng.random(M))*np.exp(2j*np.pi*rng.random(M)))[::-1]*np.exp(1j*rng.uniform(0, 6.28)) for _ in range(5)])]
print("%-30s %4s %22s %22s   max relative change of K, of L" % ("family", "deg", "max ratio, V=1/400", "max ratio, V=0"))
for name, M, cs in fam:
    R = {.05: [], 0.0: []}; KK = {.05: [], 0.0: []}
    for c in cs:
        for k in (.05, 0.0):
            c = np.asarray(c, complex); N, n, da = data(c, k); K, L = KL(c, k); R[k].append(K/(1 + N + n*np.log(2 + n))); KK[k].append((K, L, n, N))
    a, b = np.array(KK[.05]), np.array(KK[0.0]); d = lambda i: np.max(np.abs(a[:, i] - b[:, i])/np.maximum(1e-3 + b[:, i], .5))
    print("%-30s %4d %22.4f %22.4f   %.3f %.3f   n<=%d N<=%.1f" % (name, M, max(R[.05]), max(R[0.0]), d(0), d(1), a[:, 2].max(), a[:, 3].max()), flush=True)
print("%.0f s" % (time.time() - t0))
