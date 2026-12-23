# AUDIT-C2: P003 (basis-rnp), Theorem C, and the paper "The Radon-Nikodym property is determined by subspaces with a Schauder basis"

- Date: 22 December 2026. Auditor: AI referee, the same one who wrote `AUDIT-B.md`; separate from the constructor, from the writer of the paper and from the author of `AUDIT-C.md`. Nothing was sent to anybody outside the project. One git command was run by mistake against the rule "no git": a read-only `git status --short papers` at 13:46 UTC; it changed nothing.
- **Audited texts** (all hashes were checked again when this report was finished):

| Name here | File | sha256 | Copy |
|---|---|---|---|
| frozen text | `audit-C/CONSTRUCTOR-C.frozen-679edeff.md` | `679edeff244559e16eeb03c515752b15969dd81bf369abb6a961a6f3cdb77db9` | `audit-C2/CONSTRUCTOR-C.copy.md` |
| CHANGES-C | `CHANGES-C.md`, state of 12:36 UTC, Sections 1-5 | `aa88b2091b10d5e1ca564b3094c7d60cd2052c190eb9c0354f4648b3480dc84e` | `audit-C2/CHANGES-C.copy.md` |
| Theorem B | `CONSTRUCTOR.md` | `a67894e60949a1fc3726c96c858baaa6d8e25504a93974bcdc23fb14dbe2d36f` | `audit-B/CONSTRUCTOR.copy.md` |
| **paper** | `audit-C/paper-frozen-1246.tex` | `e60ef880ceeffc1f92cb20b1ca7d8914e58a0afd694851b065d75d2e6d4af5ad` | `audit-C2/paper.copy.tex` |

- `CHANGES-C.md` was changed at 13:20 and 13:29 UTC. Sections 1-5 are the same as in my copy; Sections 6-8 are new. See Section 6 of this report.
- **Independence.** I did not exchange messages with the other auditor, and I did not open `AUDIT-C.md` or his working files before my first verdict was sent (13:44 UTC; I only listed names, sizes and times of his files). What I added after reading it is marked (Section 10.2 and P4). One exception: at 13:22 UTC, when I compared `CHANGES-C.md` with my copy, I saw in its new Section 6 a two-line summary of his verdict (no error, no gap; the fixes concern credits). The Provenance section of the file in `papers/` says the same. My own results were fixed before that: in my log the third reading of the frozen text ends at 12:46 UTC with "I find no error", and both theorems of the paper are marked as valid at 13:07 UTC. Two credits (origin of the question; dual spaces) were found first by him; I read both sources myself.
- **My own part in the text.** Section 6.1 of the paper (negligible sets) follows a reformulation that I proposed in `AUDIT-B.md`, Section 4 ("small sets"). The proof is the constructor's; I had no part in finding it. But for Section 6 I am not a completely fresh reader. I read this section once more in the last version, line by line.
- My files: `audit-C2/` (scripts with `.out`, see Section 8). Downloads: `refs/`.
- "Line n" refers to the copies above. DU = Diestel-Uhl, *Vector Measures*.

## 0. Summary

| Text | Verdict |
|---|---|
| **frozen text 679edeff** (Theorem C) | **VALID WITH MINOR FIXES** (credits, one name, one remark on the final form; no mathematical fix) |
| `CHANGES-C.md`, Sections 1-5 | correct. Proposition D is right, so Theorem B is not needed for Problem 1. |
| **paper e60ef880, Theorem 1** | **VALID** |
| **paper e60ef880, Theorem 2** | **VALID** |
| paper, Section 4.4 (complex scalars) | the list of changes is **right and complete** |
| paper, Section 1.4 "What was known" | right, but two credits are missing that must be added (P2, P3 in Section 7.7) |
| **file in `papers/`, state of 13:57 UTC** (`c783e1a3…`; Theorem 1 now for real or complex X) | **the verdicts VALID and VALID hold for it too**; all changes that I asked for in the first verdict are done (Section 7.8) |

I checked each step of both texts line by line and looked for a counterexample to each lemma. I found no error and no gap in either text.

*How often I read the texts* (taken from the log of my run; times in UTC). Frozen text: five complete readings (12:18, 12:33, 12:45, 13:26, 13:38). Frozen paper: four complete readings (12:51, 12:58, 13:23, 13:36); Sections 1-4 once more at 13:27. File in `papers/`: one complete reading of the state of 13:34 (at 13:47) and one of the state of 13:57 (at 14:05), Sections 1-7 with all proofs. The first two readings of each text were the detailed check. The later ones were shorter; I used them also to get the line numbers right. For the readings of 12:33 and 12:45 the log has only the call and my notes, not the text that was shown.

**What it settles.** Every real Banach space without the RNP has a subspace with a Schauder basis without the RNP. So Problem 1 of Bourgain (1980) has the answer "yes" for real scalars, and with Section 4.4 of the paper also for complex scalars. The same questions for the PCP, the CPCP and the CCP are not settled.

**The three most serious points.** None is an error in the proof.

1. **Credits.** The question is older than Bourgain's paper: it is Problem 2 of Diestel and Uhl (1976). And the case of dual spaces was known: Bourgain proved it before June 1978 (reported by Diestel). Neither audited text says this. The file in `papers/` has both now.
2. **No blind reconstruction and no human reader.** Both proofs in their final form were read only by AI workers. Until a blind reconstruction exists, the label "verified" must not be used. The Provenance section of the frozen paper had three open gates and a wrong sentence; in the file in `papers/` it is right now.
3. **Novelty is the least certain point, not correctness.** The question was open for about 50 years and the proof is short. I found no earlier proof (Section 9), but some sources could not be opened, and in December 2026 AI-generated papers on very close questions appear almost every day. The search has to be repeated on the day of publication.

**Where I tried hardest to break it:** the order of choices (norming functionals before the points, Z_n before the spaces D_s), the telescoping lemma, the step from "divergent averages" to "a divergent martingale inside the subspace", and the test spaces of Section 5.

## 1. Claim as stated

Frozen text, line 10:

> **Theorem C.** Let X be a real Banach space that fails the Radon-Nikodym property (RNP). Then X has a closed subspace that has a Schauder basis (with basis constant at most 114) and fails the RNP.

It is proved in two cases. X fails the CPCP: Theorem B of `CONSTRUCTOR.md` (basis constant 90, the subspace fails the PCP). X has the CPCP:

> **Theorem C'.** Let X be a real Banach space that has the CPCP and fails the RNP. Then X has a closed subspace with a Schauder basis, with basis constant at most 114, that fails the RNP.

Paper, lines 91-97: Theorem 1 (= Theorem C with constant 58, one proof for all X) and Theorem 2 (= Theorem B with constant 58).

## 2. Does it answer the sheet's question?

| Sheet P003 = Bourgain, Studia Math. 67 (1980), p. 136 | Theorem C / Theorem 1 |
|---|---|
| "PROBLEM 1. If every subspace of X possessing a Schauder basis possesses the RNP, then need X also possess it?" | "If every subspace of X with a Schauder basis has the RNP, then X has the RNP." (paper, line 92; contraposition of Theorem C) |
| every Banach space X; no scalar field is named | real X in the theorem; complex X by the list in Section 4.4 of the paper |

- **Answered: yes, completely.** The theorem is the statement that is asked for, with an absolute bound for the basis constant in addition. There is no further hypothesis on X (X may be non-separable).
- "Subspace" means closed subspace in both texts; Bourgain means the same.
- **Not answered:** the short title of the sheet says "RNP/PCP". The PCP version stays open. If X fails the PCP and has the CPCP, the theorem gives a subspace with a basis that fails the RNP; whether one of them fails the PCP is not known.

## 3. Step-by-step check of the frozen text

### Section 0 (lines 8-40)

1. **Definitions, OK.** The CPCP of lines 14-16 is Bourgain's property (*). All bounded convex sets or only closed ones: no difference (line 18). U is norm open and A is norm dense in its closure K, so U ∩ A is not empty.
2. **The two cases, OK.** They are complementary: "X has the CPCP" and "X fails the CPCP" use the same definition. Theorem B is quoted correctly (compare `CONSTRUCTOR.md`, lines 3 and 11), with "real" and with the constant 90.
3. **Quoted facts, OK.** (R1): DU, Theorem III.1.5. (R2): only "RNP implies that bounded martingales converge a.s." is used; DU, Corollary V.2.4 with Theorem V.2.8, or Chatterji 1968, Theorem 6. (R3): Pisier 1973, the theorem, (ii) ⇔ (iv); also Maurey-Pisier 1976. I read the statements at the source.

### Section 1.1-1.2: operator, cells, small combinations (lines 44-86)

4. **(1.1), (1.2), OK.** h_φ is the density of φ∘T. A set of positive measure exists in (1.2), otherwise (1.1) would give φ(y) ≤ φ(y) - ρ.
5. **Lemma 1, OK.** This is the standard exhaustion argument. The functions g_k are Cauchy in L_∞ (the points x_{k,j}, x_{l,i} are both near T of the normalized indicator function of A_{k,j} ∩ A_{l,i}), and the limit represents T. Separability of X is not used. The conclusion diam C(A) > δ holds for every cell A ⊂ B.
6. **Lemma 2, OK.** Finitely many bounded functions h_φ; boxes; (1.1).
7. **Lemma 3, OK, also for the convex set C(A), which is not closed.** The CPCP is used for exactly this set, and line 18 covers it. U contains a set {y : |φ(y - Tf_0)| ≤ η, φ in F}. The point Tf_0 is the combination of the points Tf_i with the weights μ_i = ∫_{A_i} f_0. If each y_i in C(A_i) is replaced, every φ in F changes by at most η. So Σμ_iC(A_i) ⊂ U ∩ C(A). This is the only place where the CPCP is used (I checked the rest of the text for hidden uses).
8. **Lemma 4, OK for all pairs.** For one pair: δ/2 - δ/8 - δ/8 = δ/4. The r² pairs are treated one after the other; a separation that is reached stays, because C(·) is monotone. The case A = Ã is allowed. There φ separates two parts of the same cell.

### Section 1.3: functionals before the points (lines 88-106)

9. **Lemma 5, OK, for finitely many cells at the same time.** Lower bound: if only the k-th point is changed, |a_k|δ ≤ 2ν(x,a). So Σ|a_k| ≤ (2n/δ)ν, ||x|| ≤ ν + Σ|a_k|, together c = (1+4n/δ)^{-1}. This bound holds for every choice of smaller cells, with the same c; this is why ϱ can be fixed before the cells are shrunk. The number of steps J is finite and is known at the beginning (a net of one compact set). In step j the point y_k^j is chosen in the present cell, the functional φ_j norms one vector, and each cell is cut by one half space condition for a_k^jφ_j. End: 1 - 3ϱ/c = 1/(1+ε). The functional depends on (x,a) only, not on the points y_k. This is stronger than what is needed.

### Section 1.4: corrections, copies of ℓ_1^N, bases (lines 108-124)

10. **Lemma 6, OK.** H is mapped bijectively onto the finite-dimensional range of Θ.
11. **Lemma 7, OK.** q equations, q+1 unknowns in each block; disjoint blocks keep the ℓ_1 estimate.
12. **Lemma 8, OK.** ||w_p|| ≤ 4||x||; 2+4K. The spaces H_n may be proper subspaces of W_n, and some may be {0}.

### Section 1.5: Lemma 9 (lines 126-162)

13. **OK.** Own proof and test in Section 4 of this report.

### Section 2: the tree (lines 164-279)

14. **Order of the steps, OK.** Process o; Z_0; process S_1; Z_1; and so on. When Z_n is inserted, all nodes of S_n have been processed, so all r_s with |s| ≤ n are known. Sel_{n+1} depends only on these numbers, so N_n = #Sel_{n+1}·#S_n is known.
15. **Z_n is chosen before the spaces D_s, s in S_n, are known. This does no harm.** The space D_s is spanned by vectors that contain x_t for the children t of s, and these points are chosen later. But Lemma 9 needs from the spaces D_s only (a) and (b), and these follow from Lemma 10(d) after the whole construction. The number of vectors ζ does not depend on dim D_s.
16. **Pending nodes, OK.** In each closing operation (also in the insertion steps) Lemma 5 is applied to all cells of P_m together. A given cell is changed only finitely many times before its node is processed. (S3) and (S5) are inherited by smaller cells.
17. **(2.1), (2.3), (2.4), OK.** Monotonicity of the cells of one node, and of the cell of a child in the last cell of its parent. So each x_t lies in every cell that t had while it was pending, and in the cell A''_{t'} of each ancestor t' ≠ o.
18. **(2.5), OK.** x_s and x_t both lie in C(A_s^{m-1}), and (S5) holds for s in P_{m-1}. So the correction w_t exists in H_{m-1} with ||w_t|| ≤ ε_{m-1}.
19. **Lemma 10, OK.** (a) The kernel is exact, by the choice of w_t. (b) x_s is in E_m at the moment when s leaves P_m; w_t is in H_{m-1} ⊂ E_m; t is in P_m. (c) This is the point where the functionals of step m-1 meet points that are chosen later. It is correct: (S3) holds for all points of the cells, and by (2.3) x_t is one of them; each pending node has one coefficient. (d) Product of the factors 1+ε_l < 2.
20. **(2.6), OK.** Different parents have different numbers m(·), so the sum of the corrections on one branch is at most Σε_m = δ/64.
21. **(2.8), OK.** Both copies of the combination lie in the same small set Σμ_{s,j}C(A'_{s,j}), because A''_{s⌢(i,j)} ⊂ A'_{s,j} for i = 0 and for i = 1. Then ε_m + ε_{m-1} ≤ 2ε_n by (2.1).
22. **(2.7), (2.9), OK.**

### Section 3: the random dyadic subtree (lines 281-332)

23. **(3.1), injectivity, OK.** The letters i of the word can be read off from the node. Without the two copies this would be false and the increments would not be flat.
24. **(3.2), conditional independence, OK.** On the atom [σ] the nodes Ξ(v), |v| = n, are fixed; the choices for different vi use different variables U_{vi}, which are independent of Ξ_n.
25. **(3.4), (3.5), flat increments, OK.** The component in D_s is 2^{-(n-|u|)}·½(d_{σ(v0)}+d_{σ(v1)}) for at most one v. Its norm is at most 3·2^{-(n-|u|)}. The vectors h^s_{u,σ} are fixed vectors, indexed by σ in Sel_{n+1}.
26. **(3.6), (3.7), drift, OK.** Average of vectors with norm at most β_n; Σβ_n = δ/32; ||M_{u,n}|| ≤ 3. The drift series converges uniformly, so (3.7) holds at every point.
27. **Cases 1 and 2, OK.** They are complementary: there are countably many words, and the set of convergence is measurable.

### Section 4: Case 1 (lines 334-349)

28. **One outcome for all u, OK.** Countably many null sets are removed.
29. **(4.2), OK.** The averages of the points x lie in the convex sets C_0, C_1 with distance ≥ δ/4; then δ/4 - 2·δ/64 ≥ δ/8. The limit keeps this.
30. **Subspace, OK.** The spaces D'_v lie in different blocks G_m, by (3.1). Their dimension is 1 or 2. The constant is 2+4 = 6. All points z_{σ(v)}, Y_{u,n}(ω), y_u lie in X_1.
31. **X_1 fails the RNP, OK.** Increments of constant norm ≥ δ/16 at every point of the block.

### Section 5: Case 2 (lines 351-391)

32. **5.1, OK.** Symmetrization is correct for independent vectors with mean zero. ||ξ_v|| ≤ 6·2^{-(n-k)}, 2^{n-k} of them, given F_n: 12C·2^{-(n-k)(1-1/p)}. This is summable. So M_{u,n} would converge a.s. if X had a type p > 1.
33. **The decision (T)/(L), OK.** It is made before the construction and depends only on X (line 168). Case 2 excludes (T); so (L) was used and the vectors ζ are there.
34. **5.2, OK.** D_s (s in S_n) and Z_n are consecutive blocks, so (a), (b) of Lemma 9 follow from Lemma 10(d). ||v_σ^s|| ≤ 3η is (3.5). J is the set Sel_{n+1} and not the set of the vectors; so equal or vanishing vectors do no harm.
35. **5.3, OK.** The spaces W_k, W_{k+1}, … are groups of consecutive blocks: constant 2+4·28 = 114. ||R_n|| ≤ 2, ||Q_n|| ≤ 6, ||M'_n|| ≤ 9. Q_n and Y_{u,n} - Y_{u,k} differ by a uniformly convergent series; the same holds for M'_n and Q_n. All values are in X_2. So a bounded X_2-valued martingale diverges with positive probability.
36. **The starting value** Y_{u,k} is random and need not lie in X_2. It is subtracted. OK.

### Sections 6-9 and Appendix A (lines 393-476)

37. **Section 6, OK.** Theorem B is used for spaces that fail the CPCP, exactly as it is stated.
38. **Section 7, OK.** The limits of the claim are stated correctly.
39. **Section 8: credits are missing**, see Sections 9.1 and 11.2.
40. **Section 9, OK.** The list of dangerous points is honest and complete.
41. **Appendix A, OK**, except for one name. (1)-(3): the closed hull [T]_N and the ranks are right, and e is fixed before G and k. (4): the derivation from Kaplansky, Odell-Rosenthal and Bourgain-Fremlin-Talagrand is right. **Line 471: the author of the thesis is José Antonio Soler Arias, not "C. Soler Arias".** (5), (6): right.

## 4. Lemma 9: own proof and adversarial test

**Own proof** (without using the text). Let a = (a_j^t), a_j^{N+1} = 0, x = Σa_j^tg_j^t. Put U(a) = Σ_tΣ_ja_j^tv_j^t, V(a) = ηΣ_tΣ_j(a_j^t - a_j^{t+1})ζ_j^t, var(a) = Σ_jΣ_{t≤N}|a_j^t - a_j^{t+1}|, and define the norm-like number N(a) = ||U(a)|| + η var(a).

- (i) x = U(a) + V(a) (summation by parts, ζ_j^0 = 0), and ||V(a)|| ≤ η var(a). So ||x|| ≤ N(a).
- (ii) By (b), ||U(a)|| ≤ 2||x||, so ||V(a)|| ≤ 3||x||. By (c), ½η var(a) ≤ ||V(a)||. So η var(a) ≤ 6||x||.
- (iii) Let P be the operator that keeps an initial part of the coefficients (all t < s, and t = s for j in J'). For each j the sequence of coefficients is cut at one place: a^1,…,a^k,0,…,0. Its variation is at most the variation of the full sequence, because |a^k| ≤ Σ_{t≥k}|a^t - a^{t+1}|. So var(Pa) ≤ var(a).
  U(Pa) is a partial sum of U(a) in the decomposition (D_t), plus Σ_{j∈J'}a_j^sv_j^s. The first has norm ≤ 2||U(a)|| by (a), the second ≤ 3ηΣ_j|a_j^s| ≤ 3η var(a). So ||U(Pa)|| ≤ 2||U(a)|| + 3η var(a).
- (iv) ||partial sum of x|| ≤ N(Pa) ≤ 2||U(a)|| + 4η var(a) ≤ 4||x|| + 24||x|| = 28||x||.
- If x = 0, then var(a) = 0 by (ii), so all a_j^t vanish. The vectors are linearly independent. ∎

The number N, the number of elements of J, the dimensions of the D_t and relations between the vectors v_j^t do not enter. The same proof with ||v_j^t|| ≤ η and with the first term estimated by 2||x|| (because D_1,…,D_N,Z is 2-monotone) gives 2+6+6 = 14; this is Lemma 5 of the paper.

**Test.** `check_lemma9_adversarial.py` searches for bad examples. The norm is the maximum of finitely many functionals, chosen so that (a), (b), (c) hold but the D_t and Z are in a bad position to each other. A random local search changes the norm and the vectors v_j^t and makes the basis constant large. The best example of each shape is rounded to rational numbers; hypotheses and quotient are then computed exactly.

| Lemma | bound | largest constant found (14 shapes) | exact quotient of this example |
|---|---|---|---|
| Lemma 9, frozen text | 28 | 15.738 (2 indices j, N = 2, dim D_t = 2) | 15.61 |
| Lemma 5, paper | 14 | 10.401 (same shape; four longer searches gave nothing larger) | 10.39 |

Coinciding, vanishing and linearly dependent vectors v_j^t were included. The bounds are not reached. In some examples the constant is larger than 10, so the test norms are not trivial.

## 5. Attempts to break it

**(a) Subspaces of L^1.** My note `audit-B/note-subspaces-of-L1.md` says: a subspace of L^1 that fails the RNP fails the CPCP. It is consistent with Theorem C:
- For such X the frozen text uses Theorem B; Theorem C' says nothing about them. The paper treats them in Section 3.3.
- The note gives Theorem C for subspaces of L^1 as a consequence of Theorem B, in the stronger form "the subspace with a basis fails the PCP". Theorem C alone does not give more there.

**(b) The Bourgain-Rosenthal space.** E ⊂ L^1 fails the RNP and has no bounded dyadic δ-tree. In Case 1 of the paper (Section 4.2) the space contains such a tree. So for E Case 2 must occur, and it can: E contains ℓ_1^n uniformly. This shows that the second case is needed. It is not a contradiction. I read only the abstract of Bourgain-Rosenthal (1980).
- *Case 2 does occur in examples.* `example_L1_branching.py`: in L_1 let the children of x_s be x_s(1 ± ρ_{s,i}) with independent signs. Then Y_{∅,n} is a critical branching process Z_n (offspring binomial (2, ½)). E Z_n = 1, but P(Z_n > 0) = 0.75, 0.61, 0.52, 0.45, … → 0. The increments tend to 0 in L^1-norm, but ||Y_{2n} - Y_n||_1 = 0.44, 0.59, 0.67, 0.72: divergence.
- *End to end.* `example_case2_basis.py` builds the vectors g of Case 2 for two levels of this example in L_1({±1}^{10}) ⊕_1 ℓ_1^{260}. The identities (3.4), (3.5), (5.1) and Q_2 = Y_2 - Y_0 + R_2 hold exactly for all 64 selections. The 260 vectors are independent; the largest lower bound found for the basis constant is 1.25.

**(c) The predual of JT.** JT* has the PCP (James, Rocky Mountain J. Math. 23 (1993), pp. 922-923), so JT_* has it, and Theorem C' applies. JT_* fails the RNP: the operator f ↦ Σ_t(∫_{[t]}f)e_t* from L_1({0,1}^ℕ) to JT_* is bounded and not representable, because its density would have to be the branch functional of ω, which is not in JT_*. JT_* has a basis itself. No contradiction.

**(d) Bourgain-Delbaen spaces.** They have bases. Nothing to test.

**(e) Spaces without the approximation property.** The theorem gives a basis only for a subspace, and no approximation property of X is used. No contradiction.

**(f) Spaces with the RNP.** The proof must break down for them, and it does at the first step: every operator from L_1 is representable, so Lemma 1 gives no δ, and there is no tree.

**(g) c_0.** Trivial: c_0 has a basis. In the construction all averages may converge (Case 1).

**(h) B-convex spaces.** For them always Case 1, so a space of type p > 1 without the RNP contains a bounded dyadic tree. This is consistent with Bourgain, Studia Math. 68 (1980), 131-139, Proposition 3(1): a nondentable closed bounded convex set C has the tree property, or ℓ_1 embeds in every C-norming subspace of X*.

**(i) Is the case (CPCP, no RNP) empty?** No. Bourgain 1980, p. 147, note added in proof: Problem 2 (does (*) imply the RNP) has a negative solution (with Rosenthal).

**(j) Other properties.** "Isomorphic to a Hilbert space" is *not* determined by the subspaces with a basis, if a preprint of December 2026 is right (S. Hamad, hexagon:2612.02385, AI-generated, unrefereed; I read only the abstract). So a theorem of the type of Theorem C is not automatic. The example there is an ℓ_2-sum of finite-dimensional spaces; it is reflexive and has the RNP. No contradiction.

**(k) Random trees.** `check_random_subtree.py` takes random finite trees with rational weights in a free vector space and checks (3.1)-(3.6), (5.1) and the formulas for Q_n and M'_n in exact arithmetic for all selections (9 trees, up to 1024 selections). All identities hold.

## 6. CHANGES-C.md

Sections 1-5 (state 12:36 UTC), read twice. **All correct.**

- **Section 3, Proposition D** (tree for spaces that fail the PCP, without the CPCP and without Theorem B). (D1): the weak closure of the points at distance ≥ δ/3 contains x (δ/3 is less than half of the diameter); Mazur gives the small combination. (D2), (D3): the second group is almost annihilated by the functionals that norm the first group, so the distance is ≥ δ/3 - δ/12 = δ/4. (D4) and (4.2'): 15δ/64 and 15δ/128 ≥ δ/10. The rest of the proof (Sections 3-5) needs only the properties of the tree. **So Theorem C has a proof without Theorem B.** The paper uses this form (Section 3.3).
- **Section 4, complex scalars.** All ten items are right. The constant ½ in (L) needs an almost isometric copy of real ℓ_1^n at the beginning (2/π - 1/10 > ½).
- **Section 2, replacement texts**, and Section 5: right, except the name in line 60 (see fix 1).
- **Sections 6-8 (new at 13:20 and 13:29 UTC).** 6: credits; I agree with all four, and I checked their sources. 8: a credit (Bourgain, Studia Math. 68, Proposition 3(2)); it agrees with the text of that paper. 7: a new claim (basis constant λ for every λ > 3). It is not part of the texts that I was asked to audit and is not covered by this verdict. See the side remark in Section 10.

## 7. The paper

File `audit-C/paper-frozen-1246.tex`, sha256 `e60ef880ceeffc1f92cb20b1ca7d8914e58a0afd694851b065d75d2e6d4af5ad`, 888 lines. It compiles (21 pages, no undefined references; all 26 entries of the bibliography are cited).

### 7.1 Verdicts, and one sentence for each for the Provenance section

- **Theorem 1 (Sections 2-4): VALID.** No mathematical change is needed.
  > "The proof of Theorem 1 in the form printed here was checked line by line in a hostile audit by a separate AI worker, who found no error and no gap."
- **Theorem 2 (Sections 2, 5, 6, 7): VALID.** No mathematical change is needed.
  > "The proof of Theorem 2 in the form printed here was checked line by line by the AI worker who had audited its earlier version; no error and no gap was found, and all corrections asked for in the first audit have been made."
- **Section 4.4 (complex scalars): the list is right and complete.**
  > "The list of changes for complex scalars in Section 4.4 was checked in the same audit and is right."

If a sentence on the first audit stands before it, the gate "second audit of Theorem 1" can be replaced by:
  > "A second AI worker read the same sections independently of the first one. This audit also found no error and no gap; it asked only for corrections of credits and wording."

These sentences are true for the file with the sha above and for the later states in Section 7.8. Since 13:50 UTC the file has one common text for all audits instead; it is right too.

### 7.2 Theorem 1, step by step

1. **2.1, (2.1)-(2.4), OK.** The maximum in (2.1) is over g(u), not |g(u)|; right, because the net is taken in the whole sphere. (2.4) needs the functionals only from the second index on.
2. **Lemma 3, OK** (= Bourgain 1980, Lemma 18). The image of a ball of F is a neighbourhood of 0 in the finite-dimensional range.
3. **Lemma 4, OK.** ||w_k|| ≤ 4||x||; 2+4β.
4. **Lemma 5, OK.** ||w|| ≤ 2||x||, η||z|| ≤ 3||x||, ηv ≤ 6||x||; partial sums 2+6+6 = 14. The first term is 2 and not 4, because U_1,…,U_q,Z is 2-monotone as one sequence. The coefficients of a partial sum are cut at one place for each i, so the variation does not grow (line 211). See Section 4 above.
5. **2.3, (2.8), OK.** ||ξ_i - ξ'_i|| ≤ 2M. **Lemma 6, OK.** n = N(k+1). For Y = X (k = 0) it is Pisier's theorem.
6. **2.4, (2.9), OK.** κ < Δ/2. If all points of V ∩ K had distance ≤ κ from x, the diameter would be ≤ 2κ < Δ.
7. **Proposition 7 and Section 3.1, OK.** (T1)-(T4) are exactly what Section 4 uses. J_{s,0} and J_{s,1} may be different sets; this is needed in Section 3.3.
8. **3.2, OK.** (3.2) and (2.4) give (T3). Z_n is chosen after all nodes of S_0 ∪ … ∪ S_n; Sel_{n+1} depends only on their sets J.
9. **3.3 (X fails the PCP), OK.** (3.4): 0 is in the weak closure of the part of D_{x_s} where all g in Φ are small; Mazur. (3.5): κ - κ/2. The corrections are in F and exact on Γ_m. ||z_s - x_s|| ≤ κ/16. (T1): κ/2 - 2ε_m ≥ κ/8. (T2): 2ε_m. (3.6): Σρ_n ≤ 2Σε_m ≤ κ/8 ≤ 1.
10. **Lemma 8, OK.** The normalization on B is right: the operator φ ↦ T(φ1_B)/μ(B) has norm ≤ 1 on L_1 of the normalized measure, and the sets C(A) do not change.
11. **Lemma 9 (cells), OK.** (a) boxes. (b) the CPCP for the set C(A), which is not closed; right by the definition in line 81, which has all bounded convex sets. (c) κ/2 - κ/4 = κ/4, also for A = B.
12. **Lemma 10 (before), OK.** Same proof as Lemma 5 of the frozen text; c = (1+4n/κ)^{-1}.
13. **3.5, order of the choices, OK.** Now the norming set Γ_m is chosen at the *beginning* of step m, for all pending cells including the cell of the node s that is treated in this step. Then the cell of s is made smaller, then x_s is chosen in it. So (3.11) may be used with x'_t = x_t for all t in Q_{m-1}, also for t = s.
14. **(3.12)-(3.14), OK.** x_c and x_s lie in C(A_s) (last cell of s), y_c in F_m, exact kernel. (3.14) by induction; the node that leaves Q_m is s, and x_s is in E_m. So Γ_m norms V_{m-1}, and all g in Γ_m vanish on W_m. This is (3.2).
15. **(T1), (T2) in 3.5, OK.** κ/4 - 2ε_m ≥ κ/8; ε_m + ε_m.
16. **Table 1, OK.** I compared each line with the text.
17. **4.1, OK.** ||z_{σ(vi)} - z_{σ(v)}|| ≤ 4. (4.3): vectors indexed by Sel_{n+1}, at most one word v for each s. (4.4): (T2). Lemma 11: ||ξ_v|| ≤ 4, (2.8) with M = 4 gives 8C·2^{-(n-|u|)(1-1/p)}; summable.
18. **4.2, the new proof of (4.6), OK.** Y_{u0,n} - Y_{u1,n} = (z_{σ(u0)} - z_{σ(u1)}) + q. The first vector lies in D_{σ(u)}. q is a sum of vectors from D_{σ(w)} with |w| > |u|; these blocks come later in (T3). So the norm is at least ½·δ. This is simpler than line 344 of the frozen text and does not need convex sets.
19. **4.2, subspace, OK.** Blocks of dimension 1 or 2 in different D_s; 2+4 = 6; increments ≥ δ/4.
20. **4.3, OK.** η_n = 4·2^{-(n-n_0)}. D_s (s in S_n), Z_n are consecutive in (T3). 2+4·14 = 58. ||Δ_l - (Y_{u,l+1} - Y_{u,l})|| ≤ η_l; the difference of M_n and Y_{u,n} - Y_{u,n_0} is a sum of vectors of norm ≤ 2η_l + ρ_l, total ≤ 16+1 = 17; ||M_n|| ≤ 21. The conditional means of Δ_l are averages of values of Δ_l, so they lie in H_l.
21. **Remark 12, OK.** For type p > 1 only the case of Section 4.2 occurs; constant 6.

### 7.3 Complex scalars (Section 4.4), separately

**The list (a)-(c) is right and complete.** I went through Sections 2-4 again with complex scalars and looked for a formula that is not covered.

- *Line 569.* Every real-linear functional on X is Re g with ||Re g|| = ||g||. So the weak topologies agree, and RNP, PCP, CPCP and type (real signs) are the same for X and X_ℝ. OK.
- *(a)*: (2.1), (2.2), (3.5), (3.9), (3.10), (3.11). OK. (2.4), Lemma 3, Lemma 4 and Lemma 5 need no change: they use only absolute values and kernels of complex-linear functionals. Mazur's theorem in (3.4) is used for X_ℝ.
- *(b)*: T is real-linear into X_ℝ, the sets C(A) are convex over ℝ. Lemma 9(a) for Re g and Im g with η/2. Lemma 9(b) uses (a). Lemma 9(c) needs one real-linear functional and is covered by the first half of (b). In Lemma 10 the functional is Re(a_k^jg_j). OK.
- *(c)*: Σ_k(1 - Re θ_kg_θ(e_k)) ≤ 1/200, all terms ≥ 0; |g_θ(e_k) - θ_k|² ≤ 2 - 2Re θ_kg_θ(e_k) ≤ 1/100; max_θ|Σa_kθ_k| ≥ (2/π)Σ|a_k|; 2/π - 1/10 = 0.5366… > ½. OK. Pisier's theorem is applied to the real space X_ℝ. The k complex equations in k+1 complex unknowns are solvable.
- Section 4.2: a complex space of dimension 2 has a basis with constant 1, with the same proof. Section 4.3: complex coefficients in Lemma 5, real averages. OK.

The complex form of Theorem 2 is not claimed (line 101). Right.

### 7.4 Theorem 2, step by step

1. **Lemma 13, OK.** (a) = (N1) of the older text. (b): k_1+k_2 functionals together; an empty part is not null. (c) clear.
2. **Good steps (g1)-(g3), OK.** They are the good steps of the older text with constant 14 in place of 22. Subfamilies: (g1), (g3) pass, (g2) is assumed.
3. **Admissible systems, OK.** 3/2-monotone, r < κ/2. Subsystems are admissible.
4. **Step A, OK.** Γ_t norms the earlier spaces, the corrections come from Lemma 3 for Γ ∪ Γ_t, the null set from Lemma 13(a) with r = τ.
5. **Step B, OK.** R = 2kq; N = number of q-subsets of {1,…,R}; each U^t is (Nk_0, ε_0)-null. The choice of v_t works for all Nk_0 functionals together. (5.1) follows, because an average of norm ≥ θ would violate the choice of the functionals. For each f fewer than q indices with f(v_t) ≥ θ and fewer than q with f(v_t) ≤ -θ; for k functionals at most 2k(q-1) < R indices are bad. Note the order: Γ_0, k_0, ε_0, q, r_0 come from the failure of (I_θ) and do not depend on Γ, k, r. OK.
6. **Step C, OK.** The countable set D' = ∪U'_n replaces Kaplansky's theorem; 0 is in its weak closure. The theorem of Rosenthal and of Bourgain-Fremlin-Talagrand is applied to a bounded subset of B in B**, B separable without ℓ_1; a weak* limit 0 of a sequence in B is a weak limit. Then a subsequence with corrections, then compactness of (B_{X*})^k. OK.
7. **Proposition 14, Case 1, OK.** θ + r ≤ 3ε/4.
8. **Proposition 14, Case 2, the new use of Lemma 5, OK.** (3/2)·(4/3) = 2, so U_1,…,U_q,Z is 2-monotone. ||h_i^t|| ≤ (1+r)/q ≤ 2/q = η. The index set is I, and the vectors h_i^t may coincide for different i; Lemma 5 allows this. All ζ_i^t vanish on Γ ∪ Γ'; so all g in Γ vanish on H. ||h_i - w_i|| ≤ 2/q + r ≤ ε/4 + ε/4. (w_i) is (k, ε/2)-null, so (h_i) is (k, ε)-null. y_i is in K, because K is convex. The number ℓ(x) = θ depends on x only, not on Γ, k, ε. OK.
9. **Lemma 15 (negligible sets), OK.** (a) uses Lemma 13(b). (b): a step from x' with error ε is a step from x with error ε+τ. (c) is Proposition 14.
10. **Stable sets, closed sets, Lemma 16, OK.** The closed hull ⟨T⟩_N exists, because N is closed in N and intersections of closed sets are closed (line 685). The complement of a closed set in a stable set is stable.
11. **Lemma 17, OK.** The shift (x,b) ↦ (x, b_1 - c + b) respects steps.
12. **Proposition 18, OK.** The negation is applied to N_j, (x_j,b_j), ϱ_{j+1}. 2ϱ_{j+1} ≤ b_j/4 < a_j. The points converge in the closed set K. The set Y is negligible at (y, ϱ_{j+1}), but it contains {z : ||z - y|| ≥ ℓ(y)}. This contradicts Lemma 15(a), (c). Here only ℓ(y) > 0 for the one limit point y is used. OK.
13. **7.1, ranks and (7.2), OK.** The union of the transfinite sequence is closed, so it is the hull. For a state outside T the number ε is found before Γ and k.
14. **7.2, construction, OK.** (7.1): Σc_p ≤ b_0/4 and ≤ ϱ/16. b_ν - b_0/2 ≥ b_0/4 + c_p > c_p, so Proposition 18 applies with c = c_p. Order at an end node: ε, then Γ_m (norms V_{m-1}), then the good (Γ_m, p, ε)-step, then H_m. Ranks are ordinals and decrease, so branches are finite; each node has finitely many successors; König. (7.4) passes from p to p+1. (7.6): p functionals, sum of the errors on the branch < c_p. Table 2 agrees with the text. OK.
15. **7.3, OK.** 2+4·14 = 58. z_ν is within ϱ/16 of x_ν. Every relatively weakly open subset of A_0 has diameter ≥ 7ϱ/8. The functionals on X_0 are extended to X. Then (7.6) is used with p ≥ k and c_p ≤ τ. OK.
16. **Last remark (Remark 19), OK.** Convexity is used only in Case 2 of Proposition 14 (y_i in K). If X does not contain ℓ_1, Step C puts every x in Case 1. K is closed and bounded; Section 6 uses completeness of K only. So the proof gives the theorem of Ghoussoub and Maurey. The second paragraph is right too.

### 7.5 The nine fixes of AUDIT-B.md

All nine are taken over correctly.

| Fix of `AUDIT-B.md`, Section 9 | Place in the paper |
|---|---|
| 1 scope (the subspace fails the PCP; nothing is said for the CPCP) | lines 99, 139 |
| 2 credits (Girardi-Johnson with (*-K), Ghoussoub-Maurey, Wessel, López, Hare) | lines 104-118 |
| 3 "real" in the statements | lines 46, 91-97 |
| 4 definition of the closed hull, ranks, order of ε and (Γ,k) | lines 685, 736-742 |
| 5 source for the sequence fact; credit for Lemma 13(a) | lines 585, 637 |
| 6 ranges of r and θ, the space {0} | lines 146, 619, 629, 641 |
| 7 the converse "CPCP implies CCP" and its failure, with [GMS90, Section VI] | line 109 |
| 8 ℓ_1 is needed for the telescoping lemma | lines 134, 643 |
| 9 Theorem IV.6 of Ghoussoub-Maurey marked as quoted; "not a Banach lattice" | lines 110, 137 |

### 7.6 "What was known" (Section 1.4 of the paper; lines 103-118)

I compared this section with my list from `AUDIT-B.md`, Section 8, and with the new results in Section 9 below.

- Everything that is stated there is right, and all page and theorem numbers that I could check are right: [GJ95] pp. 207, 211-214; [LM97] pp. 1178, 1183, Corollary 5; [Bo80] pp. 136, 138; [GMS90] Introduction, Proposition IV.9, Section VI; [AP90] p. 20; [DU77] III.1.5, V.2, V.3.7; [Pi73] (ii) ⇔ (iv); [MP76] Théorème 1.1; [Ro78] Theorem 2; [BFT78] Theorem 3F; [Ro88a] Theorem 2.4; [Ro88b] Lemma 4.5; [Sz87] Theorem 1.1; review Zbl 0664.46017. [LT77, 1.a.3] was not looked up (standard).
- The paragraph on Banach lattices is right.
- **Missing:** the origin of the question, the case of dual spaces, and Na's paper (P2-P4 below).
- "As far as we know, the following is new" (line 116) is acceptable. I do not know a source for the random dyadic subtree in this context or for Lemma 5. A related older device is in Pełczyński, Studia Math. 40 (1971), p. 240.

### 7.7 Changes that I ask for in the paper

None of them concerns a proof. (Status: all of them are done in the state of 13:50 UTC, see Section 7.8.)

**Required**

- **P1. Provenance, lines 819-830.** Replace the gates by what was really done. Delete "Section 4.4 on complex scalars was not part of the audits". For Theorem 2 say that the *printed* form was audited too (second sentence in 7.1), not only the version with the constant 90. As long as there is no blind reconstruction, say so.
- **P2. Origin of the question, abstract (line 46) and Section 1.1 (lines 54-69).** The question is Problem 2 of J. Diestel and J. J. Uhl, *The Radon-Nikodym theorem for Banach space valued measures*, Rocky Mountain J. Math. 6 (1976), no. 1, 1-46: "If every closed subspace of X possessing a Schauder basis possesses the Radon-Nikodym property, then need X also possess it?" It is repeated in *Vector Measures* (1977), p. 87, and by Bourgain (1980, Problem 1). The first sentence of the abstract ("In 1980 Bourgain asked …") should become, for example: "Diestel and Uhl (1976) and Bourgain (1980) asked …". Bourgain's own words ("this problem is still open") show that he did not claim the question.
- **P3. Known case: dual spaces, Section 1.4.** J. Diestel, *Some problems arising in connection with the theory of vector measures*, Séminaire Choquet, Initiation à l'analyse 17 (1977-78), no. 2, exposé 23, p. 4: "If X is a dual space, then Bourgain has shown X has the RNP provided each subspace of X having Schauder basis has the RNP. Neither of these results is yet published and neither is easy." I do not know a publication of this result; Bourgain 1980 does not mention it.

**Recommended**

- **P4. Q. Na**, *Schauder basis determining properties*, Acta Math. Sci. 12 (1992), no. 1, 89-97. His Open Problem 5 is our question. His abstract (and the review Zbl 0794.46010) lists the *Krein-Milman property* among the properties that are determined by the subspaces with a basis. The text has only this (Corollary 3.15): X* has the Krein-Milman property if E* has it for every subspace E *of X* with a basis. A reader of the abstract could think that this and Schachermayer's theorem (RNP = KMP for strongly regular sets) give Theorem 1 for strongly regular spaces. One sentence prevents this, for example: "The abstract of [Na92] also names the Krein-Milman property, but [Na92, Corollary 3.15] is a statement of the same kind as Theorem 3.14, on X* and the subspaces of X." (Corrected after the first verdict; my first wording, "the text proves this for dual spaces", was not exact.)
- **P5. Expositions of the CPCP case for decompositions:** W. Schachermayer, Lecture Notes in Math. 1267 (1987), 96-112 (I read only the abstract), and H. P. Rosenthal [Ro88a]. The second does not treat bases; the abstract of the first does not mention them.
- **P6. Date of the search.** Write "We found no later work that answers it (December 2026)", and repeat the search on the day of publication (Section 9.4).

**Optional**

- **P7.** [AP90]: Crossref and zbMATH (Zbl 0737.47028) date the volume 1991; the paper has 1990.
- **P8.** Bourgain, Studia Math. 68 (1980), Proposition 3, for dyadic trees in spaces of type p > 1 (Remark 12), and Bourgain-Rosenthal, Israel J. Math. 37 (1980), as the reason why Section 4.3 cannot be dropped.
- **P9.** If X has the CPCP and fails the RNP, then the subspace with a basis has the CPCP too, so by Schachermayer, Trans. Amer. Math. Soc. 303 (1987), it even fails the Krein-Milman property.
- **P10.** In (2.1) take Γ = {0} if E = {0}.
- **P11.** One more special case was known, a simple one: if X has an unconditional skipped-blocking finite-dimensional decomposition (Bourgain-Rosenthal), then "X fails the RNP" is the same as "X contains c_0", and c_0 has a basis. R. C. James, Rocky Mountain J. Math. 23 (1993), Theorem 1.2, p. 914.
- **P12.** Section 3.4 of the file in `papers/` calls the sets C(A) "a usual tool" with a citation of [GGMS87], which the writer has not seen. Better: "see [GU90, p. 411] and the memoir [GGMS87] quoted there".

### 7.8 The file in `papers/`

`papers/p003-schauder-bases-radon-nikodym-property.tex`. I compared three later states with the frozen version by a program and checked every changed line. Copies: `audit-C2/paper-state-1334.copy.tex`, `paper-state-1350.copy.tex`, `paper-state-1357.copy.tex`.

| State | sha256 | Remark |
|---|---|---|
| 13:34 UTC | `a9c05431b1c5bd5a228fe1c256fc88b1fd6044c1aedcb4971a5ecca913335c27` | state at my first verdict; P2, P3, P5 and most of P4 and P8 done |
| 13:50 UTC | `9bd3212583b0d6311d80f29cd4f4089e7af40955d276f5913562a6b0ab64a45c` | Theorem 1 for real or complex X; P1-P12 done; 22 pages, 37 references, all cited, no warning of LaTeX |
| **13:57 UTC** | `c783e1a34eb1c3c3f4b8107d41c344fa29489774f174ba63065594f85a2a3092` | last state that I saw (unchanged at 14:06 UTC); one new sentence in the Provenance section, nothing else |

**The verdicts of Section 7.1 hold for the state of 13:57 UTC.** I read this state once more from the definitions to the last remark, with all proofs and with Section 4.4, and found no error and no gap. The writer's list of the changes since 13:35 UTC (`PAPER-NOTES.md`, Section 10) has 25 numbers. I checked all of them, also the numbers 15-19 on the text of Sections 2-7.

- *Sections 5, 6, 7* are the frozen text, byte for byte.
- *Sections 2, 3, 4* have only these changes: "nonempty" and Γ = {0} for E = {0} in (2.1); credits in the first paragraph of Section 3.4; one sentence on measurability in Section 4.2; "for real Banach spaces" at the end of Section 4.3; a new first sentence of Section 4.4; one sentence on Lemma 9(c) in Section 4.4(b). All are right. All numbers of theorems, lemmas and formulas are the same as in the frozen version (97 labels compared).
- *Theorem 1 for complex spaces.* The statement now contains the complex case. This is justified by Section 7.3. The proof for complex scalars is a list of changes and not a written-out proof; the paper says so in Section 1.3 and in the Provenance section. This is honest and enough.

New statements in the introduction, checked at the sources:

| Statement | Source | Result |
|---|---|---|
| origin of the question; dual spaces | Diestel-Uhl 1976, Problem 2; DU p. 87; Bourgain 1980, references [6], [7]; Diestel 1978, p. 23-04 | right |
| related result of Na; what his text proves | Na 1992, abstract, Section 4, Theorem 3.14, Corollary 3.15 | right |
| bounded dyadic trees (Section 1.5) | Bourgain, Studia Math. 68, Definition 1 and Proposition 3; Bourgain-Rosenthal: abstract | right |
| the CPCP case is the more difficult part; expositions | Rosenthal, Adv. Math. 70, introduction ("The CPCP case is far more involved", "another exposition of the 'hard' case … by Schachermayer") | right |
| unconditional FDD: X fails the RNP only if it contains c_0 | James 1993, p. 913 (an unconditional FDD is a special case of his decompositions) and Theorem 1.2, p. 914 | right |
| **new paragraph on the KMP (Section 1.6)** | James 1993, p. 911 (RNP implies KMP); Schachermayer, Trans. Amer. Math. Soc. 303, introduction and Theorem 2.1; Rosenthal, Adv. Math. 70, Theorem 1 | right. If X has the CPCP and fails the KMP, then X fails the RNP, so the subspace of Theorem 1 fails the RNP and has the CPCP, hence it fails the KMP. Only the page number 673 is not confirmed (P13). |
| (R2); credits in Section 3.4 | DU, Corollary V.2.4, Theorem V.2.8, Lemma V.3.6; Bourgain 1980, p. 135; Girardi-Uhl 1990, pp. 411-412 | right |

- *Provenance section.* It is right: two independent audits for Theorem 1, one auditor for Theorem 2 (older form and printed form), blind reconstructions "not finished", no human reader. It also says that the formulation of Section 6.1 follows my proposal (the new sentence of 13:57 UTC).
- **P1-P12 are all entered.** One small new point:
  **P13 (recommended).** In the paragraph on the KMP the paper cites "[Sc87b, p. 673 and Theorem 2.1]". The sentence "(KMP) and (CPCP) imply (RNP)" is in the introduction of Schachermayer's paper, so it is on p. 673 or p. 674. The writer and I had only a text without page breaks. So write "[Sc87b, Introduction and Theorem 2.1]". (James 1993, p. 912, states the same fact with the reference to Theorem 2.1.)
- Before publication there remain: the result of the blind reconstructions (the sentence "They are not finished" and the comment line 830 of the source, "GATE"), and the repetition of the literature search on that day.

These statements are about the hashes above. Every later change in Sections 1.2, 1.3 or 2-7 needs a new look.

## 8. Computations

All scripts are in `audit-C2/`, one core, exit code 0. None of them is part of a proof.

| Script | What it does | Result |
|---|---|---|
| `check_lemma9_adversarial.py` | search for bad examples for Lemma 9 (bound 28); exact quotient for the best rounded example | 14 shapes, largest 15.74 |
| `check_lemma5_paper.py` (and option `long`) | the same for Lemma 5 of the paper (bound 14) | 14 + 4 searches, largest 10.40 |
| `check_random_subtree.py` | exact check of (3.1)-(3.6), (5.1), Q_n, M'_n on random trees | 9 trees, all identities hold |
| `example_L1_branching.py` | Case 2 in L_1: branching process | see Section 5(b) |
| `example_case2_basis.py` | two levels of Case 2 with 260 vectors | identities exact; rank 260 |
| `hexagon_listing.py` | literature check, see Section 9.4 | 391 entries, no hit |

Script of the constructor: `checks-C/check_flat_telescoping.py` was run again. The output is the same as in his file, apart from the lines with the running time (48 examples, largest constant 4.86).

## 9. Literature check (only what is new compared with AUDIT-B.md)

### 9.1 Does the combination of Theorems B and C change the credit?

Yes. Theorem B alone was one case of the problem. Together the theorems answer the question. So the text must say who asked it and which cases were known:

| Who | What | Source, how I know it |
|---|---|---|
| Diestel, Uhl 1976 | the question (Problem 2) | read |
| Bourgain, before June 1978 | the RNP is determined by the subspaces with a finite-dimensional decomposition | published 1980; read |
| **Bourgain, before June 1978** | **the case of dual spaces X, with bases** | Diestel 1978, p. 23-04; read there; no publication known to me (see the lead below) |
| Wessel 1987; Ghoussoub-Godefroy-Maurey | X fails the CCP | quoted in Girardi-Johnson and in Zbl 0664.46017 |
| Ghoussoub-Maurey 1988 | X fails the PCP and does not contain ℓ_1 | quoted in López-Mena, p. 1183 |
| Girardi-Johnson 1995 | X fails the PCP and has (*-K); so Banach lattices and spaces that contain the ℓ_∞^n uniformly | read |
| Ghoussoub-Maurey 1985 with Girardi-Johnson | all Banach lattices, for the RNP | see paper, line 112 |
| Bourgain-Rosenthal; James 1993 | X has an unconditional skipped-blocking FDD (then X contains c_0) | James, Theorem 1.2, p. 914, read |

For a space X that has the CPCP and fails the RNP I found **only the case of dual spaces** before this project. (JT* is an example: a dual space with the PCP and without the RNP.) My sentence in `AUDIT-B.md`, Section 8, that nothing general was known for such spaces with bases was too strong; it needs this exception.

*A lead for the missing proof (a guess).* Diestel and Uhl (Lecture Notes in Math. 1033 (1983), list of references) cite an unpublished manuscript: J. Bourgain, *On martingales in conjugate Banach spaces*. The later papers that I read quote it for other results (Girardi's thesis 1990: strong regularity; Girardi-Johnson, Israel J. Math. 99 (1997): copies of ℓ_1 in the predual), not for bases. So it must not be cited for the dual case.

Girardi and Johnson describe the difficulty for spaces with the CPCP in 1995 (pp. 213-214): "His argument is rather delicate; the above technique for passing from a finite dimensional decomposition to a basis seems not to work."

### 9.2 Which open statements are covered now (the RNP part only)?

- Diestel-Uhl 1976, Problem 2; Diestel-Uhl 1977, p. 87; Diestel 1978, (Q2); Bourgain 1980, Problem 1.
- Na 1992, Open Problem 5 (whether the RNP is a "Schauder basis determining property").
- Girardi-Johnson 1995, p. 207 (the half on the RNP).
- López-Mena 1997, p. 1178; López 1999, first page; López-Pérez-Soler-Arias 2013, introduction (the RNP part).

**Not covered:** the same questions for the PCP (a counterexample has the CPCP and finite cotype, contains ℓ_1, and is not a Banach lattice), for the CPCP, for the CCP and for the Krein-Milman property.

### 9.3 What I read and what I could not read

- Read at the cited place, new for this report: Diestel-Uhl 1976; DU pp. 86-88, III.1.5, V.2, V.3.7; Diestel 1978; Na 1992; Chatterji 1968; Pisier 1973 (note and seminar talk 7); Bourgain, Studia Math. 68 (1980); James, Rocky Mountain J. Math. 23 (1993), pp. 911-914, 922-923; Hagler, Proc. Amer. Math. Soc. 99 (1987); Pełczyński 1971; Rosenthal, Adv. Math. 70 (1988); introduction of Kunen-Rosenthal 1982.
- Not accessible, but relevant for the history: Diestel-Uhl, *Progress in vector measures 1977-83* (only its list of references); Bourgin, Lecture Notes in Math. 993 (1983); Section 4.9 of Guirao-Montesinos-Zizler, *Open Problems in the Geometry and Analysis of Banach Spaces* (2016). An automatic search summary says that the question is in this last book; I could not confirm it.
- Not accessible: Bourgain's course of 1979; Memoir 378; Ghoussoub-Maurey, J. Funct. Anal. 78; Wessel's paper; the manuscript of 1985; full texts of Bourgain-Rosenthal 1980 and of Schachermayer, LNM 1267. None of them is used in a proof. According to all later papers that quote them, none answers the question.

### 9.4 Is there an earlier or a very recent solution?

I found none.

- arXiv (new entries up to 18 December 2026 on the RNP, on dentability and on Schauder bases), zbMATH (about 25 queries; citations of the main papers), Crossref, general web search.
- *Mathematical Discovery in the Wild* (arXiv:2607.17388 with an AI-generated catalogue of 3144 entries, state 22 September 2026, unrefereed): for arXiv:1309.3862 there is only a partial result on the weak-star PCP. It says: "This does not solve the unrestricted intrinsic PCP/RNP problem."
- **Hexagon** (hexagonmath.org), a preprint server with many AI-generated papers since September 2026, unrefereed: I went through all 359 entries in functional analysis and all with MSC 46B, state 22 December 2026, 13:31 UTC. No entry treats our question. But several entries of the last ten days are very close (one author: "Schauder bases in a subspace and its quotient", "Complemented subspaces with a Schauder basis", "A non-Hilbertian Banach space whose subspaces with a Schauder basis are Hilbertian", "A Banach space with the Radon-Nikodým property and no equivalent strictly convex norm").
  **So run `audit-C2/hexagon_listing.py` and the arXiv query again directly before publication.**

## 10. Side remarks and comparison (not part of the verdict)

### 10.1 Side remarks

- **Sheet P003** (state of 13:35 UTC: origin and dual case are there now). In "What remains" the words "It is known in the dual settings above" are not exact for the RNP and the PCP: Corollaries 2.10 and 2.11 of López-Pérez and Soler-Arias are about the weak-star PCP, and a subspace of a dual space can have the RNP and fail the weak-star PCP. (Example: the closed span of the point masses δ_q, q rational, in C[0,1]*. It is isometric to ℓ_1, and every nonempty relatively weak-star open subset of {δ_q} has diameter 2.) When Theorem 1 is entered, "What remains" and "Our progress" have to be rewritten: for the RNP there is no counterexample; the restrictions listed there stay of interest only for the PCP.
- **Prepared texts for the sheet, `SHEET-TEXT.md`** (state of 13:58 UTC, sha256 `d920e7ca34b47276424c94d81bde4b23f05ce0024a4f280b049d854a603bf3a7`). I read this state once completely. I looked for wrong statements; I did not check it again against the sources. I found no wrong statement. The label is that of Section 11.3. In part (e) the first and the last paragraph are those of Section 11.4; the sentence between them (two audits, blind reconstruction not finished) is the writer's, and it is right.
  *One recommendation.* After a successful blind reconstruction the label in (a) and in `our_progress` should be "verified for real scalars (passed hostile audit and blind reconstruction)", because the theorem on the sheet is stated for complex spaces too. The line for `project_status.yaml` already says "for real scalars".
- **Strongly regular spaces.** Theorem C' holds for every strongly regular X, not only for X with the CPCP. In Lemma 3 one takes a convex combination of slices of C(A) with small diameter; each slice {φ > sup φ - α} of C(A) contains C(A_j) for the cell A_j = {ω in A : h_φ > ess sup_A h_φ - α/2}. With Section 3.3 this is not needed for Theorem 1.
- **Theorem B keeps its value.** Its subspace fails the PCP, not only the RNP.
- **Section 7 of `CHANGES-C.md`** (basis constant λ > 3) is a new claim outside this audit. I read it once. The idea is sound: larger multiples ε^{-1}η of almost isometric ℓ_1^N-vectors, so that the flat part becomes small compared with the variation. If it is to be published, it needs its own audit. It is not needed for the answer to the question.
- **A correction of a mistake of mine.** At 13:05:57 UTC I closed the terminal session `lemma9-adv`, because I took it for one of mine. It belonged to the other auditor. No harm was done: the last line of `audit-C/lemma9_adversarial.out` (12:49:53 UTC) is the final line of his program, and his report quotes this result (6.62).
- Letters are used twice in the frozen text (κ in Lemma 6 and κ_m; H in Lemma 6 and H_m; J in Lemma 5 and Lemma 9). The paper is cleaner.

### 10.2 Comparison with AUDIT-C.md (added after my first verdict)

My first verdict was sent at 13:44 UTC (the message itself says 13:45); the report had then the sha256 `d1833c235ed296dbfe8737f01f8fed3006297ca0a225a09c4162cd590bc70e51` (copy: `audit-C2/AUDIT-C2.first-verdict.md`). After that I read `AUDIT-C.md` (sha256 `831effb2db78e6cb6f46d26023b4f2d08bfc72da3a0e38a9895c2aba693c9e98`).

- **The two audits agree** on the frozen text, on Theorem 1 of the paper and on Section 4.4: no error, no gap. The difference "VALID" / "VALID WITH MINOR FIXES" for Theorem 1 is only a difference of counting: his fixes for the paper are credits, references and two half-sentences, and they are done in the file of Section 7.8.
- He did not audit Theorem 2. For Theorem 2 in the printed form this report is the only audit.
- *Constants.* He states that the best constants in the two telescoping lemmas are 19 and 11 (instead of 28 and 14). This is right; I checked it by hand. Upper bound: write the part of the last block either as the sum over I' or as the full block minus the sum over the other indices; one of the two costs at most half. Lower bound: his coefficients and a functional with the values 2 + 3 + 6 = 11 (4 + 9 + 6 = 19). My numerical values 10.40 and 15.74 are below these numbers. So 58 could become 2 + 4·11 = 46. It is not needed. If the writer makes this change, the new line of the proof and all places with 14 and 58 must be compared again.
- In Section 4.4 he missed the choice of g in Lemma 9(c). I had counted it as covered by the first half of (b). The file of Section 7.8 names it now. This is better.
- His reading of Na's text (his page on Theorem 3.14) is more exact than mine was in the first verdict; P4 is corrected.

## 11. Verdict, fixes, label, sentences

### 11.1 Verdict

- **Frozen text 679edeff: VALID WITH MINOR FIXES.**
- **Paper e60ef880: Theorem 1 VALID, Theorem 2 VALID, Section 4.4 right.** Changes of credits and of the Provenance section are needed (Section 7.7).
- **File in `papers/`, state of 13:57 UTC (`c783e1a3…`): Theorem 1 VALID for real and for complex X, Theorem 2 VALID for real X.** The changes P1-P12 are done; the only new point is a page number in a citation (P13, Section 7.8).

### 11.2 Required fixes for the frozen text

1. **Line 471** (and `CHANGES-C.md`, line 60): "C. Soler Arias" → "José Antonio Soler Arias". The paper has the right name.
2. **Lines 20-22, 393-397:** the answer for all X rests on Theorem B in another file. The published form needs one complete proof. The paper has it (Section 3.3).
3. **Section 0 (line 12), Section 8 (lines 408-414), line 431 ("open since 1980"):** add the origin of the question (Diestel-Uhl 1976, Problem 2) and the known case of dual spaces (Bourgain, reported by Diestel 1978).
4. **Section 8 and A.2:** add Girardi-Johnson p. 207 and pp. 213-214 for spaces with the CPCP, Na 1992, the expositions by Schachermayer (1987) and Rosenthal (1988), and Bourgain, Studia Math. 68 (1980), Proposition 3, for dyadic trees.

No fix concerns a proof.

### 11.3 Label

- Theorem 1 now: **"proof written; passed two independent hostile audits"** (the first is `AUDIT-C.md`, see Section 10.2). Theorem 2 now: **"proof written; passed a hostile audit"**.
- The label of the other sheets, "verified (passed hostile audit and blind reconstruction)", only after a blind reconstruction of Theorem 1. For Theorem 2 the same, with its own reconstruction.
- *Complex scalars.* The blind reconstructions that are running are for real scalars only. If they succeed, the label is right for real scalars. For complex scalars there are two audits of the list of changes and no reconstruction; the sheet must say this if it states the theorem for complex spaces.
- Always together with: "The proof was generated by an AI system (Grok Bot using Grok Build), was audited by other AI workers, and has not been checked by a human." The words "blind reconstruction" may be added only after one has been made.
- Status of the sheet P003: the title has both properties, so the status line must have both. RNP: answered with yes (claimed proof, unrefereed). PCP: open.

### 11.4 One public sentence that I accept

> "An AI-generated, unrefereed proof, which no human has checked, shows that a real or complex Banach space has the Radon-Nikodym property if all its closed subspaces with a Schauder basis have it; this answers with yes a question that Diestel and Uhl asked in 1976 and that Bourgain repeated as Problem 1 in 1980."

It needs this addition directly after it:

> "Known before were the same statement with finite-dimensional decompositions in place of bases and the case of dual spaces, both due to Bourgain, and other special cases (Wessel, Ghoussoub-Godefroy-Maurey, Ghoussoub-Maurey, Girardi-Johnson). We found no earlier proof of the general statement. The same questions for the PCP, the CPCP and the CCP are not settled."

"Or complex" is allowed only together with Section 4.4 of the paper. For the frozen text alone the sentence must say "real".

### 11.5 Sentences that I reject

- "The RNP, the PCP and the CPCP are determined by the subspaces with a Schauder basis." (Only the RNP.)
- "Bourgain's problem is solved" or "verified" without the words "AI-generated, unrefereed, not checked by a human", and "verified" before the blind reconstruction.
- "The first proof", "a new theorem" without "we found no earlier proof".
- "A question of Bourgain from 1980" as the only credit for the question.
- "Nothing was known for spaces with the CPCP." (Dual spaces were known.)
- "Every space without the RNP contains a bounded dyadic tree." (False: Bourgain-Rosenthal.)
- "The basis constant 58 is best possible" or any statement on good constants on the basis of the audited texts.
- "For complex spaces the PCP result (Theorem 2) holds as well." (Not treated.)
