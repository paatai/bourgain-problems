import numpy as np, time, sys
from qwR import *
M = int(sys.argv[1]) if len(sys.argv) > 1 else 1024
paper = {"CG4": [0.6593, 0.4069, 0.4069, 0.2878], "CF4": [0.5517, 0.3882, 0.3882, 0.2880],
         "CG3": [0.8017, 0.2411, 0.2411], "C03": [0.6365, 0.6365, 0.5462], "CF3": None}
for name, C, V in [("CG4", CG4, SQUARE), ("CF4", CF4, SQUARE), ("CG3", CG3, TRI), ("C03", C03, TRI), ("CF3", CF3, TRI)]:
    t = time.time()
    mu = moments(C, V, M=M)
    a = first_return(mu)
    Rc = R_partial(a)
    out = []
    for N in [M//8, M//4, M//2, M-1]:
        out.append((N, eig_R(Rc[N])))
    print(name, "paper:", paper[name], "  time %.1fs" % (time.time()-t))
    for N, ev in out:
        print("   N=%6d  eig R_N =" % N, np.array2string(ev, precision=6))
    # Abel sums
    for r in [0.99, 0.995, 0.998]:
        print("   r=%.3f  eig R(r) =" % r, np.array2string(eig_R(R_abel(a, r)), precision=6))
    np.save("/agent/work/qw_doubling/a_%s_M%d.npy" % (name, M), a)
