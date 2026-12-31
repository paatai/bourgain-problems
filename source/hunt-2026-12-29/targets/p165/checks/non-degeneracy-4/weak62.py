# Side remark in F1: suppose Lemma 6.2 held only with L6^(-4/3) in the block kappa ~ L6 (and L6^(-3/2) below). Exponents of M, c5 = c'' = 0.
from fractions import Fraction as Fr
c1 = Fr(1, 1000); L = 2 - 2*c1; weak = -Fr(4, 3)*L; target = -3 + 4*c1; ref = -Fr(3, 2)*L
def show(name, e): print('%-78s %8.4f  %s' % (name, float(e), 'ok' if e <= target else 'NOT ENOUGH'))
print('target -3+4c1 = %.4f,  L6^(-3/2) = %.4f' % (float(target), float(ref)))
# balance: L6^-1 * min(j0^(1/2), (j0 L6)^-1) is largest for j0 = L6^(-2/3)
j = -Fr(2, 3)*L; assert j/2 == -(j + L) and -L + j/2 == weak
# T1, kappa ~ L6; norms on balls: |s_k|_X <= k^(1/2) L6^(-4/3), |Z_k|_X <= (R/M)^(1/2) k^(-1/2), |zeta_mu|_X <= (mu M)^(-1/2), mu >= M
k = L
show('mu=M, wave of w ~ kappa: |s|_L2(ball M) |Z zeta|_L2 kappa^(-1/2)', Fr(1, 2) + weak - k/2)
show('mu=M, Z_k ~ kappa: |Z_k|_L2 |s zeta|_L2 by (2.2)', -k/2 + (-k/2 + k/2 + weak))
for mu in (Fr(1), Fr(3, 2), L):
    if mu < L:
        show('mu=%.2f, wave of w ~ kappa: kappa^(-1/2) |s zeta|_L2 (2.2) |Z|_L2(ball mu)' % float(mu), -k/2 + (weak - (mu + 1)/2) + (mu - 1)/2)
        show('mu=%.2f, Z_k ~ kappa: |Z_k zeta|_L2 (2.2) |s|_L2(ball kappa)' % float(mu), (-k/2 - Fr(1, 2) - (mu + 1)/2) + k/2 + weak)
    show('mu=%.2f ~ kappa or below: |s Z_k|_L2 (2.2 or L4 L4) |zeta|_L2' % float(mu), (weak + (k - 1)/2) - (mu + 1)/2 if mu == L else (weak + (k - 1)/2) - (mu + 1)/2 - k/2)
show('the grouping of the text for mu ~ kappa: L4 L4 L2', k/2 + weak - (k + 1)/2 + (k - 1)/2)
# two factors s with sup|s| <= L6^(-1/2)
show('two factors s, mu=M', -L/2 + Fr(1, 2) + weak); show('two factors s, mu>=M+', -L - 1)
print('7.3, f_k, kappa ~ L6: %.4f, stated -7/4, H = -3/2-c' % float(k/2 + k/2 + weak + (k - 1)/2 - (k + 1)/2), ' = -5/3+2c1/3:', k + weak - 1 == -Fr(5, 3) + Fr(2, 3)*c1)
