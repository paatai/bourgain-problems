# P306, d = 2: do the deviations of e_bad_position.txt that are still visible at l = 10^6 go to the sampling error for larger l?
# Same configurations and test vectors, new sample points, l = 10^5, ..., 10^9.  Uses the functions of c_rwm_d2.py.
# Reported: largest |empirical - Proposition 5| (complex modulus) over the five test vectors.
import sys
src = open('c_rwm_d2.py').read(); src = src[:src.index('WORST = {}')]; src = src.replace("for l in (300, 1000, 5000):", "for l in (5000,):")
exec(src)
rng = np.random.default_rng(306306)
def dev(l, Y, c, X):
    V = [psi(l, shift(X, z, l), Y, c) for z in Z]; P5 = prop5(X, Y, c, Z, [t for t, _ in TESTS]); w = 0
    for (tt, nm), p in zip(TESTS, P5):
        w = max(w, abs((np.exp(1j*sum(a*v for a, v in zip(tt, V)))-p).mean()))
    return w
def circ(phis): return np.array([[np.cos(a), np.sin(a), 0.0] for a in phis])
n = 300000; L = (10**5, 10**6, 10**7, 10**8, 10**9)
print("l = 10^5, ..., 10^9;  n = %d points, root mean square sampling error of one complex mean <= %.4f" % (n, 1/sqrt(n)))
for nm, Y in (("equal pair, delta = 0.05", circ([0, .05])), ("antipodal pair, delta = 0.05", circ([0, pi-.05])), ("3 poles on a great circle 0, 0.1, 1.1", circ([0, .1, 1.1])),
              ("3 poles on a great circle, 60 deg", circ([0, pi/3, 2*pi/3])), ("orthogonal frame", np.eye(3))):
    c = np.full(len(Y), 1/sqrt(len(Y))); X = band(n, np.array([0, 0, 1.0]), .05)
    print("  %-38s band |x_3|<0.05   %s" % (nm, ' '.join("%.4f" % dev(l, Y, c, X) for l in L))); sys.stdout.flush()
Y = poles(100); c = np.full(100, .1); X = cap(n, [.6, -.5, .3], .15)
print("  %-38s %s   %s" % ("Corollary 3, N = 100", "cap r = 0.15    ", ' '.join("%.4f" % dev(l, Y, c, X) for l in L)))
print("total %.0f s" % (time.time()-T0))
