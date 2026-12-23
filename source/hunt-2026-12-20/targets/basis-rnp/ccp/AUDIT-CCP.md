# AUDIT-CCP: hostile audit of the CCP claim (Lemma H, Lemma S, Theorem R, Corollary)

Auditor: AI, 22 December 2026. Started 16:17 UTC. Not involved in this problem before.
Read before the first verdict: `ccp/frozen/PCP-PARTIAL-2-frozen-1543.md` (sha256 950f9df66a77…9805, checked), `ccp/frozen/NOTE-CCP-frozen-1614.md` (sha256 76cb9b4b9f36…8918, checked), `AUDIT_PROTOCOL.md`, and literature. No other file of `basis-rnp`.

**FIRST VERDICT (16:35 UTC): VALID WITH MINOR FIXES. The proof is complete and correct. The fixes concern only side remarks and references (Section 8).**

**BLIND-A.md (second complete proof, K = 25): VALID (16:50 UTC). Section 9. Recommended as the main proof of the note.**

**The complete note `second.tex`: VALID (18:05 UTC). Section 10. One text must be changed before printing: the Provenance.**

**BLIND-B.md (third complete proof, no one-line hint, K = 530): VALID (18:05 UTC). Section 11. "Independently discovered without a hint" must not be used (11.5).**

**Final text of the note, `final.tex` (sha256 64c36497…) and `final.pdf` (6247cc5e…): RELEASED, read completely (18:53 UTC). Section 12.**

**Main paper [RNP26] (b8c399dd…): lines 114 and 119 released; lines 139 and 847 need the replacement text of 12.3 (what the first blind worker received).**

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

**Label:** answers a published question of Girardi and Johnson (1995). AI-generated. Passed one hostile audit (this report) and two blind reconstructions by other AI agents (BLIND-A: statements and one line of hint for Theorem R; BLIND-B: statements without this hint; both requests named the standard tools, see 10.3 and 11.5). Not checked by a human. Unpublished. No earlier proof found. In the words of the project: **verified (passed hostile audit and blind reconstruction)**; the long form is in 11.6. The PCP question of the sheet stays open.
**Place:** separate short note. On the sheet P003 at most two sentences, in "What stays open", in place of the sentence quoted above. It is a neighbour of P003 and not a partial answer.

Sentences that I accept:

> Girardi and Johnson (Canad. Math. Bull. 38 (1995), p. 207) asked the same question for the complete continuity property (CCP). For the CCP the answer is yes: every Banach space that fails the CCP has a closed subspace with a Schauder basis that fails the CCP. (AI-generated proof; it passed a hostile audit and two blind reconstructions by AI agents; not checked by a human; we found no earlier proof.)

> The proof shows that every infinite-dimensional Banach space has the property (\*\*-K) of Girardi and Johnson with K = 25.

Sentences that must not be used:

- "This solves P003", "This solves the PCP version", or "This is a partial answer to Bourgain's question". (Failing the CCP is a stronger hypothesis than failing the RNP, and the conclusion is about the CCP.)
- "Every Banach space has local basis structure", or "has (\*-K)". This is false (Szarek).
- "K = 257" or "K = 2001" next to a proof that gives 25 (Section 8, fix 1).
- "Independently discovered", also not "without a hint". For BLIND-A the hint gave the idea. BLIND-B had the statement and the names of the main tools (11.5). "Proved again from the statement alone, without the hint" is right for BLIND-B, together with the sentence on the tools.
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

**What was not checked:** no human has read the proof. BLIND-A had a hint for Theorem R, and the requests to both blind workers named the main tools. MathSciNet, Casazza's chapter and the full texts of Pujara 1975, Wessel 1987 and Mankiewicz–Nielsen 1990 were not available.

**Files read after the first verdict:** the sheet, `SHEET-TEXT.md`, `AUDIT-PCP-2.md` (Sections 0–3, 8, 9), `audit-PCP/P2-local-basis-property.md`, `checks-C/check_haar_lemma.py`, `BLIND-A.md`, and the project rules on labels. They changed no point of Section 3.

## 9. The blind proof BLIND-A.md

Text: `ccp/BLIND-A.md`, sha256 90e833d99f9eea03204f76cc4947dcacc3f83797421e1b2b94ce4c15ca0a51bc (checked), 379 lines. Checked line by line on 22 December, 16:40–16:50 UTC. By its header the author (an AI agent) saw only the two statements and one line of hint. The hint is only for Statement 1. (Correction, 18:05 UTC: the request to this agent also named the main tools, see 10.3 and 11.7.)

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

**Independence.** For Theorem R the idea is the same, because the hint gave it. All details were found again. So BLIND-A confirms the theorem, but it is not an independent discovery of the idea. For the Corollary there was no hint except the name of Liapounoff's theorem in the request (11.7), and the proof is really different in Steps B and C.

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

After I had written these lines I opened the draft of the note. Its new Section 2 (`/home/ubuntu/work/build/p003ccp/newsec2.tex`, 16:44 UTC, sha256 316feb544024…) contains the same change (Φf = Λf + δS(f − ∫f)), found by its writer. So the change has been found twice. I read that file line by line: correct, for every F ⊂ Z that C-embeds in all finite-codimensional subspaces it gives F ⊂ G ⊂ Z with bc(G) ≤ 24C. Checked there: (2√2/3)^r ≤ 1/(600CD) is exactly what ‖Λ(1_Qx)‖ ≤ δ|x| needs; the five pieces give (16+3C)(1+η)³; δ|f|_2 ≤ (2.01 + 0.0101)‖Φf‖; 19(1+η)⁴C + 2.01·2.03 < 24C. **This form is the best one for a reader.** With C ≤ 25/24 it gives K = 25. (The complete note: Section 10.)

## 10. The complete note, version `second.tex`

Text: `/home/ubuntu/work/build/p003ccp/versions/second.tex`, sha256 b2587dfdfd4f2d145bacc1f23e7d33a583a91f4ab43f75d98430e74685390b01 (checked), 460 lines, 12 pages, build log without warnings. All numbers of formulas and sections in this part are those of the note. η = 1/100.

**VERDICT ON THE NOTE (18:05 UTC): VALID. All proofs are complete and correct, for real and complex scalars. No gap, no wrong constant. All quotations that I could check are right; 10.2 names the few that I could not check. One text must be changed before printing: the Provenance (10.3, point 1). It is incomplete about what the blind workers saw.**

I read the complete proofs (Sections 2 to 5) three times, and everything else once or twice. The change since 9.6: Section 2 is `newsec2.tex` with two letters renamed (s → t, q → g; compared token by token: 20 changes, nothing else). The three changes in `first-second.diff` (sentence on Wessel, consistency of Θ, number of elements in Remark 7) are right.

### 10.1 Line by line

73. **(2.1).** OK. With N = 2^r and δ = (ND)^{−1/2}/100 it is the same as 6C(2/3)^r D^{1/2} ≤ δ.
74. **2.1, (2.2)–(2.4).** OK. (2.2) stays true for subsequences (put x_k = 0 at the omitted indices). (2.3): difference of two partial sums. (2.4): by (2.3) the error η/(2+2η)·max‖x_k‖ is at most ην_s(x). Ramsey for sets of 2m elements, with finitely many colours by Arzelà–Ascoli.
75. **2.2, (N1), (N2).** OK. L = P+2, so all indices of u_q increase with i, and each block has the pattern −x_i, +x_i, as in u. The mean value telescopes. P → ∞ with fixed x_i. The step from subsets A to θ_i ∈ [0,1] is convexity. The step to θ_0 costs ‖x_0‖ ≤ (1+η)‖u‖; so 2(1+η)².
76. **(N3).** OK. (N2) is used twice with θ_0 = 0 (positive and negative parts), then (2.4) with zero vectors at further indices. No permutation is used: both index sequences increase.
77. **2.3, 2.4.** OK. Coefficients: y_0 and y_I for I in the chain, (2.8), and the five terms 2, 3C, 4, 6, 4 (in units (1+η)³‖u‖). For fixed d both I_i and I_{i+d} (or I_{i−d}) have increasing numbers. 2+3C+4+6+4 ≤ 19C.
78. **2.5.** OK. 2^{−r}(1 + 6C(4/3)^r − 6C) ≤ 6C(2/3)^r, because 6C ≥ 1.
79. **2.6, the Hilbert part for f − ∫f.** OK. Φ(constant x) = x, so F ⊂ G ⊂ Z. (2.12) needs that Γ norms Λ(𝓔). The estimate ‖x_0‖ ≤ (1+η)‖Φf‖ needs that the range of S lies in ker Γ_0; this is true because Γ ⊃ Γ_0 is demanded. δ|f|_2 ≤ (2.01 + 0.0101)‖Φf‖ = 2.0201‖Φf‖ ≤ 2.03‖Φf‖. So Φ is injective.
80. **2.7.** OK. |y| ≤ |f(Q)| and |Rf|_2 ≤ |f|_2, because (Q,l) ↦ 1_Qe_l is orthonormal for |·|_2. Rf − y_0 is the orthogonal projection of Rf. 19(1.01)⁴C + 2.01·2.03 ≤ 19.78C + 4.09 ≤ 23.87C < 24C.
81. **Lemma 6.** OK, and this is the shortest form of the compactness step. A(W) is monotone, and V has the smallest possible number of classes. So A(V∩W) = A(V) for every W. F′ lies in V∩W ⊂ W. The finite union exists because log d is a metric on a compact space.
82. **Proof of Theorem 1.** OK. V is chosen before F and depends on X, n, Z only. Proposition 5 is used with V in place of Z, so G ⊂ V. 24·26/25 = 24.96 < 25.
83. **4.1.** OK. Complex case: real or imaginary part, with c/2 in place of c. ‖f_t − g_t‖ ≤ c/4 by uniform integrability, ‖g‖ ≤ c/4 by weak lower semicontinuity, so ‖T b_t‖ ≥ (c/2)/(2M) = 2ϱ with ϱ = c/(8M). 2ϱ ≤ ‖Tb_t‖ ≤ 1.
84. **4.2, extreme points in place of Liapounoff.** OK. b_t′ exists because the images of the b_t tend to 0 in a finite-dimensional space. ‖Tf‖ ≥ 1.5ϱ/(1+ϱ/2) ≥ 1.2ϱ. 𝒞 contains f, is convex and weak\* compact (a and all g are in L_1). v has ∫va = ‖Tf‖ exactly. If |v| < 1 on a set of positive measure, a function w ≠ 0 on B satisfies finitely many linear conditions, and v ± w ∈ 𝒞. The functions in 𝒢 may be taken real, because v is real. The proof of Lindenstrauss (1966) has the same structure, so "variant" is right.
85. **4.3.** OK. Order: Γ, then n and 2^{n−1}, then V_n, then z_i\*, then v_n, then G_n. T(v_n1_A) lies exactly in V_n. If the span is smaller, it is enlarged inside V_n (dim V_n = ∞).
86. **4.4.** OK. 1.01·(1+50) = 51.51 < 52. G_0 = {0} is no problem.
87. **4.5.** OK. Θ is well defined (now said in the text), isometric on dyadic step functions, and Θρ_n = v_n. TΘ maps into Y because Y is closed.
88. **5.1, proof of Theorem 3(b).** OK. diam ≥ 3κ gives a point at distance ≥ κ from x. Finite families: (B_{X\*})^k is compact, and (i) holds for all w in a weak neighbourhood of 0. ε_n ≤ κ/4, so ‖w′‖ ≥ κ − ε_n ≥ κ/2. Σε_i ≤ 1/2, so Y_0 is bounded. n > n_0 gives (y,x) ∈ 𝒩_{n−1}. Here Theorem 3(a) is used **after** V_n and F_n are chosen; this is the reason for its stronger hypothesis. 1.01·(1+48C) ≤ 49.49C.
89. **Remark 7.** OK with the **number of elements**. (With the dimension of span W it would need a linear choice of the w′. The writer has seen this himself.) d_n is known before V_n; F_n is enlarged inside V_n to dimension d_n.
90. **Corollary 4 (a).** OK. n unknowns, rD equations, n > rD. The map x ↦ U(t_1x,…,t_nx) is a C-embedding because ‖t‖_p = 1. Also for p = ∞.
91. **(b), real scalars.** OK, C = 2λ.
92. **(b), complex scalars.** OK. Upper bound 2λ. Σ_j|β_ij| ≤ ‖f_i‖·2λ. q = 1/(8λ): the expected double sum is ≤ 2λq²n = qn/4, so at most qn/2 bad indices in the mean, and at least n/(16λ) elements remain. The term β_ii does no harm, because |1 − iβ_ii| ≥ 1. Lower bound ½max|t_j|.
93. **(c).** OK, C = 2C_1C_2. X is not reflexive because it fails the PCP.
94. **ℓ_2(X).** OK in both directions. ℓ_2^n(ℓ_2(X)) = ℓ_2(X), so p = 2, C = 1. Converse: U_0 is weakly open (P_m is weakly continuous, the norm is weakly lower semicontinuous), the tails are < ε, and the diameter is ≤ 3ε.
95. **Remark 10.** OK. For the least r in (2.1): N ≤ 2(600CD)^{11.78} ≤ 2(600CD)^{12}.

**Attacks that failed:** V dependent on F; a constant that depends on n, m, r or on the basis of F; a complex multiplier; a permutation of the copies; G not inside Z; a circular choice Γ – S – δ (δ depends on N and D only); loss of the exact condition ∫va = ∫fa at the extreme point; T(v_n1_A) only near V_n.

### 10.2 Quotations

| Source | Result |
|---|---|
| [GJ95], published text | Right: question p. 207 word for word; definitions p. 211; "We do not know any example …" p. 211 word for word; (\*-K) for spaces without cotype and for lattices pp. 211–212; Cor. 3 p. 211; Cor. 4 p. 212; Prop. 5 and Rosenthal's exposition p. 213; Szarek's spaces p. 211; real scalars (Lemma 2, p. 210); the stronger property of the vectors (Theorem 1(1), p. 208). |
| arXiv:math/9302204 | Right: it has neither (\*\*-K) nor this Cor. 4. Its own Cor. 4 is only for spaces that fail cotype. |
| Theorem of Wessel | Right as quoted in [GJ95, p. 207]. Petrakis (p. 713) gives the exact form: a δ-tree whose nodes form a basic sequence. |
| [Pet96, Theorem 7] | Right. |
| [Sz87], Prop. 5.5, Cor. 5.6 | Right (page images of pp. 93–94). |
| [MOP05, p. 176] | The sentence on the RNP and the PCP in L_1 is there, with the names of Bourgain and Rosenthal. The page number comes from the project notes. |
| [ASW10, Section 7] | Right: "for any norm on R^N (or C^N)". Its Section 8 says that the proofs of [FLM77] carry over to the complex case. |
| [MMT95] | Right: compactness in 1.4.4, stabilization in 1.6.4 (arXiv version). |
| [Li66] | Right: J. Math. Mech. 15 (1966), no. 6, 971–972; proof by an extreme point. |
| [RNP26, Section 1.6] | Right: "What stays open", with the conditions on a counterexample. |
| [KP62] | By the attribution in [MOP05]. Not opened. |
| [MP76, Théorème 1.1] | **Not opened by me:** the two servers show a check against automatic readers, and I did not go around it. Auditors C2 and D of the main paper have read it (`AUDIT-D.md` l. 333, `AUDIT-C2.md` l. 293): real scalars. The note uses it only for real scalars, which is right. |
| [Pe71], [JRZ71] | Not opened. The note says so for [JRZ71]. |
| Hint in the Provenance | Word for word as in the request. |

The other entries of the bibliography agree with Crossref.

### 10.3 Changes before printing

**1. Provenance (must).** The note says that the third worker "saw only the statements … and this hint". But the request to this worker also said: "You may consult textbooks and classical papers for standard facts (Ramsey's theorem, Dvoretzky's theorem, compactness of the Banach-Mazur space, Haar functions, Liapounoff's theorem, and so on)." These are the main tools of the proof. The request to the fourth worker (BLIND-B) has the same sentence. A reader must know this. Exact text:

(a) In the sentence on the third worker replace "this worker saw only the statements" by "this worker was given the statements".

(b) After "Sections 2 and 4 are based on it." insert:

```latex
A fourth worker was given the same statements, but not this hint. This worker found a complete proof of both theorems, too, with the constant $530$ in place of $25$. It is close to the first proof and is not printed here. The requests to the third and to the fourth worker also mentioned Ramsey's theorem, Dvoretzky's theorem, the compactness of the Banach--Mazur space, Haar functions and Liapounoff's theorem as examples of standard facts that may be used. The proof in this paper uses the same tools (in Section~\ref{subsec:pm} a variant of Liapounoff's theorem).
```

(c) In place of the two sentences after the GATE comment ("The text of Sections … has been checked only by the worker who wrote it. No proof has been found without a hint so far.") put:

```latex
The same auditor then read the proof of the fourth worker and the complete text of this paper, and found no error and no gap in the proofs.
```

This sentence is true for `second.tex` with the changes of this list. If a proof is changed after that, I have to read the change first.

**2. Remark 9.** "So Theorem 3(a) does not hold for all Banach spaces" → "So the conclusion of Theorem 3(a) does not hold for all Banach spaces." (Theorem 3(a) itself has a hypothesis and is true.)

Optional:

**3.** Section 2.4: "Indeed, either I and I_i are disjoint, or I ⊂ I_i". The third case I ⊋ I_i cannot happen: then t would be in the interior of I, and I would be in the chain. Half a sentence is enough.
**4.** Remark 8: "all infinite-dimensional Banach spaces".
**5.** Remark 10, two facts that the proofs give and the note does not say (both are checked). I recommend them, because they answer the natural question on the size of G:

```latex
The map $\Phi f\mapsto\int_0^1f$ is a projection of $G$ onto $F$, and its norm is at most $1+\eta$. The proof that was found first gives a larger constant, but the smaller dimension $\dim G<2D^5$ (for $D\ge2$).
```

The first follows from (1.1) for Γ_0. The second: in the first proof (Lemma H) dim(F+G) = D·2^h with the least h such that 2^{h/4} ≥ D. BLIND-B has the same number. See 10.4 for more.
**6.** Section 1.3: "we have not seen [MP76]": still true for the writer and for me. "Other workers of this project have read the theorem" could be added.
**7.** The letter r has three meanings (depth in Section 2, number of classes in Lemma 6, number of functionals in 5.2). Harmless.
**8.** Provenance: "All workers use the same AI system. So their errors may be correlated." By the file headers both blind workers are Claude Opus 5.6, and so am I; I do not know it for the others. The first sentence of the Provenance names one system. I recommend this addition.

Everything else in the Provenance is right: two audits of the first proof of the main step (`AUDIT-PCP-2.md` and this report), one of Theorem 3 (`AUDIT-PCP-2.md`), one of Theorems 1 and 2 (this report), and Theorem 1 was noticed by the auditor of the PCP text (`AUDIT-PCP-2.md`, Section 8).

### 10.4 The dimension of G (my own remark; optional; nobody else has checked it)

The note has dim G ≤ 2D(600CD)^{12}. The same proof gives much less, with two changes:

- **John's ellipsoid in place of the Auerbach basis:** a Euclidean norm with ‖x‖ ≤ |x| ≤ D^{1/2}‖x‖ on F, and e_1,…,e_D orthonormal for it. Then (2.11) needs D^{1/2} in place of D in (2.1). Nothing else changes. dim G ≤ 2(600C)^{12}D^7.
- **Weight w in place of 3/2**, √2 < w < 2 (and 2/w in place of 4/3). The constant 19C becomes A = 2 + Cw/(w−1) + 2/(2−w) + 2w/(2−w) + 2/(w−1), and (2.1) becomes (w/√2)^r ≥ 200CwD^{1/2}/(2−w). Then bc(G) ≤ 1.01⁴A + 4.09.

| w (C = 1) | bc(G) ≤ | dim G, Auerbach basis | dim G, John |
|---|---|---|---|
| 3/2 | 23.9 | D^12.77 | D^6.88 |
| 8/5 | 26.0 | D^6.62 | D^3.81 |
| 2^{3/4} | 29.4 | D^5 | D^3 |
| 7/4 | 34.3 | D^4.25 | D^2.63 |

So with w = 2^{3/4}: bc(G) ≤ 30C and dim G ≤ 2(1058C)⁴D³. Checked by hand and in exact arithmetic (`audit/check_weights.py` → `audit/check_weights_out.txt`: w = 3/2, 5/3, 37/22, 7/4 and r ≤ 5; 134148 entries, 0 violations).

**Lower bound.** F is (1+η)-complemented in G. By [Sz87, Prop. 5.2, p. 92] there is for every D a real D-dimensional F such that dim G·λ·bc(G) ≥ c(D/(1+ln D))^{3/2} whenever F is λ-complemented in G. Take X = ℓ_2(F); there C = 1 is possible. So the exponent cannot be less than 3/2 for spaces G of this kind.

Text for a remark, if the writer wants it (he must check it himself first):

> *Remark.* The map Φf ↦ ∫f is a projection of G onto F of norm at most 1+η. The dimension of G can be made smaller if the constant may be larger. Replace the weight 3/2 by w ∈ (√2, 2), and the Auerbach basis in Section 2.6 by an orthonormal basis for a Euclidean norm with ‖x‖ ≤ |x| ≤ D^{1/2}‖x‖ (John's theorem). The proof works if (w/√2)^r ≥ 200CwD^{1/2}/(2−w). For w = 2^{3/4} it gives bc(G) ≤ 30C and dim G ≤ 2(1058C)^4D^3. On the other hand, by [Sz87, Proposition 5.2] there are real spaces F for which every space G with a basis that contains F as a complemented subspace has dimension at least c(D/(1+ln D))^{3/2}, where c > 0 depends only on bc(G) and on the norm of the projection.

### 10.5 Programs

The writer's `check_exact.py`, run again, gives the same output. For r = 6, 7 it compares only the entries on the chain. My `audit/check_blindA_exact.py` compares the complete matrix for all r ≤ 7. So the sentence "A small program confirmed the formulas and the bounds in Section 2.4 for all r ≤ 7 in exact arithmetic" is right.

## 11. BLIND-B.md

Text: `ccp/BLIND-B.md`, sha256 8053a3384f9eb9711c5b2ee9f572dfb2564e2ef5e8c88b4869ad0fabee8863b1 (checked). Read line by line.

**VERDICT ON BLIND-B (18:05 UTC): VALID and complete. Both statements, real and complex scalars, all details. K = 530, dim E < 2n⁵ for n ≥ 2, F is 2-complemented in E, and the basis of Y has constant ≤ 4K+2 = 2122.**

### 11.1 Line by line

96. **(S1)–(S7).** OK. (S7) is used for real multipliers only.
97. **3.1, choice of V.** OK. The closures D(W) are directed downwards and compact, so finitely many are enough. (3.1): d(F,C) < √2 and d(C,F′) < √2.
98. **3.2, pairs (A_k, B_k)** (a copy of F and a copy of ℓ_2^n for every k). OK. The constants of (3.3) and (3.4) have product ≤ e^{1/2} < 2.
99. **Lemma 1** (Ramsey, then differences). OK. L = 4q, c = 1/(4(1+2L)), finite nets, factor 2 in (3.5). Mean value over R = 32q shifts, gaps of length R+1. The error e/R has norm ≤ ‖v‖, because ‖e‖ ≤ 32q‖v‖. This gives the factor 3 for subsets with x_0, and 5 without x_0. So a finite mean value replaces the limit P → ∞ of the note.
100. **3.4, definition of E.** OK. S is the least integer with 2^{S/4} ≥ n, so 2^S < 2n⁴. Φ is injective, F ⊂ E ⊂ V, and Φ(f) ↦ ∫f has norm ≤ 2.
101. **3.5, formulas (3.6)–(3.11).** OK by hand, and exactly for S ≤ 6 (11.2).
102. **3.5, 3.6, estimates (3.12)–(3.16), (i)–(iv).** OK. 14.4 + 5 + 279.5 + 226.9 = 525.8 ≤ 530. The dangerous middle term is not estimated level by level but with the subset property; so no factor log n is hidden.
103. **4.1, Lemma 2.** OK. Liapounoff is applied to finitely many real functions, for one chosen functional. ‖Tr‖ ≥ δ/2 because (3/5)δ > δ/2.
104. **4.2–4.5.** OK. Order of the choices as in the note. Product of the constants ≤ e^{1/3}. The isometry j is as in BLIND-A.

### 11.2 Computation

`audit/check_blindB.py` → `audit/check_blindB_out.txt`: (3.9)–(3.11) and the bound (3.10) for all S ≤ 6 in exact arithmetic, 5460 linear forms, 0 differences. All numerical constants of 3.2–3.6 and Section 4: true. Its remark that better parameters bring K below 100 is right (the limit of the same computation is 74.3).

### 11.3 Is it another idea?

**No.** For Statement 1 it is the idea of our first proof (Lemma H), found again: the same Haar functions normalized in L_2, the same Hilbert weights n^{−1/2}2^{r/4}, the same depth 2^{S/4} ≥ n, the same use of Ramsey's theorem. Differences in detail: a separate Hilbertian copy B_I for every Haar function (we had one Hilbert space for all), and finite averages with nets in place of limits. Statement 2 has the same proof as in BLIND-A (one function for all cells, Liapounoff).

### 11.4 What it has and the note does not have

- **An explicit small dimension:** dim E < 2n⁵. The note has the exponent 13. Our first proof gives the same number 2D⁵, but did not say it. The form of 10.4 gives D⁵ or D³. So the bound is not a new idea, but it should be mentioned (10.3, point 5).
- **F is complemented in E.** True in the note, too, with 1+η in place of 2, but not said there (10.3, point 5).
- **A good explanation why V must be far out.** Let P be a partial sum projection of E = F ⊕ W with P_11 ≈ λI. Then P² = P gives P_12P_21 ≈ λ(1−λ)I. In a long chain of partial sums λ goes from 0 to 1 in small steps, so somewhere it is near 1/2. There F factors through W. This is impossible if W is a Hilbert space and F is far from Hilbert spaces, but possible if W contains copies of F. One or two sentences of this kind would help the reader in Section 1.4. It is a heuristic and must be called so.

**Recommendation:** keep the proof of the note as the only printed proof (constant 25, general C, shorter). Do not print BLIND-B. Mention it in the Provenance with the text of 10.3.

### 11.5 "Independently discovered without a hint"

**This sentence must not be used**, not for the theorems and not for the proof:

1. The **statement** was given to the worker. That far-out subspaces of a fixed dimension have uniformly good superspaces is itself a main part of the discovery.
2. The request **named the main tools** (10.3, point 1). It also said: "Statement 1 speaks only about subspaces F of a fixed dimension far out in X".
3. The blind workers and this auditor are the same language model, and the first proof comes from the same system. Agreement of such workers is weaker evidence than agreement of independent people.

What may be said is: **"proved again from the statement alone, without the hint"**, together with the sentence on the tools. The exact text is in 10.3.

Otherwise the reconstruction was clean, by the logs of the two workers on this machine: each got one message only, the request; no later hint; no use of the web, of git or of the repository. BLIND-B was written between 16:18 and 16:45 UTC.

### 11.6 Label after this check

- Project: **verified (passed hostile audit and blind reconstruction)**. The long form is: one hostile audit of all statements; two blind reconstructions, one with a one-line hint and one without it; both requests named the standard tools; not checked by a human.
- Sheet P003, in brackets after the statement: "(AI-generated proof; it passed a hostile audit and two blind reconstructions by AI agents; not checked by a human; we found no earlier proof.)"
- `SENTENCES.md` of the writer is right. Its shorter bracket ("AI proof, checked by AI auditors, not by a human; we found no earlier proof") may also be used.
- **For the coordinator, the main paper [RNP26] has the same point.** (Added 18:53 UTC: this proposal is not enough; see items 117 and 118.) Its Provenance says of the two workers who proved Theorem 2: "One of them had no hint" (and Section 1.5, l. 139: "found without a hint"). But the statement that both workers received (copied word for word in `basis-rnp/BLIND-B.md` l. 22 and `BLIND-B2.md` l. 21) has a list "Known facts around it that you may use without proof": Bourgain's theorem on finite-dimensional decompositions, Rosenthal's ℓ_1 theorem and the theorem of Bourgain, Fremlin and Talagrand, James' distortion theorem, and the theorem of Pełczyński and of Johnson, Rosenthal and Zippin. It also says where the difficulty is. Step C of the printed proof uses Rosenthal and Bourgain–Fremlin–Talagrand. I propose to add there: "The requests to these two workers also listed known facts that may be used, among them Rosenthal's $\ell_1$ theorem, the theorem of Bourgain, Fremlin and Talagrand, and James' distortion theorem." In `BLIND-C.md` (Theorem 1) the statement has only definitions. I have not seen the full requests. This is outside my task; you decide.

### 11.7 Correction of my earlier report

In Sections 7 and 9 (16:50 UTC) I wrote that BLIND-A saw "only the statements and one line of hint", and that it had no hint for the Corollary. This was taken from the header of the file. I had not read the request. It is not complete: the request named the tools, and Liapounoff's theorem is one of the tools for the Corollary. I have corrected these passages. The mathematical verdicts do not change.

## 12. Final readings (22 December 2026, 18:40–18:53 UTC)

| File | sha256 | |
|---|---|---|
| `versions/final.tex` (CCP note) | `64c36497e7985fa659c28cc43214863d701a8349bc967083179c0ed4ab3a8ec4` | 469 lines |
| `versions/final.pdf` | `6247cc5e46cb68711ca82cb8d0ea0459b7fdd02d0ff04cf324472425d1d50859` | 13 pages |
| `versions/second-final.diff` | `8b751cf6f9bc1e2648c91460353b4ae9f5f6802b411969dee8c436f02577a624` | complete: my own diff is the same |
| `papers/p003-schauder-bases-radon-nikodym-property.tex` | `b8c399ddce96a4768aba8e7d95676114f8cf8eab85a545d9e4784a4a43e3a54c` | |
| `papers/p003-schauder-bases-radon-nikodym-property.pdf` | `fd46f882e796ac41896ee523a0005c1121dbb17142dfa8e621ba75a595831d2e` | 24 pages |

I compiled copies of both .tex files outside the repository. The text of the two PDFs is the same as the text of my builds. No undefined references, no overfull boxes.

**VERDICT, CCP note: RELEASED, without changes.** I have now read the complete text of `final.tex`, line 1 to line 469, and found no error and no gap. So the sentence in the Provenance on "the complete text of this paper" is literally true for this file.

**VERDICT, main paper: lines 114 and 119 RELEASED. Lines 139 and 847 NOT YET: replace three passages by the text in 12.3.** No statement and no proof is concerned. What the two lines say about the two workers of Theorem 2 is right. But they let the reader believe that the worker who proved Theorem 1 for spaces with the CPCP got only the statement. This is not true.

### 12.1 The CCP note: the changed lines

105. **217 (inside a proof).** OK. If I ⊋ I_i, then t would be an interior point of I, and I would be in the chain. So I is disjoint from I_i or lies in one half of I_i; h_{I_i} is constant on I, and ∫_0^t h_I = 0.
106. **115.** OK. [Pe71] was read in the scan by the writer (`PAPER-NOTES.md` l. 128), so it is right that it is not in the list of works known only from quotations. [MP76, Théorème 1.1] was checked by both auditors of [RNP26].
107. **120 (heuristic).** OK. P² = P gives P_12P_21 = P_11 − P_11², and consecutive projections differ by rank one. It is called heuristic, and nothing depends on it.
108. **127.** True. The theorem gives a weakly null tree with ‖x_A‖ ≥ δ, basic in some order, whose sums g_A along initial segments lie in the set. Its closed span has a Schauder basis and contains all g_A. Each g_A is the weak limit of g_{(A,n)} = g_A + x_{(A,n)}. So the set of the g_A has no small relatively weakly open subsets. The main paper has the result of Ghoussoub and Maurey in Section 1.4, as cited. *Optional* (no reason to build again): "is violated by a **nonempty** subset A".
109. **412, 416, 420.** OK. The first proof has dim G = D·2^h with the least h such that 2^{h/4} ≥ D. For D ≥ 2 this is less than 2D⁵; for D = 1 it is false, so "for D ≥ 2" is needed, and it is there.
110. **424 (Remark 11).** All bounds derived again; right.
   - w = 3/2: N ≤ 2(600CD)^{11.77}. The constant is 16 + 3C ≤ 19C.
   - John: ‖x‖ ≤ |x| ≤ D^{1/2}‖x‖ holds for real and complex scalars. (2.11) then needs D^{1/2} in place of D; (2.13) and Section 2.7 stay the same.
   - Weight w: the five terms are 2, Cw/(w−1), 2/(2−w), 2w/(2−w), 2/(w−1). The sum is the printed one. For an atom ‖Λ(1_Qx)‖ ≤ (2Cw/(2−w))w^{−r}‖x‖. This gives (w/√2)^r ≥ 200CwD^{1/2}/(2−w).
   - w = 2^{3/4}: 21.79 + 2.47C ≤ 24.26C, so bc(G) ≤ 29.33C ≤ 30C. 200w/(2−w) = 1057.05 ≤ 1058, so N ≤ 2(1058C)⁴D².
   - Lower bound: [Sz87, Proposition 5.2, p. 92] is, on the page image, dim Y·‖A‖·‖B‖·bc(Y) ≥ c(n/(1+ln n))^{3/2} for BA = I_X, with a real space X. Take for A the inclusion and for B the projection P.
111. **430, 432, 433 (Provenance).** True. I compared the text with the requests that the two blind workers really received (the logs of the workers are on this machine). They are the two request files plus one sentence on short work steps. The hint is quoted word for word, and the names of the tools are complete. Between the request and the proof neither worker got any other message.
112. **[LS12], [SA12].** The data agree with zbMATH and with the title page of the thesis. The handle 10481/21726 exists and leads to the repository of the University of Granada; the page itself did not load.
113. **The rest of the text.** Sections 2 to 5 are, except for line 217, the text of `second.tex`. I read them once more, and also all remarks and all references. Items 73–95 stay valid.

### 12.2 The main paper: the four lines

114. **114.** Right, by item 108. The sentence on sets is needed, because Section 1.2 defines the PCP only for spaces. For closed bounded sets it agrees with the definition in the review and in the thesis (Def. 1.4). "Follows from a theorem of" is exact, because the theorem is about trees.
115. **119.** Right, and consistent with 114.
116. **847, the two workers of Theorem 2.** Right. The two requests have the same list. All four numbered facts and the sentence on the difficulty are in the paper. Only the elementary remark on decompositions with good bases is missing; harmless. Both hints in this line are quoted word for word. The worker without a hint was offered one and did not take it.
117. **847 and 139, the worker of Theorem 1 (`BLIND-C.md`). Not right as it stands.** The file `BLIND-C.md` repeats only the definitions and the statement. But the request itself had one more paragraph, which the file does not repeat:

> BACKGROUND (published, may be used). J. Bourgain, Dentability and finite-dimensional decompositions, Studia Math. 67 (1980), 135-148: every Banach space that fails the RNP has a closed subspace that has a finite-dimensional decomposition (FDD) and fails the RNP. The construction in that paper (case II) uses an operator T from L_1 to X, the convex sets C(A) = {Tf : f a probability density that vanishes off A}, small convex combinations of such sets, and an order of the choices in which the norming functionals are chosen before the points. An FDD with blocks of growing dimension does not give a basis in general.

   And in the task: "If you can prove only a part (for example for spaces with non-trivial type, or for spaces that contain l_1^n uniformly), say exactly which part".

   This is real help:
   - The blind proof uses all of these tools, with the same letters T and C(A), and the functionals before the points.
   - The sets C(A) are not even Bourgain's form. He works with slices, as Section 3.4 of the paper says. They are the form of *our* proof.
   - The two examples of partial results are close to the two cases of the blind proof and to the cases (3) and (4) of the printed proof.

   "Without a hint" may stay, because the request does not name the new ideas of the printed proof (two separated copies, random subtree, averages, telescoping lemma), and the worker did not ask for a hint. But the paper must say what the request contained. As it stands, "The requests to *these two* workers also listed known facts" (847) and "but, *like the second one*, with a list" (139) say the opposite by contrast.
118. **847, the last attempt.** The same request had the same paragraph, word for word, and the hypothesis CPCP. At 18:38 UTC this worker had only partial results. So "has not led to a proof so far" is right; "for Theorem 1" is not exact.

### 12.3 Exact replacement text for the main paper

**(a) Line 847, beginning.** Replace

```latex
One such worker proved Theorem~\ref{thm:main} for spaces that have the CPCP, without a hint. Two others independently proved
```

by

```latex
One such worker proved Theorem~\ref{thm:main} for spaces that have the CPCP, without a hint. But the request to this worker quoted Bourgain's theorem \cite{Bo80} and named tools for its proof in this case: an operator $T$ from $L_1$ to $X$, the convex sets $C(A)$ of Section~\ref{subsec:cells}, small convex combinations of such sets, and an order of the choices in which the norming functionals are chosen before the points. Our proof uses these tools, too. The request also said that a decomposition with blocks of growing dimension does not give a basis in general, and it named spaces of type $p>1$ and spaces that contain the spaces $\ell_1^n$ uniformly as examples of special cases. Two others independently proved
```

**(b) Line 847, near the end.** Replace

```latex
One more attempt, for Theorem~\ref{thm:main}, has not led to a proof so far. This worker has the following hint:
```

by

```latex
One more attempt, for Theorem~\ref{thm:main} and spaces that have the CPCP, has not led to a complete proof so far. The request to this worker has the same information on Bourgain's theorem and on the tools, and the following hint:
```

**(c) Line 139.** Replace

```latex
was found without a hint, but, like the second one, with a list of known facts that may be used (see ``Provenance'').
```

by

```latex
was found without a hint. The requests to all three workers also named known facts that may be used (see ``Provenance'').
```

Each old passage occurs exactly once. I built the paper with (a), (b) and (c) outside the repository: 24 pages, no overfull boxes, no undefined references. **With exactly these three replacements and no other change the main paper is released, too;** I need not see it again.

If the last attempt succeeds, the prepared line for the case A1 needs the same information: "But the requests to both workers quoted Bourgain's theorem …".

### 12.4 Other places with the same omission (for the coordinator)

- `problems/p003-rnp-pcp-determined-subspaces-schauder-basis/problem.tex`, l. 103, and `SHEET-TEXT.md`, l. 47. Replace "`without a hint. The others proved Theorem~2,`" by

```latex
without a hint; but the request named Bourgain's theorem and tools for its proof in this case (an operator from \(L_1\) to \(X\), the images of the probability densities on a set, small convex combinations, the order of the choices). The others proved Theorem~2,
```

- `SHEET-TEXT.md`, l. 136 (case A1). After the first hint insert:

```latex
The requests to these two workers also named Bourgain's theorem and tools for its proof in this case (an operator from \(L_1\) to \(X\), the images of the probability densities on a set, small convex combinations, the order of the choices).
```

- `SHEET-TEXT.md` l. 148 and `PAPER-NOTES.md` l. 174 ("`BLIND-C.md`: definitions, nothing else") and l. 1227 ("The request of `BLIND-C.md` has no such list. So …") are wrong.
- The header of `BLIND-C.md` ("saw only the statement") should mention the background paragraph.

The label "verified for real scalars (passed hostile audit and blind reconstruction)" does not change.

### 12.5 Correction of my own report

In 11.6 I proposed the sentence on "these two workers" for the main paper. At that time I had compared only the files `BLIND-B.md`, `BLIND-B2.md` and `BLIND-C.md`, not the request behind `BLIND-C.md`. So the wrong contrast in lines 139 and 847 comes partly from my own proposal.
