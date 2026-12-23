import Mathlib
import RNPCalc
import Sec5d

/-!
Spaces that do not contain the spaces `ℓ₁ⁿ` uniformly (`¬ HasL1n X`).
In Lemma 6 and Lemma 11 the paper uses Pisier's theorem and type `p > 1`.  Here an elementary argument is
sufficient:
* `hasL1n_of_good`: if for some `c > 0` and for all large `k` there are `2^k` vectors in the unit ball all of whose
  signed sums have norm at least `c 2^k`, then `X` contains the spaces `ℓ₁ⁿ` with constant `1/2`.
* `Cells.avg`: if `X` does not contain them, then the averages of the points of `2^k` cells can be made almost
  independent of the choice of the points by shrinking the cells.
-/

set_option autoImplicit false

open Set Filter Topology

namespace P003

universe u

variable {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X] {𝒞 : Set (Set X)} {κ : ℝ}

/-- there are `2^k` vectors in the unit ball all of whose signed sums are large -/
def GoodS (X : Type u) [NormedAddCommGroup X] [NormedSpace ℝ X] (c : ℝ) (k : ℕ) : Prop :=
  ∃ w : Fin (2 ^ k) → X, (∀ i, ‖w i‖ ≤ 1) ∧ ∀ σ : Fin (2 ^ k) → ℝ, (∀ i, σ i = 1 ∨ σ i = -1) →
    c * 2 ^ k ≤ ‖∑ i, σ i • w i‖

lemma sign_abs {s : ℝ} (h : s = 1 ∨ s = -1) : |s| = 1 := by rcases h with rfl | rfl <;> simp
lemma sign_mul {s t : ℝ} (h : s = 1 ∨ s = -1) (h' : t = 1 ∨ t = -1) : s * t = 1 ∨ s * t = -1 := by
  rcases h with rfl | rfl <;> rcases h' with rfl | rfl <;> simp

lemma GoodS.block {c q : ℝ} (hq : 0 < q) {k m : ℕ} (h : GoodS X c (k + m)) (hno : ¬ GoodS X q m) :
    GoodS X (c / q) k := by
  obtain ⟨w, hw, hs⟩ := h
  let e : Fin (2 ^ k) × Fin (2 ^ m) ≃ Fin (2 ^ (k + m)) :=
    finProdFinEquiv.trans (finCongr (pow_add 2 k m).symm)
  have h1 : ∀ i : Fin (2 ^ k), ∃ σ : Fin (2 ^ m) → ℝ, (∀ j, σ j = 1 ∨ σ j = -1) ∧
      ‖∑ j, σ j • w (e (i, j))‖ < q * 2 ^ m := by
    intro i
    by_contra hcon
    push Not at hcon
    exact hno ⟨fun j => w (e (i, j)), fun j => hw _, hcon⟩
  choose σ hσ hσn using h1
  have hQ : 0 < q * 2 ^ m := by positivity
  refine ⟨fun i => (q * 2 ^ m)⁻¹ • ∑ j, σ i j • w (e (i, j)), fun i => ?_, fun τ hτ => ?_⟩
  · rw [norm_smul, norm_inv, Real.norm_eq_abs, abs_of_pos hQ, inv_mul_le_iff₀ hQ, mul_one]
    exact (hσn i).le
  · have h2 := hs (fun l => τ (e.symm l).1 * σ (e.symm l).1 (e.symm l).2)
      fun l => sign_mul (hτ _) (hσ _ _)
    rw [← e.sum_comp] at h2
    simp only [Equiv.symm_apply_apply] at h2
    rw [Fintype.sum_prod_type] at h2
    have h3 : ∑ i, τ i • (q * 2 ^ m)⁻¹ • ∑ j, σ i j • w (e (i, j)) =
        (q * 2 ^ m)⁻¹ • ∑ i, ∑ j, (τ i * σ i j) • w (e (i, j)) := by
      rw [Finset.smul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [smul_comm, Finset.smul_sum]
      simp only [smul_smul]
    rw [h3, norm_smul, norm_inv, Real.norm_eq_abs, abs_of_pos hQ, ← div_eq_inv_mul, le_div_iff₀ hQ]
    calc c / q * 2 ^ k * (q * 2 ^ m) = c * 2 ^ (k + m) := by rw [pow_add]; field_simp
      _ ≤ _ := h2

lemma hasL1n_of_all (h : ∀ (m : ℕ) (q : ℝ), 0 < q → q < 1 → GoodS X q m) : HasL1n X := by
  intro n
  have hN : (n : ℝ) ≤ 2 ^ n := by exact_mod_cast n.lt_two_pow_self.le
  have hN1 : (1 : ℝ) ≤ 2 ^ n := one_le_pow₀ (by norm_num)
  obtain ⟨w, hw, hs⟩ := h n (1 - 1 / (2 * 2 ^ n)) (by
    have : 1 / (2 * (2 : ℝ) ^ n) ≤ 1 / 2 := by
      rw [div_le_div_iff₀ (by positivity) (by norm_num)]; linarith
    linarith) (by
    have : 0 < 1 / (2 * (2 : ℝ) ^ n) := by positivity
    linarith)
  have hs' : ∀ σ : Fin (2 ^ n) → ℝ, (∀ i, σ i = 1 ∨ σ i = -1) → (2 : ℝ) ^ n - 1 / 2 ≤ ‖∑ i, σ i • w i‖ := by
    intro σ hσ
    refine le_trans (le_of_eq ?_) (hs σ hσ)
    field_simp
  have hlt : ∀ i ∈ Finset.range n, i < 2 ^ n := fun i hi =>
    (Finset.mem_range.mp hi).trans n.lt_two_pow_self
  refine ⟨fun i => if hi : i < 2 ^ n then w ⟨i, hi⟩ else 0, fun a => ⟨?_, ?_⟩⟩
  · let σ : Fin (2 ^ n) → ℝ := fun i => if 0 ≤ a i then 1 else -1
    have hσ : ∀ i, σ i = 1 ∨ σ i = -1 := fun i => by
      simp only [σ]; split_ifs <;> simp
    obtain ⟨g, hg1, hg2⟩ := exists_norm_one_dual (∑ i, σ i • w i)
    have h1 : ∀ i, g (σ i • w i) ≤ 1 := fun i => by
      refine (apply_le hg1 _).trans ?_
      rw [norm_smul, Real.norm_eq_abs, sign_abs (hσ i), one_mul]
      exact hw i
    have h2 : ∀ i, 1 / 2 ≤ g (σ i • w i) := by
      intro i
      have h3 : (2 : ℝ) ^ n - 1 / 2 ≤ ∑ j, g (σ j • w j) := by
        rw [← map_sum, hg2]; exact hs' σ hσ
      rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i)] at h3
      have h4 : ∑ j ∈ Finset.univ.erase i, g (σ j • w j) ≤ (2 : ℝ) ^ n - 1 := by
        calc _ ≤ ∑ _j ∈ Finset.univ.erase i, (1 : ℝ) := Finset.sum_le_sum fun j _ => h1 j
          _ = _ := by
            rw [Finset.sum_const, Finset.card_erase_of_mem (Finset.mem_univ i), Finset.card_univ,
              Fintype.card_fin, nsmul_eq_mul, mul_one, Nat.cast_sub Nat.one_le_two_pow]
            push_cast; ring
      linarith
    refine le_trans ?_ (apply_le hg1 _)
    rw [map_sum, Finset.mul_sum]
    refine Finset.sum_le_sum fun i hi => ?_
    have hi' := hlt i hi
    simp only [hi', dite_true]
    have h3 := h2 ⟨i, hi'⟩
    have h4 : a i = |a i| * σ ⟨i, hi'⟩ := by
      simp only [σ]
      split_ifs with h0
      · rw [abs_of_nonneg h0, mul_one]
      · rw [abs_of_neg (not_le.mp h0)]; ring
    calc 1 / 2 * |a i| = |a i| * (1 / 2) := by ring
      _ ≤ |a i| * g (σ ⟨i, hi'⟩ • w ⟨i, hi'⟩) := by gcongr
      _ = g (a i • w ⟨i, hi'⟩) := by
          conv_rhs => rw [h4]
          rw [mul_smul]
          exact (map_smul g _ _).symm
  · refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun i hi => ?_)
    have hi' := hlt i hi
    simp only [hi', dite_true]
    rw [norm_smul, Real.norm_eq_abs]
    calc _ ≤ |a i| * 1 := by gcongr; exact hw _
      _ = _ := mul_one _

lemma hasL1n_of_good {c : ℝ} (hc : 0 < c) {k₀ : ℕ} (h : ∀ k ≥ k₀, GoodS X c k) : HasL1n X := by
  by_contra hno
  have h1 : ∃ (m : ℕ) (q : ℝ), 0 < q ∧ q < 1 ∧ ¬ GoodS X q m := by
    by_contra hcon
    push Not at hcon
    exact hno (hasL1n_of_all hcon)
  obtain ⟨m, q, hq0, hq1, hq⟩ := h1
  have h2 : ∀ n : ℕ, ∀ k ≥ k₀, GoodS X (c / q ^ n) k := by
    intro n
    induction n with
    | zero => simpa using h
    | succ n ih =>
      intro k hk
      have := (ih (k + m) (by omega)).block hq0 hq
      rwa [div_div, ← pow_succ] at this
  obtain ⟨n, hn⟩ := exists_pow_lt_of_lt_one hc hq1
  obtain ⟨w, hw, hs⟩ := h2 n k₀ le_rfl
  have h3 := hs (fun _ => 1) fun _ => Or.inl rfl
  have h4 : ‖∑ i, (1 : ℝ) • w i‖ ≤ 2 ^ k₀ := by
    calc _ ≤ ∑ i, ‖(1 : ℝ) • w i‖ := norm_sum_le _ _
      _ ≤ ∑ _i : Fin (2 ^ k₀), (1 : ℝ) := Finset.sum_le_sum fun i _ => by rw [one_smul]; exact hw i
      _ = _ := by simp
  have h5 : 1 < c / q ^ n := by rw [one_lt_div (by positivity)]; exact hn
  have h6 : (0 : ℝ) < 2 ^ k₀ := by positivity
  nlinarith

/-- averages over `2^k` cells -/
lemma Cells.avg (h : Cells 𝒞 κ) (hno : ¬ HasL1n X) {ρ : ℝ} (hρ : 0 < ρ) (k₀ : ℕ) :
    ∃ k ≥ k₀, ∀ B : Finset ℕ, B.card = 2 ^ k → ∀ C : ℕ → Set X, (∀ t, C t ∈ 𝒞) →
      ∃ C', Shr 𝒞 C' C ∧ ∀ y y' : ℕ → X, (∀ t ∈ B, y t ∈ C' t) → (∀ t ∈ B, y' t ∈ C' t) →
        ‖∑ t ∈ B, (y t - y' t)‖ ≤ ρ * 2 ^ k := by
  classical
  have h1 : ∃ k ≥ k₀, ¬ GoodS X (ρ / 8) k := by
    by_contra hcon
    push Not at hcon
    exact hno (hasL1n_of_good (by positivity) hcon)
  obtain ⟨k, hk, hbad⟩ := h1
  refine ⟨k, hk, fun B hB C hC => ?_⟩
  by_contra hcon
  push Not at hcon
  have hP : (0 : ℝ) < 2 ^ k := by positivity
  choose z hz using fun t => h.nonempty _ (hC t)
  let e : B ≃ Fin (2 ^ k) := B.equivFinOfCardEq hB
  let sg : (Fin (2 ^ k) → Bool) → ℕ → ℝ := fun s t =>
    if ht : t ∈ B then (if s (e ⟨t, ht⟩) then 1 else -1) else 1
  have hsg : ∀ s t, sg s t = 1 ∨ sg s t = -1 := by
    intro s t
    simp only [sg]
    split_ifs <;> simp
  obtain ⟨C', hC', hR⟩ := exists_shrink (𝒞 := 𝒞) (Finset.univ : Finset (Fin (2 ^ k) → Bool))
    (fun s C => ∃ g : X →L[ℝ] ℝ, ‖g‖ ≤ 1 ∧ ∀ y y' : ℕ → X, (∀ t ∈ B, y t ∈ C t) →
      (∀ t ∈ B, y' t ∈ C t) → ‖-∑ t ∈ B, sg s t • z t + ∑ t ∈ B, sg s t • y' t‖ - ρ * 2 ^ k / 4 ≤
        g (-∑ t ∈ B, sg s t • z t + ∑ t ∈ B, sg s t • y t))
    (fun p _ C C' hs ⟨g, h1, h2⟩ => ⟨g, h1, fun y y' hy hy' =>
      h2 y y' (fun t ht => (hs t).2 (hy t ht)) (fun t ht => (hs t).2 (hy' t ht))⟩)
    (fun s _ C hC => h.norm1 _ _ B (by positivity) C hC) C hC
  choose y hy using fun t => h.nonempty _ (hC' t).1
  refine hbad ⟨fun i => (1 / 2 : ℝ) • (y (e.symm i) - z (e.symm i)), fun i => ?_, fun σ hσ => ?_⟩
  · rw [norm_smul, Real.norm_eq_abs, abs_of_pos (by norm_num : (0 : ℝ) < 1 / 2)]
    have h2 := h.ball _ (hC' (e.symm i)).1 _ (hy (e.symm i))
    have h3 := h.ball _ (hC (e.symm i)) _ (hz (e.symm i))
    have h4 := norm_sub_le (y (e.symm i)) (z (e.symm i))
    linarith
  · let s : Fin (2 ^ k) → Bool := fun i => decide (σ i = 1)
    have hs : ∀ i, sg s (e.symm i) = σ i := by
      intro i
      simp only [sg, s, (e.symm i).2, dite_true, Subtype.coe_eta, Equiv.apply_symm_apply,
        decide_eq_true_eq]
      rcases hσ i with h | h
      · simp [h]
      · rw [h]; norm_num
    obtain ⟨g, hg1, hg2⟩ := hR s (Finset.mem_univ s)
    obtain ⟨y₁, y₂, hy₁, hy₂, hlt⟩ := hcon C' hC'
    let p : ℕ → X := fun t => if sg s t = 1 then y₁ t else y₂ t
    let p' : ℕ → X := fun t => if sg s t = 1 then y₂ t else y₁ t
    have hp : ∀ t ∈ B, p t ∈ C' t := by
      intro t ht
      simp only [p]
      split_ifs
      · exact hy₁ t ht
      · exact hy₂ t ht
    have hp' : ∀ t ∈ B, p' t ∈ C' t := by
      intro t ht
      simp only [p']
      split_ifs
      · exact hy₂ t ht
      · exact hy₁ t ht
    have h2 : (-∑ t ∈ B, sg s t • z t + ∑ t ∈ B, sg s t • p t) -
        (-∑ t ∈ B, sg s t • z t + ∑ t ∈ B, sg s t • p' t) = ∑ t ∈ B, (y₁ t - y₂ t) := by
      rw [add_sub_add_left_eq_sub, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun t _ => ?_
      simp only [p, p']
      rcases hsg s t with h | h
      · rw [h, ite_eq_left rfl, ite_eq_left rfl, one_smul, one_smul]
      · have h0 : ¬ (-1 : ℝ) = 1 := by norm_num
        rw [h, ite_eq_right h0, ite_eq_right h0, neg_one_smul, neg_one_smul, neg_sub_neg]
    have h3 := norm_sub_le (-∑ t ∈ B, sg s t • z t + ∑ t ∈ B, sg s t • p t)
      (-∑ t ∈ B, sg s t • z t + ∑ t ∈ B, sg s t • p' t)
    rw [h2] at h3
    have h4 := hg2 y p (fun t _ => hy t) hp
    have h5 := hg2 y p' (fun t _ => hy t) hp'
    have h6 : ρ * 2 ^ k / 4 ≤ g (-∑ t ∈ B, sg s t • z t + ∑ t ∈ B, sg s t • y t) := by linarith
    have h7 := h6.trans (apply_le hg1 _)
    have h8 : ∑ i, σ i • (1 / 2 : ℝ) • (y (e.symm i) - z (e.symm i)) =
        (1 / 2 : ℝ) • (-∑ t ∈ B, sg s t • z t + ∑ t ∈ B, sg s t • y t) := by
      rw [neg_add_eq_sub, ← Finset.sum_sub_distrib,
        ← Finset.sum_coe_sort B fun t => (sg s t • y t - sg s t • z t),
        ← e.symm.sum_comp fun t : B => (sg s t • y t - sg s t • z t), Finset.smul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [hs i, ← smul_sub, smul_comm]
    rw [h8, norm_smul, Real.norm_eq_abs, abs_of_pos (by norm_num : (0 : ℝ) < 1 / 2)]
    linarith

end P003

#print axioms P003.Cells.avg
