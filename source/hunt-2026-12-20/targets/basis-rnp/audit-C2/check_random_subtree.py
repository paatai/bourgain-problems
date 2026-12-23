#!/usr/bin/env python3
"""Sections 3 and 5 of CONSTRUCTOR-C: exact enumeration on small trees S (rational arithmetic).

The vectors d_t are independent symbols (unit vectors), so an identity that holds here holds for all vectors d_t.
Checked: number of selections depends only on r_s, |s| <= n;  (3.1) injectivity;  atoms and (3.2) conditional independence;
(3.3), (3.4), (3.5) with at most one v per block;  the formula for the drift in (3.6);  martingale property of M_{u,n};
(5.1) and the martingale M'_n of Section 5.3.   One core.
"""
import itertools
import random
from fractions import Fraction as Fr


def add(a, b, c=1):
    out = dict(a)
    for k, x in b.items():
        y = out.get(k, 0) + c * x
        if y:
            out[k] = y
        else:
            out.pop(k, None)
    return out


def words(n):
    return list(itertools.product((0, 1), repeat=n))


def tree(rng, depth, rrange):
    r, mu, levels = {}, {}, [[()]]
    for n in range(depth):
        new = []
        for s in levels[n]:
            r[s] = rng.randint(*rrange[n])
            w = [rng.randint(1, 5) for _ in range(r[s])]
            mu[s] = [Fr(x, sum(w)) for x in w]
            new += [s + ((i, j),) for i in (0, 1) for j in range(r[s])]
        levels.append(new)
    return r, mu, levels


def selections(r, mu, depth):
    """list, indexed by the height n, of (sigma, probability of the atom [sigma], index of the restriction to height n-1)"""
    sel = [[({(): ()}, Fr(1), None)]]
    for n in range(depth):
        new = []
        for idx, (sig, p, _) in enumerate(sel[n]):
            slots = [(v, i) for v in words(n) for i in (0, 1)]
            for js in itertools.product(*[range(r[sig[v]]) for v, _ in slots]):
                s2, q = dict(sig), p
                for (v, i), j in zip(slots, js):
                    s2[v + (i,)] = sig[v] + ((i, j),)
                    q *= mu[sig[v]][j]
                new.append((s2, q, idx))
        sel.append(new)
    return sel


def z(s):
    return {("x", "o"): Fr(1), **{("d", s[:l]): Fr(1) for l in range(1, len(s) + 1)}}


def Y(sig, u, n):
    out, c = {}, Fr(1, 2 ** (n - len(u)))
    for v in words(n):
        if v[:len(u)] == u:
            out = add(out, z(sig[v]), c)
    return out


def h(sig, u, n):
    out, c = {}, Fr(1, 2 ** (n - len(u) + 1))
    for v in words(n):
        if v[:len(u)] == u:
            for i in (0, 1):
                out = add(out, {("d", sig[v + (i,)]): Fr(1)}, c)
    return out


def run(seed, depth, rrange):
    rng = random.Random(seed)
    r, mu, levels = tree(rng, depth, rrange)
    sel = selections(r, mu, depth)
    for n in range(depth + 1):
        assert sum(p for _, p, _ in sel[n]) == 1 and all(p > 0 for _, p, _ in sel[n])
        for sig, _, _ in sel[n]:
            assert len(set(sig.values())) == len(sig) == 2 ** (n + 1) - 1
            for v, s in sig.items():
                assert len(s) == len(v) and tuple(i for i, _ in s) == v and s in levels[len(v)]
    # (3.2): the conditional joint law of the 2^(n+1) nodes is the product of the marginal laws
    for n in range(depth):
        groups = {}
        for sig, p, par in sel[n + 1]:
            groups.setdefault(par, []).append((sig, p / sel[n][par][1]))
        for par, g in groups.items():
            old = sel[n][par][0]
            assert sum(q for _, q in g) == 1
            marg = {}
            for sig, q in g:
                for v in words(n):
                    for i in (0, 1):
                        marg[v, i, sig[v + (i,)]] = marg.get((v, i, sig[v + (i,)]), 0) + q
            for (v, i, t), q in marg.items():
                assert t[:-1] == old[v] and q == mu[old[v]][t[-1][1]]
            for sig, q in g:
                prod = Fr(1)
                for v in words(n):
                    for i in (0, 1):
                        prod *= marg[v, i, sig[v + (i,)]]
                assert prod == q
    # (3.3)-(3.6) and the martingale M
    for k in range(depth):
        for u in words(k):
            Yv = [[Y(sig, u, n) for sig, _, _ in sel[n]] if n >= k else None for n in range(depth + 1)]
            M = {k: Yv[k]}
            for n in range(k, depth):
                acc = [dict() for _ in sel[n]]
                for idx, (sig, p, par) in enumerate(sel[n + 1]):
                    inc = add(Yv[n + 1][idx], Yv[n][par], -1)
                    hh = h(sig, u, n)
                    assert inc == hh                                                                             # (3.4)
                    comp = {}
                    for (_, t), c in hh.items():
                        comp.setdefault(t[:-1], []).append((t, c))
                    cc = Fr(1, 2 ** (n - k + 1))
                    for s, lst in comp.items():                                                                  # (3.5)
                        assert len(s) == n and len(lst) == 2 and all(c == cc for _, c in lst)
                        assert sorted(t[-1][0] for t, _ in lst) == [0, 1]
                    assert len(comp) == 2 ** (n - k)
                    assert Yv[n + 1][idx] == add({a: x / 2 for a, x in Y(sig, u + (0,), n + 1).items()}, Y(sig, u + (1,), n + 1), Fr(1, 2))
                    acc[par] = add(acc[par], inc, p / sel[n][par][1])
                for par, (sig, _, _) in enumerate(sel[n]):                                                       # (3.6)
                    want = {}
                    for v in words(n):
                        if v[:k] == u:
                            s = sig[v]
                            for i in (0, 1):
                                for j in range(r[s]):
                                    want = add(want, {("d", s + ((i, j),)): Fr(1)}, Fr(1, 2 ** (n - k + 1)) * mu[s][j])
                    assert want == acc[par]
                M[n + 1] = [add(add(M[n][par], add(Yv[n + 1][idx], Yv[n][par], -1)), acc[par], -1) for idx, (_, _, par) in enumerate(sel[n + 1])]
                chk = [dict() for _ in sel[n]]
                for idx, (_, p, par) in enumerate(sel[n + 1]):
                    chk[par] = add(chk[par], M[n + 1][idx], p / sel[n][par][1])
                assert chk == M[n]
    # Section 5 for one u:  (5.1), Q_n, M'_n;  zeta_{sigma,s} are symbols
    k = min(1, depth - 1)
    u = words(k)[-1]
    small = max(n for n in range(k, depth) if len(sel[n + 1]) * len(levels[n]) <= 40000)
    Q, Mp = {k: [dict() for _ in sel[k]]}, {k: [dict() for _ in sel[k]]}
    for n in range(k, small + 1):
        eta, order, tilde = Fr(1, 2 ** (n - k)), levels[n], []
        for idx, (sig, _, _) in enumerate(sel[n + 1]):
            hh, tot = h(sig, u, n), {}
            for pos, s in enumerate(order):
                g = {key: c for key, c in hh.items() if key[1][:-1] == s}
                g = add(g, {("zeta", n, idx, s): Fr(1)}, eta)
                if pos:
                    g = add(g, {("zeta", n, idx, order[pos - 1]): Fr(1)}, -eta)
                tot = add(tot, g)
            assert tot == add(hh, {("zeta", n, idx, order[-1]): Fr(1)}, eta)                                     # (5.1)
            tilde.append(tot)
        Q[n + 1] = [add(Q[n][par], tilde[idx]) for idx, (_, _, par) in enumerate(sel[n + 1])]
        drift = [dict() for _ in sel[n]]
        for idx, (_, p, par) in enumerate(sel[n + 1]):
            drift[par] = add(drift[par], tilde[idx], p / sel[n][par][1])
        Mp[n + 1] = [add(add(Mp[n][par], tilde[idx]), drift[par], -1) for idx, (_, _, par) in enumerate(sel[n + 1])]
        chk = [dict() for _ in sel[n]]
        for idx, (sig, p, par) in enumerate(sel[n + 1]):
            chk[par] = add(chk[par], Mp[n + 1][idx], p / sel[n][par][1])
            dpart = {key: c for key, c in Q[n + 1][idx].items() if key[0] != "zeta"}
            start = Y({w: s for w, s in sig.items() if len(w) <= k}, u, k)
            assert dpart == add(Y(sig, u, n + 1), start, -1)                                                     # Q_n = (Y_{u,n}-Y_{u,k}) + R_n
            rest = {}
            for key, c in Q[n + 1][idx].items():
                if key[0] == "zeta":
                    rest[key[1]] = rest.get(key[1], 0) + abs(c)
            assert all(c == Fr(1, 2 ** (l - k)) for l, c in rest.items()) and sum(rest.values()) <= 2
        assert chk == Mp[n]
    print(f"seed {seed}: depth {depth}, r_s = {[[r[s] for s in lv] for lv in levels[:depth]]}, "
          f"#S_n = {[len(l) for l in levels]}, #Sel_n = {[len(s) for s in sel]}: all identities hold", flush=True)


if __name__ == "__main__":
    for seed, depth, rrange in [(1, 2, [(2, 3), (1, 3)]), (2, 2, [(3, 3), (2, 3)]), (3, 2, [(2, 2), (3, 3)]), (4, 2, [(3, 3), (3, 3)]), (5, 1, [(4, 4)]),
                                (6, 3, [(2, 2), (1, 2), (1, 2)]), (7, 3, [(2, 2), (2, 2), (1, 1)]), (8, 3, [(1, 1), (2, 2), (1, 2)]), (9, 3, [(2, 2), (1, 1), (2, 2)])]:
        run(seed, depth, rrange)
    print("OK")
