# P141, second hostile audit

Second referee, working alone, 22 December 2026, started 15:38 UTC.

- Audited file: `papers/p141-invariant-tori-positive-gibbs-measure.tex`, 16 pages, sha256
  `11f061245e39673c9a4dc5379805a561ccd0d1f32430d1a589ddae7d470e5cfd` (copy: `audit-second/paper-frozen.tex`).
  The pdf in `papers/` (sha256 `272f9e31a2be...`) has the same text as a fresh compilation of this file; no warning, no overfull box.
- Independence. Before the first verdict I have not opened `AUDIT.md`, `BLIND.md`, `NOTE.md`, `LOG.md`, `CONSTRUCTOR.md`,
  `SHEET-TEXT.md`, and not the scripts and texts in `audit/` and `code/`. I only copied the pdf files of four
  original sources (Bourgain 1998, Vittot-Bellissard 1985, Poeschel 1990 and 2002) from `audit/refs/`.

## 1. First verdict (sent 22 December 2026, before any text of the first audit was opened)

**VALID.** I read every line of Sections 1 to 11 and derived every step again. I found no error and no gap in the proofs of
Theorem 1 and Theorem 2. The theorem does what the sentence of Bourgain asks for, with "typical" read as "almost every". The
set in part (b) has positive but extremely small Gibbs measure; only part (c) is about typical data. The paper says this openly.

One small correction is needed in the bibliography (fix F1). It does not touch the mathematics.
The numbers in the last paragraph of the Provenance are compared with the first audit in Section 9 (after the first verdict).

## 2. Answers to the questions of the task

**Function spaces, Gibbs measure.** The data are in H^s, s < 1 - d/2, and g(H^s) = 1, g(H^{1-d/2}) = 0 (three series theorem or
the 0-1 law). The KAM scheme never uses a Sobolev norm. It works with the sup norm |y_n|/c_n, |theta_n|, |lambda_n| and with
the weights s_n = 1 + (c_V/2)(log(2+|n|))^gamma in the angles. This is possible since each u_n enters F only with the factor
v_n. The measure is really the Gibbs measure: Lemma 4 and Lemma 10 give a lower bound for g(T), and mu and g have the same null
sets because 0 < exp(-F) <= exp(C_H). For part (c) the density is also bounded below on T (|F| <= tau C_2 <= 1 there), so
mu(T^c) <= e^{C_H+1} g(T^c)/g(T). No mass cut-off is needed since H is bounded from below. d >= 2 makes no difference: V*u is
smooth for every distribution u in H^s.

**Measure estimate, order of the quantifiers.** The parameters are the lambda_n (that is xi_n) alone; y is a passive variable. For fixed k one
moves lambda_i with |k_i| maximal; k.omega changes by at least |t|/2, because the Lipschitz constants of the frequency
corrections add up to at most eta/8. So each set of bad lambda_i has diameter <= 4 alpha_nu. V, H are fixed first, then almost
every xi, then the set of data. Fubini is used on the compact set O_infinity, so lambda -> e_Y(Y_lambda) is measurable
(upper semicontinuous). The step from "mean value <= eta" to "almost every xi" is Markov plus eta = 4^{-i}, L_0 depending on i.

**Iteration.** sigma_nu = sigma_*(nu+1)^{-gamma/2} is summable if and only if gamma > 2, and log #K_nu = O(L_nu (log L_nu)^{1-gamma/2}) is o(L_nu)
if and only if gamma > 2. Both uses are correct. The worst factor in Gamma_nu is 1/c^(nu) = e^{3L_0/4}, once; 2 - 3/4 = 5/4 > 6/5.
The composed maps converge uniformly on O_infinity x T^{Z^d}; there is no loss of domain in this limit, because a point of O_infinity lies in all domains.

**Image measure.** Each Phi_nu preserves prod dy_n dtheta_n and changes exp(-sum y_n) by at most exp(kappa_nu). So
m(Psi_nu(K)) >= exp(-eta/8) m(K) for every nu, and the limit keeps this bound because m is upper semicontinuous on compact
sets under uniform convergence (Lemma 4(iii)). Absolute continuity of the limit map is neither proved nor needed.

**Flow, invariance.** The energy argument with the cut-off R is correct (signs checked, constant M never reaches 2M_0). Invariance
of mu follows from Liouville for the truncated systems and dominated convergence. (e) is the usual argument with Fourier coefficients on the torus.

**Non-ergodicity.** The paper itself says that for d = 1 (momentum) and for d <= 3, H = Q(|z|^2) (renormalized mass) non-ergodicity is trivial.
I checked the variances: sum n^2/lambda_n^2 is finite only for d = 1, sum 1/lambda_n^2 only for d <= 3. Theorem 2 answers the obvious objection for d = 1.

## 3. Line by line

| place | what I did | result |
|---|---|---|
| Section 1, setting | Hamiltonian structure needs v_n real; V -> tau V is H -> H(tau .); scaling to low temperature | correct |
| Lemma 3 (flow) | energy identity, bootstrap, uniformity in the truncation, (iii) | correct |
| Lemma 4 (measures) | Jacobian 1/(2 lambda_n), change of variables on the sections, upper semicontinuity | correct |
| (4.1), bracket | signs, also numerically (test T1) | correct |
| b_n (4.2), (4.3) | arg < pi/6, modulus <= (3C_n)^{1/2} < 2 C_n^{1/2}, difference of products | correct |
| Lemma 5 (counting) | derived again, both inequalities | correct |
| Table 1, (5.1) | rho_0 <= 1/8, rho_{nu+1} <= rho_nu/16, monotonicity | correct |
| (5.2)-(5.4) | tail 3L_nu/2, delta^{3/2} = e^{-9L_0/8}, tau C_2 <= eps_0 | correct |
| Lemma 6 (parameters) | all five factors; also evaluated numerically (Section 4) | correct |
| Prop. 7, step 1 | N_j l_j <= kappa_j, Schwarz constant 8m_j/r_j = l_j, Lipschitz 3/2, no connectedness needed | correct |
| step 2 | 3/8 alpha_nu, compactness of O_{nu+1} | correct |
| step 3 | homological equation, reality of chi, both Cauchy estimates, flow stays in D^1, injectivity | correct |
| step 4 | Taylor formula, tail e^{-sigma K/2} = eps_nu, constant 16 N Lambda | correct |
| step 5 | domains for the new modes, form of h_{nu+1}, size of P_{nu+1} | correct |
| Lemma 8 (survival) | union over the first bad step, diameter 4 alpha_nu, sum 4 eta/15 | correct |
| (8.1), Lemma 9 (limit) | derivative bound kappa_{nu-1}, telescoping, injectivity through Psi = Psi_nu o Upsilon_nu | correct |
| Lemma 10 (image) | induction over j, domains D_j | correct |
| Lemma 11 (dynamics) | bootstrap for y^nu, comparison with the truncated flow of Lemma 3(ii), independence from (P3) | correct |
| Section 10 | (b), (c), (d), (e), constants (1-eta/4)/(1+eta/4) >= 1-eta | correct |
| Section 11 | conservation of mass and momentum, null set argument, shift zeta, Remark 13 | correct |

## 4. Own numerical tests (one core; the proof does not use them)

- `check_params.py`: conditions (F0), (P1), (P2), (P3) in logarithmic form, with an upper bound for #K_nu and Theta that is sharp to
  leading order, c_V = 1, Case I. They hold for large L_0, as Lemma 6 says. Thresholds for log L_0 (value where my bound fails, value where it holds):
  d=1, gamma=3: 1e4, 3e4; d=1, gamma=4: 30, 300; d=3, gamma=3: 1e6, 1e8; d=2, gamma=5/2: 1e12, 1e15; d=1, gamma=2.2: 1e26, 1e30.
  The worst step is late: nu is about 17 log L_0 for gamma = 3 and 27 log L_0 for gamma = 5/2.
- `check_small_model.py`: (4.1) against the equation for u_n, five modes: difference 4e-10 (difference quotients). One averaging step with the modes
  -1, 0, 1: homological equation exact to 40 digits, new error divided by eps^2 constant (0.74), Jacobian determinant 1.
- `check_image_measure.py`: the measure of the image of a box under one averaging step, by change of variables and by hit or miss:
  0.55697 and 0.5564(8), against the lower bound e^{-kappa} m(K) = 0.357 (g = 0.3); similar for g = 0.1, 0.03.
- `check_resonance.py` (attempt to contradict (c), (d)): d = 2, resonant rectangle (0,0), (1,0), (1,1), (0,1), where the detuning
  xi_1+xi_3-xi_2-xi_4 is small with positive probability. The system is integrable, so sup and inf over all times are exact.
  Fraction of (xi, Gibbs data) for which all |u_n(t)|^2 stay within the factor 2 for all times: 0.05, 0.13, 0.67, 0.957, 0.995, 1.000 for the coupling 10, 1, 0.1, ..., 1e-4.
  This agrees with (c), (d), and it shows that a statement without small coupling cannot hold for most data in this form.
- `check_dynamics.py`: nine modes, v_n = e^{-|n|}, Gibbs data, time 1500. Coupling 0.1: all quotients |u_n(t)|^2/|u_n(0)|^2 in [0.93, 1.04], frequencies agree
  with lambda_n + lambda_n d[F]/dy_n up to 2e-4; coupling 0.01: [0.994, 1.004], 1.4e-6. So the error is of second order.
- Scaling argument: at size e^{-L} there are e^{o(L)} vectors k, so typical divisors are e^{-o(L)}, while the coefficient of e^{ik.theta} is at most e^{-c|k|_s}. The widths
  e^{-c|k|_s/2} have a finite sum. So resonances do not overlap for typical data at small coupling; no contradiction.

## 5. Source and problem sheet

- Bourgain, Publ. Math. IHES S88 (1998), p. 19 formula (3.2), p. 20 sentence with (3.9): quoted exactly (checked on the page images).
  He asks for "a typical multiplier as in (3.2)" and for "a part of phase space of positive Gibbs measure". Theorem 1(b) gives this for almost every xi, with a family of
  multipliers that contains small random perturbations of |n|^2. The restriction to real V^(n), to polynomial H bounded below and to gamma > 2 is an interpretation of "decays very rapidly".
- The sheet `problems/p141-invariant-tori-filling-set-positive-gibbs-measur/problem.tex` states the same theorems, assumptions and limits as the paper.

## 6. Quotations and credit

Checked with the original texts, correct: Bourgain 1998; Poeschel 1990 (Theorems A, B; Section 3 "arbitrary couplings"; Section 4); Poeschel 2002 (nonlinearity (4); Section 5
"shrink to zero very rapidly"); Vittot-Bellissard 1985 (p. 2; p. 6 with (11), (12)); BCGP24 Theorem 2.3, Remark 2.16, Section 6.2; BGR24 Definition 1.1; BMT19 Theorem 1.1;
Co24 Theorem 1.1 and (1.2); TL26 Theorem 1.2; BMP23 Theorem 1 and introduction; CGP24 Theorem 2.6; BC26 Theorem 2.21; DFP26 Theorem 1; OQ13 Section 1; Va97 Section 2;
Bo96 Proposition 6.104 (text of the preprint IHES/M/95/80); Bo06 Section 4 and Theorem 4.1 (text extraction).

Novelty. Ten arXiv queries and four web searches (invariant tori or KAM with Gibbs measure, almost periodic solutions with positive measure, papers that take up Bourgain's sentence)
gave no theorem on tori of positive Gibbs measure for (3.9) or another non-integrable NLS. The nearest results are the ones the paper cites. The open point on priority
for lattice systems (thesis of Vittot) is stated correctly. I also did not find the thesis (INSPIRE, HAL, the author's list of publications and his habilitation were searched).

## 7. Fixes

**F1 (needed, bibliography only).** The entry [Vi85] says that the thesis is cited from [VB85]. But [VB85] gives no title: its reference [56] reads
"M. Vittot, These (Universite de Provence, Marseille). Preprint CPT 85/P.1775, in preparation". The title comes from the references of [Po90].

Old:
```
We could not find a copy and cite it from \cite{VB85}.
```
New:
```
We could not find a copy. The title is taken from the references of \cite{Po90}; \cite{VB85} cites the thesis without a title, as preprint CPT-85/P.1775, in preparation.
```

## 8. Not checked

- The thesis [Vi85] (not found), the full texts of [FSW86], [MV97], [Bo05]. The statements about them are second hand; the paper says so.
- The proofs in the cited papers. The proof of Theorems 1 and 2 does not use them.
- Whether the Gibbs measure of T in part (b) could be bounded below by a reasonable number. The constants of the text give an absurdly small number.
- Completeness of the literature search.
