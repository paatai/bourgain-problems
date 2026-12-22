import Mathlib
import Sec5d

/-!
Theorem 2 of the paper (frozen text 9d15ef1e), with the definitions of Section 1.2, modulo one quoted
theorem: the theorem of Rosenthal and of Bourgain, Fremlin and Talagrand in the form of
[Ro78, Theorem 2].  Pisier's theorem is not needed: a space that contains `ℓ₁` contains the spaces
`ℓ₁ⁿ` with constant `9/16`, by James's argument, which is proved here.
-/

set_option autoImplicit false

open Set Filter Topology TopologicalSpace

namespace P003

universe u

/-! ### Definitions of Section 1.2 -/

section defs
variable (X : Type u) [NormedAddCommGroup X] [NormedSpace ℝ X]

/-- the set `U ⊆ X` is open in the weak topology of `X` -/
def WeakOpen {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X] (U : Set X) : Prop :=
  IsOpen ((toWeakSpace ℝ X).symm ⁻¹' U)

/-- point of continuity property -/
def PCP : Prop := ∀ A : Set X, A.Nonempty → Bornology.IsBounded A → ∀ ε : ℝ, 0 < ε →
  ∃ U : Set X, WeakOpen U ∧ (U ∩ A).Nonempty ∧ Metric.diam (U ∩ A) < ε

/-- convex point of continuity property -/
def CPCP : Prop := ∀ A : Set X, Convex ℝ A → A.Nonempty → Bornology.IsBounded A → ∀ ε : ℝ, 0 < ε →
  ∃ U : Set X, WeakOpen U ∧ (U ∩ A).Nonempty ∧ Metric.diam (U ∩ A) < ε

/-- `X` has a subspace isomorphic to `ℓ₁` -/
def ContainsL1 : Prop :=
  ∃ (T : lp (fun _ : ℕ => ℝ) 1 →L[ℝ] X) (c : ℝ), 0 < c ∧ ∀ a, c * ‖a‖ ≤ ‖T a‖

end defs

/-- a basic sequence with constant at most `C` (Section 1.2) -/
def IsBasic {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X] (C : ℝ) (e : ℕ → X) : Prop :=
  (∀ i, e i ≠ 0) ∧ ∀ (a : ℕ → ℝ) (m n : ℕ), m ≤ n →
    ‖∑ i ∈ Finset.range m, a i • e i‖ ≤ C * ‖∑ i ∈ Finset.range n, a i • e i‖

/-- The quoted theorem [Ro78, Theorem 2], [BFT78, Theorem 3F]: if a separable Banach space `B` contains
no subspace isomorphic to `ℓ₁`, then every bounded subset of `B**` is weak* sequentially dense in its
weak* closure. -/
def RosenthalBFT : Prop :=
  ∀ (B : Type u) [NormedAddCommGroup B] [NormedSpace ℝ B] [CompleteSpace B] [SeparableSpace B],
    ¬ ContainsL1 B → ∀ S : Set (WeakDual ℝ (B →L[ℝ] ℝ)),
      (∃ C : ℝ, ∀ φ ∈ S, ‖WeakDual.toStrongDual φ‖ ≤ C) → ∀ φ ∈ closure S,
        ∃ s : ℕ → WeakDual ℝ (B →L[ℝ] ℝ), (∀ n, s n ∈ S) ∧ Tendsto s atTop (𝓝 φ)

variable {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X]

/-! ### Basic neighbourhoods in weak topologies -/

lemma weakBilin_nhds {E F : Type*} [AddCommGroup E] [Module ℝ E] [AddCommGroup F] [Module ℝ F]
    (B : E →ₗ[ℝ] F →ₗ[ℝ] ℝ) {U : Set (WeakBilin B)} (hU : IsOpen U) {x : WeakBilin B} (hx : x ∈ U) :
    ∃ (t : Finset F) (τ : ℝ), 0 < τ ∧ ∀ y : WeakBilin B, (∀ f ∈ t, |B y f - B x f| < τ) → y ∈ U := by
  obtain ⟨V, hV, rfl⟩ := isOpen_induced_iff.mp hU
  obtain ⟨I, u, hu, hsub⟩ := isOpen_pi_iff.mp hV _ hx
  have h1 : ∀ f ∈ I, ∃ τ : ℝ, 0 < τ ∧ ∀ s : ℝ, |s - B x f| < τ → s ∈ u f := by
    intro f hf
    obtain ⟨τ, hτ, h⟩ := Metric.isOpen_iff.mp (hu f hf).1 _ (hu f hf).2
    exact ⟨τ, hτ, fun s hs => h (by rwa [Metric.mem_ball, Real.dist_eq])⟩
  choose! τ hτ1 hτ2 using h1
  obtain ⟨τ₀, h0, h0'⟩ : ∃ τ₀ : ℝ, 0 < τ₀ ∧ ∀ f ∈ I, τ₀ ≤ τ f := by
    rcases I.eq_empty_or_nonempty with rfl | hI
    · exact ⟨1, one_pos, by simp⟩
    · refine ⟨I.inf' hI τ, (Finset.lt_inf'_iff hI).mpr hτ1, fun f hf => Finset.inf'_le _ hf⟩
  refine ⟨I, τ₀, h0, fun y hy => hsub fun f hf => hτ2 f hf _ ?_⟩
  exact (hy f hf).trans_le (h0' f hf)

/-- every weakly open set contains a basic neighbourhood of each of its points -/
lemma WeakOpen.nhds {U : Set X} (hU : WeakOpen U) {x : X} (hx : x ∈ U) :
    ∃ (t : Finset (X →L[ℝ] ℝ)) (τ : ℝ), 0 < τ ∧ ∀ y : X, (∀ f ∈ t, |f (y - x)| < τ) → y ∈ U := by
  obtain ⟨t, τ, hτ, h⟩ := weakBilin_nhds (topDualPairing ℝ X).flip hU (x := toWeakSpace ℝ X x) hx
  refine ⟨t, τ, hτ, fun y hy => h (toWeakSpace ℝ X y) fun f hf => ?_⟩
  have := hy f hf
  rw [map_sub] at this
  exact this

/-- basic neighbourhoods are weakly open -/
lemma weakOpen_basic {Γ : Set (X →L[ℝ] ℝ)} (hΓ : Γ.Finite) (x : X) (c r : ℝ) :
    WeakOpen {y : X | ∀ g ∈ Γ, |g (c • y - x)| < r} := by
  have h1 : {y : X | ∀ g ∈ Γ, |g (c • y - x)| < r} = ⋂ g ∈ Γ, {y : X | |g (c • y - x)| < r} := by
    ext; simp
  rw [WeakOpen, h1, preimage_iInter₂]
  refine hΓ.isOpen_biInter fun g _ => ?_
  have h2 : Continuous fun y : WeakSpace ℝ X => g ((toWeakSpace ℝ X).symm y) :=
    WeakBilin.eval_continuous (topDualPairing ℝ X).flip g
  have h3 : (toWeakSpace ℝ X).symm ⁻¹' {y : X | |g (c • y - x)| < r} =
      {y : WeakSpace ℝ X | |c * g ((toWeakSpace ℝ X).symm y) - g x| < r} := by
    ext y; simp [map_sub, map_smul]
  rw [h3]
  exact isOpen_lt ((continuous_const.mul h2).sub continuous_const).abs continuous_const

/-! ### James's argument: a space that contains `ℓ₁` contains the spaces `ℓ₁ⁿ` with constant `1/2` -/

lemma hasL1n_of_containsL1 (hX : ContainsL1 X) : HasL1n X := by
  obtain ⟨T, c, hc, hT⟩ := hX
  let x : ℕ → X := fun i => T (lp.single 1 i 1)
  have hnorm : ∀ (s : Finset ℕ) (a : ℕ → ℝ),
      ‖∑ i ∈ s, a i • (lp.single 1 i (1 : ℝ) : lp (fun _ : ℕ => ℝ) 1)‖ = ∑ i ∈ s, |a i| := by
    intro s a
    have h1 := lp.norm_sum_single (E := fun _ : ℕ => ℝ) (p := 1) (by simp) a s
    simp only [ENNReal.toReal_one, Real.rpow_one, Real.norm_eq_abs] at h1
    rw [← h1]
    congr 1
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← lp.single_smul]
    simp
  have hTs : ∀ (s : Finset ℕ) (a : ℕ → ℝ), ∑ i ∈ s, a i • x i =
      T (∑ i ∈ s, a i • (lp.single 1 i (1 : ℝ) : lp (fun _ : ℕ => ℝ) 1)) := by
    intro s a
    rw [map_sum]
    exact Finset.sum_congr rfl fun i _ => by rw [map_smul]
  have hlow : ∀ (s : Finset ℕ) (a : ℕ → ℝ), c * ∑ i ∈ s, |a i| ≤ ‖∑ i ∈ s, a i • x i‖ := by
    intro s a
    rw [hTs, ← hnorm]; exact hT _
  have hupp : ∀ (s : Finset ℕ) (a : ℕ → ℝ), ‖∑ i ∈ s, a i • x i‖ ≤ ‖T‖ * ∑ i ∈ s, |a i| := by
    intro s a
    rw [hTs, ← hnorm]; exact T.le_opNorm _
  -- the numbers `λ` for which some tail of `(x_i)` has the lower `ℓ₁`-estimate with constant `λ`
  let P : Set ℝ := {l | ∃ m, ∀ (N : ℕ) (a : ℕ → ℝ),
    l * ∑ i ∈ Finset.Ico m N, |a i| ≤ ‖∑ i ∈ Finset.Ico m N, a i • x i‖}
  have hcP : c ∈ P := ⟨0, fun N a => hlow _ a⟩
  have hPb : BddAbove P := by
    refine ⟨‖T‖, ?_⟩
    rintro l ⟨m, hm⟩
    have h1 := (hm (m + 1) fun _ => 1).trans (hupp _ _)
    simpa using h1
  set L := sSup P with hL
  have hLpos : 0 < L := hc.trans_le (le_csSup hPb hcP)
  obtain ⟨l₁, ⟨m₀, hm₀⟩, hl₁⟩ := exists_lt_of_lt_csSup ⟨c, hcP⟩ (show 3 / 4 * L < sSup P by
    rw [← hL]; linarith)
  have hl2 : ∀ m : ℕ, ∃ (N : ℕ) (a : ℕ → ℝ),
      ‖∑ i ∈ Finset.Ico m N, a i • x i‖ < 4 / 3 * L * ∑ i ∈ Finset.Ico m N, |a i| := by
    intro m
    by_contra hcon
    push Not at hcon
    have : 4 / 3 * L ∈ P := ⟨m, hcon⟩
    have := le_csSup hPb this
    linarith
  choose N a hNa using hl2
  have hmN : ∀ m, m ≤ N m := by
    intro m
    by_contra h
    have := hNa m
    rw [Finset.Ico_eq_empty (by omega)] at this
    simp at this
  have hspos : ∀ m, 0 < ∑ i ∈ Finset.Ico m (N m), |a m i| := by
    intro m
    have h1 := (norm_nonneg _).trans_lt (hNa m)
    exact (mul_pos_iff_of_pos_left (by positivity)).mp h1
  let M : ℕ → ℕ := fun j => Nat.rec m₀ (fun _ m => N m) j
  have hM : ∀ j, M (j + 1) = N (M j) := fun j => rfl
  have hMmono : Monotone M := monotone_nat_of_le_succ fun j => hmN (M j)
  let s : ℕ → ℝ := fun j => 4 / 3 * L * ∑ i ∈ Finset.Ico (M j) (M (j + 1)), |a (M j) i|
  have hs : ∀ j, 0 < s j := fun j => mul_pos (by positivity) (hspos (M j))
  let w : ℕ → X := fun j => (s j)⁻¹ • ∑ i ∈ Finset.Ico (M j) (M (j + 1)), a (M j) i • x i
  have hw1 : ∀ j, ‖w j‖ ≤ 1 := by
    intro j
    simp only [w]
    rw [norm_smul, norm_inv, Real.norm_eq_abs, abs_of_pos (hs j), inv_mul_le_iff₀ (hs j), mul_one]
    exact (hNa (M j)).le
  intro n
  refine ⟨w, fun α => ⟨?_, ?_⟩⟩
  · have hblock : ∀ k, ∃ β : ℕ → ℝ,
        ∑ j ∈ Finset.range k, α j • w j = ∑ i ∈ Finset.Ico (M 0) (M k), β i • x i ∧
        ∑ i ∈ Finset.Ico (M 0) (M k), |β i| = (4 / 3 * L)⁻¹ * ∑ j ∈ Finset.range k, |α j| := by
      intro k
      induction k with
      | zero => exact ⟨0, by simp, by simp⟩
      | succ k ih =>
        obtain ⟨β, h1, h2⟩ := ih
        have hk0 : M 0 ≤ M k := hMmono (Nat.zero_le k)
        have hk1 : M k ≤ M (k + 1) := hMmono (Nat.le_succ k)
        obtain ⟨β', hβ1, hβ2⟩ : ∃ β' : ℕ → ℝ, (∀ i, i < M k → β' i = β i) ∧
            ∀ i, M k ≤ i → β' i = α k * ((s k)⁻¹ * a (M k) i) := by
          classical
          generalize M k = m
          exact ⟨fun i => if i < m then β i else α k * ((s k)⁻¹ * a m i),
            fun i hi => by simp [hi], fun i hi => by simp [not_lt.mpr hi]⟩
        refine ⟨β', ?_, ?_⟩
        · rw [Finset.sum_range_succ, h1, ← Finset.sum_Ico_consecutive _ hk0 hk1]
          congr 1
          · refine Finset.sum_congr rfl fun i hi => ?_
            rw [hβ1 i (Finset.mem_Ico.mp hi).2]
          · simp only [w]
            rw [Finset.smul_sum, Finset.smul_sum]
            refine Finset.sum_congr rfl fun i hi => ?_
            rw [hβ2 i (Finset.mem_Ico.mp hi).1, mul_smul, mul_smul]
        · rw [← Finset.sum_Ico_consecutive _ hk0 hk1, Finset.sum_range_succ, mul_add, ← h2]
          congr 1
          · refine Finset.sum_congr rfl fun i hi => ?_
            rw [hβ1 i (Finset.mem_Ico.mp hi).2]
          · have h3 : ∑ i ∈ Finset.Ico (M k) (M (k + 1)), |β' i| =
                ∑ i ∈ Finset.Ico (M k) (M (k + 1)), |α k| * (s k)⁻¹ * |a (M k) i| := by
              refine Finset.sum_congr rfl fun i hi => ?_
              rw [hβ2 i (Finset.mem_Ico.mp hi).1, abs_mul, abs_mul, abs_inv, abs_of_pos (hs k),
                mul_assoc]
            rw [h3, ← Finset.mul_sum]
            have h4 : ∑ i ∈ Finset.Ico (M k) (M (k + 1)), |a (M k) i| ≠ 0 := (hspos (M k)).ne'
            simp only [s]
            field_simp
    obtain ⟨β, h1, h2⟩ := hblock n
    rw [h1]
    refine le_trans ?_ (hm₀ (M n) β)
    have h3 : ∑ i ∈ Finset.Ico m₀ (M n), |β i| = (4 / 3 * L)⁻¹ * ∑ j ∈ Finset.range n, |α j| := h2
    rw [h3, ← mul_assoc]
    gcongr
    rw [← div_eq_mul_inv, le_div_iff₀ (by positivity)]
    linarith
  · calc ‖∑ i ∈ Finset.range n, α i • w i‖ ≤ ∑ i ∈ Finset.range n, ‖α i • w i‖ := norm_sum_le _ _
      _ ≤ _ := Finset.sum_le_sum fun i _ => by
        rw [norm_smul, Real.norm_eq_abs]
        calc |α i| * ‖w i‖ ≤ |α i| * 1 := by gcongr; exact hw1 i
          _ = _ := mul_one _

/-! ### Step C: from the quoted theorem to sequences in `D'` -/

/-- the quoted theorem, applied to the canonical image of `D` in `B**` and to the point `0` -/
lemma seq_aux {B : Type u} [NormedAddCommGroup B] [NormedSpace ℝ B] [CompleteSpace B]
    [SeparableSpace B] (hR : RosenthalBFT.{u}) (hB : ¬ ContainsL1 B) {D : Set B}
    (hD1 : ∀ u ∈ D, ‖u‖ ≤ 1) (hD : WNull D) :
    ∃ b : ℕ → B, (∀ n, b n ∈ D) ∧ ∀ f : B →L[ℝ] ℝ, Tendsto (fun n => f (b n)) atTop (𝓝 0) := by
  let J : B → WeakDual ℝ (B →L[ℝ] ℝ) := fun b =>
    StrongDual.toWeakDual (NormedSpace.inclusionInDoubleDual ℝ B b)
  have hJ : ∀ (b : B) (f : B →L[ℝ] ℝ), J b f = f b := fun b f => rfl
  have hSb : ∃ C : ℝ, ∀ φ ∈ J '' D, ‖WeakDual.toStrongDual φ‖ ≤ C := by
    refine ⟨1, ?_⟩
    rintro _ ⟨b, hb, rfl⟩
    exact (NormedSpace.double_dual_bound ℝ B b).trans (hD1 _ hb)
  have h0 : (0 : WeakDual ℝ (B →L[ℝ] ℝ)) ∈ closure (J '' D) := by
    rw [mem_closure_iff]
    intro U hU h0U
    obtain ⟨t, τ, hτ, h⟩ := weakBilin_nhds (topDualPairing ℝ (B →L[ℝ] ℝ)) hU h0U
    obtain ⟨u, hu, hu'⟩ := hD (t : Set (B →L[ℝ] ℝ)) t.finite_toSet (τ / 2) (by positivity)
    refine ⟨J u, h _ fun f hf => ?_, ⟨u, hu, rfl⟩⟩
    have h1 := hu' f hf
    have h3 : |f u - 0| < τ := by rw [sub_zero]; linarith
    exact h3
  obtain ⟨s, hs, hlim⟩ := hR B hB (J '' D) hSb 0 h0
  choose b hb1 hb2 using hs
  refine ⟨b, hb1, fun f => ?_⟩
  have h1 := ((WeakDual.eval_continuous f).tendsto (0 : WeakDual ℝ (B →L[ℝ] ℝ))).comp hlim
  have h2 : (fun n => f (b n)) = (fun φ : WeakDual ℝ (B →L[ℝ] ℝ) => φ f) ∘ s := by
    funext n
    simp only [Function.comp_apply]
    rw [← hb2 n, hJ]
  rw [h2]
  exact h1

lemma seqProp_of [CompleteSpace X] (hR : RosenthalBFT.{u}) (hX : ¬ ContainsL1 X) : SeqProp X := by
  intro D hDc hD1 hDw
  set B : Submodule ℝ X := (Submodule.span ℝ D).topologicalClosure with hBdef
  have hBclosed : IsClosed (B : Set X) := Submodule.isClosed_topologicalClosure _
  have : CompleteSpace B := hBclosed.completeSpace_coe
  have : SeparableSpace B := by
    have h1 : IsSeparable (B : Set X) := by
      rw [hBdef, Submodule.topologicalClosure_coe]
      exact (hDc.isSeparable.span (R := ℝ)).closure
    exact h1.separableSpace
  have hB : ¬ ContainsL1 B := by
    rintro ⟨T, c, hc, hT⟩
    exact hX ⟨B.subtypeL.comp T, c, hc, fun a => by simpa using hT a⟩
  have hDB : ∀ u ∈ D, u ∈ B := fun u hu =>
    Submodule.le_topologicalClosure _ (Submodule.subset_span hu)
  obtain ⟨b, hb1, hb2⟩ := seq_aux hR hB (D := {b : B | (b : X) ∈ D}) (fun u hu => hD1 _ hu) (by
    intro Γ hΓ r hr
    choose g hg using fun f : B →L[ℝ] ℝ => exists_extension_norm_eq (𝕜 := ℝ) B f
    obtain ⟨u, hu, hu'⟩ := hDw (g '' Γ) (hΓ.image g) r hr
    refine ⟨⟨u, hDB u hu⟩, hu, fun f hf => ?_⟩
    have h1 := hu' (g f) ⟨f, hf, rfl⟩
    have h2 : g f u = f ⟨u, hDB u hu⟩ := (hg f).1 ⟨u, hDB u hu⟩
    rwa [h2] at h1)
  exact ⟨fun n => b n, hb1, fun f => hb2 (f.comp B.subtypeL)⟩

/-! ### Proposition 14 and Theorem 2 -/

/-- Proposition 14.  Convexity of `K` is needed only if `X` contains `ℓ₁` (Remark 19). -/
theorem prop14 [CompleteSpace X] (hR : RosenthalBFT.{u}) {K : Set X}
    (hKconv : ContainsL1 X → Convex ℝ K)
    (hdiam : ∀ x ∈ K, ∀ y ∈ K, ‖x - y‖ ≤ 1) {κ : ℝ} (hκ : 0 < κ) (hκ1 : κ ≤ 1)
    (hw : ∀ x ∈ K, WNull (DD K κ x)) : ∃ ℓ : X → ℝ, LocalSteps K (HasBasis 14) ℓ := by
  have hmain : ∀ x : X, ∃ l : ℝ, x ∈ K → 0 < l ∧
      ∀ (Γ : Set (X →L[ℝ] ℝ)) (k : ℕ) (ε : ℝ), Γ.Finite → 0 < ε →
        ∃ s, GoodStep K (HasBasis 14) Γ k ε x s ∧ ∀ p ∈ s, l ≤ ‖p.1 - x‖ := by
    intro x
    by_cases hx : x ∈ K
    swap
    · exact ⟨0, fun h => absurd h hx⟩
    have hD1 : ∀ u ∈ DD K κ x, ‖u‖ ≤ 1 := by
      intro u hu
      have := hdiam _ hu.1 _ hx
      simpa using this
    have hDκ : ∀ u ∈ DD K κ x, κ ≤ ‖u‖ := fun u hu => hu.2
    by_cases hII : ∀ θ, 0 < θ → θ ≤ κ / 2 → PropII (DD K κ x) κ θ
    · exact ⟨κ, fun _ => ⟨hκ, fun Γ k ε hΓ hε => case1 hκ hII Γ k ε hΓ hε⟩⟩
    · push Not at hII
      obtain ⟨θ, hθ, _, hno⟩ := hII
      have hI : PropI (DD K κ x) κ θ := by
        by_contra h
        exact hno (stepB (hw x hx) hDκ h)
      have hL1 : ContainsL1 X := by
        by_contra h
        exact hno (stepC (seqProp_of hR h) (hw x hx) hθ hDκ hD1)
      exact ⟨θ, fun _ => ⟨hθ, fun Γ k ε hΓ hε =>
        case2 (hasL1n_of_containsL1 hL1) (hKconv hL1) hκ hκ1 hD1 hI Γ k ε hΓ hε⟩⟩
  choose ℓ hℓ using hmain
  exact ⟨ℓ, hℓ⟩

/-- Sections 2.4 and 5 to 7: a nonempty bounded set `A` without small relatively weakly open subsets,
which is convex if `X` contains `ℓ₁`, gives the subspace. -/
theorem main [CompleteSpace X] (hR : RosenthalBFT.{u}) {A : Set X}
    (hAconv : ContainsL1 X → Convex ℝ A) (hAne : A.Nonempty) (hAb : Bornology.IsBounded A) {Δ : ℝ}
    (hΔ : 0 < Δ)
    (hA : ∀ U : Set X, WeakOpen U → (U ∩ A).Nonempty → Δ ≤ Metric.diam (U ∩ A)) :
    ∃ e : ℕ → X, IsBasic 58 e ∧ ¬ PCP (Submodule.span ℝ (range e)).topologicalClosure := by
  set d := Metric.diam A + 1 with hd
  have hdpos : 0 < d := by have := Metric.diam_nonneg (s := A); positivity
  have hdist : ∀ a ∈ A, ∀ b ∈ A, ‖a - b‖ ≤ d := by
    intro a ha b hb
    rw [← dist_eq_norm]
    linarith [Metric.dist_le_diam_of_mem hAb ha hb]
  let K : Set X := closure ((fun a : X => d⁻¹ • a) '' A)
  have hKne : K.Nonempty := (hAne.image _).closure
  have hKconv : ContainsL1 X → Convex ℝ K := fun h => ((hAconv h).smul d⁻¹).closure
  have hKc : IsComplete K := isClosed_closure.isComplete
  have hdiam : ∀ x ∈ K, ∀ y ∈ K, ‖x - y‖ ≤ 1 := by
    have h1 : ∀ x ∈ (fun a : X => d⁻¹ • a) '' A, ∀ y ∈ (fun a : X => d⁻¹ • a) '' A,
        ‖x - y‖ ≤ 1 := by
      rintro _ ⟨a, ha, rfl⟩ _ ⟨b, hb, rfl⟩
      simp only
      rw [← smul_sub, norm_smul, norm_inv, Real.norm_eq_abs, abs_of_pos hdpos,
        inv_mul_le_iff₀ hdpos, mul_one]
      exact hdist a ha b hb
    intro x hx y hy
    have h2 : (x, y) ∈ closure (((fun a : X => d⁻¹ • a) '' A) ×ˢ ((fun a : X => d⁻¹ • a) '' A)) := by
      rw [closure_prod_eq]; exact ⟨hx, hy⟩
    refine closure_minimal (t := {p : X × X | ‖p.1 - p.2‖ ≤ 1}) ?_
      (isClosed_le (continuous_fst.sub continuous_snd).norm continuous_const) h2
    rintro ⟨p, q⟩ ⟨hp, hq⟩
    exact h1 p hp q hq
  set κ := d⁻¹ * Δ / 4 with hκdef
  have hκ : 0 < κ := by positivity
  have hΔd : Δ ≤ d := by
    have h1 := hA univ (by simp [WeakOpen]) (by simpa using hAne)
    rw [univ_inter] at h1
    linarith
  have hκ1 : κ ≤ 1 := by
    have : d⁻¹ * Δ ≤ 1 := by rw [inv_mul_le_iff₀ hdpos]; linarith
    linarith
  have hw : ∀ x ∈ K, WNull (DD K κ x) := by
    intro x hx Γ hΓ r hr
    by_contra hcon
    push Not at hcon
    -- no point of `K` near `x` in the sense of `Γ, r` has distance `≥ κ` from `x`
    have h1 : ∀ y ∈ K, (∀ g ∈ Γ, |g (y - x)| < r) → ‖y - x‖ < κ := by
      intro y hy h
      by_contra h2
      obtain ⟨g, hg, hg'⟩ := hcon (y - x) ⟨by simpa using hy, not_lt.mp h2⟩
      linarith [h g hg]
    let U : Set X := {y : X | ∀ g ∈ Γ, |g (d⁻¹ • y - x)| < r}
    have hUo : WeakOpen U := weakOpen_basic hΓ x d⁻¹ r
    have hUne : (U ∩ A).Nonempty := by
      have h2 : {y : X | ∀ g ∈ Γ, |g (y - x)| < r} ∈ 𝓝 x := by
        have h3 : {y : X | ∀ g ∈ Γ, |g (y - x)| < r} = ⋂ g ∈ Γ, {y : X | |g (y - x)| < r} := by
          ext; simp
        rw [h3]
        refine (hΓ.isOpen_biInter fun g _ => ?_).mem_nhds (by simp [hr])
        exact isOpen_lt (g.continuous.comp (continuous_id.sub continuous_const)).abs continuous_const
      obtain ⟨_, h3, ⟨a, ha, rfl⟩⟩ := mem_closure_iff_nhds.mp hx _ h2
      exact ⟨a, h3, ha⟩
    have h2 := hA U hUo hUne
    have h3 : Metric.diam (U ∩ A) ≤ Δ / 2 := by
      refine Metric.diam_le_of_forall_dist_le (by positivity) ?_
      rintro a ⟨haU, ha⟩ b ⟨hbU, hb⟩
      have h4 := h1 (d⁻¹ • a) (subset_closure ⟨a, ha, rfl⟩) haU
      have h5 := h1 (d⁻¹ • b) (subset_closure ⟨b, hb, rfl⟩) hbU
      have h6 : ‖d⁻¹ • (a - b)‖ ≤ ‖d⁻¹ • a - x‖ + ‖d⁻¹ • b - x‖ := by
        calc ‖d⁻¹ • (a - b)‖ = ‖(d⁻¹ • a - x) - (d⁻¹ • b - x)‖ := by
              congr 1; rw [smul_sub]; abel
          _ ≤ _ := norm_sub_le _ _
      rw [norm_smul, norm_inv, Real.norm_eq_abs, abs_of_pos hdpos] at h6
      have h7 : d⁻¹ * ‖a - b‖ ≤ d⁻¹ * (Δ / 2) := by
        have : 2 * κ = d⁻¹ * (Δ / 2) := by rw [hκdef]; ring
        linarith
      rw [dist_eq_norm]
      exact le_of_mul_le_mul_left h7 (by positivity)
    linarith
  -- Sections 5, 6 and 7
  obtain ⟨ℓ, hℓ⟩ := prop14 hR hKconv hdiam hκ hκ1 hw
  obtain ⟨e, A₀, δ, R, he0, hebas, hA₀ne, hA₀span, hA₀b, hδ, hA₀⟩ :=
    construction hKc hKne hdiam (β := 14) (by norm_num) hℓ
  refine ⟨e, ⟨he0, fun a m n hmn => (hebas a m n hmn).trans (le_of_eq (by norm_num))⟩, ?_⟩
  -- `A₀` as a subset of `X₀`
  set X₀ : Submodule ℝ X := (Submodule.span ℝ (range e)).topologicalClosure with hX₀
  have hA₀X : ∀ z ∈ A₀, z ∈ X₀ := fun z hz => Submodule.le_topologicalClosure _ (hA₀span hz)
  intro hPCP
  obtain ⟨z₀, hz₀⟩ := hA₀ne
  let A₁ : Set X₀ := {z | (z : X) ∈ A₀}
  have hA₁b : Bornology.IsBounded A₁ := by
    refine (Metric.isBounded_closedBall (x := (0 : X₀)) (r := R)).subset fun z hz => ?_
    rw [mem_closedBall_zero_iff]
    exact hA₀b _ hz
  obtain ⟨U, hU, ⟨z, hzU, hzA⟩, hdiamU⟩ := hPCP A₁ ⟨⟨z₀, hA₀X _ hz₀⟩, hz₀⟩ hA₁b δ hδ
  obtain ⟨t, τ, hτ, h⟩ := hU.nhds hzU
  choose g hg using fun f : X₀ →L[ℝ] ℝ => exists_extension_norm_eq (𝕜 := ℝ) X₀ f
  obtain ⟨k, F, hF⟩ := (t.finite_toSet.image g).fin_embedding
  obtain ⟨z', hz', h1, h2⟩ := hA₀ z hzA k F (τ / 2) (by positivity)
  have h3 : (⟨z', hA₀X _ hz'⟩ : X₀) ∈ U := by
    refine h _ fun f hf => ?_
    have h4 : g f ∈ range F := by rw [hF]; exact ⟨f, hf, rfl⟩
    obtain ⟨j, hj⟩ := h4
    have h5 := h1 j
    rw [hj] at h5
    have h6 := (hg f).1 (⟨z', hA₀X _ hz'⟩ - z)
    have h7 : ((⟨z', hA₀X _ hz'⟩ - z : X₀) : X) = z' - z := rfl
    rw [h7] at h6
    rw [← h6]
    linarith
  have h4 : dist (⟨z', hA₀X _ hz'⟩ : X₀) z ≤ Metric.diam (U ∩ A₁) :=
    Metric.dist_le_diam_of_mem (hA₁b.subset inter_subset_right) ⟨h3, hz'⟩ ⟨hzU, hzA⟩
  have h5 : dist (⟨z', hA₀X _ hz'⟩ : X₀) z = ‖z' - z‖ := by
    rw [dist_eq_norm]; rfl
  linarith

/-- **Theorem 2** of the paper: a real Banach space that fails the CPCP has a closed subspace `X₀` that
fails the PCP and has a Schauder basis with constant at most `58`.  The only hypothesis is the quoted
theorem `RosenthalBFT`. -/
theorem theorem2 [CompleteSpace X] (hR : RosenthalBFT.{u}) (hX : ¬ CPCP X) :
    ∃ e : ℕ → X, IsBasic 58 e ∧ ¬ PCP (Submodule.span ℝ (range e)).topologicalClosure := by
  unfold CPCP at hX
  push Not at hX
  obtain ⟨A, hAconv, hAne, hAb, Δ, hΔ, hA⟩ := hX
  exact main hR (fun _ => hAconv) hAne hAb hΔ hA

/-- **Remark 19**, first part: the theorem of Ghoussoub and Maurey -/
theorem remark19 [CompleteSpace X] (hR : RosenthalBFT.{u}) (hX : ¬ ContainsL1 X) (hP : ¬ PCP X) :
    ∃ e : ℕ → X, IsBasic 58 e ∧ ¬ PCP (Submodule.span ℝ (range e)).topologicalClosure := by
  unfold PCP at hP
  push Not at hP
  obtain ⟨A, hAne, hAb, Δ, hΔ, hA⟩ := hP
  exact main hR (fun h => absurd h hX) hAne hAb hΔ hA

end P003

#print axioms P003.theorem2
#print axioms P003.remark19
