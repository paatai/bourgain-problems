"""Spectrum of the site (or subspace) return operator R for 1D walks U(k) = diag(e^{-i k s_j}) C with
Haar-random coins, for several displacement patterns s.  Question: which 1D structures force multiplicities?"""
import sys
import numpy as np
from qwR import haar_unitary, moments_1d, first_return, R_partial, eig_R

M = int(sys.argv[1]) if len(sys.argv) > 1 else 1 << 13
ntr = int(sys.argv[2]) if len(sys.argv) > 2 else 4
rng = np.random.default_rng(5)
cases = [
    ("d=2 s=(+1,-1)", [1, -1], None),
    ("d=2 s=(+2,-1)", [2, -1], None),
    ("d=2 s=(+1, 0)", [1, 0], None),
    ("d=3 s=(+1,0,-1)", [1, 0, -1], None),
    ("d=3 s=(+1,+1,-1)", [1, 1, -1], None),
    ("d=3 s=(+2,-1,-1)", [2, -1, -1], None),
    ("d=3 s=(+1,-1,-1)", [1, -1, -1], None),
    ("d=4 s=(+1,0,0,-1)", [1, 0, 0, -1], None),
    ("d=4 s=(+1,+1,-1,-1)", [1, 1, -1, -1], None),
    ("d=4 s=(+2,+1,-1,-2)", [2, 1, -1, -2], None),
    ("d=4 s=(0,+1,0,-1) sub{0,1,3}", [0, 1, 0, -1], [0, 1, 3]),
]
for label, disp, sub in cases:
    d = len(disp)
    for t in range(ntr):
        C = haar_unitary(d, rng)
        mu = moments_1d(C, disp, M, sub)
        Rc = R_partial(first_return(mu))
        ev, evh = eig_R(Rc[-1]), eig_R(Rc[(len(Rc) - 1) // 2])
        print("%-30s coin %d  eig R = %s   min gap %.2e   drift(N/2->N) %.1e"
              % (label, t, np.round(ev, 6), np.diff(np.sort(ev)).min() if len(ev) > 1 else np.nan, np.abs(ev - evh).max()))
