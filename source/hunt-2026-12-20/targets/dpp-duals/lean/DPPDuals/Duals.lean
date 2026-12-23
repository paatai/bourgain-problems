import DPPDuals.Big
import DPPDuals.Theta

/-!
# The `ℓ_∞`-sum of the dual spaces fails the Dunford-Pettis property (Section 3)

* `wt m = 2^{-m} Π_m`, `Π_m = (1 + η_1) ... (1 + η_m)`.
* `sum_leaves_le`: sums of normalized point functionals are small (Lemma 1; the combs of the paper are
  replaced by a direct induction, `exists_comb`).
* `sum_atoms_le`: sums of normalized atoms at random leaves are small in the mean (Lemma 2, proved by
  counting collisions of the first `m` digits).
* `not_dunfordPettis_duals`: Proposition 3.
-/

open Filter Topology
open scoped ENNReal

namespace DPPDuals

/-! ### Weights -/

/-- `Π_m = (1 + η_1) ⋯ (1 + η_m)`. -/
noncomputable def Pr (m : ℕ) : ℝ := ∏ l ∈ Finset.range m, (1 + η (l + 1))

/-- `2^{-m} Π_m`. -/
noncomputable def wt (m : ℕ) : ℝ := Pr m / 2 ^ m

lemma Pr_pos (m : ℕ) : 0 < Pr m :=
  Finset.prod_pos fun l _ => by have := η_nonneg (l + 1); linarith

lemma wt_pos (m : ℕ) : 0 < wt m := div_pos (Pr_pos m) (by positivity)

lemma wt_zero : wt 0 = 1 := by simp [wt, Pr]

lemma wt_succ (m : ℕ) : wt (m + 1) = wt m * ((1 + η (m + 1)) / 2) := by
  unfold wt Pr
  rw [Finset.prod_range_succ, pow_succ]
  field_simp

lemma one_add_sum_le_Pr (m : ℕ) : 1 + ∑ l ∈ Finset.range m, η (l + 1) ≤ Pr m := by
  induction m with
  | zero => simp [Pr]
  | succ m ih =>
    have h1 : Pr (m + 1) = Pr m * (1 + η (m + 1)) := by
      unfold Pr; rw [Finset.prod_range_succ]
    have h2 := η_nonneg (m + 1)
    have h3 : 1 ≤ Pr m := le_trans (by
      have := Finset.sum_nonneg fun l (_ : l ∈ Finset.range m) => η_nonneg (l + 1)
      linarith) ih
    rw [h1, Finset.sum_range_succ]
    nlinarith

lemma tendsto_Pr : Tendsto Pr atTop atTop := by
  refine tendsto_atTop_mono one_add_sum_le_Pr ?_
  refine tendsto_atTop_add_const_left _ _ ?_
  have h1 : ∀ m : ℕ, ∑ l ∈ Finset.range m, η (l + 1) = 1 / 4 * ∑ l ∈ Finset.range m, (1 / ((l : ℝ) + 1)) := by
    intro m
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun l _ => ?_
    unfold η
    push_cast
    field_simp
  simp_rw [h1]
  exact Real.tendsto_sum_range_one_div_nat_succ_atTop.const_mul_atTop (by norm_num)

variable {L : ℕ}

/-- (1.4): `U_s ≥ U_{s0} + 0.6 U_{s1}` and vice versa, `U_s = wt |s| · V_s`. -/
lemma U_children (f : Fn L) (d : ℕ) (s : List Bool) (b : Bool) :
    wt (s.length + 1) * V f d (s ++ [b]) + 0.6 * (wt (s.length + 1) * V f d (s ++ [!b]))
      ≤ wt s.length * V f (d + 1) s := by
  have h1 := V_nonneg f d (s ++ [false])
  have h2 := V_nonneg f d (s ++ [true])
  have he := η_nonneg (s.length + 1)
  have he' := η_le (s.length + 1)
  have hw := (wt_pos s.length).le
  rw [V_succ, wt_succ]
  set e := η (s.length + 1)
  set x := V f d (s ++ [false])
  set y := V f d (s ++ [true])
  have key : ∀ {x y : ℝ}, 0 ≤ x → 0 ≤ y → (1 + e) / 2 * x + 0.6 * ((1 + e) / 2 * y) ≤ F e x y := by
    intro x y hx hy
    unfold F
    have h3 : x - y ≤ |x - y| := le_abs_self _
    have h4 := mul_le_mul_of_nonneg_left h3 he
    nlinarith [mul_nonneg he hy, mul_le_mul_of_nonneg_right he' hy]
  have hsymm : F e y x = F e x y := by unfold F; rw [abs_sub_comm]; ring
  cases b
  · have := mul_le_mul_of_nonneg_left (key h1 h2) hw
    simp only [Bool.not_false]
    linarith
  · have := mul_le_mul_of_nonneg_left (key h2 h1) hw
    rw [hsymm] at this
    simp only [Bool.not_true]
    linarith

lemma U_child_le (f : Fn L) (d : ℕ) (s : List Bool) (b : Bool) :
    wt (s.length + 1) * V f d (s ++ [b]) ≤ wt s.length * V f (d + 1) s := by
  have h1 := U_children f d s b
  have h2 := mul_nonneg (wt_pos (s.length + 1)).le (V_nonneg f d (s ++ [!b]))
  linarith

lemma below_child {s : List Bool} {t : Fin L → Bool} (h : Below s t) (hs : s.length < L) :
    ∃ b, Below (s ++ [b]) t := by
  obtain ⟨u, hu⟩ := h
  cases u with
  | nil =>
    have : (List.ofFn t).length = s.length := by rw [← hu, List.append_nil]
    rw [List.length_ofFn] at this
    omega
  | cons b u => exact ⟨b, u, by simpa using hu⟩

lemma below_child_unique {s : List Bool} {t : Fin L → Bool} {b b' : Bool} (h : Below (s ++ [b]) t)
    (h' : Below (s ++ [b']) t) : b = b' := by
  obtain ⟨u, hu⟩ := h
  obtain ⟨u', hu'⟩ := h'
  have : s ++ [b] ++ u = s ++ [b'] ++ u' := hu.trans hu'.symm
  exact (by simpa using this : b = b' ∧ u = u').1

/-- Point evaluations: `wt L · |f t| ≤ wt |s| · V_s(f)` if `t` lies below `s`. -/
lemma point_le (f : Fn L) : ∀ (d : ℕ) (s : List Bool), s.length + d = L → ∀ t, Below s t →
    wt L * |f t| ≤ wt s.length * V f d s := by
  intro d
  induction d with
  | zero =>
    intro s hs t ht
    have h1 : List.ofFn t = s := by
      refine (List.IsPrefix.eq_of_length ht ?_).symm
      rw [List.length_ofFn]; omega
    have h2 : leaf L s = t := by rw [← h1, leaf_ofFn]
    rw [V_zero_eq, h2]
    have : s.length = L := by omega
    rw [this]
  | succ d ih =>
    intro s hs t ht
    obtain ⟨b, hb⟩ := below_child ht (by omega)
    have h1 := ih (s ++ [b]) (by simp; omega) t hb
    rw [List.length_append, List.length_singleton] at h1
    exact h1.trans (U_child_le f d s b)

/-- **Lemma 1 (a), (b)** without combs: a set of at least `2^{k-1}` leaves contains `k` leaves on which
`f` has small `ℓ_1`-norm. -/
lemma exists_comb : ∀ (d : ℕ) (s : List Bool), s.length + d = L →
    ∀ (k : ℕ) (T : Finset (Fin L → Bool)), (∀ t ∈ T, Below s t) → 2 ^ k ≤ T.card →
    ∃ K ⊆ T, K.card = k + 1 ∧ ∀ f : Fn L, 0.6 * ∑ t ∈ K, wt L * |f t| ≤ wt s.length * V f d s := by
  classical
  intro d
  induction d with
  | zero =>
    intro s hs k T hT hk
    have h1 : ∀ t ∈ T, t = leaf L s := by
      intro t ht
      have h1 : List.ofFn t = s := by
        refine (List.IsPrefix.eq_of_length (hT t ht) ?_).symm
        rw [List.length_ofFn]; omega
      rw [← h1, leaf_ofFn]
    have h2 : T.card ≤ 1 := Finset.card_le_one.2 fun a ha b hb => (h1 a ha).trans (h1 b hb).symm
    have hk0 : k = 0 := by
      by_contra h
      have : 2 ^ 1 ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) (by omega)
      omega
    subst hk0
    rw [pow_zero] at hk
    refine ⟨T, subset_rfl, by omega, fun f => ?_⟩
    have h3 : ∑ t ∈ T, wt L * |f t| ≤ wt s.length * V f 0 s := by
      have h4 : ∀ t ∈ T, wt L * |f t| ≤ wt s.length * V f 0 s := fun t ht =>
        point_le f 0 s hs t (hT t ht)
      have h5 := Finset.sum_le_card_nsmul _ _ _ h4
      have h6 : T.card = 1 := by omega
      rwa [h6, one_smul] at h5
    have h4 : 0 ≤ wt s.length * V f 0 s := mul_nonneg (wt_pos _).le (V_nonneg _ _ _)
    linarith
  | succ d ih =>
    intro s hs k T hT hk
    let T' : Bool → Finset (Fin L → Bool) := fun b => T.filter fun t => Below (s ++ [b]) t
    have hT'b : ∀ b, ∀ t ∈ T' b, Below (s ++ [b]) t := fun b t ht => (Finset.mem_filter.1 ht).2
    have hT's : ∀ b, T' b ⊆ T := fun b => Finset.filter_subset _ _
    have hlen : ∀ b : Bool, (s ++ [b]).length = s.length + 1 := fun b => by simp
    have hcard : T.card ≤ (T' false).card + (T' true).card := by
      have : T ⊆ T' false ∪ T' true := by
        intro t ht
        obtain ⟨b, hb⟩ := below_child (hT t ht) (by omega)
        cases b
        · exact Finset.mem_union_left _ (Finset.mem_filter.2 ⟨ht, hb⟩)
        · exact Finset.mem_union_right _ (Finset.mem_filter.2 ⟨ht, hb⟩)
      exact (Finset.card_le_card this).trans (Finset.card_union_le _ _)
    -- either one child contains `2^k` leaves, or `k ≥ 1`, both contain leaves and one contains
    -- `2^{k-1}` of them
    have hcases : (∃ b, 2 ^ k ≤ (T' b).card) ∨
        (∃ b, 1 ≤ k ∧ 2 ^ (k - 1) ≤ (T' b).card ∧ (T' (!b)).Nonempty) := by
      by_cases h : ∃ b, 2 ^ k ≤ (T' b).card
      · exact Or.inl h
      · right
        push Not at h
        have h0 := h false
        have h1 := h true
        have hk1 : 1 ≤ k := by
          by_contra hk0
          have : k = 0 := by omega
          subst this
          simp at h0 h1 hk
          rw [h0, h1] at hcard
          simp at hcard
          rw [hcard] at hk
          simp at hk
        have hk2 : 2 ^ k = 2 * 2 ^ (k - 1) := by
          rw [← pow_succ']; congr 1; omega
        rcases le_total (T' false).card (T' true).card with h2 | h2
        · refine ⟨true, hk1, by omega, ?_⟩
          rw [Bool.not_true, ← Finset.card_pos]; omega
        · refine ⟨false, hk1, by omega, ?_⟩
          rw [Bool.not_false, ← Finset.card_pos]; omega
    rcases hcases with ⟨b, hb⟩ | ⟨b, hk1, hb, ⟨t₀, ht₀⟩⟩
    · obtain ⟨K, hK, hKc, hKf⟩ := ih (s ++ [b]) (by rw [hlen]; omega) k (T' b) (hT'b b) hb
      refine ⟨K, hK.trans (hT's b), hKc, fun f => (hKf f).trans ?_⟩
      rw [hlen]; exact U_child_le f d s b
    · obtain ⟨K, hK, hKc, hKf⟩ := ih (s ++ [b]) (by rw [hlen]; omega) (k - 1) (T' b) (hT'b b) hb
      have hnot : t₀ ∉ K := fun h => by
        have := below_child_unique (hT'b b _ (hK h)) (hT'b (!b) _ ht₀)
        cases b <;> simp at this
      refine ⟨insert t₀ K, ?_, ?_, fun f => ?_⟩
      · exact Finset.insert_subset (hT's _ ht₀) (hK.trans (hT's b))
      · rw [Finset.card_insert_of_notMem hnot, hKc]; omega
      · rw [Finset.sum_insert hnot]
        have h1 := hKf f
        have h2 := point_le f d (s ++ [!b]) (by rw [hlen]; omega) t₀ (hT'b (!b) _ ht₀)
        rw [hlen] at h1 h2
        have h3 := U_children f d s b
        linarith

/-- **Lemma 1 (c)**: sums of normalized point evaluations at different leaves. -/
lemma sum_leaves_le (k : ℕ) (f : Fn L) : ∀ (n : ℕ) (T : Finset (Fin L → Bool)), T.card = n →
    ∑ t ∈ T, wt L * |f t| ≤ (2 * (n : ℝ) / (k + 1) + 2 ^ k) * V f L [] := by
  classical
  have hV := V_nonneg f L []
  have hpt : ∀ t, wt L * |f t| ≤ V f L [] := fun t => by
    have := point_le f L [] (by simp) t (below_nil t)
    rwa [List.length_nil, wt_zero, one_mul] at this
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro T hT
    by_cases h : 2 ^ k ≤ T.card
    · obtain ⟨K, hK, hKc, hKf⟩ := exists_comb L [] (by simp) k T (fun t _ => below_nil t) h
      have h1 := hKf f
      rw [List.length_nil, wt_zero, one_mul] at h1
      have hcard : (T \ K).card = n - (k + 1) := by rw [Finset.card_sdiff_of_subset hK, hT, hKc]
      have hle : k + 1 ≤ n := by rw [← hKc, ← hT]; exact Finset.card_le_card hK
      have h2 := ih (n - (k + 1)) (by omega) (T \ K) hcard
      rw [← Finset.sum_sdiff hK]
      have h3 : ((n - (k + 1) : ℕ) : ℝ) = n - (k + 1) := by push_cast [Nat.cast_sub hle]; ring
      rw [h3] at h2
      have h4 : 2 * ((n : ℝ) - (k + 1)) / (k + 1) = 2 * n / (k + 1) - 2 := by
        field_simp
      rw [h4] at h2
      linarith
    · push Not at h
      have h1 := Finset.sum_le_card_nsmul T _ _ fun t _ => hpt t
      rw [nsmul_eq_mul] at h1
      have h2 : (T.card : ℝ) ≤ 2 ^ k := by exact_mod_cast h.le
      have h3 : 0 ≤ 2 * (n : ℝ) / (k + 1) := by positivity
      refine h1.trans (mul_le_mul_of_nonneg_right (by linarith) hV)

/-! ### Atoms -/

/-- `1_{t}`. -/
def atom (t : Fin L → Bool) : Fn L := fun t' => if t' = t then 1 else 0

lemma V_atom_eq_zero {t : Fin L → Bool} {d : ℕ} {s : List Bool} (hs : s.length + d = L)
    (h : ¬ Below s t) : V (atom t) d s = 0 := by
  rw [← V_zero (L := L) d s]
  refine V_congr hs fun t' ht' => ?_
  have : t' ≠ t := fun h' => h (h' ▸ ht')
  simp [atom, this]

/-- (1.3) -/
lemma V_atom_le (t : Fin L → Bool) : ∀ (d : ℕ) (s : List Bool), s.length + d = L →
    V (atom t) d s ≤ wt L / wt s.length := by
  intro d
  induction d with
  | zero =>
    intro s hs
    have : s.length = L := by omega
    rw [this, div_self (wt_pos L).ne', V_zero_eq]
    unfold atom
    split_ifs <;> simp
  | succ d ih =>
    intro s hs
    have hlen : ∀ b : Bool, (s ++ [b]).length = s.length + 1 := fun b => by simp
    have hpos : 0 ≤ wt L / wt s.length := (div_pos (wt_pos _) (wt_pos _)).le
    have he := η_nonneg (s.length + 1)
    -- the bound for one child
    have key : ∀ b : Bool, (1 + η (s.length + 1)) / 2 * V (atom t) d (s ++ [b])
        ≤ wt L / wt s.length := by
      intro b
      have h1 := ih (s ++ [b]) (by rw [hlen]; omega)
      rw [hlen, wt_succ] at h1
      have h2 := mul_le_mul_of_nonneg_left h1 (by linarith : 0 ≤ (1 + η (s.length + 1)) / 2)
      refine h2.trans (le_of_eq ?_)
      have := (wt_pos s.length).ne'
      field_simp
    have hzero : ∀ b : Bool, ¬ Below (s ++ [b]) t → V (atom t) d (s ++ [b]) = 0 := fun b hb =>
      V_atom_eq_zero (by rw [hlen]; omega) hb
    rw [V_succ]
    by_cases h0 : Below (s ++ [false]) t
    · have h1 : ¬ Below (s ++ [true]) t := fun h => by
        have := below_child_unique h0 h
        simp at this
      rw [hzero true h1]
      have h2 := V_nonneg (atom t) d (s ++ [false])
      have h3 := key false
      unfold F
      rw [sub_zero, add_zero, abs_of_nonneg h2]
      linarith
    · rw [hzero false h0]
      have h2 := V_nonneg (atom t) d (s ++ [true])
      have h3 := key true
      unfold F
      rw [zero_sub, zero_add, abs_neg, abs_of_nonneg h2]
      linarith

/-- The normalized atom `y_t`. -/
noncomputable def yat (t : Fin L → Bool) : X L := (wt L)⁻¹ • (atom t : X L)

lemma yat_apply (t t' : Fin L → Bool) : yat t t' = (wt L)⁻¹ * (if t' = t then 1 else 0) := rfl

lemma V_yat (t : Fin L → Bool) (d : ℕ) (s : List Bool) :
    V (yat t : Fn L) d s = (wt L)⁻¹ * V (atom t) d s := by
  have := V_smul (wt L)⁻¹ (atom t) d s
  rw [abs_of_pos (inv_pos.2 (wt_pos L))] at this
  exact this

lemma V_yat_le (t : Fin L → Bool) {d : ℕ} {s : List Bool} (hs : s.length + d = L) :
    V (yat t : Fn L) d s ≤ (wt s.length)⁻¹ := by
  rw [V_yat, inv_mul_le_iff₀ (wt_pos L)]
  exact V_atom_le t d s hs

lemma norm_yat_le (t : Fin L → Bool) : ‖yat t‖ ≤ 1 := by
  have := V_yat_le t (d := L) (s := []) (by simp)
  rw [List.length_nil, wt_zero, inv_one] at this
  exact this

open scoped Classical in
/-- The norm of a sum of normalized atoms is controlled by the numbers of leaves below the nodes of
level `m`. -/
lemma norm_sum_yat_le (m : ℕ) (hm : m ≤ L) (A : Finset ℕ) (t : ℕ → Fin L → Bool) {B : ℝ}
    (hB : ∀ s : List Bool, s.length = m → ∑ i ∈ A, (if Below s (t i) then (1 : ℝ) else 0) ≤ B)
    (hB0 : 0 ≤ B) : ‖∑ i ∈ A, yat (t i)‖ ≤ (wt m)⁻¹ * B := by
  have hw := (inv_pos.2 (wt_pos m)).le
  have key : ∀ s : List Bool, s.length = m →
      V (∑ i ∈ A, yat (t i) : X L) (L - m) s ≤ V (0 : Fn L) (L - m) s
        + ((wt m)⁻¹ * B) * V (fun _ => 1 : Fn L) (L - m) s := by
    intro s hs
    rw [V_zero, V_one, zero_add, mul_one]
    refine (V_sum_le A (fun i => yat (t i)) (L - m) s).trans ?_
    calc ∑ i ∈ A, V (yat (t i) : Fn L) (L - m) s
        ≤ ∑ i ∈ A, (wt m)⁻¹ * (if Below s (t i) then (1 : ℝ) else 0) := by
          refine Finset.sum_le_sum fun i _ => ?_
          split_ifs with h
          · rw [mul_one, ← hs]; exact V_yat_le _ (by omega)
          · rw [V_yat, V_atom_eq_zero (by omega) h, mul_zero, mul_zero]
      _ = (wt m)⁻¹ * ∑ i ∈ A, (if Below s (t i) then (1 : ℝ) else 0) := by rw [Finset.mul_sum]
      _ ≤ _ := mul_le_mul_of_nonneg_left (hB s hs) hw
  have h1 := norm_level (f := ∑ i ∈ A, yat (t i)) (g := (0 : X L)) (h := X.one L)
    (mul_nonneg hw hB0) hm key
  rwa [norm_zero, zero_add, X.norm_one, mul_one] at h1

/-! ### Random leaves -/

/-- The probability space: digit `k < N` of the leaf number `i < N`. -/
abbrev Om (N : ℕ) := Fin N → Fin N → Bool

/-- The leaf number `i`: the first `N` digits are random, the next `N` digits mark the number `i`
(so different `i` give different leaves), the other digits are `0`. -/
def tt (L N : ℕ) (ω : Om N) (i : ℕ) : Fin L → Bool := fun k =>
  if h : (k : ℕ) < N ∧ i < N then ω ⟨k, h.1⟩ ⟨i, h.2⟩ else decide ((k : ℕ) = N + i)

lemma tt_injOn {N : ℕ} (hL : 2 * N ≤ L) (ω : Om N) {i j : ℕ} (hi : i < N)
    (h : tt L N ω i = tt L N ω j) : i = j := by
  have h1 := congrFun h ⟨N + i, by omega⟩
  unfold tt at h1
  simp only at h1
  rw [dite_eq_right (by omega), dite_eq_right (by omega)] at h1
  simpa using h1

/-- The first `m` digits of the leaf number `i`. -/
def pat {N : ℕ} (m : ℕ) (hm : m ≤ N) (ω : Om N) (i : ℕ) : Fin m → Bool := fun k =>
  if h : i < N then ω ⟨k, k.2.trans_le hm⟩ ⟨i, h⟩ else false

lemma leaf_eq_pat {N m : ℕ} (hm : m ≤ N) (hL : 2 * N ≤ L) (ω : Om N) {i : ℕ} (hi : i < N)
    {s : List Bool} (hs : s.length = m) (h : Below s (tt L N ω i)) : pat m hm ω i = leaf m s := by
  funext k
  have hk := k.2
  have h1 : s = (List.ofFn (tt L N ω i)).take m := by
    rw [← hs]; exact List.prefix_iff_eq_take.1 h
  have hkL : (k : ℕ) < L := by omega
  have h2 : leaf m s k = tt L N ω i ⟨k, hkL⟩ := by
    have h3 : s.getD k false = ((List.ofFn (tt L N ω i)).take m).getD k false :=
      congrArg (fun l => List.getD l (k : ℕ) false) h1
    refine h3.trans ?_
    rw [List.getD_eq_getElem?_getD, List.getElem?_take_of_lt hk, List.getElem?_ofFn,
      dite_eq_left hkL]
    rfl
  rw [h2]
  unfold pat tt
  simp only
  rw [dite_eq_left hi, dite_eq_left ⟨by omega, hi⟩]

/-- Counting: every number of leaves below a node of level `m` is controlled by the number of
collisions on the first `m` digits. -/
lemma count_le (m : ℕ) (A : Finset ℕ) (hA : A.Nonempty) (p : ℕ → Fin m → Bool) (q : Fin m → Bool) :
    ∑ i ∈ A, (if p i = q then (1 : ℝ) else 0) ≤ 2 * A.card / 2 ^ m + 2 ^ m / (4 * A.card) *
      (∑ i ∈ A, ∑ j ∈ A, (if p i = p j then (1 : ℝ) else 0) - (A.card : ℝ) ^ 2 / 2 ^ m) := by
  classical
  set n : ℝ := (A.card : ℝ) with hn
  have hn0 : 0 < n := by rw [hn]; exact_mod_cast hA.card_pos
  set M : ℝ := 2 ^ m with hM
  have hM0 : 0 < M := by positivity
  let x : (Fin m → Bool) → ℝ := fun q => ∑ i ∈ A, (if p i = q then (1 : ℝ) else 0)
  have h1 : ∑ q, x q = n := by
    simp only [x]
    rw [Finset.sum_comm]
    simp [hn]
  have h2 : ∑ q, x q ^ 2 = ∑ i ∈ A, ∑ j ∈ A, (if p i = p j then (1 : ℝ) else 0) := by
    simp only [x, sq, Finset.sum_mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp [eq_comm]
  have hcard : (Finset.univ : Finset (Fin m → Bool)).card = 2 ^ m := by simp
  have h3 : ∑ q, (x q - n / M) ^ 2 = ∑ q, x q ^ 2 - n ^ 2 / M := by
    have h4 : ∀ q, (x q - n / M) ^ 2 = x q ^ 2 - 2 * (n / M) * x q + (n / M) ^ 2 := fun q => by ring
    simp_rw [h4]
    rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, h1, Finset.sum_const,
      hcard, nsmul_eq_mul]
    push_cast
    rw [← hM]
    field_simp
    ring
  have h4 : (x q - n / M) ^ 2 ≤ ∑ q, (x q - n / M) ^ 2 :=
    Finset.single_le_sum (f := fun q => (x q - n / M) ^ 2) (fun q _ => sq_nonneg _) (Finset.mem_univ q)
  rw [h3, h2] at h4
  have h5 : x q ≤ 2 * n / M + M / (4 * n) * (x q - n / M) ^ 2 := by
    have h6 : 0 ≤ M / (4 * n) * (x q - n / M - 2 * (n / M)) ^ 2 := by positivity
    have h7 : M / (4 * n) * (x q - n / M - 2 * (n / M)) ^ 2
        = M / (4 * n) * (x q - n / M) ^ 2 - (x q - n / M) + n / M := by
      field_simp; ring
    have h8 : 2 * n / M = 2 * (n / M) := by ring
    rw [h7] at h6
    rw [h8]
    linarith
  exact h5.trans (add_le_add le_rfl (mul_le_mul_of_nonneg_left h4 (by positivity)))

/-- Changing one digit of one leaf. -/
def flip {N : ℕ} (k₀ i₀ : Fin N) (ω : Om N) : Om N := fun k i =>
  if k = k₀ ∧ i = i₀ then !(ω k i) else ω k i

lemma flip_flip {N : ℕ} (k₀ i₀ : Fin N) (ω : Om N) : flip k₀ i₀ (flip k₀ i₀ ω) = ω := by
  funext k i
  unfold flip
  split_ifs <;> simp

/-- For `i ≠ j` the first `m` digits of the leaves `i` and `j` agree with probability `2^{-m}`. -/
lemma sum_agree {N : ℕ} {i j : Fin N} (hij : i ≠ j) : ∀ m : ℕ, m ≤ N →
    ∑ ω : Om N, (if ∀ k : Fin N, (k : ℕ) < m → ω k i = ω k j then (1 : ℝ) else 0)
      = Fintype.card (Om N) / 2 ^ m := by
  classical
  intro m
  induction m with
  | zero => intro _; simp
  | succ m ih =>
    intro hm
    have ih' := ih (by omega)
    set k₀ : Fin N := ⟨m, by omega⟩ with hk₀
    let P : Om N → Prop := fun ω => ∀ k : Fin N, (k : ℕ) < m → ω k i = ω k j
    have hsplit : ∀ ω : Om N, (∀ k : Fin N, (k : ℕ) < m + 1 → ω k i = ω k j) ↔
        (P ω ∧ ω k₀ i = ω k₀ j) := by
      intro ω
      constructor
      · intro h
        exact ⟨fun k hk => h k (by omega), h k₀ (by simp [hk₀])⟩
      · rintro ⟨h1, h2⟩ k hk
        rcases Nat.lt_succ_iff_lt_or_eq.1 hk with h | h
        · exact h1 k h
        · have : k = k₀ := Fin.ext h
          rw [this]; exact h2
    have hflipP : ∀ ω, P (flip k₀ i ω) ↔ P ω := by
      intro ω
      refine forall_congr' fun k => imp_congr_right fun hk => ?_
      have : k ≠ k₀ := fun h => by rw [h] at hk; simp [hk₀] at hk
      unfold flip
      simp [this]
    have hflipE : ∀ ω : Om N, (flip k₀ i ω k₀ i = flip k₀ i ω k₀ j) ↔ ¬ (ω k₀ i = ω k₀ j) := by
      intro ω
      unfold flip
      have : ¬ (k₀ = k₀ ∧ j = i) := fun h => hij h.2.symm
      rw [ite_eq_left ⟨rfl, rfl⟩, ite_eq_right this]
      cases ω k₀ i <;> cases ω k₀ j <;> simp
    let e : Om N ≃ Om N := ⟨flip k₀ i, flip k₀ i, flip_flip _ _, flip_flip _ _⟩
    have h1 : ∑ ω : Om N, (if P ω ∧ ω k₀ i = ω k₀ j then (1 : ℝ) else 0)
        = ∑ ω : Om N, (if P ω ∧ ¬ (ω k₀ i = ω k₀ j) then (1 : ℝ) else 0) := by
      rw [← Equiv.sum_comp e]
      refine Finset.sum_congr rfl fun ω _ => ?_
      have : (P (e ω) ∧ e ω k₀ i = e ω k₀ j) ↔ (P ω ∧ ¬ (ω k₀ i = ω k₀ j)) :=
        and_congr (hflipP ω) (hflipE ω)
      simp only [this]
    have h2 : ∑ ω : Om N, (if P ω ∧ ω k₀ i = ω k₀ j then (1 : ℝ) else 0)
        + ∑ ω : Om N, (if P ω ∧ ¬ (ω k₀ i = ω k₀ j) then (1 : ℝ) else 0)
        = ∑ ω : Om N, (if P ω then (1 : ℝ) else 0) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun ω _ => ?_
      by_cases hP : P ω <;> by_cases hE : ω k₀ i = ω k₀ j <;> simp [hP, hE]
    have h3 : ∑ ω : Om N, (if P ω then (1 : ℝ) else 0) = Fintype.card (Om N) / 2 ^ m := ih'
    simp only [hsplit]
    rw [pow_succ, ← div_div]
    linarith

/-- The mean number of collisions. -/
lemma sum_collisions {N m : ℕ} (hm : m ≤ N) (A : Finset ℕ) (hA : ∀ i ∈ A, i < N) :
    ∑ ω : Om N, ∑ i ∈ A, ∑ j ∈ A, (if pat m hm ω i = pat m hm ω j then (1 : ℝ) else 0)
      ≤ Fintype.card (Om N) * (A.card + (A.card : ℝ) ^ 2 / 2 ^ m) := by
  classical
  rw [Finset.sum_comm]
  have h1 : ∀ i ∈ A, ∑ ω : Om N, ∑ j ∈ A, (if pat m hm ω i = pat m hm ω j then (1 : ℝ) else 0)
      ≤ Fintype.card (Om N) * (1 + A.card / 2 ^ m) := by
    intro i hi
    rw [Finset.sum_comm]
    have h2 : ∀ j ∈ A, ∑ ω : Om N, (if pat m hm ω i = pat m hm ω j then (1 : ℝ) else 0)
        ≤ (if i = j then (Fintype.card (Om N) : ℝ) else 0) + Fintype.card (Om N) / 2 ^ m := by
      intro j hj
      split_ifs with hij
      · subst hij
        have : (0 : ℝ) ≤ Fintype.card (Om N) / 2 ^ m := by positivity
        simp only [ite_true, Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one]
        linarith
      · rw [zero_add]
        have hij' : (⟨i, hA i hi⟩ : Fin N) ≠ ⟨j, hA j hj⟩ := fun h => hij (by simpa using h)
        rw [← sum_agree hij' m hm]
        refine Finset.sum_le_sum fun ω _ => ?_
        by_cases h : pat m hm ω i = pat m hm ω j
        · have h3 : ∀ k : Fin N, (k : ℕ) < m → ω k ⟨i, hA i hi⟩ = ω k ⟨j, hA j hj⟩ := by
            intro k hk
            have h4 := congrFun h ⟨k, hk⟩
            unfold pat at h4
            rwa [dite_eq_left (hA i hi), dite_eq_left (hA j hj)] at h4
          rw [ite_eq_left h, ite_eq_left h3]
        · rw [ite_eq_right h]
          split_ifs <;> norm_num
    refine (Finset.sum_le_sum h2).trans (le_of_eq ?_)
    rw [Finset.sum_add_distrib, Finset.sum_ite_eq, ite_eq_left hi, Finset.sum_const, nsmul_eq_mul]
    ring
  refine (Finset.sum_le_card_nsmul _ _ _ h1).trans (le_of_eq ?_)
  rw [nsmul_eq_mul]
  ring

/-- **Lemma 2.** The mean of the norm of the sum of the normalized atoms at the random leaves `i ∈ A` is
at most `(2 |A| + 4^m) / Π_m`. The tree may depend on `ω`. -/
lemma sum_atoms_le {N m : ℕ} (hm : m ≤ N) (A : Finset ℕ) (hA : ∀ i ∈ A, i < N)
    (l : Om N → ℕ) (hl : ∀ ω, 2 * N ≤ l ω) :
    ∑ ω : Om N, ‖∑ i ∈ A, yat (tt (l ω) N ω i)‖
      ≤ Fintype.card (Om N) * ((2 * A.card + 4 ^ m) / Pr m) := by
  classical
  have hPr := Pr_pos m
  rcases A.eq_empty_or_nonempty with h0 | hne
  · subst h0
    simp only [Finset.sum_empty, norm_zero, Finset.sum_const_zero]
    positivity
  set n : ℝ := (A.card : ℝ) with hn
  have hn0 : 0 < n := by rw [hn]; exact_mod_cast hne.card_pos
  let Col : Om N → ℝ := fun ω =>
    ∑ i ∈ A, ∑ j ∈ A, (if pat m hm ω i = pat m hm ω j then (1 : ℝ) else 0)
  let B : Om N → ℝ := fun ω => 2 * n / 2 ^ m + 2 ^ m / (4 * n) * (Col ω - n ^ 2 / 2 ^ m)
  have hcount : ∀ ω (q : Fin m → Bool), ∑ i ∈ A, (if pat m hm ω i = q then (1 : ℝ) else 0) ≤ B ω :=
    fun ω q => count_le m A hne (pat m hm ω) q
  have hB0 : ∀ ω, 0 ≤ B ω := fun ω =>
    le_trans (Finset.sum_nonneg fun i _ => by split_ifs <;> norm_num) (hcount ω fun _ => false)
  have h1 : ∀ ω, ‖∑ i ∈ A, yat (tt (l ω) N ω i)‖ ≤ (wt m)⁻¹ * B ω := by
    intro ω
    refine norm_sum_yat_le m (by have := hl ω; omega) A _ (fun s hs => ?_) (hB0 ω)
    refine le_trans (Finset.sum_le_sum fun i hi => ?_) (hcount ω (leaf m s))
    by_cases h : Below s (tt (l ω) N ω i)
    · rw [ite_eq_left h, ite_eq_left (leaf_eq_pat hm (hl ω) ω (hA i hi) hs h)]
    · rw [ite_eq_right h]
      split_ifs <;> norm_num
  refine (Finset.sum_le_sum fun ω _ => h1 ω).trans ?_
  rw [← Finset.mul_sum]
  have h2 : ∑ ω, B ω ≤ Fintype.card (Om N) * (2 * n / 2 ^ m + 2 ^ m / 4) := by
    have h3 := sum_collisions hm A hA
    simp only [B]
    rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_sub_distrib, Finset.sum_const,
      Finset.sum_const, Finset.card_univ, nsmul_eq_mul, nsmul_eq_mul]
    have h4 : 2 ^ m / (4 * n) * (∑ ω, Col ω - Fintype.card (Om N) * (n ^ 2 / 2 ^ m))
        ≤ 2 ^ m / (4 * n) * (Fintype.card (Om N) * n) := by
      refine mul_le_mul_of_nonneg_left ?_ (by positivity)
      have : ∑ ω, Col ω ≤ Fintype.card (Om N) * (n + n ^ 2 / 2 ^ m) := h3
      linarith
    have h5 : 2 ^ m / (4 * n) * (Fintype.card (Om N) * n) = Fintype.card (Om N) * (2 ^ m / 4) := by
      field_simp
    rw [h5] at h4
    linarith
  refine (mul_le_mul_of_nonneg_left h2 (inv_pos.2 (wt_pos m)).le).trans ?_
  have h3 : (wt m)⁻¹ = 2 ^ m / Pr m := by unfold wt; rw [inv_div]
  rw [h3]
  have h4 : (4 : ℝ) ^ m = 2 ^ m * 2 ^ m := by rw [← mul_pow]; norm_num
  have h5 : 2 ^ m / Pr m * (Fintype.card (Om N) * (2 * n / 2 ^ m + 2 ^ m / 4))
      = Fintype.card (Om N) * ((2 * n + 4 ^ m / 4) / Pr m) := by
    rw [h4]; field_simp
  rw [h5]
  refine mul_le_mul_of_nonneg_left ?_ (by positivity)
  refine div_le_div_of_nonneg_right ?_ hPr.le
  have : (0 : ℝ) < 4 ^ m := by positivity
  linarith

/-! ### The normalized point evaluations -/

/-- The functional `f ↦ wt L · f(t)`. -/
noncomputable def wev (t : Fin L → Bool) : X L →L[ℝ] ℝ :=
  LinearMap.mkContinuous
    { toFun := fun f => wt L * f t
      map_add' := fun f g => by rw [X.add_apply, mul_add]
      map_smul' := fun c f => by
        rw [X.smul_apply, RingHom.id_apply, smul_eq_mul]; ring } 1 fun f => by
    have h1 := point_le f L [] (by simp) t (below_nil t)
    rw [List.length_nil, wt_zero, one_mul] at h1
    rw [one_mul, Real.norm_eq_abs]
    change |wt L * f t| ≤ V f L []
    rwa [abs_mul, abs_of_pos (wt_pos L)]

lemma wev_apply (t : Fin L → Bool) (f : X L) : wev t f = wt L * f t := rfl

lemma norm_wev_le (t : Fin L → Bool) : ‖wev t‖ ≤ 1 := LinearMap.mkContinuous_norm_le _ zero_le_one _

lemma wev_yat (t : Fin L → Bool) : wev t (yat t) = 1 := by
  rw [wev_apply, yat_apply, ite_eq_left rfl, mul_one, mul_inv_cancel₀ (wt_pos L).ne']

/-! ### The index set -/

/-- All pairs `(N, ω)`. -/
abbrev Idx := Σ N : ℕ, Om N

/-- An injective map from the pairs `(N, ω)` into `ℕ` with `2 N ≤ ix (N, ω)`. -/
def ix (p : Idx) : ℕ := Nat.pair (2 * p.1) (Encodable.encode p)

lemma ix_injective : Function.Injective ix := fun _ _ h =>
  Encodable.encode_injective (Nat.pair_eq_pair.1 h).2

lemma le_ix (p : Idx) : 2 * p.1 ≤ ix p := Nat.left_le_pair _ _

/-- A left inverse of `ix`. -/
noncomputable def dec (n : ℕ) : Idx := Function.invFun ix n

lemma dec_ix (p : Idx) : dec (ix p) = p := Function.leftInverse_invFun ix_injective p

/-! ### The sequence in the sum of the duals -/

/-- The sum of the duals. -/
noncomputable abbrev WW := lp (fun n : ℕ => (X (n + 1) →L[ℝ] ℝ)) ∞

/-- The coordinates of the element `u i`: at the index `n = ix (N, ω)` with `i < N` it is the normalized
evaluation at the leaf number `i` of `ω`. -/
noncomputable def uc (i n : ℕ) : X (n + 1) →L[ℝ] ℝ :=
  if i < (dec n).1 ∧ 2 * (dec n).1 ≤ n + 1 then wev (tt (n + 1) (dec n).1 (dec n).2 i) else 0

lemma norm_uc_le (i n : ℕ) : ‖uc i n‖ ≤ 1 := by
  unfold uc
  split_ifs
  · exact norm_wev_le _
  · rw [norm_zero]; exact zero_le_one

/-- The weakly null sequence in the sum of the duals. -/
noncomputable def u (i : ℕ) : WW := mkLp (uc i) 1 (norm_uc_le i)

lemma u_apply (i n : ℕ) : u i n = uc i n := rfl

lemma norm_sum_u_le (k : ℕ) (A : Finset ℕ) :
    ‖∑ i ∈ A, u i‖ ≤ 2 * (A.card : ℝ) / (k + 1) + 2 ^ k := by
  classical
  have hC : (0 : ℝ) ≤ 2 * (A.card : ℝ) / (k + 1) + 2 ^ k := by positivity
  refine lp.norm_le_of_forall_le hC fun n => ?_
  have h0 : (∑ i ∈ A, u i : WW) n = ∑ i ∈ A, uc i n := by
    rw [lp.coeFn_sum, Finset.sum_apply]
    rfl
  rw [h0]
  refine ContinuousLinearMap.opNorm_le_bound _ hC fun f => ?_
  rw [sum_apply]
  by_cases hN : 2 * (dec n).1 ≤ n + 1
  · let A' := A.filter fun i => i < (dec n).1
    let t : ℕ → Fin (n + 1) → Bool := tt (n + 1) (dec n).1 (dec n).2
    have hinj : Set.InjOn t A' := fun i hi j _ h =>
      tt_injOn hN (dec n).2 (Finset.mem_filter.1 hi).2 h
    have h1 : ∑ i ∈ A, uc i n f = ∑ i ∈ A', wt (n + 1) * f (t i) := by
      rw [Finset.sum_filter]
      refine Finset.sum_congr rfl fun i _ => ?_
      unfold uc
      by_cases hi : i < (dec n).1
      · rw [ite_eq_left ⟨hi, hN⟩, ite_eq_left hi]; rfl
      · rw [ite_eq_right (fun h => hi h.1), ite_eq_right hi]; rfl
    have h2 := sum_leaves_le k (f : Fn (n + 1)) _ (A'.image t) rfl
    rw [Finset.sum_image hinj, Finset.card_image_of_injOn hinj] at h2
    have h3 : (A'.card : ℝ) ≤ A.card := by exact_mod_cast Finset.card_filter_le _ _
    rw [h1, Real.norm_eq_abs]
    calc |∑ i ∈ A', wt (n + 1) * f (t i)| ≤ ∑ i ∈ A', |wt (n + 1) * f (t i)| :=
          Finset.abs_sum_le_sum_abs _ _
      _ = ∑ i ∈ A', wt (n + 1) * |f (t i)| := by
          refine Finset.sum_congr rfl fun i _ => ?_
          rw [abs_mul, abs_of_pos (wt_pos _)]
      _ ≤ (2 * (A'.card : ℝ) / (k + 1) + 2 ^ k) * ‖f‖ := h2
      _ ≤ _ := by
          refine mul_le_mul_of_nonneg_right (add_le_add ?_ le_rfl) (norm_nonneg f)
          refine div_le_div_of_nonneg_right ?_ (by positivity)
          linarith
  · have h1 : ∑ i ∈ A, uc i n f = 0 := by
      refine Finset.sum_eq_zero fun i _ => ?_
      unfold uc
      rw [ite_eq_right (fun h => hN h.2)]; rfl
    rw [h1, norm_zero]
    exact mul_nonneg hC (norm_nonneg f)

lemma weaklyNull_u : WeaklyNull u := by
  refine weaklyNull_of_avg fun δ hδ => ?_
  obtain ⟨k, hk⟩ := exists_nat_gt (4 / δ)
  obtain ⟨n₀, hn₀⟩ := exists_nat_gt (2 ^ k * 2 / δ)
  refine ⟨n₀, fun A hA => (norm_sum_u_le k A).trans ?_⟩
  have hk0 : (0 : ℝ) < k + 1 := by positivity
  have h1 : 2 * (A.card : ℝ) / (k + 1) ≤ δ / 2 * A.card := by
    rw [div_le_iff₀ hk0]
    have h2 : 4 < k * δ := (div_lt_iff₀ hδ).1 hk
    have h3 : 0 ≤ (A.card : ℝ) := Nat.cast_nonneg _
    have h4 : 4 * (A.card : ℝ) ≤ (k + 1) * δ * A.card :=
      mul_le_mul_of_nonneg_right (by linarith) h3
    linarith
  have h2 : (2 : ℝ) ^ k ≤ δ / 2 * A.card := by
    have h3 : 2 ^ k * 2 < n₀ * δ := (div_lt_iff₀ hδ).1 hn₀
    have h4 : (n₀ : ℝ) * δ ≤ A.card * δ := mul_le_mul_of_nonneg_right (by exact_mod_cast hA) hδ.le
    linarith
  linarith

/-! ### The functionals -/

/-- `z ↦ z_n(y)`. -/
noncomputable def cev (n : ℕ) (y : X (n + 1)) : WW →L[ℝ] ℝ :=
  LinearMap.mkContinuous
    { toFun := fun z => z n y
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl } ‖y‖ fun z => by
    change ‖z n y‖ ≤ ‖y‖ * ‖z‖
    refine ((z n).le_opNorm y).trans ?_
    rw [mul_comm]
    exact mul_le_mul_of_nonneg_left (norm_coord_le z n) (norm_nonneg y)

lemma cev_apply (n : ℕ) (y : X (n + 1)) (z : WW) : cev n y z = z n y := rfl

lemma norm_cev_le (n : ℕ) (y : X (n + 1)) : ‖cev n y‖ ≤ ‖y‖ :=
  LinearMap.mkContinuous_norm_le _ (norm_nonneg _) _

/-- `E_ω z_{(N, ω)}(y_{t_i(ω)})`. -/
noncomputable def TT (i N : ℕ) : WW →L[ℝ] ℝ :=
  (Fintype.card (Om N) : ℝ)⁻¹ • ∑ ω : Om N, cev (ix ⟨N, ω⟩) (yat (tt (ix ⟨N, ω⟩ + 1) N ω i))

lemma TT_apply (i N : ℕ) (z : WW) : TT i N z = (Fintype.card (Om N) : ℝ)⁻¹ *
    ∑ ω : Om N, z (ix ⟨N, ω⟩) (yat (tt (ix ⟨N, ω⟩ + 1) N ω i)) := by
  unfold TT
  rw [smul_apply, sum_apply, smul_eq_mul]
  rfl

lemma card_Om_pos (N : ℕ) : (0 : ℝ) < Fintype.card (Om N) := by exact_mod_cast Fintype.card_pos

lemma norm_TT_le (i N : ℕ) : ‖TT i N‖ ≤ 1 := by
  have hc := card_Om_pos N
  refine ContinuousLinearMap.opNorm_le_bound _ zero_le_one fun z => ?_
  rw [TT_apply, Real.norm_eq_abs, abs_mul, abs_of_pos (inv_pos.2 hc), inv_mul_le_iff₀ hc, one_mul]
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  have h2 : ∀ ω ∈ (Finset.univ : Finset (Om N)),
      |z (ix ⟨N, ω⟩) (yat (tt (ix ⟨N, ω⟩ + 1) N ω i))| ≤ ‖z‖ := fun ω _ => by
    refine ((z (ix ⟨N, ω⟩)).le_opNorm _).trans ?_
    refine (mul_le_mul (norm_coord_le z _) (norm_yat_le _) (norm_nonneg _) (norm_nonneg _)).trans ?_
    rw [mul_one]
  refine (Finset.sum_le_card_nsmul _ _ _ h2).trans (le_of_eq ?_)
  rw [nsmul_eq_mul, Finset.card_univ]

lemma TT_u {i N : ℕ} (h : i < N) : TT i N (u i) = 1 := by
  have hc := card_Om_pos N
  rw [TT_apply]
  have h1 : ∀ ω : Om N, u i (ix ⟨N, ω⟩) (yat (tt (ix ⟨N, ω⟩ + 1) N ω i)) = 1 := by
    intro ω
    have h2 : uc i (ix ⟨N, ω⟩) = wev (tt (ix ⟨N, ω⟩ + 1) N ω i) := by
      unfold uc
      rw [dec_ix]
      exact ite_eq_left ⟨h, (le_ix ⟨N, ω⟩).trans (Nat.le_succ _)⟩
    rw [u_apply, h2, wev_yat]
  rw [Finset.sum_congr rfl fun ω _ => h1 ω, Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one,
    inv_mul_cancel₀ hc.ne']

lemma sum_TT_le {N m : ℕ} (hm : m ≤ N) (A : Finset ℕ) (hA : ∀ i ∈ A, i < N) (z : WW) :
    |∑ i ∈ A, TT i N z| ≤ (2 * A.card + 4 ^ m) / Pr m * ‖z‖ := by
  have hc := card_Om_pos N
  have h1 : ∑ i ∈ A, TT i N z = (Fintype.card (Om N) : ℝ)⁻¹ *
      ∑ ω : Om N, z (ix ⟨N, ω⟩) (∑ i ∈ A, yat (tt (ix ⟨N, ω⟩ + 1) N ω i)) := by
    simp_rw [TT_apply]
    rw [← Finset.mul_sum, Finset.sum_comm]
    congr 1
    refine Finset.sum_congr rfl fun ω _ => ?_
    rw [map_sum]
  rw [h1, abs_mul, abs_of_pos (inv_pos.2 hc), inv_mul_le_iff₀ hc]
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  have h2 : ∀ ω : Om N, |z (ix ⟨N, ω⟩) (∑ i ∈ A, yat (tt (ix ⟨N, ω⟩ + 1) N ω i))|
      ≤ ‖z‖ * ‖∑ i ∈ A, yat (tt (ix ⟨N, ω⟩ + 1) N ω i)‖ := fun ω =>
    ((z (ix ⟨N, ω⟩)).le_opNorm _).trans
      (mul_le_mul_of_nonneg_right (norm_coord_le z _) (norm_nonneg _))
  refine (Finset.sum_le_sum fun ω _ => h2 ω).trans ?_
  rw [← Finset.mul_sum]
  have h3 := sum_atoms_le hm A hA (fun ω => ix ⟨N, ω⟩ + 1)
    (fun ω => (le_ix ⟨N, ω⟩).trans (Nat.le_succ _))
  refine (mul_le_mul_of_nonneg_left h3 (norm_nonneg z)).trans (le_of_eq ?_)
  ring

/-- **Proposition 3.** The `ℓ_∞`-sum of the duals does not have the Dunford-Pettis property. -/
theorem not_dunfordPettis_duals :
    ¬ DunfordPettis (lp (fun n : ℕ => (X (n + 1) →L[ℝ] ℝ)) ∞) := by
  intro hDP
  have hv : ∀ i, ∃ Ψ : WW →L[ℝ] ℝ, ∀ z, Tendsto (fun N => TT i N z) (hyperfilter ℕ) (𝓝 (Ψ z)) :=
    fun i => exists_limit_functional (hyperfilter ℕ) (TT i) 1 (norm_TT_le i)
  choose v hv using hv
  have hev : ∀ n : ℕ, ∀ᶠ N in (hyperfilter ℕ : Filter ℕ), n ≤ N := fun n =>
    Nat.hyperfilter_le_atTop (eventually_ge_atTop n)
  -- the values on the diagonal
  have hdiag : ∀ i, v i (u i) = 1 := by
    intro i
    refine tendsto_nhds_unique (hv i (u i)) ?_
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [hev (i + 1)] with N hN
    exact (TT_u hN).symm
  -- the functionals are weakly null
  have hnull : WeaklyNull v := by
    refine weaklyNull_of_avg fun δ hδ => ?_
    obtain ⟨m, hm⟩ := (tendsto_Pr.eventually_ge_atTop (4 / δ)).exists
    have hP := Pr_pos m
    obtain ⟨n₀, hn₀⟩ := exists_nat_gt (4 ^ m * 2 / (δ * Pr m))
    refine ⟨n₀, fun A hA => ?_⟩
    refine ContinuousLinearMap.opNorm_le_bound _ (by positivity) fun z => ?_
    rw [sum_apply, Real.norm_eq_abs]
    have hlim : Tendsto (fun N => |∑ i ∈ A, TT i N z|) (hyperfilter ℕ) (𝓝 |∑ i ∈ A, v i z|) :=
      (tendsto_finsetSum _ fun i _ => hv i z).abs
    refine le_of_tendsto hlim ?_
    filter_upwards [hev m, hev (A.sup id + 1)] with N hN1 hN2
    have hA' : ∀ i ∈ A, i < N := fun i hi => by
      have : i ≤ A.sup id := Finset.le_sup (f := id) hi
      omega
    refine (sum_TT_le hN1 A hA' z).trans (mul_le_mul_of_nonneg_right ?_ (norm_nonneg z))
    rw [div_le_iff₀ hP]
    have h1 : 4 ≤ Pr m * δ := (div_le_iff₀ hδ).1 hm
    have h2 : 4 ^ m * 2 < n₀ * (δ * Pr m) := (div_lt_iff₀ (by positivity)).1 hn₀
    have h3 : (n₀ : ℝ) * (δ * Pr m) ≤ A.card * (δ * Pr m) :=
      mul_le_mul_of_nonneg_right (by exact_mod_cast hA) (by positivity)
    have h4 : 4 * (A.card : ℝ) ≤ Pr m * δ * A.card :=
      mul_le_mul_of_nonneg_right h1 (Nat.cast_nonneg _)
    linarith
  have h := hDP u v weaklyNull_u hnull
  simp only [hdiag] at h
  exact one_ne_zero (tendsto_nhds_unique tendsto_const_nhds h)

end DPPDuals
