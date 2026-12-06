"""AUDITOR1 independent check of the block certificate (Theorem 6.2) and its uses (Theorems A, B, D).

For E with E cap {|theta|<=r} = E_r(P) and the two-sided pair F_{gamma,beta}, gamma = r 2^-J, beta = r,
Lemma 1 gives b >= ||k||_1 / (||h||_1 + ||s-k||_1). Here we compute, independently of the constructor's code:
  * ||k||_1 = 4 log( sin(r/2) / sin(r 2^{-J-1}) )                                  (closed form)
  * ||h||_1 <= 2(pi-gamma) + 2(pi-beta)                                             (rigorous, Prop 4.1)
  * ||s-k||_1 = sum over all complementary arcs of int |cot(t/2) - mean|            (exact per arc for
    large arcs, the rigorous Lemma 5.1(b) bound for tiny arcs, a rigorous analytic tail for Cantor
    generations beyond the truncation depth)
and compare the resulting certified ratio with the analytic bounds (6.1), (6.2) and with the claims of
Theorems A, B, D. Also: exact pattern constants Theta, Theta_3 with fractions, and per-arc error bounds.
"""
import math
from fractions import Fraction

import mpmath as mp

mp.mp.dps = 40
LOG2 = math.log(2.0)
PI = math.pi


# ---------------------------------------------------------------- per-arc step errors
def err_exact_cot(A, B):
    """int_A^B |cot(t/2) - mean| dt for 0 < A < B <= pi (cot(t/2) is decreasing: one crossing)."""
    A, B = mp.mpf(A), mp.mpf(B)
    kb = 2 * mp.log(mp.sin(B / 2) / mp.sin(A / 2)) / (B - A)
    ts = 2 * mp.atan(1 / kb)
    pos = 2 * mp.log(mp.sin(ts / 2) / mp.sin(A / 2)) - kb * (ts - A)
    return 2 * pos


def err_refined_cot(A, B):
    """Rigorous upper bound of Lemma 5.1(b): (s/4)|k(B)-k(A)| + (s^3/4) max|k''|, k''(t) = cos(t/2)/(2 sin^3(t/2))."""
    s = B - A
    dk = 1 / math.tan(A / 2) - 1 / math.tan(B / 2)
    k2 = 0.5 * math.cos(A / 2) / math.sin(A / 2) ** 3
    return s / 4 * dk + s ** 3 / 4 * k2


def err_cot(A, B):
    if (B - A) / A > 1e-3:
        return float(err_exact_cot(A, B))
    return err_refined_cot(A, B)


def err_exact_inv(a, b):
    """Scale-invariant limit kernel 2/t: int_a^b |2/t - mean| dt."""
    a, b = mp.mpf(a), mp.mpf(b)
    kb = 2 * mp.log(b / a) / (b - a)
    ts = 2 / kb
    pos = 2 * mp.log(ts / a) - kb * (ts - a)
    return 2 * pos


def err_inv(a, b):
    if (b - a) / a > 1e-3:
        return float(err_exact_inv(a, b))
    s = b - a
    return s / 4 * (2 / a - 2 / b) + s ** 3 / 4 * (4 / a ** 3)


def halfrange_bound(A, B, rho):
    """Theorem 6.2 per-arc bound (b-a)^2/(rho^2 a b) written in absolute angles: sigma^2/(rho^2 A B)."""
    return (B - A) ** 2 / (rho ** 2 * A * B)


# ---------------------------------------------------------------- patterns
def gaps_grid(N):
    return [(1 + k / N, 1 + (k + 1) / N) for k in range(N)]


def gaps_cantor(delta, M):
    """All gaps of C_delta of generation 0..M (generation m: 2^m gaps of length delta*l_m)."""
    gaps, lefts, l = [], [1.0], 1.0
    for m in range(M + 1):
        new = []
        for x in lefts:
            gaps.append((x + l * (1 - delta) / 2, x + l * (1 + delta) / 2))
            new += [x, x + l * (1 + delta) / 2]
        lefts, l = new, l * (1 - delta) / 2
    return gaps


def cantor_tail_per_side(delta, M, rho):
    """Rigorous bound for the arcs of generation > M in one block, one side: sum 2^m (delta l_m)^2/(rho^2 a b), ab>=1."""
    q = (1 - delta) ** 2 / 2
    return delta ** 2 / rho ** 2 * q ** (M + 1) / (1 - q)


def theta_cantor_exact(delta, M):
    g = gaps_cantor(delta, M)
    th = sum((b - a) ** 2 / (a * b) for a, b in g)
    q = (1 - delta) ** 2 / 2
    return th, th + delta ** 2 * q ** (M + 1) / (1 - q)


def theta3_cantor(delta, M):
    g = gaps_cantor(delta, M)
    q3 = (1 - delta) ** 3 / 4
    return sum((b - a) ** 3 / a ** 3 for a, b in g) + delta ** 3 * q3 ** (M + 1) / (1 - q3)


# ---------------------------------------------------------------- certificate
def block_errors(gaps, r, jmax_exact, tail_fn=None):
    """Two-sided exact error of block j for j = 1..jmax_exact, and the scale-invariant limit."""
    errs, worst = [], 0.0
    for j in range(1, jmax_exact + 1):
        x = r * 2.0 ** (-j)
        rho = math.sin(x) / x
        e = 0.0
        for a, b in gaps:
            A, B = x * a, x * b
            ej = err_cot(A, B)
            bd = halfrange_bound(A, B, rho)
            worst = max(worst, ej / bd)
            e += ej
        if tail_fn is not None:
            e += tail_fn(rho)
        errs.append(2 * e)
    lim = 2 * sum(err_inv(a, b) for a, b in gaps)
    if tail_fn is not None:
        lim += 2 * tail_fn(1.0)
    return errs, lim, worst


def knorm(r, J):
    """4 log(sin(r/2)/sin(r 2^{-J-1})) without underflow."""
    log_y = math.log(r) - (J + 1) * LOG2
    y = math.exp(log_y)
    log_sin_y = log_y + (math.log(math.sin(y) / y) if y > 1e-8 else -y * y / 6)
    return 4 * (math.log(math.sin(r / 2)) - log_sin_y)


def certified_ratio(r, J, errs, lim):
    gamma, beta = r * 2.0 ** (-J), r
    hn = 2 * (PI - gamma) + 2 * (PI - beta)
    e = sum(errs[: min(J, len(errs))]) + max(0, J - len(errs)) * lim
    return knorm(r, J) / (hn + e)


def bound61(theta, J):
    return (4 * J * LOG2 - 0.17) / (4 * PI + 2 * theta * (J + 1 / 6))


def bound62(theta, theta3, J):
    return (4 * J * LOG2 - 0.17) / (4 * PI + theta * (J + 1 / 6) + 2 * theta3 * (J + 1 / 3))


def main():
    print("1. Pattern constants")
    for N in [1, 2, 3, 4, 8, 16, 32]:
        th = sum(Fraction(1, N * N) / ((1 + Fraction(k, N)) * (1 + Fraction(k + 1, N))) for k in range(N))
        th3 = sum(Fraction(1, N ** 3) / (1 + Fraction(k, N)) ** 3 for k in range(N))
        ok3 = th3 <= Fraction(3, 8 * N * N) + Fraction(1, N ** 3)
        print(f"   P_{N}: Theta = {th} (claimed 1/(2N) = {Fraction(1, 2 * N)}: {th == Fraction(1, 2 * N)}), "
              f"Theta_3 = {float(th3):.6g} <= 3/(8N^2)+1/N^3 = {3 / (8 * N * N) + 1 / N ** 3:.6g}: {ok3}")
    for d in [0.5, 0.4, 0.25, 0.1, 0.05]:
        M = 18 if d >= 0.1 else 16
        lo, hi = theta_cantor_exact(d, M)
        claim = 2 * d * d / (1 + 2 * d - d * d)
        tot = sum(b - a for a, b in gaps_cantor(d, M))
        print(f"   C_{d}: Theta in [{lo:.6g}, {hi:.6g}]  <= (8.1) {claim:.6g}: {hi <= claim}   "
              f"(sum of gap lengths to depth {M} = {tot:.6f}, -> 1)")

    print("\n2. Theorem A (E^(N), r = 1): certified Lemma-1 ratio vs (6.1)/(6.2), and claims")
    for N in [1, 2, 4, 8, 16]:
        gaps = gaps_grid(N)
        errs, lim, worst = block_errors(gaps, 1.0, 30)
        th = 1 / (2 * N)
        th3 = sum(N ** -3 / (1 + k / N) ** 3 for k in range(N))
        rows = []
        for J in [5, 20, 80, 160, 1000]:
            R = certified_ratio(1.0, J, errs, lim)
            b1, b2 = bound61(th, J), bound62(th, th3, J)
            rows.append(f"J={J}: cert {R:.3f} (6.1) {b1:.3f} (6.2) {b2:.3f}{'' if R >= max(b1, b2) else ' **FAIL**'}")
        print(f"   N={N}: max(exact per-arc error / Theorem-6.2 bound) = {worst:.4f}")
        print("      " + "; ".join(rows))
        print(f"      limit 4log2/e_inf = {4 * LOG2 / lim:.4f};  8N log2 = {8 * N * LOG2:.4f};  "
              f"claim 4N log2 = {4 * N * LOG2:.4f};  claim 8N log2/(1+3/2N+4/N^2) = "
              f"{8 * N * LOG2 / (1 + 1.5 / N + 4 / N ** 2):.4f};  limit of (6.1) = {2 * LOG2 / th:.4f}")

    print("\n3. Theorem B (E_delta, r = 1)")
    for d, M in [(0.5, 10), (0.25, 12), (0.1, 14)]:
        gaps = gaps_cantor(d, M)
        errs, lim, worst = block_errors(gaps, 1.0, 20, tail_fn=lambda rho, d=d, M=M: cantor_tail_per_side(d, M, rho))
        lo, th = theta_cantor_exact(d, 18)
        th3 = theta3_cantor(d, 18)
        rows = []
        for J in [10, 100, 1000, 10000]:
            R = certified_ratio(1.0, J, errs, lim)
            b1, b2 = bound61(th, J), bound62(th, th3, J)
            rows.append(f"J={J}: cert {R:.2f} (6.1) {b1:.2f} (6.2) {b2:.2f}{'' if R >= max(b1, b2) else ' **FAIL**'}")
        claim = (1 + 2 * d - d * d) * LOG2 / d ** 2
        print(f"   delta={d}: max(exact per-arc error / bound) = {worst:.4f}")
        print("      " + "; ".join(rows))
        print(f"      limit 4log2/e_inf = {4 * LOG2 / lim:.3f} = {4 * LOG2 / lim * d * d:.3f}/delta^2;  "
              f"claim (1+2d-d^2)log2/d^2 = {claim:.3f};  log2/d^2 = {LOG2 / d ** 2:.3f}")

    print("\n4. Theorem D (r = pi/n): smallest J at which the certified ratio reaches the claimed bound")
    for n in [8, 16, 40, 64]:
        N = n // 8
        gaps = gaps_grid(N)
        r = PI / n
        errs, lim, worst = block_errors(gaps, r, 30)
        claim = 4 * LOG2 * N
        J = next(J for J in range(1, 200000) if certified_ratio(r, J, errs, lim) >= claim)
        print(f"   (a) n={n}, P_N with N={N}: claim 4log2*N = {claim:.3f}; reached at J={J}; "
              f"limit {4 * LOG2 / lim:.3f}; worst per-arc ratio {worst:.4f}")
    for n, M in [(40, 10), (80, 12), (200, 14), (400, 14)]:
        d = 20 / n
        gaps = gaps_cantor(d, M)
        r = PI / n
        errs, lim, worst = block_errors(gaps, r, 20, tail_fn=lambda rho, d=d, M=M: cantor_tail_per_side(d, M, rho))
        claim = LOG2 / 400 * n * n
        J = next(J for J in range(1, 10 ** 7) if certified_ratio(r, J, errs, lim) >= claim)
        print(f"   (b) n={n}, C_delta with delta={d}: claim log2 n^2/400 = {claim:.3f}; reached at J={J}; "
              f"limit {4 * LOG2 / lim:.3f}; worst per-arc ratio {worst:.4f}")


if __name__ == "__main__":
    main()
