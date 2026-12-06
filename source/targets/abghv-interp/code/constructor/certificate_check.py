"""NUMERICAL sanity checks for CONSTRUCTOR.md Theorems A, B, D (evidence only; the proofs are analytic).

(a) per-arc step error: exact int_l |k - avg_l k| versus the bounds used in the proofs
      (half-range)  (sigma/2) * osc_l k,
      (Prop. C)     sigma^2 / (rho^2 a b),  rho = 2 sin(1/2),
      (refined)     sigma*osc/4 + sigma^3 * max_l k'' / 4,
    for k = cot(t/2) on arcs l = (a, b) in (0, 1].
(b) finite-J certificate  ||s||_1 / (||h||_1 + ||s - k||_1)  for E^(N) and E_delta with the exact step error,
    compared with the analytic finite-J lower bounds of Theorems A and B.
(c) exact porosity of finite truncations (algorithm: for each run of covered consecutive points, the optimal arc
    extends min(G, adjacent gap) into the two neighbouring gaps; arcs covering <= 1 point have ratio >= 1/2).
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 20
RHO = 2 * np.sin(0.5)


def cot(x):
    return 1.0 / np.tan(x)


def step_err_exact(a, b):
    """int_a^b |cot(t/2) - avg| dt, exact: cot(t/2) decreasing, avg attained at t* = 2 arccot(avg)."""
    avg = 2 * (np.log(np.sin(b / 2)) - np.log(np.sin(a / 2))) / (b - a)
    ts = 2 * np.arctan(1 / avg)
    F = lambda t: 2 * np.log(np.sin(t / 2))          # antiderivative of cot(t/2)
    left = (F(ts) - F(a)) - avg * (ts - a)            # k > avg on (a, ts)
    right = avg * (b - ts) - (F(b) - F(ts))
    return left + right


def bounds(a, b):
    s = b - a
    osc = cot(a / 2) - cot(b / 2)
    half = 0.5 * s * osc
    propc = s * s / (RHO ** 2 * a * b)
    kpp = 0.5 * np.cos(a / 2) / np.sin(a / 2) ** 3     # max of k'' on [a, b] (k'' decreasing on (0, pi))
    refined = s * osc / 4 + s ** 3 * kpp / 4
    return half, propc, refined


print("(a) per-arc bounds, worst ratio exact/bound over random arcs in (0,1]")
rng = np.random.default_rng(1)
worst = np.zeros(3)
for _ in range(20000):
    a = 10 ** rng.uniform(-6, 0)
    b = min(1.0, a * (1 + 10 ** rng.uniform(-4, 0.3)))
    if b <= a:
        continue
    e = step_err_exact(a, b)
    bd = bounds(a, b)
    worst = np.maximum(worst, [e / x for x in bd])
print(f"   max exact/half-range = {worst[0]:.6f}, max exact/PropC = {worst[1]:.6f}, max exact/refined = {worst[2]:.6f}")


def grid_points(N, J):
    pts = sorted({2.0 ** (-j) * (1 + k / N) for j in range(1, J + 1) for k in range(N + 1)})
    return np.array(pts)


def cantor_points(delta, M):
    ivs = [(1.0, 2.0)]
    pts = {1.0, 2.0}
    for _ in range(M):
        new = []
        for (x, y) in ivs:
            l = (y - x) * (1 - delta) / 2
            new += [(x, x + l), (y - l, y)]
            pts |= {x + l, y - l}
        ivs = new
    return np.array(sorted(pts))


def certificate(pos_points, J):
    """pos_points: E cap (0,1] for blocks 1..J (contains 2^-J and 1). gamma = 2^-J, beta = pi."""
    g = 2.0 ** (-J)
    p = pos_points[pos_points >= g - 1e-300]
    a, b = p[:-1], p[1:]
    err = 2 * sum(step_err_exact(x, y) for x, y in zip(a, b))       # both sides
    err += 4 * np.log(1 / np.sin(0.5))                               # outer arc 1<|t|<pi, s = 0
    mass = 4 * (np.log(np.sin(0.5)) - np.log(np.sin(g / 2)))
    hnorm = 2 * (np.pi - g)
    return mass / (hnorm + err), mass, err


print("\n(b) Family A, finite-J certificate versus the analytic finite-J bound (4J log2 - 0.17)/(2pi + 2.95 + (J+1/15)/N)")
for N in [1, 2, 4, 16]:
    for J in [10, 40, 160]:
        lb, mass, err = certificate(grid_points(N, J), J)
        an = (4 * J * np.log(2) - 0.17) / (2 * np.pi + 2.95 + (J + 1 / 15) / N)
        print(f"   N={N:3d} J={J:4d}: certificate LB = {lb:9.4f}  analytic bound = {an:9.4f}  (limit 4N log2 = {4*N*np.log(2):.3f}, 8N log2 = {8*N*np.log(2):.3f})")


def cantor_block_points(delta, J, M):
    c = cantor_points(delta, M)
    pts = set()
    for j in range(1, J + 1):
        pts |= set((c * 2.0 ** (-j)).tolist())
    return np.array(sorted(pts))


print("\n(b') Family B: per-block exact error (depth M, block j scaled) versus the analytic bound 2 delta^2 S / rho_j^2 (both sides)")
for delta in [0.5, 0.25, 0.1]:
    M = 14 if delta >= 0.25 else 11
    c = cantor_points(delta, M)
    S = 2 / (1 + 2 * delta - delta ** 2)
    for j in [1, 3, 8]:
        p = c * 2.0 ** (-j)
        # only true Cantor gaps (exclude the artificial generation-M intervals)
        e = 0.0
        ivl = [(1.0, 2.0)]
        for m in range(M):
            new = []
            for (x, y) in ivl:
                l = (y - x) * (1 - delta) / 2
                e += 2 * step_err_exact((x + l) * 2.0 ** (-j), (y - l) * 2.0 ** (-j))
                new += [(x, x + l), (y - l, y)]
            ivl = new
        rhoj = np.sin(2.0 ** (-j)) / 2.0 ** (-j)
        print(f"   delta={delta:5.3f} j={j}: exact block error (both sides, m<{M}) = {e:.6f}  bound 2 d^2 S/rho_j^2 = {2*delta**2*S/rhoj**2:.6f}   ratio = {e/(2*delta**2*S/rhoj**2):.3f}")


def porosity_exact(theta):
    th = np.sort(np.mod(np.asarray(theta, dtype=float), 2 * np.pi))
    n = len(th)
    gaps = np.diff(np.concatenate([th, [th[0] + 2 * np.pi]]))
    best = 0.5
    ext = np.concatenate([gaps, gaps])
    pos = np.concatenate([th, th + 2 * np.pi])
    for i in range(n):
        inner = ext[i:i + n - 1]
        G = np.maximum.accumulate(inner)
        L = pos[i + 1:i + n] - pos[i]
        gl = gaps[i - 1]
        gr = ext[i + 1:i + n]
        tot = np.minimum(L + np.minimum(G, gl) + np.minimum(G, gr), 2 * np.pi)
        best = min(best, float(np.min(G / tot)))
    return best


print("\n(c) porosity of truncations versus the proved bounds")
for N in [1, 2, 3, 4, 8, 16]:
    J = 9
    p = grid_points(N, J)
    th = np.concatenate([[0.0], p, -p])
    por = porosity_exact(th)
    print(f"   E^({N}) (blocks 1..{J}): por = {por:.6f};  1/(8N) = {1/(8*N):.6f} <= por <= 1/(4N+2) = {1/(4*N+2):.6f}")
for delta in [0.5, 0.4, 0.25, 0.1, 0.05]:
    J, M = 9, 6
    p = cantor_block_points(delta, J, M)
    th = np.concatenate([[0.0], p, -p])
    por = porosity_exact(th)
    print(f"   E_delta delta={delta}: por = {por:.6f};  delta(1-delta)/10 = {delta*(1-delta)/10:.6f} <= por <= delta/6 = {delta/6:.6f}")

print("\n(d) Theorem D sets E_n u G (G = grid E^(N) scaled by r = pi/n, N = floor(n/8)): porosity should be exactly 1/n")
for n in [16, 24, 40, 64]:
    N = n // 8
    r = np.pi / n
    p = r * grid_points(N, 10)
    th = np.concatenate([2 * np.pi * np.arange(n) / n, p, -p])
    por = porosity_exact(th)
    print(f"   n={n}, N={N}: por = {por:.8f},  1/n = {1/n:.8f}")
