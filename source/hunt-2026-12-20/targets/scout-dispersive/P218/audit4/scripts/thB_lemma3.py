"""Extra check (not ordered): the algebra behind (P4).
CONSTRUCTOR2.md, Section 3 (Lemma 3, (3.8), (3.9), degrees of A_l and B_l) and Section 1 (Lemma 1).

Part 1, d = 2, exact rational arithmetic. The recursion (3.5) is solved layer by layer inside the cone of z
with the energy e as a polynomial variable. Tested: A_l is monic of degree l-1, B_l is monic of degree l-2,
the squares and products A_1^2, A_2B_2, A_2^2, A_3B_3, ... have the degrees 0,1,2,3,..., and (3.8), (3.9) hold.
Part 2, finite volume: Monte Carlo test of E|D_y|(B) <= m! rho^m |B| (Lemma 1 has the weaker constant m^m).
"""
from fractions import Fraction as Fr
import random
import numpy as np

random.seed(1)

# polynomials in e as lists of Fractions, lowest degree first


def add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else Fr(0)) + (b[i] if i < len(b) else Fr(0)) for i in range(n)]


def scal(c, a):
    return [c * x for x in a]


def mul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def ev(a, e):
    r = Fr(0)
    for x in reversed(a):
        r = r * e + x
    return r


R0 = 4            # r_0, that is m up to 7
W = R0 + 2        # half width in the lateral direction (outside of the cone nothing matters)


def rnd():
    return Fr(random.randint(-20, 20), random.randint(7, 13))


def run(layer0, layer1, v, first, last):
    """layers are dicts w -> polynomial in e; (3.5): psi(i+1,w) = (e - v)psi(i,w) - psi(i-1,w) - psi(i,w+1) - psi(i,w-1)
    (v stands for v_x/eps); returns the values on the axis w = 0 for the layers first..last"""
    prev, cur = layer0, layer1
    out = {first: cur.get(0, [])}
    for i in range(first, last):
        nxt = {}
        for w in range(-W, W + 1):
            c = cur.get(w, [])
            val = add(mul([Fr(0), Fr(1)], c) if c else [], scal(-v[(i, w)], c) if c else [])
            val = add(val, scal(Fr(-1), prev.get(w, [])))
            val = add(val, scal(Fr(-1), cur.get(w - 1, [])))
            val = add(val, scal(Fr(-1), cur.get(w + 1, [])))
            nxt[w] = trim(val)
        prev, cur = cur, nxt
        out[i + 1] = cur.get(0, [])
    return out


for trial in range(20):
    # layer 0 is the layer of z, w = 0 the axis; v[(i,w)] = v_x/eps
    v = {(i, w): rnd() for i in range(0, R0 + 1) for w in range(-W, W + 1)}
    p1, p2 = rnd(), rnd()                       # p_1 = -v_z/eps, p_2 = -v_{z+b_1}/eps
    vfix = dict(v)
    vfix[(0, 0)] = Fr(0)
    vfix[(1, 0)] = Fr(0)
    vfull = dict(vfix)
    vfull[(0, 0)] = -p1
    vfull[(1, 0)] = -p2

    Y1 = run({}, {0: [Fr(1)]}, vfix, 1, R0)     # delta at z+b_1 on layer 1, zero on layer 0
    Y2 = run({}, {0: [Fr(1)]}, vfix, 2, R0)     # delta at z+2b_1 on layer 2, zero on layer 1
    A = {l: trim(Y1[l]) for l in range(1, R0 + 1)}
    B = {1: []}
    B.update({l: trim(Y2[l]) for l in range(2, R0 + 1)})
    for l in range(1, R0 + 1):
        assert len(A[l]) == l and A[l][-1] == 1
        assert (l == 1 and B[1] == []) or (len(B[l]) == l - 1 and B[l][-1] == 1)
    fam = [mul(A[1], A[1])]
    for l in range(2, R0 + 1):
        fam += [mul(A[l], B[l]), mul(A[l], A[l])]
    assert [len(trim(f)) - 1 for f in fam] == list(range(2 * R0 - 1)) and all(trim(f)[-1] == 1 for f in fam)

    # (3.8) and (3.9) for m = 5 "eigenfunctions" with arbitrary data on the layers -1 and 0
    m = 5
    sig = [rnd() for _ in range(m)]
    ej = [rnd() for _ in range(m)]
    lay = [({w: [rnd()] for w in range(-W, W + 1)}, {w: [rnd()] for w in range(-W, W + 1)}) for _ in range(m)]

    def axis(j, vv):
        o = run(lay[j][0], lay[j][1], vv, 0, R0)
        return {l: ev(o[l], ej[j]) for l in o}

    full = [axis(j, vfull) for j in range(m)]
    base = [axis(j, vfix) for j in range(m)]
    for j in range(m):
        c = full[j][0]
        assert c == base[j][0]
        for l in range(1, R0 + 1):
            rhs = base[j][l] + c * ev(A[l], ej[j]) * p1 + (base[j][1] + c * p1) * ev(B[l], ej[j]) * p2
            assert full[j][l] == rhs, (trial, j, l)
    for l in range(1, R0 + 1):                  # coefficient of p_1^2 in Phi(z+l b_1) by second differences
        def Phi(q):
            vv = dict(vfull)
            vv[(0, 0)] = -q
            return sum(sig[j] * axis(j, vv)[l] ** 2 for j in range(m))
        coeff = (Phi(Fr(1)) + Phi(Fr(-1)) - 2 * Phi(Fr(0))) / 2
        K = sum(sig[j] * base[j][0] ** 2 * (ev(A[l], ej[j]) + ev(B[l], ej[j]) * p2) ** 2 for j in range(m))
        assert coeff == K, (trial, l)
print("Part 1: A_l, B_l monic of degree l-1, l-2; degrees 0..%d all occur; (3.8), (3.9) exact in 20 random cases (d = 2, r_0 = %d)"
      % (2 * R0 - 2, R0))

# Part 2: Lemma 1 for m = 2 and m = 3 on a chain, V uniform on [-1,1] (rho = 1/2)
rng = np.random.default_rng(2)


def test(n, sites, boxes, eps, samples):
    m = len(sites)
    hop = eps * (np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1))
    acc = np.zeros(len(boxes))
    done = 0
    while done < samples:
        k = min(20000, samples - done)
        H = np.zeros((k, n, n)) + hop
        V = rng.uniform(-1, 1, (k, n))
        H[:, np.arange(n), np.arange(n)] += V
        lam, U = np.linalg.eigh(H)
        P = U[:, sites, :] ** 2                 # P[sample, k, i] = psi_i(y_k)^2
        for b, box in enumerate(boxes):
            ind = [((lam > lo) & (lam < hi)) for lo, hi in box]
            if m == 2:
                D = np.abs(P[:, 0, :, None] * P[:, 1, None, :] - P[:, 1, :, None] * P[:, 0, None, :])
                acc[b] += (D * ind[0][:, :, None] * ind[1][:, None, :]).sum()
            else:
                a, bb, c = P[:, 0], P[:, 1], P[:, 2]
                D = np.abs(np.einsum('si,sj,sk->sijk', a, bb, c) - np.einsum('si,sk,sj->sijk', a, bb, c)
                           + np.einsum('sj,sk,si->sijk', a, bb, c) - np.einsum('sj,si,sk->sijk', a, bb, c)
                           + np.einsum('sk,si,sj->sijk', a, bb, c) - np.einsum('sk,sj,si->sijk', a, bb, c))
                acc[b] += (D * ind[0][:, :, None, None] * ind[1][:, None, :, None] * ind[2][:, None, None, :]).sum()
        done += k
    fact = {2: 2, 3: 6}[m]
    for b, box in enumerate(boxes):
        vol = np.prod([hi - lo for lo, hi in box])
        val = acc[b] / samples
        bound = fact * 0.5 ** m * vol
        print("   m=%d n=%d eps=%.2f sites %s box %s: E|D|(B) = %.5f, m! rho^m |B| = %.5f, ratio %.3f"
              % (m, n, eps, sites, box, val, bound, val / bound))
        assert val <= bound * 1.05


print("Part 2: E|D_y|(B) against m! rho^m |B|")
test(6, [2, 3], [[(0.1, 0.3), (0.2, 0.4)], [(-0.1, 0.1), (-0.1, 0.1)]], 0.3, 200000)
test(6, [1, 4], [[(0.1, 0.3), (0.2, 0.4)], [(0.7, 0.9), (-0.9, -0.7)]], 1.0, 200000)
test(5, [1, 2, 3], [[(0.0, 0.4), (0.1, 0.5), (-0.4, 0.0)]], 0.5, 100000)
print("OK")
