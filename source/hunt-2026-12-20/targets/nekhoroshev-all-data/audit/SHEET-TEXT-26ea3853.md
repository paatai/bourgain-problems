# P191: texts for the sheets P191 and P136, the status files and the README (22 December 2026)

Written by the constructor (AI) after BLIND.md (RECONSTRUCTED) and updated after the final version of AUDIT.md (13:31 UTC; Theorems 1 to 3
valid with minor fixes, Theorem 4 valid). Proposal only: no sheet and no status file was changed. The wording follows AUDIT.md, Sections 8
and 9. Theorem 4 now has the time eps^(-4-delta) (AUDIT.md, Section 10).

The paper: `papers/p191-small-analytic-data-nls-circle.tex` and `.pdf`, 24 pages.

**What was checked by whom.** Theorems 1 to 3: hostile audit and blind reconstruction. Theorem 4 (growth beyond every given power of 1/eps
before the time eps^(-4-delta), also in narrower strips): only the hostile audit. The auditor checked it with the time eps^(-C) and proposed
the order of the choices that gives eps^(-4-delta); two other agents checked this.
The texts below say this in every place where Theorem 4 is mentioned.

The LaTeX blocks use only macros that the sheets already define. They were compiled in copies of the two sheets. The line in (c) and the
list in (d) are ASCII, without "|", "[" and "]" (except for the brackets of the list), and were read back with a YAML parser.

## (a) Section "Our progress" for `problems/p191-bourgain-s-optimal-nekhoroshev-type-stability-ti/problem.tex`

Label: half disk. It replaces the section "Our progress" (now: "No progress yet.").

```latex
\section{Our progress}
\textbf{Label: partial progress, verified (passed hostile audit and blind reconstruction; Theorem~4 below passed only the audit).}

A partial result of 22~December 2026. One item of this sheet, all (not ``most'') data for equations without parameters, has a negative answer for the nonlinear Schr\"odinger equation on the circle with a local nonlinearity \(\varphi\), \(\varphi''(0)\ne0\), if the solution is measured in the Gevrey or analytic norm of the datum. Bourgain's time itself is not touched.

\emph{Setting.} On \(\T=\R/2\pi\Z\) consider \(iu_t+u_{xx}=\varphi(|u|^2)u\) without external parameters, where \(\varphi\) is real analytic near \(0\) and \(\varphi''(0)\ne0\), for example the cubic--quintic equation. Let \(u_n\) be the Fourier coefficients of \(u\). For \(a>0\), \(0<s\le1\) and \(1\le p\le\infty\) let \(\|u\|_{a,s,p}\) be the \(\ell^p\) norm of the sequence \((e^{a|n|^s}u_n)_n\). For \(s<1\) these are Gevrey norms, and for \(s=1\) they are analytic norms. The norm in the theorem of Liu and Xiang is \(\|\cdot\|_{\rho,\theta,2}\) with \(\theta<1\).

\emph{Theorem 1} (parts (i) and (ii)). Let \(\|\cdot\|\) be one of these norms. (i) For all \(A>1\), \(\delta>0\) and all small \(\varepsilon>0\) there is a trigonometric polynomial \(u_0\) with \(\|u_0\|\le\varepsilon\) whose solution satisfies \(\|u(t)\|\ge A\varepsilon\) for some \(0<t\le\varepsilon^{-4-\delta}\). (ii) For every \(B>0\) there is \(C\) such that for all small \(\varepsilon>0\) there is a trigonometric polynomial \(u_0\) with \(\|u_0\|\le\varepsilon\) whose solution satisfies \(\|u(t)\|\ge\varepsilon^{-B}\) for some \(0<t\le\varepsilon^{-C}\).

\emph{Theorem 2.} For \(p=1\) the exponent \(4\) is optimal: for every \(A>1\) there is \(c>0\) such that for all small \(\varepsilon\) and all \(u_0\) with \(\|u_0\|\le\varepsilon\) we have \(\|u(t)\|\le A\varepsilon\) for \(|t|\le c\,\varepsilon^{-4}\).

\emph{Theorem 3.} Theorem~1 also holds for odd and for even data (Dirichlet and Neumann conditions).

\emph{Theorem 4.} For all \(0<a'<a\), \(B>0\), \(\delta>0\) and all small \(\varepsilon>0\) there is a trigonometric polynomial \(u_0\) with \(\|u_0\|_{a,s,p}\le\varepsilon\) whose solution satisfies \(\|u(t)\|_{a',s,p}\ge\varepsilon^{-B}\) for some \(0<t\le\varepsilon^{-4-\delta}\). So for \(s=1\) it does not help to measure the solution in a narrower strip. Theorem~4 also holds for odd data and for even data. For \(p=1\) Theorems~2 and~4 show a sharp change at the exponent \(4\).

\emph{In which sense this answers the item.} Let \(\varphi'(0)\ne0\) and \(\varphi''(0)\ne0\). By the theorem of Liu and Xiang (see above) most small data in Gevrey norms are stable for longer than every power of \(1/\varepsilon\). By Theorem~1, ``most'' cannot be replaced by ``all'' here. The answer depends on the norm. If the solution is measured in a much weaker norm, there is a positive result: D.~Bambusi, Math. Z. 230 (1999), 345--387, Corollary~1.4, for \(\varphi'(0)\ne0\), Dirichlet conditions, all small data in certain spaces of entire functions, and the actions measured in a norm of \(H^1\) type. A condition like \(\varphi''(0)\ne0\) is necessary, because the cubic equation on the circle is integrable (see ``What remains'').

\emph{Idea of the proof.} Two triples of integers with equal sums and equal sums of squares form a resonance of degree six. We use resonances \(\{N,0,0\}\leftrightarrow\{m,n_+,n_-\}\) with three low modes \(0,n_+,n_-\) and two high modes \(m<N\). The low modes get the same amplitude \(\rho\). Then the frequency shifts of order \(\rho^2\), which come from the cubic term, cancel in the resonance. The mode \(m\) gets a much smaller amplitude \(\eta\). Its weight is large, so it contributes to the norm as much as the low modes. After a time of order \(\rho^{-4}\) the mode \(N\) has an amplitude comparable to \(\eta\), and its weight is larger than the weight of \(m\) by a factor that is a negative power of \(\varepsilon\), if the modes have the size \((\log\frac1\varepsilon)^{1/s}\). For Theorem~4 we use chains of such resonances with common low modes.

\emph{What was known.} It was expected that not all small data are stable for long times. J.~Bernier and N.~Camps (J. \'Ec. polytech. Math. 12 (2025), 713--800, Section~1) expect this in \(H^s\) for equations on tori without external parameters. N.~Camps (Journ\'ees \'equations aux d\'eriv\'ees partielles, talk no.~3, published in 2025, Section~3) refers to the examples of J.~Bourgain and V.~Kaloshin (J. Funct. Anal. 229 (2005), 1--61) in large finite dimension. For the quintic equation, where \(\varphi'(0)=0\), it was known in Sobolev norms (B.~Gr\'ebert and L.~Thomann, Ann. Inst. H. Poincar\'e C Anal. Non Lin\'eaire 29 (2012), 455--477), and for \(\varphi'(0)=0\) Theorem~1(i) is an easy variant of their mechanism. For \(\varphi'(0)\ne0\) we found no earlier proof. We could read only small parts of Bourgain's papers of 2000 and 2004 and of the paper of Bourgain and Kaloshin, so we cannot exclude that they contain a related remark or example.

\emph{What stays open.} Bourgain's time for most data of this equation, and whether it is optimal there. The case that \(\varphi''(0)=0\) and \(\varphi\) is not affine. Nonlocal equations such as the Schr\"odinger--Poisson equation. Sobolev norms for \(\varphi'(0)\ne0\). All small analytic data, if the solution is measured in a much weaker norm than the datum.

{\sloppy The proofs are written up in the paper ``Small analytic data for the cubic-quintic nonlinear Schr\"odinger equation on the circle: most, but not all, are stable for a long time'' (24 pages, 2026, \texttt{papers/}\allowbreak\texttt{p191-small-analytic-}\allowbreak\texttt{data-nls-circle.pdf}). They were generated by an AI system (Grok Bot using Grok Build). A second AI agent audited them with the task to refute them and found no gap. A third AI agent, which saw only the statements of Theorems~1 to~3, found a complete proof of its own. Theorem~4 was only audited; its exponent \(4+\delta\) was proposed by the auditing agent and checked by two other agents. The paper is not refereed, and no human has checked the proof.\par}
```

### Proposed changes in the section "Previous results" of the same sheet

1. **"What remains".** The present text names "a standard equation such as the cubic NLS" for a matching instability. On the circle this is
   not a good example, because the cubic equation is integrable. For equations without parameters one has to say "typical data", because
   some small data are unstable much earlier. The last item is updated. New paragraph:

```latex
\paragraph{What remains} (revised on 22~December 2026): (1) a matching instability for a standard equation, for example for the NLS on the circle with a typical multiplier and a local nonlinearity, or for typical data of the cubic--quintic NLS on the circle; (2) the full time \(\exp(\alpha|\log\varepsilon|^2/\log|\log\varepsilon|)\) for the NLS with a local nonlinearity and without external parameters; (3) all (not "most") data for equations without parameters. On (1): the cubic NLS on the circle, which an earlier version of this sheet named here, is integrable, and in the defocusing case all its small analytic data are stable for all times (A.~Maspero, "Tame majorant analyticity for the Birkhoff map of the defocusing nonlinear Schr\"odinger equation on the circle", Nonlinearity 31 (2018), 1981--2030, arXiv:1707.01668, Corollary~1.3). On (3): for the NLS on the circle with \(\varphi''(0)\ne0\) the answer is no in Gevrey and analytic norms, see ``Our progress''. The question stays open for nonlocal equations such as the Schr\"odinger--Poisson equation, for Sobolev norms if \(\varphi'(0)\ne0\), and, apart from the theorem of Bambusi, for solutions that are measured in a much weaker norm than the datum.
```

2. **"Evidence", new last item.** Two sources that were missing on the sheet; both were read at the cited place:

```latex
\item\sloppy Added on 22~December 2026, all small data, no external parameters. A positive result with a large loss of regularity: D.~Bambusi, "Nekhoroshev theorem for small amplitude solutions in nonlinear Schr\"odinger equations", Math. Z. 230 (1999), 345--387 (refereed; read in the preprint mp\_arc 98-153), Corollary~1.4: for \(iu_t=u_{xx}-mu-u\varphi(|u|^2)\) on \([0,\pi]\) with Dirichlet conditions and \(\varphi'(0)\ne0\), all small data in certain spaces of entire functions have almost constant actions, in a norm of \(H^1\) type, for times longer than every power of \(1/\varepsilon\). An expectation in the other direction: J.~Bernier, N.~Camps, "Long time stability for cubic nonlinear Schr\"odinger equations on non-rectangular flat tori", J. \'Ec. polytech. Math. 12 (2025), 713--800, arXiv:2402.04122 (refereed), Section~1: for all data of size \(\varepsilon\) in \(H^s(\T^d)\) they "expect" the almost conservation of the actions and the bound \(\|u(t)\|_{H^s}\le C_s\|u(0)\|_{H^s}\) "to be false after some polynomial time scales".
```

The literature verdict PARTIALLY SOLVED stays.

## (b) Remark for the sheet P136 (no disk)

`problems/p136-nekhoroshev-type-stability-hamiltonian-pde-conve/problem.tex`. The status stays as it is; `our_progress` in problems.yaml stays
"No progress yet." The section "Our progress":

```latex
\section{Our progress}
No progress yet on the question of this sheet.

\emph{Remark} (22~December 2026; found by AI, audited by a second AI agent and, except for the statement on the actions, reconstructed independently by a third one; not checked by a human). Consider the equation of Bambusi and P\"oschel, \(iu_t=u_{xx}-mu-u\varphi(|u|^2)\) on \([0,\pi]\) with Dirichlet conditions, and let \(\varphi'(0)\ne0\) and \(\varphi''(0)\ne0\). Then no Nekhoroshev theorem for all small analytic data can control the analytic norm of the solution beyond the time \(\varepsilon^{-4-\delta}\). More precisely: for all \(a>0\), \(A>1\), \(\delta>0\) and all small \(\varepsilon>0\) there is an odd trigonometric polynomial \(u_0\) with \(\sum_ne^{a|n|}|u_n(0)|\le\varepsilon\) such that \(\sum_ne^{a|n|}|u_n(t)|\ge A\varepsilon\) for some \(0<t\le\varepsilon^{-4-\delta}\), where \(u_n\) are the Fourier coefficients of the odd extension of \(u\). This does \emph{not} answer P\"oschel's question whether the theorem extends to general analytic initial data. That question concerns the actions in an unweighted norm, and in these examples the sum of the changes of all actions is at most \(C\varepsilon^2\) times the sum of the actions. See sheet P191 and the paper ``Small analytic data for the cubic-quintic nonlinear Schr\"odinger equation on the circle: most, but not all, are stable for a long time'' (\texttt{papers/}\allowbreak\texttt{p191-small-analytic-}\allowbreak\texttt{data-nls-circle.pdf}), Theorem~3 and Proposition~8.
```

### Addition to "Previous results" of P136 (independent of our result)

The sheet names only Theorem 1.1 of Bambusi, for data close to finitely many modes. The same paper has two corollaries for all small data in
certain spaces. New item directly after the item on Theorem 1.1:

```latex
    - The same paper, Corollaries 1.4 and 6.4: \emph{all} small data in certain spaces, not only data close to a fixed finite set of modes. Let \(u_k\) be the coefficients of \(u\) in the orthonormal basis \(\sqrt{2/\pi}\sin kx\), \(Z_k=\frac12|u_k|^2\), \(\alpha>1\) and \(\beta,K>0\). If \(\sum_ke^{\beta k^\alpha}|u_k(0)|^2\le K\) (such data are entire functions) and the \(H^1\) norm \(\varepsilon\) of the datum is small enough, depending on \(\alpha,\beta,K,\varphi\), then \(\sum_kk^2|Z_k(t)-Z_k(0)|\le C\varepsilon^2\sigma(\varepsilon)\) for \(|t|\le c\exp(c/\sigma(\varepsilon))\), where \(\sigma(\varepsilon)=\exp(-C|\log\varepsilon|^{(\alpha-1)/\alpha})\). This time is longer than every power of \(1/\varepsilon\). Corollary 6.4 is a version for Sobolev data, with a Sobolev exponent that grows as \(\varepsilon\to0\). Bambusi remarks (Section 3) that "the present method does not allow to control higher Sobolev norms".
```

New line "What remains":

```latex
- What remains (revised on 22~December 2026): general analytic or Sobolev data that are not concentrated on finitely many modes (for certain spaces of entire functions see Corollary 1.4 of Bambusi), and dimension \(d\ge2\).
```

## (c) Status files and README

**`project_status.yaml`**, one line in the list `partial:`. Please do not write phi''(0) inside YAML single quotes: it is read as phi'(0).

```yaml
  P191: 'negative answer to one item of the sheet, all instead of most small data for equations without external parameters: for the NLS on the circle with a local analytic nonlinearity phi with nonzero second derivative at 0 (for example the cubic-quintic equation) and every Gevrey or analytic norm there are trigonometric polynomials of norm at most eps whose solution has norm at least A eps at some time t <= eps^(-4-delta), so the long stability times known for most data do not hold for all data; the exponent 4 is optimal for the l^1 norms; stronger form: for every given power of 1/eps there are data of norm at most eps such that the norm of the solution exceeds it at some time t <= eps^(-4-delta), even if the solution is measured in a narrower strip; such a failure was expected (Bernier and Camps 2025), and in a much weaker norm Bambusi (1999) has a positive result for certain entire data; the stability time conjectured by Bourgain, nonlocal equations and Sobolev norms are not touched; 22 December 2026, passed hostile audit and blind reconstruction (the stronger form: audit only)'
```

**README table** (`our_progress` in problems.yaml), one paragraph:

```text
verified (passed hostile audit and blind reconstruction; the stronger form below passed only the audit), partial: a negative answer to the item "all (not most) data for equations without parameters" for the equation i u_t + u_xx = phi(abs(u)^2) u on the circle, phi real analytic with nonzero second derivative at 0, for example the cubic-quintic equation. For every Gevrey or analytic norm, all A > 1, delta > 0 and all small eps there is a trigonometric polynomial of norm at most eps whose solution has norm at least A eps at some time t <= eps^(-4-delta); so the long stability times that Liu and Xiang (2024) proved for most small Gevrey data do not hold for all small data. For the l^1 norms the exponent 4 is optimal. The same holds for Dirichlet and for Neumann conditions. Stronger form: for every given power of 1/eps and every delta > 0 there are, for all small eps, data of norm at most eps such that the norm of the solution exceeds this power at some time t <= eps^(-4-delta), even if the solution is measured in a narrower strip, however narrow. Such a failure was expected (Bernier and Camps 2025); for the quintic equation it was known in Sobolev norms (Grebert and Thomann 2012). Not touched: the stability time conjectured by Bourgain, nonlocal equations such as Schrodinger-Poisson, Sobolev norms when the first derivative of phi at 0 is not zero, and much weaker norms, where Bambusi (1999) has a positive result for certain entire data
```

**`recorded_results.yaml`**. The time is that of the last gate, the final version of AUDIT.md (13:31 UTC, 05:31 Pacific time; BLIND.md is
from 12:42 UTC). If AUDIT.md gets a later version with the comparison of the changed lines, please take the time of that version.

```yaml
P191:
  date: '2026-12-22 05:31'
  title: 'Most, but not all, small analytic data are stable for a long time: the cubic-quintic NLS on the circle (all versus most data for equations without parameters)'
  keywords: [nonlinear Schrodinger equation, Nekhoroshev stability, long-time stability, Gevrey and analytic norms, resonances of degree six, normal forms, growth of norms, cubic-quintic nonlinearity]
```

## (d) Keywords

nonlinear Schrodinger equation, Nekhoroshev stability, long-time stability, Gevrey and analytic norms, resonances of degree six, normal forms,
growth of norms, cubic-quintic nonlinearity.

## (e) Sentences that should not be used (AUDIT.md, Section 8)

- "P191 is solved"; "Bourgain's conjecture is proved" or "disproved"; "Bourgain's time is optimal" or "is not optimal".
- "Small solutions of the NLS on the circle are unstable" without "some", without the condition on the second derivative of phi, or without the
  norm. The cubic equation is integrable.
- "The exponent 4 is optimal" without "for the l^1 norms". For 0 < s < 1 and 1 < p < infinity it is also true (Remark 10 of the paper).
- "The norm of a solution exceeds every power of 1/eps". True is: for every given power there are data whose solution exceeds it.
- "Theorem 4 was proved a second time independently." It was only audited.
- "No loss of regularity helps". A smaller constant a does not help (Theorem 4); a change to a much weaker norm can help (Bambusi 1999).
- "Energy cascade", "weak turbulence", "transfer of energy to high frequencies", "the first example of unstable small data".
- "This answers the question of Poeschel" or "P136 is answered".
- "There is no theorem for all small data of this equation". Bambusi's Corollary 1.4 is one.
