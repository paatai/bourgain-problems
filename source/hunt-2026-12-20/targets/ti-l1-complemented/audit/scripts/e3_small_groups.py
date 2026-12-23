"""Item E for Theorem 4, Lemma 2.2, Proposition 2.1 and Examples 2.3: ALL subsets A (containing 0) of all abelian groups
of order <= 9.

theta(A) = min{||Phi||_inf : Phi^ = 1 on A},   qc(A) = min{||mu||_1 : mu^ >= 1 on A, mu^ = 0 off A}.
Groups of exponent 2: exact rational simplex. Other groups: complex moduli are replaced by the maximum of
Re(exp(-i phi) z) over K = 48 directions, so the LP value v satisfies  v <= true value <= v / cos(pi/K)  (0.22 percent).

Checks: (1) |A|^{1/2} <= theta(A) <= |A| with theta(A) = |A| iff A is a coset; (2) |A| <= qc(A) theta(A) (Prop. 2.1);
(3) qc(A) = 1 iff A is a coset, and the smallest qc(A) over non-cosets, to be compared with the bound 1 + 1/18 proved in
AUDIT.md; (4) qc(A x B) = qc(A) qc(B) and theta(A x B) <= theta(A) theta(B).
"""
import itertools
import random
from fractions import Fraction as Fr
from math import cos, pi, prod

import numpy as np
from scipy.optimize import linprog

from lp_tools import exact_qc

K = 48
SLACK = 1 / cos(pi / K)


def table(H):
    pts = list(itertools.product(*[range(n) for n in H]))
    M = np.array([[np.exp(2j * pi * sum(a * b / n for a, b, n in zip(g, x, H))) for x in pts] for g in pts])
    return pts, M


def is_coset(A, H):
    A = set(A)
    sub = lambda a, b, c: tuple((x - y + z) % n for x, y, z, n in zip(a, b, c, H))
    return all(sub(a, b, c) in A for a in A for b in A for c in A)


def dirs():
    return [np.exp(-2j * pi * k / K) for k in range(K)]


def qc_complex(M, inA):
    n = M.shape[0]
    # variables: Re mu (n), Im mu (n), s (n)
    C = np.conj(M)
    Aub, bub = [], []
    for w in dirs():
        Aub.append(np.hstack([np.diag([w.real] * n), np.diag([-w.imag] * n), -np.eye(n)]))
        bub.append(np.zeros(n))
    re = lambda rows: np.hstack([rows.real, -rows.imag, np.zeros((len(rows), n))])
    im = lambda rows: np.hstack([rows.imag, rows.real, np.zeros((len(rows), n))])
    Aub.append(-re(C[inA]))
    bub.append(-np.ones(inA.sum()))
    Aeq = np.vstack([re(C[~inA]), im(C[~inA]), im(C[inA])])
    r = linprog(np.r_[np.zeros(2 * n), np.ones(n)], A_ub=np.vstack(Aub), b_ub=np.concatenate(bub), A_eq=Aeq,
                b_eq=np.zeros(len(Aeq)), bounds=[(None, None)] * (2 * n) + [(0, None)] * n, method="highs")
    assert r.status == 0
    return r.fun


def theta_complex(M, inA):
    n = M.shape[0]
    # variables: free coefficients off A (Re, Im), and t; Phi = sum_A gamma + sum_{off} c_g gamma
    off = np.where(~inA)[0]
    base = M[inA].sum(axis=0)
    m = len(off)
    Aub, bub = [], []
    for w in dirs():
        rows = (w * M[off]).T if m else np.zeros((n, 0))
        Aub.append(np.hstack([rows.real, -rows.imag, -np.ones((n, 1))]))
        bub.append(-(w * base).real)
    r = linprog(np.r_[np.zeros(2 * m), 1.0], A_ub=np.vstack(Aub), b_ub=np.concatenate(bub),
                bounds=[(None, None)] * (2 * m) + [(0, None)], method="highs")
    assert r.status == 0
    return r.fun


def main():
    groups = [(2,), (3,), (4,), (2, 2), (5,), (6,), (7,), (8,), (2, 4), (2, 2, 2), (9,), (3, 3)]
    glob = {}
    store = {}
    for H in groups:
        pts, M = table(H)
        n = len(pts)
        mn, arg, cnt = None, None, 0
        for r in range(1, n + 1):
            for rest in itertools.combinations(range(1, n), r - 1):
                idx = (0,) + rest
                A = [pts[i] for i in idx]
                inA = np.zeros(n, bool)
                inA[list(idx)] = True
                q, th = qc_complex(M, inA), theta_complex(M, inA)
                if set(H) == {2}:
                    rows = {i: [Fr(int(round(v.real))) for v in M[i]] for i in range(n)}
                    ex, _ = exact_qc(rows, list(idx), [i for i in range(n) if i not in idx])
                    assert abs(float(ex) - q) < 1e-7
                    q = float(ex)
                cos_ = is_coset(A, H)
                cnt += 1
                store[(H, idx)] = (q, th)
                assert th * SLACK >= len(A) ** 0.5 - 1e-7 and th <= len(A) + 1e-7
                if cos_:
                    assert abs(th - len(A)) < 1e-6 and abs(q - 1) < 1e-6, (H, A, th, q)
                else:
                    assert th * SLACK < len(A) - 1e-3, (H, A, th)
                    assert q > 1 + 1 / 18 - 1e-9, (H, A, q)
                    if mn is None or q < mn:
                        mn, arg = q, A
                assert len(A) <= q * SLACK * th * SLACK + 1e-6
        print(f"  H={H}: {cnt} sets; min qc over non-cosets = " + (f"{mn:.4f} at {arg}" if mn else "none (all cosets)"))
        if mn:
            glob[H] = mn
    print(f"  smallest qc over all non-cosets, |H| <= 9: {min(glob.values()):.4f} (proved lower bound 1+1/18 = {1 + 1 / 18:.4f})")

    rnd = random.Random(7)
    worst = 0
    tests = 0
    pairs = [((2, 2), (2, 2)), ((3,), (3,)), ((3,), (2, 2)), ((4,), (3,)), ((5,), (3,)), ((4,), (4,)), ((7,), (3,)), ((2, 2, 2), (2, 2))]
    for H1, H2 in pairs:
        n1, n2 = prod(H1), prod(H2)
        _, M1 = table(H1)
        _, M2 = table(H2)
        M = np.kron(M1, M2)
        for _ in range(6):
            i1 = (0,) + tuple(sorted(rnd.sample(range(1, n1), rnd.randint(1, n1 - 2))))
            i2 = (0,) + tuple(sorted(rnd.sample(range(1, n2), rnd.randint(1, n2 - 2))))
            inA = np.zeros(n1 * n2, bool)
            for a in i1:
                for b in i2:
                    inA[a * n2 + b] = True
            q, th = qc_complex(M, inA), theta_complex(M, inA)
            q1, t1 = store[(H1, i1)]
            q2, t2 = store[(H2, i2)]
            worst = max(worst, abs(q / (q1 * q2) - 1))
            assert th <= t1 * t2 * SLACK ** 2 + 1e-6
            tests += 1
    print(f"  multiplicativity: {tests} random products, max |qc(AxB)/(qc(A)qc(B)) - 1| = {worst:.2e} (polygon error up to {SLACK ** 2 - 1:.1e});"
          " theta(AxB) <= theta(A) theta(B) in all of them")
    assert worst < SLACK ** 2 - 1 + 1e-6
    a = store[((2, 2), (0, 1, 2))]
    b = store[((3,), (0, 1))]
    print(f"  Examples 2.3: (Z/2)^2, A={{00,01,10}}: theta={a[1]:.4f}, qc={a[0]:.4f};  Z/3, A={{0,1}}: theta in [{b[1]:.4f},{b[1] * SLACK:.4f}], qc in [{b[0]:.4f},{b[0] * SLACK:.4f}]")


if __name__ == "__main__":
    main()
    print("DONE")
