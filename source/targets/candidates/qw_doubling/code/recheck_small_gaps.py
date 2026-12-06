import numpy as np, json
from qwR import *
res = json.load(open("/agent/work/qw_doubling/random_M256_seed7.json"))
for lat, V in [("square", SQUARE), ("tri", TRI)]:
    items = sorted(enumerate(res[lat]), key=lambda t: t[1]["min_gap"])[:4]
    for idx, it in items:
        C = np.array([[complex(*z) for z in row] for row in it["coin"]])
        out = []
        for M in [256, 512, 1024]:
            a = first_return(moments(C, V, M=M))
            ev = eig_R(R_partial(a)[-1])
            out.append((M, ev, np.diff(ev[::-1]).min()))
        print(lat, idx, "  ".join("M=%d gap=%.5f" % (M, g) for M, ev, g in out), " eig(M=1024)=", np.round(out[-1][1], 5))
