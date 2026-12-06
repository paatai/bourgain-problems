"""AUDITOR2, bb-singular: checks of CONSTRUCTOR.md section 8 (T4) and the Hopf-Stiefel claims of Theorem B.

Standard library only, exact integer arithmetic (math.log2 is used only in the Cor. 8.2 inequality,
with a margin check).

Data sources (embedded below, and re-parsed from the local copies if present):
  - Adem 1971, "On nonsingular bilinear maps II", table of phi(n) = upper bound for n#n (text: adem1971.txt);
  - D. Davis, "Table of immersions and embeddings of real projective spaces" (text: davis_immtable.txt);
  - Dominguez-Lam, Proc. Roy. Soc. Edinburgh A 151 (2021), arXiv:1811.03200, Prop. 6.2 table (6.5);
  - Cassese, arXiv:2512.02784, Table 2 (for comparison only).
"""
import math
import os
import re
from math import comb

WORK = "/agent/work/bbsing"

ADEM = {1: 1, 2: 2, 3: 4, 4: 4, 5: 8, 6: 8, 7: 8, 8: 8, 9: 16, 10: 16, 11: 17, 12: 17, 13: 19, 14: 23, 15: 23,
        16: 23, 17: 32, 18: 32, 19: 33, 20: 35, 21: 35, 22: 39, 23: 39, 24: 39, 25: 47, 26: 48, 27: 50, 28: 50,
        29: 52, 30: 54, 31: 54, 32: 54}
ADEM_STAR = {20, 25, 26, 27, 28, 29, 30, 31}

# Dominguez-Lam (6.5): nonsingular bilinear R^h x R^k -> R^m
DL = [(32, 32, 55), (32, 26, 54), (31, 27, 53), (29, 29, 51), (27, 27, 49), (26, 30, 52), (26, 26, 48), (25, 32, 48)]

# Cassese Table 2, starred rows: [lower, upper]
CASSESE = {20: (33, 35), 25: (40, 47), 26: (42, 48), 27: (46, 49), 28: (46, 50), 29: (47, 51), 30: (47, 54),
           31: (47, 54)}

# CONSTRUCTOR.md section 8 table: n -> (n#n low, n#n high, lower-bound source, r low, r high)
# lower-bound source: "HS", "trivial", or (tag, k, j) meaning "P^k does not immerse in R^j [tag]".
CONSTRUCTOR = {
    2: (2, 2, "trivial", 3, 3), 3: (4, 4, "HS", 4, 4), 4: (4, 4, "trivial", 5, 5), 5: (8, 8, "HS", 8, 8),
    6: (8, 8, "HS", 8, 8), 7: (8, 8, "HS", 8, 8), 8: (8, 8, "trivial", 9, 9), 9: (16, 16, "HS", 16, 16),
    10: (16, 16, "HS", 16, 16), 11: (17, 17, ("BB", 10, 15), 17, 17), 12: (17, 17, ("BB", 11, 15), 17, 17),
    13: (19, 19, ("G", 12, 17), 19, 19), 14: (23, 23, ("G", 13, 21), 23, 23), 15: (23, 23, ("G", 14, 21), 23, 23),
    16: (23, 23, ("J", 15, 21), 23, 23), 17: (32, 32, "HS", 32, 32), 18: (32, 32, "HS", 32, 32),
    19: (33, 33, ("BB", 18, 31), 33, 33), 20: (33, 35, ("BB", 19, 31), 33, 35), 21: (35, 35, ("G", 20, 33), 35, 35),
    22: (39, 39, ("AG", 21, 37), 39, 39), 23: (39, 39, ("AG", 22, 37), 39, 39), 24: (39, 39, ("AG", 23, 37), 39, 39),
    25: (39, 47, ("AG", 24, 37), 39, 47), 26: (47, 48, ("AG", 25, 45), 47, 48), 27: (47, 50, ("AG", 26, 45), 47, 50),
    28: (47, 50, ("AG", 27, 45), 47, 50), 29: (48, 52, ("R85", 28, 46), 48, 52), 30: (48, 54, ("R85", 29, 46), 48, 54),
    31: (48, 54, ("AD", 30, 46), 48, 54), 32: (54, 54, ("J", 31, 52), 54, 54), 33: (64, 64, "HS", 64, 64),
}


def alpha(k):
    return bin(k).count("1")


def hs(n, m):
    """Hopf-Stiefel n o m: least k with C(k, i) even for all k - m < i < n."""
    k = max(n, m)
    while any(comb(k, i) % 2 for i in range(max(0, k - m + 1), n)):
        k += 1
    return k


def hs_poly(n, m):
    """Same, via (x+y)^k in F_2[x,y]/(x^n, y^m), computed by repeated multiplication."""
    poly = {(0, 0): 1}
    k = 0
    while poly:
        new = {}
        for (a, b), c in poly.items():
            for (da, db) in ((1, 0), (0, 1)):
                key = (a + da, b + db)
                if key[0] < n and key[1] < m:
                    new[key] = (new.get(key, 0) + c) % 2
        poly = {key: c for key, c in new.items() if c}
        k += 1
    return k


def rho(m):
    v = (m & -m).bit_length() - 1
    a, b = divmod(v, 4)
    return 8 * a + 2 ** b


def phi_adams(k):
    return sum(1 for j in range(1, k + 1) if j % 8 in (0, 1, 2, 4))


# ---------------------------------------------------------------- Davis table
def parse_davis(path):
    main, excep = {}, {}
    for line in open(path, encoding="utf-8", errors="replace"):
        toks = line.split()
        if len(toks) < 10 or not re.fullmatch(r"-?\d+", toks[0]) or not re.fullmatch(r"\d+", toks[1]):
            continue
        try:
            d, mini, e_ni, src = int(toks[0]), int(toks[1]), int(toks[2]), toks[3]
        except ValueError:
            continue
        main[d] = (mini, e_ni, src)
        if len(toks) >= 13 and re.fullmatch(r"\d+", toks[10]) and re.fullmatch(r"\d+", toks[11]):
            excep[int(toks[10])] = (int(toks[11]), toks[12])
    return main, excep


def davis_nonimm(k, main, excep):
    """Largest j with 'P^k does not immerse in R^j' in Davis's table, with its credit tag."""
    i = k.bit_length() - 1
    d = k - 2 ** i
    if d in main and i >= main[d][0]:
        return 2 ** (i + 1) + main[d][1], main[d][2]
    if k in excep:
        return excep[k]
    return None


def parse_adem(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    seg = txt[txt.find("1       1"):txt.find("The cases without")]
    vals = {}
    for star, n, t in re.findall(r"(\*?)\s*(\d+)\s+(\d+)", seg):
        n, t = int(n), int(t)
        if 1 <= n <= 32 and n not in vals:
            vals[n] = (t, bool(star))
    return vals


if __name__ == "__main__":
    ok = True

    # (1) Hopf-Stiefel facts used in Theorem B and section 8
    a = all(hs(n, n) == 2 ** math.ceil(math.log2(n)) for n in range(1, 65))
    b = all(hs(n, m) == hs_poly(n, m) for n in range(1, 25) for m in range(1, 25))
    c = (hs(4, 6), hs(3, 4), hs(3, 3), hs(5, 5))
    d = all((hs(n, m) == n + m - 1) == (comb(n + m - 2, n - 1) % 2 == 1) for n in range(1, 65) for m in range(1, 65))
    e = all(hs(n, m) == m for m in range(1, 129) for n in range(1, rho(m) + 1))
    print(f"(1) n o n = 2^ceil(log2 n), n<=64: {a}; definition == F2-polynomial computation (n,m<=24): {b}")
    print(f"    4o6, 3o4, 3o3, 5o5 = {c} (expected (8, 4, 4, 8))")
    print(f"    Thm B(iv): n o m = n+m-1 iff C(n+m-2,n-1) odd, n,m<=64: {d}")
    print(f"    Thm B(vi) consistency: n <= rho(m) => n o m = m, m<=128: {e}")
    ok &= a and b and c == (8, 4, 4, 8) and d and e
    lstar = {(n, m): max(hs(n, m), m + 1) for (n, m) in [(4, 6), (3, 4), (4, 3), (8, 7), (2, 5), (2, 6), (5, 9), (9, 9)]}
    print(f"    max(n o m, m+1) for (n,m) = {sorted(lstar.items())}")
    ok &= lstar[(4, 6)] == 8 and lstar[(3, 4)] == 5 and lstar[(4, 3)] == 4 and lstar[(8, 7)] == 8

    # (2) the table: re-parse the local source texts and compare with the embedded data and with CONSTRUCTOR
    dav_path, adem_path = os.path.join(WORK, "davis_immtable.txt"), os.path.join(WORK, "adem1971.txt")
    have_src = os.path.exists(dav_path) and os.path.exists(adem_path)
    if have_src:
        main, excep = parse_davis(dav_path)
        adem_parsed = parse_adem(adem_path)
        adem_match = all(adem_parsed.get(n) == (ADEM[n], n in ADEM_STAR) for n in ADEM)
        print(f"(2) Adem table re-parsed from {adem_path}: matches embedded values and stars: {adem_match}")
        ok &= adem_match
    else:
        print("(2) local source texts not found; only the embedded values are checked")
    rows_ok = True
    for n in range(2, 34):
        lo, hi, src, rlo, rhi = CONSTRUCTOR[n]
        lower = hs(n, n)
        if have_src and n >= 9:
            j, tag = davis_nonimm(n - 1, main, excep)
            lower = max(lower, j + 2)
            if isinstance(src, tuple):
                if (src[1], src[2], src[0]) != (n - 1, j, tag):
                    rows_ok = False
                    print(f"    row {n}: source mismatch {src} vs Davis (P^{n - 1}, R^{j}, {tag})")
        if n in (2, 4, 8):
            lower = n
        upper = ADEM.get(n, 2 * n - 2)
        unstarred_exact = (n not in ADEM_STAR) <= (upper == lower)
        r_lo, r_hi = max(lower, n + 1), max(upper, n + 1)
        if (lo, hi, rlo, rhi) != (lower, upper, r_lo, r_hi) or not unstarred_exact:
            rows_ok = False
            print(f"    row {n}: CONSTRUCTOR {(lo, hi, rlo, rhi)} vs recomputed {(lower, upper, r_lo, r_hi)}")
    print(f"    every CONSTRUCTOR row (n=2..33) equals max(HS, Davis+2) / Adem (or 2n-2 at n=33), "
          f"and every unstarred Adem entry equals the lower bound: {rows_ok}")
    ok &= rows_ok
    if have_src:
        p24 = davis_nonimm(24, main, excep)
        print(f"    Davis, P^24: largest nonimmersion R^{p24[0]} [{p24[1]}] (so (Imm) gives 25#25 >= {p24[0] + 2}); "
              f"Cassese Table 2 lists 25#25 >= {CASSESE[25][0]}")

    # (3) Dominguez-Lam improvements of the diagonal upper bounds
    improved = {}
    for (h, k, m) in DL:
        for n in range(2, min(h, k) + 1):
            if m < ADEM.get(n, 10 ** 9) and m < improved.get(n, 10 ** 9):
                improved[n] = m
    print(f"(3) Dominguez-Lam Prop. 6.2 improves Adem's diagonal bounds at n -> new upper bound: {improved}")
    print(f"    CONSTRUCTOR uses 27#27 <= {CONSTRUCTOR[27][1]} and 29#29 <= {CONSTRUCTOR[29][1]}; "
          f"Cassese Table 2 upper bounds: 27 -> {CASSESE[27][1]}, 29 -> {CASSESE[29][1]}")
    ok &= improved == {27: 49, 29: 51}
    print("    Cassese vs CONSTRUCTOR lower bounds, n=25..31: "
          + ", ".join(f"{n}: {CASSESE[n][0]} vs {CONSTRUCTOR[n][0]}" for n in range(25, 32)))

    # (4) Cor 8.1: r(n) <= 2n-2 via C/H/O polynomial multiplication for n not 1 mod 8
    c81 = True
    for n in range(3, 20001):
        if n % 8 == 1:
            continue
        if n % 2 == 0:
            N, aa = n, 2
        elif n % 4 == 3:
            N, aa = n + 1, 4
        else:
            N, aa = n + 3, 8
        c81 &= (N % aa == 0 and N >= n and 2 * N - aa <= 2 * n - 2)
    tab = all(CONSTRUCTOR[n][1] <= 2 * n - 2 for n in range(3, 34))
    eq = all(hs(2 ** k + 1, 2 ** k + 1) == 2 ** (k + 1) for k in range(1, 12))
    print(f"(4) Cor 8.1 arithmetic (n<=20000, n != 1 mod 8): {c81}; table upper bounds <= 2n-2 for 3<=n<=33: {tab}; "
          f"(2^k+1) o (2^k+1) = 2^(k+1), k<=11: {eq}")
    ok &= c81 and tab and eq

    # (5) Cor 8.2: Imm(P^N) >= 4m - 2 alpha(m) + 1 >= 2N - 6 log2 N - 3, m maximal with h(m) <= N
    NMAX = 2 * 10 ** 6
    h = lambda m: 2 * (m + alpha(m) - 1)
    best = [0] * (NMAX + 1)
    for m in range(1, NMAX // 2 + 2):
        v = h(m)
        if v <= NMAX:
            best[v] = max(best[v], m)
    run, c82, worst = 0, True, None
    for N in range(2, NMAX + 1):
        run = max(run, best[N])
        m = run
        cond = h(m) <= N < h(m + 1) and m + 1 <= N and 4 * m >= 2 * N + 2 - 4 * alpha(m + 1)
        gap = (4 * m - 2 * alpha(m) + 1) - (2 * N - 6 * math.log2(N) - 3)
        if not cond or gap < 0:
            c82 = False
        if worst is None or gap < worst[0]:
            worst = (gap, N)
    tabc = all(2 * n - 6 * math.log2(n) - 4 <= CONSTRUCTOR[n][3] for n in range(3, 34))
    print(f"(5) Cor 8.2 chain for 2 <= N <= {NMAX}: {c82} (smallest slack {worst[0]:.3f} at N={worst[1]}); "
          f"2n - 6 log2 n - 4 <= r(n) lower bounds of the table: {tabc}")
    ok &= c82 and tabc

    # (6) Cor 8.3: 2^phi(k) | k+1 (k odd) or k+2 (k even)
    ks = [k for k in range(1, 10001) if (k + 1 if k % 2 else k + 2) % (2 ** phi_adams(k)) == 0]
    phis = [phi_adams(k) for k in range(8, 16)]
    print(f"(6) Cor 8.3: k <= 10000 passing the KO-divisibility test: {ks} (expected [1, 2, 3, 6, 7]); "
          f"phi(8..15) = {phis}")
    ok &= ks == [1, 2, 3, 6, 7] and phis == [4, 5, 6, 6, 7, 7, 7, 7]

    print("ALL VALID" if ok else "SOME FAILED")
