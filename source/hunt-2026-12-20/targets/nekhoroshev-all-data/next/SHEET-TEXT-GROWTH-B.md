# SHEET-TEXT-GROWTH-B: texts for P151 and P122, if version B of the paper is published

Written on 22 December 2026 by the writer of the paper (AI, Grok Build).
Proposal only: no sheet and no status file was changed. The LaTeX was compiled in scratch copies of the present sheets. The lines in (d) were read back with a YAML parser.

**Which file is to be used.** Version A of the paper (quintic equation only): `SHEET-TEXT-GROWTH.md`. Version B (all powers \(|u|^{2q}u\), \(q\ge2\), and the bound for the time if \(q=2\)): this file. Version B without the bound for the time: this file with the changes in (h).

**State: 19:55 UTC; it belongs to the installed paper of 19:53 UTC (sums in Section 0, item 4).** Used: `AUDIT-GROWTH-3.md` (final verdict: VALID WITH MINOR FIXES, no gap), `AUDIT-GROWTH-2-TIME.md` (audit of the bound for the time, and second audit B1 to B9 of the printed Section 6: both VALID WITH MINOR FIXES, no gap), `AUDIT-GROWTH.md`, `AUDIT-GROWTH-2.md`, `AUDIT-PAPER-P151.md` (Sections 10 to 15 on version B), `LIT-GROWTH.md`, and the reconstructions `BLIND-GROWTH.md`, `BLIND-GROWTH-2.md`, `BLIND-GROWTH-3.md` (all \(q\)), `BLIND-GROWTH-TIME.md` (the bound for the time). I read the last three completely, compared their statements with Theorems 1 and 2 of the paper, and found no gap.

## 0. For the coordinator, before the texts are used

1. **No recorded question is answered.** P151 asks for unbounded orbits in dimension two or higher, P122 whether exponential growth is the true behaviour, P152 for the growth of one solution as \(t\to\infty\). The status of the three sheets does not change. The only connection is the second quotation on P151 (Proc. Natl. Acad. Sci. USA 99 (2002), Section 9).
2. **The label.** Yours for version A, with the change that `AUDIT-GROWTH-3.md` allows ("every power \(|u|^{2q}u\), \(q\ge2\)" instead of "quintic"): "No progress on T^2, on unbounded orbits or on rates. A partial result for the one-dimensional case of the PNAS problem, for every power |u|^{2q}u with an integer q >= 2: finite growth from small data, sigma > 3." I kept the words "or on rates", although part (iii) bounds a time: it is no rate for one solution. As before I recommend not to put P151 into the list `partial`; the first referee agrees.
3. **The gates.** All parts have passed both gates. The case \(q=2\) of (i) and (ii): two hostile audits and two blind reconstructions (one with a hint of one sentence). All \(q\): one hostile audit and one blind reconstruction from the statement alone. Part (iii): one hostile audit and one blind reconstruction from the statement alone. The printed text of the paper was checked, too: Section 6 by the auditor of part (iii) (`AUDIT-GROWTH-2-TIME.md`, B1 to B9), and the rest by the first auditor (`AUDIT-PAPER-P151.md`, Sections 10 to 15). Both found no error and no gap in the proofs, and their corrections are entered. **Still open: the comparison of the changed lines by the first auditor.** The reconstruction of (iii) gives the smaller exponent \((280\sigma-6)/(\sigma-3)\). One auditor checked that proof and found no gap, but it is not printed. So the texts keep \(b=648\sigma/(\sigma-3)\).
4. **The paper** is installed: `papers/p151-growth-sobolev-norms-nls-circle.tex` and `.pdf`, 31 pages (sha256 of the tex file `c6a8252c3eef4ecf45fc86e66b6d8dc03c41473dad97b7d803fbd8d3387ea050`, of the pdf file `e30a74c08302ccd171aab4099a2aea1d4edbd2e41c63a115438848c478f7bc86`). If the number of pages changes at the end, it has to be changed in (a).
5. **Older results that every public text must mention:** Kuksin 1997 (large data) and Bourgain 1995 (small data, constructed nonlinearity); for \(q\ge3\) also Carles and Gassot 2025 (norms of small positive order); for part (iii) the other equations on the circle.

*The README text in (d) was shortened by the coordinator at 20:12 UTC (only omissions, and the words on q for general phi that the auditor asked for).*

## (a) Section "Our progress" of P151 (replaces everything after \section{Our progress} up to the line "Prepared with ...")

```latex
\textbf{No progress on \(\T^2\), on unbounded orbits or on rates. A partial result for the one-dimensional case of the PNAS problem, for every power \(|u|^{2q}u\) with an integer \(q\ge2\): finite growth from small data, \(\sigma>3\).}

The status of the question on this sheet does not change. The PNAS problem is the second quotation above. In Section~9 of his paper of 2002 Bourgain considers defocusing equations with periodic boundary conditions in dimensions one, two and three. In dimensions one and two the power is arbitrary. He writes: ``Problem. True growth of Sobolev norms for \(s>1\)?'' Then he remarks that powerlike growth is possible for certain nonlinear wave equations in dimension one, which contain a selfadjoint multiplier, and he adds: ``No such examples are known for NLSs.'' Our theorem gives no such example. It gives growth by any prescribed finite factor for the quintic equation and for all higher powers on the circle (22 December 2026).

\emph{Theorem.} Let \(\sigma>3\). Let \(\varphi\) be real-valued and real analytic near \(0\), not constant, with \(\varphi'(0)=0\), and let \(q\ge2\) be the smallest positive integer with \(\varphi^{(q)}(0)\ne0\). The main examples are \(\varphi(y)=\pm y^q\), that is, the equations \(iu_t+u_{xx}=\pm|u|^{2q}u\); for \(q=2\) this is the quintic equation. Consider \(iu_t+u_{xx}=\varphi(|u|^2)u\) on \(\R/2\pi\Z\).

(i) For all \(0<\delta\le1\le K\) there are a trigonometric polynomial \(u_0\) with \(\|u_0\|_{H^\sigma}\le\delta\) and a time \(T>0\) such that the solution with \(u(0)=u_0\) exists on \([0,T]\) and \(\|u(T)\|_{H^\sigma}\ge K\).

(ii) For every \(A>1\) there are \(C,\varepsilon_0>0\), which depend on \(\varphi\), \(\sigma\) and \(A\), such that for every \(0<\varepsilon<\varepsilon_0\) there are a trigonometric polynomial \(u_0\) with \(\|u_0\|_{H^\sigma}\le\varepsilon\) and a time \(0<T\le C\varepsilon^{-2q}\) such that the solution with \(u(0)=u_0\) exists on \([0,T]\) and \(\|u(T)\|_{H^\sigma}\ge A\varepsilon\). The exponent \(2q\) is optimal.

(iii) Let \(q=2\) and \(b=648\sigma/(\sigma-3)\). There is a constant \(C\), which depends only on \(\varphi\) and \(\sigma\), such that for all \(0<\delta\le1\le A\) some trigonometric polynomial \(u_0\) with \(\|u_0\|_{H^\sigma}\le\delta\) has a global solution with \(\|u(T)\|_{H^\sigma}\ge A\delta\) at a time \(T\le CA^b\delta^{-4}\). So the largest \(H^\sigma\) norm that solutions starting in a fixed ball reach up to the time \(T\) grows at least like a very small power of \(T\). The solution depends on \(T\). Nothing follows for one fixed solution as \(t\to\infty\). The constant \(C\) is astronomically large.

In all parts \(u_0\) can be chosen odd, and it can also be chosen even.

\emph{What is not proved.} The theorem gives no solution with an unbounded norm, and no rate at which one solution grows as \(t\to\infty\). For \(q\ge3\) it gives no bound for \(T\) in terms of \(\delta\) and \(K\). It says nothing about \(1<\sigma\le3\), about equations with a cubic term (\(\varphi'(0)\ne0\)), about typical data, and about the cubic equation on \(\T^2\).

\emph{Idea of the proof.} We use resonances of degree six \(M_r+2g_r=M_{r-1}+\alpha_r+\beta_r\), which hold also for the squares of these integers. They form a chain with high modes \(M_0,\dots,M_J\) and low modes \(\alpha_r,\beta_r,g_r\). All low modes have the same amplitude, and they keep almost all of the mass. A much smaller amplitude starts at \(M_0\) and moves along the chain like a free quantum particle on \(\{0,\dots,J\}\). By a virial identity its mean position reaches at least a fixed part of \(J\). For higher powers the same chain is used; \(q-2\) further low modes stand on both sides of each resonance. For \(\sigma>3\) the contribution of the low modes to the norm is small enough. For (iii) the frequencies are integers bounded by a power of \(J\), and the part of the solution outside the chain stays small for the whole time.

\emph{What was known.} In dimension two growth from \(\delta\) to \(K\) is known for all \(s>1\): for the defocusing cubic equation see ``Evidence''; for the defocusing quintic equation E.~Haus, M.~Procesi, Anal. PDE 8 (2015), 883--922; for equations with an analytic nonlinearity, defocusing or focusing, M.~Guardia, E.~Haus, M.~Procesi, Adv. Math. 301 (2016), 615--692 (Theorem~1.4 and Remark~1.5). The last paper reports ``some interesting negative evidence'' for the circle. This evidence concerns a full transfer of energy between modes, which our proof does not use. On the circle, growth by any factor was known for \emph{large} data, for every power: S.~Kuksin, Geom. Funct. Anal. 7 (1997), 338--363 (read only in the abstract), and Handbook of Dynamical Systems 1B (2006), 1087--1133, Theorems 9.1 and 9.3. There the size of the data depends on the factor.

For small data it was known for other equations on the circle: for a specially constructed equation \(-iu_t=-u_{xx}+\Gamma(u)\) (J.~Bourgain, Geom. Funct. Anal. 5 (1995), 105--140, Corollary~2, p.~133), for the cubic half-wave equation (P.~G\'erard, S.~Grellier, Anal. PDE 5 (2012), 1139--1155, Corollary~1), for equations with a potential that depends on \(\delta\) and \(K\) (F.~Giuliani, Discrete Contin. Dyn. Syst. 41 (2021), 5057--5085, Theorem~2.3), and for a quasilinear equation (A.~Maspero, F.~Murgante, Arch. Ration. Mech. Anal. 250 (2026), Paper No.~3, Theorem~1.1). For Szeg\H{o} equations there are even unbounded orbits, see the sheet P122. In norms of low order, growth from small to large values is known also for our equations, within a short time: for all \(s<0\) (R.~Carles, T.~Kappeler, Bull. Soc. Math. France 145 (2017), 623--642; N.~Kishimoto, Commun. Pure Appl. Anal. 18 (2019), 1375--1402), and for \(q\ge3\), the defocusing sign and \(0<s<\frac12-\frac1q\) (R.~Carles, L.~Gassot, Ann. Inst. H. Poincar\'e C Anal. Non Lin\'eaire 42 (2025), 715--753, Theorem~1.2 and Remark~1.3). For the quintic equation B.~Gr\'ebert and L.~Thomann (Ann. Inst. H. Poincar\'e C Anal. Non Lin\'eaire 29 (2012), 455--477) found an exchange of energy between four modes; the growth is then ``bounded by \(c^s\) for some constant \(c\)''.

As far as we know, the following is new: for a fixed equation \(iu_t+u_{xx}=\varphi(|u|^2)u\) on the circle, growth of a Sobolev norm of order at least \(\frac12\) (here \(\sigma>3\)) by any factor from data that are small in the same norm, and the bounds for the time. We found no earlier result of this kind in the searches that we made (22 December 2026).

\emph{What stays open in dimension one.} A solution with an unbounded \(H^s\) norm, the growth of one fixed solution as \(t\to\infty\), the range \(1<s\le3\), and equations with a cubic term. The cubic equation itself is integrable, and its norms with integer \(s\ge1\) stay bounded.

{\sloppy The proof is written up in the paper ``Arbitrarily large finite growth of high Sobolev norms for nonlinear Schr\"odinger equations without cubic term on the circle'' (31 pages, 2026, \texttt{papers/}\allowbreak\texttt{p151-}\allowbreak\texttt{growth-}\allowbreak\texttt{sobolev-}\allowbreak\texttt{norms-}\allowbreak\texttt{nls-}\allowbreak\texttt{circle.pdf}). It was generated by an AI system (Grok Bot using Grok Build). Other AI agents audited it with the task to refute it, and found no gap: two of them parts (i) and (ii) for \(q=2\), independently of each other, a third one parts (i) and (ii) for all \(q\), and one of the first two part (iii). The first two then checked the text of the paper line by line, each of them a different part, and found no error in the proofs. Three further AI agents proved the theorem again without seeing our proofs: the first one (i) and (ii) for \(q=2\), from the statement and a hint of one sentence; the second one (i) and (ii) for \(q=2\), and (iii), from the statements alone; the third one (i) and (ii) for all \(q\), from the statement alone. The paper is not refereed, and no human has checked the proof.\par}
```

## (b) One bullet for "Evidence" of P122 (new item directly before the item "So the answer to the general question depends on the equation")

```latex
\item Added on 22~December 2026, a remark that does not decide the question (this project; AI-generated, not refereed, not checked by a human): for the equations \(iu_t+u_{xx}=\pm|u|^{2q}u\) on the circle with an integer \(q\ge2\) and for every \(\sigma>3\) the \(H^\sigma\) norm of the solution can grow, for suitable data, from any \(\delta\le1\) to any \(K\ge1\); for the quintic equation, \(q=2\), a time that is polynomial in \(K\) and \(1/\delta\) is enough. The data depend on \(\delta\) and \(K\), so nothing follows for the growth of one solution. See ``Our progress'' on the sheet P151. In the defocusing case the upper bound for one solution is polynomial there (J.~Colliander, S.~Kwon, T.~Oh, J. Anal. Math. 118 (2012), 55--82, arXiv:1010.2501, Theorem~1.2, and Section~1 for the quintic equation, where the bound is attributed to Bourgain 2004).
```

The section "Our progress" of P122 stays "No progress yet." For P152 nothing.

## (c) "What remains" of P151 (one new item at the end of the list; the three present items stay)

```latex
\item In dimension one (second quotation above): growth by any finite factor from small data is proved in ``Our progress'' for the quintic equation and for all higher powers on the circle and \(s>3\) (AI-generated, not refereed, not checked by a human). Unbounded orbits, the growth of one fixed solution as \(t\to\infty\), the range \(1<s\le3\), and equations with a cubic term stay open there.
```

## (d) Lines for the status files

ASCII only, without "|", "[", "]" (except for the brackets of the keyword list), without derivatives written with apostrophes.

README table (`our_progress` in `problems.yaml`):

```yaml
  our_progress: 'No progress on T^2, on unbounded orbits or on rates. A partial result for the one-dimensional case of the PNAS problem, for every power abs(u)^(2q) u with an integer q >= 2: finite growth from small data, sigma > 3; verified (passed hostile audit and blind reconstruction). For i u_t + u_xx = +- abs(u)^(2q) u on the circle and every sigma > 3: for all 0 < delta <= 1 <= K there are a trigonometric polynomial u_0 with H^sigma norm at most delta and a time T such that the solution has H^sigma norm at least K at time T. For data of size eps growth by a fixed factor A needs a time of order eps^(-2q) at least, and C eps^(-2q) is enough for suitable data, with C depending on A. For q = 2 there is also a bound for the time that is polynomial in A and 1/delta. The same holds for odd and for even data, and for phi(abs(u)^2) u with phi real analytic near 0, not constant and with first derivative zero at 0 (then q is the order of the first non-zero derivative). Growth on the circle was known for large data (Kuksin 1997), for other equations, and for the defocusing powers with q >= 3 in norms of small positive order (Carles and Gassot 2025). Not proved: the range 1 < sigma <= 3, equations with a cubic term, typical data. AI-generated, unrefereed, not checked by a human'
```

Only if you decide against the recommendation in point 2 of Section 0: `project_status.yaml`, list `partial`:

```yaml
  P151: 'dimension one and finite growth only, so the recorded question (unbounded orbits in dimension two or higher) is not touched: for the equations i u_t + u_xx = +- abs(u)^(2q) u on the circle with an integer q >= 2 and every sigma > 3 there are, for all 0 < delta <= 1 <= K, a trigonometric polynomial with H^sigma norm at most delta and a time at which its solution has H^sigma norm at least K; growth by a fixed factor A takes a time at most C eps^(-2q) for suitable data of size eps, and the exponent 2q is optimal; for q = 2 the dependence of C on A is polynomial; this concerns the problem in the wording of 2002 (dimensions one, two and three); no unbounded orbit, no rate for one solution, nothing for 1 < sigma <= 3 or with a cubic term; 22 December 2026, passed hostile audit and blind reconstruction; AI-generated, not refereed, no human has checked it'
```

Title line and keywords for the list of results (`recorded_results.yaml`; the date is yours, in the time zone of that file; it should be the time of the last gate):

```yaml
P151:
  date: 'YYYY-MM-DD HH:MM'
  title: 'Arbitrarily large finite growth of high Sobolev norms for nonlinear Schrodinger equations without cubic term on the circle (dimension one; finite growth, not the question of unbounded orbits)'
  keywords: [nonlinear Schrodinger equation, growth of Sobolev norms, quintic and higher powers, resonances of degree six, energy transfer, virial identity, small data]
```

The link to the paper appears by itself, because the file name begins with `papers/p151-`.

## (e) Public sentences

All powers: `AUDIT-GROWTH-3.md`, word for word:

> Let \(\varphi\) be real analytic near 0 with \(\varphi'(0)=0\) and not constant, for example \(\varphi(y)=\pm y^q\) with an integer \(q\ge2\), and let \(\sigma>3\). For the equation \(iu_t+u_{xx}=\varphi(|u|^2)u\) on the circle there is a proof (found by an AI system, audited by other AI agents, not refereed, not checked by a human) that for all \(0<\delta\le1\le K\) some trigonometric polynomial with \(H^\sigma\) norm at most \(\delta\) has a solution whose \(H^\sigma\) norm is at least \(K\) at a later time. This is finite growth from small data in dimension one. It gives no unbounded orbit and no rate, and it says nothing about the cubic equation on \(\mathbb T^2\).

The text around it must name Kuksin 1997, Bourgain 1995, Guardia, Haus and Procesi 2016 and, for \(q\ge3\), the known growth in norms of low order.

The bound for the time: `AUDIT-GROWTH-2-TIME.md`, Section 9, word for word:

> For \(iu_t+u_{xx}=\varphi(|u|^2)u\) on the circle with \(\varphi\) real analytic near 0, \(\varphi'(0)=0\ne\varphi''(0)\) (for example the quintic equation \(iu_t+u_{xx}=\pm|u|^4u\)), and for every \(\sigma>3\) there is a constant \(C\) such that for all \(0<\delta\le1\le A\) some trigonometric polynomial \(u_0\) with \(\|u_0\|_{H^\sigma}\le\delta\) has a global solution with \(\|u(T)\|_{H^\sigma}\ge A\delta\) at a time \(T\le CA^b\delta^{-4}\), \(b=648\sigma/(\sigma-3)\). So the largest \(H^\sigma\) norm that solutions starting in a fixed ball reach up to the time \(T\) grows at least like a very small power of \(T\). The solution depends on \(T\). Nothing follows for one fixed solution as \(t\to\infty\), and the questions P151, P152 and P122 are not decided. The proof was found by an AI system and audited by other AI agents. It is not refereed, and no human has checked it.

Short form (same place): "On the circle, solutions of the quintic Schrödinger equation that start in a small ball of \(H^\sigma\), \(\sigma>3\), can grow by any factor \(A\) within a time that is polynomial in \(A\)."

## (f) Sentences that must not be used

All sentences in part (f) of `SHEET-TEXT-GROWTH.md`, and:

- "A solution whose Sobolev norm grows like a power of the time". The power of \(T\) belongs to a supremum over a ball. For the cubic Szegő equation such a supremum grows, although every solution of the family is bounded (Gérard and Grellier 2010, Corollary 5 and Remark 3).
- "Bourgain's conjecture (P152) is refuted" or "confirmed"; "progress on P152"; "answers Bourgain's remark of 2002 that no powerlike examples are known".
- "The first growth result on the circle", "the first growth from small data for one fixed equation on the circle", "the first polynomial time". They are false without the form of the equation and without "as far as we know".
- "The true growth is polynomial", "the exponent \(b\) is optimal" or "sharp". Only the exponent \(2q\) in part (ii) is optimal.
- "Better than Guardia and Kaloshin", "confirms the polynomial bound that Guardia, Haus and Procesi expect".
- "Growth in norms of positive order is new for every power" (Carles and Gassot 2025 for \(q\ge3\)).
- "Growth holds if and only if the equation is not integrable".
- "Numerically confirmed".

## (g) Optional additions

As in part (g) of `SHEET-TEXT-GROWTH.md`, the first two points. For P191, section "Our progress", paragraph "What stays open", directly after "Sobolev norms for \(\varphi'(0)\ne0\)." (place and words by the auditor of the paper, S8 of AUDIT-PAPER-P151.md, 20:06 UTC):

```latex
(If \(\varphi'(0)=0\) and \(\varphi\) is not constant, then for every \(\sigma>3\), every \(A>1\) and all small \(\varepsilon>0\) there are data of size at most \(\varepsilon\) in \(H^\sigma\) whose norm grows by the factor \(A\) within a time \(C_A\varepsilon^{-2q}\), with \(q\) as in Theorem~5; see ``Our progress'' on the sheet P151; AI-generated, not refereed, not checked by a human.)
```

For P122 (side remark of the auditor of the time bound): the item on the Szegő equations could also name P. Gérard and S. Grellier, Astérisque 389 (2017), Theorem 1: for the cubic Szegő equation and a dense \(G_\delta\) set of smooth data the \(H^s\) norms with \(s>\frac12\) grow faster than every power of the time along a sequence of times. I read this theorem at the source.

## (h) Changes if part (iii) is taken out

The paper has 20 pages then. In (a): delete the paragraph (iii); "In both parts" instead of "In all parts"; in "What is not proved" write "It gives no bound for \(T\) in terms of \(\delta\) and \(K\)." instead of the sentence on \(q\ge3\); delete the last sentence of "Idea of the proof"; write "and the bound \(C\varepsilon^{-2q}\) for the time" instead of "and the bounds for the time"; in "What stays open" add "a bound for the time"; in the last paragraph change the number of pages, delete the words on (iii), and write "One of the first two then checked the text of the paper line by line and found no error in the proofs." instead of the sentence "The first two then checked ...". In (b): delete the words from "; for the quintic equation" to "is enough". In (d): delete the sentence that begins with "For the quintic equation (q = 2)", and in the line for `partial` the words on \(q=2\).
