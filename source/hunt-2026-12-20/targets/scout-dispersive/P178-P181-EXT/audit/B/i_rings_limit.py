"""N = 3, axisymmetric maps on the solid cylinder {r < 1, 0 < z < H}, data exp(2 pi i z/H) on r = 1 and 1 on z = 0, H. g is Lipschitz, L_G(g) = 0, e_eps(g) <= 2 pi^3/H (the map exp(2 pi i z/H)).
For large eps the minimizer has a vortex ring, for small eps it has none. Theorem 2 (d) predicts int V -> 0, int|grad|u||^2 -> 0, int|Ju| -> 0; Theorem 1 predicts bounds that are uniform across the transition."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, time
import f_rings3d_core as core
T0 = time.time()
for H, M, el in ((1.0, 200, (0.2, 0.1, 0.05, 0.025)), (1.0, 360, (0.0125,)), (1.5, 200, (0.2, 0.1, 0.05, 0.025)), (2.0, 200, (0.2, 0.1, 0.05, 0.025)), (3.0, 200, (0.2, 0.1, 0.05, 0.025))):
    C = core.Cyl(1/M, H); phi = lambda z: 2*np.pi*z/H; b = C.bdry(phi)
    lu0 = sla.splu(C.A); w0 = lu0.solve(b.real)+1j*lu0.solve(b.imag)
    Zg = np.tile(C.z, C.M); lift = np.exp(1j*phi(Zg)); prev = None; first = True
    for eps in el:
        if time.time()-T0 > 1000: print('time'); break
        C.set(eps)
        if first: q0 = C.quant(w0, phi); n2 = 2*(q0['E']-q0['V']); first = False; print(f"H={H}, grid step 1/{M}: |g|^2={n2:.2f}, energy of exp(2 pi i z/H) = {2*np.pi**3/H:.2f}")
        st = [('lift', lift), ('harmonic', None), ('previous', prev)]; res = []
        a = 0.1*np.exp(0.7j); zt = w0-a; st[1] = ('harmonic', np.minimum(1, np.abs(zt)/0.3)*zt/np.abs(zt))
        for nm, u0 in st:
            if u0 is None: continue
            u, it = C.minimize(b, u0.astype(complex)); res.append((C.quant(u, phi), nm, it, u))
        q, nm, it, u = min(res, key=lambda t: t[0]['E']); ring = [t for t in res if t[0]['rho'] < 0.5]; prev = min(ring, key=lambda t: t[0]['E'])[3] if ring else None
        Er = min([t[0]['E'] for t in ring]) if ring else float('nan'); R = 1+n2
        print(f"  eps={eps:6.4f} E={q['E']:7.3f} (best with a ring {Er:7.3f}) min|u|={q['rho']:5.3f} | int V {q['V']:7.4f}  int|grad|u||^2 {q['M']:7.4f}  int|Ju| {q['J']:7.4f}  zeta^.25 {q['z0.25']:7.4f}  zeta^.5 {q['z0.5']:7.4f}  p3 {q['p3']:7.4f} | max quotient to 1+|g|^2: {max(q[x] for x in ('V','M','J','z0.5'))/R:5.3f} [{nm}]", flush=True)
print('time', round(time.time()-T0))
