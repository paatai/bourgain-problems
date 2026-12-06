import numpy as np, time, sys, json
from qwR import *
M = int(sys.argv[1]); ntrial = int(sys.argv[2]); seed = int(sys.argv[3])
rng = np.random.default_rng(seed)
res = {"square": [], "tri": []}
for lat, V, d in [("square", SQUARE, 4), ("tri", TRI, 3)]:
    for t in range(ntrial):
        C = haar_unitary(d, rng)
        mu = moments(C, V, M=M)
        a = first_return(mu)
        Rc = R_partial(a)
        evN = eig_R(Rc[M-1]); evH = eig_R(Rc[(M-1)//2])
        gaps = np.diff(evN[::-1])
        res[lat].append({"coin": [[ [z.real, z.imag] for z in row] for row in C],
                         "eig_N": evN.tolist(), "eig_N2": evH.tolist(), "min_gap": float(gaps.min())})
        print(lat, t, np.array2string(evN, precision=5), " min gap %.2e" % gaps.min(),
              " drift(N/2->N) %.1e" % np.abs(evN-evH).max(), flush=True)
json.dump(res, open("/agent/work/qw_doubling/random_M%d_seed%d.json" % (M, seed), "w"))
