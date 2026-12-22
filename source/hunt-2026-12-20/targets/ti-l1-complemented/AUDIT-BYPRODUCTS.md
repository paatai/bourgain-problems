# AUDIT of BYPRODUCTS-2.md (uniform versions; extension of a theorem of Cheung, Hatami, Zhao, Zilberstein)

Hostile auditor, 22 December 2026. AI-generated. No human has checked this report.
Audited file: `ti-l1-complemented/BYPRODUCTS-2.md`, sha256 `22581cfe7ada1abc3cf14a7cb42fbafdb2f87959f68d374aa296a9cc03061ce2`.
Numbers of statements and formulas without a source refer to `papers/p010-translation-invariant-subspaces-isomorphic-l1.tex`, sha256 `3f228b40...`.
CHZZ = T.-M. Cheung, H. Hatami, R. Zhao, I. Zilberstein, *Boolean functions with small approximate spectral norm*, Discrete Anal. 2024:6 (read as arXiv:2409.10634v1; this file has the layout and the page numbers of the journal; page images of pp. 3, 4, 19).
HMP86 = B. Host, J.-F. Méla, F. Parreau, *Analyse harmonique des mesures*, Astérisque 135-136 (1986). HP78a = B. Host, F. Parreau, seminar of the Ecole Polytechnique 1977-78, exposes 21-22.

STATE: final. Second pass over all proofs done.

## 0. Verdict

**VALID WITH MINOR FIXES.** Fact 1, Fact 2, Fact 3, the transfer, Theorem A, Theorem B and both parts of Theorem C are correct as stated. I found no gap. The fixes (Section 7) concern credit and wording; one recommended change of the definition makes it translation invariant and costs nothing.

Short answers to the four questions:

1. CHZZ ask the question on p. 4 and p. 19. Theorem C answers its **abelian half** in the form in which their Theorem 2 is printed (a bound l(k, M, eps) exists and does not depend on the group). It does **not** give an explicit bound. For F_2^n it is therefore weaker than what their proof gives (tower bound, Remark 2). Non-abelian groups are not treated.
2. All proofs are correct.
3. For **one** group the dichotomy is known (Host and Parreau 1978, 1986). The **uniform** statement for all locally compact abelian groups, with finitely many elements x_1,...,x_k, was not found in the literature.
4. A separate short note is justified. In the P010 paper nothing has to be changed.

## 1. The question of CHZZ, side by side with Theorem C

CHZZ, p. 3: "**Theorem 2.** For every k, M in N and eps in [0, 1/2), there exists l = l(k, M, eps) in N such that the following holds. If A subset G satisfies ||1_A||_{A,eps} <= M, then (i) either A or A^c is not k-affine connected, in which case
||1_A||_A >= sqrt(k)/2; (ii) or both A and A^c are k-affine connected, in which case A has coset complexity at most l. In particular, ||1_A||_A <= 3^l." Here G = F_2^n in the whole paper.
CHZZ, p. 3, Remark 2: "Our proof results in the bound l(k, M, eps) <= Tower_2(O(Mk/(1-2eps)))".

CHZZ, p. 4 (end of Section 1.1): "It seems conceivable that with a proper generalization of the notion of affine connectivity, Theorem 2 can similarly be generalized to all locally compact Abelian groups, or even all locally compact groups. We defer this to future research."

CHZZ, p. 19, Section 4 "Concluding remarks and open problems", first item: "Can Theorem 2 be extended to all locally compact Abelian groups, or more generally to all locally compact groups? As we discussed in Section 1.1, we believe this is possible."
Second item: "Is the tower type bound in Theorem 2 necessary or is it an artifact of our proof?"

| CHZZ, Theorem 2 | BYPRODUCTS-2, Theorem C |
|---|---|
| G = F_2^n | every locally compact abelian group H |
| hypothesis: \|\|1_A\|\|_{A,eps} <= M | hypothesis: g in B(H), \|\|g\|\| <= M, \|1_A - g\| <= eps_0. For finite groups the same |
| k-affine connected (k+1 vectors b_0,...,b_k) | k-connected (k elements); see Section 2 |
| (ii): coset complexity <= l(k,M,eps), l does not depend on n | at most l(k,M,eps_0) open cosets, l does not depend on H and A |
| (i): \|\|1_A\|\|_A >= sqrt(k)/2 | \|\|1_A\|\|_{B(H)} >= c sqrt(k) - 1 |
| proof gives a tower bound for l (Remark 2, not part of the theorem) | no explicit bound |

CHZZ, p. 4, describe the corresponding step for exact idempotents in the same way: Cohen's theorem "left open whether the coset complexity of A is uniformly bounded", and Green and Sanders "resolved the uniformity question", with a function l that "does not depend on the choice of the underlying group G". So uniformity in the group is what they ask for, and Theorem C has it.
The explicit bound is a second, separate question (second item). Theorem C says nothing about it, nothing about the third item (Conjecture 1 on large cosets inside A or A^c) and nothing about non-abelian groups.
The authors expected a positive answer ("we believe this is possible"). So the theorem confirms an expectation.

## 2. Definition of k-connected

- In F_2^n the vectors x_eps, eps in {-1,0,1}^k, are the partial sums. (a) says that x_1,...,x_k are linearly independent. If sigma(eps) = 1, then |eps| is odd, and every set of odd size carries signs with sum 1. So (b) says that all sums of an odd number >= 3 of the x_j are outside D.
  This is the negation of the condition in CHZZ, **Remark 1**, with k-1 in place of k. OK (also checked by program, 2400 cases).
- CHZZ, **Definition 1** speaks of *affine* independence, Remark 1 of *linear* independence. For the same k this is not the same. Example: D = {x, y, x+y} with independent x, y and k = 2. There are no three independent elements in D, but a_0 = x, a_1 = x+y, a_2 = y violate Definition 1 (the only sum with |T| = 2 is 0).
  The two versions agree up to a change of k by 1. So Remark 1 of CHZZ is not literally equivalent to their Definition 1. This does not matter for Theorem C, and the by-product says "up to a change of k by 1".
- **But with (a) the notion "k-connected" is not translation invariant**, although hypothesis and conclusion of Theorem C are. Example in F_2^3: D = {x, y, x+y} is 3-connected, D+z with z independent of x, y is not.
  Better is (a'): *x_eps is not 0 for every eps != 0 in {-1,0,1}^k with sigma(eps) = 0.* Then the notion is translation invariant, and in F_2^n it is exactly Definition 1 of CHZZ with k-1 in place of k (program: 2400 cases). Theorem C remains true with (a'), by the same proof:
  - First part: (a) implies (a'), so a set that is k-connected with (a') is k-connected with (a).
  - Second part: only (a') is needed. We have int |P| <= (1/pi) int_0^{2 pi} int R_{e^{i theta} a} dt dtheta = 2 sum { c_eps(a) : x_eps = 0, sigma(eps) = 0 } = 2, and the relations used in 3.1 below have sigma = 0.
- By the second part of Theorem C the condition is also necessary (if D = A or D = H \ A is not k-connected for a large k, then 1_A has a large norm). So this is a proper generalization in the sense of CHZZ, p. 4.
- In a group of exponent 3 one could ask for *all* affine combinations with coefficients in F_3 (for example the third point -x-y of the line through x and y). A theorem with that weaker form of connectedness would be formally stronger. It is not claimed and not needed.

## 3. Step-by-step check (two passes)

| Step | Result | Why |
|---|---|---|
| Fact 1, gap | OK | phi is weak* continuous on T and maps the dense set {e_x} into D_0 or D_1. The discs are closed and disjoint, so phi(T) is in the union. The same for conjugates, because T is closed under conjugation. |
| Fact 1, congruence, S | OK | "phi(e_x h f) in D_0" is decided by "phi(e_x h e_{y_i}) in D_0 for large i", because D_0 and D_1 have distance 1 - 2 eps_0 > 0. The separating sets are closed and open. |
| Fact 1, (2.2) | OK | \|phi(e_x h) - phi(e_x g)\| <= int \|h-g\| d\|mu\| < 1 - 2 eps_0 excludes different discs. |
| Fact 1, Lemmas 4, 5, 6, formula (3.1) | OK | Lemma 4 uses only (2.2). Lemmas 5, 6 and (3.1) use only S and the algebra A(Gamma). |
| Fact 1, Proposition 7 up to the last part | OK | The minimum over C in the algebra C needs only B symdiff C nonempty for all these C, that is, B not in C. For the point p found there and all k >= 1, exactly one of p, p + k(p-p) is in [B]. The point p does not depend on k. So D = B (if p in [B]) or D = A (if not). This is (2.1). |
| Fact 1, Proposition 8 with D | OK | It uses: [D] is closed and open, p in [D], p + k(p-p) not in [D], Lemma 4(a). p is not a point x', because x' + k(x'-x') = x'. |
| Fact 2 | OK | Two points of S are different only if one of the sets {p: x+p in [B]}, {p: x-p in [B]} separates them. A family of closed and open sets that separates the points of a compact space generates all closed and open sets (compactness, twice). |
| Fact 3 | OK | t_n depends on the finite sum, but y -> lim_U e_{y_n}(t_n) is one character of Gamma for each choice, so the bound M sup is right. The functional is well defined on trigonometric polynomials because of the bound. |
| Transfer | OK | "K is a coset of a subgroup" is the first order statement "K nonempty and x-y+z in K for x,y,z in K". Translates and reflections of internal sets are internal. The number r and the Boolean functions are fixed before n is chosen. |
| Theorem A | OK | "no x_1..x_k outside Lambda_n with (1.2)" implies "no x_1..x_k outside Lambda_n with (a), (b)": Section 4 of the paper uses (a), (b) only for the given k elements. D = B by the last part of Proposition 7 (exact zero of mu^), and phi_0 = 0 outside Lambda is exact in the limit. This last part does not need Lambda outside the coset ring, only the point p. The bound 4^r is right (3^r is possible, CHZZ Lemma 1). |
| Theorem B | OK | pi_2(u) <= D K_G \|\|u\|\|; the separation argument in Theorem 10 gives a measure of norm (D K_G)^2; for given k one takes n_k >= L(M,k) in Theorem A; the l_1-sum of spaces D-isomorphic to L^1 spaces is D-isomorphic to an L^1 space. KP97, Corollary 4.4 is stated for spaces that contain l_oo^n uniformly, so with Theorem 3.1 the kernel X is not a GT space. |
| Remarks after Theorem B | OK | Bourgain 1981, p. 133: "L. Dor obtained a positive solution to problem 1 provided \|\|T\|\| \|\|T^{-1}\|\| < sqrt 2". Remark 14(3) shows that no bound in terms of \|\|mu\|\| exists. |
| Theorem C, first part: A open and closed | OK | on A: Re g >= 1 - eps_0 > 1/2; outside A: Re g <= eps_0 < 1/2; g is continuous. |
| Theorem C, first part: discrete topology | OK | B(H) is contained in B(H_d), norms do not increase (image of the measure under the continuous injection of the dual group into the Bohr compactification). |
| Theorem C, first part: contradiction | OK | r does not depend on n; every K_{i,n} is a finite Boolean combination of translates of A_n and -A_n, so it is open in H_n, and a coset that is open is a coset of an open subgroup. |
| Theorem C, second part | OK | mu * P = sum over sigma(eps)=1 of 2 c_eps 1_D(x_eps) e_{x_eps} = sum_j e_{x_j} by (b); the points x_eps need not be different, and this does not matter. exp(su) <= cosh s + u sinh s for \|u\| <= 1 (convexity); all factors are >= 0; by (a) the integral of the product is (cosh s)^k. |

### 3.1 A simpler second part with an explicit constant (optional)

||f||_4^4 for f = sum_j e_{x_j} is the number of solutions of x_i + x_j = x_l + x_m. By (a') there are the 2k^2 - k trivial solutions; if {i,j} and {l,m} are different, then they are disjoint, and i = j or l = m, and each of the three types (i = j, l != m), (i != j, l = m), (i = j, l = m)
has at most k(k-1) solutions, because the fourth element is determined by the others. So ||f||_4^4 <= 5k^2, and ||f||_1 >= ||f||_2^3 ||f||_4^{-2} >= sqrt(k/5). With ||P||_1 <= 2 this gives ||1_D||_{B(H)} >= sqrt(k/20). No exponential moments are needed.
If A is not empty, then ||1_A|| >= 1 and ||1_{H\A}|| <= 2||1_A||, so ||1_A||_{B(H)} >= sqrt(k/80) in both cases, without the term -1.

### 3.2 Answer to the question in Section 6, item 2 of BYPRODUCTS-2

*The statements "B in C", "B in R(Gamma)" and "there is no p as in (2.1)" are equivalent.* By (2.1), "no p" implies "B in C", and C is contained in R(Gamma). Let B be in R(Gamma), say B is a Boolean combination of the cosets K_i = z_i + Sigma_i, i <= r. Let lambda_i be the Haar measure of the annihilator of Sigma_i, and define T' like T, with |mu| + sum_i lambda_i in place of |mu|.
The restriction T' -> T is continuous and onto. For h in T' the number int conj(h) e_{z_i} d lambda_i is 0 or 1 (limit of the values 1_{K_i}(x)). It is 1 if and only if h = e_{z_i} lambda_i-almost everywhere, and this holds for h if and only if it holds for h|h|^{2m}, m >= 1 (|h| <= 1).
So h and h|h|^{2m} are in the closures of the same sets K_i, and so both are in the closure of B in T' or both are not. A point h of T' is in the closure of B if and only if phi of its restriction is in D_0, because both sets are closed and open and agree on the dense set {e_x}. Hence no p as in (2.1) exists.

Remark. The criterion in the form of HMP86 gives only "A in R(Gamma)". For the transfer one needs cosets K_i that are *definable* from A (internal sets). The algebra C and Fact 2 give this at once. If one wants to quote HMP86 instead of the proof in the paper, then 3.2 is needed in addition.

## 4. Examples and computations

Programs (one core, about 3 seconds together), in `audit2/byp/`: `check_def_and_lower_bound.py`, `check_translation_invariant.py`, outputs in the `.txt` files. All assertions passed.

- Definition: Section 2 above (F_2^n, n = 2, 3, 4, k = 1,...,4; translations also in Z/13, (Z/3)^3, (Z/4)^2, Z/2 x Z/9).
- Second part of Theorem C in finite groups ((Z/2)^n, (Z/3)^n, (Z/4)^n, cyclic and mixed groups), 87 configurations with (a), and 55 configurations for which only (a') holds: mu * P = sum_j e_{x_j}; ||P||_1 <= 1.78 (bound 2); number of solutions <= 2.72 k^2 (bound 5 k^2); ||f||_1 >= 0.82 sqrt k (bound 0.447 sqrt k); ||1_D|| >= 2.3 sqrt k for random D (bound 0.224 sqrt k).
- A solution 2x_1 = x_2 + x_3 with (a) occurs, and then the number of solutions is larger than 2k^2 - k (k = 5: 53 > 45). So the cases with a double element in 3.1 are needed.

Examples checked by hand against Theorem C (all consistent):

| A | approximate norm | A, H \ A k-connected? |
|---|---|---|
| \|H\| < 2^k | any | yes for all sets (k elements with (a) have 2^k different subset sums). Theorem C is trivial here, A is a union of fewer than 2^k points. |
| B_k in F_2^k (CHZZ, p. 3) | bounded | A is not |
| {3^j}, 2Z union {3^j}, {3^j} union {3^j + 1}, {±3^j}, words of length exactly m or at most m over {3^j} in Z | bounded, infinitely many cosets needed | A is not, for every k |
| complements of these sets | bounded | H \ A is not |
| {1,...,N} in Z | unbounded in N for each eps_0 < 1/2 (order property) | both are, for k = 3: x_1 - x_2 + x_3 is between x_1 and x_3; and if two of the sums x_1 + x_2 - x_3, x_1 - x_2 + x_3 are in the interval, then so is x_1 |
| quadratic forms (CHZZ, Remark 4) | unbounded | both are. The hypothesis on the approximate norm is needed. |

## 5. Literature check: was it known?

| Source | What it contains | Relation to Theorem C |
|---|---|---|
| **HMP86, Ch. IV, Lemme 10, pp. 158-161, and (7.2.16)** (Host and Parreau) | For every locally compact abelian group and every *eps-quasi-idempotent* measure (0 <= eps < 1, any norm): mu^ has the same large and small values as the transform of an idempotent measure if (7.2.9) and (7.2.10) hold for all points of the closure of Gamma. These conditions are also necessary. | **This is the qualitative dichotomy for one group and one measure.** If \|mu^ - 1_A\| <= eps_0 < 1/2, then mu/(1 - eps_0) is eps-quasi-idempotent with eps = eps_0/(1 - eps_0) < 1. No bound for the number of cosets, no uniformity, no finite configurations. |
| HP78a, Proposition 5; Méla, Séminaire Bourbaki, exposé 534 (1978/79), Théorème 4 | earlier forms of the criterion, for quasi-idempotent and for eps-quasi-idempotent measures | the same |
| HMP86, Ch. III, Théorèmes 2, 3, 7; Méla, Studia Math. 72 (1982), Théorème 1 | structure without a condition on A, but only for \|\|mu\|\| < C \|log eps\| | a different range. The condition on the norm does not depend on the group; there is no statement for large norm and no bound for the number of cosets. |
| HMP86, Ch. III, Théorème 4, p. 95; Host and Parreau, C. R. Acad. Sci. Paris 287 (1978), 629-631 (note not read; quoted in HMP86) | for *strongly continuous* measures of any norm: E_1(mu) contains no product of n infinite sets, for n larger than a constant (depending on eps) times \|\|mu\|\| | independent of the group, but not about the number of cosets |
| **Green and Sanders, Ann. of Math. 168 (2008)** (arXiv:math/0611286) | Theorems 1.2, 1.3: exact idempotents, all locally compact abelian groups, explicit bound. Section 9, p. 23: the proof also works for d(f, Z) <= exp(-CM^4). **Definition 6.4: "dissociated" (= condition (a)) and "m-arithmetically connected"** | exact, or error exponentially small in M. The definition is the closest relative of "k-connected". |
| Green and Sanders, GAFA 18 (2008), Prop. 7.1 | F_2^n, eps <= 2^(-CM^4) | the same |
| Sanders, J. Fourier Anal. Appl. 26 (2020), no. 25, Theorems 10.1, 12.2, 12.3, Section 9; Sanders 2019 (arXiv:1804.04050), Theorem 2.5 | finite groups: eps <= delta exp(-CM); locally compact abelian groups: exact idempotents only, by means of Cohen's theorem. p. 52: "The concept of arithmetic connectivity extends easily enough to locally compact Abelian groups" | the same |
| Sanders 2011 (arXiv:0912.0308); Beke, Goh, Hatami, Jaffe, Naylor (arXiv:2607.14316); Carenini (arXiv:2609.27951) | non-abelian groups and Schur multipliers, exact idempotents or an error exponentially small in the norm | the same. Carenini has 2^(C gamma^4) cosets for exact idempotents in *all* locally compact groups. |
| Hambardzumyan, Hatami, Hatami, Israel J. Math. 253 (2023), Theorem 3.10 | a compactness argument between a uniform finite and an infinite statement, for idempotent Schur multipliers | a precedent for the method, not for the result |

**Papers that cite CHZZ.** Semantic Scholar lists ten entries, OpenAlex one more. I looked at all of them for the place where CHZZ is cited: A lower bound on the trace norm of Boolean matrices (ITCS 2025, Algorithmica 2026); arXiv:2602.23503, 2507.11162, 2507.07654, 2506.12022, 2412.06552, 2401.14623 (two entries), 2202.09253, 2308.02662 (its version of January 2026 no longer cites CHZZ); and A. Riazanov's thesis (EPFL 2026).
CHZZ is cited in passing, for examples, for Lemma 3, or for a consequence of Theorem 2 in F_2^n (2401.14623). No extension of Theorem 2 to other groups. Twenty arXiv queries (`audit2/refs/byp/arxiv_search_byp1.txt`) and several web searches found nothing.

*Caution.* Two machine-made summaries of web searches said that the theorem of CHZZ holds for finite abelian groups or uses ultraproducts. This is false: CHZZ, p. 5: "Throughout the article, G always denotes F_2^n", and the proof is an induction with tower bounds.

**Conclusion.** Known: the criterion for one group (Host and Parreau), the ultraproduct method, the lower bound with averaged Riesz products (Méla 1982, Section 7.1; CHZZ, Lemma 3, for F_2^n). Not found: the uniform statement, that is, l(k, M, eps_0) for all locally compact abelian groups, with a condition on k elements of A or H \ A. So "new as far as we found" is right for this statement, and only for this.

## 6. Answers to the four questions

**(1) The exact question, and does the by-product answer it?** The question is quoted in Section 1 (p. 4 and p. 19, first item). Theorem 2 of CHZZ asserts only that l(k, M, eps) *exists*; the tower bound is in Remark 2. Theorem C asserts the same for every locally compact abelian group. So it answers the question for abelian groups as it is printed.
It is weaker than a quantitative extension: the ultraproduct gives no explicit l. For F_2^n the theorem of CHZZ together with its Remark 2 is stronger. The part "or more generally to all locally compact groups" remains open.

**(2) The proofs.** All correct (Section 3). The by-product depends on Sections 2 to 4 of the P010 paper, which I audited in `AUDIT-2.md`; I went through them again with the gap in place of the exact zero.

**(3) Was it known?** For one group: yes, Host and Parreau. Uniformly: not found (Section 5). The present Section 7 of BYPRODUCTS-2 credits Host and Parreau only for "quasi-Cohen sets and infinite discrete groups"; this is too narrow (F1).

**(4) Separate note or remark?** My opinion: a separate short note (4 to 6 pages). For it: the question is posed twice in print; the readers (additive combinatorics, complexity theory) are not those of the P010 paper; statement and proof are short. Against it: the novelty is moderate, because the main step is a known criterion and the rest is standard; the authors expected the answer; no explicit bound.
So the note must say this openly, in the abstract too. Contents: the definition with (a'), Theorem C, the criterion with a gap, the ultraproduct, the converse with the constant of 3.1, open questions (explicit bound, non-abelian groups).
In the P010 paper no change is needed. Theorems A and B are remarks for that paper at most; they do not need a note. The by-product is not an answer to a problem of Bourgain and should not be counted as one.

## 7. Required fixes

F1 to F3 are required before anything is published, F4 to F6 are required in a note, F7 and F8 are recommended.

- **F1 (Section 7, last bullet; credit).** Old: "For quasi-Cohen sets and infinite discrete groups, without uniformity, the dichotomy "coset ring, or points as in (2.1)" is the criterion of Host and Parreau (1978, 1986). So the new part of Theorem C is the uniformity (a standard ultraproduct argument) and the elementary form with x_1,...,x_k."
  New: "For one locally compact abelian group and one measure with a gap (this includes |mu^ - 1_A| <= eps_0 < 1/2 after division by 1 - eps_0) the dichotomy is a criterion of Host and Parreau: Seminar 1978, Proposition 5, and Host, Méla, Parreau 1986, Chapter IV, Lemme 10 and (7.2.16), pp. 158-161. The parts of Theorem C that we did not find in the literature are the uniformity in the group and the condition on finitely many elements x_1,...,x_k. The ultraproduct argument is standard."
- **F2 (Section 1, last sentence).** Old: "Theorem C is a positive answer without bounds." New: "Theorem C is a positive answer for abelian groups. The number l(k, M, eps_0) does not depend on the group, but the proof gives no explicit bound. Non-abelian groups remain open."
- **F3 (Section 1, same paragraph).** Old: "For H = F_2^n Theorem C is Theorem 2 of Cheung et al. without their explicit bound." New: "For H = F_2^n Theorem C is Theorem 2 of Cheung et al., up to a change of k by 1 and the constant in the lower bound. Their proof gives in addition a tower bound for l (their Remark 2)."
- **F4 (Section 1, definition; credit).** Add: "Elements with (a) are called dissociated. A related notion for all abelian groups, "m-arithmetically connected", is due to Green and Sanders (Ann. of Math. 168 (2008), Definition 6.4); see also Sanders (J. Fourier Anal. Appl. 26 (2020), Section 9). Measures with a gap were studied by Méla (Studia Math. 72 (1982)), and averaged Riesz products like P_a occur there in Section 7.1."
- **F5 (Section 7, search record).** Replace the first three bullets by the record in Section 5 above. Add: "The known results for functions that are only close to integers (Méla, Green and Sanders, Sanders) need an error that is exponentially small in M."
- **F6 (Section 6, item 2).** Replace the question by: "B in C, B in R(Gamma) and "there is no p as in (2.1)" are equivalent", with the proof in 3.2 above.
- **F7 (definition; recommended).** Replace (a) by (a'): "x_eps is not 0 for every eps != 0 in {-1,0,1}^k with sigma(eps) = 0". Then "k-connected" is translation invariant and for F_2^n exactly Definition 1 of CHZZ with k-1 in place of k. Proof: Section 2 above.
- **F8 (second part of Theorem C; recommended).** Use 3.1: ||1_A||_{B(H)} >= sqrt(k/80) for A not empty, without "-1".

Optional credit in the P010 paper, only if it is changed for another reason (Section 4, Riesz products): "Averages of Riesz products of this kind occur in [Me82, Section 7.1]."

## 8. Wording

**Accepted:** "Theorem 2 of Cheung, Hatami, Zhao and Zilberstein (Discrete Anal. 2024:6) extends to all locally compact abelian groups H: for all k, M and eps < 1/2 there is a number l = l(k, M, eps), independent of H, such that every set A in H for which 1_A has distance at most eps from a function of norm at most M in B(H), and for which A and H \ A are k-connected, is a Boolean combination of at most l open cosets.
Conversely, if A is not empty and A or H \ A is not k-connected, then ||1_A||_{B(H)} >= c sqrt(k). This answers the first question in Section 4 of their paper for abelian groups. The proof uses a criterion of Host and Parreau (1978, 1986) and an ultraproduct, and it gives no explicit bound for l. As far as we found, the uniform statement is new. AI-generated, not refereed, not checked by a human."

The last inequality follows from the audited text without F8, too: if A is not empty, then ||1_A|| >= max(1, c sqrt(k) - 1) >= (c/2) sqrt(k).

**Rejected:** "answers the question of Cheung et al." without "for abelian groups"; "quantitative extension"; "Theorem 2 without its explicit bound" (the bound is not part of Theorem 2); "first structure theorem for approximate idempotents in general groups" (Host and Parreau; Méla); every sentence that mentions non-abelian groups or a better bound as a result; "a new criterion".

## 9. What I could not check

- Not read: Host and Parreau, C. R. Acad. Sci. Paris 287 (1978); the theses of Host and Parreau (1979); De Leeuw and Katznelson 1970; Ramsey and Wells 1977; Pigno and Smith 1980. A uniform statement in one of them is unlikely, but I cannot exclude it.
- No access to MathSciNet; Google Scholar was not used. The lists of citing papers (Semantic Scholar, OpenAlex) may be incomplete.
- Most of the citing papers were searched for the relevant places and not read completely.
- The first version of CHZZ (ECCC TR22-041) was not compared with the published one.

## 10. Independence

The idea of the ultraproduct for Theorems A and B is in my own remark in `AUDIT-2.md`, 12.9. So for these two theorems I am not an independent checker, and another reader should look at them before they are used. Theorem C was written by the author. The second pass was made after a break, from the text of the paper and of BYPRODUCTS-2 only.
