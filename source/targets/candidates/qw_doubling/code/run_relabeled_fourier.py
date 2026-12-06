"""The Fourier matrix with its basis assigned to directions in the tensor-product convention
(D(k1) (x) D(k2) ordering: (1,1),(1,-1),(-1,1),(-1,-1)), rewritten on the paper's square lattice (E,N,W,S):
SKJ index (0,1,2,3) -> directions (E,S,N,W).  Also every other assignment of the DFT basis to (E,N,W,S)."""
import itertools
import numpy as np
from qwR import *
from symmetries import find_symmetries, forced_multiplicities


def relabel(C, pi):
    P = np.zeros((4, 4))
    for i, j in enumerate(pi):
        P[j, i] = 1
    return P @ C @ P.T


Ct = relabel(CF4, [0, 3, 1, 2])
for M in [256, 512, 1024]:
    Rc = R_partial(first_return(moments(Ct, SQUARE, M=M)))
    ev = eig_R(Rc[-1])
    print("relabeled Fourier (E,S,N,W), M=%4d: eig R = %s  min gap %.5f  drift(N/2->N) %.1e"
          % (M, np.round(ev, 6), np.diff(np.sort(ev)).min(), np.abs(ev - eig_R(Rc[(M - 1) // 2])).max()))

print("\nall 24 assignments of the DFT basis to (E,N,W,S), M=256:")
seen = {}
for pi in itertools.permutations(range(4)):
    C = relabel(CF4, list(pi))
    ev = eig_R(R_partial(first_return(moments(C, SQUARE, M=256)))[-1])
    key = tuple(np.round(ev, 4))
    seen.setdefault(key, []).append(pi)
for key, pis in seen.items():
    syms = find_symmetries(relabel(CF4, list(pis[0])), SQUARE, starts=6)
    _, pats = forced_multiplicities(syms, 4, trials=2)
    print("   eig R = %s  (min gap %.4f)  #assignments %2d  forced pattern by symmetries %s"
          % (np.array(key), np.diff(np.sort(key)).min(), len(pis), pats[0]))
