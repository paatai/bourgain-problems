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

## 9. Comparison with the first audit (written after the first verdict)

Files opened after the first verdict (first 8 digits of the sha256): `AUDIT.md` cae2ebd1, `BLIND.md` 9065708e, `NOTE.md` 47d2dee5, `LOG.md` f0f0b907,
`CONSTRUCTOR.md` e7ecb187, `SHEET-TEXT.md` edcdcb60, the scripts in `audit/` and `code/`. The version of Sections 1 to 8 that was sent with the first verdict is
kept in `audit-second/AUDIT-SECOND.first-verdict.md` (sha256 f00ab6e6...). Sections 1 to 8 have not been changed since.

**9.1 Verdicts.** They agree. The first audit found the notes VALID WITH MINOR FIXES (literature, credit, wording) and the final paper VALID after changes of wording.
After the comparison I read the paper once more from the beginning to the end, and then the proofs (Sections 2 to 11) one more time with every constant. I found no error and no gap.

**9.2 Found by the first audit, not in my list.**
- Low temperature needs H >= 0. The abstract said this wrongly in an earlier version; it was corrected before my audit. The counterexample of the first audit
  (H = |z|^4 - K|z|^2(z + z^bar), K large: the minimum of the energy is not at 0, so the measure concentrates away from 0) is right, and the present wording is right.
- The triviality of non-ergodicity for d = 1, and for d <= 3 with H = Q(|z|^2). The paper contains it, and I checked it (Section 2).
All required changes of AUDIT.md, 11.6 (items 1 to 5) and 11.7, are in the paper, in the sheet, in the README and in the two yaml files.

**9.3 Found by me, not in the first audit.** Fix F1. The tests of the image measure, of the resonant rectangle and of the dynamics (Section 4). A complete check of BLIND.md (9.6).
The data of all journal entries of the bibliography agree with Crossref, also the issue number of [Po02], which the first auditor could not check.

**9.4 Is the Provenance true?** I checked it sentence by sentence against the files. Yes.
- "After that only the wording was changed ... in the abstract, in Theorem 2 and in this section": the comparison of the version that the first auditor read (sha256 39d3dcdf...)
  with the present one shows changes only there: in the abstract the low temperature clause; in Theorem 2 "for P-almost every xi" and "with probability at least 1 - eta"; in the Provenance.
- "a weaker form of Theorem 2, namely that it is not true that almost every mu_b is ergodic": this is part (c) of the notes. (The notes also have a statement on invariant subsets of T. It is
  not in the paper. So "stronger" refers to the set of levels. No change is needed.)
- Three-mode test: `code/step_check.py`; vector fields equal up to 2.2e-16, one averaging step with error O(g^2), determinant 1.
- Blind reconstruction: it saw (a), (b), (e), and (c) only for H(tau z, tau z^bar); variables u_n, norm by the sum of the coefficients, divisors without a counting lemma. As the paper says.

**9.5 (P1)-(P3).** `audit/final_params.py` gives again exactly its stored output. My own program on the same five choices (`audit-second/check_params_compare.py`); in each cell log L_0 where the conditions
fail / hold for the first time on the grid:

| (d, gamma, c_V, eta, m) | first auditor | my program |
|---|---|---|
| (1, 3, 1, 0.1, 0) | 1e4 / 3e4 | 1e4 / 3e4 |
| (1, 4, 1, 0.1, 100) | 30 / 100 | 100 / 300 |
| (2, 4, 1, 0.01, 2) | 1e3 / 3e3 | 1e3 / 3e3 |
| (3, 6, 0.5, 0.1, 0) | 100 / 300 | 300 / 1e3 |
| (1, 5/2, 1, 0.1, 1) | 1e10 / 1e11 | 1e10 / 1e11 |

The two differences come from my cruder upper bound for #K_nu (closed formula for Theta instead of a table; second line, log L_0 = 100: max log #K_nu/L_nu <= 0.28 against 0.21). His range of nu contains the worst nu. So the two last sentences of the Provenance (3*10^4 for gamma >= 3, 10^11 for gamma = 5/2) are correct
for these five choices. They are not bounds for all d: for d = 3, gamma = 3, c_V = 1 my bound fails for log L_0 = 10^6 and holds for 10^8. The paper does not claim more than the five choices.

**9.6 BLIND.md.** The files show no earlier check of this text by anybody else. I read it completely: Section 3 (flow), Section 4 (Theorem K implies (a), (b), (c)), Lemmas 1 to 6, Proposition 7,
Section 8 (K1), Section 9 (K2). I found no error and no gap. It is a different proof: other variables, another norm, small divisor bounds of product type, no counting lemma.
So parts (a), (b), (e), and (c) for tau V, have two complete proofs. Theorem 2, part (d) and the case of low temperature rest on the paper alone.

**9.7 Sheet and public texts.** The sheet contains the blocks of SHEET-TEXT.md word for word. README (lines 42 and 218), `project_status.yaml` (line 14) and `recorded_results.yaml` (line 338) state the result correctly.

**9.8 More searches for an earlier theorem** (`audit-second/refs/search/`): 19 more arXiv queries and 4 more web searches, no hit. H. H. de Jong (thesis, Groningen 1999, Section 1.5) knows
[VB85], [FSW86] and Poeschel's work and writes that these tori "are exceptional from the point of view of statistical mechanics", because the total energy is finite. P. Perfetti (Math. Phys. Electron. J. 9 (2003), no. 1) needs
frequencies that tend to infinity. This agrees with the picture that the paper gives.

## 10. Final verdict

**VALID.** Two independent audits agree. For (a), (b), (e) and the first variant of (c) there is also a second proof. One fix is needed, F1 (bibliography). Nothing in the mathematics has to be changed.

### F1, complete wording

Entry [Vi85]: old and new text in Section 7. The Provenance says that after the reading by the first auditor only the abstract, Theorem 2 and the Provenance were changed. With F1 this needs one more
sentence, F1b, or the paragraph O3 below, which contains it.

**F1b (only if F1 is applied without O3).**
Old: `in the abstract, in Theorem~\ref{thm:levels} and in this section.`
New: `in the abstract, in Theorem~\ref{thm:levels} and in this section. The entry \cite{Vi85} was corrected later.`

### Optional suggestions (no errors)

All texts were tested on a copy with `audit-second/fixes_on_copy.py IN.tex OUT.tex F1 O3` etc.; the paper itself was not touched. No warning, no overfull box.
Pages: F1+F1b 16; F1+F1b+O2 16; F1+O3 16; F1+O2+O3 17; every combination with O1 17. (The sheet and the README say "16 pages".)

**O1, credit for part (a).** The paper cites nobody for the Gibbs measure of NLS and its invariance. A reader from this field will expect it.
Old: `are those of \cite{Po90}. Specific to the present problem are`
New: `are those of \cite{Po90}. Part (a) of Theorem~\ref{thm:main} is routine, since $V*u$ is smooth; for the local equation on $\T$ the Gibbs measure was constructed in \cite{LRS88}, and its invariance was proved in \cite{Bo94}. Specific to the present problem are`
New entries (data confirmed by Crossref; I have not read the two papers), before [Bo96] and before [MV97]:
```
\bibitem[Bo94]{Bo94} J.~Bourgain, \emph{Periodic nonlinear Schr\"odinger equation and invariant measures}, Comm. Math. Phys. \textbf{166} (1994), no.~1, 1--26.

\bibitem[LRS88]{LRS88} J.~L.~Lebowitz, H.~A.~Rose and E.~R.~Speer, \emph{Statistical mechanics of the nonlinear Schr\"odinger equation}, J. Stat. Phys. \textbf{50} (1988), no.~3--4, 657--687.
```

**O2, Provenance, name the five choices.**
Old: `for five choices of $(d,\gamma,c_V,\eta,m)$`
New: `for the five choices $(1,3,1,\frac1{10},0)$, $(1,4,1,\frac1{10},100)$, $(2,4,1,\frac1{100},2)$, $(3,6,\frac12,\frac1{10},0)$, $(1,\frac52,1,\frac1{10},1)$ of $(d,\gamma,c_V,\eta,m)$`

**O3, a paragraph on this audit in the Provenance.**
Old: `\emph{Changes after the audit.}`
New:
```
\emph{Second audit.} A fourth AI agent, which had no part in the earlier work on this problem, checked this paper line by line before it had read the notes or the first audit, and found no error in the mathematics. It also read the blind reconstruction and found no error in it. Its only correction concerns the entry \cite{Vi85} of the bibliography.

\emph{Changes after the first audit.}
```
If O1 is applied too, add at the end of the first paragraph (O3b): `The credit for part (a) of Theorem~\ref{thm:main} was added on its suggestion.`

**O3 for the sheet**, last paragraph.
Old: `including Theorem~2, and found no error. The paper is not refereed, and no human has checked it.`
New: `including Theorem~2, and found no error. A fourth AI agent then made an independent audit of the final paper. It gave its verdict before it had read the first audit, and it found no error in the mathematics. The paper is not refereed, and no human has checked it.`

**O4, lattices.** One could add L. Chierchia and P. Perfetti, J. Differential Equations 116 (1995), 172-201 (infinitely many rotators, fast growing frequencies), which the first audit lists. These data are also Gibbs-null.

**Final version** (22 December 2026): `papers/p141-invariant-tori-positive-gibbs-measure.tex`, sha256 `a401294104b8a77ef7e78f0a2a65ed0f7323068ac2179caadeac871e2f9f2cbd`, 17 pages; byte-identical with the audited file after F1, O1, O2, O3 and O3b (`audit-second/fixes_on_copy.py`). Correction to the page remark in this section: only the sheet gave a page number, the README gives none.
