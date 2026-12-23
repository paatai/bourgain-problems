"""Adversarial search against Theorem 3 (local bound) of CONSTRUCTOR.md, own code (audit/nodal_adaptive.c).  AI-generated (Grok Build).
u = Re( e^{i th} e^{lam z} prod_j (z - xi_j) ) (harmonic, V = 0).  K = total curvature of {u=0} in |z|<1, L = length there,
N = log max_{|z|=8}|u| / max_{|z|=1}|u|, n = number of zeros of f' = f (lam + sum 1/(z-xi_j)) in |z|<=2.
Ratio rho = K / (1 + N + n log(2+n)).   Part A: random restarts + Nelder-Mead for small degree.   Part B: structured families, large degree."""
import numpy as np, subprocess, sys, time
from scipy.optimize import minimize
rng = np.random.default_rng(77)
EXE = "/tmp/aud/nodal"
def run(txt, tol=.12, depth=20, to=300):
    r = subprocess.run(["timeout", str(to), EXE, str(tol), str(depth)], input=txt, capture_output=True, text=True); return [list(map(float, l.split())) for l in r.stdout.splitlines()]
def prob(xi, lam, th, G=16): return f"E {len(xi)} {lam!r} {th!r} 1.0 {G}\n" + "".join(f"{float(z.real)!r} {float(z.imag)!r}\n" for z in xi)
def logmax(xi, lam, th, R, M=4096):
    z = R*np.exp(2j*np.pi*np.arange(M)/M); l = lam*z + 1j*th
    for x in xi: l = l + np.log(z - x)
    return np.max(l.real + np.log(np.abs(np.cos(l.imag)) + 1e-300))
def NN(xi, lam, th): return logmax(xi, lam, th, 8.0) - logmax(xi, lam, th, 1.0)
def ncrit(xi, lam):
    P = np.poly(xi); D = np.polyadd(np.polyder(P), lam*P) if lam != 0 else np.polyder(P); return int(np.sum(np.abs(np.roots(D)) <= 2.0))
def ratio(xi, lam, th, tol=.12, G=16, n=None):
    o = run(prob(xi, float(lam), float(th), G), tol)
    if not o: return 0, 0, 0, 0, 0
    K, L, un, nev = o[0]; N = NN(xi, lam, th); n = ncrit(xi, lam) if n is None else n
    return K/(1 + N + n*np.log(2 + n)), K, L, N, n
if __name__ == "__main__":
    t0 = time.time(); more = "more" in sys.argv; second = "rest" in sys.argv or more   # "rest": only the families after the nested clusters; "more": only the last three families
    if not second: print("A. optimisation, degree m = number of factors")
    for m in () if second else (2, 3, 4, 5, 6, 8):
        best = (0,)
        for rep in range(14 if m <= 5 else 9):
            if time.time() - t0 > 3000: break
            x0 = np.concatenate([rng.normal(size=2*m)*rng.uniform(.2, .8), [rng.uniform(0, 6.28), rng.choice([0, 1, 4])*rng.normal()]])
            f = lambda x: -ratio(x[:m] + 1j*x[m:2*m], x[2*m+1], x[2*m], .15, 10)[0]
            r = minimize(f, x0, method="Nelder-Mead", options=dict(maxfev=260, xatol=1e-3, fatol=1e-4, adaptive=True))
            if -r.fun > best[0]: best = (-r.fun, r.x)
        x = best[1]; v = ratio(x[:m] + 1j*x[m:2*m], x[2*m+1], x[2*m], .05, 16)
        print("m=%2d  max K/(1+N+n log(2+n)) = %.4f   K=%.3f L=%.3f N=%.2f n=%d  K/N=%.3f  (%.0f s)" % (m, v[0], v[1], v[2], v[3], v[4], v[1]/max(v[3], 1e-9), time.time() - t0), flush=True)
    if not second: print("B. families")
    def show(name, xi, lam, reps=4, G=24):
        vs = [ratio(xi, lam, 2*np.pi*rng.random(), .12, G) for _ in range(reps)]; b = max(vs); m = np.mean([v[1] for v in vs]); 
        print("%-34s m=%4d lam=%6.0f  n=%4d N=%8.2f  mean K=%9.2f max K=%9.2f  max ratio=%.4f  L/(1+N)=%.3f  K/(N log(2+N))=%.3f" % (name, len(xi), lam, b[4], b[3], m, b[1], b[0], max(v[2]/(1+v[3]) for v in vs), max(v[1]/(v[3]*np.log(2+v[3])) for v in vs)), flush=True)
    for k in () if second else range(1, 7):
        B = np.array([0j]); 
        for _ in range(k): B = np.concatenate([B/12 - 1, B/12 + 1])
        show("nested clusters 1/12", B*.45, 0.0)
    for k in () if more else range(1, 5):
        B = np.array([0j])
        for _ in range(k): B = (B[:, None]/8 + np.exp(2j*np.pi*np.arange(3)/3)[None, :]).ravel()
        show("nested triples 1/8", B*.45, 0.0)
    for g in () if more else (2, 4, 6, 8):
        s = 1.0/g; q = (np.arange(g) - (g-1)/2)*s; xi = (q[:, None] + 1j*q[None, :]).ravel()
        for mult in (2., 8.) if g < 8 else (2.,): show("grid in a field (Prop. 13)", xi, mult*len(xi))
    for m in (10, 20, 40, 80): show("random in D_1", np.sqrt(rng.random(m))*np.exp(2j*np.pi*rng.random(m)), 0.0)
    for m in (10, 20, 40, 80): show("random in D_1, field 3m", np.sqrt(rng.random(m))*np.exp(2j*np.pi*rng.random(m)), 3.0*m)
    for m in (4, 8, 16, 32, 64): show("z^m - a", .5*np.exp(2j*np.pi*np.arange(m)/m), 0.0)
    print("%.0f s" % (time.time() - t0))
