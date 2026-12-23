# AUDIT: permutation-invariant bodies and Question 1.9 of arXiv:2608.17302 (claim filed under P408)

Auditor: a second AI agent, not the author of the claim. Date: 22 December 2026.
Object: `CONSTRUCTOR.md` in this folder (22 December 2026, 09:15 UTC), with `scripts/` and `out_*.txt`. "l." without a file name means a line of `CONSTRUCTOR.md`.
Rules: `source/hunt-2026-12-20/AUDIT_PROTOCOL.md`. I derived every step again by hand. The computations in `audit/` are a control, not a part of the proof. No human expert has checked the claim or this audit.

## 1. Verdict

**VALID WITH MINOR FIXES.**

- Theorems A, B and C are correct as stated. I found no gap and no error in their proofs (Sections 2 to 5 of the claim).
- Theorem B with p = 2 answers Question 1.9 of J. Niksiński, arXiv:2608.17302v1, exactly as it is printed: yes, such bodies exist. A complete proof of this point is half a page; I wrote it out in Section 4, so that a person can check it quickly.
- Theorem A gives the same answer already for dyadic radii and for bodies in isotropic position.
- I found no other answer to this question in the literature up to 22 December 2026.
- The claim does not solve P408, and it says so.
- All fixes concern the text around the theorems: what is said about the balls B^q, the literature, and the range of p in Theorem C. No proof has to be repaired.

## 2. The three most serious issues

**Issue 1. The text says more about B^q than is shown.** The title says "the ellipsoid counterexample has no analogue for B^q". The label (l. 3) says "for none, in the regimes where such examples live". Section 1 of the claim shows less:

- For fixed q and fixed T, the supremum over t ≤ T is bounded independently of d. This is correct.
- For p ≥ 2, dyadic radii and radii t ≲ d^{(1−ε)/q} are covered by Theorems 1.4 and 1.5 of Niksiński's preprint.
- For 1 < p < 2 and q ∉ {2, ∞}, consider radii that grow with d but stay below the range t ≥ c(B^q)d of the comparison principle, where c(B^q) = d^{1/q}/2. Nothing that is proved or quoted excludes a blow-up there. But growing radii are exactly where Niksiński's Proposition 1.6 and Theorem A of the claim produce their blow-up, for every p.

The sentences must be restricted to bounded radii (each fixed q), and to p ≥ 2 in the two regimes above.

**Issue 2. Section 1(c) is out of date.** It says "q = ∞: p > 3/2 (BMSW)". Mirek, Szarek and Wróbel, arXiv:2609.24030v1 (21 September 2026, preprint), Theorem 1.1, prove the dimension-free bound for the cubes for every p ∈ (1,∞]. The P408 sheet already lists this paper.

**Issue 3. Theorem C is stated for too small a range of p, and "Not settled: … Theorem C for p ≤ 3/2" (l. 86) is not right.**

- *Dyadic half: true for every p ∈ (1,∞), by the same proof.* The continuous dyadic maximal function is bounded on L^p for all p ∈ (1,∞], uniformly in the dimension and in the symmetric convex body. This is (1.4) in Bourgain, Mirek, Stein, Wróbel (BMSW), arXiv:1804.07679v2, and (1.5) in Theorem 1 of their survey arXiv:1812.00153v2, which contains a proof. One line of the comparison lemma has to change, because the radii t+2c are not dyadic. For t ≥ 2ck we have (t+2c)H ⊂ (1+1/k)tH and ((1+1/k)t/(t−c))^k ≤ 2e. So M_t f is at most 2e times the average over tH' with H' = (1+1/k)H, and t stays dyadic. Then "exact order (log d)^{1/p}" holds for all p ∈ (1,∞), not only for p > 3/2.
- *Full half for 1 < p ≤ 3/2: true if a preprint is accepted.* Z. Wang, arXiv:2612.20851v2, Theorem A, states the dimension-free continuous bound for every 1 < p < ∞ and every convex body with barycentre 0. This repository already records that theorem as the answer to P054 (claimed, unrefereed). The claim does not mention it.

Smaller errors are in Section 10, for example a wrong theorem number for the ellipsoid example.

## 3. The claim as stated, the question, and the sheet

**The claim** (l. 10–17, shortened). M_t^G f(x) is the mean of f(x−y) over y ∈ tG∩Z^d; κ̃(G) is the maximum of |x|_1/d over x ∈ G∩Z^d.

- *Theorem A.* There is an absolute c > 0 such that for every d ≥ 2049 there is a permutation-invariant symmetric convex body G ⊂ R^d in isotropic position with ‖sup_{n∈Z: κ̃(2^nG) ≤ d^{−1/2}}|M_{2^n}^G|‖_{ℓ^p→ℓ^p} ≥ c(log d)^{1/p} for all p ∈ [1,∞).
- *Theorem B.* For 1 ≤ r ≤ (d+1)/3 there is a permutation-invariant symmetric convex polytope G ⊂ R^d with ‖sup_{1≤t<2}|M_t^G|‖_{ℓ^p→ℓ^p} ≥ r^{1/p}/5 for all p ∈ [1,∞).
- *Theorem C.* For p > 3/2, d ≥ 2 and every permutation-invariant symmetric convex body, the dyadic norm is at most C_p(log 2d)^{1/p} and the full norm at most C_p(d log 2d)^{1/p}. For every symmetric convex body, R > 0 and p ∈ [1,∞), the norm of sup_{R≤t<2R}|M_t^G| is at most Cd^{1/p}.

**Side by side:**

| | Text |
|---|---|
| Question 1.9, arXiv:2608.17302v1, p. 6 (TeX l. 330–335) | "Is it true that for all K>0 there exists d ∈ N and G ⊆ R^d a closed symmetric convex body, which is permutation invariant such that ‖sup_{t>0}\|M_t^G\|‖_{ℓ²(Z^d)→ℓ²(Z^d)} ≥ K." Then (l. 336): "We conjecture, although we currently have no supporting evidence, that the question above has affirmative answer." |
| Theorem B, p = 2, r = ⌊(d+1)/3⌋ | There is a permutation-invariant symmetric convex polytope G ⊂ R^d with ‖sup_{t>0}\|M_t^G\|‖_{ℓ²→ℓ²} ≥ ⌊(d+1)/3⌋^{1/2}/5. This is ≥ K for d ≥ 75K²+2. |
| Question on the P408 sheet | "Discrete dimension-free maximal bounds for ℓ^q balls B^q, q ∈ [1,∞)" |

The definitions agree. I read them in the TeX file and in the PDF of version 1, which is the newest version.

- Averages (TeX l. 174–177): t > 0 is real, and the mean is over tG∩Z^d. The claim uses the same definition.
- Convex body (l. 122): "closed, bounded, convex set with non-empty interior". The body of Theorem B is the convex hull of finitely many points and contains ±e_i.
- Permutation invariant (l. 127–130): x ∈ G implies (x_{σ(1)},…,x_{σ(d)}) ∈ G for all σ ∈ Sym(d). The claim means the same.
- Isotropic position (l. 125): (1/vol G)∫_G x_i x_j dx = δ_ij L(G)² for all i, j. So the constant is the same for all coordinates. Volume 1 is not required. The claim uses the same definition.
- Question 1.9 makes no further assumption on G.

So the answer to Question 1.9 is yes. The question of the P408 sheet is not answered, because G is not invariant under sign changes and is not a ball B^q.

## 4. Short proof of Theorem B, for a human check

This is my own derivation. The idea is that of the claim; two steps are shorter (mixed signs, and counting without exponential sums).

Let d ≥ 2, 1 ≤ r ≤ (d+1)/3 and t_s = 1+(s−1)/r for 1 ≤ s ≤ r. Write 1_S for the 0–1 vector with support S, and φ(x) = x_1+…+x_d. Let G be the convex hull of all points ±t_s^{−1}1_S with 1 ≤ s ≤ r and #S = s.

1. **Body.** G is invariant under permutations and under x → −x, and it contains ±e_i. At every vertex |x_i| ≤ 1 and |x_i−x_j| ≤ 1. So both inequalities hold on G.
2. **Lattice points.** Let 1 ≤ t < 2 and 0 ≠ z ∈ tG∩Z^d. By step 1, |z_i| < 2 and |z_i−z_j| < 2, so z = ±1_S for some S. By symmetry let z = 1_S, and put j = #S and i = min(j,r). The numbers s/t_s = rs/(r+s−1) do not decrease in s. So the maximum over G of the sum of the coordinates in S is max_s min(s,j)/t_s = i/t_i. Hence j ≤ t·i/t_i. For j ≤ r this says t ≥ t_j; for j > r it gives t > t_r. Conversely, 1_S ∈ t_jG for j ≤ r. Result: t_sG∩Z^d consists of 0 and all ±1_S with 1 ≤ #S ≤ s.
3. **Counting.** For j ≤ (d+1)/3 we have C(d,j−1) ≤ C(d,j)/2. So #(t_sG∩Z^d) ≤ 1+4C(d,s) ≤ 5C(d,s).
4. **Test function.** Let m = r+1 and let N be a multiple of m. Let f be the indicator function of A = {x ∈ {−1,…,N−1}^d : φ(x) ≡ 0 mod m}, and let B_s = {x ∈ {0,…,N−1}^d : φ(x) ≡ s mod m} for 1 ≤ s ≤ r. If x ∈ B_s and #S = s, then x−1_S ∈ A. So M_{t_s}^G f ≥ 1/5 on B_s by step 3. The sets B_s are disjoint. A box whose side length is a multiple of m contains equally many points of each residue class of φ; so #B_s = N^d/m and #A ≤ (N+m)^d/m. Hence ‖max_s M_{t_s}^G f‖_p^p ≥ 5^{−p}·r·(N/(N+m))^d·‖f‖_p^p. Let N → ∞. ∎

## 5. Step-by-step check of the claim

| No. | Step (place) | Result | What I checked |
|---|---|---|---|
| 1 | Transference (T), l. 33–34 | OK | The k_s are different residues in {1,…,m−1}, so the B_s are disjoint. For x ∈ B_s and v ∈ V_s the point x−v lies in Box_R and φ(x−v) ≡ 0. The constant δ is relative to the full set t_sG∩Z^d; the vectors −v occur only in the denominator. Counting: the term l = 0 gives (2K+1)^d/m; the other terms together are at most (m/2)^d because sin(πl/m) ≥ 2/m for 0 < l < m. So #B_s/#A → 1. The same f works for all p. |
| 2 | Lemma 2, l. 41–42 | OK | K ⊂ [−1,1]^d, so for t < 2 only vectors in {−1,0,1}^d occur. Two coordinates of opposite sign force t ≥ 2. The functional Σ_{i∈S}x_i gives gauge(1_S) = t_j for j = #S ≤ r, and gauge(1_S) > t_r for j > r. The increment of s/t_s is r(r−1)/((r+s)(r+s−1)) ≥ 0. |
| 3 | Count in Theorem B, l. 45 | OK | C(d,j−1)/C(d,j) = j/(d−j+1) ≤ 1/2 exactly for j ≤ (d+1)/3. So 1+2Σ_{j≤s}C(d,j) ≤ 1+4C(d,s) ≤ 5C(d,s). The factor 2 accounts for −v. |
| 4 | Theorem B | OK | r radii in [1,2), δ = 1/5. K is a polytope with nonempty interior, invariant under permutations and x → −x. |
| 5 | Lemma 1, l. 36–39, with s = 0 | OK | (1) uses 2^sε ≤ 1/2, 2^{s−j}k_j ≤ 2k_{s−1} for j < s, and 2^{s−j} ≤ 1/2 for j > s. The equality case is complete. For s = 0 it gives exactly {0,±e_i}. |
| 6 | #(2^sK∩Z^d) ≤ 3C(d,k_s), l. 50 | OK | 4k_{s−1} = k_s/2. There are at most (2d+1)^n points with ℓ¹-norm ≤ n. (3d)^{k/2} ≤ (d/k)^k is equivalent to 3k² ≤ d, and k_s² ≤ d/144. Case s = 0: 2d+1 ≤ 3d. So δ = 1/3 relative to the full set. |
| 7 | κ̃ and the number of levels, l. 50 | OK | κ̃(2^sK) = k_s/d ≤ d^{−1/2}. r+1 ≥ 0.109·ln d for all d ≥ 2049 (worst case: d just below 9216). So c = 1/30 works in Theorem A. |
| 8 | Step 2, set-up, l. 52 | OK | The support function of K_τ is the maximum of those of G_0 and U_τ, and the latter is affine in τ. All K_τ contain B^1 and lie in a fixed ball. So averages of polynomials are continuous in τ. K_τ is isotropic if and only if D(τ) = d(d−1)E_τx_1x_2 = 0. |
| 9 | (F1), l. 54 | OK | 3/4 ≤ 4σg(0) with σ² = d/12. The section has volume √d·g(0) ≥ (3/16)√12 = 0.6495 > 0.6. |
| 10 | (F2), l. 55 | OK | The set is {Σ(\|x_i\|−η)_+ ≤ ρ}. The part where exactly j given coordinates exceed η in absolute value has volume (2η)^{d−j}(2ρ)^j/j!. The last sum is I_0(2√y) ≤ e^{2√y}. |
| 11 | D(1) < 0, l. 57 | OK | \|φ\| ≤ ρ on K_1. Double pyramid: (2/d)d^{−1/2}·0.6(2ε)^{d−1} ≥ ε^d since 1.2·2^d ≥ d^{3/2}. Comparison with the ball: (d/(d+2))/(2πe) ≥ 1/35. Last step: 140·64^r < 144·64^r ≤ d. |
| 12 | E_0\|x\|² ≤ dε², l. 59 | OK | The maximum of a convex function is at an extreme point; 2^r ≤ dε² is the same as 4·8^r ≤ d. |
| 13 | Bounds for the sections h(y), l. 59–61 | OK | h(y) ≤ vol W_0+vol W_1 always. For \|y\| ≤ dε/8, h(y) ≥ vol W_1; this needs ρ/d ≤ ε/4, true since ρ/ε ≤ √d/6. |
| 14 | vol W_0 ≤ vol W_1, l. 62–63 | OK | η ≤ 0.264ε for d ≥ 2049. The exponent is 2√(2/3)·d^{3/4} < 1.64·d^{3/4}. At d = 2049 the upper bound for vol W_0 is e^{−546} times 0.6ε^{d−1}, and this factor decreases for d ≥ 2049. |
| 15 | D(0) > 0, l. 64 | OK | P_0(\|φ\| ≤ dε/32) ≤ 1/2, so E_0φ² ≥ d²ε²/2048, and this exceeds dε² exactly when d > 2048. |
| 16 | Isotropic version of Theorem B, l. 66 | OK | r = ⌊√d/12⌋ ≥ 3, ε = 1/2, ρ = r/t_r ≤ r. All five listed conditions hold, also r ≤ (d+1)/3, and Lemma 2 applies because U_τ ⊂ ½[−1,1]^d. |
| 17 | Comparison lemma, l. 69–70 | OK | (t−c)H is covered by the cells μ+Q, μ ∈ tH∩Λ. ((1+1/k)/(1−1/(2k)))^k ≤ 2e by Bernoulli's inequality. |
| 18 | Trivial bounds, last sentence of Theorem C, l. 71 | OK | The packing argument is correct. On [R,2R) the number of points varies by a factor ≤ 5^d, so N ≤ d·log_2 5+2. |
| 19 | Invariant subspaces, l. 72 | OK | For d ≥ 2, R1 and 1^⊥ are irreducible and not isomorphic, so 0, R1, 1^⊥, R^d are all invariant subspaces. E(t) is constant on [t_0,t_1). |
| 20 | Cases (1)–(3), l. 73–75 | OK | e_i−e_j ∈ 2t_0G from z−σ_{ij}z and convexity. The cell of Z^d∩1^⊥ lies in (d−1)t_0H. (1/d)1 ∈ t_1G by averaging over permutations. [−½,½)^d ⊂ (3d/2)t_1G. O(log 2d) dyadic radii and N = O(d log 2d) are correct. |
| 21 | Quoted continuous theorem, l. 76 | OK for p > 3/2 | The statement is (1.3) in BMSW and (1.4) in Theorem 1 of arXiv:1812.00153v2. The range is not up to date: Issue 3. |
| 22 | "What was asked", l. 21 | OK | Both quotations are verbatim. It is correct that Theorems 1.4 and 1.5 of the paper fail without invariance under sign changes, also for isotropic bodies. |
| 23 | Section 1(a) | OK | Correct for each fixed q and T. Not uniform in q: see Section 8. |
| 24 | Section 1(b) | OK | For t^q ≤ d one has κ̃(tB^q) = ⌊t^q⌋/d, so the condition κ̃ ≤ d^{−ε} is t ≲ d^{(1−ε)/q}. |
| 25 | Section 1(c) | ERROR | Out of date: Issue 2. |
| 26 | Title and label | OVERSTATED | Issue 1. |
| 27 | "BMSW, Theorem 9", l. 25 | ERROR | The ellipsoid theorem is printed as Theorem 2 (arXiv v2, p. 3); "thm:9" is only its label in the TeX file. The printed Theorem 9 (p. 26) is a different result, on Riesz transforms. |
| 28 | "Not settled", l. 86 | ERROR | Issue 3. |

## 6. Computations

**Rerun.** I ran all scripts of the claim again (`audit/rerun_constructor.txt`). Apart from running times, the results agree with `out_*.txt` in every printed digit. The scripts for Lemmas 1 and 2 use floating-point linear programming and test only vectors with entries up to 4 and 3 in absolute value.

**Independent checks** (Python 3.12, one core; outputs are in `audit/out_*.txt`):

| Script in `audit/` | What it does | Result |
|---|---|---|
| `exactlp.py` | Exact simplex method over Q. Every value is certified by a primal and a dual solution. | used below |
| `check_short_proof.py` | All steps of Section 4 above: lattice sets for d ≤ 10, and the maximal function on boxes for d ≤ 7. | confirmed |
| `check_lemma2_exact.py` | t_sK∩Z^d in Lemma 2, for U = ∅ and U = ½[−1,1]^d: all r ≤ d for d ≤ 6 with the full linear program, and all r ≤ d for d ≤ 16 with the program reduced by symmetry. Then #(t_sK∩Z^d) ≤ 5C(d,s) in integers for all d ≤ 600, s ≤ (d+1)/3. | no deviation |
| `check_lemma1_exact.py` | Lemma 1 with U = ε[−1,1]^d (the largest case) for 26 choices of (d; k_0,…,k_r), 2 ≤ d ≤ 40. All integer vectors in a finite region that contains 2^sK by convexity. | no deviation |
| `check_transference.py` | The counting error in (T), exactly, for d ≤ 7, m ≤ 13. Maximal function of the body of Theorem B by brute force for d = 2,…,5, with exact values. | (T) confirmed |
| `check_step2_constants.py` | All numerical inequalities of Section 4 of the claim for every d ≥ 2049: integers at the worst d of each block, intervals plus monotonicity for the rest. | all hold |
| `check_theoremC_small.py` | The inclusions in cases (1)–(3) of Theorem C and the packing bound for 136 random permutation-invariant polytopes in dimensions 2, 3, 4, exactly. Remark (a) of Section 1. | no deviation |
| `mc_isotropy.py` | Monte Carlo estimate of D(0), D(½), D(1) for ε = ½ and d = 10, 12, 20, 24, 60. Not rigorous. | D(1) < 0 < D(0) in all cases |

The finite search in Lemma 2 is complete: K ⊂ [−1,1]^d, so tK∩Z^d ⊂ {−1,0,1}^d for t < 2. In the runs with the full linear program the smallest gauge of a vector that Lemma 2 excludes was always exactly 2; e_1−e_2 has this gauge.

## 7. Attempts to break the claim

1. **The vectors −v.** They are in both denominators: 1+2ΣC(d,j) in Theorem B and 2C(d,k_s)+C(d,k_s) in Theorem A.
2. **Other lattice points at the same radius.** The exact lists show none beyond Lemmas 1 and 2. For the levels (1,8) the exact quotient #(2K∩Z^d)/C(d,8) is 2.63, 2.04, 2.007, 2.000 for d = 12, 16, 20, 30. For levels that are too close to each other the bound 3C(d,k_s) fails, for example for (1,2,4). This is no contradiction, because the proof uses k_s = 8^s and 3k_s² ≤ d.
3. **Extreme cases.** r = 0 in Theorem A (2049 ≤ d < 9216; the statement is then trivial but true), d = 2, p = 1, t_0 = t_1, E = R1, E = 1^⊥, bodies that are very long in the direction 1 or in 1^⊥. All are fine.
4. **Other readings of the question.** The paper does not ask for volume 1. The supremum over all t > 0 does not change if G is rescaled, so a normalization would not affect the answer. For each single G the norm is finite for p > 1, so the question is really about growth with d, and Theorem B gives this growth.
5. **Is the effect only visible in huge dimensions?** No. Let f be the indicator function of {x ∈ Box_R : φ(x) ≡ 0 mod m} with m > 2r. For this f the limit of ‖max_s M_{t_s}f‖_p/‖f‖_p as R → ∞ can be computed exactly. With p = 2 and r = ⌊(d+1)/3⌋ this shows that the ℓ² norm exceeds 1 at d = 10, 2 at d = 38, 3 at d = 86 and 5 at d = 237. The bound r^{1/2}/5 of the proof exceeds 1 from d = 77 on.
6. **Is the mechanism different from the known one?** The paper continues after Question 1.9: "Obtaining such G for large K would be interesting because it would highlight different degenerate behavior, which arises in discrete setting, than the one that is exploited in Proposition 1.6 and [7, Theorem 2]" (p. 6; [7] is BMSW). The geometry is different: in the older examples coordinates, or blocks of coordinates, enter one after another; here all coordinates are present at every radius and the number of ones grows. In the variable φ the averages behave like the two-point averages ½(δ_s+δ_{−s}) on Z, whose maximal function is unbounded on every ℓ^p(Z), p < ∞. One element is the same as in the older examples: a homomorphism from Z^d to a finite group separates the sets B_s. The claim should say both things.

I could not break Theorems A, B or C.

## 8. Relevance for P408 (Section 1 of the claim)

- **Remark (a) is correct** for each fixed q and T, and it is elementary. The bound depends on q. It is not uniform in q: if 2^q > d, the radii 1 ≤ t < 2 already give the d different sets {x ∈ {−1,0,1}^d : at most n nonzero coordinates}, n = 1,…,d. The words "for every q" should become "for every fixed q".
- **Remark (b) is correct**, but better thresholds for large radii are known: t ≥ C_q d for q ≥ 2 (arXiv:2010.07379, as listed on the sheet) and t ≥ cd^{3/2} for q = 1 (arXiv:2604.15844).
- **The examples say nothing about B^q.** They are not invariant under sign changes. The claim says this correctly.
- **The construction does not carry over to B^q.** Let V be the set of all vectors in {−1,0,1}^d with exactly k nonzero coordinates, 1 ≤ k < d. Let h be a homomorphism from Z^d to an abelian group that is constant on V. Changing one sign gives 2h(e_i) = 0; moving one coordinate gives h(e_i) = h(e_j). So h(x) depends only on the parity of φ(x), and (T) with full layers V can separate at most two levels. This is a precise form of the heuristic sentence at l. 87. It excludes this construction only, not a blow-up for B^q by other means.
- **Status of P408: no change** ("PARTIALLY SOLVED (part claimed)").
- *Side remark on the sheet.* "What remains" lists "p ≠ 2 at small radii" for q = 1. The theorem with TeX label T2 in arXiv:2604.15844 covers all p ∈ [2,∞) for radii up to d^{1−ε}. So "p < 2" would be correct.

## 9. Literature check (22 December 2026)

- **Version.** arXiv:2608.17302 has only version 1 (18 August 2026). A new download of the TeX file is identical to the copy in `../refs/`.
- **Papers that cite it.** OpenAlex lists 5, Semantic Scholar 4 of these: arXiv:2604.15844, 2608.28249, 2609.08433, 2609.10083, 2609.10763. I searched their TeX files. None treats bodies that are only permutation invariant, and none mentions an answer to Question 1.9.
- **Later papers of the same author:** arXiv:2609.10763, 2610.10247, 2612.25621. The first is about Euclidean balls and spheres in Z^d, the other two are about the continuous setting. No answer.
- **Search.** arXiv API with 18 topic queries for 18 August to 22 December 2026 (192 different papers; titles read, abstracts filtered) and further queries by author and topic, the last at 10:11 UTC; the new arXiv listings in math.CA of 22 December; web searches; the index of the repository openai/math. No answer to Question 1.9 and no similar example found.
- **Rate.** The lower bound that BMSW prove for their ellipsoids is C_p(log d)^{1/p}. Theorem B gives cd^{1/p}. By the last statement of Theorem C this is the best possible rate for the radii R ≤ t < 2R, among all symmetric convex bodies.
- **The claim's quotations** from arXiv:2608.17302, 1804.07679, 2609.08433, 2609.10083 and 2612.25621 are correct, apart from the theorem number in line 27 of the table.
- **Missing in the claim:** arXiv:2609.24030v1 (Issue 2); arXiv:2612.20851v2 and the dyadic bound (1.4) of BMSW (Issue 3).

Conclusion: as far as I can see, the answer to Question 1.9 is new.

## 10. Fixes

Required:

1. Title, label (l. 3) and heading of Section 1: restrict the statement on B^q (Issue 1). For example: "no analogue at bounded radii for fixed q; for p ≥ 2 also none at dyadic radii and at radii ≲ d^{(1−ε)/q} (Niksiński, preprint)".
2. Section 1(c): add arXiv:2609.24030v1, all p > 1, preprint (Issue 2).
3. Theorem C, l. 19, l. 76, l. 85–86: extend the dyadic half to p ∈ (1,∞), or say that it extends; mention arXiv:2612.20851v2 for the full half; correct the "Not settled" list (Issue 3).
4. l. 25: "Theorem 9" → "Theorem 2".
5. Section 1(a): "for every q" → "for every fixed q"; say that the bound depends on q and T.

Recommended:

6. l. 21: the question is at TeX l. 330–335 and the conjecture at l. 336 (the claim has 330–336 and 337). Quote also the sentence that follows it, with the comment in Section 7, item 6.
7. Section 6 of the claim: say that these checks are in floating point and with bounded entries; refer to `audit/` for the exact ones.
8. Section 1(b): add the better large-radius thresholds (Section 8 above).
9. Put the short proof of Section 4 in front, since it alone answers Question 1.9.

## 11. What I did not check

- The proofs of the quoted theorems: Bourgain and Carbery (p > 3/2), Müller, Theorems 1.4 and 1.5 of arXiv:2608.17302, and the preprints 2609.08433, 2609.10083, 2609.10763, 2609.24030, 2612.20851. I read the statements only. Theorems A and B do not use any of them; Theorem C uses only the continuous bound. According to `lit-checks/P054.md`, the constant in 2612.20851 depends on the 2026 proof of the KLS conjecture, which is also not refereed.
- The original papers of Bourgain and Carbery. I could not open Carbery's paper (ams.org and Project Euclid gave no PDF), and I used BMSW and the survey instead.
- The journal version of BMSW. The number "Theorem 2" is from arXiv v2; arXiv:2608.17302 and 2609.10763 cite the example with the same number.
- Unpublished answers. I contacted nobody. A paper that is not on arXiv or in the indexes above can be missing.
- Dimensions d ≥ 2049 by direct computation. There only the inequalities were checked.

Downloaded papers are outside the repository (`/tmp/aud`).

## 12. Suggested sheet text

For the P408 sheet, as a remark after "What remains". The status line does not change. The macros are those of the sheet.

```latex
\paragraph{Remark (22 December 2026).}
Invariance under permutations alone does not give dimension-free bounds: for every $d\ge2$ there is a
permutation-invariant symmetric convex polytope $G\subset\R^d$ such that the norm of
$\sup_{1\le t<2}|\mathcal M_t^G|$ on $\ell^p(\Z^d)$ is at least $\frac15\lfloor(d+1)/3\rfloor^{1/p}$ for every
$p\in[1,\infty)$; with $p=2$ this gives an affirmative answer to Question~1.9 of J.~Niksi\'nski,
\href{https://arxiv.org/abs/2608.17302}{arXiv:2608.17302v1} (preprint).
The proof was written by an AI agent of this project and checked by a second AI agent; no human expert has refereed it.
These bodies are not invariant under sign changes, so they say nothing about the balls $B^q$, and the question of
this sheet stays open in the ranges listed above.
```
