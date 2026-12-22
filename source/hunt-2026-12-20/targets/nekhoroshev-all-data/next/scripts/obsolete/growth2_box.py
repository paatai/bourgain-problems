"""Sanity check (exact integers, not used in the proofs) of Lemma 10 and (1.2) in GROWTH-2.md at random points of the box."""
import random, math
from fractions import Fraction as Fr
rnd = random.Random(5)
bad = 0
for J, R, L in ((1, 6, 1), (3, 6, 50), (10, 6, 200), (40, 7, 1000), (200, 12, 3000), (400, 6, 10**6), (1200, 20, 10**7)):
    Th2 = 1 + Fr(6 * J, R * R)
    D = 144 * R * R * L * L
    while D * D < Th2 * (144 * R * R * L * L) ** 2:  # sqrt(D) >= 12 sqrt(Theta) R L  <=>  D^2 >= Theta^2 (144 R^2 L^2)^2
        D = math.isqrt(int(Th2 * (144 * R * R * L * L) ** 2)) + 1
    worst = 0
    for rep in range(3):
        M = [D]
        for r in range(J):
            m = M[-1]
            q = math.isqrt(D * D // (R * R * m))
            U = q if q * q * R * R * m >= D * D else q + 1
            assert (U - 1) ** 2 * R * R * m < D * D <= U * U * R * R * m
            u = U + rnd.randrange(L)
            t0 = (math.isqrt(u * u + 4 * m) - u) // 2
            t0 = max(1, t0 - 2)
            while t0 * t0 + u * t0 < m:
                t0 += 1
            assert t0 == 1 or (t0 - 1) ** 2 + u * (t0 - 1) < m
            t = t0 + rnd.randrange(L)
            al, be, g = m + u * u - t * t, m - t * t - 2 * u * t, m - t * t - u * t
            Mn = m + u * u
            assert Mn + 2 * g == m + al + be and Mn * Mn + 2 * g * g == m * m + al * al + be * be
            j = r + 1
            ok = R * max(abs(al), abs(be), abs(g)) <= 2 * D and D * D * (2 * R * R + j) <= 2 * R * R * Mn * Mn \
                and R * R * Mn * Mn <= D * D * (R * R + 6 * j)
            bad += not ok
            worst = max(worst, float(Fr(R * max(abs(al), abs(be), abs(g)), 2 * D)))
            M.append(Mn)
    print(f"J={J} R={R} L={L} D={D}: max |low|*R/(2D) = {worst:.4f}, M_J/D = {M[-1] / D:.4f} (Theta = {float(Th2) ** 0.5:.4f})")
print("violations:", bad)
