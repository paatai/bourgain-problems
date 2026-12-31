"""
Test 5.  A double well with a saddle: strong growth of the linearised flow (rate 2, T = 5), x observed with noise, p hidden.
H_theta = p^2/2 - 2 x^2 + x^4/4 + theta x / 2,  rho_theta ~ exp(-H_theta).  J = 10.
Identity (3.3) with chi = smooth function of lambda_min(G) (so that no non-integrable tail can enter), differential form at theta = theta0:
     d/dtheta E_theta[g chi] = E_theta[ g ( chi D + (d_theta + kappa.grad_h) chi ) ].
Left side by common random numbers + central difference is useless when the flow is chaotic, so g chi is integrated with many samples; we report also
the size of D and of the pathwise derivative.
"""
import sys, numpy as np, jax, jax.numpy as jnp, time
jax.config.update("jax_enable_x64", True)
eps, T, J, K = float(sys.argv[1]), 5.0, 10, 25; tau = T/J; th0 = 0.3; n = int(sys.argv[2])
def H(th, x, p): return p**2/2-2*x**2+x**4/4+.5*th*x
def flow(th, z):
    dt = tau/K; f = lambda z: jnp.array([z[1], 4*z[0]-z[0]**3-.5*th])
    def st(z, _):
        k1 = f(z); k2 = f(z+dt/2*k1); k3 = f(z+dt/2*k2); k4 = f(z+dt*k3); return z+dt/6*(k1+2*k2+2*k3+k4), None
    return jax.lax.scan(st, z, None, length=K)[0]
def C(th, y, h):
    z = jnp.array([y[0]-eps*h[1], h[0]]); out = []
    for j in range(1, J+1):
        z = flow(th, z); out.append(z[0]+eps*h[j+1])
        if j < J: z = jnp.array([y[j]-eps*h[j+1], z[1]])
    return jnp.array(out)
def G_of(th, y, h): A = jax.jacfwd(C, 2)(th, y, h); return A, A@A.T
def kappa(th, y, h):
    A, G = G_of(th, y, h); return -A.T@jnp.linalg.solve(G, jax.jacfwd(C, 0)(th, y, h))
def logr(th, y0, h): return -H(th, y0-eps*h[1], h[0])-.5*jnp.sum(h[1:]**2)
def forward(th, x0, p0, xi):
    z = jnp.array([x0, p0]); y = [x0+eps*xi[0]]
    for j in range(1, J+1): z = flow(th, z); y.append(z[0]+eps*xi[j])
    return jnp.array(y)
def one(x0, p0, xi):
    y = forward(th0, x0, p0, xi); h = jnp.concatenate([jnp.array([p0]), xi]); k = kappa(th0, y, h)
    A, G = G_of(th0, y, h)
    D = jax.grad(logr, 0)(th0, y[0], h)+jnp.dot(k, jax.grad(logr, 2)(th0, y[0], h))+jnp.trace(jax.jacfwd(kappa, 2)(th0, y, h))
    path = jax.jacfwd(lambda t: forward(t, x0, p0, xi))(th0); grow = jnp.max(jnp.abs(jax.jacfwd(lambda z: forward(th0, z[0], z[1], xi))(jnp.array([x0, p0]))))
    return jnp.stack([D, jnp.linalg.eigvalsh(G)[0], jnp.linalg.norm(k), jnp.max(jnp.abs(path)), grow, jnp.cos(y[0])*jnp.cos(y[J]), jnp.cos(y[0]-y[J//2]), jnp.linalg.norm(jax.jacfwd(C, 0)(th0, y, h))])
one = jax.jit(jax.vmap(one))
rng = np.random.default_rng(3)
def sample(n):                                             # rejection sampling of rho_theta0
    xs = []; M = np.exp(4.6)
    while sum(map(len, xs)) < n:
        x = rng.uniform(-4.2, 4.2, 4*n); xs.append(x[rng.uniform(size=4*n)*M < np.exp(2*x**2-x**4/4-.5*th0*x)])
    return np.concatenate(xs)[:n], rng.normal(size=n)
t0 = time.time(); R = []
for i in range(0, n, 5000):
    x0, p0 = sample(5000); R.append(np.array(one(x0, p0, rng.normal(size=(5000, J+1)))))
R = np.concatenate(R); D = R[:, 0]
# d/dtheta log Z(theta0) by quadrature; exact left sides by 2D quadrature of the noise-free correlation (fine grid), central difference
xg = np.linspace(-4.5, 4.5, 6001); wg = np.exp(2*xg**2-xg**4/4-.5*th0*xg); dlZ = -(wg*.5*xg).sum()/wg.sum()
D = D-dlZ
def corr(th, nx=1600, npp=1400):
    x = np.linspace(-4.3, 4.3, nx); p = np.linspace(-6, 6, npp); X, P = np.meshgrid(x, p, indexing='ij'); W = np.exp(-(P**2/2-2*X**2+X**4/4+.5*th*X)); Xs = X.copy(); Ps = P.copy(); dt = tau/K; snap = None
    f = lambda a, b: (b, 4*a-a**3-.5*th)
    for s in range(J*K):
        a1, b1 = f(Xs, Ps); a2, b2 = f(Xs+dt/2*a1, Ps+dt/2*b1); a3, b3 = f(Xs+dt/2*a2, Ps+dt/2*b2); a4, b4 = f(Xs+dt*a3, Ps+dt*b3)
        Xs = Xs+dt/6*(a1+2*a2+2*a3+a4); Ps = Ps+dt/6*(b1+2*b2+2*b3+b4)
        if s == J*K//2-1: snap = Xs.copy()
    e = np.exp(-eps**2)
    return np.array([(W*np.cos(X)*np.cos(Xs)).sum()/W.sum()*e, (W*np.cos(X-snap)).sum()/W.sum()*e])
d = .02; L_ = (corr(th0+d)-corr(th0-d))/(2*d)
q = lambda v: np.quantile(np.abs(v), [.5, .9, .99, .999])
print(f"eps={eps} n={n}  ({time.time()-t0:.0f}s)")
print(" quantiles 50/90/99/99.9%:  |D|", q(D), "\n   |kappa|", q(R[:, 2]), "\n   |d_theta C|", q(R[:, 7]), "\n   pathwise |d y/d theta|", q(R[:, 3]), "\n   growth |D flow|", q(R[:, 4]), "\n   1/lambda_min(G)", q(1/R[:, 1]))
print(" E[D] =", D.mean(), "+-", D.std()/np.sqrt(n))
for i, nm in ((5, "cos y_0 cos y_J"), (6, "cos(y_0 - y_{J/2})")):
    print(f" g = {nm}:  d/dtheta E[g] (quadrature) = {L_[i-5]:.4f}    E[g D] = {(R[:, i]*D).mean():.4f} +- {(R[:, i]*D).std()/np.sqrt(n):.4f}")
