"""
Test 4.  Second derivation (coarea formula):  sum_q D_q D_kappa Psi_{Mq} + D_q d_theta Psi_{Mq} = 1/2 (d_theta + D_kappa) log det G,
and sum_q D_q D_{(1-P)q} Psi_{Y*} = sum over an orthonormal basis e of ker L of D_e D_e Psi_{Y*}.   Same set-up as test 1.
Also: graph-coordinate divergence = divergence at fixed y (strict triangularity), i.e. tr[(1-N)^{-1} L d_y kappa] = 0.
"""
import sys
src = open('test1_identities.py').read().split("# --- the duality formulas with Z_Y")[0]
exec(src)
lg = lambda th, a: jnp.linalg.slogdet(LL(th, putH(hv0, a)) @ LL(th, putH(hv0, a)).T)[1]
val = jax.jvp(lambda t: lg(theta0 + t, t * jnp.array(kap)), (0.0,), (1.0,))[1]
print("1/2 (d_theta + D_kappa) log det G =", float(val) / 2, "   I2+I3 =", I2 + I3)
U, S, Vt = np.linalg.svd(A); ker = Vt[nY:].T
print("sum over ker L  D_e D_e Psi_{Y*}  =", np.einsum('cbq,be,qe,c->', H2, ker, ker, Ys), "   I1 =", I1)
# graph coordinates: y_j^*(y0,h) solves y_j = C_j; compare the two divergences on the constraint set
def close(y_0, hv, th=theta0):
    y = y0.at[0].set(y_0)
    for j in range(1, J + 1): y = y.at[j].set(Cmap(th, y, hv)[j - 1])
    return y
def kappa_y(th, y, hv):
    f = lambda t, a: Creal(t, y, putH(hv, a)); z = jnp.zeros(nH)
    A = jax.jacfwd(f, 1)(th, z); d = jax.jvp(lambda t: f(t, z), (th,), (1.0,))[1]
    return -A.T @ jnp.linalg.solve(A @ A.T, d)
ys = close(y0[0], hv0)
d_fixed = float(jnp.trace(jax.jit(jax.jacfwd(lambda a: kappa_y(theta0, ys, putH(hv0, a))))(jnp.zeros(nH))))
d_graph = float(jnp.trace(jax.jit(jax.jacfwd(lambda a: kappa_y(theta0, close(y0[0], putH(hv0, a)), putH(hv0, a))))(jnp.zeros(nH))))
print("on the constraint set: div_h kappa at fixed y =", d_fixed, "   divergence in graph coordinates (y0,h) =", d_graph)
