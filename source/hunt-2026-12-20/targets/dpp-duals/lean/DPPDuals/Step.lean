import DPPDuals.Tree

/-!
# One step of the inductive construction on a single tree (5.5)

Fixed: a tree `{0,1}^L`, a function `θ > 0`, a colouring `c` of the leaves (the partition `𝓕` of the
paper) with colours in a finite set `S`, and a level `m`. The members of the partition `𝒢` of the paper
are the sets `{t | c t = a, node m t = s}`.
-/

open Filter Topology

namespace DPPDuals

variable {L : ℕ}

/-- `V`-version of `norm_level`. -/
lemma V_level {f g h : Fn L} {δ : ℝ} (hδ : 0 ≤ δ) {m : ℕ} (hm : m ≤ L)
    (H : ∀ s : List Bool, s.length = m →
      V f (L - m) s ≤ V g (L - m) s + δ * V h (L - m) s) : V f L [] ≤ V g L [] + δ * V h L [] :=
  norm_level (f := f) (g := g) (h := h) hδ hm H

/-- The part of `u` that lives on the leaves with colour `a`. -/
def ind (c : (Fin L → Bool) → ℕ) (a : ℕ) (u : Fn L) : Fn L := fun t => if c t = a then u t else 0

/-- `E_n[θ 1_I | s]` for `I = {c = a} ∩ [s]`. -/
noncomputable def pp (θ : Fn L) (c : (Fin L → Bool) → ℕ) (m a : ℕ) (s : List Bool) : ℝ :=
  EQ θ (ind c a θ) (L - min m L) s

/-- `I = {c = a} ∩ [s]` is big: `V_s(θ 1_I) ≤ 2 E[θ 1_I | s]` (and `I` is not empty). -/
def IsBig (θ : Fn L) (c : (Fin L → Bool) → ℕ) (m a : ℕ) (s : List Bool) : Prop :=
  0 < pp θ c m a s ∧ V (ind c a θ) (L - min m L) s ≤ 2 * pp θ c m a s

open Classical in
/-- The operator `K` of 5.5. -/
noncomputable def Kf (θ : Fn L) (c : (Fin L → Bool) → ℕ) (m : ℕ) (u : Fn L) : Fn L := fun t =>
  if IsBig θ c m (c t) (node m t) then
    EQ θ (ind c (c t) u) (L - min m L) (node m t) / pp θ c m (c t) (node m t) * θ t else 0

open Classical in
/-- The function `f^{j+1}` of 5.5 for the (rounded) function `g`. -/
noncomputable def mf (θ : Fn L) (c : (Fin L → Bool) → ℕ) (m : ℕ) (g : Fn L) : Fn L := fun t =>
  if IsBig θ c m (c t) (node m t) then
    (g t - EQ θ (ind c (c t) (g * θ)) (L - min m L) (node m t) / pp θ c m (c t) (node m t)) / 2
  else 0

open Classical in
/-- `θ 1_Z`, `Z` the union of the small members. -/
noncomputable def small (θ : Fn L) (c : (Fin L → Bool) → ℕ) (m : ℕ) : Fn L := fun t =>
  if IsBig θ c m (c t) (node m t) then 0 else θ t

section ind
variable {c : (Fin L → Bool) → ℕ}

lemma ind_eq {a : ℕ} {t : Fin L → Bool} (u : Fn L) (h : c t = a) : ind c a u t = u t :=
  ite_eq_left h

lemma ind_ne {a : ℕ} {t : Fin L → Bool} (u : Fn L) (h : c t ≠ a) : ind c a u t = 0 :=
  ite_eq_right h

lemma ind_add (a : ℕ) (u v : Fn L) : ind c a (u + v) = ind c a u + ind c a v := by
  funext t; by_cases h : c t = a
  · simp [ind, h]
  · simp [ind, h]

lemma ind_smul (a : ℕ) (r : ℝ) (u : Fn L) : ind c a (r • u) = r • ind c a u := by
  funext t; by_cases h : c t = a
  · simp [ind, h]
  · simp [ind, h]

lemma sum_ind {S : Finset ℕ} (hS : ∀ t, c t ∈ S) (u : Fn L) : ∑ a ∈ S, ind c a u = u := by
  funext t
  rw [Finset.sum_apply, Finset.sum_eq_single_of_mem (c t) (hS t)]
  · exact ind_eq u rfl
  · intro b _ hb; exact ind_ne u (Ne.symm hb)

lemma abs_ind_le (a : ℕ) (u : Fn L) (t : Fin L → Bool) : |ind c a u t| ≤ |u t| := by
  by_cases h : c t = a
  · rw [ind_eq u h]
  · rw [ind_ne u h, abs_zero]; exact abs_nonneg _

lemma ind_nonneg {a : ℕ} {u : Fn L} (hu : ∀ t, 0 ≤ u t) (t : Fin L → Bool) : 0 ≤ ind c a u t := by
  by_cases h : c t = a
  · rw [ind_eq u h]; exact hu t
  · rw [ind_ne u h]

lemma ind_mono {a : ℕ} {u v : Fn L} (huv : ∀ t, u t ≤ v t) (t : Fin L → Bool) :
    ind c a u t ≤ ind c a v t := by
  by_cases h : c t = a
  · rw [ind_eq u h, ind_eq v h]; exact huv t
  · rw [ind_ne u h, ind_ne v h]

end ind

lemma abs_EQ_le_EQ (θ : Fn L) {u v : Fn L} {d : ℕ} {s : List Bool} (hs : s.length + d = L)
    (h : ∀ t, |u t| ≤ v t) : |EQ θ u d s| ≤ EQ θ v d s := by
  rw [abs_le]
  constructor
  · have h1 := EQ_mono θ (h := (-1 : ℝ) • v) (k := u) d s hs (fun t _ => by
      have := (abs_le.1 (h t)).1
      simpa using this)
    rw [EQ_smul] at h1
    linarith
  · exact EQ_mono θ d s hs fun t _ => (le_abs_self _).trans (h t)

variable {θ : Fn L} {c : (Fin L → Bool) → ℕ} {m : ℕ}

lemma pp_nonneg (hθ : ∀ t, 0 ≤ θ t) (a : ℕ) {s : List Bool} (hs : s.length = min m L) :
    0 ≤ pp θ c m a s :=
  EQ_nonneg θ (by omega) fun t _ => ind_nonneg hθ t

/-- What Lemma 5 gives at level `min m L` with the constant `β`. -/
def L5 (θ : Fn L) (m : ℕ) (β : ℝ) : Prop :=
  ∀ (h : Fn L) (M : ℝ) (s : List Bool), 0 ≤ M → (∀ t, 0 ≤ h t) → (∀ t, h t ≤ M * θ t) →
    s.length = min m L →
    V h (L - min m L) s ≤ EQ θ h (L - min m L) s + M * β * V θ (L - min m L) s

/-- Small members have small norm. -/
lemma V_ind_le_of_not_big (hθ : ∀ t, 0 ≤ θ t) {β : ℝ} (hβ : 0 ≤ β) (h5 : L5 θ m β) (a : ℕ)
    {s : List Bool} (hs : s.length = min m L) (h : ¬ IsBig θ c m a s) :
    V (ind c a θ) (L - min m L) s ≤ 2 * β * V θ (L - min m L) s := by
  have h1 := h5 (ind c a θ) 1 s zero_le_one (ind_nonneg hθ) (fun t => by
    rw [one_mul]
    by_cases h : c t = a
    · rw [ind_eq _ h]
    · rw [ind_ne _ h]; exact hθ t) hs
  have h2 : 0 ≤ pp θ c m a s := pp_nonneg hθ a hs
  have h3 : 0 ≤ β * V θ (L - min m L) s := mul_nonneg hβ (V_nonneg _ _ _)
  change _ ≤ pp θ c m a s + _ at h1
  unfold IsBig at h
  rw [not_and_or, not_lt, not_le] at h
  rcases h with h | h <;> nlinarith

/-- (5.8): `‖K u‖ ≤ 2 ‖u‖`. -/
lemma Kf_norm_le {S : Finset ℕ} (hS : ∀ t, c t ∈ S) (u : Fn L) :
    V (Kf θ c m u) L [] ≤ 2 * V u L [] := by
  classical
  have key : ∀ s : List Bool, s.length = min m L →
      V (Kf θ c m u) (L - min m L) s ≤ V (0 : Fn L) (L - min m L) s + 2 * V u (L - min m L) s := by
    intro s hs
    have hsd : s.length + (L - min m L) = L := by omega
    let G : ℕ → Fn L := fun a => if IsBig θ c m a s then
      (EQ θ (ind c a u) (L - min m L) s / pp θ c m a s) • ind c a θ else 0
    have h1 : V (Kf θ c m u) (L - min m L) s = V (∑ a ∈ S, G a) (L - min m L) s := by
      refine V_congr hsd fun t ht => ?_
      have hn : node m t = s := (below_iff_node hs t).1 ht
      rw [Finset.sum_apply, Finset.sum_eq_single_of_mem (c t) (hS t)]
      · simp only [Kf, G, hn]
        split_ifs
        · rw [Pi.smul_apply, smul_eq_mul, ind_eq θ rfl]
        · rfl
      · intro b _ hb
        simp only [G]
        split_ifs
        · rw [Pi.smul_apply, ind_ne θ (Ne.symm hb), smul_zero]
        · rfl
    have h2 : ∀ a ∈ S, V (G a) (L - min m L) s ≤ 2 * EQ θ (ind c a fun t => |u t|) (L - min m L) s := by
      intro a _
      have h3 : 0 ≤ EQ θ (ind c a fun t => |u t|) (L - min m L) s :=
        EQ_nonneg θ hsd fun t _ => ind_nonneg (fun t => abs_nonneg _) t
      simp only [G]
      split_ifs with hb
      · obtain ⟨hb1, hb2⟩ := hb
        rw [V_smul, abs_div, abs_of_pos hb1]
        have h4 : |EQ θ (ind c a u) (L - min m L) s| ≤ EQ θ (ind c a fun t => |u t|) (L - min m L) s := by
          refine abs_EQ_le_EQ θ hsd fun t => ?_
          by_cases h : c t = a
          · rw [ind_eq _ h, ind_eq _ h]
          · rw [ind_ne _ h, ind_ne _ h, abs_zero]
        calc |EQ θ (ind c a u) (L - min m L) s| / pp θ c m a s * V (ind c a θ) (L - min m L) s
            ≤ |EQ θ (ind c a u) (L - min m L) s| / pp θ c m a s * (2 * pp θ c m a s) :=
              mul_le_mul_of_nonneg_left hb2 (div_nonneg (abs_nonneg _) hb1.le)
          _ = 2 * |EQ θ (ind c a u) (L - min m L) s| := by field_simp
          _ ≤ _ := by linarith
      · rw [V_zero]; linarith
    calc V (Kf θ c m u) (L - min m L) s ≤ ∑ a ∈ S, V (G a) (L - min m L) s := by
          rw [h1]; exact V_sum_le _ _ _ _
      _ ≤ ∑ a ∈ S, 2 * EQ θ (ind c a fun t => |u t|) (L - min m L) s := Finset.sum_le_sum h2
      _ = 2 * EQ θ (fun t => |u t|) (L - min m L) s := by
          rw [← Finset.mul_sum, ← EQ_sum, sum_ind hS]
      _ ≤ 2 * V (fun t => |u t| : Fn L) (L - min m L) s := by
          have := (le_abs_self _).trans (abs_EQ_le θ (fun t => |u t|) (L - min m L) s)
          linarith
      _ = 2 * V u (L - min m L) s := by
          rw [V_congr hsd fun t _ => abs_abs (u t)]
      _ = _ := by rw [V_zero, zero_add]
  have := V_level (by norm_num : (0 : ℝ) ≤ 2) (min_le_right m L) key
  rwa [V_zero, zero_add] at this

/-- (5.7): the small members together. -/
lemma small_norm_le (hθ : ∀ t, 0 ≤ θ t) {β : ℝ} (hβ : 0 ≤ β) (h5 : L5 θ m β) {S : Finset ℕ}
    (hS : ∀ t, c t ∈ S) : V (small θ c m) L [] ≤ 2 * S.card * β * V θ L [] := by
  classical
  have key : ∀ s : List Bool, s.length = min m L →
      V (small θ c m) (L - min m L) s ≤
        V (0 : Fn L) (L - min m L) s + 2 * S.card * β * V θ (L - min m L) s := by
    intro s hs
    have hsd : s.length + (L - min m L) = L := by omega
    have h1 : V (small θ c m) (L - min m L) s
        ≤ V (∑ a ∈ S.filter (fun a => ¬ IsBig θ c m a s), ind c a θ) (L - min m L) s := by
      refine V_mono _ _ hsd fun t ht => ?_
      have hn : node m t = s := (below_iff_node hs t).1 ht
      have hnn : ∀ a ∈ S.filter (fun a => ¬ IsBig θ c m a s), 0 ≤ ind c a θ t :=
        fun a _ => ind_nonneg hθ t
      rw [Finset.sum_apply, abs_of_nonneg (Finset.sum_nonneg hnn)]
      simp only [small, hn]
      split_ifs with hb
      · rw [abs_zero]; exact Finset.sum_nonneg hnn
      · rw [abs_of_nonneg (hθ t), ← ind_eq (c := c) θ (rfl : c t = c t)]
        exact Finset.single_le_sum (f := fun a => ind c a θ t) hnn
          (Finset.mem_filter.2 ⟨hS t, hb⟩)
    have hV := mul_nonneg hβ (V_nonneg θ (L - min m L) s)
    calc _ ≤ ∑ a ∈ S.filter (fun a => ¬ IsBig θ c m a s), V (ind c a θ) (L - min m L) s :=
          h1.trans (V_sum_le _ _ _ _)
      _ ≤ ∑ a ∈ S.filter (fun a => ¬ IsBig θ c m a s), 2 * β * V θ (L - min m L) s :=
          Finset.sum_le_sum fun a ha =>
            V_ind_le_of_not_big hθ hβ h5 a hs (Finset.mem_filter.1 ha).2
      _ ≤ ∑ a ∈ S, 2 * β * V θ (L - min m L) s :=
          Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _) fun a _ _ => by
            linarith
      _ = _ := by rw [Finset.sum_const, nsmul_eq_mul, V_zero]; ring
  have := V_level (by positivity : (0 : ℝ) ≤ 2 * S.card * β) (min_le_right m L) key
  rwa [V_zero, zero_add] at this

/-- `|f| ≤ 1`. -/
lemma abs_mf_le (hθ : ∀ t, 0 ≤ θ t) {g : Fn L} (hg : ∀ t, |g t| ≤ 1) (t : Fin L → Bool) :
    |mf θ c m g t| ≤ 1 := by
  classical
  unfold mf
  split_ifs with hb
  · have hs : (node m t).length = min m L := node_length m t
    have h1 : |EQ θ (ind c (c t) (g * θ)) (L - min m L) (node m t)| ≤ pp θ c m (c t) (node m t) := by
      refine abs_EQ_le_EQ θ (by omega) fun u => ?_
      by_cases h : c u = c t
      · rw [ind_eq _ h, ind_eq _ h, Pi.mul_apply, abs_mul, abs_of_nonneg (hθ u)]
        have := mul_le_mul_of_nonneg_right (hg u) (hθ u)
        linarith
      · rw [ind_ne _ h, ind_ne _ h, abs_zero]
    have h2 : |EQ θ (ind c (c t) (g * θ)) (L - min m L) (node m t) / pp θ c m (c t) (node m t)| ≤ 1 := by
      rw [abs_div, abs_of_pos hb.1, div_le_one hb.1]; exact h1
    rw [abs_div, abs_two, div_le_one (by norm_num)]
    have h3 := abs_sub (g t) (EQ θ (ind c (c t) (g * θ)) (L - min m L) (node m t) / pp θ c m (c t) (node m t))
    linarith [hg t]
  · rw [abs_zero]; exact zero_le_one

/-- (5.10): `f` has mean zero on every member of `𝒢`, also after multiplication with a function `P` that
is constant on the members of `𝓕`. -/
lemma EQ_mf (g P : Fn L) (hP : ∀ t t', c t = c t' → P t = P t') {S : Finset ℕ} (hS : ∀ t, c t ∈ S)
    {s : List Bool} (hs : s.length = min m L) :
    EQ θ (θ * P * mf θ c m g) (L - min m L) s = 0 := by
  classical
  have hsd : s.length + (L - min m L) = L := by omega
  rw [← sum_ind hS (θ * P * mf θ c m g), EQ_sum]
  refine Finset.sum_eq_zero fun a _ => ?_
  by_cases hex : ∃ t₀, c t₀ = a
  · obtain ⟨t₀, ht₀⟩ := hex
    by_cases hb : IsBig θ c m a s
    · have h1 : EQ θ (ind c a (θ * P * mf θ c m g)) (L - min m L) s =
          EQ θ ((P t₀ / 2) • (ind c a (g * θ)
            + (-(EQ θ (ind c a (g * θ)) (L - min m L) s / pp θ c m a s)) • ind c a θ))
            (L - min m L) s := by
        refine EQ_congr θ hsd fun t ht => ?_
        have hn : node m t = s := (below_iff_node hs t).1 ht
        by_cases h : c t = a
        · rw [ind_eq _ h, Pi.smul_apply, Pi.add_apply, Pi.smul_apply, ind_eq _ h, ind_eq _ h,
            Pi.mul_apply, Pi.mul_apply, Pi.mul_apply, hP t t₀ (h.trans ht₀.symm)]
          simp only [mf, hn, h]
          rw [ite_eq_left hb, smul_eq_mul, smul_eq_mul]
          ring
        · rw [ind_ne _ h, Pi.smul_apply, Pi.add_apply, Pi.smul_apply, ind_ne _ h, ind_ne _ h]
          simp
      rw [h1, EQ_smul, EQ_add, EQ_smul]
      have h2 : EQ θ (ind c a θ) (L - min m L) s = pp θ c m a s := rfl
      rw [h2, neg_mul, div_mul_cancel₀ _ hb.1.ne', add_neg_cancel, mul_zero]
    · rw [← EQ_zero θ (L - min m L) s]
      refine EQ_congr θ hsd fun t ht => ?_
      have hn : node m t = s := (below_iff_node hs t).1 ht
      by_cases h : c t = a
      · rw [ind_eq _ h, Pi.mul_apply]
        simp only [mf, hn, h]
        rw [ite_eq_right hb, mul_zero]; rfl
      · rw [ind_ne _ h]; rfl
  · rw [← EQ_zero θ (L - min m L) s]
    refine EQ_congr θ hsd fun t _ => ?_
    rw [ind_ne _ fun h => hex ⟨t, h⟩]; rfl

/-- (b): one more factor `1 + e f` in the Riesz product. -/
lemma riesz_step (hθ : ∀ t, 0 ≤ θ t) {β : ℝ} (h5 : L5 θ m β) {g : Fn L} (hg : ∀ t, |g t| ≤ 1)
    {S : Finset ℕ} (hS : ∀ t, c t ∈ S) {P : Fn L} (hP : ∀ t t', c t = c t' → P t = P t') {B : ℝ}
    (hP0 : ∀ t, 0 ≤ P t) (hPB : ∀ t, P t ≤ B) (hB : 0 ≤ B) (hβ : 0 ≤ β) {e : ℝ} (he : |e| ≤ 1) :
    V (fun t => θ t * P t * (1 + e * mf θ c m g t) : Fn L) L [] ≤
      V (θ * P) L [] + 2 * B * β * V θ L [] := by
  refine V_level (by positivity) (min_le_right m L) fun s hs => ?_
  have hef : ∀ t, |e * mf θ c m g t| ≤ 1 := fun t => by
    rw [abs_mul]
    exact (mul_le_mul he (abs_mf_le hθ hg t) (abs_nonneg _) zero_le_one).trans (one_mul _).le
  have h1 := h5 (fun t => θ t * P t * (1 + e * mf θ c m g t)) (2 * B) s (by positivity)
    (fun t => mul_nonneg (mul_nonneg (hθ t) (hP0 t)) (by have := (abs_le.1 (hef t)).1; linarith))
    (fun t => by
      have h2 : 1 + e * mf θ c m g t ≤ 2 := by have := (abs_le.1 (hef t)).2; linarith
      have h3 : 0 ≤ 1 + e * mf θ c m g t := by have := (abs_le.1 (hef t)).1; linarith
      calc θ t * P t * (1 + e * mf θ c m g t) ≤ θ t * B * 2 :=
            mul_le_mul (mul_le_mul_of_nonneg_left (hPB t) (hθ t)) h2 h3 (mul_nonneg (hθ t) hB)
        _ = _ := by ring) hs
  refine h1.trans (add_le_add ?_ le_rfl)
  have h4 : (fun t => θ t * P t * (1 + e * mf θ c m g t) : Fn L)
      = θ * P + e • (θ * P * mf θ c m g) := by
    funext t
    simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
    ring
  rw [h4, EQ_add, EQ_smul, EQ_mf g P hP hS hs, mul_zero, add_zero]
  exact (le_abs_self _).trans (abs_EQ_le _ _ _ _)

/-- (c): `2 f θ` is close to `ξ - K ξ`. Here `w = g θ - ξ`. -/
lemma mf_close (hθ : ∀ t, 0 ≤ θ t) {g : Fn L} (hg : ∀ t, |g t| ≤ 1) {S : Finset ℕ}
    (hS : ∀ t, c t ∈ S) (ξ : Fn L) :
    V (fun t => 2 * (mf θ c m g t * θ t) - (ξ t - Kf θ c m ξ t) : Fn L) L [] ≤
      3 * V (g * θ - ξ) L [] + V (small θ c m) L [] := by
  classical
  -- `2 f θ = 1_{Z^c} g θ - K (g θ)`
  let w : Fn L := g * θ - ξ
  have hKw : ∀ t, Kf θ c m w t = Kf θ c m (g * θ) t - Kf θ c m ξ t := by
    intro t
    simp only [Kf]
    split_ifs
    · have h1 : w = g * θ + (-1 : ℝ) • ξ := by
        funext t; simp [w, sub_eq_add_neg]
      rw [h1, ind_add, ind_smul, EQ_add, EQ_smul]
      ring
    · ring
  let R : Fn L := fun t => w t - (if IsBig θ c m (c t) (node m t) then 0 else g t * θ t)
  have h1 : (fun t => 2 * (mf θ c m g t * θ t) - (ξ t - Kf θ c m ξ t) : Fn L)
      = R + (-1 : ℝ) • Kf θ c m w := by
    funext t
    rw [Pi.add_apply, Pi.smul_apply, hKw, smul_eq_mul]
    simp only [R, w, mf, Kf, Pi.sub_apply, Pi.mul_apply]
    split_ifs <;> ring
  have h2 : V R L [] ≤ V w L [] + V (small θ c m) L [] := by
    refine (V_mono L [] (by simp) fun t _ => ?_).trans
      ((V_add_le (fun t => |w t| : Fn L) (small θ c m) L []).trans (le_of_eq ?_))
    · have h3 : 0 ≤ small θ c m t := by
        simp only [small]; split_ifs
        · exact le_rfl
        · exact hθ t
      rw [Pi.add_apply, abs_of_nonneg (add_nonneg (abs_nonneg _) h3)]
      simp only [R, small]
      split_ifs
      · rw [sub_zero, add_zero]
      · refine (abs_sub _ _).trans (add_le_add le_rfl ?_)
        rw [abs_mul, abs_of_nonneg (hθ t)]
        have := mul_le_mul_of_nonneg_right (hg t) (hθ t)
        linarith
    · rw [V_congr (g := w) (by simp : ([] : List Bool).length + L = L) fun t _ => abs_abs (w t)]
  rw [h1]
  refine (V_add_le _ _ _ _).trans ?_
  rw [V_smul, abs_neg, abs_one, one_mul]
  have h3 := Kf_norm_le (θ := θ) (m := m) hS w
  change _ ≤ 3 * V w L [] + _
  linarith

/-! ### `K` as a finite sum of rank one operators -/

open Classical in
/-- The scalar factor: `u ↦ E[u 1_I | s]`. -/
noncomputable def Tas (θ : Fn L) (c : (Fin L → Bool) → ℕ) (m a : ℕ) (s : List Bool) : Fn L →ₗ[ℝ] ℝ where
  toFun u := if s.length = min m L then EQ θ (ind c a u) (L - min m L) s else 0
  map_add' u v := by
    split_ifs
    · rw [ind_add, EQ_add]
    · simp
  map_smul' r u := by
    split_ifs
    · rw [ind_smul, EQ_smul]; rfl
    · simp

open Classical in
/-- The vector factor: `θ 1_I / E[θ 1_I | s]` if `I` is big. -/
noncomputable def bas (θ : Fn L) (c : (Fin L → Bool) → ℕ) (m a : ℕ) (s : List Bool) : Fn L := fun t =>
  if IsBig θ c m a s ∧ c t = a ∧ node m t = s then θ t / pp θ c m a s else 0

lemma Tas_le (a : ℕ) (s : List Bool) (u : Fn L) :
    |Tas θ c m a s u| ≤ 2 ^ m * V u L [] := by
  classical
  have h0 : 0 ≤ V u L [] := V_nonneg _ _ _
  change |if s.length = min m L then EQ θ (ind c a u) (L - min m L) s else 0| ≤ _
  split_ifs with hs
  · have hsd : s.length + (L - min m L) = L := by omega
    refine (abs_EQ_le _ _ _ _).trans ?_
    refine (V_mono _ _ hsd fun t _ => abs_ind_le a u t).trans ?_
    refine (V_le_norm (u : X L) hsd).trans ?_
    exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) (by omega)) h0
  · rw [abs_zero]; positivity

lemma bas_norm_le (hθ : ∀ t, 0 ≤ θ t) (a : ℕ) {s : List Bool} (hs : s.length = min m L) :
    V (bas θ c m a s) L [] ≤ 2 := by
  classical
  have key : ∀ s' : List Bool, s'.length = min m L →
      V (bas θ c m a s) (L - min m L) s' ≤ V (0 : Fn L) (L - min m L) s'
        + 2 * V (fun _ => 1 : Fn L) (L - min m L) s' := by
    intro s' hs'
    have hsd : s'.length + (L - min m L) = L := by omega
    rw [V_zero, V_one, zero_add, mul_one]
    by_cases hb : IsBig θ c m a s ∧ s' = s
    · obtain ⟨hb, rfl⟩ := hb
      have h1 : V (bas θ c m a s') (L - min m L) s' ≤
          V ((pp θ c m a s')⁻¹ • ind c a θ) (L - min m L) s' := by
        refine V_mono _ _ hsd fun t _ => ?_
        have h2 : 0 ≤ (pp θ c m a s')⁻¹ * ind c a θ t :=
          mul_nonneg (inv_nonneg.2 hb.1.le) (ind_nonneg hθ t)
        rw [Pi.smul_apply, smul_eq_mul, abs_of_nonneg h2]
        simp only [bas]
        split_ifs with h
        · rw [ind_eq _ h.2.1, abs_of_nonneg (div_nonneg (hθ t) hb.1.le), div_eq_inv_mul]
        · rw [abs_zero]; exact h2
      refine h1.trans ?_
      rw [V_smul, abs_of_pos (inv_pos.2 hb.1), inv_mul_le_iff₀ hb.1, mul_comm]
      exact hb.2
    · have h1 : V (bas θ c m a s) (L - min m L) s' = V (0 : Fn L) (L - min m L) s' := by
        refine V_congr hsd fun t ht => ?_
        have hn : node m t = s' := (below_iff_node hs' t).1 ht
        simp only [bas]
        rw [ite_eq_right]
        · rfl
        · rintro ⟨h1, -, h2⟩
          exact hb ⟨h1, hn.symm.trans h2⟩
      rw [h1, V_zero]; norm_num
  have := V_level (by norm_num : (0 : ℝ) ≤ 2) (min_le_right m L) key
  rwa [V_zero, V_one, zero_add, mul_one] at this

lemma bas_eq_zero (a : ℕ) {s : List Bool} (hs : s.length ≠ min m L) : bas θ c m a s = 0 := by
  classical
  funext t
  simp only [bas]
  rw [ite_eq_right]
  · rfl
  · rintro ⟨-, -, h⟩
    rw [← h] at hs
    exact hs (node_length m t)

/-- The lists of length at most `m`. -/
noncomputable def nodes (m : ℕ) : Finset (List Bool) := (List.finite_length_le Bool m).toFinset

lemma mem_nodes {m : ℕ} {s : List Bool} : s ∈ nodes m ↔ s.length ≤ m := by simp [nodes]

lemma Kf_eq_sum {S : Finset ℕ} (hS : ∀ t, c t ∈ S) (u : Fn L) (t : Fin L → Bool) :
    Kf θ c m u t = ∑ p ∈ S ×ˢ nodes m, Tas θ c m p.1 p.2 u * bas θ c m p.1 p.2 t := by
  classical
  have hmem : (c t, node m t) ∈ S ×ˢ nodes m :=
    Finset.mem_product.2 ⟨hS t, mem_nodes.2 (by
      change (node m t).length ≤ m
      rw [node_length]; exact min_le_left _ _)⟩
  rw [Finset.sum_eq_single_of_mem _ hmem]
  · have h1 : Tas θ c m (c t) (node m t) u = EQ θ (ind c (c t) u) (L - min m L) (node m t) :=
      ite_eq_left (node_length m t)
    rw [h1]
    simp only [Kf, bas]
    by_cases hb : IsBig θ c m (c t) (node m t)
    · rw [ite_eq_left hb, ite_eq_left (by simpa using hb)]; ring
    · rw [ite_eq_right hb, ite_eq_right fun h => hb h.1, mul_zero]
  · rintro ⟨a, s⟩ - hne
    have : bas θ c m a s t = 0 := by
      simp only [bas]
      rw [ite_eq_right]
      rintro ⟨-, h1, h2⟩
      exact hne (by rw [h1, h2])
    rw [this, mul_zero]

end DPPDuals
