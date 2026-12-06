# sl2-energy — ALT: two-scale decoupling along the canonical-line filtration

Author: Paata Ivanisvili. Role: ALTERNATE CONSTRUCTOR.
- The first pass (everything except the Remark at the end of §3 and the note in §5 item 1) was written without
  reading KILLER.md or any other attacker file for this target. Its inputs were NOTE.md, STATUS.md,
  BK arXiv:1310.7190 §6 and Oh arXiv:1602.05861.
- After the first pass I read KILLER.md §1 and the end of BLIND1.md §4. Nothing in either changes §§1–4.

Tags follow PROTOCOL.md. Nothing below is PROVED until AUDIT.md records a hostile audit and a blind
reconstruction. "CLAIM" means: a complete proof is written here and the author found no gap, but it has not been audited.

## 0. RETURN (summary)

* **Main claim (CLAIM, complete proof in §§2–4, awaiting audit): E(S_N) ≪_ε N^{4+ε}.** This is the full
  Bourgain–Kontorovich conjecture (BK Conj. 6.3 / 1.32). It improves on 13/3 with no excision.
* **Mechanism (not decoupling-excision).**
  - Every A ∈ SL_2(Z) lies on a *canonical line* ℓ(x_A, A x_A) = {B : B x_A = A x_A}. Here x_A is a primitive
    vector minimising μ(A) = max(|x|, |Ax|), the geometry-of-numbers minimum. Minkowski gives μ ≤ 1.2 N^{1/2}.
  - Split the shell into O(log² N) layers P_{X,W}: |x_A| ~ X, |w_A| ~ W, with M := max(X,W).
  - On each layer, apply the same cone decoupling theorem at **two different scales**:
    - K = N (BK's slabs). The new input is an arithmetic slab-occupancy bound of N/M² + 1 instead of N/s.
    - K = M². Each 1/M²-cap of the cone meets only O(1) canonical lines of the layer. This uses the Farey
      separation of rational directions of height < 2X, plus the angular localisation of lines.
  - The two layer bounds multiply to **exactly N^8**, for every (X,W). So each layer has energy ≤ N^{4+ε}.
* **Arithmetic inputs.**
  - Lines of SL_2(Z) are exactly ℓ(x,w) with x, w primitive and step |x||w| (Lemma 1).
  - Rational directions of height < 2X are 1/(4X²)-separated (Lemma 3).
  - Minkowski's theorem for μ (Lemma 5).
  - Counting primitive vectors (Lemma 6).
* **Conditional / fallback results** (§7). These matter only if the audit kills the main claim. The precise
  missing lemma in each failure mode is stated there.
* **Numerics (NUMERICAL, §6).** Every geometric lemma is checked on all of S_N ∩ shell at N = 120 and N = 400.
  Exact layer energies were computed at N = 100 and N = 200.
  - All layers have E ≤ 2.2 N^4.
  - Most layers have E/|P|² ≈ 3, the trivial minimum.
  - The decoupling ratio E(P)/(K² Σ_β E(P_β)) at the new scale K = M² stays bounded (≤ 11.4 at N = 200). For every
    layer already populated at N = 100, it decreases from N = 100 to N = 200.

## 1. Notation and the two external inputs

**Norms and sets.**
- ‖A‖ is the Frobenius norm. S_N = {A ∈ SL_2(Z) : ‖A‖ < N}.
- Sh_N = {A ∈ SL_2(Z) : N/2 ≤ ‖A‖ < N} is the shell. Assume N ≥ 10.
- E(P) = #{(a,b,c,d) ∈ P⁴ : a+b = c+d}.
- **Quasi-triangle inequality:** E(P_1 ∪ … ∪ P_m) ≤ m³ Σ E(P_i). This is Hölder in L⁴ of the torus.
- **Trivial bound:** E(P) ≤ |P|³.

**Vectors.** J = [[0,−1],[1,0]], so Jx = (−x_2, x_1). "Primitive" means gcd = 1. |·| is the Euclidean norm.

**Singular values.** Write A = σ_1 u_1 v_1^T + σ_2 u_2 v_2^T with σ_1 σ_2 = 1 and σ_1² + σ_2² = ‖A‖².
- On Sh_N, σ_1 ≥ (N²/4 − 1)^{1/2} ≥ 0.49 N.
- In BK's coordinates A = k_θ a_t k_φ: θ is the angle of the column direction [u_1], φ is (up to sign) the angle
  of the row direction [v_1], and t = log σ_1.
- The angle pair (θ, φ) lives on T² / ((θ,φ) ~ (θ+π, φ+π)).
- A **BK slab** is a set {θ ∈ I, φ ∈ I', t ∈ I''} with |I| = |I'| = c/N and |I''| = c, for a small absolute c.

**(F1) BK slab lemma** [BK §6]. Any two points of Sh_N in one slab satisfy det(A_1 − A_2) = 0. Since {det = 1} ⊂ R⁴
contains no affine 2-plane (its projective closure is a smooth quadric in P⁴), the points of Sh_N in one slab are
**collinear**. Numerically: 0 non-collinear pairs in about 2·10⁶ slabs at N = 400 with c ≤ 0.2 (§6).

**(F2) Cone decoupling at every scale** [Oh, arXiv:1602.05861, Thm 1.2, with n = 3, p = 4].
- Setting: a conical surface in R^{n+1} over a compact (n−1)-surface E_0 with non-vanishing Gaussian curvature
  (any signature), lying in an affine hyperplane that misses 0.
- Statement: for every small δ > 0, ‖f‖_p ≤ C_{ε} δ^{n/p − (n−1)/2 − ε} (Σ_a ‖Ξ_a * f‖_p^p)^{1/p} when p ≥ 2 + 4/(n−1).
- Caps: Π_{a,δ} has dimensions δ × δ^{1/2} × δ^{1/2} × 1, indexed by a δ^{1/2}-separated set of directions on E_0.
- At n = 3, p = 4 the constant is δ^{−1/4−ε}.

The cone Γ = {ξ ∈ M_2(R) = R⁴ : det ξ = 0, 1/4 ≤ ‖ξ‖ ≤ 2} is covered by finitely many such conical surfaces, with
E_0 a compact piece of a one-sheeted hyperboloid. For example, use the charts {cos α · ξ_11 + sin α · ξ_21 = 1}
(α in a finite set) and their (2,2)-rotations. The cross-section of Γ is parametrised by the pair of directions
([u],[v]) of the rank-one matrix r·u v^T. Oh's caps at scale δ are, up to bounded distortion, the δ^{1/2}-boxes in
this pair of angles.

**Lemma D (discrete decoupling at any scale; CLAIM — standard transfer of (F2), the same transfer BK use at K = N).**
Let 1 ≤ K ≤ 2N and P ⊂ Sh_N. Partition the (θ,φ)-torus into boxes β of side 1/K, and let P_β be the set of
A ∈ P with (θ(A), φ(A)) ∈ β. Then

  E(P) ≤ C_ε K^{2+ε} Σ_β E(P_β).

*Proof.*
1. Put η = A/N. Its distance to the rank-one matrix (σ_1/N) u_1 v_1^T ∈ Γ is σ_2/N ≤ 2.1/N² ≤ 9δ, with δ := K^{−2}.
   That rank-one matrix has exactly the angle pair (θ(A), φ(A)). So {A/N : A ∈ P_β} ⊂ CΠ_{a(β),δ} for a cap a(β),
   and each cap is used by O(1) boxes.
2. Let g_β(y) = Σ_{A ∈ P_β} e(⟨A, y⟩/N). It is N-periodic in each coordinate.
3. Choose φ_R = |ψ(·/R)|² with ψ̂ ∈ C_c^∞, ψ(0) ≠ 0 and R = N². Then φ_R ≥ c_0 on B(0, c_1 R), φ_R decays rapidly,
   and supp φ̂_R ⊂ B(0, C/R) ⊂ B(0, Cδ). Set F_β = φ_R g_β, so supp F̂_β ⊂ C'Π_{a(β),δ}.
4. (F2) holds for arbitrary pieces with Fourier support in enlarged caps. Indeed, Ξ_a * F = Σ_{O(1) β} Ξ_a * F_β
   and ‖Ξ_a * F_β‖_4 ≤ ‖Ξ_a‖_1 ‖F_β‖_4. Applied to F = Σ_β F_β this gives ‖F‖_4⁴ ≤ C_ε δ^{−1−ε} Σ_β ‖F_β‖_4⁴.
5. Periodicity gives ∫_{[0,N]⁴} |g|⁴ = N⁴ E(P).
   - Lower bound: ‖φ_R g‖_4⁴ ≥ c (R/N)⁴ N⁴ E(P), counting full periods inside B(0, c_1 R).
   - Upper bound: ‖φ_R g_β‖_4⁴ ≤ C (R/N)⁴ N⁴ E(P_β), by the decay of φ_R.
   - Dividing gives the claim with δ^{−1} = K². ∎

Only the cap scale changes between the two uses of Lemma D below (K = N and K = M²). BK's own use is the case K = N.

## 2. Arithmetic–geometric lemmas (all CLAIM; elementary proofs given)

**Lemma 1 (lines of SL_2(Z)).** Let A ≠ B ∈ SL_2(Z) with det(B − A) = 0. Then the line AB is

  ℓ(x,w) := {C : Cx = w} ∩ {det = 1} = {A + k w (Jx)^T : k ∈ R},

for primitive x, w ∈ Z², unique up to (x,w) ~ (−x,−w). Its integer points are those with k ∈ Z, and consecutive
integer points are at Frobenius distance |x||w|. Moreover A ∈ ℓ(x,w) ⟺ A^T ∈ ℓ(Jw, Jx).

*Proof.*
1. Write B − A = m w y^T with w, y primitive and m ∈ Z∖{0}.
2. det(A + t w y^T) = 1 + t y^T A^{−1} w, and this equals 1 at t = m. Hence y ⊥ x := A^{−1} w.
3. x is integral and primitive (A ∈ SL_2(Z)), so y = ±Jx.
4. Every A + t w (Jx)^T maps x to w, and conversely {C : Cx = w, det C = 1} is that line.
5. Transpose: A^T J A = J, so A^T J w = A^T J A x = Jx. ∎

**Lemma 2 (angular localisation).** Let A ∈ Sh_N ∩ ℓ(x,w). Then

  |sin ∠([v_1], [Jx])| ≤ 2.05 |w| / (N|x|),  |sin ∠([u_1], [w])| ≤ 2.05 |x| / (N|w|).

*Proof.*
1. |w|² = |Ax|² = σ_1² (v_1·x)² + σ_2² (v_2·x)² ≥ σ_1² (v_1·x)².
2. Also |sin ∠([v_1],[Jx])| = |v_1·x| / |x|. Combine with σ_1 ≥ 0.49 N.
3. For the column direction, apply this to A^T ∈ ℓ(Jw, Jx) (Lemma 1): the row direction of A^T is [u_1], and
   J(Jw) = −w. ∎

**Lemma 3 (Farey separation).** If x ≠ ±x' are primitive with |x|, |x'| < 2X, then
|sin ∠([x],[x'])| = |x ∧ x'| / (|x||x'|) ≥ 1/(4X²). ∎

**Lemma 4 (slab occupancy of a line).** There is an absolute C_0 such that for every line ℓ = ℓ(x,w) and every BK slab Σ,

  |ℓ ∩ Σ ∩ Sh_N| ≤ C_0 (1 + N / max(|x|,|w|)²).

*Proof.*

*Reduction.* Assume |w| ≥ |x|. Otherwise transpose: A ↦ A^T maps ℓ(x,w) to ℓ(Jw,Jx), maps slabs to slabs
(it swaps θ and φ), and swaps |x| and |w|. The proof below only uses the φ-window.

*Coordinates on the line.*
- Use the orthonormal basis e = Jx/|x|, f = x/|x|.
- For C ∈ ℓ: C f = q := w/|x| is fixed, and C e =: s changes by |x| w per integer step.
- det C = 1 gives |s ∧ q| = 1. So s = σ ŵ + h ŵ^⊥, with h = ±|x|/|w| fixed (|h| ≤ 1) and σ ∈ R changing by
  |x||w| per step.
- ‖C‖² = σ² + h² + |q|².

*Case |q| ≥ N/100.* The step is |x||w| = |x|² |q| ≥ N/100, so ℓ has ≤ 201 points in the ball.

*Case |q| < N/100.*
1. On Sh_N, σ² ≥ N²/4 − 1 − N²/10⁴ ≥ N²/5. So the points of ℓ ∩ Sh_N form two runs (σ > 0 and σ < 0), each an
   arithmetic progression in σ.
2. In the basis (e,f), C^T C = [[|s|², σ|q|], [σ|q|, |q|²]]. Its top eigenvector is at angle γ from e, with
   tan 2γ = F(σ) := 2σ|q| / (σ² + h² − |q|²).
3. Here |F| ≤ 0.05. Also F'(σ) = −2|q|(σ² + |q|² − h²) / (σ² + h² − |q|²)² has constant sign and
   |F'| ≥ 1.9 |q| / N².
4. Hence |Δφ| = |Δγ| ≥ 0.94 |q| |Δσ| / N² = 0.94 |w|² |Δk| / N² along a run.
5. A slab has |Δφ| ≤ c/N, so each run meets Σ in ≤ 1 + 1.1 c N / |w|² points. ∎

**Lemma 5 (canonical line; geometry of numbers).** Let μ(A) := min{max(|x|, |Ax|) : x ∈ Z² primitive}.
- For A ∈ S_N, μ(A) ≤ (4/π)^{1/2} (2 + ‖A‖²)^{1/4} ≤ 1.2 N^{1/2}.
- Fix a minimiser x_A and put w_A := A x_A. Then A ∈ ℓ(x_A, w_A), and every line ℓ(x',w') through A has
  max(|x'|,|w'|) ≥ μ(A).

*Proof.* The ellipse {|x|² + |Ax|² ≤ λ²} has area π λ² / det(I + A^T A)^{1/2} = π λ² / (2 + ‖A‖²)^{1/2}.
Minkowski gives a nonzero lattice point once the area is ≥ 4. Divide that point by its gcd to make it primitive.
The second statement holds because x' is a candidate in the minimum. ∎

**Lemma 6 (counting).** Let L_{X,W} := {ℓ(x,w) : X ≤ |x| < 2X, W ≤ |w| < 2W}. Then |L_{X,W}| ≤ 2^{10} X² W², and
|ℓ(x,w) ∩ S_N| ≤ 2N/(|x||w|) + 1. ∎

## 3. Layers and the layer bound

For dyadic X, W ∈ {1, 2, 4, …} with X, W ≤ 1.2 N^{1/2}, set

  P_{X,W} := {A ∈ Sh_N : X ≤ |x_A| < 2X, W ≤ |w_A| < 2W},  M := max(X,W).

By Lemma 5 these O(log² N) sets partition Sh_N. Any choice of minimiser x_A works. For A ∈ P_{X,W}:
- μ(A) ≥ M;
- A lies on its canonical line in L_{X,W}.

**Proposition 7 (CLAIM).** E(P_{X,W}) ≤ C_ε N^{4+ε} uniformly in X and W.

*Proof.* Let P = P_{X,W}.

**(a) Slab scale, K = N.**
1. A 1/N-box β is a union of O(c^{−3}) BK slabs, using the radial windows of length c in t ∈ [log(N/2), log N].
2. By (F1), the points of P in one slab lie on a single line ℓ'. That line passes through a point A of P.
3. By Lemma 5, max(|x'|,|w'|) ≥ μ(A) ≥ M. So by Lemma 4 every slab contains ≤ C_0 (1 + N/M²) points of P.
4. With Lemma D:

  E(P) ≤ C_ε N^{2+ε} Σ_slabs |P ∩ Σ|³ ≤ C_ε N^{2+ε} (1 + N/M²)² |P|.  (a)

**(b) Cap scale, K = M² (≤ 1.44 N).** Here assume XW ≤ N.
1. Fix a box β of side 1/M² and take A ∈ P_β.
2. Lemma 2: the direction [Jx_A] lies within angle 6.5 W/(NX) of [v_1(A)], whose angle is in an interval of
   length 1/M².
3. Lemma 3: such directions are 1/(4X²)-separated. So [x_A] takes at most (1/M² + 13 W/(NX)) · 4X² + 1
   ≤ 4 + 52 + 1 = 57 values.
4. Symmetrically, [w_A] takes at most 4W²/M² + 52 XW/N + 1 ≤ 57 values.
5. So P_β is covered by ≤ C_1 := 2 · 57² canonical lines. Then E(P_β) ≤ C_1³ Σ_ℓ |ℓ ∩ P_β|³.
6. Summing over β and using Lemma 6, Lemma D gives

  E(P) ≤ C_ε M^{4+2ε} Σ_{ℓ ∈ L_{X,W}} |ℓ ∩ S_N|³ ≤ C_ε M^{4+2ε} · X²W² · (3N/(XW))³
       = C_ε N^{ε} · N³ M⁴ / (XW).  (b)

**Combination.** Lemma 6 also gives |P| ≤ 3 · 2^{10} N XW when XW ≤ N.
- *Case XW > N:* M² > N, so (a) gives E ≤ C N^{2+ε} |S_N| ≤ C N^{4+ε}.
- *Case XW ≤ N, M² ≥ N:* (a) gives E ≤ C N^{3+ε} XW ≤ C N^{4+ε}.
- *Case XW ≤ N, M² < N:* (a) gives E ≤ C N^{5+ε} XW / M⁴ and (b) gives E ≤ C N^{3+ε} M⁴ / (XW).
  Their product is C N^{8+2ε}, so min ≤ C N^{4+ε}. ∎

The extremal layers, where (a) = (b), satisfy M⁴ = N XW. For example X = N^{1/3}, W = 1, or X = W = N^{1/2}.
The first is exactly the critical N^{1/3} scale behind BK's excision and the 13/3 argument. There, (a) alone loses
(N/M²)², and (b) recovers it.

**Remark (why single-scale decoupling stops at 13/3, and why two scales do not).** Take the elements whose lines
have step |x||w| ≈ N^{2/3}, hence about N^{1/3} points per line.
- At K = N this layer costs N^{2} · (N^{1/3})² · N^{5/3} = N^{13/3}. Neither the occupancy improvement of Lemma 4
  nor any trivial bound beats this. For example, min(N^5/M², N³M⁴) still peaks at N^{13/3}.
- Inside this layer (XW = N^{2/3}), (b) gives N^{7/3} M⁴ and (a) gives N^{17/3}/M⁴. The minimum is ≤ N^4 for every
  M, and ≤ N^{11/3} at both ends M = N^{1/3} and M = N^{1/2}.
- The point is that at cap scale 1/M² each cap still contains only O(1) lines (Lemma 3, the Farey spacing of their
  directions). Meanwhile the decoupling loss drops from N² to M⁴.
- So the obstruction "decoupling loses N² on short integral lines" is specific to the cap scale 1/N.

## 4. The theorem

**Theorem A (CLAIM; awaiting audit).** For every ε > 0, E(S_N) ≤ C_ε N^{4+ε}.

*Proof.*
1. Write S_N = S_{10} ∪ ⋃_{j ≥ 0} Sh_{N 2^{−j}}, with O(log N) shells (stop when N 2^{−j} < 10).
2. Split each shell into the O(log² N) layers of §3. That gives m = O(log³ N) pieces in total.
3. Each piece has energy ≤ C_ε N^{4+ε} by Proposition 7 at its own scale, and S_{10} is finite.
4. The quasi-triangle inequality gives E(S_N) ≤ m⁴ C_ε N^{4+ε} ≤ C'_ε N^{4+2ε}. ∎

Consequence (from BK Thm 1.34, conditional there on Conj. 1.32; CONDITIONAL on Theorem A surviving audit): the level
of distribution α = 1/3 − η for the trace sets of BK Thm 1.30.

## 5. Audit checklist (the steps a hostile auditor should hit first)

1. **Lemma D at K < N.**
   - Oh's Thm 1.2 is stated for one conical surface over one compact E_0, with global L⁴(R⁴) norms and a fixed
     smooth partition of unity.
   - Check the finite chart cover of Γ.
   - Check the reduction to arbitrary pieces with Fourier support in O(1)-enlarged caps.
   - Check the periodisation with R = N² and that the constants are uniform in K ∈ [1, 2N].
   - Check that frequencies A/N lie within 2.1/N² ≤ 9K^{−2} of Γ.
   - Post-first-pass note: KILLER.md §1.3 independently checks Oh's hypotheses (no curvature-sign condition,
     endpoint p = 4 included) and the periodic transfer for an arbitrary subset of a dyadic shell, at K = N.
     The only new thing here is using the same theorem at the larger δ = K^{−2}.
2. **Lemma 4.**
   - The formula tan 2γ = 2σ|q| / (σ² + h² − |q|²) and the sign/size of F'.
   - The case split at |q| = N/100.
   - The transpose reduction swapping θ ↔ φ.
   - That only the φ-window is used.
3. **(F1) collinearity** for BK's c, and that BK slabs refine 1/N-boxes into O(c^{−3}) pieces.
4. **The cap count in (b).** It uses K = M² and XW ≤ N. The bound is
   4X²/M² + 52 XW/N + 1 ≤ 57, and the same for W.
5. **Layer bookkeeping.**
   - The minimiser x_A need not be unique; any choice works.
   - A ↦ −A maps ℓ(x,w) to ℓ(x,−w), which lives in a different cap since (θ,φ) shifts by π in one coordinate.
     This changes nothing.
   - X or W = 1 is allowed.
6. **Novelty.** A read-only search found no prior proof:
   - BK (Discrete Analysis 2018) state the bound as open.
   - Jing–Wu arXiv:2608.14467 treats surfaces in R³, not this 3-fold in R⁴.
   - Nothing else on this question turned up.
   - BK use decoupling only at K = N (their Remark 6.22 explains why the full set fails *at that scale*).

## 6. Numerics (NUMERICAL; exact enumeration, double-precision SVD for angles)

Scripts are in code/alt/ (geomcheck.py, layers.c, deep.c). Raw outputs are in /agent/work/sl2energy/alt/.

**Geometric lemmas** (geomcheck.py, every A ∈ Sh_N):

| N | Lemma 2 max ratio (row / col) | max μ/√N | Lemma 4: max (occ−1)/(N/μ²), c = .05/.1/.2 | non-collinear slab pairs |
|---|---|---|---|---|
| 120 | 2.001 / 2.001 | 0.970 | 0.042 / 0.083 / 0.167 | 0 |
| 400 | 2.000 / 2.000 | 0.982 | 0.042 / 0.092 / 0.182 | 0 |

The predicted bounds are 2.05 (Lemma 2) and 1.2 (Lemma 5).

Cap count (b) at N = 400, with boxes of side 1/M²:
- At most 13 distinct canonical lines per box over all 25 layers.
- At most 3 lines per box on layers with 256 XW ≤ N.

**Direct test of the two decoupling scales** (layerdec.c). For each layer P = P_{X,W} it computes
R(K) = E(P) / (K² Σ_β E(P_β)), with boxes of side 1/K in (α, β) = (atan2(b−c, a+d), atan2(b+c, a−d)). Lemma D
predicts R(K) ≤ C_ε K^ε, so for a fixed layer R(M²) must stay bounded as N grows.

| layer (X,W) | R(M²) at N = 100 → 200 | R(N) at N = 100 → 200 |
|---|---|---|
| (1,1) | 6.18 → 4.79 | 0.008 → 0.002 |
| (1,2) | 1.73 → 0.84 | 0.060 → 0.009 |
| (2,2) | 7.92 → 4.11 | 0.167 → 0.024 |
| (2,4) | 8.63 → 3.31 | 1.13 → 0.24 |
| (4,4) | 19.0 → 11.4 | 2.40 → 0.86 |
| (8,8) | 0.05 → 5.51 (newly populated) | 0.02 → 0.94 |

All 16 layers at N = 200 have R(M²) ≤ 11.4 and R(N) ≤ 1.2. For every layer already populated at N = 100, R(M²)
decreases from N = 100 to N = 200. So the coarse-scale step (b) behaves as Lemma D says.

**Exact layer energies** (layers.c, Frobenius norm, shell N/2 ≤ ‖A‖ < N):

| layer (X,W) | N = 100: \|P\|, E/\|P\|², E/N⁴ | N = 200: \|P\|, E/\|P\|², E/N⁴ |
|---|---|---|
| (1,1) | 2352, 7.58, 0.419 | 4640, 11.59, 0.156 |
| (1,2) | 2880, 3.67, 0.304 | 5680, 4.22, 0.085 |
| (2,2) | 3472, 3.26, 0.393 | 6912, 3.28, 0.098 |
| (4,4) | 8208, 3.21, 2.165 | 21776, 3.13, 0.928 |
| (8,8) | 64, 3.28, 0.0001 | 12272, 3.06, 0.288 |
| shell | 45472, 5.28, 109.2 | 179536, 5.28, 106.4 |

All 16 layers at each N have E/N⁴ ≤ 2.2. Every layer except (1,1), (1,2) and (2,1) has E/|P|² ∈ [3.00, 3.24].
- The trivial lower bound is about 3|P|² (diagonal plus M = 0, since P = −P).
- The visible excess sits in the layers with M ≤ 2, whose lines have ≳ N/4 points. In layer (1,1), E grows like
  N^{2.6} between N = 100 and 200; (b) predicts ≤ N³.

**Deep set** D(S) = {A ∈ S_N : some line through A has |x||w| ≤ S} (deep.c; N = 20 cross-check:
E(S_20) = 45,261,972, equal to the value in STATUS.md):

| N | E(D(1))/N³ | E/\|D\|², S = 1, 2, 4, 8, 16 |
|---|---|---|
| 50 | 137 | 27.6, 9.6, 6.5, 7.9, 8.9 |
| 100 | 133 | 52.6, 14.9, 6.7, 6.6, 8.6 |
| 141 | 131 | 73.1, 19.3, 7.2, 6.1, 7.9 |
| 200 | 130 | 102.6, 25.6, 8.1, 5.7, 7.0 |

E(D(1)) ≈ 130 N³ is the pure-line contribution. Apart from that, the deep set behaves like |D|² · O(1).

## 7. Failed routes, conditional fallbacks, and the missing lemma in each failure mode

**FAILED (they reproduce 13/3 and do not beat it):**
- (i) The per-cusp divisor lemma (D ≡ 2 + α + ᾱ mod |u_1 ∧ u_2| on first-row fibers), summed over cusps.
- (ii) The two-sided cusp split, which gives r_{D(S)}(M) ≪ S^{3/2} N^ε.
- (iii) Layering by μ with decoupling only at K = N.
- (iv) Plain Szemerédi–Trotter-type incidence bounds in the fibers.

Route (iii) is exactly (a) above. The missing ingredient was the second scale (b).

**CONDITIONAL fallbacks** (relevant only if the audit breaks part of §§1–4):
- **Lemma D at K < N fails.** Then the missing lemma is precisely: *ℓ⁴-decoupling for the (2,2) cone at cap scale
  1/K, K ∈ [1,N], with loss K^{2+ε}, for frequency sets within N^{−2} of the cone.*
  - Any loss K^{2+a} gives E(P_{X,W}) ≤ N^{3+ε} M^{4+2a}/(XW) in (b).
  - Combined with (a), max over layers of min((a),(b)) is N^{4 + a/(2+a) + ε}. The worst layer is
    X = W = N^{1/(2+a)}.
  - This beats 13/3 iff a/(2+a) < 1/3, i.e. a < 1.
- **Lemma 4 fails** (occupancy only N/s with s = |x||w|, BK's naive bound). Then the excision split
  D(S) ∪ (S_N ∖ D(S)) gives E ≪ N^ε (N^6/S² + E(D(S))).
  - The missing lemma is *E(D(S)) ≪ N^{3+ε} S^α*.
  - The splitting level S ranges up to about N, since D(1.44N) = S_N.
  - This yields exponent (6+6α)/(2+α) for 1 ≤ α ≤ 2: it beats 13/3 iff α < 8/5, and gives 4 for α ≤ 1.
  - Numerically, E(D(S)) ≈ 130 N³ + (6 to 9)·|D(S)|², with |D(S)| ≈ N S up to logarithms (§6). This is
    consistent with α ≤ 1 up to logarithms. So the lemma is numerically plausible, but it is not proved
    independently of Theorem A.
- **The cap count in (b) fails.** The needed statement is: *a 1/M²-cap meets at most T = O(N^ε) canonical lines
  of P_{X,W}.* A count T multiplies (b) by T³ (quasi-triangle), so the final bound becomes N^{4+ε} T^{3/2}.
  Numerically T ≤ 13 (§6).

## 8. Files

- code/alt/deep.c: exact energy of D(S) and of S_N; also the cross-check against STATUS.md.
- code/alt/layers.c: computes μ, x_A by Gauss reduction, and the exact energy of every layer P_{X,W} and of the
  shell. Build: `gcc -O3 -march=native -fopenmp -o layers layers.c -lm`.
- code/alt/geomcheck.py: checks Lemmas 2, 4 and 5, slab collinearity, and the cap count (b).
- code/alt/layerdec.c: computes the decoupling ratios R(M²) and R(N) for every layer (includes deep.c). Build:
  `gcc -O3 -march=native -fopenmp -o layerdec layerdec.c -lm`.
- Outputs: /agent/work/sl2energy/alt/{geom400.txt, layers100.txt, layers200.txt, layerdec100.txt,
  layerdec200.txt, runs_deepF.txt}.
