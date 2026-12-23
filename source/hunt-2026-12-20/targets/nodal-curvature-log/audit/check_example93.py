"""Example 9.3 of CONSTRUCTOR.md on the flat torus (R/2piZ)^2, own code.  AI-generated (Grok Build).
phi = sin(ax) sin((a-1)y) + eps sin((a-1)x) sin(ay), E = a^2 + (a-1)^2.  K = total curvature of {phi=0} by marching squares:
the crossings with the grid edges are found by linear interpolation, the direction of the exact gradient is taken there, and the
absolute angle differences inside each cell are added.  Prediction: K >= 4 pi (a-1)(a-2) - o(1) as eps -> 0, K/E -> 2 pi for a -> infinity."""
import numpy as np, sys
def K(a, eps, n):
    b = a - 1; t = (np.arange(n + 1) + .137)*2*np.pi/n; s1, s2 = np.sin(a*t), np.sin(b*t); c1, c2 = a*np.cos(a*t), b*np.cos(b*t)
    f = lambda x, y: np.sin(a*x)*np.sin(b*y) + eps*np.sin(b*x)*np.sin(a*y)
    def ang(x, y): return np.arctan2(b*np.sin(a*x)*np.cos(b*y) + eps*a*np.sin(b*x)*np.cos(a*y), a*np.cos(a*x)*np.sin(b*y) + eps*b*np.cos(b*x)*np.sin(a*y))
    tot = 0.0; amb = 0; step = max(1, 2000000//n)
    for i0 in range(0, n, step):
        i1 = min(n, i0 + step); F = np.outer(s1[i0:i1+1], s2) + eps*np.outer(s2[i0:i1+1], s1); P = F > 0
        e = [P[:-1, :-1] != P[1:, :-1], P[1:, :-1] != P[1:, 1:], P[:-1, 1:] != P[1:, 1:], P[:-1, :-1] != P[:-1, 1:]]   # bottom, right, top, left
        cnt = sum(x.astype(np.int8) for x in e); amb += int((cnt == 4).sum()); I, J = np.nonzero(cnt == 2); A = np.full((4, len(I)), np.nan)
        for k, (di0, dj0, di1, dj1) in enumerate(((0, 0, 1, 0), (1, 0, 1, 1), (0, 1, 1, 1), (0, 0, 0, 1))):
            m = e[k][I, J]; ii, jj = I[m], J[m]; u, v = F[ii + di0, jj + dj0], F[ii + di1, jj + dj1]; q = u/(u - v)
            x = t[i0 + ii + di0] + q*(di1 - di0)*(t[1] - t[0]); y = t[jj + dj0] + q*(dj1 - dj0)*(t[1] - t[0]); A[k, m] = ang(x, y)
        S = np.sort(A, axis=0); d = np.abs(S[0] - S[1]); tot += np.minimum(d, 2*np.pi - d).sum()
    return tot, amb
print("   a    E     eps     n        K       K/E   4 pi (a-1)(a-2)/E   ambiguous cells")
for a, eps, n in ((5, .05, 4000), (5, .01, 8000), (10, .05, 6000), (10, .01, 12000), (20, .05, 10000), (40, .05, 16000)):
    k, amb = K(a, eps, n); E = a*a + (a-1)**2; print("%4d %5d  %5.2f  %6d  %9.2f  %6.3f   %6.3f   %d" % (a, E, eps, n, k, k/E, 4*np.pi*(a-1)*(a-2)/E, amb), flush=True)
