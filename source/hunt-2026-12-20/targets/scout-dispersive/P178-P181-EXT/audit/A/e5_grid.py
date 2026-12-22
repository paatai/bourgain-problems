# Auditor A, extension, test 5.  Grid test for tests 3 and 4: N = 3 and N = 5, the same example with 8, 16, 32 points per eps.
# Comparison values for one straight vortex (auditor B, c_radial.txt, read after my first verdict): int V = 1.570796, int|Ju| = 3.141592, int|grad|u||^2 = 1.75358, al = 1, .5, .25, .1: 3.837, 6.735, 12.6, 31.1.
import numpy as np
src = open('e4_axisNd.py').read().split("for N_ in (3, 4, 5, 6):")[0]
exec(src)
for N_ in (3, 5):
    om = vol(N_-2)
    for m in (8, 16, 32):
        f0 = None
        for eps in (0.08, 0.02, 0.005, 0.0025):
            E, V, Mo, J, W, S, f0, info, B, lay = run(eps, N_, m=m, f0=f0)
        print(f"N {N_} eps {eps} points per eps {m:2d} grid {info} | int V/om {V/om:7.4f} int|Ju|/om {J/om:7.4f} int|grad|u||^2/om {Mo/om:7.4f} | al = 1, .5, .25, .1: "
              + " ".join(f"{W[i]/om:7.3f}" for i in (3, 2, 1, 0)) + f" | int|Ju|/(pi om) {J/(np.pi*om):7.5f} t {time.time()-t0:4.0f}", flush=True)
