"""KILLER: the script's own coordinate choices for n = 5, 6, 7 WITHOUT perturbation (its Cayley-Dickson omul).
Claim checked: all three are non-generated (index criterion with a*b = a XOR b), which is why the script perturbs;
a non-failing coordinate pair in the same labelling is generated without perturbation.
Exact: singular c are exact nullspace vectors of L_c xi = 0 for random integer xi; span computed exactly."""
import os
import random
import sys

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bb_certify_standalone as bb  # noqa: E402

rnd = random.Random(9)


def restriction(I, J):
    n = len(I)
    e = [[1 if k == i else 0 for k in range(8)] for i in range(8)]
    prods = [[bb.omul(e[I[a]], e[J[b]]) for b in range(n)] for a in range(n)]
    return [sp.Matrix(n, n, lambda b, a: sp.Rational(prods[a][b][s])) for s in range(8)]


def singular_span(Ls, trials=40):
    n = Ls[0].shape[0]
    rows = []
    for _ in range(trials):
        xi = sp.Matrix([rnd.randint(-3, 3) for _ in range(n)])
        if xi == sp.zeros(n, 1):
            continue
        M = sp.Matrix.hstack(*[L * xi for L in Ls])
        rows.extend(list(v.T) for v in M.nullspace())
    return sp.Matrix(rows).rank()


def xor_fails(I, J):
    Ic, Jc = sorted(set(range(8)) - set(I)), sorted(set(range(8)) - set(J))
    return any({x ^ j for j in Jc} == set(Ic) for x in range(8)) if len(Ic) == 3 else \
        (Ic[0] ^ Ic[1] == Jc[0] ^ Jc[1]) if len(Ic) == 2 else True


for I, J, lab in [(list(range(5)), list(range(3, 8)), "script n=5"),
                  (list(range(6)), list(range(2, 8)), "script n=6"),
                  (list(range(7)), list(range(1, 8)), "script n=7"),
                  (list(range(6)), [0, 1, 2, 3, 4, 6], "other n=6 pair (6^7 != 5^7)")]:
    sp_dim = singular_span(restriction(I, J))
    print(f"{lab}: I={I} J={J}: exact span of singular coefficient vectors = {sp_dim} (need 8); "
          f"index criterion predicts {'FAIL' if xor_fails(I, J) else 'generated'}")
