# Audit 2 of P218 (CONSTRUCTOR2.md): size of the exponents that the proof gives (integers and logarithms only).
# S = smallest integer with S^d/8 - q >= P_0 = 1, q = m(2+2 d (rS)^{d-1}); L_0 = rS; n_0 = d(L_0-1); 1/a = max(4^d, 8d+4);
# h_{i+1} = h_i (h_i u)^{1/a}  gives  h_* = h^A u^(A-1) >= (hu)^{beta_1}, beta_1 = A = (1+1/a)^{n_0};  beta_0 = max(2 m beta_1 + m, 2m(m-1));  s = 1/(3 beta_0+1) in Theorem B, 1/(m+3+2 beta_0) in Theorem A;
# tau_* = A_2 + 1, A_2 = dm + (d+1) beta_0 + 3 beta_0 A_1, A_1 = dm + (d+1)/2 + 1.
from math import log10, ceil
from fractions import Fraction as Fr
def data(m, d, P0=1):
    r0 = -(-(m + 1) // 2); r = 2 * r0 + 1; S = 1
    while Fr(S ** d, 8) - m * (2 + 2 * d * (r * S) ** (d - 1)) < P0: S += 1
    L0 = r * S; n0 = d * (L0 - 1); ia = max(4 ** d, 8 * d + 4)
    lb1 = n0 * log10(1 + ia); lb0 = max(log10(2 * m) + lb1, log10(2 * m * (m - 1) + 1))
    A1 = d * m + (d + 1) / 2 + 1
    return r0, r, S, L0, n0, ia, lb1, lb0, log10(3) + lb0, log10(3 * A1 + d + 1) + lb0
print(' m d | r_0  r     S     L_0     n_0  1/a | log10 beta_1  log10 beta_0  log10(1/s)  log10 tau_*')
for d in (1, 2, 3):
    for m in (1, 2, 3, 4, 6):
        r0, r, S, L0, n0, ia, b1, b0, s, t = data(m, d)
        print('%2d %d | %2d %3d %6d %7d %7d %4d | %12.0f %13.0f %11.0f %12.0f' % (m, d, r0, r, S, L0, n0, ia, b1, b0, s, t))
# exact check of the recursion h_* >= (hu)^{beta_1} for small cases, in exponents: h = t^x, u = t^y (0<t<1)
for ia in (12, 20):
    for n in range(0, 6):
        for x in (0, 1, 3):
            for y in (0, 1, 2):
                h = Fr(x)
                for _ in range(n): h = h * (1 + ia) + y * ia
                assert h == x * (1 + ia) ** n + y * ((1 + ia) ** n - 1) and h <= (1 + ia) ** n * (x + y)
print('recursion for h_*: formula and h_* >= (hu)^{beta_1} correct in all test cases')
