# Referee report on the paper P151 (growth of Sobolev norms, quintic equation on the circle)

Referee: the AI agent that wrote `AUDIT-GROWTH.md`. 22 December 2026.

**Object.** `papers/p151-growth-sobolev-norms-quintic-nls-circle.tex`. Two versions were read completely:

| version | sha256 | frozen copy |
| --- | --- | --- |
| 17:30:54 UTC, 765 lines | `722f6b79c09d6511c2f33d34226a596c41bb076a329af99e51172c5522c1b7e1` | `audit-paper-p151/paper-1730-frozen.tex` |
| 17:46:16 UTC, 769 lines, 17 pages | `5b31857a958886b84a816cc87ed23b3498a9d1899245583e6f327dc738652bbd` | `audit-paper-p151/paper-1746-frozen.tex` |

Line numbers refer to the version of 17:46. The changes from 17:30 to 17:46 are only in the introduction, the remarks, the paragraph on sources and the bibliography; theorem and proof are the same.

**Not audited here:** Theorem 2 of the two-theorem draft (`GROWTH-2.md`) and `GROWTH-3.md`.

**STATUS: first list of findings (18:02 UTC). The verdict on the version of 19:15 UTC will be added at the end.**

## 0. Result for the version of 17:46

- **Theorem 1 and its proof: no error.** I read Sections 2 to 5 line by line twice, the second time without looking at my first notes, and recomputed every constant and every sign. The text agrees with the audited one.
- **The parts that are not in `GROWTH.md`: all correct** (Section 2 below).
- **Introduction:** all fixes of both audits are made. I found no false statement, no wrong citation and none of the forbidden sentences.
- **No mandatory change in the paper.** There are five recommended changes and some optional ones (Section 5). Ready text is given.
- **Sheet text:** correct in the main points. Two sentences must be changed before they are used, and some small ones should be (Section 6).
- **Both reconstructions are complete** as far as a quick reading can tell. They have the same main idea and a different execution (Section 7).

## 1. Statement and proof against the audited text

| paper | audited text | result |
| --- | --- | --- |
| Theorem 1 | Theorem 1 | same statement: \(\sigma>3\), \(0<\delta\le1\le K\), \(C\) and \(\varepsilon_0\) depend only on \(\varphi,\sigma,A\), odd and even data |
| 2.1, (2.2)–(2.5) | section 1, (1.1)–(1.4) | same. New: the parametrisation is derived from \((a+P)(b+P)=P^2\); correct |
| Lemmas 2, 3, 4 | Lemmas 1, 2, 3 | same. New: the case \(m=0\) in (2.6); correct |
| Lemma 5 | Lemma 4 | same. The list of polynomials is now one product \(F\); correct |
| Lemma 6 | Lemma 5 | same |
| Lemma 7 | (2.3) | same, coefficients \(6,3,6,4\) in \(\omega\) and \(6,6,6,12\) in the coupling recounted |
| Proposition 8 | Proposition 6 | same (constants below) |
| Section 3.3 | end of section 2 | same, both signs of \(\mu\) |
| Proposition 9 | Proposition 7 | same. The truncated weights are called \(\lambda_m\) |
| Section 5 | section 4 | same choices of \(N,R,J,\eta\), in the same order; no circle |

Renamed: \(a\to v\); \(B_r,C_r,D_r\to A_r,B_r,G_r\); parity sign \(\varepsilon\to\kappa\); \(A_0\to b\); \(p_r,\dots\to\hat c,\hat e\); \(e^{(r)}\to w^{(r)}\).

Constants recomputed (all right): 218 and 2616 (\(\dot\Gamma\), \(\dot K\), \(\dot V\)); 12.01, 36.01, 144.25 (norms); 73225 \(\le\) 73300; 916.25 \(\le\) 917; 1834; 2.01; 289.4 \(\le\) 290 \(\le58J\); 145; 0.40808 \(\le\) 0.4081; 0.16655 \(\le\) 0.1666; 2.8543 \(\le\) 2.855; 0.2657 < 0.27 at \(J=5\); 3480.96 \(\le\) 3481; 6962; \(8854/1600=5.53\le5.6\); \(66.1\ge64\); \(t_*=J/80\); \(J/200\); \(4800(400N)^34^\sigma R^{6-2\sigma}\); \((1+N)^\sigma\ge2^{\sigma+2}A^2\); \(2^{-\sigma-2}\); \(\tau_*=J/(80|\mu|)\); \(C=\tau_*(\nu2^{\sigma+1})^2(d^\sigma\eta)^4\).

"This is the only place where \(\sigma>3\) is used" (after (5.3)): right.
"For \(\sigma=4\) and \(A=2\) our choices give \(N=3\) and \(J>10^{18}\)": right (\(J\approx2.5\cdot10^{18}\)).

## 2. Parts that are not in `GROWTH.md`

**"Other norms" (l. 105 and 664).** Correct. \(\sum_n|u_n(t)|=\|U(t)\|_1\le2b\varrho\) on \([0,T]\); \(b\) does not depend on \(k\), and \(\varrho\to0\) as \(k\to\infty\) by (5.5). A stronger statement follows with two more lines, see R5.

**"Tori of higher dimension" (l. 680).** Correct. If \(iw_s+w_{yy}=|\gamma|^{-2}\varphi(|w|^2)w\), then \(iu_t+\Delta u=|\gamma|^2(iw_s+w_{yy})=\varphi(|u|^2)u\). The modes of \(u\) are \(n\gamma\), so the ratio of the two \(H^\sigma\) norms is between \(\min(1,|\gamma|)^\sigma\) and \(\max(1,|\gamma|)^\sigma\). One applies (i) with \(\delta/c_2\) and \(K/c_1\). The remark on fewer variables is in Section 1 of Colliander et al. The last sentence is right but should be wider, see R3.

**"Equations with a cubic term" (l. 676).** The reason is correct. The shift is \(-\varphi'(0)|u_n|^2\) up to a common term. For equal low amplitudes it cancels, because \(2-1-1=0\) for the low entries of a link. What remains is of order \(\varrho^2\eta^2\) against an interaction of order \(\varrho^4\), so for fixed \(\eta\) and \(\varrho\to0\) the proof fails. The sentence in parentheses is right too: with exponential weights \(\eta\) can be as small as \(\varrho^2\), with polynomial weights it cannot. Small inaccuracy: O3.

**Section 1.4, relation to P191 (l. 196).** I compared all claims with `papers/p191-small-analytic-data-nls-circle.tex` (Sections 1.1 to 1.7 and Section 7). All are correct: chains with low modes of equal amplitude; the number \(J\) of links does not depend on \(\varepsilon\); only the part \(c_1\eta\), \(c_1=(3|\mu|\tau_0)^J/(2\,J!)\), arrives at the end of the chain; it is found by the leading term for short times. One wording: O2.

## 3. Introduction

**Fixes of `AUDIT-GROWTH.md`**

| fix | where |
| --- | --- |
| 1 novelty; Bourgain 1995, ICM 1994 | l. 132, 192; also in the abstract |
| 2 "\(\varphi''(0)\ne0\) is necessary" removed | l. 107 |
| 3 Haus–Thomann | l. 120 |
| 4 negative evidence quoted and explained | l. 116, 118 |
| 5 Giuliani; Kuksin; Gérard–Grellier; Bourgain 1996; Langella et al.; Takaoka 2020 | l. 120, 128, 132, 134 |
| 6 \(\sigma>3\), finite growth, special data in title and abstract | title, l. 54 |
| 7 case \(\varphi'(0)=\varphi''(0)=0\) | l. 678: "We do not treat this case" |
| 8 volumes and pages | bibliography |

**Fixes of `AUDIT-GROWTH-2.md`:** 1 (l. 128, 132, 192), 2 (l. 116, 118), 3 (Bourgain 2004 marked as not seen, l. 192 and 691; Colliander et al. read), 4 (l. 107), 5 (\(\ell^1\) norm only in (i), l. 105), 6 (the high mode is already in the data, l. 99; size of the constants, l. 672), 7 (l. 114, 122, 130, 134, 194).

**Bourgain 1995.** I looked at pp. 127, 128 and 131–133 in the scan of the journal again. Corollary 2 is on p. 133, as cited. "Smooth and local" is his wording. \(\Gamma(u)\) in his formula (42) is real-valued, so "not of the form \(\varphi(|u|^2)u\)" is right.

**Kuksin 1997, 2006.** The equation, the scaling \(h^{-1/(2p)}w(t/h,x)\), the restriction to large data and the remark that the cubic equation is included are right. The paper says honestly that the article of 1997 was read only in the abstract.

**New sentences of the version of 17:46.**
- *Norms of low order.* Christ–Colliander–Tao, Theorem 2: both signs, all \(d\ge1\), \(0<s<\frac d2-\frac2{p-1}\). For \(d=1\) this is the range in the paper; it is empty for \(p=5\) and \(0<s<\frac16\) for \(p=7\). Kishimoto's words "with additional care" are in a footnote of his Section 1. There is a more direct source for the circle: R1.
- *Szegő equation.* Gérard–Grellier, Theorem 1 of the arXiv version: "dense \(G_\delta\)" and all \(s>\frac12\). Right.
- *"of order at least \(\frac12\)"*: this restriction is needed, and it is enough for everything I know. Focusing equations do not give a trivial counterexample: small norm in \(H^s\), \(s\ge\frac12\), means small mass, and for degree seven and higher a small value of the scale invariant quantity.
- *Searches*: agrees with `LIT-GROWTH.md`, section 2 (no MathSciNet).

**Citations.** All 36 entries are cited, none is missing. I compared the entries with Crossref (`audit-paper-p151/bib_check.out`); all that are found there agree. Not found there: Bourgain 1996 (it agrees with the list of references of Bernier–Faou–Grébert), the two preprints (Christ–Colliander–Tao; Langella et al.) and the companion paper. For Gérard–Grellier 2017 Crossref gives no volume. I checked every quotation and every theorem number against the sources that are available to us; all are right. The paragraph "Sources" (l. 691) agrees with the reading marks in `LIT-GROWTH.md`.

**Provenance (l. 682–691).** True. Audits: both verdicts are literally "valid with minor fixes". Computations: `paper/checks/c1_exact.out` has 1078 rational points with \(J\le6\), `c2_equations.out` has \(J=1,2\) by brute force, `c3_prop6.out` has the constants as exact fractions.

**Forbidden sentences.** None found, by reading and by a search for key words (`audit-paper-p151/mech_check.py`).

## 4. Form

The file compiles without any warning (17 pages). The PDF in `papers/` has the same text as my own compilation. No undefined or duplicate label, no uncited entry, no doubled word.

## 5. Changes for the paper

R1–R5 are in `audit-paper-p151/proposals-R1-R5.diff` (against the version of 17:46). With them the paper compiles without warnings; it has 18 pages.

### Recommended

**R1. Direct source for low norms on the circle (l. 130).** The paper relies on a footnote. Carles and Gassot state this for tori, for the defocusing sign (Remark 1.3: "this result is also valid in \(\mathbb T^d\)"; Theorem 1.2 contains the case \(\sigma=s\) and small data, because the bad data are dense). Proposed text:

```latex
For the nonlinearities $\pm|u|^{p-1}u$ with odd $p\ge7$ there is a similar effect in norms of small positive order, $0<s<\frac12-\frac2{p-1}$: see \cite[Theorem~2]{CCT03} for the real line, and \cite[Theorem~1.2 and Remark~1.3]{CG25} for the circle and the defocusing sign.
```

```latex
\bibitem[CG25]{CG25} R.~Carles and L.~Gassot, \emph{Pathological set with loss of regularity for nonlinear Schr\"odinger equations}, Ann. Inst. H. Poincar\'e C Anal. Non Lin\'eaire \textbf{42} (2025), no.~3, 715--753; arXiv:2304.10958.
```

(Crossref agrees. Their nonlinearity is \(|\psi|^{2m}\psi\), so \(p=2m+1\).)

**R2. State of knowledge for exactly this equation (end of l. 120).** Bernier, Faou and Grébert comment on the result of Grébert and Thomann in one line. The line shows what was missing and what Theorem 1 adds:

```latex
Bernier, Faou and Gr\'ebert comment on the result of \cite{GT12} with the words ``but without arbitrary growth of the high Sobolev norms'' \cite[Section~1]{BFG20}.
```

**R3. Focusing sign in dimension two (l. 114 and 680).** The theorem of Guardia, Haus and Procesi also holds for the focusing sign (their Remark 1.5). The paper speaks only of defocusing equations, so a reader may think that Theorem 1 gives something new on \(\mathbb T^2\) in the focusing case. In l. 114 add after "with the same bound for the time": "and, by their Remark 1.5, also for the focusing sign". Replace the last sentence of l. 680 by

```latex
On the square torus $\T^2$ the theorems of Haus and Procesi \cite{HP15} and of Guardia, Haus and Procesi \cite[Theorem~1.4 and Remark~1.5]{GHP16} are stronger, since they cover all $\sigma>1$.
```

The abstract can stay as it is.

**R4. Unbounded orbits on the circle (l. 670).** This is the question of the sheet P151, so the known examples on the circle should be named there, not only \(\mathbb R\times\mathbb T^d\):

```latex
On the circle one knows such solutions for the cubic Szeg\H{o} equation \cite[Theorem~1]{GG17} and for an equation with a constructed nonlocal term \cite[Corollary~1]{Bou95}.
```

(Bourgain, p. 132: one smooth datum, \(\limsup_{t\to\infty}\|u(t)\|_{H^{s_0}}=\infty\) for some \(s_0\); \(\Gamma(u)\) contains projections. Checked in the scan.)

**R5. A stronger remark at no cost (l. 105 and 664).** In (i) one can also keep the \(H^s\) norm small for any given \(s<\sigma\). For \(s\ge1\) this contains mass and energy, so the text below takes \(s\ge1\). This is a direct answer to the question with which the introduction begins (l. 76). Proposed text for l. 105:

```latex
In (i) one can also achieve that $\sum_n|u_n(t)|\le\kappa$ and $\|u(t)\|_{H^s}\le\kappa$ for $0\le t\le T$, with any prescribed $\kappa>0$ and $1\le s<\sigma$. So $|u(t,x)|$, the mass, the energy and all Sobolev norms of order at most $s$ stay small during the whole time.
```

Proof for Section 5.3 (checked):

```latex
Moreover, let $0\le s<\sigma$. The estimate in Section~\ref{subsec:local} with $s$ instead of $\sigma$ and Gronwall's inequality give $\sum_m(1+|m|)^s|U_m(t)|\le C_s\vrh$ on $[0,T]$, where $C_s$ does not depend on $k$ and $\vrh$, because $\|U\|_1\le2b\vrh$ and $\vrh^4T=\tau_*$. Hence $\|u(t)\|_{H^s}\le C_sk^s\vrh$. In part (i) this is at most $C_s'k^{s-\sigma}\delta$ by \eqref{eq:eps}, and it tends to $0$ as $k\to\infty$.
```

The words "the growth of the \(H^\sigma\) norm comes only from high frequencies" (l. 105) can stay after this.

### Optional

- **O1 (l. 680).** Say that \(\Gamma\) is a lattice of rank \(m\) and that the \(H^\sigma\) norm uses the frequencies in the dual lattice. Part (ii) holds there as well, with constants that depend on \(\gamma\).
- **O2 (l. 196).** "There the length of the chain is fixed" can be read as one fixed length. Better: "There the length of the chain does not depend on the size of the data".
- **O3 (l. 676).** "changes the actions of the low modes by amounts of order \(\varrho^2\eta^2\)": the actions of the two high modes of a link change by the same order. Delete "low", or write "of the modes in a link".
- **O4 (notation).** \(\kappa\) is a bound (l. 105), an exponent (l. 124) and the parity sign (Sections 3 and 5). Another letter in l. 124, for example \(\eps'\), removes the worst case.
- **O5 (Provenance).** After the final verdict this sentence is true and may be added: "One of the two auditors then compared this text with the audited one line by line and checked the parts that are new; it found no error."

## 6. `SHEET-TEXT-GROWTH.md`, version of 17:46:26 (sha256 `ac82e14c…`)

Against Sections 7 and 8 of my audit: the label, the statement, "What is not proved", "What was known" and the sentence on novelty are right. Section (e) quotes both audits word for word (compared by script). The recommendation not to put P151 into the list `partial` agrees with my Section 2. "No progress on \(\mathbb T^2\)" is right, although Theorem 1 (i) holds on \(\mathbb T^2\) by functions of one variable, because stronger theorems are known there.

**Must be changed before use**

- **S1, (g), line for P191.** "For every \(\sigma>3\) growth in \(H^\sigma\) … is proved" has no hypothesis. The sheet P191 treats equations with \(\varphi''(0)\ne0\) and any \(\varphi'(0)\), and it lists "Sobolev norms for \(\varphi'(0)\ne0\)" as open. Write:

```latex
If \(\varphi'(0)=0\) and \(\varphi''(0)\ne0\), then for every \(\sigma>3\) and every \(A\) there are data of size \(\varepsilon\) in \(H^\sigma\) whose norm grows by the factor \(A\) within a time \(C_A\varepsilon^{-4}\); see ``Our progress'' on the sheet P151 (AI-generated, not refereed, not checked by a human).
```

- **S2, (g), item on Bourgain 1995.** "the solutions with \(\|u(0)\|_{H^s}<\delta\) are unbounded in \(H^{s_0}\)" can be read as a statement on every single solution. Corollary 2 says that the *set* of all values \(u(t)\), \(t>0\), of these solutions is unbounded. Write "the solutions with … do not stay in a bounded subset of \(H^{s_0}\)", as in the paper.

**Should be changed**

- **S3, (f), last bullet.** "Refereed" and "confirmed by experts" are false, so they must not be used in any combination. "Proved" is acceptable together with "AI-generated", "not refereed" and "not checked by a human"; "verified" only in the usual label with its parenthesis (see below). Split the bullet.
- **S4, (b).** Say "for suitable data" ("the \(H^\sigma\) norm of suitable solutions can grow …") and add "not checked by a human".
- **S5, (a), part (ii).** The words "the solution exists on \([0,T]\)" are missing; they are in (i).
- **S6, (d), optional line for `partial`.** Add "AI-generated, not refereed".
- **S7.** The number of pages (17) has to be updated if the version of 19:15 is longer.

**No objection:** "verified (passed hostile audit and blind reconstruction)" at the beginning of `our_progress`. This is the usual label in `problems.yaml` (68 entries), the parenthesis says what it means, and the line ends with "AI-generated, unrefereed, not checked by a human".

## 7. The two reconstructions

Quick reading, no audit. I recomputed the main numbers and the order of the choices.

| | `BLIND-GROWTH.md` | `BLIND-GROWTH-2.md` |
| --- | --- | --- |
| input | statement and one sentence of hint, which names the main idea | statement only |
| covers | (i), (ii), odd and even data | (i), (ii), odd and even data |
| links | \(\{M_r,g_r,g_r\}\), \(\{M_{r-1},\alpha_r,\beta_r\}\) as in the paper, other parametrisation | two triples with four different low modes, \(n_j+p_1+p_2=n_{j+1}+p_3+p_4\), coupling 12 |
| growth of the high modes | geometric, \(M_r\ge M_0e^{\mu r/J}\) | linear, \(n_j\approx1+jB/J\) |
| closure under resonances | expansion for large \(m\) over a field of rational functions | generic choice, always for a symmetric set |
| transport | virial identity for the first moment | initial packet on two sites with a momentum; almost conserved momentum; finite speed of propagation |
| why \(\sigma>3\) | low modes against \(\eta^2\sim J^{-2}\) | the same |

- Both are complete as far as I can see. I found no gap.
- Main idea: the same in both (low modes of equal amplitude as a fixed background, a small amplitude that hops along a chain of resonances of degree six). The second agent found it without a hint. This is good evidence for the theorem.
- The execution is really different in the transport step and in the closure step, so the two texts are independent checks of the two hardest parts.
- The sentence "Independent proofs" in the paper (l. 687) is correct.

## 8. Side remarks for the coordinator

- **Correction of my own report.** `AUDIT-GROWTH.md`, table in Section 5, gives wrong pages for Takaoka, DCDS 40 (2020). Right is 6371–6398 (Crossref). The paper and `LIT-GROWTH.md` have the right pages.
- `GROWTH.md` (17:34), section 5, still says "a Sobolev norm of positive order" in the sentence on novelty. For \(\varphi(y)=y^m\), \(m\ge3\), this is too broad (R1). The paper has the right words.
- The sheet and the paper P191 contain the sentence "a condition like \(\varphi''(0)\ne0\) is necessary, because the cubic equation is integrable". Both audits rejected this sentence for P151. Correct is: "some condition that excludes the cubic equation is necessary".

## 9. Verdict on the version of 19:15 UTC

To be written.
