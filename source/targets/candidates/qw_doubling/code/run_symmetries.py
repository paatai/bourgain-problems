import numpy as np
from qwR import *
from symmetries import *
np.set_printoptions(precision=3, suppress=True, linewidth=160)
rng = np.random.default_rng(5)
cases = [("CG4", CG4, SQUARE), ("CF4", CF4, SQUARE), ("CG3", CG3, TRI), ("C03", C03, TRI), ("CF3", CF3, TRI),
         ("haar4", haar_unitary(4, rng), SQUARE), ("haar3", haar_unitary(3, rng), TRI)]
print("square point-group perms:", [list(p) for p in point_group_perms(SQUARE)])
print("tri point-group perms:", [list(p) for p in point_group_perms(TRI)])
for name, C, V in cases:
    syms = find_symmetries(C, V, starts=40)
    d = C.shape[0]
    kinds = {}
    for Q, anti, p, x in syms:
        kinds.setdefault((tuple(p), anti), 0); kinds[(tuple(p), anti)] += 1
    print("==", name, " #solutions found per (perm, antiunitary?):", {k: v for k, v in kinds.items()})
    dimH, mults = forced_multiplicities(syms, d)
    print("   dim of symmetric Hermitian space:", dimH, " multiplicities of random symmetric R:", mults)
    uni = [s for s in syms if not s[1]]; anti = [s for s in syms if s[1]]
    print("   using unitary syms only:", forced_multiplicities(uni, d)[1][0], "   antiunitary only:", forced_multiplicities(anti, d)[1][0] if anti else None)
