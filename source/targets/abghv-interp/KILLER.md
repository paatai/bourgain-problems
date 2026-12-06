# abghv-interp: KILLER report (first pass)

Role: KILLER (BOURGAIN72). Written 2026-12-05, 12:50-13:40 PT.

Read:
- PROTOCOL.md, prompts/ROLES.md, targets/abghv-interp/NOTE.md, STATUS.md.
- The ABGHV scan pages pg-03 ... pg-25 (journal pp. 530-552), read as images.
- The Vymenets text (`/agent/work/abghv/vym_aa564.txt`, pp. 129-132), for his definitions of por and γ_{H_1}.
- CONSTRUCTOR* files were **not** read.

Code (written from scratch; the STATUS scripts were not opened) is in `code/killer/`. Raw outputs are in
`/agent/work/abghv/killer_*_out.txt`. Numerics are NUMERICAL (mpmath at 25-40 digits, or float64 LP); the proofs
below do not depend on them.

---------------------------------------------------------------------------------------------------------------

## 0. Verdict list

| Item | Verdict | One-line evidence |
|---|---|---|
| (a) b_0 in Lemma 1 = the conjectured constant; no hidden restriction | **SURVIVES** | Same b_0 (and b = b_k, and Vymenets' γ_{H_1}); same por; the \|u(1)\| term and the point 1 play no role in a lower bound. Finite truncations are counterexamples too. |
| (b) Lemma 1 (duality direction, \(\int\tilde h\tilde\psi=\int h\psi\), signs, D_τu = −ψ̃, step pairing, integrability) | **SURVIVES** | Checked line by line against ABGHV 1.3, 0.4 (5), 2.2.1 and 2.5.2. Independent primal LP test of weak duality: in all 20 instances, primal ≥ dual (ratio 1.50-1.79). |
| (c) Conjugate pair and uniform bound on \(\|h\|_1\) | **SURVIVES (sharpened)** | Symbolic proof, plus direct p.v. quadrature agreeing to 1e-29 and an FFT check. Rigorous bound \(\|h\|_1\le 2(2\pi-\beta-\gamma)\), which is sharp: the computed limit is \(4\pi-2=10.56637\ldots\) for β = 1. |
| (d) Porosity bounds for both families | **SURVIVES (sharpened)** | Exact values, proved: por(E^(N)) = 1/(4N+2) and por(E_δ) = δ/6 for every δ ∈ (0,1). Confirmed by two exact rational algorithms on truncations. No arc beats them. |
| (e) Step-error bounds, J → ∞, certificates | **SURVIVES** | My own code reproduces 8N log 2·(1+O(N⁻²)) for A (half-range: exactly 4N log 2) and LB·δ² → about 3.0 for B (half-range ≥ log 2/δ², with margin). The finite-J table matches STATUS 7.2 to all digits. |
| (f) Closed, null, porous at every scale near the accumulation point 1 | **SURVIVES** | Both sets are closed and null. Both are exactly self-similar under t ↦ t/2 near 1, so the porosity infimum is attained at every dyadic scale around 1. |

**Overall: no break found.** Theorem A (b_0(E^(N)) ≥ 4N log 2 with por = 1/(4N+2)) disproves
\(b_0(E)\lesssim\log(1/\mathrm{por}\,E)\). Theorem B (b_0(E_δ) ≥ log 2/δ² = (log 2/36)·por⁻²) also stands. Both
remain subject to the protocol's hostile audit and blind reconstruction. Section 7 lists suggested fixes for the
write-up.

---------------------------------------------------------------------------------------------------------------

## 1. (a) Is Lemma 1's b_0 the constant of the conjecture? **SURVIVES**

What I checked against the scans:
- **Statements.**
  - 0.3.2 (p. 532), after (4) "for small values of por(E)": "The question of whether the opposite estimate is
    true remains open."
  - 1.5.1 (p. 540): "We believe that b_0(E) ≍ log(1/por(E))".
  - 3.4 (p. 548): "b(E) ≍ log[1/por(E)] (E ∈ S_0)", where 3.3 sets "c = b(E) = b_k(E), k = 0,1,2".
  - Vymenets p. 131: "В общем случае ... γ_{H_1}(E) ≤ C · log(1/por E) ... с абсолютными постоянными C".

  None of these restricts E further than "closed, E ∈ S_0 (= Por, Theorem 1)": no finiteness, no fixed
  cardinality, no normalization. "E closed" is a standing convention (0.6, 0.7).
- **por.** ABGHV 0.3 (p. 530) and Vymenets p. 132 (por_I E = max\|J\|/\|I\| over E-free subarcs J ⊂ I, and por E =
  inf over arcs I ⊂ T) give the same definition. It is global (Kotochigov), not porosity at a point. Lemma 1 and
  the families use exactly this definition.
- **Norms.**
  - (9), (10) p. 534: \(\|f\|_{C^1}=\max(|f(1)|,\|D_\tau f\|_C)\) and \(\|u\|_{\mathcal H^1}=\max(|u(1)|,\|D_\tau u\|_C,\|D_nu\|_C)\).
  - C^1(E) carries the quotient norm (0.3.1, 1.4.2).
  - The Jet norm is \(\inf\{\|f\|_{C^1}\}\) (1.4.4), and products carry the max norm (1.3.1).
- **b_2 ≤ b_0.** The data (F\|E, F'\|E, 0) has norm ≤ \(\|F\|_{C^1}\). (ABGHV 2.5.3 even gives b_0 = b_2 when
  \|E\| = 0.) Vymenets' γ_{H_1} also dominates b_2, since it imposes u\|E = f_1\|E among other conditions. So the
  lower bound transfers to every version of the constant in the conjecture.
- **The term \|u(1)\|.** The lower-bound proof only uses \(\|D_\tau u\|_\infty,\|D_nu\|_\infty\le\|u\|_{\mathcal H^1}\).
  Dropping the term, reweighting it, using a sum instead of a max, or using \(\sup|\nabla u|\) changes the bound by
  at most a factor 3, which is irrelevant for ≍.
- **The normalization point 1.** The data has F(1) = 0, so \(\|F|E\|_{C^1(E)}\le\max(|F(1)|,\|F'\|_\infty)=1\)
  whether or not 1 ∈ E. Both families contain 1, which ABGHV's isomorphisms 1.4.3-1.4.5 require, but Lemma 1 does
  not need it.
- **Finite sets.** Let E_J = {1} ∪ (blocks 1..J of E^(N)).
  - The certificate (h, s) only uses arcs of E_J, so b_0(E_J) ≥ LB(J) directly.
  - por(E_J) = 1/(4N+2) exactly as soon as 2^{-J} ≤ 1/(2N) (by the chain lemma of Section 4, and by exact
    computation).
  - Example: N = 16, J = 160 gives 5121 points, por = 1/66, and b_0 ≥ 28.49, while log 66 = 4.19.
  - Taking J ≍ N gives finite sets with b_0 ≳ N = Θ(1/por). So even a finite-set reading of the conjecture fails.

No interpretive escape was found.

## 2. (b) Lemma 1. **SURVIVES**

Line-by-line check (self-contained proof in STATUS 5.1):
1. **Increments.** ∫ s F' = Σ_ℓ s_ℓ Δ_ℓF = Σ_ℓ s_ℓ Δ_ℓu = ∫ s D_τu.
   - Every complementary arc has both endpoints in E, and u = F on E.
   - s vanishes on E by definition (2.3.1), so \|E\| = 0 is not even needed here.
   - Absolute convergence holds because Σ\|s_ℓ\|\|ℓ\| = ‖s‖₁ < ∞ and F', D_τu are bounded.
2. **D_τu = −ψ̃ with ψ = D_nu ∈ A.** This is ABGHV 1.3(b) (pp. 535-536). I also checked it directly: u = Re G
   gives D_nu = Re(zG') and D_τu = Re(izG') = −Im(zG'). Here zG' is in the disc algebra and vanishes at 0, so ψ
   has mean 0 and ψ̃ = Im(zG').
   - The convention is ABGHV (5): kernel cot((θ−τ)/2), with f̃ = Im g for g(0) = 0. This is the standard one.
3. **∫ h̃ψ̃ = ∫ hψ.**
   - H = h + ih̃ ∈ H¹(D): h, h̃ ∈ L¹ is exactly ABGHV's "Hardy class H¹" (p. 542).
   - Φ = ψ + iψ̃ is in the disc algebra with Φ(0) = 0, so HΦ ∈ H¹ and (HΦ)(0) = 0.
   - Re(HΦ) = hψ − h̃ψ̃ then has integral 0.
   - The identity is quadratic in the conjugation, so it is insensitive to the sign convention. If h̃ = −g,
     replace h by −h; the bound only involves ‖h‖₁.
4. **Duality direction.** \(|\int sF'|\le\|s-\tilde h\|_1\|D_\tau u\|_\infty+\|h\|_1\|D_nu\|_\infty\le(b_2+\varepsilon)(\ldots)\).
   - The supremum over continuous mean-zero F' with \|F'\| ≤ 1 equals \(\mathrm{dist}_{L^1}(s,\mathbb R)\): the dual
     of L¹/ℝ is the mean-zero part of L^∞, and continuous functions approximate it by Lusin's theorem plus
     renormalizing the mean.
   - So the lower bound points the right way.
   - ABGHV's own (5) (2.5.2, p. 544), with c' = 0 inside the infimum, gives the same inequality, with least
     constant b_0(E).
5. **Integrability.**
   - h ∈ L¹: ‖h‖₁ ≤ 4π − 2 (Section 3).
   - h̃ = g ∈ L^∞, and s ∈ L¹.
   - ψ, ψ̃ are continuous because u ∈ C¹(D̄).

**Side note (harmless).** ABGHV 4.3.1 (p. 552) writes S_{rξ} = P_{rξ} + iQ_{rξ} and \(\tilde P_{r\xi}=-Q_{r\xi}\) with
Q = 2r Im(ξ̄ζ)/\|ζ−rξ\|². Direct expansion gives S = P − iQ, and under convention (5) \(\tilde P=+Q\) (small r:
P ≈ 1 + 2r cos t, Q ≈ 2r sin t). This looks like a sign misprint in the S_3 section. Neither Lemma 1 nor the
families use it.

**Independent primal test of weak duality** (`code/killer/primal_lp.py`).
- **Problem.** For the truncated Family A set E_J, minimize M = max(‖φ‖∞, ‖φ̃‖∞) over odd, continuous,
  piecewise-polynomial φ (degree d on every complementary arc of E_J in [0, π]) with mean 1 on each arc inside
  (2^{-J}, 1).
  - This is exactly the data side of Lemma 1: φ = D_τu, φ̃ = D_nu.
- **Conjugate evaluation.** φ̃ is computed in closed form (Neumann's formula with Legendre functions of the second
  kind, plus Gauss quadrature for the smooth part of cot). Self-tests: sin ↦ −cos to 9e-14, and a hat function
  against brute-force p.v. quadrature to 1e-15.
- **Post-check.** Each LP solution is re-evaluated on a 73-point-per-arc grid that clusters at 1e-7 relative
  distance from the nodes.
- **Expectation.** If Lemma 1 holds, every such φ has M ≥ LB(J) = ‖g‖₁/(‖h‖₁ + ‖s−g‖₁).

| N | J=5 (LB / M) | J=10 | J=20 | J=40 | J=60 |
|---|---|---|---|---|---|
| 1 | 1.211 / 1.906 | 1.829 / 3.070 | 2.746 / 4.691 | 3.730 / 6.657 | 4.236 / 7.543 |
| 2 | 1.350 / 2.021 | 2.162 / 3.434 | 3.566 / 5.682 | 5.415 / 8.665 | 6.547 / 10.682 |
| 4 | 1.438 / 2.177 | 2.393 / 3.748 | 4.235 / 6.543 | 7.118 / 11.276 | 9.208 / 14.924 |
| 8 | 1.487 / 2.244 | 2.530 / 3.910 | 4.681 / 7.088 | 8.474 / 12.949 | 11.608 / 17.912 |

- Primal ≥ dual in every instance (the grid-LP value M_LP also exceeds LB in every instance).
- Degree and grid stability (N = 2, J = 20, denser grid): M ≈ 5.39, 5.16, 5.04, 5.00 for d = 3, 5, 7, 9, against
  LB = 3.57. So the explicit certificate is within a factor of about 1.4 of the true optimum for this data, and
  never above it.

## 3. (c) Conjugate pair and uniform L¹ bound. **SURVIVES (sharpened)**

**Symbolic** (`code/killer/conj_pair.py`, sympy).
- Two identities are verified: cot A cot B = 1 + cot(A+B)(cot A + cot B), and
  d/dt[−2 log sin((x−t)/2)] = cot((x−t)/2).
- Hence \(\tilde g(x)=\frac{\beta-\gamma}{\pi}+\frac1\pi\cot\frac x2\,[L_\gamma(x)-L_\beta(x)]\), i.e.
  \(h=\frac{\beta-\gamma}\pi-\tilde g\).
- Since g ∈ L² has mean 0, \(\tilde{\tilde g}=-g\), so \(\tilde h=g\) exactly. The sign is correct under
  convention (5).

**Numeric.**
- Direct p.v. quadrature of g̃ at 11 points and of h̃ at 11 points, both independent of the closed form: maximum
  errors 5e-29 and 1e-29.
- FFT with 2²² samples: \(\|\tilde h_{\rm FFT}-g\|_1=1.6\cdot10^{-3}\) (discretization of the jumps).

**Identification with ABGHV.** The proof of Sublemma 1 (p. 549) has f_α = −(π/2) ctg(t/2) ℓ(t) with ℓ = 2L_α and
\(\tilde f_\alpha=\pi^2\mathrm{ctg}(t/2)\chi_{|t|\ge\alpha}\). So the note's h equals (f_γ − f_β)/π².

**Uniform bound (rigorous, explicit).**
- f_α ≥ 0 (ABGHV p. 549), and f_α = Re H with H ∈ H¹ and H(0) = πi·G(0) = π(π−α).
- Hence ∫_{−π}^{π} f_α dt = 2π²(π−α). Checked numerically to 15 digits for α = 1, 1/3, 1/64, 2^{-20}
  (`falpha_mass.py`).
- Therefore \(\|h\|_{L^1(dt)}\le\frac{1}{\pi^2}\big(\|f_\gamma\|_1+\|f_\beta\|_1\big)=2(2\pi-\beta-\gamma)<4\pi-2\)
  for β = 1.
- Numerically (`h_norm.py`), ‖h‖₁ increases in J: 8.896 (J = 5), 10.264 (10), 10.5569 (20), 10.56637 (40), and
  10.5663706144 (J = 80, 120). That is 4π − 2, so the bound is sharp. STATUS's C_h ≈ 10.57 is correct.

## 4. (d) Porosity. **SURVIVES (sharpened to exact values)**

**Chain lemma (proof).** Let E be closed. Call an arc [p, q] with p, q ∈ E *G-chained* if every complementary arc
of E inside it has length ≤ G. Let S(G) be the supremum of the lengths of G-chained arcs.
- Let I be any arc meeting E, and let G_I be the length of its longest E-free subarc. The two end pieces of I and
  every complementary arc inside conv(E∩I) are free subarcs of I, so each has length ≤ G_I.
- Hence \|I\| ≤ S(G_I) + 2G_I, and por(E) ≥ inf_G G/(S(G)+2G). (If I meets E in a single point the ratio is
  ≥ 1/2; if it misses E the ratio is 1.)

**Family A, exact value.** Work in t-coordinates; E^(N) ∩ [−1, 1] is exactly invariant under t ↦ t/2.
- For G ∈ [2^{-j}/N, 2^{-j+1}/N) with j ≥ 2: blocks j' < j have all gaps longer than G. So the only nontrivial
  chain is [−2^{-j+1}, 2^{-j+1}] and S(G) = 4·2^{-j} ≤ 4NG.
- For G ∈ [1/(2N), 2π−2): S(G) = 2 ≤ 4NG.
- For G ≥ 2π−2 the ratio is ≥ (2π−2)/2π.
- Hence por ≥ 1/(4N+2). STATUS's explicit arc gives ≤. So **por(E^(N)) = 1/(4N+2)**, improving the claimed
  1/(16N) ≤ por.

**Family B, exact value.** E_δ ∩ [−1, 1] is also invariant under t ↦ t/2. Fix G = θδ2^{-j} with θ ∈ [1, 2) and
j ≥ 2.
- **Central chain.** Blocks ≥ j have all gaps ≤ G (the largest is δ2^{-j}). Block j−1 is cut by its middle gap of
  length δ2^{1−j} > G; its left generation-1 interval has gaps ≤ δ(1−δ)2^{-j} < G. So the central chain is
  [−2^{-j}(3−δ), 2^{-j}(3−δ)], of length (6−2δ)2^{-j} ≤ (6−2δ)G/δ.
- **Other chains.** In block j−i (i ≥ 1) the G-chains are exactly the generation-m_i intervals, where
  m_i = min{m : ℓ_m 2^i ≤ θ} ≥ 1. So no chain contains a whole block, and a non-central chain is at most "last
  generation-m_i interval of block j−i, plus first generation-m_{i+1} interval of block j−i−1". Its length is
  ≤ 2θ2^{-j} = 2G/δ.
- **Large G.** For G ≥ δ/2, S(G) ≤ 2 and G/(2+2G) ≥ δ/6 (because δ ≤ 1).
- Hence por ≥ δ/6. The arc [−x−G, x+G] with x = 2^{-j}(3−δ), G = δ2^{-j} has length 6·2^{-j} and longest free
  subarc exactly G. So **por(E_δ) = δ/6 for every δ ∈ (0,1)**. This is STATUS's "NUMERICAL" value, now proved; it
  improves δ(1−δ)/128 ≤ por.

**Exact computation** (`porosity_exact.py`, Fraction arithmetic). Two independent algorithms: brute force over
all runs of consecutive points, and union-find over thresholds. They agree on every instance they both ran.
- Family A: N = 1..64 with J = 6, 10 gives exactly 1/(4N+2) whenever 2^{-J} ≤ 1/(2N). The instance N = 64, J = 6
  gives 1/130 > 1/258, an artifact of the long inner gap, consistent with a subset having larger porosity.
- Family B: δ = 1/2, 2/5, 1/5, 1/10, 1/20, 1/40, 3/4, 9/10 give exactly δ/6 once the Cantor depth and block count
  are adequate (up to 9201 points). The minimizer is always the central chain at G = δ2^{-j}. Shallow truncations
  give larger values, as monotonicity predicts.
- Smaller relative gaps than claimed: none exist (proved above).

## 5. (e) Step errors, J → ∞, independent certificates. **SURVIVES**

**Half-range bound.** For values in [m, M], the mean absolute deviation is ≤ (M−m)/2 (Popoviciu: Var ≤ (M−m)²/4).
- g is monotone on each arc, because cot(t/2) is decreasing on (0, π) and 0, ±γ, ±β ∈ E.
- Telescoping uses cot x − cot 2x = 1/sin 2x (verified symbolically).
- Block mass per side is 2 log(2 cos 2^{-j-1}) → 2 log 2. Block error per side is
  ≤ 2^{-j}/(2N sin 2^{-j}) → 1/(2N).

**Limit J → ∞.** LB(J) = Σ_{j≤J} m_j / (‖h‖₁ + Σ_{j≤J} e_j), with m_j → m_∞, e_j → e_∞ > 0, and ‖h‖₁ ≤ 4π−2. By
Stolz-Cesàro, LB(J) → m_∞/e_∞. This is legitimate because b_0 ≥ LB(J) for every J.

**Family B, per gap.** In the scale-invariant limit, osc(2/t) on (a, b) ⊂ [1, 2] is 2σ/(ab) ≤ 2σ, so the error is
≤ σ². Also Σσ² = δ²/(1−(1−δ)²/2) ≤ 2δ² for every δ ∈ (0,1).

**My recomputation** (`certificate_killer.py`; exact mean absolute deviation via the crossing point g(t*) = avg, at
40 digits):

| | values |
|---|---|
| Family A, 1/e_∞ (exact MAD) | N = 1, 2, 4, 16, 64, 256, 512: 5.809, 11.239, 22.258, 88.742, 354.896, 1419.567, 2839.131 = 8N log 2·(1.048, 1.013, 1.0035, 1.00022, 1.000014, 1.0000009, 1.0000002) |
| Family A, half-range | exactly 4N log 2 for every N |
| Family A, finite J, true kernel and true h, N = 16 | J = 5, 20, 80, 160: (‖g‖₁, ‖s−g‖₁, ‖h‖₁, LB) = (13.695, 0.158, 8.896, 1.513), (55.284, 0.627, 10.557, 4.943), (221.639, 2.501, 10.566, 16.961), (443.446, 5.001, 10.566, 28.486). Matches STATUS 7.2. |
| Family B, LB_∞ (gaps to generation 13 + rigorous tail) | δ = 0.5, 0.4, 0.2, 0.1, 0.05, 0.025, 0.0125: 20.96, 30.67, 101.37, 353.89, 1303.76, 4982.74, 19457.65. LB·δ² = 5.24, 4.91, 4.05, 3.54, 3.26, 3.11, 3.04, tending to about 2.94 (heuristic constant 2log2/0.4715). |
| Family B, half-range LB vs claim log 2/δ² | 10.38 ≥ 2.77, ..., 9729.7 ≥ 4436.1: the claim holds with margin about 2.2. |

- Growth is confirmed: linear in N for A, and like δ⁻² for B. With exact porosities, b_0·por → 2 log 2 for A
  (≥ log 2·4N/(4N+2) rigorously), and b_0·por² ≈ 0.0845 for B (≥ (log 2)/36 = 0.0193 rigorously).
- Minor: STATUS 7.2 lists 1299.4 and 4919.9 for δ = 0.05 and 0.025. My values, 1303.8 and 4982.7, are slightly
  higher, so STATUS is slightly conservative. This is harmless.

## 6. (f) Closedness, nullity, porosity at all scales near 1. **SURVIVES**

- E^(N) is countable, its only accumulation point is 1 ∈ E, so it is closed and null.
- E_δ is a union of the closed null sets 2^{-j}C_δ and their reflections, accumulating only at 1 ∈ E. So it is
  closed and null (\|C_δ\| = lim (1−δ)^m = 0).
- Both are exactly self-similar under t ↦ t/2 on [−1, 1]. The extremal ratio (1/(4N+2), respectively δ/6) is
  attained by arcs centered at 1 at every dyadic scale 2^{-j}, and never beaten (Section 4). So porosity is uniform
  at all scales near 1.

## 7. Suggested fixes for the write-up (none affects the conclusions)

1. Replace the crude porosity bounds by the exact values and the chain lemma of Section 4.
2. Replace the piecewise estimate of ‖h‖₁ by \(\|h\|_1\le 2(2\pi-\beta-\gamma)\), from ∫f_α = 2π²(π−α), f_α ≥ 0,
   and ABGHV p. 549.
3. In Lemma 1, state the approximation step (continuous mean-zero F' with \|F'\| ≤ 1 realizes dist_{L¹}(s, ℝ)), and
   that s = 0 on E makes the pairing exact.
4. Theorem B, J → ∞: write the finite-j oscillation of cot over (a, b) ⊂ 2^{-j}[1, 2], namely
   sin((b−a)/2)/(sin(a/2) sin(b/2)), and conclude by Stolz-Cesàro.
5. Consequence 5.5(3) can be made rigorous without monotonicity, now that the exact porosities are proved:
   por(E^(N)) = 1/(4N+2) = por(𝓔_{4N+2}). Here por(𝓔_n) = 1/n is proved by the same chain lemma (with arcs of length
   approaching 2π), and Vymenets Thm 2 gives b_0(𝓔_{4N+2}) ≤ C log(4N+2).
6. Not checked here (outside items a-f): Proposition C and the roots-of-unity sharp constant (Sec. 6.3).
   - For Consequence 5.5(2): the scan of Vymenets p. 130 (`vym-08.png`) does read "Из сказанного в 2.0 ясно, что
     γ_{H_1}(E) ≲ γ_{A^1}(E)", with "≲" and no dependence on por.
   - His 2.0 argument (the same as the proof of ABGHV Corollary 1.5, u = Re G) was not re-derived. Before relying
     on 5.5(2), the write-up should check that its constant is absolute: mean-zero correction of the D_nu data off
     a null set costs only a factor ≤ 3.

## 8. Files

`code/killer/`:
- `conj_pair.py` (c)
- `h_norm.py` (c)
- `falpha_mass.py` (c)
- `porosity_exact.py` (d)
- `certificate_killer.py` (e)
- `primal_lp.py` (b)

Outputs are in `/agent/work/abghv/killer_{conj,hnorm,falpha,porosity,certificate,primal,primal_degree}_out.txt`.
