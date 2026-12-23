#!/usr/bin/env python3
"""Final inequality of Proposition 5, tested directly by linear programming on truncated groups.

G = {-1,1}^N, Gamma = subsets of {0..N-1} (bit masks), B = Gamma \\ Lambda given by a predicate.
norm(a, xs) = || sum a_j Q(e_{x_j}) ||_{L^1/L^1_Lambda} = min { ||f||_1 : f^(x_j) = a_j, f^ = 0 on B \\ {x_j} }.
Because of 5.1(b) of the audited text the value for the truncated group is the value in the infinite group,
if Lambda is replaced by its trace on the finite subgroup.
"""
import sys, time, itertools
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack


def hadamard(N):
    H = np.array([[1.0]])
    for _ in range(N):
        H = np.block([[H, H], [H, -H]])
    return H


def norm(N, B, xs, a, H):
    n = 2 ** N
    rhs = np.array([dict(zip(xs, a)).get(g, 0.0) for g in B])
    A = csr_matrix(H[B] / n)
    r = linprog(np.ones(2 * n) / n, A_eq=hstack([A, -A]), b_eq=rhs, bounds=(0, None), method="highs")
    assert r.status == 0, r.message
    return r.fun


def bit(*idx):
    m = 0
    for i in idx:
        m |= 1 << i
    return m


def table(name, member, seq, Ns, count):
    """member(mask, N) -> bool ; seq(N) -> list of x_j ; the norm for a = all ones and the max over all signs (or random)"""
    print(name)
    for N in Ns:
        H = hadamard(N)
        B = [g for g in range(2 ** N) if member(g, N)]
        xs = seq(N)
        assert all(x in set(B) for x in xs) and len(set(xs)) == len(xs)
        t = time.time()
        vals = []
        m = len(xs)
        rng = np.random.default_rng(1)
        signs = [np.ones(m)]
        if m > 1:
            signs += [np.array(s, float) for s in itertools.product((1, -1), repeat=m)][1:] if 2 ** m <= count else \
                     [rng.choice((-1.0, 1.0), m) for _ in range(count - 1)]
        for s in signs[:count]:
            vals.append(norm(N, B, xs, s, H))
        print(f"   N={N}  |B|={len(B)}  number of x_j={m}   a=1: {vals[0]:.4f}   max over {len(vals)} sign choices: "
              f"{max(vals):.4f}   ({time.time()-t:.1f} s)")
        sys.stdout.flush()


pc = lambda g: bin(g).count("1")

if __name__ == "__main__":
    # 1. B = {|A| = 2}; good sequence: disjoint pairs (p = q+q, top rank); bad sequence: r_0 r_j (lower rank)
    table("1a. B={|A|=2}, x_j = disjoint pairs [chosen by Prop. 3; bound M=6]", lambda g, N: pc(g) == 2,
          lambda N: [bit(2 * j, 2 * j + 1) for j in range(N // 2)], [2, 4, 6, 8, 10], 4)
    table("1b. B={|A|=2}, x_j = r_0 r_j [not the sequence of Prop. 3, but r_0*prod(1+a_j r_j) works too]", lambda g, N: pc(g) == 2,
          lambda N: [bit(0, j) for j in range(1, N)], [2, 3, 4, 5, 6, 7, 8, 9], 4)
    # 2. B = {|A| in {1,2}}
    table("2a. B={|A| in {1,2}}, x_j = disjoint pairs", lambda g, N: pc(g) in (1, 2),
          lambda N: [bit(2 * j, 2 * j + 1) for j in range(N // 2)], [2, 4, 6, 8], 4)
    table("2b. B={|A| in {1,2}}, x_j = r_j [not the sequence of Prop. 3: q+q in [B]]", lambda g, N: pc(g) in (1, 2),
          lambda N: [bit(j) for j in range(N)], [2, 3, 4, 5, 6, 7, 8, 9], 4)
    # 3. B = A u {y+a_j}: A = {bit 0 not set}, y = bit 0, a_j = r_j.    C = A, kappa of norm 1, M = 6
    table("3. B=A u {y+a_j}, x_j = y+a_j [correction C=A]", lambda g, N: (g & 1) == 0 or pc(g) == 2,
          lambda N: [bit(0, j) for j in range(1, N)], [3, 4, 5, 6, 7, 8, 9], 4)
    # 4. B = {odd |A|} minus {|A|=1}: Lambda = {even} u {|A|=1};  p in C\B: Lambda is not quasi-Cohen, no c_0 expected from p
    table("4. B={|A| odd, >=3}, x_j = disjoint triples [here p in C\\B, Lambda not quasi-Cohen: growth is allowed]",
          lambda g, N: pc(g) % 2 == 1 and pc(g) >= 3,
          lambda N: [bit(3 * j, 3 * j + 1, 3 * j + 2) for j in range(N // 3)], [3, 6, 9], 4)
    # negative controls: growth must be visible
    table("N1. NEGATIVE CONTROL: B={|A| != 1} (Lambda = Rademacher functions, not quasi-Cohen), x_j = disjoint pairs",
          lambda g, N: pc(g) != 1, lambda N: [bit(2 * j, 2 * j + 1) for j in range(N // 2)], [2, 4, 6, 8, 10], 4)
    table("N2. NEGATIVE CONTROL: B={|A|=2}, x = ALL elements of B, random signs", lambda g, N: pc(g) == 2,
          lambda N: [g for g in range(2 ** N) if pc(g) == 2], [3, 4, 5, 6, 7, 8, 9], 12)
    # 5. union of two "subgroups" type: Gamma = F_2^(a) + F_2^(b), B = {(x,0)} u {(0,y)}, blocks A_k = <r_{2k}, r_{2k+1}>
    def inblock(g, N):
        return any((g & ~(3 << (2 * k))) == 0 for k in range(N // 2))
    table("5. B=union of the blocks A_k (order 4), x_j = r_{2j}", inblock, lambda N: [bit(2 * j) for j in range(N // 2)],
          [2, 4, 6, 8, 10], 4)
