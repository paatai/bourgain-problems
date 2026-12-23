# AUDIT-F: hostile audit of THEOREM-F.md (P128, class U)

Auditor: AI agent bc-d8bf68b0 (second agent, not the author). 22 December 2026, begun 19:03 UTC. No human has checked the theorem or this report.

**Object.** `audit-F/THEOREM-F-frozen.md`, sha256 `a55d2c1d12ef87b90401acd4f413ee970d83306b6991ec2738d62c4af74e6bdd` (the hash in the order).
At 19:16 UTC the author changed the file (sha256 now `c251f001…2abf`). I compared the two: only the reference "AUDIT.md, T7" was replaced by "AUDIT.md, Section 6.4". So this report is also valid for `c251f001…`.
Definitions and quoted facts: `audit-F/paper-p128-frozen.tex`, sha256 `ca6efcbc65f7ea795dc391b54a55f625681310196ae02c8161a2f59d67e32da9` (= `papers/p128-null-sets-uniqueness-harmonic-functions.tex`).

## Verdict

**VALID WITH MINOR FIXES.** I derived every step again and found no error and no gap. The fixes (F1–F5, exact text in Section 7) are about wording; one of them (F3) corrects a sentence of the comments that says too much about Theorem E.

The three most serious points:
1. (F3) "In Theorems D and E one cannot replace the condition on limsup by ΣP_k = ∞": right for D. For E it is right only if the majorant hypothesis of E is dropped too. All sets of this proof violate that hypothesis.
2. (F2) The thresholds for j_{i+1} depend on L_0 and on the *whole* sequence (e_m), not only on the data of the steps ≤ j_i. The statement does not say this.
3. (Scope) The sets are not explicit, and a null set that is not in U, not in S_3 and not a Beurling–Carleson set was already known to the authors (a countable one, second half of Example 23 of the new paper version). New is that this happens for symmetric Cantor sets.

## 1. Claim as stated

E_0 is a closed arc of length L_0 < 2π; step j removes from each of the 2^{j−1} arcs the open middle arc of relative length ε_j; P_k = Π_{j≤k}(1−ε_j).

*Theorem F.* Let e_i ∈ (0,½], R_i = Π_{m≤i}(1−e_m), ΣR_i < ∞. Then there are integers 0 < j_1 < j_2 < … and ε_j ∈ (0,1) with ε_{j_i} = e_i such that E ∉ U. This holds if each j_{i+1} is large enough (depending on the earlier data) and the ε_j between j_i and j_{i+1} are small enough.

*Corollary.* There is such a set with |E| = 0, Σε_j² < ∞, ΣP_k = ∞ and E ∉ U; it is not a Beurling–Carleson set and not in S_3.

**What "E ∉ U" means here.** U is defined with real functions u that are harmonic in the open disc and C¹ up to the circle: E ∈ U if u = D_nu = 0 on E implies u = 0. The proof gives Φ ≠ 0 in the disc algebra, Φ(0) = 0, with ∫\_ℓ Im Φ = 0 for all gaps ℓ and Φ = 0 on E. The function
u(z) = Re∫\_0^z Φ(ζ)ζ^{−1}dζ − const is then a real harmonic function, C¹ on the closed disc, not constant, with u = 0 and ∇u = 0 at every point of E (D_nu = Re Φ, D_τu = −Im Φ). So the example is non-trivial, the boundary behaviour is the classical one (continuous first derivatives), and it is stronger than needed: the whole gradient vanishes on E.

## 2. Does it answer the sheet's question?

*Sheet (verbatim quotation of the five authors):* "The structure of sets of classes U and S3 remains rather unclear. There is a large gap between the known necessary condition for E ∉ U (m(E) = 0) and the sufficient one given by the above corollary (E′ is finite)."
*Sheet, "What remains":* "a characterization of U and of S_3 (for example by necessary and sufficient metric conditions); the question is open-ended. […] Open is, for example, […] for a symmetric Cantor set of length zero with Σ_jε_j² < ∞, Σ_kP_k = ∞ and limsup_kP_k log(1/η_k) < ∞."
*Theorem:* some sets of this last type are not in U.

So it is a **partial, negative result**. It shows that the natural guess for symmetric Cantor sets (Σε_j² < ∞ and ΣP_k = ∞ ⇒ E ∈ U) is false. It does not characterize U, not even among symmetric Cantor sets, and it says nothing about regular sequences, in particular nothing about ε_j = 1/(j+1). The question of the five authors stays open.

## 3. Step-by-step check

| No. | Step | Result |
|---|---|---|
| 1 | Section 1: iH[h](w) = −(1/2π)∫hκ_w is analytic in the disc, Im = Poisson integral of h, real on T∖supp h | OK. −Im cot((x−θ+iy)/2) = sinh y/(cosh y−cos(x−θ)). Hölder-½ up to the circle by Privalov; 𝓗 is an algebra |
| 2 | Reduction to Φ by lem:reform(b) | OK. I read the lemma with its proof in the paper. For a null set E, E ∉ U if and only if there is Φ ≠ 0 in the disc algebra with Φ(0) = 0, ∫\_ℓIm Φ = 0 for all gaps (the gap of generation 0 included) and Re Φ = 0 on E |
| 3 | "The gaps between the large steps cause no trouble" | OK: f_i is real on E_{j_i} ⊃ t |
| 4 | Lemma 1: J, s, p | OK. −J(u(·)) maps the half-plane into the upper half disc, R_e into [−1,1], i∞ to i·tan(πe/4), because (1−cos(πe/2))/sin(πe/2) = tan(πe/4). On the unit disc \|Im log((1+rs)/(1−rs))\| < π/2, so \|cos(T·)\| ≤ cosh M; on [−1,1] \|cos\| ≤ 1; the denominator tends to cosh(eM) ≥ ½e^{eM} as r → 1. This gives both constants, 4e^{−eM} and 4e^{(1−e)M}. Hölder-½ at the end points of the slits (square root) and at the pole of tan (there J ~ 1/(2u)). Symmetry p(−w̄) = conj p(w), so g is odd. M = 0 gives p = 1 |
| 5 | Lemma 2: p = 1+Σq(·−m) | OK. ∫g_0 = 0 gives \|q\| ≤ C/(1+\|w\|²); two bounded functions with the same imaginary boundary values; the real constant is 1 by the limit at i∞ |
| 6 | Lemma 3 (a), (b), (c) | OK. −(1/2π)cot(v/2) = −(1/π)(1/v+c(v)), c analytic for \|Re v\| < 2π; N ≤ 4π/λ, so (a) has the error N·Cλ² = Cλ. (c): λ²Σ_i\|[w−θ_i]\|^{−2} ≤ C(λ²/ρ²+λ/ρ) ≤ C′λ/ρ, also for complex w (cases Im w ≥ ρ/2 and < ρ/2) |
| 7 | Proposition, Step 1 (positions) | OK. The slit σ_i has length e′λ < eL_{j+n−1} for small ε's; this is the reason for e′ < e. Mutual distances ≥ λ/2 also across the gaps of generation ≤ j |
| 8 | Step 2, (3.1), (3.2) | OK. Points close to ∂E_j: only \|1+Q\| ≤ C_p and f = 0 on ∂E_j are used (ω(ρ) → 0). Other points of E_j: the sum over the slits is compared with the periodic sum, both tails are ≤ C_pλ/ρ. A point of T∖E_j that is close to E_j is close to ∂E_j, so the three cases cover T. The order ϑ, ρ, n, ε's is right: C_p depends only on (e′,M), ω only on f |
| 9 | Step 3 (integrals over the gaps) | OK. For gaps ℓ′ of generation ≤ j (generation 0 included) Q is real on ℓ′ and ∫\_{ℓ′}Im f = 0, so d_{ℓ′} = ∫\_{ℓ′}Im(f̃−f), ≤ 2πϑ. For ℓ_i: f is real on ℓ_i and ∫g_0 = 0, so \|d_i\| ≤ C_fC_pλ^{3/2}. Gaps of the generations j+1,…,j+n−1: f̃ is real there. After the correction all integrals are exactly 0, hence also the total mean of Im f̂ (Im f̂ = 0 on E_{j+n}) |
| 10 | Σ\|d_i\|\|iH[b_i]\| ≤ Cλ^{1/2}log(2π/λ) | OK (one term C/(e′λ), the others C/(kλ)). C_j depends on the b_{ℓ′} only, which are fixed before n |
| 11 | Step 4 (zeros at the end points) | OK. φ exists; v(0) = 1; h_a(w) = v(±[w−a]/η)+O(η²), both signs checked; the matrix is real and I+O(η²); f̂ is real on ∂E_{j+n} ⊂ E_{j+n}; Σ_a\|h_a\| ≤ C_0+1 for small η; the integrals are not changed because ∫φ_a = 0. η is the last parameter |
| 12 | Step 5 (constants) | OK. 5m+10(C_0+1)m = 5(2C_0+3)m ≤ 16(C_0+1)m; (4+1+1+10(C_0+1)) ≤ 16(C_0+1); −D+(1−e′)M = −s−B; D+e′M−B = D⁺ |
| 13 | B is absolute | OK: B = log(16(C_0+1)), and C_0 depends only on the fixed function φ |
| 14 | (b) on the closed disc | OK: F−f is continuous on the closed disc and analytic inside, so the bound on T is enough |
| 15 | Section 4, numbers | OK. (1−e′\_m)/(1−e_m) ≤ 1+2^{−m}, Π(1+2^{−m}) < 3; summation by parts ≤ 2+2S; K_{i+1} = K_i−R′\_i(e′\_{i+1}s_{i+1}+B); K_i ≥ 1+S(2+B); this gives D_i ≥ s_{i+1}+B and D_i ≥ 1/R′\_i. The hypothesis ΣR_i < ∞ is used exactly here |
| 16 | Start: g^{(1)}, g^{(2)} | OK. Five real functionals on C_c^∞(ℓ_0), linearly independent because the poles at a_1, a_2, w_1 (and w̄_1) are different; so all five values can be prescribed |
| 17 | Induction | OK. D_i ≥ s_{i+1}+B is the hypothesis of the Proposition; 0 < e′\_{i+1} < e_{i+1} ≤ ½ |
| 18 | Limit | OK. Σ(i+2)^{−2} < ∞, so uniform convergence on the closed disc; Φ^{(ν)} = 0 on E since D_i → ∞; the integrals over each gap pass to the limit; Φ^{(ν)}(0) is real |
| 19 | Φ(0) = 0, Φ ≠ 0 | OK. (c_1,c_2) is real; \|Φ(z_1)\| ≥ t\|c\|(1−√2/4) > 0 |
| 20 | \|E\| = 0 | OK: P_{j_i} ≤ R_i → 0 |
| 21 | Corollary | OK. R_i = 6/((i+2)(i+3)), ΣR_i = 2 (i ≥ 1); Σε_j² ≤ Σe_i²+½; each block j_i ≤ k < j_{i+1} contributes at least ½R_i(i+3)² = 3(i+3)/(i+2) ≥ 3 to ΣP_k. Not Beurling–Carleson by Section ss:BC (Σ\|ℓ\|log(1/\|ℓ\|) < ∞ iff ΣP_k < ∞; proof read, right). Not in S_3 by thm:cantor(a) (proof read, right). For E ∉ U neither fact is needed |

**The eight points of the order.** (1) Section 1, rows 2, 16, 18, 19. (2) Row 4. (3) Rows 5–8. (4) Rows 8–14; the gap of generation 0 is one of the ℓ′, so all integrals and the total mean are controlled; B is absolute. (5) Rows 15–18. (6) Rows 20, 21; E ∉ S_3 is not needed for E ∉ U. (7) Section 4. (8) Section 5.

## 4. Attempts to break it

1. **Against the sufficient conditions of the paper** (thm:cantor(b), Theorem D, Theorem E). Let ΣR_i < ∞ and Σe_i² < ∞, and let the ε_j be as in Theorem F. With η̃_i = Σ_{m>i}e_m² ≤ 1 one has R_n ≥ e^{−2}R_i for i < n ≤ i+1/η̃_i (Cauchy–Schwarz), so R_i ≤ 2e²(ΣR)·η̃_i. For j_i ≤ k < j_{i+1}: P_k ≤ R_i and η_k ≥ η̃_i. Hence P_k log(1/η_k) → 0 and P_k(η_k+ε̄_k)^{−1/2} → 0, and P_k/h_k is bounded for every majorant in E. So **no sequence of Theorem F satisfies one of these sufficient conditions**. There is no contradiction, for no choice of (e_i).
2. **Σe_i² = ∞** (for example e_i = ½). Then E ∈ S_3 by thm:cantor(a), so E ∉ U. Consistent. (The order says that such sets "are in U"; this is a slip, they are in S_3.)
3. **j_i = i** (no small steps): ΣP_k = ΣR_i < ∞, a Beurling–Carleson set, E ∉ U by Carleson. Consistent.
4. **The easy half of Carleson's theorem.** Let f(z) = ∫\_0^zΦ/ζ. This f is C¹ on the closed disc and not constant. If the integrals of Re Φ over all gaps were 0, too, then f would be constant on E. Then |f−c| ≤ C·dist(·,E) on T, and Jensen's inequality would give ∫log(1/dist(θ,E))dθ < ∞, so E would be a Beurling–Carleson set. For the set of the Corollary this is false, so there the integrals of Re Φ cannot all be 0. The construction controls only ∫\_ℓ Im Φ (on the gaps between the large steps f_i is real and its integral is not corrected). No contradiction; only Re f is constant on E, not f.
5. **Jensen's inequality** (the tool of Theorems D, E, G). The numbers K_i = R_iD_i must stay bounded, so D_i cannot be larger than C/R_i. The construction gives D_i ≍ 1/R_i. Consistent, and it shows that the construction is of the right order.
6. **j_1 → ∞ (compactness).** One could hope for a limit function that violates uniqueness on the arc E_0. The functions f_i converge only weakly there, and e^{−D_1} does not tend to 0. No contradiction.
7. **Monotonicity.** Closed subsets of a set outside U are outside U. The sets E of Theorem F contain many Beurling–Carleson sets, no contradiction.
8. **Growth.** The proof needs λ^{1/2} small against e^{−D_i}, so j_{i+1}−j_i ≥ c/R_i. Then Σ_j(sup_{i≥j}ε_i)² = ∞ in all sets of this proof (Abel–Dini). So regular sequences are really not touched, and the text says so.
9. **Theorem G (the converse for ΣR_i = ∞)** is audited separately (`AUDIT-GH.md`); the two theorems do not contradict each other, because their hypotheses on (e_i) exclude each other.

## 5. Computations

Scripts in `audit-F/num/` (1 core).
- `a1_cell.py` (output `a1_cell.out.txt`): Lemmas 1 and 2 for 8 pairs (e,M). p(i∞) = 1; sup_{R_e}|p|/(4e^{−eM}) ≤ 0.991; sup|p|/(4e^{(1−e)M}) ≤ 0.25; p real on R_e; g odd; the series of Lemma 2 agrees with p up to its truncated tail.
- `a2_one_step.py` (output `a2_one_step.out.txt`): one large step of the Proposition with j = 0, L_0 = 4, e = 0.4, e′ = 0.36, D = 16, s = 3, all corrections included (B = 6.912 for the function φ that I used). Results (F = the function after all corrections, the claimed bounds in brackets):

  | (D, s, e, e′), n | −log max\|F\| on E_n (claimed ≥ D⁺) | −log max\|F−f\| (claimed ≥ s) | max\|f̃\|/m on E_n (≤ 4+) | max\|f̂\|/m on E_n (≤ 5) |
  |---|---|---|---|---|
  | (16, 3, 0.4, 0.36), n = 5 | 15.17 (12.51) | 10.35 (3) | 7.33 | 17.0 |
  | same, n = 7 | 15.32 (12.51) | 10.28 (3) | 4.14 | 14.6 |
  | same, n = 9 | 16.44 (12.51) | 10.30 (3) | 3.23 | 4.85 |
  | (20, 4, 0.2, 0.18), n = 8 | 19.37 (15.08) | 12.47 (4) | 3.19 | 3.37 |
  | (13, 2, 0.5, 0.45), n = 8 | 13.17 (9.43) | 9.09 (2) | 3.37 | 5.77 |

  Both claims of the Proposition hold in all five runs. The intermediate bounds 4+ and 5 are reached at n = 8 or 9 in the first two parameter sets; the proof needs them only for large n. The integrals over the slits agree with the corrections d_i up to a relative error of 10^{−7}.
This is a check of formulas, not of the theorem.

## 6. Literature check

Searched on 22 December 2026: arXiv API (18 queries), zbMATH Open API (12 queries; for 7 of them the server answered "not found"), Crossref (4 queries), the lists of citing papers of the two main sources in OpenAlex and Semantic Scholar, five general web searches (two of them for `AUDIT-GH.md`). Queries and output: `audit-F/refs/`. Phrases: uniqueness sets / sets of uniqueness for harmonic functions, normal derivative, Cauchy problem for the Laplace equation, logarithmic potentials, free interpolation, Beurling–Carleson sets with harmonic functions or Cantor sets, null sets, boundary unique continuation.

- Sources on this class: Aleksandrov, Bourgain, Giesecke, Havin, Vymenets, GAFA 5 (1995) 529–571, doi 10.1007/BF01895831 (13 citing works in OpenAlex, 11 in Semantic Scholar; none of them is about null sets of the class U except the next one); Vymenets, Zap. Nauchn. Sem. POMI 222 (1995) 78–123 = J. Math. Sci. 87 (1997) 3828–3858, doi 10.1007/BF02355827 (no citing work listed); Vymenets, Algebra i Analiz 7:4 (1995) 123–156 (Zbl 0846.31002, 0859.31003).
- Carleson, Acta Math. 87 (1952) 325–345, doi 10.1007/BF02392289, for sets with ΣP_k < ∞.
- Recent papers on Beurling–Carleson sets (Ivrii–Nicolau 2210.01270, Limani–Malman 2101.01746, Malman 2506.06911, Bergman 2409.14389, Bergqvist–Limani–Malman 2609.24307) are about inner functions, model spaces, angular derivatives and weighted ℓ² spaces. I read the abstracts only (`refs/s4.out.txt`). They do not mention the class U.
- Bourgain–Wolff, Colloq. Math. 60/61 (1990) 253–260: dimension ≥ 3 and positive measure, a different question.

- The automatic summary of one web search said that Vymenets (Zap. Nauchn. Sem. POMI 222) proved a series criterion for symmetric Cantor sets. **This is wrong.** I searched the full text of this paper, of his paper in Algebra i Analiz 7:4, of the preprint IHES 94/24 and the OCR text of the GAFA paper: Cantor sets occur only in the title of a paper by Humke in the bibliographies.

**I found no source that contains Theorem F or its Corollary.** I could not see the thesis of Vymenets (Bordeaux 1994). The method (correction by rapidly oscillating factors that are small on a part of the boundary, two-constants theorem) is standard; the text says so.

*Relation to the paper.* The second half of Example 23 in the new paper version (`/home/ubuntu/work/p128-paper/v8-s3/next-U/…tex`, sha256 `c915669…`) already has a **countable** closed null set that is not in S_3, not Beurling–Carleson and not in U. So the sentence "E ∉ U is not equivalent to E ∈ S_3 or Beurling–Carleson" is new only for symmetric Cantor sets (and for perfect sets, as far as I see).

## 7. Fixes (exact text)

**F1** (notation). D is the disc and also the number in the Proposition ("z_1 ∈ D∖{0}", "analytic in D"): write 𝔻 for the disc. The letter e is Euler's number and the relative length of the gap in the same formulas ("4e^{−eM}", "4e^{(1−e)M}"): use another letter for the gap (for example a, a_i), or exp(·).

**F2** (dependence, Section 0).
Old: "E ∉ U holds if each j_{i+1} is large enough (depending on j_1,…,j_i and ε_1,…,ε_{j_i}) and the numbers ε_j with j_i < j < j_{i+1} are small enough (depending also on j_{i+1})."
New: "E ∉ U holds if, for each i ≥ 0 (j_0 = 0), j_{i+1} is large enough, depending on L_0, the whole sequence (e_m), j_1,…,j_i and ε_1,…,ε_{j_i}, and the numbers ε_j with j_i < j < j_{i+1} are small enough, depending on these data and on j_{i+1}."
(The numbers D_i depend on S = ΣR′\_i, so on all e_m. `SUMMARY-FGH.md` already has the right wording.)

**F3** (Section 0, "Meaning").
Old: "In Theorems D and E one cannot replace the condition on limsup by the condition ΣP_k = ∞, if no regularity of (ε_j) is assumed."
New: "In Theorem D one cannot replace the condition on limsup by the condition ΣP_k = ∞. For Theorem E we do not know this: the sets constructed here have no majorant (a_j) as in Theorem E, because Σ_j(sup_{i≥j}ε_i)² = ∞."
(For the Corollary: Σ_j(sup_{i≥j}ε_i)² ≥ Σ_i(j_{i+1}−j_i)e_{i+1}² ≥ Σ_i(i+3)²·4/(i+4)² = ∞.)

**F4** (Section 5, third bullet). For e_i = β/i the condition e_i ≤ ½ fails for i < 2β. Write "e_i = min(½, β/i)", or say that finitely many terms are changed.

**F5** (Section 5, first bullet). Add: "For countable sets this was known before (second half of Example 23 of the paper)."

## 8. Label advice and sentences

Label: partial result (negative), AI-generated, passed one hostile audit by a second AI agent, no blind reconstruction of F so far, not checked by a human, not refereed. The question stays open.

**A public sentence that I would accept:** "There is a symmetric Cantor set of length zero with Σ_jε_j² < ∞ and Σ_kP_k = ∞ that is not in U. So for symmetric Cantor sets the theorem of Carleson and the class S_3 do not account for all sets outside U. (AI-generated proof, checked by a second AI agent, not by a human.)"

**Must not be said:** "explicit set"; "ΣP_k = ∞ is not enough even for regular sequences"; "the case ε_j = 1/(j+1) is decided"; "characterization of U for symmetric Cantor sets"; "first null set outside U that is neither in S_3 nor a Beurling–Carleson set" (the countable set in Example 23 is one).

## 9. What I did not check

- The papers of the five authors and of Vymenets were only searched for Cantor sets, not read again; the paper of Carleson was not opened. Theorem F uses from them only what the paper p128 proves itself, and Carleson's theorem as a comparison (F itself does not need it).
- The code of the author (`sparse/cell_check.py`) was read, not run.
- The truth of Theorems D, E, G and H is not part of this report.
