# Referee's check of the combinatorial part of Lemma 3 (integers only, no floating point).
#  A  number of parameters per eigenfunction: 1 + 2 d L^(d-1), and the recursion (3.4) reaches every point of Q_L^+ exactly once,
#     using only points that are already known.
#  B  the cone of sites on which psi(z + l u_1), 1 <= l <= r_0, depends lies in the free cube Q (also for l = r_0), it is the set stated in
#     the proof, and all starting values that are used lie in Q_L^+ with x_1 <= z_1. All positions of Q in the box are tried.
#  C  pigeonhole: q = m (1 + 2 d L^(d-1)) < S^d, and the degrees 0, ..., 2 r_0 - 2 are all hit once, 2 r_0 - 2 >= m - 1.
import itertools

def nbrs(x):
    for i in range(len(x)):
        for s in (1, -1):
            yield x[:i] + (x[i] + s,) + x[i + 1:]

def in_box(x, L):
    return all(1 <= c <= L for c in x)

def in_plus(x, L):
    return in_box(x, L) or any(in_box(y, L) for y in nbrs(x))

def check_A(d, L):
    box = list(itertools.product(range(1, L + 1), repeat=d))
    plus = set(box) | {y for x in box for y in nbrs(x)}
    first = {x for x in plus if x[0] == 0}
    second = {x for x in box if x[0] == 1}
    lateral = {x for x in plus if 1 <= x[0] <= L and not all(1 <= c <= L for c in x[1:])}
    assert not (first & second or first & lateral or second & lateral)
    count = 1 + len(first) + len(second) + len(lateral)
    known = first | second | lateral
    for x in sorted(box):                       # increasing x_1: the order used in the proof
        new = (x[0] + 1,) + x[1:]
        needed = [x] + [y for y in nbrs(x) if y != new]
        assert all(y in known for y in needed), (d, L, x)
        assert new not in known, (d, L, x)
        known.add(new)
    assert known == plus
    assert count == 1 + 2 * d * L ** (d - 1), (d, L, count)
    return count

def dependence(d, l):
    """v-sites and starting values for psi(z + l u_1); coordinates relative to z."""
    vs, start = set(), set()
    layer = {(0,) * (d - 1)}                    # points w needed in layer l
    need = {l: set(layer)}
    for i in range(l, 0, -1):                   # psi(i,w) needs v(i-1,w), psi(i-1,w), psi(i-2,w), psi(i-1,w+-u)
        for w in need.get(i, set()):
            vs.add((i - 1,) + w)
            need.setdefault(i - 1, set()).add(w)
            need.setdefault(i - 1, set()).update(nbrs(w))
            need.setdefault(i - 2, set()).add(w)
    for i in (0, -1):
        for w in need.get(i, set()):
            start.add((i,) + w)
    return vs, start

def check_B(d, r0, S):
    r = 2 * r0 + 1
    L = r * S
    corners = itertools.product([r * k for k in range(S)], repeat=d)
    n = 0
    dep = {l: dependence(d, l) for l in range(1, r0 + 1)}
    for l in dep:
        stated = {(i,) + w for i in range(l) for w in itertools.product(range(-l, l + 1), repeat=d - 1) if sum(map(abs, w)) <= l - 1 - i}
        assert dep[l][0] == stated, (d, r0, l)
    for a in corners:
        z = (a[0] + 1,) + tuple(c + r0 + 1 for c in a[1:])
        inQ = lambda x: all(a[i] + 1 <= x[i] <= a[i] + r for i in range(d))
        for l in range(1, r0 + 1):
            vs, start = dep[l]
            assert all(inQ(tuple(p + q for p, q in zip(z, v))) for v in vs)
            for p in start:
                x = tuple(u + t for u, t in zip(z, p))
                assert x[0] <= z[0] and in_plus(x, L), (d, r0, a, l, x)
            assert inQ((z[0] + l,) + z[1:])
            n += 1
    return n

def check_C(d, m):
    r0 = (m + 2) // 2                            # = ceil((m+1)/2)
    assert r0 == -((-(m + 1)) // 2)
    r = 2 * r0 + 1
    S = m * (1 + 2 * d * r ** (d - 1)) + 1
    L = r * S
    q = m * (1 + 2 * d * L ** (d - 1))
    assert q < S ** d
    degs = sorted([2 * l - 2 for l in range(1, r0 + 1)] + [2 * l - 3 for l in range(2, r0 + 1)])
    assert degs == list(range(2 * r0 - 1)) and 2 * r0 - 2 >= m - 1
    return r0, r, S, L, q, S ** d

if __name__ == "__main__":
    for d, Ls in [(1, range(1, 9)), (2, range(1, 9)), (3, range(1, 7)), (4, range(1, 5))]:
        print("A d=%d:" % d, " ".join("L=%d:%d" % (L, check_A(d, L)) for L in Ls), "= 1+2dL^(d-1); recursion complete, no point twice")
    for d, r0s, S in [(1, range(1, 9), 3), (2, range(1, 7), 3), (3, range(1, 5), 3), (4, range(1, 4), 2)]:
        print("B d=%d, r_0=%s: cone inside Q for all positions of Q; (cube, l) pairs checked: %d" % (d, list(r0s), sum(check_B(d, r0, S) for r0 in r0s)))
    for d in (1, 2, 3, 4):
        for m in range(1, 9):
            r0, r, S, L, q, Sd = check_C(d, m)
            if m <= 4:
                print("C d=%d m=%d: r_0=%d r=%d S=%d L=%d q=%d < S^d=%d, degrees 0..%d" % (d, m, r0, r, S, L, q, Sd, 2 * r0 - 2))
    print("all assertions passed")
