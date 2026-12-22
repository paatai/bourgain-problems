# AUDIT-CCP: hostile audit of the CCP claim (Lemma H, Lemma S, Theorem R, Corollary)

Auditor: AI, 22 December 2026. Started 16:17 UTC. Not involved in this problem before.
Read before the first verdict: `ccp/frozen/PCP-PARTIAL-2-frozen-1543.md` (sha256 950f9df66a77…9805, checked), `ccp/frozen/NOTE-CCP-frozen-1614.md` (sha256 76cb9b4b9f36…8918, checked), `AUDIT_PROTOCOL.md`, and literature. No other file of `basis-rnp`.

**FIRST VERDICT (16:35 UTC): VALID WITH MINOR FIXES. The proof is complete and correct. The fixes concern only side remarks and references (Section 8).**

**BLIND-A.md (second complete proof, K = 25): VALID (16:50 UTC). Section 9. Recommended as the main proof of the note.**

[GJ95] = M. Girardi, W. B. Johnson, *The complete continuity property and finite dimensional decompositions*, Canad. Math. Bull. 38 (1995), 207–214. I read the published version (Cambridge PDF, sha256 2d341c47…9ccd, `audit/refs/gj_published.pdf`), the final version on Girardi's page, and the older arXiv version math/9302204. "The note" = `NOTE-CCP-frozen-1614.md`. "The text" = Section 2 of `PCP-PARTIAL-2-frozen-1543.md`.

## 1. Claim as stated

- **Lemma H.** Let F ⊂ X, dim F = D < ∞. Let X_0 be finite-codimensional with ‖x‖ ≤ 2‖x+z‖ for x ∈ F, z ∈ X_0. Let j_i : F → X_0 (i ∈ ℕ) be linear with (i) ‖x‖ ≤ ‖j_i x‖ ≤ C‖x‖ and (ii) ‖Σ_{i≤p} j_i x_i‖ ≤ 2‖Σ_{i≤q} j_i x_i‖ for p ≤ q. Then there is a finite-dimensional G ⊂ X_0 with F ∩ G = {0} such that F+G has a basis with constant ≤ 2000C.
- **Lemma S.** For n, ε > 0 and Z ∈ cof(X) there is V ∈ cof(X), V ⊂ Z, such that every n-dimensional F ⊂ V is (1+ε)-isomorphic to a subspace of every V' ∈ cof(X).
- **Theorem R.** There is an absolute K (2001 is enough) such that every infinite-dimensional real or complex Banach space has the property (\*\*-K) of [GJ95].
- **Corollary.** If X fails the CCP, then X has a closed subspace with a Schauder basis that fails the CCP. So X has the CCP if and only if every closed subspace with a Schauder basis has it.

## 2. Does it answer the published question?

| [GJ95], published text | The claim |
|---|---|
| p. 207: "It is open whether a space has the RNP (respectively, CCP) if every subspace with a basis has the RNP (respectively, CCP)." | Corollary: yes for the CCP. The RNP half is not touched. |
| p. 211: "A Banach space is said to have the (\*\*-K)-property provided that, for each n, each of its finite codimensional subspaces contains a finite codimensional subspace (depending on n) with the (K, n)-local basis property." | Theorem R: for all n and all Z ∈ cof(X) there is V ∈ cof(X), V ⊂ Z, with the (K,n)-local basis property. The order of the quantifiers is the same. |
| p. 211: "We do not know any example of a space which fails the (\*\*-K)-property for all K." | Theorem R: there is no such space. |

**Yes.** The Corollary is exactly the CCP half of the question on p. 207, and Theorem R settles the remark on p. 211.

It does **not** answer the question of the sheet P003 (RNP and PCP). See Section 7.

## 3. Step-by-step check

### 3.1 Definitions and quotations

1. **(K,n)-local basis property.** OK. "each of its n-dimensional subspaces has a finite dimensional superspace which has a basis with basis constant at most K" (p. 211). The paper does not say where the superspace lives. It must live inside the space that has the property: in the proof of Corollary 4 (p. 212) the property of ^⊥{y\*_{n,i}} is used to get {Th_j} ⊂ G_{n+1} ⊂ ^⊥{y\*_{n,i}}. (With outside superspaces every space would have the property.) Theorem R proves the inner version: F ⊂ F+G ⊂ V.
2. **(\*\*-K).** OK, see the table above.
3. **CCP.** OK. Same definition on p. 207.
4. **Quotations in the note** (pp. 207, 211, 212). OK, compared word by word with the page images of the published version.
5. **Scalars.** [GJ95] does not name the scalar field. The proof of its Lemma 2 uses real measures, so the printed proof is for real scalars. The note writes out both cases. OK.
6. **Is Corollary 4 proved in [GJ95]?** Yes, in a few lines, as a change of the proof of Theorem 1, which is proved in full there. The change is correct. The note proves everything again in its Section 4, so the claim does not depend on these few lines. I checked Section 4 as if it were new (3.5 below).
7. (\*\*-K) and this form of Corollary 4 are **only in the published version** and in the version on Girardi's page. The arXiv version has only the case "fails the CCP and fails cotype". So the published version must be cited.

### 3.2 Lemma H

Order of the choices (this is where such a proof can fail): D → h with 2^{h/4} ≥ D → m = 2^h − 1 → subsequence of (j_i) and P (depend on m, C) → i_1,…,i_m → H_1 → X_1 → U → G. No constant in the conclusion depends on D, h, m or P. OK.

1. **Remark (existence of the j_i).** OK. j_iF ⊂ X_{i−1} ⊂ X_p for i > p, so v = Σ_{p<i≤q} j_i x_i ∈ X_p and ‖u‖ ≤ 2|φ(u+v)|.
2. **Claim 1, Ramsey step.** OK. ‖j_{s_r}x_r‖ is the norm of a difference of two partial sums, so it is ≤ 4ν_s(x), and max‖x_r‖ ≤ 4ν_s(x) by (i). The ν_s are bounded by 2mC and equi-Lipschitz on {max‖x_r‖ ≤ 1}, so they are totally bounded in the uniform norm. Colour the 2m-subsets of ℕ by a finite cover with sets of diameter ≤ 1/16. By homogeneity of ν_s: ν_{s'} ≤ ν_s + (1/16)max‖x_r‖ ≤ (1 + 4/16)ν_s. This is (2.1).
3. **(N1).** OK. Lower bound: ‖j_{2l−1}x‖ ≤ 2‖j_{2l}x − j_{2l−1}x‖ by (ii).
4. **(N2).** OK. With L = P+2 the indices lL, lL+1 (l ∈ A) and lL+q−1, lL+q (l ∈ B, q ≤ P) are increasing in l. The average over q telescopes. Error ≤ (1/P)·Σ_{l∈B} 2C‖x_l‖ ≤ 8CmN(x)/P. The final factor is (5/4)(5/4 + 8Cm/P) → 25/16 < 2.
5. **(N3).** OK. (2.1) for 2p ≤ 2m indices, filled up with zero vectors. The factor is even 5/4.
6. **(N4).** OK. Layer-cake formula for 0 ≤ q_l ≤ κ, then q = q⁺ − q⁻. Only **real** multipliers. In the proof only θ_I and q_{ji} are used as multipliers, and they are real also for complex X. OK.
7. **(N5).** OK.
8. **(2.2)–(2.4), the matrix of the truncation.** OK by hand and by an exact computation for h ≤ 7 (Section 4). For t = (odd)·2^{−u} the chain has the levels 0,…,s with s = u−1. The bounds c_j ≤ 2^{−j/2}/2 and |q_{ji}| ≤ 2^{−|i−j|/2}/2 are attained.
9. **Space G.** OK. X_1 is infinite-dimensional, so Dvoretzky's theorem applies (real or complex). U has its range in X_1 ⊂ X_0 and i_I has its range in X_0, so G ⊂ X_0. g is linear.
10. **(2.5).** OK. ‖u‖ ≤ 2‖g‖ (choice of X_1), ‖v‖ ≤ 3‖g‖, ‖x‖ ≤ 2‖x+g‖ (hypothesis on X_0, and g ∈ X_0), ‖g‖ ≤ 3‖x+g‖. Together 2 + 5·3 = 17, distortion 2·17 = 34. It follows that F ∩ G = {0} and that b ↦ g(b) is injective.
11. **(A), first coordinate.** OK. ½·3.42·4 = 6.84 ≤ 7.
12. **(A), N-part.** OK. The four pieces: diagonal ≤ 2N(b) by (N4) with κ = 1; the shifts I_{j−d} → I_j and I_{j+d} → I_j are increasing for the order of 𝒟 by levels, so (N3) applies, then (N4) with κ = 2^{−d/2}/2: 2·4·2^{−d/2}/2 = 4·2^{−d/2}; the sum over d and both directions is 8·2.4143 = 19.32; the fourth piece is ≤ C·3.42‖a_0‖. Total 21.32 ≤ 22 and 3.42C ≤ 4C.
13. **(A), Hilbert part.** OK. Down-shift: ½·2^{−d/2}·2^{d/4} = ½·2^{−d/4}; up-shift: ½·2^{−3d/4}; sums 5.286/2 + 1.467/2 = 3.377 ≤ 3.4; with the diagonal ≤ 4.4 ≤ 5. The a_0-piece: (Σ_j 2^{−j/2}/4)^{1/2} = 0.924 ≤ 1 and |a_0| ≤ D^{1/2}‖a_0‖. **This is the reason for the weight 2^{j/2}: a weight 2^{θj} with 0 < θ < 1 is needed, so that both shifts are summable.**
14. **(A), sum.** OK. (2+4C)‖a_0‖ + 29N(b) + 5D^{−1/2}ℋ(b) ≤ 29C|||a|||.
15. **(B).** OK. Every step was recomputed: 1 + 2·2.42 = 5.84 ≤ 6; ‖v‖ ≤ D^{1/2}|a(J)| (the partial sums of the Auerbach basis are bounded only by D^{1/2} from |·|, and this loss is paid by 2^{−h/4} ≤ D^{−1}); Cauchy–Schwarz with (2.42)^{1/2} ≤ 1.56; ‖v‖ ≤ 3D2^{h/4}|||a|||; 6C·3D·2^{−h/4} ≤ 18C. Hilbert part: the coordinate projection on F is used only for ℋ, where it is a contraction; twice (2.6) gives 10. Total 18C + 10 ≤ 28C.
16. **Conclusion.** OK. Partial sums are 1_{[0,t)}a + 1_Jv. 29C + 28C = 57C, and 34·57 = 1938 < 2000.

No step uses that F has a good basis or that F is complemented in X. dim(F+G) = D·2^h, roughly D^5.

### 3.3 Lemma S

17. **Compactness.** OK. The Banach–Mazur space M_n of a fixed dimension n is compact, real or complex.
18. **Directed family.** OK. S(V'_1 ∩ V'_2) ⊂ S(V'_1) ∩ S(V'_2), all S(V') are compact and not empty (dim V' = ∞). So S_∞ ≠ ∅, and S(V_1) ⊂ U for one V_1.
19. **Closures and the last (1+ε).** OK. F ∈ S(V_1) ⊂ U gives E' ∈ S_∞ with d(F,E') < (1+ε)^{1/2}. E' lies in the closure S(V'), so some F' ⊂ V' has d(E',F') < (1+ε)^{1/2}. The distance is multiplicative.
20. V = V_1 ∩ Z depends only on n, ε, Z and not on F. OK. It is needed below.

### 3.4 Theorem R

21. **V is chosen before F.** OK. X_0 = V ∩ (finitely many kernels) depends on F, but the conclusion is F ⊂ F+G ⊂ V, because G ⊂ X_0 ⊂ V.
22. **Hypothesis of Lemma H only for the one space F.** OK. The maps j_i are embeddings of F, and nothing else is embedded. The proof of Lemma H never uses another subspace.
23. **K.** OK. 2000(1+ε) = 2001 for ε = 1/2000.

### 3.5 Corollary (Section 4 of the note), checked as a new proof

24. **Step A.** OK. A weakly null sequence in L_1 is uniformly integrable. ‖g_t − g‖_∞ ≤ 2M, ‖g‖_1 ≤ liminf‖f_t − g_t‖_1 ≤ η. ‖T(g_t − g)‖ ≥ c/2 − 2η = c/4 for η = c/8.
25. **Step B.** OK. Re x\*_t(Tf) = ∫ f a_t for real f, ‖a_t‖_∞ ≤ 1. r_ta_t → h weak\* in L_∞, −1 ≤ h ≤ 1, ∫h ≥ 5δ. If μ{h ≥ 4δ} = 0, then ∫h < 5δ, a contradiction. (Even μ(A) ≥ δ.)
26. **Step C, order of the choices.** OK. 2^n is known, then V_n^0, then V_n (Theorem R), then the y\*_i, then 𝒢 and Φ, then t. The function a_t depends on t, but Φ does not contain a_t. This is correct and necessary.
27. **Step C, correction s.** OK. r_t is bounded in L_∞ and weakly null, so ∫r_tf → 0 uniformly on the unit ball of the finite-dimensional space Φ. Hahn–Banach on (Φ, ‖·‖_1) gives s. ‖s‖_∞ ≤ η, |∫_{A_k} s a_t| ≤ ηα_n ≤ ½δα_n. (3 − ½)/(1+η) > 1 because η = δα_n/2 ≤ 1/2 (indeed δ < 1/5 and α_n ≤ 1; the note does not say this).
28. **Step C, extreme points.** OK. C_k is convex, weak\* compact and contains r1_{A_k}. A maximum of the weak\* continuous functional f ↦ ∫fa_t is attained at an extreme point u_k of C_k. If |u_k| < 1−ε' on a subset B of A_k of positive measure, there is g ≠ 0 on B with |g| ≤ ε', orthogonal to 𝒢, and u_k ± g ∈ C_k. So |u_k| = 1 on A_k.
29. **Step C, complex scalars.** OK. u_k is real and orthogonal to Re T\*y\*_i and Im T\*y\*_i, so y\*_i(Tu_k) = 0.
30. **Step C, dimension.** OK. The span of the 2^n vectors lies in V_n and may have smaller dimension. V_n is infinite-dimensional, so it can be enlarged inside V_n to dimension exactly 2^n. Then G_{n+1} ⊂ V_n ⊂ V_n^0. If Th_1 = 0, then G_0 = {0}; this does no harm.
31. **Step D.** OK. The projections onto G_0+…+G_n along the rest have norm ≤ 2, so a partial sum of the joined basis has norm ≤ 2 + K·(2+2). The spaces V_n need not be decreasing: for the estimate at step n only G_{n+1} ⊂ V_n is used.
32. **Step E.** OK. S is an isometry with S(1) = h_1 and S(Haar function normalized in L_1) = h_{2^n+k}. So TS maps a dense subspace of L_1 into span ∪G_n, and TS : L_1 → Y. ρ_n = 2^{−n}Σ_k(Haar functions of level n), so Re x\*_{(n)}(TSρ_n) > δ for all n, and ρ_n → 0 weakly. So the operator TS **into Y** is not completely continuous, and Y fails the CCP.
33. "If and only if": the CCP passes to closed subspaces. OK.

**No GAP and no ERROR found.**

### 3.6 Why it works (my own words, for the comparison with the short note)

F+G is the space of all F-valued step functions on 2^h intervals. The Haar coefficient of level j carries the norm of F (through the copies i_I) plus D^{−1/2}2^{j/4} times a Hilbert norm. On the first levels the space looks like F, on the last levels like a Hilbert space, and the change goes in factors 2^{1/4} per level. The truncation 1_{[0,t)} acts along one branch of the tree only and decays off the diagonal like 2^{−d/2}. So it is bounded without any basis of F. A basis of F is used only inside one interval of the last level, where the space is Hilbertian. No ℓ_∞^n or ℓ_1^n is needed, only copies of F and Hilbert spaces, and these exist far out in every Banach space (Lemma S, Dvoretzky).

## 4. Computations

No computation is part of the claim. I wrote two independent scripts (one core; `audit/`).

- `check_haar_exact.py` → `check_haar_exact_out.txt`: exact rational arithmetic. (a) (2.2)–(2.4) for h = 1,…,7 and all cuts r/2^h; full matrix for h ≤ 5: 0 violations, the bounds for c_j and q_{ji} are attained. (b) all numerical constants of Section 2: true. Unrounded coefficients in (A) for C = 1: 5.42 (‖a_0‖), 28.15 (N), 4.38 (Hilbert part).
- `check_partial_sums.py` → `check_partial_sums_out.txt`: random search for bad partial sums of the basis 1_Jx_l in the norm |||·|||, for D = 2, 3, 4, three norms on F and seven norms N. The largest ratio found is 2.3 (the claim is ≤ 57). This is weak evidence only.

After the first verdict:

- `checks-C/check_haar_lemma.py` (constructor), rerun in `/tmp`: output identical with `checks-C/check_haar_lemma.out`. It tests the bounds for the matrix and random partial sums (largest ratio 1.33). It has no influence on the proof.
- `check_P2_constants.py` → `check_P2_constants_out.txt`: all constants of `audit-PCP/P2-local-basis-property.md` (K = 16(7C+9)), true. See Section 8, fix 1.

## 5. Tests against known examples

34. **Szarek (Acta Math. 159 (1987), Thm 1.1, Prop. 4.1): spaces without local basis structure.** No contradiction. In (ΣY_k)_{ℓ_2} the n-dimensional subspaces far out are 2-Euclidean (his proof of Prop. 4.1 says this). So (\*\*-K) is trivial there, and only "all n with one V" fails. Theorem R does not give (\*-K).
35. **Szarek, Prop. 5.2 (lower bound for the dimension).** For special n-dimensional spaces F every space Y with a basis, in which F is well complemented, has dim Y ≥ c·n^{3/2}/(log-factor). In F+G the space F is 2-complemented (‖x‖ ≤ 2‖x+g‖), so this applies. dim(F+G) = D·2^h ≥ D^5. No contradiction.
36. **Szarek, Cor. 5.6.** bc(Y_1) ≤ d(Y, ℓ_2^{dim Y})^{1/2} (≤ in print, checked on the page image). Not bounded in n. It does not contain Theorem R.
37. **Mankiewicz–Tomczak-Jaegermann (Proc. Amer. Math. Soc. 117 (1993), Theorem 1; and their paper on weak cotype 2).** They exclude good bases only in superspaces of dimension ≤ (1+γ)dim E. Here the superspace is much larger. No contradiction. **Mankiewicz–Nielsen (Israel J. Math. 70 (1990)):** a space with an FDD in which "no large subspace has a basis". I saw only the abstract. By Lemma H the blocks of such a space cannot embed uniformly in all finite-codimensional subspaces. This is so for sums of Szarek's type, where the later blocks are much closer to Hilbert spaces.
37a. **The sharpest test: Szarek, Prop. 3.1.** For his n-dimensional Y ⊂ L_q (2 < q ≤ 4): bc(Y ⊕_2 E) ≥ c·n^{(1/2)(1/2−1/q)}·d^{−1/2}, if all n-dimensional subspaces of E are d-Euclidean. Take X = ℓ_2(Y). Then Y embeds isometrically in every finite-codimensional subspace of X, so Lemma H gives G ⊂ ℓ_2(Y) with bc(Y ⊕_2 G) ≤ 2001. In ℓ_2(Y) one has d ≤ C·n^{1/2−1/q}, and then the bound of Szarek is only a constant. So the exponents fit exactly. A version of Lemma H in which G is much closer to a Hilbert space than F would be false. No contradiction, and the test is not empty.
38. **Spaces without the approximation property; Pisier's space.** The basis constant of F+G concerns projections on F+G and not on X. In Pisier's space F+G is then badly complemented. No contradiction.
38a. **Mankiewicz–Tomczak-Jaegermann (Amer. J. Math. 116 (1994)):** if X is not isomorphic to a Hilbert space, some subspace of a quotient of ℓ_2(X) has no basis. This space is an ℓ_2-sum of different finite-dimensional spaces, not of the form ℓ_2(·). No contradiction with Lemma H for ℓ_2(X).
39. **Gowers–Maurey and other hereditarily indecomposable spaces.** Only finitely many copies of F are made unconditional (m = 2^h − 1 after Ramsey). This is possible in every space. No contradiction.
40. **Hilbert space, lattices, L_1, c_0, spaces that fail cotype.** Trivial or already in [GJ95]. Asymptotic-ℓ_p spaces: consistent.
41. **Bourgain–Rosenthal type spaces** (CCP but not RNP): the Corollary says nothing about them.
42. **A theorem "no local basis structure even far out, for a fixed dimension"** would contradict Theorem R. I found no such theorem; [GJ95, p. 211] say that they know no example.

## 6. Literature check

43. **[GJ95] and later papers.** OpenAlex gives 2 citing papers (Dilworth–Girardi–Kutzarova, Studia Math. 112 (1995); a paper of 1997), neither on this question. Girardi–Johnson, *Universal non-completely-continuous operators* (Israel J. Math. 1997) does not mention the question. arXiv: "complete continuity property" has 3 hits, only [GJ95] is on the subject. No answer found.
44. **Local basis structure.** The question of Pełczyński ("does every Banach space have local basis structure?") was answered in the negative by Szarek 1987. Pujara, Math. Japon. 20 (1975) (name: "finite dimensional subspace basis property"; seen only through his thesis of 1971 and the review). MathOverflow 466498 (2024, with comments of W. B. Johnson): nothing on "far out". I went through the titles of the papers that cite Szarek 1987 (80), Johnson–Rosenthal–Zippin 1971 (about 200 of 280 because of a server limit) and Bourgain 1980 (46). No paper with Theorem R.
45. **The usual superspace is different.** Pełczyński 1971 and Johnson–Rosenthal–Zippin 1971 (Cor. 4.12) put every finite-dimensional space into a finite-dimensional space with a good basis, as a complemented subspace. The complement contains ℓ_∞^k's or similar spaces, so it does not embed in every X. This is why [GJ95] need "fails cotype". Lemma H replaces it by copies of F and Hilbert spaces. I have not seen this construction elsewhere. The closest that I found is W. Lusky, J. Funct. Anal. 138 (1996), Lemma 2.2 (a gradual change between bases, but with factorizations through ℓ_p^m).
45a. **Closest earlier result: Szarek 1987, Prop. 5.5 and Cor. 5.6** (after Pełczyński 1971 and 1976). Every finite-dimensional Y ⊂ X, dim X = ∞, lies in a finite-dimensional Y_1 ⊂ X with bc(Y_1) ≤ d(Y, ℓ_2^{dim Y})^{1/2}, so about (dim Y)^{1/4}. The proof is the direct predecessor of the method: functions on m points with values in Y, the constant functions are Y, the rest is a Hilbert space (Walsh matrix). There is no level between Y and the Hilbert space, and this costs D^{1/2}. New in the claim: the first Haar levels live in further copies of F. The price is that F must have copies far out. For all F at once the result is false (Szarek's space). The note must cite this.
46. **FDD version for the CCP.** Besides [GJ95] also M. A. Petrakis, *Ultrafilters over ℕ and operators on L^1*, Rocky Mountain J. Math. 26 (1996), Theorem 7 (question of Argyros, 1992). It should be cited.
47. **RNP/PCP/CPCP versions** (still called open): Bourgain, Studia Math. 67 (1980), Problem 1; López-Pérez–Mena, Rocky Mountain J. Math. 27 (1997); López-Pérez, J. Math. Anal. Appl. 239 (1999) ("long-standing question"); López-Pérez–Soler-Arias, Studia Math. 219 (2013) = arXiv 1309.3862 ("well known open problem"). None speaks of the CCP.
48. **Machine-made results.** Archive of A. and P. Acuaviva (arXiv 2607.17388), 3144 records, searched again by me: nothing on the CCP or on local bases; one unverified record on arXiv 1309.3862 (weak-star PCP and Schauder bases, a partial extension). arXiv 2612.20015 (December 2026; FDDs and slow distortion): not related to this question.
49. **Not seen:** Casazza's chapter in the Handbook (2001; not freely accessible), the full text of Pujara 1975, MathSciNet reviews.
50. **Is it trivial?** No. If the vectors of one Haar level are chosen one after the other, far out, one gets a basic sequence but loses the one functional that is large on the whole level. This gives only Wessel's theorem (a subspace with a basis that fails the **RNP**). For the CCP one needs a good basis in a space that contains a whole given level. This is exactly (\*\*-K).

**Novelty: no earlier proof found. The proof is short (about three pages), so an expert may know it or find it easy. The word "new" should always come with "as far as we found".**

## 7. Label and place

I read the sheet `problems/p003-rnp-pcp-determined-subspaces-schauder-basis/problem.tex` and the draft `SHEET-TEXT.md` after the first verdict.

| Sheet P003 | The claim |
|---|---|
| Question (Diestel–Uhl 1976; Bourgain 1980, Problem 1): "If every subspace of X possessing a Schauder basis possesses the RNP, then need X also possess it?" | Not this question. The same question for another property, the CCP. |
| "Evidence": quotation of [GJ95], p. 207, with the words "(respectively, CCP)" | The Corollary answers exactly these words. |
| "What stays open", last sentence: "The question of Girardi and Johnson for the complete continuity property is not treated." | This sentence must be replaced if the CCP result is mentioned. |
| `SHEET-TEXT.md`, part (e): "The same questions for the PCP, the CPCP and the CCP are not settled." | Must become "for the PCP and the CPCP". |

The CCP is weaker than the RNP and the PCP (RNP ⇒ PCP ⇒ CCP). So the Corollary gives nothing for spaces that have the CCP and fail the RNP or the PCP. For the RNP it adds nothing to Theorem 1 of the sheet. The PCP question stays open.

**Label:** answers a published question of Girardi and Johnson (1995). AI-generated. Passed one hostile audit (this report) and one blind reconstruction (BLIND-A: another AI agent, statements and one line of hint for Theorem R, no hint for the Corollary). Not checked by a human. Unpublished. No earlier proof found. In the words of the project: **verified (passed hostile audit and blind reconstruction with a one-line hint)**. The PCP question of the sheet stays open.
**Place:** separate short note. On the sheet P003 at most two sentences, in "What stays open", in place of the sentence quoted above. It is a neighbour of P003 and not a partial answer.

Sentences that I accept:

> Girardi and Johnson (Canad. Math. Bull. 38 (1995), p. 207) asked the same question for the complete continuity property (CCP). For the CCP the answer is yes: every Banach space that fails the CCP has a closed subspace with a Schauder basis that fails the CCP. (AI-generated proof; it passed a hostile audit and a blind reconstruction with a one-line hint, both by AI agents; not checked by a human; we found no earlier proof.)

> The proof shows that every infinite-dimensional Banach space has the property (\*\*-K) of Girardi and Johnson with K = 25.

Sentences that must not be used:

- "This solves P003", "This solves the PCP version", or "This is a partial answer to Bourgain's question". (Failing the CCP is a stronger hypothesis than failing the RNP, and the conclusion is about the CCP.)
- "Every Banach space has local basis structure", or "has (\*-K)". This is false (Szarek).
- "K = 257" or "K = 2001" next to a proof that gives 25 (Section 8, fix 1).
- "Independently discovered" for Theorem R. The hint gave the idea. "Reconstructed with a one-line hint" is right.
- "New" or "first" without "as far as we found". "Proved" without the label.
- "Girardi and Johnson conjectured" (they did not).

## 8. Verdict

**FINAL VERDICT (22 December 2026, 16:50 UTC): VALID WITH MINOR FIXES.** Lemma H, Lemma S, Theorem R and the Corollary are correct as stated, for real and complex scalars. I found no gap. The second proof BLIND-A is VALID and gives K = 25 (Section 9).

Minor fixes, none in a proof:

1. **Constant and main proof.** State Theorem R with K = 25 and print the proof of BLIND-A (Section 9.4, 9.5). Do not mention K = 257: this number needs `P2-local-basis-property.md`, a third form of the first proof. (I checked that proof after the first verdict. 16(7C+9) = 257 is right.)
2. **[GJ95].** Cite the **published** version for (\*\*-K), Corollary 4 and the remark on p. 211. The arXiv version math/9302204 does not contain them.
3. **Superspaces.** Say in one line that they are taken **inside** the space. [GJ95] leave this to the reader.
4. **Closest earlier result.** Cite Szarek 1987, Prop. 5.5 and Cor. 5.6, and Pełczyński 1971, as the source of the method (item 45a).
5. **Petrakis.** Cite M. A. Petrakis, Rocky Mountain J. Math. 26 (1996), no. 2, 707–717, Theorem 7, for the FDD version next to [GJ95].
6. **Corollary.** Give it with its own proof (BLIND-A, Section 3), and say that with Theorem R it also follows from [GJ95, Cor. 4]. The proof there is short and for real scalars.
7. Only if Step C of the frozen note is printed: say why η ≤ 1/2 (δ < 1/5, α_n ≤ 1), and that G_0 = {0} is allowed. With BLIND-A this point disappears.
8. The remark that Theorem Q' of `PCP-PARTIAL-2.md` follows from Theorem R is correct (choose V ⊂ X' with the (K,n_0)-local basis property before the null family). It is a side remark and not part of the claim.

**What was not checked:** no human has read the proof. BLIND-A had a hint for Theorem R. MathSciNet, Casazza's chapter and the full texts of Pujara 1975, Wessel 1987 and Mankiewicz–Nielsen 1990 were not available.

**Files read after the first verdict:** the sheet, `SHEET-TEXT.md`, `AUDIT-PCP-2.md` (Sections 0–3, 8, 9), `audit-PCP/P2-local-basis-property.md`, `checks-C/check_haar_lemma.py`, `BLIND-A.md`, and the project rules on labels. They changed no point of Section 3.

## 9. The blind proof BLIND-A.md

Text: `ccp/BLIND-A.md`, sha256 90e833d99f9eea03204f76cc4947dcacc3f83797421e1b2b94ce4c15ca0a51bc (checked), 379 lines. Checked line by line on 22 December, 16:40–16:50 UTC. By its header the author (an AI agent) saw only the two statements and one line of hint. The hint is only for Statement 1.

**VERDICT ON BLIND-A: VALID. Every step is correct, for real and complex scalars. No gap, no error, no wrong constant. Theorem R holds with K = 25, and the basis of Y has constant ≤ 52.**

### 9.1 Line-by-line check

51. **Statements.** OK. Statement 1 is Theorem R (superspace E inside V; V depends on n and Z, not on F; K absolute). Statement 2 is the Corollary.
52. **Lemma A (Mazur).** OK. |g_i\*(g)| ≥ 1 − ‖g − g_i‖ ≥ 1 − t.
53. **Step 2, choice of V.** OK. M_n is compact, so it is a finite union of sets B_i with d(G,G') < 1+η inside each B_i. V avoids every B_i that can be avoided. This replaces Lemma S and is shorter. V is chosen before F.
54. **(2.1).** OK. The class of F is not avoidable, because F ⊂ V ⊂ W_i for every avoidable i. So W ∩ V contains an F' of the same class.
55. **Lemma B (a), (3.1), (3.2).** OK. J_0 is the inclusion of the given F. W comes from Lemma A, then J_k from (2.1) for W. (3.2) is true for k = 0 too.
56. **Lemma B (b), Ramsey.** OK. log ν_κ is bounded and Lipschitz on the unit sphere of F^{q+1}, uniformly in κ. y_0 is a coordinate of ν_κ, so the given copy of F is under control. The precision 1+η does not depend on q = 2m.
57. **(D1), (D3).** OK. The 2t indices p_{2i_s−1}, p_{2i_s} are increasing in s, and there is room for the 2(m−t) further indices.
58. **(D2).** OK. Every v_t uses 2m increasing indices of M, the same pattern as u. The average telescopes. The error 2(1+η)²L^{−1}Σ‖x_i‖ tends to 0, because D_i and x_i do not depend on L. The factor is exactly (1+η)² = ρ.
59. **(3.4)–(3.7).** OK. Only real multipliers. (3.7) uses the second half of (D1).
60. **Step 4.** OK. 2^r − 1 = m. U(constant x) = x. U has values in V.
61. **(5.1)–(5.4).** OK, by hand and by an exact computation for all cuts with r ≤ 7. The case that s is the left end point of some I_k is included (b_k = 0, β_k = 0).
62. **Lemma C, the five pieces.** OK. In units (1+η)³‖u‖:
    - T_1 ≤ 2. (3.5) with the multipliers s, β_I ∈ {0,1}, β_k ∈ [0,1).
    - T_2 ≤ ½·3·2 = 3. (D1) and (3.4).
    - T_3 ≤ ½·4·2 = 4. (3.7).
    - T_4 ≤ 3·2 = 6. For fixed l the numbers of I_{k−l} and of I_k both increase with k, so (D3) moves D_{I_{k−l}} to D_{I_k}. The vectors are the same on both sides. Then (3.6) with multipliers of modulus ≤ ½.
    - T_5 ≤ 2·2 = 4. The same argument.
    - Sum 19. No sum over the r levels is estimated by the triangle inequality without a geometric factor.
63. **Lemma D.** OK. Σ_{k<r}(4/3)^k = 3((4/3)^r − 1), and 1 − 6(1+η) < 0.
64. **Step 7, parameters.** OK. τ, r, N, δ depend on n only, and r is fixed **before** Lemma B is applied with m = 2^r − 1. (7.2) is equivalent to (2√2/3)^r ≤ 1/(1212n²). (The least r is 121 for n = 1.)
65. **(7.1), (7.3)–(7.5).** OK. W is chosen after U(S), and the e_ij are chosen in W ∩ V.
66. **CLAIM.** OK. The step function of a partial sum is 1_{[0,(i_0−1)/N)}f + 1_{A_{i_0}}y. The bad partial sums of F act only inside one atom, and there ‖U(1_{A}y)‖ ≤ δ|y| ≤ δ|a|_2. No property of the basis (f_j) except (7.1) is used. 19(1+η)⁴ + (2+η)² = 23.8116 < 23.82.
67. **Step 8.** OK. ‖Rx − x‖ ≤ δ(1+η)√N|x| ≤ (1+η)τ‖x‖, ‖P‖ ≤ n, σ = 0.00505. (R − id_F)P has values in V, so S_0|V is an isomorphism of V onto V. S_0x = Rx for x ∈ F, hence F ⊂ E ⊂ V. The constant is 24.0618 < 25.
68. **Section 3, (B1).** OK. Uniform integrability, then truncation, then subtraction of the weak\* limit: 3d/4 − d/4, divided by 2c. In the complex case the real or the imaginary part.
69. **Section 3, (B2).** OK, and this is the nicest step. The functional x\* is chosen for the function g, before Liapounoff's theorem is applied to the p+2 real densities φ_j, Re T\*x\*, Im T\*x\*. So ∫vφ_j = 0 is exact and ‖Tv‖ ≥ |x\*(Tv)| = ‖Tg‖ ≥ δ/2.
70. **Section 3, Step 3.** OK. Order: Z_k, then n = 2^{k−1}, then V_k, then the finitely many functionals of V_k, then v_k, then F_k, then E_k. T(v_k1_A) ∈ V_k exactly. The span may have a smaller dimension and is enlarged inside V_k.
71. **Section 3, Step 4.** OK. 1.01·(2·25+1) = 51.51 < 52. Grunblum's criterion.
72. **Section 3, Step 5.** OK. θ is uniformly distributed, j is an isometry, j(r_k) = v_k a.e. (binary digits are unique outside the dyadic rationals), j(1_I) = 1_A with A ∈ π_{k−1}. So Tj maps the Haar functions into the E_k and L_1 into Y. ‖Tjr_k‖ = ‖Tv_k‖ ≥ δ/2 and r_k → 0 weakly.

**Attacks that failed:** V dependent on F (no); a constant that grows with r, m or n (no, items 56, 58, 62); permutations in (D3) (not used); E not inside V (item 67); use of a good basis of F (no); complex multipliers (none).

The remarks in its Section 1 and Section 4 are heuristics. I found nothing wrong in them. Item 10 there is right: for general w the 19 becomes 2 + w/(w−1) + 2/(2−w) + 2w/(2−w) + 2/(w−1). This is never below 18.48, so w = 3/2 is almost the best choice.

### 9.2 Computations

- `audit/check_blindA_exact.py` → `audit/check_blindA_exact_out.txt`: exact rational arithmetic, my own code. The matrix of f ↦ 1_{[0,s)}f is equal to T_1+…+T_5, entry by entry, for all 247 cuts with r ≤ 7. Lemma D and all numerical constants: true. In three model spaces (ℓ_1-sums, ℓ_∞-sums, c(F)) the exact norm of the truncation is at most 2.7, 2.4 and 6.2 (the claim is ≤ 19).
- `audit/check_blindA_claim.py` → `audit/check_blindA_claim_out.txt`: random search for bad partial sums of the u_ij, n = 2, 3, 4, small r, 54 cases. The largest ratio is 3.4 (the claim is ≤ 23 for η = 0). Weak evidence only.

### 9.3 Relation to the first proof

| | First proof (Lemma H, note) | BLIND-A |
|---|---|---|
| Copies of F | constants 2; factor 2 for subsets | constants 1+η |
| Haar functions | normalized in L_2 (w = √2) | weight w^k with w = 3/2 |
| Hilbert norm | weight 2^{j/2} on level j, zero on the constant functions | flat ℓ_2-norm on the atoms, not zero on the constant functions |
| Truncation on the Hilbert part | has to be estimated, twice | is a coordinate projection |
| F ⊂ E | directly | after a small perturbation (Step 8) |
| K | 2001 | 25 |
| Corollary | a lower bound on every cell A_k, extreme points | one function v_k for all cells, Liapounoff |

Both forms have the same reason: the Hilbert weight must grow relative to the weight of the copies of F by a fixed factor per level (2^{1/4} there, w/√2 here).

**Independence.** For Theorem R the idea is the same, because the hint gave it. All details were found again. So BLIND-A confirms the theorem, but it is not an independent discovery of the idea. For the Corollary there was no hint, and the proof is really different in Steps B and C.

### 9.4 Recommendation

**Use BLIND-A as the main proof of both statements, with K = 25, if possible with the simplification of 9.6.** It is shorter, all constants can be checked by a reader in his head, the parameters depend on n only, and the proof of the Corollary needs no lower bound on single cells. The first proof should not be printed in full. One remark is enough: "Our first proof used Haar functions normalized in L_2 and a weighted Hilbert norm, and gave a larger constant." It can stay in the repository as a second proof.

### 9.5 Points for the printed version (no errors)

- Choose n, τ, r, N, δ **before** Lemma B. In BLIND-A the order becomes clear only at the end of Section 2.
- Letters with two meanings: δ (Hilbert weight; lower bound for ‖Tv_k‖), e_k (sign) and e_ij (vectors), E_1 (Step 7; first block of Y), η_k.
- Say that the distance in M_n is log d, so that "finite union of small sets" is clear.
- Quote for the method: Pełczyński 1971 and **Szarek 1987, Prop. 5.5 and Cor. 5.6** (the closest earlier result, see item 45a).

### 9.6 A simplification (not needed for the validity)

Step 8 can be avoided. Put e'_ij = e_ij − N^{−1}Σ_{i'}e_{i'j} and u_ij = U(1_{A_i}f_j) + δe'_ij, with τ = 1/200, δ = τ/(n√N), (2√2/3)^r ≤ 1/(1212n).

- Σ_i e'_ij = 0, so Σ_{i,j} f_j\*(x)u_ij = U(x) = x for x ∈ F. Hence F ⊂ E_1 directly.
- Let ā_j = N^{−1}Σ_i a_ij and x_0 = ∫f = Σ_j ā_jf_j. Then Σa_ije'_ij = Σ(a_ij − ā_j)e_ij, so δ|a − ā|_2 ≤ (2+η)‖u‖. The rest is √N|x_0| ≤ √N·n‖x_0‖ ≤ √N·nρ(1+η)‖u‖. So δ|a|_2 ≤ (2+η+τ(1+η)³)‖u‖.
- As before ‖u'‖ ≤ 19(1+η)³‖Uf‖ + (2+η)δ|a|_2 ≤ (19(1+η)⁴ + (2+η)(2+η+τ(1+η)³))‖u‖ ≤ 23.83‖u‖.

So E = E_1 and K = 24, without P, R and S_0.

After I had written these lines I opened the draft of the note. Its new Section 2 (`/home/ubuntu/work/build/p003ccp/newsec2.tex`, 16:44 UTC, sha256 316feb544024…) contains the same change (Φf = Λf + δS(f − ∫f)), found by its writer. So the change has been found twice. I read that file line by line: correct, for every F ⊂ Z that C-embeds in all finite-codimensional subspaces it gives F ⊂ G ⊂ Z with bc(G) ≤ 24C. Checked there: (2√2/3)^r ≤ 1/(600CD) is exactly what ‖Λ(1_Qx)‖ ≤ δ|x| needs; the five pieces give (16+3C)(1+η)³; δ|f|_2 ≤ (2.01 + 0.0101)‖Φf‖; 19(1+η)⁴C + 2.01·2.03 < 24C. **This form is the best one for a reader.** With C ≤ 25/24 it gives K = 25. (The comparison of the complete note comes later.)

## 10. The complete note, version `second.tex` (check in progress)

Text: `/home/ubuntu/work/build/p003ccp/versions/second.tex`, sha256 b2587dfdfd4f2d145bacc1f23e7d33a583a91f4ab43f75d98430e74685390b01 (checked).

**Interim result (17:50 UTC): Sections 2 to 5 are correct, line by line. No gap found.** Section 2 is the file `newsec2.tex` of 9.6 with two letters renamed (token comparison). Still open: some quotations, Provenance.

## 11. BLIND-B.md (check in progress)

Text: `ccp/BLIND-B.md`, sha256 8053a3384f9eb9711c5b2ee9f572dfb2564e2ef5e8c88b4869ad0fabee8863b1 (checked).

**Interim result (17:50 UTC): complete and correct, K = 530, dim E < 2n^5.** Details follow.
