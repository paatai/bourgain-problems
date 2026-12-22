"""Douglas-Rachford for  phi(c) = min ||A||_1  s.t.  hat A(e_k)=c_k, hat A=0 on S\{e_k}
on the group Z_m^N (homogeneous degree-one part: Z_m^{N-1}).
S = {beta != 0 : for every order the maximal letter of supp(beta) has positive coefficient}.
orders: list of permutations (each a list of letters, from the maximal letter to the minimal one).
Numerical experiment only (no proof)."""
import numpy as np, scipy.fft as sf, itertools, sys, time, os
WORK=int(os.environ.get("WORK","8"))

def betas(N, m):
    r = np.arange(m)
    r = np.where(r <= m//2 if m % 2 else r < m//2, r, r-m)
    grids = np.meshgrid(*([r]*(N-1)), indexing='ij')
    last = 1 - sum(grids) if N > 1 else np.array(1)
    if m == 3:
        last = (last + 1) % 3 - 1
    return [g for g in grids] + [last]

def masks(N, m, orders):
    B = betas(N, m)
    shape = B[0].shape
    S = np.ones(shape, bool)
    for o in orders:
        sign = np.zeros(shape, int)
        done = np.zeros(shape, bool)
        for k in o:
            new = (~done) & (B[k] != 0)
            sign[new] = np.sign(B[k][new])
            done |= new
        S &= (sign > 0)
    E = []
    for k in range(N):
        idx = [0]*(N-1)
        if k < N-1:
            idx[k] = 1
        E.append(tuple(idx))
    return S, E

def solve(N, m, orders, c, iters=2000, gamma=None, z=None, tol=1e-6, SE=None, verbose=False):
    S, E = SE if SE is not None else masks(N, m, orders)
    shape = S.shape
    size = S.size
    c = np.asarray(c, dtype=complex)
    if gamma is None:
        gamma = 0.5
    def proj(X):
        F = sf.fftn(X, workers=WORK) / size
        F[S] = 0
        for k, e in enumerate(E):
            F[e] = c[k]
        return sf.ifftn(F * size, workers=WORK)
    if z is None:
        z = proj(np.zeros(shape, complex))
    best = np.inf
    lower = 0
    for it in range(iters):
        a = np.abs(z)
        x = z * np.maximum(0, 1 - gamma/np.maximum(a, 1e-300))
        y = proj(2*x - z)
        z = z + y - x
        if it % 50 == 49:
            up = np.mean(np.abs(y))        # feasible => upper bound for phi
            # dual certificate: B=(z-x)/gamma approx; project its spectrum to S and normalise
            D = (z - x) / gamma
            F = sf.fftn(D, workers=WORK) / size
            F[~S] = 0
            D2 = sf.ifftn(F*size, workers=WORK)
            nn = np.abs(D2).max()
            b = np.array([F[e] for e in E])
            lo = np.real(np.vdot(c, b)) / nn
            best = min(best, up); lower = max(lower, lo)
            if verbose:
                print(it+1, up, lo)
            if best - lower < tol * best:
                break
    return best, lower, z, y, b/nn

def constant(N, m, orders, rounds=6, iters=1500, tol=1e-4, verbose=False, c=None):
    SE = masks(N, m, orders)
    if c is None:
        c = np.ones(N)/np.sqrt(N)
    z = None
    hist = []
    for r in range(rounds):
        up, lo, z, y, b = solve(N, m, orders, c, iters=iters, z=z, tol=tol, SE=SE)
        hist.append((1/up**2, 1/lo**2 if lo > 0 else np.inf))
        if verbose:
            print('  round', r, 'C^2 in', hist[-1], 'c=', np.round(np.abs(c), 3), flush=True)
        # b is (approximately) the maximiser of Re<c,b> over the unit ball; steepest: gradient of phi is b
        # minimise phi on the sphere: move c opposite to tangential part of b
        g = np.abs(b) / max(np.linalg.norm(b), 1e-15)
        cc = np.abs(c)
        # phi(c)=max_b <c,b>. to minimise phi(c)/||c||: c <- c - t*(b - phi c)
        t = 1.0
        new = cc - t*(np.real(b) - up*cc)
        new = np.maximum(new, 0)
        c = new/np.linalg.norm(new)
    return hist, c

if __name__ == '__main__':
    for N in range(2, 7):
        nat = list(range(N)); rev = nat[::-1]
        for m in (3, 4, 6, 8):
            if m**(N-1) > 3e6: continue
            t = time.time()
            h, c = constant(N, m, [nat, rev], rounds=4)
            print('two orders N', N, 'm', m, 'C^2 lower/upper', h[0], h[-1], 'expected', (N/(N-1))**(N-1), 'time %.1f' % (time.time()-t), flush=True)
