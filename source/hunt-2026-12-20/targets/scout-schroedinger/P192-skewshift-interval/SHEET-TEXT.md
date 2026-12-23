# P192: texts for the sheet, the status file and the README

Written 22 December 2026; second version 13:49 UTC, with the four changes S1 to S4 of the audit (AUDIT.md, Section 11.7). The status words must be adapted if there is an independent reconstruction later.

## (a) "Our progress" for problems/p192-spectrum-chapter-skew-shift-model-interval/problem.tex

```latex
\section{Our progress}
\textbf{Label: full negative answer to the question as it is stated; passed one hostile audit with independent computations; not reconstructed independently.}

The spectrum is not an interval for every coupling. For almost every frequency, hence also for almost every Diophantine frequency, there are arbitrarily small couplings for which it has a gap. So item (iii) in the quotation, read for all \(\lambda\ne0\) like items (i) and (ii), is false as stated. Items (i) and (ii), positivity of the Lyapunov exponent and localization, are not touched. One step of the proof uses a computer.

\emph{Setting.} For \((x,y)\in\T^2\) let
\[
(H\psi)(n)=\psi(n+1)+\psi(n-1)+\lambda\cos\Big(2\pi\big(y+nx+\tfrac{n(n-1)}2\alpha\big)\Big)\psi(n)\qquad\text{on }\ell^2(\Z).
\]
This is the operator (15.53) of the book with \(\omega=2\pi\alpha\). For irrational \(\alpha\) the spectrum does not depend on \((x,y)\).

\emph{Theorem.} There are absolute constants \(\eta_0,\kappa>0\) with the following property. Let \(p/q\) be a reduced fraction, \(0<\varepsilon=|\alpha-p/q|\le\eta_0/q^2\), and \(\lambda=\pi\mu\sqrt q\,\varepsilon\) with \(|\mu-\frac92|\le\kappa\). Then for every \((x,y)\) the spectrum of \(H\) does not meet the interval \([-2-\frac{77\pi}{1000}\varepsilon,\,-2-\frac{73\pi}{1000}\varepsilon]\), and it has points on both sides of this interval.

\emph{Consequences.}
\begin{itemize}
\item For almost every \(\alpha\), and for every \(\alpha\) with unbounded partial quotients, there is a sequence of open intervals of couplings \(\lambda\) that converges to \(0\) and on which the spectrum has a gap for every \((x,y)\). For almost every \(\alpha\) the set of couplings with a gap has positive lower logarithmic density at \(0\).
\item There are absolute constants \(c_0,\lambda_0>0\) such that for every fixed \(\lambda\in(0,\lambda_0]\) the set of all \(\alpha\in[0,1]\) for which the spectrum has a gap contains an open set of measure at least \(c_0\).
\item The set of all \(\alpha\) for which some coupling gives a gap contains an open dense set, and all \(\alpha\) with \(0<|\alpha|\le\eta_0\).
\end{itemize}

\emph{Idea of the proof.} Near the bottom of the spectrum only the slowly varying part of the potential counts. It lives near the points where the phase is stationary. By the evaluation of the modulus of Gauss sums, near each of these points it is \(\pi\mu\varepsilon\cos(\pi\varepsilon(n-c)^2+\varphi)\), for every \(q\). After rescaling the operator looks there like \(h_\varphi=-\frac{d^2}{ds^2}+\mu\cos(s^2+\varphi)\) on \(L^2(\R)\), and the distance of the stationary points in this scale is \(\sqrt{\pi/(q^2\varepsilon)}\), which is large. For \(\mu=\frac92\) all operators \(h_\varphi\), \(0\le\varphi\le2\pi\), have a gap in common: each of them has exactly two eigenvalues below \(-0.077\) and no spectrum in \([-0.077,-0.073]\). Gluing of resolvents gives the gap of \(H\). The oscillating rest of the potential is treated by summation by parts, uniformly in \(q\).

\emph{The computer part.} The statement on \(h_\varphi\) was proved in ball arithmetic (Arb, 1191 intervals of phases, 976 seconds on one core). The audit proved it again with its own program and a different method, even for the larger interval \([-0.0790,-0.0716]\). Both programs and their outputs are in \texttt{papers/ancillary/p192/}.

\emph{What was known.} The closest earlier idea is due to Bourgain (J. Anal. Math. 88 (2002), 221--254): quasi-periodic operators with two frequencies and a fixed small coupling have gaps for some set of Diophantine frequencies of positive measure. (We read only the first two pages of this paper; this description follows its review in zbMATH and A.~Takase, Ann. Henri Poincar\'e 22 (2021), 3747--3761, Section~1.) For the skew-shift with the cosine and every \(\lambda>0\) Bourgain (J. Anal. Math. 87 (2002), 37--75, Theorem~2) proved that for a set of frequencies of positive measure there is some point spectrum, whose closure has positive measure. The introduction of that paper also says that some of its results for small frequencies imply gaps (see its Section~6). We read only its first two pages. By the context and by Takase's Theorem~1.3 this seems to concern the almost Mathieu operator and separable operators built from it, not the skew-shift. For the skew-shift, gaps were known for some other sampling functions (A.~Avila, J.~Bochi, D.~Damanik, Duke Math. J. 146 (2009), 253--280, for generic continuous functions; H.~Kr\"uger, arXiv:1009.0913, Section~2.1, for \(2\cos2\pi x+\kappa\cos2\pi y\) with small \(\kappa\)). For the cosine of the question H.~Kr\"uger (Discrete Contin. Dyn. Syst., Supplement 2011, 874--880) computed gaps to first order for rational frequencies and special phases, with the same Gauss sums. We found no earlier proof of a gap for the cosine and an irrational frequency.

\emph{What is not refuted.} The theorem gives no gap for couplings that are not small, for the golden mean or another frequency all of whose partial quotients are small, or for a given pair \((\alpha,\lambda)\) outside the sets described above. It does not say that most small couplings have a gap. Numerical work that saw no gaps used the potential \(2\cos(2\pi\omega n^2)\), that is \(\alpha=2\omega\), with \(\omega=\sqrt2\) or the golden mean. There the coupling is not small and all partial quotients are small, so there is no conflict.

{\sloppy The proof is written up in the paper ``Spectral gaps of the skew-shift Schr\"odinger operator at small coupling'' (16 pages, 2026, \texttt{papers/}\allowbreak\texttt{p192-skew-}\allowbreak\texttt{shift-}\allowbreak\texttt{spectral-}\allowbreak\texttt{gaps.pdf} in the repository). It was generated by an AI system (Grok Bot using Grok Build). Another AI agent checked it in a hostile audit with independent computations and found no error in the proof. There is no independent reconstruction: an attempt was stopped by a platform error and was not repeated. The paper is not refereed, and no human has checked it.\par}
```

## (b) Corrections of the sheet P192

Reason: the sheet quotes a sentence of H. Krüger (Math. Model. Nat. Phenom. 5 (2010)) about "this model". According to the audit (AUDIT.md, Section 2.2), "this model" stands there after a theorem on f(x,y) = cos(2πx) + A cos(2πy), for which gaps exist trivially if A is small. The model of the question is the pure cosine of the second coordinate, and Bourgain's own words are now available.

1. `\title`: keep "Is the spectrum of the Chapter 15 (skew-shift) model an interval?".

2. Location. Old: `\paragraph{Location.} Chapter 15 (per the secondary source)`. New:

```latex
\paragraph{Location.} Chapter 15, Remark 3 at the end of the chapter (p.~114), items (i) to (iii), for the operator (15.53).
```

3. How the text was read. New:

```latex
\paragraph{How the text was read.} In a machine-made text of the book on a document web site (22~December 2026). In this text the signs \(\ne\) are lost; they are restored here. In item (ii) the text has the number (15.41), but (15.53) must be meant. The printed page was not seen; the quotation should be compared with it.
```

4. Verbatim quotation. Replace the quotation from Krüger by:

```latex
\subsection{Verbatim quotation}
\begin{quote}
[A few comparisons between the 1D operators \(\lambda\cos(x+n\omega)\delta_{nn'}+\Delta\) (15.52) and
\(\lambda\cos\big(x_1+nx_2+\frac{n(n-1)}2\omega\big)\delta_{nn'}+\Delta\) (15.53)] ``(we assume \(\omega\) diophantine and make statements \(x\) a.e.). While for the Almost Mathieu operator (15.52) the spectral type depends on \(\lambda\) (with transition at \(\lambda=2\)) and the spectrum has a Cantor structure (at least proven in certain cases), the ``conjectured'' behavior for (15.53) is as follows (i) If \(\lambda\ne0\), then \(L(E)>0\) for all energies (ii) For all \(\lambda\ne0\), (15.41) has p.p. spectrum with Anderson localization (iii) There are no gaps in the spectrum. Based on the weakly mixing properties of the skew shift, the expected behavior is thus that of the random case.''
\end{quote}
```

5. Restatement. New question:

```latex
\begin{question}
Let \(\omega\) be Diophantine. Is it true that for every \(\lambda\ne0\) the spectrum of the skew-shift Schr\"odinger operator with potential \(\lambda\cos\big(x_1+nx_2+\frac{n(n-1)}2\omega\big)\) on \(\ell^2(\Z)\) has no gaps, that is, that it is an interval?
\end{question}
```

6. Evidence.
   - First item (Kruger, MMNP 5 (2010)): delete it, or shorten it to: `H.~Kr\"uger, Math. Model. Nat. Phenom. 5 (2010), 256--268, calls it an open problem to show that the spectrum of a skew-shift model with potential \(\cos2\pi x+A\cos2\pi y\) is an interval; for small \(A\) there are gaps (arXiv:1009.0913, Section~2.1), so this sentence is not used here as the source of the question.` (The first statement was checked by the audit, not by the author of this text.)
   - Fourth item. Old: `Bourgain-Chang arXiv:1309.0560:`. New: `E.~Bourgain-Chang (one author), "Spectral aspects of the skew-shift operator: a numerical perspective", Commun. Comput. Phys. 15 (2014), 712--732, arXiv:1309.0560:`.
   - "Most recent source confirming openness", old: `Earlier: Bourgain-Chang 2013 (quoted above).` New: `Earlier: E.~Bourgain-Chang 2013 (quoted above).`
   - The sentence there "No result on the absence of gaps for all energies was found at any coupling." is still right. Add: `Gaps at small coupling: see ``Our progress''.`
   - Add as further sources for the expectation: `H.~Kr\"uger, Comm. Math. Phys. 290 (2009), 935--939, arXiv:0809.3434, Section~1: "Bourgain conjectured in [4], that if one considers the potential [...] with \(\lambda>0\), \(\alpha\notin\mathbb Q\), the spectrum [...] is an interval" ([4] is the book); D.~Damanik, J.~Fillman, Comm. Math. Phys. 400 (2023), 793--804, arXiv:2204.03543, Remark~1.2(e): "the (almost sure) spectrum [...] is conjectured to be an interval" (every irrational \(\alpha\)); P.~M.~Kielstra, M.~Lemm, Commun. Math. Sci. 18 (2020), 1305--1314, arXiv:1904.08871, Section~1: "A concurrent conjecture [...] says that the skew-shift model has no gaps in the spectrum".`

Sheet P185: I searched its present text; the name Bourgain-Chang does not occur in it, so there is nothing to correct. Two additions would be useful there: (1) items (i) and (ii) of the quotation above are the primary source for P185 too; (2) C. Wang, "Anderson Localization for the Skew-Shift Schrödinger Operators with Arbitrary Coupling", Commun. Math. Res., online 27 November 2026, doi:10.4208/cmr.2026-0041 (only the abstract was read; it claims a positive Lyapunov exponent for all couplings near the top edge of the spectrum, off a small set of energies).

## (c) New "What remains" for the sheet P192

```latex
\paragraph{What remains}
The answer to the question as it is stated is no (see ``Our progress''): for almost every frequency there are arbitrarily small couplings with a gap. The following refined questions are open. Is the spectrum an interval for all large \(\lambda\)? At large coupling the theorems quoted above leave only energies close to the critical values of \(\lambda v\); for the cosine these lie at the two ends of the spectrum. Is it an interval for the golden mean, or for other frequencies with small partial quotients, at every coupling? Is it an interval for most pairs \((\alpha,\lambda)\), or for a typical \(\alpha\) and most small \(\lambda\)? What is an explicit value of the constant \(\eta_0\) in the theorem? Items (i) and (ii) in the quotation, positivity of the Lyapunov exponent and localization for all \(\lambda\ne0\), are open too (see P185).
```

## (d) Status file and README

Line for `project_status.yaml`, list `partial` (the green disk needs both checks):

```yaml
  P192: 'negative answer to the question as it is stated in Bourgain''s book (Chapter 15, Remark 3, item (iii), all lambda different from 0): for almost every frequency there are arbitrarily small couplings for which the spectrum of the skew-shift operator with cosine potential has a gap, and for every fixed small coupling this happens for a set of frequencies of measure at least c_0 > 0; computer-assisted in one step; large coupling, the golden mean, most couplings, positivity of the Lyapunov exponent and localization stay open; 22 December 2026, passed one hostile audit with independent computations, not reconstructed independently'
```

README, title for the table of results: `Gaps in the spectrum of the skew-shift Schrodinger operator at small coupling (end of Chapter 15 of Bourgain's book)`

README, keywords: `skew-shift, Schrodinger operator, spectral gaps, interval spectrum, Gauss sums, quadratic phase, gluing of resolvents, computer-assisted proof`

README, status text: `passed one hostile audit with independent computations, not reconstructed independently: the expectation that there are no gaps for every lambda different from 0 is false as stated; for almost every frequency there are arbitrarily small couplings with a gap, and for every fixed small coupling a set of frequencies of measure at least c_0 > 0; large coupling, the golden mean and most couplings stay open` with the link `[paper (PDF)](papers/p192-skew-shift-spectral-gaps.pdf)`.

README paragraph:

> **P192, the spectrum of the skew-shift operator.** At the end of Chapter 15 of his book on Green's function estimates (2005) Bourgain describes the "conjectured" behavior of the operator with potential lambda cos(x_1 + n x_2 + n(n-1)omega/2) for Diophantine omega and lambda different from 0: positive Lyapunov exponent, localization, and no gaps in the spectrum. The third item is false as stated. For Lebesgue almost every frequency there are arbitrarily small couplings for which the spectrum has a gap, and for every fixed small coupling this happens for a set of frequencies of positive measure. The proof compares the operator near the edge of its spectrum with the operators -d²/ds² + (9/2)cos(s² + phi) on the line, which have a gap in common for all phi; this last fact is proved with a computer. The first two items, large coupling and given frequencies such as the golden mean are not touched. The proof is AI-generated, it passed one hostile audit by another AI agent with independent computations, it was not reconstructed independently, and no human has checked it.

Sentences that must not be used: see AUDIT.md, Section 8.3.
