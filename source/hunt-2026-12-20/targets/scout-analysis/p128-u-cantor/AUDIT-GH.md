# AUDIT-GH: hostile audit of THEOREM-G.md and THEOREM-H.md (P128, class U)

Auditor: AI agent bc-d8bf68b0 (second agent, not the author). 22 December 2026, begun 19:20 UTC. No human has checked the theorems or this report. I have not seen the two blind reconstructions.

**Objects** (frozen in `audit-GH/`):
- `THEOREM-G-frozen.md`, sha256 `ccafdefadced97e431d379ef720a18cd9ebbdca15bcdb0b1874a4d95292cf62a`;
- `THEOREM-H-frozen.md`, sha256 `ffa1ebdac2e91d5931b735deba8afd1b03e02bcdcdbbfa9cb26d19e7505e4d28`.

At 19:16 UTC the author changed both files (now `81be8455…a7d9` and `3542ac6a…ee81`). I compared them: only the reference "AUDIT.md, T7" was corrected to "Section 6.4". So this report is also valid for these versions.
Quoted facts: lem:reform (a), (b) of the paper (`audit-F/paper-p128-frozen.tex`, sha256 `ca6efcbc…`), Lemma 1 of THEOREM-F.md for the conformal map.

## Verdict

**Theorem G: VALID WITH MINOR FIXES** (wording and notation only). **Theorem H: VALID WITH MINOR FIXES** (wording only). I derived every step again and found no error and no gap.

The three most serious points:
1. **Scope.** Both theorems are about large steps that are far apart. "The critical case β = 1 is decided" is true only for such sequences. The regular sequence ε_j = 1/(j+1) stays open, and the proof cannot give it (it needs that Φ is almost real above E at a height between two scales).
2. **sup_i i·e_i < ∞ is a real hypothesis, not a technical one.** Without it the equivalence "E ∈ U iff ΣR_i = ∞" is false, at least if the growth conditions are expressed by i and R_i (Section 5, item 1). So G is a converse of F only under this hypothesis. The statement has the hypothesis; the title and Section 6 should say that it is needed.
3. **"Grow fast enough" in the Corollary** has two different meanings, one from F and one from G. And the letter e is Euler's number and the length of the gap in the same formulas. Exact text in Section 8.

## 1. Claims as stated

*Theorem G.* e_i ∈ (0,½], sup i·e_i < ∞, R_i = Π_{m≤i}(1−e_m) → 0, ΣR_i = ∞. Then there are n_i ≥ 2 and ν_i > 0, depending only on (e_m), such that E ∈ U whenever j_i−j_{i−1} ≥ n_i (j_0 = 0), ε_{j_i} = e_i and 0 < ε_j ≤ ν_i2^{j−j_i} for j_{i−1} < j < j_i.
*Corollary.* For sparse sequences with sup i·e_i < ∞ and R_i → 0: E ∈ U if and only if ΣR_i = ∞. Example e_i = min(½,β/i): E ∈ U for β ≤ 1, E ∉ U for β > 1.
*Theorem H.* ε_j = β/i for j = 2^i, i ≥ 2, and ε_j = 2^{−j} for all other j. For 0 < β ≤ 1 the set E is in U.

## 2. Do they answer the sheet's question?

*Sheet (quotation of the five authors):* "The structure of sets of classes U and S3 remains rather unclear. There is a large gap between the known necessary condition for E ∉ U (m(E) = 0) and the sufficient one given by the above corollary (E′ is finite)."
*Sheet, "What remains":* "a characterization of U and of S_3 (for example by necessary and sufficient metric conditions); the question is open-ended. […] Open is, for example, […] for a symmetric Cantor set of length zero with Σ_jε_j² < ∞, Σ_kP_k = ∞ and limsup_kP_k log(1/η_k) < ∞."
*Theorems:* a necessary and sufficient condition for E ∈ U inside one special family of symmetric Cantor sets (sparse large steps of size O(1/i)), and one explicit family of sets in U.

They are **partial results**. They do not characterize U, not even for symmetric Cantor sets. With Theorem F they show what the right quantity is for sparse large steps (ΣR_i, not ΣP_k).

## 3. Theorem G, step by step

| No. | Step | Result |
|---|---|---|
| G1 | Section 1: p(i∞) exists and is the mean over a period | OK (power series in e^{2πiw}) |
| G2 | Lemma 1, reduction to the strip | OK. The map q = e^{2πiw} ↦ s is conformal onto the upper half disc, R_e ↦ diameter (τ = tan(πe/2) is finite for e ≤ ¾), i∞ ↦ i·tan(πe/4). Im P is bounded with boundary values 0 a.e. on the diameter, so P extends by reflection. ζ = log((1+s)/(1−s)) maps iσ to iπe/2 = iy, y ≤ 3π/8. x = eA = Ty with T = 2A/π. (1.1) is the two-constants theorem |
| G3 | Lemma 1, case x ≤ ½ | OK. A ≥ 1 gives 1/T ≤ π/2; Cauchy on \|ζ\| = r → 1/T gives \|a_k\| ≤ exp(1)·mT^k; a_k real, so only even k count; exp(1)/(1−¼) = 3.63 ≤ 4 |
| G4 | Lemma 1, case x ≥ 1/8 | OK. 4y/3 ≤ π/2, so the half disc is in the strip. v ≥ 0 and v(iy) = δ, the harmonic measure has density ≥ c/y on [−y,y] (c = 0.0231 by my computation). \|1−z\|² ≤ 2(1−Re z) for \|z\| ≤ 1. (1/y)∫sin²(Tξ−α)dξ = 1−cos(2α)sin(2x)/(2x): right. sup_{t≥1/4}\|sin t/t\| = 4sin(1/4) = 0.9896 < 1. So δ ≥ c_0 = 1.2·10^{−4} > 0 |
| G5 | The two cases together, G(x) = min{4x², x−c_1min(x,1)} | OK. For x ≤ 1/8: 4x² ≤ x/2 ≤ (1−c_1)x. For 1/8 ≤ x ≤ ½ both bounds hold. For x > ½: 4x² > x. Hence both terms of the minimum are upper bounds for every x |
| G6 | Lemma 2 (compactness) | OK. The weak-* limit b satisfies \|b\| ≤ m and Im b = 0 a.e. on R_e (closed convex conditions); the period comes from (1); p(i∞) is real by (3); G is continuous. ζ depends only on (e,m_\*,κ). If ζ is made smaller, the hypotheses (1)–(3) become stronger, so every smaller ζ is allowed too (used in Section 3) |
| G7 | Section 3: A_i, cells, small gaps, (3.1) | OK. L_{j−1}/Λ_i = 2^{j_i−j}/Π_{j≤k<j_i}(1−ε_k) ≤ 2·2^{j_i−j}; Δ_i ≤ 2ν_iΛ_i; Λ_i ≤ 2^{−n_i}Λ_{i−1} |
| G8 | Order of the parameters | OK, no circle. First all ζ_i (they need e_i, m_i^\*, m_{i+1}^\*, that is (e_m)_{m≤i+1}), then N_i (needs ζ_i), then ν_i (levels i, i+1), then n_i (levels i−1, i). Nothing depends on Φ, on L_0 or on the chosen j_i |
| G9 | Section 4: Φ = 0 on E | OK: Re Φ = D_nu = 0 on E; u = 0 on the perfect set E gives D_τu = 0 there |
| G10 | Lemma 3(a) | OK |
| G11 | Lemma 3(b), Jensen | OK. T∖A_i consists of at most 2^{j_i} gaps, each costs 2ρ_i; 2^{j_i+1}ρ_i = 4ζ_iL_0P_{j_i−1} ≤ ½L_0P_{j_i}; \|𝒢_i\| ≥ ¼L_0R_i. C_Φ depends on Φ and z_1, not on i |
| G12 | Lemma 3(c), choice of i | OK: i ≥ C_Φ gives D_i ≤ i/R_i, so m_i ∈ [m_i^\*, exp(−1)] |
| G13 | (1) for the average p over a window | OK: the sum telescopes, error Δ_i/(Λ_iIm w)+2/N |
| G14 | (2): t = θ_n+Λ_ix is in 𝒢_i; \|Im F\| ≤ ζ_i on 𝒢_i | OK. The component I′ of A_i is a finite union of cells of level i+1 and small gaps of the levels i, i+1 (each of them inside I′), the integral of Im Φ over each is 0, and the variation of P_{y_i} is ≤ C/y_i. The rest has mass ≤ Cy_i/ρ_i = Cζ_i² |
| G15 | (3): mean of Im p | OK. K_1 has variation ≤ 2/(NΛ_i); I¹ is a union of cells and small gaps of level i, each of length ≤ Λ_i; the mass outside of I¹ is ≤ C(1+log N)/N |
| G16 | From y_{i−1} to Λ_i | OK. [x_0−ρ_{i−1},x_0+ρ_{i−1}] meets at most one small gap t_0 of level i−1; each part of I_0∖t_0 is in one arc of generation j_{i−1}; uncovered length ≤ Δ_{i−1}+12NΛ_i; the errors are ≤ C(ζ_{i−1}²+(Δ_{i−1}+NΛ_i)/y_{i−1}+Δ_i/Λ_i) |
| G17 | Conclusion of (c) | OK: m_{i−1} ≤ m_ie^{G(x_i)}+2^{−i}m_i^\* and m_i^\* ≤ m_i ≤ m_ie^{G(x_i)} |
| G18 | Section 5, Step 1 | OK. D_i ≤ 3D_{i−1} for i > i_0. The first k > n with D_k > 2D_n exists by (a). For n < i ≤ k: D_i ≤ 3·2D_n and x_i ≤ 6C_1D_n/i; 4·36 = 144; Σ_{i>n}i^{−2} ≤ 1/n; 144/288 = ½; 2^{−n} ≤ ¼ ≤ ¼D_n because n ≥ 2. So D_k ≤ (7/4)D_n |
| G19 | Section 5, Step 2 | OK. K_i ≤ K_{i−1}−c_1R_{i−1}min(x_i,1)+2^{−i}; min(x_i,1) ≥ c_3i·e_i; R_{i−1}e_i = R_{i−1}−R_i; Σ_{i≤n}i(R_{i−1}−R_i) = Σ_{i<n}R_i−nR_n; nR_n ≤ C_Φ/c_2. So ΣR_i < ∞, a contradiction |
| G20 | Corollary, e_i = min(½,β/i) | OK: i^βR_i has a positive limit; for a given (e_m) only one of the two theorems is used |

## 4. Theorem H, step by step

| No. | Step | Result |
|---|---|---|
| H1 | G has Lipschitz constant 2 | OK: 4x² is the minimum only for x ≤ (1−c_1)/4 |
| H2 | Lemma 1, Step 1 (periodization, ∂̄) | OK. Σχ′ = 0 gives \|∂̄p_1\| ≤ Cζ; cot(π·) has the residue 1/π at each integer, so ∂̄v = ∂̄p_1 for the 1-periodic datum; \|v\| ≤ Cζ(H+1) |
| H3 | Step 2 (negative Laurent coefficients) | OK. \|a_{−k}\| ≤ 2e^{−2πkH}; for Im w ≤ 1 the sum is ≤ 3e^{−2πℓ} = 3ζ^{2π} ≤ ζ. Σ_{k≥0}a_kq^k converges for Im w > h/2, and the bound 1+Cζℓ extends to i∞ by the maximum principle in q |
| H4 | Step 3 (conjugate function) | OK. \|p_3′\| ≤ C/h on Im w = h by Cauchy in discs of radius h/2 (this is why (1) is assumed for Im w ≥ h/2). g is C/h-Lipschitz since Cζℓ/ζ ≤ C/h. \|t\| ≤ h²: ≤ Ch = Cζ³; the rest ≤ Cζℓ·log(1/h²) = Cζℓ². So \|r\| ≤ C_3ε |
| H5 | p_5 ∈ 𝓟(e′,m′) | OK: e′ = e+4ζ ≤ ¾, m ≤ m′ ≤ 2m ≤ 2e^{−2} = 0.271 < e^{−1}, so Lemma 1 of G applies |
| H6 | Loss C_2ε/m | OK. log(m′/m) ≤ ε′/m, 4ζlog(1/m) ≤ Cε/m, the exponent is bounded because C_2ε ≤ m, and m·e^{G(x)} ≤ m^{1/2} ≤ 1. No circle in the choice of C_2: the final C does not depend on C_2 |
| H7 | Step 4 | OK: \|Im M\| ≤ ζ by (3), so only Re a_0 counts; Re r(i∞) = 0 |
| H8 | Section 2: lengths of early and late gaps, (2.1) | OK. Early: ≤ 2^{−2^{i−1}}Λ_{i−1}. Late: 2^{−j}L_{j−1} ≤ c_E^{−1}2^{2^i−2j}Λ_i and 2j > 2^i+2r_i. No main step lies between j and 2^i−1. The four kinds of sets S in A_i are right |
| H9 | Section 3 (a), (b) | OK. D_i ≤ C·i^β ≤ i² for large i |
| H10 | (c), hypotheses of Lemma 1 for ζ_i = e^{−i³}, h = ζ_i³ | OK, all of them; the loss is C_2i⁶e^{−i³+i²} ≤ 2^{−i−1}e^{−i²} |
| H11 | From y_{i−1} to Λ_i with the early gaps | OK. A cell of level i−1 contains 2(2^{r_i}−1) early gaps; at most two cells meet I_0; so at most 2^{r_i+2} intervals remain (the text says 2^{r_i+3}); each is in an arc of generation 2^{i−1}+r_i; the total uncovered length is as stated |
| H12 | Numbers "for large i" | OK. With every absolute constant replaced by 10, 10³ or 10⁶ all conditions hold for i ≥ 19 (Section 6) |
| H13 | Section 5 of G applies | OK: it uses only (a), (b), (c), i·e_i ≤ 1 and ΣR_i = ∞ (β ≤ 1) |

**The nine points of the order.** (1) G2–G5, no error. (2) G6; ζ depends only on (e,m_\*,κ). (3) G8; no dependence on Φ. (4) G14. (5) G16. (6) G18, G19; (b) is used with one constant C_Φ for all i. (7) H2–H8, H10–H12. (8) G20. Theorem D gives β < ½ and nothing for β ≥ ½, because P_k(η_k+ε̄_k)^{−1/2} ≍ i^{½−β}. Theorem E gives nothing: every non-increasing majorant has Σa_j² ≥ Σ(j_i−j_{i−1})e_i², and this is infinite for H (≥ Σ2^{i−1}β²/i²) and for the sets of this proof of G with e_i = β/i (n_i ≥ c·i^{1+β}, by the choice of ζ_{i−1}). (9) See fix 1.

## 5. Attempts to break them

1. **F against G.** Take a set E ∉ U of Theorem F with e_l = 2/(l+3), R_l ≍ l^{−2}. Between the l-th and the next large step call about 1/R_l of the tiny steps "large", too. In the new counting ΣR_i = ∞, and E ∉ U. This is compatible with G only because then sup i·e_i = ∞ (the l-th large step gets a number ≍ l³). So the hypothesis cannot be dropped: G without it is false if the thresholds have the form n_i = ⌈C·i/R_i⌉, ν_i = exp(−C·i/R_i), by Theorem F. (In Theorem F the positions are chosen first and the tiny steps afterwards, so the spacing can be as large as one likes in terms of i and R_i, and the tiny steps as small as one likes. For thresholds that depend in another way on the tiny e_i this argument proves nothing.)
2. **The same trick with the hypothesis.** Let sup i·e_i ≤ C_1, and let a part of the steps, numbered by l, with numbers n(l) in the full list, satisfy ΣR_l < ∞, where the other steps have a finite sum. If the full sum were ∞, Abel summation would give n(l+1)R_l → ∞, hence e_{n(l+1)} ≤ C_1R_l for large l, Σe_{n(l)} < ∞ and R_l ↛ 0, a contradiction. So F and G never contradict each other, for every choice of what one calls "large".
3. **Exact value of the cell problem.** The bound of Lemma 1 cannot be better than the true extremal value. I computed it in two independent ways (Section 6). The lemma holds, with a large reserve.
4. **The recursion alone.** Is a solution D_i → ∞ with R_iD_i bounded possible for β = 1? I computed the largest solutions with the sharp function log cosh x in place of G. For β > 1 they grow like 1/R_i. For β ≤ 1 the product R_iD_i decreases, and in the runs with the small start value D_i becomes nearly stationary for β = 0.5 and 0.9 and slows down clearly for β = 1, as Section 5 says. For β = 1 this is slow (R_iD_i is about a constant minus c·log i first), so for a large start value the end is not reached at i = 3·10⁵, and a numerical test of the theorem itself would not see the effect.
5. **Carleson.** ΣP_k = ∞ in all these sets, no conflict. **S_3:** Σε_j² < ∞, so E ∉ S_3, no conflict with S_3 ∩ U = ∅.
6. **Theorem D for β < ½** gives the same conclusion as G and H.
7. **Subsets.** If E ⊂ E′ and |E′| = 0, then E ∈ U implies E′ ∈ U. So no Beurling–Carleson set, no set in S_3 and no set of Theorem F may contain a set of G or H. For Beurling–Carleson sets this is right since the class is hereditary. For S_3: E_\* is uncountable for the sets of G and H, and M_{E′} ≤ M_E, so E′\_\* is uncountable and E′ ∉ S_3.

## 6. Computations

Scripts and outputs in `audit-GH/num/` (seconds; one core).
- `g1_cell_lp.py`: sup Re p(i∞) over 𝓟(e,m) (A) by linear programming for P(s) = Σb_{2k}s^{2k} and (B) by the function m·cd(u;k), k = m², which gives m·nd(eK′/2;k′). (A) and (B) agree up to 0.1 % for 24 pairs (e,m). (I use (B) as the exact value; I did not prove that it is.) For 30 pairs the bound m·e^{G(x)} holds. Over 0 < e ≤ ¾, log(1/m) ≥ 1 the true loss is at least 0.133·min(x,1), and log(value/m) ≤ 1.42x² for x ≤ ½, where the lemma has c_1 = 1.2·10^{−4} and 4x². So Lemma 1 is true with much better constants.
- `g2_recursion.py`: the recursion of Section 5 up to i = 3·10⁵ for β = 0.5, …, 2, and an example with sup i·e_i = ∞ in which D_i → ∞, R_iD_i stays bounded and ΣR_i diverges (this shows again that the hypothesis is needed).
- `h1_numbers.py`: the conditions of H in logarithmic form; the last one (uncovered part) holds from i = 19 on. Exact lengths of the early and late gaps for i = 18, …, 21 agree with Section 2.

## 7. Literature check

The search is described in `AUDIT-F.md`, Section 6 (arXiv, zbMATH, Crossref, citing papers in OpenAlex and Semantic Scholar), with two more web searches for G, H and Lemma 1.

- **I found no source for Theorem G or H**, and no result on symmetric Cantor sets in U outside the paper of this project.
- The search engine's own summary said that Vymenets (Zap. Nauchn. Sem. POMI 222) "proves that symmetric Cantor sets are uniqueness sets precisely when a certain series diverges". **This is wrong.** I searched the full text of that paper (`lit/refs/X2/src/p128/vym222.txt`), of his second paper (Algebra i Analiz 7:4), of the preprint IHES 94/24 and the OCR text of the paper in GAFA: Cantor sets occur only in the title of a paper by Humke in the bibliographies. For C^s with s > 1 the uniqueness sets are the sets that are not Beurling–Carleson sets; perhaps the summary mixes this up.
- Lemma 1 of G belongs to a classical type of extremal problem (bounded analytic functions that are real and small on a line: Heins, Trans. AMS 1944, doi 10.1090/S0002-9947-1944-0010190-0; Osipenko, "Heins' problem and optimal extrapolation"). I did not find the statement itself. It is elementary, and the paper should not claim it as new.
- Not seen: the thesis of Vymenets (Bordeaux 1994). Its abstract (theses.fr) speaks of countable uniqueness sets and sufficient geometric conditions for non-uniqueness, not of Cantor sets.

## 8. Fixes (exact text)

**1. Corollary of G (Section 0).**
Old: "If the integers j_i grow fast enough and the other ε_j are small enough (in the sense of Theorems F and G), then E ∈ U if and only if Σ_iR_i = ∞."
New: "Suppose that the j_i and the other ε_j satisfy the growth conditions of Theorem F if ΣR_i < ∞, and those of Theorem G if ΣR_i = ∞. (In Theorem F the bound for j_{i+1} depends on L_0, on the whole sequence (e_m) and on the steps up to j_i; in Theorem G the numbers n_i and ν_i depend only on (e_m).) Then E ∈ U if and only if Σ_iR_i = ∞."

**2. The hypothesis (Section 6 of G, first bullet).** Add: "The condition sup i·e_i < ∞ cannot simply be omitted: if one counts sufficiently many of the tiny steps of a set from Theorem F as large steps, then ΣR_i = ∞, but E ∉ U."

**3. Notation (G and H, also F).** e is Euler's number and the relative length of the gap, for example in "x = eA" and "|a_k| ≤ emT^k" (Lemma 1), and "0 < e ≤ ½, 0 < m_\* ≤ e^{−1}" (Lemma 2). Use another letter for the gap (for example a, a_i), or write exp(·) for the exponential function.

**4. Theorem H (Section 0).** Add: "The proof uses only large i, so finitely many of the numbers ε_j ∈ (0,1) may be changed." (In Section 6.4 of AUDIT.md the example starts with i = 1; for β = 1 this would give ε_2 = 1.)

**5. Section 6 of G, optional.** "(… does not exist if Σ(j_i−j_{i−1})e_i² = ∞.)" can be completed by "This is the case here: the numbers n_i chosen in the proof satisfy n_i ≥ c·i/R_i, so the sum is at least cΣi^{β−1} = ∞."

**Remark on `SUMMARY-FGH.md`.** Its joint statement (Section 1) is correct. I also went through the claim in its Section 4 (explicit thresholds n_i = ⌈C·i/R_i⌉ and ν_i = exp(−C·i/R_i), with Lemma 1 of H in place of Lemma 2 of G). With ζ_i = exp(−C_\*(i+1)/R_{i+1}) and N_i = ⌈ζ_i^{−2}⌉ all conditions that I listed can be satisfied for large i, so I expect that it is right. But it is not written out, so it is **not part of this verdict**.

## 9. Label advice and sentences

Label: partial results, AI-generated, passed one hostile audit by a second AI agent; blind reconstructions are running; not checked by a human, not refereed. The question stays open.

**Sentences that I would accept:**
- (F and G) "Let E be a symmetric Cantor set whose large steps have relative lengths e_i = O(1/i) and are sufficiently far apart, while all other steps are sufficiently small, and let R_i = Π_{m≤i}(1−e_m) → 0. Then E ∈ U if and only if Σ_iR_i = ∞."
- (H) "The symmetric Cantor set with ε_{2^i} = β/i (i ≥ 2) and ε_j = 2^{−j} for all other j is in U for 0 < β ≤ 1."

**Must not be said:** "the critical case ε_j = 1/(j+1) is decided"; "characterization of U for symmetric Cantor sets"; "E ∈ U if and only if ΣR_i = ∞" without sup i·e_i < ∞ and without "sparse"; "the example in H is not in U for β > 1" (this is open); "ΣP_k = ∞ is the right condition"; "β = 1 is critical and decided" without the word "sparse".

## 10. What I did not check

- Theorems D and E (another agent audited them). They are used here only for comparison.
- That the function in Section 6 (B) is extremal, and the explicit version of G in `SUMMARY-FGH.md`.
- Sequences with separated large steps other than the example in H ("the same proof works for other sequences"): no statement is given there, so there is nothing to check.

## 11. Second reading of the delicate steps (19:42 UTC, before I opened any blind reconstruction)

I read G8, G14–G17 and H2–H7 a second time from the full texts. No error, no gap; the verdicts on G and H do not change and are **final** (sent to the coordinator at 19:34 UTC, before I had seen `BLIND-GH-1.md`, `BLIND-GH-2.md` or any other blind file).

- *G8.* Correction of my table: ν_i has to meet conditions of the levels i and i+1, so it depends on (e_m) up to m = i+2, not only i+1. The order ζ (all i), N (all i), ν, n has no circle.
- *G14–G17.* Every ratio in the list of Section 3 is used where the text says: (1) needs Δ_i/(ζ_iΛ_i) and 1/N_i; (2) needs (Λ_{i+1}+Δ_i+Δ_{i+1})/y_i and ζ_i²; (3) needs (1+log N_i)/N_i and Δ_i/Λ_i; the descent needs ζ_{i−1}², (Δ_{i−1}+N_iΛ_i)/y_{i−1} and Δ_i/Λ_i. The windows are averaged with weights |J| of total P_Y-mass ≤ 1, so max|M_J| is right.
- *H2–H7.* The constant in the loss C_2ε/m is chosen after C_3, C_3′ and does not enter them.
- *Explicit thresholds in G* (author's `SUMMARY-FGH.md`, Section 4). With Q_i = i/R_i one has Q_i ≤ Q_{i+1} ≤ 4Q_i. Take ζ_i = exp(−4Q_{i+1}), N_i = ⌈ζ_i^{−2}⌉, n_i = ⌈70Q_i⌉, ν_i = exp(−70Q_i), and Lemma 1 of H in place of Lemma 2 of G. I checked each condition by hand (the worst ones are 4ν_i/h ≤ ζ_i, which needs 70 > 64, and N_iΛ_i/y_{i−1}, which needs 70·log 2 = 48.5 > 46) and in logarithmic form in `audit-GH/num/g3_explicit.py` with every absolute constant replaced by 10 and 10⁴. They hold for all large i. So this version of G is right as far as I can see, but no written proof exists in the author's files.
