# Hostile audit of P141 (invariant tori of positive Gibbs measure for Bourgain's equation (3.9))

22 December 2026. Audited: `CONSTRUCTOR.md`, sha256 `e7ecb1877713faab79fb6326a3d55c4ecf8074f79104692c68547645122d943d` (the same at the start and at
the end of the audit), with `NOTE.md` (`41d5b07b...`), `LOG.md` (`64972a9a...`), `code/params_final.py` (`6496d177...`), `code/params.py`
(`92e32d51...`) and `code/step_check.py` (`54f5c203...`).

**Who wrote what.** The claimed proof is AI-generated. This audit is AI-generated too, by a second agent that had no part in finding the proof. As far
as I know, no human expert has checked either text.

**Result: VALID WITH MINOR FIXES.** I read the whole proof five times, recomputed every step, and found no error and no gap. The fixes (Section 7) concern
the literature, the description of what is new, and the wording. The most serious one: a preprint of Vittot and Bellissard from 1985, not cited in the
claim, reports tori of positive measure for a Gaussian product measure in a related lattice system, with the same decay condition (exponent > 2). The
source of that report is Vittot's thesis, which I could not get.

Notation as in the claim. y_n = λ_n|u_n|². 𝒯_σ is the union of the tori. "Gibbs-null" means: of Gibbs measure 0.

## 1. Claim as stated

The equation, on T^d with d ≥ 1:

    i u_t + Au + V * [(∂H/∂ū)(u * V)] = 0      (3.9)

Assumptions:
* **(A)** A is the Fourier multiplier λ_n = a_n + w_nσ_n with a_n ≥ 1, a_n comparable to <n>², C^{-1}<n>^{-m} ≤ w_n ≤ 1, and σ_n independent and
  uniform in [0,1].
* **(V)** V^(n) is real and |V^(n)| ≤ C_V exp(-c_V (log(2+|n|))^γ) for some γ > 2.
* **(H)** H is a real polynomial in z, z̄ with terms of degree 3,...,p, and H ≥ -C_H.

Theorem 1 of the claim:
* **(o)** There is a unique global flow on H^s, s < 1 - d/2. It preserves the Gibbs measure μ_σ.
* **(a)** For almost every σ there is a compact invariant set 𝒯_σ with μ_σ(𝒯_σ) > 0 that is a disjoint union of infinite-dimensional tori. Each torus is
  a continuous injective image of T^{Z^d} and carries a linear flow with rationally independent frequencies. No smallness of V or H is assumed.
* **(b)** For weak coupling, or for low temperature if H ≥ 0: μ_σ(𝒯_σ) ≥ 1-η with probability ≥ 1-η.
* **(c)** The ergodic components on 𝒯_σ are the tori with Haar measure, so μ_σ is not ergodic. For d = 1 and H = h(|z|²) it is not even ergodic on the
  level sets of mass and momentum.
* **(d)** On 𝒯_σ every |u_n(t)|² stays within a factor 2 of |u_n(0)|² for all times.

## 2. Does it answer the sheet's question?

### 2.1 Side by side

| Source: Bourgain 1998, p. 20 (printed page read as an image) | Theorem 1 |
|---|---|
| "One of the applications of the present work we believe is to produce new examples of NLS in which (inf. dimensional) invariant tori fill a part of phase space of positive Gibbs measure, hence failing ergodicity properties." (This is the quotation on the sheet.) | (a): tori homeomorphic to T^{Z^d} fill a set of positive Gibbs measure. (c): the measure is not ergodic. |
| "Roughly, such examples may be produced considering an equation iu_t + Au + V*[(∂H/∂ū)(u*V)] = 0 (3.9)" (not on the sheet) | The same equation. |
| "with A a typical multiplier as in (3.2)". Here (3.2), p. 19: "A = Fourier multiplier with A_n ~ \|n\|² for n → ∞" | A_n = a_n + w_nσ_n, almost every σ. |
| "and where V^(n) ≠ 0 decays very rapidly" | Condition (V). V^(n) ≠ 0 for all n is allowed. |

**Yes, for the suggestion as it is printed.** The quotation in the claim is correct. But the source contains no question: Bourgain writes "we believe" and
"roughly". So "Theorem 1 realizes a suggestion of Bourgain" is right, and "answers a question of Bourgain" says too much. The sheet turned the sentence
into a question and leaves out the next sentence, which fixes the class of equations.

### 2.2 Is the reading fair?

* **Independent σ_n, no evenness: fair.** (3.2) does not ask for A_n = A_{-n}. Bourgain's own later papers use independent multipliers: a "random Fourier
  multiplier" whose coefficients "are i.i.d. variables" (Russian Math. Surveys 59 (2004), 231-246, p. 244), "V_n ∈ [-1, 1] random" (Illinois J. Math. 50
  (2006), 183-188). Assumption (A) with w_n = 1 is this model up to constants, and it also allows much weaker randomness.
* **V^ real: forced.** ∂F/∂ū_n = conj(v_n)[∂_{z̄}H(V*u)]^(n), so (3.9) has the Hamiltonian of the claim only for real v_n.
* **No terms of degree ≤ 2 in H:** a mild restriction, usual near u = 0. It belongs in every public statement.
* **"Decays very rapidly": fair.** Condition (V) is weaker than any stretched exponential decay. The case v_n ≠ 0 for all n is really covered. This matters.
  If v_n = 0 for a single n, then |u_n|² is conserved and non-ergodicity is trivial. If V^ has finite support, then finitely many modes are coupled, the
  others rotate freely, and the statement is finite-dimensional KAM theory.

### 2.3 Is the answer cheap?

A reader may say so, for four reasons. The first two are correct and must be said openly.

1. **Part (a) is perturbative.** For |n| ≤ R_0 the set lies in the region y_n ∈ [δ,2δ] (up to a factor close to 1) with δ about e^{-(2/3)L_0}. The high modes
   are almost decoupled because V^ decays. So positivity is obtained by making finitely many modes very small. This is legitimate, but the measure is absurdly
   small. For d = 1, γ = 4, c_V = 1, w_n = <n>^{-100}, η = 0.1 my script needs log L_0 = 56. Then log R_0 is about 2·10^6, and the lower bound for the
   measure is below exp(-exp(2·10^6)). The claim says this in its Section 12(5). It should stand next to the theorem. Part (b) is the part about typical data.
2. **Non-ergodicity alone is trivial in low dimension.** For d = 1 and every H the sum Σ n(|u_n|² - 1/λ_n) converges almost surely (Σ n²/λ_n² < ∞), is not
   constant, and is conserved because (3.9) commutes with translations. For d ≤ 3 and H = h(|z|²) the same holds for Σ(|u_n|² - 1/λ_n), because
   Σ 1/λ_n² < ∞. This needs no random multiplier. So, as far as I see, "hence not ergodic" alone has content only for d ≥ 4, and for d = 2, 3 if H is not a
   function of |z|². In the other cases the content is the tori themselves and the statement on level sets. The claim says this only for the mass and d = 1.
3. **If V may be chosen, the statement is easy** (heuristic, I did not prove this). One can add one mode after the other and take V^(n) so small that
   finite-dimensional KAM theory absorbs it. Bourgain's "roughly" may mean this. The theorem says more: one explicit decay class, V and H of any size.
4. **The method is standard.** The iteration is Pöschel's from 1990, and so is the condition γ > 2. The new part is short: the law of y_n = λ_n|u_n|² does not
   depend on λ, Fubini's theorem in (λ,y), and Lemma 7.

My opinion: an expected result with a standard method, but not a trivial one. I found no shorter proof of (a) for a fixed V in the class (V).

## 3. Step-by-step check

"OK" means: I recomputed the step with its constants and could not break it.

**Section 1 (flow and invariance)**

1. **(0.1) and its Hamiltonian form: OK.** ∂F/∂ū_n = 𝒩_n for real v_n. Also tested numerically.
2. **Energy identity (1.2): OK.** conj(u̇_n)𝒩_n = -iλ_nū_n𝒩_n - i|𝒩_n|², with real part λ_nIm(ū_n𝒩_n). The sums converge because λ_n|v_n| decays faster
   than every power.
3. **A priori bound, global flow, continuity: OK.** The energy Σλ_n|u_n|² is infinite, so the argument has to work with the cut-off |n| ≤ R. It does. The step
   "Y = 2D_R is impossible" uses that Y is continuous in T'.
4. **Invariance of μ_σ: OK.** Liouville's theorem for finitely many modes, then the limit in ∫φ(S_t u)e^{-F}dg for bounded continuous φ, with the bound e^{C_H}.

**Section 2 (coordinates)**

5. **Canonical structure for fixed λ: OK.** With I_n = |u_n|² = y_n/λ_n one gets θ̇_n = λ_n∂K/∂y_n and ẏ_n = -λ_n∂K/∂θ_n. This is a Hamiltonian system for the
   symplectic form Σλ_n^{-1}dy_n∧dθ_n. λ is only a parameter: all maps leave it fixed, no derivative in λ enters the dynamics, and nothing canonical is claimed on
   the space of triples (λ,y,θ). For each fixed λ the flows are canonical and preserve ∏dy_ndθ_n.
6. **(2.1): OK.** y_n has the exponential law whatever λ is. This makes Fubini's theorem in (λ,y) possible.
7. **Sizes (2.2), (2.3): OK.** On the complex domain |arg λ_n| and |arg y_n| are below π/6, so the square roots are holomorphic.

**Section 3 (counting)**

8. **Lemma 2: OK.** S(σ) = ∏coth(σs_n/2) and log coth(x/2) = 2 artanh(e^{-x}). In (3.2) the choice ϑ = (2C_S/log K)^{γ-1} gives C_Sϑ^{-1/(γ-1)} = ½ log K.
   Compared with exact counts in Section 5.

**Section 4 (parameters)**

9. **Intervals and (4.1)-(4.3): OK.** In case (a), |F_0| ≤ Cδ^{3/2} = ε_0 is small compared with the scale c_n = δ of the actions. This uses that H has no terms of
   degree ≤ 2. The constants B_*, C_F, C_6, C_7 do not depend on L_0 and δ, so the choice of δ is not circular.
10. **Lemma 3, (P1)-(P4): OK.** I checked every quantity that is called negligible: it is o(L_ν) uniformly in ν and L_0. The critical one is
    log #𝒦_ν ≤ C L_ν(log L_ν)^{a-(γ-1)} + ...; with a = γ/2 the exponent is 1-γ/2, negative exactly for γ > 2. Each of Q_ν, κ_ν, ℓ_ν, τ_ν contains exactly one
    factor 1/c^{(ν)} ≤ e^{(2/3)L_0 + negligible}. The budget at ν = 0 is -2 + 2/3 = -4/3 < -5/4 for (P1), and -1 + 2/3 = -1/3 for (P2) and (P3). My script finds
    the same margins, 1/12 and 1/3.

**Section 5 (one KAM step)**

11. **Step 1, Lipschitz bound (5.2) on domains that need not be connected: OK.** Close points: Schwarz's lemma on a complex line inside a ball around one of them.
    Points at distance ≥ r_μ/4: the trivial bound 2 sup|f|. So neither connectedness nor an extension of the frequencies is needed.
12. **Step 2, small divisors: OK.** They stay ≥ α_ν/2 on the ρ_ν-neighbourhood because (3/2)K_νρ_ν ≤ (3/8)α_ν. O_{ν+1} is compact.
13. **Step 3, homological equation and Φ_ν: OK.** {h_ν,χ} = -P^K. Cauchy's estimates give the bounds ½κ_νρ_ν and κ_νσ_ν. The flow maps 𝒟²_ν into 𝒟¹_ν, and Φ_ν is
    injective because one can flow back.
14. **Step 4, new error: OK.** Taylor's formula gives P_ν-(1-t)P^K under the integral, as stated. The tail is ε_ν²S(σ_ν/2) because σ_νK_ν/2 = L_ν. The constant 16
    for the bracket is right.
15. **Step 5, new modes: OK.** The old normal form does not contain them. They enter with frequency λ_n and through |F_{ν+1}-F_ν| ≤ Ce^{-5L_ν/2}, far below ε_{ν+1}.
    The frequency shift is kept in h_{ν+1} and never has to be inverted.

**Section 6 (resonant set)**

16. **Lemma 5: OK.** On a line in the direction λ_i with |k_i| maximal, any two points of the good set satisfy |k·ω(z)-k·ω(z')| ≥ ½|λ_i-λ_i'|. So the bad part of the
    good set has diameter ≤ 4α_ν and probability ≤ 4α_ν/w^{(ν)}. This needs neither monotonicity nor an interval. The sum over k and ν is ≤ η. The parameters are the
    λ_i and never the actions, so H needs no twist condition.

**Sections 7 and 8 (limit map and measure)**

17. **(7.1): OK.** The derivative of Φ_ν - id is bounded by Cauchy's estimate in the norm |·|_*, then one integrates along segments. The product of the factors is ≤ 2.
18. **Lemma 6: OK.** Uniform convergence in |·|_*, continuity in the product topology. Injectivity of the limit: Ψ(x) = Ψ_ν(x_ν) with x_ν → x, and each Ψ_ν is
    injective. This argument is needed, since a limit of injective maps need not be injective.
19. **Lemma 7: OK.** Each Φ_j preserves ∏dy_ndθ_n and changes Σy_n by at most N_jκ_j. So 𝔪(Ψ_ν(K×T^{Z^d})) ≥ e^{-η/8}m^∞(K) for every ν. An open set U that contains
    Ψ(K×T^{Z^d}) also contains Ψ_ν(K×T^{Z^d}) for large ν, by compactness and uniform convergence. Outer regularity of 𝔪 finishes the proof. This is upper
    semicontinuity of the measure on compact sets. No regularity of the tori in y is used.

**Section 9 (dynamics)**

20. **Lemma 8: OK.** Continuity into H^s holds since Σ<n>^{2s}C_n/λ_n < ∞. The frequencies are rationally independent for every point of O_∞, not only for almost every
    one, by (5.3) and (P4). The approximate solutions move by o(ρ_ν) in y during a fixed time. The limit is taken in Duhamel's formula (1.1), and uniqueness
    identifies it with the flow.

**Section 10 (the theorem)**

21. **(a): OK.** Fubini and Markov give m^∞(Ξ^λ) > 0 with probability ≥ 1-η^{1/2}; then η = 4^{-j}, j = 1,2,.... In case (a) the factor p_Y is a finite product of
    positive numbers times a convergent product. The events are measurable because O_∞ is compact (one line could be added). The tori are disjoint because the map is
    injective.
22. **(b) and (d): OK.** The bounds are uniform in ε, |F| ≤ 1 on 𝒯, and the quotients lie in [1-η,1+η] and in [½,2].
23. **(c), first part: OK.** Uniqueness of the disintegration, then Fourier coefficients.
24. **(c), second part: OK.** All χ_ν are invariant under gauge transformations and translations. So mass and momentum are functions of y alone, (10.3). The vector
    (λ_0,-2λ_1,λ_2) changes neither of them. So a set on which y is a function of (M,P) meets each line in this direction in at most one point and has measure 0.
    The same proof gives a little more: for d = 1 and general H, not ergodic on the level sets of the momentum (vector λ_0 in mode 0); for d = 2, 3 and
    H = h(|z|²), not ergodic on the level sets of the renormalized mass (vector λ_n, -λ_{n'} in two modes).

## 4. Attempts to break it: does the argument prove too much?

| Test case | What is expected | Where the proof stops |
|---|---|---|
| d = 1, A = -∂² + 1, no randomness | exact resonances k·λ = 0 | w_n = 0, so α_ν = 0, and Lemma 5 has no parameters |
| V = δ (local equation) | not covered | Σb_n and B_* diverge: (2.3), (4.1), and already Section 1 |
| random A_n, V^ with power decay | not covered | the weights s_n are of size c log\|n\|, so S(σ) = ∞ for small σ, while σ_ν → 0 (Lemma 2) |
| 1 < γ ≤ 2 | not covered; Pöschel 1990 needs γ > 2 too | log #𝒦_ν is not o(L_ν) (Lemma 3) |
| w_n exponentially small in \|n\| | not covered | log(1/w^{(ν)}) is much larger than L_ν (Lemma 3) |
| even multipliers λ_n = λ_{-n} | true resonance k = 2(e_1-e_{-1})-(e_2-e_{-2}), of mass and momentum 0 | λ_n and λ_{-n} are not independent (Lemma 5); the claim says so |
| finitely many modes | Herman's conjecture on Diophantine elliptic fixed points is open | no conflict: Fubini gives almost every λ for a fixed F, not every Diophantine λ |
| lattice of identical rotators, finite range | the known tori are localized and Gibbs-null; almost all data have resonances (Vittot-Bellissard, pp. 2-3) | no conflict: that coupling does not decay in n |
| local quintic NLS, one special bounded multiplier | no orbit stays near the torus with actions A\|j\|^{-M}, M > 3 (arXiv:2610.22072v4, Theorem 1.1, preprint) | no conflict: a null set of multipliers is removed (Lemma 5), and V = δ is not covered |
| d = 1, A = -∂² + 1, V = δ, H = \|z\|⁴/2 | integrable, tori of full Gibbs measure | the proof does not apply; the statement is true for another reason |

So the argument proves nothing that is known to be false. In each case it stops where it should.

I also tried these attacks, without success: hidden dependence of B_* or C_F on L_0; loss of c_n for the new modes; domains without interior; use of (5.2) for points
whose connecting segment leaves the domain; negative y_n after the maps; tori leaving H^s; measurability of Ξ^λ and of the union; dependence of the set on j in (a);
double use of the parameters λ in Lemma 5 and in Fubini's theorem.

## 5. Computations rerun, and independent ones

**Rerun of `code/`.** All three programs give the stored outputs, apart from timing and blank lines (`audit/rerun_*.txt`).

**Own scripts**, written from the formulas in the text, without the code of the claim:

* `audit/indep_identities.py` (output `.txt`): d = 1, modes 0, 1, -1, and an H that is not gauge invariant.
  * ∂F/∂ū_n = 𝒩_n to 3e-10. Energy and momentum are conserved, mass is not. (1.2) holds.
  * The vector field in (y,θ) agrees to 9e-16, and {h,χ} = -P^K to 2e-16.
  * (H∘Φ-h-[P])/g² tends to ½{P+[P],χ}, as Taylor's formula predicts; the remainder is O(g³).
  * Φ is canonical for Σλ_n^{-1}dy_n∧dθ_n to 2e-11, and det DΦ = 1 to 6e-11.
  * The observed frequencies agree with λ_n(1+g∂_{y_n}[F]) up to O(g²).
* `audit/indep_params.py`: concrete constants for H = |z|⁴/2 and v_n = exp(-c_V log^γ(2+|n|)), exact recursion for r_ν and ρ_ν, in logarithms.
* `audit/indep_params2.py`: the same with 25 digits and ν up to 40 log L_0/log q, which contains the worst ν. Result for (P1)-(P4):

| d | γ | c_V | η | m | fail at log L_0 = | hold at log L_0 = |
|---|---|---|---|---|---|---|
| 1 | 3 | 1 | 0.1 | 0 | 10³, 3·10³ | 10⁴, 3·10⁴, 10⁵, 10⁶ |
| 1 | 4 | 1 | 0.1 | 100 | 40 | 56, 100, 10³, 10⁴ |
| 2 | 4 | 1 | 0.01 | 2 | 450 | 10³, 10⁴ |
| 3 | 6 | 0.5 | 0.1 | 0 | (no failure among the tested values) | 300, 600, 10³, 10⁴ |
| 1 | 6 | 0.05 | 0.1 | 3 | (no failure among the tested values) | 300, 600, 10³, 10⁴ |
| 1 | 2.5 | 1 | 0.1 | 1 | 10⁵, 10⁷, 10⁹ | 10¹¹ |

The results are the same in case (a) and case (b). The largest value of log #𝒦_ν/L_ν decreases as L_0 grows, as Lemma 3 says. This agrees with Section 13 of the
claim. For Lemma 2 I compared with exact counts (dynamic programming, d = 1, γ = 3): log #{|k|_s ≤ 30} = 19.11, bound 21.70.

These are floating-point checks of single examples, not proofs. The proof does not use them.

## 6. Literature check

### 6.1 Closest results

* **M. Vittot, J. Bellissard, "Invariant tori for an infinite lattice of coupled classical rotators", preprint CPT-85/P.1796, July 1985** (KEK scan, pp. 1-8 and the
  references read as images). **Not cited in the claim.**
  * P. 2 names our question: "the invariance and the ergodicity or the non ergodicity of the Gibbs measure". The authors do not treat it. On their own theorem (identical
    rotators, localized data) they say: "such invariant torii have zero probability with respect to the Gibbs measure".
  * P. 6 reports from Vittot's thesis, their [56]: "in [56] some nearly integrable hamiltonians with infinitely many degrees of freedom were shown to have invariant tori,
    the measure of which being positive with respect to a "locally Liouville measure" μ_σ of the type (4)". The example is H = Σ_x A_x²/2 + Σ_{x,y} E_{x,y}(A)cos(θ_x-θ_y) with
    |E_{x,y}| ≤ α e^{-B(Ln z)^a}, z = max(x,y), a > 2.
  * Here (4) is a product of Gaussian laws in the actions A_x, with variances σ_x, and of uniform angles. If all σ_x may be equal, then, up to a bounded density, this is
    the Gibbs measure of that rotator system. The preprint does not say whether this is allowed; in its own theorem the σ_x decrease rapidly.
  * So "tori of positive Gibbs measure" for a system with rapidly decaying coupling, with the same threshold 2, may have been proved in 1985. It is not a statement on (3.9).
* **M. Vittot, "Théorie classique des perturbations et grand nombre de degrés de liberté", thesis, Université de Provence, 1985** (announced as preprint CPT 85/P.1775).
  **Not accessible, not read.** His habilitation (2007, the relevant pages read) mentions the thesis and the limit of infinitely many degrees of freedom, but no measure.
* **J. Pöschel, Comm. Math. Phys. 127 (1990), 351-393** (author's version read; the two passages below compared with the printed text). Theorems A and B give, for most frequencies ω,
  tori near a given sequence of actions, also for "arbitrary couplings" with weights log^γ, γ > 2. For couplings P_ij(I)cos(θ_i-θ_j) of size e^{-m log^γ|i| - m log^γ|j|}, with
  "m > w ≥ 0 and γ > 2", he states tori localized like e^{-log^γ|i|} and refers to Vittot's thesis. For one fixed typical sequence y this comes close to a torus of (3.9). Missing
  there: the measure of the union, and any statement on an invariant measure. The tori "filling a set of positive measure" for identical oscillators are localized, so Gibbs-null.
  "The details will appear in a separate note": the claim says that this note was not found; it is not in the list of Pöschel's papers either.
* **J. Fröhlich, T. Spencer, C. E. Wayne, J. Stat. Phys. 42 (1986), 247-274.** Only the first two pages with the abstract were accessible. I read the theorem in the
  restatement of X. Yuan, arXiv:1212.4559, Theorem 1. **Comparison:** there the probability is on the random frequencies, for one fixed localized sequence
  I_j = exp(-|j|^{d+α}). It is not a measure on the initial data. The tori have "finite total energy" (abstract), so they are Gibbs-null. No overlap with Theorem 1.
* **H. H. de Jong, thesis, Groningen 1999, Chapter 1 (read)**, on Vittot-Bellissard, Fröhlich-Spencer-Wayne and Pöschel 1990: "the total energy is finite and strongly localized
  in a small part of the lattice", "these tori are exceptional from the point of view of statistical mechanics". He names no result on tori of positive Gibbs measure.
* **L. Chierchia, P. Perfetti, J. Differential Equations 116 (1995), 172-201; P. Perfetti, Math. Phys. Electron. J. 9 (2003)** (abstracts and parts of the introductions
  read). Infinitely many coupled rotators, no localization and no smallness condition. But the frequencies must grow faster than every power of |i|. Under a Gibbs measure the
  momenta are independent Gaussians, so these tori are Gibbs-null (my deduction).
* **Integrable equations.** For the cubic NLS on the circle the Gibbs measure in action-angle variables is known: H. P. McKean, K. L. Vaninsky, Comm. Pure Appl. Math. 50 (1997),
  593-622. I read only Vaninsky's summary (arXiv:solv-int/9607008, Section 2): the angles are uniform and independent of the actions. So there the tori have full measure, and
  Bourgain's "**new** examples" probably means: beyond the integrable case. The claim should say this.

### 6.2 Almost periodic solutions with random multipliers or potentials

As far as I read these papers, none has a statement on the Gibbs measure of tori.

* **J. Pöschel, Ergodic Theory Dynam. Systems 22 (2002), 1537-1549** (revised version read; not cited in the claim): iu_t = u_xx - V(x)u - Ψ(f(|Ψu|²)Ψu) on [0,π] with a smoothing
  convolution Ψ, an equation of the form (3.9). For almost all V there are uncountably many almost periodic solutions. The radii "shrink to zero very rapidly", so these
  tori are Gibbs-null. This is probably the "[P]" on Bourgain's page 20 (the entry is missing in his list of references).
* **J. Bourgain, J. Funct. Anal. 229 (2005), 62-94** (I read the statement only as quoted in arXiv:1705.01658): full-dimensional tori for the local quintic NLS with a random
  multiplier, actions of size exp(-r|n|^{1/2}). His survey, Illinois J. Math. 50 (2006), 183-188 (read), states this with actions e^{-|n|^α}, 0 < α ≤ 1 (Theorem 4.1), and says about
  lattice systems with finite-range coupling: "the case of polynomial decay rate remains open". Gibbs-typical data have actions of size |n|^{-2}.
* **H. Cong, Math. Ann. 390 (2024), 671-719, arXiv:2103.14777** (statement): actions of size exp(-2 ln^σ|n|), σ > 2.
* **Z. Tong, Y. Li, arXiv:2610.22072v4, 20 December 2026** (preprint, not refereed; introduction and statements): quintic local NLS. Theorem 1.2: for almost every random multiplier and
  weak nonlinearity, one torus with actions close to A|j|^{-M}, M > 4. Theorem 1.1: for one special multiplier no orbit stays near such a torus. No statement on the measure of the
  tori. This is the nearest result for the local equation; M = 2 would be the Gibbs case. It is not in the claim.
* **L. Biasco, J. E. Massetti, M. Procesi, Duke Math. J. 172 (2023), 2643-2714** (statement): solutions of Sobolev regularity, active modes in a sparse set.
* **H. Cong, J. Liu, Y. Shi, X. Yuan, arXiv:1705.01658** (introduction and statement): long-time stability of Bourgain's tori. The probability is on V.
* **J. Bernier, B. Grébert, T. Robert, arXiv:2412.11845** (preprint, introduction read): infinite-dimensional tori without external parameters. They write that to show that almost
  periodic solutions are typical would be "the grail", and name arXiv:2412.02648 as the "notable exception".
* **L. Biasco, L. Corsi, G. Gentile, M. Procesi, arXiv:2412.02648** (preprint; Theorem 2.3, Remarks 2.7 and 2.16, proof of Theorem 2.3 read). **The claim describes it misleadingly.** They
  prove that the initial data of almost periodic solutions have positive, asymptotically full, product measure in a Gevrey ball. Their proof also ends with "a direct
  application of Fubini's Theorem" in (potential, initial datum). Remark 2.16 explains why they state the result for the initial data and not for the actions. So they go around
  the difficulty that Lemma 7 solves; they do not leave it open. The difference from Theorem 1 is the set of data: Gevrey data are Gibbs-null.
* **arXiv:2404.09025, 2612.20670, 2605.15928** (lattices): described correctly in the claim. The word "Gibbs" does not occur in them (searched).
* **Bambusi-Maiocchi-Turri 2019 (Theorem 1.1) and Oh-Quastel (introduction):** cited correctly.

### 6.3 What is new

I found no published statement on tori of positive Gibbs measure for (3.9), or for any NLS other than the integrable cubic one. Theorem 1 looks new as a statement on (3.9). For
lattice systems with decaying coupling the priority is **unresolved** because of Vittot's thesis. New in the proof: normalized actions whose law does not depend on λ, Fubini's theorem in
(λ,y), and Lemma 7. The rest is Pöschel's scheme.

## 7. Required fixes

None of them concerns the validity of the proof.

1. **Cite Vittot-Bellissard 1985 and Vittot's thesis**, quote p. 6, and limit "New, as far as I know" to equations of the type (3.9). Before a paper is submitted, a person should
   get the thesis from a library and compare.
2. **Correct the text on arXiv:2412.02648** (last remark of Section 8, and Section 11). They obtain positive product measure, with a similar use of Fubini's theorem; their data are
   Gibbs-null.
3. **Write "suggestion", not "question"**: in the headline ("The answer to the printed question is YES") and in Section 12 ("Settled: the question as printed").
4. **Say what is trivial.** Non-ergodicity alone follows from the momentum for d = 1 and every H, and from the renormalized mass for d ≤ 3 and H = h(|z|²). If wanted, add the two
   extensions of (c) from step 24.
5. **Next to Theorem 1(a), say:** the set lies in a region where finitely many modes are very small, and its measure is positive but extremely small. Only (b) is about typical data.
6. **Complete the sources.** Add Pöschel 2002, Bourgain 2005 and 2006, Cong 2024, arXiv:2610.22072, and the integrable case (McKean-Vaninsky 1997). Say that the probability in
   Fröhlich-Spencer-Wayne (pages 247-274) is on the frequencies. Say that Pöschel's Theorems A and B come close to a torus for one fixed typical sequence y, so that the new step is
   the measure. In Section 11 write "not known to be integrable" instead of "non-integrable".
7. **Notation.** σ_n (random variables), σ_ν (loss of analyticity) and the argument of S(σ) clash. ε_0 has two meanings: the threshold in (b), and e^{-L_0}. In |·|_* the term |θ_n| must
   be read as the distance in C/2πZ. The quotation of Remark 2.16 drops the name of the set.
8. **Files.** The stored outputs `code/*.out` are ignored by the repository's `.gitignore`. Rename them to `.txt` if they are to be kept.

For the sheet (not part of the claim): add the sentence with (3.9) to the quotation. The line "No result produces infinite-dimensional invariant tori of positive Gibbs measure" in
"Evidence" is not right for integrable equations.

## 8. Public sentence that I accept

> For almost every random Fourier multiplier A_n = a_n + w_nσ_n (a_n ≥ 1 comparable to ⟨n⟩², c⟨n⟩^{-m} ≤ w_n ≤ 1, σ_n independent and uniform in [0,1]), every V with V^(n) real and
> |V^(n)| ≤ C exp(-c(log(2+|n|))^γ), γ > 2, and every real polynomial H that is bounded below and has no terms of degree ≤ 2, the equation i u_t + Au + V*[(∂H/∂ū)(u*V)] = 0 on T^d has a
> compact invariant set of positive Gibbs measure that is a disjoint union of infinite-dimensional invariant tori with rationally independent frequencies; this realizes a suggestion of
> Bourgain (Publ. Math. IHES S88 (1998), p. 20). The proof is AI-generated, was checked by a second AI agent, and has not been refereed.

"Almost every" refers to a fixed V and H.

It may be followed by: "For weak coupling the measure of this set is close to 1. The Gibbs measure is not ergodic; for d = 1 and H = h(|u|²) it is not even ergodic on the level sets of
mass and momentum. (For d = 1 non-ergodicity alone already follows from the conservation of momentum.) For related lattice systems see Vittot and Bellissard, preprint, 1985."

Not acceptable: "answers a question (or conjecture) of Bourgain"; "the first infinite system with tori of positive Gibbs measure"; "the Gibbs measure of the periodic NLS is not ergodic";
any statement for A = -Δ or for the local nonlinearity.

## 9. What I could not check

* Vittot's thesis (no copy found) and the full text of Fröhlich-Spencer-Wayne (closed access).
* Read only in part: Biasco-Massetti-Procesi 2023, Cong 2024, Tong-Li 2026 (statements, not proofs). Read only through another paper: Bourgain 2005, McKean-Vaninsky 1997.
* There is no formal proof, and there has been no human reader so far.

## 10. Verdict

**VALID WITH MINOR FIXES** (list in Section 7).

## 11. Final paper

Second task, 22 December 2026, 13:00-14:00 UTC: one reading of the final paper as its referee. Sections 1-10 above are unchanged.

| File | sha256 |
| --- | --- |
| `papers/p141-invariant-tori-positive-gibbs-measure.tex` (12:35 UTC, 16 pages) | `39d3dcdfc8e05d23476f58c20219ef8fe0df5d68a676dc2bdb4238280643e4e7` |
| `papers/p141-invariant-tori-positive-gibbs-measure.pdf` | `771299a729d814585f5d9a1cb1a245970ae3e38e8e71dcacb9c218842181f8e1` |
| `SHEET-TEXT.md` | `1b1a7dbd136760d1a403f462b5c87bb0f538f2f4a1c181af037d8ace395e3a8d` |

A new build of the tex gives 16 pages without warnings, with the same text as the stored pdf.

**Result: the paper is correct as far as I can see. VALID, after three changes of wording (11.6, items 1-3).** I went through all proofs twice and recomputed every step, also the parts that
are new against the audited notes. I found no error and no gap. All fixes of Section 7 are taken over. The quotations and credits are right.

### 11.1 Are these the audited statements and proofs?

Theorem 1 is the audited theorem; the parts (o), (a), (b), (c), (d) of the notes are now (a), (b), (c), (e), (d). These places differ from the notes, and I checked them now for the first time:

| Place | Change | Result |
| --- | --- | --- |
| Table 1, Lemma on (P1)-(P3) | rate 6/5 instead of 5/4, log(2+R_ν) = (6L_ν/c_V)^{1/γ}, δ = e^{-3L_0/4}, factor 16^{-ν-1} in α_ν, so ρ_ν = α_ν/(4K_ν) needs no minimum. The small quantities are collected in Γ_ν and κ_ν; four conditions became three | OK. log Γ_ν ≤ (3/4)L_ν + o(L_ν), so (P1) has 5/4 against 6/5, and (P2) has 1/4 against 1/5. Computation: 11.5 |
| Iteration, resonant set | constants adapted | OK. The resonant sets have total measure at most 4η/15 |
| Lemma on the measure of limits | stated separately and for general maps | OK |
| Dynamics on the tori | uses S_t^{𝒜_ν}u^ν → S_tU(θ) instead of the limit in the integral equation | OK |
| Theorem 1(e), last sentence | 0 < μ(𝒯) < 1, because λ_0\|u_0\|² ≤ 2C_0 on 𝒯 | OK, and simpler than before |
| **Theorem 2** | stronger: for almost every b with μ_b(𝒯) > 0 the measure μ_b is not ergodic. New proof: on 𝒯 all y_n ≤ 2C_n; a shift of the three coordinates y_0, y_N, y_{-N} keeps mass and momentum and leaves this set | OK. The shift is absolutely continuous for ⊗e^{-y_n}dy_n, and y_0 > 2λ_0q keeps the coordinates positive |
| Remark on level sets, (1) and (2) | new form, same proof | OK |
| Remark on the growth of a_n | new | OK |

So nothing in the paper rests on a text that I have not checked. The blind reconstruction does not cover Theorem 2, part (d), the case of low temperature, and the remarks; the paper says so
for the first three.

### 11.2 The fixes of Section 7

| Fix | Status |
| --- | --- |
| 1 Vittot-Bellissard and the thesis; "new" only for equations of the type (3.9) | done ("Lattices", "What is new") |
| 2 arXiv:2412.02648 | done ("Measures on the initial data") |
| 3 "suggestion" | done in the paper and in SHEET-TEXT.md |
| 4 what is trivial | done (abstract, comment (2), remark on level sets) |
| 5 "positive but extremely small" | done (abstract, comment (1)) |
| 6 sources, Fröhlich-Spencer-Wayne, Pöschel, "not known to be integrable" | done |
| 7 notation | done (ξ_n, Θ, τ_0; distance in C/2πZ; quotation of Remark 2.16) |
| 8 stored outputs | done (`code/*.out.txt`) |

### 11.3 Quotations, citations, credits

I compared all quotations and all cited statements with the sources again (Bourgain 1998, pp. 19-20; Vittot-Bellissard, pp. 2, 4, 6; Pöschel 1990 and 2002; the numbered theorems of BCGP24, BMT19,
BGR24, CGP24, BC26, DFP26, TL26, Co24, Bo06, Bo96, BMP23; Oh-Quastel, Section 1; Vaninsky, Section 2). They are right. Volumes, years and pages agree with Crossref; only the issue number of
Pöschel 2002 was not checked. The limits of Section 9 remain (thesis not found; Fröhlich-Spencer-Wayne not read in full).

**Erratum to Section 6.1 above.** I quoted "such invariant torii have zero probability"; the printed page has "such invariant tori". The paper has the right text.

### 11.4 The Provenance section

* The paragraphs on the audit, on the blind reconstruction and on the changes after the audit describe what happened, with two exceptions (items 3 and 5 below).
* "The conditions (P1)-(P3) were evaluated ...": no script with these parameters is in the repository; `code/params_final.py` has the older ones (5/4, 10, 2/3). The statement itself is true, see 11.5.

### 11.5 (P1)-(P3) computed again

`audit/final_params.py`, output `audit/final_params.txt`: own code, absolute logarithms, log L_0 from 10 to 10^12, all ν ≤ 1500 and 1500 larger values up to 40 log L_0/log(6/5). It tests the
second part of (P1) and the bound for F_0 too.

| (d, γ, c_V, η, m) | fails at log L_0 = | holds at all tested values from log L_0 = |
| --- | --- | --- |
| (1, 3, 1, 0.1, 0) | 10^4 | 3·10^4 |
| (1, 4, 1, 0.1, 100) | 30 | 100 |
| (2, 4, 1, 0.01, 2) | 10^3 | 3·10^3 |
| (3, 6, 0.5, 0.1, 0) | 100 | 300 |
| (1, 2.5, 1, 0.1, 1) (not in the paper) | 10^10 | 10^11 |

For large L_0 the exponent in (P1) is -1/20 in Case I (attained at ν = 0), as in the proof. The first four rows are the examples of `code/params_final.py`. So the sentence of the paper ("fail for small L_0", "hold for
all tested values with log L_0 ≥ 10^6") is right for them. The last row shows that the threshold grows fast when γ comes close to 2.

### 11.6 Changes in the paper

Required (wording only):

1. **Abstract: low temperature needs H ≥ 0.** "For weak coupling or low temperature its measure is close to one" is not proved, and for the constructed set not true, if H is only bounded from below. Example: for
   H = |z|⁴ - K|z|²(z+z̄) with large K the energy has its minimum away from u = 0, and at low temperature μ concentrates there. Theorem 1(c) has the condition. Write, for example: "For weak
   coupling, and if H ≥ 0 also for low temperature, its measure is close to one".
2. **Provenance, last paragraph:** give a script and an output for the test of (P1)-(P3) with the parameters of the paper, or refer to `audit/final_params.py`, or delete the sentences.
3. **Provenance, "Audit":** the second agent checked the present form of Theorem 2, the remarks and the parameters only in the final paper. Suggested sentence: "The second agent then read this paper from
   the beginning to the end, including the changes listed below, and found no error."

Minor:

4. Theorem 2 speaks of the set 𝒯 without a condition on ξ. 𝒯 exists for ℙ-almost every ξ, and in case (c) with probability at least 1-η. Add this.
5. Provenance: "The proof of the last statement in (e) is taken from the blind reconstruction". Only the idea is (0 < μ(𝒯) < 1). There the complement of 𝒯 is an open set that is not empty; here it is the bound for u_0. Write "The
   idea of the proof".

### 11.7 SHEET-TEXT.md

The text for the sheet P141, the corrections (b), the status lines and the remark for P164 are right. Changes:

* Required: in the line for `project_status.yaml` and in the README paragraph, "weak coupling or low temperature" needs "(low temperature: for H ≥ 0)". The sheet itself has this condition.
* Required: Theorem 2 on the sheet, last sentence: "In (c) this set of levels has measure at least 1-η": add "with probability at least 1-η".
* Required: last paragraph of the sheet: add that the second agent has also checked the final paper with Theorem 2. Without this the label "verified (passed hostile audit and blind reconstruction)" would
  cover a theorem whose proof is described as written after the audit.
* Optional: with the new items in "Evidence" the sentence "The latest related work (BCGP 2024 ...) leaves it untouched" is no longer about the latest work. "The related works above leave it untouched" is enough.
* The literature verdict "OPEN" may stay: it describes the literature, and the result is in "Our progress", as on the other sheets.

### 11.8 Verdict on the final paper

**VALID.** Both gates hold for Theorem 1 (a), (b), (e) and for (c) with weak coupling. Theorem 1(d), (c) with low temperature, Theorem 2 and the remarks passed the hostile audit only, in the form of the final paper.
