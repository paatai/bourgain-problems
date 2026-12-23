# SHEET-TEXT-3: P032, negative answer

Entered in the sheet at 15:11 UTC. Later changes: `SHEET-TEXT-4.md`.

**READY TO ENTER** (22 December 2026, 15:09 UTC). Written by the constructor (AI, Grok Build). Proposal only: no sheet and no status file was changed.

The gates:

- Hostile audit: final verdict VALID (`AUDIT-3.md`, Section 14, 15:00 UTC = 07:00 Pacific time).
- Blind reconstruction with a one-line hint: complete (`BLIND-3.md`, constant 5376).
- Blind reconstruction without a hint: complete (`BLIND-3B.md`, constant 6560). The task text of this agent said that both statements are false for the disc algebra.
- No human has checked the proof.

The LaTeX blocks (a), (b), (c), with the optional paragraph, were compiled together in a scratch copy of the sheet: 4 pages, no warning, no overfull box, the changed pages looked at. The YAML blocks in (d) were read back with a parser.
The texts belong to the paper `papers/p032-uniformly-convergent-taylor-series-dual.pdf` (10 pages, title "The dual of the space of uniformly convergent Taylor series does not have the Grothendieck property").

For the coordinator:

1. **Literature verdict.** OPEN stays, as you decided, with "evidence updated on 22 December 2026": the fields `status` and `status_label` in `problems.yaml` record the literature, and we found no earlier answer.
2. **The old remark.** Item 1 (the Grothendieck property implies cotype 2) is empty now, because its hypothesis is false. Item 2 (rotation-invariant operators are 2-summing) is still true. It is kept as one optional paragraph of two sentences in (a).
3. **Scope.** The new text speaks of the cotype of U* only through the question that the sheet P032 already quotes. The file `problems/p119-.../problem.tex` contains the string "P032"; I did not open it, and I propose no text for it.
4. **Sentence that says too much in the present sheet.** "The latest structural papers on U (2007) do not settle it": we have not read the full text of that paper. Corrected in (c).

## (a) Section "Our progress" (replaces everything from `\section{Our progress}` up to the line "Prepared with ...")

```latex
\section{Our progress}
\textbf{Label: Answered negatively (AI-generated proof, audited by AI, not checked by a human).}

The answer to the question is no.

\sloppy
\emph{Notation.} \(S_nf\) is the \(n\)-th partial sum of the Taylor series of \(f\), and \(\|f\|_U=\sup_n\|S_nf\|_\infty\). ``Operator'' means bounded linear operator.

\emph{Theorem.} There is an absolute constant \(C\) such that for every \(n\ge1\) there are operators \(J\colon\ell^1_n\to U\) and \(Q\colon U\to\ell^1_n\) for which \(QJ\) is the identity of \(\ell^1_n\) and \(\|J\|\,\|Q\|\le C\). (The proof gives \(\|J\|\le16\) and \(\|Q\|\le40\).)

\emph{Corollary.} (i) \(U^*\) contains the spaces \(\ell^\infty_n\) uniformly in \(n\), so it does not have finite cotype. (ii) \(U^*\) does not have the Grothendieck property. (iii) There is an operator \(U\to L^1(0,1)\) that is not 2-summing. The theorem and the corollary hold also for the space of all continuous functions on the circle whose Fourier series converges uniformly (symmetric partial sums).

\emph{What it answers.} Part (ii) is a complete negative answer to the question in the quotation, with the definition of the Grothendieck property on p.~945 of the source. Part (i) also answers the question about the cotype of \(U^*\) that is quoted under ``Evidence''.

\emph{Idea of the proof.} Let \(D_L\) be the Dirichlet kernel, \(X=\|D_L\|_1\) and \(H=D_L/X\), as functions of \(t\in\R/\Z\). For \(f\in U\) the integral of \(f(t)D_L(t)e^{-2\pi irt}\) is the sum of the coefficients \(\hat f(k)\) with \(|k-r|\le L\). This is a difference of two partial sums of \(f\) at the point~\(1\). Hence \(|\int fHg|\le2X^{-1}\|f\|_U\sum_k|\hat g(k)|\) for every trigonometric polynomial \(g\). On the other hand, \(|\int fHg|\le2\|f\|_\infty\) if \(g(t)=\prod_j(1+\theta_j\operatorname{Re}\Phi_j(Mt))\) is a Riesz product with mean \(1\) and signs \(\theta_j\), and \(M\) is large. For \(\Phi_1,\dots,\Phi_n\) we take products of functions \(e^{2\pi i\lambda\sigma}\) in different frequency scales, where \(\sigma\) is a fixed periodic function of class \(C^1\) that consists of quadratic pieces. The numbers \(\lambda\) are chosen such that in every product of two or more of the functions \(\Phi_j,\overline{\Phi_j}\) with different indices some of the quadratic phases cancel. So the sum of the absolute values of the Fourier coefficients of such a product is much smaller than \(X\), and these products and the constant term can be removed from the expansion of the Riesz product. We obtain \(|\sum_j\theta_j\int f(t)H(t)\operatorname{Re}\Phi_j(Mt)\,dt|\le3\|f\|_U\) for all signs, and this gives \(Q\). The operator \(J\) maps the unit vectors to the functions \(\chi(t)\Phi_j(Mt)\), up to a character, where \(\chi\) is a smooth version of the sign of \(D_L\). These functions are bounded in \(U\), because the partial sums of \(\Phi_j\) are bounded, the Fourier coefficients of \(\Phi_j\) are at most \(1/X\), and the partial sums of \(\chi\) are \(O(X)\).

\emph{Comparison with the disc algebra.} The dual of the disc algebra has the Grothendieck property and cotype~2 (Bourgain, Acta Math. 152 (1984), Corollaries 2.7 and 2.11). In the proof above, the first of the two bounds for \(\int fHg\) uses the partial sums of \(f\). It is false with \(\|f\|_\infty\) in place of \(\|f\|_U\).

\emph{What was known.} \(U^*\) is weakly sequentially complete, and each of its reflexive subspaces embeds in \(L^p\) for some \(1<p<\infty\) (source, p.~948). The theorem does not contradict this, since the copies of \(\ell^\infty_n\) have finite dimension. As far as we know the question was open. We searched zbMATH (also by reference lists), arXiv and Crossref and found no earlier answer, but not all relevant sources could be read, for example the full text of the paper of Lef{\`{e}}vre and Rodr{\'{\i}}guez-Piazza (2007) and the text of the problem in the 1994 edition of the problem book (Lecture Notes in Math. 1573, Problem 1.2).

\emph{What we did not treat.} The polynomials in the proof have very large degrees. We did not look for good bounds. We do not know whether every operator from \(U\) to \(\ell^2\) is 2-summing.

The proof is written up in the paper ``The dual of the space of uniformly convergent Taylor series does not have the Grothendieck property'' (10 pages, 2026, \texttt{papers/}\allowbreak\texttt{p032-uniformly-}\allowbreak\texttt{convergent-taylor-}\allowbreak\texttt{series-dual.pdf}). It was generated by an AI system (Grok Bot using Grok Build). It passed a hostile audit by another AI agent. Two other AI agents were given the statements without being told whether they are true, one of them with a hint of one line. Both found complete proofs by the same method. The paper is not refereed, and no human has checked it.
```

Optional paragraph (item 2 of the old remark, still true; it passed the earlier audit and the earlier blind reconstruction), to be placed after "What was known":

```latex
\emph{Rotation-invariant operators.} An operator as in (iii) cannot be rotation-invariant: if \(Y\) is a Banach space of cotype~2, then every operator \(T\colon U\to Y\) with \(\|T(f(\eta\,\cdot))\|=\|Tf\|\) for all rotations \(\eta\) satisfies \(\pi_2(T)\le C(Y)\|T\|\). This follows from Vinogradov's weak-type inequality for functionals on \(U\) (1976) and Maurey's theorem; for multipliers into sequence spaces with an unconditional canonical basis it is a result of F.~Lust-Piquard (1981).
```

## (b) "What remains" (new paragraph at the end of "Previous results"; the sheet has none at present)

```latex
\paragraph{What remains}
In the literature: the question as stated. It is answered in the section ``Our progress''.
```

## (c) Changes in "Previous results"

1. First sentence:

```latex
Literature verdict recorded on 5~December 2026: \textbf{OPEN}; evidence updated on 22~December 2026.
```

2. In the list under "Evidence" the two items on Saccone stay. Replace the item on Lefèvre and Rodríguez-Piazza, add one sentence at the end of the item "A related question of Bourgain", and replace the last item ("None states the Grothendieck property for U*"):

```latex
\item P. Lef{\`{e}}vre, L. Rodr{\'{i}}guez-Piazza, Math. Ann. 338 (2007), 11--31, "On the structure of spaces of uniformly convergent Fourier series": \(U\) does not have the Gordon--Lewis property. We could not read the full text. The abstract, the introduction, the review in zbMATH and the summary in Lef{\`{e}}vre's habilitation thesis do not mention the question.
```

```latex
By the theorem under ``Our progress'' \(U^*\) does not have finite cotype.
```

```latex
\item S. V. Kislyakov, "Banach spaces and classical harmonic analysis", Handbook of the Geometry of Banach Spaces, Vol. 1 (2001), 871--898, calls \(U\) "still mysterious" (read in the preprint ESI 711 of 1999, p.~20). He states that \(U^*\) is weakly sequentially complete and does not mention the question.
\item We found no paper that answers the question. Not all relevant sources could be read (see ``Our progress'').
```

3. The paragraph "Most recent source confirming openness":

```latex
\paragraph{Most recent source confirming openness}
no explicit statement after 1990 was found.
```

## (d) Lines for the status files

`README.md` is rendered from the YAML files by `scripts/render_readme.py`, so it needs no lines of its own. P032 is already in the list of problems with recorded work.

project_status.yaml, list `solved`:

```yaml
  P032: 'negative answer: the dual of the space U of uniformly convergent Taylor series does not have the Grothendieck property, that is, some bounded operator from U* to l^2 is not absolutely summing; the reason is that U contains uniformly complemented copies of the spaces l^1_n, so U* contains the spaces l^infinity_n uniformly and has no finite cotype (a further question of Bourgain, 1984); the same holds for the space of uniformly convergent Fourier series; no earlier answer found, but not all relevant sources could be read; AI-generated proof, not checked by a human; 22 December 2026, passed hostile audit and two blind reconstructions (one with a one-line hint, one without)'
```

problems.yaml (`our_progress`; `status`, `status_label` and `solution` stay as they are) and the same text in `OUR` in `scripts/target_pages.py`:

```yaml
  our_progress: 'Answered negatively (AI-generated proof, audited by AI, not checked by a human; passed hostile audit and two blind reconstructions, one of them without a hint): the dual of U does not have the Grothendieck property. There is an absolute constant C such that for every n the identity of l^1_n factors through U with norms at most C; so U* contains the spaces l^infinity_n uniformly and has no finite cotype (which answers a further question of Bourgain), some bounded operator from U* to l^2 is not absolutely summing, and some bounded operator from U to L^1 is not 2-summing. The same holds for the space of uniformly convergent Fourier series. The dual of the disc algebra is different: it has the Grothendieck property and cotype 2 (Bourgain). No earlier answer found, but the literature check is incomplete'
```

If only one line fits:

```text
Answered negatively (AI-generated proof, audited by AI, not checked by a human): U* does not have the Grothendieck property and has no finite cotype, because U contains uniformly complemented copies of l^1_n.
```

recorded_results.yaml (replaces the entry P032; the date is the Pacific time of the later gate, that is, of the final verdict of the audit):

```yaml
P032:
  date: '2026-12-22 07:00'
  title: 'A negative answer to a question of Bourgain (ICM 1983): the dual of the space of uniformly convergent Taylor series does not have the Grothendieck property'
  keywords: [uniformly convergent Fourier series, Grothendieck property, cotype, absolutely summing operators, complemented subspaces, Riesz products, quadratic exponentials, disc algebra]
```

## (e) One line at the top of the older files in this folder (entered on 22 December 2026, 15:09 UTC)

`CONSTRUCTOR.md`:

```text
> **Note added later.** The question was answered later, in the negative: see CONSTRUCTOR-3.md and papers/p032-uniformly-convergent-taylor-series-dual.pdf. Where this file says that the question is open, it is out of date. The theorem of this file does not depend on the answer.
```

`CONSTRUCTOR-2.md`:

```text
> **Note added later.** The question was answered later, in the negative: see CONSTRUCTOR-3.md and papers/p032-uniformly-convergent-taylor-series-dual.pdf. U* has neither the Grothendieck property nor finite cotype. So the implication "Grothendieck property implies cotype 2" for U* is empty. Lemma 1 (complemented copies of l^infinity_n(U) in U), its corollary and Proposition 2 do not depend on the answer.
```

`NOTE.md`:

```text
> **Note added later.** The question was answered later, in the negative: see CONSTRUCTOR-3.md and papers/p032-uniformly-convergent-taylor-series-dual.pdf. Sections 0 to 5 and 6.1 to 6.5 were written before that and treat the question as open.
```
