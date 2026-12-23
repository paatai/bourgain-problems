# AUDIT of CONSTRUCTOR.md (P128: the classes U and S_3 of Aleksandrov, Bourgain, Giesecke, Havin and Vymenets)

Hostile audit by an AI worker, 22 December 2026 (UTC times). The audited text is AI-generated too. No human has checked either of them.

*Version read.* CONSTRUCTOR.md of 10:00, 53022 bytes, SHA-256 `d29c02de17d95446fae78992210e9cd142acf15dac7153cf92ffcd605f69a27c`; same hash at the end of the audit (12:04).
The author changed the file at 10:29 and restored it byte for byte at 10:32. I also used the author's six corrections in Section 7 of NOTE.md
(SHA-256 `dd5d9e21d7be973060220ef7075f9743e4ca52f5edc689174c94b0c6e577b7f7`), `sanity_checks.py` (`12091e27...`) and `sanity_checks.out` (`d60042f9...`).
My scripts and outputs are in `audit/`, page images and downloads in `audit/refs/`.

**Verdicts**

| Part | Verdict |
|---|---|
| Theorem 1 (E null, E_* finite ⇒ E ∈ S_3) | **VALID** |
| Theorem 2(a) (Σ dist(b,E'')^{1/2} < ∞ ⇒ E ∉ U) | **VALID** |
| Theorem 2(b) (one point in E'', E_* lacunary ⇒ E ∈ S_3) | **VALID WITH MINOR FIXES** (true as printed; the definition of "lacunary" should be wider, fix 1) |
| Theorem 2(c) (sharpness of both conditions) | **VALID**, in the sense explained in Section 2 |
| Theorem 3 (topological characterization of "E'_b finite") | **VALID** |
| Theorem 4 (symmetric Cantor sets, both parts and both examples) | **VALID** |
| Correction to the literature (Vymenets, pp. 101-104, 108, 115, 120) | **CONFIRMED** from the page images, with two proofs of my own (Section 4) |
| The whole text | **VALID WITH MINOR FIXES** (Section 7) |

No step of a proof is wrong. The question on the sheet stays **OPEN**.

**The three most serious issues**

1. **Scope.** The paper asks for "the structure" of U and S_3. The theorems give a new necessary condition for null sets in U and decide some families of sets. They do not
   characterize U or S_3. "Sharp" in Theorem 2(c) means: if the condition fails, *some* set E with these limit points is in U (or outside S_3). It does not mean that every such
   set is. Words like "is described by two conditions" (Section 8 of the claim) must not appear in a public text.
2. **The correction to the printed literature is right, but it must be worded with care:** "as printed", limited to the Proposition on p. 101, the explicit null set on p. 102 (with the
   sentence on p. 108 that refers to them) and the set on p. 120, and never without what remains true. The two printed statements become true if the complex conjugate points are
   added (Remark D, my proof). The existence theorems of that paper are true (Remark C, my proof). The statement for which the set on p. 120 was meant is true. Bourgain's theorem is not
   affected. The English translation was not seen. The sheet cites this paper as evidence, so the sheet needs the correction too.
3. **Wording and credit.** (i) The definition of "lacunary" is too narrow for the "if and only if" after Theorem 2 when c > π (author's correction 1). (ii) The summary does not say that
   Theorem 1 does *not* contain Carleson's theorem (Beurling-Carleson sets are outside U); the two necessary conditions are independent. (iii) Lemma 7, the analytic core of
   Theorem 2(c), is an L¹ version of a classical density theorem of Akhieser, which is not cited. (iv) The remark of Vymenets on p. 118 is not a question, so nothing "answers" it.

*Sources.*
[G] Aleksandrov, Bourgain, Giesecke, Havin, Vymenets, Geom. Funct. Anal. 5 (1995) 529-571. Page images read.
[V] Vymenets, Zap. Nauchn. Sem. POMI 222 (1995) 78-123, in Russian. All page images read; translations are mine. English translation: J. Math. Sci. 87 (1997) 3828-3858, not seen.
[VA] Vymenets, Algebra i Analiz 7:4 (1995) 123-156. All page images read.
[E] Erdélyi, J. Approx. Theory 131 (2004) 149-156, doi 10.1016/j.jat.2004.06.012. The author's file was read; it states Akhieser's theorem.
Other papers are listed in Section 6.

---

## 1. Claim as stated

D is the unit disc, T = R/2πZ its boundary, H¹ the set of real u ∈ C¹(D ∪ T) that are harmonic in D. A closed E ⊂ T, E ≠ ∅, is in U if u ∈ H¹, u|E = D_n u|E = 0 imply u = 0. It is in S_3 if
{D_n u|E : u ∈ H¹, u|E = 0} = C(E). E' is the set of limit points of E, 𝓛(E) the set of its complementary arcs. For a closed null set, M_E(x) = ∫_T dist(θ,E) sin^{-2}((x−θ)/2) dθ and
E_* = {x ∈ E : M_E(x) < ∞}.

> "**Theorem 1.** Let E be a closed null set. If E_* is finite, then E ∈ S_3, and therefore E ∉ U."

> "**Theorem 2.** Let E be a closed null set such that E'' is finite and every a ∈ E'' is a unilateral limit point of E. (a) If Σ_{b ∈ E_*} dist(b, E'')^{1/2} < ∞, then E ∉ U.
> (b) If E'' = {a} and E_* is lacunary at a (that is, E_* is finite, or E_* = {b_1, b_2, …} with sup_k |b_{k+1} − a| / |b_k − a| < 1), then E ∈ S_3. (c) Both conditions are sharp. Let
> 0 < c < 2π and let b_k ∈ (0, c) decrease strictly to 0. If Σ b_k^{1/2} = ∞, there is a countable closed E ⊂ [0, c] with E' = {0} ∪ {b_k}, E'' = {0}, E_* = {b_k} and E ∈ U.
> If sup_k b_{k+1}/b_k = 1, there is a countable closed E ⊂ [0, c] with the same E', E'', E_* and E ∉ S_3."

> "**Corollary (a correction to the literature, and the converse of a theorem of Vymenets).** […] For *every* choice of the γ^n_k one has E_1 ∈ S_3, hence E_1 ∉ U […]"

> "**Theorem 3 (topology).** For a closed set E ⊂ T the following are equivalent: (i) E'_b is finite; (ii) h(E) ∈ S_3 for every homeomorphism h of T; (iii) h(E) ∉ U for every
> homeomorphism h of T."

> "**Theorem 4 (symmetric Cantor sets).** […] Let P_k = ∏_{j≤k}(1 − ε_j) → 0 (that is, |E| = 0). (a) If Σ ε_j² = ∞, then E ∈ S_3 (so E ∉ U). (b) If Σ ε_j² < ∞ and
> limsup_k P_k log(1/η_k) = ∞ with η_k = Σ_{j>k} ε_j², then E ∈ U."

The author proposes the verdict "PARTIAL-CLAIM". That is honest and correct.

*Notation for Section 4 (the same as in the claim).* A(D) is the disc algebra and J_E = {Φ ∈ A(D) : Φ(0) = 0, ∫_ℓ Im Φ dθ = 0 for all ℓ ∈ 𝓛(E)}. If E is a null set, the functions
u ∈ H¹ with u|E = 0 correspond one to one to the Φ ∈ J_E, with D_τ u = Im Φ and D_n u = −Re Φ (Lemma 1). So

(1.a) E ∈ U ⇔ (Φ ∈ J_E, Re Φ|E = 0 ⇒ Φ = 0);  (1.b) E ∈ S_3 ⇔ {Re Φ|E : Φ ∈ J_E} = C(E).

For real h ∈ C^∞(T), H[h](z) = (1/2π)∫ h(θ)(e^{iθ}+z)/(e^{iθ}−z) dθ is in A(D), H[h](0) is the mean of h, and the boundary values are h + ih̃ with h̃(x) = (1/2π) p.v.∫ h(θ)κ_x(θ) dθ,
κ_x(θ) = cot((x−θ)/2). If x ∉ supp V, then

(1.c) (V')~(x) = −(1/4π)∫ V(θ) sin^{-2}((x−θ)/2) dθ.

## 2. Does it answer the sheet's question

The sheet has one question: "Structure of the uniqueness classes U and S_3". It quotes [G], p. 533. The passage stands in Section **0.6** (Main Results), not in "§0.4-0.5" as the sheet says.
I compared the quotation in CONSTRUCTOR.md with the page image: it is right word for word, including "E ∉ U". There is no yes/no question at the source.

| Source | Claim | Answered? |
|---|---|---|
| [G] p. 533: "The structure of sets of classes U and S_3 remains rather unclear." | Theorems 1-4 | **No** characterization. Some families are decided: null sets with E_* finite; one-sided sets with the Blaschke or the lacunarity condition; some symmetric Cantor sets |
| [G] p. 533: "There is a large gap between the known necessary condition for E ∉ U (m(E) = 0) and the sufficient one given by the above corollary (E' is finite)." | Theorem 1: \|E\| = 0 and E_* finite suffice for E ∉ U | The gap is **narrowed**, not closed |
| [G] p. 561: "E ∈ U ⇒ E'_b is infinite. (1) All we know in the opposite direction is m(E) > 0 ⇒ E ∈ U. (2) The gap between the necessary condition (1) and the sufficient condition (2) is immense." | (1) is improved for null sets: E_* ⊂ E'_b is infinite. New sufficient condition besides (2): Theorem 4(b) | Partly |
| [G] p. 533: "theorem 3 shows that theorem 2 and its corollary are sharp (in a sense)" | Theorem 3 of the claim makes one sense precise: among topological conditions, "E'_b finite" is the best one | Yes, for this meaning |
| [V] p. 115: "Мы не знаем, верно ли обратное" ("We do not know whether the converse is true", for his Theorem 2) | Corollary: it is false | **Yes**, in the negative |

*What "sharp" means.* The sheet asks for "a characterization (or sharp necessary/sufficient metric conditions)" in the field "What remains". Theorem 2 does not settle this field either: its conditions concern one-sided sets with
finite E'', and they are sharp for a family of sets, not for each set. In detail, Theorem 2(c) says: for a sequence b_k ↓ 0, *all* closed E ⊂ [0,c] with E' = {0} ∪ {b_k} are outside U iff Σ b_k^{1/2} < ∞, and *all* are in S_3 iff sup b_{k+1}/b_k < 1.
If Σ b_k^{1/2} = ∞, some of these sets are in U and some are not (choose E so that all M_E(b_k) = ∞). For a given set of this kind the theorem gives no answer. The claim says so in Section 8.

**Suggested label.** Literature status: **OPEN** stays. For the project: "partial results", with the words that the other sheets use for audited partial results. The words "blind reconstruction"
only if the blind reconstruction confirms it.

## 3. Step-by-step check

I went through all proofs several times and recomputed every constant. "Author n" means correction n in Section 7 of NOTE.md; I agree with all six.

| No. | Step | Result | Explanation |
|---|---|---|---|
| 1 | Definitions | OK | U, S_3, unilateral and bilateral limit points are those of [G] (0.2, 0.3) and [V] (pp. 81-82, 109, 119). The porosity in the claim is the upper porosity used in [G] 4.9 and [V] p. 113 |
| 2 | M_E = ∞ at isolated points, unilateral points, points of positive porosity | OK | dist(θ,E) = \|θ−x\| on one side in the first two cases. For an arc J free of E in {\|θ−x\| < r}: ∫_J dist ≥ \|J\|²/4 and sin^{-2} ≥ 4/r², so each J_n contributes at least γ² |
| 3 | (1.1), (1.2) | OK | Integration by parts; signs checked |
| 4 | (1.3): p.v. g̃(x) = −Re Φ(x) for *every* x | OK | cot(t/2) − Q_r(t) = cot(t/2)(1−r)²/(1−2r cos t+r²). The two integral bounds are π² and 2; oddness and continuity of g finish it. No Dini condition is needed, because the limit of Im H[g] exists |
| 5 | Lemma 1(a), (b), (c) | OK | \|E\| = 0 is used where the integral over an arc is the sum over the complementary arcs. Between two points of a null set there is a complementary arc, on which Im Φ has a zero |
| 6 | Lemma 1(d): S_3 ∩ U = ∅ | OK | Independent of (16) in [G]. The left side sin^{-2}((a−θ)/2) is unbounded as θ → a, the right side is bounded because dist(a,E) > 0 |
| 7 | Lemma 1(e): \|E\| > 0 | OK | F. and M. Riesz for Φ_u on a set of positive measure |
| 8 | Whitney arcs, (2.1), (2.2) | OK | 18π² recomputed; ρ_x(ω) ≤ 3\|x−ω\| for x ∈ E; arcs far from x give a finite sum, near arcs lie in O |
| 9 | Lemma 2 | OK | For x ∉ ω the kernel is positive and comparable to ρ_x(ω)^{-2}. For x ∈ ω use \|w(θ)−w(x)\| ≤ C\|θ−x\|/\|ω\| |
| 10 | **Lemma 3(i)**: S ≤ 13 | OK | 1 (the arc with the smallest ρ_x) + 4 (longer selected arcs, by the selection rule at its centre) + Σ 4·2^{-n} = 8 (shorter arcs) |
| 11 | **Lemma 3(ii)**: S ≥ min(1/128, T/43) | OK | If S < 1/128 the part with ρ_x(ω_j) ≤ 8ρ_{c_i}(ω_j) is < 1/2. For the rest ρ_x(ω_i) ≥ (7/8)ρ_x(ω_j). The inner sum is ≤ Σ 2^{n+3}4^{-n} = 16, and 2·(64/49)·16 = 41.8. The case T = ∞ is covered: S < 1/128 would give T < ∞ |
| 12 | Remark 2.4 | OK | Author 4 (arcs longer than π/2). Not used in a proof |
| 13 | **Proposition 4** | OK | Z is Borel. A ⊂ Z compact with μ\|_A > 0. On A the functions R_N increase to a function ≥ a_1/128, because all terms are ≥ 0 on E; monotone convergence is legitimate on A. The remaining terms are bounded uniformly in N by 13A_1(\|μ\|+\|ν\|)(O_n∖A) and by γ_n; γ_n → 0 by dominated convergence, since for x ∉ A the bound is \|O_n\|²/dist(x,O_n)² → 0. Order of limits N → ∞, then n → ∞: correct |
| 14 | Corollary 5 | OK | Hahn-Banach extension from J_E ⊂ C(T)²; closed range theorem. (b) needs only measures carried by E_* |
| 15 | Theorem 1 | OK | Finite-dimensional space of measures. Double poles at different points are linearly independent. The case E_* = ∅ is included |
| 16 | "This contains the known sufficient conditions of this kind" (Section 0) | OK, but incomplete | True for [G] 4.7 and [V] Theorem 2. Not true for Carleson's condition: the Beurling-Carleson set of 5.6 has infinite E_*. Conversely the set in the example for Theorem 4(a) has E_* = ∅ and is not Beurling-Carleson. See fix 3 |
| 17 | 4.1: the multiplier F | OK | E_* ∩ E'' = ∅ because the points of E'' are unilateral. The product converges uniformly for \|w_i\| ≥ ε in the closed half plane, ∞ included. F is real and real-analytic on I with zeros exactly E_*; F(0) ≠ 0 |
| 18 | Lemma 6 | OK | k̃ = O(r) both near p and away from p. A_2 = (512/a_1)(15A_1+1) is absolute, although r depends on F and p |
| 19 | 4.3: choice of Δ_j | OK | "Distance" must be the chordal distance, since Δ_j is a disc in the plane. If p_i ∈ Δ_j, i ≠ j, then p_j ∈ 𝒫_1 and p_i ∈ 𝒫_0 |
| 20 | **4.3: the linear system** | OK | N² = 0, (Id+N)^{-1} = Id−N, ‖(Id−N)R‖ ≤ (1+A_2)ε_0 = 1/4 on ℓ^∞. The right side −h̃_0(p_i) is bounded because supp h_0 is compact in int Y |
| 21 | **(4.3): t_j → 0** | OK | Row j tends to row l of (4.2), so the limit is −h̃_0(y) + h̃_0(y) = 0. Dominated convergence: for p_j close to y the majorant is ‖t‖2^{-i} |
| 22 | Continuity of K at the points of 𝒫_1 | OK | Needs "the *closure* of V contains no other point of E' and V ⊂ Δ_l" (author 3) |
| 23 | Φ = FK ∈ J_E, Re Φ = 0 on E, Φ ≠ 0 | OK | At most four supports meet one arc ℓ ⊂ I, and each gives 0 by Lemma 6(ii). The other arcs (at most n) and Φ(0) are finitely many linear conditions on h_0. Im K = h_0 on int Y |
| 24 | **4.4: the functions f_k** | OK | q < 1: author 2. \|B_k(w_k)\| ≥ β > 0, \|f_k\| ≤ (4/β)min(\|w\|/w_k, w_k/\|w\|), sum ≤ C_1(q). f_k → 0 at w = 0 and w = ∞, so f_k∘w ∈ A(D) |
| 25 | 4.4: the claim and its use | OK | Θ(0) = Ψ(0) is solvable because w(0) ∉ R. Φ is real on I, so all arcs in I are fine whatever E is there; the last arc by ∫_T Im Φ = 0. C_2 does not depend on 𝒦 or σ. (Re Φ(b_k) = 0 for k ∉ 𝒦, so the subtracted sum is not needed; harmless) |
| 26 | (5.1), (5.2), (5.3) | OK | The gap at distance t has length min(t/2, ζt²/4) ≤ ζρ(ℓ)² because ρ(ℓ) ≥ t/2. Truncation errors ≤ 4ζε |
| 27 | **Lemma 7** | OK | 𝓕(1/z̄) = −conj 𝓕(z) and \|Re 𝓕\| ≤ 1 in the complement of Y_δ; tan(π𝓕/4) maps to the disc; w(e^{ib}) = (sin(b/2)/sin((δ−b)/2))^{1/2}. Zeros with Σ w_k = ∞ force 𝓕 = 0. Confirmed numerically by an independent method (A4). Credit: fix 4 |
| 28 | **5.2: the set in U** | OK | No circularity: δ_m, 𝒦_m, c_{m,k} are chosen before E. ζ_k > 0 because only finitely many m have δ_m > b_{k+1}. The error for one k is ≤ 1/(mC_m), after summation ≤ 1/m |
| 29 | 5.3: the set outside S_3 | OK | Both distances are ≥ id_i: the direct way by the choice of s_i, s_i', the way round through 0 by id_i ≤ b*/4 (only the second reason is printed). Then −2π = O(1/i) |
| 30 | The two "if and only if" after Theorem 2 | OK | With fix 1. (If c > π, two of the points can have the same distance from 0; the printed definition of "lacunary" excludes this case, the proof does not) |
| 31 | 5.4 (two-sided case) | OK | Author 5. The identity theorem replaces Blaschke's condition |
| 32 | 5.5 (the gap in [V]) | OK | Section 4.2. The claim does not mention the second point there (p. 103, (a)) |
| 33 | 5.6 (outside U ∪ S_3, and Beurling-Carleson) | OK | Author 6. i ≤ k_i ≤ Ck allows ζ_k = c_1/k |
| 34 | Theorem 3, (i) ⇒ (ii) ⇒ (iii) | OK | E'_b finite forces E countable; h(E)_* ⊂ h(E'_b) is finite; Theorem 1 |
| 35 | Theorem 3, (iii) ⇒ (i) | OK | Uncountable: a Cantor subset can be mapped to positive length. Countable: E contains an order copy of the set E_1 ∈ U for b_k = (k+1)^{-2}; every y_k is bilateral, so the two-sided sequences exist. Supersets of sets in U are in U |
| 36 | Closing remark of Section 6 | OK | Subsets of the middle-thirds Cantor set have positive porosity everywhere |
| 37 | Theorem 4(a) | OK | M_E(x) ≥ Σ ε_j² |
| 38 | **Theorem 4(b), Step 1 (choice of b)** | OK | Loss 1/8 + 1/8 = 1/4. The distance to the removed arc is ≥ (7/16)²/2·L = 0.0957L ≥ L/12; to the end points ≥ 7L/32. For j ≤ k+q the two cases give ϑ/2 and ϑ/24. Checked exactly (A5) |
| 39 | Step 2 | OK | Σ over ℓ ⊂ I_i(b) of \|ℓ\|² ≤ L_i² Σ 2^{-(j-i-1)}ε_j². Own component 2ϑ_1^{-2}η, the others ≤ 6ϑ_1^{-2}η |
| 40 | Step 3 | OK | The segment from x to b stays at distance ≥ ϑ_1L_k from T∖E_k; \|x−b\| ≤ ηL_k; (q+1)²η ≪ η^{1/2} |
| 41 | Step 4 | OK | ∫\|Φ_k\|² ≤ 4π; Jensen; \|S_k\| ≥ (3/4)L_0P_k. The case Φ_k ≡ 0 is trivial |
| 42 | Examples in Section 7 | OK | (1−1/N)^N ≥ 1/4; η_k ≤ 2/N_{i+1}. Second example: Σ ε_j² = ∞ (harmonic series), P_k ≥ c·exp(−C(log k)^{1/2}), so Σ P_k = ∞ |
| 43 | Section 8, "is described by two conditions", "it answers the point raised by Vymenets" | WORDING | See Section 2 and fixes 2 and 5 |

**Attacks that failed.**
(1) *Bourgain's theorem against Theorem 2(b).* No conflict: his added points accumulate from both sides (Section 4.7).
(2) *Lemma 18 of [V] against Theorem 2(b).* For a one-sided set the functions F_{b_n}^E are not uniformly summable; they tend to +∞ on the long arc.
(3) *Carleson's theorem against Theorem 4(b).* If E is a Beurling-Carleson set, then by Jensen's inequality P_k log(1/η_k) ≤ Σ_{j>k} P_{j−1}ε_j log(1/ε_j) → 0. So the hypothesis of (b) excludes these sets.
(4) *Carleson's theorem against 5.2.* A set in U cannot be a Beurling-Carleson set, and 5.2 does not mention this. It is automatic. Let Q_m = iΣ_k c_{m,k}(e^{ib_k}+z)/(e^{ib_k}−z). Jensen's inequality for
((z−α)/(1−ᾱz))(Q_m − P_α), which has the value −α/(1−|α|²) at α, together with (5.4) and Kolmogorov's inequality, gives δ_m log C_m ≥ c_α log m − C_α for α_m = α ≠ 0. All gaps in (0,δ_m) are
≤ const/(mC_m), so Σ|ℓ|log(1/|ℓ|) = ∞.
(5) *Theorem 4(b) against Theorem 1.* The points b of Step 1 have M_E(b) < ∞, and there are infinitely many of them.
(6) *Countable sets.* E_* is infinite in 5.2, as it must be.

## 4. The correction to the literature

### 4.1 What is printed (page images of [V]; my translation)

* p. 80: the proof of Theorem 1 "позволяет указать конкретные примеры множеств единственности […] (и даже выписать некоторые — впрочем, весьма громоздкие — достаточные условия геометрического характера)"
  ("allows one to give concrete examples of uniqueness sets […] (and even to write down some, though very cumbersome, sufficient conditions of a geometric character)").
* p. 101: E = ∪{b_n} ∪ {1} (3.1); b_n = e^{iβ_n}, π > β_1 > β_2 > …, lim β_n = 0 (3.2); β_{n+1} ≤ ½β_n (3.3); E_1 = E ∪ ∪∪{c_k^n}, c_k^n = e^{iγ_k^n}, γ_0^n = ½(β_n+β_{n+1}),
  lim_{k→−∞} γ_k^n = β_n, lim_{k→+∞} γ_k^n = β_{n+1} (3.4). The inequalities "β_n < γ_k^n < β_{n+1}, γ_k^n < γ_{k+1}^n" are printed the wrong way round; the midpoint, the two limits and the
  example fix the meaning.
* pp. 101-102: "**Предложение.** Пусть выполнены соотношения (3.1)-(3.4). […] Если (3.5), то ν ∈ M(T), ν(I) = 0 ∀I ∈ 𝓛(E_1), ν̃|_{E_1} ≡ c ∈ R ⇒ ν ≡ 0."
  ("Proposition. Let the relations (3.1)-(3.4) be satisfied. […] If (3.5) holds, then ν ∈ M(T), ν(I) = 0 for all I ∈ 𝓛(E_1), ν̃|_{E_1} ≡ c ∈ R imply ν ≡ 0.") Here (3.5) says: the
  numbers F_{b_n}, F_{b_{n+1}} of the gaps between b_{n+1} and b_n are at most C/B_n, with F_b = |p−q|/(|p−b||q−b|) for a gap with end points p, q, and
  B_n = Σ_{k=n+1}^{n+m_n} ∏_{j≠k} |b_k−b_j|^{−1} (j = n+1, …, n+m_n), m_n = ⌈(2 log(1/x_n) + log log(1/x_n))/x_n⌉, x_n = sin(β_n/2). The paper calls the Proposition a more precise form of Theorem 1, and
  Theorem 1 is deduced from it (p. 102: "Теорема 1 следует из этого предложения", "Theorem 1 follows from this proposition").
* p. 102: "Например, следующее множество является множеством единственности для класса 𝓗_1:" ("For example, the following set is a uniqueness set for the class 𝓗_1:")
  E_1 = E ∪ ∪_n ∪_{m ≥ 2^{2^{2n}n²}−1} exp[(3/2^{n+2} ± 2^{−n−2}·S_n(m))πi] with β_n = π/2^n, S_n(m) = Σ_{k=2^{2^{2n}n²}}^m 1/(k log²k) divided by the full sum.
* p. 108: "В §3 мы видели, что если c_k^n удовлетворяют определенным условиям густоты вблизи своих пределов b_n, то множество E … будет множеством единственности для класса 𝓗_1."
  ("In §3 we saw that if the c_k^n satisfy certain conditions of density near their limits b_n, then the set E … is a uniqueness set for the class 𝓗_1.")
* p. 115, after Theorem 2 ("Let E be a countable closed subset of T. If {a ∈ E : por_a E = 0} is finite, then E ∈ S_3"): "Мы не знаем, верно ли обратное, но в §6 мы докажем одно утверждение
  в противоположном направлении (лемма 18)." ("We do not know whether the converse is true, but in §6 we shall prove one statement in the opposite direction (Lemma 18).")
* p. 118: "Особенно интересно свойство F_a^E ∈ L¹(T), поскольку все нетривиальные (т.е. имеющие меру нуль) множества единственности для класса 𝓗_1, построенные до сих пор (см. [1] и §3),
  имеют (как явствует из их построения) бесконечно много точек a, для которых функция F_a^E суммируема." ("Especially interesting is the property F_a^E ∈ L¹(T), because all non-trivial
  (i.e. of measure zero) uniqueness sets for the class 𝓗_1 constructed so far (see [1] and §3) have, as is clear from their construction, infinitely many points a for which F_a^E is
  summable.") This is a remark, not a question.
* p. 120: "**Следствие 2.** Carl∖S_3 ≠ ∅. Тем более (N∖U)∖S_3 ≠ ∅" ("Corollary 2. Carl∖S_3 ≠ ∅. A fortiori (N∖U)∖S_3 ≠ ∅"; N = null sets, Carl = Beurling-Carleson sets), proved with the set
  E = {1} ∪ {e^{iπ/2^n}} ∪ {exp[(3/2^{n+2} ± 2^{−n−2}Σ_{k=n²}^m k^{−2}/Σ_{k≥n²} k^{−2})πi] : m ≥ n²−1} and the words "Легко убедиться, что ∫F^E ≍ … < +∞" ("It is easy to see that ∫F^E ≍ … < +∞").

*Same sets, same classes.* All angles of these sets lie in [0, β_1] with β_1 < π, in the two examples in [0, π/2]. So (β_1, 2π) is a complementary arc with end point 1, and 1 is a unilateral limit
point. 𝓗_1 is H¹ of [G]. The pair (ν(I) = 0 for I ∈ 𝓛(E_1), ν̃|_{E_1} = 0) with ν = Im Φ dθ is the pair (Φ ∈ J_E, Re Φ|E = 0) of the claim. S_3 is defined on p. 109 "as in [1]", that is as in [G].
So the sets and the classes are the same as in the claim.

### 4.2 Where the printed proofs fail

*The arc on the other side of 1 (p. 104, first display).* The measure τ_j is carried by {b_{j+1}, …, b_{j+m_j}}. The function q_j' is bounded on {|θ| ≤ β_j} by C(b)·max_n sup F_{b_n}^{E_1}·o(B_j), and
this maximum is then computed from the arcs between the points c_k^n only. But {−β_j < θ < 0} lies in the arc (β_1, 2π), where F_{b_n}^{E_1} = |b_1−1|/(|b_1−b_n||1−b_n|) ≥ 1/β_n for n ≥ 2. This
tends to ∞ (for each fixed n ≥ 2 this function is bounded, as p. 103 says, but not uniformly in n), while var τ_j is bounded below by a positive constant. So the bound o(1) is not proved on this arc. A second defect on the same arc: the function p of p. 104 (0 on I_j, p_j' outside I_j)
jumps at −β_j, inside the arc, so it is not a step function on T∖E_1. The description in 5.5 of the claim is correct.

*p. 120.* The same arc is overlooked: E'_b = {e^{iπ/2^n} : n ≥ 2}, and F^E = sup_{a∈E'_b} F_a^E = +∞ on (π/2, 2π). On the same page, in the proof of Lemma 18, the author himself describes exactly this
effect, for points a_n → a: "Ясно, что тогда a — двусторонне предельная точка E (иначе на дуге I ∈ 𝓛(E) с концом в a имеем F_{a_n}^E|_I → +∞ (n → +∞))" ("It is clear that then a is a bilateral limit
point of E (otherwise F_{a_n}^E|_I → +∞ (n → +∞) on the arc I ∈ 𝓛(E) with an end point at a)").

*A smaller point, which has nothing to do with the position of the points (p. 103, (a)); not in the claim.* Lemma 3 (p. 89) gives a *complex* measure μ with S_μ(b) = 1. On p. 103 this is used as
P_μ(b) = 1 and P̃_μ(b) = 0, which is more. The measure is λ times a real one, and λ is not real in general: for β_n = π/2^n, j = 3, b = 0.2+0.1i I find P_μ(b) = 0.19−0.39i (A6). This can be repaired; the
proof of Remark D avoids it. I would not mention it on the sheet.

By 4.4 the first gap cannot be closed: for *every* set with (3.1)-(3.4) the conclusion of the Proposition is false.

### 4.3 Preparation for two independent proofs

E is any set as in (3.1)-(3.4), or the set of p. 120. E' = {1} ∪ {b_n}. The other points p_1, p_2, … of E are isolated, and every complementary arc except (β_1, 2π) is the arc to the right of exactly
one p_j.

*The functions F and v.* Let w(z) = (i(1−z)/(1+z))^{1/2}. It maps D onto the quadrant 0 < arg w < π/2; w(e^{iθ}) = tan(θ/2)^{1/2} > 0 for 0 < θ < π; w is purely imaginary on the lower half circle;
w(1) = 0, w(−1) = ∞. Let w_n = w(b_n). By (3.3) tan(β_{n+1}/2) ≤ ½tan(β_n/2), so w_{n+1} ≤ w_n/√2. Put

  F = w/(1+w)² · ∏_n (w−w_n)/(w+w_n),  v = w/(1+w).

For Re w ≥ 0 the factors of the product have modulus ≤ 1, and the product converges uniformly for |w| ≥ ε, for every ε > 0. So F and v are in A(D), both are real on the upper half circle, F = 0 on E' and
at −1, and F has no other zero on T.

*Local functions.* There is an absolute constant A such that for W = F or W = 1, every isolated point p = e^{iq} of E and every δ > 0 there is a real h ∈ C^∞(T), supported in the complementary arc to the
right of p, with

  ∫ W h dθ = 0,  h̃(p) = 1,  |H[h]| ≤ A on D ∪ T,  |H[h](z)| ≤ δ for z ∈ D ∪ T, |z−p| ≥ δ.

Proof. Fix ψ ∈ C_c^∞((1,2)), ψ ≥ 0, ψ ≢ 0. Put V(θ) = sψ((θ−q)/s) and h = −cV'/W with small s > 0. By (1.c), −(V')~(q) = (1/4π)∫ V(θ) sin^{−2}((θ−q)/2) dθ ≥ (1/π)∫ ψ(t)t^{−2} dt =: κ_0 > 0. As
1/W = 1/W(q) + O(s) on supp V, one can choose c with h̃(q) = 1 and |c| ≤ 2|W(q)|/κ_0 if s is small. Then |h| ≤ C and |h'| ≤ C/s with C depending only on ψ, and supp h ⊂ (q+s, q+2s). At points at
distance ≥ s from supp h, |h̃| ≤ (1/2π)·s·C·(2/s). At the other points |h̃(x)| ≤ (1/2π)∫_{|θ−x|<2s} |h(θ)−h(x)|·2/|θ−x| dθ ≤ 4C/π. This gives |H[h]| ≤ A. For |z−p| ≥ δ,
|H[h](z)| ≤ (1/2π)·s·C·2/(δ−2s) → 0 as s → 0. ∎

Choose δ_j > 0 so small that the discs Δ_j = {|z−p_j| < δ_j} are pairwise disjoint and Δ_j ∩ E = {p_j}; then δ_j → 0. Let h_j be the local function for p_j with |H[h_j]| ≤ ε2^{−j} outside Δ_j (ε > 0 to be
chosen).

### 4.4 Proof A: the set on p. 102 is not in U (elementary; no Lemma 3 of the claim, no duality, no theorem on S_3)

Take W = F and ε = 1/2. Let G = a_0 + a_1v + a_2v² + a_3v³ with real a_i. The matrix (h̃_j(p_i))_{i,j} is Id + R with ‖R‖ ≤ Σ 2^{−j−1} = 1/2 on ℓ^∞. Let t ∈ ℓ^∞ be the solution of
Σ_j h̃_j(p_i)t_j = G(p_i), and put

  K = G + i Σ_j t_jH[h_j],  Φ = F·K.

Every z lies in at most one Δ_j, so K is bounded. A point outside E' has a neighbourhood that meets only finitely many Δ_j, so the series converges uniformly there and K is continuous there. As F is
continuous and F = 0 on E', Φ ∈ A(D).

* Re Φ = 0 on E: on E' because F = 0; and Re K(p_i) = G(p_i) − Σ_j t_jh̃_j(p_i) = 0, while F is real on the upper half circle.
* On the upper half circle Im Φ = FΣt_jh_j. The complementary arc to the right of p_j meets only supp h_j, and ∫Fh_j = 0. So ∫_ℓ Im Φ = 0 for every complementary arc ℓ ≠ (β_1, 2π).
* Φ(0) = 0 means two real linear conditions for (a_0, …, a_3). So there is a solution for which G is not constant; take it. Then ∫_T Im Φ = 2π Im Φ(0) = 0, and the integral over (β_1, 2π) is 0 too.
* Φ ≠ 0: on the lower half circle all h_j vanish, so iΣt_jH[h_j] = −Σt_jh̃_j is real there. If Φ = 0, then K = 0 and G is real on the lower half circle. But G is real on the upper half circle as well, so
  G would be constant.

So Φ ∈ J_E, Φ ≠ 0, Re Φ|E = 0, that is E ∉ U by (1.a). In the language of [V]: ν = Im Φ dθ is not 0, ν(I) = 0 for all I ∈ 𝓛(E_1), and ν̃ = −Re Φ = 0 on E_1. This contradicts the Proposition directly. ∎

(The proof uses about β_n only Σβ_n^{1/2} < ∞. It also gives Im Φ = 0 on E.)

### 4.5 Proof B: the set is in S_3 (no Lemma 3, no duality)

We show: there is C such that for every real f ∈ C(E), |f| ≤ 1, there is Φ ∈ J_E with |Φ| ≤ C and |f − Re Φ| ≤ 1/2 on E. Iteration then gives (1.b).

*Step 1, on E'.* Let B_n(w) = ∏_{k≠n}(w−w_k)/(w+w_k) and f_n = (B_n(w)/B_n(w_n))·4ww_n/(w+w_n)². As w_{n+1} ≤ w_n/√2, |B_n(w_n)| is bounded below and Σ_n|f_n| ≤ C_1 for Re w ≥ 0; f_n(w_k) = δ_{nk};
f_n is real for w > 0 and tends to 0 at w = 0 and w = ∞. Put Φ_1 = f(1) + Σ_n(f(b_n)−f(1))f_n∘w − F·(c_0+c_1v) with real c_0, c_1 such that Φ_1(0) = 0; this is possible because v(0) ∉ R and F(0) ≠ 0. The
series converges uniformly because f(b_n) → f(1). So Φ_1 ∈ A(D), |Φ_1| ≤ C_2, Φ_1 is real on the upper half circle (hence Φ_1 ∈ J_E, the last arc again by Φ_1(0) = 0), and Re Φ_1 = f on E'.

*Step 2, on the isolated points.* g = f − Re Φ_1|E vanishes on E', so g(p_j) → 0. Take W = 1. Then Φ_2 = −iΣ_j g(p_j)H[h_j] converges uniformly, Φ_2 ∈ J_E, |Φ_2| ≤ (A+1)(1+C_2), and Re Φ_2 = Σ g(p_j)h̃_j
differs from g on E by at most ε(1+C_2), which is ≤ 1/2 for small ε. Take Φ = Φ_1 + Φ_2. ∎

By [G] (16) (or Lemma 1(d) of the claim) this shows again that E ∉ U. The set of p. 102 has porosity 0 at every b_n, n ≥ 2 (gap/distance ~ 1/(m log m)). So this very set is a countable set in S_3 with
infinitely many points of zero porosity: the converse of [V], Theorem 2 (p. 115) is false. This answer does not depend on the disputed example. It also follows from Theorem 1 of the claim alone: take
the example of [V], p. 118 (a two-sided sequence that has l gaps of length 1/(l2^l) for each l; porosity 0 at the limit point a, but ∫F_a^E = ∞) and put small copies of it at the points of a convergent
sequence; then E_* has at most one point.

### 4.6 What remains true

Remarks C and D are not a part of the claim. I am the only one who checked them; a second agent should read them before they are used in public.

*Common step.* As in [V], p. 100, S_ν(z) = (1/2π)∫(e^{iθ}+z)/(e^{iθ}−z) dν, and ν̃(a) is the angular limit of Im S_ν at a. For a point b = e^{iβ} of T I write κ_b for κ_β. Let E_1 be countable and closed, ν ∈ M(T) (a real measure),
ν(I) = 0 for I ∈ 𝓛(E_1), ν̃ ≡ c on E_1. By [V], Lemma 10, ν has no atom in E_1, so |ν|(E_1) = 0. Let ±δ ∈ E_1, 0 < δ < π, let b ∈ E_1 have an angle in (−δ,δ), and let F_b(ℓ) ≤ ω for all gaps ℓ ⊂ (−δ,δ). Then, with
Y = [δ, 2π−δ],

  (C) |2πc − ∫_Y κ_b dν| ≤ 8ω‖ν‖.

Proof. For z = rb, 0 < r < 1, and ζ, ζ' in a gap ℓ: |(ζ+z)/(ζ−z) − (ζ'+z)/(ζ'−z)| = 2r|ζ−ζ'|/(|ζ−z||ζ'−z|) ≤ 8F_b(ℓ), because |ζ−z| ≥ ½|ζ−b| and κ_b is monotone on ℓ. As ν(ℓ) = 0, the part of
∫ Im((ζ+z)/(ζ−z)) dν over (−δ,δ) is at most 8ω‖ν‖. Let r → 1: the whole integral tends to 2πν̃(b) = 2πc, and on Y the kernel tends to κ_b uniformly. ∎

* **Remark C.** *[V], Theorem 1 (p. 100) is true: for every infinite closed E there is a countable closed E_1 with E_1' ⊂ E such that ν ∈ M(T), ν(I) = 0 ∀I ∈ 𝓛(E_1), ν̃|_{E_1} ≡ c imply ν = 0. Hence Theorem 1' (p. 105)
  and the Corollary on logarithmic potentials (p. 107) are true too*, because they are deduced there from Theorem 1 with the same set. (The printed proof of Theorem 1 goes through the Proposition. Remark D below does not
  replace it, because the points b̄_n need not be in E.) Proof. After a rotation and a reflection E contains 0 and points b_k ↓ 0. Let δ_m ↓ 0
  be not among the b_k, Y_m = [δ_m, 2π−δ_m], Q_α(θ) = Im((e^{iθ}+α)/(e^{iθ}−α)).
  (1) The pairs (Σc_kκ_{b_k}|_{Y_m}, Σc_k), finite sums with b_k < δ_m, are dense in C(Y_m) × R. If (σ,s) annihilates them, then 𝓕(z) = ∫(e^{iθ}+z)/(e^{iθ}−z) dσ is analytic near 1 and equals −is at e^{ib_k} → 1, so
  𝓕 ≡ −is; 𝓕(0) = σ(Y_m) is real, so s = 0, 𝓕 ≡ 0, σ = 0.
  (2) Let (α_m) contain every point of a countable dense subset of D infinitely often. By (1) there are finite sums (b_k < δ_m) with |Σ_k c_{m,k}κ_{b_k} − Q_{α_m}| ≤ 1/m on Y_m and |Σ_k c_{m,k} − 1| ≤ 1/m. Let
  C_m = 1 + Σ_k|c_{m,k}|.
  (3) As in (5.2) of the claim, but on both sides of 0, there is a countable closed E_1 with E_1' = {0} ∪ {b_k}, ±δ_m ∈ E_1 for all m, and F_{b_k}(ℓ) ≤ 1/(mC_m) for all k, m and all gaps ℓ ⊂ (−δ_m, δ_m):
  take |ℓ| ≤ ζ_i·dist(ℓ, {0} ∪ {b_k : k ≥ 1})² for the gaps between ±δ_i and ±δ_{i+1}, with ζ_i small enough for C_1, …, C_i; the distance to each b_k is at least the distance to the whole set.
  (4) Multiply (C) for b = b_k, δ = δ_m by c_{m,k} and add: |2πcΣ_kc_{m,k} − ∫_{Y_m}Σ_kc_{m,k}κ_{b_k} dν| ≤ 8‖ν‖/m. Let m → ∞ with α_m = α fixed: ∫_T Q_α dν = 2πc. This holds for a dense set of α, hence for all α ∈ D;
  α = 0 gives c = 0. So the conjugate Poisson integral of ν is 0, ν is a multiple of dθ, and ν(I) = 0 gives ν = 0. ∎
* **Remark D.** *Let (3.1)-(3.5) hold. Then the conclusion of the Proposition on p. 101 is true for the set E_1 ∪ Ē_1, Ē_1 = {z̄ : z ∈ E_1}. In particular the set of p. 102 becomes a uniqueness set for 𝓗_1 if the complex
  conjugate points are added* (it satisfies (3.5), as [V] says; I checked this). Proof.
  (1) If ℓ is a gap between β_{n+1} and β_n, then F_{b_k}(ℓ) ≤ max(F_{b_n}(ℓ), F_{b_{n+1}}(ℓ)) for all k, F_{b_k}(ℓ̄) ≤ F_{b_k}(ℓ), and B_n increases for large n. So (C) holds with δ = β_j, b = b_k, k > j, ω = C/B_j.
  (2) Put x = cot(θ/2), A_k = cot(β_k/2), M = cot(β_j/2), n = m_j, x_j = sin(β_j/2). Then Y_j = [β_j, 2π−β_j] is {|x| ≤ M} and κ_{b_k} = (A_kx+1)/(x−A_k) = A_k + (A_k²+1)/(x−A_k). Fix ξ ∈ C with y = |Im ξ| > 1. Let
  T(x) = T_n(x/M) (Chebyshev), Π(x) = ∏_{k=j+1}^{j+n}(x−A_k), R(x) = (x−ξ)^{−1}(1 − T(x)Π(ξ)/(T(ξ)Π(x))). R vanishes at ∞ and has only simple poles, at the A_k, with residues d_k. Let t_k = d_k/(A_k²+1). As κ_{b_k} = ∓i at x = ±i,

    Σt_kκ_{b_k} = R(x) − ½(R(i)+R(−i)),  Σt_k = (R(−i)−R(i))/(2i).

  By (3.3) A_{j+i} ≥ 2^iM, so |Π(ξ)/Π(x)| ≤ C(ξ) for |x| ≤ M and for x = ±i. By the choice of m_j = ⌈(2 log(1/x_j) + log log(1/x_j))/x_j⌉: |T| ≤ 1 for |x| ≤ M, |T(±i)| ≤ Cx_j^{−2}log(1/x_j), |T(ξ)| ≥ cx_j^{−2y}(log(1/x_j))^y. So
  R(x) − 1/(x−ξ) → 0 as j → ∞, uniformly for |x| ≤ M and at x = ±i, and therefore

    (ξ²+1)Σt_kκ_{b_k} → K_ξ := (ξx+1)/(x−ξ) uniformly on Y_j,  (ξ²+1)Σt_k → 1.

  From |T(A_k)| ≤ (2A_k/M)^n and |A_k−A_l| = 2|b_k−b_l|/(|b_k−1||b_l−1|) one gets Σ|t_k| ≤ C(4/M)^nB_j/|T(ξ)| = o(B_j).
  (3) Multiply (C) by (ξ²+1)t_k, add, and let j → ∞: ∫_T K_ξ dν = 2πc. For b in the open set {b ∈ D : Im ξ < −1}, ξ = i(b+1)/(b−1), one has K_ξ = −i(e^{iθ}+b)/(e^{iθ}−b), so S_ν(b) = (1/2π)∫(e^{iθ}+b)/(e^{iθ}−b) dν = ic.
  By analyticity S_ν ≡ ic in D. S_ν(0) is real, so c = 0, S_ν = 0 and ν = 0. ∎ (Numerical check: A6.)
  So Vymenets' method does give explicit countable sets in U. Theorem 4(b) gives an explicit null set in U, as the claim says, but nobody should call it the *first* one.
* *[V], Corollary 2 (p. 120) is true.* The claim proves it in 5.6. The printed set works too if the complex conjugate points are added: then ∫F^E ≍ Σn^{−2} < ∞ as printed, and Corollary 1 applies.
* Lemma 18, Theorem 2, Carl ⊂ N∖U and the porosity results of [V] do not use the faulty displays.

### 4.7 Bourgain's theorem ([G], Theorem 3 = Theorem 5.1) is unaffected

In [G] 5.4 the set V is an open neighbourhood of E_0 in T, so it contains both sides of every limit point. *Every* arc of V_n∖E_0, V_n = {dist(·,E_0) < 1/n}, is cut into small arcs by points of e (5.4.2). So for each n there
are points of E on both sides within distance 1/n of the limit point, no arc like (β_1, 2π) with an end point at the limit point is left, and the smallness of the kernel (5.4(d)) is required only outside V_n. I read 5.1-5.5
with this in mind and found no trace of the defect. The remark on p. 562 ("take any E_0 whose E_0' is a singleton {a}…") is right with the sets E_c that come from this construction. It would be wrong if all E_c were on one side
of a and Σ|c−a|^{1/2} < ∞, by Theorem 2(a).

One harmless slip in 5.4.2, not worth a line on the sheet: the small arcs that touch ∂V_n are in 𝓛_Δ but they are not complementary arcs of E_Δ. It is enough to add the finitely many end points of V_n to e_Δ (and to let no
sequence accumulate at them).

### 4.8 Neutral sentence for the sheet

*Short form:*

> *Correction to the literature (22 December 2026).* As printed, the Proposition on p. 101 and the explicit null set on p. 102 of Yu. Vymenets, Zap. Nauchn. Sem. POMI 222 (1995), 78-123, are not correct: all points of these
> sets lie on one side of the limit point 1, the first display on p. 104 leaves out the complementary arc on the other side, and none of these sets is in U. The existence of countable uniqueness sets (Bourgain's theorem) is not
> affected. This correction was found by an AI system and checked by a second one, not by a human.

*Long form:*

> *Correction to the literature (22 December 2026).* As printed, the Proposition on p. 101 and the explicit null set on p. 102 of Yu. Vymenets, Zap. Nauchn. Sem. POMI 222 (1995), 78-123, are not correct: all points of these
> sets lie on one side of the limit point 1, and none of these sets is in U. (The first display on p. 104 leaves out the complementary arc on the other side of 1.) Both statements become true if the complex conjugate points are
> added to the set. The example on p. 120 has the same defect (that set is in S_3); the statement that it illustrates (there are closed null sets outside both U and S_3) is true. The existence theorems of the paper (Theorems 1
> and 1' and the corollary on logarithmic potentials), which are deduced there from this Proposition, remain true, with points on both sides of the limit point. Bourgain's theorem (Theorem 3 of the 1995 paper in Geom. Funct.
> Anal.) is not affected. The Russian original was read, not the English translation. This correction was found by an AI system and checked by a second one, not by a human and not by the author of the paper.

In the long form the sentences "Both statements become true …" and "The existence theorems … remain true" rest on Remarks D and C. Use the long form only after a second agent has checked these two remarks. The short form does not need them.

## 5. Computations rerun

*Rerun.* `sanity_checks.py` ran for 14 minutes (57 s of processor time). The output (`audit/rerun_sanity_checks.txt`) is identical to `sanity_checks.out`, apart from the added time lines.

*Own checks* (one core; scripts `audit/a1_…` to `audit/a6_…`, outputs `.txt`). They are not a part of any proof.

| Check | Method | Result |
|---|---|---|
| A1, Lemma 3 | Own implementation on the circle in exact rational arithmetic; 102 families (random, equal arcs, chains, combs, Whitney families of Cantor stages, a small search for bad cases), 8834 test points | No violation. max S = 3.25 (bound 13); max T/S among the points with S < 1/128 is 1.31 (bound 43) |
| A2, Theorem 2(b), (c) | Nevanlinna-Pick constants γ_N in 70 to 220 digits: smallest norm of Φ real on the arc, Φ(0) = 0, with values ±1 at N points | One-sided, β_k = π/2^k: γ_N = 3.2·10⁵, 4.7·10⁵, 6.2·10⁵, 6.8·10⁵ for N = 24, 32, 48, 64; the growth stops, as (b) predicts. This fits the exact value 7.6351·10⁵ for alternating signs on the complete sequence w_k = 2^{−k/2}, k ∈ Z (elliptic function sn, K'/K = 4π/log 2), which is also the maximum of Σ\|f_k\| (Section 4.4 of the claim) for this sequence. One-sided, b_k = (k+1)^{−4}: γ_24 = 1.0·10¹², unbounded. The points π/2^k inside the arc (−π/64, π/2) (two-sided case): γ_16 = 1.3·10²⁶ |
| A3, set of p. 120 | Function of Proof A for truncations with 22 to 1210 isolated points. Only g = Im Φ on T is computed; then ∫_ℓ g and p.v.∫g cot((p−θ)/2)dθ | Both are 0 up to 10^{−17} for *all* arcs ℓ and *all* p ∈ E; max\|g\| = 0.0378 on the lower half circle for all five truncations |
| A4, Lemma 7 | L¹(Y)-distance of a Poisson kernel to span{κ_{b_1}, …, κ_{b_n}}, by linear programming and by an exact formula for the dual problem (for the subspace Σc_k = 0) | The two methods agree to 4 or 5 digits. b_k = (k+1)^{−2}: 5.07 (n = 2), 1.06 (n = 200), 0.35 (n = 4000), tends to 0. b_k = 2^{−k}: stops at 3.12397. b_k = (k+1)^{−4}: stops at 5.187. Two-sided, 2^{−k}: 10^{−4} at n = 30 |
| A5, Section 7 | Step 1 in exact rational arithmetic (17 steps, k = 0, four choices of the ratios); N(b); the numbers of both examples | \|S_k\|/\|E_k\| between 0.82 and 0.84 (claimed ≥ 0.75); (7.1) holds with a factor ≥ 11 to spare; N(b)/η ≤ 2200 (bound about 2·10⁸); P_k log(1/η_k) ≥ 9.2, 16.9, 31, 57, 105, 193, 355 for i = 1, …, 7 |
| A6, Remark D and p. 103 (a) | The numbers t_k for β_n = π/2^n, j = 2, 3, 4, 5 (m_j = 5, 20, 56, 146), in 200 to 7500 digits; the measure of Lemma 3 of [V] for j = 3 | ξ = −2i: the maximal error on Y_j is 0.12, 0.015, 0.0029, 0.0005, and Σ\|t_k\|/B_j is about 10^{−2}, 10^{−12}, 10^{−45}, 10^{−154}. For b = 0.2+0.1i the printed measure has S_μ(b) = 1 but P_μ(b) = 0.19−0.39i |

A2 and A4 test the one-sided/two-sided difference on which the correction rests, by methods that do not use the proofs of the claim.

## 6. Literature check

**Result: Theorems 1-4 were not found in the literature.** One ingredient is classical and should be credited:

* *Akhieser's theorem* ([E], p. 2, with the reference to Akhieser's book and to Borwein-Erdélyi, *Polynomials and Polynomial Inequalities*, Corollary 4.3.4): for distinct real a_n outside [−1,1], the span of 1 and 1/(x−a_n),
  n ≥ 1, is dense in C[−1,1] if and only if Σ(a_n²−1)^{1/2} = ∞. A Möbius map takes Y_δ to [−1,1] and κ_{b_k} to A_k + C_k/(x−a_k), with (a_k²−1)^{1/2} comparable to b_k^{1/2}. So Lemma 7 is the L¹ version, with the constant
  tied to the coefficients. The proof in the claim is complete without the citation.

Papers on the classes or near them (in brackets: how I read them):
* [G] and [V] contain the previous results. The scheme of Corollary 5 and Theorem 1 (singular parts of the annihilating measures carried by a finite set ⇒ S_3) is that of [G] 4.5-4.7; new is Proposition 4. The full description of the
  annihilator in [VA], (1.3) on p. 129, says about the singular parts only that their supports lie in E' ([G] 4.4.1(a): in E'_b for one of them). Proposition 4 says more: no mass on {M_E = ∞}.
* [VA] (all pages) says on pp. 124 and 129 that a description of U is unknown, and proves a spectral synthesis theorem. On p. 126 it settles the smoother classes: for u ∈ C^s of the closed disc, 1 < s ≤ ∞, the uniqueness sets are
  exactly the closed sets that are not Beurling-Carleson sets. So the question of the sheet is special for C¹. This is worth a line on the sheet. On p. 125 («Конкретные примеры таких множеств построены в [2]», "Concrete
  examples of such sets are constructed in [2]") and p. 127 it refers to the examples of [V]; so these two sentences need Remark D too.
* Vymenets, thesis (1994; abstract on theses.fr only): existence of countable uniqueness sets and "conditions suffisantes géométriques pour non-unicité". **Not seen.** Also not seen: his candidate dissertation (1997) and the
  English translation of [V].
* Positive length only: Havin, "On the uncertainty principle in harmonic analysis" (2001 lecture; full text searched); Beliaev-Havin, Ark. Mat. 39 (2001) 223-243 (inspected; Riesz potentials); Ivashkovich-Rosay, arXiv:0902.4800
  (cites [G]; inspected); Baratchart-Bourgeois-Leblond, J. Funct. Anal. 270:7 (2016) 2508-2542, arXiv:1412.3283 (cites [G]; inspected).
* Dimension ≥ 3, positive measure (the counterexamples of Bourgain-Wolff and Wolff; I know them only through these texts): Tolsa, arXiv:2004.10721; Kenig-Zhao, "Interior and Boundary Unique Continuation", La Matematica 5:2 (2026),
  doi 10.1007/s44007-026-00218-9 (both inspected). Nothing on null sets in the plane.
* Hedenmalm, Math. Z. 281 (2015) 357-378, arXiv:1312.4348 (arcs, polyharmonic functions); Borichev-Tomilov, arXiv:1003.2805 (approach regions): inspected, unrelated to null sets E.
* R. Motta, arXiv:2604.12997 (April 2026, version 2 of 11 July 2026): discrete sets, Schwartz functions, meromorphic inner functions. The description in the claim is right. It does not mention [G].
* Titles or abstracts only, different questions: Aleksandrov-Kargaev, Algebra i Analiz 5:2 (1993) 1-73 (Hardy classes in the half-space); Bruna-Melnikov, "On translates of the Poisson kernel and zeros of harmonic functions", Bull. London
  Math. Soc. 39 (2007) 317-326; Kheifits, "Hardy classes and boundary properties of generalized harmonic functions in a half-space", J. Math. Sci. 85:5 (1997) 2208-2214. For Kheifits I found nothing on U or S_3.
* Citations: Crossref lists 8 papers that cite [G], OpenAlex 13, none after 2017; none cites [V] or [VA]. No erratum to [V] was found.

## 7. Required fixes

Before any public use:
1. **Theorem 2(b), definition of lacunary** (author 1): "E_* = {b_1, b_2, …} with distinct b_k and limsup_k |b_{k+1}−a|/|b_k−a| < 1". The proof covers this. As printed, (b) is true, but the "if and only if" after Theorem 2 needs
   the wider definition when c > π.
2. **Scope.** In every summary: partial results, no characterization; "sharp" = best possible for the family of all E with the given limit points. Delete "is described by two conditions" in Section 8.
3. **Carleson's condition.** Say that Theorem 1 does not contain it. The known necessary conditions for a null set in U are now two independent ones: E_* is infinite, and Σ|ℓ|log(1/|ℓ|) = ∞.
4. **Credit** Akhieser's theorem at Lemma 7.
5. **[V], p. 118** is a remark, not a question. Replace "it answers the point raised by Vymenets" by "it shows that the property which he found in all known examples is necessary". The sentence on p. 115 is an open point, and there
   "no" is an answer.
6. **The correction**: "as printed"; add what remains true (4.6); say that the translation was not seen. Theorem 4(b) must not be called the *first* explicit null set in U (Remark D).

Small points (none affects a theorem): author 2-6; "chordal distance" in the choice of δ_j in 4.3; both reasons for "≥ id_i" in 5.3; the superfluous sum at the end of 4.4; credit [G] 4.5-4.7 for the scheme of Theorem 1; the author of
arXiv:2604.12997 is Ricardo Motta, not "G. Motta"; git ignores `*.out`, so rename `sanity_checks.out` if it is to be kept.

*Sheet P128.* The location is Section 0.6. In the evidence, "there exist countable closed uniqueness sets for the logarithmic potential" is a true statement (Remark C), but its printed proof has the gap of 4.2, so the correction 4.8
belongs next to it. A second source for the openness is [VA], p. 124: "описание множеств единственности для гармонических функций класса C¹(Clos D) неизвестно" ("a description of the uniqueness sets for harmonic functions of the class
C¹(Clos D) is unknown").

## 8. Public sentences that I accept

*Status.* "OPEN. No characterization of U or of S_3 is known."

*Our progress* (label as on the other sheets, for example "partial results; generated by AI and checked by a second AI agent as a hostile referee; not checked by a human"):

1. "For a closed set E ⊂ T of length zero let M_E(x) = ∫_T dist(θ,E) sin^{−2}((x−θ)/2) dθ and E_* = {x ∈ E : M_E(x) < ∞}. If E_* is finite, then E ∈ S_3, hence E ∉ U. So a null set in U has infinitely many points x with M_E(x) < ∞.
   (By Carleson's theorem it is also not a Beurling-Carleson set; neither condition implies the other.)"
2. "Let E have length zero and let its second derived set E'' be finite and consist of one-sided limit points. If Σ_{b∈E_*} dist(b,E'')^{1/2} < ∞, then E ∉ U. If E'' is one point a and E_* converges to it geometrically (E_* is finite, or its
   points can be numbered so that limsup |b_{k+1}−a|/|b_k−a| < 1), then E ∈ S_3. Both conditions are best possible in the following sense: if b_k ↓ 0 and Σ b_k^{1/2} = ∞, then some countable closed set E on one side of 0 with
   E' = {0} ∪ {b_k} is in U; if sup b_{k+1}/b_k = 1, some such set is not in S_3. The theorem does not decide each individual set."
3. "For a non-empty closed set E ⊂ T the following are equivalent: E has only finitely many two-sided limit points; every image of E under a homeomorphism of T is in S_3; no such image is in U."
4. "Let E be a symmetric Cantor set of length zero whose j-th step removes the middle part of relative length ε_j, let P_k = ∏_{j≤k}(1−ε_j) and η_k = Σ_{j>k}ε_j². If Σε_j² = ∞, then E ∈ S_3. If Σε_j² < ∞ and limsup P_k log(1/η_k) = ∞, then
   E ∈ U. The remaining cases are not decided, except for Beurling-Carleson sets, which are not in U."
5. "The converse of a theorem of Vymenets is false: there is a countable closed set in S_3 with infinitely many points of zero porosity. (In 1995, p. 115, he writes that he does not know whether the converse is true.)"
6. The correction in 4.8.

*What remains:* "a characterization of U and of S_3. Open are, for example: an individual one-sided set with Σ b_k^{1/2} = ∞ (the size of the gaps matters); sets whose second derived set is infinite or has two-sided limit points; symmetric Cantor
sets between the two conditions of sentence 4."

## 9. Verdict

**VALID WITH MINOR FIXES** (fixes 1-6). Theorem 1 VALID; Theorem 2(a) VALID; 2(b) VALID WITH MINOR FIXES; 2(c) VALID; Theorem 3 VALID; Theorem 4 VALID; the correction to the literature CONFIRMED. The sheet stays **OPEN**, with partial progress
by this project.

## 10. Final paper

(22 December 2026, read from 13:50 to 14:25 UTC by the agent that wrote Sections 1-9; these sections are unchanged. BLIND.md was opened only for this part. "The paper" is the file in the first line of the table,
[V] is Vymenets, Zap. Nauchn. Sem. POMI 222 (1995), 78-123, as above. Numbers of theorems, sections and formulas are those of the paper.)

| File | Version that I read (sha256) |
|---|---|
| `papers/p128-null-sets-uniqueness-harmonic-functions.tex`, 13:26 UTC | `6ff48ad1040cb5d47af0a7629bfa7a98c1cb065d9525ed42b88d79fa87c790e2` |
| the same, `.pdf`, 19 pages (agrees with a new compilation of the tex file) | `5a68a244d001e2eaa6f2edf7c57aa21717ab2d25f23c00be278f53b7ce16ee41` |
| `SHEET-TEXT.md` | `aadb9bbd78cd3fb60df9bbfb0be58f28ae3d36983485a49cbf8e60be73b6ccb4` |

### 10.1 Verdict

**VALID WITH MINOR FIXES.**

* *Proofs.* I found no wrong step and no gap. Theorems 1-4, Proposition 11, Corollaries 12 and 23 and all lemmas, examples and remarks are right as stated, with all constants. The proofs taken from BLIND.md and the
  rewritten passages are right in their present form.
* *One statement outside the proofs is wrong (Fix 1).* The last item of the list in Section 1.4 counts the symmetric Cantor sets with Σε_j² < ∞, ΣP_k = ∞ and limsup P_k log(1/η_k) < ∞ among the sets that cannot be decided. For U this
  is right, for S_3 it is wrong: *a symmetric Cantor set of length zero with Σε_j² < ∞ is never in S_3.* This follows from Lemma 18 of [V], which the paper cites, and it has a proof of half a page with the tools of the paper. So
  Theorem 4(a) can be stated as "E ∈ S_3 if and only if Σε_j² = ∞". The same defect is in SHEET-TEXT.md and in my own Section 8 (sentence 4 and "What remains"); these two sentences of Section 8 are replaced by S4 and S6 below.
* *Fixes 2-6* change the wording in the abstract, in Sections 1.4 and 9 and in the Provenance.
* *The question itself stays OPEN, and the reader sees this at once*: in the paper in the fourth sentence of the abstract, in the italic sentence of Section 1.1 and in Section 1.4; on the sheet in the verdict, in the label and the
  first paragraph of "Our progress" and in "What stays open".
* *Correction of Vymenets on the sheet:* I recommend the **long form** (10.5).

### 10.2 Step-by-step check

I read the tex file completely three times and recomputed every display.

| Place | Result | What I recomputed |
|---|---|---|
| 1.2: positive porosity gives M_E = ∞; the set {0} ∪ {1/log(n+2)} | OK | ∫_J dist(θ,E) dθ ≥ \|J\|²/4 and sin^{−2} ≥ 4/r². The n-th gap is ≍ 1/(n log² n), so Σ\|ℓ\| log(1/\|ℓ\|) ≍ Σ 1/(n log n) = ∞, and 0 is unilateral, so E_* = ∅ |
| (2.1)-(2.4) | OK | q_r' = (α cos s − 1)/(α − cos s)² and (α − cos s) ∓ (α cos s − 1) = (α ± 1)(1 ∓ cos s); (2.3) by dominated convergence; the sign in (2.4) by hand and numerically |
| Lemmas 5, 6 | OK | the arc between x, y ∈ E is a union of gaps and a null set; (d): bounded functional against a double pole |
| Lemma 7 | OK | Φ − iH[g] is a real constant and purely imaginary at 0; the double integral over a gap is ∫_ℓ dist(t,E)/(2 sin²) dt; the bound is uniform in r, so the limit r → 1 is allowed |
| (3.1), (3.2), Lemma 8 | OK | \|W\| = dist(W,E) ≤ L/4 ≤ π/2; 2\|W\|·4π²/ρ² gives 8π²; an arc with dist(x,W) < δ/2 has \|W\| < δ/2 and lies in O |
| Lemma 9 | OK | (3.3): 5·2^{−i}, sum 10; 1 + 10 = 11 (W_n itself is one of the arcs with j ≥ n); 4·11 = 44; 4S < 1/2; 2·4·10 = 80, 81 |
| Lemma 10, Proposition 11, Corollary 12 | OK | ρ/4 ≤ \|x−θ\| ≤ ρ on supp v_W; x ∈ W: the part \|θ−x\| ≥ \|W\| vanishes; Σ\|W\|² ≤ \|O\|²; 46·16 = 736; [Ru91, 4.13] in both directions |
| Theorem 1, Remarks 13, 14 | OK | finite-dimensional space of measures; double poles; the two cases \|ℓ\| ≤ δ and \|ℓ\| > δ |
| Lemmas 15, 16 | OK | \|w+σ\| ≥ \|w\|; \|k̃\| ≤ (88+2)A_1C_F r; h̃_1(p) ≥ a_1/32; (32/a_1)(2A_1 + 44A_1 + 1) = A_2 |
| 5.3 (Theorem 2(a)) | OK | at most two Δ_j contain a point; N² = 0; (1+A_2)ε_0 = 1/4; the limit in (5.3) is row l of (5.2); at most four h_j on a gap; one kernel vector h_0 |
| 5.4 (Theorem 2(b)) | OK | β, C_1 = 8/(β(1−q)); the new numbering changes only finitely many indices; the last gap by ∫_T Im Φ = 0 |
| 6.1, (6.2)-(6.4) | OK | (6.3) holds even with ζ_j/2; (6.4) for every k; E_* = {b_k}. The construction without the auxiliary set Q is complete |
| Lemma 17 | OK | 𝓕(1/z̄) = −conj 𝓕(z); zeros w(e^{ib_k}) ≍ b_k^{1/2} in the right half-plane against the Blaschke condition |
| 6.3 (a set in U) | OK | ζ_j ≤ s_c²/(cmC_m) for j ≥ m; 1/m + 1/(2m) ≤ 2/m; the part over (0,b_m) is at most b_m max P_α |
| 6.4 (a set outside S_3) | OK | the gaps of G_1 lie in intervals with b_{j+1} < (9/8)b_{k_i}, so their ζ_j tend to 0; the integral over G_2 is at most π²/i |
| (6.6), Examples 18, 19 | OK | gap length ζ_jt_i²/4; d_j(2 + log(16/(ζ_jd_j²))); Example 19: b_{k+1}/b_k = 1 − 1/(8i), and the sum over d_j log(1/(ζ_jd_j)) converges |
| Remark 20 | OK | identity theorem at 1; the points −b_m are needed so that the gaps split at ±b_m |
| Theorem 3 | OK | (iii) ⇒ (i), Case 1: \|h(T∖P)\| = π, so \|h(P)\| = π; Case 2: h(E) ⊃ E_1 ∈ U |
| Theorem 4(a), as printed | OK | ∫ over ℓ_j(x) is at least ε_j². See Fix 1 for the converse |
| Theorem 4(b) | OK | Step 1: (qη)^{1/2} + 2ϑ(q+1) ≤ 1/8 + 1/8, and 1/12, 1/24; Step 2: 2Σ(m−9/16)^{−2} = 12.43 ≤ 16; Step 3: π/(2ϑ_1L_k); Step 4: 2/p − 3pL_0P_k log(1/η_k)/(16π) |
| 8.3, Examples 21, 22 | OK | Abel summation and the three parts of the sum; log(P_k/P_n) ≤ 2((n−k)η_k)^{1/2} ≤ 2 for k < n ≤ k + 1/η_k; Example 21: η_k ≤ 1/(k+1), P_k ≥ c(log(k+1))^{−1/2}; Example 22: porosity 0 at points with alternating letters |
| Section 9, Corollary 23 | OK | read again with the page images of [V], pp. 100-104, 107, 108, 115, 118-120; wording: Fix 3 |
| "What remains true" | OK as an idea | (2) and (3) are Remarks D and C of 4.6; two additions: Fix 4 |

### 10.3 Fix 1: symmetric Cantor sets and S_3

*Statement.* Let E be as in Theorem 4 and Σε_j² < ∞. Then E ∉ S_3.

*First proof, by Lemma 18 of [V], p. 119* (E a null set, a_n ∈ E pairwise different, all F_{a_n}^E ∈ L¹(T), and the family {F_{a_n}^E} uniformly integrable; then E ∉ S_3). Let ε_j ≤ 1/8 for j > k_0. For a point x of a fixed arc of generation
k_0 write down for j > k_0 the letter L or R, the side on which x lies in step j. Take infinitely many points a_n ∈ E in this arc for which no letter occurs three times in a row. By (8.8) in 1i, dist(a_n, ℓ_j(a_n)) ≥ L_{j−1}/24 for all
j > k_0 and dist(a_n, ∂I_k(a_n)) ≥ L_k/24 for all k ≥ k_0. So, as in Step 2 of 8.2, ∫_{E_k} F_{a_n}^E dθ ≤ Cη_k for all k ≥ k_0 and all n, and F_{a_n}^E ≤ C(k) on T∖E_k. As η_k → 0, the family is uniformly integrable. ∎

*Second proof, with the tools of the paper:* the new subsection in 1i below. It is a variant of 6.4: two points b ≠ b* of E, very close to each other, for which the small gaps are invisible in the sense of Step 2 of 8.2.

I found this during the reading; it is not in BLIND.md. Only I have checked the second proof (three times by hand; the distances and both parts of the estimate also numerically, A7 H). **The writer has to check it before it is printed.** If
there is no time for this, use the minimal variant at the end of 10.4.

A consequence that may be added (optional) after Theorem 4: `So the converse of Theorem~\ref{thm:finite} is true for these sets: $E\in S_3$ if and only if $E_*$ is finite.` (If Σε_j² = ∞, the proof in 8.1 gives E_* = ∅.)

### 10.4 Old and new wording for the paper

All strings below are also in `audit/final_paper_fixes.py`. Every old string occurs exactly once in the version that I read. The script applies them to copies (`python3 final_paper_fixes.py OUTDIR full` or `minimal`); it does not change the
paper. I compiled both copies: no warnings, no undefined references, no overfull boxes; 20 pages (full), 19 pages (minimal).

#### Fix 1 (Theorem 4(a) as an equivalence)

**1a.** Abstract, (4).

Old:

```latex
(4)~For symmetric Cantor sets we give a condition that implies $E\in S_3$ and a condition that implies $E\in U$.
```

New:

```latex
(4)~A symmetric Cantor set of length zero, for which step $j$ removes the middle parts of relative length $\eps_j$, is in $S_3$ if and only if $\sum_j\eps_j^2=\infty$; we also give a condition which implies that it is in $U$.
```

**1b.** Theorem 4(a).

Old:

```latex
\item[(a)] If $\sum_j\eps_j^2=\infty$, then $E\in S_3$.
```

New:

```latex
\item[(a)] $E\in S_3$ if and only if $\sum_j\eps_j^2=\infty$.
```

**1c.** Section 1.2, the paragraph after Theorem 4.

Old:

```latex
The remaining cases are not decided by Theorem~\ref{thm:cantor}. An example is $\eps_j=1/(j+1)$, where
```

New:

```latex
If $\sum_j\eps_j^2<\infty$, $\sum_kP_k=\infty$ and $\limsup_kP_k\log(1/\eta_k)<\infty$, then $E\notin S_3$, but Theorem~\ref{thm:cantor} does not decide whether $E\in U$. An example is $\eps_j=1/(j+1)$, where
```

**1d.** Section 1.3, first paragraph.

Old:

```latex
In the opposite direction he gave a condition for $E\notin S_3$ \cite[Lemma~18, p.~119]{Vy95a}.
```

New:

```latex
In the opposite direction he gave a condition for $E\notin S_3$ \cite[Lemma~18, p.~119]{Vy95a}; the sets of Theorem~\ref{thm:cantor} with $\sum_j\eps_j^2<\infty$ satisfy it.
```

**1e.** Section 1.4, first sentence.

Old:

```latex
As far as we know, Theorems~\ref{thm:finite}--\ref{thm:cantor} are new.
```

New:

```latex
As far as we know, Theorems~\ref{thm:finite}--\ref{thm:cantor} are new. (That $\sum_j\eps_j^2<\infty$ implies $E\notin S_3$ in Theorem~\ref{thm:cantor}(a) also follows from \cite[Lemma~18]{Vy95a}.)
```

**1f.** Section 1.4, last item of the list.

Old:

```latex
\item symmetric Cantor sets with $\sum_j\eps_j^2<\infty$, $\sum_kP_k=\infty$ and $\limsup_kP_k\log(1/\eta_k)<\infty$.
```

New:

```latex
\item for symmetric Cantor sets with $\sum_j\eps_j^2<\infty$, $\sum_kP_k=\infty$ and $\limsup_kP_k\log(1/\eta_k)<\infty$, whether $E\in U$ (they are not in $S_3$ by Theorem~\ref{thm:cantor}(a)).
```

**1g.** Heading of Section 8.1.

Old:

```latex
\subsection{Notation and proof of (a)}
```

New:

```latex
\subsection{Notation and proof of the first half of (a)}
```

**1h.** End of Section 8.1.

Old:

```latex
So $E_*=\emptyset$, and $E\in S_3$ by Theorem~\ref{thm:finite}. This proves (a).
```

New:

```latex
So $E_*=\emptyset$, and $E\in S_3$ by Theorem~\ref{thm:finite}. This is the first half of (a); the second half is proved in Section~\ref{ss:cantornotS}.
```

**1i.** New subsection between 8.2 and 8.3 (the old 8.3 becomes 8.4; all references are by labels). The old string is the heading of the old 8.3; it stays after the new text.

Old:

```latex
\subsection{Beurling--Carleson sets and examples}\label{ss:BC}
```

New:

```latex
\subsection{Proof of the second half of (a)}\label{ss:cantornotS}

Let $\sum_j\eps_j^2<\infty$. We show that $E\notin S_3$. As in the proof of (b), distances between points of the initial arc are measured along this arc, and $C$ denotes constants that depend only on $L_0$.

Suppose that $E\in S_3$. As in Section~\ref{ss:notS} there is $C_0$ such that every $f\in C(E)$ with $|f|\le1$ is $\Ree\Phi|_E$ for some $\Phi\in\J_E$ with $\|\Phi\|\le C_0$. Let $k$ be so large that $\eps_j\le1/8$ for $j>k$, let $n\ge1$, and let $I$ be an arc of generation $k$. For $x\in E\cap I$ and $j>k$ let the \emph{letter of $x$ in step $j$} be $\mathsf L$ or $\mathsf R$ if $I_j(x)$ is the left or the right one of the two arcs of generation $j$ in $I_{j-1}(x)$. Let $b\in E\cap I$ be the point with the letters $\mathsf{LRLR}\dots$, and let $b^*\in E\cap I$ be the point which has the same first $2n$ letters and then the letters $\mathsf{RLRL}\dots$. Then $0<|b-b^*|\le L_{k+2n}\le4^{-n}L_k$. We claim that for $x\in\{b,b^*\}$
\begin{equation}\label{eq:letters}
\dist(x,\ell_j(x))\ge\tfrac1{24}L_{j-1}\ \text{ for all }j>k\quad\text{and}\quad\dist(x,\partial I)\ge\tfrac1{24}L_k .
\end{equation}
No letter of $x$ occurs three times in a row. Let the letter of $x$ in step $j$ be $\mathsf L$; the other case is symmetric. Let $i\in\{1,2,3\}$ be the smallest number for which the letter in step $j+i$ is $\mathsf L$. Then the right end point of $I_{j+i-1}(x)$ is the left end point of $\ell_j(x)$, and $x$ is in the left one of the two arcs of generation $j+i$ in $I_{j+i-1}(x)$. So
\[
\dist(x,\ell_j(x))\ge L_{j+i-1}-L_{j+i}\ge\tfrac12L_{j+i-1}\ge\tfrac12\big(\tfrac7{16}\big)^3L_{j-1}\ge\tfrac1{24}L_{j-1}.
\]
The second estimate in \eqref{eq:letters} is proved in the same way.

As in Step~2 of the proof of (b), \eqref{eq:letters} implies $\int_{E_k}\dist(\theta,E)\sin^{-2}((x-\theta)/2)\,d\theta\le C\eta_k$ for $x\in\{b,b^*\}$. Let $\Phi\in\J_E$, $\|\Phi\|\le C_0$, $\Ree\Phi(b)=1$ and $\Ree\Phi(b^*)=0$. We apply Lemma~\ref{lem:balanced} to $b$ and to $b^*$, where $G_1$ is the union of the gaps in $E_k$, and get
\[
1=\Ree\Phi(b)-\Ree\Phi(b^*)\le\frac{C_0}{2\pi}\int_{\T\setminus E_k}|\kappa_b-\kappa_{b^*}|\,d\theta+CC_0\eta_k .
\]
By \eqref{eq:letters} the points between $b$ and $b^*$ have distance at least $L_k/24$ from $\T\setminus E_k$. So, as in Section~\ref{ss:notS}, the last integral is at most $24\pi^2|b-b^*|/L_k\le24\pi^2\,4^{-n}$. We let first $n\to\infty$ and then $k\to\infty$ and get a contradiction. Hence $E\notin S_3$. \qed

\subsection{Beurling--Carleson sets and examples}\label{ss:BC}
```

#### Fixes 2-6

**2a.** Abstract. (The example on p. 102 and the one on p. 120; the README line on the sheet already says "two examples".)

Old:

```latex
We also correct a proposition and an example in the literature and say what remains true.
```

New:

```latex
We also correct a proposition and two examples in the literature and say what remains true.
```

**2b.** Section 1.4, the same.

Old:

```latex
a proposition and an example in \cite{Vy95a} are not correct as printed;
```

New:

```latex
a proposition and two examples in \cite{Vy95a} are not correct as printed;
```

**3.** Section 9, first paragraph. By (3.4) of [V] γ_0^n = ½(β_n + β_{n+1}), so the printed sets are a part of the sets in the paper, not all of them. (Corollary 23 is about the larger class, so nothing else changes.)

Old:

```latex
These are the sets in \cite[(3.1)--(3.4), p.~101]{Vy95a}.
```

New:

```latex
The sets in \cite[(3.1)--(3.4), p.~101]{Vy95a} are of this form; there the midpoint of $\beta_{n+1}$ and $\beta_n$ also belongs to the sequence.
```

**4a.** Section 9, "What remains true". The displayed inequality needs |ν|(E) = 0, and the reader is not told what has to be proved.

Old:

```latex
(the angular limit of the conjugate Poisson integral) has the constant value $\gamma$ on $E$.
```

New:

```latex
(the angular limit of the conjugate Poisson integral) has the constant value $\gamma$ on $E$. We have to show that $\nu=0$. By \cite[Lemma~10, p.~104]{Vy95a} $\nu$ has no atoms on $E$, so $|\nu|(E)=0$.
```

**4b.** Section 9, "What remains true", (3). ν is a measure, so the L¹ approximation of Remark 20 is not enough, and the term 2πγ has to be removed. The new text is right: let σ be a real measure on Y = [δ,2π−δ] and s ∈ R with ∫κ_{b_k}dσ + s = 0 for all b_k < δ. Then 𝓕(z) = (1/2π)∫_Y (e^{iθ}+z)/(e^{iθ}−z) dσ is equal to −is/2π at e^{ib_k} → 1, hence everywhere in the complement of the arc; 𝓕(0) is real, so s = 0, 𝓕 = 0 and σ = 0. So the pairs (Σc_kκ_{b_k}, Σc_k) are dense in C(Y) × R, and (P_α, 0) can be approximated.

Old:

```latex
For (3) one then proceeds as in Remark~\ref{rem:twosided}.
```

New:

```latex
For (3) one then proceeds as in Remark~\ref{rem:twosided}, but one approximates $P_\alpha$ uniformly on $[\delta,2\pi-\delta]$ and not only in $L^1$, by linear combinations of the functions $\kappa_{b_k}$ in which the sum of the coefficients is close to $0$ (because of the term $2\pi\gamma$). The same argument shows that this is possible.
```

**5a.** Provenance, first paragraph (the third agent did not see the second half of Theorem 4(a)).

Old:

```latex
A third AI agent, which saw only the statements, proved
```

New:

```latex
A third AI agent, which saw only the statements of the earlier version, proved
```

**5b.** Provenance, end of the second paragraph. The sentence on the writer's check must be true when it is printed.

Old:

```latex
The line-by-line check does not cover these passages in their present form. In other places only signs, constants and the wording were changed.
```

New:

```latex
In other places only signs, constants and the wording were changed. The second agent then read the complete new paper line by line and found no error in the proofs. The small changes that it asked for, mostly in Section~\ref{sec:corr}, are included here. It also added the second half of Theorem~\ref{thm:cantor}(a): the earlier versions contained only the implication from $\sum_j\eps_j^2=\infty$ to $E\in S_3$. The proof in Section~\ref{ss:cantornotS} was checked by the agent that wrote the paper, but not by the third agent.
```

**6a.** Section 1.4 (single sets of this kind are decided, for example Example 19).

Old:

```latex
In particular we cannot decide
```

New:

```latex
In particular we cannot decide in general
```

**6b.** Section 1.4, second item, goes with 6a.

Old:

```latex
\item in general, sets for which $E''$ is infinite or contains bilateral limit points;
```

New:

```latex
\item sets for which $E''$ is infinite or contains bilateral limit points;
```

#### Minimal variant of Fix 1

If the new subsection is not wanted, use the following three instead of 1a-1i, 5a and 5b. Theorem 4 and the abstract then stay as they are, apart from 2a.

**1c'.** Section 1.2, the paragraph after Theorem 4 (instead of 1c).

Old:

```latex
The remaining cases are not decided by Theorem~\ref{thm:cantor}. An example is $\eps_j=1/(j+1)$, where
```

New:

```latex
If $\sum_j\eps_j^2<\infty$, $\sum_kP_k=\infty$ and $\limsup_kP_k\log(1/\eta_k)<\infty$, then $E\notin S_3$ by \cite[Lemma~18, p.~119]{Vy95a} (applied to infinitely many points of $E$ that never lie three times in a row on the same side of the removed gaps), but Theorem~\ref{thm:cantor} does not decide whether $E\in U$. An example is $\eps_j=1/(j+1)$, where
```

**1f'.** Section 1.4, last item of the list (instead of 1f).

Old:

```latex
\item symmetric Cantor sets with $\sum_j\eps_j^2<\infty$, $\sum_kP_k=\infty$ and $\limsup_kP_k\log(1/\eta_k)<\infty$.
```

New:

```latex
\item for symmetric Cantor sets with $\sum_j\eps_j^2<\infty$, $\sum_kP_k=\infty$ and $\limsup_kP_k\log(1/\eta_k)<\infty$, whether $E\in U$ (if $\sum_j\eps_j^2<\infty$, then $E\notin S_3$ by \cite[Lemma~18, p.~119]{Vy95a}).
```

**5b'.** Provenance, end of the second paragraph (instead of 5a and 5b).

Old:

```latex
The line-by-line check does not cover these passages in their present form. In other places only signs, constants and the wording were changed.
```

New:

```latex
In other places only signs, constants and the wording were changed. The second agent then read the complete new paper line by line and found no error in the proofs. The small changes that it asked for are included here.
```

#### Optional

* Abstract, last two sentences. The paper has several theorems, and other papers of the collection use the plural: `The proofs were generated using Grok Bot using Grok Build. They are unrefereed and have not been checked by a human.`

### 10.5 SHEET-TEXT.md

*Covered by the theorems?* Yes, sentence by sentence: (a)(1) is Theorem 1; (a)(2) is Theorem 2 (with S3); (a)(3) is Theorem 3; (a)(4) is Theorem 4, but "The remaining cases are not decided" is wrong for S_3 (S4); the converse that fails is
Example 18; the idea of the proof and the credit are right (S5 adds Lemma 18 of [V]). (b)1, 2, 4, 5: right, compared with the page images (p. 533 is in Section 0.6 "Main Results"; pp. 124 and 126 of the paper in Algebra i Analiz). (c): S6.
(d): S7, S8; I parsed the yaml blocks after the changes, and the README text has none of the forbidden characters.

*Open?* Visible at once (see 10.1).

*Short or long form of the correction?* **Long form**, that is the block under "Alternative", with S1 and S2; the two paragraphs before it are then not used. Reasons: (1) the condition of 4.8 is fulfilled, because the author of the claim checked
Remarks C and D in SECOND-READING.md. (2) A public correction to the paper of another author should say in the same place what remains true. (3) Only the long form mentions the example on p. 120, which the paper and the README line name.
(4) The short form needs the additional paragraph on the logarithmic potential anyway. The final text is:

```latex
{\sloppy \emph{Correction to the literature (22~December 2026).} As printed, the Proposition on p.~101 and the explicit null set on p.~102 of Yu.~Vymenets, Zap. Nauchn. Sem. POMI 222 (1995), 78--123, are not correct: all points of these sets lie on one side of the limit point \(1\), and none of these sets is in \(U\). (The first display on p.~104 leaves out the complementary arc on the other side of \(1\).) Both statements become true if the complex conjugate points are added to the set. The example on p.~120 has the same defect (that set is in \(S_3\)); the statement that it illustrates (there are closed null sets outside both \(U\) and \(S_3\)) is true. The existence theorems of the paper (Theorems \(1\) and \(1'\) and the corollary on logarithmic potentials, which contains the statement quoted above), which are deduced there from this Proposition, remain true, with points on both sides of the limit point. Bourgain's theorem (Theorem~3 of the 1995 paper in Geom. Funct. Anal.) is not affected. A proof that these sets are not in \(U\), and the ideas of the proofs of what remains true, are in Section~9 of the paper named under ``Our progress''. The Russian original was read, not the English translation. This correction was found by an AI system and checked by a second one, not by a human and not by the author of the paper.\par}
```

The corollary on p. 107 of [V] contains the statement on the sheet (f ∈ C(T), f = U^f = 0 on the set ⇒ f = 0), so the insertion S1 is right. The short form is also correct. If it is used, add at its end: `The example on p.~120 has the same
defect (that set is in \(S_3\)), but the statement that it illustrates is true.`

*Old and new wording.* S1-S8 can be used with both variants of Fix 1, because S4-S8 are also right with [V], Lemma 18, alone. With the minimal variant delete the word "also" in S5 and S8 and the last sentence in the brackets of S5. S9 only with
the full variant.

**S1.** (b)3, long form of the correction.

Old:

```text
the corollary on logarithmic potentials), which are deduced there from this Proposition, remain true, with points on both sides of the limit point.
```

New:

```text
the corollary on logarithmic potentials, which contains the statement quoted above), which are deduced there from this Proposition, remain true, with points on both sides of the limit point.
```

**S2.** (b)3, long form of the correction.

Old:

```text
is not affected. The Russian original was read, not the English translation.
```

New:

```text
is not affected. A proof that these sets are not in \(U\), and the ideas of the proofs of what remains true, are in Section~9 of the paper named under ``Our progress''. The Russian original was read, not the English translation.
```

**S3.** (a)(2).

Old:

```text
if \(b_k\) decreases strictly to \(0\) and \(\sum_kb_k^{1/2}=\infty\)
```

New:

```text
if \(b_k\in(0,2\pi)\) decreases strictly to \(0\) and \(\sum_kb_k^{1/2}=\infty\)
```

**S4.** (a)(4).

Old:

```text
If \(\sum_j\varepsilon_j^2=\infty\), then \(E\in S_3\). If \(\sum_j\varepsilon_j^2<\infty\) and \(\limsup_kP_k\log(1/\eta_k)=\infty\), then \(E\in U\). The remaining cases are not decided, except for Beurling--Carleson sets, which are not in \(U\).
```

New:

```text
Then \(E\in S_3\) if and only if \(\sum_j\varepsilon_j^2=\infty\). If \(\sum_j\varepsilon_j^2<\infty\) and \(\limsup_kP_k\log(1/\eta_k)=\infty\), then \(E\in U\). If \(\sum_j\varepsilon_j^2<\infty\) and this upper limit is finite, the theorem does not decide whether \(E\in U\); if \(\sum_kP_k<\infty\), then \(E\) is a Beurling--Carleson set and hence not in \(U\).
```

**S5.** (a), "Credit and what was known".

Old:

```text
As far as we know, (1)--(4) are new.\par}
```

New:

```text
As far as we know, (1)--(4) are new. (In (4), that \(\sum_j\varepsilon_j^2<\infty\) implies \(E\notin S_3\) also follows from Lemma~18, p.~119, of Vymenets. This implication was added after the blind reconstruction.)\par}
```

**S6.** (c), "What remains".

Old:

```text
symmetric Cantor sets between the two conditions of (4).\par}
```

New:

```text
whether a symmetric Cantor set of length zero is in \(U\) if \(\sum_j\varepsilon_j^2<\infty\), \(\sum_kP_k=\infty\) and \(\limsup_kP_k\log(1/\eta_k)<\infty\).\par}
```

**S7.** (d), project_status.yaml.

Old:

```text
one condition for S_3 and one for U for symmetric Cantor sets;
```

New:

```text
a symmetric Cantor set of length zero with ratios eps_j is in S_3 if and only if the sum of eps_j^2 is infinite, and there is a condition for such a set to be in U;
```

**S8.** (d), paragraph for the README table.

Old:

```text
(4) For symmetric Cantor sets of length zero there is one condition for S_3 and one for U, with a gap between them.
```

New:

```text
(4) A symmetric Cantor set of length zero with ratios eps_j is in S_3 if and only if the sum of eps_j^2 is infinite (if the sum is finite, this also follows from a lemma of Vymenets); there is also a condition for such a set to be in U, but it does not decide all cases.
```

**S9.** (a), last paragraph (only if the paper has 20 pages at the end).

Old:

```text
(19 pages, 2026, \texttt{papers/
```

New:

```text
(20 pages, 2026, \texttt{papers/
```

All blocks were compiled together in a copy of the sheet after these changes (4 pages, no warnings, no overfull boxes).

### 10.6 Abstract, introduction, credit, Provenance, bibliography

* *Abstract.* Every sentence is covered: (1) Theorem 1, (2) Theorem 2 with (c) for "best possible", (3) Theorem 3, (4) Theorem 4, the last part Section 9. Changes: 1a, 2a.
* *Introduction.* 1.1-1.3 are right; I compared the quotations and page numbers with the page images of the paper in GAFA (pp. 530, 532, 533, 557-562), of [V] and of the paper in Algebra i Analiz (pp. 124, 126). Changes: 1c-1f, 2b, 6a, 6b.
* *Credit.* Fair. The scheme of the proof of Theorem 1, Bourgain's construction and Akhieser's theorem are named at the right places. Missing is only that Lemma 18 of [V] decides the Cantor sets with Σε_j² < ∞ (1d, 1e).
* *Provenance.* The sentences on my audit agree with Sections 1-9, those on the third agent with BLIND.md: it proved all four theorems from the statements, and it proved that the set with β_n = π/2^n is in S_3 and not in U for every choice of the
  two-sided sequences. The list of replaced proofs is complete as far as I can see. The sentence "The line-by-line check does not cover these passages in their present form" is no longer true after this section (5a, 5b).
* *Bibliography.* All six DOIs agree with Crossref (title, volume, pages, year); arXiv:2604.12997v2 is of 11 July 2026; the data of the English translations are right; Section 2.3 of Chapter I in [St70] is the integral of Marcinkiewicz.
* No email address and no affiliation in the tex file.

### 10.7 Computations (A7)

Own code, one core, 46 seconds: `audit/a7_final_paper.py`, output `audit/a7_final_paper.txt`. No violation of any printed bound.

| | What | Result |
|---|---|---|
| A | Lemma 9 in exact arithmetic, 67 families of arcs, 3884 points | max S = 3.48 (bound 44); in (i) 1.75 (11); (3.3) 1.42 (10); total sum/S where S < 1/8: 1.05 (81) |
| B | (2.2), (2.3), (2.4), sign in Lemma 7 | agree to 10 digits |
| C | (6.3), (6.6), 400 random cases | largest quotient left/right 0.998 |
| D | 8.2, Steps 1 and 2, three sequences ε_j | \|S_k\|/\|E_k\| = 0.79, 0.83, 0.84 (bound 0.75); (8.4) 0.156 (1/12); 2Σ(m−9/16)^{−2} = 12.43 (16) |
| E | 8.3, Example 21 | identity exact; P_k log(1/η_k) = 2.43, 2.72, 2.95, 3.15, 3.28 for k = 2^4, 2^8, 2^12, 2^16, 2^19 (slow growth, as (log k)^{1/2}) |
| F | 6.4 | the integral over G_2 is at most 0.41 of π²/i |
| G | 5.1 | the constant of the Möbius map |
| H | Fix 1 | distances at least 0.0543 L_{j−1} and 0.285 L_k (needed: 1/24 = 0.0417). For ε_j = 1/(j+1), k = 8, 10, 12, 14: far part 0.003, 0.0005, 0, 0, near part 0.53, 0.33, 0.21, 0.13 (generations up to about 20) |

### 10.8 Not checked

The English translation of [V] (not seen). The originals of [Ca52] (its theorem is quoted as in [V], p. 119) and [BW90] (quoted also in the paper in Algebra i Analiz, p. 124). [BE95] and [Ru91] only as standard references. No human has checked
anything in this file.
