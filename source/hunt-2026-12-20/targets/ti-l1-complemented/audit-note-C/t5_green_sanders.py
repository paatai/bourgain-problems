r"""T5. Relation to arithmetic connectedness [GS08, Definition 6.4], exhaustive over all subsets D of small groups.
GS(A', A): A subset of G, 0 not in A; A is m-arithmetically connected if every dissociated A' in A with |A'| = m has some x in A \ A'
with x in <A'> = {sum eps_i a_i : eps in {-1,0,1}^m}.
 (1) D not k-connected (note)  =>  D x {1} in H x Z_N, N = k+2, is not k-arithmetically connected.   (Asserted for every D.)
 (2) The converse is false; the first example is printed (three-term progressions).
 (3) In a violation of the note 2 x_i = x_l + x_m (i, l, m different) never happens, so #{x_i+x_j = x_l+x_m} <= 3k^2 - 2k.
"""
import itertools

def run(mods, k):
    N = k + 2
    H = list(itertools.product(*[range(m) for m in mods]))
    add = lambda a, b: tuple((u + v) % m for u, v, m in zip(a, b, mods))
    def comb(e, xs):
        return tuple(sum(c * x[i] for c, x in zip(e, xs)) % m for i, m in enumerate(mods))
    E = list(itertools.product((-1, 0, 1), repeat=k))
    data = []
    for xs in itertools.combinations(H, k):
        val = [(e, comb(e, xs), sum(e) % N) for e in E]
        zero = tuple(0 for _ in mods)
        diss = not any(any(e) and v == zero and s == 0 for e, v, s in val)
        span = frozenset(v for e, v, s in val if s == 1) - set(xs)            # x in A \ A'
        wit = frozenset(v for e, v, s in val if sum(e) == 1 and sum(map(abs, e)) >= 3)
        n4 = sum(1 for a in itertools.product(xs, repeat=4) if add(a[0], a[1]) == add(a[2], a[3]))
        mid = any(add(a, a) == add(b, c) for a, b, c in itertools.permutations(xs, 3))
        data.append((frozenset(xs), diss, span, wit, n4, mid))
    cnt = [0, 0, 0, 0]; ex = None; mx = 0
    for r in range(len(H) + 1):
        for D in itertools.combinations(H, r):
            D = frozenset(D)
            note = gs = True
            for xs, diss, span, wit, n4, mid in data:
                if not xs <= D: continue
                if not (wit & D):
                    note = False; assert diss and not mid and n4 <= 3 * k * k - 2 * k; mx = max(mx, n4)
                    assert not (span & D)
                if diss and not (span & D): gs = False
            assert note or not gs                                             # (1)
            cnt[2 * note + gs] += 1
            if note and not gs and ex is None: ex = sorted(D)
    return cnt, ex, mx

for mods, k in [((5,), 3), ((6,), 3), ((7,), 3), ((8,), 3), ((9,), 3), ((10,), 3), ((2, 2, 2), 3), ((2, 4), 3), ((3, 3), 3), ((2, 2, 2), 4), ((2, 4), 4), ((9,), 4), ((3, 3), 4), ((2, 5), 4)]:
    c, ex, mx = run(mods, k)
    print(mods, 'k', k, 'sets: neither %d, (GS only: %d), note only %d, both %d' % tuple(c), ' first "note only":', ex, ' max n4', mx, '<=', 3 * k * k - 2 * k, flush=True)
print('ALL ASSERTIONS PASSED')
