"""Independent numerical test of Lemma P1 of PCP-PARTIAL.md (sha256 f603d6e4...).

Every inequality of steps (1)-(3) is tested on random vectors and on vectors
that are improved by a local search (maximizing the ratio left side / right
side). The test can only refute, not prove. All scalars are real.

Spaces F of dimension D: l_1^D, l_inf^D, l_2^D and the quotient-type norm
max(|x|_2 / sqrt(D) * c, |x|_inf) with the unit vectors as Auerbach basis
(for all four norms the unit vectors and the coordinate functionals have norm 1).
"""
import sys
import numpy as np

rng = np.random.default_rng(20261222)


def nF(kind, x):
    """norm of F along the last axis"""
    if kind == "l1":
        return np.abs(x).sum(-1)
    if kind == "linf":
        return np.abs(x).max(-1)
    if kind == "l2":
        return np.sqrt((x ** 2).sum(-1))
    if kind == "mix":
        return np.maximum(np.abs(x).max(-1), np.abs(x[..., ::2]).sum(-1) / 1.0 * 0.5 + 0.5 * np.abs(x[..., ::2]).max(-1))
    raise ValueError(kind)


def alpha(p):
    return min((p - 1) / 2, p / 8)


def sums(a, n):
    """list over j of the arrays (a_I), I in D_j, shape (2^j, D)"""
    out = [None] * (n + 1)
    out[n] = a
    for j in range(n - 1, -1, -1):
        b = out[j + 1]
        out[j] = b[0::2] + b[1::2]
    return out


def Nnorm(a, n, p, kind):
    if p == 1:
        return nF(kind, a).sum()
    s = sums(a, n)
    al = alpha(p)
    return sum(2 ** (j * al) * (nF(kind, s[j]) ** p).sum() for j in range(n + 1)) ** (1 / p)


def Hnorm(a, n):
    s = sums(a, n)
    return np.sqrt(sum(2 ** (j / 2) * (s[j] ** 2).sum() for j in range(n + 1)))


def constants(p):
    if p == 1:
        return dict(c=1.0, c1=1.0, c2=1.0)
    al = alpha(p)
    c = (1 / (1 - 2 ** (al + 1 - p))) ** (1 / p)
    c1 = 1 + 1 / (1 - 2 ** (-al / p))
    c2 = (2 ** al / (2 ** al - 1)) ** (1 / p)
    return dict(c=c, c1=c1, c2=c2)


def T(a, k):
    b = np.zeros_like(a)
    b[:k] = a[:k]
    return b


def ratios(a, n, D, p, kind, k, m):
    """all ratios (left side)/(claimed right side); each must be <= 1"""
    C = constants(p)
    N_a, H_a = Nnorm(a, n, p, kind), Hnorm(a, n)
    E_a = N_a + H_a / D
    Ta = T(a, k)
    out = {}
    out["N(Ta)<=c'N(a)"] = Nnorm(Ta, n, p, kind) / (C["c1"] * N_a)
    out["H(Ta)<=8H(a)"] = Hnorm(Ta, n) / (8 * H_a)
    v = np.zeros(D)
    kk = max(k, 1) - 1
    v[:m] = a[kk, :m]
    d = np.zeros_like(a)
    d[kk] = v
    nv = nF(kind, v)
    out["|v|<=D^.5 2^(-n/4) H(a)"] = nv / (D ** 0.5 * 2 ** (-n / 4) * H_a)
    al = alpha(p) if p > 1 else 0.0
    if nv > 0:
        out["N(dv)<=c'' 2^(n al/p)|v|"] = Nnorm(d, n, p, kind) / (C["c2"] * 2 ** (n * al / p) * nv)
    out["H(dv)<=2H(a)"] = Hnorm(d, n) / (2 * H_a)
    out["|Pa|<=N(a)"] = nF(kind, a.sum(0)) / N_a
    return out


def local_search(n, D, p, kind, key, k, m, steps):
    N = 2 ** n
    best = None
    for start in range(3):
        if start == 0:
            a = rng.standard_normal((N, D))
        elif start == 1:
            a = np.zeros((N, D))
            a[max(k - 1, 0)] = rng.standard_normal(D)
            if k < N:
                a[k] = -a[max(k - 1, 0)]
        else:
            # telescoping example: mass before k is cancelled after k on all scales
            a = np.zeros((N, D))
            x = rng.standard_normal(D)
            a[:k] = x / max(k, 1)
            a[k:] = -x / max(N - k, 1)
        a = a + 1e-6 * rng.standard_normal((N, D))
        val = ratios(a, n, D, p, kind, k, m).get(key, 0.0)
        size = 0.5
        for it in range(steps):
            j = rng.integers(0, n + 1)
            I = rng.integers(0, 2 ** j)
            L = 2 ** (n - j)
            b = a.copy()
            b[I * L:(I + 1) * L] += size * rng.standard_normal(D) * np.abs(a).max() * (1.0 / L if rng.random() < .5 else 1.0)
            w = ratios(b, n, D, p, kind, k, m).get(key, 0.0)
            if w > val:
                a, val = b, w
            elif it % 100 == 99:
                size *= 0.9
        if best is None or val > best:
            best = val
    return best


def check_J(n, D, p, kind):
    N = 2 ** n
    C = constants(p)
    worst = 0.0
    for _ in range(200):
        x = rng.standard_normal(D) * (rng.random(D) < rng.random())
        if not x.any():
            continue
        Jx = np.tile(x / N, (N, 1))
        worst = max(worst, Nnorm(Jx, n, p, kind) / (C["c"] * nF(kind, x)),
                    Hnorm(Jx, n) / (2 * D ** 0.5 * nF(kind, x)))
    return worst


def main():
    keys = ["N(Ta)<=c'N(a)", "H(Ta)<=8H(a)", "|v|<=D^.5 2^(-n/4) H(a)",
            "N(dv)<=c'' 2^(n al/p)|v|", "H(dv)<=2H(a)", "|Pa|<=N(a)"]
    overall = {k: 0.0 for k in keys}
    worstJ = 0.0
    for p in (1, 1.1, 1.5, 2, 3, 6):
        for kind in ("l1", "linf", "l2", "mix"):
            for (n, D) in ((4, 2), (6, 3), (7, 5)):
                N = 2 ** n
                worstJ = max(worstJ, check_J(n, D, p, kind))
                for _ in range(60):
                    a = rng.standard_normal((N, D)) * (rng.random((N, 1)) < rng.random())
                    a += 1e-9
                    k = int(rng.integers(1, N + 1))
                    m = int(rng.integers(1, D + 1))
                    for key, v in ratios(a, n, D, p, kind, k, m).items():
                        overall[key] = max(overall[key], v)
                if n <= 6:
                    for key in keys[:3] + keys[4:5]:
                        k = int(rng.choice([N // 2, N // 2 - 1, N // 3, N - 1, 2 * N // 3]))
                        m = int(rng.integers(1, D + 1))
                        overall[key] = max(overall[key], local_search(n, D, p, kind, key, k, m, 400))
    print("largest ratio (left side)/(right side); a value > 1 would refute the text")
    for key in keys:
        print("  %-28s %.4f" % (key, overall[key]))
    print("  %-28s %.4f" % ("|J| (both parts)", worstJ))
    ok = all(v <= 1 + 1e-9 for v in overall.values()) and worstJ <= 1 + 1e-9
    print("RESULT:", "no contradiction" if ok else "CONTRADICTION")

    # the whole operator R_{k,m} on E for the smallest n with 2^(n/8) >= c'' D^(3/2)
    print("\nfull partial sums R_{k,m} on E, D = 2 and n as in the text (n large), p = 1:")
    D = 2
    n = int(np.ceil(8 * np.log2(D ** 1.5)))
    N = 2 ** n
    w = 0.0
    for kind in ("l1", "linf", "l2"):
        for t in range(120):
            a = rng.standard_normal((N, D)) * (rng.random((N, 1)) < 2.0 ** (-rng.integers(0, n + 1)))
            if t % 3 == 0:
                k0 = int(rng.integers(1, N))
                a[k0 - 1] += 50 * rng.standard_normal(D)
            else:
                k0 = int(rng.integers(1, N + 1))
            if not a.any():
                continue
            m = int(rng.integers(1, D + 1))
            R = T(a, k0 - 1)
            R[k0 - 1, :m] = a[k0 - 1, :m]
            w = max(w, (Nnorm(R, n, 1, kind) + Hnorm(R, n) / D) / (Nnorm(a, n, 1, kind) + Hnorm(a, n) / D))
    print("  n = %d, N = %d, largest |R a|/|a| = %.4f (text: <= max(c',8)+3 = 11)" % (n, N, w))


if __name__ == "__main__":
    main()
    sys.stdout.flush()
