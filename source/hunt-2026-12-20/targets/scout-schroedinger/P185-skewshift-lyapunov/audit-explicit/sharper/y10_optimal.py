# Remark rem:next, optimality of A^(-5/2): F(s,beta) = sum_k J_2k(2ks) cos(k beta)/k.  Is sqrt(s) max_beta |F| bounded below?  And max_beta |F| >= (pi/4)|J_2(2s)| ?
import numpy as np, time
from scipy.special import jv
t0 = time.time(); K = 400; k = np.arange(1, K + 1); nb = 2048; rows = []
for s in np.concatenate([np.arange(15, 60, .02), np.arange(60, 400, .37)]):
    c = jv(2 * k, 2 * k * s) / k; a = np.zeros(nb); a[1:K + 1] = c; F = np.fft.fft(a).real      # F(beta_j) = sum c_k cos(k beta_j)
    rows.append((s, np.sqrt(s) * np.abs(F).max(), np.sqrt(s) * np.pi / 4 * abs(jv(2, 2 * s)), abs(np.cos(2 * s - 5 * np.pi / 4))))
r = np.array(rows); tail = 2 * 1.48 / 2.6124 / np.sqrt(K)      # sum over k > K of k^(-3/2) is at most 2 K^(-1/2); constant 1/sqrt(pi)
tail = 1.003 * 2 / np.sqrt(np.pi * K); print('%d values of s in [15, 400), terms k <= %d, tail times sqrt(s) at most %.3f' % (len(r), K, tail))
print('sqrt(s) max|F|: min %.3f, max %.3f (all s)' % (r[:, 1].min(), r[:, 1].max()))
m = r[:, 3] >= .5; print('sqrt(s) max|F|: min %.3f for |cos(2s - 5pi/4)| >= 1/2;  (pi/4) sqrt(s) |J_2(2s)| there: min %.3f (limit (pi/4)/(2 sqrt(pi)) = %.3f)' % (r[m, 1].min(), r[m, 2].min(), np.sqrt(np.pi) / 8))
print('min of max|F| - (pi/4)|J_2(2s)| times sqrt(s): %.3f (must be >= -tail)' % (r[:, 1] - r[:, 2]).min()); print('done, %.0f s' % (time.time() - t0))
