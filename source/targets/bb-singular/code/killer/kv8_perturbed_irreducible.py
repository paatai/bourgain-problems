"""KILLER: are the perturbed certificate spaces (bb_certify_standalone.py, n = 5, 6, 7) Bertini-generic, i.e. is
det|_V absolutely irreducible and reduced?  Test: a rational 3-dim W inside V with f|_W a smooth plane curve
(Groebner basis of the partials, as in kv3).  Contrast: unperturbed octonion restrictions have
det|_V = +-(form of degree 8 - n) * (|c|^2)^(n - 4) (kv7, n = 5, 6, 7), far from generic.
"""
import os
import random
import sys

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import bb_certify_standalone as bb  # noqa: E402
from kv3_bertini_tests import det_form, smooth_projective  # noqa: E402

cap = []
orig = bb.singular_system


def grab(Lm, n, rr, label):
    cap.append(Lm)
    return orig(Lm, n, rr, label)


bb.singular_system = grab
bb.perturbed_restriction(bb.omul, 8, [0, 1, 2, 3, 4], [3, 4, 5, 6, 7], 5)
bb.perturbed_restriction(bb.omul, 8, [0, 1, 2, 3, 4, 5], [2, 3, 4, 5, 6, 7], 6)
bb.perturbed_restriction(bb.omul, 8, [0, 1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6, 7], 7)
bb.singular_system = orig

rnd = random.Random(8)
s = sp.symbols("s0:3")
for Lm in cap:
    n = len(Lm[0])
    Ls = [sp.Matrix([[sp.Rational(v.numerator, v.denominator) for v in row] for row in M]) for M in Lm]
    found = False
    for attempt in range(4):
        coeffs = [[rnd.randint(-2, 2) for _ in range(8)] for _ in range(3)]
        if sp.Matrix(coeffs).rank() < 3:
            continue
        Wb = [sum((cc * B for cc, B in zip(row, Ls)), sp.zeros(n, n)) for row in coeffs]
        f = det_form(Wb, s)
        if f != 0 and smooth_projective(f, s):
            found = True
            break
    print(f"n={n}: perturbed certificate space has a smooth plane section (det|_V absolutely irreducible and "
          f"reduced): {found}")
