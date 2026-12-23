# Audit of Theorem G: size of L_0 and of the largest action, conditions "for L >= L_0" in double logarithms (m = 0..60); the same method as audit7b/paramsF.py, with the constants of 13.2.
# kap_2 from (P5) in the form "linear forms" (iv): s = 1/4, b = 2M+5, M = 2J+2; the constants C = c*kap_2 and kap_0 are guesses (two choices), so the output is an order of magnitude only.
import math
def LL0(p, b, d, c, k0):
    P0 = (p + 1) * (p + 2); b0 = P0 + 4; MM = 100 * p**2 * P0; J = 5 * MM; M = 2 * J + 2; amin = 1e4 * p * (2 * J * b0 + 2)
    k2 = d * (2 * M + 6) + 4. * (M + 2) * d; C = c * k2; la = math.log(amin) / b; a = math.exp(b * la); N = math.ceil(math.log(10 * a) / math.log(1.2)); Ns = N + 2 * J + 1
    def bad(x1):
        for m in range(61):
            x = x1 + m * la; ly = b * x
            if math.log(C) + math.log(x + 2 * la) > ly - math.log(1000 * p): return "R_{m+2}^C <= rho_m^{-1/(1000p)}"
            if math.log(C) + b * (x + 2 * la) > (1 + b) / 2 * x - math.log(10): return "rho_{m+2}^{-C} <= exp(ell_m/10)"
            if m >= 1:
                T = 0.
                for q in range(1, m + 1):
                    X = x1 + q * la; ls = b * X - math.log(80 * Ns * (m - q + 1)**2); s = math.exp(min(ls, 700)); f = lambda t: p * math.log(1 + t) + p * (p + 1) * (2 * math.log(t) + (d + 1) * X + 1e-9) - s * t
                    g = max(f(1), f(2), f(max(1, 2 * p * (p + 2) / s)))
                    if g > 0: T += math.exp(min(700, d * (X + math.log(3)))) * 2 * g
                if T > 0 and math.log(T) > b / 2 * x: return "L_m <= exp(R_m^{beta/2})"
                if math.log(MM) + ly < math.log(k0) + math.log(2 * math.log(16 * Ns * (m + 1)**2) + C * (x + la) + math.exp(min(700, b / 2 * x))): return "KAM smallness"
        return None
    x = 5.; last = None
    while True:
        r = bad(x)
        if r is None: return J, a, la, k2, x, last
        last = r; x *= 1.01
print("p  d beta  c  kap_0 |     J   A^beta  log10 A   kap_2 | log10 L_0 | largest action rho_1 = 10^(-10^y), y = | last condition to become true")
for p in (1, 2, 3):
    for d, b in ((1, .25), (1, .5), (1, .75), (3, .5)):
        for c, k0 in ((3, 1e3), (100, 1e6)):
            J, a, la, k2, x, last = LL0(p, b, d, c, k0); L10 = math.log(10)
            print("%d  %d %.2f %3d %.0e | %6d %.2e %6.1f  %.1e | %7.1f | %6.1f | %s" % (p, d, b, c, k0, J, a, la / L10, k2, x / L10, (b * (x + la) - math.log(L10)) / L10, last), flush=True)
