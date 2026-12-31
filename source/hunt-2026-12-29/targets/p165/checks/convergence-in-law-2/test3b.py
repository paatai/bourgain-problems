"""
Test 3.  Size of the cost for the real equation (S_theta), p = 3 (or 5), fixed N, K, J, eps, growing theta.
Computes d_theta C, kappa and the three groups of terms in div_h kappa (formula (3.12) with (3.8)), split into (I), (II), (III).
u(0) ~ Gaussian g_L (nested coefficients: the same low modes for all theta); V0 = E V_theta under g_L.
The claim to be tested: |d_theta C|, |kappa| <~ L^{1/2} theta^{-2-1/8} + theta^{-2};  the traces <~ L theta^{-2-1/8} + L^{1/2} theta^{-2}.
"""
import sys, math, time
import numpy as np, scipy.fft as sf
p, L, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); thetas = [int(v) for v in sys.argv[4].split(",")]; ref = float(sys.argv[5])
Nobs, Kc, J, T, eps = 1.0, 3.0, 2, 0.5, 0.5
fact = math.factorial
def psi(t):
    t = np.clip(t, 1e-9, 1-1e-9); A = np.exp(-1/t); B = np.exp(-1/(1-t)); return A/(A+B)
def m(k):
    k = np.abs(k); return np.where(k <= .5, 1.0, np.where(k >= 1, 0.0, psi(2*(1-k))))
gx, gw = np.polynomial.legendre.leggauss(400); gx = .75+.25*gx; gw = .25*gw
def s_of(th): return (np.pi/2-np.arctan(th))/(2*np.pi)+np.sum(gw*(1-m(gx)**2)*th/(1+th**2*gx**2))/(2*np.pi)
def heat(a, b, s): return [((4*s)**k/fact(k)*fact(a)/fact(a-k)*fact(b)/fact(b-k), a-k, b-k) for k in range(min(a, b)+1)]
def ev(P, z):
    r = np.zeros_like(z)
    for c, i, j in P: r = r+c*z**i*np.conj(z)**j
    return r
dz  = lambda P: [(c*i, i-1, j) for c, i, j in P if i > 0]
dzb = lambda P: [(c*j, i, j-1) for c, i, j in P if j > 0]
aa = (p+1)//2
rng = np.random.default_rng(seed)
nbig = 2*max(thetas)*L+2
co = {}                                                   # nested Gaussian coefficients
for k in range(0, nbig+1):
    co[k] = (rng.normal()+1j*rng.normal()); co[-k] = (rng.normal()+1j*rng.normal()) if k else co[0]
xis = None
print(f"# p={p} L={L} seed={seed}: theta | |dC| |kap| lam_min | S1 S2 | I II III | div | kap.grad log rho | (theta^2 x) dC, I+II, div")
for th in thetas:
    t0 = time.time()
    nmax = th*L                                           # modes with |n|<=theta suffice for the nonlinear part and for all variation fields
    ns = np.arange(-nmax, nmax+1); kn = ns/L
    M = sf.next_fast_len((p+1)*nmax+2); norm = M/math.sqrt(2*np.pi*L); dx = 2*np.pi*L/M
    pos = ns % M
    def phys(c):
        a = np.zeros(c.shape[:-1]+(M,), complex); a[..., pos] = c; return sf.ifft(a, axis=-1, workers=2)*norm
    def four(g): return (sf.fft(g, axis=-1, workers=2)/norm)[..., pos]
    h_ = 1e-4*th
    P1 = m(kn/th); P1p = (m(kn/(th+h_))-m(kn/(th-h_)))/(2*h_); s = s_of(th); eth = -2*(s_of(th+h_)-s_of(th-h_))/(2*h_)
    bf = heat(aa, aa-1, s); bV, bU = dz(bf), dzb(bf); fzz, fzb, fbb = dz(bV), dz(bU), dzb(bU)
    u0 = np.array([co[k] for k in ns])/np.sqrt(1+kn**2)
    sig2 = np.sum(P1**2*2/(1+kn**2))/(2*np.pi*L)            # E|w(x)|^2 under g_L
    V0 = sum(c*fact(i)*sig2**i for c, i, j in bV if i == j)  # E V_theta(w) for a complex Gaussian w
    iP = np.abs(kn) <= Nobs; iC = (np.abs(kn) > Nobs) & (np.abs(kn) <= Kc)
    nP, nC = iP.sum(), iC.sum(); dH, dY = 2*(nC+(J+1)*nP), 2*J*nP
    if xis is None: xis = rng.normal(size=(J+1, nP))+1j*rng.normal(size=(J+1, nP))
    rho0 = V0*(1-P1**2)
    lin = np.exp(-1j*(kn**2+rho0)*0)                       # placeholder
    def NL(u): return -1j*P1*four(ev(bf, phys(P1*u)))
    def coef(u): w = phys(P1*u); return ev(bV, w).real, ev(bU, w)
    def NLlin(VU, Z): z = phys(P1*Z); return -1j*P1*four(VU[0]*z+VU[1]*np.conj(z))
    def qth(u):
        w = phys(P1*u); wp = phys(P1p*u)
        return P1*four(ev(bV, w)*wp+ev(bU, w)*np.conj(wp)-V0*wp-2*eth*ev(dzb(bV), w))+P1p*four(ev(bf, w)-V0*w)
    nst = 2*int(math.ceil(ref*th**2*T/J/2)); dt = T/J/nst       # steps per interval (even, for Simpson)
    Eh = np.exp(-1j*(kn**2+rho0)*dt/2); Ef = Eh**2
    # forward: u, the fields delta_q u, omega  (integrating factor RK4)
    B0 = np.zeros((dH, 2*nmax+1), complex); alph = np.zeros((dH, J+1, nP), complex); c = 0
    for k in np.where(iC)[0]:
        B0[c, k] = 1; B0[c+1, k] = 1j; c += 2
    for j in range(J+1):
        for l in range(nP): alph[c, j, l] = 1; alph[c+1, j, l] = 1j; c += 2
    D = B0.copy(); D[:, iP] = -eps*alph[:, 0]; om = np.zeros(2*nmax+1, complex); u = u0.copy()
    store = lambda a: a.astype(np.complex128)
    Us, Ds, Os = [], [], []; LLm = np.zeros((J, nP, dH), complex); dC = np.zeros((J, nP), complex)
    def step(u, W):                                        # W = stack of [D; om], om with source
        def G(u, W):
            r = NLlin(coef(u), W); r[-1] = r[-1]-1j*qth(u); return NL(u), r
        a1, b1 = G(u, W); u2 = Eh*(u+dt/2*a1); W2 = Eh*(W+dt/2*b1)
        a2, b2 = G(u2, W2); u3 = Eh*u+dt/2*a2; W3 = Eh*W+dt/2*b2
        a3, b3 = G(u3, W3); u4 = Ef*u+dt*Eh*a3; W4 = Ef*W+dt*Eh*b3
        a4, b4 = G(u4, W4)
        return Ef*u+dt/6*(Ef*a1+2*Eh*(a2+a3)+a4), Ef*W+dt/6*(Ef*b1+2*Eh*(b2+b3)+b4)
    W = np.vstack([D, om[None]])
    for j in range(J):
        Uj, Wj = [u], [W]
        for i in range(nst): u, W = step(u, W); Uj.append(u); Wj.append(W)
        Us.append(np.array(Uj)); Ds.append(np.array(Wj))
        LLm[j] = (W[:-1][:, iP]+eps*alph[:, j+1]).T; dC[j] = W[-1][iP]
        W = W.copy(); W[-1, iP] = 0; W[:-1][:, iP] = -eps*alph[:, j+1]
    A = LLm.reshape(J*nP, dH); A = np.stack([A.real, A.imag], 1).reshape(2*J*nP, dH); dCr = np.stack([dC.reshape(-1).real, dC.reshape(-1).imag], 1).reshape(-1)
    Gm = A@A.T; Gi = np.linalg.inv(Gm); Ys = Gi@dCr; kap = -A.T@Ys; MM = Gi@A; PP = A.T@MM; lam = np.linalg.eigvalsh(Gm)[0]
    # backward: Z_Y for the basis of Y; u at the half steps is not needed: use steps of length 2 dt with the midpoint value
    Zs = [None]*J; Zp = np.zeros((dY, 2*nmax+1), complex); d2 = -2*dt; Eh2 = np.exp(-1j*(kn**2+rho0)*d2/2); Ef2 = Eh2**2
    Yb = np.zeros((dY, J, nP), complex); c = 0
    for j in range(J):
        for l in range(nP): Yb[c, j, l] = 1; Yb[c+1, j, l] = 1j; c += 2
    for j in range(J-1, -1, -1):
        Z = Zp.copy(); Z[:, iP] = 1j*Yb[:, j]; lst = [Z]
        for i in range(nst, 0, -2):
            c1, cm, c0 = coef(Us[j][i]), coef(Us[j][i-1]), coef(Us[j][i-2])
            b1 = NLlin(c1, Z); b2 = NLlin(cm, Eh2*(Z+d2/2*b1)); b3 = NLlin(cm, Eh2*Z+d2/2*b2); b4 = NLlin(c0, Ef2*Z+d2*Eh2*b3)
            Z = Ef2*Z+d2/6*(Ef2*b1+2*Eh2*(b2+b3)+b4); lst.append(Z)
        Zs[j] = np.array(lst[::-1]); Zp = Z
    # time integrals over the nodes of Z
    S = np.zeros(6)                                         # S1, S2, I, II_, III, spare
    nn = nst//2; wS = np.full(nn+1, 2.*dt)
    wS[0] = wS[-1] = dt                                     # trapezoid on the fine nodes; the integrands are smooth on this scale
    if nn % 2 == 0: wS[:] = 2*dt/3*np.where(np.arange(nn+1) % 2 == 1, 4, 2); wS[0] = wS[-1] = 2*dt/3
    PQ = np.eye(dH)-PP
    for j in range(J):
        for i in range(nn+1):
            u = Us[j][2*i]; W = Ds[j][2*i]; Dq, om = W[:-1], W[-1]
            w, wp = phys(P1*u), phys(P1p*u)
            pa, pap = phys(P1*Dq), phys(P1p*Dq); po = phys(P1*om)
            zY = phys(P1*Zs[j][i]); zYp = phys(P1p*Zs[j][i]); pb, pbp = MM.T@zY, MM.T@zYp; zs = Ys@zY
            pt = PQ.T@pa; pk = kap@pa
            a_zz, a_zb, a_bb = ev(fzz, w), ev(fzb, w), (ev(fbb, w) if fbb else 0*w)
            T3 = lambda a, b, c: np.sum(np.real((a_zz*a*b+a_zb*(a*np.conj(b)+np.conj(a)*b)+a_bb*np.conj(a*b))*np.conj(c)))*dx
            sab = lambda a, b: (np.sum(a*b, 0), np.sum(a*np.conj(b)+np.conj(a)*b, 0))
            s1, s2 = sab(pa, pt); S[0] += wS[i]*np.sum(np.real((a_zz*s1+a_zb*s2+a_bb*np.conj(s1))*np.conj(zs)))*dx
            s1, s2 = sab(pa, pb)
            S[4] += wS[i]*np.sum(np.real((a_zz*s1+a_zb*s2+a_bb*np.conj(s1))*np.conj(po)))*dx
            S[1] += wS[i]*np.sum(np.real((a_zz*s1+a_zb*s2+a_bb*np.conj(s1))*np.conj(pk)))*dx
            V, U_ = ev(bV, w), ev(bU, w)
            S[2] += wS[i]*np.sum(np.real(((V-V0)*pa+U_*np.conj(pa))*np.conj(pbp)+((V-V0)*pb+U_*np.conj(pb))*np.conj(pap)))*dx
            Gam = lambda P: ev(P, w)*np.conj(wp)-eth*(ev(dz(P), w) if dz(P) else 0)
            S[3] += wS[i]*np.sum(np.real(Gam(fzz)*s1+Gam(fzb)*s2+(Gam(fbb)*np.conj(s1) if fbb else 0)))*dx
    div = -(S[0]+S[1]+S[2]+S[3]+S[4])
    # kappa . grad_h log rho~
    w0 = P1*u0; gr = -(1+kn**2)*u0-V0*(1-P1**2)*u0-P1*four(ev(bf, phys(w0)))
    gh = []
    for k in np.where(iC)[0]: gh += [gr[k].real, gr[k].imag]
    for j in range(J+1):
        v = (-eps*gr[iP] if j == 0 else 0)-xis[j]
        for l in range(nP): gh += [v[l].real, v[l].imag]
    kg = float(np.dot(kap, gh))
    print(f"{th:4d} | {np.linalg.norm(dCr):.3e} {np.linalg.norm(kap):.3e} {lam:.3f} | {S[0]:+.2e} {S[1]:+.2e} | {S[2]:+.2e} {S[3]:+.2e} {S[4]:+.2e} | {div:+.2e} | {kg:+.2e} | "
          f"{th**2*np.linalg.norm(dCr):.3f} {th**2*(S[2]+S[3]):+.3f} {th**2*div:+.3f}   ({time.time()-t0:.0f}s)", flush=True)
