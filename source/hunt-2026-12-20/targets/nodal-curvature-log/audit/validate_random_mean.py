"""Second test of the integrator against the exact mean for random spherical harmonics (Kac-Rice).  AI-generated (Grok Build).
f = random spherical harmonic of degree l, unit variance.  Mean of K = sqrt(2 E (E-2)), mean length = pi sqrt(2 E), E = l(l+1).
(On {f=0} the Hessian is trace-free, |k_g| |grad f| = |Hess f(tau,tau)|, and Bochner's formula gives Var Hess f(tau,tau) = E(E-2)/8.)
Same samples with two tolerances, so that the bias of the adaptive triangles can be separated from the statistical error."""
import numpy as np, subprocess, sys
rng = np.random.default_rng(4711)
def run(l, c, tol):
    t = f"S {l} {max(4, l//2)}\n" + "".join(f"{float(z.real)!r} {float(z.imag)!r}\n" for z in c)
    r = subprocess.run(["/tmp/aud257/nodal", str(tol), "20"], input=t, capture_output=True, text=True).stdout.split(); return float(r[0]), float(r[1])
def rnd(l): c = np.sqrt(2)*(rng.normal(size=l+1) + 1j*rng.normal(size=l+1)); c[0] = rng.normal(); return c
for l, R in ((6, 300), (10, 250), (16, 200)):
    E = l*(l+1); v = np.array([run(l, rnd(l), .12) for _ in range(R)]); k = v[:, 0]; L = v[:, 1]
    print("l=%3d  %d samples, tol .12: mean K = %.2f +- %.2f, exact %.2f (%.1f sigma);  mean length = %.3f +- %.3f, exact %.3f" % (l, R, k.mean(), k.std()/R**.5, (2*E*(E-2))**.5, (k.mean() - (2*E*(E-2))**.5)/(k.std()/R**.5), L.mean(), L.std()/R**.5, np.pi*np.sqrt(2*E)), flush=True)
    d = []
    for _ in range(20):
        c = rnd(l); a = run(l, c, .12)[0]; b = run(l, c, .03)[0]; d.append(a/b - 1)
    print("       bias of tol .12 against tol .03, 20 samples: mean %.5f, min %.5f, max %.5f (relative)" % (np.mean(d), min(d), max(d)), flush=True)
