#!/usr/bin/env python3
"""KILLER item (b): row/flag switching (STATUS.md Step E).

Flags A in {123,124,134} (indices 1..4 = x1,y2,y3,y4).  Flag A=(1,i,j), k = remaining index,
special plane: (adj(M_A) u_A)_1 = 0 with M_A = L[A,A], u_A = L[A,k].
Claims: (1) (adj(M_A)u_A)_1 = +-mu_{A,{2,3,4}};  (2) (mu_{134,234},mu_{124,234},mu_{123,234})
= +-(adj L)_{2..4,1};  (3) for nonsingular L all three vanish iff a2=a3=a4=0.
Tests: symbolic identities; exhaustive search over integer Gram boxes; real configurations.
"""
import itertools, sys, math, random
import numpy as np
import sympy as sp

def symbolic():
    lam, a2, a3, a4, g23, g24, g34 = sp.symbols('lam a2 a3 a4 g23 g24 g34')
    L = sp.Matrix([[lam, -a2, -a3, -a4], [-a2, 2*a2, g23, g24], [-a3, g23, 2*a3, g34], [-a4, g24, g34, 2*a4]])
    adjL = L.adjugate()
    out = []
    for A in [(0, 1, 2), (0, 1, 3), (0, 2, 3)]:
        k = [t for t in range(4) if t not in A][0]
        M = L.extract(list(A), list(A)); u = L.extract(list(A), [k])
        lhs = sp.expand((M.adjugate() * u)[0])
        mu = sp.expand(L.extract(list(A), [1, 2, 3]).det())
        # which entry of adj(L) e_1 ?  the row index of adj(L)[:,0] that is +-mu
        ent = [sp.expand(adjL[r, 0]) for r in range(1, 4)]
        out.append((A, sp.simplify(lhs - mu) == 0 or sp.simplify(lhs + mu) == 0,
                    [r + 2 for r in range(3) if sp.simplify(ent[r] - mu) == 0 or sp.simplify(ent[r] + mu) == 0]))
    # all three vanish & det != 0  =>  a's = 0 : solve adj(L)e1 entries 2..4 = 0 together with L nonsingular
    return out

def exhaustive(lam, amax, gmax):
    """count integer (a2,a3,a4,G) with L positive definite, by number of vanishing mu's."""
    hist = {0: 0, 1: 0, 2: 0, 3: 0}
    ex2 = []
    rng = range(-gmax, gmax + 1)
    for a2, a3, a4 in itertools.product(range(0, amax + 1), repeat=3):
        for g23, g24, g34 in itertools.product(rng, rng, rng):
            G = np.array([[2*a2, g23, g24], [g23, 2*a3, g34], [g24, g34, 2*a4]], dtype=object)
            # positive definiteness of L <=> leading minors > 0
            L = [[lam, -a2, -a3, -a4], [-a2, 2*a2, g23, g24], [-a3, g23, 2*a3, g34], [-a4, g24, g34, 2*a4]]
            d1 = lam
            d2 = lam*2*a2 - a2*a2
            if d2 <= 0: continue
            M3 = sp.Matrix(L).extract([0, 1, 2], [0, 1, 2]).det() if False else None
            d3 = (lam*(4*a2*a3 - g23*g23) - (-a2)*(-a2*2*a3 - g23*(-a3)) + (-a3)*(-a2*g23 - 2*a2*(-a3)))
            if d3 <= 0: continue
            d4 = int(sp.Matrix(L).det()) if False else det4(L)
            if d4 <= 0: continue
            mus = [det3([[L[r][c] for c in (1, 2, 3)] for r in A]) for A in [(0, 2, 3), (0, 1, 3), (0, 1, 2)]]
            nz = sum(1 for m in mus if m == 0)
            hist[nz] += 1
            if nz == 2 and len(ex2) < 5:
                ex2.append((a2, a3, a4, g23, g24, g34, mus))
    return hist, ex2

def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
            + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))

def det4(L):
    s = 0
    for c in range(4):
        sub = [[L[r][k] for k in range(4) if k != c] for r in range(1, 4)]
        s += (-1)**c * L[0][c] * det3(sub)
    return s

def exhaustive_fast(lam, amax, gmax):
    """vectorised version over the G box for each (a2,a3,a4)."""
    hist = np.zeros(4, dtype=np.int64)
    g = np.arange(-gmax, gmax + 1, dtype=object)
    G23, G24, G34 = [t.ravel() for t in np.meshgrid(g, g, g, indexing='ij')]
    examples = []
    for a2, a3, a4 in itertools.product(range(0, amax + 1), repeat=3):
        # Gram of y's positive definite is necessary for L p.d. (and sufficient for lam large)
        d2y = 4*a2*a3 - G23*G23
        d3y = (2*a2*(4*a3*a4 - G34*G34) - G23*(G23*2*a4 - G34*G24) + G24*(G23*G34 - 2*a3*G24))
        ok = (2*a2 > 0) & (d2y > 0) & (d3y > 0)
        if not ok.any(): continue
        idx = np.nonzero(ok)[0]
        for t in idx:
            L = [[lam, -a2, -a3, -a4], [-a2, 2*a2, G23[t], G24[t]], [-a3, G23[t], 2*a3, G34[t]], [-a4, G24[t], G34[t], 2*a4]]
            if det4(L) <= 0: continue
            mus = [det3([[L[r][c] for c in (1, 2, 3)] for r in A]) for A in [(0, 2, 3), (0, 1, 3), (0, 1, 2)]]
            nz = sum(1 for m in mus if m == 0)
            hist[nz] += 1
            if nz >= 2 and len(examples) < 6:
                examples.append(((a2, a3, a4, int(G23[t]), int(G24[t]), int(G34[t])), mus))
    return hist, examples

if __name__ == '__main__':
    print("symbolic (flag, (adj M u)_1 = +-mu_{A,234}, rows of adj(L)e1 equal to +-mu):")
    for r in symbolic():
        print("   ", r)
    for lam in [97, 10**4 + 7, 10**8]:
        h, ex = exhaustive_fast(lam, 4, 8)
        print(f"lam={lam}: positive-definite L in box a<=4,|G|<=8: #with 0/1/2/3 vanishing mu's = {list(h)}; examples with >=2: {ex[:3]}")
