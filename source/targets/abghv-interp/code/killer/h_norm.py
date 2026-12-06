"""KILLER check (c): uniform bound of ||h||_{L^1(dt)} as gamma -> 0 (beta = 1).

Rigorous bound (from ABGHV Sublemma 1 proof, p. 549): f_a := -pi cot(t/2) L_a(t) >= 0, even, with
  (1/2pi) int |f_a| dt = 2 int_0^inf (1/x) log|(x+A)/(x-A)| dx/(1+x^2) <= 2 int_0^inf (1/y) log|(y+1)/(y-1)| dy = pi^2,
and h = (f_gamma - f_beta)/pi^2, so ||h||_{L^1(dt)} <= (2pi*pi^2 + 2pi*pi^2)/pi^2 = 4 pi.
"""
import mpmath as mp

mp.mp.dps = 25


def L(a, x):
    num = mp.sin((x - a) / 2)
    if num == 0:
        return mp.mpf(0)  # measure-zero node exactly at the log singularity
    return mp.log(abs(num / mp.sin((x + a) / 2)))


def h(x, gam, bet):
    if x == 0:
        return (2 / mp.pi) * (mp.cot(gam / 2) - mp.cot(bet / 2))
    return -(1 / mp.pi) * mp.cot(x / 2) * (L(gam, x) - L(bet, x))


def hnorm(gam, bet=mp.mpf(1)):
    # breakpoints: singularities, a log grid, and sign changes of h
    pts = {mp.mpf(0), gam, bet, mp.pi}
    x = gam / 64
    while x < mp.pi:
        pts.add(x)
        x *= mp.mpf(2) ** 0.25
    pts = sorted(p for p in pts if 0 <= p <= mp.pi)
    # refine sign changes
    extra = []
    for p, q in zip(pts[:-1], pts[1:]):
        if p in (gam, bet) or q in (gam, bet) or p == 0:
            continue
        hp, hq = h(p, gam, bet), h(q, gam, bet)
        if hp * hq < 0:
            extra.append(mp.findroot(lambda z: h(z, gam, bet), (p, q), solver='anderson', verify=False))
    pts = sorted(set(pts) | set(extra))
    val = mp.quad(lambda z: abs(h(z, gam, bet)), pts)
    return 2 * val, extra


if __name__ == "__main__":
    print("check: int_0^inf (1/y) log|(y+1)/(y-1)| dy =", mp.quad(lambda y: mp.log(abs((y + 1) / (y - 1))) / y, [0, 1, mp.inf]),
          " pi^2/2 =", mp.pi ** 2 / 2)
    print("rigorous bound 4*pi =", 4 * mp.pi, "  4*pi - 2 =", 4 * mp.pi - 2)
    print(" J   gamma=2^-J        ||h||_1      zeros of h on (0,pi)")
    for J in [1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 40, 60, 80, 120]:
        gam = mp.mpf(2) ** (-J)
        v, z = hnorm(gam)
        print(f"{J:3d}  {mp.nstr(gam, 6):>14s}  {mp.nstr(v, 12):>16s}   {[mp.nstr(zz, 5) for zz in z]}")
