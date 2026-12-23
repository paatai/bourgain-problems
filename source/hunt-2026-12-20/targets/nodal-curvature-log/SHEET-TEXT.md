# SHEET-TEXT: P257, final version

Written on 22 December 2026 by the constructor (AI, Grok Build), after the final audit report (`AUDIT.md`, 12:49 UTC: no gap) and the blind reconstruction (`BLIND.md`).
Proposal only: no sheet and no status file was changed. The LaTeX was compiled in a scratch copy of the sheet, with and without the repairs (d): 4 pages, no new overfull box,
every page looked at. The lines in (c) are ASCII, without "|", "[", "]". They contain ": ", so YAML needs quotes around them; read back with a YAML parser.
The page count (19), the title and the file name are those of the paper of 12:59 UTC (tex: sha256 `54bf1883…`, pdf: sha256 `16dcaba3…`).
**Added at 16:42 UTC: part (e) at the end, the changes after the second audit. The paper has a new version since 16:38 UTC (tex: sha256 `3fad0ce9…`, pdf: sha256 `639ed686…`); title, file name and page count are the same.**

## 0. For the coordinator, before the texts are used

1. **What passed which gate.** The first line and the last paragraph of (a) and the ends of the two texts in (c) say it, in the words of the end of Section 8.6 of the audit.
   The audit uses the numbers of the paper. **The sheet has other numbers**: Theorem 1 of the sheet is Theorem 2 of the paper, Theorem 2 of the sheet is Theorem 1 of the paper
   (its first bound), Theorem 3 is the same in both. The necessity of the logarithm is Proposition 4 of the paper, the example on the torus is Proposition 5.
2. **Status list.** P257 moves from `partial` to `solved` in project_status.yaml. The literature verdict of the sheet (OPEN) stays.
3. **Older results.** The results of 9 December on special surfaces stay in a short second subsection, as on the sheet of P334. I left out the description
   of the proof of \(\exp(C_M\sqrt E)\), the second bound \(\exp(C_M'E\log(E+2))\) and the reduction on tori of revolution, because Theorem 1 contains more.
4. **The two sentences on the OpenAI manuscript** ("What stays open") can be removed without any other change.

## (a) Section "Our progress" (replaces everything after \section{Our progress} up to the line "Prepared with ...")

```latex
\textbf{Label: verified (the bound \(K_\varphi\le C_ME\) passed a hostile audit and a blind reconstruction; on the other statements see the end of the first subsection).}

\subsection*{A linear bound on every compact real-analytic surface (22 December 2026)}
The answer is yes, in the stronger form: \(K_\varphi\ll E\) on every compact real-analytic surface, for each of the three definitions of total curvature in the source. The constant is not computed.

\emph{Notation.} Let \(M\) be a compact connected surface without boundary with a smooth Riemannian metric. Let \(\varphi\not\equiv0\) be a real eigenfunction, \(\Delta\varphi+E\varphi=0\) with \(E\ge1\), and let \(Z=\{\varphi=0\}\). A point of \(Z\) is regular if \(\nabla\varphi\ne0\) there. \(K_\varphi\) is the integral of \(|\kappa|\) over the regular part of \(Z\), where \(\kappa\) is the geodesic curvature of \(Z\), and \(\mathcal H^1(Z)\) is the length of \(Z\). Constants \(C_M\) depend only on \(M\) and its metric.

\emph{Theorem 1.} Let \(M\) and its metric be real-analytic. Then \(K_\varphi\le C_ME\) for every \(\varphi\) as above. Moreover, let \(Z\) be written as a union of closed curves \(\Gamma_1,\dots,\Gamma_l\) that together pass every regular point of \(Z\) once, and let \(P_i\) be a polygon with minimising geodesic sides inscribed in \(\Gamma_i\). Then \(\sum_iK(P_i)\le C_ME\), where \(K(P)\) is the sum of the exterior angles of \(P\).

\emph{The three definitions.} Formula (1.13) of the source defines the total curvature of a \(C^2\) curve as the integral of its curvature; for the regular part of \(Z\) this is \(K_\varphi\). Formula (1.14) is the supremum of \(K(P)\) over all inscribed polygons \(P\), and (1.15) is the limit of \(K(P)\) when the distances between adjacent vertices tend to zero; the second part of Theorem~1 bounds both. If \(Z\) has singular points, the source passes to nearby smooth nodal sets in the same eigenspace. This is covered too, because \(C_M\) does not depend on \(\varphi\).

\emph{The order \(E\) is attained.} On the torus \((\R/2\pi\Z)^2\) there is for every integer \(a\ge3\) an eigenfunction with \(E=a^2+(a-1)^2\) and \(K_\varphi\ge E\).

\emph{Theorem 2 (smooth metrics).} If the metric is only smooth, then \(K_\varphi\le C_M\bigl(E+\sqrt E\,\mathcal H^1(Z)\bigr)\).

With the bound of A.~Logunov and E.~Malinnikova (2018) for the length this gives \(K_\varphi\le C_ME^{5/4-\beta}\) with a universal \(\beta>0\). It gives \(K_\varphi\le C_ME\) on every surface for which the upper bound \(\mathcal H^1(Z)\le C_M\sqrt E\) in Yau's conjecture is true.

\emph{Theorem 3 (one disc).} Let \(u\not\equiv0\) be a real solution of \(\Delta u+Vu=0\) near the disc \(|z|\le12\) in the plane, where \(V\) is smooth, \(0\le V\le\frac1{400}\) and \(|\nabla V|\le1\), and let \(N=\log\bigl(\max_{|z|\le8}|u|/\max_{|z|\le1}|u|\bigr)\). Then the total curvature of \(\{u=0\}\) in \(|z|<1\) is at most \(C(1+N)\log(2+N)\) with an absolute constant \(C\). The logarithm is necessary, already for harmonic functions.

Eigenfunctions satisfy such an equation in discs of radius \(\varepsilon E^{-1/2}\) after rescaling, where \(\varepsilon\) depends only on \(M\).

\emph{Idea of the proof.} In such a disc one divides \(\varphi\) by a positive solution of the same equation. The complex gradient of the quotient is \(e^sF\) with \(F\) holomorphic and \(s\) bounded, and the curvature of \(Z\) in the rescaled disc is the derivative of \(\arg(e^sF)\) along \(Z\). Let \(Y=F/F'\). Where \(\mathrm{Re}\,Y'\ge-\frac12\), the curvature is at most twice the derivative of a bounded function plus an error. The error and the set where \(\mathrm{Re}\,Y'<-\frac12\) are controlled by one area integral, which is at most \(C(1+N+n\log(2+n))\) for every configuration of the \(n\) critical points. This gives Theorem~3. The mean value of \(N\) over all discs is at most \(C_M(1+E^{-1/2}\mathcal H^1(Z))\), so without the logarithm Theorem~2 would follow by summation. In the sum the logarithm disappears, because discs with many critical points are rare. This follows from an argument with the flux of the gradient of \(\log(|\nabla\varphi|^2+\frac E2\varphi^2)\), a function introduced by R.-T.~Dong.

\emph{What was known.} For the flat torus the bound is due to Bourgain and Rudnick, who note that the round sphere can be treated in the same way. For general real-analytic surfaces we know of no earlier bound outside this project. One result on nodal sets is taken from the literature, the bound \(\mathcal H^1(Z)\le C_M\sqrt E\) of H.~Donnelly and C.~Fefferman (1988) for real-analytic metrics. The proof also uses ideas of Dong (1992), of F.~Nazarov, L.~Polterovich and M.~Sodin (2005) and of G.~Roy-Fortin (2015). An intermediate bound \(C_ME^{3/2}\) of this project is superseded.

\emph{What stays open.} Smooth metrics: whether \(K_\varphi\le C_ME\) always holds. By Theorem~2 this would follow from the upper bound in Yau's conjecture. A manuscript generated by an AI model (OpenAI, ``Sharp nodal length on smooth surfaces'', September 2026, unrefereed) claims this upper bound for all smooth closed surfaces; we have not checked it. Explicit constants: \(C_M\) is not computed, and its dependence on \(M\) was not studied. Lower bounds: there is none for single eigenfunctions, since \(K_\varphi=0\) for \(\sin nx\) on the torus, as the source notes; on a general surface we do not know whether there are eigenfunctions with \(K_\varphi\ge c_ME\) for arbitrarily large \(E\). Surfaces with boundary are not treated.

{\sloppy The proofs are written up in the paper ``A linear bound for the total curvature of nodal lines on real-analytic surfaces'' (19 pages, 2026, \texttt{papers/}\allowbreak\texttt{p257-total-curvature-}\allowbreak\texttt{nodal-lines-}\allowbreak\texttt{linear-bound.pdf}). There Theorem~1 of this sheet is Theorem~2, and Theorem~2 of this sheet is Theorem~1. The proofs were generated by an AI system (Grok Bot using Grok Build). The bound \(K_\varphi\le C_ME\), Theorem~2 and, for harmonic functions, Theorem~3 passed a hostile audit and a blind reconstruction by other AI agents. The second part of Theorem~1 (polygons), Theorem~3 with \(V\ne0\), the necessity of the logarithm and the example on the torus passed the audit only. The paper is not refereed, and no human expert has checked it.\par}

\subsection*{Special surfaces (9 December 2026)}
On some surfaces the constant is explicit or the order is smaller: \(K_\varphi\le2\pi l(l-1)\) on the round sphere, where \(E=l(l+1)\); explicit bounds of order \(E\) on flat tori of any lattice and on flat Klein bottles; bounds of order \(\sqrt E\) for separable eigenfunctions on surfaces of revolution and on Liouville tori. The proofs of this section are written up in the note ``An explicit bound for the total curvature of nodal lines on real-analytic surfaces'' (32 pages, 2026). They passed a hostile audit and a blind reconstruction of their own. The main result of the note, \(K_\varphi\le\exp(C_M\sqrt E)\) on every compact real-analytic surface, is superseded by Theorem~1.
```

## (b) "What remains" (new paragraph between "Evidence" and "Most recent source confirming openness")

```latex
\paragraph{What remains}
In the literature: any bound for \(K_\varphi\) in terms of \(E\) on general real-analytic surfaces. The bound \(K_\varphi\ll E\), with a constant that is not computed, is proved in the section ``Our progress''. Smooth metrics, explicit constants and lower bounds stay open.
```

## (c) Lines for the status files

project_status.yaml, list `solved`:

```text
the stronger form of the question of Bourgain and Rudnick: on every compact real-analytic surface the total curvature of the nodal lines is at most C_M E, the order of the flat torus (attained there), for all three definitions of total curvature in the source; C_M depends only on the surface and is not computed; for smooth metrics the bound is C_M (E + sqrt(E) L) with the length L of the nodal set, and whether C_M E holds there stays open; 22 December 2026, passed hostile audit and blind reconstruction (the two definitions with polygons and the example on the torus passed the audit only); no human expert has checked it
```

README table (`our_progress` in problems.yaml):

```text
verified (passed hostile audit and blind reconstruction): on every compact real-analytic surface every real eigenfunction with eigenvalue E >= 1 has total nodal curvature K_phi <= C_M E, for all three definitions of total curvature in the source; this is the stronger form of the question, the order E is attained on the flat torus, and C_M depends only on the surface and is not computed. For smooth metrics K_phi <= C_M (E + sqrt(E) L) with L the length of the nodal set. In one disc of radius about E^(-1/2) with doubling exponent N the bound is C (1+N) log(2+N); in this local bound the logarithm is necessary, already for harmonic functions. The two definitions with polygons, the local bound for equations with a potential, the necessity of the logarithm and the example on the torus passed the audit only. No human expert has checked the proof. Earlier: explicit bounds on the round sphere (2 pi l(l-1)), flat tori and flat Klein bottles, and order sqrt(E) for separable eigenfunctions. Open: C_M E for all smooth metrics, explicit constants, lower bounds
```

Title line for the list of results (recorded_results.yaml; the date is the time of the later gate, the final audit report: 22 December 2026, 12:49 UTC):

```text
Total curvature of nodal lines on compact real-analytic surfaces: a bound of order E, as on the flat torus (question of Bourgain and Rudnick); earlier (9 December): the bound exp(C sqrt(E)) and explicit constants on special surfaces
```

Keywords (8):

```text
nodal sets, Laplace eigenfunctions, total curvature, real-analytic surfaces, doubling exponent, critical points, Dong function, inscribed polygons
```

## (d) Optional repairs on the same sheet

1. The sheet prints "K$_{p}$hi << E" three times (Location, Question, one-line summary). It should be \(K_\varphi\ll E\), and in the last two places
   "any explicit bound \(K(E)\)".
2. "Evidence" says that Zelditch's survey was not checked. Checked now (TeX file of arXiv:1808.03342): total curvature occurs only in one line that is
   commented out, as a question. New last sentence:

```latex
Zelditch's survey arXiv:1808.03342 (``Local and global analysis of nodal sets'') has no statement on total curvature (checked on 22~December 2026).
```

3. "Most recent source confirming openness" says "No later source found". There is a later one that asks for a related bound; I read it at the place
   (arXiv v2, page 10; the bibliographic data are from Crossref). Replace "No later source found." by:

```latex
A related bound was asked for later: N.~V.~Dang, G.~Rivi\`ere, ``Equidistribution of the conormal cycle of random nodal sets'', J. Eur. Math. Soc. 20 (2018), 3017--3071, arXiv:1509.00228v2, Section~2.3: ``Can one obtain at least some upper bounds on the conormal cycle of a deterministic nodal set?'' On a surface the unit conormal bundle of a smooth nodal set \(Z\) has the length \(2\int_Z\sqrt{1+\kappa^2}\,d\mathcal H^1\), so a bound for it is a bound for the length and for the total curvature.
```

   New since 12:39 UTC, optional: one more later source, named because of the credit that the audit asks for (F3 (b)). Read in the PDF on the author's page, page 310. It can follow the text above:

```latex
S.~Zelditch (``Eigenfunctions of the Laplacian of Riemannian manifolds'', manuscript, version of 15~August 2017, Remark~13.2) writes that it would be interesting to bound \(\frac12\int_\Omega\Delta\log|\nabla\varphi|^2\,dA\), which is the integral of the geodesic curvature over the boundary of a nodal domain \(\Omega\).
```

## (e) After the second audit (22 December 2026, 16:42 UTC)

Parts (a) to (d) are the texts of 13:01 UTC and are on the sheet since then. The paper has a new version (part F of `PAPER-CORRECTIONS.md`; tex: sha256 `3fad0ce9…`, pdf: sha256 `639ed686…`).
**It has 19 pages as before, so the number of pages on the sheet stays.** The following pairs refer to `problems/p257-total-curvature-nodal-sets-real-analytic-surface/problem.tex` (sha256 `1b43b0b6…`); each old text occurs
there exactly once. All four were compiled together in a scratch copy: 4 pages as before, no overfull box, pages 2 to 4 looked at.

**S1. "The three definitions": the half sentence of W2.** Text of the auditor in his corrected form of 16:40 UTC. The constants depend also on the immersion (example in part F of `PAPER-CORRECTIONS.md`, W2), so they must not be called \(C_M\).

old

```latex
for the regular part of \(Z\) this is \(K_\varphi\).
```

new

```latex
for the regular part of \(Z\) this is \(K_\varphi\). (If \(M\) is isometrically immersed in some \(\R^k\) and the curvature in \(\R^k\) is meant, then the integral is at most \(K_\varphi+C\mathcal H^1(Z)\le C'E\), where \(C\) and \(C'\) depend also on the immersion.)
```

**S2. Last paragraph of the first subsection: the second audit.** Text of the auditor, and the sentence "The second auditor gave its verdict before it had read the report of the first one."

old

```latex
Theorem~3 passed a hostile audit and a blind reconstruction by other AI agents. The second part of Theorem~1 (polygons), Theorem~3 with \(V\ne0\), the necessity of the logarithm and the example on the torus passed the audit only.
```

new

```latex
Theorem~3 passed two hostile audits and a blind reconstruction by other AI agents. The second auditor gave its verdict before it had read the report of the first one. The second part of Theorem~1 (polygons), Theorem~3 with \(V\ne0\), the necessity of the logarithm and the example on the torus passed the two audits only.
```

**S3. Label (first line of "Our progress").** Text of the auditor.

old

```latex
passed a hostile audit and a blind reconstruction; on the other statements see the end of the first subsection
```

new

```latex
passed two hostile audits and a blind reconstruction; on the other statements see the end of the first subsection
```

**S4 (optional). "What was known": the credit W1.** The auditor writes "a classical estimate of A. Gelfond (1934) and M. S. Robertson (1939)". I write "goes back to", as in the paper: the theorem of Gelfond is about the order of an entire function (the auditor
opened his paper, see the note under W1), and nobody of us has seen the paper of Robertson.

old

```latex
and of G.~Roy-Fortin (2015).
```

new

```latex
and of G.~Roy-Fortin (2015), and a classical estimate for harmonic functions with few sign changes on a circle, which goes back to A.~Gelfond (1934) and M.~S.~Robertson (1939).
```

**Status files (W6c of the auditor).** The two rows of README.md are generated from `our_progress` in problems.yaml, so the change belongs there (the lines are wrapped in that file).

```text
problems.yaml, P257, our_progress
  old: verified (passed hostile audit and blind reconstruction): on every compact real-analytic surface
  new: verified (passed two hostile audits and a blind reconstruction): on every compact real-analytic surface
  old: the necessity of the logarithm and the example on the torus passed the audit only.
  new: the necessity of the logarithm and the example on the torus passed the two audits only.
project_status.yaml, P257
  old: passed hostile audit and blind reconstruction (the two definitions with polygons and the example on the torus passed the audit only)
  new: passed two hostile audits and a blind reconstruction (the two definitions with polygons and the example on the torus passed the two audits only)
```
