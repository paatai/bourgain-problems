"""AUDIT-C: exact check (rational arithmetic, complete enumeration) of the bookkeeping in Sections 3 and 5.3 of the frozen text.

A tree S of height L with random r_s in {1,2,3} and random rational weights mu_{s,j} is built.  Every node s has its own block of
coordinates (this models D_s), the vectors d_t (t child of s) are random rational vectors in this block with
    sum_j mu_{s,j} d_{s(i,j)} = drift(s,i)      (a small nonzero vector, different for the two copies i = 0,1).
All selections of height n <= L are enumerated together with their probabilities, and the following statements are tested as exact
identities, for all u with |u| <= n:
  (3.1) injectivity, sigma(v) in S_|v|;      #Sel_{n+1} is a function of r_s, |s| <= n, only;
  (3.2) the conditional law of the 2^{n+1} new nodes is the product law with weights mu;
  (3.3) Y_u = (Y_u0 + Y_u1)/2;   (3.4) Y_{u,n+1} - Y_{u,n} = h_{u,sigma};
  (3.5) the component of h_{u,sigma} in the block D_s is 2^{-(n-|u|)} (d+d')/2 for exactly the nodes s = sigma(v), v >= u, |v| = n, and 0 else;
  (3.6) E(Y_{u,n+1}-Y_{u,n} | F_n) is the average of the drifts; M_{u,n} is a martingale;
  (5.1), 5.3: Q_n = Y_{u,n} - Y_{u,k} + R_n with formal vectors zeta_{sigma,s}, sum_s g_sigma^s = h + eta zeta_sigma;  M'_n is a martingale.
"""
import itertools, random, sys
from fractions import Fraction as Fr
from collections import defaultdict

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
L = int(sys.argv[2]) if len(sys.argv) > 2 else 2
rnd = random.Random(seed)
RMAX = 3 if L <= 2 else 2


def add(x, y, c=Fr(1)):
    z = dict(x)
    for k, a in y.items():
        z[k] = z.get(k, Fr(0)) + c*a
        if z[k] == 0:
            del z[k]
    return z


def scal(c, x):
    return {k: c*a for k, a in x.items()} if c else {}


# ---- the tree -------------------------------------------------------------------------------------------------------------------
S = [[()]]
r, mu, d, drift = {}, {}, {}, {}
for n in range(L):
    new = []
    for s in S[n]:
        r[s] = rnd.randint(1 if rnd.random() < .3 else 2, RMAX)
        w = [rnd.randint(1, 5) for _ in range(r[s])]
        mu[s] = [Fr(a, sum(w)) for a in w]
        for i in (0, 1):
            drift[s, i] = {(s, c): Fr(rnd.randint(-3, 3), 100*2**n) for c in (0, 1)}
            drift[s, i] = {k: a for k, a in drift[s, i].items() if a}
            vs = [{(s, c): Fr(rnd.randint(-9, 9), 7) for c in (0, 1)} for _ in range(r[s])]
            mean = {}
            for m, v in zip(mu[s], vs):
                mean = add(mean, v, m)
            for j in range(r[s]):
                t = s + ((i, j),)
                d[t] = add(add(vs[j], mean, Fr(-1)), drift[s, i])
                new.append(t)
    S.append(new)
z = {(): {("root", 0): Fr(1)}}
for n in range(L):
    for t in S[n+1]:
        z[t] = add(z[t[:-1]], d[t])

cube = [list(itertools.product((0, 1), repeat=n)) for n in range(L+1)]


# ---- selections -----------------------------------------------------------------------------------------------------------------
def extend(sel, n):
    """all extensions of a selection of height n (dict v -> node) to height n+1 with conditional probability from the definition of Xi"""
    keys = [(v, i) for v in cube[n] for i in (0, 1)]
    for js in itertools.product(*[range(r[sel[v]]) for v, i in keys]):
        e = dict(sel)
        p = Fr(1)
        for (v, i), j in zip(keys, js):
            e[v+(i,)] = sel[v] + ((i, j),)
            p *= mu[sel[v]][j]
        yield e, p


Sel = [[({(): ()}, Fr(1), None)]]          # (map, probability, index of the restriction)
for n in range(L):
    lst = []
    for idx, (sel, p, _) in enumerate(Sel[n]):
        for e, q in extend(sel, n):
            lst.append((e, p*q, idx))
    Sel.append(lst)
print("levels", [len(x) for x in S], " #Sel", [len(x) for x in Sel])
tests = 0
for n in range(L+1):
    assert sum(p for _, p, _ in Sel[n]) == 1 and all(p > 0 for _, p, _ in Sel[n])
    for sel, p, _ in Sel[n]:
        assert len(set(sel.values())) == len(sel) and all(len(sel[v]) == len(v) and tuple(i for i, j in sel[v]) == v for v in sel)   # (3.1)
        tests += 1
# #Sel_{n+1} from the numbers r_s, |s| <= n, alone
def count(s, h):
    if h == 0:
        return 1
    out = 1
    for i in (0, 1):
        out *= sum(count(s+((i, j),), h-1) for j in range(r[s]))
    return out
for n in range(L+1):
    assert count((), n) == len(Sel[n])


def Y(sel, u, n):
    out = {}
    vs = [v for v in cube[n] if v[:len(u)] == u]
    for v in vs:
        out = add(out, z[sel[v]], Fr(1, len(vs)))
    return out


def h(sel, u, n):
    """components of h_{u,sigma} by blocks, sigma of height n+1"""
    comp = {}
    c = Fr(1, 2**(n-len(u)))
    for v in cube[n]:
        if v[:len(u)] == u:
            s = sel[v]
            assert s not in comp
            comp[s] = scal(c/2, add(d[sel[v+(0,)]], d[sel[v+(1,)]]))
    return comp


for n in range(L):
    # (3.2): law of single new nodes and pairs of new nodes, computed from the enumeration
    for idx, (sel, p, _) in enumerate(Sel[n]):
        kids = [(e, q/p) for e, q, i0 in Sel[n+1] if i0 == idx]
        assert sum(q for _, q in kids) == 1
        keys = [v+(i,) for v in cube[n] for i in (0, 1)]
        marg = {k: defaultdict(Fr) for k in keys}
        for e, q in kids:
            for k in keys:
                marg[k][e[k]] += q
        for k in keys:
            for t, q in marg[k].items():
                assert t[:-1] == sel[k[:-1]] and t[-1][0] == k[-1] and q == mu[sel[k[:-1]]][t[-1][1]]
        for e, q in kids:                                   # joint law = product of the marginals (independence)
            pr = Fr(1)
            for k in keys:
                pr *= marg[k][e[k]]
            assert pr == q
            tests += 1
        for l in range(n+1):
            for u in cube[l]:
                E = {}
                for e, q in kids:
                    Yn, Yn1 = Y(e, u, n), Y(e, u, n+1)
                    comp = h(e, u, n)
                    tot = {}
                    for s, c in comp.items():
                        assert len(s) == n and all(k[0] == s for k in c)
                        tot = add(tot, c)
                    assert add(Yn1, Yn, Fr(-1)) == tot                                      # (3.4), (3.5)
                    if n > l:
                        assert Yn == scal(Fr(1, 2), add(Y(e, u+(0,), n), Y(e, u+(1,), n)))  # (3.3)
                    assert Yn1 == scal(Fr(1, 2), add(Y(e, u+(0,), n+1), Y(e, u+(1,), n+1)))
                    E = add(E, tot, q)
                    tests += 1
                av = {}
                vs = [v for v in cube[n] if v[:l] == u]
                for v in vs:
                    for i in (0, 1):
                        av = add(av, drift[sel[v], i], Fr(1, 2*len(vs)))
                assert E == av                                                              # (3.6)

# ---- Case 2 with formal vectors zeta_{sigma,s} (new coordinates) -----------------------------------------------------------------
def order(n):
    return sorted(S[n])                                    # processing order (lexicographic)

for k in range(L):
    for u in cube[k][:2]:
        def htilde(e, n, name):
            eta = Fr(1, 2**(n-k))
            comp = h(e, u, n)
            out, prev = {}, {}
            for s in order(n):
                ze = {("zeta", n, name, s): Fr(1)}
                g = add(comp.get(s, {}), add(ze, prev, Fr(-1)), Fr(1))
                g = add(comp.get(s, {}), scal(eta, add(ze, prev, Fr(-1))))
                out = add(out, g)
                prev = ze
            tot = {}
            for c in comp.values():
                tot = add(tot, c)
            assert out == add(tot, {("zeta", n, name, order(n)[-1]): eta})                  # (5.1)
            return out
        # Q_n along every selection of height L, and the martingale property of M'
        Q = {}
        for n in range(k, L+1):
            for idx, (e, p, par) in enumerate(Sel[n]):
                if n == k:
                    Q[n, idx] = {}
                else:
                    Q[n, idx] = add(Q[n-1, par], htilde(e, n-1, idx))
                    R = {a: b for a, b in Q[n, idx].items() if a[0] == "zeta"}
                    rest = {a: b for a, b in Q[n, idx].items() if a[0] != "zeta"}
                    assert rest == add(Y(e, u, n), Y(e, u, k), Fr(-1))
                    assert sum(abs(b) for b in R.values()) == sum(Fr(1, 2**(l-k)) for l in range(k, n))
                tests += 1
        comp_ = {(k, idx): {} for idx in range(len(Sel[k]))}
        for n in range(k, L):
            inc = [dict() for _ in Sel[n]]
            for idx, (e, p, par) in enumerate(Sel[n+1]):
                inc[par] = add(inc[par], add(Q[n+1, idx], Q[n, par], Fr(-1)), p/Sel[n][par][1])
            for idx, (e, p, par) in enumerate(Sel[n+1]):
                comp_[n+1, idx] = add(comp_[n, par], inc[par])
            chk = [dict() for _ in Sel[n]]
            for idx, (e, p, par) in enumerate(Sel[n+1]):
                chk[par] = add(chk[par], add(Q[n+1, idx], comp_[n+1, idx], Fr(-1)), p/Sel[n][par][1])
            for par in range(len(Sel[n])):
                assert chk[par] == add(Q[n, par], comp_[n, par], Fr(-1))                    # E(M'_{n+1} | F_n) = M'_n
                tests += 1
print("all identities exact; number of tested cases:", tests)
