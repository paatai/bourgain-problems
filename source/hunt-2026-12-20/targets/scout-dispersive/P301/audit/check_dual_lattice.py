"""P301 audit: the identification "L^2(T_Lambda) = functions with frequencies in Lambda" is false.

T_Lambda = <Lambda>/2 pi Lambda has the frequency lattice Lambda* = P_Lambda(Z^d) (Lambda primitive),
and [Lambda* : Lambda] = det(Gram matrix of Lambda) = det(Lambda)^2.
Part 1: exact check of this index for random primitive Lambda.
Part 2: the example Lambda = Z(1,1) in Z^2: the operator -Delta + <V>_Lambda on L^2(T_Lambda) splits into two
        blocks; the block with frequencies outside Lambda has another spectrum than the block in Lambda, and it
        equals, up to the constant |q|^2 = 1/2, the operator on L^2(T^2) on the frequencies (1,0) + Lambda.
"""
import random
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

import numpy as np
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

random.seed(301)


def primitive(B):
    """columns of B (d x m) span a primitive sublattice iff the gcd of the maximal minors is 1"""
    d, m = B.shape
    g = 0
    for rows in combinations(range(d), m):
        g = gcd(g, int(B.extract(list(rows), list(range(m))).det()))
    return g == 1


tried = bigger = 0
while tried < 300:
    d = random.randint(2, 5)
    m = random.randint(1, d - 1)
    B = Matrix(d, m, lambda i, j: random.randint(-2, 2))
    if B.rank() < m or not primitive(B):
        continue
    tried += 1
    G = B.T * B
    # P_Lambda k has the coordinates G^{-1} B^T k in the basis B.  Lambda* in these coordinates is spanned by the
    # columns of G^{-1} B^T.  Its index over Z^m is the index of (G * Z^m) in the lattice B^T Z^d.
    S = smith_normal_form(B.T, domain=ZZ)
    assert all(abs(S[i, i]) == 1 for i in range(m))  # B^T : Z^d -> Z^m is onto (Lambda primitive)
    index = abs(int(G.det()))                        # [Z^m : G Z^m]
    # direct count of the classes P_Lambda k mod Lambda for small examples
    if index <= 40:
        Ginv = G.inv()
        classes = set()
        for k in product(range(-3, 4), repeat=d):
            c = Ginv * B.T * Matrix(k)
            classes.add(tuple(F(int(x.p), int(x.q)) % 1 for x in c))
            if len(classes) == index:
                break
        assert len(classes) <= index
        if index <= 12:
            assert len(classes) == index
    bigger += index > 1
print("random primitive lattices: %d, with Lambda* strictly larger than Lambda: %d" % (tried, bigger))

lam = (1, 1)
k = (1, 0)
c = F(k[0] * lam[0] + k[1] * lam[1], lam[0] ** 2 + lam[1] ** 2)
P = (c * lam[0], c * lam[1])
q = (k[0] - P[0], k[1] - P[1])
print("P_Lambda(1,0) =", tuple(map(str, P)), " in Lambda:", P[0].denominator == 1, "; q =", tuple(map(str, q)),
      "|q|^2 =", q[0] ** 2 + q[1] ** 2)

rng = np.random.default_rng(301)
v = {m: complex(rng.normal(), rng.normal()) * 2.0 / m for m in range(1, 6)}  # V(x) = sum v_m e^{im(x1+x2)} + c.c.
R = 60


def block(freqs2):
    n = len(freqs2)
    A = np.zeros((n, n), complex)
    for i in range(n):
        A[i, i] = freqs2[i]
        for m, vm in v.items():
            if i + m < n:
                A[i + m, i] = vm
                A[i, i + m] = vm.conjugate()
    return np.linalg.eigvalsh(A)


inside = block([2.0 * j * j for j in range(-R, R + 1)])                     # eta = j(1,1) in Lambda
outside = block([2.0 * (j + 0.5) ** 2 for j in range(-R, R + 1)])            # eta = (j+1/2)(1,1) in Lambda* \ Lambda
torus2 = block([float((1 + j) ** 2 + j * j) for j in range(-R, R + 1)])      # k = (1+j, j) on T^2
print("lowest eigenvalues, frequencies in Lambda        :", np.round(inside[:5], 4))
print("lowest eigenvalues, frequencies in Lambda*\\Lambda:", np.round(outside[:5], 4))
print("T^2, frequencies (1,0)+Lambda, minus |q|^2       :", np.round(torus2[:5] - 0.5, 4))
assert np.allclose(torus2 - 0.5, outside)
assert np.max(np.abs(inside[:5] - outside[:5])) > 0.1  # the two blocks are not unitarily equivalent
