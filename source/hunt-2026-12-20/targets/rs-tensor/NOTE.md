# P372 — Rademacher-Sidon versus two- and three-fold tensor Sidon

Worker: constructor, hunt 2026-12-20. Folder: `targets/rs-tensor/`.

## 1. Precise statement attacked

Let (T, m) be a probability space and (ψ_n) a uniformly bounded orthonormal
system in L_2(T, m) (complex scalars allowed). Write

* **Rademacher-Sidon (RS)** with constant α: for every finitely supported (a_n),
  Σ|a_n| ≤ α E_ε ‖Σ ε_n a_n ψ_n‖_∞  (ε_n i.i.d. uniform signs);
* **⊗^k-Sidon** with constant K: for every finitely supported (a_n),
  Σ|a_n| ≤ K ‖Σ a_n ψ_n(t_1)ψ_n(t_2)⋯ψ_n(t_k)‖_{L_∞(T^k, m^{⊗k})}.

Question (Bourgain–Lewko, "Note added"; Pisier MRL 2017, JFAA 2019;
survey arXiv:1607.01053 Remark 10.5): does RS imply ⊗²-Sidon? ⊗³-Sidon?

Known before this hunt (read in the sources, see LOG.md):

* ⊗^k-Sidon ⟹ RS for every k (Bourgain–Lewko, Slepian; Pisier, Chevet).
* RS ⟺ ⊗⁴-Sidon ⟺ ⊗^k-Sidon for all k ≥ 4 (Pisier, MRL 24 (2017), Thm 2.7).
* RS does not imply ⊗¹-Sidon (= Sidon): Bourgain–Lewko's subgaussian examples.
* subgaussian ⟹ ⊗²-Sidon (Pisier, MRL, Thm 1.1).
* k = 2, 3 open (Pisier JFAA intro: "While we cannot decide this for k = 2 or
  k = 3"; survey Remark 10.5; Pisier's 2016 and 2018 talks).

Targets, in order:

1. **k = 3 (positive):** prove RS ⟹ ⊗³-Sidon for uniformly bounded orthonormal
   systems (more generally, bounded systems with a bounded biorthogonal system).
2. **k = 2:** a counterexample (an RS bounded orthonormal system that is not
   ⊗²-Sidon), or a proof.

## 2. Why this is not constant-chasing

Both questions are qualitative: whether one property (an inequality with
*some* constant) implies another (an inequality with *some* constant), uniformly
over all finite subfamilies. No explicit constant matters. Pisier's theorem
already gives RS ⟹ ⊗⁴; the issue is whether 4 can be lowered to 3 or 2 at all.

## 3. Plan

* Read Pisier MRL (arXiv:1602.02430v6; numbering below is that of the arXiv
  PDF) §1–2, §5 and JFAA (arXiv:1704.02969) to isolate what the k ≥ 4 proof
  uses.
  - Pisier's ⊗⁴ proof (Thm 2.7): RS + bounded biorthogonal ⟹ ψ⊗ψ satisfies
    (2.2) [Remark 2.5], i.e. (Prop 2.3) ψ⊗ψ has a Gaussian-dominated
    biorthogonal system; then Remark 2.4 = Thm 1.10/Cor 1.12 (two dominated
    systems with bounded biorthogonal systems ⟹ the tensor product is Sidon,
    via a decomposition t + r with ‖t‖_∧ bounded and ‖r‖_∨ small) is applied
    with both factors equal to ψ⊗ψ, giving ⊗⁴ ("2 + 2"). The matricial
    version is Prop 5.4 + Thm 5.7.
  - Pisier also remarks (Remark 1.13) that the proof of Cor 1.12 only needs
    the *tensor* (ψ¹_n⊗ψ²_n) to be biorthogonal to (φ¹_n⊗φ²_n), e.g. ψ¹
    biorthogonal to φ¹ and only the *diagonal* ∫φ²_nψ²_n = 1 on the second
    factor.
  - JFAA Lemma 14 replaces the Gaussian decomposition by a Riesz product on
    T^N × T^N (Steinhaus variables) with a rotation trick.
* k = 3 idea ("2 + 1"): use the biorthogonal factor once and the RS diagonal
  twice. Concretely: Hahn–Banach gives a bounded family h_z ∈ L_1 (z ∈ Z_4^N)
  with E_z[z_n ∫h_zψ_n] = 1 (diagonal only). For each s ∈ T decompose
  Σ θ_nφ_n(s) z_n z'_n on Z_4^N × Z_4^N by a Riesz product into an L_1-bounded
  part plus a part that is small against products A(z)B(z'). Integrate against
  h_z(t)h_{z'}(t'). The leakage terms Σ_{n≠k} θ_n β_{nk}² are killed by the
  s-variable because ∫φ_nψ_k = δ_{nk}.
* k = 2: the same scheme with two factors leaves the leakage
  L_k(θ) = Σ_{n≠k} θ_n β_{nk}² (β_{nk} = E_z[z_n ∫h_zψ_k]) uncontrolled.
  Attack both directions: (i) look for a dominated family with small column
  leakage; (ii) look for a counterexample, which must be non-subgaussian
  (subgaussian ⟹ ⊗² by Pisier), cannot be a set of characters (Rider), and
  cannot admit a dominated biorthogonal system (Pisier MRL Remark 2.4 with
  Prop 2.3).

## 4. Obstacles foreseen

* k = 3 proof: measurability in s of the Riesz-product decomposition, the
  passage from Rademacher to Z_4-valued multipliers, the finite-dimensional
  Hahn–Banach step (need 0 in the interior), exact bookkeeping of characters
  of Z_4^N in the remainder, and the rotation trick that removes the conjugate
  linear term.
* k = 2: every known RS non-Sidon example is either subgaussian (hence ⊗²) or
  a union of two Sidon systems with a dominated biorthogonal structure; a
  counterexample needs a genuinely new kind of RS system. On the positive side,
  only the diagonal of the RS interpolation is controlled, and Bessel-type
  bounds on the leakage do not decay.
