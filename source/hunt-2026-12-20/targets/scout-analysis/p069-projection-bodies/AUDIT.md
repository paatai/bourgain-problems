# AUDIT of P069 `CONSTRUCTOR.md` (Bourgain–Lindenstrauss, "Projection bodies", Section 1, Remark (v))

Hostile referee (AI agent), 22 December 2026. File audited: `CONSTRUCTOR.md` in this folder,
sha256 `39f6835d26bd12bca5f90db67f1c8cf0a2afc442e34a31216e75f81584aa4f1b`.

**Verdict: VALID WITH MINOR FIXES.** I found no error and no gap in the proofs of Theorems 1 and 2. The fixes concern the text
around the proofs (Sections 1, 7, 8, 9). **Neither question of the sheet is answered as asked:** the theorem shows that the two
questions have different answers for every n ≥ 3. The two classifications stay open.

What I did not or could not check:
- I read the source in the text layer of the IHES preprint, through a search index, because the IHES server refused automated access.
  Displayed formulas are missing in that text, in particular the k-fold formula of question 2. For it I rely on the sheet ("the formula was
  read from the page image"). The sentence before the questions ("K is in the range of the iterated Minkowski map for every finite k")
  supports the reading.
- W. Weil's paper (Arch. Math. 22, 1971) and the survey of Schneider and Weil (1983) were not accessible. I know them only through
  quotations. Weil's theorem is not used in the proofs.
- Directory listings showed me the names of other P069 files. I did not open them.

Notation: Π = Z, 𝓕_1 (ΠB_X = TB_X), 𝓕_2 (Π²B_X = TB_X), 𝓦 (B_X in the range of every Π^k), as in the claim.

## 1. Claim as stated

> **Theorem 1.** Let n ≥ 3. There are n-dimensional spaces X_k, k ∈ ℤ, no two of them isometric, such that
> (a) X_{k+1} is isometric to the space with unit ball Z(B_{X_k}), for every k ∈ ℤ;
> (b) X_k → ℓ_2² ⊕_∞ ℓ_∞^{n−2} in the Banach–Mazur distance as k → −∞.
> Consequently every X_k belongs to 𝓦, but Π^i(B_{X_k}) is not a linear image of B_{X_k} for any i ≥ 1; in particular X_k ∉ 𝓕_2 and
> X_k ∉ 𝓕_1. So 𝓕_1 ⊂ 𝓕_2 ⊊ 𝓦 for every n ≥ 3: the equivalence that Weil proved for polytopes fails for general bodies, and
> the two questions have different answers.

> **Theorem 2 (what 𝓦 is).** Let n ≥ 2, let BM be the Banach–Mazur compactum of n-dimensional spaces and φ: BM → BM the
> map induced by Π.
> (i) 𝓦 is a compact connected subset of BM, φ maps 𝓦 bijectively onto 𝓦, and 𝓦 contains every set 𝒜 ⊂ BM with φ(𝒜) = 𝒜.
> (ii) X ∈ 𝓦 if and only if X has a complete past, that is X = φ(X_{−1}), X_{−1} = φ(X_{−2}), …; the past is unique, and
> d(X_{−k}, 𝓕_2) → 0 as k → ∞ for every X ∈ 𝓦.

## 2. Does it answer the sheet's question?

The source text that I could read has the same words as the sheet, except for the missing display.

| Sheet | What the claim proves | Relation |
|---|---|---|
| "For which Banach space X is the space isometric to Y where B_Y = Z(B_X)?" | Theorem 1: the spaces X_k are not in this class. | No classification. Only the information that the class differs from that of question 2. |
| "For which Banach space X is B_X = Z(Z(⋯(Z(K_k)))) [k-fold] for some body K_k and every k = 1,2,…?" | Theorem 1: for n ≥ 3 the class is strictly larger than 𝓕_2. Theorem 2: it is the largest φ-invariant set, and pasts accumulate only at 𝓕_2. | No test for a given X. Theorem 2 rewrites the definition and adds one soft asymptotic fact. |

- *Meaning of the words.* "Isometric to Y where B_Y = Z(B_X)" means that Z(B_X) is a linear image of B_X, which is 𝓕_1. In question 2 the
  body K_k may depend on k, which is 𝓦. The claim uses both readings correctly.
- *Normalization.* The paper defines Z(K) by h_{Z(K)}(u) = volume of the projection of K to u^⊥. This is ΠK with the same constant
  (h = ½∫|⟨u,x⟩|dS_K). There is no factor to correct.
- *Weil.* According to the paper, a symmetric polytope K satisfies Z(Z(K)) = ρK if and only if it is a direct sum of plane polygons (plus one
  segment if n is odd), that is, the unit ball of an ℓ_∞-sum of two-dimensional spaces (and a line); and this holds if and only if K is in the
  range of every iterate. Π maps such a sum to a linear image of it, so 𝓕_1 = 𝓕_2 = 𝓦 on polytopes. Theorem 1 shows that the equivalence of
  "Π²K = ρK" and "in the range of every iterate" fails for general bodies. It answers a natural sub-question.
- *Not in the source.* Bourgain and Lindenstrauss state no conjecture. They only ask the two questions, "which we did not study".
- *Still open:* the classification of 𝓕_1 and of 𝓕_2; whether 𝓕_1 = 𝓕_2; any intrinsic criterion for 𝓦; any explicit member of 𝓦∖𝓕_2; for n > 3,
  any example that is not an ℓ_∞-sum with a cube; the forward limit of the orbits. The sheet must stay OPEN.

## 3. Step-by-step check

I derived each step again by hand. "OK" means correct and complete as written, or with a remark that needs no new idea.

**Facts and classes (Section 1)**

1. (F1), (F2), (F5), (F6): **OK.** Standard, and used with the right hypotheses (symmetric bodies in (F2), bodies with interior in (F5)).
2. (F3), (F4): **OK.** The paper states Proposition 2 and (1.11), (1.12) only for det T = 1. The general case follows by homogeneity. The
   claim says so for (F3) but not for (F4).
3. Reduction to symmetric K_k: **OK.** ½(S_K + S_{−K}) is the surface area measure of a symmetric body K' (Minkowski), and ΠK' = ΠK.
4. (1.1): **OK for n ≥ 2.** The inverse of T ↦ |det T|T^{−t} is R ↦ |det R|^{1/(n−1)}R^{−t} (also checked in exact arithmetic).
5. The classes do not depend on the choice of the norm in an isometry class, and 𝓕_1 ⊂ 𝓕_2 ⊂ 𝓦: **OK.**

**The invariant set (Section 2)**

6. (2.1) continuity of E, T_K, N: **OK.** It uses the uniqueness of the maximal ellipsoid.
7. (2.2) J is compact and connected: **OK.** E_0 ⊂ K ⊂ √3E_0; J is the continuous image of a path connected set.
8. (2.3), Φ continuous and injective, Φ^k = N∘Π^k: **OK.**
9. ΠC = 2√π C, Φ(C) = C, C is the only cylinder in J: **OK.** h_{ΠC} = π|u_3| + 4h_0|u_h| and π/(4h_0) = h_0.
10. Ω is compact and connected, contains C and E_0, Φ is a homeomorphism of Ω, C is not isolated in Ω, (2.6): **OK.** Injectivity is what allows
    Φ(∩A_k) = ∩Φ(A_k).

**Surface area measure of ΠK (Section 3)**

11. Lemma 1, constant 1 for n = 3: **OK.** Both sides equal 8Σ_{i<j}ψ(a_i×a_j). Ball: both total masses are 4π³. Also confirmed exactly for six
    polytopes and numerically for bodies of revolution (Section 4 below).
12. Lemma 2 (full support after two steps): **OK.** The ratio r/z of x×y is (z_0/r_0)/cos(ϑ/2), which covers (z_0/r_0, ∞). The case "support only on
    poles and equator" is a cylinder by (F2). The conclusion for Ω∖{C} needs K = Φ²(L) with L not a cylinder, and this holds.

**Growth near C (Section 4)**

13. φ_M is continuous, even, 1-homogeneous and vanishes near the poles and the equator: **OK.**
14. (4.1): **OK.** In law, x×v has horizontal length z and vertical length ra, a = |cos θ|, so log(r/z) − d/2 changes from s to −(s − Y).
15. Lemma 3, both cases: **OK.** Case 1 uses E_𝐐Y = 0 and τ² ≤ ε(M² − s²). Case 2 covers the edge of the support, where the quadratic bound
    fails. The numbers η, p do not depend on M.
16. Lemma 4: **OK.** |R(x×y) − x×v(y)| ≤ 3δ. The factor 2 needs that 𝒮 and G_δ are disjoint, and this is arranged. A careless version fails
    here: without the cut-off in φ_M the growth statement is **false** (Section 4, item 7).
17. Lemma 5: **OK.** R = diag(λμ,λμ,λ²), 4πR → I, S_C(G_δ) = 4πh_0 = 2π^{3/2}, and the limit factor is
    √π·m(1−ε)³ ≥ (2/√π)(0.995)³ = 1.11153… > 11/10.

**Proof of Theorem 1 (Section 5)**

18. Lemma 6: **OK.** V(K,…,K,Π²K) = |ΠK| by symmetry of the double integral; then (F6). The equality case for symmetric bodies is Π²K = cK.
19. Exit times k_j exist and tend to ∞: **OK.** I is bounded on J, I(L_j) > 0 by Lemma 2, and Φ^k(L_j) → C for fixed k.
20. The full orbit, K_{−i} → C: **OK.** K_{−i} lies in the closure of V, hence in 𝒰, so I(K_{−i}) ≤ (10/11)^i I(K_0). I is positive and
    continuous on Ω∖{C}, and Ω is compact.
21. P is strictly decreasing along the orbit: **OK.** Equality at one k gives Φ²(K_k) = K_k, so K_k = K_{k−2i} → C, which is impossible.
22. Pairwise non-isometric, no return: **OK.** P is an affine invariant and P(K_k) is strictly monotone on ℤ, so X_k ≇ X_j for k ≠ j. Π^iB_{X_k} is a
    linear image of B_{X_{k+i}}, so it is never a linear image of B_{X_k}.
23. n > 3: **OK.** Π(K×L) = |L|ΠK × |K|ΠL, ΠW = 2^{j−1}W, and P(K×W) = 2^jP(K) (so c_j = 2^j; checked exactly in examples with n = 4, 5).
24. X_k ∈ 𝓦: **OK**, by (a) and (1.1).

**Theorem 2 (Section 6)**

25. (i): **OK.** 𝓦 = ∩φ^k(BM), and φ is continuous and injective on a compact connected space.
26. (ii): **OK.** The first half is immediate from the injectivity of φ. The second half is a standard Lyapunov argument with P. It does not say
    that X_{−k} converges.

**Text outside the proofs**

27. Section 7, "true for n ≤ 2": **ERROR (trivial).** True for n = 2. For n = 1 the map Π sends every interval to [−1,1], so
    Π²K = ρK holds for all symmetric intervals, but only [−1,1] is in the range.
28. Section 7, "every number in [1, √n] is the distance from ℓ_2^n to a space of this class": **OK** (connectedness).
29. Section 9, "√π·m = 1.35209": **ERROR (fourth decimal).** √π·m = Γ(3/4)/Γ(5/4) = 1.351956… The deviation is the error of the 400-point rule in the
    script.
30. Section 9, "grows by the factor 1.352 per step as long as the body is close to C": true for the run shown, **false in general** (Section 4,
    item 7). It is not used in the proof.

## 4. Computations rerun

All runs used one core. Scripts and outputs are in `audit/`.

1. **Scout's script.** `check_cylinder.py` rerun: the output is byte-identical (`rerun_check_cylinder.out`).
2. **Exact arithmetic** (`t1_exact_facts.py`, rational numbers, facets by brute force). For an octahedron, a box, a hexagonal prism, a cut cube and two
   random polytopes: (F1), Lemma 1 (from the vertices of ΠK), V(K,K,Π²K) = |ΠK| and P(ΠK) ≤ P(K) hold exactly. (F3), the inverse in (1.1) and
   P(K×W) = 2^jP(K) also hold in all examples tried.
3. **Constants** (`t2_constants.py`, 30 digits). m = 0.7627598, d = 0.4292037, τ² = 0.3361376, P(C) = 8, P(ball) = 3π²/4 = 7.40220. The claim inside
   Lemma 3 holds numerically from M ≈ 16, 41, 165 on for ε = 1/20, 1/50, 1/200.
4. **Own code for the map** (`t3_dynamics_geometry.py`). Bodies are convex hulls of discs. ΠK is computed from exact areas of plane projections, without
   Lemma 1 and without the scout's scheme. For three bodies of revolution and four test functions Lemma 1 is recovered with relative differences of at
   most 3.1·10⁻⁴ (grid error).
5. **Growth factor.**
   - `t3b_locality.py`: for cylinders with a chamfer of relative size 10⁻⁴, the measured ratio I(ΦK)/I(K) agrees with the prediction of (4.1) up to
     5·10⁻⁴ (M = 2, 4, 6, 9; ten positions of the chamfer). Example (M = 4, normal at log(r/z) = 3): 1.2965 against 1.2968.
   - `t4_adversarial.py`: attack on Lemma 5 with M = 4 (450 random bodies near C, 765 ratios). Smallest ratio 1.2207. Limit bound from (4.1): 1.2117.
     Needed: 1.1.
   - The neighbourhood of Lemma 5 must shrink when M grows. At relative size 10⁻² ratios down to 0.80 (M = 6) and 0.76 (M = 9) occur. At 10⁻³ the smallest
     ratio is 1.28 for M = 6 but still 0.80 for M = 9. At 10⁻⁴ it is 1.26 for M = 9. This is consistent with the lemma, which is local.
6. **Does the orbit leave C?** Yes (`t3c_longrun.py`, five starting bodies, 75 steps). In the four runs that start within 10⁻⁵ of C,
   ∫√(rz)dS_K grows by 1.3518 per step (theory 1.35196) at first. In all five runs P decreases at every step (up to rounding, 10⁻¹¹), from about 8 to
   7.4032, which is the value of the ellipsoid on this grid (exact value 7.4022), and the final distance to the ellipsoid is below 6·10⁻⁴. This is
   numerical evidence only.
7. **The cut-off is essential.** Take the cylinder with two very flat cones of relative height A on its flat faces. For the uncut functional
   ∫√(rz)dS_K the ratios of successive steps are 1.351, 0.824, 1.352, 0.868, … (A = 10⁻³); for A from 10⁻² down to 5·10⁻⁵ they change by less than
   0.01. A direct computation of the limit A → 0 gives 0.823 for the second ratio (`t4b_uncut_limit.py`). So arbitrarily close to C the uncut
   functional can *decrease*. The proof uses φ_M with fixed M, and is not affected.

## 5. Literature check

**I found no source that states or implies Theorem 1** (web and arXiv searches on 22 December 2026, and the texts below). This supports "we found no
earlier source", not more. The two texts that I could not read are from 1971 and 1983, and Bourgain and Lindenstrauss, who quote Weil's result, call the
general case open in 1988.

| Source | Relevant content |
|---|---|
| Saroglou–Zvavitch, J. Funct. Anal. 272 (2017), arXiv:1511.03381 | Quotes Weil; "no other description of fixed points … is known"; Π^mK → ball if the curvature function is close to 1; Schneider's inequality (1) with equality case. Nothing on ranges of iterates. |
| Ivaki, arXiv:1610.03796; arXiv:1610.07331 | Near the ball only ellipsoids solve Π²K = cK; the second paper treats the projection operators of intermediate degree. |
| Milman–Shabelman–Yehudayoff, arXiv:2408.08171, "Inaccessible results"; AIM Problem 1.44 (Weil) | Classification of Π²K = cK is open. Nothing on ranges of iterates. |
| Gardner, *Geometric Tomography*, update version 3.0 (14 September 2026), Problem 4.4 | Lists only local results of this kind and Saroglou's inclusions (below). |
| Mielke-Sulz, arXiv:2609.13517 | Petty's inequality for bodies of revolution. |

*Relevant and missing in Section 8 of the claim:*
- Saroglou, arXiv:1409.4347: for zonoids in R³, P(K) ≤ 8, and Π²K ⊂ 8|K|K with equality only for cylinders. So the cylinder maximizes P on the
  range of Π, which fits its role as a source. My exact values agree.
- Chen–Feng–Li–Xi–Xu (7 August 2026), Petty's inequality for n = 3, and OpenAI (24 September 2026, github.com/openai/math), the same for n ≥ 4. Both are
  preprints. They give the minimum of P. I found no statement on ranges of iterates, or on solutions of Π²K = cK other than minimizers, in them.
- F. Dorrek (web page, August 2026): according to Mielke-Sulz an independent proof, with AI assistance, of the inequality for bodies of revolution.
- Ortega-Moreno–Schuster, arXiv:2104.11552, and Ortega-Moreno, arXiv:2112.03729: local fixed points and iterates of Minkowski valuations.
- Different operators, not to be confused: S. Chen (hexagonmath.org 2611.00401) and Y. Zhang (arXiv:2611.17926) announce that for n ≥ 3 only ellipsoids are
  dilates of their *polar* projection body; arXiv:2611.23812 treats intersection operators.

The citations that the claim uses in Sections 7 and 8 (Saroglou–Zvavitch, Ivaki, Mielke-Sulz, Milman–Shabelman–Yehudayoff, AIM 1.44) are correct.

## 6. Verdict

**VALID WITH MINOR FIXES.** None of the fixes touches a step of the proofs.

1. Section 7: replace "true for n ≤ 2" by "true for n = 2".
2. Section 9: replace 1.35209 by 1.35196, and restrict the sentence on the growth of ∫√(rz)dS_K to the run shown.
3. Section 1, (F4): add "and homogeneity", as in (F3).
4. Heading of Theorem 2: replace "what 𝓦 is" by, for example, "a reformulation". Section 7: call the refuted statement "the extension of Weil's
   equivalence", not "the natural guess behind the two questions".
5. Section 8: add the missing papers listed above.
6. Say in Section 7 that for n > 3 the examples are ℓ_∞-sums of a three-dimensional space with ℓ_∞^{n−3}.

**The three most serious issues** (none is an error in a proof)

1. *Scope.* Neither question is answered. Theorem 1 separates the two classes. Theorem 2 is a reformulation and must not be announced as an answer to
   question 2.
2. *Pure existence.* There is no explicit space and no usable quantitative information: with ε = 1/200 the proof needs M of at least about 165, so the
   neighbourhood of C that it provides has size at most about e^{−165}. (Numerically M = 4 already gives the factor 1.21, so a quantitative version looks
   possible.) For n > 3 all examples are sums with a cube.
3. *Text around the proof.* The literature section is incomplete, one remark is false for n = 1, and the numerical paragraph has a constant that is wrong in
   the fourth decimal and suggests a growth property that is false without the cut-off.

**Public text that I accept for the sheet**

> Partial result (AI-generated proof, audited by an AI referee, not peer reviewed): for every n ≥ 3 there is an n-dimensional normed space X whose unit
> ball is, for every k, the k-fold projection body of some convex body, although no iterate Z^i(B_X), i ≥ 1, is a linear image of B_X; so the two questions
> have different answers, and Weil's equivalence for polytopes (Z(Z(K)) = ρK for some ρ > 0 if and only if K is in the range of every iterate of Z) fails for
> general convex bodies in every dimension n ≥ 3. The proof is an existence proof without an explicit example, and the classification asked for in each of the
> two questions remains open.

Do not write: "question 2 is solved", "the class of question 2 is characterized", "a conjecture of Bourgain and Lindenstrauss is disproved".
