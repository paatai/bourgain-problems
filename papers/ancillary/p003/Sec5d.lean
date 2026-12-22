import Mathlib
import Sec5c

/-!
Lemma 5 (telescoping lemma, constant 14), Lemma 6 (the part after Pisier's theorem) and Case 2 of
Proposition 14 (frozen text 9d15ef1e).  Indices start at 0: `t = 0,…,q-1` and `i = 0,…,p-1`.
-/

set_option autoImplicit false

open Set Filter Topology

namespace P003

variable {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]

/-- the order "first by `t`, then by `i`": the pair `(t,i)` has the number `t p + i` -/
lemma sum_range_pairs {M : Type*} [AddCommMonoid M] (F : ℕ → M) (q p : ℕ) :
    ∑ n ∈ Finset.range (q * p), F n =
      ∑ t ∈ Finset.range q, ∑ i ∈ Finset.range p, F (t * p + i) := by
  induction q with
  | zero => simp
  | succ q ih => rw [Nat.succ_mul, Finset.sum_range_add, ih, Finset.sum_range_succ]

lemma pair_mod {p t i : ℕ} (hi : i < p) : (t * p + i) % p = i := by
  rw [Nat.mul_comm, Nat.mul_add_mod, Nat.mod_eq_of_lt hi]
lemma pair_div {p t i : ℕ} (hi : i < p) : (t * p + i) / p = t := by
  rw [Nat.mul_comm, Nat.mul_add_div (by omega), Nat.div_eq_of_lt hi, add_zero]

/-- the vectors `e_i^t = h_i^t + η(ζ_i^t - ζ_i^{t-1})` with `ζ_i^{-1} = 0` -/
noncomputable def tele (h ζ : ℕ → ℕ → X) (η : ℝ) (i t : ℕ) : X :=
  h i t + η • (ζ i t - if t = 0 then 0 else ζ i (t - 1))

/-- summation by parts -/
lemma parts (c : ℕ → ℝ) (z : ℕ → X) (n : ℕ) :
    ∑ t ∈ Finset.range (n + 1), c t • (z t - if t = 0 then 0 else z (t - 1)) =
      ∑ t ∈ Finset.range (n + 1), (c t - c (t + 1)) • z t + c (n + 1) • z n := by
  induction n with
  | zero => simp [sub_smul]
  | succ n ih =>
    rw [Finset.sum_range_succ, ih, Finset.sum_range_succ _ (n + 1)]
    simp only [Nat.add_eq_zero_iff, one_ne_zero, and_false, ite_false, Nat.add_sub_cancel, smul_sub,
      sub_smul]
    abel

lemma parts' {q : ℕ} (c : ℕ → ℝ) (hc : ∀ t, q ≤ t → c t = 0) (z : ℕ → X) :
    ∑ t ∈ Finset.range q, c t • (z t - if t = 0 then 0 else z (t - 1)) =
      ∑ t ∈ Finset.range q, (c t - c (t + 1)) • z t := by
  cases q with
  | zero => simp
  | succ n => rw [parts, hc (n + 1) le_rfl, zero_smul, add_zero]

/-- `|c_t| ≤ ∑_{s ≥ t} |c_s - c_{s+1}|` -/
lemma abs_le_var {q : ℕ} (c : ℕ → ℝ) (hc : ∀ t, q ≤ t → c t = 0) (d : ℕ) :
    ∀ t, q - t = d → |c t| ≤ ∑ s ∈ Finset.Ico t q, |c s - c (s + 1)| := by
  induction d with
  | zero =>
    intro t ht
    rw [hc t (by omega)]
    simpa using Finset.sum_nonneg fun s _ => abs_nonneg _
  | succ d ih =>
    intro t ht
    rw [Finset.sum_eq_sum_Ico_succ_bot (by omega)]
    have h1 := ih (t + 1) (by omega)
    have h2 : |c t| ≤ |c t - c (t + 1)| + |c (t + 1)| := by
      calc |c t| = |(c t - c (t + 1)) + c (t + 1)| := by congr 1; ring
        _ ≤ _ := abs_add_le _ _
    linarith

/-- the variation of a truncated sequence -/
lemma var_trunc {q : ℕ} (c : ℕ → ℝ) (hc : ∀ t, q ≤ t → c t = 0) (k : ℕ) :
    ∑ t ∈ Finset.range q, |(if t < k then c t else 0) - (if t + 1 < k then c (t + 1) else 0)| ≤
      ∑ t ∈ Finset.range q, |c t - c (t + 1)| := by
  rcases Nat.lt_or_ge q k with hk | hk
  · refine Finset.sum_le_sum fun t ht => ?_
    have ht := Finset.mem_range.mp ht
    simp [show t < k by omega, show t + 1 < k by omega]
  cases k with
  | zero => simpa using Finset.sum_nonneg fun s _ => abs_nonneg _
  | succ k =>
    have h1 : ∑ t ∈ Finset.range q,
        |(if t < k + 1 then c t else 0) - (if t + 1 < k + 1 then c (t + 1) else 0)| =
        ∑ t ∈ Finset.range k, |c t - c (t + 1)| + |c k| := by
      rw [← Finset.sum_subset (Finset.range_subset_range.mpr hk)]
      · rw [Finset.sum_range_succ]
        congr 1
        · refine Finset.sum_congr rfl fun t ht => ?_
          have ht := Finset.mem_range.mp ht
          simp [show t < k + 1 by omega, show t < k by omega]
        · simp
      · intro t _ ht
        have ht : ¬ t < k + 1 := fun h => ht (Finset.mem_range.mpr h)
        simp [show ¬ t < k + 1 by omega, show ¬ t < k by omega]
    rw [h1, ← Finset.sum_range_add_sum_Ico _ (show k ≤ q by omega)]
    gcongr
    exact abs_le_var c hc _ k rfl

/-- Lemma 5 -/
theorem lemma5 {q p : ℕ} {η : ℝ} (hη : 0 < η) {U : ℕ → Submodule ℝ X} {Z : Submodule ℝ X}
    (hmono : ∀ w : ℕ → X, (∀ t < q, w t ∈ U t) → ∀ z ∈ Z, ∀ m ≤ q,
      ‖∑ t ∈ Finset.range m, w t‖ ≤ 2 * ‖∑ t ∈ Finset.range q, w t + z‖)
    (h ζ : ℕ → ℕ → X) (hh : ∀ i < p, ∀ t < q, h i t ∈ U t) (hhη : ∀ i < p, ∀ t < q, ‖h i t‖ ≤ η)
    (hζ : ∀ i < p, ∀ t < q, ζ i t ∈ Z)
    (hl1 : ∀ a : ℕ → ℕ → ℝ,
      1 / 2 * ∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, |a i t| ≤
        ‖∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, a i t • ζ i t‖ ∧
      ‖∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, a i t • ζ i t‖ ≤
        ∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, |a i t|) :
    BasicList 14 ((List.range (q * p)).map fun n => tele h ζ η (n % p) (n / p)) := by
  -- `x`, `w_t`, `z`, `v` for coefficients `b` with `b i t = 0` for `t ≥ q`
  let S : (ℕ → ℕ → ℝ) → X := fun b =>
    ∑ t ∈ Finset.range q, ∑ i ∈ Finset.range p, b i t • tele h ζ η i t
  let w : (ℕ → ℕ → ℝ) → ℕ → X := fun b t => ∑ i ∈ Finset.range p, b i t • h i t
  let z : (ℕ → ℕ → ℝ) → X := fun b =>
    ∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, (b i t - b i (t + 1)) • ζ i t
  let v : (ℕ → ℕ → ℝ) → ℕ → ℝ := fun b i => ∑ t ∈ Finset.range q, |b i t - b i (t + 1)|
  have hS : ∀ b : ℕ → ℕ → ℝ, (∀ i t, q ≤ t → b i t = 0) →
      S b = ∑ t ∈ Finset.range q, w b t + η • z b := by
    intro b hb
    have h1 : ∀ t ∈ Finset.range q, ∑ i ∈ Finset.range p, b i t • tele h ζ η i t =
        w b t + ∑ i ∈ Finset.range p,
          η • (b i t • (ζ i t - if t = 0 then 0 else ζ i (t - 1))) := by
      intro t _
      simp only [w]
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [tele, smul_add, smul_comm]
    simp only [S]
    rw [Finset.sum_congr rfl h1, Finset.sum_add_distrib]
    congr 1
    rw [Finset.sum_comm]
    simp only [z]
    rw [Finset.smul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.smul_sum, parts' (b i) (hb i)]
  have hwU : ∀ b, ∀ t < q, w b t ∈ U t := fun b t ht =>
    Submodule.sum_mem _ fun i hi => Submodule.smul_mem _ _ (hh i (Finset.mem_range.mp hi) t ht)
  have hzZ : ∀ b, η • z b ∈ Z := fun b =>
    Submodule.smul_mem _ _ (Submodule.sum_mem _ fun i hi => Submodule.sum_mem _ fun t ht =>
      Submodule.smul_mem _ _ (hζ i (Finset.mem_range.mp hi) t (Finset.mem_range.mp ht)))
  -- `η v ≤ 6 ‖x‖`
  have hv6 : ∀ b : ℕ → ℕ → ℝ, (∀ i t, q ≤ t → b i t = 0) →
      η * ∑ i ∈ Finset.range p, v b i ≤ 6 * ‖S b‖ := by
    intro b hb
    have h1 : ‖∑ t ∈ Finset.range q, w b t‖ ≤ 2 * ‖S b‖ := by
      rw [hS b hb]; exact hmono (w b) (hwU b) _ (hzZ b) q le_rfl
    have h2 : ‖η • z b‖ ≤ 3 * ‖S b‖ := by
      have : η • z b = S b - ∑ t ∈ Finset.range q, w b t := by rw [hS b hb]; abel
      rw [this]
      calc _ ≤ ‖S b‖ + ‖∑ t ∈ Finset.range q, w b t‖ := norm_sub_le _ _
        _ ≤ _ := by linarith
    rw [norm_smul, Real.norm_eq_abs, abs_of_pos hη] at h2
    have h3 := (hl1 fun i t => b i t - b i (t + 1)).1
    have h3 : 1 / 2 * ∑ i ∈ Finset.range p, v b i ≤ ‖z b‖ := h3
    nlinarith
  have hbv : ∀ b : ℕ → ℕ → ℝ, (∀ i t, q ≤ t → b i t = 0) → ∀ i t, |b i t| ≤ v b i := by
    intro b hb i t
    refine (abs_le_var (b i) (hb i) _ t rfl).trans ?_
    refine Finset.sum_le_sum_of_subset_of_nonneg ?_ fun s _ _ => abs_nonneg _
    intro s hs
    exact Finset.mem_range.mpr (Finset.mem_Ico.mp hs).2
  have hvnn : ∀ b i, 0 ≤ v b i := fun b i => Finset.sum_nonneg fun t _ => abs_nonneg _
  -- (2.7)
  have h27 : ∀ b : ℕ → ℕ → ℝ, (∀ i t, q ≤ t → b i t = 0) → ∀ t,
      η * ∑ i ∈ Finset.range p, |b i t| ≤ 6 * ‖S b‖ := by
    intro b hb t
    refine le_trans ?_ (hv6 b hb)
    gcongr with i _
    exact hbv b hb i t
  -- the partial sums
  have hpart : ∀ b : ℕ → ℕ → ℝ, (∀ i t, q ≤ t → b i t = 0) → ∀ m,
      ‖S fun i t => if t * p + i < m then b i t else 0‖ ≤ 14 * ‖S b‖ := by
    intro b hb m
    rcases Nat.eq_zero_or_pos p with hp | hp
    · simp [S, hp]
    set b' : ℕ → ℕ → ℝ := fun i t => if t * p + i < m then b i t else 0 with hb'
    have hb'0 : ∀ i t, q ≤ t → b' i t = 0 := by
      intro i t ht
      simp [hb', hb i t ht]
    set r := m / p with hr
    have hrm : r * p ≤ m := Nat.div_mul_le_self m p
    have hmr : m < (r + 1) * p := by
      have := Nat.lt_mul_div_succ m hp
      rw [Nat.mul_comm]; exact this
    -- the `z`-part
    have hv' : ∀ i ∈ Finset.range p, v b' i ≤ v b i := by
      intro i hi
      have hi := Finset.mem_range.mp hi
      have hiff : ∀ t, t * p + i < m ↔ t < (m + p - 1 - i) / p := by
        intro t
        rw [Nat.lt_iff_add_one_le, Nat.lt_iff_add_one_le, Nat.le_div_iff_mul_le hp, Nat.succ_mul]
        omega
      have h1 := var_trunc (b i) (hb i) ((m + p - 1 - i) / p)
      simp only [v, hb', hiff]
      exact h1
    have hz' : ‖η • z b'‖ ≤ 6 * ‖S b‖ := by
      rw [norm_smul, Real.norm_eq_abs, abs_of_pos hη]
      calc η * ‖z b'‖ ≤ η * ∑ i ∈ Finset.range p, v b' i := by
            gcongr; exact (hl1 fun i t => b' i t - b' i (t + 1)).2
        _ ≤ η * ∑ i ∈ Finset.range p, v b i := by
            gcongr with i hi; exact hv' i hi
        _ ≤ _ := hv6 b hb
    -- the `w`-part
    have hw1 : ∀ t < r, w b' t = w b t := by
      intro t ht
      refine Finset.sum_congr rfl fun i hi => ?_
      have hi := Finset.mem_range.mp hi
      have : t * p + i < m := by
        have : (t + 1) * p ≤ r * p := Nat.mul_le_mul_right p ht
        rw [Nat.succ_mul] at this
        omega
      simp only [hb', this, ite_true]
    have hw2 : ∀ t, r < t → w b' t = 0 := by
      intro t ht
      refine Finset.sum_eq_zero fun i _ => ?_
      have : ¬ t * p + i < m := by
        have : (r + 1) * p ≤ t * p := Nat.mul_le_mul_right p ht
        omega
      simp only [hb', this, ite_false, zero_smul]
    have hw3 : r < q → ‖w b' r‖ ≤ 6 * ‖S b‖ := by
      intro hrq
      refine le_trans ?_ (h27 b hb r)
      rw [Finset.mul_sum]
      refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun i hi => ?_)
      rw [norm_smul, Real.norm_eq_abs, mul_comm]
      have h1 := hhη i (Finset.mem_range.mp hi) r hrq
      have h2 : |b' i r| ≤ |b i r| := by
        simp only [hb']
        split_ifs
        · exact le_rfl
        · simp
      gcongr
    have hw' : ‖∑ t ∈ Finset.range q, w b' t‖ ≤ 8 * ‖S b‖ := by
      have hx0 := norm_nonneg (S b)
      rcases Nat.lt_or_ge r q with hrq | hrq
      · have h1 : ∑ t ∈ Finset.range q, w b' t = ∑ t ∈ Finset.range r, w b t + w b' r := by
          rw [← Finset.sum_subset (Finset.range_subset_range.mpr hrq), Finset.sum_range_succ]
          · congr 1
            exact Finset.sum_congr rfl fun t ht => hw1 t (Finset.mem_range.mp ht)
          · intro t _ ht
            have ht : ¬ t < r + 1 := fun h => ht (Finset.mem_range.mpr h)
            exact hw2 t (by omega)
        have h2 : ‖∑ t ∈ Finset.range r, w b t‖ ≤ 2 * ‖S b‖ := by
          rw [hS b hb]; exact hmono (w b) (hwU b) _ (hzZ b) r hrq.le
        rw [h1]
        calc _ ≤ ‖∑ t ∈ Finset.range r, w b t‖ + ‖w b' r‖ := norm_add_le _ _
          _ ≤ _ := by linarith [hw3 hrq]
      · have h1 : ∑ t ∈ Finset.range q, w b' t = ∑ t ∈ Finset.range q, w b t :=
          Finset.sum_congr rfl fun t ht => hw1 t (lt_of_lt_of_le (Finset.mem_range.mp ht) hrq)
        have h2 : ‖∑ t ∈ Finset.range q, w b t‖ ≤ 2 * ‖S b‖ := by
          rw [hS b hb]; exact hmono (w b) (hwU b) _ (hzZ b) q le_rfl
        rw [h1]; linarith
    rw [hS b' hb'0]
    calc _ ≤ ‖∑ t ∈ Finset.range q, w b' t‖ + ‖η • z b'‖ := norm_add_le _ _
      _ ≤ _ := by linarith
  -- translation to finite sequences
  set L := (List.range (q * p)).map fun n => tele h ζ η (n % p) (n / p) with hL
  have hlen : L.length = q * p := by simp [hL]
  have hget : ∀ n < q * p, L.getD n 0 = tele h ζ η (n % p) (n / p) := by
    intro n hn
    rw [List.getD_eq_getElem _ _ (by rw [hlen]; exact hn)]
    simp [hL]
  have hps : ∀ (a : ℕ → ℝ) (m : ℕ), psum L a m =
      S fun i t => if t * p + i < m then (if t < q then a (t * p + i) else 0) else 0 := by
    intro a m
    have h1 : psum L a m = ∑ n ∈ Finset.range (q * p), if n < m then a n • L.getD n 0 else 0 := by
      rw [← Finset.sum_filter]
      unfold psum
      symm
      refine Finset.sum_subset (fun n hn => ?_) fun n hn hn' => ?_
      · exact Finset.mem_range.mpr (Finset.mem_filter.mp hn).2
      · have h1 : ¬ n < q * p := fun h => hn' (Finset.mem_filter.mpr ⟨Finset.mem_range.mpr h,
          Finset.mem_range.mp hn⟩)
        rw [List.getD_eq_default _ _ (by rw [hlen]; omega), smul_zero]
    rw [h1, sum_range_pairs]
    refine Finset.sum_congr rfl fun t ht => Finset.sum_congr rfl fun i hi => ?_
    have ht := Finset.mem_range.mp ht
    have hi := Finset.mem_range.mp hi
    have h2 : t * p + i < q * p := by
      have : (t + 1) * p ≤ q * p := Nat.mul_le_mul_right p ht
      rw [Nat.succ_mul] at this
      omega
    rw [hget _ h2, pair_mod hi, pair_div hi]
    simp only [ht, ite_true, ite_smul, zero_smul]
  refine ⟨?_, fun a m => ?_⟩
  · intro x hx
    obtain ⟨n, hn, rfl⟩ := List.mem_map.mp hx
    have hn := List.mem_range.mp hn
    have hp : 0 < p := by
      rcases Nat.eq_zero_or_pos p with h | h
      · simp [h] at hn
      · exact h
    set i₀ := n % p with hi₀
    set t₀ := n / p with ht₀
    have hi : i₀ < p := Nat.mod_lt _ hp
    have ht : t₀ < q := Nat.div_lt_of_lt_mul (by rw [Nat.mul_comm]; exact hn)
    let b : ℕ → ℕ → ℝ := fun i t => if i = i₀ ∧ t = t₀ then 1 else 0
    have hb : ∀ i t, q ≤ t → b i t = 0 := by
      intro i t hqt
      simp only [b]
      rw [if_neg]
      rintro ⟨_, h⟩
      omega
    have h1 : S b = tele h ζ η i₀ t₀ := by
      simp only [S]
      rw [Finset.sum_eq_single t₀, Finset.sum_eq_single i₀]
      · simp [b]
      · intro i _ hi'; simp [b, hi']
      · intro h'; exact absurd (Finset.mem_range.mpr hi) h'
      · intro t _ ht'; exact Finset.sum_eq_zero fun i _ => by simp [b, ht']
      · intro h'; exact absurd (Finset.mem_range.mpr ht) h'
    have h2 := h27 b hb t₀
    have h3 : (1 : ℝ) ≤ ∑ i ∈ Finset.range p, |b i t₀| := by
      calc (1 : ℝ) = |b i₀ t₀| := by simp [b]
        _ ≤ _ := Finset.single_le_sum (f := fun i => |b i t₀|) (fun i _ => abs_nonneg _)
          (Finset.mem_range.mpr hi)
    intro h0
    rw [h1, h0, norm_zero, mul_zero] at h2
    nlinarith
  · rw [hps a m, hps a L.length]
    have h1 : S (fun i t => if t * p + i < L.length then (if t < q then a (t * p + i) else 0) else 0) =
        S (fun i t => if t < q then a (t * p + i) else 0) := by
      refine Finset.sum_congr rfl fun t ht => Finset.sum_congr rfl fun i hi => ?_
      have ht := Finset.mem_range.mp ht
      have hi := Finset.mem_range.mp hi
      have h2 : t * p + i < q * p := by
        have : (t + 1) * p ≤ q * p := Nat.mul_le_mul_right p ht
        rw [Nat.succ_mul] at this
        omega
      simp only [hlen, h2, ite_true]
    rw [h1]
    exact hpart _ (fun i t hqt => by simp [show ¬ t < q by omega]) m

/-- `X` contains the spaces `ℓ₁ⁿ`; in the paper this comes from Pisier's theorem, applied to a space
that contains `ℓ₁` -/
def HasL1n (X : Type*) [NormedAddCommGroup X] [NormedSpace ℝ X] : Prop :=
  ∀ n : ℕ, ∃ e : ℕ → X, ∀ a : ℕ → ℝ,
    1 / 2 * ∑ i ∈ Finset.range n, |a i| ≤ ‖∑ i ∈ Finset.range n, a i • e i‖ ∧
    ‖∑ i ∈ Finset.range n, a i • e i‖ ≤ ∑ i ∈ Finset.range n, |a i|

/-- Lemma 6 for the common kernel of the functionals in `Γ` -/
lemma lemma6 (hX : HasL1n X) {Γ : Set (X →L[ℝ] ℝ)} (hΓ : Γ.Finite) (N : ℕ) :
    ∃ ζ : ℕ → X, (∀ j < N, ∀ g ∈ Γ, g (ζ j) = 0) ∧ ∀ a : ℕ → ℝ,
      1 / 2 * ∑ i ∈ Finset.range N, |a i| ≤ ‖∑ i ∈ Finset.range N, a i • ζ i‖ ∧
      ‖∑ i ∈ Finset.range N, a i • ζ i‖ ≤ ∑ i ∈ Finset.range N, |a i| := by
  have := hΓ.fintype
  set d := Fintype.card Γ + 1 with hd
  obtain ⟨e, he⟩ := hX (N * d)
  have hc : ∀ j : ℕ, ∃ c : ℕ → ℝ, ∑ i ∈ Finset.range d, |c i| = 1 ∧
      ∀ g ∈ Γ, g (∑ i ∈ Finset.range d, c i • e (j * d + i)) = 0 := by
    intro j
    let φ : (Fin d → ℝ) →ₗ[ℝ] (Γ → ℝ) :=
      (LinearMap.pi fun g : Γ => (g : X →L[ℝ] ℝ).toLinearMap) ∘ₗ
        (Fintype.linearCombination ℝ fun i : Fin d => e (j * d + i))
    have hker : LinearMap.ker φ ≠ ⊥ := LinearMap.ker_ne_bot_of_finrank_lt (by simp [hd])
    obtain ⟨c, hcker, hc0⟩ := (Submodule.ne_bot_iff _).mp hker
    set s := ∑ i, |c i| with hs
    have hspos : 0 < s := by
      obtain ⟨i, hi⟩ := Function.ne_iff.mp hc0
      have h1 : 0 < |c i| := abs_pos.mpr hi
      exact lt_of_lt_of_le h1 (Finset.single_le_sum (f := fun i => |c i|)
        (fun i _ => abs_nonneg _) (Finset.mem_univ i))
    refine ⟨fun i => if h : i < d then s⁻¹ * c ⟨i, h⟩ else 0, ?_, fun g hg => ?_⟩
    · rw [Finset.sum_range]
      simp only [Fin.is_lt, dite_true, Fin.eta, abs_mul, abs_inv, abs_of_pos hspos]
      rw [← Finset.mul_sum, inv_mul_cancel₀ hspos.ne']
    · rw [Finset.sum_range]
      simp only [Fin.is_lt, dite_true, Fin.eta, mul_smul]
      rw [← Finset.smul_sum, map_smul]
      have h1 := congrFun (LinearMap.mem_ker.mp hcker) ⟨g, hg⟩
      have h1 : g (∑ i : Fin d, c i • e (j * d + i)) = 0 := h1
      rw [h1, smul_zero]
  choose c hc1 hc2 using hc
  refine ⟨fun j => ∑ i ∈ Finset.range d, c j i • e (j * d + i), fun j _ g hg => hc2 j g hg,
    fun a => ?_⟩
  have h1 := he fun n => a (n / d) * c (n / d) (n % d)
  rw [sum_range_pairs, sum_range_pairs] at h1
  have h2 : ∑ t ∈ Finset.range N, ∑ i ∈ Finset.range d,
      |a ((t * d + i) / d) * c ((t * d + i) / d) ((t * d + i) % d)| =
      ∑ t ∈ Finset.range N, |a t| := by
    refine Finset.sum_congr rfl fun t _ => ?_
    calc _ = ∑ i ∈ Finset.range d, |a t| * |c t i| := by
          refine Finset.sum_congr rfl fun i hi => ?_
          rw [pair_mod (Finset.mem_range.mp hi), pair_div (Finset.mem_range.mp hi), abs_mul]
      _ = _ := by rw [← Finset.mul_sum, hc1, mul_one]
  have h3 : ∑ t ∈ Finset.range N, ∑ i ∈ Finset.range d,
      (a ((t * d + i) / d) * c ((t * d + i) / d) ((t * d + i) % d)) • e (t * d + i) =
      ∑ t ∈ Finset.range N, a t • ∑ i ∈ Finset.range d, c t i • e (t * d + i) := by
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [Finset.smul_sum]
    refine Finset.sum_congr rfl fun i hi => ?_
    rw [pair_mod (Finset.mem_range.mp hi), pair_div (Finset.mem_range.mp hi), mul_smul]
  rw [h2, h3] at h1
  exact h1

/-- (2.6) -/
lemma sum_tele (h ζ : ℕ → ℕ → X) (η : ℝ) (i n : ℕ) :
    ∑ t ∈ Finset.range (n + 1), tele h ζ η i t =
      ∑ t ∈ Finset.range (n + 1), h i t + η • ζ i n := by
  induction n with
  | zero => simp [tele]
  | succ n ih =>
    rw [Finset.sum_range_succ, ih, Finset.sum_range_succ _ (n + 1)]
    simp only [tele, Nat.add_eq_zero_iff, one_ne_zero, and_false, ite_false, Nat.add_sub_cancel,
      smul_sub]
    abel

/-- Case 2 of the proof of Proposition 14 -/
theorem case2 (hX : HasL1n X) {K : Set X} (hKconv : Convex ℝ K) {κ θ : ℝ} (hκ : 0 < κ)
    (hκ1 : κ ≤ 1) {x : X} (hD1 : ∀ u ∈ DD K κ x, ‖u‖ ≤ 1)
    (hI : PropI (DD K κ x) κ θ)
    (Γ : Set (X →L[ℝ] ℝ)) (k : ℕ) (ε : ℝ) (hΓ : Γ.Finite) (hε : 0 < ε) :
    ∃ s, GoodStep K (HasBasis 14) Γ k ε x s ∧ ∀ p ∈ s, θ ≤ ‖p.1 - x‖ := by
  have hm : 0 < min ε κ := lt_min hε hκ
  have hm1 := min_le_left ε κ
  have hm2 := min_le_right ε κ
  set r := min ε κ / 4 with hr
  have hrpos : 0 < r := by positivity
  obtain ⟨q₀, hq₀⟩ := exists_nat_ge (8 / ε)
  obtain ⟨q, hq, hq1, U, hat, hA, hN⟩ := hI Γ k (ε / 2) q₀ r hΓ (by positivity) hrpos (by linarith)
  have hqpos : (0 : ℝ) < q := by exact_mod_cast hq1
  have hq8 : 2 / (q : ℝ) ≤ ε / 4 := by
    have h1 : 8 / ε ≤ q := hq₀.trans (by exact_mod_cast hq)
    rw [div_le_iff₀ hε] at h1
    rw [div_le_iff₀ hqpos]
    linarith
  -- the finite set of the averages `w_i`
  have hWfin : (bigAv θ q U).Finite := by
    have h1 : (Set.pi univ fun t : Fin q => U t).Finite := Set.Finite.pi fun t => hA.fin t t.isLt
    refine (h1.image fun u => (q : ℝ)⁻¹ • ∑ t, u t).subset ?_
    rintro w ⟨_, u, hu, rfl⟩
    refine ⟨fun t => u t, fun t _ => hu t t.isLt, ?_⟩
    simp only
    rw [Finset.sum_range]
  obtain ⟨p, w, hw1, hw2⟩ : ∃ (p : ℕ) (w : ℕ → X), (∀ i < p, w i ∈ bigAv θ q U) ∧
      ∀ w' ∈ bigAv θ q U, ∃ i < p, w i = w' := by
    obtain ⟨n, f, hf⟩ := hWfin.fin_embedding
    refine ⟨n, fun i => if h : i < n then f ⟨i, h⟩ else 0, fun i hi => ?_, fun w' hw' => ?_⟩
    · simp only [hi, dite_true]
      rw [← hf]; exact ⟨_, rfl⟩
    · rw [← hf] at hw'
      obtain ⟨i, rfl⟩ := hw'
      exact ⟨i, i.isLt, by simp⟩
  choose! u hu1 hu2 using fun i (hi : i < p) => (hw1 i hi).2
  let V : ℕ → Submodule ℝ X := fun t => Submodule.span ℝ (hat t '' U t)
  let h : ℕ → ℕ → X := fun i t => (q : ℝ)⁻¹ • hat t (u i t)
  have hhV : ∀ i < p, ∀ t < q, h i t ∈ V t := fun i hi t ht =>
    Submodule.smul_mem _ _ (Submodule.subset_span ⟨_, hu1 i hi t ht, rfl⟩)
  have hh2 : ∀ i < p, ∀ t < q, ‖h i t‖ ≤ 2 / (q : ℝ) := by
    intro i hi t ht
    have h1 := hA.close t ht _ (hu1 i hi t ht)
    have h2 := hD1 _ (hA.sub t ht (hu1 i hi t ht))
    have h3 : ‖hat t (u i t)‖ ≤ ‖hat t (u i t) - u i t‖ + ‖u i t‖ := by
      calc ‖hat t (u i t)‖ = ‖(hat t (u i t) - u i t) + u i t‖ := by congr 1; abel
        _ ≤ _ := norm_add_le _ _
    simp only [h]
    rw [norm_smul, norm_inv, Real.norm_eq_abs, abs_of_pos hqpos, div_eq_inv_mul]
    gcongr
    linarith
  -- the set `Γ'` and the vectors `ζ`
  have hSfin : (⋃ t ∈ Iio q, hat t '' U t).Finite :=
    (finite_Iio q).biUnion fun t ht => (hA.fin t ht).image _
  have := FiniteDimensional.span_of_finite ℝ hSfin
  obtain ⟨Γ', hΓ', hΓb, hn⟩ := exists_norming (Submodule.span ℝ (⋃ t ∈ Iio q, hat t '' U t))
    (θ := 4 / 3) (by norm_num)
  obtain ⟨ζ₀, hζ1, hζ2⟩ := lemma6 hX (hΓ.union hΓ') (q * p)
  let ζ : ℕ → ℕ → X := fun i t => ζ₀ (t * p + i)
  have hidx : ∀ i < p, ∀ t < q, t * p + i < q * p := by
    intro i hi t ht
    have : (t + 1) * p ≤ q * p := Nat.mul_le_mul_right p ht
    rw [Nat.succ_mul] at this
    omega
  let Z : Submodule ℝ X := Submodule.span ℝ (ζ₀ '' Iio (q * p))
  have hZ0 : ∀ g ∈ Γ ∪ Γ', ∀ z ∈ Z, g z = 0 := by
    intro g hg z hz
    have : Z ≤ LinearMap.ker g.toLinearMap := by
      rw [Submodule.span_le]
      rintro _ ⟨j, hj, rfl⟩
      exact hζ1 j hj g hg
    exact this hz
  have hmono : ∀ w : ℕ → X, (∀ t < q, w t ∈ V t) → ∀ z ∈ Z, ∀ m ≤ q,
      ‖∑ t ∈ Finset.range m, w t‖ ≤ 2 * ‖∑ t ∈ Finset.range q, w t + z‖ := by
    intro w hw z hz m hm
    have hsum : ∑ t ∈ Finset.range q, w t ∈ Submodule.span ℝ (⋃ t ∈ Iio q, hat t '' U t) := by
      refine Submodule.sum_mem _ fun t ht => ?_
      have ht' : t < q := Finset.mem_range.mp ht
      exact Submodule.span_mono (subset_biUnion_of_mem (u := fun t => hat t '' U t)
        (show t ∈ Iio q from ht')) (hw t ht')
    obtain ⟨g, hg, hgu⟩ := hn _ hsum
    have h2 : g (∑ t ∈ Finset.range q, w t) ≤ ‖∑ t ∈ Finset.range q, w t + z‖ := by
      calc g (∑ t ∈ Finset.range q, w t) = g (∑ t ∈ Finset.range q, w t + z) := by
            rw [map_add, hZ0 g (Or.inr hg) z hz, add_zero]
        _ ≤ |g (∑ t ∈ Finset.range q, w t + z)| := le_abs_self _
        _ ≤ ‖g‖ * ‖∑ t ∈ Finset.range q, w t + z‖ := by
            rw [← Real.norm_eq_abs]; exact g.le_opNorm _
        _ ≤ 1 * ‖∑ t ∈ Finset.range q, w t + z‖ := by gcongr; exact hΓb g hg
        _ = _ := one_mul _
    have h3 := hA.mono w hw m hm
    calc ‖∑ t ∈ Finset.range m, w t‖ ≤ 3 / 2 * ‖∑ t ∈ Finset.range q, w t‖ := h3
      _ ≤ 3 / 2 * (4 / 3 * ‖∑ t ∈ Finset.range q, w t + z‖) := by
          gcongr; exact hgu.trans (by gcongr)
      _ = _ := by ring
  have hl1 : ∀ a : ℕ → ℕ → ℝ,
      1 / 2 * ∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, |a i t| ≤
        ‖∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, a i t • ζ i t‖ ∧
      ‖∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, a i t • ζ i t‖ ≤
        ∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, |a i t| := by
    intro a
    have h1 := hζ2 fun n => a (n % p) (n / p)
    rw [sum_range_pairs, sum_range_pairs, Finset.sum_comm] at h1
    rw [Finset.sum_comm (s := Finset.range q) (t := Finset.range p)
      (f := fun t i => a ((t * p + i) % p) ((t * p + i) / p) • ζ₀ (t * p + i))] at h1
    have h2 : ∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q,
        |a ((t * p + i) % p) ((t * p + i) / p)| =
        ∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, |a i t| := by
      refine Finset.sum_congr rfl fun i hi => Finset.sum_congr rfl fun t _ => ?_
      rw [pair_mod (Finset.mem_range.mp hi), pair_div (Finset.mem_range.mp hi)]
    have h3 : ∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q,
        a ((t * p + i) % p) ((t * p + i) / p) • ζ₀ (t * p + i) =
        ∑ i ∈ Finset.range p, ∑ t ∈ Finset.range q, a i t • ζ i t := by
      refine Finset.sum_congr rfl fun i hi => Finset.sum_congr rfl fun t _ => ?_
      rw [pair_mod (Finset.mem_range.mp hi), pair_div (Finset.mem_range.mp hi)]
    rw [h2, h3] at h1
    exact h1
  have hbasic := lemma5 (η := 2 / (q : ℝ)) (by positivity) hmono h ζ hhV hh2
    (fun i hi t ht => Submodule.subset_span ⟨_, hidx i hi t ht, rfl⟩) hl1
  have hζn : ∀ j < q * p, ‖ζ₀ j‖ ≤ 1 := by
    intro j hj
    have h1 := (hζ2 fun n => if n = j then 1 else 0).2
    have h2 : ∑ n ∈ Finset.range (q * p), (if n = j then (1 : ℝ) else 0) • ζ₀ n = ζ₀ j := by
      rw [Finset.sum_eq_single j]
      · simp
      · intro n _ hn; simp [hn]
      · intro h; exact absurd (Finset.mem_range.mpr hj) h
    have h3 : ∑ n ∈ Finset.range (q * p), |if n = j then (1 : ℝ) else 0| = 1 := by
      rw [Finset.sum_eq_single j]
      · simp
      · intro n _ hn; simp [hn]
      · intro h; exact absurd (Finset.mem_range.mpr hj) h
    rwa [h2, h3] at h1
  -- the vectors `h_i = ∑_t e_i^t`
  let hh : ℕ → X := fun i => ∑ t ∈ Finset.range q, tele h ζ (2 / (q : ℝ)) i t
  have hhw : ∀ i < p, ‖hh i - w i‖ ≤ ε / 2 := by
    intro i hi
    obtain ⟨q', rfl⟩ : ∃ q', q = q' + 1 := ⟨q - 1, by omega⟩
    have h1 : hh i - w i = (((q' + 1 : ℕ) : ℝ)⁻¹ • ∑ t ∈ Finset.range (q' + 1),
        (hat t (u i t) - u i t)) + (2 / ((q' + 1 : ℕ) : ℝ)) • ζ i q' := by
      have h4 : ∑ t ∈ Finset.range (q' + 1), h i t =
          ((q' + 1 : ℕ) : ℝ)⁻¹ • ∑ t ∈ Finset.range (q' + 1), hat t (u i t) := by
        simp only [h]
        rw [Finset.smul_sum]
      simp only [hh]
      rw [sum_tele, h4, hu2 i hi, Finset.sum_sub_distrib, smul_sub]
      abel
    have h2 : ‖∑ t ∈ Finset.range (q' + 1), (hat t (u i t) - u i t)‖ ≤ ((q' + 1 : ℕ) : ℝ) * r := by
      calc _ ≤ ∑ t ∈ Finset.range (q' + 1), ‖hat t (u i t) - u i t‖ := norm_sum_le _ _
        _ ≤ ∑ _t ∈ Finset.range (q' + 1), r := Finset.sum_le_sum fun t ht =>
            hA.close t (Finset.mem_range.mp ht) _ (hu1 i hi t (Finset.mem_range.mp ht))
        _ = _ := by simp
    have h3 : ‖ζ i q'‖ ≤ 1 := hζn _ (hidx i hi q' (Nat.lt_succ_self _))
    rw [h1]
    calc _ ≤ ‖((q' + 1 : ℕ) : ℝ)⁻¹ • ∑ t ∈ Finset.range (q' + 1), (hat t (u i t) - u i t)‖ +
          ‖(2 / ((q' + 1 : ℕ) : ℝ)) • ζ i q'‖ := norm_add_le _ _
      _ ≤ r + ε / 4 := by
          gcongr
          · rw [norm_smul, norm_inv, Real.norm_eq_abs, abs_of_pos hqpos, inv_mul_le_iff₀ hqpos]
            exact h2
          · rw [norm_smul, Real.norm_eq_abs, abs_of_pos (by positivity)]
            calc _ ≤ 2 / ((q' + 1 : ℕ) : ℝ) * 1 := by gcongr
              _ ≤ _ := by rw [mul_one]; exact hq8
      _ ≤ ε / 2 := by linarith
  refine ⟨(fun i => (x + w i, hh i)) '' Iio p, ⟨(finite_Iio p).image _, ?_, ?_, ?_, ?_⟩, ?_⟩
  · rintro _ ⟨i, hi, rfl⟩
    have h1 : x + w i = ∑ t ∈ Finset.range q, (q : ℝ)⁻¹ • (x + u i t) := by
      rw [← Finset.smul_sum, Finset.sum_add_distrib, smul_add, ← hu2 i hi]
      simp [← Nat.cast_smul_eq_nsmul ℝ, smul_smul, hqpos.ne']
    simp only
    rw [h1]
    refine hKconv.sum_mem (fun t _ => by positivity) (by simp [hqpos.ne']) fun t ht => ?_
    exact (hA.sub t (Finset.mem_range.mp ht) (hu1 i hi t (Finset.mem_range.mp ht))).1
  · rintro _ ⟨i, hi, rfl⟩
    have h1 : x + hh i - (x + w i) = hh i - w i := by abel
    simp only [h1]
    linarith [hhw i hi]
  · intro f hf
    obtain ⟨w', hw', h1⟩ := hN f hf
    obtain ⟨i, hi, rfl⟩ := hw2 w' hw'
    refine ⟨_, ⟨i, hi, rfl⟩, fun j => ?_⟩
    have h2 : |f j (hh i - w i)| ≤ ε / 2 := by
      calc |f j (hh i - w i)| ≤ ‖f j‖ * ‖hh i - w i‖ := by
            rw [← Real.norm_eq_abs]; exact (f j).le_opNorm _
        _ ≤ 1 * (ε / 2) := by gcongr; exacts [hf j, hhw i hi]
        _ = _ := one_mul _
    have h3 : f j (hh i) = f j (w i) + f j (hh i - w i) := by rw [map_sub]; ring
    simp only
    rw [h3]
    linarith [abs_add_le (f j (w i)) (f j (hh i - w i)), h1 j]
  · refine ⟨_, ⟨_, hbasic, rfl⟩, ?_, ?_⟩
    · intro g hg v hv
      have : lspan ((List.range (q * p)).map fun n => tele h ζ (2 / (q : ℝ)) (n % p) (n / p)) ≤
          LinearMap.ker g.toLinearMap := by
        unfold lspan
        rw [Submodule.span_le]
        intro v hv
        obtain ⟨n, hn, rfl⟩ := List.mem_map.mp hv
        have hn := List.mem_range.mp hn
        have hp : 0 < p := by
          rcases Nat.eq_zero_or_pos p with h | h
          · simp [h] at hn
          · exact h
        have hi : n % p < p := Nat.mod_lt _ hp
        have ht : n / p < q := Nat.div_lt_of_lt_mul (by rw [Nat.mul_comm]; exact hn)
        have h1 : ∀ t < q, g (ζ (n % p) t) = 0 := fun t ht =>
          hζ1 _ (hidx _ hi t ht) g (Or.inl hg)
        have h2 : g (h (n % p) (n / p)) = 0 := by
          simp only [h]
          rw [map_smul, hA.van _ ht _ (hu1 _ hi _ ht) g hg, smul_zero]
        show g (tele h ζ (2 / (q : ℝ)) (n % p) (n / p)) = 0
        unfold tele
        rw [map_add, h2, map_smul, map_sub, h1 _ ht]
        split_ifs with h0
        · simp
        · rw [h1 _ (by omega)]; simp
      exact this hv
    · rintro _ ⟨i, hi, rfl⟩
      show ∑ t ∈ Finset.range q, tele h ζ (2 / (q : ℝ)) i t ∈ Submodule.span ℝ {v | v ∈ _}
      refine Submodule.sum_mem _ fun t ht => Submodule.subset_span ?_
      have ht := Finset.mem_range.mp ht
      refine List.mem_map.mpr ⟨t * p + i, List.mem_range.mpr (hidx i hi t ht), ?_⟩
      rw [pair_mod hi, pair_div hi]
  · rintro _ ⟨i, hi, rfl⟩
    have h1 : x + w i - x = w i := by abel
    simp only [h1]
    exact (hw1 i hi).1

end P003

#print axioms P003.lemma5
#print axioms P003.lemma6
#print axioms P003.case2
