# AUDIT check 8: Lemma 5 (turning of an arc with both ends on the boundary of a square is < 2 pi in absolute value), random plane wave.
# Every zero of f on the boundary of Q = [0,R]^2 is found (step 0.05, sign change, bisection); the nodal line is followed into Q until it leaves Q.
# The turning of the tangent is computed with exact gradients.  Also checked: the exact identity in the proof of Lemma 5,
#     turning(gamma) = 2 pi - turning(sigma) - theta_p - theta_q,
# with sigma = the counterclockwise boundary arc from q to p, theta_p, theta_q in (0,pi) computed from the tangents at the two ends.
# Usage: python3 a8_arcs_in_square.py samples seed
import sys, time
import numpy as np
from numba import njit
from a5_turning import fg

@njit
def side(j, s, R):                                # point at arc length s on side j, counterclockwise; direction and outer normal
    if j == 0: return s, 0.0, 1.0, 0.0, 0.0, -1.0
    if j == 1: return R, s, 0.0, 1.0, 1.0, 0.0
    if j == 2: return R - s, R, -1.0, 0.0, 0.0, 1.0
    return 0.0, R - s, 0.0, -1.0, -1.0, 0.0

@njit
def sample(M, R, seed, h):
    np.random.seed(seed); al = 2*np.pi*(np.arange(M) + np.random.random())/M; P = np.cos(al); Q = np.sin(al)
    a = np.random.normal(0, 1, M); b = np.random.normal(0, 1, M)
    out = []; n = int(R/0.05)
    for j in range(4):
        x, y, d1, d2, n1, n2 = side(j, 0.0, R); f0, _, _ = fg(a, b, P, Q, x, y)
        for i in range(1, n + 1):
            x, y, d1, d2, n1, n2 = side(j, i*R/n, R); f1, _, _ = fg(a, b, P, Q, x, y)
            if f0*f1 < 0:
                lo, hi, fl = (i - 1)*R/n, i*R/n, f0
                for _ in range(50):
                    mid = (lo + hi)/2; x, y, d1, d2, n1, n2 = side(j, mid, R); fm, fx, fy = fg(a, b, P, Q, x, y)
                    if fm*fl > 0: lo = mid
                    else: hi = mid
                p = j*R + mid; g = np.hypot(fx, fy); tx, ty = fy/g, -fx/g; sg = 1.0
                if tx*n1 + ty*n2 > 0: sg = -1.0          # run into Q
                tx *= sg; ty *= sg; thp = np.arctan2(d1*ty - d2*tx, d1*tx + d2*ty)          # exterior angle at p
                ang = 0.0; L = 0.0; x0, y0 = x, y
                while True:
                    xo, yo, txo, tyo = x, y, tx, ty; st = h
                    for pas in range(60):
                        # midpoint rule for the direction field, then Newton correction
                        f, fx, fy = fg(a, b, P, Q, xo + st/2*txo, yo + st/2*tyo); g = np.hypot(fx, fy); ux, uy = sg*fy/g, -sg*fx/g
                        x = xo + st*ux; y = yo + st*uy
                        for _ in range(2):
                            f, fx, fy = fg(a, b, P, Q, x, y); g2 = fx*fx + fy*fy; x -= f*fx/g2; y -= f*fy/g2
                        inside = x >= 0 and x <= R and y >= 0 and y <= R
                        if pas == 0 and inside: break
                        if pas == 0: lo, hi = 0.0, h          # bisection for the exit point
                        elif inside: lo = st
                        else: hi = st
                        st = (lo + hi)/2
                    f, fx, fy = fg(a, b, P, Q, x, y); g = np.hypot(fx, fy); tx, ty = sg*fy/g, -sg*fx/g
                    ang += np.arctan2(txo*ty - tyo*tx, txo*tx + tyo*ty); L += st
                    if pas > 0: break
                # exit side and boundary coordinate of q
                e = np.array([y, R - x, R - y, x]); k = int(np.argmin(e)); c = np.array([x, y, R - x, R - y]); q = k*R + c[k]
                _, _, d1, d2, n1, n2 = side(k, 0.0, R); thq = np.arctan2(tx*d2 - ty*d1, tx*d1 + ty*d2)
                corners = (j - k) if p > q else (j - k + 4)
                out.append((ang, L, 2*np.pi - corners*np.pi/2 - thp - thq, thp, thq))
            f0 = f1
    return out

if __name__ == "__main__":
    n = int(sys.argv[1]); seed = int(sys.argv[2])
    for R in (10.0, 25.0, 60.0):
        t0 = time.time(); allr = []; bad = []
        for i in range(n):
            sd = seed + 7919*i + int(R); r = np.array(sample(150, R, sd, 0.04)); e = np.abs(r[:, 0] - r[:, 2])
            # the identity is exact for a true arc; an error near a multiple of 2 pi means that the tracer jumped to another branch near a saddle
            if e.max() > 1e-6:
                w = np.where(e > 1e-6)[0]; r2 = np.array(sample(150, R, sd, 0.01)); e2 = np.abs(r2[:, 0] - r2[:, 2])
                bad.append((i, len(w), e.max(), np.abs(r[w, 0]).max()/(2*np.pi), e2.max(), np.abs(r2[:, 0]).max()/(2*np.pi))); r = r2
            allr.append(r)
        r = np.concatenate(allr); a = np.abs(r[:, 0])/(2*np.pi)
        print("R = %3d: %6d arcs (each from both ends), longest %.0f;  max |turning|/2pi = %.4f;  shares > 1/2: %.4f, > 3/4: %.4f, > 0.9: %.5f;  max error of the identity %.1e;  exterior angles in (%.3f, %.3f)  [%.0f s]"
              % (R, len(r), r[:, 1].max(), a.max(), (a > .5).mean(), (a > .75).mean(), (a > .9).mean(), np.abs(r[:, 0] - r[:, 2]).max(), r[:, 3:].min(), r[:, 3:].max(), time.time() - t0), flush=True)
        for b in bad: print("      field %d: tracer jumped with step 0.04 (%d arcs, identity error %.3f, |turning|/2pi %.3f); traced again with step 0.01: identity error %.1e, max |turning|/2pi %.4f" % b, flush=True)
