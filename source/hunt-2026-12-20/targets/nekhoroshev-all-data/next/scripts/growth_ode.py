"""Sanity check for GROWTH.md, Proposition 6 (floating point; not used in the proof).
Reduced system (2.3) with mu = 1, RK4; nu = 1 (general data) or nu = 2 (even or odd data).
Table: at the time t the ratios  <j^2>/(32 t^2)  (proved >= 1 for t <= t_* = J/80)  and, at t_*,  <j>/(J/200) (proved >= 1);
<.> is the mean with the weights |z_j|^2/eta^2."""
import numpy as np


def rhs(a, J, nu):
    B, C, D, z = a[:J], a[J:2 * J], a[2 * J:3 * J], a[3 * J:]
    I = np.abs(a) ** 2
    p1 = nu * I.sum()
    d = (-6 * p1 * (I - 1) + 4 * (I ** 2 - 1)) * a          # a common phase factor is removed
    y = z[1:] * np.conj(z[:-1])
    d[:J] += 6 * y * D ** 2 * np.conj(C)
    d[J:2 * J] += 6 * y * D ** 2 * np.conj(B)
    d[2 * J:3 * J] += 12 * np.conj(y) * B * C * np.conj(D)
    G = B * C * np.conj(D) ** 2
    d[3 * J + 1:] += 6 * G * z[:-1]
    d[3 * J:-1] += 6 * np.conj(G) * z[1:]
    return -1j * d


def run(J, nu, eta, tmax, dt, nout):
    a = np.ones(4 * J + 1, complex)
    a[3 * J:] = 0
    a[3 * J] = eta
    n = (int(tmax / dt) // nout + 1) * nout
    dt = tmax / n
    j = np.arange(J + 1)
    for s in range(n + 1):
        if s and s % (n // nout) == 0:
            I = np.abs(a[3 * J:]) ** 2 / eta ** 2
            T = np.cumsum((I * eta ** 2)[::-1])[::-1][1:]
            cons = max(np.abs(np.abs(a[:J]) ** 2 + T - 1).max(), np.abs(np.abs(a[2 * J:3 * J]) ** 2 - 2 * T - 1).max())
            yield s * dt, (j * I).sum(), (j * j * I).sum(), I[-1], cons
        k1 = rhs(a, J, nu); k2 = rhs(a + dt / 2 * k1, J, nu); k3 = rhs(a + dt / 2 * k2, J, nu); k4 = rhs(a + dt * k3, J, nu)
        a = a + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


print("A. The situation of Proposition 6: eta = 1/(40 J), 0 < t <= t_* = J/80")
for J in (5, 10, 20, 40, 80):
    for nu in (1, 2):
        res = list(run(J, nu, 1 / (40 * J), J / 80, 1e-4, 20))
        print(f"  J={J:2d} nu={nu}: min <j^2>/(32 t^2) = {min(x2/(32*t*t) for t,x1,x2,_,_ in res):.3f};  at t_*: <j>/(J/200) = {res[-1][1]/(J/200):.2f}, "
              f"|z_J|^2/eta^2 = {res[-1][3]:.1e}, error in (2.5) = {max(r[4] for r in res):.1e}", flush=True)
print("B. Longer times and larger eta (outside the range of the proof), t = J/12")
for J, c in ((40, 1e-3), (80, 1e-3), (80, 1e-2), (80, 1e-1), (80, 1.0)):
    t, x1, x2, last, cons = list(run(J, 1, c ** 0.5 / J, J / 12, 1e-4, 1))[-1]
    print(f"  J={J} J^2 eta^2={c:g}: <j> = {x1:.1f} of {J}, <j^2>/(32 t^2) = {x2/(32*t*t):.3f}, error in (2.5) = {cons:.1e}", flush=True)
