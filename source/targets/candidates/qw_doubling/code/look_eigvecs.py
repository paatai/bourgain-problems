import numpy as np
from qwR import *
np.set_printoptions(precision=4, suppress=True, linewidth=150)
for name, V in [("CG4", SQUARE), ("CF4", SQUARE), ("CG3", TRI), ("C03", TRI), ("CF3", TRI)]:
    a = np.load("/agent/work/qw_doubling/a_%s_M1024.npy" % name)
    R = R_partial(a)[-1]
    R = 0.5*(R+R.conj().T)
    w, X = np.linalg.eigh(R)
    print("=== ", name)
    print("R =\n", R)
    print("eigs", w)
    for i in range(len(w)):
        v = X[:, i]; v = v/ v[np.argmax(abs(v))]
        print("  ev %.6f  vec" % w[i], v)
    # also the 'left' operator R' = sum a a^dag
    Rp = np.einsum("nij,nkj->ik", a, a.conj())
    print("eigs of R' = sum a a^dag:", np.linalg.eigvalsh(0.5*(Rp+Rp.conj().T)))
