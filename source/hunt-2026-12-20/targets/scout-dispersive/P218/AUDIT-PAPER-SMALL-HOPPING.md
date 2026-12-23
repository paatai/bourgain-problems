# AUDIT-PAPER-SMALL-HOPPING: referee report on the paper as printed

Paper: `papers/p218-almost-periodic-solutions-small-hopping.tex`, "Almost-periodic solutions of the nonlinear random Schroedinger equation for small hopping".
Referee: the AI agent that wrote AUDIT5B.md (second hostile audit of Theorems A, B) and AUDIT5C.md. No human has checked this report.

## 1. Versions

| file | time (22 Dec 2026, UTC) | sha256 | use |
|---|---|---|---|
| paper, start version | 15:11 | `be86915b48a40119...` (107320 bytes, 25 pages) | read line by line, every formula recomputed |
| paper, with the fixes of AUDIT5B | 15:26 | `f6a93f2acb80f7ef...` (112180 bytes, 26 pages) | diff with the first one; 17 changed places, all read and checked |
| paper, with the blind reconstruction | 15:41 | `94081ec245794895...` (112705 bytes, 26 pages) | diff: only "Provenance" changed. **F1-F18 refer to this version** |
| paper, with F1-F18 | 16:26, 16:28 | `9c7cb96cb835...`, `5c026e759513...` (118537 bytes, 27 pages) | diff, see Section 7. **F19-F26 refer to the version of 16:28** |
| paper | 16:43 | `687fe780aa6c4678...` (119097 bytes, 27 pages) | contains F1-F26, see the end of Section 7 |
| **paper, present version** | 17:11 | `8cf1a1317cfc...` (119109 bytes, 27 pages) | one changed place; **one open fix, F27 (credit), see Section 9** |
| audited text | frozen 14:10 | `a0b25a68b0db4fcd...` | `audit5/CONSTRUCTOR5-frozen-1410.md` |
| sheet text | 15:07, 15:44, 15:52 | `9757d75c3a49970c...`, `d1951d543e25e6d1...`, `85a7b77d47be9108...` | `SHEET-TEXT-5-without-D.md`; the version of 15:52 corrects the credit for Liu and Wang (see F17) |
| sheet text, third version | 16:36 | `2fcb04a5...` | contains S1-S6, see Section 6 |

Frozen copies are in `audit5b/refs/` (not in git). Each version compiles without a warning, without an undefined reference and without an overfull box; I looked at pages 1, 4, 5, 22. The PDF in `papers/` of 16:43 has the same text as my compilation of the final version.
All labels, citations and the 30 items of the bibliography of the final version are consistent (script check: no citation without entry, no entry without citation).

**Verdict (details in Section 8): no gap and no error in any statement or proof. The version 94081ec2 was VALID WITH MINOR FIXES (wording, credit, three small imprecisions; no estimate and no constant changes). The version 687fe780 contains all these fixes: VALID. Added at 17:28 UTC: a credit is missing in all versions, see F27 in Section 9; the mathematics is not affected.**

## 2. Statements against the audited text

"Same" = same content. The numbering is the same as in the audited text.

| statement | comparison | result |
|---|---|---|
| Theorem A (a)-(d) | same. (b) has in addition `sup sum (1+|x|)^n |U_x|^2 < infinity`, which is the decay statement of the source. "independent, densities <= D_0, supports in [-V_*,V_*]", not identically distributed: correct, only this is used | OK |
| Theorem B | same. "real analytic", decay `C e^{-|x|/2}` with C = C(V): proved in 7.2 | OK |
| "eps_0 depends only on d, D_0, V_*" | correct: eps_0 enters in Lemma 3, in q <= e^(-5), and in (N1), (N2); never through p, lambda, b | OK |
| null set independent of lambda, p, b (text after Theorem B) | the writer's own remark. Correct: scaling reduces to lambda in {-1,0,1}, and then there are countably many cases; (c), (d) are invariant under scaling | OK |
| Lemma 1 (D_1 = 1+4D_0, q = 2dD_1 sqrt(eps)) | same as the source with new names | OK |
| Lemma 2 (C_psi) | same | OK |
| Lemma 3 (a)-(c), Lemma 4 | same; M^[j] is written out | OK, also numerically (Section 3) |
| Lemma 5 (i)-(v) | same constants; the statement for families G_t is explicit now | OK |
| Prop. 6 | same; kappa_0 >= 400 is an *absolute* constant now. Correct, because d, b, the box and C_psi enter only through Q | OK |
| Lemma 7, Lemma 8 | same; T_m is estimated in four parts | OK |
| Prop. 9 | same; kappa_1 = 3d+3 and kappa = kappa_0(kappa_1+1) are explicit | OK |

## 3. Proofs as printed

I recomputed every displayed formula by hand. In addition `audit5b/p1_paper_checks.py` (output `.out`, one core, half a second) tests formulas in the form in which they are printed:
(A) the homological equation (4.7)-(4.11) with the bracket (3.2), exact polynomial arithmetic, 20 random cases with b = 2, 3 sites, |k_i| <= 3: residual 2e-15, F is real at real points, gauge invariant and has purely imaginary coefficients, as claimed;
(B) Lemma 4 in d = 1, 2, eps = 3e-7: unitarity and formula for M^[j] to 4e-16;
(C) the scales of 5.1 for d = 1..6, m = 1..60, Theorems A and B: (5.1), n_m <= 10, (5.2), rho_m, s_{m-1}-s_m = 16 sigma_m, exponent of (E3) <= -2: all true;
(D) rho_1 < 10^(-10000).

**Second complete reading (finished 15:59 UTC, version 94081ec2, from the first line to the last, again with every formula recomputed by hand):** no gap, no error. New are only the wording remark F16 and the credit fix F17.

| place | what is new against the source | check |
|---|---|---|
| 2.2, Lemma 2, Step 1 | measurability of Sigma through projections P_n | OK |
| 2.3 | compactness of {(V_B',E)}: (2.7) bounds the resolvent, so the limit energy is not in the spectrum | OK |
| 2.4 | short computation with a = ct/(1+c) | OK |
| 3.2, (3.7) | convexity in the exponent of the weight | OK |
| 4.2, (4.6) | absorption rule; fixes kappa_0 | OK |
| 4.2, Step 2 | F = iF_*, all signs; count 1+4n+16n^2 <= 21|Lambda|^2; diameter 3.2 gamma <= 4 gamma | OK |
| 4.2, Step 3 | facts (F1), (F2) with Q^2, Q^3, Q^4; bootstrap (1)-(4) with mixed divisors; Lipschitz bounds with |k.d omega| <= 2K|d xi| | OK |
| 4.2, Step 4 | Taylor formula with (1-t)[R]+tR; 3 beta^1.3 <= beta^(5/4) | OK |
| 5.1 | table of constants; no circle: kappa_0, kappa_1, kappa, eps_0, then L | OK |
| 5.4-5.9 | four parts of T_m for all p >= 1 and both weights; (N1), (N2) with 1/100+1/100; boundary terms; step m -> m+1 | OK |
| 6 | (E1)-(E3); union over all possible choices of the sites; exponent 2d+1+2b-kappa b/100 <= -2 | OK |
| 6, "Measurability" (new, 15:26) | induction: the sets Pi_m, Pi_m^+ are Borel in (V,tau,xi) after removal of a null set. Every step holds: finite linear systems with a unique solution, limits of polynomials, continuous eigenvalues; for the stage m+1 the null set depends only on V off S_m, so it stays null | OK |
| 7.1, 7.2 | downward induction for (7.3); l^2 convergence with (7.5), (7.6) | OK |
| 7.3-7.5 | limit in the integral equation; k.omega != 0; injectivity 0.286 Delta > Delta/100; Fourier-Bohr coefficients | OK |
| 7.6 and remark "many tori" | the time mean of |u_{j_i}|^2 depends only on the torus and gives tau_i up to C delta_i; the product of the numbers min(1, 2C delta_i) is 0 | OK |
| 1.5(5) (new, 15:26) | "the first and largest squared amplitude rho_1 is smaller than 10^(-10000)". rho_1 = tau_1 beta_1^(8/3) = tau_1 L^(-16 kappa/3) with kappa >= 2800, L >= 40, so rho_1 < 10^(-23000). "Largest": rho_{m+1} <= 2 beta_m^0.4 rho_m | OK |

## 4. Abstract, introduction, credit, quotations, limits, Provenance

**Abstract and 1.2.** The statement in the abstract is exactly Theorem A. One sentence is too strong ("These values do not enter the operator ...", fix F4). The limits are stated in the abstract (sites depend on V, extreme sparsity, no full dimension).

**1.4 (idea of proof), 1.5 (limits).** Correct. 1.5 contains all limits that I had asked for. Small changes: F6, F11.

**Quotations.** I compared all quotations with the sources: BW08 (journal PDF, p. 2, 7, 8), AF88, HS26 p. 3 and 4, JKA10 p. 2, FKS12 5.1, LSZ25 p. 3, CSZ26 p. 2, Yu12 p. 3, Au22 3.1, abstract of FSW86; the theorem numbers of FLS15, LW24, SW26. All are correct. Bo06: text correct, but I could not check the page number 184. Description of CLZZ26: I read the same two pages (publisher's preview); the description is correct.

**Credit: FSW86. This is the only serious point of this report.** The paper says that it could not read FSW86. The publisher shows the first two pages of FSW86 and of FSW86b without a subscription (addresses in `audit5b/refs/preview-urls.txt`). I read them, and also two later papers of the same authors. Result:

1. FSW86, p. 248, equation (1.1): `q_j'' = -omega_j^2 q_j + sum_i f_ij (q_i - q_j) - dU/dq_j`, with random omega_j^2 **and a random linear coupling f_ij of neighbours**. "The most interesting case for crystal physics corresponds to omega_j = 0." So the class of systems in the introduction of FSW86 contains an analogue of the hopping.
2. FSW86b, p. 257, equation (2): the Hamiltonian contains `sum a (q_i - q_j)^2 + b (q_i - q_j)^4 + ...`. Again a linear coupling.
3. Yuan (Yu12, p. 1-3) reports: the theorem of FSW86 is for a diagonal linear part with frequencies that are "weakly correlated, e.g., to be i.i.d."; for strong disorder one passes to the eigenfunctions; "Theorem 1 shows that for `most' omega there is an invariant torus of (1.6)"; and the theorem "can also be applied" to the NLS with -Delta+v (his (1.18)), "See Section 4.2 in [9]".
4. Benettin, Froehlich, Giorgilli, CMP 119 (1988), p. 96: "It has been shown in [4] that rather realistic models of classical, anharmonic disordered crystals can be cast in this form. (This follows from the methods of [3].)" Here [4] = FSW86, [3] = localization, "this form" = independent frequencies plus a rapidly decaying anharmonic coupling.
5. **On the other side:** C. E. Wayne, an author of FSW86, CMP 127 (1990), p. 480: "In [FSW, BV, and P1], for instance, infinite dimensional invariant tori were constructed for some approximate models of anharmonic, disordered, crystals. More recently, in [AF and AFS], bifurcation theory ideas were combined with accelerated convergence techniques to prove the existence of periodic orbits in other, more realistic, models of these phenomena." [AF], [AFS] treat -Delta+V.
6. J. Froehlich, another author, in AF88 (received October 1987), remark (2) of the introduction, for equations with -Delta+V: the problems with quasi-periodic solutions "are certainly harder than those analyzed in this paper, though not hopelessly, difficult. Some rather conventional steps in this direction have already made in [9, 10]", [9] = FSW86.
7. Bourgain and Wang, who quote details of FSW86, call an extension of its method "not feasible", because no Diophantine property of the eigenvalues is known.

Conclusion: 5-7 are strong evidence that FSW86 does not settle eps != 0 (the eigenvalues are not independent). But 1-4 show that FSW86 *considers* a linear coupling and may contain a claim. So two sentences of Section 1.3 must be changed: "In [FSW86, FSW86b, Po90] the linear part is diagonal" is not correct for the models of FSW86 and FSW86b, and the reservation must be more precise (F1, F2, F3). The evidence for the novelty becomes better by this, because items 5 and 6 are statements of authors of FSW86. A person should read Sections 1-2 and 4.2 of FSW86 before a claim of priority.

**Credit: CLZZ26.** The paper says that the full text should be read, but not why. For p = 1, in the basis of eigenfunctions of H, equation (1.2) has the linear part sum mu_j I_j with fixed mu_j and a quartic term with exponentially decaying coefficients. CLZZ26 treats `sum v_j I_j + sum I_j^2 + P` for *every* fixed (v_j). It is not clear whether P may be of this kind (at resonant pairs of sites the quartic form is not close to sum I_j^2). If yes, then CLZZ26 (September 2026) would give more than Theorem A for p = 1, namely tori of full dimension. The reader must be told (F2b).

**Credit: Liu-Wang (LW24).** The published version (Comm. Math. Phys. 405 (2024), 272; free copy: par.nsf.gov/servlets/purl/10580475) contains more than the preprint arXiv:2201.00173 of 2022: Section 7, Theorem 7.1, gives quasi-periodic solutions with b frequencies for a fixed potential and for **every d**, if H is localized and satisfies the estimates of Wegner and Minami; by Remark 16 these assumptions "are satisfied in arbitrary dimensions at high disorder". I read Theorem 1.1, Remark 1 and Section 7. The excluded event has probability <= epsilon for every given epsilon > 0, so the union over epsilon = 1/n gives almost every V, with a smallness of the nonlinearity that depends on V. So Theorem B is essentially known for *every* d (for identically distributed V_x), not only for d = 1. Theorem A is not touched, because the number of frequencies is finite there. The sheet text was corrected at 15:52 UTC, the paper not yet: fix F17.

**Newer literature.** Search of arXiv on 22 December 2026, 15:50 UTC (titles and abstracts "full dimensional", "KAM tori", "without external parameters", "short range"): Dolgopyat-Fayad-Paradela arXiv:2605.15928 and Cong-Ding-Zhang-Zhao arXiv:2607.10259 construct full-dimensional tori for long-range interactions. In both the linear part is diagonal and the frequencies are the parameters (for uncountably many frequency vectors, no measure statement). No hopping. They may be cited, but need not be. No paper on almost-periodic solutions of (1.2) with eps != 0 was found.

**1.6 and Provenance.** See F5, F6. The new paragraph on the blind reconstruction (15:41) is clear about its scope (only Theorem A). The version of 15:26 announced *two* reconstructions, the version of 15:41 reports only one.

**The blind reconstruction, `BLIND6-B.md` (added 16:01 UTC).** The paper says that this agent "proved (a) to (d)". To confirm this I read the whole text, after my own audit was closed, and recomputed its estimates. Result: it is a complete proof of Theorem A (a)-(d), and I found no error in it. Checked in detail: Lemma 1 (fractional moments); Lemma 2 (E Q_A(x,y) <= C_2 e^{-2|x-y|} by the substitution v = v(E)); Lemma 3 (good sites, |v(A)| >= |A|); Lemma 4 (complex t, S^T S = 1); the addition of a mode (0.39, 1.1, 2500/5000 + 0.39 < 0.9); all signs of the homological equation; the tails of F through Q_A in the annulus A_n and the Neumann series with (6.1); the formula for P^+ and the exponent 2 - 1/20 - 2/3 = 5/4 + 1/30; Lemma 5 with |dE/dt_i| <= 1/100 for the eigenvalue branches (antisymmetry of S^T dS); gamma_n/beta_n = mu_n^(12/5000); the union over the choices of sites; convergence, injectivity from the inside coordinates, limit in the equation, Fubini and Borel-Cantelli for (d). So the theorem has two proofs that differ in all technical parts (weighted majorant norm against sup norm; ten KAM steps per mode against one; Lipschitz against analytic dependence on the parameters; eigenfunctions of a box against the correlator). The description in the paper is correct, with one exception: "candidates for the new sites from finite deterministic lists" is not a difference, because the paper uses such lists too (Section 5.2); the difference is that the lists are short (about n candidates for the n-th site): fix F6(c). A by-product of the second proof, which the writer may mention: its sites satisfy |j_n| <= C n^2 L (5/4)^n, so B(0,R) contains of the order of log R of them, not only log log R, and |U(theta)_x| <= exp(-c|x|/(log|x|)^2) for large |x| (from 9.6 there: |U_x| <= r_n^+ <= exp(-(5L/3)((5/4)^n - 1)) for |x| > l_n^+). This is my own reading of its formulas; nobody else has checked it.

## 5. List of fixes

Old texts are quoted exactly from the version 94081ec2; each occurs exactly once. Class A = should be done before publication; B = minor; C = optional or trivial. **No fix changes the mathematics.** All fixes together are in `audit5b/paper-fixes-for-94081ec2.diff` (`patch p.tex < file`; the result compiles without a warning, 27 pages). The facts for F5 and F6(b) were confirmed by the coordinator at 16:26 UTC.

### Class A

**F1. Section 1.3, line 135, reservation on FSW86.**
Old:
```
We have to make a reservation about \cite{FSW86}, which we could not read. Its abstract says: ``Our general concepts and techniques extend to other systems, such as disordered, nonlinear Schr\"odinger equations, or randomly coupled rotors.'' According to Yuan \cite[p.~3]{Yu12} the theorem ``can also be applied to the discrete nonlinear Schr\"odinger equation with a random potential'', with the linear part $-\Delta+v$ and a nonlinearity of convolution type; he refers to Section~4.2 of \cite{FSW86}. We do not know what is proved there. Later authors do not regard the case $\eps\neq0$ as settled.
```
New:
```
We have to make a reservation about \cite{FSW86}, of which we could read only the abstract and the first two pages. The equations of motion in its introduction contain a random linear coupling of neighbouring oscillators, that is, an analogue of the hopping, and so does the Hamiltonian on the second page of \cite{FSW86b}. The abstract says: ``Our general concepts and techniques extend to other systems, such as disordered, nonlinear Schr\"odinger equations, or randomly coupled rotors.'' According to Yuan \cite[p.~1--3]{Yu12} the theorem of \cite{FSW86} is formulated for a diagonal linear part with ``weakly correlated'' frequencies; for strong disorder it is applied after a passage to the eigenfunctions of the linear part, and it ``can also be applied to the discrete nonlinear Schr\"odinger equation with a random potential'', with the linear part $-\Delta+v$ and a nonlinearity of convolution type; he refers to Section~4.2 of \cite{FSW86}. In \cite[p.~96]{BFG88} one reads that in \cite{FSW86} ``rather realistic models of classical, anharmonic disordered crystals'' were brought into the form of uncoupled oscillators with independent frequencies and an anharmonic coupling of short range. So \cite{FSW86} may contain a claim for $\eps\neq0$. We do not know what is proved there and, in particular, how the small divisors of the eigenvalues, which are not independent, are treated. Later authors, among them two authors of \cite{FSW86}, do not regard the case $\eps\neq0$ as settled. Wayne \cite[p.~480]{Wa90} writes that in \cite{FSW86} and in two other papers ``infinite dimensional invariant tori were constructed for some approximate models of anharmonic, disordered, crystals'', in contrast to the ``periodic orbits in other, more realistic, models'' of \cite{AF88} and its second part. Fr\"ohlich writes in \cite{AF88}, directly after the words on quasi-periodic solutions that are quoted above: ``Some rather conventional steps in this direction have already made in [9, 10]'' [sic], where [9] is \cite{FSW86}.
```
New entries of the bibliography:
```
\bibitem[BFG88]{BFG88} G.~Benettin, J.~Fr\"ohlich and A.~Giorgilli, \emph{A Nekhoroshev-type theorem for Hamiltonian systems with infinitely many degrees of freedom}, Comm. Math. Phys. \textbf{119} (1988), 95--108.
\bibitem[Wa90]{Wa90} C.~E.~Wayne, \emph{Periodic and quasi-periodic solutions of nonlinear wave equations via KAM theory}, Comm. Math. Phys. \textbf{127} (1990), 479--528.
```
(The first pages of both are shown by the publisher; addresses in `audit5b/refs/preview-urls.txt`. The writer should read them himself before he quotes.)

**F2. Section 1.3, line 131.**
Old: `In \cite{FSW86,FSW86b,Po90} the linear part is diagonal, its frequencies are independent random variables, and they are the parameters.`
New: `In \cite{Po90}, and in the theorem of \cite{FSW86} as it is quoted in \cite[Theorem~1]{Yu12}, the linear part is diagonal, its frequencies are independent (in \cite{FSW86}: ``weakly correlated'') random variables, and they are the parameters.`

**F2b. Section 1.3, line 131, CLZZ26.** After `no hopping term is mentioned there.` insert:
`If $p=1$ and $H$ is written in the basis of its eigenfunctions, then \eqref{eq:nls} also gets a diagonal linear part $\sum_j\mu_jI_j$ with fixed $\mu_j$, and a quartic term with exponentially decaying coefficients. We do not know whether the theorem of \cite{CLZZ26} can be applied to this form of the equation. If it can, it gives tori of full dimension for $p=1$.`

**F3. Section 1.3, last paragraph.**
Old: `The papers \cite{AM93}, \cite{FSW86}, \cite{FSW86b}, \cite{GSW23} and \cite{Po02} are known to us only from their abstracts or from the descriptions in other papers.`
New: `Of \cite{BFG88}, \cite{FSW86}, \cite{FSW86b} and \cite{Wa90} we read the abstracts and the first two pages. The papers \cite{AM93}, \cite{GSW23} and \cite{Po02} are known to us only from their abstracts or from the descriptions in other papers.`

**F4. Abstract, line 71.**
Old: `These values do not enter the operator that governs the other modes, and one new site at a time is excited, outside a growing box.`
New: `Up to small corrections, these values do not enter the operator that governs the other modes, and one new site at a time is excited, outside a growing box.`
(Reason: the normal form contains M(xi), which depends on the parameters. Section 1.4(2) says it correctly.)

**F5. Section 1.6, line 168.**
Old: `The present proof was found independently of \cite{CP2} and does not use these papers.`
New: `The agent that found the present proof had not seen \cite{CP2}; it had received a short sketch of another strategy, which the proof does not follow. The proof does not use these papers.`
(Reason: Section 8 of the audited text answers to a sketch of the coordinator: twist by amplitudes, gauge invariance, near and far blocks. So "independently" needs this explanation. **The coordinator has to confirm the facts.**)

**F6. Provenance.** (a) After `explicit values of $\kappa_1$ and $\kappa$, and Table~\ref{tab}.` insert: `One of the two auditors then compared this paper with the audited text and recomputed every formula as printed. This audit found no gap and no error.`
(b) The result of the second reconstruction, also if it failed or was stopped, must be reported in one sentence.
(c) (added 16:01 UTC) Old: `and with candidates for the new sites from finite deterministic lists.` New: `and with only about $n$ candidates for the $n$-th site.`
(d) (added 16:01 UTC, optional) After this sentence: `One of the two auditors read this second proof and found no error in it.`

**F17 (added 16:00 UTC). Section 1.3, lines 131 and 139, credit for Theorem B.**
Old: `For $d=1$ Liu and Wang \cite[Theorem~1.1]{LW24} construct quasi-periodic solutions with every finite number of frequencies for every $\eps\ne0$, outside an event of small probability. For $\Z^d$ and small $\eps$ see Geng, Sun and Wang \cite{GSW23}.`
New: `Liu and Wang \cite{LW24} construct quasi-periodic solutions with every finite number of frequencies, outside an event of small probability: for $d=1$ and every $\eps\ne0$ \cite[Theorem~1.1]{LW24}, and in the published version also for every $d$ in the localized regime, in particular for small $|\eps|$ \cite[Theorem~7.1 and Remark~16]{LW24}; the preprint of 2022 has only $d=1$. For small $\eps$ see also Geng, Sun and Wang \cite{GSW23}.`
Old: `Theorem~\ref{thm:B} belongs to this group. It is a by-product of the proof of Theorem~\ref{thm:A}, and for $d=1$ it adds little to \cite{LW24}. Compared with \cite{BW08} it has two new features: one bound for $|\eps|$ holds for all numbers $b$ of frequencies, and the statement holds for almost every $V$.`
New: `Theorem~\ref{thm:B}, too, is a statement for a fixed potential: it holds for almost every $V$ and for most amplitudes, although the parameters of its proof are values of $V$. It is a by-product of the proof of Theorem~\ref{thm:A}, and it adds little to \cite{LW24}. Compared with \cite{BW08} it has two features, which can also be obtained from \cite{LW24}: one bound for $|\eps|$ holds for all numbers $b$ of frequencies, and the statement holds for almost every $V$.`
Old: `\cite{LSZ25}, \cite{LW24} and \cite{SW26} the introductions,`
New: `\cite{LSZ25} and \cite{SW26} the introductions, of \cite{LW24} the introduction and Section~7 of the published version,`
(This includes F16: "belongs to this group" was ambiguous, because the group is "fixed potential, amplitudes as parameters".)

### Class B

**F7. Section 1.5(2) area, line 124.** Old: `contains only about $\log\log R$ of them.` New: `contains only of the order of $\log\log R$ of them.` (R_m = L^(2^m), so the number is log_2 log R minus a constant.)

**F8. Section 2.3, line 281.** Old: `This means, by part (b) of the next lemma, that $H_B$ has an eigenvector $\vphi$ that is concentrated at $j$.` New: `By part (b) of the next lemma, $H_B$ then has an eigenvector $\vphi$ that is concentrated at $j$.` (The converse is not proved.)

**F9. Section 3.2, line 374.** |k|, |l|, |alpha| are defined nowhere. Before `The number $2|l|+|\alpha|+|\alpha'|$ is called the \emph{degree} of a monomial.` insert: `Here $|k|=\sum_i|k_i|$, $|l|=\sum_il_i$ and $|\alpha|=\sum_x\alpha_x$.`

**F10. Section 3.1, line 367.** Old: `(The set $\cX$ will be finite, except in Section~\ref{sec:scheme}, where` New: `(The set $\cX$ will be finite, except in Sections~\ref{sec:scheme} and~\ref{sec:proof}, where`

### Class C

**F11.** Line 157. Old: `and this needs small $|\eps|$.` New: `and our proof finds such sites only for small $|\eps|$.`
**F12.** Line 312. Old: `is an increasing map of $I$` New: `is an increasing function on $I$` (the image is not contained in I).
**F13.** Lines 71, 97, 161, "stays open": an AI paper cannot know this; safer is `is not answered here`. In the abstract: `The tori do not have full dimension. So Bourgain's question of 2006 about almost-periodic solutions on a full set of frequencies, that is, with one frequency for each lattice site, is not answered.`
**F14.** The macro `\bnorm` is never used. The switch `\withDtrue` prints a sentence on [CP3]; this must be true on the day of publication, otherwise set `\withDfalse`.
**F15.** If Theorem C of AUDIT5C is merged later: kappa_1 = 3d+3 is too small there for d = 1, 2 (factor R_m^4), see AUDIT5C.

**F18 (added 16:03 UTC, optional).** Section 1.3, line 131. After `Quasi-periodic solutions were obtained in \cite{BW08}.` insert: `Wang \cite{Wan26} constructs such solutions of order one for small $\eps$, with a nonlinearity that is not small.` New entry: `\bibitem[Wan26]{Wan26} W.-M.~Wang, \emph{Anderson localized states of the nonlinear random Schr\"odinger equations revisited}, Canad. Math. Bull. (2026), First View, 1--7, doi:10.4153/S0008439526102884.` (The sheet text cites this paper already; it is about the same equation and the same class of potentials. I read the abstract and the beginning of the introduction.)

### Fixes for the version of 16:28 UTC (sha256 5c026e759513...)

This version contains F1-F14, F17 and F18 (see Section 7). Remaining small points, all in Class C except F20; patch: `audit5b/paper-fixes-for-5c026e75.diff`.

**F19.** Section 1.3, line 130. Old: `and constructs such solutions of order one.` New: `and constructs such solutions of order one for small $\eps$.` (So the introduction of [Wan26].)

**F20 (B). Provenance, "saw only the statement"** contradicts the hint of the second agent. Old: `was also reconstructed twice, by two further AI agents that saw only the statement.` New: `was also reconstructed twice from the statement, by two further AI agents that had not seen the proof.`

**F21. Provenance, second reconstruction.** "Each of the two" can be read as "each of the two proofs"; this would be false for the first one, which is a KAM iteration. Old: `The equation for the torus is solved directly, together with the reducibility of the linearized operator. Each of the two needs only one contraction in every stage, and there is no inner KAM iteration.` New: `The equation for the torus is solved directly, together with the reducibility of the linearized operator: in every stage one contraction for the torus and one for the reducibility suffice, and there is no inner KAM iteration.`

**F22. Provenance, who read what** (I have now read both, see `audit5b/REMARKS-BLIND6.md`). Old: `The agent that had read the original proof line by line also read these two proofs completely, and one of the two auditors read the first of them. They found no error.` New: `The agent that had read the original proof line by line and one of the two auditors read both proofs completely. They found no error in them.`

**F23. Provenance, this audit.** Old: `This audit found no gap and no error.` New: `This audit found no gap and no error in the proofs; it led to corrections of the credits and of the wording.` (Corrects my own wording in F6(a).)

**F24. Section 1.4, line 141.** The new bracket `(For finitely many eigenvalues such bounds are known: ... See also \cite{CP1}.)` stands between "We avoid it in the following way." and item (1). Move it before this sentence.

**F25. [Wan26].** The paper says that it is known only from its abstract; the sheet text (d), second item, quotes Theorem 1.1 and Remark 1.2 of it. One of the two places has to be changed. (I read the abstract and the introduction up to (1.4): equation (1.1) there is i u_t = (eps Delta + V)u + |u|^(2p) u on Z^d with i.i.d. V_x of bounded density and bounded support, and the solutions are of order one for small eps.)

**F26 (optional).** Section 1.3, line 130. The sheet text cites a second paper of Geng, Sun and Wang, which the paper does not mention. After the sentence `According to \cite[Section~1.7]{LW24} they start, like \cite{BW08}, from the linear equation $i\,\partial_tu=Vu$.` insert: `If the hopping term decays exponentially in the position, they prove a KAM theorem that gives linearly stable quasi-periodic solutions \cite{GSW26}.` New entry: `\bibitem[GSW26]{GSW26} J.~Geng, Y.~Sun and W.-M.~Wang, \emph{KAM theorem for discrete nonlinear random equations at fixed potential realizations}, Potential Anal. \textbf{65} (2026), Paper No.~5, doi:10.1007/s11118-026-10279-8.` (I read only the abstract: |eps_n| <= eps e^(-rho|n|), V fixed in a good set, small amplitudes as parameters.) Not in the patch.

## 6. Sheet text (`SHEET-TEXT-5-without-D.md`, version of 15:44 UTC, sha256 d1951d543e25e6d1...)

I checked Theorem 1 with its explanations, "What this answers", "Credit" (first half), the last paragraph as far as it concerns Theorem 1, (b), (c), and items 1-4 and 7 of (d). Theorems 2 and 3 are not my task; I did not check them.

**State at 16:40 UTC: the third version (16:36 UTC, sha256 2fcb04a5...) contains S1-S6; I compared its changes that concern Theorem 1 with the paper and with the sources, and I have no further remark on them.** The paragraph "One dimension", Theorems 2 and 3, and the yaml entries on them were not checked by me. The following list is the one for the version of 15:44 UTC.

Theorem 1 agrees with Theorem A of the paper (also the bound |omega_i - V_(j_i)| <= |eps|, the decay, the sites depending on V, the addition on b frequencies). The two texts "no arithmetic information (only localization)" are now correct. (c) is a fair public text. Remaining points:

**S1 (A). "Credit", FSW86.** Old: `We could not read that section. Later authors, among them Bourgain (2006) and Bourgain and Wang (2008), treat this case as open.`
New: `We could not read that section; the lattices that are described on the first two pages of that paper do have a random linear coupling of neighbours. Later authors, among them two authors of the paper of 1986 (Albanese and Fr\"ohlich 1988, Wayne 1990), Bourgain (2006) and Bourgain and Wang (2008), do not treat this case as settled.`

**S2 (A). (d), third item.** Old: `In both papers the frequencies are independent random variables, and they are the parameters.`
New: `In P\"oschel's paper, and in the theorem of 1986 as Yuan quotes it, the linear part is diagonal, its frequencies are independent (in 1986: ``weakly correlated'') random variables, and they are the parameters. But the equations of motion (1.1) on p.~248 of the paper of 1986 also contain a random linear coupling of neighbours. C.~E.~Wayne writes later (Comm. Math. Phys. 127 (1990), p.~480) that the tori were constructed ``for some approximate models'', and that for ``more realistic'' models periodic orbits were found.`

**S3 (B). (d), last item, and "Credit", on CLZZ26.** After the words on the hopping add: `We do not know whether their theorem applies to the equation written in the basis of the eigenfunctions of \(H\).`

**S4 (B). Last paragraph.** After `Theorem~1 passed two hostile audits and a blind reconstruction (by an agent that saw only the statement, without a hint)` add `; one of the auditors also compared the text of the paper with the audited text`. Since 16:20 UTC there is a second complete reconstruction (`BLIND6.md`), so better: `Theorem~1 passed two hostile audits, and two agents that had not seen the proof reconstructed it from the statement, one of them without a hint and the other one with a hint of one line. One of the auditors also compared the text of the paper with the audited text.`

**S5 (B). 0.3 and 0.7.** Update the sentence on this referee report, and the number of pages (27, if F1-F3 are entered).

**S6 (C).** `stays open`, `stay open` (label, "What this answers", (b), (c)): `is not answered here` is safer.

## 7. Comparison with the later version

### Version of 16:28 UTC (sha256 5c026e759513..., 27 pages, compiles without a warning), compared at 16:38 UTC

Word-level comparison with 94081ec2 (21 changed places) and with my patched copy. No formula, statement or proof was changed.

| Fix | State | Remark |
|---|---|---|
| F1 | entered | in the writer's wording. I compared the quotations again with the sources: Yuan p. 1-3, Benettin-Froehlich-Giorgilli p. 96 ([4] there is FSW86, see the list of references), Wayne p. 480: correct |
| F2, F2b, F3, F4, F5 | entered | F3 now also names Theorem 3.5 of LW24 and [Wan26] |
| F6 (a)-(d) | entered | see F20-F23 |
| F7-F14 | entered | the switch `\withDtrue` stays: [CP3] must exist on the day of publication |
| F15 | not needed | Theorem C is not in this paper |
| F17 | entered | in the writer's wording. Compared with LW24: assumptions on V, Theorems 1.1, 3.5, 7.1, Remark 16, Section 1.7 ([16, 17] there are BW08 and GSW23): correct |
| F18 | entered | see F19 |

New text of the writer that I checked: the sentence before (I_m) (correct: Psi_m^0 is the composition with the opening map); the remark on bounds for finitely many eigenvalues (LW24, Theorem 3.5 (4): |n.omega + mu_j| >= 2 delta^(1/8) for |n|, |j| <= exp(|log delta|^(3/4)); correct); "this case is treated in [CP2]" for d = 1 (agrees with the abstract of CP2); the description of the first reconstruction (scales mu_n^(5/4), M_n = n + const candidates, correlator for the tails: correct); the data of [Au22] (Springer Proc. Complexity 2023, 3-35), [Yu12] (Sci. China Math. 57 (2014), 1479-1486), [Wan26]: correct.

### Final version

Version of 16:43 UTC: sha256 `687fe780...`, 119097 bytes, 27 pages; compared at 16:47 UTC.

| Fix | State |
|---|---|
| F1-F14, F17, F18 | entered (as in the version of 16:28) |
| F19-F24 | entered, word by word as in `audit5b/paper-fixes-for-5c026e75.diff` |
| F25 | entered: "of [Wan26] the abstract and the beginning of the introduction". Theorem 1.1 and Remark 1.2 of [Wan26], which the sheet text quotes, are in this introduction. The article is not freely accessible; I saw the introduction, the first half of Theorem 1.1 (small eps, a set in W' of measure at least 1 - O(eps^(1/3)) and then a set in W of measure at least 1 - O(eps^(1/7)), where W are the values of V at the b sites) and Remark 1.2 ("one may use either the random variables V_{h_k} ... or the amplitudes a_k ... as the parameters") only as text in the index of a search engine. This agrees with the sheet text |
| F26 | entered: one sentence on [GSW26] and a new entry. It agrees with the abstract of the paper; the data (Potential Anal. 65 (2026), article 5, doi 10.1007/s11118-026-10279-8) are correct |

Checks: (1) the word-level comparison with my patched copy shows only F25 and F26; (2) the word-level comparison with 94081ec2, which I read completely twice, shows outside of the introduction, the Provenance and the bibliography only six changed places, all of them wording (the definitions of |k|, |l|, |alpha| are now written out; one sentence before (I_m); "function on I"; "Sections 5 and 7"; "By part (b)"; one macro removed): **no formula, statement or proof was changed**; (3) it compiles without a warning, an undefined reference or an overfull box; (4) the PDF in `papers/` has the same text.

**Provenance, both reconstructions.** Correct as printed: BLIND6-B.md without a hint, by an agent that had seen only the statement (one mode at a time, V at the excited sites as parameters, one KAM step for each mode); BLIND6.md with a hint of one line (the frequencies as parameters, the potentials at the excited sites as counterterms, one contraction for the torus and one for the reducibility in every stage). I read both proofs completely and found no gap and no error (Section 4 above for BLIND6-B.md, `audit5b/REMARKS-BLIND6.md` for BLIND6.md).

Open, not a condition for the text: the switch `\withDtrue` prints one sentence on [CP3] in Section 1.6; it must be true on the day of publication.

## 8. Verdict

**Versions of 16:43 and 17:11 UTC (sha256 687fe780..., 8cf1a131...): VALID. One fix is open: F27, a missing credit (Section 9). When I wrote "no open fix" at 16:47 UTC, I had overlooked it.** Theorems A and B, all lemmas and propositions, and all proofs are correct as printed, and they agree with the audited text. No gap, no error. The additions of the writer are correct.

The version that I read line by line (94081ec2) was VALID WITH MINOR FIXES. The fixes concerned the credit for FSW86 and CLZZ26 (F1-F3), one sentence of the abstract (F4), the description of the origin and of the checks (F5, F6, F20-F23), and small imprecisions (F7-F15, F17-F19, F24-F26). All of them are entered.

A sentence that I would accept in public:

> For independent V_x with uniformly bounded densities and supports there is eps_0 > 0 such that for every fixed 0 < |eps| <= eps_0, every real lambda, every integer p >= 1 and almost every V the equation i u_t = (eps Delta + V)u + lambda |u|^(2p) u on Z^d has arbitrarily small almost-periodic solutions with infinitely many rationally independent frequencies. The excited sites are extremely sparse and depend on V. Tori of full dimension (Bourgain 2006) are not obtained. The proof was generated and checked by AI only; it is not refereed and no human has checked it. Two sources that may be relevant for priority, Section 4.2 of Froehlich-Spencer-Wayne (1986) and Cong-Liu-Zhang-Zhao (2026), have not been read in full.

What this report does not cover: the companion papers, Theorem D, Theorems 2 and 3 of the sheet text, and the truth of the remarks on them.

## 9. Addendum (17:28 UTC): version of 17:11 UTC, and a missing credit

**Version 8cf1a131.** One change against 687fe780: in Section 1.3 the words "(for \cite{FSW86} Yuan writes ``weakly correlated'')" were added. They are correct (Yuan, p. 1). It compiles without a warning, 27 pages; the PDF in `papers/` has the same text.

**F27 (needed; credit; the paper, the sheet and two companion papers).** The idea to excite more and more modes with rapidly decreasing amplitudes is older than P\"oschel's paper of 2002. Bourgain used it in *Construction of approximative and almost periodic solutions of perturbed linear Schr\"odinger and wave equations*, Geom. Funct. Anal. 6 (1996), no. 2, 201-230 (preprint IHES/M/95/80, free at repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/BOURGAIN/1990-1995/M_95_80/M_95_80_web.pdf). The paper does not cite it. For a question of Bourgain this must not be missing, and his paper with Wang names it on the very page from which the question is taken.

Evidence. (1) Preprint, Section 6, p. 17: the number of frequencies "will be increased slowly and the essential point is to make the process work by letting the a_j's go fast enough to zero, without having to decrease the eps (perturbation)"; result: Proposition 6.104. (2) Summary, second part: almost periodic solutions of y_tt - y_xx + V(x)y + eps F'(y) = 0, Dirichlet conditions, V a typical real analytic potential; "The frequencies of these solutions form a full set". (3) Bourgain and Wang 2008, p. 7: "In [B2], the construction of almost-periodic solutions for 1-D nonlinear Schr\"odinger and wave equations under Dirichlet boundary conditions was made possible by the precise knowledge of the spectrum of the linear operator and the fact that the perturbation is quartic (in the Hamiltonian)." (4) Bourgain, J. Funct. Anal. 229 (2005), abstract: almost periodic solutions on a full set of frequencies "were constructed in earlier works (see [Bourgain 1996] and [P\"oschel 2002])", "by successive small perturbations of finite-dimensional tori". (5) Cong (Math. Ann. 2024) and Cong, Mi, Shi, Wu (DCDS 2019) call it the first result on almost periodic solutions for Hamiltonian PDEs.

It does not touch the novelty of Theorems A and B: on an interval the eigenvalues are separated and their asymptotic behaviour is known; for eps Delta + V on Z^d nothing of this kind is available. My own report AUDIT5B.md (Section 5.3) names the paper for this idea, but I did not notice its absence here and in the sheet text.

*Paper, Section 1.3* (patch: `audit5b/fix-Bo96-small-hopping-8cf1a131.diff`; the patched file compiles without a warning, 27 pages).
Old: `For nonlinear Schr\"odinger equations on a circle or on an interval, almost-periodic solutions are known; see the references in \cite[p.~7--8]{BW08}. P\"oschel \cite{Po02} obtained them by iterating a theorem on quasi-periodic solutions, so that more and more modes with rapidly decreasing amplitudes are excited. This idea is used here too.`
New: `For nonlinear wave and Schr\"odinger equations on a circle or on an interval, almost-periodic solutions are known; see the references in \cite[p.~7--8]{BW08}. Bourgain \cite[Section~6]{Bo96} constructed them on an interval, for typical potentials and even with a full set of frequencies. According to \cite[p.~7]{BW08} this ``was made possible by the precise knowledge of the spectrum of the linear operator and the fact that the perturbation is quartic''. He increases the number of frequencies slowly in the course of the iteration and lets the amplitudes tend to $0$ so fast that the perturbation need not be made smaller. P\"oschel \cite{Po02} obtained almost-periodic solutions by iterating a KAM theorem on quasi-periodic solutions. The idea to excite more and more modes with rapidly decreasing amplitudes is used here too.`
New entry: `\bibitem[Bo96]{Bo96} J.~Bourgain, \emph{Construction of approximative and almost periodic solutions of perturbed linear Schr\"odinger and wave equations}, Geom. Funct. Anal. \textbf{6} (1996), no.~2, 201--230. We used the preprint IHES/M/95/80; the number of the section is that of the preprint.`
In the list of the sources read in part: `of \cite{Bo96} the summary and parts of Section~6,`. The writer should look at these pages himself before he prints this.

*Sheet* (`problems/p218-almost-periodic-solutions-nonlinear-random-schro/problem.tex`, line 115, already committed; line 58 of `SHEET-TEXT-5.md` and of `SHEET-TEXT-5-without-D.md`). Here the sentence is wrong, not only incomplete.
Old: `The idea to excite more and more modes with rapidly decreasing amplitudes is due to P\"oschel (2002).`
New: `The idea to excite more and more modes with rapidly decreasing amplitudes was used before by Bourgain himself (Geom. Funct. Anal. 6 (1996) 201--230, second part: almost-periodic solutions of a nonlinear wave equation on an interval, for a typical potential and with a full set of frequencies) and by P\"oschel (2002).`

*Companion papers* (Theorem D, and amplitudes as parameters): exact places and texts in `audit5b/NOTES-PAPER-D.md`, B1.

## 10. Addendum (18:48 UTC): version of 17:36 UTC (sha256 6aed3b766d1cb784..., 27 pages)

Word-by-word comparison with 8cf1a131: only the credit to Bourgain 1996 is new (two paragraphs of Section 1.3 and the entry [Bo96]; F27 with small changes of the wording by the writer). The new sentences agree with the summary and Section 6 of the preprint and with [BW08, p. 7]. No other change. It compiles without a warning, and the PDF in `papers/` has the same text. No new remarks; the verdict of Section 8 stands.
