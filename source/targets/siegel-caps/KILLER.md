# siegel-caps -- KILLER report (first pass)

Role: KILLER. Started Sat Dec 5 2026 12:53 PT; this version 14:10 PT.
Read: NOTE.md; STATUS.md Sections 4-7 (and 0-3, 8-11 for context); BD IMRN 2015 (arXiv 1310.5244v1,
Props 4.1, 4.2, `divisorcasefived`, Cor. 1.3/1.4); BD 2018 (arXiv 1811.12828v2, eq. (11)).
CONSTRUCTOR* files not read. Code and raw outputs: `targets/siegel-caps/code/killer/` (index in Section 8).

Notation is that of STATUS Section 6: rho = lambda^{1/8}, y^i = x^i - x^1, a_i = |y^i|^2/2,
G_ij = y^i.y^j, Lambda' = [[lambda,-a^T],[-a,G]]; for a flag A = {1,i,j} with remaining index k:
M_A = Lambda'[A,A], u_A = Lambda'[A,k], g^(A) = gcd of the 3x3 minors of Lambda'[A,:]; g_k = gcd of k x k minors.

## 0. Verdict list

| # | Claim (STATUS label) | Verdict |
|---|---|---|
| a1 | Step C, core lemma | SURVIVES (proof re-checked line by line; 2,770 matrices M, exhaustive over the box, worst normalized ratio 0.97) |
| a2 | Use of Banaszczyk's transference theorem in Step C | SURVIVES (hypotheses met exactly; Mahler's 3! would also do) |
| a3 | Step A on the Gram matrices that actually occur | SURVIVES (exact A(I_5,Lambda') for 986,356 distinct occurring matrices at 4 values of lambda; A <= 480 g_1 g^(A) d(det)^3 with the same constant 480 at every lambda) |
| b  | Step E, flag switching | SURVIVES (identity verified symbolically; "bad for all three flags" forces a_2=a_3=a_4=0; exhaustive search finds none) |
| c1 | BD Prop 4.2 / `divisorcasefived` local bound, odd p and p = 2, numerically | SURVIVES (1,369 exact r(I_5,T), o_2(det T) up to 24; ratio to the claimed bound <= 1.875 and decreasing in o_2(det)) |
| c2 | Prop 4.2 proof at p = 2 (STATUS 4.2: "HEURISTIC") | GAP CONFIRMED (Wooley's lemma needs p odd), CLOSED here: Lemma P2 below gives the missing 2-adic base case with constant 2^{3n(n+1)/2} |
| d1 | F1: triples via Siegel with m = n+2; the "routine extension" of Prop 4.2 to m = n+2 | SURVIVES (extension follows from the standard reduction formula, weight p^{-(m-n-1)(l_1+..+l_n)}; 2D core lemma and alpha_2 checked numerically) |
| d2 | F2 (rank 3, distinct points), F3 (rank 2) | SURVIVES (geometry re-checked; rank<=2 distinct 4-tuples: 0 found at every lambda tested) |
| d3 | Step D, weighted divisor sum (STATUS check-list item 5) | SURVIVES, with a harmless correction: a residue class count is <= 2^{omega(d)}, not "at most 2" |
| e  | N_5(lambda) vs lambda^{3/2} (and N_4 vs lambda) | CONSISTENT: no growth with lambda. N_5/lambda^{3/2} ranges over [82, 1737] for lambda in [10^4, 4*10^6], driven mainly by lambda mod 8 (factor ~5; this also explains every "prime-power anomaly") and by small odd primes. Window averages of the rank-4 count per box point are flat across two decades (4016, 3369, 3787, 3968 at 10^4, 10^5, 3*10^5, 10^6) |

Bottom line: nothing BROKEN. The chain Step A -> E plus F survives every attack I tried. The two items the
author flagged as unwritten (p = 2 in Prop 4.2; m = n+2) have explicit arguments below. The residual risk
is in BD's sketched later stages of Prop 4.2 at odd p (Section 3.4), which I checked numerically and
structurally but did not re-derive line by line for general n.

## 1. (a) Core lemma (Step C)

**Precise statement (as used).** Let rho >= 1. Let M be a symmetric integer 3x3 matrix with det M != 0
whose rows 2 and 3 have Euclidean norm <= (3/2) rho^2 (row 1 is arbitrary; no positivity is used).
Let B be any set of u in Z^3 with |u| <= (3/2) rho^2. Put g(u) = gcd(det M, adj(M) u) = |det M|/ord(u mod M Z^3).
Write D_M = Z^3/MZ^3 = Z/s_1 + Z/s_2 + Z/s_3 (s_1 | s_2 | s_3). Then

    Sum_{u in B, (M^{-1}u)_1 != 0} g(u)  <=  C rho^6 * Sum_{xi in M^{-1}Z^3/Z^3} 1/ord(xi)  <=  C rho^6 g_2(M) d(s_3),

with C absolute. For the cap matrices M = [[lambda,-a_i,-a_j],[-a_i,2a_i,G_ij],[-a_j,G_ij,2a_j]] (0 <= a < rho^2/2,
|G| < rho^2) and the box u = (-a_k, G_ik, G_jk), the norm hypotheses hold: |row_2| <= sqrt(5/4+1) rho^2 = 1.5 rho^2, |u| <= 1.5 rho^2.

**Proof re-check.** All four steps are correct.
- Character count: the characters of D_M are u -> e(xi.u), xi in (MZ^3)^*/Z^3 = M^{-1}Z^3/Z^3 (M symmetric);
  the number trivial on u is |D_M|/ord(u). Correct.
- g(u) = [Z^3 : MZ^3 + Zu]: the 3x3 minors of [M|u] are det M and (Cramer) the entries of adj(M)u. Correct.
- (i) eta in M^{-1}Z^3, |eta| < tau = 1/(2 rho^2) gives |(M eta)_{2,3}| < 3/4, so M eta is in Z e_1. Correct.
- (iii) eta = t M^{-1} e_1 with t != 0, so eta.u = t (M^{-1}u)_1 (symmetry), |eta.u| < 3/4, and eta.u is in Z for u in Gamma_xi. Correct.
- (ii) Counting: for any lattice, #(Gamma cap B(R)) <= 2^{n-1} prod_i (2R/lambda_i + 1) (Henk 2002). With lambda_3 <= 6 rho^2 = 4R,
  each factor is <= 6R/lambda_i. Minkowski II gives lambda_1 lambda_2 lambda_3 >= det(Gamma)/pi. So the count is
  <= 864 pi (1.5)^3 rho^6/ord(xi), i.e. C <= 10^4. Correct.
- (iv) #{xi : k xi = 0} = prod_i gcd(k, s_i) <= s_1 s_2 k, and ord(xi) | s_3. Correct.

**Numerical attack** (`core_lemma_kill.py`; output for rho^2 = 25, 36, 64 in `core_lemma_out_25_36_64.txt`).
- Setup: for each M, exhaustive over the full box B. |B| = 7,688 / 31,213 / 90,738 / 516,128 for
  rho^2 = 16 / 25 / 36 / 64. In total 2,770 matrices M.
- Families: random lambda in [10^6, 10^12]; det M divisible by large smooth N (2^30, 2^40, 3^19, 5^17, 6^16, 16!,
  30030^2, 4096*510510, 2^20 3^10, 2^10 3^6 5^4 7^3); scaled
  t*M_0 (large g_1, g_2); maximal rows; tiny rows (a = 1..3), also with smooth det; small |lambda| <= 300,
  where D_M is small and B covers whole cosets; hill-climbing on the ratio.
- Ratios: R1 = S_off/(|B| g_2 d(s_3)) and R2 = S_off/(|B| Sum_xi 1/ord xi), with Sum_xi 1/ord xi computed exactly.
  - Worst R1 = 0.974 and worst R2 = 1.188, both in the small-lambda family. For large lambda, R1 <= 0.54 and R2 ~ 0.5.
  - Since |B| <= 2.0 rho^6, this means S_off <= 2 rho^6 g_2 d(s_3) in every test. No M exceeds rho^6 g_2 d(det M)
    by more than a factor 2.
  - Smooth or highly divisible det is easier, not harder: R1 <= 0.23.
- On the special plane, the mean of g is 4*10^6 to 10^13 times the off-plane mean (large lambda), so the
  exclusion is necessary, as STATUS says.
Verdict: SURVIVES.

**(a2) Banaszczyk.** Banaszczyk, Math. Ann. 296 (1993) 625-635, Thm 2.1: for every full-rank lattice Gamma in R^n
and 1 <= i <= n, 1 <= lambda_i(Gamma) lambda_{n-i+1}(Gamma^*) <= n, with Euclidean successive minima.
- In Step C, Gamma_xi = {u in Z^3 : xi.u in Z} is a full-rank sublattice of Z^3 of index ord(xi) < infinity.
- By biduality Gamma_xi^* = Z^3 + Z xi.
- With i = 3 and n = 3 this gives lambda_3(Gamma_xi) <= 3/lambda_1(Gamma_xi^*), and the Euclidean norm is used
  consistently in (i)-(iii).
- The classical bound n! = 6 (Mahler) suffices too; only C changes. In the 2D lemma, n = 2.
Verdict: SURVIVES.

**(a3) Step A on the actual cap Gram matrices** (`gramdump.c` + `stepA_box_kill.py part1`).
- Method: enumerate every rank-4 cap 4-tuple from a representative x^1 per hyperoctahedral orbit, weighted by
  orbit size. Aggregate exact A(I_5,Lambda') per Gram matrix. Compare with B(Lambda') = min over the three flags of g_1(M_A) g^(A).

| lambda | distinct Lambda' | Sum A (= rank-4 count) | max A/B | max A/(B d(det)^3) |
|---|---|---|---|---|
| 10^5 | 10,467 | 129,646,080 | 30,720 | 480 |
| 3^11 = 177147 | 163,363 | 2,706,082,560 | 230,400 | 480 |
| 720720 | 277,059 | 2,834,787,840 | 76,800 | 480 |
| 10^6 | 535,467 | 8,934,673,920 | 184,320 | 480 |

- The maximum 480 is attained at prime det Lambda' with A = 3840 = 2*1920 and B = 1, d = 2
  (120 matrices at 10^5, 23,112 at 3^11). The large values of A/B (up to 230,400) come from det with many
  small prime factors (d(det) = 96), i.e. the lambda^eps factor, not from a gcd defect.
- Every occurring Lambda' has an off-plane flag.

- Majorant on the whole integer box (`stepA_box_kill.py part2`), W = Sum over box of min over off-plane flags of
  g_1 g^(A):

| lambda | 10^4 | 10^5 | 24^4+1 | 3^11 | 3^12 | 720720 | 10^6 | 10^6+1 | 2^20 | 3^13 |
|---|---|---|---|---|---|---|---|---|---|---|
| W/box | 3.79 | 5.11 | 2.06 | 2.78 | 2.71 | 7.46 | 5.36 | 2.06 | 4.35 | 2.59 |

  Box points with no off-plane flag: 0 in every case. W/box tracks the divisibility of lambda (720720 has
  240 divisors), as d(lambda)-type factors predict, and shows no growth with rho.
Verdict: SURVIVES.

## 2. (b) Flag switching (Step E)

- Symbolic check (`switch_kill.py`): for each flag A = {1,i,j}, (adj(M_A)u_A)_1 = +-mu_{A,{2,3,4}}, and these
  equal +-(adj Lambda')_{k,1}. Concretely, flags 123, 124 and 134 give rows 4, 3 and 2 of adj(Lambda')e_1.
- Hence all three vanish iff Lambda'^{-1}e_1 is parallel to e_1, i.e. iff a_2 = a_3 = a_4 = 0 (coincident points).
- The mu_{A,234} do not involve lambda: row 1 restricted to columns 2..4 is (-a_i, -a_j, -a_k).
- Exhaustive search over all positive definite Lambda' with a_i <= 4, |G_ij| <= 8 (lambda = 97, 10007, 10^8).
  Numbers of matrices with 0, 1, 2, 3 vanishing mu's: 34,079 / 2,085 / 96 / **0** (at lambda = 10^8).
  - Examples with two bad flags: (a2,a3,a4,G23,G24,G34) = (1,1,2,1,2,2) with mu = (0,0,-2), and (1,1,3,0,2,2) with mu = (0,0,-4).
- On real configurations, all 986,356 occurring matrices of Section 1(a3) have an off-plane flag, and so does every point of the integer box in the W computations.
Verdict: SURVIVES. This is a proof, not only a test: every nondegenerate configuration is covered by some row choice.

## 3. (c) Local densities

### 3.1 Exact constants (useful for the write-up)
- 4x4 T into I_5 (m = n+1, eps = 1/2): A(I_5,T) = (4 pi^6/3) prod_p alpha_p.
  - For odd p not dividing det T, alpha_p = (1-p^-2)(1-p^-4), from |O_5(F_p)|/|O_1| and Hensel.
  - So A(I_5,T) = 1024 alpha_2(T) prod_{p odd | det} alpha_p/((1-p^-2)(1-p^-4)), exactly, since
    (4 pi^6/3) * 768/pi^6 = 1024.
  - Check: A(I_5,I_4) = 1920, so alpha_2(I_4) = 15/8.
- 3x3 T into I_5 (m = n+2, eps = 1): A(I_5,T) = (8 pi^5/3) det(T)^{1/2} prod_p alpha_p.
  - For odd p not dividing det T, alpha_p = (1-p^-2)(1-p^-4)/(1-chi(p)/p) with chi(p) = (-det T / p).
  - chi is never principal, since -det T < 0 is not a square, so the good-prime product is
    0.7988*L(1,chi) << log det.

### 3.2 Brute force r(I_5,T) vs the claimed bound (`local_p2_kill.py 6 128`, `reps.py`; output in `local_p2_out.txt`)
- Method: exact representation numbers for 2,687 matrices T (1,369 represented). The families are diagonal
  2^e u and blocks 2^e[[2,1],[1,2]], 2^e[[2,1],[1,4]] combined with diagonal entries; o_2(det) <= 24.
- Ratios:
  - S = A/(1024 prod_{p | det} S_p), with S_p the exact BD Prop 4.2 sum minimized over all row orderings.
  - F = A/(1024 prod (o_p+1)^3 p^{flag exponent}), the `divisorcasefived` bound.

| o_2(det) | 0 | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 24 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| #T | 10 | 11 | 22 | 30 | 49 | 87 | 114 | 134 | 119 | 98 | 61 | 2 |
| max S | 1.875 | 0.652 | 0.856 | 0.234 | 0.416 | 0.269 | 0.165 | 0.090 | 0.030 | 0.0013 | 0.0004 | ~0 |
| max F | 1.875 | 0.234 | 0.069 | 0.029 | 0.015 | 0.0055 | 0.0019 | 0.0005 | 0.0001 | ~0 | ~0 | ~0 |
| max alpha_2 (det = 2^k) | - | 1.875 | 1.875 | 5.625 | 5.625 | 13.1 | 20.6 | 28.1 | 58.1 | 111 | 171 | 1371 |

- alpha_2 does grow (1371 for 64 I_4), but the claimed bound grows faster.
- Worst cases overall: I_4 (1.875); E_3 + diag(1,1) (1.511, det 3); E_3 + E_7 (1.395, det 21).
- Since the Jordan basis minimizes every m_k at once (m_k >= e_1+...+e_k by Cauchy-Binet), diagonal and Jordan
  tests are the hardest tests of Prop 4.2.
Verdict: SURVIVES.

### 3.3 The p = 2 gap and its repair
- The gap is real. BD's proof of Prop 4.2 ends each stage with Wooley's nonsingular-Jacobian lemma, which needs
  J != 0 mod p. For q(x) = x.x the differential of L -> L^T L is X -> L^T X + X^T L. Mod 2 its image consists of
  alternating matrices (zero diagonal), so J == 0 mod 2 identically.
- This gap is shared with the published n = 4 theorem and BD's 5D theorem. It is closed as follows.
- Structure: Prop 4.2 is the standard reduction formula
  alpha_p(I_m,Lambda) = Sum_G |det G|_p^{m-n-1} d_p(I_m, Lambda[G^{-1}]),
  - G runs over GL_n(Z_p)-classes of integral G with Lambda[G^{-1}] integral, and d_p is the primitive density
    (L mod p of rank n).
  - BD's stage decomposition x^i = Sum t_ij x^j + p^{l_i} x~^i enumerates these G (Hermite form with diagonal p^{l_i}).
  - Their Smith-normal-form count bounds the number of G with exponents l by p^{beta_2+...+beta_n}.
  - Wooley's lemma bounds d_p <= 1 for odd p.
  - So only the bound on d_2 is missing.

**Lemma P2.** Let m >= n, Lambda in Sym_n(Z_2), and S_r = {L in M_{m x n}(Z/2^r) : rank_{F_2}(L mod 2) = n, L^T L == Lambda mod 2^r}.
For r >= 3, |S_{r+1}| = 2^{mn - n(n+1)/2} |S_r|. Hence d_2(I_m,Lambda) = 2^{-3(mn-n(n+1)/2)} |S_3| <= 2^{3n(n+1)/2}.

*Proof.*
- Diagonal step. |L_i + 2^r Y_i|^2 == |L_i|^2 mod 2^{r+1}, so diag(L^T L) mod 2^{r+1} depends only on L mod 2^r.
  Let S'_r be the set of L in S_r with (L^T L)_ii == Lambda_ii mod 2^{r+1}.
- Lifting from S'_r. Every element of S_{r+1} reduces into S'_r. Conversely, L + 2^r Y (Y mod 2) lies in S_{r+1} iff
  L^T Y + Y^T L == (Lambda - L^T L)/2^r mod 2. For L in S'_r the right side is symmetric with zero diagonal.
  Because L mod 2 has full column rank, Y -> L^T Y is onto M_n(F_2), and Z -> Z + Z^T is onto the alternating
  matrices. So each L in S'_r has exactly 2^{mn - n(n-1)/2} lifts.
- Equidistribution of the diagonal defect. Fix L_0 = L mod 2 and let H = {X : L_0^T X symmetric mod 2}. H acts
  freely on {L in S_r : L == L_0 mod 2} by L -> L + 2^{r-1} X.
  - For r >= 3, 2r-2 >= r+1, so (L+2^{r-1}X)^T(L+2^{r-1}X) == L^T L + 2^{r-1}(L^T X + X^T L) mod 2^{r+1}.
  - Write L^T X = Z + 2W with Z == L_0^T X symmetric. Then 2^{r-1}(L^T X + X^T L) = 2^r (Z + W + W^T), which is
    == 0 mod 2^r in every entry, so L + 2^{r-1}X stays in S_r. On the diagonal it is == 2^r Z_ii mod 2^{r+1}.
  - So the diagonal defect delta(L) = ((L^T L)_ii - Lambda_ii)/2^r mod 2, a vector in F_2^n, shifts by diag(L_0^T X).
  - X -> diag(L_0^T X) maps H onto F_2^n, because L_0^T X ranges over all symmetric matrices. So delta is
    equidistributed on each orbit, and |S'_r| = 2^{-n}|S_r|.
- Combining: |S_{r+1}| = 2^{mn-n(n-1)/2-n}|S_r|. []

Consequences:
- Prop 4.2 and `divisorcasefived` hold at p = 2 with an extra absolute factor 2^{3n(n+1)/2} (2^30 for n = 4).
  Only one prime is affected, so this is harmless.
- Prop 4.1 at p = 2: if det Lambda is odd, every solution is primitive, so nu_2 = d_2 <= 2^{3n(n+1)/2}.
- The numerics of 3.2 show the true 2-adic behaviour is far below this crude constant.

### 3.4 What I did not re-derive
- BD's Smith-normal-form count of the admissible t's at later stages ("It is now clear how to complete the
  remaining stages") was not redone line by line for general n.
- For the three beta-choices actually used (beta_2 <= l_2, beta_3 <= l_3 + m_1 - l_1, beta_4 <= m_3 - l_1 - l_2 - l_3),
  the bound is consistent with every exact case in 3.2 and with Section 1(a3), where max A/(B d^3) = 480 at all lambda.
Verdict: SURVIVES numerically; proof structure consistent.

## 4. (d) Degenerate cases and the m = n+2 extension

### 4.1 m = n+2 extension
- In the reduction formula of 3.3 the weight is |det G|_p^{m-n-1} = p^{-(m-n-1)(l_1+...+l_n)}. This is
  exactly STATUS's "each stage gains p^{-(m-n-1) l_i}". The G-count and d_p bounds are unchanged
  (Lemma P2 is stated for all m >= n).
- For n = 3, m = 5 with beta_2 <= l_2 and beta_3 <= m_2 - l_1 - l_2:
  nu_p <~ (o_p(det)+1)^3 p^{m_2 - 2l_1 - l_2 - l_3} <= (o_p(det)+1)^3 p^{o_p(g^(12))}.
  This is the bound F1 needs (STATUS writes o_p(det)^2; either power is lambda^eps).
- Numerical check (`degenerate_kill.py`): exact A(I_5,T) for 3x3 T = diag(2^{e_1},2^{e_2},2^{e_3}) and
  2^e E_3 + 2^f, with o_2(det) <= 24.
  - alpha_2(T) = A/((8pi^5/3) 2^{k/2} 0.7988 L(1,chi_{-4 or -8})) stays <= 1.87 for every T.
  - The ratio alpha_2/S_2^ext (extended Prop 4.2 sum) is <= 1.15 (at det 3) and falls to 4*10^-4 at o_2(det) = 24.
Verdict: SURVIVES.

### 4.2 2D core lemma (F1 and Section 7)
- Setup: M_2 = [[lambda,-a],[-a,2a]] and u = (-b, c), exhaustive over 0 <= b < rho^2/2, |c| < rho^2.
  The off-line condition is (adj M_2 u)_1 = a(c-2b) != 0.
- Tested rho^2 = 16, 36, 64, 100, 196, 400 with 300 values (lambda, a) each: random, gcd(lambda,a) = a, det divisible by 2^40 / 3^25 / 15! / mixed, and small lambda.
- Worst of Sum_off g/(|box| gcd(lambda,a) d(det)) is 1.04.
- Special lines: c = 2b for flag {1,2} and c = 2a for flag {1,3}. Both together force 4ab = c^2 (degenerate). Correct.
Verdict: SURVIVES.

### 4.3 F1 / F2 / F3
- F1 total: lambda^{1/2} rho^2 * rho^4 * Sum_a gcd(lambda,a) lambda^eps <~ lambda^{3/2+2eps}.
  - Checked: det M <= lambda rho^4 and L(1,chi) << log lambda (chi non-principal, 3.1).
  - Pairs: Sum_a a lambda gcd(lambda,a) <~ lambda rho^4 d(lambda).
- F2: an integral rank-3 lattice has covolume >= 1, so a non-coplanar lattice tetrahedron in V has volume >= 1/6.
  The convex hull of a cap of chordal radius r on a 2-sphere of radius R has volume <= pi r^4/(2R), which is pi/32 < 1/6 at r = R^{1/4}/2.
  - So all lattice points of S_V in a sub-cap of radius R^{1/4}/2 are coplanar, hence on one circle, hence <~ lambda^eps of them.
  - O(1) sub-caps cover a rho-cap.
- F3: points on a great circle number <~ lambda^eps.
- Numerics (`ncount`, which classifies every 4-tuple by rank):
  - Rank <= 2 tuples with distinct points: 0 at every lambda tested.
  - Rank-3 tuples with distinct points are small compared with N_5, e.g. 4.6*10^9 = 4.6 lambda^{3/2} at lambda = 10^6.
  - T_3/lambda^{3/2} stays in [34, 430] (Section 5).
Verdict: SURVIVES.

### 4.4 Step D (STATUS check-list item 5)
- Re-derivation, with P = {(a_2,d) : d | a_2(2lambda - a_2), d <= L^2}, so |P| <~ lambda^eps L:
  - For p not dividing 2lambda, d | a(2lambda-a) gives a == 0 or 2lambda mod p^k.
  - For p | 2lambda it gives a == 0 or 2lambda mod p^{ceil(k/2)}. For p = 2 with lambda odd, the modulus is 2^{k-1}.
  - So a_3 lies in <= 2^{omega(d)} classes modulo d_1^* d_2 >= sqrt(d_1) d_2, not "at most 2".
  - G^2 == 4 a_2 a_3 (mod d) puts G in <= 4^{omega(d)} classes mod some d^* >= sqrt(d).
- Then Sum g_2 <~ lambda^eps Sum_{(a_2,d) in P} d (L/(sqrt(d_1) d_2) + 1)(L/sqrt(d) + 1). Every one of the four
  products is <= L^2, using d <= L^2, so the total is <~ lambda^eps L^3.
- The g_1-weighting by t | lambda (M = t M_0, box side L/t, g_2 scales by t^2) is correct.
  Sum_{t|lambda} phi(t)/t <= d(lambda).
Verdict: SURVIVES, with the class-count correction, which is harmless since 2^{omega(d)} <~ d^eps.

## 5. (e) Numerics for N_5(lambda) and N_4(lambda)

**Program** (`ncount.c`, OpenMP, exact integer arithmetic).
- Enumerate x with |x|^2 = lambda, one representative per hyperoctahedral orbit, weighted by orbit size.
- Neighbours y = x + v with |v|^2 even and < rho^2 and 2x.v = -|v|^2.
- f(x) counts ordered (n-2)-tuples of neighbours that are pairwise close (coincidences allowed).
- Validated against an all-pairs brute force (`ncount_check.py`): n = 5 at lambda = 50, 81, 100, 257 and
  n = 4 at lambda = 50, 64, 100, 300, 1000, with exact agreement.
- For n = 5 it also reports T_3, the pair count, and the split rank 4 / coincident / rank 3 distinct / rank <= 2 distinct.
  Ranks come from an exact __int128 Gram determinant.

**Selected values (n = 5):**

| lambda | lambda mod 8 | N_5 | N_5/lambda^{3/2} | N_5/r_5 | rank-4/lambda^{3/2} | rank-4 per box point |
|---|---|---|---|---|---|---|
| 10^4 | 0 | 193,373,690 | 193 | 17.5 | 2.68 | 870 |
| 10^5 | 0 | 6,310,962,960 | 200 | 19.3 | 4.10 | 787 |
| 2*10^5 | 0 | 12,145,534,992 | 136 | 16.5 | 2.21 | 331 |
| 5*10^5 | 0 | 55,105,412,920 | 156 | 18.2 | 2.79 | 359 |
| 720720 | 0 | 126,738,521,920 | 207 | 21.5 | 4.63 | 670 |
| 10^6 | 0 | 292,502,339,370 | 293 | 26.5 | 8.93 | 1412 |
| 10^6+1 | 1 | 122,573,214,000 | 123 | 16.2 | 2.00 | 316 |
| 2^20 | 0 | 327,682,809,690 | 305 | 26.7 | 8.99 | 1525 |
| 3^13 | 3 | 1,334,027,355,440 | 663 | 41.4 | 30.4 | 4644 |
| 2*10^6 | 0 | 426,009,604,280 | 151 | 17.8 | 2.89 | 444 |
| 2^21 | 0 | 452,714,443,080 | 149 | 18.4 | 2.98 | 358 |
| 4000037 (prime) | 5 | 1,649,412,293,520 | 206 | 21.7 | 5.08 | - |

**Arithmetic fluctuation and trend.** N_5/lambda^{3/2} depends strongly on lambda mod 8 and on small odd primes.
To separate this local factor from any scale trend I averaged over windows of consecutive lambda (`window_stats.py`).
"rank-4 per box point" = rank-4 count / #(integer cap box), i.e. the mean of A(I_5,Lambda') over the box, which
removes the even-norm discretization of the box.

| window | #lambda | mean N_5/lambda^{3/2} (min, max) | mean rank-4 per box point | lambda==1 mod 8 | ==3 | ==5 | ==7 |
|---|---|---|---|---|---|---|---|
| 10000..10099 | 100 | 712 (145, 1737) | 4016 | 475 | 7550 | 1251 | 7136 |
| 100000..100099 | 100 | 434 (82, 1013) | 3369 | 327 | 5562 | 1557 | 6066 |
| 300000..300047 | 48 | 498 (115, 1156) | 3787 | 494 | 6144 | 1212 | 7058 |
| 1000000..1000023 | 24 | 488 (123, 1095) | 3968 | 669 | 7020 | 1657 | 6478 |

(The last four columns give the mean rank-4 per box point within each class mod 8.)
- The per-box mean of A(I_5,Lambda'), the quantity Steps A-E bound, is flat across two decades: 4016, 3369, 3787, 3968.
  The class means mod 8 move non-monotonically, by at most about 2x, which is consistent with small-odd-prime
  noise in samples of 3 to 13 values.
- A lambda^delta excess would show as a drift by a factor 100^delta between the first and last window; none is visible.
- The drop of N_5/lambda^{3/2} from the 10^4 window is a discretization effect. Near lambda = 10^4 the even cutoff
  equals rho^2 (smax = 10), while at 10^5 it is 16 < 17.8 = rho^2.
- Primes by class mod 8 agree (`ncount_primes.txt`; one prime per class at each of 10^4, 3*10^4, 10^5, 3*10^5,
  10^6, 2*10^6). Class means of rank-4 per box point are 488 / 5279 / 1677 / 5666 for lambda == 1 / 3 / 5 / 7 mod 8.
  At 2*10^6, N_5/lambda^{3/2} is 105 / 472 / 439 / 544.

**Prime powers** (`ncount_ppow.txt`). This is a test for geometric growth in k, which would be a counterexample.

| lambda | 3^9 | 3^10 | 3^11 | 3^12 | 3^13 | 3^13-2 | 3^13+2 | 3^13+4 | 2*3^12 |
|---|---|---|---|---|---|---|---|---|---|
| lambda mod 8 | 3 | 1 | 3 | 1 | 3 | 1 | 5 | 7 | 2 |
| N_5/lambda^{3/2} | 545 | 182 | 724 | 200 | 663 | 232 | 210 | 901 | 798 |

- 7^5, 7^6, 7^7 (7, 1, 7 mod 8) give 859, 242, 993. Per box point the rank-4 means are 10,565 and 7,759 for 7^5 and 7^7, a decrease.
- 5^6..5^9 give 204, 243, 199, 227.
- 2^14..2^21 give 312, 119, 290, 140, 341, 142, 305, 149 (even k vs odd k).
- 6^7 gives 223.
- The alternations are exactly the mod-8 class of lambda: 3^k and 7^k are 3 or 7 mod 8 for odd k and 1 mod 8 for even k.
  Neighbours of 3^13 fall in line with their own classes. r_5(3^k)/lambda^{3/2} likewise alternates between 16.0 and 9.23.
- There is no trend in k in any family.

**n = 4 sanity check** (`ncount_n4.txt`): N_4/lambda ranges from about 10^-5 (lambda = 2^k, r_4 = 24) to 142
(lambda = 3^14, where r_4/lambda = 12). N_4/r_4 is in [1, 11.8].
- For the primes 1000033, 1000003, 4000037, 9999991 (1, 3, 5, 7 mod 8), N_4/lambda = 60.0, 58.5, 60.6, 60.8,
  flat over a decade.
- This is consistent with the BD theorem N_4 <~ lambda^{1+eps}, with N_4/lambda governed by
  r_4(lambda)/lambda = 8 sigma(odd part)/lambda (times 3 for even lambda).

Verdict: numerics are CONSISTENT with N_5 <~ lambda^{3/2+eps}. There is no power excess up to lambda ~ 4*10^6
(rho^2 <= 44). The arithmetic constant varies by about 10x across residue classes; it is bounded in every family
tested (classes mod 8, primes, prime powers). As always, this is evidence and not proof.

## 6. Corrections to feed back into STATUS (none fatal)
1. Step D: "within at most 2 values" should read "<= 2^{omega(d)} classes modulo d_1^* d_2 (2 per prime power)".
2. Prop 4.2 at p = 2: replace "HEURISTIC" by Lemma P2 (Section 3.3). The same lemma covers Prop 4.1 at p = 2.
3. m = n+2: cite the reduction formula with weight |det G|_p^{m-n-1}. The F1 bound is (o_p(det)+1)^3 p^{o_p(g^(12))}.
4. Constants for the write-up: A(I_5,T_{4x4}) = 1024 alpha_2 prod_{p odd | det}(...) exactly, and
   A(I_5,T_{3x3}) = (8pi^5/3) det^{1/2} prod_p alpha_p. The core-lemma constant is C <= 10^4.
5. Step C needs no positivity of M and nothing about row 1, so it can be stated for general symmetric M.

## 7. Things tried that did not produce counterexamples (for the record)
- Core lemma with det M = 0 mod 2^40, 5^17, 16! and other smooth N; with g_1 = g_2 large (scaled matrices); with |row| at the
  maximum; with |lambda| <= 300, where the box covers D_M many times; hill-climbing on the ratio.
- Step A on matrices with large d(det) (96 to 240 divisors): the ratio to B d^3 is never above 480.
- Switching: exhaustive search for matrices bad for all three flags (none), and for two flags (96 of 36,260).
- p = 2: pure 2-power determinants up to 2^24, Jordan blocks 2^e E_3 and 2^e E_7.
- Prime-power lambda (3^k, 5^k, 7^k, 2^k, 6^k) and windows of consecutive lambda at four scales.

## 8. Code index (`targets/siegel-caps/code/killer/`)
- `core_lemma_kill.py`: item (a). Exhaustive box sums for families of M; output in `core_lemma_out_25_36_64.txt`.
- `reps.py`: exact A(I_m,T) by orbit enumeration; exact BD Prop 4.2 sum (`prop42_sum`, all orderings, option
  `extra` = m-n-1); flag bound.
- `local_p2_kill.py`: item (c), giving `local_p2_out.txt`. `degenerate_kill.py`: item (d) (2D core lemma; 3x3 alpha_2 vs extended sum).
- `switch_kill.py`: item (b), giving `switch_out.txt`.
- `ncount.c` (`gcc -O3 -march=native -fopenmp ncount.c -o ncount -lm`; `./ncount n lam...`) and `ncount_check.py`:
  item (e). Outputs: `ncount_n4.txt`, `ncount_n5.txt`, `ncount_primes.txt`, `ncount_ppow.txt`, `ncount_win_*.txt`.
  `window_stats.py` summarizes them. `box_count.py` gives the integer cap-box sizes (`box_counts.txt`).
- `gramdump.c` (same enumeration; `DUMP=1 ./gramdump 5 lam` prints each rank-4 Gram) with `stepA_box_kill.py`
  (`part1`: Step A on occurring matrices; `part2`: majorant W on the whole box). Outputs: `stepA_part*.txt`.
  The dumps themselves are large and were deleted; they regenerate in seconds to minutes.
- `run_*.sh`: the exact scan lists used (`primes_mod8.txt` holds the primes per class mod 8).
