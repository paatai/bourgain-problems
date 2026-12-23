# SHEET-TEXT: P027

Written on 22 December 2026 by the constructor (AI, Grok Build). Proposal only: no sheet and no status file was changed. The texts belong to the version of the paper
of 22 December 2026 with 11 pages (`papers/p027-disc-algebra-operators-into-b-l2.pdf`, title "An operator from the disc algebra into B(l^2) that does not extend to C(T)").
The LaTeX blocks (a), (b), (c) were compiled together in a scratch copy of the sheet: 3 pages, no overfull box, no undefined command, every page looked at. The YAML lines in (d) were read back with a parser.

For the coordinator, before the texts are used:

1. **What the gates cover.** The first version (part (i) of the theorem, and a lower bound with the exponent 1/4 and matrices of unspecified size) passed the audit and the blind reconstruction. The auditor then read the paper in the present
   form completely (`AUDIT.md`, Section 9, 13:02 UTC): valid with minor fixes of the text, no error in the proofs. The fixes R1 to R5 and the optional changes 1 to 5 of that section are made; no statement, formula or proof was changed after this reading.
   The blind agent was given the exponent 1/4 and has 1/2 in Remark C of `BLIND.md`. The last paragraph of (a) and the lines in (d) say this.
2. **Growth.** The bound in (ii) is called "not optimised", as `AUDIT.md`, Section 7, asks.
3. **Literature verdict.** I suggest to keep the word UNCLEAR and to add "evidence updated on 22 December 2026". We found no earlier answer, but some sources could not be read.

## (a) Section "Our progress" (replaces everything from `\section{Our progress}` up to the line "Prepared with ...")

```latex
\section{Our progress}
\textbf{Label: verified (passed hostile audit and blind reconstruction).}

The answer to the question is no.

\emph{Notation.} \(\T\) is the unit circle (\(\Pi\) in the quotation), \(A\subset C(\T)\) is the disc algebra, \(M_d\) is the space of complex \(d\times d\) matrices with the operator norm, and ``operator'' means bounded linear operator. An extension of \(u\colon A\to X\) is an operator \(C(\T)\to X\) that agrees with \(u\) on \(A\).

\emph{Theorem.} (i) There is an operator \(u\colon A\to B(\ell^2)\) that has no extension \(C(\T)\to B(\ell^2)\). (ii) There is an absolute constant \(c>0\) such that for every \(d\ge3\) there is an operator \(u_d\colon A\to M_d\) with \(\|u_d\|\le1\) all of whose extensions \(C(\T)\to M_d\) have norm at least \(c\,(\log d)^{1/2}(\log\log d)^{-3/2}\).

\emph{What it answers.} This is a negative answer to the case \(X=B(\ell^2,\ell^2)\) of the question in Remark~(4), p.~30, of the source. The general problem of the remark remains open (see below). The bound in (ii) is not optimised; the known upper bound is \(C\log d\).

\emph{Pisier's theorem of 1997 is different.} His homomorphism from \(A\) into \(B(H)\) is bounded and not completely bounded, but it does have a bounded linear extension to \(C(\T)\). Conversely, \(u\) is not a homomorphism, and nothing follows for polynomially bounded operators or for the similarity problem.

\emph{Idea of the proof.} Fix \(n\ge1\) and take on \(C(\T)\) the norm \(\max\{\|g\|_\infty,\,n^{1/2}\|g\|_2\}\). An average of Riesz products is a trigonometric polynomial \(\rho\) with \(\|\rho\|_1\le2\) whose Fourier coefficients at all \(k\ge0\) have modulus at most \(n^{-1/2}\), while those at \(-4,-4^2,\dots,-4^n\) are at least of order \(1/(1+\log n)\). For \(f\in A\) only the coefficients at \(k\ge0\) matter, so \(f\mapsto\rho*f\) has norm at most \(2\) on \(A\). For each of the two terms of the norm alone there is a good extension to \(C(\T)\), but none is good for both: it would have to nearly cancel the coefficients of \(\rho\) at \(-4^j\) by a function of small \(L^1\) norm, which is impossible by the theorem of F.~and M.~Riesz and Paley's inequality. To pass to matrices, one multiplies the rows of a fixed matrix, found by a random choice, by the values of \(\rho*f\) at roots of unity. With the norm above, the values form a well complemented subspace of a matrix space.

\emph{Consequences.} The canonical map \(A\mathbin{\widehat\otimes_\pi}S_1\to C(\T)\mathbin{\widehat\otimes_\pi}S_1\), where \(S_1\) is the trace class on \(\ell^2\), is not an isomorphic embedding (by standard duality). There are operators without extension from \(A\) into the compact operators on \(\ell^2\), into dyadic \(\mathrm{BMO}\) (functions modulo constants) and into a dual Banach lattice, and there is an operator \(H^\infty\to B(\ell^2)\) without extension to \(L^\infty(\T)\).

\emph{What was known.} Every operator from \(A\) into \(X\) extends if \(X=\ell^\infty\) or if \(X\) has finite cotype, and an operator of rank \(r\ge2\) into any \(X\) extends with norm at most \(C\log r\) times its norm (all in the source). We found no earlier answer for \(B(\ell^2)\), but we could not consult all relevant sources, for example Pisier's Lecture Notes in Math.~1618 and Bourgain's paper in Israel J. Math. 77 (1992).

\emph{What stays open.} To describe all spaces \(X\) for which every operator from \(A\) into \(X\) extends to \(C(\T)\); the right order of growth in (ii); and whether the functional calculus of every polynomially bounded operator on a Hilbert space has a bounded extension to \(C(\T)\).

{\sloppy The proofs are written up in the paper ``An operator from the disc algebra into \(B(\ell^2)\) that does not extend to \(C(\T)\)'' (11 pages, 2026, \texttt{papers/}\allowbreak\texttt{p027-disc-algebra-}\allowbreak\texttt{operators-into-b-l2.pdf}). They were generated by an AI system (Grok Bot using Grok Build). A first version, with the exponent \(1/4\), passed a hostile audit and a blind reconstruction by other AI agents. The present form (exponent \(1/2\)) combines the two arguments; the auditing agent read it and found no error in the proofs. The paper is not refereed, and no human has checked it.\par}
```

## (b) "What remains" (replaces the two lines `\paragraph{What remains}` and "the question.")

```latex
\paragraph{What remains}
In the literature: the question as stated. It is answered in the section ``Our progress''. The general problem of the remark, to determine all spaces \(X\) for which every operator from \(A\) into \(X\) extends to \(C(\Pi)\), stays open.
```

## (c) Corrections of the evidence section

1. First sentence of "Previous results": `Literature verdict recorded on 5~December 2026: \textbf{UNCLEAR}; evidence updated on 22~December 2026.`
2. The list under "Evidence". Reasons: "No later paper answers it" says more than we know; the page number and the origin of the rank bound were missing (the bound is Bourgain's, Corollary 2.6(i) of the source, and Pisier refers
   to him for the deduction); Pisier's paper of 1997 should be named, because automatic search summaries say wrongly that it answers the question (`AUDIT.md`, Sections 0 and 5). New list:

```latex
\begin{itemize}
\item Question verified in Acta Math. 152 (1984), \S{}2, Remark (4), p.~30. We found no later paper that answers it; not all relevant sources could be consulted (see ``Our progress'').
\item Known: every rank-$n$ operator on \(A\), \(n\ge2\), extends with norm at most \(C\log n\) times its norm: Corollary 2.6(i), p.~20, of the source, for every target space. For general target spaces this is sharp (Remark (2), p.~30). See also Pisier, Michigan Math. J. 39 (1992): "every rank n operator on A extends to the whole of C(T) with norm at most C Log n".
\item Haagerup--Pisier, Canad. J. Math. 41 (1989) do not answer it.
\item Pisier, J. Amer. Math. Soc. 10 (1997), does not answer it: his homomorphism \(A\to B(H)\) is bounded and not completely bounded, but it has a bounded linear extension to \(C(\T)\) (see below).
\end{itemize}
```

3. The two items under "Remark (ours, unaudited)". Item 1: the equivalence is correct (proof below). But the bound \(O(\log n)\) is not "trivial": it is Bourgain's theorem, used for operators into \(M_n\), which have rank at most \(n^2\).
   And the constants are now known to be unbounded. Item 2: the answer is yes. New text:

```latex
\paragraph{Remark (ours)}
\begin{itemize}
\item By w*-compactness the question is equivalent to the question whether operators \(A\to M_n\) have extensions with constants that do not depend on \(n\), that is, whether \(A\mathbin{\widehat\otimes_\pi}S_1^n\) embeds into \(C(\T)\mathbin{\widehat\otimes_\pi}S_1^n\) uniformly in \(n\). Here \(S_1^n\) is the dual space of \(M_n\). The rank bound above gives \(O(\log n)\) for these constants. By the theorem under ``Our progress'' they are not bounded: they are at least \(c\,(\log n)^{1/2}(\log\log n)^{-3/2}\) for \(n\ge3\).
\item A natural test case was the functional calculus \(A\to B(\ell^2)\) of Pisier's polynomially bounded operator that is not similar to a contraction (J. Amer. Math. Soc. 1997). It is not completely bounded, but it has a bounded linear extension to \(C(\T)\) (Corollary~14 of the paper named under ``Our progress''; this is implicit in Remark~3.1 of the arXiv version of Pisier's paper). So it does not answer the question.
\end{itemize}
```

   *Proof of the equivalence in item 1* (for the auditor; not in the paper in this form). Suppose that every operator \(v\colon A\to M_n\) has an extension of norm at most \(K\|v\|\), with \(K\) independent of \(n\). Let \(u\colon A\to B(\ell^2)\) be an operator and
   let \(P_n\) be the projection onto the first \(n\) coordinates. Then \(P_nuP_n\) has an extension \(U_n\) with \(\|U_n\|\le K\|u\|\). The space of operators \(C(\T)\to B(\ell^2)\) is the dual space of \(C(\T)\mathbin{\widehat\otimes_\pi}S_1\), so the sequence \((U_n)\) has a
   weak* cluster point \(U\), and \(U(f)=\lim P_nu(f)P_n=u(f)\) in the weak* topology for \(f\in A\). Conversely, if every operator \(A\to B(\ell^2)\) extends, then by the open mapping theorem it extends with norm at most \(K\) times its norm; for
   \(v\colon A\to M_n\subset B(\ell^2)\) compress the extension to the first \(n\) coordinates. The form with \(S_1^n\) follows from the duality \((E\mathbin{\widehat\otimes_\pi}S_1^n)^*=B(E,M_n)\) as in Proposition 8 of the paper; this step with constants is in `CHANGES-SINCE-AUDIT.md`, Section 5.
4. Optional: "Location. \S{}2, Remarks (4)" could get the page number: "\S{}2, Remarks (4), p.~30".

## (d) Lines for the status files

project_status.yaml, list `solved` (the question of the sheet is the case X = B(l^2, l^2), and it is answered completely):

```yaml
  P027: 'negative answer to the question of the sheet, the case X = B(l^2, l^2): there is a bounded operator from the disc algebra into B(l^2) without a bounded extension to C(T), and there are operators of norm at most 1 into the d x d matrices all of whose extensions have norm at least c (log d)^(1/2) (log log d)^(-3/2), not optimised; to describe all target spaces X for which every operator extends stays open; 22 December 2026, passed hostile audit (also in the final form) and blind reconstruction (started from the exponent 1/4, found 1/2 as well)'
```

README table (`our_progress` in problems.yaml, `OUR` in scripts/target_pages.py):

```text
verified (passed hostile audit and blind reconstruction): the answer is no; there is a bounded operator from the disc algebra into B(l^2) that has no bounded extension to C(T), and for every d >= 3 there is an operator of norm at most 1 into the d x d matrices all of whose extensions have norm at least c (log d)^(1/2) (log log d)^(-3/2) (not optimised; the known upper bound is C log d). This is different from Pisier's theorem of 1997, whose homomorphism is not completely bounded but has a bounded extension to C(T). No earlier answer found, but the literature check is incomplete. Open: to describe all spaces X for which every operator from the disc algebra into X extends to C(T)
```

If only one line fits (sentence of the auditor):

```text
The answer is no for X = B(l^2, l^2): some bounded operator from the disc algebra into B(l^2) has no bounded extension to C(T) (proof checked internally, not refereed; literature check incomplete).
```

recorded_results.yaml (the date is the Pacific time of the later of the two gates for the first version, 11:36 UTC. If you want the time at which the final form was audited, 13:02 UTC, it is '2026-12-22 05:02'):

```yaml
P027:
  date: '2026-12-22 03:36'
  title: 'A negative answer to a question of Bourgain (1984): a bounded operator from the disc algebra into B(l^2) without a bounded extension to C(T)'
  keywords: [disc algebra, extension of operators, operators on Hilbert space, Riesz products, Paley inequality, random matrices, projective tensor products, complete boundedness]
```
