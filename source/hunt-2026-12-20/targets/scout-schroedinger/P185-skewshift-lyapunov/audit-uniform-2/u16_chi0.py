# chi_0 from its definition in the printed paper (5.3): sum_{r<q} e(p r (r-q)/(2q) - j r/q) = sqrt(q) e^{i b_j}, b_{j+h} + b_{j-h} - 2 b_j = chi_0 mod 2 pi for all j. Compared with -2 pi c, c = r h/q, p r = h mod q.
import cmath, math
def b(p, q, j):
    z = sum(cmath.exp(2j * math.pi * (((p * r * (r - q)) % (2 * q)) / (2 * q) - ((j * r) % q) / q)) for r in range(q)); assert abs(abs(z) - math.sqrt(q)) < 1e-6 * math.sqrt(q); return cmath.phase(z)
for p, q, h in ((0, 1, 0), (8, 13, 5), (89, 144, 60), (377, 610, 251), (10946, 17711, int(.42 * 17711))):
    v = [((b(p, q, j + h) + b(p, q, j - h) - 2 * b(p, q, j)) / (2 * math.pi)) % 1 for j in (0, 1, 3)]; r = h * pow(p, -1, q) % q if q > 1 else 0
    print("%d/%d, h = %d: chi_0/(2 pi) mod 1 = %s; -c mod 1 = %.6f" % (p, q, h, ", ".join("%.6f" % x for x in v), (-r * h / q) % 1))
