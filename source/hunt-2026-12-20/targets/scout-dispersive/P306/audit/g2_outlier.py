# P306, d = 3: is the largest entry of g_rwm_d3.txt (N = 100, l = 10^6, whole sphere, .0069) a sampling fluctuation?  Same poles, two new samples, each with 4 times as many points.
import numpy as np
src = open('g_rwm_d3.py').read(); src = src[:src.index("n = 120000")]; exec(src)
rng = np.random.default_rng(3063)
def poles_of_run(N_target):                                            # reproduce the random stream of g_rwm_d3.py up to the choice of the N = 100 poles
    n = 120000
    for N in (10, 100):
        Y = whole(N)
        if N == N_target: return Y
        nrm = np.linalg.svd(Y[:3])[2][3]; whole(n); region(n, lambda x: x@Y[0] > np.cos(.35)); region(n, lambda x: x@Y[1] < -np.cos(.35)); region(n, lambda x: abs(x@nrm) < .03)
Y = poles_of_run(100); c = np.full(100, .1)
for seed in (1, 2):
    rng = np.random.default_rng(seed); n = 480000; X = whole(n); p = prop5(X, Y, c, Z, tests).mean(1)
    for lam in (100001, 1000001, 3000001):
        P = [psi(lam, shift(X, z, lam), Y, c) for z in Z]; d = [np.mean(np.exp(1j*sum(a*q for a, q in zip(t, P))))-pp for t, pp in zip(tests, p)]
        print("seed %d l=%d: |emp-prop5| for the 5 tests: %s   (rms sampling error of a complex mean: %.4f)" % (seed, lam-1, ' '.join("%.4f" % abs(v) for v in d), 1/sqrt(n)), flush=True)
