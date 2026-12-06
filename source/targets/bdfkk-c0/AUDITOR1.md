# bdfkk-c0 -- AUDITOR1 report (hostile audit of CONSTRUCTOR.md)

Project BOURGAIN72 (owner and author: Paata Ivanisvili). Auditor 1. Written 2026-12-05, 15:30 PT.

- Object: targets/bdfkk-c0/CONSTRUCTOR.md, Sections 0-9, as on disk at 14:31 PT. I read PROTOCOL.md and NOTE.md
  first.
- Independence: I did not open BLIND1.md or any other worker file for this target.
- My scripts are in targets/bdfkk-c0/code/auditor1/. They are deterministic, and each output is saved next to its
  script as `*.out`.
- My downloads (not committed) are in /agent/work/bdfkkc0_aud1/: TeX of every arXiv source below, two separately
  hosted copies of the STOC 2011 paper, and citation lists.
- "Checked" means re-derived by hand by me. NUMERICAL means an exact computer check, which is evidence, not proof.

---------------------------------------------------------------------------------------------------------------

## 0. Verdicts

| Item | Verdict |
|---|---|
| 1. Incidence input (Lewko v3 (main-prime); Miao-Xie v2) | VALID |
| 2. Theorem 1 / Corollary 1 (conditional on IT) | VALID |
| 3. Theorem 2 / Corollary 2 (unconditional) | VALID |
| 4. Match with Theorem C; "best possible c_0" | VALID WITH FIXES (wording only) |
| 5. Novelty claims and quotations | VALID WITH FIXES |

No item is INVALID. Both results survive the audit:
- R1: c_0 = 1/2 with constant 179, conditional on IT.
- R2: c_0 <= 1/2, unconditional.

Together they answer BDFKK Remark 6 conditionally on IT, exactly as CONSTRUCTOR.md says: c_0 = 1/2 is admissible
and best possible. Unconditionally, c_0 <= 1/2.

The required fixes F1-F5 (Section 6) concern citations, quotations and the novelty claim. None of them changes a
theorem, a proof or a constant. The main one is F2. The real-variable analogue of the Theorem 2 example, at every
scale including |X| <= |A|, is already published (Guth-Silier, arXiv:2112.00306). So Section 4.3(d) of CONSTRUCTOR.md
is wrong, and the novelty of R2 must be narrowed to its prime-field consequence for Theorem C.

---------------------------------------------------------------------------------------------------------------

## 1. Item 1: the incidence theorem (IT) [VALID]

### 1.1 Sources downloaded

- M. Lewko, arXiv:2609.27023:
  - v1 (22 Sep 2026): x_2609.27023v1/SzemerdiTrotterArbArXiv.tex
  - v2 (29 Sep 2026): x_2609.27023v2/szemeredi_trotter_arbitrary_fields_arXivII.tex
  - v3 (7 Oct 2026): x_2609.27023v3/incidence-explicit-constants-revised.tex
  - The dates are from the arXiv abstract page's submission history.
- C. Miao, R. Xie, arXiv:2609.35190, v1 and v2: x_2609.35190v{1,2}/poly.tex.

### 1.2 The statement used matches the source (checked)

- v3 Theorem 1 (`thm:main`, TeX lines 83-102) is quoted correctly in CONSTRUCTOR Section 2.1; only a `\Needspace`
  formatting line is omitted.
- Inequality (main-prime) (TeX line 99) is stated under "If $k=\F_p$ with $p$ prime, then for every $m,n$". The
  standing hypotheses are: k is a field, P is a finite subset of k^2, and L is a finite set of distinct affine lines
  in k^2.
- CONSTRUCTOR uses IT only in Lemma 2, with P = A x A (finite) and L' a subfamily of {l_{b,c} : b in B, c in F_p}.
  These lines are affine lines and pairwise distinct (Lemma 1(a), checked in Section 2).
- No size condition (for example mn <= p^3) is needed or used, because the term mn/p is built into (main-prime).
- The field is the prime field F_p, which is the setting of Theorem C.

### 1.3 Version history (new observation; see O1)

- v1 (TeX line 76) and v2 (TeX line 79) state Theorem 1 only with an unspecified constant: "For every field $k$ and
  every finite configuration of points and lines in $k^2$, ... I(P,\LL)\lesssim (mn)^{2/3}+m+n+\frac{mn}{p}."
- The explicit constants (3; 1, 1; 1/p over F_p; 2/p in general characteristic p) appear only in v3.
- Consequence: the exponent c_0 = 1/2 follows from any of the three versions, and from Miao-Xie Theorem 1.2, with an
  unspecified absolute constant. The constants 167 and 179 rely on v3 alone.

### 1.4 The proof of (main-prime) in v3, re-read step by step (checked)

1. Nonvertical reduction (TeX 624-633). Pass to k(t) and apply (x, y) -> (tx + y, x). This preserves incidences,
   distinctness and the characteristic, so every line becomes y = ax + b.
2. Interpolation. The space of polynomials sum_{j<=e} z^j S_j(x,y) with deg S_j <= d has dimension
   (e+1)(d+2)(d+1)/2. Each line imposes d+1 linear conditions. So a nonzero S exists as soon as (e+1)(d+2) > 2n,
   which holds for e = floor(2n/(d+2)). Replacing S by its squarefree part raises neither degree.
3. Forced multiplicity. Each coefficient c_{q,j}(z) of u^j in R_q(u,z) = S(q1+u, q2+zu, z) has degree at most e+j in
   z. It vanishes at the r(q) distinct slopes of the lines through q. Hence u^{(r(q)-e)_+} divides R_q.
4. Squarefreeness survives in K[x,y] with K = k(z). This follows from Gauss's lemma; factors involving only z become
   units.
5. Lemma `lem:roots` (TeX 490-612): sum (mu - 1)_+ <= d0*d1 <= d(d-1).
   - The proof shears the lines to horizontal and removes the factors that involve only Y.
   - Since d < p, every irreducible factor f has f_X != 0 and deg_X f_X < deg_X f, so G and G_X are coprime.
   - The functionals "u^{h_i} divides H(xi_i + u, b_i)" are independent (Lagrange interpolation in Y).
   - The space J_M = G Pol_{M-d0} + G_X Pol_{M-d1} lies in W_M and has codimension d0*d1 in Pol_M. I re-did this
     binomial identity.
6. Points with R_q identically zero. Each gives a distinct factor y - q2 - z(x - q1) of S, of z-degree 1, so
   h := |E| <= e. Also I(E, L) <= n + C(h,2) <= n + h(e+1).
7. Combining gives (eq:parameter, TeX 815): I <= m(e+1) + d(d-1) + n <= m + n + 2mn/(d+2) + d^2, for 1 <= d < p.
8. Degree choice (App. A.1, TeX 1767-1803). Take d = min(floor((mn)^{1/3}), p-1). Then d + 2 > (mn)^{1/3} in the
   subcritical case, which gives (main-subcritical) and (main).
9. Prime-field term (App. A.2, TeX 1805-1829). For mn > p^3, use sum_q r(q) = pn and
   sum_q (r(q) - n/p)^2 = sum_q r(q)^2 - n^2 <= pn - n. Cauchy-Schwarz then gives I - mn/p <= sqrt(pmn), which is at
   most (mn)^{2/3}. I re-derived this count.

I found no gap. Not done: I did not run or inspect the Lean formalization (TeX 833-849), and I did not check the
sharpness examples or the applications (not used). IT remains an unrefereed preprint, and R1 is exactly as reliable
as IT.

### 1.5 Miao-Xie (checked)

- v1 and v2 have the same Theorem 1.1 and Theorem 1.2 (v2 TeX 108-113 and 116-123). CONSTRUCTOR Section 2.2 quotes
  them correctly.
- Setting: p > 2 prime (TeX 91). "\lesssim" means an absolute constant (v2 TeX 294).
- CONSTRUCTOR Remark 3.7(c) and Section 2.3 use the threshold correctly: max{2, 16N^2/p}, since their |A| is the
  size of the point set, here N^2. The condition p > 2 is noted.

### 1.6 Numerical stress tests of IT [NUMERICAL]

For a fixed P, the largest I(P, L) over families of n distinct lines is the sum of the n largest values of |l ∩ P|.
So the tests below cover every line family. All comparisons are exact integer tests.

- `aud1_it_stress.py` (48 s):
  - Exhaustive over every point set in F_p^2, for p = 2, 3, 5 (2^4, 2^9 and 2^25 sets), and every n: IT holds. The
    largest I/RHS is 0.2555, 0.2879 and 0.3314 respectively.
  - For p = 7, 11, 13, 17, 23, 31: grids, subgroup products, conics, unions of lines, random sets and a hill climb.
    IT holds. The largest ratio is 0.4979, for the full grid at p = 31.
  - Lemma 2 holds on every examined set. The largest empirical n_t t^3/m^2 is 16.0, against 1728.
- `aud1_parametric.py` (105 s) tests the stronger per-degree inequality (eq:parameter), for every 1 <= d < p:
  - Exhaustive for p = 2, 3, 5 over all point sets, all n and all d. Structured, random and hill-climbed sets for
    p = 7, 11, 13.
  - It holds everywhere. The minimum margin is 1, attained by collinear configurations (one line through m points),
    where the inequality is tight up to +1.

### 1.7 Issues for Item 1

None required. Optional O1 is in Section 6.

---------------------------------------------------------------------------------------------------------------

## 2. Item 2: Lemma 1, Lemma 2, Lemma 3, Theorem 1, Corollary 1 [VALID, conditional on IT]

All steps were re-derived by hand.

- **Lemma 1(a), distinctness.**
  - (1, b) != 0, so l_{b,c} is a line.
  - (c, 0) lies on l_{b,c}, which forces c = c'. Then (c - b, 1) forces b = b'.
  - These are exactly the lines that are neither horizontal nor vertical, so |L_B| = Kp.
- **Lemma 1(b), line identity.** a -> ba is a bijection from A to bA when b != 0. So E(A, bA) counts solutions of
  a1 + b a2 = a3 + b a4. Grouping by c = a1 + b a2 gives sum_c r_b(c)^2, and r_b(c) = |l_{b,c} ∩ (A x A)|.
- **Lemma 1(c).** sum_c r_b(c) = N^2. Also i(l) <= N, since x is determined by y on l_{b,c}.
- **Lemma 1(d), layer cake.** This is k^2 = sum_{j<=k} (2j-1), summed and reordered.
- **Lemma 2.** The step n + mn/p = n(1 + m/p) <= tn/2 uses t >= 2(1 + m/p). Then tn/2 <= 3(mn)^{2/3} + m, so one of
  the two terms on the right is at least tn/4:
  - 3(mn)^{2/3} >= tn/4 gives n^{1/3} <= 12 m^{2/3}/t, that is n <= 1728 m^2/t^3;
  - m >= tn/4 gives n <= 4m/t.
- **Lemma 3.**
  - (a) f(x) = min(alpha, beta/x^2) is non-increasing, so sum_{j>=1} f(j) <= integral of f over (0, ∞), which equals
    2 sqrt(alpha beta).
  - (b) min(k, T)^2 <= T min(k, T) <= Tk.
- **Theorem 1.**
  - T = ceil(2(1 + N^2/p)) is at least 3 and satisfies T - 1 < 2(1 + N^2/p).
  - Low range: sum_{j<T} (2j-1) n_j = sum_l min(i(l), T-1)^2 <= (T-1) K N^2. This is also correct when T - 1 > N,
    since n_j = 0 for j > N.
  - High range: every j >= T satisfies Lemma 2's threshold with m = N^2. Markov's inequality gives n_j <= K N^2/j.
    Then 2j n_j <= min(2KN^2, 3456N^4/j^2) + 8N^2. By Lemma 3(a) with alpha = 2KN^2 and beta = 3456N^4, the sum is
    at most 8N^3 + 2 sqrt(6912) K^{1/2} N^3, and 2 sqrt(6912) = 166.28 < 167.
- **Corollary 1.**
  - Theorem 1's bound divided by N^3 K is 2/N + 2N/p + 8/K + 167/K^{1/2}.
  - With M' = min(N, K, p/N), which is at least 1 because N <= p, each term is at most its coefficient times
    M'^{-1/2}. This gives 179.
  - The case |B| > p/|A| only needs M' <= p/|A| for the |A|^4|B|/p term, so no splitting of B is needed. The case
    |A| < |B| is covered by the same inequality.

Numerical checks [NUMERICAL]:
- `aud1_exhaustive_small_p.py`:
  - Covers every nonempty A in F_p for p = 2, 3, 5, 7, 11, 13, 17, with the worst B of every size k (the top-k
    dilate energies).
  - Checked exactly for p <= 17: Theorem 1, Corollary 1 and the BKT identity.
  - Checked exactly for p <= 13: every internal inequality of the proof (line sums, layer identity, low-range bound,
    Markov bound, Lemma 2 at every j >= T), and IT on A x A.
  - All pass. The largest S/RHS(Theorem 1) is 0.0225. The largest S/(N^3 k^{1/2} + N^2 k + N^4 k/p) is 0.764.
- `aud1_algebra.py` (about 15 minutes):
  - Lemma 2 algebra on 20000 random (m, p, t): the smallest ratio of the bound to the true largest n is 1.615.
  - Lemma 3(a): the largest ratio is 0.9998, so the 2 sqrt(alpha beta) bound is essentially sharp.
  - The high-range sum bound, and T >= 3 with T - 1 < 2(1 + N^2/p) for every prime p <= 500 and every N <= p.
  - The reduction to 179 M'^{-1/2}, exactly by squaring, for every (N, K) at every prime p <= 200, plus 200000 random
    large triples (760838 triples in all).
  - All pass.
- Reruns of the constructor's `identity_check.py` and `upper_bound_scan.py` reproduce the recorded outputs byte for
  byte (`code/auditor1/rerun/`).

Remark (not an error; see O2). When |B| > p/|A|, the min-form of Corollary 1 loses against Theorem 1. Theorem 1 gives
<< (|B|^{-1/2} + |A|/p)|A|^3|B| there, which is smaller than (p/|A|)^{-1/2}|A|^3|B|. The single exponent c_0 = 1/2 is
best possible because of the regime |B| <= p/|A|, which is the regime of the example.

---------------------------------------------------------------------------------------------------------------

## 3. Item 3: Theorem 2 and Corollary 2 [VALID]

All steps were re-derived by hand.

- **(i) Distinct ratios.**
  - x y' ≡ x' y (mod p) with both products in [1, m^2] gives |x y' - x' y| < m^2 < p, so x y' = x' y. Coprimality
    then gives (x, y) = (x', y').
  - 0 is not in B, since x < p.
  - The union bound m^2 - Phi(m) <= sum_{d>=2} floor(m/d)^2 <= (pi^2/6 - 1) m^2 gives the lower bound for Phi(m).
- **(ii) Sizes.** |B| <= m^2 <= N = |A|, and p/N > m^2 >= |B|, so min(p/|A|, |B|) = |B|.
- **(iii) No wraparound and the exact formula.**
  - |y d1 + x d2| <= (x + y)(N - 1) <= 2m(N - 1) < 2mN <= m^2 N < p; the last two steps use m >= 2.
  - So the congruence holds in Z. Coprimality gives x | d1, hence d1 = s x and d2 = -s y.
  - The number of pairs with a given difference d is (N - |d|)_+, which gives the formula.
- **Lower bound.** For |s| <= N/(2m) both factors are at least N/2. There are 2 floor(N/(2m)) + 1 >= N/(2m) such s,
  so E >= N^3/(8m).
- **(iv) The constant.** Phi(m)/m >= Phi(m)^{1/2} sqrt(2 - pi^2/6). The constant 0.0744 is rigorous:
  (8 · 0.0744)^2 = 0.354263 < 0.355050 < 2 - pi^2/6, using pi^2 < 9.8697.
- **Corollary 2.**
  - Bertrand's postulate supplies p in (m^4, 2m^4] for N = m^2.
  - The example gives |B|^{c_0 - 1/2} <= C/0.0744 with |B| -> infinity, so c_0 <= 1/2.

Numerical checks [NUMERICAL]. `aud1_example.py` is an independent implementation, using difference functions in F_p.
- 22 cases with m in {2, ..., 12}, including primes just above N m^2 and much larger primes. In every case:
  - the direct F_p count equals the integer formula for every ratio;
  - all size conditions hold;
  - E >= N^3/(8m) for every b;
  - (iv) holds, checked through squares.
- Phi(m) >= 0.355083 m^2 for 2 <= m <= 3000 (smallest Phi(m)/m^2 is 0.60788). This is a check only; the proof is
  the union bound.
- Some large-p hypothesis is necessary. At m = 4, N = 16, p = 37 < 2m(N-1), the integer formula fails for 10 of the
  11 ratios.
- The rerun of the constructor's `example_check.py` is byte-identical.

Remarks (not errors; see O3 and O7):
- The hypothesis p > N m^2 is convenient, not necessary. Distinctness needs p >= m^2, formula (iii) needs
  p > 2m(N-1), and min(p/|A|, |B|) = |B| needs p > N Phi(m).
- Corollary 2 is asymptotic. From the proven bounds alone, a violation for c_0 = 0.51 and C = 179 is guaranteed only
  for m > 10^{169.3} (`aud1_example.out`, part (viii)). This is the standard meaning of "<<"; it is not a defect.

---------------------------------------------------------------------------------------------------------------

## 4. Item 4: Theorem C as stated, and the "best possible c_0" question [VALID WITH FIXES, wording only]

Checked against BDFKK v3 TeX (/agent/work/arxiv/txt/1008.4535v3.txt; only v3 is present there):
- Proposition 3 (TeX 1010-1015) has hypotheses A ⊂ F_p, B ⊂ F_p^*, |A| >= |B|, and "for some c_0 > 0". The implied
  constant is absolute.
- The extension to |A| < |B| is at TeX 1022-1030, and Remark 6 at TeX 1037-1040. Remark 6 is the sixth remark on a
  global counter.

Findings:
- **Statement.** Corollary 1 with |A| >= |B| is exactly (bour1), with c_0 = 1/2 and constant 179, for all p, A and B.
  The second display of Corollary 1 is BDFKK's extension with c_0 = 1/2.
- **Lower-bound example.** It satisfies every hypothesis of Proposition 3: B ⊂ F_p^* and |A| >= |B|. In it,
  min(p/|A|, |B|) = |B|, which tends to infinity.
- **The question is answered as stated.** The best possible value means the supremum of admissible exponents. It is
  1/2 and attained, conditionally on IT. Unconditionally the supremum is at most 1/2. CONSTRUCTOR states this
  correctly everywhere (Sections 0, 1.4, 4.2), and never drops "conditionally on IT".
- **Other normalizations.** The obstruction also defeats c_0 > 1/2 in the other secondary statements of Theorem C:
  - Glibichuk 2011 Theorem 1 (power form |A| = p^alpha, |B| = p^beta, alpha >= beta, exponent -c_2 min(beta, 1 - alpha)):
    for every fixed alpha >= beta with alpha + beta < 1, take N ≈ p^alpha and m^2 ≈ p^beta, so that N m^2 < p.
  - Murphy-Petridis 2018 (arXiv:1705.06581, TeX 288-291: |A||X| < p and sum <= |A|^3|X|^{1-eta}): here
    N Phi(m) <= N m^2 < p.
  - So the answer does not depend on which normalization of Theorem C is read (O4).

Fix required (F4): see Section 6. Bourgain's original GAFA statement was not read, by the constructor (Section 1.3,
stated honestly) or by me. The publisher's page is closed access.

---------------------------------------------------------------------------------------------------------------

## 5. Item 5: novelty claims and quotations [VALID WITH FIXES]

### 5.1 Quotations, checked against the sources

| Quote in CONSTRUCTOR | Source and location | Result |
|---|---|---|
| BDFKK Prop. 3, Remarks 5 and 6, extension | 1008.4535v3 TeX 1010-1040 | verbatim |
| STOC 2011, Proposition 1 and Remarks 2-3; "It is possible that c0 can be taken close to 1, and this would give a much better constant ε ≈ 3 · 10− 7 ." | both copies of the STOC paper (text extraction; two-column layout, lines joined) | verbatim |
| FKS: "It is conceivable that $c_0$ may be taken to be any number less than 1." and the surrounding paragraph | 2108.01794v3 TeX 346-353 (sentence at line 352) | verbatim |
| FKS Theorem C restatement | 2108.01794v3 TeX 337-343 | verbatim |
| Murphy-Petridis 2017 lemma and "This is an explicit version of Bourgain's Theorem C ..." | 1701.01635 TeX 903-909 and 948-950 | verbatim text, **wrong lemma number** (F1) |
| Glibichuk Theorems 1, 3, 4 | 1107.4679 TeX 70-75, 109-113, 120-125 (numbering Theorems 1-4 checked) | content exact, LaTeX normalized (F5) |
| Glibichuk sign typo remark | TeX line 73 prints `C_1p^{c_2\gamma}` (positive exponent) | constructor's remark correct |
| Petridis Theorem 2 (Rudnev) and "By virtue of Bourgain's Theorem C ..." | 1602.02142 TeX 146-155 (Theorem 2 checked) | content exact, LaTeX normalized (F5) |
| Mixon: "For example, if $c_0=1/2$, ..." | 1403.3427 TeX 852, Section 4 | content exact, LaTeX normalized (F5) |
| MRNS Lemma 2.3, "Bourgain formulated a similar theorem ...", sharpness remark | 1312.6438 TeX 252-258 and 466 | verbatim |
| RSS remark (`|A|^{13/4}|X|^{1/2}`) | 1607.05053 TeX 851-860 (display at line 857) | verbatim |
| MP 2018 statement of Theorem C | 1705.06581 TeX 288-291 | verbatim |
| Lewko v3 Theorem 1 and formalization paragraph; Miao-Xie Theorems 1.1, 1.2 | see Section 1 | verbatim |

### 5.2 Best published exponent: c_0 = 1/3 (confirmed, with one citation error)

- Murphy-Petridis, "A second wave of expanders in finite fields" (arXiv:1701.01635), prove
  sum_{xi in X} E^+(A, xi A) << |A|^3 |X|^{2/3} for |A| << p^{2/3} and |X| <= |A|^3. That is c_0 = 1/3 in that range.
- **The printed number is Lemma 13, not Lemma 3.** `lem:3` is only the TeX label. The environment `lem` shares the
  counter `thm` with `prop` and `cor` (TeX lines 19-22), and there is no `\setcounter`. The lemma at TeX line 903 is
  the 13th numbered environment on that counter; the earlier ones begin at lines 180, 195, 225, 313, 361, 395, 522,
  543, 671, 728, 759 and 816.
- Ford-Kutzarova-Shakan's "\cite[Lemma 13]{MP}" (TeX line 350) is therefore correct, and CONSTRUCTOR Sections 0 and
  5.1 are wrong (F1).
- Murphy-Petridis 2018 (arXiv:1705.06581, Section 7 "Theorem C over prime order fields", TeX 1397-1427) restate the
  same two prime-field results as the state of the art in 2018: Rudnev's |X|^{3/4} bound and the |X|^{2/3} bound,
  citing the survey. This is consistent with 1/3 being the best published value (O5).
- The earlier explicit values (1/10430, 1/2240, 1/308 restricted, 1/4 restricted) are correctly quoted with their
  hypotheses.
- CONSTRUCTOR correctly flags that the Murphy-Petridis lemma carries range restrictions, while FKS describe it as
  giving Proposition 3 with c_0 = 1/3.

### 5.3 Prior art for the lower-bound example (new finding; F2, F3)

L. Guth and O. Silier, "Sharp Szemerédi-Trotter constructions in the plane", arXiv:2112.00306 (Dec 2021). The
published version has DOI 10.37236/10899 (Electron. J. Combin., 2025, per the citation index metadata); I read the
arXiv TeX. It is a citer of MRNS.

Their Lemma `th:energy_ex` appears in the introduction (TeX 214-221, with O). It is restated with Θ and proved at
TeX 385-396:
> For any non-square constant $k$, and $M \leq N$ let
> \\$A_N = \qty{ x_1 + x_2 \sqrt{k} ; x_1,x_2 \in \qty[-\sqrt{N},\sqrt{N}]}$ and let $X=S \subset \frac{A_N}{A_N}$ be the slope set from the proof of Theorem \ref{th:construction}. Then $|X| \leq |A_N|^2$ and
> %
> \[ \sum_{x \in X}  E^+(A_N,xA_N) = \Theta\qty( |A_N|^3 |X|^{1/2}). \]

What this shows:
- In their construction M = N/r with 1 <= r <= N (TeX 260), and |X| = |S| = Θ(M^2) (their Lemma `th:slopes`). So the
  bound sum = Θ(|A|^3|X|^{1/2}) holds at every scale 1 <~ |X| <~ |A|^2, including Theorem C's range |X| <= |A|.
- The same paper recalls (TeX 151) that Erdős's 1946 square-lattice construction is sharp for Szemerédi-Trotter.
- The integer-interval case, A = {1..N} with X the ratios x/y for x, y <= m, is that lattice example. It is exactly
  the integer computation inside Theorem 2(iii).

Consequences:
- CONSTRUCTOR Section 4.3(d) says the real witness for sharpness of MRNS Lemma 2.3 lies at the endpoint
  |X| ≈ |A|^2, and calls Theorem 2 "the finite-field version at every scale |B| <= |A|". This implicitly presents
  the all-scale example as new. That is wrong as a statement about the literature.
- What remains new, as far as anyone has searched, is the prime-field step and what it implies:
  - embedding the integer example in F_p with p > N m^2, so that there is no wraparound and min(p/|A|, |B|) = |B|;
  - the conclusion that c_0 <= 1/2 in Theorem C;
  - the refutation of the FKS and STOC speculations.
- CONSTRUCTOR Section 5.4 already calls the example "the natural finite-field transplant of the arithmetic-progression
  example". That description is right, but the prior art must be cited and 4.3(d) corrected.

### 5.4 My own search (independent of the constructor's)

- **Citers of MRNS, arXiv:1312.6438** (50 papers, 38 with arXiv ids), which the constructor had not swept.
  TeX sources downloaded and grepped for dilate-energy sums E(A, xA), "Theorem C", c_0 = 1/2, and |X|^{1/2} or
  |B|^{1/2}:
  2112.00306, 2310.07964, 2411.10404, 2606.24583, 2608.26349, 2609.29784, 2609.33327, 2609.38244, 2610.01795,
  2610.10649, 2610.29664, 2610.33452, 2610.34254, 2611.24034, 2611.26661, 2611.30174, 2611.34837, 2611.38975.
  - The only relevant hit is Guth-Silier (Section 5.3).
  - arXiv:2609.38244 uses E^+(A, xi A) through Fourier analysis over arbitrary finite fields. It has no Theorem C
    bound.
  - arXiv:2610.01795 has |X|^{1/2} only in an unrelated incidence bound.
- **Citers of Murphy-Petridis 2017** (11), of FKS (2), of Lewko (11) and of Miao-Xie (7). The lists agree with the
  constructor's, and nothing states c_0 = 1/2 or an F_p bound of the form |A|^3|X|^{1/2}.
- **Lund-Pham-Vinh, arXiv:2311.05148** (TeX 176-191, 360-364). The conjectured sharp prime-field incidence bound is
  used only for projections (Chen's conjecture). This matches CONSTRUCTOR Section 5.2.

### 5.5 Conclusion on novelty

- **R1.** No source states c_0 = 1/2, or an F_p bound sum_b E(A, bA) << |A|^3|B|^{1/2}, conditional or not.
  - The implication "sharp prime-field Szemerédi-Trotter gives |X|^{1/2}" is implicit in Murphy-Petridis 2017. They
    follow MRNS "but we use the following lemma in place of the \ST{} theorem" (TeX 950).
  - So R1 is new as an explicit IT-conditional theorem with constants, and is shallow, as CONSTRUCTOR says (O6).
- **R2.** The prime-field statement c_0 <= 1/2 was not found. The quoted speculations ("any number less than 1";
  "close to 1") are verbatim and are refuted by R2. The example itself is classical in its integer form, and is
  published over R at all scales (F2, F3).

---------------------------------------------------------------------------------------------------------------

## 6. Issue list

### Required fixes

- **F1 (Item 5, citation error).** Sections 0 ("Novelty", second bullet) and 5.1 (bullet "c_0 = 1/3, for
  |A| << p^{2/3} ...") cite "Lemma 3 of arXiv:1701.01635". Replace with "Lemma 13 (TeX label lem:3)". The evidence is
  in Section 5.2 above.
- **F2 (Item 5, incorrect prior-art claim).** Rewrite Section 4.3(d):
  - Guth-Silier (arXiv:2112.00306, Lemma `th:energy_ex`) give sum_{x in X} E^+(A, xA) = Θ(|A|^3|X|^{1/2}) over R at
    every scale |X| = Θ(M^2), M <= N, including |X| <= |A|.
  - The integer-interval version is the classical Erdős lattice example.
  - Theorem 2's own contribution is the embedding into F_p with p > N m^2.
- **F3 (Item 5, novelty statement).**
  - Section 5.2: add a bullet "Over R, the analogue of R2: Guth-Silier 2021/2025; Erdős lattice".
  - Section 0 ("Novelty") and Section 5.4 (R2 verdict): say that the example is known in integer and real form, and
    that what was not found stated is its consequence for Theorem C over F_p (c_0 <= 1/2), together with the
    refutation of the FKS and STOC speculations.
  - The R1 statement is unaffected.
- **F4 (Item 4, wording).** Section 0 (R1: "this is Bourgain's Theorem C (BDFKK Proposition 3)") and Section 3.6:
  Bourgain's original was not read. Write "Theorem C in the form stated as BDFKK Proposition 3". Optionally add that
  the secondary statements (Glibichuk Theorem 1; FKS TeX 337-343; Murphy-Petridis 2018 TeX 288-291) agree with it up
  to normalization.
- **F5 (Item 5, quotation hygiene; PROTOCOL requires verbatim quotes).** These block quotes reproduce normalized
  LaTeX rather than the source text:
  - Glibichuk (Sections 1.3(b), 5.1): source `\Fp`, `C_1p^{c_2\gamma}`, `E_{+}(A, bA)`, `|A|^3|B|`; quoted as
    `\mathbb{F}_{p}`, `C_{1}p^{c_{2}\gamma}`, `E_{+}(A,bA)`, `|A|^{3}|B|`.
  - Petridis (Sections 1.3(e), 5.1): source `\F`, `\F \sm\{0\}`, "Bourgain's"; quoted as `\mathbb{F}_{p}`,
    `\mathbb{F}_{p}\setminus\{0\}`, "Bourgain’s".
  - Mixon (Section 5.1): source `$c_0=1/2$`, `$\epsilon_0$`; quoted as `$c_{0}=1/2$`, `$\epsilon_{0}$`.

  No word or symbol of mathematical content differs. Either paste the source text, or mark each such quote
  "(LaTeX normalized; macros expanded)".

### Optional improvements (no error)

- **O1 (Item 1).** In R1 and Section 2.3, say that the exponent c_0 = 1/2 needs only the "\lesssim" form of the
  incidence bound (Lewko v1, v2 or v3 Theorem 1; Miao-Xie Theorem 1.2), and that only the constants 167 and 179 need
  v3's explicit constants.
- **O2 (Item 2).** Remark under Corollary 1: for |B| > p/|A|, Theorem 1 gives (|B|^{-1/2} + |A|/p)|A|^3|B|, which
  is better than the min-form. Sharpness of 1/2 is witnessed only for |B| <= p/|A|, which suffices.
- **O3 (Item 3).** Record which inequality each use of p > N m^2 needs: p >= m^2 for distinctness, p > 2m(N-1) for
  (iii), and p > N Phi(m) for (ii).
- **O4 (Item 4).** Add that the example also defeats c_0 > 1/2 in Glibichuk's power normalization (alpha >= beta,
  alpha + beta < 1) and in the Murphy-Petridis 2018 normalization (|A||X| < p).
- **O5 (Item 5).** Cite Murphy-Petridis 2018, Section 7, as a second source for the prime-field state of the art.
- **O6 (Item 5).** Note in Section 5.4 that the conditional implication is implicit in Murphy-Petridis 2017
  (TeX 948-950).
- **O7 (Item 3).** Note that Corollary 2 is asymptotic: the violating m is astronomically large for c_0 near 1/2.
- **O8 (Item 5).** The sentence "It is not 1/10430 as NOTE.md and P252 say" overstates those files. They say only
  that 1/10430 is the one explicit value quoted by BDFKK, which is true. The real correction is that they omit the
  published 1/3.

---------------------------------------------------------------------------------------------------------------

## 7. Scripts (targets/bdfkk-c0/code/auditor1/)

| Script | Checks | Runtime | Result |
|---|---|---|---|
| `aud1_exhaustive_small_p.py` | every A in F_p, p <= 17, worst B of each size; Theorem 1, Corollary 1, BKT identity; all internal steps and IT for p <= 13 | about 2 min | ALL CHECKS PASSED |
| `aud1_it_stress.py` | IT exhaustively for p <= 5; structured and hill-climbed sets for p <= 31; Lemma 2 | 48 s | ALL CHECKS PASSED |
| `aud1_parametric.py` | Lewko's per-degree inequality (eq:parameter) for all d < p, exhaustive for p <= 5, structured for p <= 13 | 105 s | ALL CHECKS PASSED |
| `aud1_algebra.py` | Lemma 2 algebra, Lemma 3(a), high-range sum, T range, Corollary 1 reduction (exhaustive for p <= 200) | about 15 min | ALL CHECKS PASSED |
| `aud1_example.py` | Theorem 2 independently (F_p count = formula, sizes, N^3/(8m), (iv)); Phi bound; constant 0.0744 with rigorous pi bounds; necessity of large p; Corollary 2 thresholds | under 1 s | ALL CHECKS PASSED |
| `rerun/*.out` | the constructor's four scripts rerun | about 1 min | byte-identical to the recorded outputs |

All comparisons that decide a check use exact integers or rationals. Floats appear only in displayed ratios and in the
bisection that locates the largest n in the Lemma 2 test, which has a reported margin of at least 1.6. Python 3 and
numpy are needed.
