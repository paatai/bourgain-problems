"""Exact-arithmetic sanity checks for CONSTRUCTOR.md (illustrations only; no proof depends on them).

1. Muntz distance formula (Lemma 3.5): for rational exponents, the squared L^2[0,1] distance from t^a to
   span{t^b_i} computed from Gram determinants equals (2a+1)^{-1} prod (a-b_i)^2/(a+b_i+1)^2.
2. Nikolskii constants of the two product examples (Examples 2.3): primal function and dual kernel certificates.
3. The mod-3 radial example (Example 2.4): Dirichlet kernel of {|S| = 0 mod 3} on {-1,1}^N via Krawtchouk sums,
   checked against the closed form; the resulting lower bound for the quasi-Cohen constant.
4. Finite de Finetti estimate (Lemma 3.2): |E_hypergeom[prod x_i] - (1-2j/N)^k| <= k^2/N.
5. Norm formula in the proof of Theorem 8 (Paley level sets), computed directly from the Walsh expansion.
6. Finite de Finetti estimate over F_q (Theorem 9 (ii)): |E[(-1/(q-1))^M] - eps_j^k| <= k^2/N, M hypergeometric,
   eps_j = 1 - q j/((q-1) N); for q = 3 and N <= 7 the expectation is also computed as a character sum over the orbit.
All arithmetic is in integers / rationals (fractions.Fraction); for Z/3, elements of Q(omega) are pairs (a,b) = a+b*omega.
"""
from fractions import Fraction as Fr
from itertools import product, combinations
from math import comb


def det(M):
    M = [row[:] for row in M]
    n = len(M)
    d = Fr(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return Fr(0)
        if p != c:
            M[c], M[p] = M[p], M[c]
            d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            for k in range(c, n):
                M[r][k] -= f * M[c][k]
    return d


def gram(exps):
    return [[Fr(1) / (x + y + 1) for y in exps] for x in exps]


def check_muntz():
    cases = [
        (Fr(3), [Fr(0), Fr(1), Fr(5)]),
        (Fr(2), [Fr(1), Fr(4), Fr(9), Fr(16)]),
        (Fr(7, 2), [Fr(1, 3), Fr(2), Fr(11, 5)]),
        (Fr(1), [Fr(2), Fr(4), Fr(8), Fr(16), Fr(32)]),
    ]
    ok = True
    for a, bs in cases:
        lhs = det(gram(bs + [a])) / det(gram(bs))
        rhs = Fr(1) / (2 * a + 1)
        for b in bs:
            rhs *= (a - b) ** 2 / (a + b + 1) ** 2
        print(f"  a={a}, b={[str(b) for b in bs]}: Gram ratio = {lhs}, product formula = {rhs}, equal: {lhs == rhs}")
        ok &= (lhs == rhs)
    return ok


def check_products():
    ok = True
    # A = {00,10,01} in the dual of (Z/2)^2; points x in {-1,1}^2.
    pts = list(product([1, -1], repeat=2))
    f = {x: Fr(1) + Fr(1, 2) * x[0] + Fr(1, 2) * x[1] for x in pts}     # spectrum in A
    ratio = max(abs(v) for v in f.values()) / (sum(abs(v) for v in f.values()) / 4)
    Phi = {x: 1 + x[0] + x[1] - x[0] * x[1] for x in pts}               # Phi^ = 1 on A
    supPhi = max(abs(v) for v in Phi.values())
    # check Phi^ on A: Phi^(chi) = mean of Phi * chi
    coeffs = {
        '00': Fr(sum(Phi[x] for x in pts), 4),
        '10': Fr(sum(Phi[x] * x[0] for x in pts), 4),
        '01': Fr(sum(Phi[x] * x[1] for x in pts), 4),
    }
    print(f"  (Z/2)^2, A={{00,10,01}}: ||f||_inf/||f||_1 = {ratio}; ||Phi||_inf = {supPhi}; Phi^ on A = {coeffs}")
    ok &= (ratio == 2 and supPhi == 2 and all(v == 1 for v in coeffs.values()))

    # A = {0,1} in Z/3; points z in {1, w, w^2}; Q(w) elements as (a,b) = a + b w, w^2 = -1 - w.
    def mul(u, v):
        a, b = u
        c, d = v
        # (a + b w)(c + d w) = ac + (ad + bc) w + bd w^2 = (ac - bd) + (ad + bc - bd) w
        return (a * c - b * d, a * d + b * c - b * d)

    def add(*us):
        return (sum(u[0] for u in us), sum(u[1] for u in us))

    def sc(c, u):
        return (c * u[0], c * u[1])

    def abs2(u):
        a, b = u
        return a * a - a * b + b * b

    one, w = (Fr(1), Fr(0)), (Fr(0), Fr(1))
    zs = [one, w, mul(w, w)]
    fvals = [add(sc(Fr(1, 2), one), sc(Fr(1, 2), z)) for z in zs]     # f = (1+z)/2
    f_abs2 = [abs2(v) for v in fvals]
    Phivals = [add(one, z, sc(Fr(-1, 2), mul(z, z))) for z in zs]      # Phi = 1 + z - z^2/2
    Phi_abs2 = [abs2(v) for v in Phivals]
    print(f"  Z/3, A={{0,1}}: |f|^2 at 1,w,w^2 = {f_abs2} (so |f| = 1, 1/2, 1/2, ratio 1/((1+1/2+1/2)/3) = 3/2);"
          f" |Phi|^2 = {Phi_abs2} (so ||Phi||_inf = 3/2)")
    ok &= (f_abs2 == [1, Fr(1, 4), Fr(1, 4)] and Phi_abs2 == [Fr(9, 4)] * 3)
    return ok


def krawtchouk(N, k, j):
    # sum over |S| = k of w_S(x) where x has exactly j coordinates equal to -1
    return sum((-1) ** i * comb(j, i) * comb(N - j, k - i) for i in range(0, k + 1))


def check_mod3(Nmax=24):
    ok = True
    print("  N, |Lambda_N|, max_{x != e} |D(x)|, (2/3)*3^(N/2) bound holds, lower bound |L|(1-|L|/2^N)/max")
    for N in range(3, Nmax + 1, 3):
        D = [sum(krawtchouk(N, k, j) for k in range(0, N + 1, 3)) for j in range(N + 1)]
        size = D[0]
        assert size == sum(comb(N, k) for k in range(0, N + 1, 3))
        mx = max(abs(D[j]) for j in range(1, N + 1))
        # closed form: 3 D(x) = 2^N [x = e] + 2 Re prod (1 + w x_i); |prod| = sqrt(3)^j
        bound_ok = all(9 * D[j] ** 2 <= 4 * 3 ** j for j in range(1, N + 1))
        lb = Fr(size) * (1 - Fr(size, 2 ** N)) / mx
        print(f"  {N:2d}, {size}, {mx}, {bound_ok}, {float(lb):.3f}")
        ok &= bound_ok
    return ok


def check_definetti(Nmax=14):
    ok = True
    worst = Fr(0)
    for N in range(2, Nmax + 1):
        for j in range(N + 1):
            for k in range(0, N + 1):
                # hypergeometric expectation of prod of k coordinates of a uniform weight-j vector
                h = Fr(krawtchouk(N, k, j), comb(N, k))
                b = (1 - Fr(2 * j, N)) ** k
                err = abs(h - b)
                if err > Fr(k * k, N):
                    ok = False
                worst = max(worst, err / max(Fr(k * k, N), Fr(1, 10 ** 9)))
    print(f"  max over N<={Nmax}, j, k of |h - (1-2j/N)^k| / (k^2/N) = {float(worst):.4f} (must be <= 1)")
    return ok


def check_paley(Nmax=8):
    # Theorem 8: if mu^(w_S) = c(max S) (S nonempty), mu^(w_empty) = c0, then on {-1,1}^N
    # E|g_N| = sum_{j<=N} |t_j - t_{j+1}| + |t_{N+1}|, t_1 = c0, t_{j+1} = (t_j + c(j))/2.
    # g_N is computed directly from the Walsh expansion (no use of the product identity).
    ok = True
    tests = 0
    for N in range(1, Nmax + 1):
        subsets = [S for k in range(N + 1) for S in combinations(range(1, N + 1), k)]
        seqs = [
            [Fr((7 * n * n + 3 * n + 1) % 11 - 5, n % 4 + 1) for n in range(N + 1)],
            [Fr(1 if n % 2 == 0 else 0) for n in range(N + 1)],
            [Fr(0)] + [Fr(1 if n % 2 == 0 else 0) for n in range(1, N + 1)],
            [Fr((-1) ** n * (n + 2), 3) for n in range(N + 1)],
        ]
        for seq in seqs:
            c0, c = seq[0], seq
            total = Fr(0)
            for x in product((1, -1), repeat=N):
                g = Fr(0)
                for S in subsets:
                    coef = c0 if not S else c[max(S)]
                    w = 1
                    for i in S:
                        w *= x[i - 1]
                    g += coef * w
                total += abs(g)
            direct = total / 2 ** N
            t = [None, c0]
            for j in range(1, N + 1):
                t.append((t[j] + c[j]) / 2)
            formula = sum(abs(t[j] - t[j + 1]) for j in range(1, N + 1)) + abs(t[N + 1])
            ok &= (direct == formula)
            tests += 1
    print(f"  {tests} cases (N <= {Nmax}, four coefficient sequences each): direct L^1 norm == formula: {ok}")
    return ok


def h_fq(q, N, j, k):
    # E prod_{l<=k} conj(chi_l(X_l)), X uniform on {x in F_q^N : #nonzero = j}, chi_l nontrivial:
    # each nonzero coordinate among the first k contributes -1/(q-1), M = #nonzero among them is hypergeometric.
    return sum(Fr(comb(j, m) * comb(N - j, k - m), comb(N, k)) * Fr(-1, q - 1) ** m for m in range(k + 1))


def check_definetti_fq(Nmax=14, qs=(3, 4, 5, 7, 9)):
    ok = True
    worst = Fr(0)
    for q in qs:
        for N in range(2, Nmax + 1):
            for j in range(N + 1):
                eps = 1 - Fr(q * j, (q - 1) * N)
                assert Fr(-1, q - 1) <= eps <= 1
                for k in range(N + 1):
                    err = abs(h_fq(q, N, j, k) - eps ** k)
                    if err > Fr(k * k, N):
                        ok = False
                    worst = max(worst, err / max(Fr(k * k, N), Fr(1, 10 ** 9)))
    print(f"  q in {list(qs)}, N<={Nmax}: max |h - eps_j^k| / (k^2/N) = {float(worst):.4f} (must be <= 1)")
    # q = 3: chi_l(y) = w^y with w = exp(2 pi i/3); sum over the orbit of w^{-(x_1+...+x_k)} = n0 + n1 w^2 + n2 w,
    # which equals n0 - n1 when n1 = n2 (since 1 + w + w^2 = 0).
    brute_ok = True
    for N in range(1, 8):
        for j in range(N + 1):
            for k in range(N + 1):
                n = [0, 0, 0]
                size = 0
                for x in product(range(3), repeat=N):
                    if sum(1 for v in x if v) != j:
                        continue
                    size += 1
                    n[sum(x[:k]) % 3] += 1
                brute_ok &= (n[1] == n[2]) and Fr(n[0] - n[1], size) == h_fq(3, N, j, k)
    print(f"  q=3, N<=7: character sum over the orbit == hypergeometric formula: {brute_ok}")
    return ok and brute_ok


if __name__ == "__main__":
    results = {}
    print("1. Muntz / Cauchy determinant distance formula")
    results['muntz'] = check_muntz()
    print("2. Nikolskii constants of product examples")
    results['products'] = check_products()
    print("3. Mod-3 radial example")
    results['mod3'] = check_mod3()
    print("4. Finite de Finetti estimate")
    results['definetti'] = check_definetti()
    print("5. Paley level sets: norm formula of Theorem 8")
    results['paley'] = check_paley()
    print("6. Finite de Finetti estimate over F_q (Theorem 9)")
    results['definetti_fq'] = check_definetti_fq()
    print("ALL OK" if all(results.values()) else f"FAILURES: {results}")
