"""Lemmas 7, 8, 9, 12 of CONSTRUCTOR.md (Lemmas 12, 13, 14, 17 of the paper) in the flat model Delta u + k^2 u = 0, k = 1/20 (psi = 0, K = 0, so V = k^2, theta = k^2).  AI-generated (Grok Build).
Own code, not derived from scripts/check_global.py.  u = Re sum c_m z^m 0F1(;m+1;-k^2|z|^2/4),  G = u_x - i u_y,  Lam = |G|^2 + k^2 u^2/2,  v = log Lam,
exact: v_x - i v_y = 2 G_z conj(G) / Lam.   mu = Delta v + k^2 dA.
Lemma 7: flux of grad v through a circle >= - k^2 area (tested on random circles).      Lemma 8: n / (1 + mu(D_5)),  n = zeros of 2 d_z(u/p) in D_2;
Lemma 13 of the paper: the same with D_7 (claimed: n <= C + mu(D_7)).
Lemma 9: int_{D_1} |grad v| / (1 + N).                                                    Lemma 12: N / (1 + |Z cap D_11|)."""
import numpy as np, subprocess, time
from scipy.special import hyp0f1, j0, j1
rng = np.random.default_rng(11); k = 1/20; q = k*k/4
def fields(c, z):
    X = -q*np.abs(z)**2; M = len(c) - 1; F = [hyp0f1(m+1, X) for m in range(M+3)]; u = 0; G = 0; Gz = 0
    for m in range(M+1):
        u = u + (c[m]*z**m*F[m]).real; G = G + np.conj(-q/(m+1)*c[m]*z**(m+1)*F[m+1]); Gz = Gz + np.conj(q*q/((m+1)*(m+2))*c[m]*z**(m+2)*F[m+2])
        if m >= 1: G = G + m*c[m]*z**(m-1)*F[m-1]
        if m >= 2: Gz = Gz + m*(m-1)*c[m]*z**(m-2)*F[m-2]
    G = G - q*np.conj(z)*c[0]*F[1]; Gz = Gz + q*q*np.conj(z)**2*c[0]*F[2]/2 - (q*np.conj(z)*c[1]*F[1] if M >= 1 else 0)     # d_z of z^m F_m for m = 0, 1
    return u, G, Gz
def gradv(c, z): u, G, Gz = fields(c, z); return 2*Gz*np.conj(G)/(np.abs(G)**2 + k*k*u*u/2)
def flux(c, y, t, n=8192): e = np.exp(2j*np.pi*(np.arange(n)+.5)/n); f = (gradv(c, y+t*e)*e).real; return f.mean()*2*np.pi*t, np.abs(f).max()
T = np.exp(2j*np.pi*np.arange(4096)/4096)
def mm(c, R): return max(np.abs(fields(c, s*R*T)[0]).max() for s in np.linspace(.05, 1, 14))
def ncrit(c):
    z = 2*T; u, G, _ = fields(c, z); p = j0(2*k)/j0(12*k); dp = -k*j1(2*k)/j0(12*k)*np.conj(z)/2; g = G/p - u*dp/p**2; a = np.angle(np.roll(g, -1)/g); return int(round(a.sum()/2/np.pi)), np.abs(a).max()
def length(c, R):
    s = f"J {len(c)-1} {k!r} {R!r} 24\n" + "".join(f"{float(x.real)!r} {float(x.imag)!r}\n" for x in c); return float(subprocess.run(["timeout", "120", "/tmp/aud257/nodal", ".25", "18"], input=s, capture_output=True, text=True).stdout.split()[1])
def gradint(c, zc):                                        # int_{D_1} |grad v|: polar Gauss grid plus refinement discs round the critical points
    x, w = np.polynomial.legendre.leggauss(160); r = (x+1)/2; W = w/2; e = np.exp(2j*np.pi*(np.arange(720)+.5)/720); z = r[:, None]*e[None, :]; return float((np.abs(gradv(c, z)).mean(1)*2*np.pi*r*W).sum())
def cluster(m, rad, c0): return np.concatenate([c0 + rad*np.sqrt(rng.random(m))*np.exp(2j*np.pi*rng.random(m))])
def integ(z): P = np.poly(z)[::-1]; return np.concatenate([[0], P/np.arange(1, len(P)+1)])      # antiderivative of prod (z - z_j), low order first
fam = {}
for M in (3, 8, 16, 30): fam["random coefficients, deg %d" % M] = [(rng.normal(size=M+1) + 1j*rng.normal(size=M+1))*rng.uniform(.4, 1.2)**(-np.arange(M+1.)) for _ in range(12)]
for m in (2, 5, 12, 25): fam["%d critical points in one small disc" % m] = [(lambda z, s: (lambda c, x: np.concatenate([[c[0] - (np.polyval(c[::-1], x))], c[1:]]))(integ(z), s))(cluster(m, 10**rng.uniform(-3, 0), .8*rng.uniform(-1, 1)), rng.uniform(-1, 1) + .3j) for _ in range(12)]
for m in (2, 6, 15, 30): fam["z^%d - a" % m] = [np.concatenate([[-rng.uniform(0, 1)**m*np.exp(1j*rng.uniform(-1, 1))], np.zeros(m-1), [1]]) for _ in range(12)]
t0 = time.time(); worst = 1e9; best = [0, 0, 0, 0]
print("%-40s %8s %8s   %-14s %-14s %-22s %-18s" % ("family", "max n", "max N", "n/(1+mu(D_5))", "n/(1+mu(D_7))", "int_D1|grad v|/(1+N)", "N/(1+|Z in D_11|)"))
for name, cs in fam.items():
    r8 = r13 = r9 = r12 = 0; nn = NN = 0
    for c in cs:
        c = c.astype(complex)*np.exp(1j*rng.uniform(0, 6.28)); th = np.linspace(0, 1, 40); u1 = fields(c, (th[:, None]*T[None, ::8]))[0]
        N = np.log(mm(c, 8.)/mm(c, 1.)); hasZ = u1.min() < 0 < u1.max()
        for _ in range(12):
            y = 6*np.sqrt(rng.random())*np.exp(6.283j*rng.random()); t = 10**rng.uniform(-2, .6); f, mx = flux(c, y, t)
            if mx*2*np.pi*t/8192 < .05: worst = min(worst, (f + k*k*np.pi*t*t)/(k*k*np.pi*t*t))     # must be >= 0
        mu5 = flux(c, 0, 5., 32768)[0] + k*k*np.pi*25; mu7 = flux(c, 0, 7., 32768)[0] + k*k*np.pi*49
        if hasZ: n, da = ncrit(c); r8 = max(r8, n/(1+mu5) if da < 1.5 else 0); r13 = max(r13, n/(1+mu7) if da < 1.5 else 0); nn = max(nn, n)
        r9 = max(r9, gradint(c, None)/(1+N)); NN = max(NN, N); r12 = max(r12, N/(1+length(c, 11.)))
    best = [max(a, b) for a, b in zip(best, (r8, r9, r12, r13))]
    print("%-40s %8d %8.1f   %-14.4f %-14.4f %-22.3f %-18.4f" % (name, nn, NN, r8, r13, r9, r12), flush=True)
print("Lemma 7: least value of mu(disc)/(k^2 area) over random discs = %.3e (>= 0)" % worst)
print("maxima: with D_5 %.4f, with D_7 %.4f (1/(4 pi) = %.4f), gradient %.3f, growth %.4f   (%.0f s)" % (best[0], best[3], 1/(4*np.pi), best[1], best[2], time.time()-t0))
