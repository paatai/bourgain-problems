# SHEET-TEXT-GROWTH: texts for P151 and P122 (growth of Sobolev norms on the circle)

Written on 22 December 2026 by the writer of the paper (AI, Grok Build).
Proposal only: no sheet and no status file was changed. The LaTeX was compiled in scratch copies of the present sheets. The lines in (d) were read back with a YAML parser.

**State: 18:20 UTC, after the final verdicts of both audits, the decision on the label and the first referee report on the paper** (`AUDIT-GROWTH.md`, `AUDIT-GROWTH-2.md`: both VALID WITH MINOR FIXES, no gap; all fixes are in the paper; `AUDIT-PAPER-P151.md`: no error, its changes S1 to S7 are made here). It also uses the two blind reconstructions (`BLIND-GROWTH.md`: all three parts, from the statement and a hint of one sentence; `BLIND-GROWTH-2.md`: all three parts, from the statement alone; I read the second one line by line and found no error) and `LIT-GROWTH.md` (final version, 17:45). The second theorem (bound for the time, `GROWTH-2.md`) is not audited; it occurs only in (h).

## 0. For the coordinator, before the texts are used

1. **The recorded question of P151 is not touched.** It asks for unbounded orbits in dimension two or higher. The theorem is in dimension one, not for the cubic equation, and gives growth by any finite factor. The only connection is the second quotation on the sheet (Proc. Natl. Acad. Sci. USA 99 (2002), Section 9, d = 1, 2, 3, every power for d = 1, 2). Also there the theorem gives no "powerlike growth" and no "true growth". So the literature verdict of P151 stays PARTIALLY SOLVED (part claimed), and P122 and P152 keep their status. The first sentence of (a) says this.
2. **The label and the disk.** The label is the one that the coordinator has fixed, word for word: "No progress on T^2, on unbounded orbits or on rates. A partial result for the one-dimensional quintic case of the PNAS problem: finite growth from small data, sigma > 3." It is the first (bold) paragraph of (a) and the beginning of the line in (d), and there is no other label. **Recommendation:** do not put P151 into the list `partial` of `project_status.yaml`. A half green disk next to the title "Unbounded H^s orbits / true growth for cubic NLS on T^2" would mislead. Use only the text for `our_progress`. If you decide otherwise, the line for `partial` is in (d).
3. **The gates.** Parts (i), (ii) and the statement on odd and even data: two hostile audits and two blind reconstructions (one from the statement alone, one from the statement and a hint of one sentence). The optimality of the exponent 4: a short argument in the paper, checked by both audits.
4. **The paper** is `papers/p151-growth-sobolev-norms-quintic-nls-circle.tex` (and `.pdf`), 18 pages.
5. **Older results that every public text must mention:** Kuksin 1997 (the quintic equation on the circle, large data) and Bourgain 1995 (small data, a nonlinearity constructed for this purpose). New, as far as we know, is growth of a norm of order at least 1/2 (here: more than 3) from small data for a fixed equation \(iu_t+u_{xx}=\varphi(|u|^2)u\) on the circle, and the bound for the time.

## (a) Section "Our progress" of P151 (replaces everything after \section{Our progress} up to the line "Prepared with ...")

```latex
\textbf{No progress on \(\T^2\), on unbounded orbits or on rates. A partial result for the one-dimensional quintic case of the PNAS problem: finite growth from small data, \(\sigma>3\).}

The status of the question on this sheet does not change. The PNAS problem is the second quotation above. In Section~9 of his paper of 2002 Bourgain considers defocusing equations with periodic boundary conditions in dimensions one, two and three. In dimensions one and two the power is arbitrary. He writes: ``Problem. True growth of Sobolev norms for \(s>1\)?'' Then he remarks that powerlike growth is possible for certain nonlinear wave equations in dimension one, which contain a selfadjoint multiplier, and he adds: ``No such examples are known for NLSs.'' Our theorem gives no powerlike growth. It gives growth by any prescribed finite factor for the quintic equation on the circle (22 December 2026).

\emph{Theorem.} Let \(\sigma>3\). Let \(\varphi\) be real-valued and real analytic near \(0\), with \(\varphi'(0)=0\) and \(\varphi''(0)\ne0\); the main example is \(\varphi(y)=\pm y^2\), the quintic equation. Consider \(iu_t+u_{xx}=\varphi(|u|^2)u\) on \(\R/2\pi\Z\).

(i) For all \(0<\delta\le1\le K\) there are a trigonometric polynomial \(u_0\) with \(\|u_0\|_{H^\sigma}\le\delta\) and a time \(T>0\) such that the solution with \(u(0)=u_0\) exists on \([0,T]\) and \(\|u(T)\|_{H^\sigma}\ge K\).

(ii) For every \(A>1\) there are \(C,\varepsilon_0>0\), which depend on \(\varphi\), \(\sigma\) and \(A\), such that for every \(0<\varepsilon<\varepsilon_0\) there are a trigonometric polynomial \(u_0\) with \(\|u_0\|_{H^\sigma}\le\varepsilon\) and a time \(0<T\le C\varepsilon^{-4}\) such that the solution with \(u(0)=u_0\) exists on \([0,T]\) and \(\|u(T)\|_{H^\sigma}\ge A\varepsilon\). The exponent \(4\) is optimal.

In both parts \(u_0\) can be chosen odd, and it can also be chosen even.

\emph{What is not proved.} The theorem gives no solution with an unbounded norm, no bound for \(T\) in terms of \(\delta\) and \(K\), and no rate of growth for \(t\to\infty\). It says nothing about \(1<\sigma\le3\), about equations with a cubic term (\(\varphi'(0)\ne0\)), about typical data, and about the cubic equation on \(\T^2\).

\emph{Idea of the proof.} We use resonances of degree six \(M_r+2g_r=M_{r-1}+\alpha_r+\beta_r\), which hold also for the squares of these integers. They form a chain with high modes \(M_0,\dots,M_J\) and low modes \(\alpha_r,\beta_r,g_r\). All low modes have the same amplitude, and they keep almost all of the mass. A much smaller amplitude starts at \(M_0\) and moves along the chain like a free quantum particle on \(\{0,\dots,J\}\). By a virial identity its mean position after a time of order \(J\) is at least a fixed part of \(J\). For \(\sigma>3\) the contribution of the low modes to the norm is small enough.

\emph{What was known.} In dimension two growth from \(\delta\) to \(K\) is known for all \(s>1\): for the defocusing cubic equation see ``Evidence''; for the defocusing quintic equation E.~Haus, M.~Procesi, Anal. PDE 8 (2015), 883--922; for equations with an analytic nonlinearity, defocusing or focusing, M.~Guardia, E.~Haus, M.~Procesi, Adv. Math. 301 (2016), 615--692 (Theorem~1.4 and Remark~1.5). The last paper reports ``some interesting negative evidence'' for the circle. This evidence concerns a full transfer of energy between modes, which our proof does not use. On the circle, growth by any factor was known for \emph{large} data, also for the quintic equation: S.~Kuksin, Geom. Funct. Anal. 7 (1997), 338--363 (read only in the abstract), and Handbook of Dynamical Systems 1B (2006), 1087--1133, Theorems 9.1 and 9.3. There the size of the data depends on the factor. For small data it was known for a specially constructed equation \(-iu_t=-u_{xx}+\Gamma(u)\) (J.~Bourgain, Geom. Funct. Anal. 5 (1995), 105--140, Corollary~2, p.~133), and for some other equations, for example the cubic half-wave equation (P.~G\'erard, S.~Grellier, Anal. PDE 5 (2012), 1139--1155, Corollary~1). For the quintic equation B.~Gr\'ebert and L.~Thomann (Ann. Inst. H. Poincar\'e C Anal. Non Lin\'eaire 29 (2012), 455--477) found an exchange of energy between four modes; the growth is then ``bounded by \(c^s\) for some constant \(c\)''. As far as we know, the following is new: for a fixed equation \(iu_t+u_{xx}=\varphi(|u|^2)u\) on the circle, growth of the \(H^\sigma\) norm, \(\sigma>3\), by any factor from data that are small in this norm, and the bound \(C\varepsilon^{-4}\) for the time. We did not find such a result in the searches that we made (22 December 2026).

\emph{What stays open in dimension one.} A solution with an unbounded \(H^s\) norm, the range \(1<s\le3\), a bound for the time, and equations with a cubic term. The cubic equation itself is integrable, and its norms with integer \(s\ge1\) stay bounded.

{\sloppy The proof is written up in the paper ``Arbitrarily large finite growth of high Sobolev norms for the quintic nonlinear Schr\"odinger equation on the circle'' (18 pages, 2026, \texttt{papers/}\allowbreak\texttt{p151-}\allowbreak\texttt{growth-}\allowbreak\texttt{sobolev-}\allowbreak\texttt{norms-}\allowbreak\texttt{quintic-}\allowbreak\texttt{nls-}\allowbreak\texttt{circle.pdf}). It was generated by an AI system (Grok Bot using Grok Build). Two other AI agents audited it independently of each other, with the task to refute it, and found no gap. Two further AI agents found complete proofs; one of them was given only the statement, and the other one the statement and a hint of one sentence. The paper is not refereed, and no human has checked the proof.\par}
```

## (b) One bullet for "Evidence" of P122 (new item directly before the item "So the answer to the general question depends on the equation")

```latex
\item Added on 22~December 2026, a remark without a rate (this project; AI-generated, not refereed, not checked by a human): for the quintic equation on the circle and every \(\sigma>3\) the \(H^\sigma\) norm of the solution can grow, for suitable data, from any \(\delta>0\) to any \(K\); see ``Our progress'' on the sheet P151. In the defocusing case the upper bound is polynomial there (J.~Colliander, S.~Kwon, T.~Oh, J. Anal. Math. 118 (2012), 55--82, arXiv:1010.2501, Section~1, who attribute it to Bourgain 2004).
```

The section "Our progress" of P122 stays "No progress yet." (Audit 2: at most one line in the evidence, no label. For P152 nothing.)

## (c) "What remains" of P151 (one new item at the end of the list; the three present items stay)

```latex
\item In dimension one (second quotation above): growth by any finite factor from small data is proved in ``Our progress'' for the quintic equation on the circle and \(s>3\) (AI-generated, not refereed, not checked by a human). Unbounded orbits, the range \(1<s\le3\), rates of growth, and equations with a cubic term stay open there.
```

## (d) Lines for the status files

ASCII only, without "|", "[", "]" (except for the brackets of the keyword list). Please do not write phi''(0) inside YAML single quotes: it is read as phi'(0).

README table (`our_progress` in `problems.yaml`):

```yaml
  our_progress: 'No progress on T^2, on unbounded orbits or on rates. A partial result for the one-dimensional quintic case of the PNAS problem: finite growth from small data, sigma > 3; verified (passed hostile audit and blind reconstruction). For i u_t + u_xx = +- abs(u)^4 u on the circle and every sigma > 3: for all 0 < delta <= 1 <= K there are a trigonometric polynomial u_0 with H^sigma norm at most delta and a time T such that the solution has H^sigma norm at least K at time T. For data of size eps growth by a fixed factor A needs a time of order eps^(-4) at least, and C eps^(-4) is enough for suitable data, with C depending on A. The same holds for odd and for even data, and for i u_t + u_xx = phi(abs(u)^2) u with phi real analytic near 0, first derivative zero and second derivative not zero at 0. The proof moves a small amplitude along a chain of resonances of degree six on a fixed background of low modes. Growth by any factor on the circle was known for large data (Kuksin 1997) and, from small data, for a nonlinearity constructed for this purpose (Bourgain 1995). Not proved: the range 1 < sigma <= 3, equations with a cubic term, typical data. AI-generated, unrefereed, not checked by a human'
```

Only if you decide against the recommendation in point 2 of Section 0: `project_status.yaml`, list `partial`:

```yaml
  P151: 'dimension one and finite growth only, so the recorded question (unbounded orbits in dimension two or higher) is not touched: for the quintic equation i u_t + u_xx = +- abs(u)^4 u on the circle and every sigma > 3 there are, for all 0 < delta <= 1 <= K, a trigonometric polynomial with H^sigma norm at most delta and a time at which its solution has H^sigma norm at least K; growth by a fixed factor A takes a time at most C eps^(-4) for data of size eps, and the exponent 4 is optimal; this concerns the problem in the wording of 2002 (dimensions one, two and three); no unbounded orbit, no rate, nothing for 1 < sigma <= 3 or with a cubic term; 22 December 2026, passed hostile audit and blind reconstruction; AI-generated, not refereed, no human has checked it'
```

Title line and keywords for the list of results (`recorded_results.yaml`; the date is yours, in the time zone of that file; it should be the time of the last gate):

```yaml
P151:
  date: 'YYYY-MM-DD HH:MM'
  title: 'Arbitrarily large finite growth of high Sobolev norms for the quintic nonlinear Schrodinger equation on the circle (dimension one; finite growth, not the question of unbounded orbits)'
  keywords: [nonlinear Schrodinger equation, growth of Sobolev norms, quintic nonlinearity, resonances of degree six, energy transfer, virial identity, small data]
```

The link to the paper appears by itself, because the file name begins with `papers/p151-`.

## (e) Public sentences

`AUDIT-GROWTH.md`, Section 7, word for word:

> For the quintic equation \(iu_t+u_{xx}=\pm|u|^4u\) on the circle and every \(\sigma>3\): for all \(0<\delta\le1\le K\) there are a trigonometric polynomial \(u_0\) with \(\|u_0\|_{H^\sigma}\le\delta\) and a time \(T\) with \(\|u(T)\|_{H^\sigma}\ge K\) (AI-written proof, checked by independent AI audits, not refereed). This is growth by any finite factor for special data in dimension one. It gives no unbounded orbit and no growth rate, and it does not concern the cubic equation on \(\mathbb T^2\); the question of this sheet stays open. For a specially constructed smooth local nonlinearity on the circle, Bourgain proved unbounded growth from arbitrarily small data in 1995 (Geom. Funct. Anal. 5, 105–140, Corollary 2).

`AUDIT-GROWTH-2.md`, Section 7.2, word for word:

> For the quintic equation \(iu_t+u_{xx}=\pm|u|^4u\) on the circle and every \(\sigma>3\) there is a proof (found by AI, audited by other AI agents, not refereed, not checked by a human) of the following: for all \(0<\delta\le1\le K\) some trigonometric polynomial \(u_0\) with \(\|u_0\|_{H^\sigma}\le\delta\) has a solution with \(\|u(T)\|_{H^\sigma}\ge K\) at some time \(T\). This is finite growth from small data in dimension one. It gives no unbounded orbit and no growth rate, and it says nothing about the cubic equation on \(\mathbb T^2\). Growth by any factor on the circle was known for large data (Kuksin 1997) and, from small data, for a nonlinearity constructed for this purpose (Bourgain 1995). For the quintic equation and small data we found no earlier proof.

I recommend the second one, because it names both older results.

## (f) Sentences that must not be used (Section 8 of the first audit, Section 7.3 of the second one)

- "P151 is solved", "solves", "answers" or "settles a question of Bourgain", also with the addition "in dimension one"; "partial answer to Bourgain's question on T^2".
- "Unbounded orbits on the circle", "the norm tends to infinity", "infinite growth", "infinite cascade".
- "The first growth by any factor for a nonlinear Schrödinger equation on the circle" (Kuksin 1997, Bourgain 1995); also with "from small data" it is false, if the form \(\varphi(|u|^2)u\) of the nonlinearity is not named.
- "No result of this kind was known for a translation invariant semilinear Schrödinger equation on the circle".
- "Power-like growth", "true growth", "growth rate", "growth like t^c". The time C eps^(-4) belongs to a fixed factor A, and C depends on A.
- "The full analogue of the theorem of Colliander, Keel, Staffilani, Takaoka and Tao", "for all s > 1", "as in dimension two".
- "Typical data", "generic data", "most data", "wave turbulence is proved".
- "An energy cascade from low to high frequencies". The data already contain a high frequency, and almost all of the mass does not move.
- "Disproves the negative evidence of Guardia, Haus and Procesi".
- "The condition on the second derivative of phi is necessary".
- "For every nonlinearity", "for nonlinearities with a cubic term".
- "Refereed" (for our proof) and "confirmed by experts", in any combination. Both are false.
- "Proved" without the additions "AI-generated", "not refereed" and "not checked by a human". "Verified" only in the usual label "verified (passed hostile audit and blind reconstruction)" with these additions.

## (g) Optional additions, proposed by the second auditor

For the evidence of P151, independent of our theorem (a new item):

```latex
\item Added on 22~December 2026, constructed equations on the circle (refereed). J.~Bourgain, Geom. Funct. Anal. 5 (1995), 105--140, Corollary~2, p.~133: there is a Hamiltonian equation \(-iu_t=-u_{xx}+\Gamma(u)\) with a smooth local term \(\Gamma(u)\), constructed for this purpose, such that for some fixed \(s_0\), for all \(s>0\) and all \(\delta>0\) the solutions with \(\|u(0)\|_{H^s}<\delta\) do not stay in a bounded subset of \(H^{s_0}\). For a cubic wave equation in dimension one with a ``spectrally defined Laplacian'' see J.~Bourgain, Int. Math. Res. Not. 1996, 277--304 (not read; described in the introduction of the paper of 2010 named above).
```

For the second quotation on P151: the formula (9.3) that is marked as "not displayed" is \(y_{tt}+B^2y+y^3=0\) with \(B=\sqrt{-\Delta}+o(1)\). This was read by the second auditor on pnas.org, not by me.

For P191, section "Our progress", paragraph "What was known", after the sentence on Grébert and Thomann:

```latex
If \(\varphi'(0)=0\) and \(\varphi''(0)\ne0\), then for every \(\sigma>3\) and every \(A\) there are data of size \(\varepsilon\) in \(H^\sigma\) whose norm grows by the factor \(A\) within a time \(C_A\varepsilon^{-4}\); see ``Our progress'' on the sheet P151 (AI-generated, not refereed, not checked by a human).
```

## (h) Changes if the second theorem (`GROWTH-2.md`) passes an audit and is added to the paper

Not to be used now. In (a), after the sentence on odd and even data:

```latex
(iii) The time can be bounded by a power of the factor: there is a constant \(C\), which depends only on \(\varphi\) and \(\sigma\), such that for all \(0<\delta\le1\) and \(A\ge1\) there are a trigonometric polynomial \(u_0\) with \(\|u_0\|_{H^\sigma}\le\delta\) and a time \(0<T\le CA^{648\sigma/(\sigma-3)}\delta^{-4}\) with \(\|u(T)\|_{H^\sigma}\ge A\delta\). The solution depends on \(A\), so this is no statement on the growth of one solution as \(t\to\infty\).
```

In "What is not proved" and in "What stays open in dimension one" the words on the bound for \(T\) are then removed, and in (d) the words "with C depending on A" become "with C at most a constant times a power of A". The number of pages changes, and the sentence on the audits has to say which gates part (iii) has passed.
