import DPPDuals.Statement

/-!
# The numbers `V_s(f)`

* 1.1, 1.2 of `CONSTRUCTOR.md`: lattice properties, locality, passing from a level to the root.
* `lemma4`: far from the root `V_s` is almost additive on positive functions (Lemma 4).
* `EQ θ h d s`: the conditional expectation `E_Q[h | s]` for the admissible measure `Q` that is
  optimal for `θ` (1.3).
* `lemma5`: linearization below `θ` (Lemma 5).
-/

open Filter Topology

namespace DPPDuals

/-- Functions on the leaves. -/
abbrev Fn (L : ℕ) := (Fin L → Bool) → ℝ

variable {L : ℕ}

/-! ### Leaves and nodes -/

lemma ofFn_leaf {s : List Bool} (h : s.length = L) : List.ofFn (leaf L s) = s := by
  apply List.ext_getElem
  · simp [h]
  · intro i h1 h2
    simp [leaf, h2]

/-- The leaf `t` lies below the node `s`. -/
def Below (s : List Bool) (t : Fin L → Bool) : Prop := s <+: List.ofFn t

lemma Below.of_child {s : List Bool} {b : Bool} {t : Fin L → Bool} (h : Below (s ++ [b]) t) :
    Below s t := (List.prefix_append s [b]).trans h

lemma below_leaf {s : List Bool} (h : s.length = L) : Below s (leaf L s) := by
  unfold Below; rw [ofFn_leaf h]

lemma below_nil (t : Fin L → Bool) : Below [] t := List.nil_prefix

/-- The node of level `min m L` above the leaf `t`. -/
def node (m : ℕ) (t : Fin L → Bool) : List Bool := (List.ofFn t).take m

lemma node_length (m : ℕ) (t : Fin L → Bool) : (node m t).length = min m L := by
  simp [node]

lemma below_iff_node {m : ℕ} {s : List Bool} (hs : s.length = min m L) (t : Fin L → Bool) :
    Below s t ↔ node m t = s := by
  unfold Below node
  rw [List.prefix_iff_eq_take, hs]
  have : List.take (min m L) (List.ofFn t) = List.take m (List.ofFn t) := by
    rcases le_total m L with h | h
    · rw [min_eq_left h]
    · rw [min_eq_right h, List.take_of_length_le (by simp), List.take_of_length_le (by simpa using h)]
  rw [this]
  exact eq_comm

/-! ### Elementary properties of `V` -/

lemma F_nonneg {e a b : ℝ} (he : 0 ≤ e) (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ F e a b := by
  unfold F; have := mul_nonneg he (abs_nonneg (a - b)); linarith

lemma η_le_one (l : ℕ) : η l ≤ 1 := (η_le l).trans (by norm_num)

lemma V_mono {f g : Fn L} : ∀ (d : ℕ) (s : List Bool), s.length + d = L →
    (∀ t, Below s t → |f t| ≤ |g t|) → V f d s ≤ V g d s := by
  intro d
  induction d with
  | zero => intro s hs h; exact h _ (below_leaf hs)
  | succ d ih =>
    intro s hs h
    rw [V_succ, V_succ]
    apply F_mono (η_nonneg _) (η_le_one _)
    · exact ih _ (by simp; omega) fun t ht => h t ht.of_child
    · exact ih _ (by simp; omega) fun t ht => h t ht.of_child

lemma V_congr {f g : Fn L} {d : ℕ} {s : List Bool} (hs : s.length + d = L)
    (h : ∀ t, Below s t → |f t| = |g t|) : V f d s = V g d s :=
  le_antisymm (V_mono d s hs fun t ht => (h t ht).le) (V_mono d s hs fun t ht => (h t ht).ge)

lemma V_zero (d : ℕ) (s : List Bool) : V (0 : Fn L) d s = 0 := by
  have := V_smul 0 (0 : Fn L) d s
  rw [zero_smul, abs_zero, zero_mul] at this
  exact this

lemma V_one (d : ℕ) (s : List Bool) : V (fun _ => 1 : Fn L) d s = 1 := by
  induction d generalizing s with
  | zero => simp [V_zero_eq]
  | succ d ih => rw [V_succ, ih, ih]; simp [F]

lemma V_sum_le {ι : Type*} (A : Finset ι) (f : ι → Fn L) (d : ℕ) (s : List Bool) :
    V (∑ i ∈ A, f i) d s ≤ ∑ i ∈ A, V (f i) d s := by
  classical
  induction A using Finset.induction_on with
  | empty => simp [V_zero]
  | insert a A ha ih =>
    rw [Finset.sum_insert ha, Finset.sum_insert ha]
    exact (V_add_le _ _ _ _).trans (by linarith)

lemma V_child_le (f : Fn L) (d : ℕ) (s : List Bool) (b : Bool) :
    V f d (s ++ [b]) ≤ 2 * V f (d + 1) s := by
  rw [V_succ_eq]
  have h1 := V_nonneg f d (s ++ [false])
  have h2 := V_nonneg f d (s ++ [true])
  have h3 := mul_nonneg (η_nonneg (s.length + 1))
    (abs_nonneg (V f d (s ++ [false]) - V f d (s ++ [true])))
  cases b <;> linarith

lemma V_desc_le (f : Fn L) (d : ℕ) : ∀ (u s : List Bool),
    V f d (s ++ u) ≤ 2 ^ u.length * V f (d + u.length) s := by
  intro u
  induction u with
  | nil => intro s; simp
  | cons b u ih =>
    intro s
    have h1 := ih (s ++ [b])
    have h2 := V_child_le f (d + u.length) s b
    have h3 : s ++ b :: u = s ++ [b] ++ u := by simp
    rw [h3, List.length_cons, pow_succ, ← add_assoc]
    calc _ ≤ 2 ^ u.length * V f (d + u.length) (s ++ [b]) := h1
      _ ≤ 2 ^ u.length * (2 * V f (d + u.length + 1) s) :=
        mul_le_mul_of_nonneg_left h2 (by positivity)
      _ = _ := by ring

/-- `V_s(f) ≤ 2^{|s|} ‖f‖`. -/
lemma V_le_norm (f : X L) {d : ℕ} {s : List Bool} (hs : s.length + d = L) :
    V f d s ≤ 2 ^ s.length * ‖f‖ := by
  have := V_desc_le f d s []
  rw [List.nil_append, add_comm d, hs] at this
  exact this

lemma V_level_aux (d : ℕ) {f g h : Fn L} {δ : ℝ} (hδ : 0 ≤ δ) : ∀ (e : ℕ) (s : List Bool),
    (∀ u : List Bool, u.length = e → V f d (s ++ u) ≤ V g d (s ++ u) + δ * V h d (s ++ u)) →
    V f (d + e) s ≤ V g (d + e) s + δ * V h (d + e) s := by
  intro e
  induction e with
  | zero => intro s H; simpa using H [] rfl
  | succ e ih =>
    intro s H
    have H' : ∀ b : Bool, V f (d + e) (s ++ [b]) ≤
        V g (d + e) (s ++ [b]) + δ * V h (d + e) (s ++ [b]) := by
      intro b
      apply ih
      intro u hu
      have := H (b :: u) (by simp [hu])
      simpa using this
    rw [← add_assoc, V_succ, V_succ, V_succ, ← F_smul hδ]
    exact (F_mono (η_nonneg _) (η_le_one _) (H' false) (H' true)).trans (F_add_le (η_nonneg _))

/-- **1.2.** An inequality between the `V_s` for all nodes `s` of level `m` passes to the norm. -/
lemma norm_level {f g h : X L} {δ : ℝ} (hδ : 0 ≤ δ) {m : ℕ} (hm : m ≤ L)
    (H : ∀ s : List Bool, s.length = m →
      V f (L - m) s ≤ V g (L - m) s + δ * V h (L - m) s) : ‖f‖ ≤ ‖g‖ + δ * ‖h‖ := by
  have := V_level_aux (L - m) (f := f) (g := g) (h := h) hδ m [] (by simpa using H)
  rw [Nat.sub_add_cancel hm] at this
  exact this

/-! ### Lemma 4 -/

/-- The convex combinations that are allowed in the recursion are below `F`. -/
lemma le_F {e q0 q1 a b : ℝ} (hq : q0 + q1 = 1) (h0 : q0 ≤ (1 + e) / 2) (h1 : q1 ≤ (1 + e) / 2) :
    q0 * a + q1 * b ≤ F e a b := by
  have hq1 : q1 = 1 - q0 := by linarith
  subst hq1
  unfold F
  rcases le_total b a with h | h
  · rw [abs_of_nonneg (by linarith)]
    nlinarith [mul_le_mul_of_nonneg_right h0 (by linarith : 0 ≤ a - b)]
  · rw [abs_of_nonpos (by linarith)]
    nlinarith [mul_le_mul_of_nonneg_right h1 (by linarith : 0 ≤ b - a)]

/-- A sign that realizes the maximum in (1.1). -/
lemma exists_sign (e a b : ℝ) : ∃ σ : ℝ, (σ = 1 ∨ σ = -1) ∧ 0 ≤ σ * (a - b) ∧
    F e a b = (1 + σ * e) / 2 * a + (1 - σ * e) / 2 * b := by
  rcases le_total b a with h | h
  · refine ⟨1, Or.inl rfl, by linarith, ?_⟩
    unfold F; rw [abs_of_nonneg (by linarith)]; ring
  · refine ⟨-1, Or.inr rfl, by linarith, ?_⟩
    unfold F; rw [abs_of_nonpos (by linarith)]; ring

/-- (4.1) and `2xy ≤ α x² + y²/α`. -/
lemma lemma4_real1 {q0 q1 A0 A1 x0 x1 e α δ : ℝ} (hA0 : 0 ≤ A0) (hA1 : 0 ≤ A1) (he : 0 ≤ e)
    (hα : 0 < α) (hq0 : 3 / 8 ≤ q0) (hq1 : 3 / 8 ≤ q1) (hδ : |δ| ≤ e) :
    δ * (x0 * A0 - x1 * A1) ≤ α / 2 * (q0 * (x0 ^ 2 * A0) + q1 * (x1 ^ 2 * A1))
      + 32 / (9 * α) * e ^ 2 * (q0 * A0 + q1 * A1) := by
  have key : ∀ x : ℝ, 8 / 3 * e * |x| ≤ α / 2 * x ^ 2 + 32 / (9 * α) * e ^ 2 := by
    intro x
    have h3 : 0 ≤ (α * |x| - 8 / 3 * e) ^ 2 / (2 * α) := by positivity
    have h4 : (α * |x| - 8 / 3 * e) ^ 2 / (2 * α)
        = α / 2 * |x| ^ 2 + 32 / (9 * α) * e ^ 2 - 8 / 3 * e * |x| := by
      field_simp; ring
    rw [h4, sq_abs] at h3; linarith
  have one : ∀ {q A x : ℝ}, 0 ≤ A → 3 / 8 ≤ q →
      e * (|x| * A) ≤ q * A * (α / 2 * x ^ 2 + 32 / (9 * α) * e ^ 2) := by
    intro q A x hA hq
    have h1 : 0 ≤ q * A := mul_nonneg (by linarith) hA
    have h2 := mul_le_mul_of_nonneg_left (key x) h1
    have h3 : 0 ≤ e * (|x| * A) := mul_nonneg he (mul_nonneg (abs_nonneg _) hA)
    have h4 := mul_le_mul_of_nonneg_right hq h3
    calc e * (|x| * A) = 8 / 3 * (3 / 8 * (e * (|x| * A))) := by ring
      _ ≤ 8 / 3 * (q * (e * (|x| * A))) := by linarith
      _ = q * A * (8 / 3 * e * |x|) := by ring
      _ ≤ _ := h2
  have h1 : δ * (x0 * A0 - x1 * A1) ≤ e * (|x0| * A0 + |x1| * A1) := by
    refine (le_abs_self _).trans ?_
    rw [abs_mul]
    refine mul_le_mul hδ ?_ (abs_nonneg _) he
    refine (abs_sub _ _).trans ?_
    rw [abs_mul, abs_mul, abs_of_nonneg hA0, abs_of_nonneg hA1]
  have h2 := one (x := x0) hA0 hq0
  have h3 := one (x := x1) hA1 hq1
  calc _ ≤ e * (|x0| * A0) + e * (|x1| * A1) := by rw [← mul_add]; exact h1
    _ ≤ _ := add_le_add h2 h3
    _ = _ := by ring

/-- (4.2). -/
lemma lemma4_real2 {q0 q1 A0 A1 l0 l1 l A D Df : ℝ} (hl' : l ≤ 1)
    (e1 : q0 * (l0 * A0) + q1 * (l1 * A1) = l * A - Df) (e2 : q0 * A0 + q1 * A1 = A - D)
    (hDf : 0 ≤ Df) (hDfD : Df ≤ D) :
    q0 * ((l0 - l) ^ 2 * A0) + q1 * ((l1 - l) ^ 2 * A1)
      ≤ q0 * (l0 ^ 2 * A0) + q1 * (l1 ^ 2 * A1) - l ^ 2 * A + 2 * D := by
  have e3 : q0 * ((l0 - l) ^ 2 * A0) + q1 * ((l1 - l) ^ 2 * A1)
      = q0 * (l0 ^ 2 * A0) + q1 * (l1 ^ 2 * A1) - 2 * l * (q0 * (l0 * A0) + q1 * (l1 * A1))
        + l ^ 2 * (q0 * A0 + q1 * A1) := by ring
  rw [e3, e1, e2]
  have h4 : l * Df ≤ 1 * D := mul_le_mul hl' hDfD hDf zero_le_one
  have h5 : 0 ≤ l ^ 2 * D := mul_nonneg (sq_nonneg _) (hDf.trans hDfD)
  linarith [show 2 * l * (l * A - Df) = 2 * (l ^ 2 * A) - 2 * (l * Df) by ring,
    show l ^ 2 * (A - D) = l ^ 2 * A - l ^ 2 * D by ring]

/-- One node of the tree in the proof of Lemma 4: inequalities (4.1) and (4.2), combined with
`2xy ≤ α x² + y²/α`. Here `a i = V_{ui}(f)`, `b i = V_{ui}(g)`, `l i = λ_{ui}`, `l = λ_u`. -/
lemma lemma4_step {a0 a1 b0 b1 l0 l1 l e α : ℝ} (ha0 : 0 ≤ a0) (ha1 : 0 ≤ a1) (hb0 : 0 ≤ b0)
    (hb1 : 0 ≤ b1) (he : 0 ≤ e) (he' : e ≤ 1 / 4) (hα : 0 < α)
    (hl : 0 ≤ l) (hl' : l ≤ 1)
    (h0 : a0 = l0 * (a0 + b0)) (h1 : a1 = l1 * (a1 + b1))
    (h : F e a0 a1 = l * (F e a0 a1 + F e b0 b1)) :
    ∃ q0 q1 : ℝ, 0 ≤ q0 ∧ 0 ≤ q1 ∧ q0 + q1 = 1 ∧ q0 ≤ (1 + e) / 2 ∧ q1 ≤ (1 + e) / 2 ∧
      0 ≤ F e a0 a1 + F e b0 b1 - (q0 * (a0 + b0) + q1 * (a1 + b1)) ∧
      F e a0 a1 + F e b0 b1 - (q0 * (a0 + b0) + q1 * (a1 + b1)) ≤
        α / 2 * (q0 * (l0 ^ 2 * (a0 + b0)) + q1 * (l1 ^ 2 * (a1 + b1))
          - l ^ 2 * (F e a0 a1 + F e b0 b1)
          + 2 * (F e a0 a1 + F e b0 b1 - (q0 * (a0 + b0) + q1 * (a1 + b1))))
        + 32 / (9 * α) * e ^ 2 * (F e a0 a1 + F e b0 b1) := by
  -- signs that realize the maxima
  obtain ⟨σ, hσ, hσa, hFa⟩ := exists_sign e a0 a1
  obtain ⟨τ, hτ, hτb, hFb⟩ := exists_sign e b0 b1
  generalize hA : F e a0 a1 + F e b0 b1 = A at *
  -- the kernel `q = λ q^f + (1 - λ) q^g`
  obtain ⟨r, hr⟩ : ∃ r, r = l * σ + (1 - l) * τ := ⟨_, rfl⟩
  have hr1 : r ≤ 1 := by
    rcases hσ with h | h <;> rcases hτ with h' | h' <;> rw [hr, h, h'] <;> linarith
  have hr2 : -1 ≤ r := by
    rcases hσ with h | h <;> rcases hτ with h' | h' <;> rw [hr, h, h'] <;> linarith
  have hre1 : r * e ≤ e := by linarith [mul_le_mul_of_nonneg_right hr1 he]
  have hre2 : -e ≤ r * e := by linarith [mul_le_mul_of_nonneg_right hr2 he]
  obtain ⟨δ, hδ⟩ : ∃ δ, δ = (σ - τ) / 2 * e := ⟨_, rfl⟩
  have hδ1 : |δ| ≤ e := by
    rw [hδ, abs_mul, abs_of_nonneg he]
    have : |(σ - τ) / 2| ≤ 1 := by
      rcases hσ with h | h <;> rcases hτ with h' | h' <;> rw [h, h'] <;> norm_num
    linarith [mul_le_mul_of_nonneg_right this he]
  have hDf : F e a0 a1 - ((1 + r * e) / 2 * a0 + (1 - r * e) / 2 * a1)
      = (1 - l) * (δ * (a0 - a1)) := by rw [hFa, hδ, hr]; ring
  have hDg : F e b0 b1 - ((1 + r * e) / 2 * b0 + (1 - r * e) / 2 * b1)
      = l * (-δ * (b0 - b1)) := by rw [hFb, hδ, hr]; ring
  have hστ : 0 ≤ (1 - σ * τ) / 2 * e := by
    apply mul_nonneg _ he
    rcases hσ with h | h <;> rcases hτ with h' | h' <;> rw [h, h'] <;> norm_num
  have hσ2 : σ * σ = 1 := by rcases hσ with h | h <;> rw [h] <;> norm_num
  have hτ2 : τ * τ = 1 := by rcases hτ with h | h <;> rw [h] <;> norm_num
  have hDf0 : 0 ≤ δ * (a0 - a1) := by
    have h3 := mul_nonneg hστ hσa
    have h4 : (1 - σ * τ) / 2 * e * (σ * (a0 - a1)) = (σ - σ * σ * τ) / 2 * e * (a0 - a1) := by
      ring
    rw [h4, hσ2, one_mul] at h3
    rwa [hδ]
  have hDg0 : 0 ≤ -δ * (b0 - b1) := by
    have h3 := mul_nonneg hστ hτb
    have h4 : (1 - σ * τ) / 2 * e * (τ * (b0 - b1)) = -((σ * (τ * τ) - τ) / 2 * e) * (b0 - b1) := by
      ring
    rw [h4, hτ2, mul_one] at h3
    rwa [hδ]
  have hDf' : 0 ≤ (1 - l) * (δ * (a0 - a1)) := mul_nonneg (by linarith) hDf0
  have hDg' : 0 ≤ l * (-δ * (b0 - b1)) := mul_nonneg hl hDg0
  have hDsum : A - ((1 + r * e) / 2 * (a0 + b0) + (1 - r * e) / 2 * (a1 + b1))
      = (1 - l) * (δ * (a0 - a1)) + l * (-δ * (b0 - b1)) := by
    rw [← hDf, ← hDg, ← hA]; ring
  refine ⟨(1 + r * e) / 2, (1 - r * e) / 2, by linarith, by linarith, by ring, by linarith,
    by linarith, by rw [hDsum]; linarith, ?_⟩
  obtain ⟨q0, hq0⟩ : ∃ q0, q0 = (1 + r * e) / 2 := ⟨_, rfl⟩
  obtain ⟨q1, hq1⟩ : ∃ q1, q1 = (1 - r * e) / 2 := ⟨_, rfl⟩
  rw [← hq0, ← hq1] at hDf hDsum ⊢
  obtain ⟨D, hD⟩ : ∃ D, D = A - (q0 * (a0 + b0) + q1 * (a1 + b1)) := ⟨_, rfl⟩
  rw [← hD] at hDsum ⊢
  -- identity for `D`
  have hDid : D = δ * ((l0 - l) * (a0 + b0) - (l1 - l) * (a1 + b1)) := by
    rw [hDsum, sub_mul l0 l, sub_mul l1 l, ← h0, ← h1]; ring
  have h41 := lemma4_real1 (x0 := l0 - l) (x1 := l1 - l) (add_nonneg ha0 hb0) (add_nonneg ha1 hb1)
    he hα (by rw [hq0]; linarith : 3 / 8 ≤ q0) (by rw [hq1]; linarith : 3 / 8 ≤ q1) hδ1
  rw [← hDid] at h41
  have h42 := lemma4_real2 (q0 := q0) (q1 := q1) (A0 := a0 + b0) (A1 := a1 + b1) (l0 := l0)
    (l1 := l1) (A := A) (D := D) (Df := (1 - l) * (δ * (a0 - a1))) hl'
    (by rw [← h0, ← h1, ← hDf, ← h]; ring) (by rw [hD]; ring) hDf' (by rw [hDsum]; linarith)
  have h43 : q0 * (a0 + b0) + q1 * (a1 + b1) ≤ A := by linarith
  have h44 : 0 ≤ 32 / (9 * α) * e ^ 2 := by positivity
  have h45 := mul_le_mul_of_nonneg_left h43 h44
  have h46 := mul_le_mul_of_nonneg_left h42 (by positivity : 0 ≤ α / 2)
  linarith

/-- The invariant that is propagated from the leaves to the node `s` in the proof of Lemma 4.
`S = E[A(L)]` and `W = E[λ(L)² A(L)]` in the notation of the paper; `tb m` is a bound for
`∑_{l > m} η_l²`. -/
lemma lemma4_aux {f g : Fn L} (hf : ∀ t, 0 ≤ f t) (hg : ∀ t, 0 ≤ g t) {tb : ℕ → ℝ} {m₀ : ℕ}
    (htb0 : ∀ m, m₀ ≤ m → 0 ≤ tb m)
    (htb : ∀ m, m₀ ≤ m → η (m + 1) ^ 2 + tb (m + 1) ≤ tb m) {α : ℝ} (hα : 0 < α) :
    ∀ (d : ℕ) (s : List Bool), m₀ ≤ s.length →
    ∃ S W : ℝ, S ≤ V (f + g) d s ∧ W ≤ S ∧ S ≤ V f d s + V g d s ∧
      (1 - α) * (V f d s + V g d s - S)
        + α / 2 * ((V f d s / (V f d s + V g d s)) ^ 2 * (V f d s + V g d s))
      ≤ α / 2 * W + 32 / (9 * α) * tb s.length * (V f d s + V g d s) := by
  -- the ratio `λ`
  have ratio : ∀ {a b : ℝ}, 0 ≤ a → 0 ≤ b → 0 ≤ a / (a + b) ∧ a / (a + b) ≤ 1 ∧
      a = a / (a + b) * (a + b) := by
    intro a b ha hb
    refine ⟨by positivity, div_le_one_of_le₀ (by linarith) (by linarith), ?_⟩
    rcases eq_or_ne (a + b) 0 with h | h
    · have : a = 0 := by linarith
      simp [this]
    · field_simp
  intro d
  induction d with
  | zero =>
    intro s hs
    have h1 : V f 0 s = f (leaf L s) := abs_of_nonneg (hf _)
    have h2 : V g 0 s = g (leaf L s) := abs_of_nonneg (hg _)
    have h3 : V (f + g) 0 s = f (leaf L s) + g (leaf L s) :=
      abs_of_nonneg (add_nonneg (hf _) (hg _))
    obtain ⟨r1, r2, -⟩ := ratio (hf (leaf L s)) (hg (leaf L s))
    rw [h1, h2, h3]
    set A := f (leaf L s) + g (leaf L s)
    set l := f (leaf L s) / A
    have hA : 0 ≤ A := add_nonneg (hf _) (hg _)
    refine ⟨A, l ^ 2 * A, le_rfl, ?_, le_rfl, ?_⟩
    · have : l ^ 2 ≤ 1 := pow_le_one₀ r1 r2
      nlinarith
    · have : 0 ≤ 32 / (9 * α) * tb s.length * A := by
        have := htb0 _ hs; positivity
      linarith
  | succ d ih =>
    intro s hs
    obtain ⟨S0, W0, hS0, hW0, hSA0, hI0⟩ := ih (s ++ [false]) (by simp; omega)
    obtain ⟨S1, W1, hS1, hW1, hSA1, hI1⟩ := ih (s ++ [true]) (by simp; omega)
    simp only [List.length_append, List.length_cons, List.length_nil, zero_add] at hI0 hI1
    rw [V_succ, V_succ, V_succ]
    set e := η (s.length + 1) with he
    have ha0 := V_nonneg f d (s ++ [false])
    have ha1 := V_nonneg f d (s ++ [true])
    have hb0 := V_nonneg g d (s ++ [false])
    have hb1 := V_nonneg g d (s ++ [true])
    set a0 := V f d (s ++ [false])
    set a1 := V f d (s ++ [true])
    set b0 := V g d (s ++ [false])
    set b1 := V g d (s ++ [true])
    have hFa : 0 ≤ F e a0 a1 := F_nonneg (η_nonneg _) ha0 ha1
    have hFb : 0 ≤ F e b0 b1 := F_nonneg (η_nonneg _) hb0 hb1
    obtain ⟨-, -, r0⟩ := ratio ha0 hb0
    obtain ⟨-, -, r1⟩ := ratio ha1 hb1
    obtain ⟨r2, r3, r4⟩ := ratio hFa hFb
    obtain ⟨q0, q1, hq0, hq1, hq, hq0', hq1', hD0, hD⟩ :=
      lemma4_step ha0 ha1 hb0 hb1 (η_nonneg (s.length + 1)) (η_le _) hα r2 r3 r0 r1 r4
    refine ⟨q0 * S0 + q1 * S1, q0 * W0 + q1 * W1, ?_, ?_, ?_, ?_⟩
    · calc q0 * S0 + q1 * S1 ≤ q0 * V (f + g) d (s ++ [false]) + q1 * V (f + g) d (s ++ [true]) :=
            add_le_add (mul_le_mul_of_nonneg_left hS0 hq0) (mul_le_mul_of_nonneg_left hS1 hq1)
        _ ≤ _ := le_F hq hq0' hq1'
    · exact add_le_add (mul_le_mul_of_nonneg_left hW0 hq0) (mul_le_mul_of_nonneg_left hW1 hq1)
    · have h1 := mul_le_mul_of_nonneg_left hSA0 hq0
      have h2 := mul_le_mul_of_nonneg_left hSA1 hq1
      linarith
    · rw [← he] at hD hD0
      have h1 := mul_le_mul_of_nonneg_left hI0 hq0
      have h2 := mul_le_mul_of_nonneg_left hI1 hq1
      set A := F e a0 a1 + F e b0 b1
      set l := F e a0 a1 / A
      set l0 := a0 / (a0 + b0)
      set l1 := a1 / (a1 + b1)
      set k := 32 / (9 * α) with hk
      have hk0 : 0 ≤ k := by positivity
      have hA : 0 ≤ A := by positivity
      have h3 : k * (e ^ 2 + tb (s.length + 1)) * A ≤ k * tb s.length * A :=
        mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (htb _ hs) hk0) hA
      have h4 : k * tb (s.length + 1) * (q0 * (a0 + b0) + q1 * (a1 + b1))
          ≤ k * tb (s.length + 1) * A :=
        mul_le_mul_of_nonneg_left (by linarith) (mul_nonneg hk0 (htb0 _ (by omega)))
      nlinarith

/-- **Lemma 4**, general form: if `ε² ≥ tb |s|`, where `tb m` bounds `∑_{l > m} η_l²`, then
`V_s(f + g) ≥ (1 - 4 ε) (V_s(f) + V_s(g))` for `f, g ≥ 0`. -/
lemma lemma4_general {f g : Fn L} (hf : ∀ t, 0 ≤ f t) (hg : ∀ t, 0 ≤ g t) {tb : ℕ → ℝ} {m₀ : ℕ}
    (htb0 : ∀ m, m₀ ≤ m → 0 ≤ tb m)
    (htb : ∀ m, m₀ ≤ m → η (m + 1) ^ 2 + tb (m + 1) ≤ tb m) (d : ℕ) {s : List Bool}
    (hs : m₀ ≤ s.length) {ε : ℝ} (hε : 0 < ε) (hε2 : tb s.length ≤ ε ^ 2) :
    (1 - 4 * ε) * (V f d s + V g d s) ≤ V (f + g) d s := by
  obtain ⟨S, W, h1, h2, h3, h4⟩ := lemma4_aux hf hg htb0 htb (α := 2 * ε) (by linarith) d s hs
  have hA : 0 ≤ V f d s + V g d s := add_nonneg (V_nonneg _ _ _) (V_nonneg _ _ _)
  set A := V f d s + V g d s
  have h5 : 0 ≤ 2 * ε / 2 * ((V f d s / A) ^ 2 * A) := by positivity
  have h6 : 32 / (9 * (2 * ε)) * tb s.length * A ≤ 16 / 9 * ε * A := by
    apply mul_le_mul_of_nonneg_right _ hA
    calc 32 / (9 * (2 * ε)) * tb s.length ≤ 32 / (9 * (2 * ε)) * ε ^ 2 :=
          mul_le_mul_of_nonneg_left hε2 (by positivity)
      _ = 16 / 9 * ε := by field_simp; ring
  have hV := V_nonneg (f + g) d s
  rcases le_total (1 - 4 * ε) 0 with h | h
  · exact (mul_nonpos_of_nonpos_of_nonneg h hA).trans hV
  · refine le_trans ?_ h1
    have h7 : (1 - 34 / 9 * ε) * A ≤ (1 - ε) * S := by
      have := mul_le_mul_of_nonneg_left h2 hε.le
      nlinarith
    have h8 : (1 - ε) * ((1 - 4 * ε) * A) ≤ (1 - 34 / 9 * ε) * A := by
      rw [← mul_assoc]
      refine mul_le_mul_of_nonneg_right ?_ hA
      nlinarith
    exact le_of_mul_le_mul_left (h8.trans h7) (by linarith)

/-- **Lemma 4** in the form that is used: `∑_{l > m} η_l² ≤ 1/(16 m)`. -/
lemma lemma4 {f g : Fn L} (hf : ∀ t, 0 ≤ f t) (hg : ∀ t, 0 ≤ g t) (d : ℕ) {s : List Bool}
    (hs : 1 ≤ s.length) {ε : ℝ} (hε : 0 < ε) (hε2 : 1 / (16 * (s.length : ℝ)) ≤ ε ^ 2) :
    (1 - 4 * ε) * (V f d s + V g d s) ≤ V (f + g) d s := by
  refine lemma4_general hf hg (tb := fun m => 1 / (16 * (m : ℝ))) (m₀ := 1)
    (fun m _ => by positivity) (fun m hm => ?_) d hs hε hε2
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  unfold η
  push_cast
  rw [div_pow, one_pow, div_add_div _ _ (by positivity) (by positivity),
    div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_pos hm' hm', mul_pos (mul_pos hm' hm') hm']

/-! ### The expectation with respect to the optimal admissible measure -/

/-- `E_Q[h | s]`, where `Q` is the admissible measure that is optimal for `θ` (1.3). -/
noncomputable def EQ (θ h : Fn L) : ℕ → List Bool → ℝ
  | 0, s => h (leaf L s)
  | d + 1, s =>
      let σ : ℝ := if V θ d (s ++ [true]) ≤ V θ d (s ++ [false]) then 1 else -1
      (1 + σ * η (s.length + 1)) / 2 * EQ θ h d (s ++ [false])
        + (1 - σ * η (s.length + 1)) / 2 * EQ θ h d (s ++ [true])

/-- The kernel of the optimal measure. -/
lemma EQ_succ (θ : Fn L) (d : ℕ) (s : List Bool) : ∃ q0 q1 : ℝ, 0 ≤ q0 ∧ 0 ≤ q1 ∧ q0 + q1 = 1 ∧
    q0 ≤ (1 + η (s.length + 1)) / 2 ∧ q1 ≤ (1 + η (s.length + 1)) / 2 ∧
    V θ (d + 1) s = q0 * V θ d (s ++ [false]) + q1 * V θ d (s ++ [true]) ∧
    ∀ h : Fn L, EQ θ h (d + 1) s = q0 * EQ θ h d (s ++ [false]) + q1 * EQ θ h d (s ++ [true]) := by
  have h1 := η_nonneg (s.length + 1)
  have h2 := η_le (s.length + 1)
  by_cases hc : V θ d (s ++ [true]) ≤ V θ d (s ++ [false])
  · refine ⟨(1 + 1 * η (s.length + 1)) / 2, (1 - 1 * η (s.length + 1)) / 2, by linarith,
      by linarith, by ring, by linarith, by linarith, ?_, fun h => ?_⟩
    · rw [V_succ, F, abs_of_nonneg (by linarith)]; ring
    · simp only [EQ, ite_eq_left hc]
  · refine ⟨(1 + (-1) * η (s.length + 1)) / 2, (1 - (-1) * η (s.length + 1)) / 2, by linarith,
      by linarith, by ring, by linarith, by linarith, ?_, fun h => ?_⟩
    · rw [V_succ, F, abs_of_nonpos (by linarith)]; ring
    · simp only [EQ, ite_eq_right hc]

lemma EQ_add (θ h k : Fn L) (d : ℕ) (s : List Bool) :
    EQ θ (h + k) d s = EQ θ h d s + EQ θ k d s := by
  induction d generalizing s with
  | zero => rfl
  | succ d ih =>
    obtain ⟨q0, q1, -, -, -, -, -, -, H⟩ := EQ_succ θ d s
    rw [H, H, H, ih, ih]; ring

lemma EQ_smul (θ h : Fn L) (c : ℝ) (d : ℕ) (s : List Bool) :
    EQ θ (c • h) d s = c * EQ θ h d s := by
  induction d generalizing s with
  | zero => rfl
  | succ d ih =>
    obtain ⟨q0, q1, -, -, -, -, -, -, H⟩ := EQ_succ θ d s
    rw [H, H, ih, ih]; ring

lemma EQ_zero (θ : Fn L) (d : ℕ) (s : List Bool) : EQ θ 0 d s = 0 := by
  have := EQ_smul θ 0 0 d s
  rwa [zero_smul, zero_mul] at this

lemma EQ_sum {ι : Type*} (θ : Fn L) (A : Finset ι) (h : ι → Fn L) (d : ℕ) (s : List Bool) :
    EQ θ (∑ i ∈ A, h i) d s = ∑ i ∈ A, EQ θ (h i) d s := by
  classical
  induction A using Finset.induction_on with
  | empty => simp [EQ_zero]
  | insert a A ha ih => rw [Finset.sum_insert ha, Finset.sum_insert ha, EQ_add, ih]

lemma EQ_mono (θ : Fn L) {h k : Fn L} : ∀ (d : ℕ) (s : List Bool), s.length + d = L →
    (∀ t, Below s t → h t ≤ k t) → EQ θ h d s ≤ EQ θ k d s := by
  intro d
  induction d with
  | zero => intro s hs H; exact H _ (below_leaf hs)
  | succ d ih =>
    intro s hs H
    obtain ⟨q0, q1, hq0, hq1, -, -, -, -, HE⟩ := EQ_succ θ d s
    rw [HE, HE]
    exact add_le_add
      (mul_le_mul_of_nonneg_left (ih _ (by simp; omega) fun t ht => H t ht.of_child) hq0)
      (mul_le_mul_of_nonneg_left (ih _ (by simp; omega) fun t ht => H t ht.of_child) hq1)

lemma EQ_congr (θ : Fn L) {h k : Fn L} {d : ℕ} {s : List Bool} (hs : s.length + d = L)
    (H : ∀ t, Below s t → h t = k t) : EQ θ h d s = EQ θ k d s :=
  le_antisymm (EQ_mono θ d s hs fun t ht => (H t ht).le) (EQ_mono θ d s hs fun t ht => (H t ht).ge)

lemma EQ_nonneg (θ : Fn L) {h : Fn L} {d : ℕ} {s : List Bool} (hs : s.length + d = L)
    (H : ∀ t, Below s t → 0 ≤ h t) : 0 ≤ EQ θ h d s := by
  rw [← EQ_zero θ d s]; exact EQ_mono θ d s hs H

/-- (1.2), left inequality of Lemma 5: `|E_Q[h|s]| ≤ V_s(h)`. -/
lemma abs_EQ_le (θ h : Fn L) (d : ℕ) (s : List Bool) : |EQ θ h d s| ≤ V h d s := by
  induction d generalizing s with
  | zero => exact le_rfl
  | succ d ih =>
    obtain ⟨q0, q1, hq0, hq1, hq, hq0', hq1', -, H⟩ := EQ_succ θ d s
    rw [H, V_succ]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul, abs_of_nonneg hq0, abs_of_nonneg hq1]
    exact (add_le_add (mul_le_mul_of_nonneg_left (ih _) hq0)
      (mul_le_mul_of_nonneg_left (ih _) hq1)).trans (le_F hq hq0' hq1')

/-- `Q` is optimal for `θ`: `E_Q[θ|s] = V_s(θ)`. -/
lemma EQ_self {θ : Fn L} (hθ : ∀ t, 0 ≤ θ t) (d : ℕ) (s : List Bool) : EQ θ θ d s = V θ d s := by
  induction d generalizing s with
  | zero => exact (abs_of_nonneg (hθ _)).symm
  | succ d ih =>
    obtain ⟨q0, q1, -, -, -, -, -, HV, H⟩ := EQ_succ θ d s
    rw [H, HV, ih, ih]

/-- **Lemma 5.** For every `β > 0` there is a level `m` such that for all `L`, all `θ ≥ 0` and all
nodes `s` of level `min m L`: if `0 ≤ h ≤ M θ`, then `V_s(h) ≤ E_Q[h|s] + M β V_s(θ)`. -/
lemma lemma5 {β : ℝ} (hβ : 0 < β) : ∃ m : ℕ, ∀ (L : ℕ) (θ h : Fn L) (M : ℝ) (s : List Bool),
    (∀ t, 0 ≤ θ t) → 0 ≤ M → (∀ t, 0 ≤ h t) → (∀ t, h t ≤ M * θ t) → s.length = min m L →
    V h (L - min m L) s ≤ EQ θ h (L - min m L) s + M * β * V θ (L - min m L) s := by
  -- `4 ε = β' / 2` with `β' = min β 1`
  set b := min β 1 with hb
  have hb0 : 0 < b := lt_min hβ one_pos
  have hb1 : b ≤ 1 := min_le_right _ _
  obtain ⟨m, hm⟩ := exists_nat_gt (4 / b ^ 2)
  have hm0 : (0 : ℝ) < m := lt_trans (by positivity) hm
  have hm1 : 1 ≤ m := by exact_mod_cast hm0
  refine ⟨m, fun L θ h M s hθ hM h0 h1 hs => ?_⟩
  have hVθ := V_nonneg θ (L - min m L) s
  rcases le_total L m with hLm | hLm
  · -- the nodes are leaves
    rw [min_eq_right hLm, Nat.sub_self] at hVθ ⊢
    have e1 : V h 0 s = EQ θ h 0 s := abs_of_nonneg (h0 _)
    rw [e1]
    have : 0 ≤ M * β * V θ 0 s := by positivity
    linarith
  · rw [min_eq_left hLm] at hs hVθ ⊢
    set d := L - m
    have hsum : s.length + d = L := by omega
    have h4 := lemma4 (f := h) (g := M • θ - h) h0
      (fun t => by simpa using h1 t) d (s := s) (by omega) (ε := b / 8) (by positivity) (by
        rw [hs, div_le_iff₀ (by positivity)]
        rw [div_lt_iff₀ (by positivity)] at hm
        nlinarith)
    have h5 : h + (M • θ - h) = M • θ := by abel
    rw [h5, V_smul, abs_of_nonneg hM] at h4
    have h6 : M * V θ d s - EQ θ h d s ≤ V (M • θ - h) d s := by
      have h7 := (le_abs_self _).trans (abs_EQ_le θ (M • θ - h) d s)
      have h8 : EQ θ (M • θ - h) d s = M * V θ d s - EQ θ h d s := by
        have h9 := EQ_add θ (M • θ - h) h d s
        rw [sub_add_cancel, EQ_smul, EQ_self hθ] at h9
        linarith
      rwa [h8] at h7
    set v := V h d s
    set E := EQ θ h d s
    set T := V θ d s
    have hMT : 0 ≤ M * T := mul_nonneg hM hVθ
    -- `(1 - b/2) (v + M T - E) ≤ M T`
    have h10 : (1 - b / 2) * (v + (M * T - E)) ≤ M * T := by
      have h11 : (1 - 4 * (b / 8)) = 1 - b / 2 := by ring
      rw [h11] at h4
      exact (mul_le_mul_of_nonneg_left (by linarith) (by linarith)).trans h4
    have h12 : v + (M * T - E) ≤ (1 + b) * (M * T) := by
      have h13 : 1 ≤ (1 + b) * (1 - b / 2) := by nlinarith
      by_contra hcon
      push Not at hcon
      have h14 : 0 ≤ (1 + b) * (M * T) := by positivity
      have h15 : (1 - b / 2) * ((1 + b) * (M * T)) < (1 - b / 2) * (v + (M * T - E)) :=
        mul_lt_mul_of_pos_left hcon (by linarith)
      nlinarith [mul_le_mul_of_nonneg_right h13 hMT]
    have h16 : b * (M * T) ≤ β * (M * T) := mul_le_mul_of_nonneg_right (min_le_left _ _) hMT
    nlinarith

end DPPDuals
