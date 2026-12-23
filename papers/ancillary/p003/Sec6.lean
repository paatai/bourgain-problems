import Mathlib

/-!
Section 6 of the paper (frozen text 9d15ef1e): negligible sets, stable sets, the forced closure,
Lemmas 15, 16, 17 and Proposition 18.  The property (g3) is kept abstract: `G H` stands for
"H is finite-dimensional and has a basis with constant at most 14".
A good step (y_i,h_i) is given by the finite set of its pairs.
-/

set_option autoImplicit false

open Set Filter Topology

namespace P003

variable {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]

/-- the second coordinates of `s` form a `(k,ε)`-null family (Section 5.1) -/
def NullSet (k : ℕ) (ε : ℝ) (s : Set (X × X)) : Prop :=
  ∀ f : Fin k → (X →L[ℝ] ℝ), (∀ j, ‖f j‖ ≤ 1) → ∃ p ∈ s, ∀ j, |f j p.2| ≤ ε

/-- a good `(Γ,k,ε)`-step from `x` (Section 5.2) -/
structure GoodStep (K : Set X) (G : Submodule ℝ X → Prop) (Γ : Set (X →L[ℝ] ℝ)) (k : ℕ) (ε : ℝ)
    (x : X) (s : Set (X × X)) : Prop where
  fin : s.Finite
  memK : ∀ p ∈ s, p.1 ∈ K
  g1 : ∀ p ∈ s, ‖x + p.2 - p.1‖ ≤ ε
  g2 : NullSet k ε s
  g3 : ∃ H : Submodule ℝ X, G H ∧ (∀ g ∈ Γ, ∀ h ∈ H, g h = 0) ∧ ∀ p ∈ s, p.2 ∈ H

/-- Lemma 13(b) -/
lemma null_union {k₁ k₂ : ℕ} {ε : ℝ} {s : Set (X × X)} (h : NullSet (k₁ + k₂) ε s)
    (A B : Set (X × X)) (hs : s ⊆ A ∪ B) : NullSet k₁ ε (s ∩ A) ∨ NullSet k₂ ε (s ∩ B) := by
  by_contra hcon
  rw [not_or] at hcon
  obtain ⟨h1, h2⟩ := hcon
  unfold NullSet at h1 h2
  push Not at h1 h2
  obtain ⟨f1, hf1, h1⟩ := h1
  obtain ⟨f2, hf2, h2⟩ := h2
  obtain ⟨p, hp, hpj⟩ := h (Fin.append f1 f2) (by
    intro j
    refine Fin.addCases (fun i => ?_) (fun i => ?_) j
    · simpa using hf1 i
    · simpa using hf2 i)
  rcases hs hp with hA | hB
  · obtain ⟨j, hj⟩ := h1 p ⟨hp, hA⟩
    have := hpj (Fin.castAdd k₂ j)
    simp only [Fin.append_left] at this
    linarith
  · obtain ⟨j, hj⟩ := h2 p ⟨hp, hB⟩
    have := hpj (Fin.natAdd k₁ j)
    simp only [Fin.append_right] at this
    linarith

lemma NullSet.mono_eps {k : ℕ} {ε ε' : ℝ} {s : Set (X × X)} (h : NullSet k ε s) (he : ε ≤ ε') :
    NullSet k ε' s := by
  intro f hf
  obtain ⟨p, hp, hj⟩ := h f hf
  exact ⟨p, hp, fun j => (hj j).trans he⟩

section

variable (K : Set X) (G : Submodule ℝ X → Prop)

/-- negligible at `(x,ε)` (Section 6.1) -/
def Negl (x : X) (ε : ℝ) (Y : Set X) : Prop :=
  ∃ (Γ : Set (X →L[ℝ] ℝ)) (k : ℕ), Γ.Finite ∧
    ∀ s, GoodStep K G Γ k ε x s → ¬ ∀ p ∈ s, p.1 ∈ Y

variable {K G}

/-- the empty set is negligible -/
lemma negl_empty (x : X) (ε : ℝ) : Negl K G x ε ∅ := by
  refine ⟨∅, 0, finite_empty, fun s hs h => ?_⟩
  obtain ⟨p, hp, _⟩ := hs.g2 (fun _ => 0) (fun j => j.elim0)
  exact h p hp

/-- Lemma 15(a), subsets -/
lemma Negl.mono {x : X} {ε : ℝ} {Y Y' : Set X} (h : Negl K G x ε Y) (hY : Y' ⊆ Y) :
    Negl K G x ε Y' := by
  obtain ⟨Γ, k, hΓ, h⟩ := h
  exact ⟨Γ, k, hΓ, fun s hs h' => h s hs fun p hp => hY (h' p hp)⟩

/-- Lemma 15(a), unions -/
lemma Negl.union {x : X} {ε : ℝ} {Y₁ Y₂ : Set X} (h₁ : Negl K G x ε Y₁) (h₂ : Negl K G x ε Y₂) :
    Negl K G x ε (Y₁ ∪ Y₂) := by
  obtain ⟨Γ₁, k₁, hΓ₁, h₁⟩ := h₁
  obtain ⟨Γ₂, k₂, hΓ₂, h₂⟩ := h₂
  refine ⟨Γ₁ ∪ Γ₂, k₁ + k₂, hΓ₁.union hΓ₂, fun s hs h => ?_⟩
  obtain ⟨H, hG, hΓ, hH⟩ := hs.g3
  rcases null_union hs.g2 {p | p.1 ∈ Y₁} {p | p.1 ∈ Y₂} (fun p hp => h p hp) with hn | hn
  · refine h₁ (s ∩ {p | p.1 ∈ Y₁}) ⟨hs.fin.subset inter_subset_left, fun p hp => hs.memK p hp.1,
      fun p hp => hs.g1 p hp.1, hn, H, hG, fun g hg => hΓ g (Or.inl hg), fun p hp => hH p hp.1⟩
      (fun p hp => hp.2)
  · refine h₂ (s ∩ {p | p.1 ∈ Y₂}) ⟨hs.fin.subset inter_subset_left, fun p hp => hs.memK p hp.1,
      fun p hp => hs.g1 p hp.1, hn, H, hG, fun g hg => hΓ g (Or.inr hg), fun p hp => hH p hp.1⟩
      (fun p hp => hp.2)

/-- Lemma 15(b) -/
lemma Negl.move {x x' : X} {ε τ : ℝ} {Y : Set X} (hτ : 0 ≤ τ) (hx : ‖x - x'‖ ≤ τ)
    (h : Negl K G x (ε + τ) Y) : Negl K G x' ε Y := by
  obtain ⟨Γ, k, hΓ, h⟩ := h
  refine ⟨Γ, k, hΓ, fun s hs => h s ⟨hs.fin, hs.memK, fun p hp => ?_, hs.g2.mono_eps (by linarith),
    hs.g3⟩⟩
  have h1 := hs.g1 p hp
  calc ‖x + p.2 - p.1‖ = ‖(x - x') + (x' + p.2 - p.1)‖ := by congr 1; abel
    _ ≤ ‖x - x'‖ + ‖x' + p.2 - p.1‖ := norm_add_le _ _
    _ ≤ ε + τ := by linarith

variable (K G)

/-- the statement of Proposition 14 for `K`, with the function `ℓ` -/
def LocalSteps (ℓ : X → ℝ) : Prop :=
  ∀ x ∈ K, 0 < ℓ x ∧ ∀ (Γ : Set (X →L[ℝ] ℝ)) (k : ℕ) (ε : ℝ), Γ.Finite → 0 < ε →
    ∃ s, GoodStep K G Γ k ε x s ∧ ∀ p ∈ s, ℓ x ≤ ‖p.1 - x‖

variable {K G}

/-- Lemma 15(c) -/
lemma not_negl {ℓ : X → ℝ} (hℓ : LocalSteps K G ℓ) {x : X} (hx : x ∈ K) {ε : ℝ} (hε : 0 < ε) :
    ¬ Negl K G x ε {y | y ∈ K ∧ ℓ x ≤ ‖y - x‖} := by
  rintro ⟨Γ, k, hΓ, h⟩
  obtain ⟨s, hs, hl⟩ := (hℓ x hx).2 Γ k ε hΓ hε
  exact h s hs fun p hp => ⟨hs.memK p hp, hl p hp⟩

variable (K G)

/-- stable sets of states (Section 6.2) -/
def Stable (N : Set (X × ℝ)) : Prop :=
  (∀ q ∈ N, q.1 ∈ K ∧ 0 < q.2) ∧
  ∀ x b, (x, b) ∈ N → ∀ ε, 0 < ε → ε < b → Negl K G x ε {y | y ∈ K ∧ (y, b - ε) ∉ N}

/-- the state `q` can be forced into `F` -/
def CanForce (F : Set (X × ℝ)) (q : X × ℝ) : Prop :=
  ∃ ε, 0 < ε ∧ ε < q.2 ∧ ¬ Negl K G q.1 ε {y | y ∈ K ∧ (y, q.2 - ε) ∈ F}

/-- `F` is closed in `N` -/
def ClosedIn (N F : Set (X × ℝ)) : Prop := F ⊆ N ∧ ∀ q ∈ N, CanForce K G F q → q ∈ F

/-- the smallest set that contains `T` and is closed in `N` -/
def forced (N T : Set (X × ℝ)) : Set (X × ℝ) := ⋂₀ {F | T ⊆ F ∧ ClosedIn K G N F}

/-- the target set of Section 6.3 -/
def target (N : Set (X × ℝ)) (x : X) (b ρ c : ℝ) : Set (X × ℝ) :=
  {q | q ∈ N ∧ ρ ≤ ‖q.1 - x‖ ∧ b - c < q.2}

variable {K G}

lemma closedIn_self (N : Set (X × ℝ)) : ClosedIn K G N N := ⟨Subset.rfl, fun _ hq _ => hq⟩

lemma CanForce.mono {F F' : Set (X × ℝ)} (h : F ⊆ F') {q : X × ℝ} (hq : CanForce K G F q) :
    CanForce K G F' q := by
  obtain ⟨ε, h0, h1, h2⟩ := hq
  exact ⟨ε, h0, h1, fun hn => h2 (hn.mono fun y hy => ⟨hy.1, h hy.2⟩)⟩

lemma subset_forced (N T : Set (X × ℝ)) : T ⊆ forced K G N T :=
  fun _ hq _ hF => hF.1 hq

lemma forced_subset {N T : Set (X × ℝ)} (hT : T ⊆ N) : forced K G N T ⊆ N :=
  fun _ hq => hq N ⟨hT, closedIn_self N⟩

/-- the intersection is closed in `N` -/
lemma forced_closed {N T : Set (X × ℝ)} (hT : T ⊆ N) : ClosedIn K G N (forced K G N T) := by
  refine ⟨forced_subset hT, fun q hq hf F hF => hF.2.2 q hq (hf.mono ?_)⟩
  exact fun p hp => hp F hF

/-- Lemma 16 -/
lemma stable_diff {N T : Set (X × ℝ)} (hN : Stable K G N) (hT : T ⊆ N) :
    Stable K G (N \ forced K G N T) := by
  refine ⟨fun q hq => hN.1 q hq.1, fun x b hxb ε h0 h1 => ?_⟩
  have h2 := hN.2 x b hxb.1 ε h0 h1
  have h3 : Negl K G x ε {y | y ∈ K ∧ (y, b - ε) ∈ forced K G N T} := by
    by_contra hcon
    exact hxb.2 ((forced_closed hT).2 (x, b) hxb.1 ⟨ε, h0, h1, hcon⟩)
  refine (h2.union h3).mono ?_
  rintro y ⟨hy, hy'⟩
  by_cases hyN : (y, b - ε) ∈ N
  · right
    refine ⟨hy, ?_⟩
    by_contra hcon
    exact hy' ⟨hyN, hcon⟩
  · exact Or.inl ⟨hy, hyN⟩

/-- Lemma 17 -/
lemma stuck {N : Set (X × ℝ)} (hN : Stable K G N) {x₁ : X} {b₁ ρ c : ℝ} (h1 : (x₁, b₁) ∈ N)
    (hc : 0 < c) (hcb : c < b₁)
    (hnot : (x₁, b₁) ∉ forced K G N (target N x₁ b₁ ρ c)) :
    ∃ N', Stable K G N' ∧ (x₁, c) ∈ N' ∧
      ∀ x b, (x, b) ∈ N' → ‖x - x₁‖ < ρ ∧ (x, b₁ - c + b) ∈ N := by
  have hT : target N x₁ b₁ ρ c ⊆ N := fun q hq => hq.1
  have hM := stable_diff hN hT
  set M := N \ forced K G N (target N x₁ b₁ ρ c) with hMdef
  refine ⟨{q | 0 < q.2 ∧ (q.1, b₁ - c + q.2) ∈ M}, ⟨?_, ?_⟩, ?_, ?_⟩
  · rintro ⟨x, b⟩ ⟨hb, hq⟩
    exact ⟨(hM.1 _ hq).1, hb⟩
  · rintro x b ⟨hb, hq⟩ ε h0 hεb
    refine (hM.2 x (b₁ - c + b) hq ε h0 (by simp only at hb; linarith)).mono ?_
    rintro y ⟨hy, hy'⟩
    refine ⟨hy, fun hcon => hy' ⟨by simp only; linarith, ?_⟩⟩
    have : b₁ - c + (b - ε) = b₁ - c + b - ε := by ring
    simpa only [this] using hcon
  · refine ⟨hc, ?_⟩
    have : b₁ - c + c = b₁ := by ring
    simp only [this]
    exact ⟨h1, hnot⟩
  · rintro x b ⟨hb, hq⟩
    refine ⟨?_, hq.1⟩
    by_contra hcon
    rw [not_lt] at hcon
    refine hq.2 (subset_forced _ _ ⟨hq.1, hcon, ?_⟩)
    simp only at hb ⊢
    linarith

/-- the set of all states is stable -/
lemma stable_all : Stable K G {q : X × ℝ | q.1 ∈ K ∧ 0 < q.2} := by
  refine ⟨fun q hq => hq, fun x b hxb ε h0 h1 => (negl_empty x ε).mono ?_⟩
  rintro y ⟨hy, hy'⟩
  exact hy' ⟨hy, by simp only; linarith⟩

/-- Proposition 18 -/
theorem prop18 (hKc : IsComplete K) (hKne : K.Nonempty)
    (hdiam : ∀ x ∈ K, ∀ y ∈ K, ‖x - y‖ ≤ 1) {ℓ : X → ℝ} (hℓ : LocalSteps K G ℓ) :
    ∃ (N : Set (X × ℝ)) (x₀ : X) (b₀ ρ : ℝ), Stable K G N ∧ (x₀, b₀) ∈ N ∧ 0 < ρ ∧
      ∀ x b, (x, b) ∈ N → b₀ / 2 < b → ∀ c, 0 < c → c < b - b₀ / 2 →
        (x, b) ∈ forced K G N (target N x b ρ c) := by
  by_contra hfalse
  -- the negation, written out
  have hneg : ∀ (N : Set (X × ℝ)) (x₀ : X) (b₀ ρ : ℝ), Stable K G N → (x₀, b₀) ∈ N → 0 < ρ →
      ∃ x b c, (x, b) ∈ N ∧ b₀ / 2 < b ∧ 0 < c ∧ c < b - b₀ / 2 ∧
        (x, b) ∉ forced K G N (target N x b ρ c) := by
    intro N x₀ b₀ ρ hN h0 hρ
    by_contra hcon
    refine hfalse ⟨N, x₀, b₀, ρ, hN, h0, hρ, fun x b hxb hb c hc hcb => ?_⟩
    by_contra hno
    exact hcon ⟨x, b, c, hxb, hb, hc, hcb, hno⟩
  -- the objects `(N_j, x_j, b_j, ρ_j)`
  let St := {q : Set (X × ℝ) × X × ℝ × ℝ // Stable K G q.1 ∧ (q.2.1, q.2.2.1) ∈ q.1 ∧ 0 < q.2.2.2 ∧
    ∀ x b, (x, b) ∈ q.1 → ‖x - q.2.1‖ ≤ q.2.2.2}
  have hstep : ∀ q : St, ∃ q' : St, q'.1.2.2.2 ≤ q.1.2.2.2 / 8 ∧
      (∃ a, (q'.1.2.1, a) ∈ q.1.1 ∧ 2 * q'.1.2.2.2 < a) ∧
      (∀ x b, (x, b) ∈ q'.1.1 → ∃ b', (x, b') ∈ q.1.1) := by
    rintro ⟨⟨N, x, b, ρ⟩, hN, hx, hρ, hs⟩
    simp only at hN hx hρ hs
    have hb : 0 < b := (hN.1 _ hx).2
    have hm : 0 < min ρ b / 8 := by positivity
    obtain ⟨x', a, c, h1, h2, h3, h4, h5⟩ := hneg N x b (min ρ b / 8) hN hx hm
    obtain ⟨N', hN', h6, h7⟩ := stuck hN h1 h3 (by linarith) h5
    refine ⟨⟨⟨N', x', c, min ρ b / 8⟩, hN', h6, hm, fun y d hy => (h7 y d hy).1.le⟩, ?_, ?_, ?_⟩
    · simp only
      linarith [min_le_left ρ b]
    · refine ⟨a, h1, ?_⟩
      simp only
      linarith [min_le_right ρ b]
    · intro y d hy
      exact ⟨_, (h7 y d hy).2⟩
  obtain ⟨x₀, hx₀⟩ := hKne
  let q₀ : St := ⟨⟨{q : X × ℝ | q.1 ∈ K ∧ 0 < q.2}, x₀, 1, 1⟩, stable_all, ⟨hx₀, one_pos⟩, one_pos,
    fun x b hx => hdiam x hx.1 x₀ hx₀⟩
  choose nxt hn1 hn2 hn3 using hstep
  let sq : ℕ → St := fun n => Nat.rec q₀ (fun _ q => nxt q) n
  have hsq : ∀ n, sq (n + 1) = nxt (sq n) := fun n => rfl
  set N : ℕ → Set (X × ℝ) := fun n => (sq n).1.1 with hNdef
  set x : ℕ → X := fun n => (sq n).1.2.1 with hxdef
  set ρ : ℕ → ℝ := fun n => (sq n).1.2.2.2 with hρdef
  have hρpos : ∀ n, 0 < ρ n := fun n => (sq n).2.2.2.1
  have hNst : ∀ n, Stable K G (N n) := fun n => (sq n).2.1
  have hshrink : ∀ n y b, (y, b) ∈ N n → ‖y - x n‖ ≤ ρ n := fun n => (sq n).2.2.2.2
  have hxN : ∀ n, ∃ b, (x n, b) ∈ N n := fun n => ⟨_, (sq n).2.2.1⟩
  have hρ8 : ∀ n, ρ (n + 1) ≤ ρ n / 8 := fun n => hn1 (sq n)
  have hnext : ∀ n, ∃ a, (x (n + 1), a) ∈ N n ∧ 2 * ρ (n + 1) < a := fun n => hn2 (sq n)
  have hdown : ∀ n y b, (y, b) ∈ N (n + 1) → ∃ b', (y, b') ∈ N n := fun n => hn3 (sq n)
  have hdown' : ∀ j m, j ≤ m → ∀ y b, (y, b) ∈ N m → ∃ b', (y, b') ∈ N j := by
    intro j m hjm
    induction m, hjm using Nat.le_induction with
    | base => exact fun y b h => ⟨b, h⟩
    | succ m _ ih =>
      intro y b h
      obtain ⟨b', h'⟩ := hdown m y b h
      exact ih y b' h'
  have hdist : ∀ j m, j ≤ m → ‖x m - x j‖ ≤ ρ j := by
    intro j m hjm
    obtain ⟨b, hb⟩ := hxN m
    obtain ⟨b', hb'⟩ := hdown' j m hjm _ _ hb
    exact hshrink j _ _ hb'
  have hρpow : ∀ n, ρ n ≤ (1 / 8 : ℝ) ^ n := by
    intro n
    induction n with
    | zero => simp [hρdef, sq, q₀]
    | succ n ih =>
      calc ρ (n + 1) ≤ ρ n / 8 := hρ8 n
        _ ≤ (1 / 8 : ℝ) ^ n / 8 := by linarith
        _ = (1 / 8 : ℝ) ^ (n + 1) := by ring
  have hρ0 : Tendsto ρ atTop (𝓝 0) :=
    squeeze_zero (fun n => (hρpos n).le) hρpow
      (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num))
  have hxK : ∀ n, x n ∈ K := by
    intro n
    obtain ⟨b, hb⟩ := hxN n
    exact ((hNst n).1 _ hb).1
  have hcauchy : CauchySeq x := by
    refine cauchySeq_of_le_tendsto_0 (fun n => 2 * ρ n) (fun n m k hn hm => ?_) (by simpa using hρ0.const_mul 2)
    rw [dist_eq_norm]
    calc ‖x n - x m‖ = ‖(x n - x k) - (x m - x k)‖ := by congr 1; abel
      _ ≤ ‖x n - x k‖ + ‖x m - x k‖ := norm_sub_le _ _
      _ ≤ 2 * ρ k := by linarith [hdist k n hn, hdist k m hm]
  obtain ⟨y, hyK, hy⟩ := cauchySeq_tendsto_of_isComplete hKc hxK hcauchy
  have hylim : ∀ j, ‖y - x j‖ ≤ ρ j := by
    intro j
    refine le_of_tendsto ((hy.sub_const (x j)).norm) ?_
    filter_upwards [eventually_ge_atTop j] with m hm using hdist j m hm
  have hℓy : 0 < ℓ y := (hℓ y hyK).1
  obtain ⟨j, hj⟩ : ∃ j, 2 * ρ j < ℓ y := by
    have h2 : Tendsto (fun n => 2 * ρ n) atTop (𝓝 0) := by simpa using hρ0.const_mul 2
    exact (h2.eventually (gt_mem_nhds hℓy)).exists
  obtain ⟨a, ha, ha2⟩ := hnext j
  have hρ' := hρpos (j + 1)
  -- `Y` is negligible at `(x_{j+1}, 2ρ_{j+1})`
  have hY1 : Negl K G (x (j + 1)) (2 * ρ (j + 1)) {z | z ∈ K ∧ ρ j < ‖z - x j‖} := by
    refine ((hNst j).2 _ a ha (2 * ρ (j + 1)) (by linarith) ha2).mono ?_
    rintro z ⟨hz, hz'⟩
    refine ⟨hz, fun hcon => ?_⟩
    have := hshrink j _ _ hcon
    exact absurd hz' (not_lt.mpr this)
  -- and hence at `(y, ρ_{j+1})`
  have hY2 : Negl K G y (ρ (j + 1)) {z | z ∈ K ∧ ρ j < ‖z - x j‖} := by
    refine Negl.move (x := x (j + 1)) (τ := ρ (j + 1)) hρ'.le ?_ ?_
    · rw [norm_sub_rev]; exact hylim (j + 1)
    · have : ρ (j + 1) + ρ (j + 1) = 2 * ρ (j + 1) := by ring
      rw [this]; exact hY1
  refine not_negl hℓ hyK hρ' (hY2.mono ?_)
  rintro z ⟨hz, hz'⟩
  refine ⟨hz, ?_⟩
  have h1 := hylim j
  have h2 : ‖z - y‖ ≤ ‖z - x j‖ + ‖y - x j‖ := by
    calc ‖z - y‖ = ‖(z - x j) - (y - x j)‖ := by congr 1; abel
      _ ≤ _ := norm_sub_le _ _
  linarith

end

end P003

#print axioms P003.prop18
