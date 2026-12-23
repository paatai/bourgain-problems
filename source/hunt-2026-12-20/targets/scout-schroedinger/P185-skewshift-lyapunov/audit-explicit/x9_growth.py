# original operator: growth per cell - s^2/4 at heights 0, tau, 2 tau, tau from (7.7) with beta measured from exact cell matrices
import sys, time; sys.argv = ['x']
src = open('x6_cell.py').read().split('# h+rho')[0]; exec(src)
def grow(q, p, eps, kf, A, tau, x, N, seed):
    o = subprocess.run([here, 'grow', str(q), str(p), repr(eps), repr(kf), str(A), repr(tau), repr(x), str(N), str(seed)], capture_output=True, text=True).stdout.split()
    return [float(t) for t in o]
if __name__ == '__main__':
    t0 = time.time(); G0 = np.arange(40000) * 2 * pi / 40000
    print('allowed at 0: [-3.88, 1.397]. Step 1: s^2/4 + m(tau) + 2 tau. (7.12): .01 + 2 log(2 cosh 2tau) + (2/pi) s sinh 2tau')
    print(' q p    A     E      s     eps      X   beta  tau  | growth(0) (err) | growth(tau) (err)  Step1   Step2+2tau | growth(2tau) (err)  (7.12)')
    for q, p, kf, A, X, N in ((1,0,.137,70,.3,24), (1,0,.23,70,.3,24), (2,1,.3,70,.3,20), (2,1,.13,70,.2,14), (3,1,.2,70,.3,20), (3,2,.225,70,.3,20), (4,3,.15,70,.3,12), (4,1,.27,70,.3,16),
                              (5,2,.23,70,.3,16), (6,1,.19,70,.3,14), (7,3,.245,70,.3,16), (1,0,.21,100,.3,14), (2,1,.28,100,.3,12), (3,1,.24,100,.3,12), (1,0,.22,140,.4,8), (5,1,.24,140,.4,8)):
        s = A / (2 * sin(2 * pi * kf)); eps = (X / s**2)**2 / q; dat = []
        for x in (.31415, .77):
            K0 = -int(q * x + (q - 1) * p / 2); dat.append(data(q, p, eps, kf, A, 0.0, x, K0))
        s = dat[0][0]; c = lambda b: sum(np.sum((np.exp(d[2]) - np.exp(pred(s, d[1], 0.0, b)))**2) for d in dat)
        b = min(np.linspace(0, 2 * pi, 721), key=c); tb = tauchoice(s, b)[1]
        g = [grow(q, p, eps, kf, A, t, .4242, N, 5) for t in (0.0, tb, 2 * tb)]; m = np.mean(pred(s, G0, tb, b)); B = s * np.sinh(tb)
        print('%2d %d %5.0f %7.3f %7.3f %.2e %.2f %.3f %.3f | %+.3f (%.3f) | %+.3f (%.3f) %+.3f  %+.3f | %+.3f (%.3f) %+.3f   %.0f s' % (q, p, A, 2 * cos(2 * pi * kf), s, eps, X, b, tb, g[0][4], g[0][5], g[1][4], g[1][5], m + 2 * tb, 2 * B / pi + tb - .50125 / B, g[2][4], g[2][5], .01 + 2 * np.log(2 * np.cosh(2 * tb)) + 2 / pi * s * np.sinh(2 * tb), time.time() - t0)); sys.stdout.flush()
