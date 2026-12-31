"""Exact computation of q(A) (largest quasi-independent subset) for small finite sets.
Elements: tuples of integers; optional moduli (None = infinite order coordinate)."""


def make(mod):
    def add(a, b, s=1):
        return tuple((x + s * y) if m is None else (x + s * y) % m for x, y, m in zip(a, b, mod))
    return add


def q_exact(A, mod, limit=10 ** 9):
    add = make(mod)
    zero = tuple(0 for _ in mod)
    A = sorted(set(A) - {zero}, key=lambda t: tuple(map(abs, t)))
    best = [0, ()]
    nodes = [0]

    def rec(cur, cand, chosen):
        nodes[0] += 1
        if nodes[0] > limit:
            raise RuntimeError('limit')
        if len(chosen) > best[0]:
            best[0], best[1] = len(chosen), tuple(chosen)
        cand = [a for a in cand if a not in cur]
        while cand:
            if len(chosen) + len(cand) <= best[0]:
                return
            a = cand.pop()
            plus = {add(c, a) for c in cur}
            minus = {add(c, a, -1) for c in cur}
            rec(cur | plus | minus, cand, chosen + [a])
    rec({zero}, A, [])
    return best[0], best[1]


def is_qi(Q, mod, V=None):
    """quasi-independent modulo the symmetric set V (default {0})"""
    add = make(mod)
    zero = tuple(0 for _ in mod)
    V = {zero} if V is None else V
    cur = {zero: 1}
    for a in Q:
        nxt = dict(cur)
        for c, k in cur.items():
            for s in (1, -1):
                d = add(c, a, s)
                nxt[d] = nxt.get(d, 0) + k
        cur = nxt
    return sum(k for c, k in cur.items() if c in V) == 1
