# is beta one constant for all cells K (needed for (7.7))? separate fit of beta for each (x,K)
import sys; sys.argv = ['x']
src = open('x6_cell.py').read().split('cases = [')[0]; exec(src)
def fit(s, G, l):
    c = lambda b: np.sum((np.exp(l) - np.exp(pred(s, G, 0.0, b)))**2)
    bs = np.linspace(0, 2 * pi, 721); v = np.array([c(b) for b in bs]); i = v.argmin(); b = bs[i]
    far = np.abs((bs - b + pi) % (2 * pi) - pi) > .7
    return b, sqrt(v[i] / len(G)), sqrt(v[far].min() / len(G))
A = 70
for q, p, kf, X in ((2, 1, .3, .2), (3, 1, .2, .2), (4, 3, .15, .3)):
    s = A / (2 * sin(2 * pi * kf)); eps = (X / s**2)**2 / q
    for x in (.31415, .77):
        K0 = -int(q * x + (q - 1) * p / 2)
        for K in (K0, K0 - 1, K0 - 2, K0 - 3):
            t, G, l, d = data(q, p, eps, kf, A, 0.0, x, K); b, r, r2 = fit(t, G, l)
            print('q=%d p=%d X=%.2f x=%.3f K=%d: beta=%.3f rms=%.3f (best rms with beta at distance >.7: %.3f)' % (q, p, X, x, K, b, r, r2)); sys.stdout.flush()
