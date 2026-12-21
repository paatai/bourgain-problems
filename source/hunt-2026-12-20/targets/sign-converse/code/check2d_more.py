"""Additional exact rank-2 checks on larger (non-shattered) sets; same method as check2d.py."""
from check2d import check

tests = [
    [(1, 0), (0, 1), (1, 1), (1, -1), (2, 1), (1, 2)],
    [(1, 0), (0, 1), (1, 1), (1, -1), (2, 1), (1, 2), (2, -1)],
    [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)],
    [(1, 0), (0, 1), (1, 1), (2, 2) if False else (2, 3), (3, 2), (1, -1)],
]
allok = True
for F in tests:
    okD, okG, V, cells, bound, galecells, galeV = check(F)
    allok &= okD and okG
    print(F, "n =", len(F), "|V| =", V, "(2^n =", 2 ** len(F), ") Gale:", galeV, " cells =", cells,
          "Gale:", galecells, " 4*vol =", bound, "OK" if okD and okG else "FAIL")
print("ALL OK" if allok else "FAILURE")
