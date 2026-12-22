# q=2, nu=1: the resonant system on the chain with J links in closed form; ratio of sum_j j|z_j(t_*)|^2 to (J/160) eta^2
import numpy as np, time, sys

def rhs(J, z, a, b, g):
    I = np.concatenate([abs(z)**2, abs(a)**2, abs(b)**2, abs(g)**2])
    s, s4 = I.sum(), (I**2).sum()
    tr = lambda x: x * (6*s*s - 3*s4 - 6*s*abs(x)**2 + 4*abs(x)**4)
    L = z[1:] * g**2            # left side of the r-th link
    R = z[:-1] * a * b          # right side
    Rz = tr(z)
    Rz[1:] += 6 * R * np.conj(g)**2
    Rz[:-1] += 6 * L * np.conj(a*b)
    Ra = tr(a) + 6 * L * np.conj(z[:-1]*b)
    Rb = tr(b) + 6 * L * np.conj(z[:-1]*a)
    Rg = tr(g) + 12 * R * np.conj(z[1:]*g)
    return Rz, Ra, Rb, Rg

def brute_check():
    # comparison with the average over random phases, evaluated on a grid of generic integer phases
    import itertools
    rng = np.random.default_rng(3); J = 1
    v = rng.normal(size=5) + 1j*rng.normal(size=5)          # M0, M1, a, b, g
    h = np.array([0, 1009, 0, 0, 0]); h[0], h[2], h[3], h[4] = 100003, 7919, 1000003, 31; h[1] = h[0]+h[2]+h[3]-2*h[4]
    out = np.zeros(5, complex)
    for n in range(5):
        for x in itertools.product(range(5), repeat=5):
            if h[x[0]]+h[x[1]]+h[x[2]] == h[x[3]]+h[x[4]]+h[n]:
                out[n] += v[x[0]]*v[x[1]]*v[x[2]]*np.conj(v[x[3]]*v[x[4]])
    Rz, Ra, Rb, Rg = rhs(1, v[:2].copy(), v[2:3], v[3:4], v[4:5])
    print('closed formula against direct sum, J=1: error', abs(out - np.concatenate([Rz, Ra, Rb, Rg])).max())

def run(J, eta, dt):
    z = np.zeros(J+1, complex); z[0] = eta
    a = np.ones(J, complex); b = a.copy(); g = a.copy()
    y = np.concatenate([z, a, b, g])
    cut = (J+1, 2*J+1, 3*J+1)
    R = np.concatenate(rhs(J, *np.split(y, cut)))
    c = np.where(np.arange(4*J+1) <= J, (R[0]/eta).real, R[J+1].real)
    f = lambda x: -1j*(np.concatenate(rhs(J, *np.split(x, cut))) - c*x)/6
    n = int(np.ceil(J/40/dt)); dt = J/40/n
    for _ in range(n):
        k1 = f(y); k2 = f(y+dt/2*k1); k3 = f(y+dt/2*k2); k4 = f(y+dt*k3); y = y+dt/6*(k1+2*k2+2*k3+k4)
    z = y[:J+1]; I = abs(z)**2
    T = np.cumsum(I[::-1])[::-1]
    law = max(abs(I.sum()/eta**2-1), abs(abs(y[J+1:2*J+1])**2-1+T[1:]).max(), abs(abs(y[3*J+1:])**2-1-2*T[1:]).max())
    return (np.arange(J+1)*I).sum()/(J/160*eta**2), law

brute_check()
for J in (50, 100, 200, 400):
    t0 = time.time(); r, law = run(J, 1/(2*J), 0.002)
    print(f'J={J} eta=1/(2J): ratio {r:.3f}  (error in the conservation laws {law:.0e}, {time.time()-t0:.0f}s)', flush=True)
for fac in (1, 2, 4, 8, 16):
    r, law = run(100, fac/100, 0.0005)
    print(f'J=100 eta={fac}/J: ratio {r:.3f}  (error in the conservation laws {law:.0e})', flush=True)
print('64/(3 pi) =', 64/(3*np.pi))
