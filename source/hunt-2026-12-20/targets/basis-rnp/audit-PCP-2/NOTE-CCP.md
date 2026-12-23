# Lemma H gives the property (**-K) for every Banach space, and with it the CCP version of the basis question

22 December 2026, written by the auditor of `PCP-PARTIAL-2.md` (AI). **Not part of the audited text. Nobody else has checked this note.**
It uses one result of the audited text, Lemma H (constructor), and one published result, Corollary 4 of Girardi and Johnson. New are Lemma S (easy) and the remark that the two fit together.

[GJ95] = M. Girardi, W. B. Johnson, *The complete continuity property and finite dimensional decompositions*, Canad. Math. Bull. 38 (1995), 207–214.
Real or complex scalars. bc(E) = the smallest basis constant of a basis of E. cof(X) = the set of the closed finite-codimensional subspaces of X.

## 1. The definitions and the question in [GJ95] (read in the published version, pp. 207, 211, 212)

- p. 207: "It is open whether a space has the RNP (respectively, CCP) if every subspace with a basis has the RNP (respectively, CCP)."
- p. 211: "A Banach space is said to have the (K, n)-local basis property if each of its n-dimensional subspaces has a finite dimensional superspace which has a basis with basis constant at most K. [...] A Banach space is said to have the (**-K)-property provided that, for each n, each of its finite codimensional subspaces contains a finite codimensional subspace (depending on n) with the (K, n)-local basis property. [...] We do not know any example of a space which fails the (**-K)-property for all K."
- p. 212: "COROLLARY 4. If a Banach space X fails the CCP and enjoys the (**-K)-property, then X has a subspace with a basis that fails the CCP."

## 2. Statement

**Theorem R.** There is an absolute constant K such that every infinite-dimensional real or complex Banach space X has the property (**-K). (K = 2001 with the constants of Lemma H, K = 257 with the constants of `P2-local-basis-property.md`.)

**Corollary.** If a Banach space X fails the CCP, then X has a closed subspace with a Schauder basis that fails the CCP. So X has the CCP if and only if every closed subspace of X with a Schauder basis has the CCP.

The Corollary answers the second half of the question on p. 207. (The first half, for the RNP, is Theorem 1 of the paper on P003.)

## 3. Proof of Theorem R

**Lemma S (stabilization).** Let n ∈ ℕ, ε > 0, Z ∈ cof(X). There is V ∈ cof(X), V ⊂ Z, such that every n-dimensional subspace F of V is (1+ε)-isomorphic to a subspace of *every* V' ∈ cof(X).

(Compactness arguments of this kind over the finite-codimensional subspaces are standard: B. Maurey, V. D. Milman, N. Tomczak-Jaegermann, *Asymptotic infinite-dimensional theory of Banach spaces*, 1995, arXiv math/9403208, Section 1. No claim of novelty for Lemma S.)

*Proof.* Let M_n be the set of the n-dimensional normed spaces (up to isometry) with the metric log d, d = Banach–Mazur distance. M_n is compact. For V' ∈ cof(X) let S(V') be the closure in M_n of the set of the n-dimensional subspaces of V'. It is not empty, and S(V'_1 ∩ V'_2) ⊂ S(V'_1) ∩ S(V'_2). So these compact sets have the finite intersection property, and S_∞ = ∩ S(V') is not empty.
Let U = {E ∈ M_n : d(E, E') < (1+ε)^{1/2} for some E' ∈ S_∞}. U is open and contains S_∞. The compact sets S(V') \ U are directed downwards and have empty intersection, so S(V_1) ⊂ U for some V_1 ∈ cof(X). Put V = V_1 ∩ Z.
Let F ⊂ V, dim F = n. Then F ∈ S(V_1) ⊂ U, so there is E' ∈ S_∞ with d(F,E') < (1+ε)^{1/2}. Let V' ∈ cof(X). As E' ∈ S(V'), there is F' ⊂ V' with d(E',F') < (1+ε)^{1/2}. So d(F,F') < 1+ε. ∎

*Proof of Theorem R.* Let n and Z be given and take V from Lemma S. Let F ⊂ V, dim F = n. Take finitely many functionals in B_{X*} that norm F up to the factor 2, and let X_0 be the intersection of V and their kernels. So ‖x‖ ≤ 2‖x+z‖ for x ∈ F, z ∈ X_0. F (1+ε)-embeds in every finite-codimensional subspace of X. By the remark after Lemma H there are maps j_i : F → X_0 as in Lemma H with C = 1+ε. Lemma H gives a finite-dimensional G ⊂ X_0 with bc(F+G) ≤ 2000(1+ε). And F ⊂ F+G ⊂ V. ∎

The point: Lemma H needs the hypothesis "F embeds uniformly in all finite-codimensional subspaces" only for the one space F. For a fixed dimension this hypothesis is free, after passing to a finite-codimensional subspace. For (*-K), and so for the PCP, V must work for all n at the same time, and there the hypothesis of Theorem Q is really used.

## 4. The Corollary

With Theorem R it is [GJ95, Corollary 4]. The authors describe the proof in a few lines, as a change of their Theorem 1. I wrote it out to check it, also for complex scalars.

Let T : L_1[0,1] → X be bounded, ‖T‖ ≤ 1, and not completely continuous.

*Step A.* There are δ > 0 and real functions r_t with ‖r_t‖_∞ ≤ 1, r_t → 0 weakly in L_1, ‖T r_t‖ > 5δ. [There is a weakly null sequence f_t with ‖Tf_t‖ ≥ c. Real and imaginary parts are weakly null, so we may take f_t real, with c/2. (f_t) is uniformly integrable; let g_t = f_t 1_{|f_t| ≤ M} with ‖f_t − g_t‖_1 ≤ η for all t. For a subsequence g_t → g weakly in L_2, |g| ≤ M. As f_t − g_t → −g weakly, ‖g‖_1 ≤ η. So g_t − g is weakly null, bounded by 2M, and ‖T(g_t − g)‖ ≥ c/2 − 2η. Take η = c/8 and divide by 2M.]

*Step B.* Choose x_t* ∈ S(X*) with x_t*(T r_t) = ‖T r_t‖ and let a_t = Re T*x_t* ∈ L_∞. So ‖a_t‖_∞ ≤ 1, ∫ r_t a_t > 5δ, and Re x_t*(Tf) = ∫ f a_t for real f. For a subsequence r_t a_t → h weak* in L_∞, ∫h ≥ 5δ. So A = {h ≥ 4δ} has positive measure.

*Step C.* Let τ_n > 1, Π τ_n ≤ 2. We construct partitions {A^n_k : k ≤ 2^n} of A into sets of measure α_n = 2^{-n} μ(A), functions h_j, and finite-dimensional spaces G_0, G_1, …. Start: A^0_1 = A, h_1 = 1_A/μ(A), G_0 = span{Th_1}.
Let everything be constructed up to n. Take V_n^0 ∈ cof(X) with ‖y‖ ≤ τ_n‖y+z‖ for y ∈ G_0+…+G_n, z ∈ V_n^0. **By Theorem R there is V_n ∈ cof(X), V_n ⊂ V_n^0, with the (K, 2^n)-local basis property.** Let V_n = ∩_{i≤p} ker y_i*. Let 𝒢 be the finite set of the real functions 1, Re T*y_i*, Im T*y_i*, and Φ = span{g 1_{A^n_k} : g ∈ 𝒢, k ≤ 2^n} ⊂ L_1.
Choose t so large that |∫ r_t f| ≤ η‖f‖_1 for f ∈ Φ, η = δα_n/2, and ∫_{A^n_k} r_t a_t ≥ 3δα_n for all k ≤ 2^n. By Hahn–Banach there is s ∈ L_∞ real, ‖s‖_∞ ≤ η, with ∫ s f = ∫ r_t f on Φ. Let r = (r_t − s)/(1+η). So ‖r‖_∞ ≤ 1, r ⊥ Φ and ∫_{A^n_k} r a_t ≥ (3 − ½)δα_n/(1+½) > δα_n.
Let C_k be the weak* compact convex set of the real f with |f| ≤ 1_{A^n_k} and ∫ f g = 0 for g ∈ 𝒢. It contains r1_{A^n_k}. The functional f ↦ ∫ f a_t has its maximum on C_k at an extreme point u_k, and |u_k| = 1_{A^n_k} by [GJ95, Lemma 2] (Liapounoff). As ∫u_k = 0, u_k = 1_{A^{n+1}_{2k−1}} − 1_{A^{n+1}_{2k}} with two sets of measure α_{n+1}. Let h_{2^n+k} = u_k/α_n and x*_{(n)} = x_t*. Then
(1) Re x*_{(n)}(T h_{2^n+k}) > δ for all k ≤ 2^n, and (2) T h_{2^n+k} ∈ V_n for all k ≤ 2^n.
The span of the T h_{2^n+k} has dimension ≤ 2^n and lies in V_n. Enlarge it to a subspace of V_n of dimension exactly 2^n (V_n is infinite-dimensional). By the (K, 2^n)-local basis property of V_n there is a finite-dimensional G_{n+1} with T h_{2^n+k} ∈ G_{n+1} ⊂ V_n and bc(G_{n+1}) ≤ K.

*Step D.* Let Y be the closed span of the G_n. For y ∈ G_0+…+G_n and z ∈ G_{n+1}+…+G_q, ‖y‖ ≤ τ_n…τ_{q−1}‖y+z‖ ≤ 2‖y+z‖. So the bases of the G_n, one after the other, are a Schauder basis of Y with constant ≤ 2+4K.

*Step E.* Let S : L_1[0,1] → L_1[0,1] be the isometry with S1_{I^n_k} = 1_{A^n_k}/μ(A), I^n_k the dyadic intervals. T S maps the Haar functions into ∪ G_n, so TS : L_1 → Y. For the Rademacher functions ρ_n (weakly null in L_1) TSρ_n = 2^{-n} Σ_k T h_{2^n+k}, and by (1) ‖TSρ_n‖ ≥ δ. So Y fails the CCP. ∎

**Why the dimension matters.** At stage n the number 2^n of the new vectors is known *before* V_n is chosen. This is why (**-K) is enough for the CCP. For the PCP the number of vectors in a k-null family depends on V_n. If this number is bounded, one gets Theorem Q' of `PCP-PARTIAL-2.md` in the same way: take V ⊂ X' with the (K, n_0)-local basis property first, and then the null family in V.

## 5. Tests against known results

- Szarek's spaces (Acta Math. 159 (1987), Prop. 4.1) do not have the local basis structure. They have (**-K), as [GJ95, p. 211] say: far out in the ℓ_2-sum the n-dimensional subspaces are 2-Euclidean. No contradiction.
- Szarek, Cor. 5.6: every finite-dimensional Y ⊂ X lies in some Y_1 ⊂ X with bc(Y_1) ≤ d(Y, ℓ_2^{dim Y})^{1/2}. This is not bounded in n. So Theorem R is not contained in it.
- Theorem R says nothing on the approximation property: bc(E) concerns projections on E and not on X. So there is no conflict with Enflo's or Pisier's spaces.

## 6. Literature

I found no answer to the CCP question and no proof that every space has (**-K). Searched on 22 December 2026: the web (several queries), arXiv ("complete continuity property": 3 hits, only [GJ95] is on the subject), the citing papers of [GJ95] (2, in OpenAlex and in Semantic Scholar, both unrelated), of Szarek 1987 (80) and of Johnson–Rosenthal–Zippin 1971 (276), by title, and the public archive of the machine search for open problems by A. and P. Acuaviva (arXiv 2607.17388; 3144 records; none on the CCP, on [GJ95] or on local bases). Not seen: Casazza's chapter "Approximation properties" (Handbook I, 2001), Pujara 1975, MathSciNet.

## 7. What the next auditor should attack

1. Lemma S: closures in the compact space M_n, and that V' runs over *all* finite-codimensional subspaces of X.
2. The use of Lemma H for one space F, with C = 1+ε, inside V (F ⊂ V, G ⊂ X_0 ⊂ V).
3. Step C: the order of the choices (t only after V_n), the enlargement to dimension 2^n, and complex scalars.
4. Whether the statement is known. A blind reconstruction is possible: Theorem R can be given to another worker as a statement without a proof.
