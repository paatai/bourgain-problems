import DPPDuals.StatementComplex
import DPPDuals.Main

/-!
# Theorem 1 for complex scalars

The complex case follows from the real case (6.1 of `CONSTRUCTOR.md`). `Cplx E F` says that the complex
normed space `E` is a complexification of the real normed space `F` up to a constant: every `z ∈ E` is
`ι (R z) + i ι (J z)` with bounded real-linear maps. Complexifications pass to `ℓ_∞`-sums and to duals,
and `E` has the Dunford-Pettis property if and only if `F` has it.
-/

open Filter Topology
open scoped ENNReal

namespace DPPDuals

/-- `E` is a complexification of `F`. -/
structure Cplx (E F : Type*) [NormedAddCommGroup E] [NormedSpace ℂ E] [NormedAddCommGroup F]
    [NormedSpace ℝ F] where
  /-- the real part -/
  R : E → F
  /-- the imaginary part -/
  J : E → F
  /-- the inclusion -/
  ι : F → E
  /-- a bound for the norms of the three maps -/
  C : ℝ
  C_nonneg : 0 ≤ C
  R_add : ∀ z w, R (z + w) = R z + R w
  R_smul : ∀ (c : ℝ) z, R ((c : ℂ) • z) = c • R z
  R_le : ∀ z, ‖R z‖ ≤ C * ‖z‖
  J_add : ∀ z w, J (z + w) = J z + J w
  J_smul : ∀ (c : ℝ) z, J ((c : ℂ) • z) = c • J z
  J_le : ∀ z, ‖J z‖ ≤ C * ‖z‖
  ι_add : ∀ x y, ι (x + y) = ι x + ι y
  ι_smul : ∀ (c : ℝ) x, ι (c • x) = (c : ℂ) • ι x
  ι_le : ∀ x, ‖ι x‖ ≤ C * ‖x‖
  eq : ∀ z, ι (R z) + Complex.I • ι (J z) = z
  R_ι : ∀ x, R (ι x) = x
  J_ι : ∀ x, J (ι x) = 0
  R_I : ∀ z, R (Complex.I • z) = -J z
  J_I : ∀ z, J (Complex.I • z) = R z

section abstract
variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E] [NormedAddCommGroup F]
  [NormedSpace ℝ F]

/-- A bounded real-linear map sends weakly null sequences to weakly null sequences, from a complex to a
real space. -/
lemma WeaklyNullC.real {x : ℕ → E} (hx : WeaklyNullC x) (T : E → F) {C : ℝ}
    (hadd : ∀ z w, T (z + w) = T z + T w) (hsmul : ∀ (c : ℝ) z, T ((c : ℂ) • z) = c • T z)
    (hle : ∀ z, ‖T z‖ ≤ C * ‖z‖) : WeaklyNull fun i => T (x i) := by
  intro ψ
  have gadd : ∀ z w, ψ (T (z + w)) = ψ (T z) + ψ (T w) := fun z w => by rw [hadd, map_add]
  have gsmul : ∀ (c : ℝ) z, ψ (T ((c : ℂ) • z)) = c * ψ (T z) := fun c z => by
    rw [hsmul, map_smul, smul_eq_mul]
  have gle : ∀ z, |ψ (T z)| ≤ ‖ψ‖ * C * ‖z‖ := fun z => by
    refine (ψ.le_opNorm (T z)).trans ?_
    rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left (hle z) (norm_nonneg ψ)
  -- the complex functional with the real part `ψ ∘ T`
  let Φ : E →L[ℂ] ℂ := LinearMap.mkContinuous
    { toFun := fun z => (ψ (T z) : ℂ) - Complex.I * (ψ (T (Complex.I • z)) : ℂ)
      map_add' := fun z w => by
        rw [smul_add, gadd, gadd]; push_cast; ring
      map_smul' := fun c z => by
        have h1 : c • z = (c.re : ℂ) • z + (c.im : ℂ) • (Complex.I • z) := by
          rw [smul_smul, ← add_smul, Complex.re_add_im]
        have h5 : c = (c.re : ℂ) + (c.im : ℂ) * Complex.I := (Complex.re_add_im c).symm
        have h2 : Complex.I • c • z = (c.re : ℂ) • (Complex.I • z) + ((-c.im : ℝ) : ℂ) • z := by
          rw [smul_smul, smul_smul, ← add_smul]
          congr 1
          conv_lhs => rw [h5]
          push_cast
          linear_combination (c.im : ℂ) * Complex.I_mul_I
        have h3 : ψ (T (c • z)) = c.re * ψ (T z) + c.im * ψ (T (Complex.I • z)) := by
          rw [h1, gadd, gsmul, gsmul]
        have h4 : ψ (T (Complex.I • c • z)) = c.re * ψ (T (Complex.I • z)) + -c.im * ψ (T z) := by
          rw [h2, gadd, gsmul, gsmul]
        rw [h3, h4, RingHom.id_apply, smul_eq_mul]
        generalize ψ (T z) = p
        generalize ψ (T (Complex.I • z)) = q
        push_cast
        have h6 : c * ((p : ℂ) - Complex.I * q)
            = ((c.re : ℂ) + (c.im : ℂ) * Complex.I) * ((p : ℂ) - Complex.I * q) := by rw [← h5]
        rw [h6]
        linear_combination ((c.im : ℂ) * q) * Complex.I_mul_I }
    (2 * (‖ψ‖ * C)) fun z => by
      change ‖(ψ (T z) : ℂ) - Complex.I * (ψ (T (Complex.I • z)) : ℂ)‖ ≤ _
      refine (norm_sub_le _ _).trans ?_
      rw [norm_mul, Complex.norm_I, one_mul, Complex.norm_real, Complex.norm_real]
      have h1 := gle z
      have h2 := gle (Complex.I • z)
      rw [norm_smul, Complex.norm_I, one_mul] at h2
      rw [Real.norm_eq_abs, Real.norm_eq_abs]
      linarith
  have h := (Complex.continuous_re.tendsto 0).comp (hx Φ)
  rw [Complex.zero_re] at h
  refine h.congr fun i => ?_
  change ((ψ (T (x i)) : ℂ) - Complex.I * (ψ (T (Complex.I • x i)) : ℂ)).re = ψ (T (x i))
  simp

/-- The same from a real to a complex space. -/
lemma WeaklyNull.cplx {a : ℕ → F} (ha : WeaklyNull a) (T : F → E) {C : ℝ}
    (hadd : ∀ x y, T (x + y) = T x + T y) (hsmul : ∀ (c : ℝ) x, T (c • x) = (c : ℂ) • T x)
    (hle : ∀ x, ‖T x‖ ≤ C * ‖x‖) : WeaklyNullC fun i => T (a i) := by
  intro Φ
  have gle : ∀ x, ‖Φ (T x)‖ ≤ ‖Φ‖ * C * ‖x‖ := fun x => by
    refine (Φ.le_opNorm (T x)).trans ?_
    rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left (hle x) (norm_nonneg Φ)
  have hre : Tendsto (fun i => (Φ (T (a i))).re) atTop (𝓝 0) :=
    ha (LinearMap.mkContinuous
      { toFun := fun x => (Φ (T x)).re
        map_add' := fun x y => by rw [hadd, map_add, Complex.add_re]
        map_smul' := fun c x => by
          rw [hsmul, map_smul, smul_eq_mul, Complex.re_ofReal_mul, RingHom.id_apply, smul_eq_mul] }
      (‖Φ‖ * C) fun x => (Complex.abs_re_le_norm _).trans (gle x))
  have him : Tendsto (fun i => (Φ (T (a i))).im) atTop (𝓝 0) :=
    ha (LinearMap.mkContinuous
      { toFun := fun x => (Φ (T x)).im
        map_add' := fun x y => by rw [hadd, map_add, Complex.add_im]
        map_smul' := fun c x => by
          rw [hsmul, map_smul, smul_eq_mul, Complex.im_ofReal_mul, RingHom.id_apply, smul_eq_mul] }
      (‖Φ‖ * C) fun x => (Complex.abs_im_le_norm _).trans (gle x))
  refine squeeze_zero_norm (fun i => Complex.norm_le_abs_re_add_abs_im _) ?_
  have := hre.abs.add him.abs
  rwa [abs_zero, add_zero] at this

namespace Cplx
variable (K : Cplx E F)

/-- `y ↦ Re φ(ι y)`. -/
noncomputable def reD (φ : E →L[ℂ] ℂ) : F →L[ℝ] ℝ := LinearMap.mkContinuous
  { toFun := fun y => (φ (K.ι y)).re
    map_add' := fun x y => by rw [K.ι_add, map_add, Complex.add_re]
    map_smul' := fun c x => by
      rw [K.ι_smul, map_smul, smul_eq_mul, Complex.re_ofReal_mul, RingHom.id_apply, smul_eq_mul] }
  (‖φ‖ * K.C) fun y => by
    refine (Complex.abs_re_le_norm _).trans ((φ.le_opNorm _).trans ?_)
    rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left (K.ι_le y) (norm_nonneg φ)

/-- `y ↦ Im φ(ι y)`. -/
noncomputable def imD (φ : E →L[ℂ] ℂ) : F →L[ℝ] ℝ := LinearMap.mkContinuous
  { toFun := fun y => (φ (K.ι y)).im
    map_add' := fun x y => by rw [K.ι_add, map_add, Complex.add_im]
    map_smul' := fun c x => by
      rw [K.ι_smul, map_smul, smul_eq_mul, Complex.im_ofReal_mul, RingHom.id_apply, smul_eq_mul] }
  (‖φ‖ * K.C) fun y => by
    refine (Complex.abs_im_le_norm _).trans ((φ.le_opNorm _).trans ?_)
    rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left (K.ι_le y) (norm_nonneg φ)

/-- The complex-linear extension `z ↦ ψ(R z) + i ψ(J z)`. -/
noncomputable def exD (ψ : F →L[ℝ] ℝ) : E →L[ℂ] ℂ := LinearMap.mkContinuous
  { toFun := fun z => (ψ (K.R z) : ℂ) + Complex.I * (ψ (K.J z) : ℂ)
    map_add' := fun z w => by
      rw [K.R_add, K.J_add, map_add, map_add]; push_cast; ring
    map_smul' := fun c z => by
      have h1 : c • z = (c.re : ℂ) • z + (c.im : ℂ) • (Complex.I • z) := by
        rw [smul_smul, ← add_smul, Complex.re_add_im]
      have h5 : c = (c.re : ℂ) + (c.im : ℂ) * Complex.I := (Complex.re_add_im c).symm
      have h3 : ψ (K.R (c • z)) = c.re * ψ (K.R z) - c.im * ψ (K.J z) := by
        rw [h1, K.R_add, K.R_smul, K.R_smul, K.R_I, map_add, map_smul, map_smul, map_neg, smul_eq_mul,
          smul_eq_mul]
        ring
      have h4 : ψ (K.J (c • z)) = c.re * ψ (K.J z) + c.im * ψ (K.R z) := by
        rw [h1, K.J_add, K.J_smul, K.J_smul, K.J_I, map_add, map_smul, map_smul, smul_eq_mul,
          smul_eq_mul]
      rw [h3, h4, RingHom.id_apply, smul_eq_mul]
      generalize ψ (K.R z) = p
      generalize ψ (K.J z) = q
      push_cast
      have h6 : c * ((p : ℂ) + Complex.I * q)
          = ((c.re : ℂ) + (c.im : ℂ) * Complex.I) * ((p : ℂ) + Complex.I * q) := by rw [← h5]
      rw [h6]
      linear_combination (-(c.im : ℂ) * q) * Complex.I_mul_I }
  (2 * (‖ψ‖ * K.C)) fun z => by
    change ‖(ψ (K.R z) : ℂ) + Complex.I * (ψ (K.J z) : ℂ)‖ ≤ _
    refine (norm_add_le _ _).trans ?_
    rw [norm_mul, Complex.norm_I, one_mul, Complex.norm_real, Complex.norm_real]
    have h1 := (ψ.le_opNorm (K.R z)).trans (mul_le_mul_of_nonneg_left (K.R_le z) (norm_nonneg ψ))
    have h2 := (ψ.le_opNorm (K.J z)).trans (mul_le_mul_of_nonneg_left (K.J_le z) (norm_nonneg ψ))
    linarith

lemma reD_apply (φ : E →L[ℂ] ℂ) (y : F) : K.reD φ y = (φ (K.ι y)).re := rfl
lemma imD_apply (φ : E →L[ℂ] ℂ) (y : F) : K.imD φ y = (φ (K.ι y)).im := rfl
lemma exD_apply (ψ : F →L[ℝ] ℝ) (z : E) :
    K.exD ψ z = (ψ (K.R z) : ℂ) + Complex.I * (ψ (K.J z) : ℂ) := rfl

/-- The dual of a complexification of `F` is a complexification of the dual of `F`. -/
noncomputable def dual : Cplx (E →L[ℂ] ℂ) (F →L[ℝ] ℝ) where
  R := K.reD
  J := K.imD
  ι := K.exD
  C := 2 * K.C
  C_nonneg := by have := K.C_nonneg; linarith
  R_add φ ψ := by ext y; exact Complex.add_re _ _
  R_smul c φ := by ext y; exact Complex.re_ofReal_mul _ _
  R_le φ := by
    have h1 := mul_nonneg (norm_nonneg φ) K.C_nonneg
    refine (LinearMap.mkContinuous_norm_le _ h1 _).trans ?_
    linarith
  J_add φ ψ := by ext y; exact Complex.add_im _ _
  J_smul c φ := by ext y; exact Complex.im_ofReal_mul _ _
  J_le φ := by
    have h1 := mul_nonneg (norm_nonneg φ) K.C_nonneg
    refine (LinearMap.mkContinuous_norm_le _ h1 _).trans ?_
    linarith
  ι_add φ ψ := by
    ext z
    change K.exD (φ + ψ) z = K.exD φ z + K.exD ψ z
    rw [exD_apply, exD_apply, exD_apply]
    change ((φ (K.R z) + ψ (K.R z) : ℝ) : ℂ) + Complex.I * ((φ (K.J z) + ψ (K.J z) : ℝ) : ℂ) = _
    push_cast; ring
  ι_smul c φ := by
    ext z
    change K.exD (c • φ) z = (c : ℂ) * K.exD φ z
    rw [exD_apply, exD_apply]
    change ((c * φ (K.R z) : ℝ) : ℂ) + Complex.I * ((c * φ (K.J z) : ℝ) : ℂ) = _
    push_cast; ring
  ι_le φ := by
    have h1 := mul_nonneg (norm_nonneg φ) K.C_nonneg
    refine (LinearMap.mkContinuous_norm_le _ (by linarith) _).trans ?_
    linarith
  eq φ := by
    ext z
    change K.exD (K.reD φ) z + Complex.I * K.exD (K.imD φ) z = φ z
    have h1 : φ z = φ (K.ι (K.R z)) + Complex.I * φ (K.ι (K.J z)) := by
      conv_lhs => rw [← K.eq z]
      rw [map_add, map_smul, smul_eq_mul]
    rw [h1, exD_apply, exD_apply, reD_apply, reD_apply, imD_apply, imD_apply]
    conv_rhs => rw [← Complex.re_add_im (φ (K.ι (K.R z))), ← Complex.re_add_im (φ (K.ι (K.J z)))]
    ring
  R_ι ψ := by
    ext y
    rw [reD_apply, exD_apply, K.R_ι, K.J_ι, map_zero]
    simp
  J_ι ψ := by
    ext y
    rw [imD_apply, exD_apply, K.R_ι, K.J_ι, map_zero]
    simp
  R_I φ := by
    ext y
    change (Complex.I * φ (K.ι y)).re = -(φ (K.ι y)).im
    simp
  J_I φ := by
    ext y
    change (Complex.I * φ (K.ι y)).im = (φ (K.ι y)).re
    simp

include K in
/-- The property passes from `F` to its complexification. -/
theorem dunfordPettisC (h : DunfordPettis F) : DunfordPettisC E := by
  intro x φ hx hφ
  have hR : WeaklyNull fun i => K.R (x i) := hx.real K.R K.R_add K.R_smul K.R_le
  have hJ : WeaklyNull fun i => K.J (x i) := hx.real K.J K.J_add K.J_smul K.J_le
  have hφR : WeaklyNull fun i => K.reD (φ i) :=
    hφ.real K.reD K.dual.R_add K.dual.R_smul K.dual.R_le
  have hφJ : WeaklyNull fun i => K.imD (φ i) :=
    hφ.real K.imD K.dual.J_add K.dual.J_smul K.dual.J_le
  have h1 := h _ _ hR hφR
  have h2 := h _ _ hR hφJ
  have h3 := h _ _ hJ hφR
  have h4 := h _ _ hJ hφJ
  have h5 := (h1.abs.add h2.abs).add (h3.abs.add h4.abs)
  simp only [abs_zero, add_zero] at h5
  refine squeeze_zero_norm (fun i => ?_) h5
  have h6 : φ i (x i) = φ i (K.ι (K.R (x i))) + Complex.I * φ i (K.ι (K.J (x i))) := by
    conv_lhs => rw [← K.eq (x i)]
    rw [map_add, map_smul, smul_eq_mul]
  rw [h6]
  refine (norm_add_le _ _).trans (add_le_add (Complex.norm_le_abs_re_add_abs_im _) ?_)
  rw [norm_mul, Complex.norm_I, one_mul]
  exact Complex.norm_le_abs_re_add_abs_im _

include K in
/-- The property passes from the complexification to `F`. -/
theorem dunfordPettis (h : DunfordPettisC E) : DunfordPettis F := by
  intro x φ hx hφ
  have h1 : WeaklyNullC fun i => K.ι (x i) := hx.cplx K.ι K.ι_add K.ι_smul K.ι_le
  have h2 : WeaklyNullC fun i => K.exD (φ i) :=
    hφ.cplx K.exD K.dual.ι_add K.dual.ι_smul K.dual.ι_le
  have h3 := (Complex.continuous_re.tendsto 0).comp (h _ _ h1 h2)
  rw [Complex.zero_re] at h3
  refine h3.congr fun i => ?_
  change (K.exD (φ i) (K.ι (x i))).re = φ i (x i)
  rw [exD_apply, K.R_ι, K.J_ι, map_zero]
  simp

end Cplx
end abstract

/-! ### `ℓ_∞`-sums -/

section sums
variable {E F : ℕ → Type*} [∀ n, NormedAddCommGroup (E n)] [∀ n, NormedSpace ℂ (E n)]
  [∀ n, NormedAddCommGroup (F n)] [∀ n, NormedSpace ℝ (F n)]

/-- The `ℓ_∞`-sum of complexifications is a complexification of the `ℓ_∞`-sum. -/
noncomputable def Cplx.sum (K : ∀ n, Cplx (E n) (F n)) (C : ℝ) (hC : ∀ n, (K n).C ≤ C) :
    Cplx (lp E ∞) (lp F ∞) :=
  have hC0 : 0 ≤ C := (K 0).C_nonneg.trans (hC 0)
  have hb : ∀ (n : ℕ) {a b : ℝ}, 0 ≤ a → a ≤ b → (K n).C * a ≤ C * b := fun n _ _ ha hab =>
    mul_le_mul (hC n) hab ha hC0
  have hR : ∀ (z : lp E ∞) n, ‖(K n).R (z n)‖ ≤ C * ‖z‖ := fun z n =>
    ((K n).R_le _).trans (hb n (norm_nonneg _) (norm_coord_le z n))
  have hJ : ∀ (z : lp E ∞) n, ‖(K n).J (z n)‖ ≤ C * ‖z‖ := fun z n =>
    ((K n).J_le _).trans (hb n (norm_nonneg _) (norm_coord_le z n))
  have hι : ∀ (x : lp F ∞) n, ‖(K n).ι (x n)‖ ≤ C * ‖x‖ := fun x n =>
    ((K n).ι_le _).trans (hb n (norm_nonneg _) (norm_coord_le x n))
  { R := fun z => mkLp (fun n => (K n).R (z n)) (C * ‖z‖) (hR z)
    J := fun z => mkLp (fun n => (K n).J (z n)) (C * ‖z‖) (hJ z)
    ι := fun x => mkLp (fun n => (K n).ι (x n)) (C * ‖x‖) (hι x)
    C := C
    C_nonneg := hC0
    R_add := fun z w => lp.ext (funext fun n => (K n).R_add (z n) (w n))
    R_smul := fun c z => lp.ext (funext fun n => (K n).R_smul c (z n))
    R_le := fun _ => norm_mkLp_le _ (mul_nonneg hC0 (norm_nonneg _))
    J_add := fun z w => lp.ext (funext fun n => (K n).J_add (z n) (w n))
    J_smul := fun c z => lp.ext (funext fun n => (K n).J_smul c (z n))
    J_le := fun _ => norm_mkLp_le _ (mul_nonneg hC0 (norm_nonneg _))
    ι_add := fun x y => lp.ext (funext fun n => (K n).ι_add (x n) (y n))
    ι_smul := fun c x => lp.ext (funext fun n => (K n).ι_smul c (x n))
    ι_le := fun _ => norm_mkLp_le _ (mul_nonneg hC0 (norm_nonneg _))
    eq := fun z => lp.ext (funext fun n => (K n).eq (z n))
    R_ι := fun x => lp.ext (funext fun n => (K n).R_ι (x n))
    J_ι := fun x => lp.ext (funext fun n => (K n).J_ι (x n))
    R_I := fun z => lp.ext (funext fun n => (K n).R_I (z n))
    J_I := fun z => lp.ext (funext fun n => (K n).J_I (z n)) }

end sums

/-! ### The spaces `XC L` -/

/-- `XC L` is the complexification of `X L`. -/
noncomputable def cplxX (L : ℕ) : Cplx (XC L) (X L) where
  R f := fun t => (f t).re
  J f := fun t => (f t).im
  ι f := fun t => (f t : ℂ)
  C := 1
  C_nonneg := zero_le_one
  R_add f g := funext fun t => Complex.add_re _ _
  R_smul c f := funext fun t => Complex.re_ofReal_mul _ _
  R_le f := by
    rw [one_mul]
    refine V_mono_abs (fun t => ?_) L []
    rw [abs_norm]; exact Complex.abs_re_le_norm _
  J_add f g := funext fun t => Complex.add_im _ _
  J_smul c f := funext fun t => Complex.im_ofReal_mul _ _
  J_le f := by
    rw [one_mul]
    refine V_mono_abs (fun t => ?_) L []
    rw [abs_norm]; exact Complex.abs_im_le_norm _
  ι_add f g := funext fun t => Complex.ofReal_add _ _
  ι_smul c f := funext fun t => Complex.ofReal_mul _ _
  ι_le f := by
    rw [one_mul]
    refine V_mono_abs (fun t => ?_) L []
    rw [abs_norm]; exact (Complex.norm_real _).le
  eq f := funext fun t => by
    change ((f t).re : ℂ) + Complex.I * ((f t).im : ℂ) = f t
    rw [mul_comm]; exact Complex.re_add_im _
  R_ι f := funext fun t => Complex.ofReal_re _
  J_ι f := funext fun t => Complex.ofReal_im _
  R_I f := funext fun t => by
    change (Complex.I * f t).re = -(f t).im
    simp
  J_I f := funext fun t => by
    change (Complex.I * f t).im = (f t).re
    simp

/-- **Theorem 1 for complex scalars.** -/
theorem theorem1C : Theorem1C :=
  ⟨(Cplx.sum (fun n : ℕ => cplxX (n + 1)) 1 fun _ => le_rfl).dunfordPettisC theorem1.1,
    fun h => theorem1.2
      ((Cplx.sum (fun n : ℕ => (cplxX (n + 1)).dual) (2 * 1) fun _ => le_rfl).dunfordPettis h)⟩

/-- The answer to Bourgain's question is no for complex scalars, too. -/
theorem negativeAnswerC : NegativeAnswerC := negativeAnswerC_of_theorem1C theorem1C

end DPPDuals

#print axioms DPPDuals.theorem1C
#print axioms DPPDuals.negativeAnswerC
