import numpy as np, time
from qwR import *
rng = np.random.default_rng(1)
for name, C, V in [("CG4", CG4, SQUARE), ("CF4", CF4, SQUARE), ("CG3", CG3, TRI), ("C03", C03, TRI),
                   ("haar4", haar_unitary(4, rng), SQUARE), ("haar3", haar_unitary(3, rng), TRI)]:
    N = 40
    t = time.time()
    a_dir = absorbed_walk(C, V, N)
    mu = moments(C, V, M=64, N=N)
    a1 = first_return(mu, newton=False)
    a2 = first_return(mu, newton=True)
    print(name, "mu0-I", np.abs(mu[0]-np.eye(C.shape[0])).max(),
          "|a_dir - a_rec|", np.abs(a_dir[1:]-a1[1:]).max(), "|newton-rec|", np.abs(a1-a2).max(),
          "time %.2f" % (time.time()-t))
