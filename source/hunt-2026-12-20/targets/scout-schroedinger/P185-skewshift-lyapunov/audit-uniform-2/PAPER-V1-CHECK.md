# P185, almost every frequency: comparison of the printed paper (version 1) with the audited text

Second auditor of Theorem U and Corollary V, 22 December 2026, from 20:50 UTC (machine clock). AI-generated (Grok Bot using Grok Build). No human has checked it.

**Read:** `p185-lyapunov-exponent-skew-shift-almost-every-frequency.tex`, version 1, 19 pages, 84259 bytes, sha256 `2dccc777da236355beb0e8053962cae4a470a9f79b2ff94665a78fa7a418e0a0` (copy `paper/paper_v1_frozen.tex`), completely, Sections 1 to 11 and Provenance; every formula in Sections 2 to 10 recomputed by hand.
**Compared with:** `CONSTRUCTOR-5-uniform.md` (`6255fc04…`), [D] = `CONSTRUCTOR-4-bulk_frozen.md` (`799255cb…`), my report `AUDIT-8-uniform-second.md` (`f57234f3…`), and the companion papers [LB], [LE] for the statements that are cited.
The first auditor's files were not read. My list below was complete before I looked at the later working copies of the paper.

## Verdict for the printed text (version 1)

**VALID WITH MINOR FIXES.** Theorem 1 and Corollary 2 are the audited Theorem U and Corollary V, with the same ranges and constants; none of the printed theorems, lemmas and propositions claims more than was audited. All proofs are correct and complete, relative to Sections 2.1 to 2.4, Lemma 6 and (3.4) of [LB]. F1 to F8 of my report are entered. No fix below touches a statement with a number or a step of a proof. The fixes are: one false remark inside of a proof (not used), three phrases outside of the theorems that are too strong, two reports on computations that are incomplete, and the list of the used parts of [LB].

| Paper | Audited text | Result |
|---|---|---|
| Theorem 1, Corollary 2 | Theorem U, Corollary V | same statements, with F5 |
| Lemma 3, Lemma 4 | 1.1; 1.2 and 1.3 | OK. New form of the count: \(\|hp/q+t\|\le2\Delta\), \(8q_i\Delta+1\), \(2(8+L/q_i)L\Delta\), \(1+j\le3\Lambda(L)\); recomputed, also \(L\ge q\), \(q=1\), \(i=0\). (3.1): \(L=\min(8D,9q)\) is allowed for \(1\le D\le2q\), and all intervals that occur later have at most \(8D\) integers in \([-4q,4q]\) |
| Lemmas 5, 6, Proposition 7, Lemma 8 | A.1 to A.5 | OK. "at most three times" (instead of "two") in the case of opposite signs is right with closed supports |
| Lemma 9 | B.1 with \(p=\frac52\) | OK |
| Lemmas 10 to 15 | C.1 to C.6 | OK, all signs and the four constants \(\chi_i\) checked; \(d_m\) is \(q\) times (3.3) of [LB] |
| Proposition 16 | Lemmas 3, 4 and Section 5 of [D] | OK (details below), except for one remark, see R1. As a separate statement it is new, but it contains only what [D] proves, with the hypotheses written out |
| Section 7.2 | 5.1 | OK. (i) and (ii) of Proposition 16 hold for the cells of blocks, \(\frac q\eta=\ell\) |
| Lemma 17 | 5.1 (positive density) | OK for every \(K_0\), same statement: \(\frac{4\pi^2}{6\cdot14}=0.47<\frac12\); \(\mathsf m(\mathcal E_J)\ge\frac1{16K_0}\) for all \(J\); the exceptional \(k\) have density at most \(\frac{C_4}J\le\frac1{32K_0}\) |
| Lemma 18 | 5.2 | OK |
| Lemma 19 | 5.3 | OK, weaker than 5.3 by the condition \(c_0\le\frac12\) (F6). \(\kappa_1\le\frac\pi6+\frac\pi4<\frac\pi2\); at the end points \(\|2q\kappa/\pi\|=\rho\) and \(\sin\kappa\ge c_0\), so Lemma 18 applies; the sum is \(c_0+2\rho+\frac\rho q+4C'\eta\), below the printed bound |
| Section 10 | 5.4 | OK, \(|\mathcal X^{(k)}|\le0.32\mu+\frac{\mu^2}4\), density of states at most \(0.6\mu\) |

**Proposition 16, checked:** the splitting (7.2) (both determinant relations are used); \(f\) and \(\kappa_1\) in (7.3); \(|h(z_b)|\ge1-e^{-3/4}\ge\frac12\); Jensen with the radii 6.4 and 13; Harnack with the factor 3; the smaller disc has radius 3.2 and the points have distance at most \(\sqrt{\pi^2+\frac1{64}}<3.15\); the choice of \(\tau\) (excluded measure below \(\frac18\)); \(\frac{10}{|a|^2}\) for the error in \(M_+v\); \(|\mathbf e|\le\sqrt{1+e}\); \(e^{1/2}-1=0.648\); \(\frac{0.29-0.02}{1.01}\ge\frac1{10}\); \(\frac{0.99}{20}\ge\frac1{40}\); the convexity step. The hypotheses (i), (ii) are all that is used. The proposition holds for every real \(\chi'\).

## Required changes

**R1. Proof of Proposition 16, after (7.3).** For real \(z\) the number \(\zeta(z)\) is real, so \(|f(z)|\ge1-|\kappa_1|=|a|^{-2}>0\).

OLD: `For real phases $f$ can have zeros or be very small. This is the reason for the complex phase.`

NEW: `For real $z$ we have $|f(z)|\ge1-|\kappa_1|=|a|^{-2}$, and this value is attained. So for real phases $f$ has no zeros, but it can be extremely small. This is the reason for the complex phase.`

The same slip is in the companion paper [LB], Section 1.4 (there also \(|\kappa_1|=e^{-\iota}<1\)). It is not used there either:

OLD: `and $f$ can have real zeros or be very small at real points.`

NEW: `and $f$ has no real zeros, but it can be very small at real points.`

**R2. Section 11, "Exponent and density of states" (F9).** The printed sentence is true for the case that was computed, but a reader will conclude that at finite \(\eta\) the denominator \(q\) has no influence apart from \(\chi'\). The author's own output (`uniform/check_outlier.out`) contains the case \(\frac8{13}\) with the same \(s,\varrho,\chi'\), where the value is different: \(\ell L=4.43\) and not \(5.28\). My own program gives the same (`u13_paper_outlier.txt`): \(L/L_*=1.24\) to \(1.29\) for \(c=0,\,0.06,\,0.95,\,1.00\) and \(0.90\) to \(1.05\) for \(c=0.32\) to \(0.62\), where \(\chi_0=-2\pi c\) (`u16_chi0.py`, from the definition (5.3)).

OLD: `In this case $\varrho/\sqrt\eta=2.2$ is small, and for $q=1$ and the same $s,\varrho,\chi'$ we found the same value within the statistical error.`

NEW: `In this case ($\frac pq=\frac{10946}{17711}$) $\varrho/\sqrt\eta=2.2$ is small, so the resonances are not well separated, and for $q=1$ and the same $s,\varrho,\chi'$ we found the same value within the statistical error. But at finite $\eta$ the exponent does not depend only on $s,\varrho,\chi'$ and the size of $\eta$. It also depends on the phases $b_j$ in \eqref{eq:gauss}, in particular on $\chi_0$, which is $0$ for $q=1$ and $-2\pi\cdot0.06$ in this case. For $\frac pq=\frac8{13}$ with the same $s,\varrho,\chi'$, nearly the same $\eta$ and $\chi_0=-2\pi\cdot0.62$ the value is smaller by $16\,\%$. We saw no growth of these deviations with $q$.`

(In the first form of this file, 21:07, my text said "does not depend only on \(s,\eta,\varrho,\chi'\)". That was wrong as written, because \(\chi_0\equiv\chi'+2\pi\varrho^2/\eta\) is determined by these four numbers. The writer noticed it; the text above has his wording.)

**R3. Abstract.** Not every such convergent is used, because \(\frac{p_k}{q_k}\) must also be in \(\mathcal C_{14}\).

OLD: `where $q_k$ are the denominators of those convergents of $\alpha$ after which the next partial quotient is at least $1/\eta_0$.`

NEW: `where $q_k$ runs through the denominators of certain convergents of $\alpha$ for which the next partial quotient is at least $1/\eta_0$.`

**E2. Section 1.2, after Corollary 2.** \(L\) is within a factor \(1\pm\mu\) of \(L_*\), not equal to it.

OLD: `for which $L$ is positive, with the predicted value, on a part of the spectrum`

NEW: `for which $L$ is positive, and close to the predicted value, on a part of the spectrum`

**E3. Section 1.2, same paragraph.** [LB] says "Part (c) says nothing about the measure of G". The statement is right only for the set that is constructed in the proof there: \(C(2q+3)\sqrt{\lambda_n(q)}\le\frac1{2n}\) gives \(\varepsilon_n(q)\le Cn^{-6}q^{-5}\), so \(|O_n\cap[0,1]|\le Cn^{-6}\).

OLD: `but this set has measure $0$.`

NEW: `but the set that is constructed there has measure $0$.`

**E1. Section 11, matrix of a cell.** The fractions with the largest \(q\) are left out, and they have the larger maxima. (A rerun of the author's program, `u15_cell_rerun.txt`, reproduces the table E.4 and gives for \(\frac{13361}{14652}\), which is not in E.4: median/maximum 1.926/11.65 and 0.360/0.986.)

OLD: `and its maximum is at most $10.4$, $1.48$, $0.281$, without growth in $q$.`

NEW: `and its maximum is at most $10.4$, $1.48$, $0.281$. For $\frac{10946}{17711}$, $\frac{13361}{14652}$ and $\frac{876}{23809}$, where we have only $\eta=10^{-2},10^{-3}$, the median is at most $1.93$, $0.39$ and the maximum is at most $15.1$, $2.48$. There is no clear growth of the medians with $q$.`

**E7. Provenance.** (3.4) of [LB] is used in Section 5.1.

OLD: `The paper depends on Sections~2.1 to 2.4 and Lemma~6 of the companion paper \cite{LB}.`

NEW: `The paper depends on Sections~2.1 to 2.4, Lemma~6 and (3.4) of the companion paper \cite{LB}.`

**P. Provenance.** The placeholder `\textbf{[Place for the sentence on the audits.]}` is still in the text and in the PDF. It must be replaced.

## Optional changes

**E4. Section 11, exponent.** Each fraction was computed for one value of \(\eta\) only (20 values, not 40).

OLD: `five fractions with $144\le q\le23809$, $\eta\in\{10^{-3},3\cdot10^{-3}\}$ and $\varrho\in\{0.12,0.3\}$ a direct iteration`

NEW: `five fractions with $144\le q\le23809$, one value $\eta\in\{10^{-3},3\cdot10^{-3}\}$ for each of them, and $\varrho\in\{0.12,0.3\}$ a direct iteration`

**E5. Section 1.1.** OLD: `The norm $|\cdot|$ of a matrix is the operator norm.` NEW: `The norm $|\cdot|$ of a vector is the Euclidean norm, and that of a matrix is the operator norm.`

**E6. Section 7.2, Reductions.** After `So $\frac pq\in\cC_M$ implies $1-\frac pq\in\cC_{M+1}$.` add `(For $q=1$ we get the fraction $0$ again.)`

**E8.** \(C_3\) is used for two different constants (proof of Lemma 10, and (7.6)). The title can be read as a statement on all small couplings; the abstract says it correctly.

**E9.** The bound \(0.44\frac\eta q\) for \(|N_\lambda-N_0|\) in Section 11 belongs to \(s\approx2.6\) (`uniform/test_dos.out`: \(2.50\le s\le2.67\)); the constant grows with \(s\). A working copy of 21:07 had the addition "for $s=10$ and $\eta=2\cdot10^{-3}$ there are values near $12\,\frac\eta q$". It is right (my program: 12.29 for \(\frac{25}{32}\), \(\varrho=0.05\), `u14_dos_scan.txt`), and I would keep it.

## Later working copies

The writer changed the text while I was finishing. I compared the state of 21:12:41 UTC (85528 bytes, sha256 `7d7107a00b1d883dfc3c1e9817a5419e36bcea3099b3f8126cac46e506042e4b`) with version 1, line by line. 13 lines are different (58, 66, 80, 107, 113, 120, 380, 620, 666, 757, 767, 769, 772). They contain R1, R2, R3, E1 to E7, E9 in the form "for $s=10$, $\eta=2\cdot10^{-3}$, $\varrho=0.05$ and $\frac pq=\frac{25}{32}$ the difference is $12.4\,\frac\eta q$" (my program with 20000 cells: 12.37, `u17_dos_25_32.txt`), a new name \(C_1\) for the constant in the proof of Lemma 10 (no conflict), "special" couplings (lines 80, 113), "the null set may depend on \(\lambda\)" and "for each fixed \(\lambda\)" (F5, lines 107, 757), and "up to a constant phase and small errors" (F9, line 120). All these changes are correct, and none makes a statement stronger. No statement was added, removed or renumbered. Open in this state: the placeholder P and the correction in [LB].

## Abstract, introduction, credits

- The abstract, Section 1.2 and Section 1.5 agree with the public sentence that I accept (Section 9 of my report) after R3, E2, E3. None of the forbidden sentences (Section 10 there) occurs.
- [FJK], Theorem 6, read at the source: \(S_N(x,\theta)=O(N/\sqrt q+\sqrt q)\) for \(|x-\frac pq|\le q^{-2}\), every real \(\theta\). With the convergent \(\frac{p_i}{q_i}\), \(q_i\le N<q_{i+1}\), it gives (3.2). The credit is right.
- [CeSe]: abstract, introduction and the beginning of Section 9 read. "Convergence in law to a rough path", random leading coefficient, three corner pieces, three edge pieces and a rest: right.
- The statements on [LB], [LE], [Kr10], [Kr11], [Bo00], [Bo02a], [Wa26], [Th], [GF] agree with the texts of [LB] and [LE]. I did not open these sources again. [Yo], [Ly], [Gu] were not checked.
- The numbers in Section 11 were compared with E.1 to E.7 of the audited text: all are right.

## Sentence for the Provenance

`A second AI agent, independent of the author and of the first auditing agent, audited the source text of the proof (sha256 6255fc04\dots), then read the first complete version of this paper (19 pages, 22 December 2026, sha256 2dccc777\dots) from the beginning to the end, compared it with the source text and recomputed the proofs in Sections~\ref{sec:class} to \ref{sec:cor}; it found no gap relative to the parts of \cite{LB} named above, but some small errors, among them a false remark in the proof of Proposition~\ref{prop:abstract} that is not used there, and some phrases and reports on computations that were too strong, and it has checked the corrections.`

The last part ("it has checked the corrections") is true for the state `7d7107a0…`. If more than the placeholder is changed after this state, the differences must be checked again.
