# LOG — P372 (rs-tensor)

Times are UTC (PT = UTC − 8). Scratch downloads (arXiv sources, PDFs, search
scripts) are kept outside the repository in `/home/ubuntu/work/rs-tensor/`;
nothing there is part of a claim.

## 2026-12-21

**03:19** Read `ATTACK_PROTOCOL.md`, the hunt README/STATE/LOG, the sheets
P368–P372, and the earlier status file
`/home/ubuntu/work/bourgain72/targets/sidon-union/STATUS.md` (read-only).
Created this folder.

**03:20–03:35** Fetched arXiv sources: 1602.02430 (Pisier, MRL; v6 TeX),
1704.02969 (Pisier, JFAA), 1607.01053 (Pisier survey), 1504.05290
(Bourgain–Lewko), 1705.08680 and 1706.03844 (Pisier 2017, checked for any
mention of ⊗³: none). Read:

* MRL §1 (Thm 1.1, Def 1.6, Thm 1.10, Cor 1.11, Cor 1.12, Remark 1.13,
  Remark 1.17), §2 (Prop 2.1, Prop 2.3, Remarks 2.4–2.6, Thm 2.7, Remark 2.8),
  §5 (Prop 5.2, Prop 5.4, Prop 5.5, Thm 5.7).
* JFAA intro (the sentence "While we cannot decide this for k = 2 or k = 3"),
  Remarks 12–13, Lemma 14 (Riesz-product decomposition on T^N × T^N), Thm 15.
* Survey Remark 10.5 ("Here, the cases k = 2 and k = 3 remain open").
* BL, section "Tensor-Sidon implies Rademacher-Sidon" (Slepian argument).

Where the k ≥ 4 argument breaks for k = 2, 3 (my reading): Cor 1.12 needs two
factors, each carrying a dominated system; RS gives only a dominated system
with the correct *diagonal* pairing ∫v(z_n)ψ_n = 1, and Remark 2.5 upgrades
this to a dominated *biorthogonal* system only for ψ⊗ψ (the extra factor φ_n(s)
kills the off-diagonal terms). Pisier therefore uses ψ⊗ψ in both factors.

**03:35** Observation (k = 3): Remark 1.13 says the second factor needs only
the diagonal. So take factor 1 = ψ⊗ψ with the dominated biorthogonal system
(φ_n ⊗ v(z_n)) of Remark 2.5, and factor 2 = ψ with the dominated diagonal
system v(z_n). The tensor (ψ⊗ψ)⊗ψ = ψ⊗ψ⊗ψ is then Sidon ("2 + 1" instead of
"2 + 2"). Decided to write a self-contained proof (Z_4-valued multipliers,
finite-dimensional Hahn–Banach, Riesz product on Z_4^N × Z_4^N, explicit
pairing) so that no lifting or Gaussian domination theory is needed.
Checked each step by hand; the final constant is 8 C'³ α⁴ (α the RS constant,
C' = sup‖ψ_n‖_∞, ‖φ_n‖_∞ ≤ 1).

**03:35–03:50** Openness check.

* arXiv API (script in scratch dir) repeatedly rate-limited (HTTP 429);
  left running in background.
* OpenAlex: works citing Pisier MRL (13), Pisier JFAA (1: Popov,
  arXiv:2612.07735, unrelated statistics) and Bourgain–Lewko (14): none treats
  ⊗² or ⊗³ for RS systems.
* Web search: Pisier's talk slides (Euler Institute June 2016, IAS) list "Open
  question: What about k = 2 or k = 3?"; no later work found claiming either
  case. The survey (2016) and JFAA (2017/2019) both still say open.
* Conclusion: the k = 2 and k = 3 cases are open in the literature as far as I
  can find; no source contains the "2 + 1" combination.

**03:50** Wrote NOTE.md. Next: CONSTRUCTOR.md for k = 3, then a small
exact-arithmetic sanity check of the Riesz-product lemma, then k = 2.

**03:54–04:07** `sanity_check.py`.

* Part A, exact arithmetic over Q(i): Lemma 3. The first version computed the
  Fourier transform of ρ′ naively and ran for more than 10 minutes at N = 3,
  so I killed it. It now computes the transform one factor at a time and
  caches ν, and runs in about 26 s.
* Part B, floating point: the whole k = 3 construction. With h_z affine in z,
  the remainder e_k came out around 1e-15. The rotation average kills
  degree-2 terms, so that test said nothing about the bound on e_k. I added
  degree-3 terms to h_z, and runs with ε = 1, so that the bound on |e_k| is
  tested where it is not trivially met.
* Result: all checks pass (`sanity_check_output.txt`).

**04:07–04:10** Wrote CONSTRUCTOR.md: Theorem 1 (⊗³), Corollaries 2–3,
Theorem 1′ (mixed version), full proof, relation to Pisier, scope section.
Re-checked Theorem 1′. Its interior-point step does not need a bounded
biorthogonal system: g_n = sgn-bar(ψ_n)1_A/∫_A|ψ_n| works.

**04:10–04:27** k = 2 attack, on paper. Lines tried and where each stops:

* Leakage. The k = 3 construction with two factors leaves
  L_k(θ) = Σ_{n≠k} θ_n β_nk², with β_nk = E_z[z_n⟨h_z, ψ_k⟩]. Small leakage
  for all θ gives ⊗² (written as the sufficient condition in CONSTRUCTOR §6).
  RS controls only β_kk.
* Two families with different supports. Use one family lower triangular
  (β_nk = 0 for k < n) and one upper triangular. Then the leakage vanishes
  exactly. Each triangular family exists iff a Hahn–Banach condition (LT) or
  (UT) holds. I tried a union of two Sidon systems with interleaved order;
  (LT) seems able to fail there, so this does not help in general.
* Full biorthogonality (D), meaning a μ₄-dominated biorthogonal system. It is
  equivalent to RS plus R-boundedness on span(ψ) of the coordinate
  projections Q_n = φ_n⊗ψ_n. Subgaussian systems satisfy it.
* Looking for a counterexample in which two subspaces have nearly equal
  kernels (Σ_{n∈E} ψ_n(s)ψ_n(t) ≈ Σ_{n∈F} ψ_n(s)ψ_n(t) in sup norm). This
  fails for character bases. Additive structure (for example bent functions
  on a subspace of Z₂^m) leaves too few effective points for RS. A two-block
  design needs a near-isometry π of a rich subset of the cube that is
  uncorrelated with the identity. Sign flips are rigid, because the closeness
  graph is connected. Sign or clipped rounding of a Hadamard transform
  distorts correlations by a factor 2/π, or stays correlated with the
  identity. No construction found.
* Martingale and stopping-time designs, modelled on Pisier's JFAA Cor 5
  (a union of two orthogonal Sidon systems that is not Sidon). For the
  tensor square, a "player" steers two paths with one bit per step and
  collects a constant fraction. Such systems are subgaussian anyway, and so
  ⊗² by Pisier Thm 1.1.
* Unions of two orthogonal Sidon systems. Proving ⊗² would improve JFAA
  Thm 15 from ⊗⁴ to ⊗² for this class. The cross-block leakage term is the
  same obstacle as above: one would need a dominated biorthogonal system for
  one block that annihilates the other block.
* Bilinear criterion. A flat F = Σ a_n ψ_n⊗ψ_n forces
  Φ_a(β, β′) = Σ_{n,k} θ_n a_k β_nk β′_nk to be nearly 0 for all admissible
  pairs. Small perturbations of β move Φ_a only by their ℓ₁ size, so this
  gives nothing yet.
* Found the example (ρ ± χ)/√2, a union of two Sidon systems that is ⊗²-Sidon
  and fails Pisier's (2.2). Real version: ρ_j Rademacher and
  χ_j = √2 cos(j s₂).

**04:27–04:31** `check_prop4.py`, a floating-point illustration of the
example; output in `check_prop4_output.txt`. The ⊗² ratio stays at or above
1.37 on random trials. The (2.2) ratio N/E‖2Σg_j cos(j·)‖_∞ grows like
√(N/log N).

**04:31–04:40** Added Proposition 4 to CONSTRUCTOR.md as §6.1, with its proof:
(2.2) is neither implied by RS nor necessary for ⊗². Checked against the
source that Pisier's g_n are complex Gaussians (arXiv v6 (1.4)), and adjusted
the constant in (d) by √2. Checked the remark that blocks on independent
coordinates lose at most a factor 2: for real mean-zero F_i,
‖ΣF_i‖_∞ = max(Σ sup F_i, −Σ inf F_i) ≥ ½Σ‖F_i‖_∞.

**04:40–05:00** More k = 2 work on paper, none of it conclusive:

* Rademacher block plus a ⊗²-Sidon block. A Riesz-product ("noise")
  coupling Π(1 + ρθ_n r_n(s) r_n(t)) in the Rademacher variables sees the
  Rademacher block linearly (ρθ_n) and an orthogonal block only at order ρ².
  This suggests a union r ∪ g with g ⊥ r is ⊗²-Sidon as soon as g is (see
  05:20).
* Full-cube rigidity. If the rows of the system are a graph x ↦ (x, π(x))
  over the whole cube, flatness of Σ a_n ψ_n⊗ψ_n forces π to be close to a
  signed permutation, which contradicts orthogonality. So a two-block
  counterexample cannot live over the full cube.
* Transfer to G × G in both tensor factors (JFAA Thm 15 style). It loses
  too much: some bounded extensions T̃_1 identify the two blocks, and then the
  transferred tensor vanishes identically. This is why Pisier transfers only
  one factor.

**05:00–05:10** Hostile re-read of CONSTRUCTOR.md §3.3 (from (L1)) to §7.
Re-derived (L1)–(L3), the choice ε = (κ²C′³)⁻¹ ≤ 1, the bound |e_k| ≤ ½, the
normalisation in Corollary 2, and every step of Proposition 4. Re-checked the
citations against the sources: BL Theorem 4 is Problem 1, Theorem 2, 3, 4 on
one counter, so the number is right; Pisier MRL Remark 2.6 (Chevet) and the
§2 sentence on Gaussian versus sign RS are as cited. No mathematical errors
found. NOTE.md cited "Pisier's Thm 1.16" for dominated biorthogonal systems;
that remark is about w₀(δ). Corrected it to Remark 2.4 with Prop 2.3.

**22 Dec, 04:40 UTC (coordinator).** The constructor's session ended before the
proof of Theorem 5 was written into CONSTRUCTOR.md (the text pointed to a
non-existent §5.3). Written out now as §4A from the construction in
`check_k2_counterexample.py`, with every step proved (Hoeffding + union bound;
invariance of U under x -> -x and x -> x·w(z); orthonormality; RS by
conditioning on δ = εε'; the identity f⊗f − g⊗g = u⊗v + v⊗u; one infinite system on
independent coordinates). §6 corrected: k = 2 is settled negatively, not open.
Both theorems still need the hostile audit and the blind reconstruction.
