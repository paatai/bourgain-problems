"""
Test 1.  The real truncated equation (S_theta) on the circle of length 2 pi L, few modes, observation times t_1..t_J.
Checks:  (3.6), (3.7), (3.8), (3.10), (3.12) and (1.4) of the text [C] against automatic differentiation of the map C.
"""
import sys, math
import numpy as np
import jax, jax.numpy as jnp
jax.config.update("jax_enable_x64", True)

p      = int(sys.argv[1]) if len(sys.argv) > 1 else 3
L      = 1
theta0 = 3.4
Nobs, Kc, nmax = 1, 3, 4         # P = {|n|<=1}, P_c = {1<|n|<=3}, X = {|n|<=4}
J, T   = 3, 0.6
eps    = 0.35
V0     = 1.3
tau    = T / J
KZ     = 60                      # steps of Z per interval; u gets 2*KZ steps
M      = 64                      # grid points, no aliasing
ns     = np.arange(-nmax, nmax + 1)
x      = 2 * np.pi * L * np.arange(M) / M
E      = np.exp(1j * np.outer(x, ns / L)) / math.sqrt(2 * np.pi * L)   # E[x,n] = e_n(x)
dx     = 2 * np.pi * L / M
E, nsj = jnp.array(E), jnp.array(ns / L)
isP    = np.abs(ns) <= Nobs
isC    = (np.abs(ns) > Nobs) & (np.abs(ns) <= Kc)
isPerp = ~isP
idxP, idxC, idxPerp = np.where(isP)[0], np.where(isC)[0], np.where(isPerp)[0]
nP, nC, nPerp = len(idxP), len(idxC), len(idxPerp)

def psi(t):
    t = jnp.clip(t, 1e-9, 1 - 1e-9)
    A = jnp.exp(-1 / t); B = jnp.exp(-1 / (1 - t))
    return A / (A + B)
def m(k):
    k = jnp.abs(k)
    return jnp.where(k <= .5, 1.0, jnp.where(k >= 1, 0.0, psi(2 * (1 - k))))
gl_x, gl_w = np.polynomial.legendre.leggauss(200)
gl_x = jnp.array(0.75 + 0.25 * gl_x); gl_w = jnp.array(0.25 * gl_w)
def s_of(theta):
    return (jnp.pi / 2 - jnp.arctan(theta)) / (2 * jnp.pi) \
         + jnp.sum(gl_w * (1 - m(gl_x) ** 2) * theta / (1 + theta ** 2 * gl_x ** 2)) / (2 * jnp.pi)
fact = math.factorial
def heat_poly(a, b, s):          # e^{s Delta} z^a zbar^b as list (coef, i, j)
    return [((4 * s) ** k / fact(k) * fact(a) / fact(a - k) * fact(b) / fact(b - k), a - k, b - k) for k in range(min(a, b) + 1)]
def ev(poly, z):
    zb = jnp.conj(z); r = 0 * z
    for c, i, j in poly: r = r + c * z ** i * zb ** j
    return r
aa = (p + 1) // 2
def F_th(theta, z): return jnp.real(ev([(c / (p + 1), i, j) for c, i, j in heat_poly(aa, aa, s_of(theta))], z))
def f_th(theta, z): return ev(heat_poly(aa, aa - 1, s_of(theta)), z)
def V_th(theta, z): return ev([(c * i, i - 1, j) for c, i, j in heat_poly(aa, aa - 1, s_of(theta)) if i > 0], z)
def U_th(theta, z): return ev([(c * j, i, j - 1) for c, i, j in heat_poly(aa, aa - 1, s_of(theta)) if j > 0], z)

def phys(c): return E @ c
def four(g): return jnp.conj(E).T @ g * dx
def ip(a, b): return jnp.real(jnp.sum(a * jnp.conj(b)))            # < , > in the coefficients w.r.t. e_n
def sym(theta): return m(nsj / theta)
def H_pot(theta, u):
    P2 = sym(theta) ** 2
    return .5 * V0 * jnp.sum((1 - P2) * jnp.abs(u) ** 2) + jnp.sum(F_th(theta, phys(sym(theta) * u))) * dx
def rhs(theta, u):               # u_t
    P1 = sym(theta)
    return -1j * (nsj ** 2 * u + V0 * (1 - P1 ** 2) * u + P1 * four(f_th(theta, phys(P1 * u))))
def Au(theta, u, Z):
    P1 = sym(theta); w = phys(P1 * u); z = phys(P1 * Z)
    return V0 * (1 - P1 ** 2) * Z + P1 * four(V_th(theta, w) * z + U_th(theta, w) * jnp.conj(z))
def rk4(fun, u, dt):
    k1 = fun(u); k2 = fun(u + dt / 2 * k1); k3 = fun(u + dt / 2 * k2); k4 = fun(u + dt * k3)
    return u + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)

# coordinates: y : (J+1, nP) complex ; h = (hperp (nPerp), xi (J+1,nP)) complex.  real vectors via r2c
def r2c(v): return v[..., 0] + 1j * v[..., 1]
def split_h(hv):                 # hv real vector -> hperp, xi
    hv = hv.reshape(-1, 2); c = r2c(hv)
    return c[:nPerp], c[nPerp:].reshape(J + 1, nP)
dimh = 2 * (nPerp + (J + 1) * nP)
# positions (in the real vector hv) of the coordinates of the subspace H
posH = []
for i, k in enumerate(idxPerp):
    if isC[k]: posH += [2 * i, 2 * i + 1]
posH += list(range(2 * nPerp, dimh))
posH = np.array(posH); nH = len(posH); nY = 2 * J * nP

def traj(theta, y, hv):
    hp, xi = split_h(hv)
    u = jnp.zeros(2 * nmax + 1, dtype=complex).at[idxPerp].set(hp).at[idxP].set(y[0] - eps * xi[0])
    out = []
    def step(u, _):
        un = rk4(lambda q: rhs(theta, q), u, tau / (2 * KZ)); return un, un
    for j in range(J):
        uend, us = jax.lax.scan(step, u, None, length=2 * KZ)
        out.append(jnp.concatenate([u[None], us]))
        if j < J - 1:
            u = uend.at[idxP].set(y[j + 1] - eps * xi[j + 1])
    return jnp.stack(out)        # [j, k, n]
def Cmap(theta, y, hv):
    _, xi = split_h(hv)
    U = traj(theta, y, hv)
    return U[:, -1][:, idxP] + eps * xi[1:]          # C_1..C_J
def Creal(theta, y, hv):
    c = Cmap(theta, y, hv).reshape(-1); return jnp.stack([c.real, c.imag], -1).reshape(-1)
def putH(hv, a): return hv.at[posH].add(a)

rng = np.random.default_rng(5)
y0  = jnp.array((rng.normal(size=(J + 1, nP)) + 1j * rng.normal(size=(J + 1, nP))) * .9)
hv0 = jnp.array(rng.normal(size=dimh) * .6)

LL   = lambda th, hv: jax.jacfwd(lambda a: Creal(th, y0, putH(hv, a)))(jnp.zeros(nH))         # matrix nY x nH
dthC = lambda th, hv: jax.jvp(lambda t: Creal(t, y0, hv), (th,), (1.0,))[1]
def kappa(th, hv):
    A = LL(th, hv); G = A @ A.T
    return -A.T @ jnp.linalg.solve(G, dthC(th, hv))

print(f"p={p}, dim H={nH}, dim Y={nY}, J={J}")
A  = np.array(jax.jit(LL)(theta0, hv0)); G = A @ A.T; dC = np.array(jax.jit(dthC)(theta0, hv0))
print("lambda_min(G), lambda_max(G) =", np.linalg.eigvalsh(G)[[0, -1]], " |d_theta C| =", np.linalg.norm(dC))
kap = np.array(jax.jit(kappa)(theta0, hv0))
print("check (3.2): |L kappa + d_theta C| =", np.linalg.norm(A @ kap + dC))
Jk  = np.array(jax.jit(jax.jacfwd(lambda a: kappa(theta0, putH(hv0, a))))(jnp.zeros(nH)))
divAD = np.trace(Jk)

# --- algebraic form of (3.12) with AD Hessians
H2  = np.array(jax.jit(jax.jacfwd(jax.jacfwd(lambda a: Creal(theta0, y0, putH(hv0, a)))))(jnp.zeros(nH)))   # [c, b, q]
dLt = np.array(jax.jit(jax.jacfwd(lambda a: dthC(theta0, putH(hv0, a))))(jnp.zeros(nH)))                     # [c, q]
Gi  = np.linalg.inv(G); Ys = Gi @ dC; MM = Gi @ A; PP = A.T @ Gi @ A
I1  = np.einsum('cbq,bq,c->', H2, np.eye(nH) - PP, Ys)
I2  = np.einsum('cbq,b,cq->', H2, kap, MM)
I3  = np.einsum('cq,cq->', dLt, MM)
print("div_h kappa by AD            =", divAD)
print("(3.12), Hessians of C by AD  =", -(I1 + I2 + I3), "  terms:", -I1, -I2, -I3)

# --- the duality formulas with Z_Y
Utr   = traj(theta0, y0, hv0)
def Z_of(Yv):                    # Yv real vector (nY): returns Z on the nodes 0,2,4.. of u; Z[j,k], k=0..KZ ; Zplus[j]=Z(t_j^+), j=1..J
    Y = r2c(Yv.reshape(-1, 2)).reshape(J, nP)
    Zp = jnp.zeros(2 * nmax + 1, dtype=complex); out = [None] * J; plus = [None] * (J + 1); plus[J] = Zp
    dt = -tau / KZ
    for j in range(J - 1, -1, -1):
        Z = Zp.at[idxP].set(1j * Y[j])                   # Z(t_{j+1}^-) = (1-P)Z(t^+) + iY
        lst = [Z]
        for k in range(KZ, 0, -1):
            u1, um, u0 = Utr[j, 2 * k], Utr[j, 2 * k - 1], Utr[j, 2 * k - 2]
            g = lambda u, q: -1j * (nsj ** 2 * q + Au(theta0, u, q))
            k1 = g(u1, Z); k2 = g(um, Z + dt / 2 * k1); k3 = g(um, Z + dt / 2 * k2); k4 = g(u0, Z + dt * k3)
            Z = Z + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4); lst.append(Z)
        out[j] = jnp.stack(lst[::-1]); Zp = Z; plus[j] = Z
    return jnp.stack(out), jnp.stack(plus)
Z_of = jax.jit(Z_of)
Yv = jnp.array(rng.normal(size=nY)); a = jnp.array(rng.normal(size=nH)); b = jnp.array(rng.normal(size=nH))
Z, Zp = Z_of(Yv)
def dec(a):
    hp, al = split_h(jnp.zeros(dimh).at[posH].set(a)); return jnp.zeros(2 * nmax + 1, dtype=complex).at[idxPerp].set(hp), al
ap, al = dec(a)
onP = lambda v: v[idxP]
lhs = float(jnp.dot(Yv, A @ a))
r36 = ip(1j * ap, Z[0, 0]) - eps * ip(1j * al[0], onP(Z[0, 0])) \
    + eps * sum(ip(1j * al[j], onP(Z[j - 1, -1] - Zp[j])) for j in range(1, J + 1))
print("(3.6):  AD", lhs, "  formula", float(r36))
r310 = jnp.sum(jnp.abs(Z[0, 0][idxC]) ** 2) + eps ** 2 * jnp.sum(jnp.abs(onP(Z[0, 0])) ** 2) \
     + eps ** 2 * sum(jnp.sum(jnp.abs(onP(Z[j - 1, -1] - Zp[j])) ** 2) for j in range(1, J + 1))
print("(3.10): |L^*Y|^2 AD", float(jnp.sum((A.T @ Yv) ** 2)), "  formula", float(r310))
simp = np.ones(KZ + 1); simp[1:-1:2] = 4; simp[2:-1:2] = 2; simp = simp * (tau / KZ) / 3
Us = Utr[:, ::2]
Q  = lambda th, u: jax.jvp(lambda t: H_pot(t, u), (th,), (1.0,))[1]                 # Q_theta = d_theta H_theta
def to_c(v): return v[0] + 1j * v[1]
def to_r(c): return jnp.stack([c.real, c.imag])
def dirD(fun, u, *dirs):         # iterated directional derivatives of a real function of u
    g = lambda s: fun(u + sum(si * d for si, d in zip(s, dirs)))
    for i in range(len(dirs)):
        g = (lambda gg, i: (lambda s: jax.jvp(gg, (s,), (jnp.eye(len(dirs))[i],))[1]))(g, i)
    return g(jnp.zeros(len(dirs)))
dq  = jax.jit(jax.vmap(jax.vmap(lambda u, z: dirD(lambda q: Q(theta0, q), u, z))))
D2Q = jax.jit(jax.vmap(jax.vmap(lambda u, a, b: dirD(lambda q: Q(theta0, q), u, a, b))))
D3F = jax.jit(jax.vmap(jax.vmap(lambda u, a, b, c: dirD(lambda q: H_pot(theta0, q), u, a, b, c))))
integ = lambda arr: float(np.sum(np.array(arr) * simp[None, :]))
print("(3.7):  AD", float(jnp.dot(Yv, dC)), "  formula", integ(dq(Us, Z)))
dU  = lambda a: jax.jvp(lambda s: traj(theta0, y0, putH(hv0, s)), (jnp.zeros(nH),), (a,))[1][:, ::2]
om  = jax.jvp(lambda t: traj(t, y0, hv0), (theta0,), (1.0,))[1][:, ::2]
da, db = dU(a), dU(b)
print("(3.8a): AD", float(np.einsum('cbq,b,q,c->', H2, a, b, Yv)), "  formula", integ(D3F(Us, da, db, Z)))
print("(3.8b): AD", float(np.einsum('cq,q,c->', dLt, a, Yv)), "  formula", integ(D2Q(Us, da, Z)) + integ(D3F(Us, da, om, Z)))

# --- (1.4) against AD at one point
u = Us[1, 7]; aa1, bb1 = da[1, 7], Z[1, 7]
P1 = sym(theta0); P1p = jax.jvp(sym, (theta0,), (1.0,))[1]
eth = -2 * jax.jvp(s_of, (theta0,), (1.0,))[1]
w, wp = phys(P1 * u), phys(P1p * u); Pa, Pb, Qa, Qb = phys(P1 * aa1), phys(P1 * bb1), phys(P1p * aa1), phys(P1p * bb1)
base = heat_poly(aa, aa - 1, s_of(theta0))
def dz(pl): return [(c * i, i - 1, j) for c, i, j in pl if i > 0]
def dzb(pl): return [(c * j, i, j - 1) for c, i, j in pl if j > 0]
Gam = lambda pl: ev(pl, w) * jnp.conj(wp) - eth * (ev(dz(pl), w) if dz(pl) else 0)
V, U_ = ev(dz(base), w), ev(dzb(base), w)
line1 = jnp.sum(jnp.real(((V - V0) * Pa + U_ * jnp.conj(Pa)) * jnp.conj(Qb) + ((V - V0) * Pb + U_ * jnp.conj(Pb)) * jnp.conj(Qa))) * dx
fzz, fzb, fbb = dz(dz(base)), dz(dzb(base)), dzb(dzb(base))
line2 = jnp.sum(jnp.real(Gam(fzz) * Pa * Pb + Gam(fzb) * (Pa * jnp.conj(Pb) + jnp.conj(Pa) * Pb) + (Gam(fbb) * jnp.conj(Pa * Pb) if fbb else 0))) * dx
print("(1.4):  AD", float(D2Q(u[None, None], aa1[None, None], bb1[None, None])[0, 0]), "  formula", float(line1 + line2))

# --- (3.12) with the duality formulas (3.8) only
ZM = [Z_of(jnp.array(MM[:, i]))[0] for i in range(nH)]; ZY = Z_of(jnp.array(Ys))[0]
dq_ = [dU(jnp.eye(nH)[i]) for i in range(nH)]; dP = [dU(jnp.array((np.eye(nH) - PP)[:, i])) for i in range(nH)]; dk = dU(jnp.array(kap))
S1 = sum(integ(D3F(Us, dq_[i], dP[i], ZY)) for i in range(nH))
S2 = sum(integ(D3F(Us, dq_[i], dk, ZM[i])) for i in range(nH))
S3 = sum(integ(D2Q(Us, dq_[i], ZM[i])) + integ(D3F(Us, dq_[i], om, ZM[i])) for i in range(nH))
print("(3.12) with (3.8) as time integrals =", -(S1 + S2 + S3), "  terms:", -S1, -S2, -S3)
