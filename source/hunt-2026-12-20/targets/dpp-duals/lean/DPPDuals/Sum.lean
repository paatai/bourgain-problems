import DPPDuals.Theta
import DPPDuals.Step

/-!
# The `ℓ_∞`-sum of the spaces `X (L n)` has the Dunford-Pettis property (Section 5)

`step` is the inductive step of 5.5, `dunfordPettis_sum` is the conclusion 5.6.
-/

open Filter Topology
open scoped ENNReal

namespace DPPDuals

variable {L : ℕ → ℕ}

/-- A function on the leaves as an element of the normed space `X l`. -/
def toX {l : ℕ} (f : Fn l) : X l := f

lemma toX_apply {l : ℕ} (f : Fn l) (t : Fin l → Bool) : toX f t = f t := rfl

lemma norm_toX {l : ℕ} (f : Fn l) : ‖toX f‖ = V f l [] := rfl

/-- `Tas` on `X L`. -/
noncomputable def TasX {l : ℕ} (θ : Fn l) (c : (Fin l → Bool) → ℕ) (m a : ℕ) (s : List Bool) :
    X l →ₗ[ℝ] ℝ where
  toFun u := Tas θ c m a s u
  map_add' u v := (Tas θ c m a s).map_add u v
  map_smul' r u := (Tas θ c m a s).map_smul r u

/-- Coordinates of the operator `K` of 5.5. -/
noncomputable def KY (θ : Y L) (c : ∀ n, (Fin (L n) → Bool) → ℕ) {S : Finset ℕ}
    (hS : ∀ n t, c n t ∈ S) (m : ℕ) (x : Y L) : Y L :=
  mkLp (fun n => (Kf (θ n) (c n) m (x n) : X (L n))) (2 * ‖x‖) (fun n =>
    (Kf_norm_le (θ := θ n) (m := m) (hS n) (x n)).trans
      (mul_le_mul_of_nonneg_left (norm_coord_le x n) (by norm_num)))

lemma KY_apply (θ : Y L) (c : ∀ n, (Fin (L n) → Bool) → ℕ) {S : Finset ℕ}
    (hS : ∀ n t, c n t ∈ S) (m : ℕ) (x : Y L) (n : ℕ) (t : Fin (L n) → Bool) :
    KY θ c hS m x n t = Kf (θ n) (c n) m (x n) t := rfl

/-- `⟨K ξ_i, φ_i⟩ → 0`. -/
lemma tendsto_KY {ξ : ℕ → Y L} (hξ : WeaklyNull ξ) {φ : ℕ → (Y L →L[ℝ] ℝ)} (hφ : WeaklyNull φ)
    {θ : Y L} (hθ : ∀ n t, 0 ≤ θ n t) (c : ∀ n, (Fin (L n) → Bool) → ℕ) {S : Finset ℕ}
    (hS : ∀ n t, c n t ∈ S) (m : ℕ) :
    Tendsto (fun i => φ i (KY θ c hS m (ξ i))) atTop (𝓝 0) := by
  have hbas : ∀ (p : ℕ × List Bool) n, ‖toX (bas (θ n) (c n) m p.1 p.2)‖ ≤ 2 := by
    intro p n
    by_cases h : p.2.length = min m (L n)
    · exact bas_norm_le (hθ n) p.1 h
    · have h1 : toX (bas (θ n) (c n) m p.1 p.2) = 0 := bas_eq_zero p.1 h
      rw [h1, norm_zero]; norm_num
  have hT : ∀ (p : ℕ × List Bool) n (u : X (L n)), |TasX (θ n) (c n) m p.1 p.2 u| ≤ 2 ^ m * ‖u‖ :=
    fun p n u => Tas_le p.1 p.2 u
  let z : (ℕ × List Bool) → ℕ → Y L := fun p i =>
    mkLp (fun n => TasX (θ n) (c n) m p.1 p.2 (ξ i n) • toX (bas (θ n) (c n) m p.1 p.2))
      (2 ^ m * ‖ξ i‖ * 2) (fun n => by
        rw [norm_smul, Real.norm_eq_abs]
        refine mul_le_mul ((hT p n _).trans ?_) (hbas p n) (norm_nonneg _) (by positivity)
        exact mul_le_mul_of_nonneg_left (norm_coord_le _ n) (by positivity))
  have hz : ∀ p, Tendsto (fun i => φ i (z p i)) atTop (𝓝 0) := fun p =>
    lemmaB hφ hξ (fun n => TasX (θ n) (c n) m p.1 p.2) (hT p)
      (fun n => toX (bas (θ n) (c n) m p.1 p.2)) (hbas p) (z p) (fun i n => rfl)
  have hsum : ∀ i, KY θ c hS m (ξ i) = ∑ p ∈ S ×ˢ nodes m, z p i := by
    intro i
    apply lp.ext
    funext n
    funext t
    rw [Y.sum_apply, KY_apply]
    exact Kf_eq_sum (hS n) (ξ i n) t
  have h1 : Tendsto (fun i => ∑ p ∈ S ×ˢ nodes m, φ i (z p i)) atTop
      (𝓝 (∑ _p ∈ S ×ˢ nodes m, (0 : ℝ))) := tendsto_finsetSum _ fun p _ => hz p
  rw [Finset.sum_const_zero] at h1
  refine h1.congr fun i => ?_
  rw [hsum, map_sum]

/-- Rounding: for `|g| ≤ 1` the integer `⌊Q g⌋` lies in `[-Q, Q]`, and `⌊Q g⌋ / Q` is close to `g`. -/
lemma rounding {Q : ℕ} (hQ : 0 < Q) {g : ℝ} (hg : |g| ≤ 1) :
    ⌊(Q : ℝ) * g⌋ ∈ Finset.Icc (-(Q : ℤ)) Q ∧ |(⌊(Q : ℝ) * g⌋ : ℝ) / Q| ≤ 1 ∧
      |(⌊(Q : ℝ) * g⌋ : ℝ) / Q - g| ≤ 1 / Q := by
  have hQ' : (0 : ℝ) < Q := by exact_mod_cast hQ
  obtain ⟨h1, h2⟩ := abs_le.1 hg
  have h3 := Int.floor_le ((Q : ℝ) * g)
  have h4 := Int.lt_floor_add_one ((Q : ℝ) * g)
  have h5 : -(Q : ℤ) ≤ ⌊(Q : ℝ) * g⌋ := by
    rw [Int.le_floor]; push_cast; nlinarith
  have h6 : ⌊(Q : ℝ) * g⌋ ≤ (Q : ℤ) := by
    have : (⌊(Q : ℝ) * g⌋ : ℝ) ≤ Q := by nlinarith
    exact_mod_cast this
  have h5' : -(Q : ℝ) ≤ (⌊(Q : ℝ) * g⌋ : ℝ) := by exact_mod_cast h5
  have h6' : (⌊(Q : ℝ) * g⌋ : ℝ) ≤ Q := by exact_mod_cast h6
  refine ⟨Finset.mem_Icc.2 ⟨h5, h6⟩, ?_, ?_⟩
  · rw [abs_div, abs_of_pos hQ', div_le_one hQ']
    exact abs_le.2 ⟨h5', h6'⟩
  · have h7 : (⌊(Q : ℝ) * g⌋ : ℝ) / Q - g = ((⌊(Q : ℝ) * g⌋ : ℝ) - Q * g) / Q := by
      field_simp
    rw [h7, abs_div, abs_of_pos hQ', div_le_div_iff_of_pos_right hQ', abs_le]
    constructor <;> linarith

/-- **The inductive step of 5.5.** -/
lemma step {ξ : ℕ → Y L} (hξ : WeaklyNull ξ) (hξ1 : ∀ i, ‖ξ i‖ ≤ 1) {φ : ℕ → (Y L →L[ℝ] ℝ)}
    (hφ : WeaklyNull φ) (hφ1 : ∀ i, ‖φ i‖ ≤ 1) {ρ : ℝ} (hρ : 0 < ρ) (hρ1 : ∀ i, ρ ≤ φ i (ξ i))
    {θ : Y L} (hθ : ∀ n t, 1 ≤ θ n t) {C : ℝ} (hC : ‖θ‖ ≤ C) (hC1 : 1 ≤ C)
    (hM : ∀ i, ¬ Big (φ i) {n | ρ / 64 < ‖excess (ξ i) θ n‖} (ρ / 64))
    (j i₀ : ℕ) (c : ∀ n, (Fin (L n) → Bool) → ℕ) (S : Finset ℕ) (hS : ∀ n t, c n t ∈ S) :
    ∃ (i : ℕ) (f : ∀ n, (Fin (L n) → Bool) → ℝ) (c' : ∀ n, (Fin (L n) → Bool) → ℕ) (S' : Finset ℕ),
      i₀ < i ∧ (∀ n t, c' n t ∈ S') ∧
      (∀ n t t', c' n t = c' n t' → c n t = c n t' ∧ f n t = f n t') ∧
      (∀ n t, |f n t| ≤ 1) ∧
      (∃ z : Y L, (∀ n t, z n t = f n t * θ n t) ∧ ρ / 4 ≤ φ i z) ∧
      (∀ n (P : Fn (L n)), (∀ t t', c n t = c n t' → P t = P t') → (∀ t, 0 ≤ P t) →
        (∀ t, P t ≤ 2 ^ j) → ∀ e : ℝ, |e| ≤ 1 →
        V (fun t => θ n t * P t * (1 + e * f n t) : Fn (L n)) (L n) [] ≤
          V (fun t => θ n t * P t : Fn (L n)) (L n) [] + (1 / 2) ^ (j + 1) * C) := by
  classical
  have hC0 : 0 < C := by linarith
  have hθ0 : ∀ n t, 0 ≤ θ n t := fun n t => zero_le_one.trans (hθ n t)
  have hθn : ∀ n, V (θ n : Fn (L n)) (L n) [] ≤ C := fun n => (norm_coord_le θ n).trans hC
  -- choice of `β` and `m`
  obtain ⟨β, hβ, hβ1, hβ2⟩ : ∃ β : ℝ, 0 < β ∧ 2 * S.card * β * C ≤ ρ / 64 ∧
      2 * 2 ^ j * β ≤ (1 / 2) ^ (j + 1) := by
    refine ⟨min (ρ / (128 * (S.card + 1) * C)) ((1 / 2) ^ (j + 1) * (1 / 2) ^ (j + 1)),
      lt_min (by positivity) (by positivity), ?_, ?_⟩
    · have h1 : 2 * (S.card : ℝ) * min (ρ / (128 * (S.card + 1) * C))
          ((1 / 2) ^ (j + 1) * (1 / 2) ^ (j + 1)) * C
          ≤ 2 * (S.card : ℝ) * (ρ / (128 * (S.card + 1) * C)) * C := by
        gcongr
        exact min_le_left _ _
      refine h1.trans ?_
      have h2 : 2 * (S.card : ℝ) * (ρ / (128 * (S.card + 1) * C)) * C
          = ρ / 64 * (S.card / (S.card + 1)) := by field_simp; ring
      rw [h2]
      have h3 : (S.card : ℝ) / (S.card + 1) ≤ 1 := by
        rw [div_le_one (by positivity)]; linarith
      have := mul_le_mul_of_nonneg_left h3 (by positivity : 0 ≤ ρ / 64)
      linarith
    · have h1 : 2 * 2 ^ j * min (ρ / (128 * (S.card + 1) * C)) ((1 / 2) ^ (j + 1) * (1 / 2) ^ (j + 1))
          ≤ 2 * 2 ^ j * ((1 / 2) ^ (j + 1) * (1 / 2) ^ (j + 1)) := by
        gcongr
        exact min_le_right _ _
      refine h1.trans (le_of_eq ?_)
      rw [← mul_assoc]
      have : (2 : ℝ) * 2 ^ j * (1 / 2) ^ (j + 1) = 1 := by
        rw [← pow_succ', ← mul_pow]; norm_num
      rw [this, one_mul]
  obtain ⟨m, hm⟩ := lemma5 hβ
  have h5 : ∀ n, L5 (θ n) m β := fun n h M s hM h0 h1 hs => hm (L n) (θ n) h M s (hθ0 n) hM h0 h1 hs
  -- choice of `i`
  obtain ⟨i, hi, hiK⟩ : ∃ i, i₀ < i ∧ |φ i (KY θ c hS m (ξ i))| ≤ ρ / 64 := by
    have h1 := (tendsto_KY hξ hφ hθ0 c hS m).abs
    rw [abs_zero] at h1
    have h2 := h1.eventually (gt_mem_nhds (by positivity : 0 < ρ / 64))
    obtain ⟨i, h3, h4⟩ := ((eventually_gt_atTop i₀).and h2).exists
    exact ⟨i, h3, le_of_lt h4⟩
  set Mi : Set ℕ := {n | ρ / 64 < ‖excess (ξ i) θ n‖} with hMi
  -- rounding
  obtain ⟨Q, hQ⟩ := exists_nat_gt (64 * C / ρ)
  have hQ0 : (0 : ℝ) < Q := lt_trans (by positivity) hQ
  have hQ1 : 0 < Q := by exact_mod_cast hQ0
  have hCQ : 1 / (Q : ℝ) * C ≤ ρ / 64 := by
    rw [div_lt_iff₀ hρ] at hQ
    rw [one_div, inv_mul_le_iff₀ hQ0]
    linarith
  let g : ∀ n, Fn (L n) := fun n t => if |ξ i n t| ≤ θ n t then ξ i n t / θ n t else 0
  have hg : ∀ n t, |g n t| ≤ 1 := by
    intro n t
    have h1 := hθ n t
    simp only [g]
    split_ifs with h
    · rw [abs_div, abs_of_pos (by linarith : 0 < θ n t), div_le_one (by linarith)]; exact h
    · rw [abs_zero]; exact zero_le_one
  let k : ∀ n, (Fin (L n) → Bool) → ℤ := fun n t => ⌊(Q : ℝ) * g n t⌋
  let G : ∀ n, Fn (L n) := fun n t => (k n t : ℝ) / Q
  have hG1 : ∀ n t, |G n t| ≤ 1 := fun n t => (rounding hQ1 (hg n t)).2.1
  have hG2 : ∀ n t, |G n t - g n t| ≤ 1 / Q := fun n t => (rounding hQ1 (hg n t)).2.2
  let f : ∀ n, (Fin (L n) → Bool) → ℝ := fun n t =>
    if n ∈ Mi then 0 else mf (θ n) (c n) m (G n) t
  have hf1 : ∀ n t, |f n t| ≤ 1 := by
    intro n t
    simp only [f]
    split_ifs
    · rw [abs_zero]; exact zero_le_one
    · exact abs_mf_le (hθ0 n) (hG1 n) t
  let z : Y L := mkLp (fun n => (fun t => f n t * θ n t : X (L n))) C (fun n =>
    (X.norm_mono fun t => by
      rw [abs_mul]
      have := mul_le_mul_of_nonneg_right (hf1 n t) (abs_nonneg (θ n t))
      linarith).trans ((norm_coord_le θ n).trans hC))
  have hzf : ∀ n t, z n t = f n t * θ n t := fun n t => rfl
  refine ⟨i, f, fun n t => Encodable.encode (c n t, node m t, k n t),
    (S ×ˢ nodes m ×ˢ Finset.Icc (-(Q : ℤ)) Q).image Encodable.encode, hi, ?_, ?_, hf1,
    ⟨z, hzf, ?_⟩, ?_⟩
  · -- the colours
    intro n t
    refine Finset.mem_image_of_mem _ ?_
    rw [Finset.mem_product, Finset.mem_product]
    refine ⟨hS n t, mem_nodes.2 ?_, (rounding hQ1 (hg n t)).1⟩
    change (node m t).length ≤ m
    rw [node_length]; exact min_le_left _ _
  · -- refinement
    intro n t t' h
    have h1 := Encodable.encode_injective h
    rw [Prod.mk.injEq, Prod.mk.injEq] at h1
    obtain ⟨h2, h3, h4⟩ := h1
    refine ⟨h2, ?_⟩
    simp only [f]
    split_ifs
    · rfl
    · simp only [mf, G]
      rw [h2, h3, h4]
  · -- (c)
    set x : Y L := ξ i - KY θ c hS m (ξ i) with hx
    have hKn : ‖KY θ c hS m (ξ i)‖ ≤ 2 := by
      refine lp.norm_le_of_forall_le (by norm_num) fun n => ?_
      refine (Kf_norm_le (θ := θ n) (m := m) (hS n) (ξ i n)).trans ?_
      have h1 : V (ξ i n : Fn (L n)) (L n) [] ≤ 1 := (norm_coord_le (ξ i) n).trans (hξ1 i)
      linarith
    have hx3 : ‖x‖ ≤ 3 := by
      refine (norm_sub_le _ _).trans ?_
      linarith [hξ1 i]
    have hy : ‖(2 : ℝ) • z - res Miᶜ x‖ ≤ 7 * ρ / 64 := by
      refine lp.norm_le_of_forall_le (by positivity) fun n => ?_
      rw [lp.coeFn_sub, Pi.sub_apply, lp.coeFn_smul, Pi.smul_apply]
      by_cases hn : n ∈ Mi
      · have h1 : (z n : X (L n)) = 0 := by
          funext t
          rw [hzf]
          simp only [f, ite_eq_left hn, zero_mul]
          rfl
        rw [res_notMem _ (by simpa using hn), h1, smul_zero, sub_zero, norm_zero]
        positivity
      · rw [res_mem _ (by simpa using hn)]
        have hexc : ‖excess (ξ i) θ n‖ ≤ ρ / 64 := not_lt.1 hn
        have h1 : ((2 : ℝ) • z n - x n : X (L n)) =
            (fun t => 2 * (mf (θ n) (c n) m (G n) t * θ n t)
              - (ξ i n t - Kf (θ n) (c n) m (ξ i n) t) : X (L n)) := by
          funext t
          rw [X.sub_apply, X.smul_apply, hzf]
          simp only [f, ite_eq_right hn]
          rfl
        rw [h1]
        refine (mf_close (hθ0 n) (hG1 n) (hS n) (ξ i n)).trans ?_
        have h2 : V (small (θ n) (c n) m) (L n) [] ≤ ρ / 64 :=
          (small_norm_le (hθ0 n) hβ.le (h5 n) (hS n)).trans
            ((mul_le_mul_of_nonneg_left (hθn n) (by positivity)).trans hβ1)
        have h3 : ‖toX (fun t => G n t * θ n t - ξ i n t)‖
            ≤ ‖(1 / (Q : ℝ)) • θ n + excess (ξ i) θ n‖ := by
          refine X.norm_mono fun t => ?_
          have h4 : 0 ≤ excess (ξ i) θ n t := by
            rw [excess_apply]; split_ifs
            · exact abs_nonneg _
            · exact le_rfl
          rw [X.add_apply, X.smul_apply, abs_of_nonneg (add_nonneg (mul_nonneg (by positivity)
            (hθ0 n t)) h4)]
          change |G n t * θ n t - ξ i n t| ≤ _
          have h5 := hG2 n t
          have h6 : 0 < θ n t := by linarith [hθ n t]
          by_cases h7 : |ξ i n t| ≤ θ n t
          · have h8 : g n t = ξ i n t / θ n t := ite_eq_left h7
            have h9 : G n t * θ n t - ξ i n t = (G n t - g n t) * θ n t := by
              rw [h8]; field_simp
            rw [h9, abs_mul, abs_of_pos h6]
            have := mul_le_mul_of_nonneg_right h5 h6.le
            linarith
          · have h8 : g n t = 0 := ite_eq_right h7
            have h9 : G n t = 0 := by simp [G, k, h8]
            have h10 : excess (ξ i) θ n t = |ξ i n t| := by
              rw [excess_apply, ite_eq_left (not_le.1 h7)]
            rw [h9, h10, zero_mul, zero_sub, abs_neg]
            have : 0 ≤ 1 / (Q : ℝ) * θ n t := by positivity
            linarith
        have h4 : ‖(1 / (Q : ℝ)) • θ n + excess (ξ i) θ n‖ ≤ 2 * ρ / 64 := by
          refine (norm_add_le _ _).trans ?_
          rw [norm_smul, Real.norm_of_nonneg (by positivity)]
          have h5 : 1 / (Q : ℝ) * ‖θ n‖ ≤ 1 / (Q : ℝ) * C :=
            mul_le_mul_of_nonneg_left (hθn n) (by positivity)
          linarith
        have h5 : V (fun t => G n t * θ n t - ξ i n t : Fn (L n)) (L n) [] ≤ 2 * ρ / 64 := h3.trans h4
        change 3 * V (fun t => G n t * θ n t - ξ i n t : Fn (L n)) (L n) [] + _ ≤ _
        linarith
    -- evaluate `φ i`
    have h1 : φ i ((2 : ℝ) • z) = φ i ((2 : ℝ) • z - res Miᶜ x) + φ i (res Miᶜ x) := by
      rw [← map_add, sub_add_cancel]
    have h2 : φ i x = φ i (res Mi x) + φ i (res Miᶜ x) := by
      rw [← map_add, res_add_res_compl]
    have h3 : φ i x = φ i (ξ i) - φ i (KY θ c hS m (ξ i)) := by rw [hx, map_sub]
    have h4 : |φ i ((2 : ℝ) • z - res Miᶜ x)| ≤ 7 * ρ / 64 := by
      have := ContinuousLinearMap.le_of_opNorm_le _ (hφ1 i) ((2 : ℝ) • z - res Miᶜ x)
      rw [one_mul, Real.norm_eq_abs] at this
      exact this.trans hy
    have h6 : |φ i (res Mi x)| ≤ ρ / 64 * 3 :=
      (le_of_not_big (hM i) (res Mi x) (fun n hn => res_notMem _ hn)).trans
        (mul_le_mul_of_nonneg_left ((norm_res_le _ _).trans hx3) (by positivity))
    rw [map_smul, smul_eq_mul] at h1
    have h7 := (abs_le.1 h4).1
    have h8 := (abs_le.1 h6).2
    have h9 := (abs_le.1 hiK).2
    have h10 := hρ1 i
    linarith
  · -- (b)
    intro n P hP hP0 hPB e he
    by_cases hn : n ∈ Mi
    · have h1 : (fun t => θ n t * P t * (1 + e * f n t) : Fn (L n)) = fun t => θ n t * P t := by
        funext t
        simp only [f, ite_eq_left hn, mul_zero, add_zero, mul_one]
      rw [h1]
      have : 0 ≤ (1 / 2 : ℝ) ^ (j + 1) * C := by positivity
      linarith
    · have h1 : (fun t => θ n t * P t * (1 + e * f n t) : Fn (L n))
          = fun t => θ n t * P t * (1 + e * mf (θ n) (c n) m (G n) t) := by
        funext t
        simp only [f, ite_eq_right hn]
      rw [h1]
      refine (riesz_step (hθ0 n) (h5 n) (hG1 n) (hS n) hP hP0 hPB (by positivity) hβ.le he).trans ?_
      have h2 : 2 * 2 ^ j * β * V (θ n : Fn (L n)) (L n) [] ≤ (1 / 2) ^ (j + 1) * C :=
        mul_le_mul hβ2 (hθn n) (V_nonneg _ _ _) (by positivity)
      exact add_le_add le_rfl h2

/-- The state of the induction: the last index and a colouring of the leaves with finitely many
colours. -/
structure St (L : ℕ → ℕ) where
  i : ℕ
  c : ∀ n, (Fin (L n) → Bool) → ℕ
  S : Finset ℕ
  hS : ∀ n t, c n t ∈ S

/-- Section 5 for a normalized counterexample. -/
lemma no_counterexample (hL : Tendsto L atTop atTop) {ξ : ℕ → Y L} (hξ : WeaklyNull ξ)
    (hξ1 : ∀ i, ‖ξ i‖ ≤ 1) {φ : ℕ → (Y L →L[ℝ] ℝ)} (hφ : WeaklyNull φ) (hφ1 : ∀ i, ‖φ i‖ ≤ 1)
    {ρ : ℝ} (hρ : 0 < ρ) (hρ1 : ∀ i, ρ ≤ φ i (ξ i)) : False := by
  classical
  have hρle : ρ ≤ 1 := by
    refine (hρ1 0).trans ((le_abs_self _).trans ?_)
    have := ContinuousLinearMap.le_of_opNorm_le _ (hφ1 0) (ξ 0)
    rw [one_mul, Real.norm_eq_abs] at this
    exact this.trans (hξ1 0)
  obtain ⟨θ, hθ, hM⟩ := lemma8 hL hξ hξ1 hφ (ε := ρ / 64) (γ := ρ / 64) (by positivity)
    (by linarith) (by positivity)
  obtain ⟨C, hC, hC1⟩ : ∃ C, ‖θ‖ ≤ C ∧ 1 ≤ C := ⟨max ‖θ‖ 1, le_max_left _ _, le_max_right _ _⟩
  have hC0 : 0 < C := by linarith
  -- the sequence of states
  have hstep : ∀ (j : ℕ) (s : St L), ∃ (s' : St L) (f : ∀ n, (Fin (L n) → Bool) → ℝ) (z : Y L),
      s.i < s'.i ∧ (∀ n t t', s'.c n t = s'.c n t' → s.c n t = s.c n t' ∧ f n t = f n t') ∧
      (∀ n t, |f n t| ≤ 1) ∧ (∀ n t, z n t = f n t * θ n t) ∧ ρ / 4 ≤ φ s'.i z ∧
      (∀ n (P : Fn (L n)), (∀ t t', s.c n t = s.c n t' → P t = P t') → (∀ t, 0 ≤ P t) →
        (∀ t, P t ≤ 2 ^ j) → ∀ e : ℝ, |e| ≤ 1 →
        V (fun t => θ n t * P t * (1 + e * f n t) : Fn (L n)) (L n) [] ≤
          V (fun t => θ n t * P t : Fn (L n)) (L n) [] + (1 / 2) ^ (j + 1) * C) := by
    intro j s
    obtain ⟨i, f, c', S', h1, h2, h3, h4, ⟨z, h5, h6⟩, h7⟩ :=
      step hξ hξ1 hφ hφ1 hρ hρ1 hθ hC hC1 hM j s.i s.c s.S s.hS
    exact ⟨⟨i, c', S', h2⟩, f, z, h1, h3, h4, h5, h6, h7⟩
  choose next f z hlt href hf1 hz hzφ hriesz using hstep
  let st : ℕ → St L := fun j => Nat.rec ⟨0, fun _ _ => 0, {0}, fun _ _ => by simp⟩
    (fun j s => next j s) j
  have hst : ∀ j, st (j + 1) = next j (st j) := fun j => rfl
  let ff : ℕ → ∀ n, (Fin (L n) → Bool) → ℝ := fun j => f j (st j)
  let zz : ℕ → Y L := fun j => z j (st j)
  let ii : ℕ → ℕ := fun j => (st (j + 1)).i
  have hii : StrictMono ii := strictMono_nat_of_lt_succ fun j => hlt (j + 1) (st (j + 1))
  -- the Riesz products
  have hprod : ∀ (e : ℕ → ℝ), (∀ j, |e j| ≤ 1) → ∀ J n,
      (∀ t t', (st J).c n t = (st J).c n t' →
        ∏ j ∈ Finset.range J, (1 + e j * ff j n t) = ∏ j ∈ Finset.range J, (1 + e j * ff j n t')) ∧
      (∀ t, 0 ≤ ∏ j ∈ Finset.range J, (1 + e j * ff j n t)) ∧
      (∀ t, ∏ j ∈ Finset.range J, (1 + e j * ff j n t) ≤ 2 ^ J) ∧
      V (fun t => θ n t * ∏ j ∈ Finset.range J, (1 + e j * ff j n t) : Fn (L n)) (L n) [] ≤
        C + C * ∑ j ∈ Finset.range J, (1 / 2 : ℝ) ^ (j + 1) := by
    intro e he J n
    have hef : ∀ j t, |e j * ff j n t| ≤ 1 := fun j t => by
      rw [abs_mul]
      exact (mul_le_mul (he j) (hf1 j (st j) n t) (abs_nonneg _) zero_le_one).trans (one_mul _).le
    induction J with
    | zero =>
      refine ⟨fun t t' _ => by simp, fun t => by simp, fun t => by simp, ?_⟩
      simp only [Finset.range_zero, Finset.prod_empty, mul_one, Finset.sum_empty, mul_zero, add_zero]
      exact (norm_coord_le θ n).trans hC
    | succ J ih =>
      obtain ⟨ih1, ih2, ih3, ih4⟩ := ih
      simp only [Finset.prod_range_succ, Finset.sum_range_succ]
      refine ⟨fun t t' h => ?_, fun t => ?_, fun t => ?_, ?_⟩
      · obtain ⟨h1, h2⟩ := href J (st J) n t t' h
        have h2' : ff J n t = ff J n t' := h2
        rw [ih1 t t' h1, h2']
      · have := (abs_le.1 (hef J t)).1
        exact mul_nonneg (ih2 t) (by linarith)
      · have h1 := (abs_le.1 (hef J t)).1
        have h2 := (abs_le.1 (hef J t)).2
        rw [pow_succ]
        exact mul_le_mul (ih3 t) (by linarith) (by linarith) (by positivity)
      · have h1 := hriesz J (st J) n _ ih1 ih2 ih3 (e J) (he J)
        have h2 : (fun t => θ n t * ((∏ j ∈ Finset.range J, (1 + e j * ff j n t)) * (1 + e J * ff J n t))
            : Fn (L n)) = fun t => θ n t * (∏ j ∈ Finset.range J, (1 + e j * ff j n t))
              * (1 + e J * f J (st J) n t) := by
          funext t; exact (mul_assoc _ _ _).symm
        rw [h2]
        linarith
  have hprod2 : ∀ (e : ℕ → ℝ), (∀ j, |e j| ≤ 1) → ∀ J n,
      V (fun t => θ n t * ∏ j ∈ Finset.range J, (1 + e j * ff j n t) : Fn (L n)) (L n) [] ≤ 2 * C := by
    intro e he J n
    refine (hprod e he J n).2.2.2.trans ?_
    have h1 : ∑ j ∈ Finset.range J, (1 / 2 : ℝ) ^ (j + 1) ≤ 1 := by
      have h2 := sum_half_pow_le (Finset.range J)
      simp only [pow_succ]
      rw [← Finset.sum_mul]
      linarith
    have := mul_le_mul_of_nonneg_left h1 hC0.le
    linarith
  -- conclusion 5.6
  obtain ⟨A, a, ha0, ha1, ha⟩ := factA' (hφ.comp hii.tendsto_atTop)
    (show 0 < ρ / (16 * C) by positivity)
  obtain ⟨J, hJ⟩ : ∃ J, A ⊆ Finset.range J := A.exists_nat_subset_range
  let R : Finset ℕ → Y L := fun s =>
    mkLp (fun n => (fun t => θ n t * ∏ j ∈ Finset.range J, (1 + sg s j * ff j n t) : X (L n)))
      (2 * C) (fun n => hprod2 (sg s) (fun j => (abs_sg s j).le) J n)
  have hR : ∀ s, ‖R s‖ ≤ 2 * C := fun s => norm_mkLp_le _ (by positivity)
  have hRz : ∀ j ∈ A, ∑ s ∈ (Finset.range J).powerset, sg s j • R s = (2 : ℝ) ^ J • zz j := by
    intro j hj
    apply lp.ext
    funext n
    funext t
    rw [Y.sum_apply, Y.smul_apply, hz]
    have h1 := sum_signs_riesz (Finset.range J) (fun i => ff i n t) (hJ hj)
    rw [Finset.card_range] at h1
    calc ∑ s ∈ (Finset.range J).powerset, (sg s j • R s : Y L) n t
        = ∑ s ∈ (Finset.range J).powerset,
            θ n t * (sg s j * ∏ i ∈ Finset.range J, (1 + sg s i * ff i n t)) := by
          refine Finset.sum_congr rfl fun s _ => ?_
          rw [Y.smul_apply]
          change sg s j * (θ n t * ∏ i ∈ Finset.range J, (1 + sg s i * ff i n t)) = _
          ring
      _ = θ n t * (2 ^ J * ff j n t) := by rw [← Finset.mul_sum, h1]
      _ = 2 ^ J * (f j (st j) n t * θ n t) := by
          change _ = 2 ^ J * (ff j n t * θ n t)
          ring
  have h1 : ∑ s ∈ (Finset.range J).powerset, (∑ j ∈ A, (sg s j * a j) • φ (ii j)) (R s)
      = 2 ^ J * ∑ j ∈ A, a j * φ (ii j) (zz j) := by
    have h2 : ∀ s : Finset ℕ, (∑ j ∈ A, (sg s j * a j) • φ (ii j)) (R s)
        = ∑ j ∈ A, a j * φ (ii j) (sg s j • R s) := by
      intro s
      rw [sum_apply]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [smul_apply, smul_eq_mul, map_smul, smul_eq_mul]; ring
    simp_rw [h2]
    rw [Finset.sum_comm, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j hj => ?_
    rw [← Finset.mul_sum, ← map_sum, hRz j hj, map_smul, smul_eq_mul]; ring
  have h2 : ∑ s ∈ (Finset.range J).powerset, (∑ j ∈ A, (sg s j * a j) • φ (ii j)) (R s)
      ≤ 2 ^ J * (ρ / 8) := by
    have h3 : ∀ s ∈ (Finset.range J).powerset,
        (∑ j ∈ A, (sg s j * a j) • φ (ii j)) (R s) ≤ ρ / 8 := by
      intro s _
      refine (le_abs_self _).trans ?_
      have h4 := ContinuousLinearMap.le_of_opNorm_le _ (ha (sg s) (fun i => (abs_sg s i).le)) (R s)
      rw [Real.norm_eq_abs] at h4
      refine h4.trans ((mul_le_mul_of_nonneg_left (hR s) (by positivity)).trans (le_of_eq ?_))
      field_simp
      norm_num
    have h5 := Finset.sum_le_card_nsmul _ _ _ h3
    rw [Finset.card_powerset, Finset.card_range, nsmul_eq_mul, Nat.cast_pow, Nat.cast_ofNat] at h5
    exact h5
  have h3 : ρ / 4 ≤ ∑ j ∈ A, a j * φ (ii j) (zz j) := by
    calc ρ / 4 = ∑ j ∈ A, a j * (ρ / 4) := by rw [← Finset.sum_mul, ha1, one_mul]
      _ ≤ _ := Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hzφ j (st j)) (ha0 j)
  rw [h1] at h2
  have h4 := le_of_mul_le_mul_left h2 (by positivity : (0 : ℝ) < 2 ^ J)
  linarith

/-- **Theorem 9** (for `L n → ∞`): the `ℓ_∞`-sum of the spaces `X (L n)` has the Dunford-Pettis
property. -/
theorem dunfordPettis_sum (L : ℕ → ℕ) (hL : Tendsto L atTop atTop) :
    DunfordPettis (lp (fun n => X (L n)) ∞) := by
  intro x φ hx hφ
  by_contra hcon
  rw [Metric.tendsto_atTop] at hcon
  push Not at hcon
  obtain ⟨δ, hδ, hcon⟩ := hcon
  have hfreq : ∃ᶠ i in atTop, δ ≤ |φ i (x i)| := by
    rw [frequently_atTop]
    intro i₀
    obtain ⟨i, hi, h⟩ := hcon i₀
    exact ⟨i, hi, by simpa [Real.dist_eq] using h⟩
  obtain ⟨g, hg, hgδ⟩ := extraction_of_frequently_atTop hfreq
  obtain ⟨C, hC, hxC⟩ := hx.bounded
  obtain ⟨D, hD, hφD⟩ := hφ.bounded
  -- signs and normalization
  let σ : ℕ → ℝ := fun k => if 0 ≤ φ (g k) (x (g k)) then 1 else -1
  have hσ : ∀ k, |σ k| = 1 := fun k => by simp only [σ]; split_ifs <;> simp
  have hσ' : ∀ k, σ k * φ (g k) (x (g k)) = |φ (g k) (x (g k))| := fun k => by
    simp only [σ]
    split_ifs with h
    · rw [one_mul, abs_of_nonneg h]
    · rw [abs_of_neg (not_le.1 h)]; ring
  refine no_counterexample (L := L) hL (ξ := fun k => (σ k * C⁻¹) • x (g k))
    (φ := fun k => D⁻¹ • φ (g k)) (ρ := δ / (C * D)) ?_ ?_ ?_ ?_ (by positivity) ?_
  · intro ψ
    have h1 := ((hx.comp hg.tendsto_atTop) ψ).abs.const_mul C⁻¹
    rw [abs_zero, mul_zero] at h1
    refine squeeze_zero_norm (fun k => le_of_eq ?_) h1
    rw [map_smul, smul_eq_mul, Real.norm_eq_abs, abs_mul, abs_mul, hσ, one_mul,
      abs_of_pos (inv_pos.2 hC)]
    rfl
  · intro k
    rw [norm_smul, Real.norm_eq_abs, abs_mul, hσ, one_mul, abs_of_pos (inv_pos.2 hC),
      inv_mul_le_iff₀ hC, mul_one]
    exact hxC _
  · intro ψ
    have h1 := ((hφ.comp hg.tendsto_atTop) ψ).const_mul D⁻¹
    rw [mul_zero] at h1
    refine h1.congr fun k => ?_
    rw [map_smul, smul_eq_mul]; rfl
  · intro k
    rw [norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.2 hD), inv_mul_le_iff₀ hD, mul_one]
    exact hφD _
  · intro k
    have h1 : (D⁻¹ • φ (g k)) ((σ k * C⁻¹) • x (g k)) = |φ (g k) (x (g k))| / (C * D) := by
      rw [smul_apply, map_smul, smul_eq_mul, smul_eq_mul, ← hσ']
      field_simp
    rw [h1]
    exact div_le_div_of_nonneg_right (hgδ k) (by positivity)

end DPPDuals
