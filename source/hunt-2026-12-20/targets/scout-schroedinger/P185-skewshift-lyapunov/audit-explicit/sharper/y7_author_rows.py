# the author's measured rows (num/a30.out, a70.out, e8.out; not my runs) against the next term with the closed form of beta (own formula, see y5_beta.py)
import re, numpy as np
from scipy.special import jv, loggamma
pi = np.pi; kk = np.arange(1, 6001)
def beta(p, q, eps, t, s):                # E = 2 cos(pi t), q t = k + rho
    if (q * t) % 1 > .5: t = 1 - t
    k = int(np.floor(q * t)); rho = q * t - k; r = [r for r in range(q) if (p * r - k) % q == 0][0]; nu = s * s / (8 * pi)
    # eps as in a30.c: alpha = p/q + eps in long double, rounded to 2^-64
    al = np.longdouble(p) / q + np.longdouble(eps); a64 = int(al * np.longdouble(2)**64); et = float((np.longdouble(a64) - np.longdouble(p) / q * np.longdouble(2)**64) / np.longdouble(2)**64)
    chi = -2 * pi * ((r * k) % q) / q - 2 * pi * ((rho**2 / (q * q * et)) % 1); argb = 3 * pi / 4 + np.imag(loggamma(1j * nu)) + nu * np.log(pi * q * q * et / (2 * np.sin(2 * pi * rho)**2)); d = 2 * rho**2 * pi / (q * q * et**2) * 1e-19
    return -pi / 2 + 2 * argb - chi, rho, d
for f in ('a30.out', 'e8.out', 'a70.out'):
    P = []; M = []; Xs = []
    print(f)
    for l in open('num_frozen/' + f):
        m = re.match(r'(\d+)/(\d+) eps=(\S+) A=(\S+) t=(\S+) E=(\S+) s=(\S+) lL=([\d.]+)\(([\d.]+)\) s2/4=(\S+) diff=(\S+)', l)
        if not m: continue
        p, q, eps, A, t, se, d = int(m[1]), int(m[2]), float(m[3]), float(m[4]), float(m[5]), float(m[9]), float(m[11]); s = A / (2 * np.sin(pi * t)); b, rho, db = beta(p, q, eps, t, s)
        pr = -np.sum(jv(2 * kk, 2 * kk * s) * np.cos(kk * b) / kk); X = s * s * np.sqrt(q * eps); P.append(pr); M.append(d); Xs.append(X)
        print('  %d/%d A=%.0f t=%.2f s=%.2f X=%.2f rho=%.3f (phase error of beta from 1e-19 in alpha: %.1e) measured %+.3f (%.3f)  predicted %+.3f  bound %.3f' % (p, q, A, t, s, X, rho, db, d, se, pr, 1.5 / np.sqrt(s)))
    P, M, Xs = map(np.array, (P, M, Xs))
    for lim in (.12, .2, 9):
        j = Xs < lim
        if j.sum() > 2: print('  X < %.2f: %d rows, rms(measured) %.3f, rms(measured - predicted) %.3f, correlation %.2f' % (lim, j.sum(), np.sqrt(np.mean(M[j]**2)), np.sqrt(np.mean((M[j] - P[j])**2)), np.corrcoef(P[j], M[j])[0, 1]))
