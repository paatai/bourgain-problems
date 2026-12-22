# Referee's check of Proposition 5 (P306), d = 2, for few poles in bad position, and of the one entry of c_rwm_d2.txt
# that is more than 4 standard errors off (l = 10^5, N = 100, cap r = 0.15).  Uses the functions of c_rwm_d2.py.
# Reported: largest |empirical - Proposition 5| over the five test vectors; it must go to the sampling error as l grows.
import re, sys
src = open('c_rwm_d2.py').read(); src = src[:src.index('WORST = {}')]
exec(src)                                                  # zon, psi, frame, shift, cap, band, prop5, TESTS, Z, gauss
def dev(l, Y, c, X):
    V = [psi(l, shift(X, z, l), Y, c) for z in Z]; P5 = prop5(X, Y, c, Z, [t for t, _ in TESTS]); w = 0; g = 0; se = 0
    for (tt, nm), p in zip(TESTS, P5):
        e = np.exp(1j*sum(a*v for a, v in zip(tt, V))); d = (e-p).mean(); w = max(w, abs(d)); se = max(se, np.std(e.real-p)/sqrt(len(X)))
        g = max(g, abs(p.mean()-gauss(tt)))
    return w, se, g
def circ(phis): return np.array([[np.cos(a), np.sin(a), 0.0] for a in phis])
n = 300000
conf = [("equal pair, delta = 0.05", circ([0, .05])), ("antipodal pair, delta = 0.05", circ([0, pi-.05])),
        ("3 poles on a great circle 0, 0.1, 1.1", circ([0, .1, 1.1])), ("3 poles on a great circle, 60 deg", circ([0, pi/3, 2*pi/3])),
        ("orthogonal frame", np.eye(3)), ("5 poles on a great circle", circ([0, .3, .9, 1.7, 2.5]))]
print("\nfew poles in bad position: sup over 5 tests of |emp - prop5|; se = standard error; (last column: |prop5 - Gauss|, not small, N is small)")
for nm, Y in conf:
    N = len(Y); c = np.full(N, 1/sqrt(N)); nor = np.array([0, 0, 1.0])
    for lab, X in (("whole sphere", cap(n, [0, 0, 1], pi)), ("band |x_3|<0.05 (the great circle)", band(n, nor, .05))):
        r = [dev(l, Y, c, X) for l in (1000, 10000, 100000, 1000000)]
        print("  %-38s %-36s l=10^3..10^6: %s  se %.4f  prop5-Gauss %.3f" % (nm, lab, ' '.join("%.4f" % a[0] for a in r), r[0][1], r[-1][2])); sys.stdout.flush()
print("\nCorollary 3 with N = 100, cap r = 0.15 about (.6,-.5,.3): is the deviation systematic?")
Y = poles(100); c = np.full(100, .1); X = cap(n, [.6, -.5, .3], .15)
for l in (1000, 10000, 100000, 1000000, 10000000):
    a = dev(l, Y, c, X); print("  l = %8d: %.4f (se %.4f)   prop5-Gauss %.4f" % (l, a[0], a[1], a[2])); sys.stdout.flush()
print("total %.0f s" % (time.time()-T0))
