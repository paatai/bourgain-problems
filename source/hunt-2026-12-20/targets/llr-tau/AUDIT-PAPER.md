# Audit of the paper on P217: property τ along nested co-final families (a conjecture of Long, Lubotzky and Reid)

22 December 2026. The referee is an AI worker who had no part in finding the proof. No human has checked this report.

**Object.** `papers/p217-long-lubotzky-reid-property-tau.pdf` (25 pages) and `.tex`, version of 10:12 UTC.

- sha256 of the pdf: `9b46bbe47cb3f5ebfce506a5cd478b77222ea3447036150f719978ac6b417af7`
- sha256 of the tex: `05e0a43ae1ae0181aec0a777d773c1f4c9c195dfec9b9a95153e86f983a065da`

Both files were still the same when I finished (12:09 UTC). All numbers of theorems, formulas and pages below refer to this pdf. Section 13 checks the final version of 12:36 UTC (28 pages), in which the fixes are made.

**Order of reading.** I read the whole paper and its sources first, and I wrote down my verdict at 10:59 UTC (`audit-paper/own-verdict-before-comparison.md`). Only after that did I open CONSTRUCTOR.md, AUDIT-C.md, AUDIT-AB.md, BLIND.md and LOG.md. Section 8 compares. I read all proofs line by line seven times.

## 0. Result

| Statement | Verdict |
|---|---|
| Theorem 1 (subgroups of SL(2,ℂ)) | **VALID** |
| Theorem 2 (the conjecture, all n) | **VALID WITH MINOR FIXES** |

I found no error in the proofs of the paper. The three most serious issues are these.

1. **The published proof of one quoted theorem has a gap.** Claim 2 in Section 7.2 uses Proposition 7 of Salehi Golsefidy and Varjú [SGV12]. The proof of that proposition uses their Proposition 17, and one sentence in the proof of Proposition 17 is false for some subgroups, for example for finite subgroups that are not central. Proposition 7 is still true: the gap can be closed in a few lines (Section 4.2 below). There is also a way around it, through a preprint. The paper says that it uses only published results, so it needs a short note. The text is fix R2 in Section 9.
2. **One sentence about the example in Remark 20 is not proved.** The paper says that this group belongs to none of the classes for which the conjecture was known. This is proved for the given matrices, but not for the abstract group, and the conjecture depends only on the abstract group. The theorems do not depend on this sentence. Fix R3.
3. **Open places, incomplete credit, and one false conjecture.** The abstract and the Provenance section still contain placeholders. The credit is right but not complete. Conjecture 2.25 in Lubotzky's survey is cited as an open question, although it is false as stated. Fixes R1, R4, R5 and R6.

## 1. Claim as stated

**The conjecture at the source.** D. D. Long, A. Lubotzky and A. W. Reid, *Heegaard genus and property τ for hyperbolic 3-manifolds*, J. Topology 1 (2008), 152–158, p. 157:

> Conjecture. Let Γ be a finitely generated subgroup of GL(n,**C**) whose Zariski closure is semi-simple. Then Γ has a co-final (nested) family 𝓛 = {N_i} of finite index normal subgroups, for which Γ has Property τ with respect to 𝓛.

The definitions are on pp. 152–153 of that paper. "Co-final" means that the intersection of all N_i is trivial. "Property τ with respect to 𝓛" means that the Cayley graphs of the groups Γ/N_i, for a fixed finite generating set of Γ, are expanders.

**The sheet** (`problems/p217-long-lubotzky-reid-conjecture/problem.tex`) quotes Bourgain and Gamburd, C. R. Acad. Sci. Paris 346 (2008), p. 621:

> Long et al. [10] also put forward the conjecture that any finitely generated subgroup Γ of GL(n, C) with semi-simple Zariski closure has a co-final (nested) L = {N_i} of finite index normal subgroups for which Γ has property τ with respect to L. It seems reasonable to believe that moduli q = p^n and the proof of our theorem may provide an approach.

The question on the sheet is: "Long-Lubotzky-Reid conjecture (property tau along a cofinal nested family) via moduli p^n".

**The paper.**

> **Theorem 1.** Let Γ be a finitely generated subgroup of SL(2,ℂ) that is not virtually solvable. There are primes p_1 < p_2 < ⋯ and surjective homomorphisms ρ_j : Γ → SL(2,𝔽_{p_j}) such that the groups N_j = ker ρ_1 ∩ ⋯ ∩ ker ρ_j have the following properties. (a) N_1 ⊃ N_2 ⊃ ⋯, every N_j is a normal subgroup of finite index in Γ, and Γ/N_j is isomorphic to SL(2,𝔽_{p_1}) × ⋯ × SL(2,𝔽_{p_j}). (b) ⋂_j N_j = {1}. (c) Γ has property τ with respect to {N_j}.

> **Theorem 2.** Let n ≥ 1, and let Γ be a finitely generated subgroup of GL(n,ℂ) whose Zariski closure is semisimple, connected or not. Then Γ has normal subgroups N_1 ⊃ N_2 ⊃ ⋯ of finite index with ⋂_j N_j = {1} such that Γ has property τ with respect to {N_j}.

## 2. Does it answer the sheet's question?

**Yes. Theorem 2 is the whole conjecture, in its stronger form.** Point by point:

| | Conjecture | Theorem 2 |
|---|---|---|
| Group | finitely generated subgroup of GL(n,ℂ) | the same, for every n ≥ 1 |
| Hypothesis on the Zariski closure | semisimple | the same, connected or not; finite groups are included |
| Other hypotheses (non-elementary, number field, …) | none | none |
| Subgroups | normal, finite index | the same |
| Nested | in brackets | yes |
| Intersection | trivial | trivial |
| Which family | there is one | one is constructed |

- *The word "nested".* It stands in brackets in the conjecture. On p. 155 the authors treat it as an additional property: "Although Theorem 1.2 provides a co-final family, it does not provide a family which is co-final and nested." The paper proves both properties, so the reading of the brackets does not matter.
- *The word "semisimple".* The paper calls G semisimple if G⁰ has no connected solvable normal subgroup other than {1}. This is the widest usual meaning. A narrower meaning gives fewer groups, so these are covered as well.
- *Theorem 1.* On p. 157 the authors write: "It seems quite possible that Theorem 1.2 and Proposition 3.1 hold for any finitely generated subgroup of SL(2,**C**) which is not virtually soluble." Theorem 1 proves this, and its family is nested.

**More than asked.** The family is nested. All N_j are congruence subgroups for a finitely generated ring A ⊂ ℂ with Γ ⊂ GL(n,A). The quotients Γ/N_j are explicit in Theorem 1. For general n, Proposition 13 describes the images of a subgroup Γ_1 of finite index: they are products H_{p_1} × ⋯ × H_{p_j}.

**Less than the heading of the sheet.** The heading names the approach through the moduli p^n. The paper does not use this approach, and for groups with transcendental entries it proves nothing about it. It says so clearly in Sections 1.2 and 1.5. It also proves nothing about all congruence subgroups (Question 4 in [SGV12]), and it computes no constants.

**The sheet needs a correction.** It says that the case of transcendental entries "seems to reduce to p-adic spectral gap for non-algebraic dense subgroups, which is open". A p-adic gap would be enough, but it is not needed, because the family can be chosen. The text in `next/sheet-remark.tex` says this correctly.

## 3. Step-by-step check

**How the proof works.** Let A be the ring generated by the matrix entries. For each prime p_j the paper chooses its own homomorphism φ_j : A → 𝔽_{p_j}, such that the j-th element of Γ is not killed. N_j is the common kernel of the first j reductions. So the family is nested and co-final by construction. For property τ two facts are needed. First, each single reduction must have a spectral gap that does not depend on j; this is Breuillard–Gamburd for SL(2), and Proposition 14 in general. Second, the gap must pass to the product of the first j reductions; this is Lemma 4, and it works because the primes grow extremely fast.

"OK" means: I checked every line, and the step is right if the quoted theorems are right. Section 4 is about these theorems.

### 3.1 Tools (Section 3 of the paper)

1. **Property τ, formula (1.1). OK.** The definition does not depend on the generating set, because |ghX∖X| ≤ |gX∖X| + |hX∖X|.
2. **Averaging operators, formula (3.1). OK.** T commutes with right translations, so all diagonal entries of the matrix of T^l are equal to μ^{*l}(ker π).
3. **Lemma 3 (expansion and spectral gap). OK.** The proof of the Cheeger inequality is complete: (2h/k)² ≤ 8(1−λ), so λ ≤ 1 − h²/(2k²). Because 1 ∈ S_1, all eigenvalues are at least −1 + 2/k. In (c), ‖sf−f‖² = 2|sX∖X| is right.
4. **Lemma 4 (very sparse products). OK.** This is the central new step.
   - *The map is onto.* By Goursat's lemma it is enough to exclude a common quotient F ≠ {1}. Such an F would have |F| ≥ 1 + d_j² > Π_j, but |F| ≤ Π_j.
   - *The gap.* ℓ²_0(Q_j) = U ⊕ V. On U the operator is the one for j−1 factors. An eigenspace in V is invariant under the right translations by H_j and contains no invariant function except 0. So its dimension is at least d_j.
   - *The trace.* It is at most |Q_j|(1/|H_j| + (1−κ)^{2q}) ≤ 2Π_j ≤ d_j^{1/2}. Here only the gap of the last factor is used.
   - *The number q.* We have |H_j| ≥ 1 + d_j² ≥ 17, so κ^{-1}log|H_j| ≥ 2 and 2q ≤ 2κ^{-1}log|H_j|. This gives |λ| ≤ exp(−κ/(4B)).
   - *No loss in j.* The norm on U ⊕ V is the maximum of the two norms, and the bound on V does not contain j.
5. **Lemma 5 (subgroups of finite index). OK.** The splitting f = f_0 + f_1 commutes with the left translations because Q_1 is normal.
6. **Lemma 6 (existence of specializations). OK.** It uses the Nullstellensatz for A[1/b] ⊗ ℚ and Chebotarev's theorem.

### 3.2 Theorem 1 (Section 4)

7. **Lemma 7 (proper subgroups of SL(2,𝔽_p)). OK for every prime, also for p = 2 and p = 3.** This lemma replaces Dickson's list.
   - *p divides |H|.* The Sylow p-subgroups of H have order p, and each of them fixes the points of exactly one line. If there is only one, H preserves a line and is triangular, so H'' = {1}. If there are two, then after a conjugation in GL(2,𝔽_p) the group H contains all u(t) and all v(t), so H is not proper.
   - *p does not divide |H|.* All elements are diagonalizable, so every non-trivial element of the image H̄ in PGL(2) has exactly two fixed points. The count gives 2 − 2/h = Σ(1 − 1/e_i), so there are two or three orbits. With two orbits H is abelian. With three orbits either a subgroup of index 2 is abelian, and then H'' = {1}, or h is 12, 24 or 60, and then |H| ≤ 2h ≤ 120.
   - *Check by computer* for p ≤ 13: no counterexample (Section 6). For p = 11 there is a proper subgroup of order 120 with H'' ≠ {1}, so the number 120 cannot be made smaller.
8. **Step 1 (full image). OK.** If φ(a_0) ≠ 0, the image has at least 121 elements and a non-trivial second derived group.
9. **Step 2 (uniform gap). OK.** The theorem of Breuillard and Gamburd speaks about sets with *less* than half of the vertices. The paper treats sets with exactly half of the vertices separately and correctly; for this it needs |H| ≥ 4(1+c)/c. The number κ depends only on c and k. If ρ is not injective on S_1, elements are counted with multiplicity, and the argument still works.
10. **Step 3 (Frobenius bound). OK.** For p ≥ 7 we have p ≤ d(p)², so B = 6 is right.
11. **Step 4 (choice of the primes). OK.** There are at least c'P/log P good primes below P and at most P^{1/2} exceptional ones.
12. **Step 5 (conclusion). OK.** The final constant in (1.1) is 1 − e^{−κ/24}.
13. **Remarks 8 and 9. OK.**

### 3.3 The split model (Section 5)

14. **Set-up and flatness. OK.** p_0 and M depend only on the embedded group scheme 𝒢 ⊂ SL_{m,ℤ}, not on subgroups of 𝒢(𝔽_p).
15. **Section 5.2 (homomorphisms from SL_2), formulas (5.1) and (5.2). OK.**
16. **(F1). OK.** Nori's group for Λ_p is 𝒢_p, because its Lie algebra contains all ē_α, f̄_α and h̄_α. Then Nori's Theorem B gives Λ_p = 𝒢(𝔽_p)^+ = H_p.
17. **(F2). OK.**
18. **(F3). OK.** For p ≥ 7 we have p+1 ≤ ((p−1)/2)².
19. **(F4). OK.** The induction on the dimension is complete, also for reducible sets.
20. **(F5). OK.**
21. **(F6): H_p is an almost direct product of at most d quasi-simple groups of Lie type of rank at most d. OK.** I checked each part.
    - The vectors [e_α,f_α] and [X_α,X_{−α}] are the same coroot vector, so e_α = c_αX_α and f_α = c_α^{−1}X_{−α} with c_α ∈ ℚ^*.
    - Steinberg's Corollary 1 (p. 17) gives an invariant lattice in ℚ^m. For all but finitely many p it has the same localization at p as ℤ^m, and all c_α are units at p. So H_p is the group that Steinberg constructs over 𝔽_p.
    - Factors for different components of the root system commute already over ℤ[1/M]. The multiplication map is a surjective homomorphism, and its kernel is central.
    - Each factor is perfect for p ≥ 5, and its quotient by the centre is simple (Steinberg, Theorem 5, p. 47; the exceptions are only for fields with 2 or 3 elements).
    - Definition 5.2 in [BGGT15] (p. 25) covers all central quotients of the universal groups. So the hypotheses of [BGGT15, Theorem 8.1] hold. The number of the factors and their ranks are at most dim 𝔱 ≤ d.
22. **Lemma 11 (an equation of bounded degree for every subgroup that does not contain H_p). OK.** The three cases are exhaustive, and W = 0 is included in Case 3. In Case 3 Nori's Theorem C applies to Ad_{i_0}(H), which has no non-trivial unipotent elements; so it has a commutative normal subgroup whose index divides q_0 = J!. The choice of g at the end is right in both cases. δ_0 = mq_0 does not depend on p or H.

### 3.4 Reduction to a uniform gap (Section 6)

23. **Formula (6.1) (Noether normalization). OK.** The t_i can be taken in A_0 after multiplication by integers. Finitely many generators satisfy finitely many monic equations over ℚ[t_1,…,t_r], so one integer M clears all denominators. Then A = A_0[1/M] is generated as a ring over R by finitely many integral elements, so it is a finite R-module. The paper does not claim that A is free over R, and it does not need this. M is enlarged for the last time here, before any prime or any φ is chosen, so the argument is not circular. The case r = 0 is included.
24. **Formula (6.2) (two reductions with the same kernel on Γ_0). OK.** The coefficients of ψ and ψ^{−1} are in A. This is the reason why N_j is normal in the whole group Γ.
25. **The subgroup Γ_1. OK.** It is characteristic in Γ_0 and maps into H_p for *every* φ, because [𝒢(𝔽_p):H_p] ≤ 2^{m−1}.
26. **Lemma 12 (full image). OK.**
27. **Proposition 13. OK.** The enumeration runs through all of Γ∖{1}, not only through Γ_1. Lemma 4 is used with B = 2d.

### 3.5 Most specializations have a uniform gap (Section 7)

28. **Proposition 15 (criterion for the spectral gap). OK for every symmetric probability measure on H_p**, not only for uniform measures on sets.
    - (7.3) follows from (7.2) by symmetry.
    - The normalization in [BGGT15, Proposition A.1] is translated correctly: |X| ≪ K^{O(1)}‖ν_0‖_2^{−2}.
    - *Case 1* (large approximate group) contradicts the assumption ‖μ_0^{*l}‖_2² > p^{1/4}/|H_p|. *Case 2*: X is contained in q ≤ Θ_1^{C_4+2} cosets of a proper subgroup, and one coset has mass at least Θ_1^{−(C_4+3)} > p^{−ε_0}. This contradicts (7.3).
    - After j_0 ≥ d/ε_1 steps (7.6) holds. The trace argument with even powers bounds both ends of the spectrum.
    - κ depends only on 𝒢 ⊂ SL_m, ε_0 and C_0.
29. **Comparison with the three hypotheses of Breuillard [Br15, Proposition 3.1]. OK.** (i) follows from (F3). (ii) is verified in [Br15, Section 4.15] for almost direct products. (iii) follows from (7.2) with β = ε_0/d, because a proper subgroup of a quotient Q has a proper preimage. The paper does not rely on this comparison: it gives a complete proof of the criterion.
30. **Claim 1 (Δ_σ is Zariski dense in 𝒢_K). OK.**
31. **Claim 2 (uniform gap over a number field). OK, if [SGV12, Proposition 7] is given for prime moduli and semisimple groups.** See Section 4.2 for this proposition.
    - *D⁰ is semisimple.* Over ℂ the group D projects onto 𝒢_ℂ in each of the n_0 blocks. The image of the radical of D⁰ is connected, solvable and normal in 𝒢_ℂ, so it is trivial in each block.
    - *From p to 𝔭.* If ι(x) ≡ ι(x') modulo p, then all entries of x − x' are in p𝒪_K[1/M']. So β_𝔭 is well defined.
    - *π_𝔭(Δ') = H_p for large p*, because by (7.8) a proper subgroup of H_p has index at least (p+1)/2, while the index of π_𝔭(Δ') is bounded.
    - *Uniformity.* σ is chosen once. So there is one group D⁰ and one finite set S', and the constants of [SGV12] do not depend on 𝔭.
    - The change from S' to S_1 costs the factor 1/(kL'²). The lower end of the spectrum is controlled by 1 ∈ S_1.
32. **Step 2 (exponentially small mass on hypersurfaces). OK.** The vector 𝐳 is never reduced modulo 𝔭; only the vanishing of determinants is used. So the bound is uniform in 𝐳 ∈ ℂ^D, also for transcendental coefficients. With P = exp(κ_0l/d) and p ∈ (P/2,P] both terms are at most a constant times 1/P.
33. **Step 3 (good specializations; Proposition 14). OK.**
    - (7.10): a is a zero of the characteristic polynomial of Ω_a, and A is a domain. So the last non-zero coefficient χ_i is in aA.
    - (7.11): at most deg(q_a)p^{r−1} points by Schwartz–Zippel, and at most w homomorphisms over each point.
    - (7.12): degree and height of q_a grow at most linearly and exponentially in l. I redid the count of the monomials.
    - (7.13): 𝒟_{l_p} has at most p^{1/8} elements. So at most p^{1/8}·O(log p)·p^{r−1} ≤ p^{r−1/2} homomorphisms are not good. The condition |q_a| ≤ p^{1/2} makes sure that q_a does not vanish modulo p.
34. **There are many φ (last statement of Proposition 14). OK.** The two results of EGA IV_3, (9.5.6) and (9.7.7), are quoted word for word (pp. 69 and 79), and their hypotheses hold: Spec 𝒪_{K_0} is Noetherian and irreducible, A' is a domain, and the morphism is dominant and of finite type. The generic fibre is geometrically irreducible because K_0 is algebraically closed in F. A constructible set that contains the generic point contains a non-empty open set, so only finitely many 𝔭 are lost. The degree of the fibres is at most δ_1, independent of 𝔭, so the Lang–Weil bound of Cafure and Matera is uniform. The case r = 0 is right.
35. **Step 4 (transfer to 𝒢(𝔽_p)), (G1) and (G2). OK.** If φ is good, a vanishing determinant modulo p vanishes already in A. This is the only place where "good" is used.
36. **Step 5. OK.** l_0 = l_p/2 is an integer with 1 ≤ l_0 ≤ log p, and ε_0 = min(1, c_1c_2/4).
37. **Order of the constants. OK.** Each constant depends only on earlier ones. None of them depends on p or φ.

### 3.6 Proof of Theorem 2 and the remarks (Section 8)

38. **Proof of Theorem 2. OK.** For large p ∈ 𝒫 we have ½p^r > p^{r−1/2} + C_bp^{r−1}, so a suitable φ exists. Finite groups Γ are treated separately, with c = 1/|Γ|.
39. **Remark 16 (Becker–Breuillard). OK.** The statement of [BB26, Theorem 3.1] is reported correctly, and the conclusion follows. **Remark 17 (covering group). OK.** **Remark 18 (arbitrary linear groups). OK.** **Remark 19 (many algebraic elements). OK.** For large p_j the map A → 𝔽_{p_j}, restricted to the ring of entries of Δ, is a reduction modulo a prime ideal of degree one, so [SGV12, Corollary 6] applies.
40. **Remark 20 (example). The three facts (1), (2), (3) are OK. The sentence before them is NOT PROVED for the abstract group.**
    - Facts (1) and (3) concern the abstract group. Fact (2) says that no Zariski dense subgroup has algebraic entries. It is proved for the given matrices and their conjugates.
    - But Γ could be isomorphic to another linear group that does contain such a subgroup. Example: the substitution b ↦ 4 maps Γ onto the group generated by u(1), v(4) and diag(a,a^{−1}). This group contains ⟨u(1), v(4)⟩, a subgroup of SL(2,ℤ) that is Zariski dense in SL(2,ℂ). If the substitution is injective on Γ, then the conjecture for Γ follows from known results, by Remark 19.
    - I do not know whether some substitution of this kind is injective. This is a gap in a remark. No theorem depends on it.
41. **Remark 21 (the older, shorter route). OK.** The statements about [SGV12], [Va12] and [LSG22] are right. The last paragraph says that Proposition 7 "is proved in [SGV12, Section 3] without the product theorem". This is true, but it needs the note of Section 4.2.

## 4. The quoted theorems at their sources

| Result | Where used | Statement compared | Constants | Refereed | Acknowledged error |
|---|---|---|---|---|---|
| Breuillard–Gamburd, *Strong uniform expansion in SL(2,p)*, Corollary 1.1 | Theorem 1 | word for word, p. 2; the authors' final version has the same text; I also read the proof (4.4) | independent of p, of the generating set and of its size | yes, GAFA 20 (2010) | none found |
| Salehi Golsefidy–Varjú, *Expansion in perfect groups*, Proposition 7 | Claim 2 | word for word, p. 4; I also read the proof (4.2) | depend on one fixed group and one fixed set S; uniform in q, H and l | yes, GAFA 22 (2012) | none acknowledged; **I found a gap in the proof, see 4.2** |
| Breuillard–Green–Guralnick–Tao, Theorem 8.1 | Proposition 15 | word for word, p. 49; I also read the proof (4.4) | depends only on the rank, which is bounded by (F6) | yes, JEMS 17 (2015) | none found |
| the same paper, Proposition A.1 | Proposition 15 | word for word, p. 57; I also read the proof (4.4) | absolute | yes | none found |
| Nori, Theorems B and C, Lemma 3.5, 3.6(v) | Section 5 | word for word, pp. 266–270 | depend only on n | yes, Invent. Math. 88 (1987) | none found |
| Conrad, *Reductive group schemes*, 6.1.16(2), 6.1.17, p. 166 | Section 5.1 | word for word | – | published, SMF (2014) | none found |
| Steinberg, *Lectures on Chevalley groups* | (F6) | read, pp. 17, 21, 44–47 | – | standard lecture notes; AMS reprint 2016 | none found |
| EGA IV_3, (9.5.6), (9.7.7) | many φ | word for word, pp. 69, 79 | – | standard | none |
| Cafure–Matera, Theorem 7.1 and the Bezout inequality | (F4), many φ | word for word | explicit in degree and dimension | yes, FFA 12 (2006) | none found |

The rest is standard: Chebotarev, Noether normalization, Goursat, Burnside, Schwartz–Zippel, and Frobenius' bound, which is proved in the paper.

**All inputs of the proofs are published.** No proof uses Varjú's product theorem, [SGV12, Corollary 6 or Proposition 8], Longo–Salehi Golsefidy, Avni–Gelander, Becker–Breuillard, or Breuillard's survey.

### 4.1 Uniformity in p and in the specialization

- *Theorem 1.* The only deep constant is c from Breuillard–Gamburd. The set S_1 always has the same number k of elements (with multiplicity).
- *Section 5.* p_0, M, δ_0 and C_δ depend only on 𝒢 ⊂ SL_m.
- *Claim 2.* One specialization σ is fixed, so the constants of [SGV12] are used for one group only.
- *Step 2.* C_1 and c_1 do not depend on the hypersurface.
- *Step 3.* C_2 holds for all l and all a ∈ 𝒟_l at the same time.
- *Step 5.* κ comes from c_1c_2 and is the same for all good φ.

### 4.2 The gap in the proof of [SGV12, Proposition 17], and how to close it

Page numbers refer to arXiv:1108.4900v3. I have not seen the printed version. The version on the first author's web page (August 2011) has the same sentence.

**Where it is.** Proposition 17 (p. 18) says that there is a finite list of representations such that every proper subgroup ℍ of the group 𝕃 fixes a line in one of them. For semisimple 𝕃 the proof says (p. 19):

> If ℍ is not a normal subgroup, then, in the representation ∧^{dim 𝔥}Ad, [w] = ∧^{dim 𝔥}𝔥 ∈ W is ℍ-invariant, but it is not 𝕃-invariant.

**Why it is false.** The line ∧^{dim 𝔥}𝔥 depends only on the identity component ℍ⁰. If ℍ is not normal but ℍ⁰ is normal, the line is 𝕃-invariant. This happens if ℍ is finite and not central, or if ℍ = 𝕃_1 × F with a finite group F that is not central in the other factors. For 𝕃 = SL_2 the list constructed in the proof contains only the adjoint representation, and the binary tetrahedral, octahedral and icosahedral groups act irreducibly on it. So they fix no line. I do not say that Proposition 17 is false: a longer list may have the property. But the proof does not give it. The paper needs exactly the semisimple case.

**Repair.** Let ℍ be a proper algebraic subgroup of the semisimple group 𝕃 such that ℍ⁰ is normal.

1. Some simple factor 𝕃_i of 𝕃 is not contained in ℍ. The connected normal subgroup ℍ⁰ is the product of the simple factors that it contains. So ℍ⁰ commutes with 𝕃_i and acts trivially on Lie 𝕃_i. Hence the image of ℍ under the adjoint representation Ad_i on Lie 𝕃_i is finite.
2. Ad_i is in the list of Proposition 17: it is added in the second half of the same case (p. 19, proper normal subgroups).
3. Every representation ρ of the list is injective on the free group Γ' of Proposition 20 (p. 22). This follows from properties 1–4 in Proposition 21 (pp. 22–23). All sets K_g are non-empty. Let g_l⋯g_1 be a reduced word with l ≥ 1. Choose h ∈ S' with h ≠ g_1^{−1} and h ≠ g_l (S' has at least four elements), and x ∈ K_h. Then x ∈ U_{g_1}, and step by step ρ(g_l⋯g_1)x ∈ K_{g_l}. This set is disjoint from K_h, so ρ(g_l⋯g_1) ≠ 1. Salehi Golsefidy states the same fact in arXiv:1602.00403, p. 12.
4. So Γ' ∩ ℍ is isomorphic to a finite subgroup of a free group, and it is trivial.
5. By Proposition 16 (p. 15) the set 𝓛_δ(H^♯) is contained in ℍ. So it contains no reduced word of length l ≥ 1. This is better than the estimate |B_l ∩ 𝓛_δ(H^♯)| < |B_l|^{1−c_2} that is needed in Section 3.3 (p. 30). The rest of the proof does not change.

If ℍ⁰ is not normal, the printed argument is right.

**Later papers.** "Super-approximation, I" (arXiv:1602.00403v2, p. 12) quotes Proposition 17 for *infinite* proper subgroups only. This excludes finite ℍ, but not ℍ = 𝕃_1 × F. "Super-approximation, II" (arXiv:1602.00409, Proposition 14) quotes it again for all proper subgroups. I found no erratum.

**A second way.** Becker and Breuillard, arXiv:2512.15364v1, Theorem 1.3 (p. 3), prove that a random walk with Zariski dense support in a connected semisimple group over a local field has exponentially small mass on every proper subvariety. The rate depends only on the size of the matrices and on the law of one step, and the factor in front depends only on the dimension and the degree of the subvariety. For ψ(Γ_1) ⊂ 𝒢(ℂ) this gives formula (7.9) directly. It would replace Claims 1 and 2 and Step 2. It is a preprint (17 December 2025, version 1). So Theorem 2 does not stand or fall with [SGV12].

### 4.3 Results with an acknowledged error

- *Varjú's product theorem* ([Va12, Proposition 14]). Longo and Salehi Golsefidy write (arXiv:1908.07014v2, p. 32): "It should be pointed out that there is an error in the proof of [Var12, Corollary 14]. … Varjú has also communicated to us a way to correct the proof without changing the original assumptions." The paper quotes this correctly.
- [SGV12, Proposition 8 and Corollary 6] use that theorem. The paper mentions them only as known results.
- [SGV12, Proposition 7] does not use it. I read Section 3 of [SGV12] for this purpose. Its inputs are Nori's theorems, Eskin–Mozes–Oh (Proposition 3.2), Kesten's theorem and a ping-pong argument.
- *Avni–Gelander.* arXiv:2510.03492, version 2 of 18 September 2026. I found no journal version. The acknowledgements speak of "the referees corrections and advices". It is used for comparison only.

### 4.4 One level deeper: the other quoted theorems on expansion

Besides [SGV12, Proposition 7] the paper quotes three statements on expansion and approximate groups. I read their proofs too.

- *Breuillard–Gamburd, Corollary 1.1* (arXiv:0911.3022v1, pp. 3–6; the final version on the first author's web page is the same in these places). The proof is right if its inputs are right. The inputs are the strong Tits alternative for GL(2) (Breuillard, *Heights on SL₂ and free subgroups*, Chicago Lectures in Math., 2011, pp. 455–493), the effective Nullstellensatz of Masser and Wüstholz, and the method of Bourgain and Gamburd (Annals of Math. 167 (2008)), which uses Helfgott's product theorem. All of them are published. I found no erratum.
  - *One number is wrong, but this does no harm.* The authors write twice that a proper subgroup of SL(2,p) has at most 60 elements or is solvable of class at most 2. The right number is 120: SL(2,11) contains SL(2,5), which has 120 elements and is perfect. In the proof only a constant changes. Lemma 7 of the audited paper has the right number and does not use this sentence.
- *[BGGT15, Theorem 8.1]* (p. 49, half a page). The proof is an induction on the factors with Goursat's lemma. It is right, given the product theorem for one factor with polynomial bounds (Breuillard–Green–Tao, GAFA 21 (2011), and independently Pyber–Szabó, JAMS 29 (2016)). Two small steps are left to the reader: the passage from quasi-simple to simple factors, and the lifting of a large coset from a projection to the product. Both are easy. For subgroups of GL_m with fixed m, so for H_p, Remark 8.2 in [BGGT15] gives a second proof, from another theorem of Pyber and Szabó.
  - One automatic summary of a search engine says that Theorem 8.1 has "a known error". It gives no source, and I found none. The proof shows no error: it gives a slightly stronger statement, which implies the theorem.
- *[BGGT15, Proposition A.1]* (pp. 57–58). The proof is right, given the Balog–Szemerédi–Gowers theorem for non-commutative groups (Tao, Combinatorica 28 (2008)).

## 5. Attempts to break the theorems

None of them succeeded.

1. *Groups with infinite abelianization, for example free groups.* A free group does not have τ for all subgroups of finite index. But here the family is chosen, and the quotients Γ_1/(Γ_1 ∩ N_j) are products of perfect groups H_p.
2. *Γ = ℤ, or groups with an infinite normal abelian subgroup.* Their Zariski closure has a connected solvable normal subgroup, so it is not semisimple. The hypothesis excludes them.
3. *Closures that are not connected.* N_j is the kernel of a reduction of the whole group Γ, so it is normal in Γ. The gap passes from Γ_1 to Γ by Lemma 5, with a loss that depends only on the fixed index [Γ:Γ_1].
4. *Several simple factors, where two specializations coincide.* Example: Γ is generated by block matrices diag(g(t), g(t')) with independent parameters t and t'. If φ(t) = φ(t'), then both blocks have the same image, and the image of Γ is too small. Then φ(a_1) = 0, and such φ are excluded.
5. *Small primes.* All statements are for p > p_0, and p_0 does not depend on φ. Only infinitely many primes are needed.
6. *Subgroups over proper subfields.* Only prime fields 𝔽_p occur, because all homomorphisms go to 𝔽_p and only prime ideals of degree one are used.
7. *Products of many primes.* The theorem needs products of arbitrarily many primes. But the deep theorems are used only for one prime at a time. The products are handled by Lemma 4, which is elementary, because the primes are extremely sparse. This is the reason why the paper does not need the results for general square-free moduli.
8. *A false general principle.* "τ for the factors implies τ for the intersections" is false: Abért and Elek (Corollary 9) for subgroups that are not normal, and a recent note of Ferudun for normal subgroups. In these examples condition (iii) of Lemma 4, d_j ≥ 4Π_j², fails. So there is no contradiction.
9. *Transcendental entries.* For the group of Remark 20 I computed the gap for all or many specializations at small primes (Section 6).
10. *The example of Remark 19*, ⟨SL(2,ℤ), diag(t,t^{−1})⟩. The argument is right. Here even Selberg's theorem is enough.
11. *Amenability.* An infinite amenable group has no nested co-final family with property τ. This agrees with the theorem: an infinite group with semisimple closure is not virtually solvable, so it contains a free group and is not amenable.
12. *Elements outside Γ_1.* They are not lost, because the enumeration in Proposition 13 runs through all of Γ∖{1}.

## 6. Computations

The paper contains no computation that a proof depends on. I wrote two programs (one core each, a few minutes).

- `audit-paper/check_lemma7.cpp`, output `check_lemma7-output.txt`. For p = 2, 3, 5, 7, 11, 13 it lists proper subgroups of SL(2,𝔽_p) such that every proper non-trivial subgroup is conjugate to one in the list, and it tests Lemma 7. **No counterexample.** Orders with H'' ≠ {1}: 24 (p = 5); 24 and 48 (p = 7); 24 and 120 (p = 11); 24 (p = 13). This agrees with Dickson's list.
- `audit-paper/gap_specializations.cpp`, output `gap_specializations-output.txt`. For the group of Remark 20 with S_1 = {1, u(±1), v(±b), g^{±1}} it computes the norm of the averaging operator on ℓ²_0(SL(2,𝔽_p)). It uses all (a,b) for p = 7, 11, 13, 17 and random samples for p = 23, 31, 41. The image is always the full group. The medians of the norms are between 0.80 and 0.86, and the largest value is 0.971. This is in agreement with Proposition 14, but the primes are far too small for a real test.

## 7. Literature check

**Is the conjecture proved elsewhere? I found no such proof** (until 22 December 2026). I made about 20 web searches, went through the papers that cite [LLR08], and looked at the closest recent papers. The nearest results are these.

- Number fields: Bourgain–Gamburd 2008/2009, Salehi Golsefidy–Varjú 2012, Salehi Golsefidy 2017.
- Transcendental entries, but not co-final: [LLR08, Theorem 4.2], Breuillard [Br15, Theorem 1.4], Conder–Lubotzky–Schillewaert–Thilmany 2022.
- The main step for connected and simply connected closures: Avni–Gelander 2025/2026, Theorem 1.5(3). Property τ, co-final families and [LLR08] do not occur there.
- Uniform expansion for all generating sets: Becker–Breuillard, arXiv:2608.00755.

Automatic summaries of search engines are wrong at this point. One says that Lubotzky–Meiri, Proposition 3.7, settles the conjecture; that proposition is about subgroups of GL_n(ℚ), and its family {N_p ∩ N_q} is not nested. Another says that Salehi Golsefidy and Varjú settled it; their theorem is about number fields.

**Is the credit in the introduction right and complete?** What is written is right. In particular, the paper says clearly that the main step for general n is due to Avni and Gelander in the simply connected case, and I compared the quotation with the source. The following is missing.

1. Long, Lubotzky and Reid themselves use products of different primes to get nested families (proof of Proposition 4.1, p. 156), and they mention this way on pp. 155–156.
2. Breuillard's "Lubotzky super-alternative" [Br15, Theorem 1.4]: an infinite expanding family for every finitely generated linear group that is not virtually solvable. The other readers do not mention it, and it is also missing in `next/`.
3. For two factors, the argument of Lemma 4 is the first case in the proof of [BGGT15, Proposition 8.4] (p. 51). For factors of comparable size see Salehi Golsefidy and Srinivas (Trans. AMS 378 (2025); JEMS 28 (2026)).
4. The induction with "old" and "new" representations is in Bourgain–Gamburd–Sarnak, Invent. Math. 179 (2010), pp. 587–589. The constructor found this one, and it is in `next/`. I checked it.
5. The question whether τ passes to intersections is due to Lubotzky and Żuk (Question 1.14). See item 8 in Section 5.
6. Conjecture 2.25 in [Lu12] is false as stated: [SGV12, Example 5]; Longo and Salehi Golsefidy say so on p. 4 of [LSG22].
7. The question about the p-adic gap in Section 1.5 is open only in general. For groups with property (T), and for the example of Remark 19, the answer is known.
8. The product theorem for one factor, on which [BGGT15, Theorem 8.1] rests, is due to Breuillard–Green–Tao and Pyber–Szabó. The paper names only Pyber and Szabó, and only in a side remark in Section 2.3.

## 8. Comparison with the other readers

I read these files only after my own verdict.

- **AUDIT-C.md** (Theorem C in an older version of CONSTRUCTOR.md; valid with minor fixes). Its four issues are resolved in the paper. It asked for a check of the new parts by someone else. I did this: Proposition 15, (F6) and Claim 2 are OK. *Where I differ:* about [SGV12, Proposition 7] it says "Read, but not verified in detail". I read the proof and found the gap of Section 4.2, and a repair.
- **AUDIT-AB.md** (Theorems A and B in CONSTRUCTOR.md; introduction, remarks and references of the paper). It found the problem with Remark 20 independently of me. I agree with all its points that I compared. *Where I differ:* it did not examine Section 3 of [SGV12], and it does not mention [Br15, Theorem 1.4].
- **BLIND.md.** This worker knew only the statement, [BrG10, Corollary 1.1] and [BB26, Theorem 3.1]. It found Theorem 1 with the same idea, and Theorem 2 under the assumption of [BB26]. There is no conflict. It does not confirm Section 7 of the paper.
- **CONSTRUCTOR.md, LOG.md.** No conflict.

## 9. Required and optional fixes

Each fix has an old text, which occurs exactly once in the audited file, and a new text. `audit-paper/fixes.py` contains the same texts. `python3 fixes.py PAPER.tex OUT.tex` makes all replacements. I compiled the result: 27 pages, no warnings, no undefined references.

**What is already in `next/`** (version of 11:40 UTC, 27 pages; sha256 of the tex `05bc88efdc5248806a1017ec61350e36d5fabc2cb44560d050468fea7e12bd06`). I read its list of changes completely and compared the new statements with the sources. It contains R3, R4a, R4c, R4d, R5, R6, O3 and O6 in its own words, and I accept these words. **Still missing there: R1, R2, R4b, and the optional O1, O2, O4, O5 and O7.** `python3 fixes.py --missing NEXT.tex OUT.tex` adds exactly these to that version. I compiled this result too: 28 pages, no warnings.

The sheet also needs the correction described at the end of Section 2.

### 9.1 Required

**R1a** (abstract, last two sentences). Old text:

```latex
\gate{GATE: result of the audits and of the blind reconstruction} It is unrefereed and has not been checked by a human.
```

New text:

```latex
AI workers who had no part in finding the proof audited it. Another AI worker, who knew only the statement and two theorems on uniform expansion, found the proof for subgroups of $\SL(2,\C)$ independently. The proof is unrefereed and has not been checked by a human.
```

**R1b** (Provenance). Old text:

```latex
\gate{GATE: results of the two hostile audits and of the blind reconstruction (December 2026), and what they changed, to be inserted here} The paper is unrefereed, and no human has checked the proof.
```

New text:

```latex
Four AI workers who had no part in finding the proof examined it in December 2026. The first one audited an earlier version of the proof of Theorem~\ref{thm:main}. This audit led to Proposition~\ref{prop:criterion}, to item (F6) of Lemma~\ref{lem:facts} and to the present proof of Claim~2 in Section~\ref{subsec:step1}; the earlier version used \cite[Corollary~6 and Proposition~8]{SGV12} instead (see Remark~\ref{rem:oldroute}). The second one audited the proof of Theorem~\ref{thm:sl2}, the introduction and the literature, and found no error in the proof. The third one knew only the statement and two theorems on uniform expansion, \cite[Corollary~1.1]{BrG10} and \cite[Theorem~3.1]{BB26}. It found a proof of Theorem~\ref{thm:sl2} with the same idea, and a proof of Theorem~\ref{thm:main} that is conditional on the second of these theorems. The fourth one read the whole paper and found no error in the proofs. The note on the proof of \cite[Proposition~17]{SGV12} in Section~\ref{subsec:sgv}, the restriction in Remark~\ref{rem:example} and several credits are due to these audits. The paper is unrefereed, and no human has checked the proof.
```

**R2a** (Section 2.2, last sentence). Old text:

```latex
We use this result in Section~\ref{subsec:step1}, and only for primes $q$.
```

New text:

```latex
We use this result in Section~\ref{subsec:step1}, and only for primes $q$ and semisimple groups $\mathbb G$.

\emph{A note on the proof.} One step of the proof in \cite{SGV12} needs a small addition. Let $\mathbb G$ be semisimple. In the first case of the proof of \cite[Proposition~17]{SGV12} (p.~19) it is said that the line $\wedge^{\dim\mathfrak h}\mathfrak h$ is not invariant under $\mathbb G$ if the proper subgroup $\mathbb H$ with the Lie algebra $\mathfrak h$ is not normal. This is correct if the identity component $\mathbb H^0$ is not normal, but not in general, for example not if $\mathbb H$ is finite and not central. Suppose that $\mathbb H^0$ is normal. Then some simple factor $\mathbb L_i$ of $\mathbb G$ is not contained in $\mathbb H$. It commutes with $\mathbb H^0$, so the image of $\mathbb H$ under the adjoint representation of $\mathbb L_i$ is finite. This representation is in the list $\rho_1,\rho_2,\dots$ that is constructed in the same proof. All $\rho_i$ are injective on the free group $\Gamma'$ of \cite[Proposition~20]{SGV12}; this follows from the properties 1--4 in \cite[Proposition~21]{SGV12} by the usual ping-pong argument, and it is stated in \cite[p.~12]{SG17}. So $\Gamma'\cap\mathbb H$ is a finite subgroup of a free group, and hence trivial. Since the set $\mathcal L_\delta(H^\sharp)$ in \cite[Section~3.3]{SGV12} is contained in $\mathbb H$, it contains no element of $\Gamma'$ except possibly $1$, and the rest of the proof does not change. (In \cite[p.~12]{SG17} the statement of \cite[Proposition~17]{SGV12} is quoted for infinite subgroups $\mathbb H$ only.)
```

**R2b** (Remark 21, last paragraph). Old text:

```latex
is proved in \cite[Section~3]{SGV12} without the product theorem.
```

New text:

```latex
is proved in \cite[Section~3]{SGV12} without the product theorem; see also the note in Section~\ref{subsec:sgv}.
```

**R3a** (Section 1.3, "The remaining groups"). Old text:

```latex
There are groups that belong to none of these classes.
```

New text:

```latex
There are groups that belong to none of these classes, if the last class is understood for the given matrices.
```

**R3b** (Remark 20, first paragraph). Old text:

```latex
This group is Zariski dense in $\SL(2,\C)$. It belongs to none of the classes in Section~\ref{subsec:known} for which nested and co-final families were known.
```

New text:

```latex
This group is Zariski dense in $\SL(2,\C)$. As a subgroup of $\SL(2,\C)$ it belongs to none of the classes in Section~\ref{subsec:known} for which nested and co-final families were known. Parts (1) and (3) below concern the abstract group $\Gamma$; part (2) concerns the given matrices and their conjugates. We do not know whether $\Gamma$ is isomorphic to another linear group that contains a finitely generated subgroup with algebraic entries as in Remark~\ref{rem:algebraic}. This would follow, for example, if the specialization $b\mapsto4$ were injective on $\Gamma$, because $u(1)$ and $v(4)$ generate a Zariski dense subgroup of $\SL(2,\C)$ with integral entries.
```

**R4a** (Section 1.3, "What is new", end of item (1)). Old text:

```latex
also when no single specialization to a number field is faithful. (2)
```

New text:

```latex
also when no single specialization to a number field is faithful. The idea to obtain nested families from products of different primes is older. Long, Lubotzky and Reid use it in the proof of \cite[Proposition~4.1]{LLR08} and mention it as a way to nested families in \cite[pp.~155--156]{LLR08}; over number fields it is carried out in \cite[Corollary~6]{SGV12}. (2)
```

**R4b** (Section 1.3, "Transcendental entries, weaker conclusions"). Old text:

```latex
The elements in the kernel of this specialization lie in all the $N_j$.
```

New text:

```latex
The elements in the kernel of this specialization lie in all the $N_j$. The same holds for an earlier result of Breuillard, the ``Lubotzky super-alternative'' \cite[pp.~3--4 and Theorem~1.4]{Br15}: if a finitely generated subgroup of $\GL(n,\C)$ is not virtually solvable, then a subgroup of finite index has a homomorphism to the rational points of a connected, simply connected, semisimple group over $\Q$ whose reductions modulo $p$ are onto and give expanders, uniformly in $p$, for all large primes $p$. By \cite{SGV12} one can also combine several primes, with a constant that does not depend on their number \cite[p.~4]{Br15}.
```

**R4c** (Section 9, "The method"). Old text:

```latex
Lemma~\ref{lem:sparse} and Proposition~\ref{prop:criterion} are applications of this method.
```

New text:

```latex
Lemma~\ref{lem:sparse} and Proposition~\ref{prop:criterion} are applications of this method. For two factors, the argument of Lemma~\ref{lem:sparse} is the first case in the proof of \cite[Proposition~8.4]{BGGT15} (p.~51 there). For two quasi-random factors of comparable size the passage from the factors to the product is much harder; see Salehi Golsefidy and Srinivas \cite{SGS25}.
```

**R4d** (Section 1.4, "Products", first sentence). Old text:

```latex
where $H_i$ is the image under $\vphi_i$. We choose the primes
```

New text:

```latex
where $H_i$ is the image under $\vphi_i$. Property~$\tau$ for a family of subgroups need not pass to the intersections of its members. Lubotzky and \.Zuk asked whether it does \cite[Question~1.14]{LZ03}. Ab\'ert and Elek gave a counterexample with subgroups that are not normal \cite[Corollary~9]{AE12}, and a recent note of Ferudun, which is not refereed, gives one with normal subgroups \cite{Fe26}. We choose the primes
```

**R5** (Section 1.5, second sentence). Old text:

```latex
Question~4 in \cite{SGV12}, which is attributed to Lubotzky, and Conjecture~2.25 in \cite{Lu12} ask for property~$\tau$ with respect to all congruence subgroups of $\Gamma\subset\GL(n,A)$.
```

New text:

```latex
Question~4 in \cite{SGV12}, which is attributed to Lubotzky, asks for property~$\tau$ with respect to all congruence subgroups of a finitely generated group $\Gamma\subset\GL(n,A)$ with semisimple Zariski closure, where $A$ is an integral domain that is generated by the traces of the elements of $\Gamma$. (Conjecture~2.25 in \cite{Lu12} is a similar statement in which the identity component of the closure is only assumed to be perfect. In this generality it is false; see \cite[Example~5]{SGV12} and \cite[p.~4]{LSG22}.)
```

**R6a** (Section 1.2, first paragraph after Theorem 2). Old text:

```latex
that is, a uniform gap modulo all powers of one prime, stays open; see
```

New text:

```latex
that is, a uniform gap modulo all powers of one prime, stays open in general; see
```

**R6b** (Section 1.5, second paragraph, last sentence). Old text:

```latex
As far as we know, this is open.
```

New text:

```latex
As far as we know, this is open in general. For some groups the answer is positive by known results. One example are the groups with property~(T). Another one is the group in the example of Remark~\ref{rem:algebraic}, if $t$ is mapped to a unit of $\Z_p$ that is transcendental over $\Q$: its subgroup $\SL(2,\Z)$ maps onto $\SL(2,\Z/p^j\Z)$ for every $j$, and Selberg's theorem applies.
```

### 9.2 Optional

**O1** (end of Step 2 (Section 7.3)). Old text:

```latex
A general version, from which \eqref{eq:small} could be quoted, is \cite[Theorem~7.2]{Br15}.
```

New text:

```latex
For finitely generated subgroups of $\GL_n(\Q)$ with semisimple Zariski closure and for subvarieties that are defined over $\Q$, the same argument is in \cite[Propositions~2.7 and~5.2]{LM12}, where it is attributed to Bourgain, Gamburd and Sarnak. A general version is \cite[Theorem~7.2]{Br15}. The proof printed there specializes the group to a number field and does not say what becomes of a subvariety with transcendental coefficients; the determinants above settle this point. A stronger version, uniform in the generating set, is \cite[Theorem~1.3]{BB25}, a preprint.
```

**O2** (Section 9, "Mass on subvarieties and subgroups"). Old text:

```latex
A general form of \eqref{eq:small} is \cite[Theorem~7.2]{Br15}.
```

New text:

```latex
A general form of \eqref{eq:small} is \cite[Theorem~7.2]{Br15}; see also \cite[Theorem~1.3]{BB25}.
```

**O3** (Section 6.1, the sentence after the proof of (6.2)). Old text:

```latex
We use $\theta_\vphi$ because its kernel is a normal subgroup of the whole group $\Gamma$, while $\psi$ is defined on $G^0$ only.
```

New text:

```latex
We use $\theta_\vphi$ because its kernel is a normal subgroup of the whole group $\Gamma$, while $\psi$ is defined on $G^0$ only. For subgroups of $\GL_n(\Q)$ a similar device is used in \cite[Proposition~3.7]{LM12}.
```

**O4** (Section 9, "Status of the sources"). Old text:

```latex
According to its acknowledgements, version~2 of \cite{AG25} is a revision, assisted by ChatGPT, ``following the referees corrections and advices''; we do not know of a publication.
```

New text:

```latex
According to its acknowledgements, version~2 of \cite{AG25} is a revision ``following the referees corrections and advices''; we do not know of a publication.
```

**O5** (abstract). Old text:

```latex
The new case is that of groups with transcendental matrix entries.
```

New text:

```latex
The new case is that of groups with transcendental matrix entries, apart from some classes for which the conjecture follows from known results.
```

**O6** (Section 1.3, "Two further classes"). Old text:

```latex
by a theorem of Ershov and Jaikin-Zapirain \cite[Theorem~2.6]{Lu12}.
```

New text:

```latex
by a theorem of Ershov and Jaikin-Zapirain \cite[Theorem~2.6]{Lu12} (stated there for free rings; property~(T) passes to quotients).
```

**O7** (Section 9, "The criterion"). Old text:

```latex
with the product theorem \cite[Theorem~8.1]{BGGT15}.
```

New text:

```latex
with the product theorem \cite[Theorem~8.1]{BGGT15}. The product theorem for one factor, on which this theorem rests, is due to Breuillard, Green and Tao \cite{BGT11} and, independently, to Pyber and Szab\'o \cite{PS16}.
```

### 9.3 New entries of the bibliography

```latex
\bibitem[AE12]{AE12} M.~Ab\'ert and G.~Elek, \emph{Dynamical properties of profinite actions}, Ergodic Theory Dynam. Systems \textbf{32} (2012), no.~6, 1805--1835; arXiv:1005.3188.

\bibitem[BB25]{BB25} O.~Becker and E.~Breuillard, \emph{Uniform spectral gaps, non-abelian Littlewood--Offord and anti-concentration for random walks}, arXiv:2512.15364v1, 17 December 2025. Preprint, not refereed.

\bibitem[BGT11]{BGT11} E.~Breuillard, B.~Green and T.~Tao, \emph{Approximate subgroups of linear groups}, Geom. Funct. Anal. \textbf{21} (2011), no.~4, 774--819; arXiv:1005.1881.

\bibitem[Fe26]{Fe26} A.~Ferudun, \emph{Property~$(\tau)$ need not survive intersections of normal subgroups}, Zenodo, \url{https://doi.org/10.5281/zenodo.23137155}, 4 October 2026. Not refereed.

\bibitem[LM12]{LM12} A.~Lubotzky and C.~Meiri, \emph{Sieve methods in group theory I: Powers in linear groups}, J. Amer. Math. Soc. \textbf{25} (2012), no.~4, 1119--1148; arXiv:1107.3666.

\bibitem[LZ03]{LZ03} A.~Lubotzky and A.~\.Zuk, \emph{On property~$(\tau)$}, preliminary version of a book, 5 September 2003.

\bibitem[PS16]{PS16} L.~Pyber and E.~Szab\'o, \emph{Growth in finite simple groups of Lie type}, J. Amer. Math. Soc. \textbf{29} (2016), no.~1, 95--146.

\bibitem[SGS25]{SGS25} A.~Salehi Golsefidy and S.~Srinivas, \emph{Random walk on group extensions}, Trans. Amer. Math. Soc. \textbf{378} (2025), no.~4, 2363--2428.
```

## 10. What I did not check

- The proofs inside Nori, Cafure–Matera, EGA, Steinberg and Eskin–Mozes–Oh, and the proofs of the inputs that are named in Section 4.4 (strong Tits alternative, effective Nullstellensatz, product theorems, Balog–Szemerédi–Gowers). I compared only the statements and the hypotheses that are used.
- For [SGV12] I read the proof of Proposition 7 (Section 3) and nothing beyond it.
- The printed version of [SGV12] in GAFA. I used arXiv version 3. Its comment on arXiv says that results and proofs are unchanged after the referee's report.
- Varjú's own correction of his product theorem, which is not published as far as I know.
- Whether the group of Remark 20 has another faithful representation with many algebraic elements.

## 11. The public sentence that I accept

> Every finitely generated subgroup Γ of GL(n,ℂ) with semisimple Zariski closure (connected or not) has normal subgroups N_1 ⊃ N_2 ⊃ … of finite index with trivial intersection with respect to which Γ has property τ; this is the conjecture of Long, Lubotzky and Reid (J. Topology 1 (2008), p. 157). The proof is AI-generated, unrefereed and not checked by a human; it uses products over a very sparse sequence of different primes with different specializations, not the moduli p^n suggested by Bourgain and Gamburd, and property τ for all congruence subgroups stays open. For connected, simply connected closures the key step is due to Avni and Gelander (arXiv:2510.03492).

I do not accept "belongs to none of the known classes" for the group of Remark 20 without the restriction in fix R3, and I do not accept any sentence that says that the approach through the moduli p^n works.

## 12. Verdict

- **Theorem 1: VALID.** It rests on one deep theorem, which is published and refereed, and on standard facts.
- **Theorem 2: VALID WITH MINOR FIXES.** The fixes are R1–R6 in Section 9. Only R2 concerns the mathematics: it adds a short argument that is missing in the published proof of a quoted theorem. No statement and no proof in the paper has to change.

## 13. Final version

Checked on 22 December 2026, 12:41–12:56 UTC, by the same referee. The paper and the sheet texts were still the same when I finished.

**Object.** `papers/p217-long-lubotzky-reid-property-tau.tex` and `.pdf`, version of 12:36 UTC, 28 pages.

- sha256 of the tex: `d6baa9adf28ba45d4a53a4bbb0a0d24cf3098f9affe52e0b05d6d85fc71b1323`
- sha256 of the pdf: `ab4a9ae2864c070ec91f2c298f67bccfac470d08984c495c31f3d7495040167f`

**Result.** All required fixes are made, and I found nothing new that is wrong. No required correction remains.

| Statement | Verdict for the final version |
|---|---|
| Theorem 1 | **VALID** |
| Theorem 2 | **VALID** (the fixes R1–R6 are in the paper) |

The public sentence in Section 11 does not change.

### 13.1 What changed since the refereed version

I compared the two tex files word by word, and also by a program (`audit-paper/compare_versions.py`, output in `audit-paper/compare_versions-output.txt`).

- **No statement and no proof has changed.** The 2 theorems, 3 propositions, 8 lemmas, 16 proofs, 22 numbered formulas, 9 long quotations, the table and all 79 labels are the same, character by character. Sections 4, 5, 6.2, 7.1, 7.2 and 7.4–7.6 are not changed at all.
- Changed are the abstract, Sections 1.2–1.5, the note in Section 2.2, the remarks after Lemma 4, one sentence on earlier work in Section 6.1, the paragraph on earlier work at the end of Section 7.3, Remarks 20 and 21, Section 9, Provenance and the bibliography (13 new entries).
- The tex file compiles without warnings and gives the text of the pdf. There is no placeholder and no missing reference. Every entry of the bibliography is cited.

| Fix (Section 9) | Place in the final version | Done correctly |
|---|---|---|
| R1 (audits, blind reconstruction) | abstract, Provenance | yes |
| R2 (gap in the proof of [SGV12, Proposition 17]) | note in Section 2.2, Remark 21 | yes; I compared the note once more with [SGV12, Sections 3.1–3.3] |
| R3 (example) | Section 1.3, Remark 20 | yes |
| R4 (credit) | Sections 1.3, 1.4, 3.2, 9 | yes |
| R5 ([Lu12, Conjecture 2.25] is false as stated) | Section 1.5 | yes |
| R6 (moduli p^n: "open in general") | Sections 1.2, 1.5 | yes |
| O1–O7 (optional) | abstract, Sections 1.3, 6.1, 7.3, 9 | yes |

The writer mostly used own words and added some sources. I compared the new sentences with the sources: [LLR08, p. 156], [BGS10], [Va12, Theorem 1], [EJZ10], [KN06], [Br15, pp. 3–4], [BG08b], [BG09], [LSG22, p. 4], [LZ03], [AE12], [Fe26], [BGGT15, Proposition 8.4], [SGS25], [SGS26], [Sa26], [LM12], [BB25], [BB26] and [Lu12]. They are right.

### 13.2 Abstract, introduction and Provenance

I read them once more in the final form. They are right.

- **Audits and blind reconstruction.** The text agrees with AUDIT-C.md, AUDIT-AB.md, this report and BLIND.md. The abstract says that the blind reconstruction is complete for subgroups of SL(2,ℂ) and conditional on an unrefereed theorem in general. Provenance says that there is no blind reconstruction of the proof of Proposition 14. Both places say that no human has checked the proof. One phrase about the second audit could be more exact (F2 below).
- **Preprints.** [AG25] and [BB26] are called preprints or unrefereed wherever the reader needs it: abstract, Section 1.3, Section 9, Provenance and bibliography. No proof uses them.
- **Moduli p^n.** Sections 1.2 and 1.5 say that the paper does not use them, that it proves nothing about them for transcendental entries, and that the question is open in general. The two examples with a positive answer in Section 1.5 are right.

### 13.3 Sheet texts

`SHEET-TEXT.md`, version of 12:41 UTC, sha256 `f095033319bdb48c40ac6972cdb376fa5e88fb4d8da6a036a1f6a45f6f33b7a0`. I checked the blocks (a), (b) and (d) against the paper and the sources, and I compiled them in a copy of the sheet (4 pages, no errors). They are right, apart from the corrections S1–S3 below. I was not asked to check block (c).

On the decision about the disk: the facts are stated correctly there. My audit is not a blind reconstruction of Proposition 14. So for general n the second condition of the rule in `project_status.yaml` is not met as the rule is written.

### 13.4 Remaining corrections

**Paper, required: none.**

**Paper, optional: F1 and F2.** Every old text occurs exactly once.

**F1** (Section 1.2, first paragraph after Theorem 2, p. 2). The paper neither cites nor explains the collection. Old text:

```latex
The approach through the moduli $p^n$, which is part of this question as it is recorded in the Bourgain problem collection, is not used here,
```

New text:

```latex
The approach through the moduli $p^n$ that Bourgain and Gamburd suggested is not used here,
```

**F2** (Provenance, second paragraph, p. 27). The second auditor checked the proof in the working notes. Of the paper this auditor read the introduction, the remarks, the credits and the references, but not the proofs. Old text:

```latex
The second audit concerned the proof of Theorem~\ref{thm:sl2}, the introduction and the literature, and it found no error in the proof.
```

New text:

```latex
The second audit concerned the proof of Theorem~\ref{thm:sl2} in our working notes, and the introduction, the remarks and the references of this paper. It found no error in the proof.
```

**Sheet texts: S1 and S2 recommended, S3 optional. Block (d): none.**

**S1** (block (a), "What was known"). The paper now credits Breuillard for this. Old text:

```latex
(Long, Lubotzky and Reid 2008 for \(SL(2,\C)\); M.~Conder,
```

New text:

```latex
(Long, Lubotzky and Reid 2008 for \(SL(2,\C)\); E.~Breuillard 2015, for a subgroup of finite index; M.~Conder,
```

**S2** (block (b)). The section "Our progress" contains the theorem and the idea, not the proof, and a reader of this paragraph alone should see the status. Old text:

```latex
The section ``Our progress'' contains a proof for all these groups.
```

New text:

```latex
The section ``Our progress'' reports a proof for all these groups; it was generated by AI, it is not refereed, and no human has checked it.
```

**S3** (block (a), last paragraph, same reason as F2). Old text:

```latex
the second the proof for \(SL(2,\C)\), the introduction and the literature, the third the whole paper.
```

New text:

```latex
the second the proof for \(SL(2,\C)\) in the working notes, the introduction and the literature, the third the whole paper.
```

I tried all five replacements in copies. The paper still has 28 pages and the sheet 4 pages, without new warnings. If exactly F1 and F2 are made, the sha256 of the tex is `c69239e8816120119c2721ea3d3833b3809f606d370c456092618f0937716228`. If exactly S1–S3 are made, the sha256 of SHEET-TEXT.md is `fdccf9577e65a8673c8c6285252b15208437b8d32e6784fbdfbb5a75b22dae0c`. My verdict holds for these files too.
