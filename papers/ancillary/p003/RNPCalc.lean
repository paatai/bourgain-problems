import Mathlib
import RNPCells
import RNPBush

/-!
Lemma 9 and Lemma 10 of the paper: finitely many cells can be shrunk such that
* finitely many functionals are almost constant on a cell (`Cells.osc`),
* two cells have positive distance (`Cells.far`),
* a finite set of functionals norms all combinations of points of the cells and of the vectors of a
  finite-dimensional space, for every choice of the points (`Cells.norming`).
If `X` has the CPCP, then a cell contains finitely many cells of which every choice of points has almost the same
barycentre (`Cells.split`).
-/

set_option autoImplicit false

open Set Filter Topology

namespace P003

universe u

variable {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X] {𝒞 : Set (Set X)} {κ : ℝ}

/-- `C'` arises from `C` by shrinking the cells -/
def Shr (𝒞 : Set (Set X)) (C' C : ℕ → Set X) : Prop := ∀ t, C' t ∈ 𝒞 ∧ C' t ⊆ C t

omit [NormedAddCommGroup X] [NormedSpace ℝ X] in
lemma Shr.trans {C C' C'' : ℕ → Set X} (h : Shr 𝒞 C'' C') (h' : Shr 𝒞 C' C) : Shr 𝒞 C'' C :=
  fun t => ⟨(h t).1, (h t).2.trans (h' t).2⟩

omit [NormedAddCommGroup X] [NormedSpace ℝ X] in
/-- finitely many requirements that survive shrinking can be satisfied simultaneously -/
lemma exists_shrink {α : Type*} (S : Finset α) (R : α → (ℕ → Set X) → Prop)
    (hh : ∀ a ∈ S, ∀ C C', Shr 𝒞 C' C → R a C → R a C')
    (ha : ∀ a ∈ S, ∀ C, (∀ t, C t ∈ 𝒞) → ∃ C', Shr 𝒞 C' C ∧ R a C') :
    ∀ C, (∀ t, C t ∈ 𝒞) → ∃ C', Shr 𝒞 C' C ∧ ∀ a ∈ S, R a C' := by
  classical
  induction S using Finset.induction_on with
  | empty => exact fun C hC => ⟨C, fun t => ⟨hC t, subset_rfl⟩, by simp⟩
  | insert a S _ ih =>
    intro C hC
    obtain ⟨C₁, h1, h2⟩ := ih (fun b hb => hh b (Finset.mem_insert_of_mem hb))
      (fun b hb => ha b (Finset.mem_insert_of_mem hb)) C hC
    obtain ⟨C₂, h3, h4⟩ := ha a (Finset.mem_insert_self a S) C₁ fun t => (h1 t).1
    refine ⟨C₂, h3.trans h1, fun b hb => ?_⟩
    rcases Finset.mem_insert.mp hb with rfl | hb'
    · exact h4
    · exact hh b hb C₁ C₂ h3 (h2 b hb')

lemma exists_norm_one_dual (v : X) : ∃ g : X →L[ℝ] ℝ, ‖g‖ ≤ 1 ∧ g v = ‖v‖ := by
  obtain ⟨g, h1, h2⟩ := exists_dual_vector'' ℝ v
  exact ⟨g, h1, by simpa using h2⟩

lemma abs_apply_le {g : X →L[ℝ] ℝ} (hg : ‖g‖ ≤ 1) (v : X) : |g v| ≤ ‖v‖ := by
  calc |g v| ≤ ‖g‖ * ‖v‖ := by rw [← Real.norm_eq_abs]; exact g.le_opNorm v
    _ ≤ 1 * ‖v‖ := by gcongr
    _ = _ := one_mul _

lemma apply_le {g : X →L[ℝ] ℝ} (hg : ‖g‖ ≤ 1) (v : X) : g v ≤ ‖v‖ :=
  (le_abs_self _).trans (abs_apply_le hg v)

/-- the oscillation of finitely many functionals on a cell can be made small -/
lemma Cells.osc (h : Cells 𝒞 κ) {Γ : Set (X →L[ℝ] ℝ)} (hΓ : Γ.Finite) {τ : ℝ} (hτ : 0 < τ) :
    ∀ C ∈ 𝒞, ∃ C' ∈ 𝒞, C' ⊆ C ∧ ∀ g ∈ Γ, ∀ y ∈ C', ∀ y' ∈ C', |g y - g y'| ≤ τ := by
  have one : ∀ g : X →L[ℝ] ℝ, ∀ C ∈ 𝒞, ∃ C' ∈ 𝒞, C' ⊆ C ∧ ∀ y ∈ C', ∀ y' ∈ C', |g y - g y'| ≤ τ := by
    intro g C hC
    have hb : BddAbove (g '' C) := by
      refine ⟨‖g‖, ?_⟩
      rintro _ ⟨y, hy, rfl⟩
      calc g y ≤ |g y| := le_abs_self _
        _ ≤ ‖g‖ * ‖y‖ := g.le_opNorm y
        _ ≤ ‖g‖ * 1 := by gcongr; exact h.ball C hC y hy
        _ = _ := mul_one _
    obtain ⟨_, ⟨x, hx, rfl⟩, hlt⟩ := exists_lt_of_lt_csSup ((h.nonempty C hC).image g)
      (show sSup (g '' C) - τ < sSup (g '' C) by linarith)
    obtain ⟨C', hC', hsub, hge⟩ := h.push C hC g _ ⟨x, hx, hlt⟩
    refine ⟨C', hC', hsub, fun y hy y' hy' => ?_⟩
    have h1 := le_csSup hb ⟨y, hsub hy, rfl⟩
    have h2 := le_csSup hb ⟨y', hsub hy', rfl⟩
    have h3 := hge y hy
    have h4 := hge y' hy'
    rw [abs_le]
    constructor <;> linarith
  induction Γ, hΓ using Set.Finite.induction_on with
  | empty => exact fun C hC => ⟨C, hC, subset_rfl, by simp⟩
  | @insert g Γ _ _ ih =>
    intro C hC
    obtain ⟨C₁, h1, h2, h3⟩ := ih C hC
    obtain ⟨C₂, h4, h5, h6⟩ := one g C₁ h1
    refine ⟨C₂, h4, h5.trans h2, ?_⟩
    rintro f (rfl | hf) y hy y' hy'
    · exact h6 y hy y' hy'
    · exact h3 f hf y (h5 hy) y' (h5 hy')

/-- two cells can be separated -/
lemma Cells.far (h : Cells 𝒞 κ) {C₁ C₂ : Set X} (h₁ : C₁ ∈ 𝒞) (h₂ : C₂ ∈ 𝒞) :
    ∃ C₁' ∈ 𝒞, C₁' ⊆ C₁ ∧ ∃ C₂' ∈ 𝒞, C₂' ⊆ C₂ ∧ ∀ y ∈ C₁', ∀ y' ∈ C₂', κ / 4 ≤ ‖y - y'‖ := by
  have hκ := h.pos
  obtain ⟨p, hp, q, hq, hpq⟩ := h.sep C₁ h₁
  obtain ⟨f, hf1, hf2⟩ := exists_norm_one_dual (p - q)
  obtain ⟨C₂', h2', hs2, hosc⟩ := h.osc (finite_singleton f) (show 0 < κ / 4 by positivity) C₂ h₂
  obtain ⟨z, hz⟩ := h.nonempty _ h2'
  have hz' : ∀ y' ∈ C₂', |f y' - f z| ≤ κ / 4 := fun y' hy' => hosc f rfl y' hy' z hz
  rw [map_sub] at hf2
  by_cases hc : f z + κ / 2 < f p
  · obtain ⟨C₁', h1', hs1, hge⟩ := h.push C₁ h₁ f _ ⟨p, hp, hc⟩
    refine ⟨C₁', h1', hs1, C₂', h2', hs2, fun y hy y' hy' => ?_⟩
    have h3 := hge y hy
    have h4 := (abs_le.mp (hz' y' hy')).2
    have h5 := apply_le hf1 (y - y')
    rw [map_sub] at h5
    linarith
  · obtain ⟨C₁', h1', hs1, hge⟩ := h.push C₁ h₁ (-f) (-f z + κ / 2) ⟨q, hq, by
      change -f z + κ / 2 < -f q
      linarith⟩
    refine ⟨C₁', h1', hs1, C₂', h2', hs2, fun y hy y' hy' => ?_⟩
    have h3 : -f z + κ / 2 ≤ -f y := hge y hy
    have h4 := (abs_le.mp (hz' y' hy')).1
    have h5 := (neg_abs_le _).trans_eq' rfl |>.trans (le_refl (f (y - y')))
    have h6 := abs_apply_le hf1 (y - y')
    rw [map_sub] at h5 h6
    linarith

/-- the CPCP gives finitely many subcells whose barycentre does not depend on the choice of the points -/
lemma Cells.split (h : Cells 𝒞 κ) (hX : CPCP X) {C : Set X} (hC : C ∈ 𝒞) {ε : ℝ} (hε : 0 < ε) :
    ∃ (K : ℕ) (l : ℕ → ℝ) (D : ℕ → Set X) (x : X), 1 ≤ K ∧ (∀ j, 0 ≤ l j) ∧
      ∑ j ∈ Finset.range K, l j = 1 ∧ (∀ j, D j ∈ 𝒞 ∧ D j ⊆ C) ∧ x ∈ C ∧
      ∀ y : ℕ → X, (∀ j < K, y j ∈ D j) → ‖∑ j ∈ Finset.range K, l j • y j - x‖ ≤ ε := by
  have hCb : Bornology.IsBounded C := by
    refine (Metric.isBounded_closedBall (x := (0 : X)) (r := 1)).subset fun z hz => ?_
    rw [mem_closedBall_zero_iff]
    exact h.ball C hC z hz
  obtain ⟨U, hU, ⟨y₀, hyU, hyC⟩, hdiam⟩ := hX C (h.convex C hC) (h.nonempty C hC) hCb ε hε
  obtain ⟨t, τ, hτ, hnh⟩ := hU.nhds hyU
  let 𝒟 : Set (Set X) := {D | D ∈ 𝒞 ∧ D ⊆ C ∧ ∀ g ∈ t, ∀ y ∈ D, ∀ y' ∈ D, |g y - g y'| ≤ τ / 4}
  have hcl : y₀ ∈ closure (convexHull ℝ (⋃₀ 𝒟)) := by
    by_contra hcl
    obtain ⟨f, u, h1, h2⟩ := geometric_hahn_banach_closed_point (convex_convexHull ℝ _).closure
      isClosed_closure hcl
    obtain ⟨C', hC', hs, hge⟩ := h.push C hC f u ⟨y₀, hyC, h2⟩
    obtain ⟨D, hD, hsD, hosc⟩ := h.osc t.finite_toSet (show 0 < τ / 4 by positivity) C' hC'
    obtain ⟨z, hz⟩ := h.nonempty D hD
    have h3 := h1 z (subset_closure (subset_convexHull ℝ _ ⟨D, ⟨hD, hsD.trans hs, hosc⟩, hz⟩))
    linarith [hge z (hsD hz)]
  set M : ℝ := 1 + ∑ g ∈ t, ‖g‖ with hM
  have hM0 : 0 < M := by positivity
  have hgM : ∀ g ∈ t, ‖g‖ ≤ M := fun g hg => by
    have := Finset.single_le_sum (f := fun g : X →L[ℝ] ℝ => ‖g‖) (fun i _ => norm_nonneg _) hg
    linarith
  obtain ⟨K, l, z, hl0, hl1, hz, hzy⟩ := exists_convex_comb hcl (show 0 < τ / (4 * M) by positivity)
  choose D hD hzD using hz
  refine ⟨K, l, D, y₀, ?_, hl0, hl1, fun j => ⟨(hD j).1, (hD j).2.1⟩, hyC, fun y hy => ?_⟩
  · by_contra hK
    have : K = 0 := by omega
    simp [this] at hl1
  have h1 : ∑ j ∈ Finset.range K, l j • y j ∈ C :=
    (h.convex C hC).sum_mem (fun j _ => hl0 j) hl1 fun j hj =>
      (hD j).2.1 (hy j (Finset.mem_range.mp hj))
  have h2 : ∑ j ∈ Finset.range K, l j • y j ∈ U := by
    refine hnh _ fun g hg => ?_
    have h3 : g (∑ j ∈ Finset.range K, l j • y j - y₀) =
        ∑ j ∈ Finset.range K, l j * (g (y j) - g (z j)) + g (∑ j ∈ Finset.range K, l j • z j - y₀) := by
      simp only [map_sub, map_sum, map_smul, smul_eq_mul, mul_sub, Finset.sum_sub_distrib]
      ring
    have h4 : |∑ j ∈ Finset.range K, l j * (g (y j) - g (z j))| ≤ τ / 4 := by
      calc _ ≤ ∑ j ∈ Finset.range K, |l j * (g (y j) - g (z j))| := Finset.abs_sum_le_sum_abs _ _
        _ ≤ ∑ j ∈ Finset.range K, l j * (τ / 4) := by
            refine Finset.sum_le_sum fun j hj => ?_
            rw [abs_mul, abs_of_nonneg (hl0 j)]
            exact mul_le_mul_of_nonneg_left
              ((hD j).2.2 g hg _ (hy j (Finset.mem_range.mp hj)) _ (hzD j)) (hl0 j)
        _ = τ / 4 := by rw [← Finset.sum_mul, hl1, one_mul]
    have h5 : |g (∑ j ∈ Finset.range K, l j • z j - y₀)| ≤ τ / 4 := by
      calc _ ≤ ‖g‖ * ‖∑ j ∈ Finset.range K, l j • z j - y₀‖ := by
            rw [← Real.norm_eq_abs]; exact g.le_opNorm _
        _ ≤ M * (τ / (4 * M)) := by gcongr; exact hgM g hg
        _ = τ / 4 := by field_simp
    rw [h3]
    calc _ ≤ _ := abs_add_le _ _
      _ ≤ τ / 4 + τ / 4 := add_le_add h4 h5
      _ < τ := by linarith
  have h6 := Metric.dist_le_diam_of_mem (hCb.subset inter_subset_right) ⟨h2, h1⟩ ⟨hyU, hyC⟩
  rw [dist_eq_norm] at h6
  linarith

/-- one combination -/
lemma Cells.norm1 (h : Cells 𝒞 κ) (u : X) (b : ℕ → ℝ) (T : Finset ℕ) {ϱ : ℝ} (hϱ : 0 < ϱ)
    (C : ℕ → Set X) (hC : ∀ t, C t ∈ 𝒞) :
    ∃ C', Shr 𝒞 C' C ∧ ∃ g : X →L[ℝ] ℝ, ‖g‖ ≤ 1 ∧ ∀ y y' : ℕ → X, (∀ t ∈ T, y t ∈ C' t) →
      (∀ t ∈ T, y' t ∈ C' t) → ‖u + ∑ t ∈ T, b t • y' t‖ - ϱ ≤ g (u + ∑ t ∈ T, b t • y t) := by
  classical
  let S : Set ℝ := {r | ∃ y : ℕ → X, (∀ t ∈ T, y t ∈ C t) ∧ ‖u + ∑ t ∈ T, b t • y t‖ = r}
  have hSb : BddAbove S := by
    refine ⟨‖u‖ + ∑ t ∈ T, |b t|, ?_⟩
    rintro _ ⟨y, hy, rfl⟩
    refine (norm_add_le _ _).trans (add_le_add le_rfl ((norm_sum_le _ _).trans
      (Finset.sum_le_sum fun t ht => ?_)))
    rw [norm_smul, Real.norm_eq_abs]
    calc _ ≤ |b t| * 1 := by gcongr; exact h.ball _ (hC t) _ (hy t ht)
      _ = _ := mul_one _
  choose z hz using fun t => h.nonempty _ (hC t)
  obtain ⟨_, ⟨y₀, hy₀, rfl⟩, hlt⟩ := exists_lt_of_lt_csSup (s := S) ⟨_, z, fun t _ => hz t, rfl⟩
    (show sSup S - ϱ / 2 < sSup S by linarith)
  obtain ⟨g, hg1, hg2⟩ := exists_norm_one_dual (u + ∑ t ∈ T, b t • y₀ t)
  set η : ℝ := ϱ / (2 * (T.card + 1)) with hη
  have hη0 : 0 < η := by positivity
  have hp : ∀ t, ∃ C' ∈ 𝒞, C' ⊆ C t ∧ (t ∈ T → ∀ y ∈ C', b t * g (y₀ t) - η ≤ b t * g y) := by
    intro t
    by_cases ht : t ∈ T
    · obtain ⟨C', h1, h2, h3⟩ := h.push (C t) (hC t) (b t • g) (b t * g (y₀ t) - η) ⟨y₀ t, hy₀ t ht, by
        change b t * g (y₀ t) - η < b t * g (y₀ t)
        linarith⟩
      exact ⟨C', h1, h2, fun _ => h3⟩
    · exact ⟨C t, hC t, subset_rfl, fun h' => absurd h' ht⟩
  choose C' hC' hs hge using hp
  refine ⟨C', fun t => ⟨hC' t, hs t⟩, g, hg1, fun y y' hy hy' => ?_⟩
  have h1 : ‖u + ∑ t ∈ T, b t • y' t‖ ≤ sSup S := le_csSup hSb ⟨y', fun t ht => hs t (hy' t ht), rfl⟩
  have h2 : g (u + ∑ t ∈ T, b t • y₀ t) - g (u + ∑ t ∈ T, b t • y t) ≤ ϱ / 2 := by
    simp only [map_add, map_sum, map_smul, smul_eq_mul]
    have h3 : ∑ t ∈ T, b t * g (y₀ t) - ∑ t ∈ T, b t * g (y t) ≤ T.card * η := by
      rw [← Finset.sum_sub_distrib]
      calc _ ≤ ∑ _t ∈ T, η := Finset.sum_le_sum fun t ht => by linarith [hge t ht (y t) (hy t ht)]
        _ = _ := by rw [Finset.sum_const, nsmul_eq_mul]
    have h4 : (T.card : ℝ) * η ≤ ϱ / 2 := by
      rw [hη, mul_div_assoc', div_le_div_iff₀ (by positivity) (by norm_num)]
      nlinarith
    linarith
  linarith

/-- **Robust norming.** -/
lemma Cells.norming (h : Cells 𝒞 κ) (E : Submodule ℝ X) [FiniteDimensional ℝ E] (T : Finset ℕ)
    {θ : ℝ} (hθ : 1 < θ) (C : ℕ → Set X) (hC : ∀ t, C t ∈ 𝒞) :
    ∃ (C' : ℕ → Set X) (Γ : Set (X →L[ℝ] ℝ)), Shr 𝒞 C' C ∧ Γ.Finite ∧ (∀ g ∈ Γ, ‖g‖ ≤ 1) ∧
      ∀ y : ℕ → X, (∀ t ∈ T, y t ∈ C' t) → ∀ u ∈ E, ∀ b : ℕ → ℝ,
        ∃ g ∈ Γ, ‖u + ∑ t ∈ T, b t • y t‖ ≤ θ * g (u + ∑ t ∈ T, b t • y t) := by
  classical
  have hκ := h.pos
  let W := E × (T → ℝ)
  have : ProperSpace E := FiniteDimensional.proper ℝ E
  set N : ℝ := (T.card : ℝ) with hN
  have hN0 : 0 ≤ N := Nat.cast_nonneg _
  set M : ℝ := 1 + 4 * N / κ with hM
  have hM0 : 0 < M := by positivity
  have hθ1 : 0 < θ - 1 := by linarith
  set η : ℝ := (θ - 1) / (2 * θ * M) with hη
  have hη0 : 0 < η := by positivity
  set δ : ℝ := η / (4 * (1 + N)) with hδ
  have hδ0 : 0 < δ := by positivity
  -- the coefficients as functions on `ℕ`
  let ext : (T → ℝ) → ℕ → ℝ := fun b t => if ht : t ∈ T then b ⟨t, ht⟩ else 0
  let Φ : (ℕ → X) → W → X := fun y p => (p.1 : X) + ∑ t ∈ T, ext p.2 t • y t
  have hΦsub : ∀ y p p', Φ y p - Φ y p' = Φ y (p - p') := by
    intro y p p'
    have e1 : ((p - p').1 : X) = p.1 - p'.1 := rfl
    have e2 : (p - p').2 = p.2 - p'.2 := rfl
    simp only [Φ, e1, e2]
    have : ∑ t ∈ T, ext (p.2 - p'.2) t • y t = ∑ t ∈ T, ext p.2 t • y t - ∑ t ∈ T, ext p'.2 t • y t := by
      rw [← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun t ht => ?_
      simp [ext, ht, sub_smul]
    rw [this]; abel
  have hΦsmul : ∀ y (c : ℝ) p, Φ y (c • p) = c • Φ y p := by
    intro y c p
    have e1 : ((c • p).1 : X) = c • (p.1 : X) := rfl
    have e2 : (c • p).2 = c • p.2 := rfl
    simp only [Φ, e1, e2, smul_add, Finset.smul_sum, smul_smul]
    congr 1
    refine Finset.sum_congr rfl fun t ht => ?_
    simp [ext, ht]
  have hext : ∀ (p : W) t, |ext p.2 t| ≤ ‖p‖ := by
    intro p t
    by_cases ht : t ∈ T
    · simp only [ext, ht, dite_true]
      exact ((norm_le_pi_norm p.2 ⟨t, ht⟩)).trans (norm_snd_le p)
    · simp [ext, ht]
  have hΦle : ∀ y : ℕ → X, (∀ t ∈ T, ‖y t‖ ≤ 1) → ∀ p, ‖Φ y p‖ ≤ (1 + N) * ‖p‖ := by
    intro y hy p
    calc ‖Φ y p‖ ≤ ‖(p.1 : X)‖ + ∑ t ∈ T, ‖ext p.2 t • y t‖ :=
          (norm_add_le _ _).trans (add_le_add le_rfl (norm_sum_le _ _))
      _ ≤ ‖p‖ + ∑ _t ∈ T, ‖p‖ := by
          refine add_le_add (norm_fst_le p) (Finset.sum_le_sum fun t ht => ?_)
          rw [norm_smul, Real.norm_eq_abs]
          calc _ ≤ ‖p‖ * 1 := mul_le_mul (hext p t) (hy t ht) (norm_nonneg _) (norm_nonneg _)
            _ = _ := mul_one _
      _ = _ := by rw [Finset.sum_const, nsmul_eq_mul]; ring
  obtain ⟨net, _, hnetf, hnet⟩ := (isCompact_sphere (0 : W) 1).finite_cover_balls hδ0
  obtain ⟨C', hC', hR⟩ := exists_shrink (𝒞 := 𝒞) hnetf.toFinset
    (fun p C => ∃ g : X →L[ℝ] ℝ, ‖g‖ ≤ 1 ∧ ∀ y y' : ℕ → X, (∀ t ∈ T, y t ∈ C t) →
      (∀ t ∈ T, y' t ∈ C t) → ‖Φ y' p‖ - η / 2 ≤ g (Φ y p))
    (fun p _ C C' hs ⟨g, h1, h2⟩ => ⟨g, h1, fun y y' hy hy' =>
      h2 y y' (fun t ht => (hs t).2 (hy t ht)) (fun t ht => (hs t).2 (hy' t ht))⟩)
    (fun p _ C hC => h.norm1 _ _ T (half_pos hη0) C hC) C hC
  choose! g hg1 hg2 using hR
  refine ⟨C', insert 0 (g '' net), hC', (hnetf.image g).insert 0, ?_, ?_⟩
  · rintro f (rfl | ⟨p, hp, rfl⟩)
    · simp
    · exact hg1 p (hnetf.mem_toFinset.mpr hp)
  intro y hy u hu b
  let p : W := (⟨u, hu⟩, fun t => b t)
  have hΦp : u + ∑ t ∈ T, b t • y t = Φ y p := by
    simp only [Φ, p]
    congr 1
    refine Finset.sum_congr rfl fun t ht => ?_
    simp [ext, ht]
  rw [hΦp]
  by_cases hp0 : p = 0
  · refine ⟨0, mem_insert _ _, ?_⟩
    have : Φ y p = 0 := by
      have := hΦsmul y 0 p
      rw [zero_smul, zero_smul] at this
      rw [hp0]; exact this
    simp [this]
  have hpn : 0 < ‖p‖ := norm_pos_iff.mpr hp0
  set p₁ : W := ‖p‖⁻¹ • p with hp₁
  have hp₁n : ‖p₁‖ = 1 := by rw [hp₁, norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ hpn.ne']
  obtain ⟨p₀, hp₀, hd⟩ := mem_iUnion₂.mp (hnet (show p₁ ∈ Metric.sphere (0 : W) 1 by simpa using hp₁n))
  rw [Metric.mem_ball, dist_eq_norm] at hd
  refine ⟨g p₀, mem_insert_of_mem _ ⟨p₀, hp₀, rfl⟩, ?_⟩
  have hp₀' := hnetf.mem_toFinset.mpr hp₀
  have hb1 : ∀ y' : ℕ → X, (∀ t ∈ T, y' t ∈ C' t) → ∀ t ∈ T, ‖y' t‖ ≤ 1 := fun y' hy' t ht =>
    h.ball _ (hC' t).1 _ (hy' t ht)
  have hdd : ∀ y' : ℕ → X, (∀ t ∈ T, y' t ∈ C' t) → ‖Φ y' p₁ - Φ y' p₀‖ ≤ η / 4 := by
    intro y' hy'
    rw [hΦsub]
    calc _ ≤ (1 + N) * ‖p₁ - p₀‖ := hΦle y' (hb1 y' hy') _
      _ ≤ (1 + N) * δ := by gcongr
      _ = η / 4 := by rw [hδ]; field_simp
  -- the functional is almost norming for all choices of points
  have key : ∀ y' : ℕ → X, (∀ t ∈ T, y' t ∈ C' t) → ‖Φ y' p₁‖ - η ≤ g p₀ (Φ y p₁) := by
    intro y' hy'
    have h1 := hg2 p₀ hp₀' y y' hy hy'
    have h2 := (abs_le.mp (abs_apply_le (hg1 p₀ hp₀') (Φ y p₁ - Φ y p₀))).1
    have h3 := hdd y hy
    have h4 := hdd y' hy'
    have h5 := norm_sub_norm_le (Φ y' p₁) (Φ y' p₀)
    rw [map_sub] at h2
    linarith
  set A := ‖Φ y p₁‖ with hA
  have hA0 : 0 ≤ A := norm_nonneg _
  have hle : ∀ y' : ℕ → X, (∀ t ∈ T, y' t ∈ C' t) → ‖Φ y' p₁‖ ≤ A + η := by
    intro y' hy'
    linarith [key y' hy', apply_le (hg1 p₀ hp₀') (Φ y p₁)]
  have hcoef : ∀ t ∈ T, |ext p₁.2 t| ≤ 2 * (A + η) / κ := by
    intro t ht
    obtain ⟨q, hq, q', hq', hqq⟩ := h.sep _ (hC' t).1
    have h1 : ∀ r ∈ C' t, ∀ t' ∈ T, Function.update y t r t' ∈ C' t' := by
      intro r hr t' ht'
      by_cases htt : t' = t
      · subst htt; simpa using hr
      · rw [Function.update_of_ne htt]; exact hy t' ht'
    have h2 : Φ (Function.update y t q) p₁ - Φ (Function.update y t q') p₁ = ext p₁.2 t • (q - q') := by
      simp only [Φ, add_sub_add_left_eq_sub]
      rw [← Finset.sum_sub_distrib, Finset.sum_eq_single_of_mem t ht]
      · simp [smul_sub]
      · intro t' _ htt
        rw [Function.update_of_ne htt, Function.update_of_ne htt, sub_self]
    have h3 : |ext p₁.2 t| * ‖q - q'‖ ≤ 2 * (A + η) := by
      rw [← Real.norm_eq_abs, ← norm_smul, ← h2]
      calc _ ≤ _ := norm_sub_le _ _
        _ ≤ (A + η) + (A + η) := add_le_add (hle _ (h1 q hq)) (hle _ (h1 q' hq'))
        _ = _ := by ring
    rw [le_div_iff₀ hκ]
    exact (mul_le_mul_of_nonneg_left hqq.le (abs_nonneg _)).trans h3
  have hsum : ∑ t ∈ T, |ext p₁.2 t| ≤ N * (2 * (A + η) / κ) := by
    calc _ ≤ ∑ _t ∈ T, 2 * (A + η) / κ := Finset.sum_le_sum hcoef
      _ = _ := by rw [Finset.sum_const, nsmul_eq_mul]
  have hfst : ‖(p₁.1 : X)‖ ≤ A + ∑ t ∈ T, |ext p₁.2 t| := by
    have h1 : (p₁.1 : X) = Φ y p₁ - ∑ t ∈ T, ext p₁.2 t • y t := by simp only [Φ]; abel
    rw [h1]
    refine (norm_sub_le _ _).trans (add_le_add le_rfl ((norm_sum_le _ _).trans
      (Finset.sum_le_sum fun t ht => ?_)))
    rw [norm_smul, Real.norm_eq_abs]
    calc _ ≤ |ext p₁.2 t| * 1 := by gcongr; exact hb1 y hy t ht
      _ = _ := mul_one _
  have hone : 1 ≤ ‖(p₁.1 : X)‖ + ∑ t ∈ T, |ext p₁.2 t| := by
    have hs0 : 0 ≤ ∑ t ∈ T, |ext p₁.2 t| := Finset.sum_nonneg fun _ _ => abs_nonneg _
    rw [← hp₁n, Prod.norm_def]
    refine max_le ?_ ?_
    · have : ‖p₁.1‖ = ‖(p₁.1 : X)‖ := rfl
      rw [this]; linarith
    · refine (pi_norm_le_iff_of_nonneg (by positivity)).mpr fun t => ?_
      have h1 := Finset.single_le_sum (f := fun t => |ext p₁.2 t|) (fun i _ => abs_nonneg _) t.2
      have h2 : ext p₁.2 t = p₁.2 t := by simp [ext]
      simp only [h2] at h1
      rw [Real.norm_eq_abs]
      linarith [norm_nonneg (p₁.1 : X)]
  have hAM : 1 ≤ M * (A + η) := by
    have h1 : 2 * (N * (2 * (A + η) / κ)) = 4 * N / κ * (A + η) := by ring
    have h2 : M * (A + η) = (A + η) + 4 * N / κ * (A + η) := by rw [hM]; ring
    rw [h2]
    linarith
  have hfin : A ≤ θ * g p₀ (Φ y p₁) := by
    have h1 := key y hy
    have h2 : θ * η * 2 * M = θ - 1 := by rw [hη]; field_simp
    have h3 : θ * η ≤ (θ - 1) * A := by
      have h4 : (θ - 1) * 1 ≤ (θ - 1) * (M * (A + η)) := by gcongr
      have h5 : M * (θ * η * 2) ≤ M * ((θ - 1) * (A + η)) := by nlinarith
      have h6 := le_of_mul_le_mul_left h5 hM0
      nlinarith
    calc A ≤ θ * (A - η) := by nlinarith
      _ ≤ _ := by gcongr
  have hpp : p = ‖p‖ • p₁ := by rw [hp₁, smul_smul, mul_inv_cancel₀ hpn.ne', one_smul]
  have hΦpp : Φ y p = ‖p‖ • Φ y p₁ := by rw [← hΦsmul, ← hpp]
  rw [hΦpp, norm_smul, norm_norm, map_smul, smul_eq_mul]
  calc ‖p‖ * A ≤ ‖p‖ * (θ * g p₀ (Φ y p₁)) := by gcongr
    _ = _ := by ring

end P003

#print axioms P003.Cells.norming
#print axioms P003.Cells.split
#print axioms P003.Cells.far
