# sign-converse (P028): hostile audit of Theorem K, Theorem 1 and Theorem 3

Object:
- `targets/sign-converse/CONSTRUCTOR.md` (constructor, 21-22 Dec 2026):
  - section 7A, l. 647-822: Theorem K, "the project's Key Lemma KL is false";
  - section 2, l. 120-150: Theorem 1 (subset sums versus quasi-independence);
  - section 4, l. 312-337: Theorem 3 (equivalent forms of P028), with Lemma Q (l. 109) and Theorem 2 (l. 154).
- Problem sheet: `problems/p028-converse-bourgain-s-sign-sequence-theorem-sidon/problem.tex`, working tree, l. 79-88.
- Project record, where KL is defined: `/home/ubuntu/work/bourgain72/targets/sidon-signs/CONSTRUCTOR.md`, l. 338-410.
- Protocol: `source/hunt-2026-12-20/AUDIT_PROTOCOL.md`.

Auditor: independent hostile auditor (AI), 22 Dec 2026. No git command was run and nothing was posted. No human referee
has checked this report. My scripts and their outputs are in `audit/`; downloaded papers are in `audit/refs/`
(excluded from commits).

Notation. qi(A) = largest size of a quasi-independent (q.i.) subset of A, i.e. one with no nontrivial relation with
coefficients in {-1,0,1}. V(D) = largest size of a sign-shattered subset of {-1,0,1}^D. KL = "V(D) <= C_0 D for all D".
C1 = the converse of Bourgain's theorem (the question of P028).

---------------------------------------------------------------------------------------------------------------------

## 0. Bottom line

**The sheet may be corrected: KL is false.**

| Claim | Verdict |
|---|---|
| Theorem K (KL is false; V(D) has order D log D) | **VALID** |
| Theorem 1 (counting bound for subset sums) | **VALID WITH MINOR FIXES** (attribution only) |
| Theorem 3 (equivalent forms of P028) | **VALID WITH MINOR FIXES** (attribution, and the word "new") |

- **Theorem K is correct as written.** I found no error and no gap in Lemmas K1-K5 or in steps (1)-(6). All constants
  hold with margin (interval arithmetic), and every lemma passed tests for small m, mostly in exact arithmetic.
- **KL fails for a much simpler reason too.** Section 4 gives a two-line doubling argument, independent of Theorem K,
  with explicit sets and a better constant: V(2^k) >= 2^{k-1}(k+2). Together with the upper bound this gives
  V(D) = (1/2 + o(1)) D log_2 D. A second agent, given only the statement, proved it again (section 4.7).
- **Explicit finite examples exist.** All sign patterns were verified in exact arithmetic for 19 vectors in
  {-1,0,1}^6 (2^19 patterns) and for 28 vectors in {-1,0,1}^8 (2^28 patterns). The recursion gives 64 vectors for
  D = 16 and 144 for D = 32.
- **The converse is untouched.** KL was only a sufficient condition. The sets that refute it are themselves
  quasi-independent (section 4), or contain a q.i. subset of at least half their size (Theorem K).

The three most serious issues (none breaks a claim):
1. **KL fails for simple and essentially classical reasons, so Theorem K should not be advertised as a deep new fact.**
   - The doubling sets of section 4 are, up to sign, the columns of the Cantor-Mills matrices of 1966.
   - KL also contradicts published theorems directly: Bourgain's own theorem, Pisier's 1983 theorem, coin weighing
     and the Sauer-Shelah lemma together give V(D) >= c D log D (section 4.6).
   - The sheet should therefore state the explicit example. A reader can check it in a few lines.
2. **Theorems 1 and 3 overclaim novelty.**
   - Theorem 1(a) is, up to the constant, Proposition 1 of B. Bedert (Combinatorica 44 (2024)), with the same proof.
     CONSTRUCTOR l. 148 says "The count (a) is ours".
   - Form (R7) of Theorem 3 is condition (ii) of Pisier's 1983 theorem restricted to shattered sets. CONSTRUCTOR l. 16
     says "three new equivalent forms".
3. **Scope and consistency of the correction.**
   - What is false is the hypothesis V(D) = O(D). The implication "V(D) = O(D) implies the converse" stays true, but it
     is now empty.
   - The 16-page note cited on the sheet still calls V(D) = O(D) an open question in several places (section 7.4). It
     has to be corrected together with the sheet.
   - Theorem K's own sets exceed the ratio |E|/D = 3 that was already known only from D = 2^101 on. Its small
     certificates (ratio 2) are no evidence against KL.

Sentence recommended for the sheet (it replaces the fourth bullet, l. 84):

    \item The condition that the largest sign-shattered subset of \(\{-1,0,1\}^D\) has \(O(D)\) elements would imply
    the converse, but this condition is false: the maximum has order \(D\log D\), and for \(D=2^k\) there is a
    quasi-independent sign-shattered subset with \(2^{k-1}(k+2)\) elements; this closes a route to the converse and
    gives no counterexample.

---------------------------------------------------------------------------------------------------------------------

## 1. Claim as stated

**KL on the sheet** (l. 84): "Conditionally, the converse follows if the largest sign-shattered subset of
{-1,0,1}^D has O(D) elements; exact certificates give 8 for D=3 and at least 12 for D=4." The sheet's definition
(l. 79): "A is sign-shattered if every sign pattern (sign Im gamma(t))_{gamma in A} occurs."

**KL in the record**:
- l. 341: "Define V(D) := max{|E| : E subset {-1,0,1}^D \ {0}, E cap -E empty, E shattered in T^D}."
- l. 351: "CONDITIONAL (KL => C1): if V(D) <= C0 D for all D, then qi(F) >= |F|/C0 for every shattered F".
- l. 353: "Status of KL: OPEN."

**Theorem K** (l. 658-666). W_0 = 32/3. For integers K, k >= 1 with m = 2^k >= m_0(K) = (60 K^{1/3} W_0^K)^6, the rows
h_1..h_m of the Sylvester-Hadamard matrix and suitable r_1..r_{Km} in {-1,1}^m form a sign-shattered set E of (K+1)m
elements, with E cap -E empty and {r_f} quasi-independent. Consequently
- (a) V(m) >= (K+1)m; V(D) >= D log D/151 for D >= 2; V(D) <= (1/2 + o(1)) D log_2 D; "In particular KL is false."
- (b) The inequality qi(F) >= V^{-1}(|F|) gives at best c'|F|/log|F|. "The sets E themselves have qi(E) >= |E|/2, so
  they are not counterexamples to P028."

**Theorem 1** (l. 122-126). For a finite subset A of any abelian group, n = |A|, r = qi(A), Sigma(A) = set of subset
sums:
- (a) 2^r <= |Sigma(A)| <= sum_{s<=r} C(n,s)^2 <= (en/r)^{2r};
- (b) |Sigma(A)| <= exp(2an + rb) whenever e^{-b} <= a^2 (Lewko's bound);
- (c) |Sigma(A)| >= e^{kappa n} with 0 < kappa <= 2 implies r >= kappa n/(4 log(4e/kappa)).

**Theorem 3** (l. 314-324). Equivalent: (C1) the converse; (R4) qi(F) >= delta|F| for all finite shattered F;
(R6) |Sigma(F)| >= e^{kappa|F|} for these F; (R7) Q(F) := int prod_{gamma in F}(1 + Re gamma)/2 <= e^{-kappa|F|};
(R8) for these F a proportion >= e^{-c^2|F|/8} of the sign vectors eps has sup_y |sum eps_gamma gamma(y)| >= c|F|.
In (R4) and (R6)-(R8) one may restrict to F in Z.

## 2. Does it answer the sheet's question

| Sheet (l. 84) | Theorem K |
|---|---|
| "the largest sign-shattered subset of {-1,0,1}^D has O(D) elements" | V(m) >= (K+1)m for all K, m = 2^k >= m_0(K) |
| i.e. there is C_0 with V(D) <= C_0 D for all D | for every C_0 take an integer K >= C_0: V(m) > C_0 m |

1. **Same quantity.** OK. V(D)'s side conditions (0 not in E, E cap -E empty) are automatic: sin vanishes identically at
   the zero vector, and f, -f always have opposite signs. So V(D) is exactly the sheet's "largest sign-shattered
   subset". The definition of "shattered" is the same in the sheet, the record and CONSTRUCTOR (l. 81 ff., 667-669).
2. **Quantifiers.** OK. The negation of KL is "for every C_0 some D has V(D) > C_0 D". Theorem K gives this, since
   m_0(K) is finite for each K and K does not depend on m.
3. **What it does not contradict.** KL => C1 is a true implication. I checked its proof (record l. 347-352): a maximal
   q.i. X in F represents F in {-1,0,1}^X, the representation is shattered, so |F| <= V(|X|). The sheet's sentence is
   therefore not wrong but empty: its hypothesis is false.
4. **P028 itself is not decided** by any of the three theorems. CONSTRUCTOR says so (l. 8-9, 818-822).
   Theorem 1 is a tool, and Theorem 3 only reformulates the question.

---------------------------------------------------------------------------------------------------------------------

## 3. Step-by-step check

### 3A. Theorem K

Conventions: theta = pi x; sign sin(pi q) = (-1)^{floor(q)} for q not in Z; ||t|| = distance to Z; H symmetric with
H^2 = mI; M = Km; Lambda = H^{-1}Z^m.

1. **Lemma K1, signs of the h_i.** OK. At u in Lambda all <h_i,u> are integers n_i. With delta = tau H^{-1} eta one has
   <h_i, u+delta> = n_i + tau eta_i, whose sine has sign (-1)^{n_i} eta_i = eps_i. All m signs are free.
2. **Lemma K1, signs of the r_f.** OK. |delta| = tau because |eta| = sqrt(m), so |<r_f,delta>| <= sqrt(m) tau <
   ||<r_f,u>|| and no r_f crosses an integer.
3. **Lemma K1, distinctness.** OK. It is deduced from (V), not assumed. r_f = +-h_i would make <r_f,u> an integer;
   r_f = r_g and r_f = -r_g fix the relative parity (floor(-q) = -1 - floor(q)), which contradicts (V) for a suitable b.
4. **Lemma K2, the bump.** OK. With sinc(x) = sin(pi x)/(pi x): T^(nu) = (1/8) sinc^2(nu/8), so phi^(0) = 1/128 and
   w(a) = sinc^4(a/16); phi(1/2) = int T^2 = 1/12, hence W_0 = 128/12 = 32/3; P(t) = 128 phi(t+1/2) lies in [0, W_0].
   Checked exactly.
5. **Lemma K2, summation over Gamma.** OK. Gamma is a finite subgroup of (R/2Z)^M (coordinates in (2/m)Z), the Fourier
   coefficients are absolutely summable, and each term with xi != 0 is bounded by its modulus. phi(gamma_f - b_f) > 0
   forces gamma_f in (b_f + 1/4, b_f + 3/4) + 2Z, so gamma_f is not an integer and its floor has the parity of b_f.
6. **Lemma K3(i).** OK. <r_f, H^{-1}n> summed against xi equals <H^{-1}R^T xi, n>; this is in 2Z for all n iff
   R^T xi in 2HZ^m iff H R^T xi in 2mZ^m. The indicator is a character average over (Z/2m)^m.
7. **Lemma K3(ii).** OK. Fubini is justified by sum_a w(a) = W_0 < infinity.
8. **Lemma K3(iii).** OK. For fixed z the factors depend on different independent rows, so the expectation is
   Zeta(Hz)^M. Zeta is an average of values of P, hence in [0, W_0].
9. **Lemma K4.** OK. cos(pi t) <= exp(-pi^2 t^2/2) <= exp(-4t^2) on [0,1/2]; e^{-4 ell} = 1/(8MW_0). The total is
   1 + (W_0-1)/(8MW_0) + 1/(8M) <= 1 + 1/(4M).
10. **Lemma K5, reduction to a = 2^s.** OK. a' is odd, hence invertible mod 2m = 2^{k+1}. A < m gives q = m/2^s >= 2,
    and q divides 2m, so the event depends only on z mod 2m.
11. **Lemma K5, lattice step.** OK. Applying H/m turns |Hz - qn| < q sqrt(ell) into |z - 2^{-s}Hn| < rho,
    rho = sqrt(m ell)/2^s. The lattice L_s contains 2mZ^m and has (2m)^m 2^{sm} m^{-m/2} classes modulo it.
12. **Lemma K5, point count.** OK. The Gaussian bound with t = m/(2rho^2) gives (sqrt(e)(1 + sqrt(2 pi ell)/2^s))^m for
    every centre v, and the product is (sqrt(e)(2^s + sqrt(2 pi ell))/sqrt(m))^m. The union over a <= A costs a factor A.
13. **Step (1), tail of w.** OK. (2/3)(16/pi)^4 = 448.53 <= 449 and 449/4096 = 0.1096 < 1/8.
14. **Step (2), size conditions.** OK. A < m and 1 + sqrt(2 pi ell) <= 2M^{1/3} hold with large margin.
    18 sqrt(e)/60 = 0.4946 < 1/2.
15. **Step (3), mean of Omega.** OK. W_0^M = (W_0^K)^m is absorbed by the probability of bad y. e^{1/4} - 1 = 0.2840, and
    the total is < 0.29. Omega >= 0, so Markov's inequality applies.
16. **Step (4), relations among the r_f.** OK. p_s = 0 for odd s and p_s <= min(1/2, s^{-1/2}) for even s. The split at
    s = sqrt(m) works, and (2eM/s)^s is non-decreasing for s <= 2M. m^{1/4} >= 2(2e)^K follows from m >= m_0(K).
17. **Step (5), choice of R.** OK. The two failure probabilities are at most 0.29 and 0.01.
    qi(E) >= Km = K/(K+1) |E| >= |E|/2.
18. **Step (6), all D.** OK. m_0(K) <= W_0^{7K+10.4} (24.566 <= 24.618 in logarithms), 7 log W_0 = 16.57, and the
    threshold log D >= 150.6 is right. For smaller D the bound V(D) >= D suffices.
19. **Upper bound quoted in (a).** OK. I re-derived it independently (section 4.3).
20. **Part (b).** OK. V(D) >= cD log D gives V^{-1}(n) <= C n/log n. Every subset of E is a union of two q.i. sets, so
    nothing in E can be extremal for (R4).

Hostile points that I tried and that fail:
- *Structured z.* z = 0 or z in 2^{-s}HZ^m gives Zeta near W_0. Their total weight is about (W_0^K 2^s/sqrt(m))^m. This
  is exactly what Lemma K5 counts and why m must be exponential in K. Nothing is lost there.
- *Forced elements of Gamma^perp.* m e_f, and (m/2) e_f for r_f of even weight, lie in Gamma^perp for every R. For
  m >= 32 they cost nothing, since w(16j) = 0 for j != 0. For m = 8, 16 they make Omega >= 1 typical, as Remark (3) says.
- *Averaging a quantity that could be infinite or signed.* 0 <= Omega <= W_0^M.
- *Dependence of A, ell, M on R.* None; they are fixed before R is drawn.
- *Patterns realized only on a null set.* Lemma K1 produces a point where no sine vanishes, so the pattern holds on an
  open set.

### 3B. Theorem 1

1. **Lower bound in (a).** OK. A q.i. set of size r has 2^r distinct subset sums.
2. **Compression.** OK. For g in Sigma(A) take c >= 0 integral with sum c_x x = g, ||c||_1 <= n and minimal support. A
   relation sum_P x = sum_N x inside the support, |P| >= |N|, lets one move mu = min_P c_x from P to N. This keeps g
   and ||c||_1 <= n, and it shrinks the support. So the support is q.i. The argument needs no torsion-freeness. If 0 is
   in A, {0} is not q.i., so 0 never lies in a minimal support.
3. **Count.** OK. C(n,s) supports times C(n,s) positive integer vectors of sum <= n.
4. **(en/r)^{2r}.** OK (standard bound for sum_{s<=r} C(n,s), 1 <= r <= n).
5. **(b).** OK. log|Sigma| <= n h(x), h(x) = 2x log(e/x), x = r/n. For a >= 1 use h <= 2; for a < 1 the claim is
   u(1 - log u) <= 1. It is the statement of Lewko's `sums_bound`, and the proof uses the same compression as his
   `compress` (both files are in `refs/` of the constructor's folder; I read them).
6. **(c).** OK. h is increasing on (0,1], and h(kappa/(4L)) <= (kappa/2)(1 + 1/e) < kappa with L = log(4e/kappa).
7. **"The count (a) is ours" (l. 148).** FIX NEEDED (attribution). See section 6.2.

### 3C. Theorem 3

1. **C1 <=> R4.** OK as quoted. This is Theorem R of the record, which passed audit and blind reconstruction in
   December. I did not re-audit it.
2. **R4 => R7.** OK. Q(F) <= Q(X) = 2^{-|X|} for q.i. X in F (Lemma Q(iv),(v)).
3. **R7 => R6.** OK. |Sigma(F)| Q(F) >= 1 by Cauchy-Schwarz (Lemma Q(iii)).
4. **R6 => R4.** OK. Theorem 1(c) with min(kappa, 2).
5. **C1 => R8.** OK. By Theorem R, S(F) <= Phi(1) for shattered F, so every eps satisfies the inequality.
6. **R8 => R6.** OK. Theorem 2 with t = c/4 <= 1/2 gives log|Sigma| >= -c^2 n/8 + 5c^2 n/16 - log(n+1). I checked
   Theorem 2 as well: orthogonality of the Walsh functions, log|1 + tz| >= t Re z - t^2 for t <= 1/2, and the final
   count are right.
7. **Small |F| in R8 => R6.** OK. |Sigma(F)| >= 2 because 0 is not in F.
8. **Restriction to Z, and the integer form of R7.** OK. The transfer LT(b) of the record keeps shattering, qi and the
   {-1,0,1}-relations, hence also Q and |Sigma|.
9. **"three new equivalent forms" (l. 16).** FIX NEEDED (attribution). See section 6.3.

---------------------------------------------------------------------------------------------------------------------

## 4. Independent refutation of KL (audit item C)

### 4.1 Doubling lemma

**Lemma.** If E in Z^r is sign-shattered, then so is
F = {(a,a) : a in E} u {(a,-a) : a in E} u {(e_i,0) : 1 <= i <= r} in Z^{2r}, and |F| = 2|E| + r. If E is q.i., so is F.

*Proof.* Prescribe signs on F. Choose p, q in R^r such that sin<a,p> has the sign wanted for (a,a) and sin<a,q> the sign
wanted for (a,-a), for all a in E. These are open conditions, so we may also assume that no (p_i+q_i)/2 is in pi Z. For
v in {0,1}^r put theta' = (p+q)/2 + pi v and theta'' = (p-q)/2 + pi v. Then
- <a, theta' + theta''> = <a,p> + 2 pi <a,v>, so (a,a) gets the sign of sin<a,p>;
- <a, theta' - theta''> = <a,q>, so (a,-a) gets the sign of sin<a,q>;
- sin theta'_i = (-1)^{v_i} sin((p_i+q_i)/2), so v_i sets the sign of (e_i,0).

All three families are controlled at once, so F is shattered. Its elements are pairwise distinct, since equal elements
could not get different signs. For the last claim let sum x_a (a,a) + sum y_a (a,-a) + sum z_i (e_i,0) = 0 with
coefficients in {-1,0,1}. The second half gives sum x_a a = sum y_a a, and then the first half gives
2 sum x_a a + z = 0. So z is even, hence z = 0, so sum x_a a = sum y_a a = 0 and x = y = 0. QED

*Remark (agreement with the sheet's third bullet).* The last argument also works when every nonzero coefficient is an odd
integer. So the sets obtained from E = {1} carry no relation whose nonzero coefficients are all odd. They belong to the
class for which the sheet already states the converse, and their signs are even independent random variables under Haar
measure (record, moment formula M and Proposition H). So KL fails already inside a class where the converse is known.

### 4.2 Consequences

- V(2D) >= 2V(D) + D. From V(1) = 1: **V(2^k) >= 2^{k-1}(k+2)**, attained by sets that are sign-shattered and q.i.
- From the record's V(4) >= 12: V(2^k) >= 2^{k-1}(k+4) for k >= 2.
- V is non-decreasing, so V(D) >= (D/4) log_2(2D) for all D >= 1. This exceeds C_0 D as soon as D > 2^{4C_0 - 1}.
  **Hence KL is false.**
- The same proof with halves of different length (a in Z^r, b in Z^s, s <= r) gives V(r+s) >= V(r) + V(s) + min(r,s).

Lower bounds from this recursion, against my exact upper bounds (`audit/recursion_exact.py`, `audit/upper_bounds.py`):

| D | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V(D) >= | 1 | 4 | 8 | 12 | 14 | 19 | 23 | 28 | 64 | 144 | 320 |
| V(D) <= | 1 | 4 | 8 (record; mine 11) | 17 | 23 | 30 | 36 | 43 | 99 | 220 | 483 |

- D = 6 is the first dimension where the recursion gives a ratio > 3 (3 was the best ratio known before). The ratio
  passes 4, 5 and 6 at D = 22, 86 and 342.
- The formula 4(D-1), which fits the record's data for D = 2, 3, 4 (l. 365), is exceeded at D = 14.
- The note has only V(4) <= 24; the counting bound below gives V(4) <= 17.

### 4.3 Upper bound, re-derived

Let F in {-1,0,1}^D be shattered, |F| = n, of rank d. Projection to d suitable coordinates keeps the patterns and the
entries. Then 2^n <= #cells <= 2^d sum_{|J|=d} |det F_J| <= 2^d C(n,d) d^{d/2}: after a small perturbation every cell
has a unique vertex minimizing a generic linear form, a vertex is the minimum of at most one cell, and the hyperplanes of
a basis J meet in 2^d |det F_J| points of the torus. This gives n <= (1/2) D log_2 D + O(D log log D). The table in 4.2
uses the sharper bound sum_J |det F_J| <= C(n,d)^{1/2} (T/d)^{d/2} with T = sum_{f in F} |f|^2 (Cauchy-Schwarz,
Cauchy-Binet, Hadamard for the Gram matrix) and the largest possible T for n distinct vectors.
With 4.2 (for general D split D into powers of 2): **V(D) = (1/2 + o(1)) D log_2 D**. This is sharper than Theorem K(a).

### 4.4 Exact computer certificates

All with integer or rational arithmetic; a pattern counts only if floor(<f,x>) has the right parity and <f,x> is not an
integer at an explicit rational x.
- D = 2, 4, 8 from E = {1}: |F| = 3, 8, 20. All 2^3, 2^8, 2^20 patterns occur, and the sets are q.i.
- D = 5, 6, 7: |F| = 14, 19, 23. All 2^14, 2^19, 2^23 patterns occur.
- D = 8, doubling of the record's 12-set E4: |F| = 28 = 3.5 D. All 2^28 = 268435456 patterns were checked (C program).
- D = 16 and 32: |F| = 64 = 4D and 144 = 4.5D. 2000 and 300 random target patterns were realized by the recursive
  witness of 4.1. The lemma proves the rest.
- Consistency test: 2^d sum_J |det F_J| >= 2^|F| holds for the sets with D = 2, 4, 8, as it must
  (`audit/cell_count_check.py`).

### 4.5 Why small searches could not refute KL

- KL is asymptotic: no single finite set contradicts it, because C_0 is free. What a computer can show is that a given
  C_0 fails. The table shows this for every C_0 < 5.
- The constructor's certificates (m = 8, |E| = 16; m = 16, |E| = 32) have ratio 2. V(8) >= 24 and V(16) >= 48 were known.
  CONSTRUCTOR says this openly (l. 805-813). They only illustrate condition (V).
- Theorem K first applies at m = 2^56 (K = 1), and it first beats ratio 3 at m = 2^101 (K = 3). At these sizes the
  doubling sets have ratio 29 and 51.5.

### 4.6 KL already contradicts published theorems

1. {-1,0,1}^D contains q.i. sets B with |B| >= c D log D (coin weighing; Cantor-Mills 1966, Lev-Yuster 2011). The
   record says this as well (l. 409-411).
2. Every q.i. set B is a Sidon set with S(B) <= C, a numerical constant (Pisier 1983, p. 89; with a short proof by Riesz
   products in Bourgain's survey, Proposition 1, see 6.1).
3. By Bourgain's 1984 theorem the sign functions of B are equivalent to the l^1 basis, with a constant that depends only
   on the Sidon constant of B u -B (explicit in F. Piquard's expose, Publ. Math. Orsay 84-01, Expose 4, formula (3)).
   Every finite subset of B u -B has a q.i. subset of at least half its size, so that Sidon constant is bounded as well
   (Pisier's theorem; Drury's union theorem). So K(B) <= C' with C' absolute.
4. By Sauer-Shelah (lemma L6 of the record) B contains a shattered subset of size >= c(C)|B|.

Hence V(D) >= c' D log D. This is a third proof, with poor constants. It shows that the KL route could never have worked.

### 4.7 Second, blind check of the doubling lemma

I gave a second agent only the statements: the lemma of 4.1, V(2^k) >= 2^{k-1}(k+2), V(D) >= (D/4) log_2(2D), and an
upper bound C D log(2D). It had no proofs, was told not to read any project file, and was asked to refute or prove them.
- It proved all four, the lemma by the same change of variables and the upper bound by the classical region count
  (V(D) <= 6 D log_2(2D)).
- Its own scripts (`audit/blind_check/`, all rerun by me) confirm all 2^3, 2^8 and 2^20 patterns for D = 2, 4, 8. They
  also count the maps c: F -> {-1,0,1} with sum c_f f = 0 and find only c = 0. A random search for D = 8 that does not
  use the construction found all 2^20 patterns as well.
- It objected to an earlier wording of the sheet sentence ("but it is false" could be read as "the converse is false").
  The wording in section 0 is the corrected one.

This was my own subagent, not the project's official blind reconstruction.

---------------------------------------------------------------------------------------------------------------------

## 5. Computations rerun

Constructor's scripts, rerun in a copy outside the repository:
- `code/kl_identity_check.py` and `code/kl_hadamard_check.py 40`: outputs byte-identical to the saved ones.

My own scripts (`audit/`, each with its `_output.txt`), written independently:

| Script | What it checks | Result |
|---|---|---|
| `thmK_constants.py` | every numerical inequality in steps (1)-(6), interval arithmetic | all pass |
| `thmK_lemmas_exact.py` | K1-K5 in exact rational arithmetic (P is a B-spline) | all pass |
| `doubling_exact.py`, `.c` | sets of 4.4 for D = 2, 4, 8, 16, 32 | all patterns realized |
| `recursion_exact.py` | unequal doubling, D = 5, 6, 7; the record's sets for D = 2, 3, 4 | all patterns realized |
| `upper_bounds.py` | exact upper bounds for V(D) | table in 4.2 |
| `cell_count_check.py` | cell bound against the shattered sets | consistent |
| `thm1_bruteforce.py` | Theorem 1, Lemma Q, Theorem 2 by brute force | all pass |
| `blind_check/*` | the second agent's checks of the doubling sets (4.7) | all pass |

Details of `thmK_lemmas_exact.py`:
- Gamma^perp criterion K3(i) for m = 2, ..., 64; identity K3(ii) for the same m.
- K3(iii) exactly over all matrices R and all z: E_R Omega = 1.16667 (m = 8, M = 1) and 4.4375 (m = 8, M = 2), and five
  smaller cases.
- Lemma K5 by full enumeration for m = 2, 4, 8 and all a < m: the ratio (probability)/(bound) is at most 0.19.
- Lemma K2 lower bound for every b, and "Omega < 1 implies (V)" in the 10 test matrices with Omega < 1.
- Lemma K1: rational witnesses for all 2^16 patterns of the constructor's 16-set for m = 8.
- A first run reported three failures. They came from a truncation in my own comparison sum, not from the claim.

Details of `thm1_bruteforce.py`: 1400 sets in Z, Z^2, Z_N, Z_2^5, Z_4 x Z_6, Z x Z_3 (torsion and 0 in A allowed);
Theorem 2 on 60 sets in Z_N.

## 6. Literature check

I read the works below at the places cited, unless marked. "Not found" means that I did not find it; it is not a proof
of novelty.

### 6.1 Theorem K and the size of V(D)

- **D. G. Cantor, W. H. Mills**, Determination of a subset from certain combinatorial properties, Canad. J. Math. 18
  (1966), 42-48, Lemma 3 (p. 44) and its proof (p. 45): matrices B = (b_ij) over {-1,0,1} of size r = 2^k by
  2^{k-1}(k+2), built by B' = [[B, -B, I], [B, B, 0]], such that the sums sum_j b_ij x_j determine all x_j if the x_j are
  integers and x_j is 0 or 1 for j > r. In particular the columns are q.i. They are the sets of section 4.1, up to order
  and sign. This number of columns is optimal for that property (Lemma 2 and the Corollary, p. 45). The paper is about
  coin weighing; sign patterns do not occur in it.
- **V. F. Lev, R. Yuster**, On the size of dissociated bases, Electron. J. Combin. 18 (2011), #P117 (arXiv:1005.0155),
  Theorem 1: {0,1}^n has a dissociated (= q.i.) subset of size (1+o(1)) n log_2 n/log_2 9.
- **J. Bourgain**, Subspaces of l^infty_N, arithmetical diameter and Sidon sets, Lecture Notes in Math. 1153 (1985),
  96-127 (read as preprint IHES/M/85/11), Proposition 1: a dissociated (= q.i.) set has Sidon constant at most a
  numerical constant.
- **Analogous results for other classes**, VC dimension of order d log d:
  - axis-parallel boxes on the torus, ~ d log_2 d (Gillibert, Lachmann, Muellner, The VC-dimension of axis-parallel
    boxes on the torus, arXiv:2004.13861, Theorem 1.1);
  - a spiking neuron with n adjustable delays, Theta(n log n) (Maass, Schmitt, On the complexity of learning for spiking
    neurons with temporal coding, Inform. and Comput. 153 (1999), 26-46, Theorems 2.2 and 2.4, Corollary 2.5).
- **Not found**: the statement that the largest sign-shattered subset of {-1,0,1}^D has order D log D, or Theorem K's
  construction (Hadamard rows plus random rows). Searches covered VC dimension of sine classes and of toric
  arrangements, sign rank, dissociated sets, coin weighing and Bourgain's sign sequences.
- **Assessment.** The result is new only as a statement. It is an immediate corollary of classical facts (4.1, 4.6). What
  is not implied by them is the specific statement that Hadamard rows plus random sign vectors are shattered.

### 6.2 Theorem 1

- **B. Bedert**, On unique sums in abelian groups, Combinatorica 44 (2024), 269-298 (arXiv:2303.15134v2, section 3):
  - Proposition 1 (p. 5): |Sigma(Z)| <= C(|Z|, dim Z) C(|Z| + dim Z, dim Z) for every finite multiset Z in an abelian
    group, where dim Z = qi(Z);
  - Corollary 1 (p. 5): |Sigma(Z)| <= (4|Z|/dim Z)^{2 dim Z};
  - Lemma 4 (p. 6): the representation with minimal support has dissociated support. The proof ("support-compression")
    is the one in CONSTRUCTOR.
- So Theorem 1(a) is known up to the constant (e instead of 4; the sum of C(n,s)^2 is at most Bedert's product). (b) is
  Lewko's statement (AI-developed, Lean-checked, not refereed), and (c) follows formally from (a).

### 6.3 Theorem 3

- **G. Pisier**, Arithmetic characterizations of Sidon sets, Bull. Amer. Math. Soc. (N.S.) 8 (1983), 87-89, Theorem 1
  (p. 88): Lambda (not containing 0) is Sidon iff "(ii) There is a number theta < 1 such that, for all finite subsets A
  of Lambda, we have sum_{s>=0} 2^{-s} R_s(0,A) <= 2^{theta|A|}". R_s(0,A) counts the {-1,0,1}-relations of A with
  support of size s. Since 2^{|A|} Q(A) = sum_s 2^{-s} R_s(0,A), (R7) is condition (ii) for shattered sets only.
- Conditions (iii) and (iv) there bound sup_g R(g,A) and the l^2 norm of R(.,A). They are close to (R6).
- (R8) is a density version of "randomly Sidon". "If Lambda is randomly Sidon then it is Sidon" is Rider's theorem, as
  quoted in Pisier's survey arXiv:1607.01053, Theorem 9.1. I did not read Rider's paper.
- The equivalences are correct and useful. Together with Theorem R, the forms (R6) and (R7) are what Pisier's theorem
  suggests for this problem. "New" should be replaced by "equivalent forms, after Pisier".

### 6.4 Status of the converse

- L. Eriksson, The converse of Bourgain's sign-sequence theorem for compact abelian groups, AIRR
  ARR-2026-4ZYPFCET0B93P83H v1, 16 Dec 2026. **AI-developed and unrefereed.** It claims the full converse. The hunt lists
  it as "not confirmed" (LITERATURE.md, lit/L09.md).
- I did not audit it. It does not mention V(D) or KL, and it does not conflict with Theorem K: if it is right, the
  converse holds although KL fails.
- The recommended sentence is true in either case. Line 79 of the sheet ("is not decided") may need attention once that
  paper has been audited.

### 6.5 Seen only in abstracts, snippets or citations

Lindstroem 1964 and 1965 (coin weighing), Erdos-Renyi 1963, Soederberg-Shapiro 1963, Rider 1975. Do not cite them on the
basis of this report.

---------------------------------------------------------------------------------------------------------------------

## 7. What to change

### 7.1 The sheet

Replace the fourth bullet (l. 84) by the sentence in section 0. Every part of it is proved:
- "would imply the converse": record l. 351, checked in section 2, item 3;
- "is false", "order D log D": sections 4.1-4.3; also Theorem K and, for the upper bound, the note's Prop. V(c);
- "a quasi-independent sign-shattered subset with 2^{k-1}(k+2) elements": sections 4.1 and 4.2, and exact computation
  for k <= 3;
- "no counterexample": a counterexample needs finite shattered sets whose q.i. subsets have only o(|F|) elements (the
  sheet's first bullet), and here the whole set is q.i.

The sheet also says "The proofs are written up in the note" (l. 88). This is not true of the new bullet until the note
is updated. Until then, add the reason as a second sentence of the bullet: "(If \(E\subset\{-1,0,1\}^r\) is
sign-shattered, so is \(\{(a,a),(a,-a):a\in E\}\cup\{(e_i,0):i\le r\}\subset\{-1,0,1\}^{2r}\). Starting from
\(\{1\}\), this gives, up to sign, the columns of the matrices of Cantor and Mills, 1966.)"

The values V(3) = 8 and V(4) >= 12 remain true. They may stay in a parenthesis or be dropped.

### 7.2 Fallback that uses Theorem K only

    \item The condition that the largest sign-shattered subset of \(\{-1,0,1\}^D\) has \(O(D)\) elements would imply
    the converse, but this condition is false: the maximum has order \(D\log D\); the sign-shattered sets that show
    this contain quasi-independent subsets of at least half their size, so this closes a route to the converse and
    gives no counterexample.

### 7.3 Label

The section of the sheet is labelled "verified (passed hostile audit and blind reconstruction)" (l. 77). The new sentence
has passed this audit, and its lemma was proved blind by a second agent (4.7). Whether this counts as the project's blind
reconstruction is for the coordinator to decide. The earlier gate file (`final_audit/PUBLIC_TEXTS_GATE.md`, l. 56) asked
for a label "claimed, not independently reconstructed" on the old bullet. The present sheet does not have that label.

### 7.4 Other places that state the KL route (I changed none of them)

- `problem.pdf` of P028 has to be rebuilt.
- The 16-page note cited on the sheet (`/home/ubuntu/work/bourgain72/paper/sidon_signs/sidon_signs.tex`):
  - l. 51 (abstract) and l. 101 (introduction): "linear growth ... would imply the converse";
  - l. 517 (Corollary cor:KL) stays true but is empty; l. 525 "We do not know whether V(D) = O(D)" is outdated;
  - l. 537-538 and 584: V(4) <= 24 improves to V(4) <= 17, and sup V(D)/D is infinite, not only >= 3;
  - l. 551 (fit 4(D-1)) and l. 559 (random-model heuristic) are settled;
  - l. 568, Prop. prop:counter(b) "V(D)/D -> infinity": always true, so it is no restriction on a counterexample;
  - l. 583, Question (2): answered (no; yes with c = 1/2 + o(1) for log_2).
- README.md, problems.yaml, project_status.yaml, recorded_results.yaml and scripts/target_pages.py do not mention the
  route. No change is needed there.
- Internal files: hunt ATTEMPTS.md l. 58-62 (its description of Theorem 1 also needs the attribution to Bedert),
  LOG.md l. 476, STATE.md l. 65.

### 7.5 CONSTRUCTOR.md

- Theorem 1: attribute (a) to Bedert (Proposition 1, Corollary 1, Lemma 4). Say that only the constant is improved.
  Delete "The count (a) is ours".
- Theorem 3: replace "three new equivalent forms" by "three equivalent forms"; cite Pisier 1983, Theorem 1(ii), at (R7).
- Theorem K: add the doubling lemma, which gives (a) with a better constant and a short proof, and mention
  Cantor-Mills.

---------------------------------------------------------------------------------------------------------------------

## 8. Verdict

- **Theorem K: VALID.** No fix is needed for correctness. KL is false.
- **Theorem 1: VALID WITH MINOR FIXES.** (1) Attribute (a) to Bedert. (2) Delete the claim of originality in l. 148.
- **Theorem 3: VALID WITH MINOR FIXES.** (1) Attribute (R7) to Pisier 1983, Theorem 1(ii). (2) Replace "new" in l. 16.

Not covered: Theorem R and the lemmas L1-L6 and LT of the record, beyond checking that they are quoted correctly; the
other results of CONSTRUCTOR.md (Lemma F, Theorem 2', Propositions E, R, G, Z, Z2, Z3, S, Theorems D, D' and their
corollaries); the claimed proof of the full converse in 6.4.
