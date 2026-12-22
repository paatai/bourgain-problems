# P191 (item "all, not most, data for equations without parameters"): hostile audit

Hostile referee, working alone, 22 December 2026. Final version, 14:10 UTC. Earlier versions: 12:49 UTC (without Theorem 4 in the verdict) and 13:31 UTC (with the full audit of Theorem 4). New in this version: Section 13 and the annex, on the final version of the paper, where Theorem 4 has the time ε^{-4-δ}. This report is AI-generated, and so is the audited text. No human has checked them.

## Verdict

| | Verdict | Audited text |
|---|---|---|
| Theorems 1, 2, 3 | **VALID WITH MINOR FIXES.** Correct as stated, no gap in the proofs. The fixes concern the text around the theorems (scope, credits, novelty), not the mathematics (Section 7) | `CONSTRUCTOR.md`, sha256 `1f92c2018b1ac981237463d8245c2a626fc469018ddd55bf4cc64eaf5f057006` (copy `audit/CONSTRUCTOR.audited.md`) |
| Theorem 4, first form (loss of the width by any fixed factor, time ε^{-C}) | **VALID.** Correct as stated, no gap in the proof, nothing to correct in it | Section 8 of `papers/p191-small-analytic-data-nls-circle.tex`, sha256 `6f04c4d31b7102ef51b0a9eefefd039fbde699f9a1cd98cbbc1844c959ba0c21` (copy `audit/paper-6f04c4d3.audited.tex`) |
| Theorem 4, final form (the same with the time ε^{-4-δ} for every δ > 0) | **VALID.** Statement and proof are right as printed (Section 13). The only new step is another order of two choices in Section 8.4. This was my own proposal (Section 10), so for this step I am not an independent auditor. The writer derived it again, and the coordinator checked it line by line | final version of the paper, sha256 `1c135cf890430ff5c3d071698ba29a7d9a9d6c3259a7aa13a493dee1867ac441` (copy `audit/paper-1c135cf8.tex`) |

The final version of the paper (13:44 UTC) contains all fixes of Section 7. I read every place that was changed after the audited version (Sections 12 and 13) and found no error. One wording in its Section 1.2 should be made more exact (Section 13.4).

**Theorem 4 was only audited.** The independent reconstruction (`BLIND.md`) covers Theorems 1 to 3. Public texts must say this. I have not read `BLIND.md`.

**The most serious points**

1. *Scope.* The result is a negative answer to one item of the sheet, for local nonlinearities with φ''(0) ≠ 0, when the solution is measured in the Gevrey or analytic norm of the datum, or (Theorem 4) in this norm with a smaller constant in the exponent. "SOLVED-CLAIM", "Loss of regularity does not help" and "The exponent 4 is optimal" in the audited file say more than is proved.
2. *A known all-data theorem was missing.* D. Bambusi (Math. Z. 230 (1999), Corollary 1.4) proves stability for **all** small data in spaces of entire functions, for the same equation without parameters, over times longer than every power of 1/ε. The actions are measured in an H^1-type norm. The claim does not contradict it (Section 5, item 5), but the text must name it, because it shows that the answer depends on the norm.
3. *The failure was expected.* Bernier and Camps (2025) write in print that they expect the all-data statement to be false after polynomial times, and Camps (2025) that the restriction to typical data seems necessary (Section 6, item 1). So the new part is the proof (and the choice of the resonance), not the phenomenon.

The paper takes all three into account. It has also adopted my proposal for a better time in Theorem 4 (Section 10).

## 1. Claim as stated

(NLS) i u_t + u_xx = φ(|u|²)u on R/2πZ, φ real-valued and real analytic near 0, ‖u‖_{a,s,p} = ‖(e^{a|n|^s} u_n)‖_{ℓ^p}, a > 0, 0 < s ≤ 1, 1 ≤ p ≤ ∞.

- **Theorem 1.** Let φ''(0) ≠ 0. (i) For all A > 1, δ > 0 there is ε_0 > 0 such that for every 0 < ε ≤ ε_0 some trigonometric polynomial u_0 with ‖u_0‖ ≤ ε has a solution with ‖u(t)‖ ≥ Aε for some 0 < t ≤ ε^{-4-δ}. (ii) For every B there is C such that ‖u(t)‖ ≥ ε^{-B} for some t ≤ ε^{-C}. (iii) If φ'(0) = 0, the time in (i) is C ε^{-4}. (iv) (ii) remains true if u(t) is measured with the smaller width ϑa, ϑ_s < ϑ < 1 (ϑ_1 = 6/7).
- **Theorem 2.** For p = 1 (every φ) all data of norm ≤ ε ≤ ε_0 satisfy ‖u(t)‖ ≤ Aε for |t| ≤ c ε^{-4}; c and ε_0 depend only on φ and A.
- **Theorem 3.** Theorem 1 holds with odd data and with even data.
- **Theorem 4** (paper only, final form). Let φ''(0) ≠ 0. For all ϑ in (0,1), B > 0 and δ > 0 there is ε_0 > 0 such that for every 0 < ε ≤ ε_0 some trigonometric polynomial u_0 with ‖u_0‖_{a,s,p} ≤ ε has a solution with ‖u(t)‖_{ϑa,s,p} ≥ ε^{-B} for some 0 < t ≤ ε^{-4-δ}. The same with odd data and with even data. It contains Theorem 1 (i), (ii) and (iv), but not (iii). In the first form, which I audited in 6f04c4d3, the time was ε^{-C}, with C depending on ϑ and B.

## 2. Does it answer the sheet's question?

| | Sheet P191 | Claim |
|---|---|---|
| Item | "What remains": "all (not "most") data for equations without parameters" | negative answer for a class of equations and norms |
| Equations | "equations without parameters" | (NLS) with φ''(0) ≠ 0. Not covered: φ''(0) = 0 and φ not affine; nonlocal equations. The sheet's quotation comes from a paper on the Schrödinger-Poisson equation (arXiv:2310.16476), which is not covered |
| Norm | not said | Gevrey and analytic norms: the same norm at time 0 and at time t, or at time t the width ϑa with any fixed ϑ in (0,1) (Theorem 4). Not covered: a much weaker norm at time t; Sobolev norms with φ'(0) ≠ 0 |
| Time | exp(c\|log ε\|²/log\|log ε\|) | every stability time longer than ε^{-4-δ} is excluded for all data, in the same norm (Theorem 1) and with the width ϑa (Theorem 4) |
| Main question of the sheet (title "Bourgain's optimal Nekhoroshev-type stability time") | is this time optimal, and for which equations is it reached | not touched. For most data nothing changes |

**So:** the item is decided in the negative for local nonlinearities with φ''(0) ≠ 0 in the norm in which the known "most data" theorem (Liu-Xiang, Theorem 2.1) is stated, and also if the solution is measured in a narrower strip. The other items of the sheet, and the conjecture itself, are untouched.

**Is the item a real question?** Yes. The wording is that of this project (22 December 2026), but the direction is Bourgain's: "a first topic is to understand to what extent the classical Nekhoroshev long-time stability results generalize in this setting (i.e., I_n behave as slow variables). Of course, since the phase space is infinite dimensional, various topologies may be considered (possibly finer than the Hamiltonian topology H^1)" (J. Anal. Math. 80 (2000), p. 2, on the NLS with a polynomial nonlinearity; read in the publisher's free preview). The classical theorem is for all data. The paper from which the sheet takes its quotation asks for all data: J. Bernier, N. Camps, B. Grébert, Z. Wang, arXiv:2310.16476, "Related results": "Finally, we'd obviously like to obtain a result that is valid for any small initial condition and not just for almost any small initial data. In finite dimension, this is achieved by the geometric Nekhoroshev method [...] based on convexity arguments. This approach is very tempting in the case of resonant PDEs, but unfortunately the [BouKal] article is not very optimistic about its success in high dimension, let alone infinite dimension (see however [Bam99])." For their own equation the question stays open.

**P136.** The claim says rightly that it does not answer Pöschel's question (Section 5, item 6).

## 3. Step-by-step check

I derived every formula again without the text. I read the proofs of Theorems 1 to 3 five times and the proof of Theorem 4 four times. No step is marked GAP or ERROR. In items 1 to 26 the numbers in brackets are those of `CONSTRUCTOR.md`; in items 27 to 38 they are those of the paper.

**Section 1 (equation and normal form)**

1. *Local theory in ℓ^1.* OK. In the interaction picture the equation is an ODE in ℓ^1 with a right side that is bounded and Lipschitz on balls |h| ≤ r < r_*, uniformly in t, and continuous in t. "Solution" is well defined, and agrees with the smooth solution for trigonometric polynomials.
2. *(1.1)-(1.3).* OK. ω = 2(n-n_1)(n-n_3); the triples with ω = 0 give (2M-|h_n|²)h_n; the factor e^{2iλMt} cancels by gauge invariance; signs and phases are right; |P| ≤ C|h|^7. M is conserved.
3. *Invariant subspaces.* OK (multiples of k, odd, even).
4. *Lemma 1, Step 1.* OK. On kZ one has |ω| ≥ 2k², so |D| ≤ |h|³/(2k²). Term-by-term differentiation is justified. The signs in (1.8) are right. h = g - λD gives the term +λ²(2|h_n|²D_n + h_n² conj D_n) with an error O(|h|^7).
5. *The exponents.* OK. In each of the four cases the total phase is e^{iΩt}. Nine sums, each with at most one coefficient ≤ 1/(2k²) per ordered 5-tuple, give |c| ≤ 4.5 k^{-2}.
6. *Lemma 1, Step 2.* OK. Ω is an integer, so |Ω| ≥ 1; |g'| ≤ C|h|³; all replacements cost O(|h|^7).
7. *Constants.* OK. They depend only on φ, not on modes, k, K, ξ, a, s, p. Only the unweighted ℓ^1 norm enters.
8. *(1.11).* OK, sign checked.

*Free remark, not needed:* for a non-trivial resonance (no common element on the two sides) each single coefficient c is exactly 0. With A = n-n_1, B = n_1-n_2, C = n_5-n_4, D = n-n_5 (none of them is 0) one finds c = 1/(2CD) - 1/(2AD) + 1/(2AB) = Ω/(4ABCD), and Ω = 0. This is the integrability of the cubic equation. So μ_{n_1...n_5} = μ exactly for the six tuples of (C2), and k_0 = 1 is always allowed. I checked it exactly for all 4660 non-trivial resonances with modes in [-14,14] and for 8 configurations of the claim (`audit/check_integrable_sum.py`). It is also a strong test of the nine terms and signs in Lemma 1.

**Section 2 (arithmetic)**

9. *Lemma 2(a).* OK. All cases, with repetitions. The exceptional values ξ = -1, 1/4, 2/5, 3/5, 3/4, 2 are the right ones; none is ≥ 3.
10. *Lemma 2(b).* OK. Only the momentum condition is used. ξ ≥ 3 is used twice: to exclude m in position 2 or 4 (2ξ(ξ-3)+2 > 0) and in the case P ≠ Q (1-Q = 3 forces ξ = 3, P-Q = 1, then a contradiction).
11. *Configurations.* OK. With K = kq² all modes are multiples of k. (C1) and (C2) follow from Lemma 2 by homogeneity.

**Section 3 (Proposition 3)**

12. *Step 1.* OK (bootstrap in ℓ^1; closed because C τ_0 ≤ 1).
13. *Step 2.* OK. A resonant 5-tuple that ends outside X has an entry outside X by (C1). (3.2) follows from Gronwall and ρ³ ≤ η. The quantity z contains v_N itself; this is harmless.
14. *Step 3.* OK. Exactly one entry outside X is impossible for tuples that end in X, so the error is quadratic in y. (3.3), (3.4) are right. The condition η ≤ 8ρ² is used for |λ|Tη² ≤ 64|λ|τ_0.
15. *Step 4.* OK, with |θ_n| ≤ C|λ|Tη² ≤ Cτ_0.
16. *Step 5.* OK. The low modes have the common phase e^{iλρ²t}, and it cancels in v_m v_{x_1} v_{x_2} conj(v_{x_0})² (1+1-2 = 0). |θ_N| ≤ |λ|Tz² ≤ Cτ_0. The entries outside X and Y are controlled by z, the terms with two entries outside X by y². The sum of the errors is ≤ C_*τ_0η(τ_0+c_0) + C_*c_0η.
17. *Order of the choices.* OK, no circularity: C_* depends only on φ; then τ_0; then c_0 (depending on τ_0); then k_0. (5 - 1/2 - 1/4 - 1/4)|μ|τ_0η = 4|μ|τ_0η.
18. *Actions.* OK.

**Section 4 (Theorem 1)**

19. *Data and (4.1)-(4.4).* OK. ‖u_0‖_{a,s,1} ≤ 3ρE + ηw_m = ε. For the least k with aK^sγ ≥ log(1/ε) one has log(1/ε) ≤ aK^sγ ≤ log(1/ε)+C_1.
20. *(3.1).* OK: η/ρ ≤ ε/E, ρ³/η ≤ e^{C_1}ε, η/ρ² ≤ 4, and k → ∞ as ε → 0.
21. *(i)-(iv).* OK for every ε ≤ ε_0 (not only for a sequence), for all p, and for s = 1 (ξ > 3). In (iv), G_ϑ > 0 at ξ_s exactly when ϑ > ϑ_s.
22. *Remarks 4.4 (1)-(3).* OK; (1) is only indicated (fix 9). In (2) the configuration changes with ε; this is allowed because the constants of Proposition 3 do not depend on it.

**Section 5 (Theorem 2)**

23. OK. The weight is submultiplicative, w_n ≥ 1, and c = (A-1)/(2CA^5) works. Only p = 1 is treated.

**Section 6 (Theorem 3)**

24. *(6.1), Lemma 4.* OK. The argument with homogeneous polynomials that vanish on the plane x_1+x_2-2x_0 = 1 is right. The list of polynomials is finite, and the exclusion of their zero set is really needed (example: (ζ,ξ) = (1/3,13/3) violates (C1)).
25. *Configurations.* OK. x_0 < 1 < |x_2| < x_1 < m < N, so there are no coincidences. (C1) and (C2) hold for odd and for even sequences.
26. *Choice of (ζ,ξ) and end of the proof.* OK. ‖u_0‖ ≤ 6ρE+2ηw_{Km} = ε and η/ρ² ≤ 8.

*Free remark:* for s = 1 Theorem 1 holds also for the sup norm on the strip |Im x| < a, because w_N|u_N| ≤ sup ≤ ‖u‖_{a,1,1}.

**Paper, Section 8 (Theorem 4)**

27. *Chains, (8.1), (8.2).* OK. α_jβ_j = -M_{j-1}(α_j+β_j), hence M_j² = M_{j-1}²+α_j²+β_j². Link j is the resonance of item 9 with ξ = ξ_j and K = α_j+β_j > 0.
28. *Lemma 12 (linear independence).* OK. Take the largest index i with a non-zero coefficient. Since M_{i-1} ≠ 0, the poles at ξ_i = 1 and at ξ_i = 0 cannot cancel.
29. *Lemma 13 (identities).* OK. The double poles give p² = p and q² = q; the rest is 2p(A-qM_{i-1})α_i + 2q(A-pM_{i-1})β_i + A²-D = 0. All cases of (b) are treated. A label with an index above j forces i = j+1, because the positive parts of the e's have sum at most 2. The case p = q = -1 goes down one step only, because then all other e's are ≥ 0.
30. *Lemma 14 (resonances of a chain, also between different links).* OK. This is the step where an error was most likely. All choices of labels and signs are compared, also with labels from different links. The translation by ζ is harmless, because both sides of a resonance have three terms. The powers of ζ give c = ±e in (K1) and c = e in (K2); the case Σe = -2, which contains n' = -m_j, is impossible by Lemma 12. An exceptional entry in position 2 or 4 is excluded by 3(1/2+ζ)² < (1+ζ)², which is true for ζ < 0.18 (the lemma assumes ζ < 1/10). The genericity is really needed: by the constructor's own output ξ = (10/3,11/3) violates (K1), and ξ = (3,4) with ζ = 1/9, a point on the boundary of the region (8.6), violates (K2).
31. *5-tuples with two or more high entries, also from different links.* OK. They are not classified, only estimated by Cρ³y² ≤ Cρ³η². This is enough, because the sum y of **all** modes outside X stays ≤ Cη.
32. *What is taken over from Proposition 8 (Steps 1 to 3).* OK. These steps use only (C1), the conditions on ρ and η, and the numbers |X| ≤ 4J+2, |Y| ≤ 2. The condition η ≤ (4J+4)ρ² gives |λ|Tη² ≤ (4J+4)²|λ|τ_0.
33. *Equations (8.10).* OK. In the equation of V_j the cases (0) and (+) give O(ρ⁴(|V_j|+|V_{j+1}|)). Case (-) gives six 5-tuples, that is 6μ_jγ_jV_{j-1}. The phase e^{iλρ²t} of the low modes cancels in every link (1+1-2 = 0), so the cubic term does not detune any link.
34. *Errors of J steps, (8.11).* OK. By induction |V_j| ≤ C(τ_0^{min(i,j)}+c_0)η. The error at link j is C(τ_0^{j+1}+c_0)η, and the main term at the end is at least (3|μ|τ_0)^J η/J!.
35. *Order of the constants.* OK, no circularity. First J (from ϑ and s), then C_* (from φ and J), τ_0, c_0 ≪ τ_0^J, k_0. After that r (from B), the rational generic point, q, and ε_0. The constants of Proposition 15 do not depend on the point or on q.
36. *End of the proof, all ϑ in (0,1) and all s in (0,1].* OK. ξ_j = 1+rM_{j-1} gives α_j = 1/r and M_J² ≥ 1+2J/(r(1+r)), so ϑM_J^s > 1 for some J. If r decreases to 2^{1/s}, then γ = 1-2r^{-s} → 0 and G stays away from 0, so G > (B+2)γ can be reached. α_j = 1/r < 1/2 holds because r > 2^{1/s} ≥ 2; here s ≤ 1 is used. The point ξ_j(r) itself is not generic (all α_j are equal), but the conditions (8.13) are open and the generic rational points are dense.
37. *Norms, conditions and time.* OK, for every ε ≤ ε_0 and all p. ‖u_0‖_{a,s,1} ≤ ε, η/ρ ≤ ε, ρ³/η ≤ e^{C_1}ε, η/ρ² ≤ 4J+4. The mode Km_J alone gives ‖u(T)‖_{ϑa,s,p} ≥ (c_1/κ)ε^{-B-1}, and T ≤ ε^{-C}.
38. *Consequence for strips (Section 1.3).* OK, from e^{b|n|}|u_n| ≤ |u|_b ≤ Σ e^{b|n|}|u_n|.

Items 35 to 37 describe the first form of the proof (6f04c4d3). In the final form r is chosen before J. This is checked in Section 13.3.

*What I tried in order to break Theorem 4, without success:* extra resonances between different links or with -m_j; a detuning of one link by the low modes of the others; back reaction of the later links; a loss of a power of ε in one of the J steps; constants that depend on the chain and so on ε; values of ϑ near 0 and s near 0 (J becomes very large, but it is fixed before ε).

## 4. Computations

All my programs are in `audit/`. They share no code with the constructor's scripts. None of them is needed for the proofs.

**Exact checks**

| Script | What | Result |
|---|---|---|
| `check_lemma1_exact.py` | identity (1.5) at degree 3 and 5, from the PDE by convolution, exact rationals, 11 sets of modes, up to 166 output modes | 0 mismatches; largest \|c\|k² seen 3/2 (claim: ≤ 5) |
| `check_integrable_sum.py` | λ²-coefficients of all non-trivial resonances with modes in [-14,14], and of 8 configurations of the claim | all are exactly 0 |
| `check_arithmetic.py` | Lemma 2 for **all** real ξ (symbolic), Lemma 4 with all signs and labels | Lemma 2 holds for every real ξ ≥ 3 (the largest exceptional ξ is (3+√5)/2 ≈ 2.618). Lemma 4 holds; the list has 413 polynomials |
| `check_chain_independent.py` | Theorem 4: the identities behind Lemma 14 for all choices of labels and signs (J ≤ 3; J = 4 without signs), and (K1), (K2) at 15 rational points | no violation; always 6J 5-tuples "up" (case +) and 6J "down" (case -) |
| `chain_modp.c` | the same for J = 1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20 at random points modulo the prime 2^61-1, periodic and odd/even, 44 runs. A relation that is not an identity holds at such a random point only with a probability below 10^{-16} | no violation; always 6J and 6J |
| `check_chain_end.py` | end of the proof of Theorem 4 (existence of J and r, all inequalities) for 4896 sets of parameters, s from 0.25 to 1, ϑ from 0.1 to 0.99, B from 1 to 1000 | no violation |
| `check_chain_strong.py` | the stronger form in Section 10 (now Theorem 4): the choices and all inequalities for 36 sets of parameters | no violation |
| `check_new_order.py`, `instance_modp.c` | seven complete instances of the final proof with s = 1, J from 14 to 112, up to 278 low modes (Section 13.3): first r, then J, then a rational point; at this point (8.6) and (8.13) in exact fractions, and (K1), (K2) by complete enumeration modulo 2^61-1. If there is no violation modulo this prime, there is none over Q | no violation |
| `check_remark_config.py` | the two remarks without a number that were added to the paper | correct (explicit configuration: for every odd r from 7 to 401) |
| constructor's `check_resonances.py`, `check_dirichlet.py`, `check_chain.py`, `check_strong.py` | rerun | output identical |

**The normal form in the regime of the theorems** (floating point).

- One resonance (`resonant_ode.py`): system (1.5) without R, ξ = 3, 4, 9, λ = 0, ±1, μ = 1, ρ = 0.05 and 0.02, η/ρ² = 1, 4, 8. For τ = ρ⁴t ≤ 0.04 the ratio |v_N|/(τη) lies between 4.63 and 6.00 in all cases (leading order 6|μ|, Proposition 3: ≥ 4|μ|). The amplitudes of the low modes change by less than 1 %.
- Chains (`chain_resonant_ode.py`): the complete resonant system with all resonant 5-tuples of the actual integers, 18 runs (J = 1 to 4 with s = 1, J = 2, 3 with s = 1/2, odd and even data with J = 1, 2; λ = 0, ±1; ρ = 0.004, η = (4J+4)ρ², random phases). For τ ≤ 0.8/(4J+4)² the ratio |v_{m_j}|/(η(6τ)^j/j!) lies between 0.973 and 1 for all links j. Proposition 15 needs only 2^{-J-1} for the last link.

**The equation itself** (`nls_ifrk4.c`: Galerkin truncation, integrating-factor Runge-Kutta method of order 4; not a splitting method; all calls in `run_all.sh`, summary in `runs_summary.out`). φ(y) = λy + μy², μ = 1 unless stated otherwise.

*One resonance, ξ = 4:* modes 0, 4K, -3K with ρ = 0.05, mode 12K with η, target 13K, final time 44000 = 0.275 ρ^{-4}. Leading order: |u_N(t)| = η sin(6μρ⁴t), if the frequency shift λη² is neglected.

| Run | λ, μ, K, η | \|u_N\| at the end | \|u_m\| at the end | relative drift of mass, energy |
|---|---|---|---|---|
| A | 1, 1, 1, ρ² | 2.3796e-3 (95 % of η) | 7.66e-4 | 1e-7, 1e-6 |
| A2 (half step) | 1, 1, 1, ρ² | 2.3797e-3 | 7.66e-4 | 5e-9, 4e-8 |
| P (arbitrary phases) | 1, 1, 1, ρ² | 2.3796e-3 | 7.66e-4 | 1e-7, 1e-6 |
| D | -1, 1, 1, ρ² | 2.411e-3 | 6.61e-4 | 1e-7, 1e-6 |
| C | 1, 1, 2, ρ² | 2.3888e-3 | 7.37e-4 | 3e-8, 3e-7 |
| E (control: \|u_0\| = 0.06 instead of 0.05) | 1, 1, 1, ρ² | 6.8e-5 (maximum over the run: 1.2e-4, 5 % of η) | 2.50e-3 | 1e-7, 1e-6 |
| E0 (control: cubic equation) | 1, 0, 1, ρ² | 1.8e-8 | 2.50e-3 | 9e-8, 7e-7 |
| H4 | 1, 1, 1, 4ρ² | maximum over the run: 67 % of η | | 1e-6, 1e-5 |
| H8 | 1, 1, 1, 8ρ² | maximum over the run: 22 % of η | | 4e-6, 2e-5 |

In run H8 |u_N|/(τη) is 5.95, 5.37 and 4.11 at τ = 0.006, 0.025 and 0.05, so the bound 4|μ| of Proposition 3 holds for small τ even at the limit η = 8ρ² of its condition. The same run with ρ = 0.03 gives the same curve in the scaled time. For larger τ the twist λη² stops the transfer. So a condition like η ≤ Cρ² and a small constant τ_0 are really needed.

*Other configurations:*

| Run | What | Result |
|---|---|---|
| G | odd data, (ζ,ξ) = (1/2,9/2), K = 4: modes ±2, ±20, ±12 with ρ = 0.08, ±65 with η = ρ², target ±69, t = 6600 | \|u_69\| = 95 % of η, \|u_65\| = 32 % of η; drift 1e-5, 1e-4 |
| X | the paper's table (ξ = 3, η = ρ²/2), all four columns, and t = 40000 | agrees with the paper in all printed digits |
| T | modes 0, 1, 3 with 0.05, nothing in the mode 4 (Section 6, item 2) | λ = 0: \|u_4\| grows like 3ρ⁵t, to 28 % of ρ at t = 16000; λ = 1: at most 1.6 % of ρ |
| Chain 1 | ξ = (3,3): low modes 0, 18, -12, 21, -14 with ρ = 0.1, mode 36 with η = ρ²/2, targets 42 and 49, λ = 1 | at t = 3700 the modes 36, 42, 49 have 1.6 %, 13 %, 99 % of η; for t ≤ 2800 agreement with η cos²θ, √2 η sinθ cosθ, η sin²θ, θ = 3√2 ρ⁴t, up to 1 % |
| Chain 2 | the paper's chain, ξ = (3,4): low modes 0, 36, -24, 28, -21 with ρ = 0.1, mode 72 with η = ρ²/2, targets 84 and 91, λ = 1 | at t = 3600 the modes 72, 84, 91 have 2.8 %, 20 %, 98 % of η, as in the paper; drift 6e-5, 5e-5 |

*Growth of the weighted norms* (`norm_growth.py`, output `norm_growth.out`), final value divided by initial value:

| e^{aK} | norm | A | D | C | E (control) | E0 (control) |
|---|---|---|---|---|---|---|
| 1.5 | ℓ^1; ℓ^2; sup | 1.30; 1.26; 1.43 | 1.29; 1.27; 1.45 | 1.30; 1.26; 1.43 | 1.02; 1.00; 1.00 | 1.00; 1.00; 1.00 |
| 2 | ℓ^1; ℓ^2; sup | 2.21; 1.92; 1.90 | 2.19; 1.94; 1.93 | 2.10; 1.93; 1.91 | 1.10; 1.00; 1.00 | 1.02; 1.00; 1.00 |

Run P gives the same numbers as run A. Run G with e^{aK} = 1.25: 1.17; 1.09; 1.16. Chain 1 with e^{6a} = 2: 1.37; 1.34; 1.26. Chain 2 with e^{12a} = 2: 1.31; 1.27; 1.17.

For larger e^{aK} the full norms of these runs say nothing about the resonance. For e^{aK} = 3 the datum has norm 1.3e3, and the norms grow also in the controls (by factors from 8 to 28), because of tiny modes far out. (The first saved version of this report said that the norms stay constant in the controls. For e^{aK} = 3 that was wrong.)

The runs illustrate the mechanism, not the theorems: in the weighted norms the data are not small (in run A: ‖u_0‖ = 0.8 and 11.5 in ℓ^1). The smallness of ε in the theorems is out of reach of a simulation.

## 5. Quotations, and consistency with known theorems

1. **Liu-Xiang, Theorem 2.1** (Nonlinearity 37 (2024) 075020, arXiv:2307.12652). The quotation is exact: φ(0) = 0, φ'(0) ≠ 0, norm (Σ e^{2ρ|a|^θ}|u_a|²)^{1/2}, 0 < θ < 1, and the remark with the weights e^{2α|a|+2ρ|a|^θ}. An all-data version in the same norm is contradicted when φ''(0) ≠ 0, for both conclusions and with every constant.
2. **Bernier-Faou-Grébert** (Ann. PDE 6 (2020), art. 14). Quotation exact. Their theorem is for Sobolev-type norms; the claim says rightly that it is not affected.
3. **Grébert-Thomann** (2012). Description right: the four-mode set {n, n+k, n+3k, n+4k}; the extreme modes are populated at time 0 in Theorems 1.3 and 1.4, so weighted norms grow at most by a fixed factor there.
4. **Faou-Grébert** (Anal. PDE 6 (2013), Theorem 1.1), not mentioned in `CONSTRUCTOR.md`, quoted correctly in the paper. For almost every multiplier V, **all** data with analytic norm of width 2ρ equal to ε satisfy |u(t)|_{ρ/2} ≤ Cε for |t| ≤ ε^{-σ|ln ε|^β}. Consistent, because V destroys the resonances of the claim. The loss of width is not the reason: by Theorem 4 the same statement without V is false for every fixed loss of width, even with the time ε^{-4-δ}.
5. **Bambusi 1999** (Math. Z. 230, 345-387; read in the preprint mp_arc 98-153). `CONSTRUCTOR.md` names him only for the theorem on finitely many modes. *Corollary 1.4:* i u_t = u_xx - mu - uφ(|u|²), Dirichlet conditions, φ(0) = 0, φ'(0) ≠ 0. Let α > 1, β > 0, K > 0. For **all** data with Σ e^{β|k|^α}|u_k|²/2 < K² and with H^1 norm ε < C_11(α,β,φ,K) one has Σ_{k ≤ n_ε} k²|Z_k(t)-Z_k(0)| + Σ_{k > n_ε} k²|Z_k(t)| ≤ C_8 ε²η(ε) for |t| ≤ C_3 exp(C_9/η(ε)), where Z_k are the actions and η(ε) = exp(-C_7|ln ε|^{(α-1)/α}). This time is longer than every power of 1/ε. *Corollary 6.4* is a version for Sobolev data, with an index s > 3|ln ε|/ln(N+1) that grows as ε → 0.
   *No contradiction*, for two reasons. (a) The data space is smaller: the data of Theorems 1 and 4 (0 < s ≤ 1, φ'(0) ≠ 0) leave every ball {Σ e^{β|k|^α}|u_k|² < K²}, α > 1, as ε → 0. (b) The actions are measured with the weight k², not with an exponential weight. Bambusi writes: "the present method does not allow to control higher Sobolev norms".
   *Free remark (mine, only sketched, not part of the claim).* Reason (b) alone is enough: the proof of Theorem 1(i) seems to work also for the weights e^{a|n|^s} with s > 1, with ε^{-o(1)} in place of the constant e^{C_1} in (4.2). Bambusi's corollary then applies to the same data. The actions stay almost constant in the norm with weight k² for a time longer than every power of 1/ε, while the norm with the weight e^{a|n|^s} grows by the factor A before the time ε^{-4-δ}.
6. **Pöschel 1999**, Theorem 1.1 and Remark 3: quoted correctly. The claim says rightly that Pöschel's question (actions in an unweighted norm, general analytic data) is not answered.
7. **Integrable case.** For the defocusing cubic equation all small analytic data are stable for all times. A. Maspero, Nonlinearity 31 (2018), Corollary 1.3 (arXiv:1707.01668), for i u_t = -u_xx + 2|u|²u, 1 ≤ p ≤ 2 and weights ⟨n⟩^s e^{a|n|}, s, a ≥ 0: if the norm is ≤ ρ ≤ ρ_* at time 0, it stays ≤ ρ(1+C_*ρ²) for all times. For affine φ in general, J. Bernier and M. Procesi (arXiv:2610.26044) write, with reference to Grébert-Kappeler: "in the completely integrable case for which f''=0, the actions of (LS) are almost preserved for all times and all sufficiently small initial data". So a hypothesis like φ''(0) ≠ 0 is needed. The title of the audited file does not contain it.

## 6. Literature and novelty

**Searched** (22 December 2026): arXiv API, about 85 queries (logs of most of them in `audit/refs/search/`); the lists of citing papers in Semantic Scholar for Liu-Xiang, Bernier-Faou-Grébert, Grébert-Thomann, Haus-Procesi (1609.01684), Bernier-Camps and Bernier-Camps-Grébert-Wang (184 entries with repetitions, all titles read); about 25 web searches; Crossref for the bibliographic data (`audit/crossref_check.out`).

**Result.** I found no earlier proof that the all-data statement fails in a Gevrey or analytic norm for the NLS on the circle without parameters, no use of the five-mode resonance with three equal low modes or of chains of such resonances, and no norm growth at time about ε^{-4} for φ'(0) ≠ 0. But the following must be said.

1. **The failure is expected in print.** J. Bernier, N. Camps, J. Éc. polytech. Math. 12 (2025) 713-800, arXiv:2402.04122, introduction, for i u_t + div G∇u = f(|u|²)u on tori: "The situation is even worse, and we expect (1.2) and (1.3) to be false after some polynomial time scales T(ε) ~ ε^{-α}." Here (1.2) and (1.3) are the almost conservation of the actions and the bound ‖u(t)‖_{H^s} ≤ C_s‖u(0)‖_{H^s}, for all data of size ε in H^s. For the square torus they deduce it from Colliander-Keel-Staffilani-Takaoka-Tao. After their main results they add that Bourgain-Kaloshin "strongly suggests" that a Nekhoroshev theorem for any small solution "should not extend to the infinite dimensional setting". N. Camps, Journées équations aux dérivées partielles, published in April 2025, doi 10.5802/jedp.684, after Theorem 6, says about the examples of Bourgain-Kaloshin: "This strongly suggests that the restriction to typical initial data in the PDE setting is necessary, as slow diffusion mechanisms might occur." B. Yu, Y. Li, arXiv:2512.16299 (preprint), Section 2, on systems without external parameters: "the stability conclusions may not hold universally for all initial values." The sentence in the claim "I found no statement of this kind in the literature" must be changed to "no proof".
2. **φ'(0) = 0 (quintic equation): failure in H^s known.** Grébert-Thomann; Bernier-Faou-Grébert, introduction; L. Biasco, J. Massetti, M. Procesi, Comm. Math. Phys. 375 (2020), arXiv:1810.06440, introduction: "some non-resonance condition on the frequencies is inevitable if one wants to prove long-time stability, indeed if one takes V=0 and f(x,|u|²)=|u|⁴ then one can exhibit orbits in which the Sobolev norm is unstable in times of order δ^{-4}". In the present norms Theorem 1(iii) is an easy variant of this mechanism: the four modes of Grébert-Thomann already suffice (equal amplitudes in 0, k, 3k, nothing in 4k, k large and fixed, one Duhamel step). So (iii) should not be announced as the new part. For φ'(0) ≠ 0 this simple choice fails, because the frequency shifts of the cubic term do not cancel; there the five-mode resonance is needed. The runs T in Section 4 show both facts.
3. **Finite-dimensional precedent.** J. Bourgain, V. Kaloshin, J. Funct. Anal. 229 (2005) 1-61 (abstract read, text not accessible): "simple and explicit examples are constructed illustrating absence of 'long-time' stability for size E Hamiltonian perturbations of quasi-convex integrable systems already when the dimension 2d of phase space becomes as large as log 1/E", first in Gevrey class, then in analytic class. The modes in the claim have size (log 1/ε)^{1/s}. This paper should be cited. Its forerunner is J. Bourgain, J. Anal. Math. 80 (2000) 1-35. According to the zbMATH review by B. Kruglikov (Zbl 0964.35143), "at the end of the paper the author exhibits a diffusive Hamiltonian even in a finite-dimensional (though big) space".
4. **Other resonances of degree six.** E. Haus, M. Procesi, Anal. PDE 8 (2015) 883-922, arXiv:1405.1538, Section 1, give three examples of types that exist in one dimension: six different modes, four modes (Grébert-Thomann), and unions of the latter. The five-mode type of the claim is not among them. About these types they write: "there is no orbit transferring all the energy from some modes to others". M. Guardia, E. Haus, M. Procesi, Adv. Math. 301 (2016) 615-692, arXiv:1503.02468, see in a similar observation "some interesting negative evidence about the possibility of extending these results to the NLS on the circle" (growth of Sobolev norms by a large factor). The claim does not conflict: it concerns exponential weights, and only the small mode m gives its energy away.
5. **Related recent work.** Z. Tong, Y. Li, arXiv:2610.22072 (October 2026): quintic NLS with a Fourier multiplier, exchange of actions between four adjacent high modes, driven by the mass of the low modes; different equation, norm and conclusion. T. Nguyen, arXiv:1901.03512: a linearly unstable three-dimensional KAM torus for the quintic equation. B. Yu, Y. Li, arXiv:2610.29307: sharpness for nonlocal equations built for the purpose. Two papers on the growth of **Sobolev** norms of small solutions on the circle for other equations: F. Giuliani, Discrete Contin. Dyn. Syst. 41 (2021) 5057-5085, arXiv:2009.04228 (NLS with a specially chosen nonlinearity and convolution potential, growth from δ to K in a time that is polynomial in K/δ); A. Maspero, F. Murgante, Arch. Ration. Mech. Anal. 250 (2026), no. 1, article 3, arXiv:2408.01097 (fractional quasilinear NLS). The final paper cites them; they do not touch the claim.

**Not accessible to me.** (a) J. Bourgain, Ergodic Theory Dynam. Systems 24 (2004) 1331-1357, the source of the conjecture (only the first page and the abstract: "a partial survey", "some new results are also presented"). According to Yu-Li, arXiv:2610.29307, Section 1, its (2.14) concerns "exponentially decaying Fourier data and independently variable frequencies". If this is right, the claim says nothing about the setting of the conjecture itself. (b) J. Bourgain, J. Anal. Math. 80 (2000), pp. 3-35. (c) Bourgain-Kaloshin, beyond the abstract (free on the publisher's page, but my tools cannot open the text). **I cannot exclude that (a) or (b) contains a remark on all data for the NLS, or an example close to the claim. A human should look at these three texts before the paper is published.**

## 7. List of fixes

They refer to `CONSTRUCTOR.md`. No fix changes a theorem or a proof. **All of them are done in the paper** (since version 5e201620...); item 10 does not concern the paper.

1. *Status line and title.* Delete "SOLVED-CLAIM". Write: "negative answer to one item of P191, for φ''(0) ≠ 0, in Gevrey and analytic norms". Add φ''(0) ≠ 0 (or "cubic-quintic") to the title; the cubic equation is a counterexample to the title as it stands.
2. *"Loss of regularity does not help".* The audited file proves this only for the factor ϑ > ϑ_s in the width (for s = 1: a loss of less than 1/7). With Theorem 4 one may write: "A loss of the width by any fixed factor does not help." With the final form of Theorem 4 this holds for the time ε^{-4-δ}, for every δ > 0. (In the first form the time was ε^{-C}, with C depending on the factor and on B.) The text must also say that a change to a much weaker norm, without exponential weights, is not excluded; there Bambusi has a positive result.
3. *"The exponent 4 is optimal".* Add "for p = 1". For 0 < s < 1 the proof of Theorem 2 works for every p < ∞, because the weighted ℓ^p space is then an algebra (with a constant that depends on a, s, p). This covers the norm of Liu and Xiang. For s = 1 and p > 1 the space is not an algebra, and nothing is proved.
4. *Ambiguous sentences.* Section 7: "both conclusions of the theorem are false for all data ... and the excluded set is really unstable" can be read as "every datum is unstable". Write: "neither conclusion holds for all data; the excluded set contains unstable data". The same in Section 0: "for all small data no stability time longer than ε^{-4-δ} is possible".
5. *Bambusi 1999.* Add Corollaries 1.4 and 6.4 (Section 5, item 5) in the paragraphs on P136 and on "what this does not settle".
6. *Credits.* Add Section 6, items 1 to 4, and Faou-Grébert. Change "no statement of this kind" to "no proof".
7. *"All small data in Sobolev norms, φ'(0) ≠ 0, remains open".* Add that the failure is expected (Bernier-Camps).
8. *Section 7, P136.* "The same is true with polynomial weights" is not proved for the modes outside X, Y and N, and it can only hold up to powers of log(1/ε). Also, "all actions are preserved up to a relative error O(ρ²)" is relative to the total mass. The small action |u_N|² grows from 0 to a fixed proportion of |u_m|².
9. *Remark 4.4(1), open sets.* The argument is only indicated. The version in `NOTE.md` and in the paper is complete and correct.
10. *Section 8 and `scripts/nls_odd.c`.* The odd simulation uses (ζ,ξ) = (1/2,7/2). At this point the constructor's own check finds 12 violations of Lemma 4(a), so it is not an admissible configuration. Harmless, but use (1/2,9/2).
11. *Optional.* k_0 = 1 always (free remark after item 8 of Section 3).

## 8. Public sentences

**Accepted:**

> For the equation i u_t + u_xx = φ(|u|²)u on the circle, without external parameters, φ real analytic near 0, φ'(0) ≠ 0 and φ''(0) ≠ 0 (for example the cubic-quintic equation), the long stability times that are known for most small data in Gevrey norms do not hold for all small data: for every Gevrey or analytic norm, all A > 1, δ > 0 and all small ε there is a trigonometric polynomial whose norm is at most ε at time 0 and at least Aε at some time t ≤ ε^{-4-δ}.

**Accepted addition for Theorem 4 (final form):**

> Measuring the solution in a narrower strip (for Gevrey norms: with a smaller constant in the exponent) does not help, however narrow the strip is: for every B > 0, every δ > 0 and all small ε there are data of norm at most ε whose solution exceeds ε^{-B} in the weaker norm at some time t ≤ ε^{-4-δ}. This addition was only audited; it was not reconstructed independently.

*Origin of the exponent 4+δ in this addition.* I audited Theorem 4 with the time ε^{-C}. The order of the choices that gives ε^{-4-δ} for every δ > 0 was my own proposal. The writer (who had found the proofs) derived it again, and the coordinator checked it line by line. A longer public text should say this. The paper does ("proposed by the auditing agent and checked by two other AI agents, one of which had found the proofs"), and so does the text for the sheet P191.

The accepted sentences must be accompanied by "AI-generated proof, checked by other AI workers, not by a human". Useful addition: "Bourgain's time for most data, the integrable cubic equation, and results in which the solution is measured in a much weaker norm than the datum are not concerned."

**Not acceptable:**

- "P191 is solved", "Bourgain's conjecture is proved" or "disproved", "Bourgain's time is (not) optimal".
- "Small solutions of the NLS on the circle are unstable" (without "some", without φ''(0) ≠ 0, or without the norm). "The cubic NLS is unstable."
- "No loss of regularity helps". True is: a loss of the width by a fixed factor does not help (Theorem 4). It is not true for a change to an H^1-type norm (Bambusi 1999).
- "Theorem 4 was proved a second time independently." It was only audited. (According to `NOTE.md` the reconstruction contains a version of Theorem 1(iv), that is, of a small loss of width.)
- "The exponent 4+δ in Theorem 4 passed an independent audit." The auditor proposed it; two other AI agents checked it.
- "The norm of a solution exceeds every power of 1/ε." True is: for every given power there are data whose solution exceeds it.
- "The exponent 4 is optimal" without "for p = 1" (or "for the ℓ^1 norms").
- "Energy cascade", "weak turbulence", "transfer of energy to high frequencies". Only a part of order ρ² of the mass moves, from the mode m to the mode N (in Theorem 4: along the chain).
- "This answers Pöschel's question" or "P136 is answered".
- "There is no all-data theorem for this equation" (Bambusi 1999 is one).
- "An unexpected instability", "the first example of unstable small data for the NLS on the circle".

## 9. Advice on the label

**P191: the half disk ("partial progress") is justified,** if the text on the sheet names the item and its limits. "Solved" must not be used for P191.

Reasons for the half disk: specialists ask the question in print (Section 2), and they conjecture this answer (Section 6, item 1), but I found no proof of it before. The answer is complete for a natural class of equations, which contains the cubic-quintic equation, and it is given in the norm of the known theorem and in every narrower strip. The exponent is sharp for p = 1. The proof is complete, and I could not break it.

Reasons for restraint: the item is the third of three open points on the sheet, and the title question (Bourgain's time) is not touched. The equation of the paper quoted on the sheet (Schrödinger-Poisson) is not covered.

Text for the sheet:

> *Partial progress (this project, 22 December 2026; AI-generated and checked by other AI workers, not by a human; the addition, on growth beyond ε^{-B} also in narrower strips, was only audited, the rest was also reconstructed independently).* The item "all data" has a negative answer for local nonlinearities with φ''(0) ≠ 0 in Gevrey and analytic norms. [Accepted sentence and addition.] Not decided: Bourgain's time for most data; the case φ''(0) = 0 with φ not affine; nonlocal equations such as Schrödinger-Poisson; Sobolev norms for φ'(0) ≠ 0; all-data statements in which the solution is measured in a much weaker norm than the datum. In the last direction a positive result is known: Bambusi (Math. Z. 230 (1999), Corollary 1.4), for data in spaces of entire functions and actions in an H^1-type norm.

**P136: at most a remark, no disk.** Text:

> *Remark (this project, 22 December 2026; AI-generated, audited by a second AI worker and, except for the statement on the actions, reconstructed independently by a third one; not checked by a human).* If φ'(0) ≠ 0 and φ''(0) ≠ 0, no Nekhoroshev theorem for all small analytic data can control the analytic norm of the solution beyond the time ε^{-4-δ}: for all A > 1, δ > 0 and all small ε there are odd trigonometric polynomials with ‖(e^{a|n|}u_n)‖ ≤ ε at time 0 and ≥ Aε at some time t ≤ ε^{-4-δ}. This does not answer Pöschel's question, which concerns the actions in an unweighted norm; in these examples the sum of the changes of all actions is at most Cε² times the sum of the actions.

This remark needs only Theorem 3. Independently of the claim, the sheet P136 should mention Bambusi's Corollaries 1.4 and 6.4: they treat all small data in spaces of entire functions, not only data concentrated on a fixed finite set of modes.

*The proposal `SHEET-TEXT.md`* (13:46 UTC, sha256 `26ea3853149d0f596a362ecc4d26d193a38df44d159c8bcc80ac70e16df12641`) agrees with Sections 8 and 9. I accept all its texts (Section 13.5).

## 10. The stronger form of Theorem 4 (my proposal, adopted in the final paper)

*Statement.* Let φ''(0) ≠ 0. For all ϑ in (0,1), B > 0 **and δ > 0** there is ε_0 > 0 such that for every 0 < ε ≤ ε_0 some trigonometric polynomial u_0 with ‖u_0‖_{a,s,p} ≤ ε has a solution with ‖u(t)‖_{ϑa,s,p} ≥ ε^{-B} for some 0 < t ≤ **ε^{-4-δ}**. The same with odd data and with even data.

*Proof.* Compared with the first form (6f04c4d3), only Section 8.4 changes, and there only the order in which r and J are chosen. First fix r > 2^{1/s} with 4/(r^s-2) < δ. As in Section 8.4 we have M_J(r)² ≥ 1+2J/(r(1+r)), so M_J(r) → ∞ as J → ∞ for this fixed r. Now fix J with ϑM_J(r)^s - 1 > (B+2)(1-2r^{-s}). At the point ζ = 0, ξ_j = ξ_j(r) we have γ = 1-2r^{-s} > 0, G > (B+2)γ, α_j = 1/r < 1/2 and 4(L_0+ζ)^s = 4r^{-s} < δγ. These are finitely many strict inequalities between continuous functions, so they hold near this point, and there is a generic rational point with all of them. The rest of Section 8.4 stays as it is. At the end E⁴ ≤ (e^{C_1}/ε)^{4(L_0+ζ)^s/γ}, and the exponent 4(L_0+ζ)^s/γ is less than δ. So T = τ_0κ⁴E⁴ε^{-4} ≤ ε^{-4-δ} for small ε. ∎

*What it gives.* It contains Theorem 1 (i), (ii), (iv) and the first form of Theorem 4. If φ''(0) ≠ 0 and p = 1, it shows together with Theorem 2 a sharp change at the exponent 4: up to the time cε^{-4} the norm of every solution stays below Aε, and for every given power of 1/ε there are solutions whose norm exceeds it before the time ε^{-4-δ}, even in a narrower strip. In the first form the exponent C is large (for s = 1, ϑ = 1/2, B = 1 about 594 with the parameters of `check_chain_end.py`).

*Status.* I found this during the audit and told the coordinator at about 13:15 UTC. The coordinator compared it with Section 8.4 line by line (message of 13:37 UTC: "it is right"). The writer derived it again (`NOTE.md`, "Stronger form of Theorem 4") and made it Theorem 4 in the version of 13:44 UTC. "Provenance" says where it comes from. I am not an independent checker of my own proposal; in Section 13 I only confirm that the paper prints it correctly.

## 11. Files

`audit/`:
- audited texts: `CONSTRUCTOR.audited.md`, `paper-6f04c4d3.audited.tex`; later versions of the paper: `paper-5e201620.tex`, `paper-1c135cf8.tex` (final); sheet texts: `SHEET-TEXT-eaf1c7b5.md`, `SHEET-TEXT-26ea3853.md` (final); `compare_versions.py` (comparison of two versions of the paper);
- exact checks, each with its `.out` file: `check_lemma1_exact.py`, `check_integrable_sum.py`, `check_arithmetic.py`, `check_chain_independent.py`, `chain_modp.c`, `check_chain_end.py`, `check_chain_strong.py`, `check_new_order.py` (with `instance_modp.c`), `check_remark_config.py`;
- normal form: `resonant_ode.py`, `chain_resonant_ode.py` with `.out`;
- simulations: `nls_ifrk4.c`, `run_all.sh` (all calls), `runs/*.out`, `runs_summary.py`, `runs_summary.out`, `norm_growth.py`, `norm_growth_all.sh`, `norm_growth.out`;
- `crossref_check.py` with `.out`; `rerun/` (outputs of the constructor's scripts); `refs/` (downloads, not to be committed). The compiled programs `nls_ifrk4`, `nls_ifrk4_512`, `nls_ifrk4_1024`, `chain_modp` and `instance_modp` need not be committed either.

## 12. The paper after the fixes (version of 13:19 UTC)

I compared the version of 13:19 UTC (sha256 `5e2016203a98c9129f547e251f465a37e221b3bde849451d50e907316ee618c4`) with the audited version by a diff and read every changed place.

*Unchanged:* all 25 numbered statements and proofs (compared by a script), and the text of Sections 2 to 8 except for one heading and the two new remarks without a number. The proofs of Theorems 1 to 3 agree with the audited file `CONSTRUCTOR.md`; I found no error in the rewriting.

*The points for which the writer asked for a check* (`NOTE.md`, "For the auditor"):

1. Remark at the end of Section 4 (the coefficients are exactly μ, so k_0 = 1): correct. Derived by hand, checked symbolically (`check_remark_config.py`) and for all resonances with modes in [-14,14] (`check_integrable_sum.py`).
2. Remark at the end of Section 7 (explicit configuration): the statement and the proof are correct. (C1) and (C2) hold for every odd r from 7 to 401 by exact computation; r = 5 fails, as the proof suggests ((2r-3)² = 2r²-1 for r = 5).
3. Simple model in Section 9: correct. With the coefficients replaced by μ the diagonal terms of the modes m and N are equal (45μρ⁴ each, and 31μρ⁴ for each low mode, which cancels), and the coupling is 6μρ⁴ in both directions. So |v_N| = η|sin(6μρ⁴t)|.
4. New text in the abstract and in Sections 1.1, 1.3, 1.5, 1.6: I found no error. I compared the quotations and the cited statements with the sources: Bourgain 2000 (p. 2), Bernier-Camps, Camps, Yu-Li (2512.16299), Haus-Procesi 2015, Bambusi (Corollaries 1.4 and 6.4, and the sentence in Section 3), Pöschel (Remark 3), Maspero (Corollary 1.3), the abstract of Bourgain-Kaloshin, the review Zbl 0964.35143, and the bibliographic data of the new entries. I also derived the paragraph "Sobolev norms" of Section 1.6 again (polynomial weights, and weights between Sobolev and Gevrey weights): correct.

*To be changed in "Provenance" (done in the version of 13:44 UTC).* The paragraph "Audit" says that Theorem 4 was only read twice. It was audited in full. Replace the first three sentences (from "A second AI agent" to "twice and found no gap.") by

> A second AI agent, which had no part in finding the proofs, checked the proofs of Theorems 1 to 4 line by line, with the task to refute them, and found no gap.

and add at the end of this paragraph: "The same agent read the changed places and found no error." The next paragraph of the paper says already that Theorem 4 was only audited; this must stay.

*Not confirmed by me:* the description of the third agent's proof in "Provenance", because I have not read `BLIND.md`.

*Optional (both done in the version of 13:44 UTC).* (a) The two papers named in Section 6, item 5, for Section 1.5 or 1.6. (b) In Section 9 the chain with ξ = (3,4) lies on the boundary of the region (8.6), because α_1 = 1/2. Conditions (K1) and (K2) hold there by direct computation (`check_chain_independent.py`), so the illustration is fine.

## 13. The final version of the paper (13:44 UTC), with the stronger Theorem 4

Files:

- tex: sha256 `1c135cf890430ff5c3d071698ba29a7d9a9d6c3259a7aa13a493dee1867ac441` (copy `audit/paper-1c135cf8.tex`);
- pdf: sha256 `7d9ce6bfcf8765c74eb858f388edbb753bae2905e6b6d53f0295d2a6ac75bd25`, 24 pages. Its text is identical to that of a fresh compilation of the tex file;
- `SHEET-TEXT.md`: sha256 `26ea3853149d0f596a362ecc4d26d193a38df44d159c8bcc80ac70e16df12641` (copy `audit/SHEET-TEXT-26ea3853.md`).

### 13.1 Result

1. The statement and the proof of the new Theorem 4 are right as printed.
2. The writer's list of changed places (`NOTE.md`) is complete. Nothing else has changed.
3. I found no error in the changed places. The sentence "The same agent read the changed places and found no error." **may stay** in "Provenance".
4. One sentence in Section 1.2 should name the condition φ''(0) ≠ 0 (Section 13.4). This is not an error in a theorem or in a proof.
5. The texts for the sheets P191 and P136 are accepted (Section 13.5). The advice on the label (Section 9) does not change.

*Who checked what.* The new order of two choices in Section 8.4 is my own proposal (Section 10), so for this step I am not an independent auditor. The writer derived it again, and the coordinator checked it line by line. I checked that the paper prints it correctly. All other parts of the proof of Theorem 4 were audited in the first form (items 27 to 37 in Section 3) and have not changed.

### 13.2 What has changed

I compared the file with `audit/paper-5e201620.tex` by `diff`, and by a script (`audit/compare_versions.py`) that compares every theorem, proof and formula environment.

*Changed:* the abstract; Sections 1.2 to 1.6, 8.4 and 9; the paragraph "Audit" in "Provenance"; two new references. The annex at the end of this file gives the exact old and new wording of every changed sentence.

*Identical, byte for byte:* the title; Section 1.1; Theorems 1, 2 and 3; Sections 2 to 8.3; in Section 8.4 the paragraphs "The data" and "The growth", except for the end of the last sentence (on T); all lemmas, propositions and remarks, all 10 proof environments, and all numbered formulas except (8.12) and (8.13); the other paragraphs of "Provenance"; the 21 old references. All 82 labels keep their numbers.

### 13.3 The changed places

| Place | New content | Check |
|---|---|---|
| Abstract | the norm exceeds ε^{-B} at some time t ≤ ε^{-4-δ}, also with a smaller constant a; in the ℓ^1 norm all solutions stay below 2ε up to the time cε^{-4} | right (Theorem 4; Theorem 2 with A < 2) |
| 1.2, before Theorem 4 | with one resonance the exponent C in (ii) is large if B is large | right for that proof: G ≤ 1 and G/γ ≥ B+2 give κ ≥ 4(B+2)ξ^s in (5.6) |
| 1.2, Theorem 4 | the time ε^{-4-δ} for every δ > 0 | right (proof: see below) |
| 1.2, after Theorem 4 | it contains Theorem 1 (i), (ii), (iv), also for odd and for even data | right. For (i) take B = 1 and ε² ≤ 1/A. Part (iii), with the time Cε^{-4}, is not contained, and the paper does not claim it |
| 1.2, new paragraph | sharp change at the exponent 4 for p = 1, and for 0 < s < 1, 1 < p < ∞ (Remark 10) | right if φ''(0) ≠ 0; the condition should be added (13.4) |
| 1.3, strips | data with \|u_0\|_b ≤ ε and \|u(t)\|_{b'} ≥ ε^{-B} at some time t ≤ ε^{-4-δ}; no theorem of the type of Faou-Grébert even for this time | right. Derived again, with a width b'' < b' and B+1 in place of B |
| 1.4 | why first r and then J is chosen | right |
| 1.5 | new: growth beyond every given power of 1/ε before the time ε^{-4-δ} | right, as far as my search goes (Section 6) |
| 1.6 | Giuliani; Maspero-Murgante | right (see below) |
| 8.4 | first r, then J; the third inequality in (8.13); the end of the estimate of T | right (see below) |
| 9 | α_1 = 1/2, on the boundary of (8.6) | right: α_1 = 1/(3-1), α_2 = 7/18. (K1) and (K2) hold at this point (`check_chain_independent.py`) |
| "Provenance", "Audit" | full audit of Theorems 1 to 4; who proposed and who checked the exponent 4+δ | right |
| References | [Giu21], [MM26] | agree with Crossref |

*The proof as printed in Section 8.4.* I derived every step again from the printed text.

1. *r.* One can choose r with r^s > 2+4/δ. Then also r > 2^{1/s}. This r depends only on s and δ.
2. *J.* α_j = 1/r, and M_j - M_{j-1} = 1/(r(1+rM_{j-1})) ≥ 1/(r(1+r)M_{j-1}), because M_{j-1} ≥ 1. So M_J² ≥ 1+2J/(r(1+r)). For the fixed r this tends to infinity, so there is a J with ϑM_J^s-1 > (B+2)(1-2r^{-s}).
3. *(8.13) at the point ζ = 0, ξ_j = 1+rM_{j-1}.* γ = 1-2r^{-s} > 0. G = ϑM_J^s-1 > (B+2)γ by the choice of J. 4r^{-s} < δ(1-2r^{-s}) is the same as 4 < δ(r^s-2), which is the choice of r. α_j = 1/r < 2^{-1/s} ≤ 1/2, because s ≤ 1. All these inequalities are strict and the functions are continuous, so they hold near this point. There one finds a rational point at which no polynomial of Lemma 14 vanishes, with ζ = 0 in the periodic case and with ζ > 0 for odd and even data.
4. *Order of the constants.* No circularity: r (from s, δ); J (from ϑ, B, r, s); the rational point and q; then τ_0, c_0, c_1, k_0 (Proposition 15; from φ and J only); at the end ε_0.
5. *Data and growth.* Unchanged. They use only (8.13) and Proposition 15. G/γ > B+2 gives the factor ε^{-B-1}.
6. *Time.* T = τ_0κ⁴E⁴ε^{-4} and E⁴ ≤ (e^{C_1}/ε)^e with e = 4(L_0+ζ)^s/γ < δ. The constant τ_0κ⁴e^{C_1e} is smaller than ε^{-(δ-e)} for small ε. So T ≤ ε^{-4-δ}.

*Complete instances.* `check_new_order.py` goes through these choices for s = 1 in seven instances, four for periodic data and three for odd and even data. For example, for ϑ = 1/2, B = 1, δ = 4 it finds r = 61/20, J = 82 and a rational point with the time exponent 7.81 < 8 and growth beyond ε^{-2.03}. In all seven instances the inequalities hold exactly, and (K1), (K2) hold by complete enumeration.

*Quotations.*

- Giuliani, Theorem 2.3 in arXiv:2009.04228. For s > 0, small δ and large K there is N_0(s,δ,K) such that for every N ≥ N_0 there is a trigonometric polynomial V_N for which i u_t - Δu + V_N*u + cos(Nx)|u|²u = 0 has a solution with ‖u(0)‖_s ≤ δ and ‖u(T)‖_s ≥ K. The paper reports this correctly. (N and V also depend on s; it is not necessary to say this.)
- Maspero-Murgante, Theorem 1.1 in arXiv:2408.01097, for u_t = -i|D|^α u + |u|²u_x, 0 < α < 1. There is s_0 > 3/2 such that for s > 3s_0, 0 < δ ≤ 1 and K ≥ 1 there is a solution with ‖u(0)‖_s ≤ δ and ‖u(T)‖_s ≥ K. The paper reports this correctly.
- Both entries agree with Crossref: Discrete Contin. Dyn. Syst. 41 (2021), no. 11, 5057-5085; Arch. Ration. Mech. Anal. 250 (2026), no. 1, article 3.

### 13.4 Recommended wording (the only change that I ask for)

Section 1.2, first sentence of the second paragraph after Theorem 4. Old:

```latex
Theorems~\ref{thm:opt} and~\ref{thm:loss} show that for $p=1$ there is a sharp change at the exponent $4$.
```

New:

```latex
If $\vphi''(0)\ne0$, then Theorems~\ref{thm:opt} and~\ref{thm:loss} show that for $p=1$ there is a sharp change at the exponent $4$.
```

*Reason.* Theorem 2 holds for every φ, but Theorem 4 needs φ''(0) ≠ 0. For the defocusing cubic equation there is no such change, because all small analytic data are stable for all times (Section 5, item 7).

*Hash.* With this replacement and no other change the tex file has the sha256 `5631733c1686aaa9d904550df57a6b7bc42562757dada9e3ea767da762b49f28`. I compiled this version: 24 pages, no warnings, the same numbers of all labels. Everything in this section also holds for it. If the final file has this hash, no further comparison is needed.

### 13.5 The sheet texts (`SHEET-TEXT.md`)

| Text | Change | Check |
|---|---|---|
| P191, "Our progress" | Theorem 4 with the time ε^{-4-δ}; sharp change for p = 1; last paragraph: Theorem 4 was only audited, and who proposed and who checked the exponent | right. Here the condition φ''(0) ≠ 0 stands in the paragraph "Setting" |
| P191, "What remains" and the new item in "Evidence" | none | right, as before |
| P136, remark | new in its first line: "except for the statement on the actions, reconstructed independently by a third one" | right. The statement on the actions follows from Proposition 8: the sum of all changes of \|u_n\|² is at most C(ρ⁴+η²) ≤ Cρ⁴, the sum of all \|u_n\|² is at least 6ρ², and ρ ≤ ε. This was only audited (Section 3, items 18 and 25). The word "action" does not occur in `BLIND.md` (I searched for the word only and did not read the file) |
| P136, "Previous results" and "What remains" | none | right (Section 5, item 5) |
| `project_status.yaml`, README paragraph | the stronger form, "for every given power of 1/eps", audit only | right. Optional, so that the README paragraph is as open as the sheet: replace "the stronger form below passed only the audit" by "the stronger form below was only audited; its exponent was proposed by the auditor and checked by two other agents" |
| `recorded_results.yaml` | date | to be changed to the time of this file, `'2026-12-22 06:10'` (Pacific time) |
| List of sentences that should not be used | two new entries | right |

I put the LaTeX blocks into copies of the two sheets and compiled them (P191 4 pages, P136 3 pages, no new overfull lines), and I read the YAML blocks with a parser.

## Annex. Exact old and new wording

Generated from the files by a script; "-" is the old wording and "+" the new one.

### A. The paper: `5e201620...` (13:19 UTC) and `1c135cf8...` (13:44 UTC)

**Abstract**

```diff
- For all $A>1$, $\delta>0$ and small $\eps$ there is a trigonometric polynomial of norm at most $\eps$ whose solution has norm at least $A\eps$ at some time $t\le\eps^{-4-\delta}$.
- For the $\ell^1$ norm the exponent $4$ is optimal.
- At later times, still polynomial in $1/\eps$, the norm can exceed every given power of $1/\eps$, even if $a$ is replaced by a smaller constant.
+ For all $B,\delta>0$ and small $\eps$ there is a trigonometric polynomial of norm at most $\eps$ whose solution has norm at least $\eps^{-B}$ at some time $t\le\eps^{-4-\delta}$, even if the solution is measured with a smaller constant $a$.
+ For the $\ell^1$ norm the exponent $4$ is optimal: up to the time $c\,\eps^{-4}$ all solutions with data of norm at most $\eps$ stay below $2\eps$.
```

**Section 1.2**

```diff
- The restriction $\vth>\vth_s$ in Theorem~\ref{thm:main}(iv) comes from the fact that its proof uses only one resonance.
- With a chain of resonances it disappears.
- \begin{theorem}[Arbitrary loss of the strip]\label{thm:loss}
+ The proof of Theorem~\ref{thm:main} uses only one resonance.
+ For this reason the exponent $C$ in part~(ii) is large if $B$ is large, and part~(iv) needs $\vth>\vth_s$.
+ With a chain of resonances both restrictions disappear.
+ \begin{theorem}[Large growth, also in narrower strips]\label{thm:loss}

- For all $\vth\in(0,1)$ and $B>0$ there are $C,\eps_0>0$ such that for every $0<\eps\le\eps_0$ there is a trigonometric polynomial $u_0$ with
+ For all $\vth\in(0,1)$, $B>0$ and $\delta>0$ there is $\eps_0>0$ such that for every $0<\eps\le\eps_0$ there is a trigonometric polynomial $u_0$ with

- \|u_0\|_{a,s,p}\le\eps\qquad\text{and}\qquad\|u(t)\|_{\vth a,s,p}\ge\eps^{-B}\quad\text{for some }0<t\le\eps^{-C} .
+ \|u_0\|_{a,s,p}\le\eps\qquad\text{and}\qquad\|u(t)\|_{\vth a,s,p}\ge\eps^{-B}\quad\text{for some }0<t\le\eps^{-4-\delta} .

- Theorem~\ref{thm:loss} contains Theorem~\ref{thm:main}(ii) and~(iv).
+ Theorem~\ref{thm:loss} contains parts (i), (ii) and~(iv) of Theorem~\ref{thm:main}, also for odd and for even data.

+ Theorems~\ref{thm:opt} and~\ref{thm:loss} show that for $p=1$ there is a sharp change at the exponent $4$.
+ Let $A>1$ and $B,\delta>0$, and let $\eps$ be small.
+ Up to the time $c\,\eps^{-4}$ all solutions with $\|u_0\|\le\eps$ satisfy $\|u(t)\|\le A\eps$.
+ But at some time $t\le\eps^{-4-\delta}$ the norm of one of them is at least $\eps^{-B}$, even if it is measured with a smaller constant $\vth a$.
+ By Remark~\ref{rem:optp} the same is true for $0<s<1$ and $1<p<\infty$.
```

**Section 1.3**

```diff
- If $\vphi''(0)\ne0$ and $0<b'<b$, then for every $B>0$ there is $C$ such that for all small $\eps$ there are data with $|u_0|_b\le\eps$ and $|u(t)|_{b'}\ge\eps^{-B}$ for some $t\le\eps^{-C}$.
- The exponent $C$ depends on $B$ and on $b'/b$.
+ If $\vphi''(0)\ne0$ and $0<b'<b$, then for all $B,\delta>0$ and all small $\eps$ there are data with $|u_0|_b\le\eps$ and $|u(t)|_{b'}\ge\eps^{-B}$ for some $t\le\eps^{-4-\delta}$.

- For \eqref{eq:nls} with $\vphi''(0)\ne0$ there is no such theorem, however narrow the smaller strip is.
+ For \eqref{eq:nls} with $\vphi''(0)\ne0$ such a theorem does not hold, however narrow the smaller strip is, not even for the time $\eps^{-4-\delta}$ with a small $\delta>0$.
```

**Section 1.4**

```diff
+ The time $\rho^{-4}$ is at most $\eps^{-4-\delta}$ if the ratios $|n|/m_0$ of the low modes $n$ are small, and the growth is large if $m_J/m_0$ is large.
+ So we first fix a small bound for these ratios and then take a long chain.
```

**Section 1.5**

```diff
- As far as we know, the following is new: the proof that not all small data are stable if $\vphi'(0)\ne0$ and $\vphi''(0)\ne0$, in all Gevrey and analytic norms, by means of a resonance for which these frequency shifts cancel; the growth beyond every power of $1/\eps$, also in narrower strips; the optimal exponent $4$ for $p=1$; and the versions for Dirichlet and Neumann conditions.
+ As far as we know, the following is new: the proof that not all small data are stable if $\vphi'(0)\ne0$ and $\vphi''(0)\ne0$, in all Gevrey and analytic norms, by means of a resonance for which these frequency shifts cancel; the growth beyond every given power of $1/\eps$ before the time $\eps^{-4-\delta}$, also in narrower strips; the optimal exponent $4$ for $p=1$; and the versions for Dirichlet and Neumann conditions.
```

**Section 1.6**

```diff
+ For other equations on the circle there are small data whose solutions become large in Sobolev norms.
+ Giuliani \cite[Theorem~2.3]{Giu21} proves this for the equations $iu_t-u_{xx}+V*u+\cos(Nx)|u|^2u=0$, where $N$ and the potential $V$ are chosen depending on the size of the datum and on the growth.
+ Maspero and Murgante \cite[Theorem~1.1]{MM26} prove it for the equation $u_t=-i|D|^\alpha u+|u|^2u_x$ with $0<\alpha<1$.
```

**Section 8.4**

```diff
- Let $\vth\in(0,1)$ and $B>0$.
- \emph{The number $J$.} For $r\ge2^{1/s}$ we consider the chain with
+ Let $\vth\in(0,1)$, $B>0$ and $\delta>0$.
+ \emph{The numbers $r$ and $J$.} We fix $r>2^{1/s}$ so large that $4/(r^s-2)<\delta$ and consider the chain with

- \xi_j=\xi_j(r)=1+rM_{j-1}\qquad(j=1,2,\dots) .
+ \xi_j=1+rM_{j-1}\qquad(j=1,2,\dots) .

- Its numbers $M_j=M_j(r)$ are defined recursively by \eqref{eq:chain}.
+ Its numbers $M_j$ are defined recursively by \eqref{eq:chain}.

- Hence $M_J(2^{1/s})\to\infty$ as $J\to\infty$.
- We fix $J$ such that $\vth M_J(2^{1/s})^s>1$.
- \emph{The parameters.} Let $L_0=\max_j\alpha_j$.
+ Since $r$ is fixed, $M_J\to\infty$ as $J\to\infty$.
+ We fix $J$ such that $\vth M_J^s-1>(B+2)(1-2r^{-s})$.
+ \emph{The other parameters.} Let $L_0=\max_j\alpha_j$.

- At the point $\zeta=0$, $\xi_j=\xi_j(r)$ we have $\gamma=1-2r^{-s}$.
- For $r>2^{1/s}$ this is positive, and it tends to $0$ as $r$ tends to $2^{1/s}$, while $G$ tends to $\vth M_J(2^{1/s})^s-1>0$.
- So we can fix $r>2^{1/s}$ such that at this point
+ At the point given by $\zeta=0$ and \eqref{eq:xir} we have $L_0=\frac1r$, $\gamma=1-2r^{-s}>0$ and $G=\vth M_J^s-1$.
+ By the choice of $r$ and $J$ we have at this point

- \gamma>0,\qquad G>(B+2)\gamma,\qquad\alpha_j<\tfrac12\quad(1\le j\le J) .
+ \gamma>0,\qquad G>(B+2)\gamma,\qquad4(L_0+\zeta)^s<\delta\gamma,\qquad\alpha_j<\tfrac12\quad(1\le j\le J) .

- The last condition holds because $\alpha_j=\frac1r<2^{-1/s}\le\frac12$.
+ Indeed, the third inequality is $4r^{-s}<\delta(1-2r^{-s})$, that is, $4<\delta(r^s-2)$, and the last one holds because $\alpha_j=\frac1r<2^{-1/s}\le\frac12$.

+ All these choices are independent of $\eps$.

- so $T\le\eps^{-C}$ for small $\eps$ with a constant $C$ that does not depend on $\eps$.
+ and by \eqref{eq:open} the exponent $4(L_0+\zeta)^s/\gamma$, which does not depend on $\eps$, is less than $\delta$.
+ So $T\le\eps^{-4-\delta}$ for small $\eps$.
```

**Section 9**

```diff
+ Here $\alpha_1=\frac12$, so these parameters lie on the boundary of the region \eqref{eq:region}, but (K1) and (K2) hold for them by direct computation.
```

**Provenance**

```diff
- \emph{Audit.} A second AI agent, which had no part in finding the proof, checked the proofs of Theorems~\ref{thm:main} to~\ref{thm:odd} line by line, with the task to refute them.
- It found no gap.
- It also read the proof of Theorem~\ref{thm:loss} twice and found no gap.
+ \emph{Audit.} A second AI agent, which had no part in finding the proofs, checked the proofs of Theorems~\ref{thm:main} to~\ref{thm:loss} line by line, with the task to refute them, and found no gap.

- The proofs of the theorems were not changed.
+ The same agent read the changed places and found no error.
+ In the audited version the time in Theorem~\ref{thm:loss} was $\eps^{-C}$, where $C$ depends on $B$ and $\vth$.
+ The order of the choices in Section~\ref{subsec:lossend} that gives the exponent $4+\delta$ was proposed by the auditing agent and checked by two other AI agents, one of which had found the proofs.
+ Nothing else in the proofs was changed.
```

**References**

```diff
+ \bibitem[Giu21]{Giu21} F.~Giuliani, \emph{Transfers of energy through fast diffusion channels in some resonant PDEs on the circle}, Discrete Contin. Dyn. Syst. \textbf{41} (2021), no.~11, 5057--5085; arXiv:2009.04228.

+ \bibitem[MM26]{MM26} A.~Maspero and F.~Murgante, \emph{One dimensional energy cascades in a fractional quasilinear NLS}, Arch. Ration. Mech. Anal. \textbf{250} (2026), no.~1, Paper No.~3; arXiv:2408.01097.
```

### B. `SHEET-TEXT.md`: `eaf1c7b5...` (13:15 UTC) and `26ea3853...` (13:46 UTC), from part (a) on

**(a) Section "Our progress" for `problems/p191-bourgain-s-optimal-nekhoroshev-type-stability-ti/problem.tex`**

```diff
- \emph{Theorem 3.} Theorem~1 also holds for odd data and for even data, that is, on \([0,\pi]\) with Dirichlet or with Neumann conditions.
- \emph{Theorem 4.} Part (ii) remains true if the solution is measured with a constant \(a'\in(0,a)\) in place of \(a\), however small \(a'\) is; then \(C\) also depends on \(a'/a\).
- For \(s=1\) this means: it does not help to measure the solution in a narrower strip.
+ \emph{Theorem 3.} Theorem~1 also holds for odd and for even data (Dirichlet and Neumann conditions).
+ \emph{Theorem 4.} For all \(0<a'<a\), \(B>0\), \(\delta>0\) and all small \(\varepsilon>0\) there is a trigonometric polynomial \(u_0\) with \(\|u_0\|_{a,s,p}\le\varepsilon\) whose solution satisfies \(\|u(t)\|_{a',s,p}\ge\varepsilon^{-B}\) for some \(0<t\le\varepsilon^{-4-\delta}\).
+ So for \(s=1\) it does not help to measure the solution in a narrower strip.

+ For \(p=1\) Theorems~2 and~4 show a sharp change at the exponent \(4\).

- If the solution is measured in a much weaker norm than the datum, there is a positive result: D.~Bambusi, Math. Z. 230 (1999), 345--387, Corollary~1.4, for \(\varphi'(0)\ne0\), Dirichlet conditions, all small data in certain spaces of entire functions, and the actions measured in a norm of \(H^1\) type.
+ If the solution is measured in a much weaker norm, there is a positive result: D.~Bambusi, Math. Z. 230 (1999), 345--387, Corollary~1.4, for \(\varphi'(0)\ne0\), Dirichlet conditions, all small data in certain spaces of entire functions, and the actions measured in a norm of \(H^1\) type.

- {\sloppy The proofs are written up in the paper ``Small analytic data for the cubic-quintic nonlinear Schr\"odinger equation on the circle: most, but not all, are stable for a long time'' (23 pages, 2026, \texttt{papers/}\allowbreak\texttt{p191-small-analytic-}\allowbreak\texttt{data-nls-circle.pdf}).
+ {\sloppy The proofs are written up in the paper ``Small analytic data for the cubic-quintic nonlinear Schr\"odinger equation on the circle: most, but not all, are stable for a long time'' (24 pages, 2026, \texttt{papers/}\allowbreak\texttt{p191-small-analytic-}\allowbreak\texttt{data-nls-circle.pdf}).

- A second AI agent, which had no part in finding the proofs, audited them with the task to refute them and found no gap.
+ A second AI agent audited them with the task to refute them and found no gap.

- So Theorems~1 to~3 were audited and reconstructed independently, and Theorem~4 was only audited.
+ Theorem~4 was only audited; its exponent \(4+\delta\) was proposed by the auditing agent and checked by two other agents.
```

**(b) Remark for the sheet P136 (no disk)**

```diff
- \emph{Remark} (22~December 2026; found by AI, audited and reconstructed independently by two other AI agents, not checked by a human).
+ \emph{Remark} (22~December 2026; found by AI, audited by a second AI agent and, except for the statement on the actions, reconstructed independently by a third one; not checked by a human).
```

**(c) Status files and README**

```diff
- P191: 'negative answer to one item of the sheet, all instead of most small data for equations without external parameters: for the NLS on the circle with a local analytic nonlinearity phi with nonzero second derivative at 0 (for example the cubic-quintic equation) and every Gevrey or analytic norm there are trigonometric polynomials of norm at most eps whose solution has norm at least A eps at some time t <= eps^(-4-delta), so the long stability times known for most data do not hold for all data; the exponent 4 is optimal for the l^1 norms, and measuring the solution in a narrower strip does not help; such a failure was expected (Bernier and Camps 2025), and in a much weaker norm Bambusi (1999) has a positive result for certain entire data; the stability time conjectured by Bourgain, nonlocal equations and Sobolev norms are not touched; 22 December 2026, passed hostile audit and blind reconstruction (the statement on narrower strips: audit only)'
+ P191: 'negative answer to one item of the sheet, all instead of most small data for equations without external parameters: for the NLS on the circle with a local analytic nonlinearity phi with nonzero second derivative at 0 (for example the cubic-quintic equation) and every Gevrey or analytic norm there are trigonometric polynomials of norm at most eps whose solution has norm at least A eps at some time t <= eps^(-4-delta), so the long stability times known for most data do not hold for all data; the exponent 4 is optimal for the l^1 norms; stronger form: for every given power of 1/eps there are data of norm at most eps such that the norm of the solution exceeds it at some time t <= eps^(-4-delta), even if the solution is measured in a narrower strip; such a failure was expected (Bernier and Camps 2025), and in a much weaker norm Bambusi (1999) has a positive result for certain entire data; the stability time conjectured by Bourgain, nonlocal equations and Sobolev norms are not touched; 22 December 2026, passed hostile audit and blind reconstruction (the stronger form: audit only)'

- verified (passed hostile audit and blind reconstruction; the statement on narrower strips passed only the audit), partial: a negative answer to the item "all (not most) data for equations without parameters" for the equation i u_t + u_xx = phi(abs(u)^2) u on the circle, phi real analytic with nonzero second derivative at 0, for example the cubic-quintic equation.
+ verified (passed hostile audit and blind reconstruction; the stronger form below passed only the audit), partial: a negative answer to the item "all (not most) data for equations without parameters" for the equation i u_t + u_xx = phi(abs(u)^2) u on the circle, phi real analytic with nonzero second derivative at 0, for example the cubic-quintic equation.

- If the solution is measured in a narrower strip, however narrow, the norm still exceeds every power of 1/eps at a time that is polynomial in 1/eps.
+ Stronger form: for every given power of 1/eps and every delta > 0 there are, for all small eps, data of norm at most eps such that the norm of the solution exceeds this power at some time t <= eps^(-4-delta), even if the solution is measured in a narrower strip, however narrow.

- The time is that of the last gate, the final version of AUDIT.md.
- It is due at 18:00 UTC (10:00 Pacific time);
- please correct the time if it comes earlier or later.
+ The time is that of the last gate, the final version of AUDIT.md (13:31 UTC, 05:31 Pacific time; BLIND.md is
+ from 12:42 UTC).
+ If AUDIT.md gets a later version with the comparison of the changed lines, please take the time of that version.

- date: '2026-12-22 10:00'
+ date: '2026-12-22 05:31'
```

**(e) Sentences that should not be used (AUDIT.md, Section 8)**

```diff
+ - "The norm of a solution exceeds every power of 1/eps".
+ True is: for every given power there are data whose solution exceeds it.
+ - "Theorem 4 was proved a second time independently." It was only audited.
```
