import numpy as np, time, sys, itertools
from dr import *
def inradius(N, m, orders, rounds=20, iters=600, tol=2e-3, c=None, t0=0.5, verbose=False):
    """maximise 1/phi(c)^2 over the unit sphere (local search). returns best (certified lower value 1/up^2), c"""
    SE = masks(N, m, orders)
    c = np.ones(N)/np.sqrt(N) if c is None else np.asarray(c, float)
    z = None; best = (0, None, None); t = t0
    bc = c; bb = None
    for r in range(rounds):
        up, lo, z, y, b = solve(N, m, orders, c, iters=iters, z=z, tol=tol, SE=SE)
        val = 1/up**2
        if val > best[0]*(1+1e-6):
            best = (val, c.copy(), 1/lo**2 if lo > 0 else np.inf); bc = c; bb = np.real(b)*up/max(np.dot(np.real(b), c), 1e-12); bup = up
        else:
            t *= 0.5
        if t < 0.02: break
        new = np.maximum(bc - t*(bb - bup*bc), 0)
        c = new/np.linalg.norm(new)
        if verbose: print(r, val, best[0], np.round(bc, 3), flush=True)
    return best
if __name__ == '__main__':
    nat=[0,1,2,3]; p=[2,1,3,0]; q=[3,1,2,0]
    for m in (3,4,5,6,7,8,10,12,16,24):
        b=inradius(4,m,[nat,p,q])
        print(m, np.round(b[0],4), np.round(b[2],4), np.round(b[1],3), flush=True)
