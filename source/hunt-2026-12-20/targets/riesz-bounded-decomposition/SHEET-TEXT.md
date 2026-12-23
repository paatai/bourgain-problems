# SHEET-TEXT: texts for P168

Written on 22 December 2026 by the constructor (AI, Grok Build), after the audit (`AUDIT.md`: VALID WITH MINOR FIXES, all fixes entered) and the blind reconstruction (`BLIND.md`: all four parts proved).
Proposal only: no sheet and no status file was changed. The LaTeX was compiled in a scratch copy of the present sheet. The lines in (d) were read back with a YAML parser.

## 0. For the coordinator, before the texts are used

1. **Status.** P168 goes to the list `partial` of `project_status.yaml`. The literature verdict of the sheet (PARTIALLY SOLVED) stays. Do not write "solved", "characterized" or "answered": the question for a general X stays open.
2. **What passed which gate.** The last paragraph of (a) says it.
   - *Audit and blind reconstruction:* for the spaces B^s_{p,q}, the weak form (if and only if), the strong form for s > 1/p, 1 < p < infinity, the statement on Q_alpha, and the existence of a Riesz-invariant space with the weak and without the strong form (the blind proof uses B^{1/p}_{p,1} with 1 < p <= d).
   - *Audit only:* the spaces F^s_{p,q}, the missing strong form of B^{1/p}_{p,1} for p > d and for p = 1, the rearrangement-invariant spaces, the torus.
3. **The paper.** `papers/p168-bounded-riesz-decompositions.tex` (and `.pdf`) has other arrangements of some proofs than `CONSTRUCTOR.md`. The auditor has read the whole paper (`AUDIT.md`, Section 13: no mathematical error, no gap), and his seven changes R1-R7 are entered. The number of pages in (a), 22, is that of this version, 15:14 UTC (sha256 of the .tex `76733c34...`, of the .pdf `cb44da65...`).
4. **Numbers.** Theorem 1, 2, 3 of the sheet text are Theorem 1, 3, 4 of the paper.
5. (b) is a full new version of the list "Evidence". The error about BMO was already corrected on the sheet on 22 December. New in (b): the remark on the torus is now audited, five items with known results are added, and two items say exactly what is proved.

## (a) Section "Our progress" (replaces everything after \section{Our progress} up to the line "Prepared with ...")

```latex
\textbf{Label: partial progress; passed hostile audit and blind reconstruction (the end of this section says which parts passed the audit only).}

For a general space \(X\) the question stays open. For two scales of critical spaces and for Sobolev spaces over rearrangement-invariant spaces we decide it (22 December 2026).

\emph{Notation.} \(X\) has the \emph{weak form} if every \(F\in X\) has a decomposition (1.10) with \(Y_j\in L^\infty\), and the \emph{strong form} if one can take \(Y_j\in L^\infty\cap X\). On \(\R^d\) functions in BMO are taken modulo constants. Let \(\Delta_jF\), \(j\in\Z\), be the Littlewood--Paley pieces of \(F\). For \(1\le p<\infty\), \(1\le q\le\infty\), \(0\le s\le d/p\) let \(B^s_{p,q}\) be the space of all \(F\in\mathrm{BMO}(\R^d)\) with
\[
\sup_{B(x,r)}r^{s-d/p}\Bigl(\sum_{2^{-j}\le r}\bigl(2^{js}\|\Delta_jF\|_{L^p(B(x,r))}\bigr)^q\Bigr)^{1/q}<\infty ,
\]
and let \(F^s_{p,q}\) be the corresponding Triebel--Lizorkin space (first the sum over \(j\), then the norm in \(L^p(B(x,r))\)). For \(s=d/p\) these are the classical homogeneous spaces of critical smoothness. The Riesz transforms are bounded on all these spaces. Moreover \(F^1_{d,2}=\dot W^{1,d}\), and \(B^\alpha_{2,2}=Q_\alpha(\R^d)\) for \(0<\alpha<1\).

\emph{Theorem 1.} (a) \(B^s_{p,q}\) has the weak form if and only if \(s>\frac1p\) or \((s,q)=(\frac1p,1)\). \(F^s_{p,q}\) has the weak form if and only if \(s>\frac1p\) or \(s=p=1\). (b) If \(X\) is one of the spaces \(B^s_{p,q}\), \(F^s_{p,q}\) and contains \(\dot W^{1,d}\), then \(X\) has the strong form if and only if \(s>\frac1p\).

For example \(Q_\alpha(\R^d)\), \(0<\alpha<1\), has the weak form if and only if \(\alpha>\frac12\), and the strong form if and only if \(\alpha>\frac12\).

\emph{Theorem 2 (the strong form does not follow from the weak form).} The spaces \(B^{1/p}_{p,1}\), \(1<p<\infty\), and \(F^1_{1,q}\), \(2\le q\le\infty\), lie between \(\dot W^{1,d}\) and BMO, and the Riesz transforms are bounded on them. They have the weak form, but not the strong form.

\emph{Theorem 3.} Let \(E\) be a rearrangement-invariant Banach function space on \(\R^d\) with Boyd indices strictly between \(0\) and \(1\), and let \(\dot W^1E=\{F:\nabla F\in E\}\). If \(\dot W^1E\subset\mathrm{BMO}\), or equivalently \(E\subset L^{d,\infty}\), then \(\dot W^1E\) has the strong form. An example is \(E=L^{d,q}\) with \(1\le q\le\infty\).

Theorems 1 and 2 also hold on the torus \(\T^d\).

\emph{Idea of the proofs.} By duality the weak form means that \(|\int F\,(-\Delta)^{1/2}u|\le C\int|\nabla u|\) for all test functions \(u\). By the coarea formula one can replace \(u\) by characteristic functions of sets of finite perimeter, and a packing estimate for dyadic cubes gives the positive part of~(a). The negative part uses functions of one variable. For the strong form with \(s>\frac1p\) we use a version of the construction of Bourgain and Brezis, in the form of Bousquet, Russ, Wang and Yung. For Theorem~2 we test the decomposition on a hyperplane against a Riesz product \(\prod_l(1+\delta\cos(2\pi8^lx_2))\). Such a density varies slowly at every scale, but it concentrates on small sets.

\emph{What was known.} For the classical spaces (\(s=d/p\)) most of Theorem~1 was known: the strong form by Bourgain--Brezis, Bousquet--Mironescu--Russ, Bousquet--Russ--Wang--Yung and Curc\u{a}, and the weak form, in a dual form, from the work of Van Schaftingen. A theorem of Cohen, DeVore and Tadmor contains the weak form for \(s>1\), for \(B^1_{1,1}\), for \(F^1_{1,q}\) with \(q\le2\) and for Morrey--Sobolev spaces. In Theorem~3 the equivalence of the two inclusions is due to Cianchi and Pick (for functions on a cube), and the weak form to Van Schaftingen (in a dual form) and to Cohen, DeVore and Tadmor. A space with the weak and without the strong form that is not invariant under the Riesz transforms follows by duality from a preprint of Zhang (2026). The references are in ``Evidence''. As far as we know the following is new: the negative statements in Theorem~1 (except for BMO, which is \(F^0_{2,2}\)), both forms for \(\frac1p<s<1\), \(s<\frac dp\), the strong form for \(\frac1p<s<\frac dp\), the weak form for \(B^{1/p}_{p,1}\) with \(p>1\) and for \(F^1_{1,q}\) with \(q>2\), Theorem~2, and the strong form in Theorem~3 for \(E\ne L^d\).

\emph{What stays open.} A condition on a general space \(X\), for both forms. The description of the weak form by duality is not such a condition, and for the strong form we do not have a conjecture. In the two scales: the strong form for \(p=1\), \(s>1\), except for \(F^d_{1,q}\) and \(B^d_{1,1}\), which are contained in \(L^\infty\) (no space with \(p=1\), \(s>1\) contains \(\dot W^{1,d}\)). In Theorem~3: the strong form if a Boyd index is \(0\) or \(1\).

{\sloppy The proofs are written up in the paper ``Sums of Riesz transforms of bounded functions: a question of Bourgain and Brezis for critical Besov and Triebel--Lizorkin spaces'' (22 pages, 2026, \texttt{papers/}\allowbreak\texttt{p168-}\allowbreak\texttt{bounded-}\allowbreak\texttt{riesz-}\allowbreak\texttt{decompositions.pdf}), where Theorems 2 and 3 of this sheet have the numbers 3 and 4. They were generated by an AI system (Grok Bot using Grok Build). For the spaces \(B^s_{p,q}\) the weak form, the strong form for \(s>\frac1p\) and the existence of a Riesz-invariant space with the weak and without the strong form passed a hostile audit and a blind reconstruction by other AI agents. The statements on \(F^s_{p,q}\), Theorem~2 for \(B^{1/p}_{p,1}\) with \(p>d\), Theorem~3 and the statements on the torus passed the audit only. The paper is not refereed, and no human has checked it.\par}
```

## (b) "Evidence" (new version of the whole list; replaces everything from \paragraph{Evidence} to the line before \paragraph{What remains})

Changes against the present sheet: item 1 is shorter; item 2 is no longer "unaudited" and has a source; items 4, 5, 6, 8 (first sentence), 9 and 11 are new; the old item on Cohen-DeVore-Tadmor is now item 5.

```latex
\paragraph{Evidence}
\begin{itemize}
\item The weak form (\(Y_j\in L^\infty\)) does not hold for all of BMO. The Fefferman--Stein decomposition has an extra term: every \(F\) in BMO is \(F=Y_0+\sum R_jY_j\) with \(Y_0,\dots,Y_d\in L^\infty\) (Bourgain--Brezis, p.~395, (1.9)), and the question is for which \(X\) the term \(Y_0\) can be dropped. For BMO it cannot be dropped: A. Uchiyama, Acta Math. 148 (1982) 215--241, Theorem 1 and Remark 1.2 (necessity after S. Janson, Math. Scand. 41 (1977) 140--152), shows that such a decomposition of BMO(\(\R^n\)) needs a rank condition on the symbols. The Riesz transforms without the identity do not satisfy it, because their symbols are odd.
\item A direct argument on the torus: \(F(x)=h(x_1)\), with \(h\) continuous and its conjugate function unbounded, has no decomposition (1.10) with bounded \(Y_j\); average over the other variables (Janson uses this averaging in the proof of his Theorem 5). So no \(X\) that contains all continuous functions has the weak form.
\item Weak form, a description by duality: L. Liu, J. Xiao, Appl. Comput. Harmon. Anal. 51 (2021) 17--55 (read as arXiv:1904.03994v2, Theorem 4.4). The sums \(\sum R_jY_j\) with \(Y_j\in L^\infty(\R^n)\) form the space \(I_s([\mathring H^{s,1}_-]^*)\), \(0<s<1\), which contains \(W^{1,n}\) for \(n\ge2\). This is the largest \(X\) for the weak form. The authors regard this as a solution of the question; it is not a direct test for a given \(X\).
\item Weak form for the classical critical spaces and for \(\dot W^1L^{d,q}\), in a dual form: J. Van Schaftingen, J. Funct. Anal. 236 (2006) 490--516; Proc. Amer. Math. Soc. 138 (2010) 235--240, arXiv:0903.2182; see the survey arXiv:1311.6624, Theorem 12 and the text after Open Problem 3.2.
\item Weak form for larger spaces, by duality and a test on sets of finite perimeter: A. Cohen, R. DeVore, E. Tadmor, in: Multiscale, Nonlinear and Adaptive Approximation II, Springer 2024, 177--200, read as arXiv:2405.12703v1. Theorem 2.2 gives it for all \(F\) with \(\nabla F\) in \(L^{d,\infty}\), and Theorem 2.5 for all \(F\) for which \(f=(-\Delta)^{1/2}F\) satisfies \(\sup_{B(x,r)}r^{1-d}\int_{B(x,r)}|f|<\infty\).
\item Sobolev spaces over a rearrangement-invariant space \(E\) on a cube: \(W^1E\subset\mathrm{BMO}\) if and only if \(E\subset L^{d,\infty}\) (A. Cianchi, L. Pick, Ark. Mat. 36 (1998) 317--340, Theorem 3.1(ii)). The same equivalence holds on \(\R^d\); so by the previous item each space \(\dot W^1E\) inside BMO has the weak form.
\item The strong form for \(X=W^{1,d}\) is due to Bourgain and Brezis (2003, 2007).
\item The strong form for the critical Triebel--Lizorkin spaces \(\dot F^{d/p}_{p,q}\): P. Bousquet, P. Mironescu, E. Russ, Math. Z. 274 (2013) 427--460, Theorem 1.1, for \(2\le q\le p\) and \(d/p>1/2\); P. Bousquet, E. Russ, Y. Wang, P.-L. Yung, J. Funct. Anal. 276 (2019) 1430--1478, arXiv:1709.01762, Theorems 1.1 and 1.2, for \(1<p,q<\infty\) and also for differential forms: [abs] ``Bourgain and Brezis also asked whether this result can be extended to differential forms with coefficients in the fractional Sobolev space \(\dot W^{s,p}\) with \(sp=d\). We give a positive answer to this question, in the more general context of Triebel-Lizorkin spaces, provided that \(d-\kappa\leq l\leq d-1\)''.
\item The strong form for the critical Besov spaces \(\dot B^{d/p}_{p,q}\), \(1<p,q<\infty\): E. Curc\u{a}, Ann. Sc. Norm. Super. Pisa Cl. Sci. (2025), doi:10.2422/2036-2145.202304\_002, Theorem 3. The case \(q=\infty\) is stated without a written proof in his thesis (Lyon 2020, HAL tel-04798064, Theorem 5.42).
\item Strong form, new examples: E. Curc\u{a}, arXiv:2604.23158v1 (April 2026, unrefereed), Theorem 2. If \(\operatorname{div}(L^\infty\cap X)=\operatorname{div}X\), then the real interpolation spaces \((L^\infty,X)_{\theta,q}\), \(0<\theta<1\), \(1\le q<\infty\), have the same property, under mild assumptions on \(X\). These spaces need not contain \(W^{1,d}\).
\item The weak form does not imply the strong form if the Riesz transforms are not bounded on \(X\): by duality this follows, for \(X=H^{1/2}(\T^d)\cap\mathcal W\), from C. Zhang, arXiv:2610.35882v1 (September 2026, unrefereed), Theorem 1.1. Here \(\mathcal W\) is the space of all sums (1.10) with bounded \(Y_j\).
\end{itemize}
```

## (c) "What remains" (replaces the present paragraph)

```latex
\paragraph{What remains}
We know of no characterization of the admissible \(X\) in the literature; for the weak form there is only the description by duality above. For the critical Besov and Triebel--Lizorkin spaces with Morrey norms, among them \(Q_\alpha(\R^d)\), and for Sobolev spaces over rearrangement-invariant spaces both forms are decided in the section ``Our progress'' (with the exceptions named there). A condition on a general space \(X\) is missing for both forms.
```

## (d) Lines for the status files

`project_status.yaml`, list `partial`:

```yaml
  P168: 'the question is decided for two scales of critical spaces, not for general X: the Besov and Triebel-Lizorkin spaces B^s_{p,q}, F^s_{p,q} with Morrey norms (1 <= p < infinity, 1 <= q <= infinity) that contain W^{1,d} have the strong form if and only if s > 1/p, and the weak form if and only if s > 1/p or the space is B^{1/p}_{p,1} or F^1_{1,q}; so Q_alpha(R^d) has both forms if and only if alpha > 1/2, and B^{1/p}_{p,1}, 1 < p < infinity, is a Riesz-invariant space with the weak and without the strong form; a condition on a general X stays open; 22 December 2026, passed hostile audit and blind reconstruction (the F scale, the torus, and the missing strong form of B^{1/p}_{p,1} for p > d and for p = 1 passed the audit only); no human has checked it'
```

README table (`our_progress` in `problems.yaml`; if the text also stands in a script, change both):

```yaml
  our_progress: 'verified (passed hostile audit and blind reconstruction), partial: not a characterization of all X. For the critical Besov and Triebel-Lizorkin spaces with Morrey norms B^s_{p,q}, F^s_{p,q} (1 <= p < infinity, 1 <= q <= infinity) that contain W^{1,d} the question is decided: every F in X is a sum of R_j Y_j with Y_j in L^infinity and in X if and only if s > 1/p; with Y_j in L^infinity only, if and only if s > 1/p, or X = B^{1/p}_{p,1}, or X = F^1_{1,q}. So Q_alpha(R^d) has both properties if and only if alpha > 1/2, and B^{1/p}_{p,1} (1 < p < infinity) is a Riesz-invariant space with the weak property and without the strong one. The strong property also holds for Sobolev spaces over rearrangement-invariant spaces E inside L^{d,infinity} with Boyd indices strictly between 0 and 1. For the classical critical spaces (s = d/p) most of this was known. The F scale, the rearrangement-invariant spaces, the torus, and the missing strong property of B^{1/p}_{p,1} for p > d and for p = 1 passed the audit only. AI-generated, unrefereed, not checked by a human. Open: a condition on a general X, for both properties'
```

Title line and keywords for the list of results (`recorded_results.yaml`; the date is yours; the later of the two gates was passed on 22 December 2026, shortly after 13:00 UTC):

```yaml
P168:
  date: 'YYYY-MM-DD HH:MM'
  title: 'Sums of Riesz transforms of bounded functions: critical Besov and Triebel-Lizorkin spaces with Morrey norms, Q spaces, and a space with the weak but not the strong property (partial progress on a question of Bourgain and Brezis)'
  keywords: [Riesz transforms, bounded mean oscillation, divergence equation, Bourgain-Brezis estimates, critical Besov spaces, Triebel-Lizorkin spaces, Q spaces, Riesz products]
```

The link to the paper appears by itself, because the file name begins with `papers/p168-`.

## (e) Sentence for announcements (word for word as in `AUDIT.md`, Section 9)

> Partial progress, not a characterization. For the critical Besov and Triebel-Lizorkin spaces with Morrey norms B^s_{p,q}, F^s_{p,q} (1 ≤ p < ∞, 1 ≤ q ≤ ∞) that contain W^{1,d} the question is decided: every F in X is a sum of R_jY_j with Y_j ∈ L^∞ ∩ X if and only if s > 1/p; with Y_j ∈ L^∞ only, if and only if s > 1/p, or X = B^{1/p}_{p,1} (1 < p < ∞), or X = F^1_{1,q}. So Q_α(R^d) has both properties if and only if α > 1/2, and B^{1/p}_{p,1} (1 < p < ∞) is a Riesz-invariant space with the weak property and without the strong one. (AI-generated and AI-audited, not checked by a human. For the classical critical spaces, s = d/p, most of this was known.)

## (f) Sentences that must not be used

- "P168 is solved", "the spaces X are characterized", "the question of Bourgain and Brezis is answered".
- "The first space with the weak and without the strong property", without "Riesz-invariant" and without Zhang's preprint.
- "The two properties are equivalent in these scales". This is false at the endpoint s = 1/p.
- "Decided for all p and q": the strong form is open for p = 1, s > 1.
- "New" for: BMO is not admissible; the strong form for the classical Besov spaces with q > p or q = infinity; the inclusion of W^1E in BMO if and only if E is inside L^{d,infinity}; the weak form for Morrey-Sobolev spaces or for the classical critical spaces; the description of the weak form by duality.
