"""Total curvature of the zero set of Re f in the unit disc for analytic f of doubling index about N (numerical exploration)."""
import numpy as np, sys, math
def trace(f, f1, f2, nb=20000, step=0.06, maxit=200000):
    th = np.linspace(0, 2*np.pi, nb, endpoint=False)
    zb = np.exp(1j*th)
    u = np.real(f(zb))
    s = np.where(np.sign(u) != np.sign(np.roll(u, -1)))[0]
    a, b = th[s], th[s]+2*np.pi/nb
    fa = np.real(f(np.exp(1j*a)))
    for _ in range(40):
        m = (a+b)/2; fm = np.real(f(np.exp(1j*m)))
        left = np.sign(fm) == np.sign(fa)
        a = np.where(left, m, a); b = np.where(left, b, m)
    z = np.exp(1j*(a+b)/2)
    n = len(z)
    # inward direction
    t = 1j*np.conj(f1(z))/np.abs(f1(z))
    sg = np.where(np.real(t*np.conj(z)) < 0, 1.0, -1.0)
    K = np.zeros(n); L = np.zeros(n); alive = np.ones(n, bool)
    argp = np.angle(f1(z)); it = 0
    def tang(z, sg):
        d = f1(z); return sg*1j*np.conj(d)/np.abs(d)
    z0 = z.copy()
    while alive.any() and it < maxit:
        i = np.where(alive)[0]; zi = z[i]; si = sg[i]
        A = np.abs(f2(zi)/f1(zi))
        h = np.minimum(step/(A+1e-300), 0.01)
        k1 = tang(zi, si); k2 = tang(zi+h*k1/2, si); k3 = tang(zi+h*k2/2, si); k4 = tang(zi+h*k3, si)
        zn = zi+h*(k1+2*k2+2*k3+k4)/6
        # Newton correction to Re f = 0
        d = f1(zn); zn = zn - np.real(f(zn))*np.conj(d)/np.abs(d)**2
        an = np.angle(f1(zn)); da = np.angle(np.exp(1j*(an-argp[i])))
        K[i] += np.abs(da); L[i] += h; argp[i] = an; z[i] = zn
        alive[i] = np.abs(zn) < 1
        it += 1
    return n, K.sum()/2, L.sum()/2, it, alive.sum()
def poly(c):  # c[k] coefficient of z^k, evaluated by Horner
    c = np.asarray(c, complex); c1 = c[1:]*np.arange(1, len(c)); c2 = c1[1:]*np.arange(1, len(c1))
    def ev(cc):
        cc = cc[::-1]
        def g(z):
            r = np.zeros_like(z, complex)
            for a in cc: r = r*z+a
            return r
        return g
    return ev(c), ev(c1), ev(c2)
if __name__ == "__main__":
    rng = np.random.default_rng(1)
    for N in [10, 20, 40, 80, 160]:
        out = []
        for rep in range(6 if N < 100 else 3):
            M = int(N*2.2+30)
            lg = np.array([0.5*(k*math.log(N)-math.lgamma(k+1)) for k in range(M)])
            c = np.exp(lg-lg.max())*(rng.normal(size=M)+1j*rng.normal(size=M))
            n, K, L, it, al = trace(*poly(c), nb=40*N+4000)
            out.append((n/2, K, L, al))
        o = np.array(out, float)
        print("GAF  N=%4d curves %.1f  K/N %.3f  K/(N log N) %.3f  L/N^.. %.3f alive %d" % (N, o[:,0].mean(), o[:,1].mean()/N, o[:,1].mean()/N/math.log(N), o[:,2].mean()/N, o[:,3].sum()), flush=True)
    for N in [10, 20, 40, 80, 160]:
        out = []
        for rep in range(6 if N < 100 else 3):
            c = (rng.normal(size=N+1)+1j*rng.normal(size=N+1))
            n, K, L, it, al = trace(*poly(c), nb=40*N+4000)
            out.append((n/2, K, L, al))
        o = np.array(out, float)
        print("Kac  N=%4d curves %.1f  K/N %.3f  K/(N log N) %.3f  L %.3f alive %d" % (N, o[:,0].mean(), o[:,1].mean()/N, o[:,1].mean()/N/math.log(N), o[:,2].mean()/N, o[:,3].sum()), flush=True)
