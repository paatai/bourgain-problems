"""AUDITOR1 independent porosity checks (NUMERICAL evidence only).

Two models of an infinite set E (angles in (-pi, pi]):
  * POINTS  S subset E (finite truncation).  ratio_S(I) >= ratio_E(I) for every arc I, so por(S) >= por(E):
            point truncations certify UPPER bounds on por(E).
  * FILLED  Phi superset E: finite points plus closed solid intervals covering the unresolved fine structure
            (the region near 0 below the last block; the generation-M Cantor intervals).  ratio_Phi(I) <= ratio_E(I),
            so inf_I ratio_Phi(I) is a LOWER bound for inf_I ratio_E(I) over all arcs except those that contain no
            complete gap of Phi and lie mostly inside a solid piece (fine-scale arcs; handled by self-similarity in
            the analytic proofs, not here).  For those excluded arcs we report the threshold length lambda_min.

Exact algorithm for a finite union of closed solid pieces [l_j, r_j] (points: l_j = r_j) on the circle, written
independently of the constructor's code:  for every run of complete gaps g_j..g_{j+k-1} (k >= 1) the infimum of
max-free/|I| over arcs whose complete gaps are exactly those is
      G / ( r_{j+k} - l_j + min(G, |g_{j-1}|) + min(G, |g_{j+k}|) ),   G = max(g_j..g_{j+k-1}),
capped by |I| <= 2 pi.  Arcs containing no complete gap and at most one point piece have ratio >= 1/2.
The routine is cross-validated against brute-force random arcs on small random sets.
"""
import numpy as np

TWO_PI = 2 * np.pi


def pieces_from(points, intervals=()):
    """Merge points and closed intervals (angles, any representative) into sorted disjoint pieces on [0, 2pi)."""
    segs = [(float(np.mod(p, TWO_PI)),) * 2 for p in points]
    for (a, b) in intervals:
        a2, b2 = np.mod(a, TWO_PI), np.mod(b, TWO_PI)
        if a2 <= b2:
            segs.append((a2, b2))
        else:
            segs.append((a2, TWO_PI))
            segs.append((0.0, b2))
    segs.sort()
    out = []
    for a, b in segs:
        if out and a <= out[-1][1] + 1e-15:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    if len(out) > 1 and out[0][0] <= 1e-15 and out[-1][1] >= TWO_PI - 1e-15:
        first = out.pop(0)
        out[-1] = (out[-1][0], first[1] + TWO_PI)
    return np.array(out)


def porosity_pieces(P, max_art=None):
    """inf over arcs with >= 1 complete gap of max-free/|I| (see docstring). P: sorted pieces, P[j]=(l_j, r_j).
    max_art: if given, skip candidate arcs whose solid (artificial) content exceeds max_art * |I|; such arcs live
    inside the unresolved fine structure, where the filled model is uninformative."""
    m = len(P)
    l, r = P[:, 0], P[:, 1]
    gaps = np.empty(m)
    gaps[:-1] = l[1:] - r[:-1]
    gaps[-1] = l[0] + TWO_PI - r[-1]
    ll = np.concatenate([l, l + TWO_PI])
    rr = np.concatenate([r, r + TWO_PI])
    gg = np.concatenate([gaps, gaps])
    solid = np.concatenate([r - l, r - l])
    csolid = np.concatenate([[0.0], np.cumsum(solid)])
    best = np.inf
    arg = None
    for j in range(m):
        run = gg[j:j + m - 1]                 # gaps g_j .. g_{j+m-2}
        G = np.maximum.accumulate(run)        # G for k = 1..m-1
        span = rr[j + 1:j + m] - ll[j]        # r_{j+k} - l_j
        gl = gaps[j - 1]
        gr = gg[j + 1:j + m]                  # g_{j+k}
        tot = np.minimum(span + np.minimum(G, gl) + np.minimum(G, gr), TWO_PI)
        rat = G / tot
        if max_art is not None:
            art = csolid[j + 2:j + m + 1] - csolid[j]      # solid length of pieces j..j+k
            rat = np.where(art > max_art * tot, np.inf, rat)
        i = int(np.argmin(rat))
        if rat[i] < best:
            best, arg = float(rat[i]), (j, i + 1, float(tot[i]))
    return best, arg


def porosity_points(theta):
    best, arg = porosity_pieces(pieces_from(theta))
    return min(best, 0.5), arg


def brute_ratio(P, x, L):
    """max free / L for the closed arc [x, x+L] against pieces P (exact interval arithmetic in floats)."""
    segs = []
    for (a, b) in P:
        for s in (-TWO_PI, 0.0, TWO_PI):
            segs.append((a + s, b + s))
    segs.sort()
    cur = x
    best = 0.0
    for (a, b) in segs:
        if b < x:
            continue
        if a > x + L:
            break
        best = max(best, min(a, x + L) - cur)
        cur = max(cur, b)
    best = max(best, x + L - cur)
    return best / L


def selftest():
    rng = np.random.default_rng(7)
    worst = 0.0
    for trial in range(60):
        pts = rng.uniform(0, TWO_PI, rng.integers(3, 12))
        ints = [(a, a + rng.uniform(0, 0.3)) for a in rng.uniform(0, TWO_PI, rng.integers(0, 3))]
        P = pieces_from(pts, ints)
        val, _ = porosity_pieces(P)
        lam = 4 * max(P[:, 1] - P[:, 0])
        bf = np.inf
        for _ in range(20000):
            x = rng.uniform(0, TWO_PI)
            L = rng.uniform(max(lam, 1e-3), TWO_PI)
            bf = min(bf, brute_ratio(P, x, L))
        # brute force over arcs of length >= lam must not beat the exact inf (allowing arcs with no full gap: >= 3/8)
        worst = max(worst, min(val, 0.375) - bf)
    print(f"selftest: max(exact - bruteforce) over 60 random sets = {worst:.2e} (must be <= ~0)")


# ---------------------------------------------------------------- sets
def grid_pattern(N):
    return np.array([1 + k / N for k in range(N + 1)])


def cantor_pattern(delta, M):
    """points (endpoints) and solid generation-M intervals of the middle-delta Cantor set in [1, 2]."""
    ivs = [(1.0, 2.0)]
    for _ in range(M):
        new = []
        for (x, y) in ivs:
            l = (y - x) * (1 - delta) / 2
            new += [(x, x + l), (y - l, y)]
        ivs = new
    pts = sorted({v for iv in ivs for v in iv})
    return np.array(pts), ivs


def block_set(pattern_pts, pattern_ivs, r, J, filled):
    pts, ivs = [0.0], []
    for j in range(1, J + 1):
        s = r * 2.0 ** (-j)
        pts += list(s * pattern_pts) + list(-s * pattern_pts)
        if filled:
            ivs += [(s * a, s * b) for (a, b) in pattern_ivs] + [(-s * b, -s * a) for (a, b) in pattern_ivs]
    if filled:
        ivs.append((-r * 2.0 ** (-J), r * 2.0 ** (-J)))
    return pts, ivs


def report(name, pts, ivs, lo, hi, max_art=None):
    up, _ = porosity_points(pts)                       # points only: upper bound for por(E)
    P = pieces_from(pts, ivs)
    lowv, arg = porosity_pieces(P, max_art)            # filled: lower bound on coarse arcs
    lam = 4 * max(P[:, 1] - P[:, 0])
    low = min(lowv, 0.375)
    ok = (low >= lo - 1e-12) and (up <= hi + 1e-12)
    tag = f"arcs >= {lam:.1e}" if max_art is None else f"solid <= {max_art:.0%} of arc"
    print(f"   {name:34s} filled-LB={low:.6f} ({tag})  points-UB={up:.6f}   claimed [{lo:.6f}, {hi:.6f}]  {'OK' if ok else '**VIOLATION**'}")


if __name__ == "__main__":
    selftest()
    print("\nTheorem A: E^(N), claimed 1/(8N) <= por <= 1/(4N+2)")
    for N in [1, 2, 3, 4, 8, 16, 32]:
        J = 16
        pts, ivs = block_set(grid_pattern(N), [], 1.0, J, True)
        p0, _ = block_set(grid_pattern(N), [], 1.0, J, False)
        report(f"N={N}", p0, ivs, 1 / (8 * N), 1 / (4 * N + 2))
    print("\nTheorem B: E_delta, claimed delta(1-delta)/10 <= por <= delta/6")
    print("   (filled model: arcs whose solid content is > 25% of their length are skipped; the depth-M solid")
    print("    intervals cover a fraction (1-delta)^M of each block, so only large delta is informative)")
    for delta, M in [(0.5, 10), (0.4, 10), (0.3, 10), (0.25, 10), (0.1, 8), (0.05, 8)]:
        cp, civ = cantor_pattern(delta, M)
        J = 12
        pts, ivs = block_set(cp, civ, 1.0, J, True)
        report(f"delta={delta} (depth {M}, cover {(1-delta)**M:.3f})", pts, ivs, delta * (1 - delta) / 10, delta / 6, 0.25)
    print("\nLemma 8.1: internal porosity of C_delta (exact self-similar formula derived by the auditor:")
    print("   varpi(C_delta) = min(delta, delta/(1+2 delta)) = delta/(1+2 delta)) versus the claim (2/5) delta (1-delta)")
    for delta in [0.5, 0.4, 0.25, 0.1, 0.05, 0.01]:
        cp, civ = cantor_pattern(delta, 12 if delta >= 0.25 else 10)
        P = pieces_from(list(cp), [(a, b) for (a, b) in civ] + [(-3.0, 0.999), (2.001, 3.5)])
        v, _ = porosity_pieces(P, 0.25)
        print(f"   delta={delta:5.2f}: filled-model varpi (arcs inside [1,2], solid<=25%) = {min(v,0.375):.6f}; delta/(1+2delta) = {delta/(1+2*delta):.6f}; claim >= {0.4*delta*(1-delta):.6f}")
    print("\nRoots of unity E_n: claimed por = 1/n")
    for n in [3, 8, 13, 40]:
        th = TWO_PI * np.arange(n) / n
        report(f"n={n}", th, [], 1 / n, 1 / n)
    print("\nTheorem D: E_n u E_{pi/n}(P), claimed por = 1/n exactly (lower bound is the content)")
    for n in [8, 16, 24, 40, 64, 100]:
        N = n // 8
        r = np.pi / n
        p0, ivs = block_set(grid_pattern(N), [], r, 16, True)
        th = list(TWO_PI * np.arange(n) / n) + p0
        report(f"grid P_N, n={n}, N={N}", th, ivs, 1 / n, 1 / n)
    for n, M in [(40, 10), (50, 10), (60, 10), (80, 10), (120, 8), (200, 8)]:
        delta = 20 / n
        cp, civ = cantor_pattern(delta, M)
        r = np.pi / n
        pts, ivs = block_set(cp, civ, r, 10, True)
        th = list(TWO_PI * np.arange(n) / n) + pts
        report(f"Cantor C_delta, n={n}, delta={delta:.3f}", th, ivs, 1 / n, 1 / n, 0.25)
