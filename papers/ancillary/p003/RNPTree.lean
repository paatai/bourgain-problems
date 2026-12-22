import Mathlib
import RNPStep

/-!
The infinite construction (Section 3.5 of the paper).  `TreeData` corresponds to Proposition 7.  It lists the
properties of the result that are used later; the functionals and the finite-dimensional spaces of the construction
do not occur in it.
-/

set_option autoImplicit false

open Set Filter Topology

namespace P003

universe u

variable {X : Type u} [NormedAddCommGroup X] [NormedSpace ℝ X] {𝒞 : Set (Set X)} {κ : ℝ}

/-- the span of the spaces `U k`, `m ≤ k < n` -/
def RU (U : ℕ → Submodule ℝ X) (m n : ℕ) : Submodule ℝ X := ⨆ k ∈ Finset.Ico m n, U k

lemma le_RU (U : ℕ → Submodule ℝ X) {m n k : ℕ} (h1 : m ≤ k) (h2 : k < n) : U k ≤ RU U m n :=
  le_iSup₂_of_le k (Finset.mem_Ico.mpr ⟨h1, h2⟩) le_rfl

lemma RU_le {U : ℕ → Submodule ℝ X} {m n : ℕ} {S : Submodule ℝ X} (h : ∀ k, m ≤ k → k < n → U k ≤ S) :
    RU U m n ≤ S :=
  iSup₂_le fun k hk => h k (Finset.mem_Ico.mp hk).1 (Finset.mem_Ico.mp hk).2

lemma RU_mono (U : ℕ → Submodule ℝ X) {m m' n n' : ℕ} (h1 : m' ≤ m) (h2 : n ≤ n') : RU U m n ≤ RU U m' n' :=
  RU_le fun _ hk hk' => le_RU U (h1.trans hk) (hk'.trans_le h2)

lemma RU_succ (U : ℕ → Submodule ℝ X) {m n : ℕ} : RU U m (n + 1) ≤ RU U m n ⊔ U n := by
  refine RU_le fun k hk hk' => ?_
  rcases Nat.lt_succ_iff_lt_or_eq.mp hk' with h | rfl
  · exact le_sup_of_le_left (le_RU U hk h)
  · exact le_sup_right

/-- a chain of finite-dimensional spaces with `‖v‖ ≤ (t_n/t_{n+1})‖v+u‖` is `2`-monotone -/
lemma chain {U V : ℕ → Submodule ℝ X} (hV : ∀ n, V n ≤ V (n + 1)) (hU : ∀ n, U n ≤ V (n + 1))
    (h : ∀ n, ∀ v ∈ V n, ∀ u ∈ U n, ‖v‖ ≤ tt n / tt (n + 1) * ‖v + u‖) :
    ∀ m n, m ≤ n → ∀ v ∈ RU U 0 m, ∀ r ∈ RU U m n, ‖v‖ ≤ 2 * ‖v + r‖ := by
  have hVm : Monotone V := monotone_nat_of_le_succ hV
  have hRV : ∀ m n, RU U m n ≤ V n := fun m n => RU_le fun k _ hk => (hU k).trans (hVm hk)
  have t0 : ∀ m, 0 < tt m := fun m => by linarith [tt_gt m]
  have key : ∀ m n, m ≤ n → ∀ v ∈ V m, ∀ r ∈ RU U m n, ‖v‖ ≤ tt m / tt n * ‖v + r‖ := by
    intro m n hmn
    induction n, hmn using Nat.le_induction with
    | base =>
      intro v _ r hr
      have : RU U m m = ⊥ := by simp [RU]
      rw [this, Submodule.mem_bot] at hr
      rw [hr, add_zero, div_self (t0 m).ne', one_mul]
    | succ n hmn ih =>
      intro v hv r hr
      obtain ⟨r', hr', u, hu, rfl⟩ := Submodule.mem_sup.mp (RU_succ U hr)
      have h1 := ih v hv r' hr'
      have h2 := h n (v + r') (Submodule.add_mem _ (hVm hmn hv) (hRV m n hr')) u hu
      have h3 : 0 < tt m / tt n := div_pos (t0 m) (t0 n)
      calc ‖v‖ ≤ tt m / tt n * ‖v + r'‖ := h1
        _ ≤ tt m / tt n * (tt n / tt (n + 1) * ‖v + r' + u‖) := by gcongr
        _ = tt m / tt (n + 1) * ‖v + (r' + u)‖ := by
            rw [add_assoc]
            have := (t0 n).ne'
            have := (t0 (n + 1)).ne'
            field_simp
  intro m n hmn v hv r hr
  refine (key m n hmn v (hRV 0 m hv) r hr).trans ?_
  gcongr
  rw [div_le_iff₀ (t0 n)]
  linarith [tt_le m, tt_gt n]

lemma mem_span_fin_image {t : Finset ℕ} {v : ℕ → X} {r : X} (hr : r ∈ Submodule.span ℝ (v '' (t : Set ℕ))) :
    ∃ b : ℕ → ℝ, r = ∑ i ∈ t, b i • v i := by
  classical
  obtain ⟨b, rfl⟩ := (Submodule.mem_span_image_finset_iff_exists_fun ℝ).mp hr
  refine ⟨fun i => if h : i ∈ t then b ⟨i, h⟩ else 0, ?_⟩
  rw [← Finset.sum_coe_sort t]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp

/-- number of the auxiliary vectors of the step `s`, if the last child has the number `a - 1` -/
def Nz (s a : ℕ) : ℕ := (s + 1) * a ^ (2 * (s + 1))

/-- the errors `ε_s` -/
noncomputable def er (κ : ℝ) (s : ℕ) : ℝ := κ / 64 * (1 / 2) ^ s

/-- **The tree.** The children of the node `s` are the nodes `a s + 2 j + i` with `j < K s` and `i ∈ {0,1}`. -/
structure TreeData (X : Type u) [NormedAddCommGroup X] [NormedSpace ℝ X] (κ : ℝ) where
  a : ℕ → ℕ
  K : ℕ → ℕ
  l : ℕ → ℕ → ℝ
  x : ℕ → X
  Q : ℕ → Set X
  /-- the difference of the node `c` and its predecessor `s`, up to a small correction -/
  d : ℕ → ℕ → X
  ζ : ℕ → ℕ → X
  /-- `U (2 s)` is the span of the differences of the children of `s`, `U (2 s + 1)` is the span of `ζ s` -/
  U : ℕ → Submodule ℝ X
  κ0 : 0 < κ
  κ2 : κ ≤ 2
  a0 : a 0 = 1
  as : ∀ s, a (s + 1) = a s + 2 * K s
  K1 : ∀ s, 1 ≤ K s
  l0 : ∀ s j, 0 ≤ l s j
  l1 : ∀ s, ∑ j ∈ Finset.range (K s), l s j = 1
  x1 : ∀ s, ‖x s‖ ≤ 1
  dx : ∀ s c, a s ≤ c → c < a (s + 1) → ‖d s c - (x c - x s)‖ ≤ er κ s
  bar : ∀ s, ∀ i < 2, ‖∑ j ∈ Finset.range (K s), l s j • x (a s + 2 * j + i) - x s‖ ≤ er κ s
  sep : ∀ s, ∀ j < K s, ∀ j' < K s, κ / 4 ≤ ‖x (a s + 2 * j) - x (a s + 2 * j' + 1)‖
  dU : ∀ s c, a s ≤ c → c < a (s + 1) → d s c ∈ U (2 * s)
  ζU : ∀ s k, ζ s k ∈ U (2 * s + 1)
  mono : ∀ m n, m ≤ n → ∀ v ∈ RU U 0 m, ∀ r ∈ RU U m n, ‖v‖ ≤ 2 * ‖v + r‖
  l1n : HasL1n X → ∀ s, ∀ b : ℕ → ℝ,
    1 / 2 * ∑ i ∈ Finset.range (Nz s (a (s + 1))), |b i| ≤ ‖∑ i ∈ Finset.range (Nz s (a (s + 1))), b i • ζ s i‖ ∧
      ‖∑ i ∈ Finset.range (Nz s (a (s + 1))), b i • ζ s i‖ ≤ ∑ i ∈ Finset.range (Nz s (a (s + 1))), |b i|
  Qc : ∀ s, Convex ℝ (Q s)
  xQ : ∀ s, x s ∈ Q s
  Qch : ∀ s c, a s ≤ c → c < a (s + 1) → Q c ⊆ Q s
  Qavg : ¬ HasL1n X → ∃ k : ℕ → ℕ, (∀ r, r < k r) ∧ ∀ s, ∀ r ≤ s, ∀ B ⊆ Finset.Ico (s + 1) (a (s + 1)),
    B.card = 2 ^ k r → ∀ y y' : ℕ → X, (∀ t ∈ B, y t ∈ Q t) → (∀ t ∈ B, y' t ∈ Q t) →
      ‖∑ t ∈ B, (y t - y' t)‖ ≤ 1 / ((r : ℝ) + 1) * 2 ^ k r

theorem exists_tree (h : Cells 𝒞 κ) (hX : CPCP X) : Nonempty (TreeData X κ) := by
  classical
  have hκ := h.pos
  have t0 : ∀ m, 0 < tt m := fun m => by linarith [tt_gt m]
  have hθ : ∀ n, 1 < tt n / tt (n + 1) := fun n => by rw [one_lt_div (t0 _)]; exact tt_succ n
  have hε : ∀ s, 0 < er κ s := fun s => by unfold er; positivity
  have hkf : ∃ kf : ℕ → ℕ, (∀ r, r < kf r) ∧ (¬ HasL1n X → ∀ r, ∀ B : Finset ℕ, B.card = 2 ^ kf r →
      ∀ C : ℕ → Set X, (∀ t, C t ∈ 𝒞) → ∃ C', Shr 𝒞 C' C ∧ ∀ y y' : ℕ → X, (∀ t ∈ B, y t ∈ C' t) →
        (∀ t ∈ B, y' t ∈ C' t) → ‖∑ t ∈ B, (y t - y' t)‖ ≤ 1 / ((r : ℝ) + 1) * 2 ^ kf r) := by
    by_cases hL : HasL1n X
    · exact ⟨fun r => r + 1, fun r => Nat.lt_succ_self r, fun h' => absurd hL h'⟩
    · choose k hk1 hk2 using fun r : ℕ => h.avg hL (ρ := 1 / ((r : ℝ) + 1)) (by positivity) (r + 1)
      exact ⟨k, fun r => hk1 r, fun _ => hk2⟩
  obtain ⟨kf, hkf1, hkf2⟩ := hkf
  have hst := fun s S hS => exists_step h hX (hε s) (hθ (2 * s)) (hθ (2 * s + 1)) (Nz s) kf hkf2 s S hS
  choose! nxt hn1 hn2 using hst
  obtain ⟨C₀, hC₀⟩ := h.ne
  let S₀ : St X := ⟨1, fun _ => C₀, ⊥, 0, fun _ => 0, 0, ∅, fun _ => 0, fun _ => 0⟩
  let S : ℕ → St X := fun n => Nat.rec S₀ (fun s q => nxt s q) n
  have hVal : ∀ s, Val 𝒞 s (S s) := by
    intro s
    induction s with
    | zero => exact ⟨Nat.zero_lt_one, fun _ => hC₀, inferInstanceAs (FiniteDimensional ℝ (⊥ : Submodule ℝ X))⟩
    | succ s ih => exact hn1 s (S s) ih
  have hS : ∀ s, Step 𝒞 κ (er κ s) (tt (2 * s) / tt (2 * s + 1)) (tt (2 * s + 1) / tt (2 * s + 1 + 1))
      (Nz s) kf s (S s) (S (s + 1)) := fun s => hn2 s (S s) (hVal s)
  have hκ2 : κ ≤ 2 := by
    obtain ⟨p, hp, q, hq, hpq⟩ := h.sep C₀ hC₀
    have h1 := norm_sub_le p q
    linarith [h.ball _ hC₀ p hp, h.ball _ hC₀ q hq]
  let a : ℕ → ℕ := fun s => (S s).a
  let x : ℕ → X := fun s => (S (s + 1)).x
  have ha : ∀ s, a (s + 1) = a s + 2 * (S (s + 1)).K := fun s => (hS s).ha
  have hamono : Monotone a := monotone_nat_of_le_succ fun s => by rw [ha]; omega
  have hlt : ∀ s, s < a s := fun s => (hVal s).lt
  -- cells of the old nodes shrink
  have hCC : ∀ s s', s ≤ s' → ∀ t < a s, (S s').C t ⊆ (S s).C t := by
    intro s s' hss
    induction s', hss using Nat.le_induction with
    | base => exact fun t _ => subset_rfl
    | succ s' hss ih =>
      intro t ht
      exact ((hS s').shr t (ht.trans_le (hamono hss))).trans (ih t ht)
  have hQC : ∀ s t, s ≤ t → t < a s → (S (t + 1)).Q ⊆ (S s).C t := fun s t hst ht =>
    (hS t).Qsub.trans (hCC s t hst t ht)
  have hxC : ∀ s t, s ≤ t → t < a s → x t ∈ (S s).C t := fun s t hst ht => hQC s t hst ht (hS t).xQ
  have hQch : ∀ s c, a s ≤ c → c < a (s + 1) → (S (c + 1)).Q ⊆ (S (s + 1)).Q := fun s c h1 h2 =>
    (hQC (s + 1) c ((hlt s).trans_le h1) h2).trans ((hS s).chQ c h1 h2)
  have hxQ' : ∀ s c, a s ≤ c → c < a (s + 1) → x c ∈ (S (s + 1)).Q := fun s c h1 h2 =>
    hQch s c h1 h2 (hS c).xQ
  let d : ℕ → ℕ → X := fun s c => x c - x s - (S (s + 1)).W (x c)
  let D : ℕ → Submodule ℝ X := fun s => Submodule.span ℝ (d s '' (Finset.Ico (a s) (a (s + 1)) : Finset ℕ))
  let Z : ℕ → Submodule ℝ X := fun s => Submodule.span ℝ (range (S (s + 1)).ζ)
  let U : ℕ → Submodule ℝ X := fun n => if n % 2 = 0 then D (n / 2) else Z (n / 2)
  let P : ℕ → Submodule ℝ X := fun s => (S s).E ⊔ Submodule.span ℝ (x '' (Finset.Ico s (a s) : Finset ℕ))
  let V : ℕ → Submodule ℝ X := fun n => if n % 2 = 0 then P (n / 2) else P (n / 2) ⊔ D (n / 2)
  have hU0 : ∀ s, U (2 * s) = D s := fun s => by
    simp only [U, Nat.mul_mod_right, ite_true, Nat.mul_div_cancel_left s (by norm_num : 0 < 2)]
  have hU1 : ∀ s, U (2 * s + 1) = Z s := fun s => by
    have h1 : (2 * s + 1) % 2 = 1 := by omega
    have h2 : (2 * s + 1) / 2 = s := by omega
    simp only [U, h1, one_ne_zero, ite_false, h2]
  have hV0 : ∀ s, V (2 * s) = P s := fun s => by
    simp only [V, Nat.mul_mod_right, ite_true, Nat.mul_div_cancel_left s (by norm_num : 0 < 2)]
  have hV1 : ∀ s, V (2 * s + 1) = P s ⊔ D s := fun s => by
    have h1 : (2 * s + 1) % 2 = 1 := by omega
    have h2 : (2 * s + 1) / 2 = s := by omega
    simp only [V, h1, one_ne_zero, ite_false, h2]
  have hxP : ∀ s t, s ≤ t + 1 → t < a s → x t ∈ P s := by
    intro s t h1 h2
    rcases Nat.lt_or_ge t s with h3 | h3
    · have : s = t + 1 := by omega
      subst this
      exact Submodule.mem_sup_left (hS t).xE
    · exact Submodule.mem_sup_right (Submodule.subset_span ⟨t, by simp [h3, h2], rfl⟩)
  have hPP : ∀ s, P s ≤ P (s + 1) := by
    intro s
    refine sup_le (le_sup_of_le_left (hS s).EE) ?_
    rw [Submodule.span_le]
    rintro _ ⟨t, ht, rfl⟩
    have ht := Finset.mem_Ico.mp (Finset.mem_coe.mp ht)
    exact hxP (s + 1) t (by omega) (ht.2.trans_le (hamono (Nat.le_succ s)))
  have hDP : ∀ s, D s ≤ P (s + 1) := by
    intro s
    rw [Submodule.span_le]
    rintro _ ⟨c, hc, rfl⟩
    have hc := Finset.mem_Ico.mp (Finset.mem_coe.mp hc)
    have h1 := hlt s
    exact Submodule.sub_mem _ (Submodule.sub_mem _ (hxP (s + 1) c (by omega) hc.2)
      (Submodule.mem_sup_left (hS s).xE)) (Submodule.mem_sup_left ((hS s).WE _ (hxQ' s c hc.1 hc.2)))
  have hZP : ∀ s, Z s ≤ P (s + 1) := by
    intro s
    refine le_sup_of_le_left ?_
    rw [Submodule.span_le]
    rintro _ ⟨k, rfl⟩
    exact (hS s).ζE k
  have hpar : ∀ n, n = 2 * (n / 2) ∨ n = 2 * (n / 2) + 1 := fun n => by omega
  have hrep : ∀ s, ∀ v ∈ P s, ∃ u ∈ (S s).E, ∃ (β : ℝ) (b : ℕ → ℝ),
      v = u + β • x s + ∑ t ∈ Finset.Ico (s + 1) (a s), b t • x t := by
    intro s v hv
    obtain ⟨u, hu, r, hr, rfl⟩ := Submodule.mem_sup.mp hv
    obtain ⟨b, rfl⟩ := mem_span_fin_image hr
    refine ⟨u, hu, b s, b, ?_⟩
    rw [Finset.sum_eq_sum_Ico_succ_bot (hlt s), add_assoc]
  have hrepD : ∀ s, ∀ r ∈ D s, ∃ b' : ℕ → ℝ,
      r = ∑ c ∈ Finset.Ico (a s) (a (s + 1)), b' c • (x c - x s - (S (s + 1)).W (x c)) := by
    intro s r hr
    obtain ⟨b', rfl⟩ := mem_span_fin_image hr
    exact ⟨b', rfl⟩
  have hxS : ∀ s t, s < t → t < (S (s + 1)).a → x t ∈ (S (s + 1)).C t := fun s t h1 h2 =>
    hxC (s + 1) t h1 h2
  have hmono := chain (U := U) (V := V) (by
      intro n
      rcases hpar n with h1 | h1 <;> rw [h1]
      · rw [hV0, hV1]; exact le_sup_left
      · rw [hV1, show 2 * (n / 2) + 1 + 1 = 2 * (n / 2 + 1) by ring, hV0]
        exact sup_le (hPP _) (hDP _)) (by
      intro n
      rcases hpar n with h1 | h1 <;> rw [h1]
      · rw [hU0, hV1]; exact le_sup_right
      · rw [hU1, show 2 * (n / 2) + 1 + 1 = 2 * (n / 2 + 1) by ring, hV0]
        exact hZP _) (by
      intro n
      rcases hpar n with h1 | h1 <;> rw [h1]
      · intro v hv r hr
        rw [hV0] at hv
        rw [hU0] at hr
        obtain ⟨u, hu, β, b, rfl⟩ := hrep _ v hv
        obtain ⟨b', rfl⟩ := hrepD _ r hr
        exact (hS (n / 2)).mono1 x (hxS _) u hu β b b'
      · intro v hv z hz
        rw [hV1] at hv
        rw [hU1] at hz
        obtain ⟨v', hv', r, hr, rfl⟩ := Submodule.mem_sup.mp hv
        obtain ⟨u, hu, β, b, rfl⟩ := hrep _ v' hv'
        obtain ⟨b', rfl⟩ := hrepD _ r hr
        exact (hS (n / 2)).mono2 x (hxS _) u hu β b b' z hz)
  refine ⟨{
    a := a
    K := fun s => (S (s + 1)).K
    l := fun s => (S (s + 1)).l
    x := x
    Q := fun s => (S (s + 1)).Q
    d := d
    ζ := fun s => (S (s + 1)).ζ
    U := U
    κ0 := hκ
    κ2 := hκ2
    a0 := rfl
    as := ha
    K1 := fun s => (hS s).hK
    l0 := fun s => (hS s).l0
    l1 := fun s => (hS s).l1
    x1 := fun s => h.ball _ (hS s).Qmem _ (hS s).xQ
    dx := fun s c h1 h2 => by
      have h3 : d s c - (x c - x s) = -(S (s + 1)).W (x c) := by simp only [d]; abel
      rw [h3, norm_neg]
      exact (hS s).W1 _ (hxQ' s c h1 h2)
    bar := fun s i hi => (hS s).bar i hi (fun j => x (a s + 2 * j + i)) fun j hj =>
      hxC (s + 1) _ (by have : s < (S s).a := hlt s; omega) (by
        change a s + 2 * j + i < a (s + 1)
        rw [ha]; omega)
    sep := fun s j hj j' hj' => (hS s).sep j hj j' hj' _ (hxC (s + 1) _ (by have : s < (S s).a := hlt s; omega) (by
        change a s + 2 * j < a (s + 1)
        rw [ha]; omega)) _ (hxC (s + 1) _ (by have : s < (S s).a := hlt s; omega) (by
        change a s + 2 * j' + 1 < a (s + 1)
        rw [ha]; omega))
    dU := fun s c h1 h2 => by
      rw [hU0]
      exact Submodule.subset_span ⟨c, by simp [h1, h2], rfl⟩
    ζU := fun s k => by
      rw [hU1]
      exact Submodule.subset_span ⟨k, rfl⟩
    mono := hmono
    l1n := fun hL s => (hS s).hl1 hL
    Qc := fun s => h.convex _ (hS s).Qmem
    xQ := fun s => (hS s).xQ
    Qch := hQch
    Qavg := fun hL => ⟨kf, hkf1, fun s r hr B hB hc y y' hy hy' =>
      (hS s).havg hL r hr B hB hc y y'
        (fun t ht => hQC (s + 1) t (Finset.mem_Ico.mp (hB ht)).1 (Finset.mem_Ico.mp (hB ht)).2 (hy t ht))
        (fun t ht => hQC (s + 1) t (Finset.mem_Ico.mp (hB ht)).1 (Finset.mem_Ico.mp (hB ht)).2 (hy' t ht))⟩ }⟩

end P003

#print axioms P003.exists_tree
