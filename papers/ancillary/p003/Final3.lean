import Mathlib
import StepC2

/-!
Theorem 2 of the paper without hypotheses: Step C is replaced by `stepC'`, and Pisier's theorem by James's
argument for finite sequences (`L1c.hasL1n`).  The proofs of `prop14'` and `main'` are those of `prop14` and `main` in
`Final.lean`, with a general case distinction.
-/

set_option autoImplicit false

open Set Filter Topology TopologicalSpace

namespace P003

universe u

variable {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X]

/-- the conclusion of Step C for all sets `D` in the unit ball whose weak closure contains `0` -/
def AllII (X : Type u) [NormedAddCommGroup X] [NormedSpace ℝ X] : Prop :=
  ∀ (D : Set X) (κ θ : ℝ), WNull D → 0 < θ → (∀ u ∈ D, κ ≤ ‖u‖) → (∀ u ∈ D, ‖u‖ ≤ 1) → PropII D κ θ

/-- Proposition 14 for a case distinction `P`: if `P` holds, then `X` contains the spaces `ℓ₁ⁿ`, and `K` is convex;
otherwise (II_θ) always holds. -/
theorem prop14' {P : Prop} (hP : P → HasL1n X) (hCase : ¬ P → AllII X) {K : Set X}
    (hKconv : P → Convex ℝ K)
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
      have hL1 : P := by
        by_contra h
        exact hno (hCase h _ κ θ (hw x hx) hθ hDκ hD1)
      exact ⟨θ, fun _ => ⟨hθ, fun Γ k ε hΓ hε =>
        case2 (hP hL1) (hKconv hL1) hκ hκ1 hD1 hI Γ k ε hΓ hε⟩⟩
  choose ℓ hℓ using hmain
  exact ⟨ℓ, hℓ⟩

/-- Sections 2.4 and 5 to 7 for a case distinction `P` as in `prop14'` -/
theorem main' [CompleteSpace X] {P : Prop} (hP : P → HasL1n X) (hCase : ¬ P → AllII X) {A : Set X}
    (hAconv : P → Convex ℝ A) (hAne : A.Nonempty) (hAb : Bornology.IsBounded A) {Δ : ℝ}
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
  have hKconv : P → Convex ℝ K := fun h => ((hAconv h).smul d⁻¹).closure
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
  obtain ⟨ℓ, hℓ⟩ := prop14' hP hCase hKconv hdiam hκ hκ1 hw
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

/-- **Theorem 2** of the paper.  A real Banach space `X` that fails the CPCP has a closed subspace `Y` that fails the
PCP, and hence the RNP (in the form (R3)), and has a Schauder basis whose partial sum projections have norm at
most `58`. -/
theorem theorem2_unconditional [CompleteSpace X] (hX : ¬ CPCP X) :
    ∃ (Y : Submodule ℝ X) (b : SchauderBasis ℝ Y),
      IsClosed (Y : Set X) ∧ (∀ n, ‖b.proj n‖ ≤ 58) ∧ ¬ PCP Y ∧ ¬ SmallSlices Y := by
  unfold CPCP at hX
  push Not at hX
  obtain ⟨A, hAconv, hAne, hAb, Δ, hΔ, hA⟩ := hX
  obtain ⟨e, he, hP⟩ := main' (P := HasL1n X) id (fun h _ _ _ hD hθ hDκ hD1 => stepC' h hD hθ hDκ hD1)
    (fun _ => hAconv) hAne hAb hΔ hA
  obtain ⟨b, -, hb⟩ := he.exists_schauderBasis
  exact ⟨_, b, Submodule.isClosed_topologicalClosure _, hb, hP, fun h => hP h.pcp⟩

/-- A real Banach space that fails the PCP and does not contain the spaces `ℓ₁ⁿ` uniformly has a closed subspace that
fails the PCP and has a Schauder basis with constant at most `58`. -/
theorem no_l1n_unconditional [CompleteSpace X] (hX : ¬ HasL1n X) (hP : ¬ PCP X) :
    ∃ (Y : Submodule ℝ X) (b : SchauderBasis ℝ Y),
      IsClosed (Y : Set X) ∧ (∀ n, ‖b.proj n‖ ≤ 58) ∧ ¬ PCP Y := by
  unfold PCP at hP
  push Not at hP
  obtain ⟨A, hAne, hAb, Δ, hΔ, hA⟩ := hP
  obtain ⟨e, he, hP⟩ := main' (P := HasL1n X) id (fun h _ _ _ hD hθ hDκ hD1 => stepC' h hD hθ hDκ hD1)
    (fun h => absurd h hX) hAne hAb hΔ hA
  obtain ⟨b, -, hb⟩ := he.exists_schauderBasis
  exact ⟨_, b, Submodule.isClosed_topologicalClosure _, hb, hP⟩

end P003

#print axioms P003.theorem2_unconditional
#print axioms P003.no_l1n_unconditional
