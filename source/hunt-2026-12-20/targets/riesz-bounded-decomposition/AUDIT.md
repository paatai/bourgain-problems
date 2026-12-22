# P168 (Bourgain-Brezis: which X between W^{1,d} and BMO have F = Σ R_j Y_j): hostile audit of CONSTRUCTOR.md

AI-generated audit, unrefereed, 22 December 2026.

- **Audited file 1:** `targets/riesz-bounded-decomposition/CONSTRUCTOR.md`. Sections 1-11 of this audit were written for version 3
  (777 lines, SHA-256 `db97b9cd0040d6997f30d3469726dd9ca5ffa7be8e7f979094407345a987567c`, 12:31 UTC). The parts on Theorem F, its
  Corollary and Theorem G (3.8, 3.9, 4.8) are for version 4b (971 lines, SHA-256
  `fdd8aec6fcd72f72d5945265130bfcdb1fd9788c8973672a2b5b3b178765b34f`, 13:03 UTC). The current file is **version 5** (979 lines, SHA-256
  `328102ed9daf73ca8a10c7298c9a60a0cd59e4e4c06800f934b6f9df334deeb5`, 13:20 UTC); see Section 12. Copies are in `audit/`. Section 10 compares the versions.
- **Audited file 2, the paper:** `papers/p168-bounded-riesz-decompositions.tex` (913 lines, SHA-256
  `37168841f4aa14d62ed64995d535a3be9e979bb17968e13cf83add762c2c7a3e`, 14:04 UTC); see Section 13. Copy: `audit/p168_paper_v1.tex`.
  The **final version** (915 lines, SHA-256 `68d51944f47f81855715ffd47419246b58b5ad4494f9a52f68651bac25dae8d9`, 15:57 UTC) is this file plus R1-R8;
  see Section 15. Copy: `audit/p168_paper_final.tex`.
- **Section 14** says which statements passed both gates and which only this audit.
- **Question:** `problems/p168-which-spaces-x-w-d-x-bmo-admit-f-r-j-y-j-y-j-l-x/problem.tex`.
- **My files:** scripts and outputs in `audit/`. Downloads are in `audit/refs/`, which git ignores.
- Section, theorem and equation numbers without a source are those of CONSTRUCTOR.md. "l. 291" is line 291 of version 3. From version 4 on
  the old Sections 8 and 9 have the numbers 9 and 10, because the new Section 8 contains Theorems F and G.
  I ran no git command, posted nothing, did not change CONSTRUCTOR.md, and did not open any `BLIND*.md` file.

**Notation**, as in the audited file: d ≥ 2. 𝒲 is the space of all F = Σ R_jY_j with Y_j ∈ L^∞, modulo constants.
T = (−Δ)^{1/2}F. "Weak form" of X: X ⊂ 𝒲. "Strong form" of X: every F in X is Σ R_jY_j with Y_j ∈ L^∞ ∩ X.
B^s_{p,q} and F^s_{p,q} are the critical homogeneous spaces with Morrey norms (Section 0 of the file); for s = d/p they are
the classical spaces. Per is the perimeter, ‖·‖_* the BMO norm. S_0 is the set of all g ∈ 𝒮 with ĝ ∈ C_c^∞(R^d∖{0}).
CDT = Cohen-DeVore-Tadmor, BRWY = Bousquet-Russ-Wang-Yung, VS = Van Schaftingen 2006.

## 0. Result

I checked every proof line by line, with my own derivations. I found no gap and no error in a proof. For Theorem B, for
Q_α and for the main estimate of Theorem F I have separate arguments (Section 4). What needs correction is the text on novelty and credit.

| Statement | Verdict | Was it known? |
|---|---|---|
| Proposition 1.1, (2) | **VALID** | Yes (Meyer; Liu-Xiao) |
| Theorem A | **VALID** | In substance yes. The file says so |
| Proposition 1.2 | **VALID** | Short corollary of VS, Proposition 2.10 and Theorem 5.3 |
| Theorem A′ (2.1-2.4) | **VALID** | 2.4(a) yes. The rest: not found. 2.1 also answers a question of VS (Section 8, S1) |
| Examples, Section 3 | **VALID** | 3.1 and 𝒲 ≠ BMO: yes. 3.2(ii), 3.4(a)-(c), 3.5: not found |
| Theorem B | **VALID** | s = d/p, s > 1 and s = 1 with small q: yes. Threshold 1/p, Q_α, 1/p < s < 1: not found |
| Theorem C | **VALID** | Weak form: yes (Cianchi-Pick 1998 and CDT). Strong form: not found |
| Theorem D | **VALID** | s = d/p, 1 < q ≤ ∞ (B) and 1 < q < ∞ (F): yes. s < d/p, and Ẇ^1E: not found |
| Theorem E | **VALID** | Not found. Without Riesz invariance: a preprint of Zhang |
| Theorem F (version 4) | **VALID** | Not found |
| Corollary of Theorem F: the answer in the two scales | **VALID** | Not found for s < d/p. For s = d/p mostly known |
| Theorem G (version 4b) | **VALID** | Not found |
| CONSTRUCTOR.md as a whole, versions 3 to 4b | **VALID WITH MINOR FIXES** | The 14 fixes (Section 7) concern novelty, credit and wording. No proof changes |
| CONSTRUCTOR.md, **version 5** | **VALID** | All 14 fixes are entered (Section 12). No fix is open |
| The paper of 14:04 UTC (Section 13) | **VALID WITH MINOR FIXES** | All proofs are VALID. The 7 changes R1-R7 concern credit and wording |
| **The paper, final version** of 15:57 UTC (Section 15) | **VALID** | R1-R8 are entered, nothing else changed. No change is open |

**The three most serious issues** (in versions 3 to 4b; all three are corrected in version 5)

1. **The list of new results is too long.** Five items on it are known. (i) The strong form for Ḃ^{d/p}_{p,q} with q > p: Curcă
   states it for q < ∞ (Ann. SNS Pisa 2025, Theorem 3) and for q = ∞ (thesis 2020, Theorem 5.42). (ii) "Ẇ^1E ⊂ BMO only if
   E ⊂ L^{d,∞}": Cianchi and Pick 1998. (iii) The weak form for Morrey-Sobolev spaces and for s > 1: it follows at once from
   CDT, Theorem 2.5. (iv) 𝒲 ≠ BMO and Proposition 3.1: Uchiyama 1982, Janson 1977 and VS. (v) The "activity cut-offs" of 6.4:
   BRWY (3.3)-(3.5), Lemma 4.9.
2. **Theorem E is right, but its space is made for the purpose.** X is generated by one function. It is invariant under
   translations, dilations and Riesz transforms, but under no rotation except the identity (my check, Section 4.6). A space
   without Riesz invariance and with the same effect is in a preprint of Zhang (arXiv:2610.35882). The public text must say
   "Riesz-invariant" and must name Zhang. Theorem F (version 4) is now the better example: B^{1/p}_{p,1}, 1 < p < ∞, and F^1_{1,2} are
   natural spaces, invariant also under rotations.
3. **The label must be "partial progress".** Bourgain and Brezis ask for the spaces X. The file decides the question in named
   scales. It gives no condition on a general X. Theorem A is a criterion for one function, and it is a known reformulation.
   The last sentences of "What is complete and what is not" (Section 8 in version 3, Section 9 in version 4) should be weaker (F12).
   With Theorem F both forms are decided for all spaces of the two scales with W^{1,d} ⊂ X, 1 ≤ p < ∞, 1 ≤ q ≤ ∞. Not decided is the
   strong form for p = 1, s > 1 (without the trivial cases of Section 15, S5) and for q < 1, s > 1/p. These spaces are outside the literal range or are only quasi-Banach spaces.

**Short answers to the ten points of attack**

| Point | Answer |
|---|---|
| 1. Duality | Right, all constants and closures. Steps 1-5 |
| 2. Theorem A | Right. Known in substance (CDT, Phuc-Torres, VS). Steps 6-10 |
| 3. Theorem B | Right, also s = 1/p, p = 1, q < 1, d = 2. Own proof by boxing in 4.1-4.2. Steps 22-32 |
| 4. Q_α | B^α_{2,2} = Q_α is right, and the threshold 1/2 is right. Two independent tests in 4.3-4.4 |
| 5. Theorem C | Right. (ii) ⇒ (iii) is known. Steps 33-35 |
| 6. Theorem D | Right, also q = ∞, q < p, d = 2. One good direction is enough. Steps 36-50 |
| 7. Theorem E | Right. X is a Banach space, W^{1,d} ⊂ X, R_j bounded, strong form false. Steps 51-56, tests in 4.5-4.6 |
| 8. Theorem A′ | Right. Steps 12-16 |
| 9. Novelty | Section 6, fixes F1-F11 |
| 10. Label | "Partial progress" is fair. "Solved" or "characterized" is not. Section 9 |

## 1. Claim as stated

- **A.** ‖F‖_𝒲 = sup |E_ε(F;U)|/Per(U) over ε > 0 and bounded open U with smooth boundary. E_ε(F;U) is ∫_U T after mollification.
- **A′.** Balls, cubes, polytopes with a bounded number of faces, and compact families of shapes whose boundaries miss one fixed
  set of finite perimeter, are not enough as test sets. In the plane, star-shaped Lipschitz domains with one constant are enough.
- **B.** For 1 ≤ p < ∞, 0 < q ≤ ∞, 0 ≤ s ≤ d/p: weak form if s > 1/p; no weak form if s < 1/p; for s = 1/p weak form exactly for
  B^{1/p}_{p,q} with q ≤ 1 and for F^1_{1,q}. So Q_α has the weak form if and only if α > 1/2.
- **C.** For E rearrangement-invariant: Ẇ^1E has the weak form ⇔ Ẇ^1E ⊂ BMO ⇔ E ⊂ L^{d,∞}. If the Boyd indices are in (0,1),
  then the strong form holds too.
- **D.** For 1 < p < ∞, 1 ≤ q ≤ ∞, 1/p < s ≤ d/p: B^s_{p,q} and F^s_{p,q} have the strong form.
- **E.** There is a Banach space X, Ẇ^{1,d} ⊂ X ⊂ Ḃ^{d/p}_{p,∞} (p ≥ d), invariant under translations, dilations and Riesz
  transforms, with the weak form and without the strong form.
- **F** (version 4). The spaces B^{1/p}_{p,q}, 1 ≤ p < ∞, 0 < q ≤ 1, and F^1_{1,q}, 0 < q ≤ ∞, have the weak form and not the strong form. *Corollary:*
  for 1 ≤ p < ∞, 1 ≤ q ≤ ∞ and Ẇ^{1,d} ⊂ X, X = B^s_{p,q} or F^s_{p,q}: strong form ⇔ s > 1/p; weak form ⇔ s > 1/p, or X = B^{1/p}_{p,1} with p > 1, or X = F^1_{1,q}.
- **G** (version 4b). B^{s,γ}_{p,q}(T^d) is the space B^s_{p,q} with the extra weight (1+log₂(2^jr))^γ. For 1 < p < ∞, 1 ≤ q ≤ ∞, 0 ≤ s < d/p: strong form ⇔ s > 1/p;
  weak form ⇔ s > 1/p, or s = 1/p and γ > 1−1/q, or s = 1/p, q = 1, γ = 0.

## 2. Does it answer the sheet's question?

| Sheet, and Bourgain-Brezis 2003, pp. 395-396 | CONSTRUCTOR.md |
|---|---|
| "This raises the question what are the function spaces X, W^{1,d} ⊂ X ⊂ BMO, such that every F ∈ X has a decomposition (1.10) F = Σ_{j=1}^d R_j Y_j where Y_j ∈ L^∞" | Theorems B and C: a decision for every space in the scales B^s_{p,q}, F^s_{p,q}, Ẇ^1E. Theorem A: a criterion for one F |
| "or (assuming the Riesz transforms bounded on X) the stronger property Y_j ∈ L^∞ ∩ X." | Theorems D, F and C: a decision in these scales. Theorems E, F, G: the strong form does not follow from the weak form |

**Partly.**

- It is the same question: the same decomposition, the same two forms, spaces between W^{1,d} and BMO. The file reads the
  question modulo constants. This is necessary: F = 1 has no decomposition on the torus. The sheet should say it too.
- Not answered: a condition on X alone that decides the weak form or the strong form for all X.
- For s > 1 and s < d/p, and for some end points, the spaces of Theorems B and D do not contain W^{1,d}. They are outside the literal
  range. The file says so (Section 0, 4.6(ii), Section 8). The interesting range is s ≤ min(1, d/p), and it contains the
  threshold 1/p when 1 < p < ∞. The Corollary of Theorem F is stated for this range only.

## 3. Step-by-step check

All steps are **OK**. I write what I derived, not only that I agree.

### 3.1 Section 1: duality, Theorem A, Proposition 1.2

1. **The integral in (1). OK.** Write (−Δ)^{1/2}v(x) with second differences and split at |z| = |x|/2. The near part is at most
   C|x| sup_{B(x,|x|/2)}|D²v|. The far part is at most C(|v(x)|/|x| + ‖v‖_1|x|^{−d−1}). So |(−Δ)^{1/2}v| ≤ N(v)(1+|x|)^{−d−1}.
   For F ∈ BMO, ∫|F−F_{B(0,1)}|(1+|x|)^{−d−1} ≤ C‖F‖_* (the means over B(0,2^i) grow like i). (−Δ)^{1/2}v has integral 0, so
   constants in F do not matter.
2. **Pairing of H^1 and BMO. OK.** ∂_ju is a multiple of an atom, so g = (−Δ)^{1/2}u = −Σ R_j∂_ju is in H^1. For the truncations F_N
   of F the pairing is ∫F_Ng. |F_N| ≤ |F|, ‖F_N‖_* ≤ C‖F‖_*, F_N → F weak-* in BMO, and step 1 gives dominated convergence.
3. **(1), both directions. OK.** ⟨R_jY,g⟩ = −∫Y R_jg and R_j(−Δ)^{1/2}u = ∂_ju give ∫F(−Δ)^{1/2}u = −∫Y·∇u. For the converse the
   functional is well defined on gradients (∇u = 0 gives u = 0). The dual norm of ∫|∇u| with the Euclidean length is
   ess sup|Y|. So the constant is exact.
4. **From C_c^∞ to 𝒮, and G = const. OK.** N((1−χ(·/R))u) → 0 for u ∈ 𝒮. If ĝ ∈ C_c^∞(R^d∖{0}), then u = (−Δ)^{−1/2}g is in 𝒮. So Ĝ is
   supported in {0}. A polynomial in BMO is constant, because ∫|G|(1+|x|)^{−d−1} < ∞ and because its mean oscillation grows.
5. **(2). OK.** For û ∈ C_c^∞(R^d∖{0}), (−Δ)^{1/2}u is in 𝒮 with integral 0, so (1) passes to the limit. Step 4 uses only these u.
6. **The energy. OK.** |F_ε(x)−F_ε(y)| ≤ C_ε min(|x−y|, 1+log⁺|x−y|). Integration over |x−y| ≥ δ(x) gives C_ε(1+log⁺(1/δ(x))), and this is
   integrable over U because ∂U is smooth. Antisymmetry on U×U gives E_ε(F;U) = ∫_U(−Δ)^{1/2}F_ε.
7. **‖F‖_𝒲 ≤ S. OK.** (3) holds with a cut |x−y| > η; the left side converges with the majorant C_u(1+|x|)^{−d−1}. Layer cake,
   Fubini, Sard. For t < 0 one uses V_t = {u < t}, a bounded set, and the sign changes. ∫Per({u>t})dt = ∫|∇u|. Then ε → 0.
8. **S ≤ ‖F‖_𝒲. OK.** ‖∇(1_U*ρ_δ*ρ_ε)‖_1 ≤ Per(U). By (3) the left side is an average over |z| ≤ δ of E_ε(F(·+z);U), and this is
   continuous in z with the majorant of step 6.
9. **Connected boundary. OK on R^d.** Components of U have disjoint boundaries. A component is its filled version minus closed
   holes. Perimeters add. This is false on the torus (a strip has two boundary components). Version 1 claimed it there;
   version 2 removed it.
10. **ε = 0 for T ∈ L^1_loc. OK.** E_ε is an average of ∫_{U−z}T over |z| ≤ ε, and tends to ∫_UT.
11. **Proposition 1.2. OK.** R_i(−Δ)^{1/2}u = ∂_iu, so R_iF ∈ 𝒲 ⇔ |∫F∂_iu| ≤ C∫|∇u|. If X is invariant and X ⊂ 𝒲, then R_iF ∈ 𝒲 for all i, so
    X ⊂ D_1. If X ⊂ D_1, then R_iF ∈ D_1, so R_iR_iF ∈ 𝒲, and F = −ΣR_iR_iF. I read VS, Proposition 2.10 and Theorem 5.3. They say
    what is used.

### 3.2 Section 2: Theorem A′

12. **2.1, balls. OK.** For F = h(x_1): E_ε(F;B) = ∫(|D|h_ε)β, β(t) the measure of the section. β′(t) = r^{d−2}b((t−t_0)/r) with
    b = c τ(1−τ²)^{(d−3)/2} on [−1,1]. b is odd, so its integral is 0. For d = 2, b is in L^{3/2}. So ‖β′‖_{H^1} ≤ Cr^{d−1}, and
    H^1-BMO duality on the line gives the claim.
13. **2.2, cubes. OK.** Lower bound: for 1 < |y| < 3/2, ∫_{B(0,1−τ)}|x−y|^{−d−1}dx ≥ c/(|y|−1+τ), and
    ∫_0^{1/2}dt/((t+τ)log(8/t)) tends to infinity like log log(1/τ). Upper bound: (4) holds because on a hyperplane at distance h
    from 0, |x′|² = |x|²−h² lies in an interval of length ≤ 6τ (I checked 0 < τ ≤ 1 and 1 < τ ≤ 2). For d = 2 the "spheres" are two
    points. The three sums over k ≥ k_r: the first is ≤ r Σ_{k_r≤k≤2k_r+2}1/(k+1) + Σ_{k>2k_r+2}2^{−k/2} ≤ Cr; the second is ≤ Cr; the third
    is ≤ CrΣ(l+1)^{−2}. All with the factor r^{d−2}. The case r ≥ 1 is k_r = 0.
14. **2.3, compact families. OK.** E_ε(F;Q) is a bounded functional on BMO, so 𝒩 is complete. If 𝒩 = 𝒲, the open mapping theorem and
    Hahn-Banach give the representation of ∇u_n. Φ_ψ is in C_0(P̄): I checked λ → 0, λ → ∞ (needs d ≥ 2), ε → ∞ and |x| → ∞. H^1 is the
    dual of VMO, so the weak-* limit w is an L^1 function. Restrict the limit identity to subsets A of ∂*U: |A| = 0 kills w and all
    m_p with ε > 0, and H^{d−1}(∂*U ∩ ∂*Q) = 0 kills m_p with ε = 0. The left side is not 0. Contradiction.
15. **2.4(a), (b). OK.** (a) for T ≥ 0: cover U by balls with Σr_i^{d−1} ≤ C Per(U) (boxing inequality). (b) is a direct computation.
16. **2.4(c), plane. OK.** Jones' decomposition gives Ω_j with ΣH^1(∂Ω_j) ≤ M H^1(∂U), and |Γ| = 0. T_ε is bounded, so the energies add. I
    read the theorem in Krandel's paper (Theorem 1.3), not in Jones' paper.

### 3.3 Section 3: examples

17. **3.1. OK.** "≤": integrate u over x″. "≥": u = v(x′)N^{k−d}ψ(x″/N). ‖∇u‖_1 ≤ ‖∇v‖_1 + (C/N)‖v‖_1.
18. **3.2. OK.** R_1² = −1 on the line, so h(x_1) ∈ 𝒲 ⇔ R_1h ∈ L^∞. (ii): for −2^{−N−1} < t < 0 all terms of (1/π)∫h(y)/(y−t)dy are
    non-negative, and the terms j ≤ N give c_ψΣ_{j≤N}a_j. (iii): with a_j → 0 the function is continuous. This confirms the remark "ours,
    unaudited" on the sheet (h continuous, conjugate function unbounded). One "=" should be "≤" (F13).
19. **3.3, jumps. OK.** Blow-ups F(x_0+r·) have equal 𝒲 norms and a common majorant in L^1((1+|x|)^{−d−1}dx), so they converge in 𝒮′.
    (2) would put the half-space function in 𝒲.
20. **3.4, logarithms. OK.** BMO bound: at most one B_i with ρ_i > 4r contains B near its centre. (a) I checked the four groups of
    indices; then CDT, Theorem 2.5. (b) ∫_A dx/|x−x_i| ≤ C|A|^{(d−1)/d} ≤ Cμ(B_i) by the relative isoperimetric inequality; the shell l gives
    ρ_i^{d−1}2^{−l}Σ_{l′≤l}m_{l′}, and the sum is ≤ CΣ2^{−l′d}μ(2^{l′}B_i) ≤ C∫min(1,ρ_i/|y−x_i|)^d dμ. (c) average over the period in x′, then
    3.2(ii); ψ is Lipschitz.
21. **3.5, snowflake. OK.** Pairs with |x−y| ~ 2^{−k} that contribute lie in cubes near Γ and near K. Cubes with large β are controlled by
    Jones' theorem. In a cube with small β, Γ is almost a segment, non-flatness of K gives a part of Γ of length ≥ cℓ(Q) at
    distance ~ ℓ(Q) from K, and each point of Γ is counted C(η_0) times. The compactness argument for the von Koch curve
    is right (Baire; a segment in 𝒦 would contain a small copy of 𝒦).

### 3.4 Section 4: Theorem B

22. **Reduction to J(F;U). OK.** Partial sums ΣΔ_jg converge in H^1 (uniform Mikhlin bounds, dense set). Layer cake and coarea.
23. **(6). OK.** If the majority value changes from B_{i−1} to B_i, then half of B_{i−1} has the minority value of B_i, so
    m(B_i) ≥ 2^{−d−1}. So the mean of |1_U−c_0| over B_i is ≤ CΣ_{l≤i}m(B_l). ζ has integral 0 and decays fast.
24. **Grids and (7). OK.** A ball of radius ≤ 2^{−k}/8 is in a cube of one of the 2^d shifted grids. With k = j−i−3 and the shift
    of i, 2^j|Q| = 2^iℓ(Q)^{d−1}, which gives the factor 2^{−i(N−1)}.
25. **Lemma 4.1. OK.** Not heavy ⇒ m ≤ κ_1 < 2^{−d−2}. If a cube and its parent had different majority values, then
    m(parent) ≥ 2^{−d}(1−κ_1) > κ_1. So all cubes of 𝒢 have majority value 0, and m = |U∩Q|/|Q|. A point of U lies in a maximal heavy cube
    R(x). The cubes of 𝒢 at x are strict ancestors, and the sum of ℓ(Q)^{−1} over them is ≤ ℓ(R(x))^{−1}. Then
    Σℓ(R)^{−1}|R| = Σℓ(R)^{d−1} ≤ κ^{−1}Per(U).
26. **Lemma 4.2. OK.** Σm(Q)^{p′} ≤ Σm(Q) ≤ c_1 2^{n(d−1)}a, Hölder, and a^{1−1/p} ≤ κ^{−1/p}a because a ≥ κ. This is the place where
    "heavy" is used. For p = 1 use m ≤ 1/2.
27. **B^{1/p}_{p,1} ⊂ 𝒲 and part (a). OK.** Σ_Q g_i(Q)^p ≤ 2^{(K+n)d}∫_R|Δ_jF|^p. For s > 1/p the sum Σ(2^jr)^{1/p−s} is geometric. No
    triangle inequality in q is used, so q < 1 is no problem.
28. **Lemma 4.3 and F^1_{1,∞} ⊂ 𝒲. OK.** (10) is Peetre's argument with exponent 1/2; f_j^* is finite because Δ_jF is bounded. 2b = 4d+2 = a.
    ∫(M(W^{1/2}1_{3R}))² ≤ C∫W: the maximal function acts on L², so p = 1 is reached. Stopping argument: 𝒞_n^max are disjoint and V_R ≥ 2^n
    on them; Σ_{Q⊂K}|Q|m(Q) ≤ C|K|(1+log₂⁺a(K)); the maximal cubes P with a(P) ≥ 2^l satisfy Σℓ(P)^{d−1} ≤ 2^{−l}μ(R), and Lemma 4.3 is used in
    each P. The sum over l converges. N = a+3 is enough for the sum over i.
29. **(c), s < 1/p. OK.** Δ_j1_{x_1>0} = Θ(2^jx_1), so 2^{js}‖Δ_j1‖_{L^p(B)} ≤ C2^{j(s−1/p)}r^{(d−1)/p}. The norm is a geometric sum in (2^jr)^{s−1/p}. For
    F^s_{p,q} the square function is ≤ C|x_1|^{−s}, and sp < 1. s = 0 needs a logarithm. W^{1,d} ⊂ X holds for s < min(1,d/p), so
    these X are in the range of the question.
30. **(b), s = 1/p. OK.** 2^{j/p}‖Δ_jh‖_p ≤ CΣ2^{−|j−l|}a_l, so (a_l) ∈ ℓ^q∖ℓ^1 works for q > 1. For F^{1/p}_{p,q}, p > 1: with |t| ~ 2^{−n} the
    exponent is −|l−n|/p for l > n and better for l ≤ n; I checked the cases l ≤ j and l > j; (a_l) ∈ ℓ^p∖ℓ^1 works for every q.
31. **p = ∞, q < 1, d = 2, torus. OK.** For p = ∞, q ≤ 1 the space is in L^∞ and Riesz-invariant. In dimension 2 nothing changes
    (d−1 = 1 in the packing sums). On the torus the top cube is either heavy or gives the majority value 0 after exchange of U and
    its complement.
32. **4.6 and 4.7. OK.** 4.6(i): Carleson measure characterization of BMO. 4.6(ii): Hölder on balls and Ḟ^1_{d,2} ⊂ Ḃ^1_{d,d}. 4.7(3):
    for p = 1, h = χ(t)1_{t>0}/log(8/t) has h′ ∈ L^1 and unbounded Hilbert transform.

### 3.5 Section 5: Theorem C

33. **(ii) ⇒ (iii). OK.** |∇F| = f*(ω_d|x|^d) is equimeasurable with f. The means of F over B(0,r/2) and over B(0,2r)∖B(0,r) differ by at least
    (r/2)f*(ω_dr^d). Closed graph: both spaces embed in L^1_loc/R.
34. **(iii) ⇒ (i). OK.** ‖R_ju‖_{L^{d′,1}} ≤ C‖u‖_{L^{d′,1}} ≤ C‖∇u‖_1, and L^{d,∞} is the dual of L^{d′,1}.
35. **Consequences. OK.** L^A ⊂ L^{d,∞}: test with t1_S, |S| = 1/A(t), whose norm in L^A is 1. It gives A(t) ≥ ct^d.

### 3.6 Section 6: Theorem D

36. **(N1). OK.** Minkowski over the translates B_m. For F^s_{p,q}: Fefferman-Stein for the local part, decay (2^jr)^{d−b} for the rest. For
    q = 1 (new in version 3): ∫Σ(φ*_j∗u_j)g ≤ C∫(Σu_j)Mg, and M is bounded on L^{p′} because p > 1.
37. **(N2). OK.** Young in ℓ^q. The part 2^{−k} > r is bounded by (2^jr)^{−a}r^{−s}sup‖v_k‖_∞.
38. **(N3). OK.** ∫K_k = c2^σ. For the at most 2σ+1 scales with 1 ≤ 2^kr ≤ 2^{2σ} one loses the factor 1+σ. For larger k,
    2^{k−σ}r ≥ (2^kr)^{1/2}, so far translates have weight C|m|^{−M}. For F^s_{p,q}, q ≥ p: K_k∗g ≤ C2^σM_1···M_dg and Fefferman-Stein in L^{p/ρ}(ℓ^{q/ρ}),
    where p/ρ > 1 and q/ρ > 1. For Ẇ^1E: Boyd interpolation for the sublinear operator S_v, uniformly in v.
39. **Majorants (ω1)-(ω4). OK.** f_k is band limited; Hölder with 2^{kd}(1+2^k|z|)^{−M} ≤ CK_k(z), which holds because σ ≥ 1 only makes K_k larger. |∂^αK_k|
    ≤ C2^{k|α|}2^{−σα_1}K_k gives (ω2) after the chain rule for W^{1/ρ}.
40. **Recursion. OK.** |G_{k+1}| ≤ ω_k+(1−ω_k)|G_k| ≤ 1. (11) by adding G_{k+1}−G_k = f_k−ω_kG_k. |∂^αG_k| ≤ C2^{k|α|}η by induction on |α|.
41. **(12) and the kernel estimates. OK.** In ∂_1(ω_kG_k) the derivative falls on ω_k (factor 2^{−σ}) or on G_k (factor η ≤ 2^{−σ}). For k ≤ j Taylor of
    order L = d+1 (all moments of Φ vanish) gives 2^{−(j−k)(L+1)}, and L+1 > s. For k = j+n: min(1,2^{n−σ}).
42. **The gain. OK.** Σ_{n≥1}2^{−ns}min(1,2^{n−σ}) ≤ C(1+σ)2^{−σmin(1,s)}. Loss (1+σ)2^{σ/ρ}. So the factor is C(1+σ)²2^{−σθ} with
    θ = min(1,s)−1/ρ > 0. For s > 1/p one can choose ρ close to p, so θ > 0. This is where s > 1/p is needed.
43. **Limit J → ∞. OK.** Weak-* limit in L^∞, pointwise convergence of Δ_j, Fatou. No density of nice functions is used, so q = ∞ is covered.
44. **Iteration, one good direction. OK.** F = Σ_iR_i(−R_iF). For the component i only R_i(f^i−f̃^i) must be small, and only the
    derivative ∂_i enters. So one direction is enough. In Bousquet-Mironescu-Russ and BRWY the form degree is general and
    more directions are needed. The remainder halves in each step; ΣY^{(n)} converges in L^∞.
45. **Case d = 2. OK.** Nothing uses d ≥ 3. d = 2, s = 1, p = 2 gives again the theorem of Bourgain and Brezis for W^{1,2}.
46. **6.4, the damped recursion. OK.** (new in version 3) S_{k+1} = 2^{−δ}(S_k+ω_k). If ω_k < ε_1S_k: (5/4)ε_1+(1/4)2^{−δ} = 1/4 exactly, so
    Φ_{k+1} ≤ Φ_k. If ω_k ≥ ε_1S_k: Φ_{k+1} ≤ Φ_k+ω_k(5/4−2|G_k|); this is ≤ Φ_k for |G_k| ≥ 5/8, and otherwise Φ_{k+1} ≤ 5/8+C_sη ≤ 1. The case S_k ≡ 0
    is the second case. Also 2η ≤ 1 is needed, and it holds. My computation gives a supremum below 0.57 (Section 5).
47. **(ω2′), (12′). OK.** |∂^αS_k| ≤ C2^{k|α|}2^{−σα_1}S_k, because l < k. So t_k = ω_k/(ε_1S_k) has the same bounds, and t^mζ^{(m)}(t) is bounded. The support
    of ω̄_k is in A_k.
48. **Pointwise estimate with ω^{[λ_h]}. OK.** The Taylor remainder is a supremum over the segment [x,y]. If z ∈ A_k is on it and
    |x−y| ≤ 2^{h−j}, then (ω3) for ω_k and for all ω_l, l < k, gives ω_k(x) ≥ cλ_hS_k(x) with λ_h = 2^{−2hM/p}. The decay of Φ gives
    2^{−hN} for every N.
49. **(12″). OK.** With v_k = 2^{ks}ω_k(x) and the last active k_*: v_l ≤ λ^{−1}2^{−(k_*−l)s/2}v_{k_*}. So at most C(1+log(1/λ)) terms are of size V, and the rest
    is a geometric series. V ≤ (Σv_k^p)^{1/p}. This turns ℓ^q into ℓ^p, and (N3) for B^s_{p,p} applies. Σ2^{−h}(1+h) < ∞. The exponent of
    2^σ is −min(1,s)+1/p < 0.
50. **6.5, 6.6 and the summary "strong ⇔ weak ⇔ s > 1/p". OK** for 1 < p < ∞, 1 ≤ q ≤ ∞, except B^{1/p}_{p,1}. The case q = 1 is not trivial
    for the F scale, because Ḟ^{d/p}_{p,1} is not contained in L^∞ for p > 1.

### 3.7 Section 7: Theorem E

51. **7.1. OK.** Z* = X ∩ (L^∞/R), and the closed range theorem. It is not used in the proof.
52. **X is a Banach space. OK.** It is the image of the Banach space Ẇ^{1,d} ⊕ ℓ^1 (over all pairs of a similarity g and an element of 𝒜)
    under a bounded linear map into BMO/R, with the quotient norm. The kernel is closed. Ẇ^{1,d} ⊂ X with norm ≤ 1.
53. **R_j is bounded on X. OK.** Multipliers of degree 0 commute with translations and dilations. r_jm ∈ 𝒜. The Hermitian condition
    keeps functions real.
54. **(14). OK.** |φ^m| ≤ C‖m‖(1+|x|)^{−d−2} needs d+3 derivatives of the symbol on the support of φ̂. |ρ_n| ≤ log₂n+1, so F_0 and all
    m(D)F_0 are bounded outside every neighbourhood of 0.
55. **The limits of D_i. OK.** Pieces bounded near 0 and pieces in Ẇ^{1,d} give 0. For m(D)F_0(λx): the terms n ≤ τ give φ^m(ρ_n)+O(2^{n−τ}), the
    terms n > τ give O(2^{−(n−τ)d}). So D_i = φ^m(q_i)+O(2^{−i}(1+|log₂λ|)‖m‖). |D_i(F)| ≤ C‖F‖_*, and dominated convergence in ν is allowed
    (terms ≤ C|c_ν|‖m_ν‖).
56. **Conclusion. OK.** D_i depends only on F, not on the representation (15). So φ^M(q) is well defined for every rational q, and so is M.
    M is linear, M(R_jF) = r_jM(F), M = 0 on X ∩ L^∞, M(F_0) = 1. F_0 = ΣR_jY_j with Y_j ∈ X ∩ L^∞ would give 1 = 0. The torus version is also
    right. I tried to break this step in three ways (other representations of the same F, λ_ν → 0 or ∞, b_ν → 0); all fail
    because of the uniform bound |D_i(F)| ≤ C‖F‖_*.

### 3.8 Section 8, Theorem F (version 4)

57. **(T), B^{1/p}_{p,q} ⊂ B^{1/p}_{p,1}. OK.** The kernel of G_j^♮ has mass ≤ C, so Jensen gives (G_j^♮)^p ≤ C·(kernel ∗ |Δ_jG|^p). Integrate over R′:
    ∫_{R′}(1+2^j|x′−y′|)^{−b_0}dx′ ≤ C2^{−j(d−1)}(1+2^j dist(y′,R′))^{d−b_0}. On B_m the weight is ≤ C(1+|m|)^{d−b_0}. The p-th root of a sum is at most the sum of
    the p-th roots. Σ_m(1+|m|)^{−(b_0−d)/p} < ∞ needs b_0 > d+dp. G_j^♮ ≤ C sup_j‖Δ_jG‖_∞ is clear.
58. **(T), F^1_{1,q} ⊂ F^1_{1,∞}. OK.** For 2^{−j} ≤ t ≤ 2^{1−j}: |f_j(y)| ≤ Cf_j^*(x′,t)(1+2^j|x′−y′|)^{2b}(1+2^j|y_d|)^{2b}. So G_j^♮(x′) ≤ Cf_j^*(x′,t) if b_0 > 2b+d. The
    average over t gives the factor 2^j. The layers for different j are disjoint, so the sum over j is ≤ C∫_R sup_j 2^jf_j^*, and Lemma 4.3 (step 28) with
    the L² maximal function bounds it.
59. **(R) and completeness. OK.** B scale, q < 1: use (Σa_m)^q ≤ Σa_m^q; b must be large, depending on q. F^1_{1,q}: Peetre's argument with the exponent ρ,
    |f(y)| ≤ |f(y)|^ρf^*(x)^{1−ρ}(1+2^j|x−y|)^{(1−ρ)b/ρ}, and Fefferman-Stein in L^{1/ρ}(ℓ^{q/ρ}), where 1/ρ > 1 and q/ρ > 1. Tail: the mean of |f_j| on B_m is
    ≤ C2^{−j}r^{−1}‖F‖, so the tail adds ≤ Cr^{−1} at each point, that is ≤ Cr^{d−1} in L^1(B). Complete: X ⊂ BMO and Fatou.
60. **(w1), (w2). OK.** Of the N/2 children in a half interval, N/2−4 have h = ±1. So the plus and the minus children have measure ≤ ½|I| each, and the
    transition set has measure 8|I|/N. V is an eigenfunction of the walk: ½(V(i−1)+V(i+1)) = cos(π/4L)V(i); V(2L) = V(L) = cos(π/8); min V = cos(3π/8) = 0.383 > 1/3.
    cos(π/4L) ≤ exp(−π²/32L²) and π²/32 = 0.308 > 1/4.
61. **(w3), (w4). OK.** β does not decrease along the tree, and w_m = 2^β on R ∈ ℬ_β, so Σ2^β|R| = Σ∫_Rw ≤ 1. For U: ½[(i+1)³+(i−1)³] = i³+3i, so U∫w grows by L^{−2}∫w in
    each step. A top interval has U = n_0+1/3. p_K ≥ 1/2: the transition sets lose ≤ 16K/N ≤ 1/4, and q_K ≤ 3·2^{n_0}e^{−4n_0} ≤ 0.11. Then
    ½(n_0+1/3)−1/3 ≥ n_0/3 for n_0 ≥ 1. q_m does not increase, so the sum over every L²-th generation is ≥ L^{−2}Σq_m.
62. **(E). OK.** For r < 1 the intervals of 𝒢_{kL²} that count lie in intervals of 𝒢_{m_*} of total length ≤ 6r, and m_* ≤ k_rL². So |E_k∩B(y,r)| ≤ Cr^{d−1}2^{−ν_k}e^{−(k−k_r)/4}.
    In (16) the exponent for j ≥ ν_k is 1/p−4 ≤ −1/p, because 2/p ≤ 4. For k < k_r: (2^jr)^{1/p} ≤ 2^{j−ν_k}. The numbers ν_k have gaps ≥ 1, so all q-th powers
    can be summed. For F^1_{1,q}, q < 1, Hölder with the weights λ_{jk}^{−1/2} is right.
63. **∇u and (17). OK.** The jump of u across H = {x_d = 0} is wχ. ∂_tφ_t = −t^{−1}((yφ)′)_t. ∫w χ ≤ C, because w ≥ 0, ∫_0^1w = 1 and w = 1 outside [0,1). (17): if |I| ≤ 2^{−i} use the
    mean value zero of h_I; if |I|/N ≤ 2^{−i} < |I| then ϑ_t∗h_I = 0 where h_I is constant in the window; else use |h_I′| ≤ CN/|I|.
64. **(18). OK.** i > j, b_1: b_1 is odd in x_d, so only f(x′,x_d)−f(x′,−x_d) counts. This is ≤ C2^{j−i}f^♭(x′,0). i > j, b_d: ∂_tW is an x_1-derivative; integrate
    by parts. i ≤ j: move (−Δ)^M to b^{(i)}; the loss (1+2^j|x_d|)^{2b_0} ≤ C2^{2b_0(j−i)} is paid by 2M ≥ 2b_0+1. Also f^♭(x′,0) ≤ G_j^♮(x′).
65. **(19)-(21) and (K). OK.** For fixed n, ν and type, each generation m has one j, and different m have different j. (i) Σ_Iλ ≤ C2^{−2ν}2^ν, and at most 1+ν+|n|
    generations have a scale that is too large for (21). (ii) Two bounds: C(1+|n|)|R| from (21), and C2^{−ν}L²|R| from (20). So the sum over ν costs only the factor
    1+log L. (iii) N ≥ L² is used. Then (w3) gives Σ_βΣ_R2^β|R| ≤ n_0. With the factor 1/L from (17) this is (K).
66. **8.6. OK.** (L^∞∩X)^d is complete, and the open mapping theorem holds for complete quasi-normed spaces. R_dF̃ = ΣR_jY_j gives ∫F̃∂_dv = ∫Y·∇v. After
    mollification the part of Y_d on H is ≤ ‖Y‖_∞∫wχ. F̃c_d = 0. ‖F̃‖_∞ is not bounded uniformly, but (K) needs only ‖S_0F̃‖_{C^1} ≤ CΣ2^{−ν_k} and ‖F̃‖_X ≤ C. The lower
    bound is n_0/3. The constants do not depend on L, n_0, N. L is chosen first, then n_0. Contradiction. On T^d all functions have support in (−π,π)^d.
67. **Corollary. OK.** 1 < p < ∞: Theorem D for s > 1/p, Theorem F for B^{1/p}_{p,1}, Theorem B for the rest. p = 1: bumps of height and width 2^{−j} have norm ~2^{j(s−1)}, so W^{1,d} ⊂ X
    forces s ≤ 1; B^1_{1,1} does not contain W^{1,d} (lacunary series with coefficients in ℓ²∖ℓ^1); F^1_{1,q} remains (for q ≥ 2 it contains W^{1,d}). F^1_{p,2} ⊂ F^1_{1,2} is
    Hölder's inequality. B^{1/2}_{2,1} ⊂ B^{1/2}_{2,2} = Q_{1/2} is clear.
68. **Remarks 8.7. OK.** Remark 1 uses the closed graph theorem for B^{1/p}_{p,q} ⊂ X. In Remark 2, "~" holds up to a factor e^{−ck}. This is harmless.

### 3.9 Section 8.8, Theorem G (version 4b)

69. **The spaces. OK.** For s > 0 the sum Σ(2^jr)^{−2s}(1+log₂(2^jr))^{−2γ} converges (for p < 2: the same with p in place of 2), so ‖F‖_* ≤ C‖F‖_X and X is complete. For s < min(1,d/p) they contain W^{1,d}(T^d) (Hölder, and
    Σ_n2^{−n(1−s)}(1+n)^γ < ∞). So they are in the literal range of the question.
70. **s > 1/p: strong form. OK.** The quotient of the weights at j and at j+n is ≤ C(1+|n|)^{|γ|}. So (N1) has the factor (1+n)^{|γ|}2^{−ns}. (N2) is Young's inequality with the
    kernel 2^{−an}(1+n)^{|γ|}. In (N3) the index k is the same on both sides, so nothing changes. The sum Σ(1+n)^{|γ|}2^{−ns}min(1,2^{n−σ}) is ≤ C(1+σ)^{1+|γ|}2^{−σmin(1,s)}.
    The final factor C(1+σ)^{2+|γ|}2^{−σ(min(1,s)−1/p)} tends to 0.
71. **s < 1/p, and the weak form at s = 1/p. OK.** sgn(sin x_1) has the norm sup_rΣ(1+n)^{γq}2^{−n(1/p−s)q} < ∞. For γ > 1−1/q: Σ(1+n)^{−γq′} < ∞, so X ⊂ B^{1/p}_{p,1}. In
    the other cases a_l decreases, so the sup over r is at r = 1, and Σ(1+l)^{γq}a_l^q ≤ Σ(1+l)^{−1}(log(l+2))^{−q} < ∞ for q > 1, γ ≤ 1−1/q; for q = 1, γ < 0: Σ(1+l)^{γ−1} < ∞.
    Σa_l = ∞ and 3.2(ii) give h(x_1) ∉ 𝒲. The case q = ∞ is right too: γ > 1 is needed.
72. **(E′). OK.** 1+log₂(2^jr) ≤ (1+|j−mℓ_N|)(1+(m−m_*+1)ℓ_N), because r < N^{1−m_*}. The alive part decays like exp(−(m−m_*)/4L²). The ℓ^q norm over m of
    Γ((t+1)ℓ_N)e^{−t/(4pL²)} is ≤ CΓ(L²ℓ_N)L^{2/q}, because 1+(t+1)ℓ_N ≤ (1+L²ℓ_N)(1+(t+1)/L²).
73. **(22), (23). OK.** Type (i): Λ_m ≤ C2^{−ν}·M(Σ2^β1_I), and M is bounded on L^{p′}. Types (ii), (iii): bounded overlap and a set of measure C2^{−ν}|I| (or C|I|/N with the
    factor 2^{−ν}). (23): V′ is an eigenfunction with eigenvalue cosh(p′ln2/L) ≤ exp((p′ln2)²/2L²), and there are at most 2L² steps. This needs p > 1.
74. **(K′). OK.** Generations m < 2L²: Σ_I2^β|I| ≤ L for each m, so the sum is ≤ CL³. Extreme parameters: the factor 2^{−cL²ℓ_N} = N^{−cL²} beats L²n_0 ≤ N. Main part: R′ is
    at least L² and at most 2L² generations above I, so 2^j|R′| ≥ N^{L²/2}, and the weight is ≥ cΓ(L²ℓ_N). Hölder in x′ on cubes of side |R′|, then Hölder in m: L² terms with
    different j. The result is C2^{β(R′)}|R′|(L²)^{1−1/q}Γ(L²ℓ_N)^{−1}. The sum over R′ and l is ≤ Cn_0 by (w2) and (w3). This gives C𝒫.
75. **End. OK.** ∫F̃wχ ≥ εΣq_m ≥ 𝒫/3 by (w4). 𝒫/3 ≤ C(1+C_0)(1+(𝒫+L³)/L). Fix L; then 𝒫 ≤ C(L) for all n_0. But with N ≤ 2048L²n_0 the quantity 𝒫 = L^{2−2/q}n_0(1+L²log₂N)^{−γ} is
    unbounded in n_0. Contradiction. If X has no weak form, then it has no strong form, so γ ≥ 0 can be assumed.

## 4. Independent proofs and tests (mine)

These do not follow the file. They give a second proof of most of Theorem B and of Theorem F for p > 1, and test Q_α and Theorem E.

**4.1. Boxing.** Let U be bounded and open with smooth boundary. Let Q_j be the maximal dyadic cubes with |U∩Q| ≥ 2^{−d−1}|Q|. They are
disjoint and cover U up to a null set. The parent has density < 2^{−d−1}, so Q_j has density < 1/2. The relative isoperimetric
inequality gives ℓ_j^{d−1} ≤ C P_j, P_j = H^{d−1}(∂U ∩ Q_j), and Per(U∩Q_j) ≤ C P_j. ΣP_j ≤ Per(U) + (a null contribution for almost every
shift of the grid). So ∫_U T_ε = Σ_j∫_{U∩Q_j}T_ε, and it is enough to prove |∫_E T_ε| ≤ C P_j for E = U ∩ Q_j. (Known: Lemma 1.14 of
Spector-Stockdale-Stolyarov.)

**4.2. Theorem B(a), and B^{1/p}_{p,1} ⊂ 𝒲.** Let ‖F‖_{B^s_{p,∞}} ≤ K, E ⊂ Q, ℓ = ℓ(Q), P = P_j, and g_i = (−Δ)^{1/2}Δ̃_i1_E. Then |g_i| ≤ C2^i,
‖g_i‖_1 ≤ C min(P, 2^i|E|), and g_i has fast decay away from Q.

- *2^{−i} ≤ ℓ.* ‖g_i‖_{p′} ≤ (C2^i)^{1/p}(CP)^{1/p′}. So the part on 2Q is
  ≤ C2^{i/p}P^{1/p′}‖Δ_iF‖_{L^p(2Q)} ≤ CK(2^iℓ)^{1/p−s}ℓ^{(d−1)/p}P^{1/p′} ≤ CK(2^iℓ)^{1/p−s}P. The last step is ℓ^{d−1} ≤ CP. The tail is ≤ CK(2^iℓ)^{−1}P.
- *2^{−i} > ℓ.* ‖Δ_iF‖_∞ ≤ CK and ‖g_i‖_1 ≤ C2^iℓ^d give ≤ CK2^iℓP.

For s > 1/p the sum over i converges. For s = 1/p and q ≤ 1 use the ℓ^1 sum of the norms. Theorem A finishes the proof. This is
shorter than 4.2-4.3 of the file. It does not give F^1_{1,∞}; for that the packing lemma is needed.

**4.3. Q_α without Littlewood-Paley pieces.** Let K be the norm of F in Q_α, that is,
∬_{B×B}|F(x)−F(y)|²|x−y|^{−d−2α} ≤ K²r^{d−2α}.

- *α > 1/2.* For E = U∩Q as in 4.1, |∫_E T| ≤ C∫_E∫_{E^c}|F(x)−F(y)||x−y|^{−d−1}. For y ∈ 2Q Cauchy-Schwarz gives
  Kℓ^{(d−2α)/2}·(∫_E∫_{E^c}|x−y|^{−d−(2−2α)})^{1/2}. The last integral is a fractional perimeter of order 2−2α < 1, so it is ≤ CPℓ^{2α−1}. The product is
  CKℓ^{(d−1)/2}P^{1/2} ≤ CKP. For y outside 2Q the bound is C‖F‖_*ℓ^{d−1} ≤ CKP.
- *α = 1/2.* Let h ∈ Ḣ^{1/2}(R) and F = h(x_1). The double integral over B×B is ≤ Cr^{d−1}∬|h(t)−h(u)|²|t−u|^{−2}, so F ∈ Q_{1/2}. Take h = R_1g with g ∈ H^{1/2}
  unbounded. Then R_1h = −g is unbounded, and F ∉ 𝒲.
- *α < 1/2.* For 1_{x_1>0} the double integral is ≤ Cr^{d−1}∫_0^r∫_0^r(t+u)^{−1−2α} ≤ Cr^{d−2α}. So 1_{x_1>0} ∈ Q_α, and it is not in 𝒲.

The fractional perimeter is finite only for order < 1, that is, for 2−2α < 1. So 1/2 is exactly the right threshold.

**4.4. B^α_{2,2} = Q_α for 0 < α < 1.** "≤": ‖Δ_jF(·+h)−Δ_jF‖_{L²(B)} ≤ C min(1,2^j|h|)c_j and Hardy's inequality for sums; the low frequencies are
controlled by the BMO norm. "≥": |Δ_jF(x)|² ≤ C∫2^{jd}(1+2^j|y|)^{−N}|F(x−y)−F(x)|²dy, multiply by 2^{2jα} and sum over j; the part |y| > r is controlled
by the BMO norm. The identity is known (arXiv:1109.0789, item (v)).

**4.5. The weak form of the space X of Theorem E from known results only.** X ⊂ Ẇ^1L^{d,∞}: for F = m(D)F_0 the gradient of the terms n ≤ k is
≤ C2^k‖m‖, and the gradients of the terms n > k have L^1 norm ≤ C2^{−k(d−1)}‖m‖. So |{|∇F| > C2^k‖m‖}| ≤ C2^{−kd}. L^{d,∞} is a Banach space with
an invariant norm, so the sums (15) are also in it. Now CDT, Theorem 2.2, gives the weak form. So Theorem E does not depend on Theorem B.

**4.6. X is invariant under no rotation R ≠ 1.** Suppose F_0∘R ∈ X. The functional of step 55 gives M(F_0∘R) = 1, because φ is radial and
φ(Rq) = φ(q). So M(R_j(F_0∘R)) = r_j. But R_j(F_0∘R) = (r_j(R^{−1}·)(D)F_0)∘R, and the same computation gives M = r_j∘R^{−1}. So r_j∘R^{−1} = r_j for all j, and
R = 1. This is no error: the theorem does not claim rotation invariance. But the text should say it.

**4.7. Zhang's space is not Riesz-invariant (one line that is missing in the file).** Let h ∈ H^{1/2}(T) be unbounded with bounded conjugate
function h̃. (Take a conformal map of the disc onto an unbounded domain of finite area inside a strip, for example |y| < 1/(1+x²).)
F = h(x_1) is in H^{1/2} ∩ 𝒲 on T^2, because R_1h = ±h̃ is bounded. But R_1F = ±h̃(x_1) is not in 𝒲, because its Hilbert transform is h.

**4.8. A second proof of Theorem F for B^{1/p}_{p,1}, 1 < p < ∞, and of Theorem G at s = 1/p.** It uses no stopping times. (The coordinator told me that the blind
text uses Riesz products for q = 1. I did not read it. This proof is mine.) Let ε^{−2} = m_0 be an integer, A ≥ 1, n = Am_0, k_a = am_0, and N a large power of 2 (it may depend on ε and
A). Let w_k(x_1) = Π_{l≤k}(1+ε cos(N^lx_1)) and w = w_n.

- *Moments.* |(log w_k)′| ≤ 4εN^k. So w_k is constant up to a factor C on intervals of length CN^{−k}. If |I| = 2πN^{−l} and l < k, then
  ∫_I(w_k/w_l)^t ≤ C m_t^{k−l}|I|, m_t the mean of (1+ε cosθ)^t. m_1 = 1, m_{p′} ≤ 1+Cε², m_{1/2} ≤ 1−ε²/16. So over one block of m_0 factors the L^{p′} norm grows only by a constant, and the
  mean of the square root decreases by the factor e^{−1/16}.
- *Oscillation.* D_i ≤ CεΣ_k2^{−|i−k log₂N|}w_{k−1} + a remainder that tends to 0 for N → ∞ (integrate by parts once).
- *Upper bound.* Use (18). In the block a take the intervals R of length 2πN^{−k_a}. By Hölder's inequality and (T) in the form Σ_{2^{−j}≤|R|}(mean_{R″}(G_j^♮)^p)^{1/p} ≤ C‖G‖_X, the block
  gives ≤ CΣ_Rw_{k_a}(R)|R|‖G‖_X ≤ C‖G‖_X. So |∫Gb_1|+|∫Gb_d| ≤ C‖S_0G‖_{C^1}+C(1+εA)‖G‖_X.
- *The function.* Let 𝒜_a be the union of the intervals of length 2πN^{−k_a} on which w_{k_a} ≥ δ max_{b≤a}w_{k_b} at some point. F̃ is the sum over a ≤ A of plates over 𝒜_a of thickness N^{−k_a}. The part of
  𝒜_a in an interval of length r is ≤ C_δ r e^{−(a−a_r)/16} (use the square root). So ‖F̃‖_X ≤ C_δ as in (E). Off 𝒜_a: ∫w_{k_a} ≤ Σ_{b<a}δ^{1/2}∫(w_{k_a}w_{k_b})^{1/2} ≤ Cδ^{1/2}. So
  for small δ, ∫_{𝒜_a}w ≥ ½∫w, and ∫F̃w ≥ cA.
- *End.* The strong form would give cA ≤ C(1+C_0)(1+εA). Choose ε, then A, then N. Contradiction.

For Theorem G use all generations, the factor m_0^{−1/q}Γ(m_0log₂N)^{−1} in F̃, and Hölder in the m_0 generations of a block; the first two blocks give ≤ C/ε. Here N ~ n³ is large
enough, so log N grows only like log A. In this form the proof does not
work for p = 1, because the L^∞ norm of w grows in a block. *Correction (after reading the paper):* the walk of 8.2 is not needed for p = 1 either. The paper
(Section 6) treats all 1 ≤ p < ∞ and F^1_{1,q} with Riesz products. In place of moments in a block it uses the maximal function w^* = max_k w_k and Doob's inequality
∫w^* ≤ C(1+δ²n). See P16 and P17 in Section 13.

**4.9. Why (K) is true, in one line.** For fixed n and ν, (T) says that the numbers μ_I = ∫G_j^♮λ_{j+n,I} satisfy a Carleson packing condition on the tree. Carleson's embedding
theorem gives Σ_I2^{β(I)}μ_I ≤ C∫sup_{I∋x}2^{β(I)}dx ≤ CΣ_βΣ_{R∈ℬ_β}2^β|R| ≤ Cn_0. With the factor 1/L this is small against ∫_HF̃w ~ ∫w log w ~ n_0.

**4.10. F^1_{1,q} with q ≤ 2 from known results only.** Let F ∈ F^1_{1,2} and T = (−Δ)^{1/2}F. Then T ∈ M^d, that is, ∫_B|T| ≤ Cr^{d−1}‖F‖, and CDT, Theorem 2.5, gives the
weak form. Proof: the pieces with 2^{−j} > r are ≤ C‖F‖/r in sum. For 2^{−j} ≤ r write (−Δ)^{1/2}Δ_jF = Ψ_j∗(2^jΔ_jF) and cut 2^jΔ_jF with a smooth ζ, ζ = 1 on 2B. The part with 1−ζ
is ≤ C‖F‖/r on B. The part with ζ: test with φ, ‖φ‖_∞ ≤ 1. By the tent space duality of Coifman, Meyer and Stein it is ≤ C∫_{5B}(Σ_{2^{−j}≤r}(2^jf_j^*)²)^{1/2}, f_j^* the maximal function
of Section 4.4 of the file, and step 59 (with q = 2) bounds this by Cr^{d−1}‖F‖. (The tails of the sum tend to 0 in L^1(B) for the same reason, so T is a function.) So only q > 2 needs the packing lemma. For the
example F^1_{1,2} the weak form is known in substance.

## 5. Computations rerun

The proofs contain no computation. The author's `check_walk.py` (version 4) checks the walk of 8.2; I ran it again, and the output is identical. (Its label "(w4)" for the
measure of the alive set should be "(w2)".) I wrote seven tests of my own (one thread). They are tests, not proofs.

| Script | What it tests | Result |
|---|---|---|
| `wnorm_maxflow.py` | Discrete 𝒲 norm on the grid (Z/N)², as max of the charge over the grid perimeter, over **all** sets (max-flow and Dinkelbach iteration) | Half plane: 1.584, 1.805, 2.026, 2.246, 2.467 for N = 64 to 1024. The increment is 0.2206 = ln2/π. Unbounded, as 3.2(i) says |
| same | Disc | 1.271 to 1.954 for N = 64 to 1024, increments 0.16-0.18. Unbounded, as 3.3 says |
| same | Snowflake | 0.968, 1.037, 1.106, 1.157, 1.214 for N = 64 to 1024, increments 0.069, 0.069, 0.051, 0.057. Slower growth. It is compatible with 3.5 but does not prove it |
| same | Whitney logarithms, 3.4(c), J ≤ 4 | Not informative: for small J the best set sits at one single logarithm (norm 0.846) |
| `packing.py`, `packing_more.py` | Best constant in the packing inequality for given U, d = 2, p = 1 (linear programming over all admissible g) | Case B^1_{1,1}: between 0.02 and 0.41 for 9 families of sets, up to 1024² cells. No growth with the number of scales. Case F^1_{1,∞}: between 0.07 and 0.42, up to 128² cells |
| `activity_check.py` | Recursion of 6.4: supremum of \|G_k\| + S_k/4 over all sequences (value iteration) | At most 0.565 for s ∈ {0.3, 0.5, 1, 2}. The claim is ≤ 1. Controls: with factor 1 in place of 2 the supremum is 1.086; without the damping it is unbounded |
| `walk_model.py` | The walk of 8.2 in exact rational arithmetic for L ≤ 4; a second formula by the h-transform (steps i → i±1 with probability (i±1)/2i) | (w2), (w3) hold. Σq_m/(L²n_0) = 0.994 to 0.997 (claim ≥ 1/3), the same number by both formulas. p_K = 0.992 to 0.996 (claim ≥ 1/2) |
| same | Model of (K): ⟨F̃,w⟩, the Carleson norm of F̃ on H, and the best constant (n_0+1)/2L for the oscillation term | Carleson norm ≤ 2.74 for all L, n_0. ⟨F̃,w⟩/(1+(n_0+1)/2L) = 3.0, 7.7, 12.6 for L = 8, n_0 = 4, 16, 64. Unbounded, as Theorem F says |
| `riesz_product.py` | Numbers for my proof 4.8 (independent angles, ε = 1/2 and 1/4) | m_{1/2}^{m_0} = 0.935 to 0.939 (claim ≤ e^{−1/16} = 0.9394). For δ = 1/4 the w-mass of 𝒜_a stays ≥ 0.83 and its length decays geometrically (0.918, 0.081, 0.015, 0.001 for a = 1, 16, 31, 60) |
| `activity_check.py`, second part | (12″) with q = 1 | Ratio 1.7, 4.4, 10.3, 23.9 for λ = 1, 0.1, 0.01, 0.001 (s = 1/2). Below my bound 1+1/(1−2^{−s/2})+(2/s)log₂(1/λ) |
| `paper_check.py` | The new arguments of the paper (Section 13) | All claims hold. Numbers in 13.6 |

## 6. Literature check

**Citations that I read and that are right.** Bourgain-Brezis 2003, pp. 395-396 and (1.16). VS, Definition 2.4, Propositions 2.10, 4.3,
4.6, 4.10, 5.1, Theorems 3.1, 3.2, 5.3. Van Schaftingen 2010, Theorems 1-3, and the survey arXiv:1311.6624, Theorem 12 and Open Problems
3.1, 3.2. CDT, (2.2), Theorems 2.2, 2.5, Remarks 2.4, 2.6, 2.7. BRWY, Theorems 1.1, 1.2 (1 < p,q < ∞). Bousquet-Mironescu-Russ 2013, Theorem 1.1.
Maz'ya, Theorem 3(iii), Proposition 3. Phuc-Torres 2017, Theorem 4.4, Proposition 5.1. Qian-Li-Yang, Theorem 5.10. Yuan-Sickel-Yang, Theorem
2.3. Zhang, Theorem 1.1. Arsénio, Theorems 1.1, 1.2. Dai et al., Theorem 1.1. Curcă arXiv:2604.23158, Theorem 2. Krandel, Theorem 1.3.
Schul, (1.2). Cohen-Dahmen-Daubechies-DeVore, Theorems 1.3, 4.5.

**Results that the file calls new and that are known**

| Item in the file | Known from |
|---|---|
| Strong form for Ḃ^{d/p}_{p,q}, q > p | q < ∞: E. Curcă, "Some Bourgain-Brezis type solutions via complex interpolation", Ann. Sc. Norm. Super. Pisa Cl. Sci. (2025), DOI 10.2422/2036-2145.202304_002, Theorem 3 (1 < p,q < ∞). q = ∞: Curcă, thesis, Lyon 2020 (HAL tel-04798064), Theorem 5.42 in Remark 5.41(1): 1 < p < ∞, 1 < q ≤ ∞, on stratified groups; stated without a written proof |
| (ii) ⇒ (iii) in Theorem C | A. Cianchi, L. Pick, "Sobolev embeddings into BMO, VMO, and L_∞", Ark. Mat. 36 (1998) 317-340, Theorem 3.1(ii), on a cube. They also state that L_n is the largest Orlicz space (Consequence 2) |
| Weak form for Morrey-Sobolev spaces (p > 1), for s > 1, and for F^1_{1,q}, q ≤ 2 | R_j is bounded on Morrey spaces with p > 1, so T = −ΣR_j∂_jF is in M^d. Then CDT, Theorem 2.5. For s > 1 (also B^1_{1,q}, q ≤ 1) sum the L^p norms of 2^jΔ_jF: again T ∈ M^d. For F^1_{1,q}, q ≤ 2, see 4.10 |
| 𝒲 ≠ BMO (3.2(iii)) | A. Uchiyama, Acta Math. 148 (1982) 215-241, Theorem 1 and Remark 1.2, after S. Janson, Math. Scand. 41 (1977) 140-152. Also: Proposition 1.2 and VS, Proposition 5.1 (VMO is not in D_1) |
| Proposition 3.1 | VS, Theorem 3.2 (the same statement for D_k); Janson uses the same averaging |
| Cut-offs of 6.4 | BRWY, (3.3)-(3.5) and Lemma 4.9. They split f = g+h and use a second product. New here: one product is enough, and the Morrey-type scale |

**Missing references.** Spector-Stockdale-Stolyarov, Commun. Contemp. Math. 2025 (arXiv:2505.02053), Lemma 1.14: dyadic boxing with the same kind
of stopping cubes as Lemma 4.1. Phuc-Torres, Indiana Univ. Math. J. 57 (2008) 1573-1597, Theorems 3.3 and 3.5: tests on balls and on sets.
Meyers-Ziemer, Amer. J. Math. 99 (1977), Theorem 4.7 (positive measures, balls). Butaev, Pacific J. Math. 298 (2019) 1-26 (the spaces D_k).

**What is new, in my judgement** (I found no earlier source; my search was not exhaustive):

- the threshold s = 1/p for the weak form in the Morrey-type scales, with all end points; the answer for Q_α (weak and strong form);
- the strong form in these scales for s < d/p, and for Ẇ^1E with E ≠ L^d;
- that the strong form is not inherited by Riesz-invariant spaces (Theorems E, F, G). For natural spaces: B^{1/p}_{p,1}, F^1_{1,2};
- Theorem A′ except 2.4(a); the examples 3.2(ii), 3.4, 3.5.

The strong form for Ḟ^{d/p}_{p,q} with q ∈ {1,∞} is not stated in the literature that I read. It is a routine end point of BRWY.

**Theorems F and G.** I searched for negative results on the strong form, for bounded solutions of div Y = f with data from B^{1/p}_{p,1} or F^1_{1,2}, for the words trace, Carleson, variation
and ε-approximation together with "Bourgain-Brezis", and I looked again at BRWY, Curcă (2025, 2026), Arsénio, Dai et al. They have only positive results in the classical scale s = d/p. The only
negative result that I found is Zhang's. *Close relatives of the proof:* (i) Zhang (Section 2 of his paper) also tests with a measure on a hyperplane with a multiscale density; he uses a lacunary sum, and he
also compares variation with a square function. The test function u of 8.4 (odd in x_d, with a jump on H) is of the same type. The file should say this (F14). (ii) Functions in B^{1/p}_{p,1} have traces in
L^p on hyperplanes; this is classical (for example quoted in Hytönen-Rosén, J. Eur. Math. Soc. 20 (2018), Introduction). (iii) For bounded functions the variation is not controlled by the square
function; this is behind ε-approximation (Varopoulos, Garnett, Dahlberg).

I searched for: Q spaces and Riesz transforms of bounded functions; "Bourgain-Brezis" with Morrey, Triebel-Lizorkin-type, Lorentz, Orlicz;
papers that cite the question on p. 396. Only Liu-Xiao and Curcă address the question directly. Brezis (2023, open problems) does not repeat it.

## 7. Required fixes

"Old" is verbatim from version 3. None of them changes a proof.

**F1. The list of new results, l. 776-777 (Section 9).** Old:

```text
*New, as far as my search goes:* Section 2 except 2.4(a); 3.1, 3.2(ii), 3.4(a)–(c), 3.5; Theorem B for $s<\frac dp$ (Morrey-type scale, the threshold, $Q_\alpha$, Morrey–Sobolev spaces); (ii)$\Rightarrow$(iii) in Theorem C as an "if and only if"; Theorem D for $s<\frac dp$ (all $q$), for $\dot B^{d/p}_{p,q}$ with $q>p$ (in particular $q=\infty$), for $\dot F^{d/p}_{p,q}$ with
$q\in\{1,\infty\}$, and for $\dot W^1E$; Theorem E. The activity cut-offs of 6.4 replace the condition $\frac1{\min(p,q)}<s$, which the plain construction needs, by $\frac1p<s$.
```

New:

```text
*New, as far as my search goes:* Section 2 except 2.4(a); 3.2(ii), 3.4(a)–(c), 3.5. In Theorem B: the negative statements (so the threshold $s=\frac1p$, and $Q_\alpha$ for $\alpha\le\frac12$), and the weak form for $\frac1p<s<1$, $s<\frac dp$ (so $Q_\alpha$ for $\alpha>\frac12$); for $B^{1/p}_{p,q}$, $p>1$, $q\le1$; for $F^1_{1,q}$ with $q>2$; and for $s=1<\frac dp$, $p>1$, with $q>2$ ($F$ scale) or $q>\min(p,2)$ ($B$ scale). [For $s>1$, for $B^1_{1,q}$ with $q\le1$, for $F^1_{1,q}$ with $q\le2$, and for $s=1$, $p>1$ and the other $q$ (among them the Morrey–Sobolev spaces), $(-\Delta)^{1/2}F$ is in the Morrey space $M^d$, and the weak form is Theorem 2.5 of Cohen–DeVore–Tadmor.] In Theorem C: only the strong form. [(ii)$\Leftrightarrow$(iii): Cianchi–Pick 1998; (iii)$\Rightarrow$(i): Cohen–DeVore–Tadmor.] Theorem D for $s<\frac dp$, for $\dot F^{d/p}_{p,q}$ with $q\in\{1,\infty\}$, and for $\dot W^1E$, $E\ne L^d$. [$\dot B^{d/p}_{p,q}$, $1<q\le\infty$, is known: Curcă; $q=1$ is trivial.] Theorem E (without Riesz invariance: Zhang). The cut-offs of 6.4 are those of Bousquet–Russ–Wang–Yung, (3.3)–(3.5) and Lemma 4.9; new is that one product is enough, with the bound $|G_k|+\frac14S_k\le1$, and that they give the range $s>\frac1p$ in the Morrey-type scale.
```

*For version 4 and 4b* the old text of the last line is (l. 927 in version 4, l. 971 in version 4b): `$q\in\{1,\infty\}$, and for $\dot W^1E$; Theorems E and F. The activity cut-offs of 6.4 replace the condition $\frac1{\min(p,q)}<s$, which the plain construction needs, by $\frac1p<s$.` In the new text put after "Theorem E (without Riesz
invariance: Zhang).": `Theorem F with its Corollary, and Theorem G. [Classical in them: functions in $B^{1/p}_{p,1}$ have traces in $L^p$ on hyperplanes; the contrast between square function and variation of a martingale.]`

**F2. Curcă, l. 770 (Section 9).** Old: `* E. Curcă, arXiv:2604.23158, Theorem 2: real interpolation of spaces with the strong property.` Keep it, and add to
the refereed part:

```text
* E. Curcă, *Some Bourgain–Brezis type solutions via complex interpolation*, Ann. Sc. Norm. Super. Pisa Cl. Sci. (2025), DOI 10.2422/2036-2145.202304_002, Theorem 3: the strong form for $\dot B^{d/p}_{p,q}$, $1<p,q<\infty$. The case $q=\infty$ is stated in his thesis (Lyon 2020, HAL tel-04798064), Theorem 5.42 in Remark 5.41(1), without a written proof.
```

**F3. After Theorem D, l. 529.** Old: `strong form (see 6.6 for the norm); all $\dot B^{d/p}_{p,q}$ with $1<p<\infty$, $1\le q\le\infty$, have the strong form, also for $q=\infty$.` Add
at the end: `(Known for $1<q\le\infty$: Curcă, see Section 9; for $q=1$ it is trivial, because $\dot B^{d/p}_{p,1}\subset L^\infty$.)` (In version 4 and later: "see Section 10".)

**F4. 6.4, l. 624-625.** Old:

```text
The idea: the products need the factors $1-\omega_k$ only at those $k$ where $\omega_k$ is not
small compared with the earlier ones, and for these $k$ the $\ell^q$ norm is controlled by the supremum.
```

Add after it: `This idea is from Bousquet–Russ–Wang–Yung (the functions $U_j=(1-\zeta_j)\omega_j$ in (3.3)–(3.5), and Lemma 4.9 there). They split $f=g+h$ and use a second product for the scales where $\omega_k$ is small; here one product is enough.`

**F5. Theorem C.** Add at l. 504, after `(ii)$\Rightarrow$(iii).`: `(Known on cubes: A. Cianchi, L. Pick, Ark. Mat. 36 (1998) 317–340, Theorem 3.1(ii).)` Add at the end
of the item "Theorem C" in Section 0 (l. 58-59): `(The equivalences are known: Cianchi–Pick and Cohen–DeVore–Tadmor. New is the strong form.)` Add to
Consequence 2 (Orlicz): `(Also in Cianchi–Pick.)` Add the paper to Section 9, refereed part.

**F6. 3.2(iii), l. 291-292, and Liu-Xiao, l. 769.** Old (l. 291-292):

```text
In particular $\mathcal W\ne BMO$. (Liu–Xiao, after their Theorem 4.4, call it uncertain whether the inclusion
$\mathcal W\subset BMO$ is strict for $d\ge2$.)
```

New:

```text
In particular $\mathcal W\ne BMO$. This is known: A. Uchiyama, Acta Math. 148 (1982) 215–241, Theorem 1 and Remark 1.2 (after S. Janson, Math. Scand. 41 (1977) 140–152, who uses the same averaging); it also follows from Proposition 1.2 and Van Schaftingen 2006, Proposition 5.1. (Liu–Xiao, in their Introduction after (1.10), call it uncertain whether the inclusion $\mathcal W\subset BMO$ is strict for $d\ge2$.)
```

Old (l. 769): `They leave open whether $\mathcal W\ne BMO$; 3.2 answers this (and 5.1 of Van Schaftingen's paper is close to it).` New: `They call it uncertain whether $\mathcal W\ne BMO$; this was known, see 3.2(iii).`
Move Liu-Xiao to the refereed part: Appl. Comput. Harmon. Anal. 51 (2021) 17-55.

**F7. Proposition 3.1.** Add after the proof: `(For the spaces $D_k$ this is Theorem 3.2 of Van Schaftingen 2006; the averaging is also in Janson 1977.)`

**F8. Credit for Theorem A and 2.4(a).** l. 143-145, old:

```text
The reduction to sets is known for distributions
$T=\operatorname{div}Y$ that are measures (Phuc–Torres, Theorem 4.4 there and the introduction) and for locally integrable $T$ (Cohen–DeVore–Tadmor,
(2.2)).
```

New: the same text, with `(Phuc–Torres, Indiana Univ. Math. J. 57 (2008) 1573–1597, Theorem 3.5, and Phuc–Torres 2017, Theorem 4.4 and the introduction)` as first
bracket. l. 246-247, old: `Meyer for $d=2$; Cohen–DeVore–Tadmor, Theorem 2.5 and Remark 2.7.` New: `Meyers–Ziemer, Amer. J. Math. 99 (1977), Theorem 4.7; Phuc–Torres 2008, Theorem 3.3; Meyer for $d=2$; Cohen–DeVore–Tadmor, Theorem 2.5 and Remark 2.7.`

**F9. 4.7, item 3, l. 489.** After `with Schwartz functions $\varphi^{(m)}$).` add: `(For $p>1$ this also follows from Cohen–DeVore–Tadmor, Theorem 2.5, because the Riesz transforms are bounded on the Morrey spaces with $p>1$.)`

**F10. 4.2.** Add after Lemma 4.1: `(Maximal cubes of this kind also give the dyadic boxing inequality: D. Spector, C. B. Stockdale, D. Stolyarov, arXiv:2505.02053, Lemma 1.14.)`

**F11. Section 7.** l. 722-724, old:

```text
But the Riesz transforms are not bounded
on this $X$, so it is outside the question of Bourgain and Brezis on the strong form.
```

New: `But this $X$ is not invariant under the Riesz transforms: if $h\in H^{1/2}(\mathbb T)$ is unbounded with bounded conjugate function $\tilde h$, then $h(x_1)\in X$ and $\tilde h(x_1)\notin\mathcal W$. So it is outside the question of Bourgain and Brezis on the strong form.` Add to the
Remarks: `(iv) The space $X$ is not invariant under rotations; it is generated by one function. Also $X\subset\dot W^1L^{d,\infty}$.`

**F12. Section 8, l. 742.** Old:

```text
So the question of Bourgain and Brezis is answered for the weak form in all scales of spaces named above, and for the strong form in most of them; a characterisation of *all* spaces $X$ with the strong form is not given. For the weak form, Theorem A is the general answer, but it is a reformulation.
```

New:

```text
So for the scales named above it is decided which spaces have the weak form, and for most of them also which have the strong form. This is partial progress on the question of Bourgain and Brezis: a characterisation of *all* spaces $X$ is not given, neither for the weak form nor for the strong form. Theorem A is a criterion for single functions, known in substance; it is a reformulation and not a condition on $X$.
```

**F13. Small corrections.** l. 286: `$\|\psi(2^jx_1)\|_{\mathcal W}=\|R_1\psi\|_\infty$` → `$\|\psi(2^jx_1)\|_{\mathcal W}\le\|R_1\psi\|_\infty$` (the norm is modulo constants). l. 753:
`quoted as Theorem 3.3 in arXiv:2110.12480` → `quoted as Theorem 1 in arXiv:2110.12480 (Theorem 3.3 of Pełczyński–Wojciechowski, Studia Math. 107 (1993) 61–100)`.

*For version 4 and 4b* (l. 892 in version 4, l. 936 in version 4b) the old text of F12 is

```text
So the question of Bourgain and Brezis is answered, for both forms, in all scales of spaces named above. For *all* spaces $X$: Theorem A is the general answer for the weak form, but it is a reformulation; for the strong form there is no general criterion.
```

New:

```text
So for the spaces of these scales that lie between $\dot W^{1,d}$ and $BMO$ (with $1\le q\le\infty$) it is decided which have the weak form and which have the strong form. This is partial progress on the question of Bourgain and Brezis: a characterisation of *all* spaces $X$ is not given, neither for the weak form nor for the strong form. Theorem A is a criterion for single functions, known in substance; it is a reformulation and not a condition on $X$.
```

Also in "Not done here", item 1 (l. 886 in version 4, l. 930 in version 4b), old: `This is the part of the question that remains open.` New: `This part of the question remains open. For the weak form a condition on $X$ itself, and not on each $F\in X$, is also not given.`

**F14 (new, for version 4 and later). 8, "Idea", l. 742-743.** Old (end of the paragraph): `(Behind this is the fact that for the martingale of a bounded function the square function is controlled, but not the variation.)`
Add after it: `A measure on a hyperplane with a multiscale density is also the test object of C. Zhang, arXiv:2610.35882, Section 2; there the density is a lacunary sum, the space is $H^{1/2}$, and variation is also compared with a square function. New here are the positive density with small relative steps, the trace property (T), and Riesz-invariant spaces.`

## 8. Optional suggestions

- **S1. Proposition 2.1 answers a question of Van Schaftingen.** VS (Introduction and Section 6.2) asks whether in the norm of D_1 the boundaries of
  domains can be replaced by spheres, and in the norm of D_{d−1} the closed curves by circles. The answer is no, by the functions
  F = h(x_1). *Circles:* parametrize a circle of radius r as x_0+r(a cosθ+b sinθ) with b ⟂ e_1 and α = a·e_1. The component of ∮F dγ along a
  is 0 by symmetry. The component along b is 2r∫_{−1}^1h(c+rατ)τ(1−τ²)^{−1/2}dτ, and τ(1−τ²)^{−1/2} is in L^{3/2} with integral 0, so it is
  ≤ Cr‖h‖_*. *Spheres:* step 12. *But* long thin rectangles (or boxes [a,b]×[0,L]^{d−1}) show that the norms of F in D_{d−1} and in D_1 are ≥ c·osc(h). Take h
  continuous with ‖h‖_* ≤ 1 and large oscillation. I found no answer to this question in the literature. It would be a good addition
  to Section 2.
- **S2.** The boxing proof (4.1, 4.2 above) could replace 4.2-4.3 of the file. Then the packing lemma is needed only for F^1_{1,∞}.
- **S3.** Theorem D gives a Fefferman-Stein decomposition of Q_α without the term f_0 for α > 1/2. This is related to Remark 5.11(2) of Qian-Li-Yang.
- **S4.** Say in Section 0 that Theorem E needs only CDT, Theorem 2.2, for the weak form (4.5 above). This makes it independent of Theorem B.
- **S5. The constant in Theorem D must blow up at s = 1/p.** (A remark of mine. Nobody has checked it. It needs its own gate if you use it.) Let s = 1/p+δ, 1 < p < ∞, 1 ≤ q ≤ ∞, and let C_0(δ) be
  the best constant in ‖Y‖_∞+‖Y‖_X ≤ C_0‖F‖_X for X = B^s_{p,q}. Then C_0(δ) ≥ cδ^{−1/2} for small δ. For q ≥ 2 this follows from the weak form alone: full plates over [0,1] in 1/δ generations, with the
  factor δ^{1/q}, give ≥ cδ^{−1+1/q}. It is of interest for q < 2, and for q = 1 the weak form has a constant that does not depend on δ. *Proof:* take 4.8 with a fixed N ≥ C. (a) The moment bounds hold with an extra
  factor 1+O(ε²/N) per step. (b) The oscillation bound holds without a remainder, because cos(N^kx)w_{k−1} has only frequencies ≥ N^k/2, and w_{k−1}(y)/w_{k−1}(x) ≤ C(1+N^k|x−y|)^{1/2}. (c) Let F_k
  be the plate of generation k over the intervals on which w_k ≥ δ_0max w_{k_b} at some point, the maximum over the block ends k_b ≤ k, and F̃ = m_0^{−1/q}Σ_{k≤n}F_k. The weight (2^jr)^δ costs at most
  C2^{δ(k−k_r)log₂N}, and the decay e^{−cε²(k−k_r)/p} pays for it if ε² = C_Nδ. So ‖F̃‖_X ≤ C. (d) ∫F̃w ≥ c𝒫 with 𝒫 = m_0^{−1/q}n. (e) Hölder's inequality in the m_0 generations of a block gives
  |∫Gb_1|+|∫Gb_d| ≤ C‖S_0G‖_{C^1}+C(1+ε𝒫)‖G‖_X. So c𝒫 ≤ C(1+C_0)(1+ε𝒫) for all n. Let n → ∞: C_0+1 ≥ c/ε.
- **S6.** The proof with Riesz products is shorter than 8.2-8.6: for p > 1 see 4.8, for all p ≥ 1 and for F^1_{1,q} see Section 6 of the paper. (An earlier version of this
  audit said that the walk of 8.2 is needed for p = 1. That was wrong.) For Theorem G at s = 1/p the walk, or 4.8, is still used.

## 9. Public sentences

**Accepted public sentence** (with Theorem F; version 4 and later)

> Partial progress, not a characterization. For the critical Besov and Triebel-Lizorkin spaces with Morrey norms B^s_{p,q}, F^s_{p,q}
> (1 ≤ p < ∞, 1 ≤ q ≤ ∞) that contain W^{1,d} the question is decided: every F in X is a sum of R_jY_j with Y_j ∈ L^∞ ∩ X if and only if s > 1/p;
> with Y_j ∈ L^∞ only, if and only if s > 1/p, or X = B^{1/p}_{p,1} (1 < p < ∞), or X = F^1_{1,q}. So Q_α(R^d) has both properties if and only if
> α > 1/2, and B^{1/p}_{p,1} (1 < p < ∞) is a Riesz-invariant space with the weak property and without the strong one. (AI-generated and
> AI-audited, not checked by a human. For the classical critical spaces, s = d/p, most of this was known.)

If only version 3 is used (without Theorem F), then the last part must be: "for 1 < p < ∞, 1 ≤ q ≤ ∞ and s > 1/p the Y_j can be taken in the same
space; and there is a Riesz-invariant Banach space between W^{1,d} and BMO that has the weak form but not the strong form".

**Sentences that must not be used**

- "P168 is solved", "the spaces X are characterized", "the question of Bourgain and Brezis is answered".
- "The criterion of Theorem A is new."
- "The first space with the weak form and without the strong form" (without "Riesz-invariant" and without Zhang's preprint).
- "𝒲 ≠ BMO is new", "this settles a question of Liu and Xiao".
- "The strong form for Ḃ^{d/p}_{p,q}, q > p, or q = ∞, is new."
- "Ẇ^1E ⊂ BMO if and only if E ⊂ L^{d,∞} is new."
- "The weak form for Morrey-Sobolev spaces or for the classical critical spaces is new."
- "The weak form and the strong form are equivalent in all these scales." This is false (Theorem F).
- "The two forms are decided for all p and q." (Not decided: strong form for p = 1, s > 1, and for q < 1, s > 1/p.)
- "The activity cut-offs are a new idea."
- "The snowflake example was verified numerically" (the numbers are only compatible with it).

**Suggested text for the sheet, "Our progress"**

> AI-generated and AI-audited, unrefereed. *Weak form:* decided for the critical spaces B^s_{p,q}, F^s_{p,q} with Morrey norms (1 ≤ p < ∞, 0 < q ≤ ∞,
> 0 ≤ s ≤ d/p). It holds for s > 1/p, fails for s < 1/p, and for s = 1/p it holds exactly for B^{1/p}_{p,q} with q ≤ 1 and for F^1_{1,q}. Example: Q_α(R^d) has
> it if and only if α > 1/2. *Strong form:* for 1 ≤ p < ∞, 1 ≤ q ≤ ∞ and W^{1,d} ⊂ X it holds if and only if s > 1/p. It also holds for Ẇ^1E, E
> rearrangement-invariant with Boyd indices in (0,1) and E ⊂ L^{d,∞}. *The strong form is not inherited from the weak form:* for example it fails for
> B^{1/p}_{p,1}, 1 < p < ∞, and for F^1_{1,2}. For s = d/p, and for the weak form of Ẇ^1E, most cases were known (Bourgain-Brezis,
> Bousquet-Mironescu-Russ, Bousquet-Russ-Wang-Yung, Curcă, Van Schaftingen, Cohen-DeVore-Tadmor, Cianchi-Pick).

*What remains:* a condition on a general X, for both forms. The status "PARTIALLY SOLVED" is right.
The remark "ours, unaudited" on the sheet (F(x) = h(x_1), h continuous with unbounded conjugate function) is now audited: it is right, and known in substance
(Janson, Uchiyama).

## 10. Verdict and versions

**Version 5: VALID, no open fix.** Theorems A, A′, B, C, D, E, F, G and the Corollary are VALID as stated there. The fixes F1-F14 concerned novelty, credit and wording; they are entered. The verdict on the paper is in Section 13.

| Version | SHA-256 (start) | Time | What changed |
|---|---|---|---|
| 1 | `1582a094` | 12:00 | First version that I read |
| 2 | `2540d4cd` | 12:10 | Torus statement of Theorem A corrected (the version with connected boundary was false there: F = cos x_1); Proposition 1.2 added; (4) for 0 < τ ≤ 2; one item of 4.7 removed; Sections 8 and 9 rewritten |
| **3** | `db97b9cd` | 12:31 | Theorem D for F^s_{p,q} extended to 1 ≤ q ≤ ∞ and all s > 1/p; new Section 6.4; (N1) for q = 1 |
| 4 | `6dcd1063` | 12:53 | New Section 8, Theorem F and Corollary; old Sections 8, 9 are now 9, 10; the section "What is complete" rewritten. No other change |
| 4b | `fdd8aec6` | 13:03 | New 8.8, Theorem G. No other change |
| **5** | `328102ed` | 13:20 | Fixes F1-F14 entered; Theorem G named in Section 0; more sources. No theorem and no proof changed |

I compared the versions with diff and checked every changed line. **I certify version 5** (Theorems A-G with all proofs, and the text on novelty and credit). The proofs are those of version 3 (Theorems A-E) and
of version 4b (Theorems F and G).

Line numbers in this report are those of version 3, except in 3.8, 3.9 and F14 (version 4b). From version 3 to 4b: lines up to 59 are the same, lines 63 to 727 are +1, and lines from 740 on are +194 (+150 in version 4).

## 11. What I did not check

- (Settled at 14:55 UTC: Uchiyama's Theorem 1 and Remark 1.2 in the original, pp. 217-218, in the copy of the Tsinghua archive. Theorem 1: if the 2×m matrix with the rows (θ_j(ξ))_j and (θ_j(−ξ))_j has rank 2 for
  every unit vector ξ, then each f ∈ BMO with compact support is a sum ΣK_jg_j with bounded g_j. Remark 1.2: Janson's argument shows that the condition is necessary. For R_1, ..., R_d without the identity the rank is 1. So the citation in F6 is right.)
- Jones 1990 (both theorems) in the original; I read the statements in Schul and in Krandel. Meyer's book. Meyers-Ziemer 1977 (via Phuc-Torres). Mironescu 2010
  (only the abstract and the first page). Zhuo-Sickel-Yang-Yuan 2017. The books that the paper cites (Stein 1993, Bennett-Sharpley, Evans-Gariepy): I know the quoted facts, but I did not look up the section numbers.
- Curcă's Theorem 5.42 has no written proof in the thesis. I checked only that it is stated.
- The proofs of the cited theorems (CDT, BRWY, Jones, Boyd, Fefferman-Stein, Carleson, closed range theorem). I checked that their hypotheses hold.
- The blind reconstruction (BLIND.md). I have not opened it. What I know about it is what the coordinator wrote to me, what SHEET-TEXT.md and NOTE.md say about its range, and the proofs that the paper took from it (Sections 3, 4, 6 and
  Step 4 of Lemma 13). These proofs I checked line by line in the paper.
- My own proofs 4.1-4.10 and S5 have no second check, except where they agree with the author's.
- A complete search of all papers that cite Bourgain-Brezis 2003. No human has checked this audit.

## 12. Version 5 of CONSTRUCTOR.md

**VALID. No fix is open.** I compared versions 4b and 5 with diff and read every changed line. No theorem and no proof changed. A script confirmed that each new text of
Section 7 is there word for word.

| Fix | Line in version 5 | Fix | Line in version 5 |
|---|---|---|---|
| F1 | 975-979 | F8 | 146, 249 |
| F2 | 952-957 | F9 | 491 |
| F3 | 531 | F10 | 414 |
| F4 | 627 | F11 | 722, 725-726 |
| F5 | 59, 506, 515 | F12 | 931, 937 |
| F6 | 293-294, 952-957 | F13 | 288, 948 |
| F7 | 279 | F14 | 744 |

Text that I did not ask for, all right: l. 64 and l. 926 (Theorem G is named in Section 0 and in "Strong form"); l. 515 (Cianchi-Pick, Theorem 6.4(i), for Orlicz spaces; they credit A. Fiorenza for this);
l. 952-957 (Janson, p. 150); l. 970 (Zhang; Spector-Stockdale-Stolyarov). The author says honestly which sources he could not read. One of them, Uchiyama 1982, I have now read in the original (Section 11).

## 13. Paper

File: `papers/p168-bounded-riesz-decompositions.tex`, version of 14:04 UTC, SHA-256 `37168841f4aa14d62ed64995d535a3be9e979bb17968e13cf83add762c2c7a3e`.
Numbers of theorems, lemmas and equations are those of the paper.

### 13.1 Verdict

**VALID WITH MINOR FIXES.** I read the complete source line by line and derived every step myself; I did this three times for Sections 2 to 6. I found no mathematical error and no gap.
Theorems 1, 3, 4, 20 and Corollary 2 are **VALID as stated**. The changes R1-R7 (13.3) concern credit and wording. With R1-R7 I certify the paper.

What was new for me: the proofs for B^s_{p,q} in Sections 3, 4, 6 and Step 4 of Lemma 13 come from the blind text. The treatment of F^1_{1,q} in Sections 3 and 6, the extension of Section 6 to all p, and in Section 5
the exponent ρ < p with one proof for all cases are new in the paper. I attacked these parts first.

### 13.2 Steps

All steps are **OK**. I write what I derived.

- **P1. Lemma 5 (duality).** R_i|D| = ∂_i gives ⟨F,|D|u⟩ = −∫Y·∇u. The functional is well defined on gradients (∇u = 0 gives u = 0 in S_0). Hahn-Banach with the Euclidean length gives |Y| ≤ A. |D|S_0 = S_0, so F = ΣR_iY_i
  modulo constants.
- **P2. (2.5), Lemma 6(a)-(c).** The integral of N_(j) over the cube r(m+[0,1)^d) is ≤ C(1+|m|)^{−4d−4} because 2^jr ≥ 1. (a) The powers of 2^j cancel: d/p − s − (d/p−s) = 0. (b) Atoms: low scales give 2^jr, high scales (2^jr)^{−s}; this needs s > 0.
  Completeness: BMO is complete, and Fatou.
- **P3. Lemma 6(d).** Hölder for p ≤ d, Bernstein for p > d; both give the factor (2^jr)^{s−min(1,d/p)}. (2.7) uses only ℓ^q ⊂ ℓ² for q ≥ 2, so it is right that Theorem 3 uses it for all q ≥ 2. For p = 1 < s: φ = 1 on the unit sphere, and this is its
  maximum, so φ−1 vanishes there to second order, and ‖Δ_nF_n−F_n‖_1 is small against ‖F_n‖_1 ~ 2^{−n}. The norm is ≥ c2^{n(s−1)}.
- **P4. Lemma 7.** (1+2^j|x−y|) has the exponent −4d−2+(2d+1) = −2d−1. The tail is ((2^jr)^{−d−1})² = (2^jr)^{−2d−2}, and its sum with 2^{js} converges because s ≤ d. The maximal function acts on L^{2p}(ℓ^{2q}), so p = 1 and q = ∞ are allowed.
  (b) with L = R_iκ shows that R_i is bounded on X.
- **P5. Prop. 8, Steps 1-2.** ϑ̂ ≥ cos(1/2) > 0 for |ξ| ≤ 2, so Ψ is in S_0. ∫Φ = 0 allows the layer cake formula for u of both signs. 3τ ∈ Z^d makes the shifted grids nested: 2·(±τ)−(∓τ) = ±3τ. A ball of radius 2^{−j} has diameter 2·2^{−j} ≤ (8/3)·2^{−j},
  so it lies in a cube of side 2^{3−j}. The relative isoperimetric inequality in Q gives (3.3).
- **P6. Step 3 (packing).** Maximal cubes exist because θ(Q) ≤ Per(E)ℓ(Q)^{1−d}. For Q ⊂ K in the same class, 2^kΣℓ(Q)^{d−1} ≤ μ(K) < 2^{k+1}ℓ(K)^{d−1}; one more factor ℓ(Q) = 2^{−i}ℓ(K) gives (3.6). The sum Σ_k2^{−k}min(1,2^{(k+1)d/(d−1)}) converges: like 2^{−k} for
  k → ∞ and like 2^{k/(d−1)} for k → −∞.
- **P7. Steps 4 and 5.** B^{1/p}_{p,1}: 2^j|U_j|^{1−1/p} ≤ C2^{j/p}ℓ(P)^{(d−1)(1−1/p)}, and the powers of ℓ(P) add up to d−1. F^1_{1,∞}: in each class 𝒞_n the cubes in a maximal cube K have total measure ≤ Σ_i2·2^{−i}|K| = 4|K|; then Σα_Q ≤ 8Σ_n2^n|{V ≥ 2^n}| ≤ 16∫V.
  V ≤ C sup_l2^lf_l^* and Lemma 7(a) with p = 1, q = ∞. This is shorter than the packing lemma of CONSTRUCTOR.md, and it is right.
- **P8. Prop. 9.** h(2^j·) has frequencies in [2^j,2^{j+1}], so Δ_k sees only j = k−1, k. (4.2) is (2^kr)^{s−1/p}A_k. For s < 1/p the partial sums are Cauchy because A_k → 0. For s = 1/p: (A_k) ∈ ℓ^q for q > 1. For F^{1/p}_{p,1}, p > 1: at |x_d| ~ 2^{−n} the exponent for
  k > n is 1/p−2 ≤ −1/p; then ∫_B ≤ Cr^{d−1}‖A‖_{ℓ^p}^p. Step 2: ∫|D|u dx′ = −Hv′, H antisymmetric, H² = −1. g(t) ≥ log n − C at t ~ 2^{−n}. All cases of the "only if" part of Theorem 1(a) are covered, also s = 0.
- **P9. Lemma 11.** Boyd with P_0 = 1 for the square function and for its dual. The difference ∂_iF−v_i has its spectrum in {0}, so it is a polynomial. It is 0, because the means over balls of radius R tend to 0 (R^{−1}‖F‖_* and R^{−1}‖v_i‖_{L^{d,∞}}).
- **P10. Lemma 12(a).** Values j with 2^{−j−n} > r occur only for n < 0; they give Σ_{1≤2^jr<2^{−n}}2^{js}r^s ≤ C2^{−ns}, because s > 0. The other j: (2.5) in the B scale; the vector-valued maximal inequality in the F scale, and for q = 1 duality with M on L^{p′}, p > 1.
  Far part: (2^jr)^{d−4d−4}.
- **P11. Lemma 12(b).** At most 2σ+1 values of k have 1 ≤ 2^kr ≤ 2^{2σ}. For larger k: 2^{k−σ}r ≥ (2^kr)^{1/2} and r^dK_k(y) ≤ λ^{−M}(2^kr)^{d−M/2}; M = 2dρ > 2d. In the B scale M/ρ = 2d > d makes the sum over m finite. In the F scale
  (1+|x|²)^d ≥ Π(1+x_i²) gives K_k∗h ≤ C2^σM_1···M_dh, and p/ρ > 1. The supremum over k is enough later, so no condition on q is needed. This is the point of the new choice ρ < p.
- **P12. Lemma 13, Steps 1-3.** ω_k is smooth and positive (or 0 everywhere), and a derivative in x_1 gains 2^{−σ}. (5.7): if ω_k ≥ εP_k then the bound is 1−ω_k(3/4−P_k/2) ≤ 1; if ω_k < εP_k then (5/4)ε−(1/4)(1−2^{−s/2}) = 0 with ε = (1−2^{−s/2})/5. P_k ≤ η/(2^{s/2}−1).
  (5.8) by induction on the order m, up to order 2d+1; this order is needed in Step 4. (5.10): ∂_1 falls on ω̄_k (gain 2^{−σ}) or on G_k (gain η ≤ 2^{−σ}).
- **P13. Steps 4-6.** k ≤ j: 2d derivatives and ∂_1 give 2^{−σ}2^{(2d+1)(k−j)}. k > j: min(1,2^{n−σ}). Σγ_n2^{−ns} ≤ C(1+σ)2^{−σmin(1,s)} for s < 1, s = 1 and s > 1; s ≤ d < 2d makes the sums over n ≤ 0 finite. (5.14): the largest active scale k_* dominates, because
  P_{k_*} ≥ 2^{−(k_*−l)s/2}ω_l; the terms with l < k_* are a geometric series with ratio 2^{−s/2}. So ℓ^1 ≤ C·ℓ^∞, and this gives the F scale for every q. Total factor C(1+σ)²2^{−σθ}, θ = min(1,s)−1/ρ > 0. The limit J → ∞ uses only weak-* limits and Fatou, so q = ∞ is allowed.
- **P14. Prop. 10.** F = ΣR_if^i with f^i = −R_iF. For the index i only R_i(f^i−f̃^i) must be small, and the lemma gives this. The remainder halves; the series converges in L^∞ and in X.
- **P15. Section 6.1, Lemma 15.** The open mapping theorem. The averages over translations keep the bounds, and the weak-* limit is Γ-periodic (R_ih ∈ S_0 ⊂ L^1 passes the limit). For i ≥ 3 the integral of R_ih in x_i is 0. −R_1² = 1+R_2² gives F = Y_1+R_2(R_2Y_1−R_1Y_2−R_2F).
  This reduction is short and right: all of the "not small" part is in Y, and Y needs no regularity.
- **P16. Lemma 16.** (a) 2π·(12/11)·(8/7) = 7.834 ≤ 8; e^{2/3} = 1.948 ≤ 2; (13/11)^{k+1} ≤ (3/2)8^k for all k ≥ 0. (b) 3Σ_{l<L}8^l < 8^L. (c) At most 1+8^{m′+1}|I| periods cover I. (d) ∫_Iw_n = ∫_Iw_m(w_n/w_m) ≥ w_m(t)|I|/6, so w^* ≤ 6w^♯. Doob:
  the largest intervals with mean > λ give |{w^♯ > λ}| ≤ λ^{−1}∫_{w^♯>λ}w_n, so ∫w^♯ ≤ 1+∫w_n log w^♯; with a·log b ≤ a·log⁺a+b/e the constant is e/(e−1) ≤ 2. ∫w_nδcos(2π8^lt) = δ²/2 by (b).
- **P17. Lemma 17.** (a) ∫w_n = 1. (b) Step 1: the frequencies of w_l−w_{l−1} are ≥ 2π(6/7)8^l = 5.386·8^l > 2^{j+1} if 8^l > 2^j. So only w_{m(j)} remains, and 2^{−j}|w′_{m(j)}| ≤ 8δw_{m(j)}. This is where δ enters. Step 2: the exponent of r is
  2−d+(d−1)(1−1/p)+(d−1)/p = 1. For F^1_{1,q} the layers 2^{−j−1} ≤ y ≤ 2^{−j} are disjoint, and f_j^* moves the estimate from the hyperplane into its layer: exponent 4d+2−(4d+4) = −2. Step 3: Carleson's embedding for the tree of 8-adic intervals; each interval belongs to three values of j. No
  power of n is lost. So the bound is Cδ∫w^* ≤ Cδ(1+δ²n).
- **P18. Lemma 18.** (a) (6.4): for 2^kr_i ≥ 1 two derivatives fall on h_i, and |β_i″| ≤ Cr_i^{−2}; for 2^kr_i < 1 write b = b_1″. (6.5): the factor is 36·2 = 72. For r_i ≤ r the bound is 2^{−(i−i_0)/p}, for r_i > r it is (r/r_i)². Both sums are finite, also for p = 1. So
  ‖F‖_X ≤ C_2 without δ, J. F is bounded, so it is in BMO. (b) (1+x)^{1/2} ≤ 1+x/2−x²/8+x³/16 because the fourth derivative is negative; degree 3 is allowed in Lemma 16(b); the mean is 1−δ²/16; L ≥ 32δ^{−2} gives e^{−2(i−i′)}; Σ_{m≥1}(√2e^{−2})^m = 0.2367 < 1/4.
- **P19. Conclusion.** L ≤ 33δ^{−2}, so δ³n ≤ 33δJ and ¾J ≤ C_3(1+33δJ). First fix δ, then let J → ∞. C_3 does not depend on δ, J, n, ν: I followed each constant. So the contradiction is right.
- **P20. Theorems 1(b) and 3.** Prop. 10 for s > 1/p, p > 1. For s ≤ 1/p, (S) implies (W), and only B^{1/p}_{p,1} and F^1_{1,q} remain; Prop. 14 excludes them. For p = 1, s > 1 nothing is claimed about (S). W^{1,d} ⊂ B^{1/p}_{p,1} because 1/p < min(1,d/p) for 1 < p < ∞, d ≥ 2.
- **P21. Theorem 4, Lemma 19, Corollary 2.** (ii) ⇒ (iii): the radial F with |∇F| = f*(ω_d|x|^d) is in Ẇ^1E, also near 0; between |x| = r/2 and 3r/4 it falls by ≥ (r/4)f*(ω_dr^d). (iii) ⇒ (i): duality of L^{d,∞} and L^{d′,1}, coarea. Lemma 19: both directions, the far parts have the exponent
  −3d−4. The spaces in the corollary satisfy the conditions of Theorem 1.
- **P22. Section 8 (torus).** I checked each listed change: balls with radius > 1 cost 2^{is}, and this is absorbed; the top cube in Section 3; periodized f, g, F; Σ_i r_i² ≤ C in Lemma 18(b). ∫b = 0 gives mean value 0. The invariance under dilations is omitted, as it must be.

### 13.3 Required changes

None is mathematical. "Old" is verbatim and occurs exactly once in the source. I put all changes into a scratch copy: it compiles without a warning and has 22 pages (now 21).

**R1. List of new results, l. 136.** For BMO = F^0_{2,2} the failure of (W) is known; the paper says so itself in 1.4. Old:

```text
that property (W) fails below and at the exponent $s=1/p$; property (W) for
```

New:

```text
that property (W) fails below and at the exponent $s=1/p$ (for $\BMO=F^0_{2,2}$ this was known, see above); property (W) for
```

**R2. Curcă 2026, l. 126.** His Theorem 2 is not about classical critical spaces or forms. It is a result on (S) for new spaces, so it belongs to the question. Old:

```text
Several preprints of 2026 contain further results for classical critical spaces and for differential forms, see for example \cite{Ar26,Cu26,DDSWY26}.
```

New:

```text
Several preprints of 2026 contain further results for classical critical spaces and for differential forms, see for example \cite{Ar26,DDSWY26}. Curc\u{a} \cite[Theorem~2]{Cu26} considers the property $\operatorname{div}(L^\infty\cap X)=\operatorname{div}X$ for spaces $X$ on $\T^d$; for spaces on which the Riesz transforms are bounded it is the same as (S). Under mild assumptions on $X$ he shows that it passes from $X$ to the real interpolation spaces $(L^\infty,X)_{\theta,q}$, $0<\theta<1$, $1\le q<\infty$.
```

**R3. Uchiyama is missing, l. 128.** He has the general statement behind 𝒲 ≠ BMO. I read Theorem 1 and Remark 1.2 in the original (pp. 217-218). Old:

```text
We learned this argument from Janson \cite[proof of Theorem~5]{Ja77}.
```

New:

```text
We learned this argument from Janson \cite[proof of Theorem~5]{Ja77}. For families of smooth multipliers of degree $0$ Uchiyama \cite[Theorem~1 and Remark~1.2]{Uc82} has a rank condition on the symbols that is necessary and sufficient for such a decomposition of the functions in $\BMO$ with compact support. The symbols of $R_1,\dots,R_d$ are odd, so without the identity they do not satisfy it.
```

New entry in the references, before `\bibitem[VS06]{VS06}`:

```text
\bibitem[Uc82]{Uc82} A.~Uchiyama, \emph{A constructive proof of the Fefferman--Stein decomposition of BMO\textup{(}$\mathbf R^n$\textup{)}}, Acta Math. \textbf{148} (1982), 215--241.
```

**R4. Spector-Stockdale-Stolyarov, l. 139.** Their cubes are not "of this kind". They are chosen by the volume density of the set (|U∩R| ≥ ½|R|), not by the density of the boundary. Old:

```text
Maximal cubes of this kind also occur in the dyadic boxing inequality of Spector, Stockdale and Stolyarov \cite[Lemma~1.14]{SSS25}.
```

New:

```text
Disjoint dyadic cubes in which $\partial E$ has a large density also occur in the dyadic boxing inequality of Spector, Stockdale and Stolyarov \cite[Lemma~1.14]{SSS25}; there they are selected by the density of $E$ and not of $\partial E$.
```

**R5. Setting of the question, l. 70.** Bourgain and Brezis work on the torus. The reader must know this, because the title speaks of their question. Old:

```text
We work on $\R^d$. The torus is treated in Section~\ref{sec:torus}.
```

New:

```text
Bourgain and Brezis work on the torus $\T^d$. We work on $\R^d$, and we treat the torus in Section~\ref{sec:torus}, with the same results for the two scales.
```

**R6. A literature claim needs its reason, l. 128.** That CDT, Theorem 2.5, contains F^1_{1,q} for q ≤ 2 is not obvious (my proof: Section 4.10). Old:

```text
for $F^1_{1,q}$ with $q\le2$, and for some spaces with $s=1<p$
```

New:

```text
for $F^1_{1,q}$ with $q\le2$ (by the duality of tent spaces), and for some spaces with $s=1<p$
```

**R7. Provenance, l. 857.** The text must say who checked the new arguments, and which statements had only one check. Add after `and in Section~\ref{sec:strong} the exponent $\rho<p$ and the common proof for all cases.`:

```text
The first of the two agents then read the complete text of this paper, with these new arguments, and found no mathematical error. The statements on the spaces $F^s_{p,q}$ and $\dot W^1E$, the statements on the torus, and the failure of property (S) for $B^{1/p}_{p,1}$ with $p=1$ or $p>d$ were checked only by the first agent.
```

### 13.4 Optional

- **O1.** Spector-Stockdale-Stolyarov: Crossref now gives volume 28, no. 5, for the article.
- **O2.** Cohen-Dahmen-Daubechies-DeVore, Rev. Mat. Iberoam. 19 (2003), proof of Theorem 1.3, also sort dyadic cubes by the size of |Df|(Q) and use maximal cubes. A reference in 1.5 would be fair.
- **O3.** In Theorem 4, (W) is defined only for X ⊂ BMO. So (i) ⇒ (ii) is a part of the definition. This is cosmetic.

### 13.5 Sources that I compared with the text of the paper

All right, except for R1-R4: Bourgain-Brezis 2003 (the quotation, pp. 395-396, word for word); Bousquet-Mironescu-Russ, Theorem 1.1; Bousquet-Russ-Wang-Yung, Theorems 1.1, 1.2, and the split into two parts; Cohen-DeVore-Tadmor, Theorems 2.2, 2.5; Cianchi-Pick, Theorem 3.1(ii);
Curcă 2025, Theorems 3, 11; his thesis, Theorem 5.42; Curcă 2026, Theorem 2; Liu-Xiao, Theorem 4.4; Janson, proof of Theorem 5; Uchiyama (see R3); Maz'ya; Van Schaftingen 2006, 2010, and 2014, Theorem 12 and the text after Open Problem 3.2; Yang-Qian-Li, Theorem 5.10; Yang-Yuan, Proposition 1(v);
Spector-Stockdale-Stolyarov, Lemma 1.14; Zhang, Theorem 1.1 and Section 2; Arsénio; Dai et al. (AI-assisted, as the paper says). I also compared the bibliographic data. Of Mironescu 2010 I saw only the abstract and the first page.

**Novelty.** The list of new results in 1.4 agrees with F1 and with Section 6, with the change R1. "As far as we know" is the right wording.

### 13.6 Tests (`audit/paper_check.py`, one thread; tests, not proofs)

| What | Result |
|---|---|
| Constants of Lemmas 16 and 18 | All inequalities hold (numbers in P16-P18) |
| (3.6) on 291 random tree measures in the plane, exact integers | Quotient of the two sides ≤ 0.75 (claim ≤ 1) |
| Step 5 of Prop. 8, Σα_Q ≤ 16∫V, same measures, heavy-tailed random β_Q | Quotient Σα_Q/∫V ≤ 1.45 (claim ≤ 16) |
| (5.7), supremum of \|G_k\|+P_k/4 over all sequences ω (value iteration), s = 0.3, 0.5, 1, 2 | ≤ 0.63 (claim ≤ 1) |
| Lemma 18(b), δ = 1/12, L = 4608, J = 4 (18432 factors), exact sampling under w_n dt | ∫_{E_i}w_n = 1, 0.968, 0.966, 0.962 (claim ≥ 0.75) |
| Lemma 16(d): the mean of log w^* under w_n dt for m factors | 1.68, 4.93, 8.97, 16.96, 33.11 for δ²m = 4, 16, 32, 64, 128. This is δ²m/4 + 1, and ∫w^* ≤ 6(1+log 6+∫w_n log w^*) by P16. So ∫w^* grows at most linearly in δ²n, as claimed |

### 13.7 Label, sheet text, public sentence

- The label of the paper is fair. It says "We do not characterize these spaces in general" in the abstract, and Section 1.6 says what is open. The author line, the AI sentence in the abstract and the Provenance have the form of the other papers of this project.
- The accepted public sentence of Section 9 stays unchanged. The paper proves all of it.
- `SHEET-TEXT.md` (SHA-256 `c82c87bb...`) and `NOTE.md` (`77215395...`): I read both. They agree with this audit and with the list of forbidden sentences, except for two lines in (a) and (b) that I found only later (Section 15, S1 and S2). **Two corrections** in SHEET-TEXT.md, part (d), because the two lines there do not name all statements that passed the audit only:
  1. `project_status.yaml`. Old: `(the F scale and the torus passed the audit only)`. New: `(the F scale, the torus, and the missing strong form of B^{1/p}_{p,1} for p > d passed the audit only)`.
  2. `our_progress`. Old: `The F scale, the rearrangement-invariant spaces and the torus passed the audit only.` New: `The F scale, the rearrangement-invariant spaces, the torus, and the missing strong property of B^{1/p}_{p,1} for p > d passed the audit only.`
- With R1-R7 the paper has 22 pages. Then "21 pages" in SHEET-TEXT.md (Section 0, item 3, and part (a)) must be changed too.

## 14. Gates

*Audit* = this report. *Blind* = BLIND.md. I did not open BLIND.md. Its range is taken from the coordinator's message (13:05 UTC), from SHEET-TEXT.md and from NOTE.md. **The coordinator should compare the first table with the statement that was given to the blind agent.**

**Passed both gates**

| Statement (numbers of the paper) | Remark |
|---|---|
| Theorem 1(a) for B^s_{p,q}: (W) if and only if s > 1/p or (s,q) = (1/p,1) | 1 ≤ p < ∞, 1 ≤ q ≤ ∞, 0 ≤ s ≤ d/p |
| Theorem 1(b) for B^s_{p,q}: (S) if s > 1/p, 1 < p < ∞; no (S) where (W) fails | The proof in the paper is a new version of the author's proof. This version was read only by me |
| Corollary 2(i): Q_α has (W), and has (S), if and only if α > 1/2 | |
| Corollary 2(iii) for Ḃ^{d/p}_{p,q} | Known for 1 < q < ∞ |
| Theorem 3 for B^{1/p}_{p,1}, **1 < p ≤ d**: a Riesz-invariant space with (W) and without (S) | |

**Passed only the audit**

| Statement | Remark |
|---|---|
| Everything on F^s_{p,q}: Theorem 1, Theorem 3 for F^1_{1,q}, Corollary 2(ii), Corollary 2(iii) for Ḟ^{d/p}_{p,q} | For F^1_{1,q} there are two different proofs of (W) and of "no (S)" (CONSTRUCTOR.md and the paper). I checked both |
| No (S) for B^{1/p}_{p,1} with **p > d** or p = 1 | Two different proofs, both checked. For 1 < p < ∞ also my own proof 4.8 |
| Theorem 4 (Ẇ^1E) | (i) ⇔ (ii) ⇔ (iii) is known |
| Theorem 20 (torus) | |
| Not in the paper, only in CONSTRUCTOR.md: Theorems A, A′, E, G, the examples of Section 3, and Theorem B for q < 1 | Theorem A is known in substance |

So the accepted public sentence (Section 9) contains two parts that passed only the audit: everything on F^s_{p,q} (with F^1_{1,q}), and that B^{1/p}_{p,1} has no strong property for p > d. "AI-generated and AI-audited" in that sentence is right for all parts. "Blind reconstruction" may be said only for the first table.

## 15. Final comparison (22 December 2026, 15:20-15:40 UTC)

**Update, 16:05 UTC: S5, R8 entered. Everything agrees, and no change is open. The final paper is VALID and certified in this version.** The text below the next two lines is from 15:40 UTC.
Paper: .tex `68d51944...` is byte for byte `audit/p168_paper_v1.tex` plus R1-R8 (copy: `audit/p168_paper_final.tex`); .pdf `5b0e0350...` is built from it, 22 pages, no warning.
Sheet: `problem.tex` `65b90ac6...`, `problem.pdf` `77392fef...` (built from it, 5 pages) and `SHEET-TEXT.md` `d9fb322f...`: the only change since 15:40 UTC is S5. `NOTE.md` `fe1b841d...`: only the exception in l. 15 is new.

**The final paper is VALID and certified.** One small change is recommended (R8), in two sentences on an open case.
**The sheet is right after the changes S1-S4.** They were entered at 15:36 UTC, while I was finishing this section. One small change is still open (S5, the same point as R8). No theorem, no label and no public sentence changes.

| File | SHA-256 | Result |
|---|---|---|
| `papers/p168-bounded-riesz-decompositions.tex` | `76733c34...` | Byte for byte equal to `audit/p168_paper_v1.tex` plus R1-R7 of 13.3. Nothing else differs |
| `papers/p168-bounded-riesz-decompositions.pdf` | `cb44da65...` | Built from this .tex: my own build is the same file, except for the two dates and the file ID. 22 pages, no warning |
| `SHEET-TEXT.md` | read: `cec714c0...`, now: `4ceb1405...` | Both corrections of 13.7 are entered, with "and for p = 1" added. This agrees with Section 14. "22 pages" is right. The new version differs from the one I read only by S1-S4 and the optional change |
| `problems/p168-*/problem.tex` | read: `ec4fe066...`, now: `7db95768...` | "Evidence", "What remains" and "Our progress" are word for word the parts (b), (c), (a) of SHEET-TEXT.md, before and after the change. `problem.pdf` (5 pages) has the text of the new version |
| `project_status.yaml`, `problems.yaml`, `recorded_results.yaml`, `README.md`, `scripts/target_pages.py` | | The texts for P168 agree with part (d) |

Script for the first four rows: `audit/final_compare.py`, output `audit/final_compare.out`. I also read R1-R7 once more in their places in the PDF.

**Hostile reading of the three sections of the sheet.** I compared each sentence with the paper, with Section 14 and with the sources. The definitions, the theorems, the examples, the list of new results and the paragraph on the gates are right. The exceptions are in this table. I had missed S1-S5 in 13.7, and R8 in 13.3.

| Point | Place on the sheet | Reason | State |
|---|---|---|---|
| **S1**, required | "Evidence", item 5: "Weak form, constructive proofs: A. Cohen, R. DeVore, E. Tadmor" | Wrong. Their Theorems 2.2 and 2.5 are in the section "Theory". The proof is duality and a test on sets of finite perimeter, (2.2) there, with the isoperimetric inequality and with the boxing inequality. A construction for general data in L^{d,∞} is left open in their paper (end of 3.3) | entered |
| **S2**, required | "What was known": the weak form in Theorem 3 was credited only to Cohen, DeVore and Tadmor | For Ẇ^1L^{d,∞}, and so for all Ẇ^1E in BMO, it was known in a dual form: see the survey of Van Schaftingen, the text after Open Problem 3.2, and his paper of 2010. Item 4 of "Evidence" and the paper (1.4) say so | entered |
| **S3**, recommended | "Evidence", item 3 | Liu and Xiao write in their abstract that their space "is indeed a solution to Bourgain-Brezis' problem". The paper reports this, the sheet did not | entered |
| **S4**, recommended | "Our progress", notation | The strong form was asked only for spaces X on which the Riesz transforms are bounded. All spaces of the two scales have this property (paper, after Lemma 7), but the sheet did not say it for Theorem 1(b) | entered |
| Optional | "What remains": "In the literature there is no characterization" | Nobody has searched all papers that cite Bourgain-Brezis. Better: "We know of no characterization" | entered |
| **S5**, recommended | "What stays open": the strong form for p = 1, s > 1 | See below | **open** |

**S5 and R8. Trivial cases in the open part.** The sheet and the paper say that the strong form is not known for p = 1, s > 1. For s = d this is not right for F^d_{1,q}, 1 ≤ q ≤ ∞, and for B^d_{1,1}. These spaces are contained in L^∞, and so Y_j = −R_jF is a solution. An example for d = 2 is the space of all F with second derivatives in the Hardy space H^1. The paper itself says this for B^{d/p}_{p,1} (1.4, on property (S)).
Proof of the inclusion for F^d_{1,∞}, which contains the other spaces: let f_j = Δ_jF, and let f_j^* be as in Lemma 7 of the paper. Then g = sup_j 2^{jd}f_j^* is in L^1. On a ball of radius 2^{−j} we have g ≥ c2^{jd}‖f_j‖_∞. So the decreasing rearrangement g* satisfies ‖f_j‖_∞ ≤ C2^{−jd}g*(c2^{−jd}), and the sum of this over all j is at most C‖g‖_1.

S5, sheet l. 120, SHEET-TEXT.md l. 43. Old:

```text
the strong form for \(p=1\), \(s>1\) (these spaces do not contain \(\dot W^{1,d}\)).
```

New:

```text
the strong form for \(p=1\), \(s>1\), except for \(F^d_{1,q}\) and \(B^d_{1,1}\), which are contained in \(L^\infty\) (no space with \(p=1\), \(s>1\) contains \(\dot W^{1,d}\)).
```

R8, paper l. 101 (after Theorem 1). Old:

```text
By (a) these spaces have property (W), and we do not know whether they have property (S). They do not contain $\dot W^{1,d}$ (Lemma~\ref{lem:basic}(d)), so they are outside the range of the question.
```

New:

```text
By (a) these spaces have property (W). We do not know whether they have property (S), except for $F^d_{1,q}$ and $B^d_{1,1}$, which are contained in $L^\infty$, so that one can take $Y_j=-R_jF$. No space with $p=1$, $s>1$ contains $\dot W^{1,d}$ (Lemma~\ref{lem:basic}(d)), so these spaces are outside the range of the question.
```

R8, paper l. 146 ("What stays open"). Old:

```text
In our two scales we do not know whether the spaces with $p=1$, $s>1$ have property (S).
```

New:

```text
In our two scales we do not know whether the spaces with $p=1$, $s>1$ have property (S), except for $F^d_{1,q}$ and $B^d_{1,1}$ (see the text after Theorem~\ref{thm:main}).
```

Each old text occurs exactly once. NOTE.md, l. 15, has the same sentence as the sheet; the exception should be added there too. With S5 the sheet has 5 pages, with R8 the paper has 22 pages, and there is no new warning. If the paper is already public, R8 can wait for the next version.

**Two statements in "Evidence" that are not proved in the paper.** I derived them; both are right.

- Item 10, "These spaces need not contain W^{1,d}". For X = W^{1,d} they never contain it. Otherwise K(t,f) ≤ Ct^θ‖f‖ for all f ∈ W^{1,d}. For large t this gives f = g+h with ‖g‖_∞ ≤ C_t‖f‖ and ‖h‖ ≤ ½‖f‖. Repeat this with h, and so on: f is bounded, a contradiction.
- Item 11, X = H^{1/2}(T^d) ∩ 𝒲. By duality the strong form for X gives ‖u‖_{H^{1/2}+W^{1,1}} ≤ C‖∇u‖_{H^{−1/2}+L^1} for all smooth u with mean value 0, and Zhang's Theorem 1.1 excludes this. X is not invariant under the Riesz transforms. Otherwise each Y ∈ L^∞ ∩ H^{1/2} with mean value 0 is −ΣR_j(R_jY) ∈ X ⊂ 𝒲. But Y = h(x_1) with h(t) = Σ_{k≥2} sin(kt)/(k log k) is continuous and in H^{1/2}, and the conjugate function of h is unbounded; so Y ∉ 𝒲 by item 2.
