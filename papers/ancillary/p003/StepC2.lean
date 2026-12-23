import Mathlib
import Final2

/-!
Step C of the proof of Proposition 14 without the theorem of Rosenthal and of Bourgain, Fremlin and Talagrand.

If `0` is in the weak closure of a bounded set `D` and (II_θ) fails for `D`, then `X` contains the spaces `ℓ₁ⁿ`
uniformly, and hence almost isometrically (James).  The proof uses an ultrafilter `𝒰` on `D` that converges weakly
to `0`, iterated quantifiers "for `𝒰`-most `u`", and the weak* compactness of the unit ball of the dual space.
-/

set_option autoImplicit false

open Set Filter Topology

namespace P003

variable {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]

lemma exists_ultrafilter {D : Set X} (hD : WNull D) :
    ∃ 𝒰 : Ultrafilter X, D ∈ (𝒰 : Filter X) ∧ ∀ g : X →L[ℝ] ℝ, Tendsto g 𝒰 (𝓝 0) := by
  classical
  choose u hu1 hu2 using fun p : Finset (X →L[ℝ] ℝ) × ℕ =>
    hD (p.1 : Set (X →L[ℝ] ℝ)) p.1.finite_toSet (1 / ((p.2 : ℝ) + 1)) (by positivity)
  refine ⟨Ultrafilter.of (map u atTop), Ultrafilter.of_le _ (mem_map.mpr (univ_mem' hu1)),
    fun g => ?_⟩
  have h1 : Tendsto (fun p => g (u p)) atTop (𝓝 0) := by
    have h2 : Tendsto (fun p : Finset (X →L[ℝ] ℝ) × ℕ => 1 / ((p.2 : ℝ) + 1)) atTop (𝓝 0) := by
      have h3 : Tendsto (Prod.snd : Finset (X →L[ℝ] ℝ) × ℕ → ℕ) atTop atTop := by
        rw [← prod_atTop_atTop_eq]
        exact tendsto_snd
      exact tendsto_one_div_add_atTop_nhds_zero_nat.comp h3
    refine squeeze_zero_norm' ?_ h2
    filter_upwards [eventually_ge_atTop (({g} : Finset (X →L[ℝ] ℝ)), 0)] with p hp
    exact hu2 p g (hp.1 (Finset.mem_singleton_self g))
  exact (tendsto_map'_iff.mpr h1).mono_left (Ultrafilter.of_le _)

/-- for `𝒰`-most `u₁`, for `𝒰`-most `u₂`, …, for `𝒰`-most `uₙ` there is `f ∈ B` with `f uᵢ ≥ θ` for all `i` -/
def Iter (𝒰 : Ultrafilter X) (θ : ℝ) : ℕ → Set (WeakDual ℝ X) → Prop
  | 0, B => B.Nonempty
  | n + 1, B => ∀ᶠ u in (𝒰 : Filter X), Iter 𝒰 θ n (B ∩ {f | θ ≤ f u})

variable {𝒰 : Ultrafilter X} {θ η : ℝ}

lemma Iter.mono : ∀ {n : ℕ} {B B' : Set (WeakDual ℝ X)}, B ⊆ B' → Iter 𝒰 θ n B → Iter 𝒰 θ n B'
  | 0, _, _, h, hB => Set.Nonempty.mono h hB
  | _ + 1, _, _, h, hB => Filter.Eventually.mono hB fun _ hu =>
      Iter.mono (inter_subset_inter_left _ h) hu

lemma Iter.nonempty : ∀ {n : ℕ} {B : Set (WeakDual ℝ X)}, Iter 𝒰 θ n B → B.Nonempty
  | 0, _, h => h
  | _ + 1, _, h => by
    obtain ⟨u, hu⟩ := Filter.Eventually.exists h
    exact (Iter.nonempty hu).mono inter_subset_left

lemma Iter.drop {n : ℕ} {B : Set (WeakDual ℝ X)} (h : Iter 𝒰 θ (n + 1) B) : Iter 𝒰 θ n B := by
  obtain ⟨u, hu⟩ := Filter.Eventually.exists h
  exact hu.mono inter_subset_left

lemma Iter.union : ∀ {n : ℕ} {B B' : Set (WeakDual ℝ X)}, Iter 𝒰 θ n (B ∪ B') →
    Iter 𝒰 θ n B ∨ Iter 𝒰 θ n B'
  | 0, _, _, h => union_nonempty.mp h
  | n + 1, B, B', h => by
    have h1 : ∀ᶠ u in (𝒰 : Filter X),
        Iter 𝒰 θ n (B ∩ {f | θ ≤ f u}) ∨ Iter 𝒰 θ n (B' ∩ {f | θ ≤ f u}) :=
      Filter.Eventually.mono h fun u hu => Iter.union (by rwa [← union_inter_distrib_right])
    exact Ultrafilter.eventually_or.mp h1

/-- the key step: one more vector on which the functional is small -/
lemma Iter.low (h𝒰 : ∀ g : X →L[ℝ] ℝ, Tendsto g 𝒰 (𝓝 0)) (hη : 0 < η) {n : ℕ}
    {B : Set (WeakDual ℝ X)} (hB : IsCompact B) (h : Iter 𝒰 θ n B) :
    ∀ᶠ w in (𝒰 : Filter X), Iter 𝒰 θ n (B ∩ {f | f w ≤ η}) := by
  by_contra hno
  rw [← Ultrafilter.eventually_not] at hno
  set A : Set X := {w | ¬ Iter 𝒰 θ n (B ∩ {f | f w ≤ η})} with hA
  have hAu : ∀ᶠ w in (𝒰 : Filter X), w ∈ A := hno
  have hfin : ∀ W : Finset X, (∀ w ∈ W, w ∈ A) →
      Iter 𝒰 θ n (B ∩ {f | ∀ w ∈ W, η ≤ f w}) := by
    classical
    intro W
    induction W using Finset.induction_on with
    | empty => intro _; simpa using h
    | insert w W hw ih =>
      intro hWA
      have h1 := ih fun w' hw' => hWA w' (Finset.mem_insert_of_mem hw')
      have h2 : B ∩ {f : WeakDual ℝ X | ∀ w ∈ W, η ≤ f w} ⊆
          (B ∩ {f | f w ≤ η}) ∪ (B ∩ {f | ∀ w' ∈ insert w W, η ≤ f w'}) := by
        rintro f ⟨hf, hf'⟩
        rcases le_total (f w) η with h | h
        · exact Or.inl ⟨hf, h⟩
        · refine Or.inr ⟨hf, fun w' hw' => ?_⟩
          rcases Finset.mem_insert.mp hw' with rfl | h'
          · exact h
          · exact hf' w' h'
      rcases (h1.mono h2).union with h3 | h3
      · exact absurd h3 (hWA w (Finset.mem_insert_self _ _))
      · exact h3
  obtain ⟨f, _, hf⟩ : (B ∩ ⋂ w : A, {f : WeakDual ℝ X | η ≤ f w}).Nonempty := by
    refine hB.inter_iInter_nonempty (fun w : A => {f : WeakDual ℝ X | η ≤ f w})
      (fun w => isClosed_le continuous_const (WeakDual.eval_continuous _)) fun W => ?_
    classical
    refine (hfin (W.image fun w : A => (w : X)) fun w hw => ?_).nonempty.mono ?_
    · obtain ⟨w', _, rfl⟩ := Finset.mem_image.mp hw
      exact w'.2
    · rintro f ⟨hf, hf'⟩
      refine ⟨hf, ?_⟩
      simp only [mem_iInter]
      intro w hw
      exact hf' w (Finset.mem_image_of_mem _ hw)
  have h1 : ∀ᶠ w in (𝒰 : Filter X), f w < η :=
    (h𝒰 (WeakDual.toStrongDual f)).eventually (gt_mem_nhds hη)
  obtain ⟨w, hw1, hw2⟩ := (h1.and hAu).exists
  have h3 : η ≤ f w := mem_iInter.mp hf ⟨w, hw2⟩
  linarith

/-- for `𝒰`-most `u₁`, …, for `𝒰`-most `uₙ` all `2ⁿ` patterns appear -/
def Pat (𝒰 : Ultrafilter X) (θ η : ℝ) : ℕ → Set (WeakDual ℝ X) → Prop
  | 0, B => B.Nonempty
  | n + 1, B => ∀ᶠ w in (𝒰 : Filter X),
      Pat 𝒰 θ η n (B ∩ {f | θ ≤ f w}) ∧ Pat 𝒰 θ η n (B ∩ {f | f w ≤ η})

lemma Iter.pat (h𝒰 : ∀ g : X →L[ℝ] ℝ, Tendsto g 𝒰 (𝓝 0)) (hη : 0 < η) :
    ∀ {n : ℕ} {B : Set (WeakDual ℝ X)}, IsCompact B → Iter 𝒰 θ n B → Pat 𝒰 θ η n B
  | 0, _, _, h => h
  | n + 1, B, hB, h => by
    have h1 := Iter.low h𝒰 hη hB h.drop
    have h2 : ∀ᶠ u in (𝒰 : Filter X), Iter 𝒰 θ n (B ∩ {f | θ ≤ f u}) := h
    exact (h2.and h1).mono fun w hw =>
      ⟨Iter.pat h𝒰 hη (hB.inter_right (isClosed_le continuous_const (WeakDual.eval_continuous w))) hw.1,
        Iter.pat h𝒰 hη (hB.inter_right (isClosed_le (WeakDual.eval_continuous w) continuous_const)) hw.2⟩

lemma Pat.extract {D : Set X} (hD : D ∈ (𝒰 : Filter X)) :
    ∀ (n : ℕ) (𝓑 : Set (Set (WeakDual ℝ X))), 𝓑.Finite → (∀ B ∈ 𝓑, Pat 𝒰 θ η n B) →
      ∃ v : ℕ → X, (∀ i < n, v i ∈ D) ∧ ∀ B ∈ 𝓑, ∀ s : ℕ → Prop,
        ∃ f ∈ B, ∀ i < n, (s i → θ ≤ f (v i)) ∧ (¬ s i → f (v i) ≤ η)
  | 0, 𝓑, _, h => ⟨fun _ => 0, fun i hi => absurd hi (Nat.not_lt_zero i), fun B hB s => by
      obtain ⟨f, hf⟩ := h B hB
      exact ⟨f, hf, fun i hi => absurd hi (Nat.not_lt_zero i)⟩⟩
  | n + 1, 𝓑, h𝓑, h => by
    have h1 : ∀ᶠ w in (𝒰 : Filter X), ∀ B ∈ 𝓑,
        Pat 𝒰 θ η n (B ∩ {f | θ ≤ f w}) ∧ Pat 𝒰 θ η n (B ∩ {f | f w ≤ η}) := by
      rw [eventually_all_finite h𝓑]
      exact h
    obtain ⟨w, hw, hwD⟩ := (h1.and hD).exists
    obtain ⟨v, hvD, hv⟩ := Pat.extract hD n
      ((fun B => B ∩ {f | θ ≤ f w}) '' 𝓑 ∪ (fun B => B ∩ {f | f w ≤ η}) '' 𝓑)
      ((h𝓑.image _).union (h𝓑.image _)) (by
        rintro _ (⟨B, hB, rfl⟩ | ⟨B, hB, rfl⟩)
        · exact (hw B hB).1
        · exact (hw B hB).2)
    refine ⟨fun i => Nat.casesOn i w v, ?_, ?_⟩
    · intro i hi
      cases i with
      | zero => exact hwD
      | succ i => exact hvD i (Nat.lt_of_succ_lt_succ hi)
    · intro B hB s
      by_cases h0 : s 0
      · obtain ⟨f, hf, hf'⟩ := hv _ (Or.inl ⟨B, hB, rfl⟩) fun i => s (i + 1)
        refine ⟨f, hf.1, fun i hi => ?_⟩
        cases i with
        | zero => exact ⟨fun _ => hf.2, fun h => absurd h0 h⟩
        | succ i => exact hf' i (Nat.lt_of_succ_lt_succ hi)
      · obtain ⟨f, hf, hf'⟩ := hv _ (Or.inr ⟨B, hB, rfl⟩) fun i => s (i + 1)
        refine ⟨f, hf.1, fun i hi => ?_⟩
        cases i with
        | zero => exact ⟨fun h => absurd h h0, fun _ => hf.2⟩
        | succ i => exact hf' i (Nat.lt_of_succ_lt_succ hi)

/-! ### Uniform copies of `ℓ₁ⁿ` -/

/-- for every `n` there are `n` vectors in the unit ball with the lower `ℓ₁`-estimate with constant `c` -/
def L1c (X : Type*) [NormedAddCommGroup X] [NormedSpace ℝ X] (c : ℝ) : Prop :=
  ∀ n : ℕ, ∃ e : ℕ → X, (∀ i, ‖e i‖ ≤ 1) ∧ ∀ a : ℕ → ℝ,
    c * ∑ i ∈ Finset.range n, |a i| ≤ ‖∑ i ∈ Finset.range n, a i • e i‖

/-- the unit ball of the dual space with the weak* topology -/
noncomputable def dualBall (X : Type*) [NormedAddCommGroup X] [NormedSpace ℝ X] : Set (WeakDual ℝ X) :=
  WeakDual.toStrongDual ⁻¹' Metric.closedBall (0 : X →L[ℝ] ℝ) 1

lemma dualBall_le {f : WeakDual ℝ X} (hf : f ∈ dualBall X) (x : X) : |f x| ≤ ‖x‖ := by
  have h1 : ‖WeakDual.toStrongDual f‖ ≤ 1 := by simpa [dualBall] using hf
  calc |f x| = ‖WeakDual.toStrongDual f x‖ := rfl
    _ ≤ ‖WeakDual.toStrongDual f‖ * ‖x‖ := (WeakDual.toStrongDual f).le_opNorm x
    _ ≤ 1 * ‖x‖ := by gcongr
    _ = ‖x‖ := one_mul _

lemma l1c_of_iter (h𝒰 : ∀ g : X →L[ℝ] ℝ, Tendsto g 𝒰 (𝓝 0)) {D : Set X}
    (hD : D ∈ (𝒰 : Filter X)) (hD1 : ∀ u ∈ D, ‖u‖ ≤ 1) (hθ : 0 < θ)
    (h : ∀ n, Iter 𝒰 θ n (dualBall X)) : L1c X (θ / 4) := by
  intro n
  obtain ⟨v, hvD, hv⟩ := Pat.extract (η := θ / 2) hD n {dualBall X} (finite_singleton _) (by
    rintro _ rfl
    exact (h n).pat h𝒰 (half_pos hθ) (WeakDual.isCompact_closedBall 0 1))
  refine ⟨fun i => if i < n then v i else 0, fun i => ?_, fun a => ?_⟩
  · by_cases hi : i < n
    · simpa [hi] using hD1 _ (hvD i hi)
    · simp [hi]
  have h0 : ∑ i ∈ Finset.range n, a i • (if i < n then v i else 0) =
      ∑ i ∈ Finset.range n, a i • v i :=
    Finset.sum_congr rfl fun i hi => by simp [Finset.mem_range.mp hi]
  rw [h0]
  obtain ⟨f, hf, hf'⟩ := hv _ rfl fun i => 0 ≤ a i
  obtain ⟨g, hg, hg'⟩ := hv _ rfl fun i => ¬ 0 ≤ a i
  have h1 : θ / 2 * ∑ i ∈ Finset.range n, |a i| ≤
      f (∑ i ∈ Finset.range n, a i • v i) - g (∑ i ∈ Finset.range n, a i • v i) := by
    rw [map_sum, map_sum, ← Finset.sum_sub_distrib, Finset.mul_sum]
    refine Finset.sum_le_sum fun i hi => ?_
    have hi := Finset.mem_range.mp hi
    simp only [map_smul, smul_eq_mul]
    by_cases h0 : 0 ≤ a i
    · have h2 := (hf' i hi).1 h0
      have h3 := (hg' i hi).2 (not_not.mpr h0)
      rw [abs_of_nonneg h0]
      nlinarith
    · have h2 := (hf' i hi).2 h0
      have h3 := (hg' i hi).1 h0
      have h4 : a i < 0 := not_le.mp h0
      rw [abs_of_neg h4]
      nlinarith
  have h2 := (abs_le.mp (dualBall_le hf (∑ i ∈ Finset.range n, a i • v i))).2
  have h3 := (abs_le.mp (dualBall_le hg (∑ i ∈ Finset.range n, a i • v i))).1
  linarith

/-- James's argument for finite sequences -/
lemma L1c.double {c : ℝ} (h : L1c X c) (hno : ¬ L1c X (1 / 2)) : L1c X (2 * c) := by
  unfold L1c at hno
  push Not at hno
  obtain ⟨m, hm⟩ := hno
  intro n
  obtain ⟨e, he1, he⟩ := h (n * m)
  choose a ha using fun t : ℕ => hm (fun i => e (t * m + i)) fun i => he1 _
  set S : ℕ → ℝ := fun t => ∑ i ∈ Finset.range m, |a t i| with hS
  have hSpos : ∀ t, 0 < S t := by
    intro t
    have h1 := (norm_nonneg _).trans_lt (ha t)
    have h2 : 0 < 1 / 2 * S t := h1
    linarith
  refine ⟨fun t => (2 / S t) • ∑ i ∈ Finset.range m, a t i • e (t * m + i), fun t => ?_,
    fun b => ?_⟩
  · have h1 : ‖∑ i ∈ Finset.range m, a t i • e (t * m + i)‖ ≤ 1 / 2 * S t := (ha t).le
    have h2 := hSpos t
    simp only
    rw [norm_smul, Real.norm_eq_abs, abs_of_pos (by positivity)]
    calc 2 / S t * ‖∑ i ∈ Finset.range m, a t i • e (t * m + i)‖ ≤ 2 / S t * (1 / 2 * S t) := by
          gcongr
      _ = 1 := by field_simp
  · have h1 := he fun k => b (k / m) * (2 / S (k / m)) * a (k / m) (k % m)
    rw [sum_range_pairs, sum_range_pairs] at h1
    have h2 : ∑ t ∈ Finset.range n, ∑ i ∈ Finset.range m,
        |b ((t * m + i) / m) * (2 / S ((t * m + i) / m)) * a ((t * m + i) / m) ((t * m + i) % m)| =
        2 * ∑ t ∈ Finset.range n, |b t| := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun t _ => ?_
      have h3 := hSpos t
      calc _ = ∑ i ∈ Finset.range m, |b t| * (2 / S t) * |a t i| := by
            refine Finset.sum_congr rfl fun i hi => ?_
            rw [pair_mod (Finset.mem_range.mp hi), pair_div (Finset.mem_range.mp hi), abs_mul,
              abs_mul, abs_of_pos (show 0 < 2 / S t by positivity)]
        _ = |b t| * (2 / S t) * S t := by rw [← Finset.mul_sum]
        _ = 2 * |b t| := by field_simp
    have h3 : ∑ t ∈ Finset.range n, ∑ i ∈ Finset.range m,
        (b ((t * m + i) / m) * (2 / S ((t * m + i) / m)) * a ((t * m + i) / m) ((t * m + i) % m)) •
          e (t * m + i) =
        ∑ t ∈ Finset.range n,
          b t • ((2 / S t) • ∑ i ∈ Finset.range m, a t i • e (t * m + i)) := by
      refine Finset.sum_congr rfl fun t _ => ?_
      rw [smul_smul, Finset.smul_sum]
      refine Finset.sum_congr rfl fun i hi => ?_
      rw [pair_mod (Finset.mem_range.mp hi), pair_div (Finset.mem_range.mp hi), smul_smul]
    rw [h2, h3] at h1
    linarith

lemma L1c.hasL1n {c : ℝ} (hc : 0 < c) (h : L1c X c) : HasL1n X := by
  have h2 : L1c X (1 / 2) := by
    by_contra hno
    have h1 : ∀ j : ℕ, L1c X (2 ^ j * c) := by
      intro j
      induction j with
      | zero => simpa using h
      | succ j ih =>
        have h3 := ih.double hno
        rwa [← mul_assoc, ← pow_succ'] at h3
    obtain ⟨j, hj⟩ := pow_unbounded_of_one_lt (1 / (2 * c)) (one_lt_two (α := ℝ))
    refine hno fun n => ?_
    obtain ⟨e, he1, he⟩ := h1 j n
    refine ⟨e, he1, fun a => le_trans ?_ (he a)⟩
    refine mul_le_mul_of_nonneg_right ?_ (Finset.sum_nonneg fun i _ => abs_nonneg _)
    rw [div_lt_iff₀ (by positivity)] at hj
    linarith
  intro n
  obtain ⟨e, he1, he⟩ := h2 n
  refine ⟨e, fun a => ⟨he a, (norm_sum_le _ _).trans (Finset.sum_le_sum fun i _ => ?_)⟩⟩
  rw [norm_smul, Real.norm_eq_abs]
  exact mul_le_of_le_one_right (abs_nonneg _) (he1 i)

/-! ### Step C -/

/-- the functionals in the dual ball that are at least `θ` on all `v i`, `i ∈ σ` -/
noncomputable def slab (θ : ℝ) (v : ℕ → X) (σ : Finset ℕ) : Set (WeakDual ℝ X) :=
  dualBall X ∩ {f | ∀ i ∈ σ, θ ≤ f (v i)}

/-- one step of the choice of the vectors -/
lemma choice_step (h𝒰 : ∀ g : X →L[ℝ] ℝ, Tendsto g 𝒰 (𝓝 0)) {D : Set X}
    (hD : D ∈ (𝒰 : Filter X)) {κ r : ℝ} (hDκ : ∀ u ∈ D, κ ≤ ‖u‖) (hr : 0 < r) (hrκ : r < κ / 2)
    {Γ : Set (X →L[ℝ] ℝ)} (hΓ : Γ.Finite) {q : ℕ} (hq : ¬ Iter 𝒰 θ q (dualBall X)) :
    ∀ t : ℕ, ∃ v v' : ℕ → X, (∀ i < t, v i ∈ D) ∧ (∀ i < t, ‖v' i - v i‖ ≤ r) ∧
      (∀ i < t, ∀ g ∈ Γ, g (v' i) = 0) ∧
      BasicList (3 / 2 / vv t) ((List.range t).map v') ∧
      ∀ σ ⊆ Finset.range t, σ.card ≤ q → ¬ Iter 𝒰 θ (q - σ.card) (slab θ v σ) := by
  intro t
  induction t with
  | zero =>
    refine ⟨fun _ => 0, fun _ => 0, fun i hi => absurd hi (Nat.not_lt_zero i),
      fun i hi => absurd hi (Nat.not_lt_zero i), fun i hi => absurd hi (Nat.not_lt_zero i),
      ⟨by simp, fun a m => by simp [psum]⟩, fun σ hσ _ => ?_⟩
    have h1 : σ = ∅ := by simpa using hσ
    subst h1
    simpa [slab] using hq
  | succ t ih =>
    obtain ⟨v, v', h1, h2, h3, h4, h5⟩ := ih
    have v0 : 0 < vv t := by linarith [vv_gt t]
    have v1 : 0 < vv (t + 1) := by linarith [vv_gt (t + 1)]
    obtain ⟨Γ₁, hΓ₁, hb⟩ := basic_step (C := 3 / 2 / vv t) (θ := vv t / vv (t + 1))
      (by rw [le_div_iff₀ v0]; linarith [vv_le t])
      (by rw [one_lt_div v1]; exact vv_succ _) h4
    obtain ⟨τ, hτ, hc⟩ := lemma3 (hΓ.union hΓ₁) hr
    have c1 : ∀ᶠ u in (𝒰 : Filter X), ∀ g ∈ Γ ∪ Γ₁, |g u| ≤ τ := by
      rw [eventually_all_finite (hΓ.union hΓ₁)]
      intro g _
      have := (h𝒰 g).abs
      rw [abs_zero] at this
      exact (this.eventually (gt_mem_nhds hτ)).mono fun n hn => hn.le
    have c2 : ∀ᶠ u in (𝒰 : Filter X), ∀ σ ∈ (Finset.range t).powerset, σ.card < q →
        ¬ Iter 𝒰 θ (q - σ.card - 1) (slab θ v σ ∩ {f | θ ≤ f u}) := by
      rw [eventually_all_finset]
      intro σ hσ
      rw [eventually_imp_distrib_left]
      intro hσq
      have h6 := h5 σ (Finset.mem_powerset.mp hσ) hσq.le
      obtain ⟨m, hm⟩ : ∃ m, q - σ.card = m + 1 := ⟨q - σ.card - 1, by omega⟩
      rw [hm] at h6 ⊢
      rw [Nat.add_sub_cancel]
      exact Ultrafilter.eventually_not.mpr h6
    obtain ⟨u, hu1, hu2, huD⟩ := (c1.and (c2.and hD)).exists
    obtain ⟨y, hy1, hy2⟩ := hc u hu1
    have e1 : ∀ i < t, (fun i => if i < t then v i else u) i = v i := fun i hi => by simp [hi]
    refine ⟨fun i => if i < t then v i else u, fun i => if i < t then v' i else u - y,
      ?_, ?_, ?_, ?_, ?_⟩
    · intro i hi
      by_cases hit : i < t
      · simpa [hit] using h1 i hit
      · simpa [hit] using huD
    · intro i hi
      by_cases hit : i < t
      · simpa [hit] using h2 i hit
      · have : u - y - u = -y := by abel
        simp only [hit, ite_false]
        rw [this, norm_neg]
        exact hy1
    · intro i hi g hg
      by_cases hit : i < t
      · simpa [hit] using h3 i hit g hg
      · simp only [hit, ite_false]
        rw [map_sub, hy2 g (Or.inl hg), sub_self]
    · have h6 := hb (u - y) (by
        intro h0
        have h7 : u = y := sub_eq_zero.mp h0
        have h8 := hDκ _ huD
        rw [h7] at h8
        have : 0 < κ := by linarith
        linarith) (fun g hg => by rw [map_sub, hy2 g (Or.inr hg), sub_self])
      have h7 : 3 / 2 / vv t * (vv t / vv (t + 1)) = 3 / 2 / vv (t + 1) := by field_simp
      rw [h7] at h6
      rw [List.range_succ, List.map_append]
      have h8 : (List.range t).map (fun i => if i < t then v' i else u - y) =
          (List.range t).map v' :=
        List.map_congr_left fun i hi => by simp [List.mem_range.mp hi]
      rw [h8]
      simpa using h6
    · intro σ hσ hσq
      by_cases ht : t ∈ σ
      · have hcard : (σ.erase t).card + 1 = σ.card := Finset.card_erase_add_one ht
        have hsub : σ.erase t ⊆ Finset.range t := by
          intro i hi
          have h6 := Finset.mem_range.mp (hσ (Finset.mem_of_mem_erase hi))
          have h7 := Finset.ne_of_mem_erase hi
          exact Finset.mem_range.mpr (by omega)
        have h6 := hu2 (σ.erase t) (Finset.mem_powerset.mpr hsub) (by omega)
        have h7 : q - (σ.erase t).card - 1 = q - σ.card := by omega
        rw [h7] at h6
        refine fun h8 => h6 (h8.mono ?_)
        rintro f ⟨hf, hf'⟩
        refine ⟨⟨hf, fun i hi => ?_⟩, ?_⟩
        · have h9 := hf' i (Finset.mem_of_mem_erase hi)
          rwa [e1 i (Finset.mem_range.mp (hsub hi))] at h9
        · have h9 := hf' t ht
          simpa using h9
      · have hsub : σ ⊆ Finset.range t := by
          intro i hi
          have h6 := Finset.mem_range.mp (hσ hi)
          have h7 : i ≠ t := fun h => ht (h ▸ hi)
          exact Finset.mem_range.mpr (by omega)
        refine fun h8 => h5 σ hsub hσq (h8.mono ?_)
        rintro f ⟨hf, hf'⟩
        refine ⟨hf, fun i hi => ?_⟩
        have h9 := hf' i hi
        rwa [e1 i (Finset.mem_range.mp (hsub hi))] at h9

/-- **Step C** without quoted theorems: if `X` does not contain the spaces `ℓ₁ⁿ` uniformly, then (II_θ)
holds for every `θ > 0`. -/
theorem stepC' (hX : ¬ HasL1n X) {D : Set X} (hD : WNull D) {κ θ : ℝ} (hθ : 0 < θ)
    (hDκ : ∀ u ∈ D, κ ≤ ‖u‖) (hD1 : ∀ u ∈ D, ‖u‖ ≤ 1) : PropII D κ θ := by
  obtain ⟨𝒰, hD𝒰, h𝒰⟩ := exists_ultrafilter hD
  obtain ⟨q, hq⟩ : ∃ q, ¬ Iter 𝒰 θ q (dualBall X) := by
    by_contra h
    push Not at h
    exact hX ((l1c_of_iter h𝒰 hD𝒰 hD1 hθ h).hasL1n (by positivity))
  intro Γ k r hΓ hr hrκ
  obtain ⟨v, v', h1, h2, h3, h4, h5⟩ := choice_step (θ := θ) h𝒰 hD𝒰 hDκ hr hrκ hΓ hq (2 * k * q + 1)
  refine ⟨2 * k * q + 1, v, v', h1, h2, h3, h4.mono ?_, ?_⟩
  · have := vv_gt (2 * k * q + 1)
    rw [div_le_iff₀ (by linarith)]
    linarith
  -- a functional is at least `θ` on fewer than `q` of the vectors
  have hcount : ∀ f : X →L[ℝ] ℝ, ‖f‖ ≤ 1 →
      ((Finset.range (2 * k * q + 1)).filter fun i => θ ≤ f (v i)).card ≤ q := by
    intro f hf
    by_contra hcon
    push Not at hcon
    obtain ⟨σ, hσ1, hσ2⟩ := Finset.exists_subset_card_eq hcon.le
    have h6 := h5 σ (hσ1.trans (Finset.filter_subset _ _)) hσ2.le
    rw [hσ2, Nat.sub_self] at h6
    refine h6 ⟨StrongDual.toWeakDual f, by simpa [dualBall] using hf, fun i hi => ?_⟩
    exact (Finset.mem_filter.mp (hσ1 hi)).2
  intro f hf
  by_contra hcon
  push Not at hcon
  have h6 : Finset.range (2 * k * q + 1) ⊆ Finset.univ.biUnion fun j : Fin k =>
      ((Finset.range (2 * k * q + 1)).filter fun i => θ ≤ f j (v i)) ∪
      ((Finset.range (2 * k * q + 1)).filter fun i => θ ≤ (-f j) (v i)) := by
    intro i hi
    obtain ⟨j, hj⟩ := hcon (v i) ⟨i, Finset.mem_range.mp hi, rfl⟩
    refine Finset.mem_biUnion.mpr ⟨j, Finset.mem_univ j, Finset.mem_union.mpr ?_⟩
    rcases le_abs.mp hj.le with h | h
    · exact Or.inl (Finset.mem_filter.mpr ⟨hi, h⟩)
    · exact Or.inr (Finset.mem_filter.mpr ⟨hi, h⟩)
  have h7 := (Finset.card_le_card h6).trans Finset.card_biUnion_le
  have h8 : ∑ j : Fin k, (((Finset.range (2 * k * q + 1)).filter fun i => θ ≤ f j (v i)) ∪
      ((Finset.range (2 * k * q + 1)).filter fun i => θ ≤ (-f j) (v i))).card ≤
      ∑ _j : Fin k, 2 * q := by
    refine Finset.sum_le_sum fun j _ => (Finset.card_union_le _ _).trans ?_
    have h9 := hcount (f j) (hf j)
    have h10 := hcount (-f j) (by rw [norm_neg]; exact hf j)
    omega
  have h9 : ∑ _j : Fin k, 2 * q = 2 * k * q := by
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul]
    ring
  rw [Finset.card_range] at h7
  omega

end P003

#print axioms P003.stepC'
