# Exact bookkeeping of the powers in R0 and R5 (rational arithmetic, small parameter nu); the claims are the limits nu -> 0.
from fractions import Fraction as F
nu = F(1, 10 ** 9); one = F(1)
def r0(m, d):
    hs = (3 + nu, 2 + nu)                               # h_* = h (hu)^(2+nu) as powers of (h,u)
    kap = 1 + 2 * nu                                    # kap = u^(1+2nu)
    minor = [(1 + nu) * m * hs[0], (1 + nu) * m * (hs[1] + kap * (m - 1))]
    assert kap * (1 - nu) >= 1                          # Lemma 6 with C h^-nu kap^(1-nu) <= C h^-nu u
    s = 1 / (1 + minor[1])
    u_L = d * m + (d + 1) * nu                          # u_L = L^(-u_L) up to a small power
    tau = d * m + (d + 1) * minor[0] + u_L * minor[1]
    betaA = max((m + minor[0]) * s, max(m, 2) * (1 + nu))
    return s, tau, minor
def r5(m, d):
    # (b): n^2 (n h_*)^a = u with a -> 1/2;  n^m pi^(1-nu) = u;  del_0 = (h_* pi)^(1+nu); probability n^m eta/del_0 = n^A u^-B eta
    a = F(1, 2) - nu
    hs = (-1 - 2 / a, 1 / a); pi = (-m / (1 - nu), 1 / (1 - nu)); de = [(1 + nu) * (x + y) for x, y in zip(hs, pi)]
    A = m - de[0]; B = de[1]
    # (a): a = 2/5, nu = 1/2, del_0 = (h_* pi)^(3/2)
    a = F(2, 5); hs2 = (-1 - 2 / a, 1 / a); pi2 = (-2 * m, 2); de2 = [F(3, 2) * (x + y) for x, y in zip(hs2, pi2)]
    return 1 / (1 + B), A, d * A, hs2, m - de2[0], de2[1]
for m in range(1, 13):
    for d in (1, 2, 3, 4):
        s, tau, mi = r0(m, d)
        assert abs(1 / s - (m * m + m + 1)) < 1e-5 and abs(tau - (d * m ** 3 + d * m * m + (4 * d + 3) * m)) < 1e-3 and abs(mi[0] - 3 * m) < 1e-6
        s5, A, loss, hs2, A2, B2 = r5(m, d)
        assert abs(s5 - F(1, 4)) < 1e-6 and abs(A - (2 * m + 5)) < 1e-5 and abs(loss - d * (2 * m + 5)) < 1e-4
        assert hs2 == (-6, F(5, 2)) and A2 == 4 * m + 9 and B2 == F(27, 4) and B2 <= 7
print('R0: s -> 1/(m^2+m+1), tau_* -> d m^3 + d m^2 + (4d+3) m, minor -> (h^3 u^(m+1))^m : all right for m <= 12, d <= 4')
print('R5(b): s -> 1/4, probability n^(2m+5) u^-3 eta, loss d(2m+5); R5(a): h_* = n^-6 u^(5/2), n^(4m+9) u^(-27/4) eta : all right')
for m, d in ((2, 1), (4, 3), (4, 1)): print(f'm={m}, d={d}: R0: 1/s = {float(1 / r0(m, d)[0]):.6f}, tau_* = {float(r0(m, d)[1]):.5f};  R5: loss {float(r5(m, d)[2]):.5f}')
