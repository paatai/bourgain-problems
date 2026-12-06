# sidon-ave: KILLER report on claim C1 (negative answer to the literal Problem 10.3)

- Role: KILLER, first pass. CONSTRUCTOR* files were not read. Date: 2026-12-05.
- Inputs:
  - `targets/sidon-ave/NOTE.md` (locked).
  - BL = Bourgain-Lewko. Sources: the arXiv TeX 1504.05290v3 (definitions; thm:RadMajor; thm:CE and its proof in the section "A Counterexample"; pro:Ave; the Note added) and the published text (Ann. Inst. Fourier 67 (2017): Thm 1.9, (1.5), Problem 10.3, Note added).
  - `targets/sidon-union/STATUS.md` Sec. 6.1.
  - Pisier arXiv:1704.02969: Thm 1, Remark 4, Cor 5, Def 7, criterion (10)-(11), Remark 8.
  - Pisier arXiv:1602.02430: Thm 1.10 and Sec. 2.
- Code: `targets/sidon-ave/code/killer/` (4 scripts; each run's output is saved next to it as `*.out`). Python 3 with numpy, scipy (HiGHS LP) and mpmath (`iv` interval arithmetic). Reproduction steps are in Sec. 8.

## 0. Verdict list

| step | verdict | reason (evidence in the section indicated) |
|---|---|---|
| (a) meaning of "can (1.5) be reversed" | **SURVIVES** | The literal reading quantifies over all normed X and all x_j, with K = K(C,M) independent of n. The arXiv and published wording are identical. C1 answers exactly this question. The restricted readings are not touched by C1. Two of them are true: scalar or Hilbert X, and Banach lattices of finite cotype (proved in Sec. 2). Two are untouched: the self-tensor instance X = L^inf, x_j = a_j phi_j, which is what the Note needs, and the l1-level form V1. (Sec. 2) |
| (b) copies are OS / bounded / psi_2 uniformly in m | **SURVIVES** | The copies are orthonormal on {+-1}^m x Omega^m and keep the bound M exactly. The psi_2 constant is <= 1.79 C for real coefficients (<= 2.53 C for complex), independent of m and L. The explicit examples are a single global MDS, so Azuma gives psi_2 <= sqrt(16/3) directly. (Sec. 3) |
| (c) Rademacher lower bound, phi upper bound, normalization | **SURVIVES** | The formulas are correct (n = mL, m = 2^L, ln n = L ln 2 + ln L), and I found no normalization error. Exact enumeration plus interval arithmetic reproduce STATUS (f) and certify ratio >= 0.45 sqrt(L) for L = 6..22 and >= 0.47 sqrt(L) for L = 32..800 (n up to 5e243). (Sec. 4) |
| (d) uniform reverse implies Sidon, contradicting thm:CE | **SURVIVES** | kappa(Phi) <= K(1.79 C, M) for every real bounded psi_2(C) OS Phi. This contradicts thm:CE (M = 7), Pisier Thm 1 (M = 1+eps, C > sqrt(8/3)) and Pisier Cor 5 copies (M = 1, C = sqrt(16/3)). (Sec. 5) |
| (e) rate c sqrt(log n) | **lower bound SURVIVES; matching upper bound UNCLEAR** | K_n >= 0.18 sqrt(ln n) is proved for n = L 2^L. The best general upper bound I found is K_n <= sqrt2 C^2 sqrt(n). The l_inf^N bound 2C^2 sqrt(ln 2N) shows sqrt(log n) is optimal, up to an absolute factor, for every example that uses poly(n) functionals. C2 stays open. (Sec. 6) |

No step is BROKEN. I recommend wording and scope edits to C1, listed as E1-E6 in Sec. 7. None of them is a break.

## 1. Notation

- Systems: real or complex OS phi = (phi_1..phi_n) on a probability space, with ||phi_j||_inf <= M.
- psi_2(C) means ||sum a_j phi_j||_{psi_2} <= C |a|_2, using the Orlicz norm for psi_2(x) = e^{|x|^2} - 1 (BL l.73-74, "the psi_2(C') condition").
- Constants below are for real coefficients unless stated otherwise. Complex coefficients cost a factor <= sqrt2.
- K(phi) := sup_{X, x != 0} E||sum r_j x_j|| / E||sum phi_j x_j|| is the best reverse constant. K_X(phi) is the same sup with X fixed.
- kappa(phi) := sup_{a real, a != 0} |a|_1 / ||sum a_j phi_j||_inf is the Sidon constant, kappa = 1/gamma in BL's notation.
- K_n(C,M) := sup { K(phi) : phi OS of size n, bounded by M, psi_2(C) }. C1 says sup_n K_n(C,M) = infinity.

## 2. (a) What the question asks: SURVIVES

Verbatim quotes. The arXiv v3 and the published version are identical apart from labels.
- thm:RadMajor (arXiv l.127-130; published Thm 1.9): "Let $\phi_1,\phi_2,\ldots,\phi_n$ be a $\psi_2(C)$ system, uniformly bounded by $M$ and let $x_1,x_2,\ldots,x_n$ be vectors in a normed space $X$. Then [(1.5)] $\int\|\sum_j\phi_j(\omega)x_j\|d\omega \lesssim CM\int\|\sum_j r_j(\omega)x_j\|d\omega$."
- pro:Ave (arXiv l.613-614; published Problem 10.3): "Are all orthonormal $\psi_2(C)$ averages equivalent? In other words, if $\phi_1,\phi_2,\ldots,\phi_n$ are uniformly bounded, orthonormal and $\psi_2(C)$ can the inequality (1.5) be reversed?"
- Note added (arXiv l.626; published): "... This raises the problem of deciding if Rademacher-Sidonicity implies that the three or two-fold tensor is Sidon. This would follow from an affirmative answer to Problem 10.3."

Assessment of the possible readings:
1. **Literal reading.** Inequality (1.5) is quantified over every normed X and all x_j, with an n-free constant of order CM. "Reversed" therefore means: there is K(C,M) with E||sum r_j x_j|| <= K E||sum phi_j x_j|| for all such systems, all X and all x_j. "Equivalent averages" says the same thing: the two averages are uniformly equivalent norms on X^n.
   - n-independence is forced by the question. With n allowed, the statement is trivially true, since K <= sqrt2 C^2 sqrt(n) (U1, Sec. 6).
   - C1 answers this reading negatively. Its counterexamples are real, finite and orthonormal, which BL's wording requires; their spaces are X = l_inf^m.
2. **Per system: one infinite system with its own constant.** Also refuted. Take the independent product of the blocks for L = 1, 2, 3, ... This is a single bounded psi_2 OS, with uniform constants by Sec. 3, and K = infinity.
3. **Per space: K may depend on X.** Refuted for X = c_0 or l_inf. More generally it is refuted for every X without finite cotype, because such X contains l_inf^m (1+delta)-uniformly (Maurey-Pisier). [PROVED modulo that classical theorem]
4. **Scalar or Hilbert X: true, so this cannot be the intended open problem** (it confirms the NOTE's "forbidden route"). Lemma S below gives K_H <= sqrt2 C^2 for every Hilbert space H. For X = R this matches Szarek: E|sum r_j x_j| >= |x|_2/sqrt2. [PROVED, elementary]
5. **Banach lattices of finite cotype (e.g. L_q, q < infinity): true.** By Lemma Lat below, K_X <= sqrt2 C^2 kappa_X. Here kappa_{L_q} <= 1 for q <= 2 and <= sqrt(q-1) for q >= 2. So the failure in C1 is an l_inf phenomenon, and its sqrt(log) rate is the l_inf^m ~ l_{log m}^m rate. [PROVED, elementary; the general-lattice statement uses the textbook fact that finite cotype implies the upper square-function estimate, Lindenstrauss-Tzafriri II, 1.d-1.f]
6. **Self-tensor instance: X = L^inf(Omega), x_j = a_j phi_j.** This is what the Note's application needs, and C1 does not touch it.
   - For copies, both sides are additive over blocks, so there is no amplification. LHS = sum_R E_r sup|sum_k a_{R,k} r_{R,k} phi_k|, and the RHS is the same with E_{omega'} sup_omega |sum_k a_{R,k} phi_k(omega') phi_k(omega)|.
   - Given thm:RS, the instance with K = K(C,M) is equivalent to averaged ⊗2-Sidon: E_omega sup_y |sum a_j phi_j(omega) phi_j(y)| >= c|a|_1.
   - That is stronger than Pisier's ⊗2 theorem, which takes the sup in both variables. Pisier MRL Thm 1.10 gives only the sup version. Status: not settled by C1; it appears open, but I did not investigate further (outside KILLER scope).
7. **l1-level form V1 (STATUS 6.1(c)).** Untouched by C1. Copies are not at the l1 level, as STATUS itself notes.
8. **The Note's implication is not transparent.** As written, it would need the reverse inequality for the RS system itself, in the self-tensor instance. RS systems need not be psi_2, so Problem 10.3, which is about psi_2 systems, does not obviously apply. I could not reconstruct the intended deduction.
   - A uniform reverse also fails over the class of bounded RS OS. Copies of a real RS OS are RS with the same constant, because sup over (rho, omega) of |sum_R rho_R G_R(omega_R)| equals sum_R ||G_R||_inf for real G_R. The class contains non-Sidon members: thm:CE systems are RS by thm:RS.

**Lemma S (Hilbert X).**
- Statement: let phi be orthonormal and psi_2(C), and x_j in a Hilbert space H. Then E||sum r_j x_j|| <= s := (sum ||x_j||^2)^{1/2} <= sqrt2 C^2 E||sum phi_j x_j||.
- Step 1, scalar case. Let f satisfy ||f||_2 = s and ||f||_{psi_2} <= Cs. From e^u - 1 >= u^2/2 we get E f^4 <= 2C^4 s^4. Hoelder, E f^2 <= (E|f|)^{2/3} (E f^4)^{1/3}, then gives E|f| >= s/(sqrt2 C^2).
- Step 2, H-valued F = sum phi_j x_j. Write F_i for the coordinates and s_i^2 := E F_i^2, so sum_i s_i^2 = s^2. By Minkowski in L^2, E||F||^4 <= (sum_i (E F_i^4)^{1/2})^2 <= 2C^4 s^4. Also E||F||^2 = s^2 by orthonormality. The same Hoelder step finishes the proof.

**Lemma Lat (Banach lattices).**
- Statement: for any Banach lattice X (Koethe function space) and x_j in X, E||sum phi_j x_j||_X >= (sqrt2 C^2)^{-1} ||(sum |x_j|^2)^{1/2}||_X.
- Proof:
  1. E||F||_X >= ||E|F| ||_X (Bochner integral and the triangle inequality).
  2. Pointwise in s, E_omega |sum_j phi_j(omega) x_j(s)| >= |x(s)|_2/(sqrt2 C^2), by Step 1 of Lemma S.
  3. The lattice norm is monotone.
- Consequence: if E||sum r_j x_j|| <= kappa_X ||(sum|x_j|^2)^{1/2}||, then K_X <= sqrt2 C^2 kappa_X. For L_q this uses Khintchine pointwise; the constant is <= 1 for q <= 2 and <= sqrt(q-1) for q >= 2.

## 3. (b) The independent-copies construction: SURVIVES

**Setting (STATUS Prop A(1)).**
- Phi = (phi_1..phi_L) is an OS on (Omega, mu), bounded by M, psi_2(C).
- The new probability space is Omega_m = {+-1}^m x Omega^m with the product measure (uniform signs on the first factor).
- The new system is Phi^(m)_{R,k}(rho, omega) = rho_R phi_k(omega_R), for R <= m and k <= L.

**Checks.**
- (i) Orthonormal. Within a block, E[phi_k conj(phi_k')] = delta_{kk'}. Across blocks (R != R'), E[rho_R rho_R'] = 0 and the omega-factors are independent. The block signs are needed only when phi_k is not mean-zero; thm:CE's phi_0 is mean-zero anyway.
- (ii) Bounded. |Phi^(m)_{R,k}| = |phi_k(omega_R)| <= M exactly.
- (iii) psi_2, with a constant independent of m [PROVED, elementary].
  - Write Z = sum_R Y_R with Y_R = rho_R sum_k a_{R,k} phi_k(omega_R). The Y_R are independent and symmetric, with ||Y_R||_{psi_2} <= C|a_{R,.}|_2 =: K_R.
  - Lemma Psi: a symmetric Y with ||Y||_{psi_2} <= K satisfies E e^{lambda Y} <= e^{c_1 lambda^2 K^2}, where c_1 = 1/4 + (ln 2)/2.
    - If lambda^2 K^2 <= 2: cosh u <= e^{u^2/2}, and Jensen with exponent lambda^2 K^2/2 <= 1 gives the bound 2^{lambda^2 K^2/2}.
    - Otherwise: lambda y <= lambda^2 K^2/4 + y^2/K^2 gives the bound 2 e^{lambda^2 K^2/4}.
  - Hence E e^{lambda Z} <= e^{lambda^2 sigma^2/2}, with sigma^2 = 2 c_1 sum_R K_R^2.
  - The Gaussian-mixture identity E e^{Z^2/t^2} = E_g E e^{sqrt2 g Z/t} <= (1 - 2 sigma^2/t^2)^{-1/2} gives ||Z||_{psi_2} <= sqrt(8/3) sigma = sqrt((8/3)(1/2 + ln 2)) C |a|_2.
  - Result: C_0 <= **1.784** (real coefficients) and **2.523** (complex coefficients, real Phi), independent of m and of L.
  - Answer to the question "is ||sum a_k psi_k||_{psi_2} still <= C'||a||_2?": yes, with C' = C_0 C.
- (iv) **Explicit examples are single global MDS** [PROVED, elementary]. Concatenate the blocks under the product filtration.
  - Stopped walk (STATUS): |a_j phi_j| <= |a_j|/sqrt(p_j) and E[. | past] = 0. Azuma-Hoeffding then gives psi_2 <= sqrt(8/(3 min p)) <= sqrt(16/3) = 2.309, using min p >= 1/2.
  - Numerically min p >= 0.82 for L <= 800 (Table 1 and Table 2), which gives psi_2 <= 1.80.
  - Pisier Cor 5 pairs (Sec. 5): the increments are d_k = eps_k((a_k + b_k) 1_B + (a_k - b_k) 1_{B^c}), with |d_k| <= |a_k| + |b_k|, so psi_2 <= sqrt(16/3) again.
- (v) Exact machine checks.
  - Walk blocks, L <= 18: integer Gram matrix exactly diagonal; MDS exactly (atom sums); brute force over all 2^L paths (`walk_exact.py`).
  - +-1 blocks, L <= 14: Gram = N I exactly; MDS; |phi| = 1; (phi+ + phi-)/2 = eps_k 1_B (`pisier_pm1_copies.py`).

## 4. (c) Rademacher lower bound, phi upper bound, normalization: SURVIVES

- **Rademacher side.** Put x_{R,k} = a_k e_R in l_inf^m. Then E max_R |sum_k a_k r_{R,k}| >= |a|_1 P(some block matches sign(a) on supp a) = |a|_1 (1 - (1 - 2^{-s})^m), where s = |supp a| <= L. This is correct: the n = mL Rademachers are independent. Counting both +-sign(a) improves the bound to 1 - (1 - 2^{1-s})^m.
- **phi side.** E max_R |sum_k a_k phi_k(omega_R)| <= ||sum a_k phi_k||_{L^inf} = |a|_1 / kappa for an extremal a. The sup defining kappa is attained by compactness, since the denominator is > 0 by orthonormality. The block signs drop out. Correct.
- **Explicit example.**
  - Setup: Omega = {+-1}^{m x L}, m = 2^L, T = floor(theta sqrt L), theta = sqrt(2 ln 4).
  - p_k = P(|S_{k-1}| <= T) >= 1 - 2e^{-theta^2/2} = 1/2, by Azuma for the stopped walk.
  - x_{R,k} = sqrt(p_k) e_R.
  - phi side: E max_R |S^R_L| <= T + 1, pointwise; this is Pisier's (5).
  - Rademacher side: >= (1 - e^{-1}) sum_k sqrt(p_k) >= (1 - e^{-1}) L/sqrt2.
  - Size: n = mL = L 2^L, so ln n = L ln 2 + ln L.
  - Ratio >= (1 - e^{-1})(L/sqrt2)/(theta sqrt L + 1) >= **0.18 sqrt(ln n) for every L >= 1**. The minimum is 0.185 at L = 2, and the constant tends to 0.32 as L grows.
  - General n: pad with independent Rademacher functions. Taking x_j = 0 on the padding shows K does not decrease.
  - No n / L / m / log n error found.
- **STATUS (f) reproduced exactly.** At L = 6, 10, 14:
  - min p = 0.9375, 0.9219, 0.8853 (all >= 0.88);
  - max|S_L| = 5, 6, 7, against theta sqrt L + 1 = 5.08, 6.27, 7.23;
  - ||phi||_inf = 1.033, 1.042, 1.063 (all <= 1.07).

**Table 1** [NUMERICAL, exact law plus interval arithmetic] `walk_exact.py`, default L = 4..22.
- Column meanings:
  - RHS = E max_R |S^R_L|, an upper endpoint of an interval enclosure of the exact law. For L <= 10 it is also an exact rational, which was checked to lie inside the enclosure.
  - LHS = E max_R |sum_k sqrt(p_k) r_{R,k}|.
  - "cert" is a certified lower bound: integer lower bounds floor(2^40 sqrt(p_k)), justified by the contraction principle.
  - "float" is the exact law of the Rademacher sum enumerated in double precision. It is not certified. The certified crude ratios for those rows are 1.92, 2.12 and 2.32, i.e. 0.452, 0.474 and 0.494 times sqrt(L). So the certified minimum over L = 6..22 is 0.45 sqrt(L).
- L = 4 is a sanity row: the walk never stops, so the system is the Rademacher system and the ratio is 1.

| L | T | min p | max S_L | m | n | RHS | LHS | ratio >= | ratio/sqrt L | ratio/sqrt(ln n) | STATUS analytic bound |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 3 | 1.0000 | 4 | 2^4 | 64 | 3.76387 | 3.76387 cert | 1.0000 | 0.500 | 0.490 | 0.413 |
| 6 | 4 | 0.9375 | 5 | 2^6 | 384 | 4.98392 | 5.71338 cert | 1.1464 | 0.468 | 0.470 | 0.528 |
| 8 | 4 | 0.8594 | 5 | 2^8 | 2048 | 5.00000 | 7.61308 cert | 1.5226 | 0.538 | 0.551 | 0.626 |
| 10 | 5 | 0.9219 | 6 | 2^10 | 1.02e4 | 6.00000 | 9.62929 cert | 1.6049 | 0.508 | 0.528 | 0.713 |
| 12 | 5 | 0.8691 | 6 | 2^12 | 4.92e4 | 6.00000 | 11.50099 cert | 1.9168 | 0.553 | 0.583 | 0.793 |
| 14 | 6 | 0.8853 | 7 | 2^14 | 2.29e5 | 7.00000 | 13.54768 cert | 1.9354 | 0.517 | 0.551 | 0.866 |
| 16 | 6 | 0.8464 | 7 | 2^16 | 1.05e6 | 7.00000 | 15.41414 cert | 2.2020 | 0.551 | 0.591 | 0.934 |
| 18 | 7 | 0.9019 | 8 | 2^18 | 4.72e6 | 8.00000 | 17.49382 float | 2.1867 | 0.515 | 0.558 | 0.998 |
| 20 | 7 | 0.8729 | 8 | 2^20 | 2.10e7 | 8.00000 | 19.36654 float | 2.4208 | 0.541 | 0.590 | 1.058 |
| 22 | 7 | 0.8433 | 8 | 2^22 | 9.23e7 | 8.00000 | 21.20747 float | 2.6509 | 0.565 | 0.619 | 1.116 |

**Table 2** [NUMERICAL, interval-certified] `walk_exact.py 32 48 64 100 200 400 800`.
- Method: exact DP law of S_L, with the Rademacher side lower-bounded by the alignment bound (1 - (1 - 2^{1-L})^m) sum sqrt(p_k).
- Precision: at least 2L + 128 bits, to resolve 1 - 2^{1-L}.

| L | T | min p | max S_L | n | RHS | LHS (crude, cert) | ratio >= | ratio/sqrt L | ratio/sqrt(ln n) |
|---|---|---|---|---|---|---|---|---|---|
| 32 | 9 | 0.8585 | 10 | 1.37e11 | 10.00000 | 27.07933 | 2.7079 | 0.479 | 0.535 |
| 48 | 11 | 0.8421 | 12 | 1.35e16 | 12.00000 | 40.49704 | 3.3748 | 0.487 | 0.554 |
| 64 | 13 | 0.8461 | 14 | 1.18e21 | 14.00000 | 54.04821 | 3.8606 | 0.483 | 0.554 |
| 100 | 16 | 0.8227 | 17 | 1.27e32 | 17.00000 | 84.11276 | 4.9478 | 0.495 | 0.576 |
| 200 | 23 | 0.8227 | 24 | 3.21e62 | 24.00000 | 168.13915 | 7.0058 | 0.495 | 0.584 |
| 400 | 33 | 0.8228 | 34 | 1.03e123 | 34.00000 | 336.30884 | 9.8914 | 0.495 | 0.588 |
| 800 | 47 | 0.8212 | 48 | 5.33e243 | 48.00000 | 672.41182 | 14.0086 | 0.495 | 0.591 |

So the certified ratio is about 0.5 sqrt(L), roughly twice the STATUS analytic bound. That bound is valid but weaker, because it uses only the all-plus alignment and the crude estimate p_k >= 1/2.

**Table 3** [NUMERICAL, exact plus interval] `pisier_pm1_copies.py`: the M = 1 variant.
- Block: Pisier Cor 5 on {+-1}^{L+1}, i.e. 2L functions phi+-_k, all {+-1}-valued. B_{k-1} is chosen greedily as half of the atoms with the smallest |S'_{k-1}|.
- Copies: m = 4^L, n = 2L m.
- RHS = E max_R |S'^R_L|. LHS = E max_R |Bin(2L, 1/2) - L|. Both use exact laws.

| L | Gram / MDS / +-1 exact | max S'_L | n | RHS | LHS | ratio >= | ratio/sqrt(ln n) |
|---|---|---|---|---|---|---|---|
| 4 | True | 2 | 2.05e3 | 2.00000 | 3.86572 | 1.9329 | 0.700 |
| 6 | True | 3 | 4.92e4 | 3.00000 | 5.86473 | 1.9549 | 0.595 |
| 8 | True | 3 | 1.05e6 | 3.00000 | 7.86467 | 2.6216 | 0.704 |
| 10 | True | 3 | 2.10e7 | 3.00000 | 9.86466 | 3.2882 | 0.801 |
| 12 | True | 3 | 4.03e8 | 3.00000 | 11.86466 | 3.9549 | 0.889 |
| 14 | True | 4 | 7.52e9 | 4.00000 | 13.86466 | 3.4662 | 0.727 |

(Sanity: ||S'_L||_2 = sqrt(L/2) <= max|S'_L|, as it must be.)

**Table 4** [NUMERICAL, exact rationals plus intervals] `prop_a_check.py`: Prop A(2) checked directly.
- Method:
  - Sidon constants are computed by LP over sign patterns.
  - The LP optimizer a is rationalized, and kappa_a = |a|_1 / sup|sum a_k phi_k| is re-verified exactly.
  - Exact laws give LHS(m) = E max_R |<a, r_R>| and RHS(m) = E max_R |<a, phi(omega_R)>|.
  - The check is ratio >= (1 - (1 - 2^{-s})^m) kappa_a.
- Blocks: the +-1 blocks for L = 2, 3, 4, 5 (4 to 10 functions). The exact kappa_a is 2, 2, 2 and 5/2.
- Results: all checks are True. The ratio converges to kappa as m grows: L = 4, m = 4096 gives 2.000000; L = 5, m = 16384 gives 2.500000.

**Table 5** [NUMERICAL, floating LP] `lp_reverse.py`: exact reverse constants, as ground truth for tiny systems.
- Method: by the Levy/Pisier criterion (Pisier JFAA Def 7, (10)-(11)), K(phi) = min ||u||_{L^1 -> L^1} over operators u with u(phi_j) = r_j. This is an LP.
- Results:
  - K(Rademacher, n = 4) = 1.000.
  - +-1 block with L = 2 (4 functions, kappa = 2): K = 1.500. Two independent copies (8 functions): K = 1.750. Prop A forces K >= 2 in the limit.
- This shows the copy amplification of K directly.

## 5. (d) The qualitative argument: SURVIVES

- **Implication.** Suppose K* := K(C_0 C, M) < infinity for the class (C_0 C, M). Let Phi be any real OS bounded by M and psi_2(C), with L functions.
  - By Sec. 3, Phi^(m) lies in the class for every m.
  - By Sec. 4, K* >= (1 - (1 - 2^{-L})^m) kappa(Phi).
  - Letting m -> infinity gives **kappa(Phi) <= K***. So every such Phi would be Sidon, with gamma >= 1/K* for real coefficients (>= 1/(2K*) for complex coefficients, since Phi is real).
  - So "uniform reverse domination implies every bounded psi_2 OS is Sidon" is correct.
- **Contradiction, with constants.**
  - thm:CE: real OS of size n + 1, M = 7, psi_2(C_CE) with C_CE universal, kappa >= c sqrt(log n). Therefore K(1.79 C_CE, 7) = infinity.
    - I re-checked BL's proof (section "A Counterexample"): orthonormality on (Omega, Psi dmu), the psi_2 lemma, and the flat coefficients a_0 = -1/sqrt(log n), a_i = 1/n. All are fine.
    - There are only harmless typos. In the last display the W-coefficient should be -sqrt(log n)/n^{3/2}, not +log n/n^{3/2}, and "(1/n) sum a_i phi_i" should read "sum a_i phi_i". The bound <~ 1/sqrt(log n) (about 6/sqrt(log n)) holds.
    - Quantitatively, copies of thm:CE give only K >~ sqrt(log L) at size N ~ L 2^L, i.e. sqrt(log log N). The sqrt(log n) rate needs blocks with kappa ~ sqrt(L).
  - Pisier JFAA Thm 1: real MDS with ||phi||_inf <= 1 + eps and E e^{sum x phi} <= e^{(1+eps)^2 |x|^2/2}, so psi_2 <= sqrt(8/3)(1 + eps); its Sidon constant is >= delta_eps sqrt(n). Concatenated copies are again an MDS with the same mgf bound, so no C_0 loss. Therefore **K(C, M) = infinity for all C > sqrt(8/3) ~ 1.633 and M > 1** (real coefficients).
  - Pisier Cor 5 (union of two Rademacher-distributed {+-1}-valued MDS), with copies (Table 3): **K(C, 1) = infinity for C >= sqrt(16/3) ~ 2.309**, with M = 1, i.e. |phi_j| = 1.
- **Quantifier caveat.**
  - For C < 1/sqrt(ln 2) ~ 1.20 the class is empty, since Jensen gives ||f||_{psi_2} >= ||f||_2/sqrt(ln 2). So "there is no K(C,M)" must be stated for C >= C_*. The constants above give admissible C_*.
  - I do not know what happens for C in [1.20, 1.63] with M > 1. That range is irrelevant to the question as posed, where C is a fixed but arbitrary constant.

## 6. (e) The rate: lower bound SURVIVES; matching upper bound UNCLEAR

- **Lower bound** [PROVED, elementary]: K_n(sqrt(16/3), sqrt2) >= 0.18 sqrt(ln n) for n = L 2^L, and for all n after padding (Sec. 4). The certified ratio is about 0.5 sqrt(L), roughly 0.59 sqrt(ln n) (Tables 1-2). The M = 1 version gives about 0.6-0.9 sqrt(ln n) for n <= 7.5e9 (Table 3).
- **Upper bounds** [PROVED, elementary; real systems; psi_2(C) Orlicz]:
  - **U1.** K(phi) <= sqrt2 C^2 sqrt(n), for any M.
    - Rademacher side: E||sum r_j x_j|| <= sup_{||x*|| <= 1} sum_j |x*(x_j)| <= sqrt(n) sigma, where sigma := sup_{x*} (sum |x*(x_j)|^2)^{1/2}.
    - phi side: E||sum phi_j x_j|| >= sup_{x*} E|sum phi_j x*(x_j)| >= sigma/(sqrt2 C^2), by Step 1 of Lemma S.
  - **U2.** In l_inf^N, K_{l_inf^N}(phi) <= 2C^2 sqrt(ln(2N)).
    - The subgaussian maximal inequality gives E max_{i <= N} |<t_i, r>| <= max_i |t_i|_2 sqrt(2 ln 2N).
    - Also E max_i |<t_i, phi>| >= max_i E|<t_i, phi>| >= max_i |t_i|_2 / (sqrt2 C^2).
    - Lemma Lat is the lattice version.
  - **U3.** K(phi) = K_{l_inf^N}(phi) with N = 2^{n-1}.
    - Every n-dimensional normed space embeds almost isometrically into some l_inf^N.
    - Given functionals (z_i), keep one maximizer of |<z_i, eps>| for each pair +-eps. The Rademacher side is unchanged and the phi side does not increase.
    - With U2 this gives K <= 2C^2 sqrt(n ln 2), the same order as U1.
  - **U4.** If the law of (phi_j) is invariant under individual sign changes, then K <= M.
    - In that case (phi_j) has the same law as (r_j |phi_j|).
    - Jensen in phi, then contraction, gives E||sum phi_j x_j|| >= min_j E|phi_j| E||sum r_j x_j||.
    - Finally E|phi_j| >= ||phi_j||_2^2 / ||phi_j||_inf = 1/M.
- **Consequences.**
  - The copies examples use N = m <= n functionals, so by U2 they are **optimal up to an absolute factor among all examples realized in l_inf^N with N <= n^{O(1)}**. In particular this covers every "copies plus block-diagonal scalar vectors" construction.
  - Beating sqrt(log n) needs log N / log n -> infinity, i.e. superpolynomially many flat directions. It also needs sign-sensitivity (U4) and geometry outside finite-cotype lattices (Lemma Lat). This is the same "high-entropy flatness" obstruction as in sidon-union for Problem 10.4.
  - None of the tools suggested in C2 gives a matching upper bound:
    - Dudley and Talagrand / Bednorz-Latala bound phi-averages from above, which is the forward direction.
    - The reverse needs Sudakov-type minoration for E sup <t, phi>, which fails for dependent bounded systems. That failure is exactly what the example exploits.
    - Contraction needs sign-invariance (U4).
  - **Verdict for (e):** the true order of K_n lies between c sqrt(log n) and sqrt2 C^2 sqrt(n). Whether it is Theta(sqrt(log n)) is UNCLEAR (C2 open). I have no evidence either way for a polynomial lower bound.

## 7. Recommended edits to C1 (for the coordinator; none is a break)

- E1 (quantifiers). Restate C1 with explicit constant ranges:
  - For every M >= 1 and C >= sqrt(16/3), and for every M > 1 and C > sqrt(8/3), sup_n K_n(C,M) = infinity (Orlicz psi_2, real coefficients; multiply by sqrt2 for complex coefficients).
  - Quantitatively: K_n(sqrt(16/3), sqrt2) >= 0.18 sqrt(ln n).
- E2. Record the M = 1 version: {+-1}-valued systems, Pisier Cor 5 plus copies (Table 3).
- E3. Record the explicit constants: C_0 <= 1.79 in Prop A(1); the STATUS analytic bound; the certified ~0.5 sqrt(L).
- E4 (scope).
  - C1 refutes the reverse inequality in every X without finite cotype.
  - The reverse holds in Hilbert spaces (with constant sqrt2 C^2) and in Banach lattices of finite cotype (with constant sqrt2 C^2 kappa_X).
  - It is open for the self-tensor instance, which the Note needs, and for non-lattice spaces of finite cotype. V1 is untouched.
- E5. Do not present C1 as settling the Note's question about RS and ⊗2/⊗3; the Note's deduction itself is unclear (Sec. 2, item 8).
- E6. Novelty is not a mathematical issue. The argument is elementary, and STATUS Remark (e) notes that the l_inf^N Levy criterion appears in Pisier's survey. The literature role should make the final call.

## 8. Reproduction

Each run takes under 15 seconds on one CPU. Outputs are saved as `code/killer/*.out`.

```
cd targets/sidon-ave/code/killer
python3 walk_exact.py                              # Table 1  (walk_exact.out)
python3 walk_exact.py 32 48 64 100 200 400 800     # Table 2  (walk_exact_large.out)
python3 pisier_pm1_copies.py                       # Table 3  (pisier_pm1_copies.out)
python3 prop_a_check.py                            # Table 4  (prop_a_check.out)
python3 lp_reverse.py                              # Table 5  (lp_reverse.out)
```

Tags summary:

| tag | claims |
|---|---|
| PROVED (elementary, this report, unaudited) | Lemma S, Lemma Lat, Lemma Psi with C_0 <= 1.79, U1-U4, Sec. 5 implication and constants |
| NUMERICAL (exact rationals or interval arithmetic) | Tables 1 (cert rows), 2, 3, 4 |
| NUMERICAL (floating point, not certified) | Table 1 float rows, Table 5 |
| UNCLEAR | the sharp order of K_n, the self-tensor instance, non-lattice spaces of finite cotype |
