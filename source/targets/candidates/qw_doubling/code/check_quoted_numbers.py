"""Spot checks of numbers quoted in SCOUT.md:
(1) Abel means R(r) = sum r^{2n} a_n^dag a_n for C_G^4 (slow convergence);
(2) the tensor-product Fourier walk (displacements (1,1),(1,-1),(-1,1),(-1,-1) in the order of
    D(k1) (x) D(k2), D(k) = diag(e^{-ik}, e^{ik})): spectrum of R and the R-invariance of the
    two-dimensional family psi_F = (a, b, a, -b);
(3) which assignments of the Fourier basis to (E,N,W,S) double: compared with the rule "the Fourier
    indices of opposite directions differ by 2"."""
import sys, os, itertools
import numpy as np
from qwR import *


def relabel(C, pi):
    """same convention as run_relabeled_fourier.py: Fourier index i goes to direction pi[i] (0=E,1=N,2=W,3=S)."""
    P = np.zeros((4, 4))
    for i, j in enumerate(pi):
        P[j, i] = 1
    return P @ C @ P.T

M = int(sys.argv[1]) if len(sys.argv) > 1 else 1024
WORK = "/agent/work/qw_doubling"

path = os.path.join(WORK, "a_CG4_M1024.npy")
if os.path.exists(path):
    a = np.load(path)
    for r in [0.99, 0.995, 0.998, 0.999]:
        print("C_G^4 Abel r=%.3f: eig R(r) =" % r, np.round(eig_R(R_abel(a, r)), 4))
    print("C_G^4 partial sum N=%d: eig R_N =" % (a.shape[0] - 1), np.round(eig_R(R_partial(a)[-1]), 7))

V_tp = np.array([[1, 1], [1, -1], [-1, 1], [-1, -1]])
mu = moments(CF4, V_tp, M=M)
a = first_return(mu)
RN = R_partial(a)
R = 0.5 * (RN[-1] + RN[-1].conj().T)
R2 = 0.5 * (RN[(M - 1) // 2] + RN[(M - 1) // 2].conj().T)
print("tensor-product Fourier walk, M=%d: eig R_N =" % M, np.round(eig_R(R), 6),
      " drift N/2->N %.1e" % np.abs(eig_R(R) - eig_R(R2)).max())
B = np.array([[1, 0], [0, 1], [1, 0], [0, -1]], dtype=complex) / np.sqrt(2)
Pi = B @ B.conj().T
print("  ||(I-Pi) R Pi|| for psi_F = span{(1,0,1,0),(0,1,0,-1)}: %.2e" % np.linalg.norm((np.eye(4) - Pi) @ R @ Pi, 2))
print("  eig of R on psi_F:", np.round(np.sort(np.linalg.eigvalsh(B.conj().T @ R @ B))[::-1], 6))
Bc = np.array([[1, 0], [0, 1], [-1, 0], [0, 1]], dtype=complex) / np.sqrt(2)
print("  eig of R on its complement:", np.round(np.sort(np.linalg.eigvalsh(Bc.conj().T @ R @ Bc))[::-1], 6))

agree, ndoubled = 0, 0
for pi in itertools.permutations(range(4)):
    ev = eig_R(R_partial(first_return(moments(relabel(CF4, list(pi)), SQUARE, M=128)))[-1])
    doubled = np.diff(np.sort(ev)).min() < 1e-9
    idx = {direction: i for i, direction in enumerate(pi)}
    rule = abs(idx[0] - idx[2]) == 2
    ndoubled += doubled
    agree += doubled == rule
print("Fourier relabelings (M=128): %d of 24 doubled; rule 'opposite directions get indices differing by 2' "
      "agrees for %d of 24" % (ndoubled, agree))
