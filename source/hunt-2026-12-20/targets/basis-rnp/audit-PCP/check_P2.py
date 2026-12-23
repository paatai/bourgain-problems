"""Numerical test of Steps 3 and 4 of P2-local-basis-property.md.

(A) the bounds (3) for the entries q_{ii'} = int_0^t h_{c_i} h_{c_i'}: all t = k 2^-h for h <= 9, exact dyadic arithmetic up to sqrt.
(B) |||T_t a||| / |||a||| for spreading 1-unconditional norms N on F-valued sequences, F = l_1^D, l_inf^D, l_2^D:
    N = l_1(F), l_2(F), l_inf(F), weak-l_1 (sup over functionals f of sum |f(a_I)|), weak-l_2, and maxima of these.
    Here max|a_I| <= N(a), so the text's proof (with 4C replaced by 1) gives the bound max(5.35, 1.71+5.9, 4.4) = 7.61.
(C) Step 4 with D = 1, h = 14 and D = 2, h = 20 (2^(h/4) >= 10 D^(3/2)): the two parts of |||1_{I_k} v||| are <= 1 and <= 1.2 times |||a|||.
"""
import numpy as np

rng = np.random.default_rng(3)


def haar_level(h, j):
    """rows: h_I for the 2^j intervals of level j, on 2^h cells"""
    n, w = 2 ** h, 2 ** (h - j)
    H = np.zeros((2 ** j, n))
    for i in range(2 ** j):
        H[i, i * w:i * w + w // 2] = 2 ** (j / 2)
        H[i, i * w + w // 2:(i + 1) * w] = -(2 ** (j / 2))
    return H


# (A)
worst = {"|q_ii'| 2^(|i-i'|/2)*2": 0.0, "|q_i0| 2^((i-1)/2)*2": 0.0, "q_ii max": 0.0, "q_ii min": 1.0, "off chain": 0.0}
for h in range(1, 10):
    H = np.vstack([np.ones((1, 2 ** h))] + [haar_level(h, j) for j in range(h)])
    lev = np.concatenate([[-1]] + [[j] * 2 ** j for j in range(h)]).astype(int)
    pos = np.concatenate([[0]] + [np.arange(2 ** j) for j in range(h)]).astype(int)
    ks = range(1, 2 ** h) if h <= 7 else rng.integers(1, 2 ** h, 40)
    for k in ks:
        Q = (H[:, :k] @ H[:, :k].T) / 2 ** h
        chain = [0] + [int(np.where((lev == j) & (pos == (k >> (h - j))))[0][0]) for j in range(h)]
        off = np.setdiff1d(np.arange(len(lev)), chain)
        R = Q.copy()
        R[np.ix_(chain, chain)] = 0
        dg = np.diag(R)[off]
        R[off, off] -= np.round(dg)
        worst["off chain"] = max(worst["off chain"], np.abs(R).max())
        q = Q[np.ix_(chain, chain)]
        d = np.diag(q)
        worst["q_ii max"], worst["q_ii min"] = max(worst["q_ii max"], d.max()), min(worst["q_ii min"], d.min())
        i = np.arange(h + 1)
        W = 2 * np.abs(q) * 2 ** (np.abs(i[:, None] - i[None, :]) / 2)
        W[0], W[:, 0] = 0, 0
        np.fill_diagonal(W, 0)
        worst["|q_ii'| 2^(|i-i'|/2)*2"] = max(worst["|q_ii'| 2^(|i-i'|/2)*2"], W.max())
        worst["|q_i0| 2^((i-1)/2)*2"] = max(worst["|q_i0| 2^((i-1)/2)*2"], (2 * np.abs(q[1:, 0]) * 2 ** ((i[1:] - 1) / 2)).max())
print("(A) entries; the first two must be <= 1, 'off chain' must be 0:", {k: round(float(v), 6) for k, v in worst.items()})


# (B), (C)
def transform(a, h):
    """a: (2^h, D) -> (a_empty, list of level arrays (2^j, D))"""
    s, out = a / 2 ** h, []
    for j in range(h - 1, -1, -1):
        out.append(2 ** (j / 2) * (s[0::2] - s[1::2]))
        s = s[0::2] + s[1::2]
    return s[0], out[::-1]


def nF(kind, x):
    return np.abs(x).sum(-1) if kind == "l1" else np.abs(x).max(-1) if kind == "linf" else np.sqrt((x ** 2).sum(-1))


def sup_functionals(kind, A, q):
    """sup over f in the dual ball of |f(a_I)|_q ; exact for linf and for l1 with small D"""
    D = A.shape[1]
    if kind == "linf":
        return (np.abs(A) ** q).sum(0).max() ** (1 / q)
    if kind == "l1":
        S = np.array(np.meshgrid(*[[-1, 1]] * D)).reshape(D, -1)
        return (np.abs(A @ S) ** q).sum(0).max() ** (1 / q)
    return np.linalg.norm(A, 2) if q == 2 else np.sqrt((A ** 2).sum(-1)).sum()


NORMS = {
    "l1(F)": lambda k, A: nF(k, A).sum(),
    "l2(F)": lambda k, A: np.sqrt((nF(k, A) ** 2).sum()),
    "linf(F)": lambda k, A: nF(k, A).max(),
    "weak-l1": lambda k, A: sup_functionals(k, A, 1),
    "weak-l2": lambda k, A: sup_functionals(k, A, 2),
    "max(weak-l1, l2(F)/2)": lambda k, A: max(sup_functionals(k, A, 1), 0.5 * np.sqrt((nF(k, A) ** 2).sum())),
}


def parts(a, h, kind, N):
    e, L = transform(a, h)
    A = np.vstack(L)
    H = np.sqrt(sum(2 ** (j / 2) * (l ** 2).sum() for j, l in enumerate(L)))
    return nF(kind, e), N(kind, A), H / a.shape[1]


best = {}
h = 7
for name, N in NORMS.items():
    for kind in ("l1", "linf", "l2"):
        for D in (1, 2, 4):
            for trial in range(25):
                mode = trial % 5
                a = rng.standard_normal((2 ** h, D))
                if mode == 1:
                    a *= rng.random((2 ** h, 1)) < 0.05
                if mode == 2:
                    a = np.cumsum(a, 0)
                if mode == 3:
                    a -= a.mean(0)
                k = int(rng.integers(1, 2 ** h))
                if mode == 4:
                    a[:k] = a[0] / k
                    a[k:] = -a[0] / (2 ** h - k)
                val = lambda b: sum(parts(np.where(np.arange(2 ** h)[:, None] < k, b, 0), h, kind, N)) / sum(parts(b, h, kind, N))
                r, size = val(a), 0.5
                for it in range(120):
                    j = rng.integers(0, h + 1)
                    i = rng.integers(0, 2 ** j)
                    w = 2 ** (h - j)
                    b = a.copy()
                    b[i * w:(i + 1) * w] += size * np.abs(a).max() * rng.standard_normal(D)
                    rb = val(b)
                    if rb > r:
                        a, r = b, rb
                    elif it % 40 == 39:
                        size /= 2
                best[name] = max(best.get(name, 0), r)
print("(B) largest |||T_t a|||/|||a||| (text: <= 7.61):", {k: round(float(v), 3) for k, v in best.items()})

p1 = p2 = p3 = 0.0
for D, h in ((1, 14), (2, 20)):
    for kind in ("l1", "linf"):
        for name in ("l1(F)", "l2(F)", "linf(F)"):
            for trial in range(6):
                a = rng.standard_normal((2 ** h, D))
                k = int(rng.integers(0, 2 ** h))
                if trial % 2:
                    a *= 1e-3
                    a[k] = 2 ** (h / 2) * rng.standard_normal(D)
                if trial % 3 == 2:
                    w = 2 ** int(rng.integers(0, h))
                    a[(k // w) * w:(k // w + 1) * w] += 2 ** (h / 4) * rng.standard_normal(D)
                tot = sum(parts(a, h, kind, NORMS[name]))
                for r in range(1, D + 1):
                    b = np.zeros_like(a)
                    b[k, :r] = a[k, :r]
                    e, n, H = parts(b, h, kind, NORMS[name])
                    p1, p2, p3 = max(p1, (e + n) / tot), max(p2, H / tot), max(p3, (e + n + H) / tot)
print("(C) largest (first two parts)/|||a||| = %.3f (text: <= 1), (Hilbert part)/|||a||| = %.3f (text: <= 1.2), sum = %.3f" % (p1, p2, p3))
