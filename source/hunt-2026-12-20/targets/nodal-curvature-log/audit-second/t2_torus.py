#!/usr/bin/env python3
"""P257, second audit. Test 2: total curvature on the flat torus [0,2pi]^2, for complete eigenspaces.

K = int over Z of |kappa| ds is computed in two independent ways:
 (A) marching squares with the exact curvature formula at the midpoints (co-area in the form of a contour integral);
 (B) sum of the exterior angles of the contour polygons, vertices projected to Z by Newton steps (definition (1.14)/(1.15)).
Prediction for random waves (Kac-Rice, own computation): E K = E*Area/(2 sqrt2 pi) = 0.11254*E*Area = 4.443 E.
Upper bound for every torus eigenfunction (own computation): K = int_0^pi #{phi = d_alpha phi = 0} d alpha <= 2 pi^2 E,
number of zeros <= 2*pi*E (Bernstein-Kushnirenko, Newton polygon inside the disc of radius sqrt E).
"""
import numpy as np, sys
import contourpy

def reps(E):
    m = int(np.sqrt(E)) + 1
    r = [(a, b) for a in range(-m, m + 1) for b in range(-m, m + 1) if a * a + b * b == E]
    return [p for p in r if p > (0, 0)]

def evaluate(R, c, s, x, y):
    f = fx = fy = fxx = fxy = fyy = 0
    for (a, b), cc, ss in zip(R, c, s):
        t = a * x + b * y
        C, S = np.cos(t), np.sin(t)
        u = cc * C + ss * S
        up = -cc * S + ss * C
        f = f + u
        fx = fx + a * up
        fy = fy + b * up
        fxx = fxx - a * a * u
        fxy = fxy - a * b * u
        fyy = fyy - b * b * u
    return f, fx, fy, fxx, fxy, fyy

def curvature(R, c, s, M):
    g = np.linspace(0, 2 * np.pi, M + 1)
    X, Y = np.meshgrid(g, g, indexing="ij")
    f = 0
    for (a, b), cc, ss in zip(R, c, s):
        ex, ey = np.exp(1j * a * g), np.exp(1j * b * g)
        f = f + np.real((cc - 1j * ss) * np.outer(ex, ey))
    f = f + 1e-13
    h = g[1]
    KA = KB = L = 0
    for q in contourpy.contour_generator(g, g, f.T).lines(0.0):
        x, y = q[:, 0], q[:, 1]
        for _ in range(3):
            v = evaluate(R, c, s, x, y)
            n2 = v[1] ** 2 + v[2] ** 2
            st = v[0] / np.maximum(n2, 1e-300)
            ln = np.abs(st) * np.sqrt(n2)
            fac = np.minimum(1, h / np.maximum(ln, 1e-300))
            x, y = x - fac * st * v[1], y - fac * st * v[2]
        keep = np.ones(len(x), bool)
        last = 0
        for i in range(1, len(x)):
            if np.hypot(x[i] - x[last], y[i] - y[last]) < 0.3 * h and i < len(x) - 1:
                keep[i] = False
            else:
                last = i
        x, y = x[keep], y[keep]
        if len(x) < 3:
            continue
        dx, dy = np.diff(x), np.diff(y)
        l = np.hypot(dx, dy)
        L += l.sum()
        mx, my = (x[1:] + x[:-1]) / 2, (y[1:] + y[:-1]) / 2
        _, fx, fy, fxx, fxy, fyy = evaluate(R, c, s, mx, my)
        k = np.abs(fxx * fy ** 2 - 2 * fxy * fx * fy + fyy * fx ** 2) / np.maximum(fx ** 2 + fy ** 2, 1e-300) ** 1.5
        KA += (k * l).sum()
        th = np.arctan2(dy, dx)
        d = np.diff(th)
        closed = np.hypot(x[0] - x[-1], y[0] - y[-1]) < 1e-9
        if closed:
            d = np.append(d, th[0] - th[-1])
        d = (d + np.pi) % (2 * np.pi) - np.pi
        KB += np.abs(d).sum()
    return KA, KB, L

if __name__ == "__main__":
    rng = np.random.default_rng(5)
    print("  E   #reps/2  trial      K(A)       K(B)     K/E    K/(2 pi^2 E)   L/sqrt(E)   (random waves: mean K/E should be about 4.443)")
    for E, trials in [(5, 6), (25, 6), (65, 6), (325, 4), (1105, 3), (5525, 1)]:
        R = reps(E)
        M = int(max(600, 45 * np.sqrt(E)))
        ks = []
        for t in range(trials):
            c, s = rng.normal(size=len(R)), rng.normal(size=len(R))
            KA, KB, L = curvature(R, c, s, M)
            ks.append(KA / E)
            print(f"{E:5d} {len(R):5d} {t:6d} {KA:12.3f} {KB:10.3f} {KA/E:8.4f} {KA/(2*np.pi**2*E):10.4f} {L/np.sqrt(E):10.4f}")
        print(f"      mean K/E = {np.mean(ks):.4f}")
        sys.stdout.flush()
