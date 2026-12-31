"""
Test 2.  Lemma 3, identity (3.3), on a Hamiltonian system with one degree of freedom (x observed, p hidden), J = 2.
H_theta = p^2/2 + x^2/2 + theta x^4/4 + 0.3 theta^2 x^3/3 + 0.2 theta x p,   rho_theta = Z^-1 exp(-H_theta),   y_j = x(t_j)+eps xi_j.
Deterministic quadrature for smooth chi; also a Lipschitz (kinked) chi, and wrong variants of the formula for comparison.
"""
import numpy as np, jax, jax.numpy as jnp, time
jax.config.update("jax_enable_x64", True)
eps, tau, J, K = 0.5, 0.45, 2, 12
def H(th, x, p): return p**2/2 + x**2/2 + th*x**4/4 + .3*th**2*x**3/3 + .2*th*x*p
def rhs(th, z):
    gx, gp = jax.grad(H, (1, 2))(th, z[0], z[1]); return jnp.array([gp, -gx])
def flow(th, z):
    dt = tau/K
    def st(z, _):
        k1 = rhs(th, z); k2 = rhs(th, z+dt/2*k1); k3 = rhs(th, z+dt/2*k2); k4 = rhs(th, z+dt*k3)
        return z+dt/6*(k1+2*k2+2*k3+k4), None
    return jax.lax.scan(st, z, None, length=K)[0]
def C(th, y, h):                       # h = (p, xi0, xi1, xi2)
    z = jnp.array([y[0]-eps*h[1], h[0]]); out = []
    for j in range(1, J+1):
        z = flow(th, z); out.append(z[0]+eps*h[j+1])
        if j < J: z = jnp.array([y[j]-eps*h[j+1], z[1]])
    return jnp.array(out)
def kappa(th, y, h):
    A = jax.jacfwd(C, 2)(th, y, h); d = jax.jacfwd(C, 0)(th, y, h)
    return -A.T @ jnp.linalg.solve(A@A.T, d)
def logrho_un(th, y0, h): return -H(th, y0-eps*h[1], h[0]) - .5*jnp.sum(h[1:]**2)     # without -log Z(theta)
def chi_smooth(th, y, h): return jnp.exp(-.1*(h[0]-.3)**2 - .05*th*(y[0]-eps*h[1])**2 - .1*jnp.sin(h[2]+y[1])**2)
def chi_lip(th, y, h):    return jnp.clip(2 - jnp.maximum(jnp.abs(h[0]+.2*th), jnp.maximum(jnp.abs(y[1]-eps*h[2]), .7*jnp.abs(h[3]))), 0, 1)
def pieces(chi):
    def f(th, y, h):
        k = kappa(th, y, h)
        D = jax.grad(logrho_un, 0)(th, y[0], h) + jnp.dot(k, jax.grad(logrho_un, 2)(th, y[0], h)) + jnp.trace(jax.jacfwd(kappa, 2)(th, y, h))
        c, (ct, ch) = jax.value_and_grad(chi, (0, 2))(th, y, h)
        noDiv = D - jnp.trace(jax.jacfwd(kappa, 2)(th, y, h))
        return c, D, ct + jnp.dot(k, ch), noDiv
    return f
def g(y): return jnp.cos(1.1*y[0]-.7*y[1]+1.3*y[2]+.4) + jnp.tanh(y[1]*y[2])
def forward(th, x0, p0, xi):           # observed path of the true solution
    z = jnp.array([x0, p0]); y = [x0+eps*xi[0]]
    for j in range(1, J+1): z = flow(th, z); y.append(z[0]+eps*xi[j])
    return jnp.array(y)
def make(chi):
    P = pieces(chi)
    def one(th, x0, p0, xi):
        y = forward(th, x0, p0, xi); h = jnp.concatenate([jnp.array([p0]), xi]); c, D, dc, nd = P(th, y, h)
        G = g(y); w = jnp.exp(-H(th, x0, p0))
        return jnp.stack([w, w*G*c, w*G*(c*D+dc), w*c, w*(c*D+dc), w*G*(c*nd+dc)])
    def cheap(th, x0, p0, xi):
        y = forward(th, x0, p0, xi); h = jnp.concatenate([jnp.array([p0]), xi]); w = jnp.exp(-H(th, x0, p0)); c = chi(th, y, h)
        return jnp.stack([w, w*g(y)*c, w*c])
    return jax.jit(jax.vmap(one, (None, 0, 0, 0))), jax.jit(jax.vmap(cheap, (None, 0, 0, 0)))
# quadrature nodes
def nodes(nx, np_, nxi, R=5.2):
    xs = np.linspace(-R, R, nx); ps = np.linspace(-R-1, R+1, np_)                 # trapezoid, spectrally accurate
    a, b = np.polynomial.hermite_e.hermegauss(nxi); b = b/b.sum()
    X, P, A, B, D = np.meshgrid(xs, ps, a, a, a, indexing='ij'); W = np.einsum('i,j,k->ijk', b, b, b)
    W = np.broadcast_to(W, X.shape)
    return X.ravel(), P.ravel(), np.stack([A.ravel(), B.ravel(), D.ravel()], -1), W.ravel()
def integrate(fun, th, N, bs=200000):
    X, P, XI, W = N; r = 0
    for i in range(0, len(X), bs): r = r + np.array(fun(th, X[i:i+bs], P[i:i+bs], XI[i:i+bs])*W[i:i+bs, None]).sum(0)
    return r
th1, th2 = .5, 1.1
gx, gw = np.polynomial.legendre.leggauss(5); ths = (th1+th2)/2+(th2-th1)/2*gx; gw = gw*(th2-th1)/2
def dlogZ(th, N):                       # d/dtheta log Z by the same quadrature
    X, P, XI, W = N; w = np.exp(-np.array(H(th, X, P)))*W; dH = np.array(jax.jacfwd(H, 0)(th, X, P)); return -(w*dH).sum()/w.sum()
for name, chi, N in [("chi smooth", chi_smooth, nodes(45, 41, 9)), ("chi = 1", lambda th, y, h: 1.0+0*h[0]*th*y[0], nodes(45, 41, 9))]:
    t0 = time.time(); full, cheap = make(chi)
    a, b = integrate(cheap, th1, N), integrate(cheap, th2, N)
    lhs = b[1]/b[0]-a[1]/a[0]; lhs1 = b[2]/b[0]-a[2]/a[0]; r = r1 = rn = 0
    for th, w in zip(ths, gw):
        v = integrate(full, th, N); lz = dlogZ(th, N)
        r += w*(v[2]/v[0]-lz*v[1]/v[0]); r1 += w*(v[4]/v[0]-lz*v[3]/v[0]); rn += w*(v[5]/v[0]-lz*v[1]/v[0])
    print(f"{name}:  E_2[g chi]-E_1[g chi] = {lhs:.10f}   right side of (3.3) = {r:.10f}   without div_h: {rn:.6f}")
    print(f"            with g=1:  {lhs1:.10f}   right side {r1:.10f}    ({time.time()-t0:.0f} s)", flush=True)
# Lipschitz chi: Monte Carlo (quasi-random), difference compared with its standard error
from scipy.stats import qmc, norm
def mc(chi, n=2**21, seeds=4):
    full, cheap = make(chi); L_, R_ = [], []
    for s in range(seeds):
        U = qmc.Sobol(5, seed=s).random(n); U = np.clip(U, 1e-12, 1-1e-12); Zs = norm.ppf(U); x0, p0, xi = Zs[:, 0], Zs[:, 1], Zs[:, 2:]
        q = np.exp(.5*(x0**2+p0**2))                                              # importance weight against the Gaussian proposal
        N = (x0, p0, xi, q/n)
        a, b = integrate(cheap, th1, N), integrate(cheap, th2, N); r = 0
        for th, w in zip(ths, gw):
            v = integrate(full, th, N); lz = dlogZ(th, N); r += w*(v[2]/v[0]-lz*v[1]/v[0])
        L_.append(b[1]/b[0]-a[1]/a[0]); R_.append(r)
    return np.array(L_), np.array(R_)
a, b = mc(chi_lip)
print("chi Lipschitz with kinks: left ", a.mean(), "+-", a.std(ddof=1)/2, "  right", b.mean(), "+-", b.std(ddof=1)/2)
