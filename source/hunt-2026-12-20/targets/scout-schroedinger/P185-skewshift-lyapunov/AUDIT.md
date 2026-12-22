# AUDIT of P185: skew shift, zero-energy Lyapunov exponent near rational frequencies

Auditor: Cursor agent (AI), 22 December 2026. The claim (`CONSTRUCTOR.md`) and this audit are both AI-generated. No human has checked either of them.

## 0. Result

| Part | Verdict |
|---|---|
| Theorem A | VALID WITH MINOR FIXES |
| Theorem B | VALID WITH MINOR FIXES |
| Theorem C | VALID |
| Corollary D | VALID (the text of Section 5 of the claim needs additions, see Section 8 below) |

Suggested status of the problem: **unchanged (OPEN)**.

I checked every step and found no error in the proofs. The three most serious issues are these.

1. **The question of the sheet is not answered.** No positive lower bound and no localization is proved for any frequency, coupling or energy. The result is a remark about uniformity in ω at the single energy E = 0.
2. **The novelty statement is wrong for Theorem A.** For the cosine, Theorem A is largely contained in published theorems that the claim does not cite: R. Han, W. Schlag, Adv. Math. 490 (2026), 110832, Theorem 1.7 (q ≥ 3 odd), and J. Bourgain, S. Jitomirskaya, J. Stat. Phys. 108 (2002), Corollary 2 (q = 1). Theorem B then follows from semicontinuity. I did not find Theorem B itself in the literature. The claim and the sheet also do not mention Bourgain's positive result for small λ and ω → 0 at most energies (Lecture Notes in Math. 1745 (2000), Proposition 5).
3. **The statement about H. Krüger's preprint arXiv:1206.1362 is correct, but its exact scope must be given.** The claim proves that Theorem 1.1 and Corollary 2.3 there fail for r = 2, 0 < g ≤ 1 and all sufficiently small Diophantine ω. It does not prove that they fail at a given frequency or for r ≥ 3. For the golden mean, r = 2 and g = 0.5, 0.8, 1, 2 a deterministic computer bound of this audit shows that they fail (Section 4.2 h). For Theorem 1.1 with r = 3 I have statistical evidence only. The sheet lists this preprint as evidence, and that entry has to be corrected.

## 1. Claim as stated

Setting: T_ω(x,y) = (x+y, y+ω) on the torus, Hψ(j) = ψ(j+1) + ψ(j−1) + λ f(T_ω^j(x,y)) ψ(j), energy E = 0. The function f is continuous and analytic in x in a strip |Im x| ≤ h, |f| ≤ K there, and f(x+1/2, y) = −f(x,y). L_ω(λ) is the Lyapunov exponent at E = 0, averaged over (x,y). The model of the sheet is f = 2 cos 2πx.

* **Theorem A.** If ω = p/q in lowest terms, q odd, |λ| < λ_0(q) = 2πh/(qK), then L_{p/q}(λ) = 0. For f = 2 cos 2πx one can take λ_0(q) = 0.33/q. If q = 1 and f = 2c(y) cos 2π(x+θ(y)) with |c| ≤ 1, then L_0(λ) = 0 for |λ| ≤ 1.
* **Theorem B.** (i) For these q and λ, L_ω(λ) → 0 as ω → p/q. For the cosine, L_ω(λ) → 0 as ω → 0 for every 0 < λ ≤ 1. So the infimum of L_ω(λ) over irrational ω, and over Diophantine ω, is 0. (ii) For every function F > 0 on (0,1) there is a dense G_δ set of irrational ω with liminf_{λ→0+} L_ω(λ)/F(λ) = 0.
* **Theorem C.** For irrational ω and every λ, E = 0 is in the spectrum.
* **Corollary D.** For r = 2 and 0 < g ≤ 1, Theorem 1.1 and Corollary 2.3 of arXiv:1206.1362 are false for all sufficiently small Diophantine ω.

The claim says explicitly that the conjecture L > 0 is not decided.

## 2. Does it answer the sheet's question?

No.

| The sheet | The claim |
|---|---|
| Question: "Skew-shift Schrödinger operators: positive Lyapunov exponent and Anderson localization at small (all) coupling" | No case of positivity and no case of localization is proved. |
| DCDS: "there is typically AL for any λ > 0 (also if λ is small)" | Nothing about localization. "Typically" is not addressed: the set in Theorem B(ii) is large in the sense of Baire, its measure is unknown. |
| arXiv:1904.08871, Conjecture 1: "Let ω be irrational. For every λ>0 and every E∈ℝ, it holds that L(λ,E)>0." | "L_ω(λ) → 0 as ω → p/q" (E = 0, q odd, λ small). This is compatible with the conjecture. |

Bourgain's own later version is in his book (*Green's function estimates for lattice Schrödinger operators and applications*, Annals of Math. Studies 158, end of Chapter 15; read in an online text copy that loses the sign ≠): "(we assume ω diophantine and make statements x a.e.)", "(i) If λ ≠ 0, then L(E) > 0 for all energies". Theorem B(ii) gives no Diophantine ω, so it does not touch this version. Theorem B(i) only excludes one bound for all Diophantine ω at once.

**What a careful reader may conclude (E = 0, cosine, 0 < λ ≤ 1)**

* There is no c(λ) > 0 with L_ω(λ) ≥ c(λ) for all irrational ω, or for all Diophantine ω.
* The law L_ω(λ) ~ cλ² (Figotin-Pastur) cannot hold for every irrational ω, whether or not the conjecture is true.
* A quantitative proof of positivity at E = 0 must use some information about ω.

**What cannot be concluded**

* That L_ω(λ) = 0 for some irrational ω and λ > 0.
* That a lower bound c(λ,ω) > 0, for example through a Diophantine constant, does not exist.
* That the law cλ² fails for almost every ω, or for one Diophantine ω.
* Anything for E ≠ 0. There the method only bounds the limit ω → 0 by the average over y of the almost Mathieu exponents. This average is positive when E is in an open gap for a set of y of positive measure. In fact Bourgain proved positivity for small λ, |ω| < ε(λ) and most energies in [−2,2] (Lecture Notes in Math. 1745, Proposition 5; see Section 5). So for ω → 0 the energy E = 0 is exceptional.
* Anything about localization.

So this is a correct negative remark about uniformity, not partial progress towards positivity.

## 3. Step-by-step check

1. **Formula (1), lim = inf, for every real ω. OK.** log||M_n|| ≥ 0 and bounded, T_ω preserves Lebesgue measure, so the averages are subadditive. For irrational ω, T_ω is ergodic and L_ω is the usual exponent.
2. **Identity (2), A(Sz) = −D A(z) D. OK.**
3. **Lift G_z and (3), G_{Sz}(t) = 1 − G_z(−t). OK.** D acts by t → −t, the factor −1 acts trivially, both sides are lifts of one map, continuous in τ, and at τ = 0 both are t + 1/2.
4. **(4), G^{(n)}_{Sz}(t) = n − G^{(n)}_z(−t). OK** by induction, using G(t+1) = G(t)+1.
5. **Lemma 1(a). OK.** "q odd" is used twice.
   * It makes C(q,2)p/q an integer, so that T^q(x,y) = (x+qy, y). This is not essential: for even q one gets an extra shift by 1/2.
   * It makes 2m = q impossible. This is essential: for even q the obstruction disappears.

   For q = 2 the conclusion of Theorem A is false. Second-order perturbation theory (my computation) gives L_{1/2}(y) ≈ λ²/(2|cos 2πy|) for irrational y and small λ, and high precision confirms it (Section 4.2 e). So E = 0 lies in a gap there.
6. **Lemma 1(b). OK.** The homotopy τ → 0 gives [u∘T] = [u], and (k,l) → (k,k+l) forces k = 0. Then 2(lω+m) = 1 is impossible for irrational ω.
7. **Avila's theorems. OK.** Read in the journal version, Acta Math. 215 (2015), Section 2.1, pp. 11-13: Theorem 5, "The acceleration of an SL(2,C) cocycle with irrational frequency is always an integer"; Definition 3 (regular: L(α,A_ε) affine near ε = 0); Remark 4 (for SL(2,R) values L(α,A_ε) is even in ε, ω(α,A) ≥ 0, and for irrational α regular if and only if ω(α,A) = 0); Theorem 6 (if L(α,A) > 0: regular if and only if uniformly hyperbolic). The claim says "Section 1.3", which is the arXiv numbering.
8. **They apply to (β,B), β = qy, B = M_q(·,y). OK.** β is irrational because y is. B is real analytic in x, 1-periodic, SL(2,R)-valued. Evenness holds because B(x−iε) is the complex conjugate of B(x+iε). For a uniformly hyperbolic cocycle the unstable direction is unique and continuous, so it is invariant under complex conjugation, that is, real. This gives exactly the section u that Lemma 1(a) excludes.
9. **Estimate (5) and λ_0(q). OK.** Im x_j does not depend on j, so each factor has norm ≤ 1+|λ|K. If the acceleration were ≥ 1, convexity would give L(β,B_h) ≥ 2πh > q|λ|K, against (5). For the cosine, max t/(2cosh t) = 0.33137 > 0.33.
10. **Case q = 1 with c(y). OK.** L + 2πε ≤ log(1+2μ cosh 2πε) for all ε ≥ 0 gives L ≤ log μ ≤ 0 as ε → ∞. For general μ the same argument gives L ≤ max(0, log μ); I use this in Section 6.
11. **From fixed y to the average. OK** by dominated convergence (rational y have measure 0).
12. **Theorem B(i). OK.** For fixed n the average of log||M_n|| is continuous in (ω,λ), so L is jointly upper semicontinuous on ℝ².
13. **Theorem B(ii). OK.** For each fixed λ the set {ω : L_ω(λ) < F(λ)/k} is open, so U_k is open. It contains all p/q with q odd, which are dense. No regularity of F is needed.
14. **Diophantine ω. OK.** They are dense; almost every ω satisfies κ = inf q²||qω|| > 0 (Borel-Cantelli). The constant κ tends to 0 along these sequences, so bounds through κ are not excluded.
15. **Theorem C. OK.** The spectrum does not depend on z because T_ω is minimal. The Combes-Thomas bound is uniform in z because it depends only on dist(0,Σ). z → R_z(n,m) is continuous by the resolvent identity. dim E^s ≤ 1 by the Wronskian, and w_1(z) = 0 implies w_2(z) ≠ 0, so E^s(z) is a continuous invariant line. Lemma 1(b) excludes it.
16. **Corollary D. OK.** See Section 6.
17. **Remark 4 in Section 4 of the claim: too strong.** "Must depend on arithmetic properties of omega" is not proved. For fixed λ only a dependence on the distance of ω to 0 and to finitely many p/q (q odd, q < 0.33/λ) is proved.

## 4. Computations

### 4.1 Rerun

All four scripts were rerun on one core. The outputs are identical to the recorded files (for `highprec_check` up to running times). Note: the repository ignores `*.out`, so the recorded outputs will not be committed unless they are renamed or forced.

### 4.2 Own checks

Code in `audit/`, independent of the constructor's; φ = (√5−1)/2.

**(a) Signs** (`lemma1_check`). (2), (3), (4) hold with errors below 5·10⁻¹⁴ for three functions f. The rotation number of the q-step cocycle is q/2 for p/q = 0, 1/3, 2/5, 1/2, 1/4.

**(b) Where the preprint goes wrong** (`extra_check`; double precision, n = 200000, r = 2, E = 0). Growth rate of solutions for the matrix −L\*−M of the preprint and for its real part, which is the Schrödinger operator. Standard errors are at most 0.0002.

| g | ω | −L\*−M | real part | ½log(1+g²) | ¼log(1+g²) |
|---|---|---|---|---|---|
| 0.3 | φ | 0.0431 | 0.0095 | 0.0431 | 0.0215 |
| 0.5 | φ | 0.1116 | 0.0267 | 0.1116 | 0.0558 |
| 1 | φ | 0.3466 | 0.1178 | 0.3466 | 0.1733 |
| 1 | 1/(1000+φ) | 0.3466 | 0.0306 | 0.3466 | 0.1733 |

The value in Corollary 2.3 is the exponent of the complex matrix, not of the Schrödinger operator.

**(c) Arbitrary precision** (`hp_check`, gmpy2, 1790 to 5170 bits, n = 4000, 100 starting points). The number of bits exceeds n·arcsinh(g)/log 2 + 80, so rounding plays no role. Growth rate on [n/2, n] ± standard error:

| g | ω = φ | ω = 1/(50+φ) | ω = 1/(1000+φ) | Thm 1.1: L ≥ | Cor. 2.3: L = |
|---|---|---|---|---|---|
| 0.3 | 0.0098 ± 0.0002 | 0.0101 ± 0.0002 | 0.0056 ± 0.0002 | 0.0215 | 0.0431 |
| 0.5 | 0.0267 ± 0.0004 | 0.0261 ± 0.0004 | 0.0093 ± 0.0003 | 0.0558 | 0.1116 |
| 0.8 | 0.0751 ± 0.0005 | 0.0559 ± 0.0006 | 0.0183 ± 0.0006 | 0.1237 | 0.2473 |
| 1.0 | 0.1175 ± 0.0005 | 0.0868 ± 0.0007 | 0.0311 ± 0.0006 | 0.1733 | 0.3466 |

These agree with the constructor's numbers.

**(d) Upper bounds with error control** (`own_bounds`). L ≤ (1/n)E log||M_n|| for every n. The mean is estimated from 3 to 8 million samples with Hoeffding's inequality (failure probability 10⁻⁹ per entry) and a bound for the rounding error of every sample. This is a statistical bound with a pseudo-random generator, not a proof; for a deterministic bound see (h).

| g | n | r=2, ω=φ | r=2, ω=1/(1000+φ) | r=3, ω=φ | r=3, ω=0 | all r ≥ n+1, all ω | ¼log(1+g²) |
|---|---|---|---|---|---|---|---|
| 0.3 | 400 | 0.0126 | 0.0077 | 0.0151 | 0.0127 | 0.0140 | 0.0215 |
| 0.5 | 200 | 0.0328 | 0.0265 | 0.0430 | 0.0343 | 0.0400 | 0.0558 |
| 0.8 | 120 | 0.0899 | 0.0426 | 0.1204 | 0.0932 | 0.1114 | 0.1237 |
| 1.0 | 80 | 0.1348 | 0.0584 | 0.1688 | 0.1341 | 0.1620 | 0.1733 |
| 2.0 | 40 | 0.3946 | 0.4384 | 0.4946 | 0.4369 | 0.4809 | 0.4024 |

The column "all r ≥ n+1" uses independent phases, because n+1 consecutive phases of the skew shift on 𝕋^r are independent and uniform when r ≥ n+1. The inequality of Theorem 1.1 is violated in every entry with g ≤ 1 and for g = 2, r = 2, ω = φ.

**(e) Theorem A at p/q = 1/3**, λ = 0.11 < 0.1104…, 3256 to 9594 bits, f = 2cos 2πx:

* y = √2−1 and y = φ: (1/n)log||M_n|| = 10⁻⁵ and 6·10⁻⁶ at n = 20000. The products stay bounded, with max log||M_m|| = 0.68 and 0.21.
* y = 1/6+√2/2000 (close to a resonance): 0.0136, 0.0045, 0.0003 at n = 1000, 5000, 20000.
* y = 1/6+√2/20000: 0.0315, 0.0385, 0.0109, 0.0020 at n = 1000, 5000, 20000, 60000.

All four are consistent with exponent 0. For q = 2, λ = 0.05 and 0.1, y = √2−1 and φ, the exponent agrees with λ²/(2|cos 2πy|) to three digits (for example 0.005828 against 0.005826).

**(f) Theorem B(i), cosine, λ = 0.1**, 2969 bits, n = 20000: L ≈ 0.0033 at ω = φ, then 0.0034, 0.0015, 0.0009 at ω = 1/3 + φ/100, 1/3 + φ/1000, 1/3 + φ/10000 (standard errors ± 0.0001). The decay is slow. Near 1/2 there is no decay: 0.0115 and 0.0114 (± 0.0002) at 1/2 + φ/1000 and 1/2 + φ/10000.

**(g) Benchmark.** f = 2cos 2πx, λ = 1/2, golden mean, E = 0: my code gives 0.08071 ± 0.00007, Kielstra-Lemm give 0.08071; high precision gives 0.0802 ± 0.0004. So the constructor's warning about double precision applies where the true exponent is 0 or very small. It is no objection to published values such as this one.

**(h) A deterministic bound at the golden mean** (`cell_bound.c`, output `cell_bound.txt`; my addition). L ≤ (1/n)∬log||M_n|| for every n. The torus is divided into 8 to 18 million cells. On each cell, and for all ω with |ω−φ| ≤ δ, log||M_n|| is bounded from the matrix products at the centre by a perturbation inequality. No random numbers are used, and the rounding errors are bounded in the program.

| g | n | δ | L ≤ | ¼log(1+g²) | ½log(1+g²) |
|---|---|---|---|---|---|
| 0.5 | 80 | 10⁻⁸ | 0.0524 | 0.0558 | 0.1116 |
| 0.8 | 50 | 10⁻⁷ | 0.1108 | 0.1237 | 0.2473 |
| 1 | 40 | 10⁻⁷ | 0.1575 | 0.1733 | 0.3466 |
| 2 | 30 | 10⁻⁷ | 0.3823 | 0.4024 | 0.8047 |

The golden mean satisfies the condition of the preprint (κ = (3−√5)/2). So for r = 2 and these g, Theorem 1.1 and Corollary 2.3 fail at the golden mean and at all Diophantine ω within δ of it. This is a computer-assisted proof if the program is correct. I tested it at 2400 random points against 60-digit arithmetic (`cell_bound_test`: no violation) and compared the averages with Monte Carlo (`cell_bound_mc`). Nobody else has checked it, and it is not formally verified.

## 5. Literature check

| Source (how read) | What it proves | Relation to the claim |
|---|---|---|
| R. Han, W. Schlag, *Non-perturbative localization for quasi-periodic Jacobi block matrices*, Adv. Math. 490 (2026), 110832, arXiv:2309.03423, Theorem 1.7 (arXiv version 1 read, journal version not opened) | "For any reduced rational p/q, q≥3, there exists λ_0=λ_0(p/q)>0 such that the skew-shift operator [potential 2λcos(2π(x+ny+n(n−1)p/q))] has zero Lyapunov exponent for every y∈DC, […] on the spectrum for 0<\|λ\|<λ_0." The exponent is averaged in x. | Their p/q is ω = 2p/q here, so every ω with odd denominator ≥ 3 is covered. E = 0 is in the spectrum for irrational y (otherwise uniform hyperbolicity, against Lemma 1(a)). So for the cosine, almost every y and a non-explicit λ_0, Theorem A is contained in it. New in the claim: λ_0(q) = 0.33/q, all irrational y, general f, a short proof, and the step to irrational ω. **Not cited in the claim or on the sheet.** |
| J. Bourgain, S. Jitomirskaya, J. Stat. Phys. 108 (2002), 1203-1218, Corollary 2 (text read) | For the almost Mathieu operator with potential λcos 2π(x+nω): "L(E) = max(0, log \|λ\|/2) for all E∈σ(H), all λ and all irrational ω." | With E = 0 in the spectrum (stated in Han-Lemm-Schlag, arXiv:1807.00233, introduction) this is the case q = 1, and it proves Corollary D without Avila's theorems. Not cited. |
| J. Bourgain, *Positive Lyapounov exponents for most energies*, Lecture Notes in Math. 1745 (2000), 37-66, Proposition 5 (abstract read on the publisher's page; also quoted, together with a later paper, as Theorem 2.6 in Krüger, arXiv:0905.1791, and cited for small coupling by Damanik-Strungaru, arXiv:2608.28917) | Skew shift with cosine potential: the exponent "is strictly positive for E∈E_λ⊂[−2,2]", where the measure of [−2,2]∖E_λ tends to 0 as λ → 0, "provided we assume […] that \|ω\| < ε(λ)". The method is "a local approximation […] by the almost Mathieu model" and needs that the average of the almost Mathieu exponents over the frequency is positive. | Positive counterpart of Theorem B(i) for ω → 0, with the same approximation. At E = 0 and small λ this average is 0, so the method does not give E = 0. No conflict. **Not cited in the claim or on the sheet.** |
| R. Han, M. Lemm, W. Schlag, J. Spectr. Theory 10 (2020), 1139-1172, arXiv:1807.00233 (TeX read) | Lower bounds for second-order coefficients of an *upper* bound for L at E = 0; Conjecture 1.1. | No conflict. "The Figotin-Pastur asymptotics are expected to hold if Conjecture 1.1 is true" is an expectation, and the paper does not say for which ω. Theorem B(ii) excludes "every irrational ω". |
| R. Han, M. Lemm, W. Schlag, Ergodic Theory Dynam. Systems 40 (2020), 2788-2853; P. M. Kielstra, M. Lemm, Commun. Math. Sci. 18 (2020), 1305-1314 (both read) | Positivity for the golden mean, conditional on finite-scale conditions. | No statement about uniformity in ω. |
| H. Krüger, *Probabilistic averages of Jacobi operators*, Commun. Math. Phys. 295 (2010), 853-875, Corollary 5.2 (text read) | For potentials f(n^ρ), ρ not an integer, L(E) is, for almost every E, an average of exponents of simpler operators. | For 1 < ρ < 2 this is the same average over y as in the limit ω → 0. |
| D. J. Thouless, Phys. Rev. Lett. 61 (1988), 2141 (abstract read); N. Brenner, S. Fishman, Nonlinearity 5 (1992), 211-235 (text read) | Physics. For cos(παn^ν), 1 < ν < 2: "an extended state is found at E = 0", explained by a slowly varying period. Thouless also discusses rounding errors. | Same mechanism as ω → 0. Predecessors of Theorem B(i) and of the numerical warning. Not cited. |
| D. Damanik, J. Fillman, Z. Zhang, J. Spectr. Theory 13 (2023), 297-318, Corollary 1.4 (TeX read) | For the skew shift with irrational α, k(E)∈ℤα+ℤ in gaps. | Gives Theorem C for the cosine, as the claim says. |

I found no paper that states Theorem B. It takes a few lines from the first two rows and semicontinuity, so a specialist may regard it as known.

**Consistency with the positive results on the sheet.** I found no contradiction except with arXiv:1206.1362.

* Large coupling (Herman; Bourgain-Goldstein-Schlag; Tao; Wang-Peng-Piao): needs λ > 1 or λ large. Theorem B(i) for the cosine needs λ ≤ 1.
* Bourgain, J. Anal. Math. 87 (2002): a set of ω of positive measure, and energies in a set of positive measure. E = 0 is not singled out.
* Krüger, J. Anal. Math. 115 (2011), Theorem 3.14: energies in [−2+δ,−δ]∪[δ,2−δ], so E = 0 is excluded.
* Han-Lemm-Schlag 2020 (Ergodic Theory Dynam. Systems): golden mean, conditional.
* Shi-Wen, arXiv:2611.18320: tangent potential, which does not satisfy the hypothesis on f.

## 6. The preprint arXiv:1206.1362

H. Krüger, *An explicit skew-shift Schrödinger operator with positive Lyapunov exponent at small coupling*, 6 June 2012. There is only version 1 (version 2 gives "not found"), with no comment, journal reference or withdrawal. TeX source and PDF read.

### 6.1 Quotations (word for word; TeX commands written as symbols, equation numbers from the PDF)

> (1.1) L_g(E) = lim_{N→∞} 𝔼( (1/N) log || ∏_{n=N}^{1} ( E − gV_ω(n), −1 ; 1, 0 ) || ), "H_{g;ω} = Δ + gV_ω"

> "Lyapunov exponent is positive when ω is Diophantine, i.e. (1.3) κ = inf_{ℤ∋q≥1} q²||qα|| > 0 where ||x|| = dist(x,ℤ)" [α is a misprint for ω]

> (1.4) "V_{g;x}(n) = g·f(T_ω^n x), where g > 0 is a coupling constant, x∈𝕋^r, f:𝕋^r→ℝ, and T_ω:𝕋^r→𝕋^r is the skew-shift given by" (1.5) (T_ω x)_ℓ = x_1 + ω, ℓ = 1; x_ℓ + x_{ℓ−1}, 2 ≤ ℓ ≤ r.

> **Theorem 1.1.** "Let r ≥ 2, ω Diophantine, i.e. obeying (1.3), g > 0, and (1.6) f(x) = cos(2πx_r) − cos(2π(x_r+x_{r−1})). Then there exists ε = ε(κ,g) > 0 such that the Lyapunov exponent L_g(E) corresponding to (1.4) satisfies (1.7) L_g(E) ≥ ¼ log(1+g²) for |E| ≤ ε. Furthermore, 0 is contained in the spectrum of the operator."

> **Corollary 2.3.** "Let H_{g;x} be the Schrödinger operator with potential as above. Then 0 is in the spectrum and the Lyapunov exponent is given by (2.9) L_g(0) = ½ log(1+g²)."

> Proof of Corollary 2.3: "We first note that −(1/√(1−|λ|²)) (−L\*_x − M_x) = Δ + V, where V is given by (1.4) and f(x) = Re(e^{2πi(T_ω^{−1}x)_r} − e^{2πi(x)_r}) = cos(2π(T_ω^{−1}x)_r) − cos(2πx_r), g = λ/√(1−|λ|²). […] for almost every x∈𝕋^r there exists ψ such that (−L\*_x − M_x)ψ = 0 and (1/2n) log(|ψ(n)|²+|ψ(n+1)|²) → ½ log(1−|λ|²). As ψ also solves H_{g;x}ψ = 0, the claim follows."

> (2.4), for A = zL\* − M: "A_{j,j} = zα_j + α_{j−1}, j even; −z ᾱ_{j−1} − ᾱ_j, j odd", off-diagonal entries zρ_j (j even), −ρ_j (j odd).

> Proof of Theorem 3.1: "By construction, we have as in Corollary 2.3 that H_{g;x} = (1/√(1−λ²)) Re(−L_x − M_x). So the result follows."

### 6.2 Same normalization?

Yes. The transfer matrix in (1.1) at E = 0 is the matrix of the claim with λf replaced by gf. The skew shift, the average over the torus and the function f are the same. In Corollary 2.3 the potential is shifted by one site, which does not change the exponent. The Diophantine condition holds for almost every ω. The range is g > 0 without restriction, and E = 0 always satisfies |E| ≤ ε. So no choice of ε(κ,g) avoids the contradiction.

### 6.3 Is the contradiction real?

Yes, for r = 2.

* **Proved (Corollary D).** For every 0 < g ≤ 1 there is δ(g) > 0 such that L_g(0) < ¼log(1+g²) for all ω with 0 < |ω| < δ(g). Almost every such ω satisfies (1.3). There (1.7) and (2.9) are false. δ(g) is not explicit.
* **The same argument gives more (my addition).** For r = 2 and every g > 0, limsup_{ω→0} L_g(0) ≤ J(g) := ∫_0^1 log⁺(g|sin πy|) dy ≤ log((1+√(1+g²))/2) < ½log(1+g²). So (2.9) fails for every g > 0 when ω ≠ 0 is small. Numerically J(g) < ¼log(1+g²) for g < 2.62, so (1.7) fails for these g and small Diophantine ω.
* **Large g (my addition).** log||A_j|| = arcsinh(|V_j|/2) and |V_j|/2 = g|sin πs sin πt| with s, t independent and uniform. By Jensen, L_g(0) ≤ arcsinh(4g/π²) for every ω and every r ≥ 2. This is below ½log(1+g²) for g > 1.385, so (2.9) fails there for every ω and every r ≥ 2.

* **Golden mean (my addition, computer-assisted).** For g = 0.5, 0.8, 1, 2 both (1.7) and (2.9) fail at ω = φ (Section 4.2 h). For g = 1: L ≤ 0.1575, against L ≥ 0.1733 in (1.7) and L = 0.3466 in (2.9).

### 6.4 The gap in the proof

The gap is real. For z = −1, (2.4) gives A_{j,j} = α_{j−1} − α_j (j even) and its complex conjugate (j odd), with α_j = λe^{2πi(T_ω^j x)_r}. I confirmed (2.4) by building the matrices. These entries are not real, so −(1−|λ|²)^{−1/2}(−L\*−M) is not Δ + V with real V; it has an additional imaginary diagonal part. The solution ψ of (−L\*−M)ψ = 0 therefore need not solve H_{g;x}ψ = 0, and the last step of the proof fails. Section 4.2(b) shows the effect.

The proof of Theorem 3.1 passes to the real part in the same way. Theorem 3.1 is used for Theorem 3.2 and for the closing remark of Section 3 of the preprint (localization near E = 0 for r = 2). So these are not proved either.

### 6.5 What remains true

* "0 is contained in the spectrum" is true for every r ≥ 2, g > 0 and irrational ω. The claim proves it for r = 2; the same argument works on 𝕋^r (the homotopy class must satisfy k_2 = … = k_r = 0, and 2(k_1ω+m) = 1 is impossible).
* (1.7) is true for g ≥ 4.12 (exactly: g² ≥ 8+√80), for all ω, all E and all r ≥ 2, because Herman's method gives L_g(E) ≥ log(g/2).
* The formula for the CMV exponent (Theorem 2.2 there) is not affected by this objection. I did not check its proof; my numbers agree with it.

### 6.6 What is not decided

* Whether (1.7) fails for r ≥ 3. Section 4.2(d) indicates that it does, for r = 3 at the golden mean and for r ≥ n+1 at every ω, with g = 0.3, 0.5, 0.8, 1. This is numerical evidence, not a proof.
* Whether (1.7) fails for r = 2 at Diophantine ω that are neither small nor close to the golden mean, and at the golden mean for other g than in the table of Section 4.2(h).
* Whether L_g(0) > 0 for this potential at a given Diophantine ω.

### 6.7 Later papers

I found no paper or web page that reports an error.

* D. Damanik's survey (Ergodic Theory Dynam. Systems 37 (2017), 1681-1764; arXiv:1410.2445 read, journal version not opened) states the result as Theorem 9.6, with the same hypotheses.
* Han-Lemm-Schlag (arXiv:1807.00233) call it "an unpublished preprint" that "establishes the positivity of the Lyapunov exponent for a modified skew-shift model".
* Also cited without a caveat: E. Bourgain-Chang (arXiv:1309.0560), S. Jitomirskaya, I. Kachkovskiy (arXiv:1509.02226), D. Damanik, N. Strungaru (arXiv:2608.28917, August 2026).
* H. Krüger's four later arXiv papers (1208.2674, 1304.2805, 1306.4395, 1812.02860) do not mention a correction.

## 7. Verdict

* **Theorem A: VALID WITH MINOR FIXES.** Fixes 1, 2, 3, 4.
* **Theorem B: VALID WITH MINOR FIXES.** Fixes 1, 2, 5, 6.
* **Theorem C: VALID.** Known for the cosine, as the claim says.
* **Corollary D: VALID.** The statement and the description of the gap are correct. Fixes 7 and 8 concern the surrounding text.

Everything rests on two refereed theorems of Avila, which I read but did not re-prove. Corollary D and the case ω → 0 can also be obtained from Bourgain-Jitomirskaya, Corollary 2.

## 8. Minor fixes

1. Cite Han-Schlag, Theorem 1.7 and Remark 1.8, and say what is new compared with it. Replace the sentence "no statement of Theorems A, B … found".
2. Cite Bourgain-Jitomirskaya, Corollary 2, for q = 1 and Corollary D. For ω → 0 cite Bourgain, Lecture Notes in Math. 1745, Proposition 5 (positivity for most energies), and mention Thouless and Brenner-Fishman.
3. Avila: Section 2.1, pp. 11-13 of the journal version, not Section 1.3.
4. Theorem A: replace "for every irrational y and all x-averages the exponent vanishes" by "for every irrational y the exponent averaged over x vanishes".
5. Section 4, Remark 4: replace "must depend on arithmetic properties of omega" by "must depend on ω".
6. Section 1: Han-Lemm-Schlag do not say that their expectation about cλ² is meant for every irrational ω. Say that this reading is excluded.
7. Section 5: add the exact scope (6.3 to 6.6 above), that Theorem 3.1 and the localization remark of the preprint are affected, and that the survey repeats the theorem.
8. Section 7: restrict the warning about double precision to exponents that are 0 or very small.
9. Kielstra-Lemm is published: Commun. Math. Sci. 18 (2020), 1305-1314.
10. Say in the header that the text is AI-generated. Rename the `.out` files, because the repository ignores them.

## 9. Suggested sheet text

> *Remark (22 December 2026; AI-generated proof and AI-generated audit, not refereed).* Let L_ω(λ) be the Lyapunov exponent at E = 0 of the operator with potential 2λcos 2π(n(n−1)ω/2 + ny + x), averaged over (x,y). If ω = p/q with q odd and |λ| < 0.33/q, or ω = 0 and |λ| ≤ 1, then L_ω(λ) = 0. For q ≥ 3 and small λ this is close to Theorem 1.7 of R. Han and W. Schlag (Adv. Math. 490 (2026), 110832, arXiv:2309.03423), and for ω = 0 it follows from J. Bourgain and S. Jitomirskaya (J. Stat. Phys. 108 (2002), Corollary 2). By upper semicontinuity L_ω(λ) → 0 as ω → p/q for these p/q and λ, so at E = 0 and 0 < λ ≤ 1 no positive lower bound can depend on λ alone, not even for Diophantine ω, and the law L_ω(λ) ~ cλ² fails for a dense G_δ set of ω. This does not decide the question: for every irrational ω it remains open whether L > 0 for all λ > 0 and all E, and nothing is proved here for E ≠ 0, for almost every ω, or about localization. Correction of the evidence list: Theorem 1.1 of H. Krüger, arXiv:1206.1362 (unpublished, also quoted as Theorem 9.6 in D. Damanik's survey arXiv:1410.2445), is false as stated for r = 2, 0 < g ≤ 1 and all sufficiently small Diophantine ω (and, by a computer-assisted bound in the audit, at the golden mean for g = 0.5, 0.8, 1, 2); its proof replaces a matrix with complex diagonal entries by its real part, and it should no longer be listed as a known case of positivity at small coupling. Status: OPEN, unchanged.

> *Separate addition to the evidence list (only the abstract was read).* J. Bourgain, "Positive Lyapounov exponents for most energies", Lecture Notes in Math. 1745 (2000), 37-66, Proposition 5: for the skew shift with cosine potential, small λ and |ω| < ε(λ), the Lyapunov exponent is positive for all E in a set E_λ ⊂ [−2,2] with |[−2,2]∖E_λ| → 0 as λ → 0.

## 10. Not opened or not checked

* Not opened: the journal versions of Han-Schlag and of Damanik's survey; the full texts of Bourgain, *Positive Lyapounov exponents for most energies* (Lecture Notes in Math. 1745, 37-66) and J. Anal. Math. 87 (2002) (for the second I used the quotation on the sheet); Thouless 1988 beyond the abstract; Bourgain-Goldstein-Schlag, Tao and Shi-Wen (used as described on the sheet).
* Not checked: the proofs of the cited theorems; Sections 4 to 9 of arXiv:1206.1362.
* The additions marked "my addition" in Sections 4.2(h) and 6 (including the program `cell_bound.c`) and the perturbation formula for q = 2 are AI-generated and were not checked by anybody else.
