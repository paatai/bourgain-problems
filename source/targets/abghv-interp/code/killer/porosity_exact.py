"""KILLER check (d),(f): exact porosity of finite truncations of Families A and B (rational arithmetic).

por(E) = inf over arcs I of (longest E-free subarc of I)/|I|   (ABGHV 0.3; Vymenets p.132).
Points of E are e^{it}; arc length is |dt|, so we work with t-values on a circle of length P.
All points lie in [-1,1]; the big gap (1, P-1) is the longest gap.  We use P = 6 (rational stand-in for
2pi): only the length of that one gap changes, it stays the longest gap, and it only enters ratios that
are >= (P-2)/P > 1/2, so the minimum (< 1/2) is unaffected.

Two independent algorithms:
 (1) brute force over all runs p_i..p_k of consecutive points: ratio = G/(span + min(G,gl) + min(G,gr)),
     G = longest internal gap, gl/gr = outside gaps (the optimal arc for a fixed set of contained points
     extends each end by min(G, outside gap); see KILLER.md);
 (2) threshold components: for each G, maximal runs with all gaps <= G; ratio G/(span + 2G).
"""
from fractions import Fraction as Fr
import sys

P = Fr(6)


def circle_gaps(pts):
    pts = sorted(set(pts))
    n = len(pts)
    gaps = [pts[i + 1] - pts[i] for i in range(n - 1)] + [pts[0] + P - pts[-1]]
    return pts, gaps  # gaps[i] = gap after pts[i]


def por_brute(pts):
    pts, gaps = circle_gaps(pts)
    n = len(pts)
    best, arg = Fr(1, 2), None  # singletons give >= 1/2
    for i in range(n):
        G = Fr(0)
        span = Fr(0)
        gl = gaps[i - 1]
        for L in range(1, n):  # run pts[i..i+L], L internal gaps
            G = max(G, gaps[(i + L - 1) % n])
            span += gaps[(i + L - 1) % n]
            gr = gaps[(i + L) % n]
            if L == n - 1:  # all points: left and right outside gap coincide
                ext = min(gl, 2 * G)
                r = max(G, ext / 2) / (span + ext)
            else:
                r = G / (span + min(G, gl) + min(G, gr))
            if r < best:
                best, arg = r, (pts[i], pts[(i + L) % n], G)
    return best, arg


def por_components(pts):
    pts, gaps = circle_gaps(pts)
    n = len(pts)
    order = sorted(range(n), key=lambda i: gaps[i])
    parent = list(range(n))
    span = [Fr(0)] * n
    size = [1] * n

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    best, arg = Fr(1, 2), None
    idx = 0
    while idx < n:
        G = gaps[order[idx]]
        touched, closed = [], False
        while idx < n and gaps[order[idx]] == G:
            i = order[idx]
            a, b = find(i), find((i + 1) % n)
            if a == b:
                closed = True
            else:
                parent[b] = a
                span[a] += span[b] + G
                size[a] += size[b]
                touched.append(a)
            idx += 1
        if closed:  # every gap <= G: the whole circle
            r = G / P
            if r < best:
                best, arg = r, ('circle', G)
            continue
        for a in set(find(x) for x in touched):
            if size[a] == n:  # all points; both ends extend into the same remaining gap
                g_out = P - span[a]
                r = G / (span[a] + min(2 * G, g_out))
            else:
                r = G / (span[a] + 2 * G)
            if r < best:
                best, arg = r, (span[a], G)
    return best, arg


def family_A(N, J):
    pts = {Fr(0)}
    for j in range(1, J + 1):
        for k in range(N + 1):
            t = Fr(1, 2 ** j) * (1 + Fr(k, N))
            pts.add(t)
            pts.add(-t)
    return sorted(pts)


def cantor_endpoints(delta, m):
    """endpoints of the 2^m generation-m intervals of the middle-delta Cantor set in [1,2]."""
    ints = [(Fr(1), Fr(2))]
    for _ in range(m):
        new = []
        for a, b in ints:
            L = b - a
            c1 = a + L * (1 - delta) / 2
            c2 = b - L * (1 - delta) / 2
            new += [(a, c1), (c2, b)]
        ints = new
    pts = set()
    for a, b in ints:
        pts.add(a)
        pts.add(b)
    return sorted(pts)


def family_B(delta, m, J):
    base = cantor_endpoints(delta, m)
    pts = {Fr(0)}
    for j in range(1, J + 1):
        for t in base:
            pts.add(t / 2 ** j)
            pts.add(-t / 2 ** j)
    return sorted(pts)


if __name__ == "__main__":
    print("Family A: E^(N) truncated to blocks 1..J; claim por = 1/(4N+2)")
    for N in [1, 2, 3, 4, 5, 8, 16, 32, 64]:
        for J in [6, 10]:
            pts = family_A(N, J)
            pc, ac = por_components(pts)
            line = f"  N={N:3d} J={J:2d} #pts={len(pts):5d}  por(components)={pc} ({float(pc):.6f})"
            if len(pts) <= 700:
                pb, ab = por_brute(pts)
                line += f"  por(brute)={pb}  agree={pb == pc}"
            line += f"  1/(4N+2)={Fr(1, 4 * N + 2)}  equal={pc == Fr(1, 4 * N + 2)}"
            print(line)
            sys.stdout.flush()
    print("\nFamily B: E_delta truncated (Cantor depth m, blocks 1..J); claim por = delta/6")
    for delta in [Fr(1, 2), Fr(2, 5), Fr(1, 5), Fr(1, 10), Fr(1, 20), Fr(1, 40)]:
        for m, J in [(3, 6), (5, 6), (7, 7)]:
            pts = family_B(delta, m, J)
            pc, ac = por_components(pts)
            line = f"  delta={str(delta):5s} m={m} J={J} #pts={len(pts):6d}  por(comp)={float(pc):.8f}  delta/6={float(delta/6):.8f}  equal={pc == delta/6}"
            if len(pts) <= 450:
                pb, ab = por_brute(pts)
                line += f"  brute agree={pb == pc}"
            print(line)
            sys.stdout.flush()
