"""KILLER: factor det|_V over Q for unperturbed octonion-restriction spaces (own Fano table, kv2), n = 5, 6, 7.
Observed pattern: det|_V = +-(form of degree 8 - n) * (|c|^2)^(n - 4), so these structured (N)-spaces of the critical
dimension are never Bertini-generic (non-reduced), whether or not they are generated."""
import sympy as sp
import kv2_own_constructions as k2

c = sp.symbols("c0:8")
cases = [([0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5], "n=6 non-generated U=W"),
         ([0, 1, 2, 3, 4, 5], [0, 1, 3, 4, 5, 6], "n=6 generated"),
         ([0, 1, 2, 3, 4], [0, 1, 2, 3, 5], "n=5 generated (kv2 pair)"),
         ([0, 1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6, 7], "n=7 hyperplanes (never generated)")]
for I, J, lab in cases:
    n = len(I)
    L = k2.system(k2.coord_basis(I), k2.coord_basis(J))
    M = sum((c[s] * L[s] for s in range(8)), sp.zeros(n, n))
    f = sp.expand(M.det(method="berkowitz"))
    fl = sp.factor_list(f)
    print(lab, ": det|_V =", fl[0], "*", " * ".join(f"({sp.factor(g)})^{e}" for g, e in fl[1]))
