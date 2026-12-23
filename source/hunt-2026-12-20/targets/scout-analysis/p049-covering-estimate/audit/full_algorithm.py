"""P049 audit: the complete algorithm of CONSTRUCTOR.md, Section 2.3 (all bands), for cubes in R^2 and R^3, exact areas.

Written from the text of the proof only.  Units: 1 = n integer units, so in band l the grid Y has spacing n^l units.
Areas are computed on the coordinate-compressed arrangement of the balls (integer cell volumes, int64, exact), so families with
radii from 1 to 10^6 and more are possible.
Checked for every family (all set identities and measures are exact integer computations):
  (a) Lemma 3(i):  sum m(J_j) >= m(V_l)/4, and the chosen shift keeps at least half of V_l in cells;
  (b) J_j = I_j:   the increments inside the band (relative to V_l) equal the increments in the final ordering;
  (c) rejected balls:  every point of a ball of D_l has  sum_S (m(I_j)/m(B_j^*)) chi_{B_j^{***}} > 1;
  (d) band argument for (B):  if l is the lowest band with x in B_k^*, B_k in S_l, then the bands >= l+2 contribute <= 1 at x;
  (e) (A):  m(union F) <= 13 m(U);   (B): the maximum of the sum (2.13) (compared with keeping all balls).
"""
import itertools
import math
import sys
from fractions import Fraction as Fr

import numpy as np


def corner_sums(M):
    S = np.pad(M, [(1, 0)] * M.ndim).astype(np.float64 if M.dtype.kind == "f" else np.int64)
    for a in range(M.ndim):
        np.cumsum(S, axis=a, out=S)
    return S


def box_sum(S, lo, hi):
    n = S.ndim
    tot = np.zeros(len(lo), dtype=S.dtype)
    for bits in itertools.product((0, 1), repeat=n):
        idx = tuple(np.where(bits[a], hi[:, a], lo[:, a]) for a in range(n))
        tot += (-1) ** (n - sum(bits)) * S[idx]
    return tot


def sl(lo, hi):
    return tuple(slice(int(a), int(b)) for a, b in zip(lo, hi))


class Family:
    def __init__(self, n, c, r):
        fam = np.unique(np.c_[c, r].astype(np.int64), axis=0)
        self.n, self.c, self.r = n, fam[:, :n], fam[:, n]
        self.N = len(self.r)
        assert (self.r >= n).all()
        L, H = self.c - self.r[:, None], self.c + self.r[:, None]
        self.edges = [np.unique(np.concatenate([L[:, d], H[:, d]])) for d in range(n)]
        self.lo = np.stack([np.searchsorted(self.edges[d], L[:, d]) for d in range(n)], 1)
        self.hi = np.stack([np.searchsorted(self.edges[d], H[:, d]) for d in range(n)], 1)
        self.shape = tuple(len(e) - 1 for e in self.edges)
        vol = np.ones((1,) * n, dtype=np.int64)
        for d in range(n):
            vol = vol * np.diff(self.edges[d]).reshape([-1 if k == d else 1 for k in range(n)])
        self.vol = vol
        assert math.prod(int(e[-1] - e[0]) for e in self.edges) < 2 ** 62
        self.m = (2 * self.r) ** n
        self.mstar = (2 * n * self.r).astype(object) ** n                  # python integers (no overflow)
        self.mstarf = self.mstar.astype(float)

    def meas(self, M):
        return int((M * self.vol).sum())


def lemma3(F, idx, V, R, rng, stats):
    """R = n^l * n units.  idx: indices of the balls (radii in [R, nR)); V: 0/1 mask.  Returns ordered selection and m(J_j)."""
    n = F.n
    mV = F.meas(V)
    if mV == 0 or len(idx) == 0:
        return [], []
    c, r = F.c[idx], F.r[idx]
    assert (r >= R).all() and (r < n * R).all()
    D = n * n + 2 * n
    L = 4 * n * D
    side = L * R
    k2 = (n + 1) * r[:, None]
    for attempt in range(1, 200):
        a = rng.integers(0, side, n)
        cl, ch = (c - k2 - a) // side, -((-(c + k2 - a)) // side) - 1      # cells of the two extreme corners
        good = (cl == ch).all(1)
        W = np.zeros_like(V)
        for i in np.flatnonzero(good):
            W[sl(F.lo[idx[i]], F.hi[idx[i]])] = 1
        W &= V
        if 2 * F.meas(W) >= mV:
            break
    else:
        raise AssertionError("no good shift found")
    stats["shift_tries"] = max(stats.get("shift_tries", 0), attempt)
    eta = n ** n
    h = R // n                                                             # spacing of Y in units
    assert h * n == R
    order, J = [], []
    cells = {}
    for i in np.flatnonzero(good):
        cells.setdefault(tuple(cl[i]), []).append(i)
    Vk_total = 0
    for cell, mem in cells.items():
        mem = np.array(mem)
        cc, rr = c[mem], r[mem]
        Vk = np.zeros_like(V)
        for i in mem:
            Vk[sl(F.lo[idx[i]], F.hi[idx[i]])] = 1
        Vk &= V
        mVk = F.meas(Vk)
        Vk_total += mVk
        if mVk == 0:
            continue
        base = a + np.array(cell) * side                                   # corner of the cell
        k3 = (n + 2) * rr[:, None]
        # grid indices t: z = base + h t, 0 <= t < nL, |z - c| < (n+2) r
        tlo = np.maximum((cc - k3 - base) // h + 1, 0)
        thi = np.minimum(-((-(cc + k3 - base)) // h), n * L)
        w0, w1 = tlo.min(0), thi.max(0)
        G = np.zeros(tuple(w1 - w0))
        rest = float((n * L) ** n - G.size)
        tlo, thi = tlo - w0, thi - w0
        Vp = Vk
        used = set()
        while True:
            if 2 * F.meas(Vp) <= mVk:
                break
            cap = box_sum(corner_sums(Vp * F.vol), F.lo[idx[mem]], F.hi[idx[mem]])
            E = np.exp(eta * G)
            Psi = E.sum() + rest
            y = box_sum(corner_sums(E), tlo, thi)
            t = eta * cap / F.mstarf[idx[mem]]
            assert t.max() <= 1 + 1e-12
            with np.errstate(divide="ignore", invalid="ignore"):
                ratio = np.where(cap > 0, np.expm1(t) * y / (Psi * cap), np.inf)
            j = int(np.argmin(ratio))
            assert cap[j] > 0 and j not in used
            used.add(j)
            g = idx[mem[j]]
            order.append(int(g))
            J.append(int(cap[j]))
            G[sl(tlo[j], thi[j])] += cap[j] / F.mstarf[g]
            Vp[sl(F.lo[g], F.hi[g])] = 0
        stats["Gmax"] = max(stats.get("Gmax", 0.0), float(G.max()))
    assert 2 * Vk_total >= mV and 4 * sum(J) >= mV                         # Lemma 3(i)
    return order, J


def weighted_sum_at(F, sel, w, pts, fac):
    """sum_j w_j chi_{B(c_j, fac r_j)}(p) for pixel centres p (given as doubled coordinates)."""
    out = np.zeros(len(pts))
    for j, a in zip(sel, w):
        out += a * (np.abs(pts - 2 * F.c[j]) < 2 * fac * F.r[j]).all(1)
    return out


def atoms(F, sel, fac, rng, cap=400000):
    """one test point (doubled coordinates, pixel centre) for each cell of the coordinate-compressed arrangement of the fac-dilates"""
    ax = []
    for d in range(F.n):
        e = np.unique(np.concatenate([F.c[sel, d] - fac * F.r[sel], F.c[sel, d] + fac * F.r[sel]]))
        ax.append(2 * e[:-1] + 1)
    tot = math.prod(len(a) for a in ax)
    if tot <= cap:
        g = np.meshgrid(*ax, indexing="ij")
        return np.stack([x.ravel() for x in g], 1), True
    return np.stack([a[rng.integers(0, len(a), cap)] for a in ax], 1), False


def algorithm(F, rng, threshold=1.0):
    n, st = F.n, {}
    Un = np.zeros(F.shape, dtype=np.int8)
    for i in range(F.N):
        Un[sl(F.lo[i], F.hi[i])] = 1
    mF = F.meas(Un)
    band = np.zeros(F.N, dtype=int)
    while True:
        up = F.r >= n * n ** (band + 1)
        if not up.any():
            break
        band[up] += 1
    U = np.zeros(F.shape, dtype=np.int8)
    S, w, Sband, Dl = [], [], [], []
    for l in range(band.max(), -1, -1):
        idx = np.flatnonzero(band == l)
        if len(idx) == 0:
            continue
        gam = weighted_sum_at(F, S, w, 2 * F.c[idx], n + 1) if S else np.zeros(len(idx))
        Fl, dl = idx[gam <= threshold], idx[gam > threshold]
        Dl.extend(int(i) for i in dl)
        V = np.zeros(F.shape, dtype=np.int8)
        for i in Fl:
            V[sl(F.lo[i], F.hi[i])] = 1
        V &= 1 - U
        o, J = lemma3(F, Fl, V, n * n ** l, rng, st)
        for j, mj in zip(o, J):
            S.append(j)
            w.append(mj / F.mstarf[j])
            Sband.append(l)
            st.setdefault("J", []).append(mj)
        for j in o:
            U[sl(F.lo[j], F.hi[j])] = 1
    # (b) final increments
    T = np.zeros(F.shape, dtype=np.int8)
    for j, mj in zip(S, st["J"]):
        s = sl(F.lo[j], F.hi[j])
        inc = int(((1 - T[s]) * F.vol[s]).sum())
        assert inc == mj, "J_j != I_j"
        T[s] = 1
    mU = F.meas(T)
    assert mU == sum(st["J"])
    assert mF <= 13 * mU, "(A) violated"
    # (c) rejected balls: check at the corner points and at random points of the rejected balls
    for i in Dl:
        cor = np.array(list(itertools.product((-1, 1), repeat=n))) * (2 * F.r[i] - 1)
        rnd = rng.integers(-2 * F.r[i] + 1, 2 * F.r[i], (30, n))
        assert (weighted_sum_at(F, S, w, 2 * F.c[i] + np.vstack([cor, rnd]), n + 2) > 1).all(), "rejected-ball inequality violated"
    # (d), (e)
    pts, full = atoms(F, np.array(S), n, rng)
    tot = weighted_sum_at(F, S, w, pts, n)
    Sband = np.array(Sband)
    bands = sorted(set(Sband.tolist()))
    low = np.full(len(pts), -1)
    parts = {}
    for l in bands:
        k = np.flatnonzero(Sband == l)
        parts[l] = weighted_sum_at(F, [S[i] for i in k], [w[i] for i in k], pts, n)
        hit = weighted_sum_at(F, [S[i] for i in k], [1.0] * len(k), pts, n) > 0
        low = np.where((low < 0) & hit, l, low)
    far = np.zeros(len(pts))
    for l in bands:
        far += np.where((low >= 0) & (l >= low + 2), parts[l], 0.0)
    assert far.max() <= 1 + 1e-9, "band argument violated"
    # keep everything (bands from the top, inside a band in the given order)
    T[...] = 0
    oa = np.lexsort((np.arange(F.N), -band))
    wa = []
    for j in oa:
        s = sl(F.lo[j], F.hi[j])
        wa.append(int(((1 - T[s]) * F.vol[s]).sum()) / F.mstarf[j])
        T[s] = 1
    ref = np.array([[0] * n]) * 2 + 1
    allsum = max(float(weighted_sum_at(F, oa, wa, pts, n).max()), float(weighted_sum_at(F, oa, wa, ref, n).max()))
    return dict(N=F.N, bands=int(band.max()) + 1, sel=len(S), rej=len(Dl), A=mF / mU, B=float(tot.max()), far=float(far.max()),
                all=allsum, G=st.get("Gmax", 0.0), tries=st.get("shift_tries", 0), full=full)


def flower(n, scales, per, rng, r0, hole=0.25, centre=None, q=None):
    """balls beta with 0 in beta^* but beta away from 0, at the scales r0 * q^i (the bad case if everything is kept)"""
    cs, rs = [], []
    for i in range(scales):
        r = r0 * (q or n) ** i
        for _ in range(per):
            v = rng.integers(-n * r + 1, n * r, n)
            a = rng.integers(0, n)
            v[a] = rng.choice([-1, 1]) * rng.integers(int(math.ceil((1 + hole) * r)), n * r)
            cs.append(v)
            rs.append(r)
    cs = np.array(cs)
    return (cs if centre is None else cs + centre), np.array(rs)


def families(n, rng, big):
    s = 5 if n == 2 else 2
    top = n ** (s + 1)
    m = 120 if big else 50
    yield "equal radii", rng.integers(0, 12 * n, (m, n)), np.full(m, n)
    k = 14 if n == 2 else 6
    g = np.stack(np.meshgrid(*[np.arange(k)] * n, indexing="ij"), -1).reshape(-1, n)
    yield "tiling by equal cubes", g * 2 * n, np.full(len(g), n)
    yield "many tiny, few large", np.vstack([rng.integers(-top, top, (m, n)), rng.integers(-top // 2, top // 2, (3, n))]), np.r_[np.full(m, n), np.full(3, top // 2)]
    e = rng.random(m) * s
    yield "log-uniform radii, one cluster", rng.integers(-top // 2, top // 2, (m, n)), np.maximum(n, np.floor(n * n ** e)).astype(int)
    q = np.arange(int(math.log(top / n) / math.log(1 + 1 / n)) + 1)
    rad = np.unique(np.floor(n * (1 + 1 / n) ** q).astype(int))
    rr = np.repeat(rad, 8 if n == 2 else 14)
    v = np.stack([rng.integers(-n * r + 1, n * r, n) for r in rr])
    a = rng.integers(0, n, len(rr))
    v[np.arange(len(rr)), a] = [rng.choice([-1, 1]) * rng.integers(math.ceil(1.2 * r), n * r) for r in rr]
    yield "geometric radii (1+1/n)^i around 0", v, rr
    c, r = flower(n, s, 40 if big else 24, rng, n)
    yield "flower: 0 in every beta^*", c, r
    cs, rs = [], []
    for _ in range(9 if n == 2 else 4):
        z = rng.integers(-top, top, n)
        c, r = flower(n, s - 1, 14, rng, n, centre=z)
        cs.append(c)
        rs.append(r)
    c, r = flower(n, 1, 14, rng, n ** s)
    yield "many small flowers + big ring", np.vstack(cs + [c]), np.concatenate(rs + [r])
    if n == 2:
        cs, rs = [], []
        for i in range(s):
            h = 2 * n ** (i + 1)
            g = np.stack(np.meshgrid(*[np.arange(max(1, 128 // h))] * n, indexing="ij"), -1).reshape(-1, n)
            keep = rng.random(len(g)) < 0.6
            cs.append(g[keep] * h + n ** (i + 1))
            rs.append(np.full(keep.sum(), n ** (i + 1)))
        yield "dyadic grids, all scales", np.vstack(cs), np.concatenate(rs)


def many_scales(rng):
    """keeping all balls costs a constant per scale; the algorithm must keep the sum bounded"""
    print("\nmany scales: flowers (0 in every beta^*, ratio q between the radii of consecutive scales)")
    print(f"{'n':>2s} {'q':>3s} {'scales':>6s} {'N':>5s} {'bands':>5s} {'sel':>4s} {'rej':>4s} {'(A)':>6s} {'(B)':>7s} {'far':>6s} {'all':>7s}")
    out = [0, 0, 0]
    for n, q, slist, per in ((2, 4, (2, 4, 7, 10), 40), (2, 8, (2, 4, 6, 8), 40), (2, 16, (2, 4, 6), 40), (3, 9, (2, 3, 4, 5), 36), (3, 27, (2, 3), 36)):
        for sc in slist:
            c, r = flower(n, sc, per, rng, n, q=q, hole=0.05)
            d = algorithm(Family(n, c, r), rng)
            out = [max(out[0], d["A"]), max(out[1], d["B"]), max(out[2], d["far"])]
            print(f"{n:2d} {q:3d} {sc:6d} {d['N']:5d} {d['bands']:5d} {d['sel']:4d} {d['rej']:4d} {d['A']:6.3f} {d['B']:7.4f} {d['far']:6.3f} {d['all']:7.3f}", flush=True)
    return out


def control(rng):
    """negative control: without the rejection rule (threshold = infinity) assertion (d) must fail on families with many scales"""
    fail = tot = 0
    for n, q, sc in ((2, 8, 6), (2, 8, 8), (2, 16, 4), (2, 16, 6), (3, 9, 4)):
        c, r = flower(n, sc, 40 if n == 2 else 36, rng, n, q=q, hole=0.05)
        F = Family(n, c, r)
        algorithm(F, rng)
        tot += 1
        try:
            algorithm(F, rng, threshold=float("inf"))
            msg = "no violation"
        except AssertionError as ex:
            fail += 1
            msg = f"AssertionError: {ex}"
        print(f"control n={n} q={q} scales={sc}: with the rule: all assertions hold; without the rule: {msg}", flush=True)
    print(f"negative control: {fail} of {tot} families violate the band estimate when the rule is switched off")


if __name__ == "__main__":
    if sys.argv[1:] == ["control"]:
        control(np.random.default_rng(1))
        sys.exit()
    reps2, reps3 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (2, 1)
    rng = np.random.default_rng(49)
    print(f"{'n':>2s} {'family':36s} {'N':>5s} {'bands':>5s} {'sel':>4s} {'rej':>4s} {'(A)':>6s} {'(B)':>7s} {'far':>6s} {'all':>7s} {'max G':>7s} tries")
    wA = wB = wf = 0
    for n, reps in ((2, reps2), (3, reps3)):
        for t in range(reps):
            for name, c, r in families(n, rng, t % 2 == 1):
                d = algorithm(Family(n, np.asarray(c), np.asarray(r)), rng)
                wA, wB, wf = max(wA, d["A"]), max(wB, d["B"]), max(wf, d["far"])
                print(f"{n:2d} {name:36s} {d['N']:5d} {d['bands']:5d} {d['sel']:4d} {d['rej']:4d} {d['A']:6.3f} {d['B']:7.4f} {d['far']:6.3f} {d['all']:7.3f} {d['G']:7.4f} {d['tries']:3d}{'' if d['full'] else '  (sampled points)'}", flush=True)
    o = many_scales(rng)
    wA, wB, wf = max(wA, o[0]), max(wB, o[1]), max(wf, o[2])
    print(f"max of m(union F)/m(U) = {wA:.4f} (claim: <= 13);  max of the sum (2.13) = {wB:.4f};  max of the far bands = {wf:.4f} (claim: <= 1)")
    print("ALL ASSERTIONS PASSED")
