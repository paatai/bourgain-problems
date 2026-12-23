# h-infinity-alpha (P022): hostile audit of CONSTRUCTOR.md

Object: `targets/h-infinity-alpha/CONSTRUCTOR.md`, the claim that α(n) in Theorem 3 of J. Bourgain, "H^∞ is a
Grothendieck space", Studia Math. 75 (1983), 193-216, cannot be replaced by a constant (question in Remark 3, p. 215).
Sheet: `problems/p022-n-constant-h-grothendieck-space-thm/problem.tex`.

Auditor: independent hostile auditor (AI), 22 Dec 2026, round 1. No git command was run and nothing was posted. No human
referee has checked this report. Scripts and outputs are in `audit/`, downloads in `refs/` (excluded from commits).

Independence. I did not read `BLIND.md`. A late text search for "P022" showed me its one-line summary in `STATE.md` and
`LOG.md` (two proofs; log n is the right order). By then my own second proof (section 3.2) and explicit pairs (section 4)
were finished.

Notation. Π = circle, m = normalised Haar measure, I_m = arcs of measure 1/n, f_m = n·1_{I_m}.

---------------------------------------------------------------------------------------------------------------------

## 0. Result

**VALID.** I found no gap and no error.

- **The theorem answers the question as asked, and the answer is no.** I found no sensible reading of Remark 3 that
  escapes it. It does not determine the order of growth of the best α(n), and it does not say it does.
- **Every step of the proof is correct** (section 3.1). The key lemma also has a second, unrelated proof (section 3.2).
- **Numerics agree.** No violation in 43,560 tests. Solving the extremal problem of the lemma numerically shows that the
  logarithm is really there, with slope 2/π = 0.637 against the claimed 0.442.
- **New as far as I can tell.** I found no printed answer in either direction. Some texts could not be opened, among them
  Wojtaszczyk's book (section 5.3). The lemma itself is close to a classical theorem, which should be cited.
- The only changes I suggest are optional clarifications (section 6.2). One note in the project's catalogue has φ and ψ
  interchanged and should be corrected (section 6.3).

## 1. Claim as stated

> **Theorem.** No. For every n >= 2 there are disjointly supported f_1, ..., f_n in L^1(Pi) with
> ||f_m||_1 = ||q(f_m)|| = 1 such that the following holds. Let delta_1 > 0 and let phi_m, psi_m in H^infinity
> (1 <= m <= n) satisfy |phi_m| + |psi_m| <= 1 almost everywhere on Pi and |<f_m, phi_m>| >= delta_1 for each m. Then
>
>     || sum_m |1 - psi_m| ||_infinity >= int sum_m |1 - psi_m| dm >= delta_1 (log n - log(1 + pi)) / (pi/2 + log 2).
>
> So any function alpha(n) that is admissible in Theorem 3 (for any delta in (0, 1] and any delta_1 > 0) satisfies
> alpha(n) >= c delta_1 (log n - log(1 + pi)) with c = 1/(pi/2 + log 2). In particular alpha(n) is not bounded. The same
> f_m satisfy the hypotheses of Remark 2 with every delta <= 1, so alpha(n) cannot be a constant there either.

The proof takes f_m = n·1_{I_m} and applies this lemma to h_m = 1 − ψ_m:

> **Lemma.** Let n >= 2, let I be an arc of Pi with m(I) = 1/n, and let h in H^infinity satisfy Re h >= 0 almost
> everywhere on Pi. Then (log n - log(1 + pi)) int_I Re h dm <= (pi/2 + log 2) int_Pi |h| dm.

## 2. Does it answer the sheet's question

### 2.1 Side by side

| Sheet | Claim |
|---|---|
| "Is it possible to replace α(n) by a constant?" Short form: "Can α(n) be replaced by a constant in Theorem 3 of 'H^∞ is a Grothendieck space'?" | "No. [...] any function alpha(n) that is admissible in Theorem 3 [...] satisfies alpha(n) >= c delta_1 (log n - log(1 + pi)) [...] In particular alpha(n) is not bounded." |

**Yes, it answers the question as asked.**

### 2.2 The source, copied from the scan

I read pp. 193-216. The passages below were checked on 600 dpi images (kept in `refs/scan_crops/`).

p. 193:
> Π denotes the circle and m its Haar measure. H¹₀ is the space of integrable functions f on Π such that f̂(n) = 0 for
> n ⩽ 0. We use the notations q: L¹ → L¹/H¹₀ and σ: L¹/H¹₀ → L¹ for the quotient map and the minimum norm lifting,
> respectively. The duality ⟨f, φ⟩ = ∫ fφ dm identifies the dual (L¹/H¹₀)* with the space H^∞ of bounded analytic
> functions on the unit disc D.

p. 194:
> THEOREM 3. For each δ > 0, there exist δ₁ > 0 and a function α(n) satisfying lim_{n→∞} (α(n)/n) = 0, so that the
> following property holds:
> Let f₁, ..., f_n be disjointly supported functions in L¹(Π) such that
> (i) 1 ⩾ ‖f_m‖₁ ⩾ ‖q(f_m)‖ ⩾ δ (1 ⩽ m ⩽ n).
> Then there exist H^∞-functions φ_m, ψ_m (1 ⩽ m ⩽ n) fulfilling
> (ii) |φ_m| + |ψ_m| ⩽ 1 for each m,
> (iii) Σ |1 − ψ_m| ⩽ α(n),
> (iv) ⟨f_m, φ_m⟩ = δ₁ for each m.

p. 215:
> 2. In fact, Th. 3 can be combined with results of [3] as follows. Given δ > 0, there exist δ₁ > 0 and a function α(n)
> s.t. α(n)/n → 0 [as n → ∞] so that the following holds:
> If f₁, ..., f_n in L¹(Π) are δ-Rademacher l¹, i.e. if ∫ ‖Σ ε_k c_k f_k‖₁ dε ⩾ δ Σ |c_k| ‖f_k‖₁ and if
> ‖q(f_k)‖ ⩾ (1 − δ₁)‖f_k‖₁ (1 ⩽ k ⩽ n) (in particular, if the f_k are minimum norm liftings), then there are
> H^∞-functions φ₁, ..., φ_n and ψ₁, ..., ψ_n satisfying following properties
> (i) |φ_k| + |ψ_k| ⩽ 1 (1 ⩽ k ⩽ n), (ii) Σ |φ_k| ⩽ 1, (iii) Σ |1 − ψ_k| ⩽ α(n), (iv) ⟨f_k, φ_k⟩ = δ₁‖f_k‖₁.
>
> 3. Our methods provides estimates of the form α(n)/n < (log n)^{−1/2+δ}. Is it possible to replace α(n) by a constant?

The quotations in the claim file agree with the scan. It paraphrases Remark 2 and leaves out "Given δ > 0, there exist
δ₁ > 0 and a function α(n)", which is harmless.

### 2.3 Points of interpretation

| Point | What the paper says | In the claim |
|---|---|---|
| Which function is which | φ_m pairs with f_m; ψ_m is the one close to 1 | same |
| All m, or a subset | "for each m". The proof (p. 214) gives the bad indices φ_m = g_m, ψ_m = 0 and counts them in the sum | all m |
| Meaning of (iii) | Pointwise sum, bounded in sup norm. For the same condition in Proposition 1, p. 195 writes (ii') ‖Σ a_m(1 − ψ_m)‖ ⩽ β(n) whenever \|a_m\| ⩽ 1 | same; the claim bounds even the mean from below |
| On Π or in D | No difference: \|φ_m\| + \|ψ_m\| and Σ\|1 − ψ_m\| are subharmonic | a.e. on Π |
| δ₁ | Chosen after δ and before n and the f_m; p. 214: "we can put δ₁ = δ/2" | any fixed δ₁ > 0 |
| May the constant depend on δ? | Not said in Remark 3. α is chosen after δ, so a constant K(δ) is the natural reading | excluded in both readings: the same f_m work for every δ ⩽ 1 |
| Duality | ⟨f, φ⟩ = ∫ fφ dm, bilinear. Constants annihilate H¹₀ because f̂(0) = 0 there | used correctly. A conjugate would change nothing, since f_m is real |
| Normalisation of m | "Haar measure". Lemma 4 (p. 198) integrates against m(dθ) without a factor 1/2π and gets \|f\| = 1 − a, so m(Π) = 1 | "probability". With total mass 2π the answer would be the same |

The type of example is the one the paper has in mind: pp. 203-204 say that the first lemma of section IV "solves the
problem in the case the functions f_m are L¹-normalized characteristic functions of disjoint subsets of Π".

### 2.4 Is there a reading that the claim does not answer?

| Reading | Outcome |
|---|---|
| Theorem 3 with a constant K(δ) or K(δ, δ₁) | covered: no |
| Remark 2 (the same symbol α(n) appears there) | covered: no, same f_m |
| Remark 1 (supports with bounded overlap) | covered: no, since disjoint supports are a special case |
| (iii) only in mean, or in L^p with p ⩾ 1 | covered: no, since the proof bounds the integral from below |
| (ii)-(iv) only for a fixed proportion of the indices | covered: no. A subset S of the indices gives \|S\|/n times the bound |
| Only for \|S\| ⩽ n/log n indices | not excluded (if only every log n-th arc is used, the explicit pairs of section 4 give a bounded sum), but the paper says "for each m" |
| δ₁ may depend on n | trivially yes: replace (φ_m, ψ_m) by (tφ_m, 1 − t + tψ_m) with t = min(1, 1/α(n)). Not what is asked, since δ₁ is fixed before n. The claim bounds α(n)/δ₁, which this replacement does not change |
| Re(1 − ψ_m) in place of \|1 − ψ_m\| in (iii) | not covered: for the arcs the sum can then stay below 1.6 (section 4). But (iii) has the modulus, and p. 197 uses it for ‖Φ − ψ_mΦ‖ |

None of the last three is a sensible reading of the text.

### 2.5 What stays open

- **The true order of α(n) for general f_m**: between c·δ₁·log n and Bourgain's n(log n)^{−1/2+ε}. For arcs the order
  log n is exact (section 4).
- **β(n) in Proposition 1**, the version for (H^∞)*. Remark 3 does not ask about it and the claim does not mention it.
  The lemma seems to settle it too. Take Φ_m = evaluation at z_m = (1 − 1/N)e^{2πimK/N} for m ⩽ N/K, with K large in
  terms of τ. Then |φ_m(z_m)| = ϰ forces ∫_J |φ_m| dm ⩾ ϰ/(4N) on an arc J of length about C(ϰ)/N, and the lemma
  applies to J. This is only my sketch and is not part of the verdict.

## 3. Step-by-step check

### 3.1 The proof as written

1. ‖f_m‖₁ = ‖q(f_m)‖ = 1. **OK.** ‖q(f)‖ is the supremum of |∫ fφ dm| over the unit ball of H^∞, and φ = 1 is allowed
   because functions in H¹₀ have mean zero. The half-open arcs are disjoint and cover Π. So (i) holds for every δ ⩽ 1.
2. Reduction to an arc centred at 1. **OK.** Rotation preserves H^∞, the sign of Re h and both integrals. End points
   have measure zero, so closed or half-open arcs make no difference.
3. F(z) = −log(1 − rz), r = 1 − 1/n. **OK.** 1/2 ⩽ r < 1, and Re(1 − rz) > 0 for |z| < 1/r, so the principal branch is
   analytic there. F is bounded on the closed disc because |1 − rz| ⩾ 1/n. F(0) = 0.
4. (a) |B| < π/2. **OK.** The exact maximum is arcsin r.
5. (b) A ⩾ −log 2 on Π. **OK.** The exact minimum is −log(1 + r).
6. (c) A ⩾ log n − log(1 + π) on I. **OK.** This is where a factor 2π could be lost. It is not: m(I) = 1/n means angular
   length 2π/n, hence |θ| ⩽ π/n, and |1 − re^{iθ}| ⩽ (1 − r) + r|1 − e^{iθ}| ⩽ 1/n + |θ| ⩽ (1 + π)/n.
7. ∫ hF dm = h(0)F(0) = 0. **OK.** hF is in H^∞, and the mean value property holds for bounded analytic functions.
8. ∫ uA dm = ∫ vB dm ⩽ (π/2) ∫ |v| dm. **OK.** Re(hF) = uA − vB. The sign of B plays no role, only |B| is used.
9. Lower bound for ∫ uA, on I and off I. **OK.** It needs u ⩾ 0 a.e. on the whole circle, which is the hypothesis. On I it
   also holds when log n − log(1 + π) is negative.
10. Conclusion of the lemma. **OK.** (π/2)|v| + (log 2)u ⩽ (π/2 + log 2)|h|. For n ⩽ 4 the left side of the lemma is
    ⩽ 0, so the lemma is true but empty (log(1 + π) = 1.42, log 4 = 1.39).
11. Re h_m = 1 − Re ψ_m ⩾ 1 − |ψ_m| ⩾ |φ_m| ⩾ 0 a.e. **OK.** Finitely many boundary functions, so one null set.
12. ∫_{I_m} Re h_m dm ⩾ ∫_{I_m} |φ_m| dm ⩾ |⟨f_m, φ_m⟩|/n ⩾ δ₁/n. **OK.**
13. The case log n ⩽ log(1 + π). **OK.** The claimed bound is then ⩽ 0. In the other case step 12 is multiplied by a
    positive number, so the inequality keeps its direction.
14. Summation over m. **OK.** n equal lower bounds (δ₁/n)(...) add up to δ₁(...). The essential supremum is at least the
    mean because m(Π) = 1.
15. "alpha(n) is not bounded". **OK.** δ and δ₁ are fixed before n, and the f_m satisfy (i) for every δ ⩽ 1. For δ > 1
    hypothesis (i) cannot hold.
16. Remark 2. **OK.** Disjoint supports give ‖Σ ε_k c_k f_k‖₁ = Σ |c_k| ‖f_k‖₁, and ‖q(f_k)‖ = ‖f_k‖₁. Only (i), (iii)
    and (iv) of Remark 2 are used.

### 3.2 A second proof of the lemma

This does not use F. It is the classical argument of M. Riesz and Zygmund for L log L.

Let u = Re h ⩾ 0, not identically 0. Then h maps D into the right half-plane, h log h is in H^∞, and its mean is
h(0) log h(0). Put T = ∫ |h|, t = |h(0)| ⩽ T and a = ∫_I u.

- Real parts: ∫ u log(|h|/t) = ∫ v arg h − Im h(0)·arg h(0) ⩽ (π/2)T, since Im h(0) and arg h(0) have the same sign.
- Since |h| ⩾ u, also ∫ u log(u/t) ⩽ (π/2)T.
- By Jensen on I, ∫_I u log(u/t) ⩾ a log(na/t). Off I the integral is ⩾ −t/e, because x log x ⩾ −1/e.
- Finally a log(t/a) ⩽ t/e.

Together: **log n · ∫_I Re h dm ⩽ (π/2 + 2/e) ∫ |h| dm.** With steps 11-14 this gives α(n) ⩾ δ₁ log n/(π/2 + 2/e) for
every n. So the theorem does not hang on the choice of F or on the constants.

### 3.3 Consistency with what the paper and its neighbours prove

- Lemmas 7 and 8 of the paper bound 1 − ψ_m in L². For arcs the L² sum can stay bounded while the L¹ sum grows like
  log n. No contradiction.
- Lemma 1(v) of Bourgain's "Embedding L¹ in L¹/H¹" (Trans. AMS 278 (1983)) has ‖Re ψ − 1‖₁ ⩽ C|A|. This fits: the logarithm
  sits in Im ψ (last row of the table in section 2.4).
- Acta Math. 152 (1984), Theorem 4.1, gives g_m with Σ|g_m| ⩽ 1 and ⟨f_m, g_m⟩ = δ₁‖f_m‖. It has no companion function
  close to 1, so it neither contradicts the claim nor answers the question.
- Two remarks on p. 214 of the paper, neither of which matters for the claim. "δ₁ = δ/2" forgets the numerical factor γ₂.
  And the threshold τ^{1/2} chosen there gives only about n(log n)^{−1/4}; with a fixed threshold one gets the exponent
  stated in Remark 3.

## 4. Computations rerun

The claim file contains no computation. I wrote six checks; `<name>.py` writes to `<name>_output.txt`. They are floating
point consistency checks. The proof does not depend on them.

| Script | What it tests | Outcome |
|---|---|---|
| `proof_steps.py` | bounds (a), (b), (c) separately, n from 2 to 10⁹; ∫ uA = ∫ vB for random h | all hold; identity to 2·10⁻¹⁵ |
| `lemma_families.py` | the lemma on 11 closed-form families, n from 2 to 2²⁰ | 43,560 pairs (h, arc); left/right at most **0.518** (a counterexample needs > 1) |
| `convex_problem.py` | the exact extremal problem of the lemma, from both sides | logarithmic growth confirmed, table below |
| `theorem_direct.py` | smallest possible Σ\|1 − ψ_m\| for the arcs, n ⩽ 48 | no violation, growth like log n, table below |
| `explicit_upper.py` | explicit admissible pairs for the arcs, n ⩽ 65536 | consistent; log n is the right order |
| `second_proof.py` | every line of section 3.2 | all hold on 6,021 pairs; ratio at most 0.561 |

The families in `lemma_families.py` are Cauchy and Poisson type kernels, maps onto sectors and strips, 1 − ψ for outer,
Blaschke and singular inner ψ, exponentials of polynomials with |Im| ⩽ π/2, functions with Re h = |p|², and mixtures.

**Extremal problem.** Let λ*(n) = inf ∫ |h| / ∫_I Re h over analytic h with Re h ⩾ 0 and m(I) = 1/n. By duality, any
analytic F = A + iB with F(0) = 0 and (A + λ1_I)₊² + B² ⩽ 1 on Π proves λ*(n) ⩾ λ. So the lower column is a set of
independent numerical proofs of the lemma, found without using the claim's F.

| n | constant claimed in the lemma | λ*(n) from below | λ*(n) from above |
|---|---|---|---|
| 2 | −0.322 | 1.4330 | 1.4333 |
| 10 | 0.389 | 2.4569 | 2.4573 |
| 100 | 1.406 | 3.9227 | 3.9241 |
| 10³ | 2.424 | 5.3886 | 5.3949 |
| 10⁴ | 3.441 | 6.8544 | 6.8550 |
| 10⁵ | 4.458 | 8.3203 | 8.3211 |
| 10⁶ | 5.475 | 9.7861 | 9.9580 |

The numbers fit λ*(n) ≈ (2/π) log n + 0.991. The claimed slope 1/(π/2 + log 2) = 0.442 is safely below 2/π = 0.637.

**The theorem itself.** For δ₁ = 0.25 and f_m = n·1_{I_m}, minimising over polynomials φ_m, ψ_m (this gives upper bounds
for the true minima):

| n | claimed lower bound | smallest mean of Σ\|1 − ψ_m\| found | smallest sup found |
|---|---|---|---|
| 4 | −0.004 | 0.652 | 0.671 |
| 8 | 0.073 | 0.944 | 0.962 |
| 16 | 0.149 | 1.280 | 1.297 |
| 32 | 0.226 | 1.645 | 1.659 |
| 48 | 0.271 | 1.865 | 1.878 |

Both columns grow like 2.0·δ₁·log n. The run with δ₁ = 0.05 behaves the same way (slope 1.8).

**Explicit pairs.** With ζ_m the centre of I_m, r = 1 − 1/n and k_m(z) = (1 − r)/(1 − r ζ̄_m z), take ψ_m = 1 − k_m and
φ_m = k_m²/2. Then |k_m|² ⩽ Re k_m gives |φ_m| + |ψ_m| ⩽ 1, and ⟨f_m, φ_m⟩ decreases to 1/(2(1 + π²)) = 0.046. For all
tested n, sup Σ|1 − ψ_m| ⩽ 12·δ₁·log n. Meanwhile Σ Re(1 − ψ_m) ⩽ 1/(1 − 1/e) = 1.582 for every n.

Reproducibility. Python 3.12, numpy 2.5.5, cvxpy 1.10.0 with CLARABEL 0.11.1, ECOS 2.0.14 and SCS 3.4.0; fixed seeds.
The solvers were added with pip to `~/.local`; numpy and scipy were not changed. The longest run takes about 11 minutes.
Solver output was made feasible on a finer grid before it was recorded. In `second_proof.py` one identity shows an error of
up to 3·10⁻⁵. This is quadrature error (kinks where h vanishes on the circle, and singularities at the boundary), not a
failure of the identity: for polynomial h it drops from 5·10⁻⁴ to 4·10⁻⁷ or less when the grid is refined.

## 5. Literature check

### 5.1 Outcome

**No printed answer to Remark 3 found, in either direction.** As an answer to Bourgain's question the theorem appears to
be new.

The lemma is not new in substance. It is a localised, quantitative form of the classical fact that a nonnegative function
with integrable conjugate function lies in L log L. A citable statement is Theorem 2 of E. M. Stein, "Note on the class
L log L", Studia Math. 32 (1969), 305-310, where the one-dimensional case is described as known earlier. A specialist may
call the answer easy. I still found nobody who wrote it down.

### 5.2 What was looked at

- **Papers citing the Studia paper**: 58 in OpenAlex and 63 in Semantic Scholar (titles, and quoted contexts where given).
  None is about Theorem 3 or its constant.
- **Recent work**: 24 arXiv searches on 22 Dec 2026 gave nothing relevant. The project's own sweep (`lit/L15.md`, new arXiv
  mathematics from Nov 2026 to 18 Dec, and the sites Hexagon and Palomar) found nothing either.
- **Bourgain**:
  - Acta Math. 152 (1984), 1-48 (sections 1, 3.2, 4 and 6 read). Lemma 1.4 and Proposition 1.7 use pairs like φ_m, ψ_m,
    but on sets of geometrically decreasing measure and with L² bounds on 1 − ψ. Corollary 3.8 bounds only Σ|φ_k|
  - Trans. AMS 286 (1984), 313-337, "Bilinear forms on H^∞ ..." (keyword search; Lemmas 1.3, 3.7 and 3.8 read: the same
    two kinds of statement)
  - Trans. AMS 278 (1983), "Embedding L¹ in L¹/H¹" (keyword search, Lemma 1 read)
  - Sém. Anal. Fonct. École Polytechnique 1980-81, exp. III (relevant sections read)
  - Proc. ICM Warszawa 1983, 945-951 (read in full)
- **Surveys**:
  - M. Déchamps-Gondim, Sém. Bourbaki 623, Astérisque 121-122 (1985), 171-195 (states the theorem as 1.14, says nothing
    on α(n))
  - S. V. Kislyakov, "Absolutely summing operators on the disc algebra", Algebra i Analiz 3:4 (1991), 1-77
  - T. Gamelin and S. Kislyakov, "Uniform algebras as Banach spaces", and S. Kislyakov, "Banach spaces and classical
    harmonic analysis", both in Handbook of the Geometry of Banach Spaces I (2001), read as ESI preprints 710 and 711
  - M. González and T. Kania, "Grothendieck spaces: the landscape and perspectives", arXiv:2102.03838
- **Papers that rework the argument**: M. Contreras and S. Díaz, Michigan Math. J. 46 (1999) (they keep β(n) as it is);
  C. Finet, Acta Sci. Math. (Szeged) 52 (1988); Y. Ueda, arXiv:0802.3449 and 1002.3672; S. Saccone, Studia Math. 114 (1995).
- **Analytic partitions and decompositions of unity**: P. F. X. Müller, "Jean Bourgain's analytic partition of unity via
  holomorphic martingales", Pacific J. Math. 169 (1995), 161-171 (arXiv:math/9204216, read); S. Kislyakov, "Bourgain's
  analytic projection revisited", Proc. AMS 126 (1998), 3307-3314 (introduction read); and Kislyakov's survey. These are
  functions with sum equal or close to 1, subordinate to a weight. That is a different object, and Σ|1 − ψ_m| does not occur.
- **Quantitative Grothendieck property**: H. Bendová, arXiv:1309.4684, and J. Lechner, arXiv:1511.02202 (keyword search:
  H^∞ is mentioned only as an example).
- **Seen only as abstracts or reviews, on other topics**: Bourgain, "On the similarity problem ...", Israel J. Math. 54
  (1986); "Homogeneous polynomials on the ball ...", Israel J. Math. 68 (1989); "Some consequences of Pisier's approach to
  interpolation", Israel J. Math. 77 (1992).

### 5.3 What could not be read

An existing remark could be hiding here. No access barrier was worked around.

- **P. Wojtaszczyk, *Banach Spaces for Analysts*** (chapters III.D, III.E, III.I were on my list). The Internet Archive copy
  is restricted and the publisher's copy is paid. A review says that its section notes contain further theorems and open
  questions, so this is the first place to look.
- **J. Bourgain, "Propriété de Grothendieck de H^∞"**, Publ. Math. Univ. Paris VII 16 (1983), 19-27. Not online.
- J. Bourgain, "A theorem on interpolating sequences", Simon Stevin 57 (1983), 145-155. No public copy found. The Acta
  paper (p. 36) calls it a slightly weaker version of its Corollary 3.8, so an answer there is unlikely.
- J. Bourgain, "New Banach space properties of the disc algebra and H^∞", Lecture Notes in Math. (1983), 8-13,
  doi:10.1007/BFb0061885 (paid). The Acta paper (p. 6) calls it a summary.
- F. Lancien, Houston J. Math. 20 (1994), 47-61 (access refused).
- Not looked up: Bourgain's C. R. notes of 1980-81, which are earlier than the Studia paper.
- *Linear and Complex Analysis Problem Book*, first edition and Book 3 (restricted).
- MathSciNet (subscription) and zbMATH (access refused) reviews of the Studia paper.

## 6. Verdict

### 6.1 Verdict

**VALID.** The proof is complete and correct, and it answers the question of Remark 3 as asked, in the negative.

### 6.2 Optional clarifications to CONSTRUCTOR.md

None of these is needed for correctness.

1. Section 2: say that δ₁ is fixed independently of n, as in Theorem 3, and that the excluded constant may depend on δ
   and δ₁.
2. Section 5: write Bourgain's bound as "n(log n)^{−1/2+ε} for every ε > 0, asserted in Remark 3". The δ in that exponent
   is an arbitrary small number (see also the remark on p. 207), not the δ of Theorem 3.
3. Section 5: add that β(n) of Proposition 1 is not addressed.
4. Section 1: justify "(probability)" by Lemma 4, p. 198.
5. Section 3: say that for n ⩽ 4 the lemma is true but empty.
6. Cite the classical L log L theorem (section 5.1) next to the lemma.

### 6.3 Correction elsewhere in the project

`source/catalog/zb_pre1988.md`, entry ZA-020, context note:

- It says Σ_m|1 − φ_m| ⩽ α(n). The scan has Σ|1 − **ψ_m**| ⩽ α(n).
- It calls the last condition hard to read. It is (iv) ⟨f_m, φ_m⟩ = δ₁ for each m.
- It wonders whether Acta Theorem 4.1 answers the question. It does not (section 3.3).

The sheet `problem.tex` does not contain the first two errors, and what it says about Acta Theorem 4.1 is right.

### 6.4 Suggested status

"Answered in the negative: α(n) ⩾ c·δ₁·log n. The order of growth of the best α(n) remains open." Before anything is
published, a human should check Wojtaszczyk's section notes and the MathSciNet review of the Studia paper.
