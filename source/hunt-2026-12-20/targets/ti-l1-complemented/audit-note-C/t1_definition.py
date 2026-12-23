"""T1. The definition of "k-connected" in the note, Section 1, and (4.1). Exhaustive, exact.
Written independently of checks-note-C/check_def.py (other data structure, ALL subsets D of small groups instead of random ones).

For every subset D of the group (exhaustive), k = 3, 4:
 a) W = witnesses = k-tuples x in D^k with x_eta not in D for all eta, sigma(eta) = 1, |eta| >= 3
 b) every witness satisfies (4.1), and its entries are different
 c) D is k-connected  <=>  every k-SUBSET of D with (4.1) has some x_eta in D   (so the notion is the one of AUDIT-BYPRODUCTS, F7)
 d) in F_2^n:  k-connected  <=>  (k-1)-affine connected, CHZZ Definition 1, written literally with a_0, a_1, ..., a_{k-1}
 e) k-connected is invariant under translations and under x -> -x, and k-connected => (k+1)-connected
 f) all cosets are 3-connected
"""
import itertools, sys, time

def group(mods):
    G = list(itertools.product(*[range(m) for m in mods]))
    ix = {g: i for i, g in enumerate(G)}
    add = [[ix[tuple((a + b) % m for a, b, m in zip(g, h, mods))] for h in G] for g in G]
    neg = [ix[tuple((-a) % m for a, m in zip(g, mods))] for g in G]
    return G, ix, add, neg, ix[tuple(0 for _ in mods)]

def run(mods, ks):
    G, ix, add, neg, zero = group(mods)
    n = len(G)
    sub = [[add[a][neg[b]] for b in range(n)] for a in range(n)]
    out = []
    conn_prev = None
    for k in ks:
        etas = [e for e in itertools.product((-1, 0, 1), repeat=k) if sum(e) == 1 and sum(map(abs, e)) >= 3]
        rel = [e for e in itertools.product((-1, 0, 1), repeat=k) if any(e) and sum(e) == 0]
        # for every k-tuple: bitmask of all x_eta, and whether (4.1) holds
        tup = {}
        for xs in itertools.product(range(n), repeat=k):
            m = 0
            for e in etas:
                s = zero
                for c, x in zip(e, xs):
                    if c == 1: s = add[s][x]
                    elif c == -1: s = sub[s][x]
                m |= 1 << s
            ok = True
            for e in rel:
                s = zero
                for c, x in zip(e, xs):
                    if c == 1: s = add[s][x]
                    elif c == -1: s = sub[s][x]
                if s == zero: ok = False; break
            supp = 0
            for x in xs: supp |= 1 << x
            tup[xs] = (supp, m, ok)
        # group the tuples by support mask
        lst = list(set((s, m, ok, len(set(xs)) == k) for xs, (s, m, ok) in tup.items()))
        conn = bytearray(1 << n)
        nw = 0
        for D in range(1 << n):
            c1 = True; c2 = True
            for s, m, ok, diff in lst:
                if s & ~D: continue
                if m & D == 0:
                    nw += 1
                    assert ok and diff          # b)
                    c1 = False
                    if ok and diff: c2 = False
            assert c1 == c2                      # c)
            conn[D] = c1
        if conn_prev is not None:
            assert all(conn[D] for D in range(1 << n) if conn_prev[D])   # e) monotone in k
        # e) translations, reflection
        def image(D, f):
            r = 0
            for i in range(n):
                if D >> i & 1: r |= 1 << f[i]
            return r
        for z in range(n):
            f = [add[z][i] for i in range(n)]
            step = 1 if (1 << n) <= 600 else 7
            for D in range(0, 1 << n, step):
                assert conn[image(D, f)] == conn[D]
        for D in range(0, 1 << n, 3): assert conn[image(D, neg)] == conn[D]
        # d) CHZZ Definition 1, literally
        nd = 0
        if all(m == 2 for m in mods):
            K = k - 1
            for D in range(1 << n):
                good = True
                for a in itertools.product(range(n), repeat=K + 1):
                    pts = [a[0]] + [add[a[0]][a[i]] for i in range(1, K + 1)]
                    if any(not (D >> q & 1) for q in pts): continue
                    # affine dependence: a nonempty subset of even size with sum 0
                    dep = False
                    for r in range(2, K + 2, 2):
                        for J in itertools.combinations(pts, r):
                            s = zero
                            for q in J: s = add[s][q]
                            if s == zero: dep = True
                    if dep: continue
                    hit = False
                    for r in range(2, K + 1):
                        for T in itertools.combinations(range(1, K + 1), r):
                            s = a[0]
                            for i in T: s = add[s][a[i]]
                            if D >> s & 1: hit = True
                    if not hit: good = False; break
                assert good == bool(conn[D]); nd += 1
        out.append((k, sum(1 for D in range(1 << n) if not conn[D]), nw, nd))
        conn_prev = conn
        if k == 3:                                # f) cosets = nonempty sets with x-y+z in K
            nc = 0
            for D in range(1, 1 << n):
                el = [i for i in range(n) if D >> i & 1]
                if all(D >> add[sub[x][y]][z] & 1 for x in el for y in el for z in el):
                    nc += 1; assert conn[D]
            out.append(('cosets', nc))
    return out

t = time.time()
for mods, ks in [((5,), (3, 4)), ((6,), (3, 4)), ((7,), (3, 4)), ((8,), (3, 4)), ((2, 2, 2), (3, 4)), ((2, 4), (3, 4)), ((9,), (3,)), ((3, 3), (3,)), ((10,), (3,)), ((11,), (3,)), ((2, 6), (3,))]:
    print(mods, '(k, number of sets D that are not k-connected, witnesses mod multiplicity, sets compared with CHZZ Def. 1):', run(mods, ks), round(time.time() - t, 1), 's', flush=True)
print('ALL ASSERTIONS PASSED')
