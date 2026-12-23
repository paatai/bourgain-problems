# P141: texts for the sheet, the status files and the README (22 December 2026)

Written after AUDIT.md (VALID WITH MINOR FIXES) and BLIND.md (RECONSTRUCTED). The wording follows Section 8 of AUDIT.md:
"suggestion", never "question answered" or "conjecture"; no statement about A = -Laplacian, about the local nonlinearity, or about the Gibbs measure of the periodic NLS itself.
The LaTeX blocks of (a), (b) and (d) use only macros that the sheets already define. They were compiled in a copy of the sheets.

The paper: `papers/p141-invariant-tori-positive-gibbs-measure.tex` and `.pdf`, 16 pages.

## (a) New section "Our progress" for `problems/p141-invariant-tori-filling-set-positive-gibbs-measur/problem.tex`

Replaces the section "Our progress" (now: "No progress yet.").

```latex
\section{Our progress}
\textbf{Label: verified (passed hostile audit and blind reconstruction).}

For equation (3.9) of the source, with a random Fourier multiplier, infinite-dimensional invariant tori fill a set of positive Gibbs measure, in every dimension. This realizes the suggestion of the source.

\emph{Assumptions.} On \(\T^d\), \(d\ge1\), consider \(iu_t+Au+V*[(\partial H/\partial\overline u)(u*V)]=0\). Put \(|n|=\max_i|n_i|\) and \(\langle n\rangle=1+|n|\) for \(n\in\Z^d\). The operator \(A\) is the Fourier multiplier with the symbol \(\lambda_n=a_n+w_n\xi_n\), where \(a_n\ge1\) is comparable to \(\langle n\rangle^2\), \(c\langle n\rangle^{-m}\le w_n\le1\) for some \(c>0\) and \(m\ge0\), and the \(\xi_n\) are independent random numbers, uniformly distributed in \([0,1]\). The numbers \(\widehat V(n)\) are real, and \(|\widehat V(n)|\le C\exp(-c(\log(2+|n|))^\gamma)\) for some \(\gamma>2\); they may all be different from zero. \(H\) is a real polynomial in \(u,\overline u\) that is bounded from below and has no terms of degree less than three, for example \(\frac12|u|^4\). Let \(dx\) be the normalized Lebesgue measure on \(\T^d\). The Gibbs measure is
\[\mu=Z^{-1}\exp\Bigl(-\int_{\T^d}H(V*u)\,dx\Bigr)\prod_n\frac{\lambda_n}{\pi}e^{-\lambda_n|u_n|^2}d^2u_n .\]

\emph{Theorem 1.} (a) For every choice of the \(\xi_n\) the equation has a unique global flow on \(H^s(\T^d)\), \(s<1-d/2\); it is continuous and preserves \(\mu\). (b) For almost every choice of the \(\xi_n\) there is a compact invariant set \(\mathcal T\) with \(\mu(\mathcal T)>0\) that is a disjoint union of infinite-dimensional tori. Each of them is the image of \(\T^{\Z^d}\) under a continuous injective map, and on it the flow is \(\theta\mapsto\theta+t\Omega\) with rationally independent frequencies \(\Omega_n\). (c) If \(V\) is replaced by \(\tau V\), or, for \(H\ge0\), if \(H(u)\) is replaced by \(\tau^{-2}H(\tau u)\) (low temperature), then for every \(\eta>0\) and all small \(\tau>0\) there is, with probability at least \(1-\eta\), such a set with \(\mu(\mathcal T)\ge1-\eta\). (d) On \(\mathcal T\) every \(|u_n(t)|^2\) stays within a factor \(2\) of \(|u_n(0)|^2\) for all times. (e) The ergodic components of \(\mu\) in \(\mathcal T\) are the tori with their Haar measures. In particular \(\mu\) is not ergodic.

\emph{Theorem 2.} Let \(d=1\) and \(H=Q(|u|^2)\). Then, for almost every choice of the \(\xi_n\), the Gibbs measure conditioned on mass and momentum is not ergodic for a set of levels of positive measure. In (c), with probability at least \(1-\eta\), this set of levels has measure at least \(1-\eta\).

\emph{In which sense this realizes the suggestion.} The equation is (3.9), \(A\) is a typical multiplier as in (3.2), and \(\widehat V(n)\ne0\) decays rapidly. ``Typical'' means: for almost every choice of the random numbers \(\xi_n\), for fixed \(V\) and \(H\). The source contains no precise statement (``we believe'', ``roughly''). In (b) nothing is assumed to be small. But the set that we construct lies in a region where finitely many modes are very small, and its measure is positive but extremely small; only (c) is about typical data. Non-ergodicity alone is trivial in low dimension: for \(d=1\) the momentum is conserved, and for \(d\le3\) and \(H=Q(|u|^2)\) the renormalized mass. In these cases the content is the existence of the tori and Theorem~2.

\emph{Idea of the proof.} Under the Gaussian part of \(\mu\) the numbers \(y_n=\lambda_n|u_n|^2\) are independent with the law \(e^{-y}dy\), whatever the multiplier is. A KAM iteration of the type of J.~P\"oschel (1990) is carried out on the set of all pairs \((\lambda,y)\). The small divisor conditions remove a set of pairs of small measure, and by Fubini's theorem most multipliers have a large set of good \(y\). The canonical maps of the iteration preserve the measure up to a factor close to one, and they converge uniformly on compact sets. A short lemma shows that the measure of the union of the tori cannot drop in the limit.

\emph{What was known.} For the defocusing cubic equation on the circle, which is integrable, the invariant tori have full Gibbs measure (H.~P.~McKean and K.~L.~Vaninsky 1997). For lattices of rotators with rapidly decaying couplings, M.~Vittot and J.~Bellissard (preprint CPT-85/P.1796, 1985, p.~6) report from Vittot's thesis (1985) invariant tori of positive measure with respect to a product of Gaussian laws of the actions. We could not find the thesis, so for lattice systems the priority is unresolved. L.~Biasco, L.~Corsi, G.~Gentile and M.~Procesi (arXiv:2412.02648) prove that the initial data of almost periodic solutions of the quintic equation with a typical convolution potential have positive, asymptotically full, product measure in a ball of Gevrey functions; Gevrey functions have Gibbs measure zero. As far as we know Theorems~1 and~2 are new; this refers only to equations of the type (3.9). The iteration and the condition \(\gamma>2\) are those of P\"oschel.

\emph{What stays open.} Multipliers that are not random, for example \(A=-\Delta\), and random even multipliers; the local nonlinearity, where \(V\) is the Dirac measure; slower decay of \(\widehat V\); whether the tori can have full measure.

The proofs are written up in the paper ``Infinite-dimensional invariant tori filling a set of positive Gibbs measure for nonlinear Schr\"odinger equations with a smoothed nonlinearity'' (16 pages, 2026, \texttt{papers/}\allowbreak\texttt{p141-invariant-tori-}\allowbreak\texttt{positive-gibbs-measure.pdf}). They were generated by an AI system (Grok Bot using Grok Build). A second AI agent, which had no part in finding the proof, checked a first version line by line and found no error. A third AI agent, which saw only the statement, found a complete proof of its own; Theorem~2, part (d) and the case of low temperature in (c) were not part of its task. Theorem~2 is stronger than in that first version, and its proof was written later. The second agent has also checked the final paper from the beginning to the end, including Theorem~2, and found no error. The paper is not refereed, and no human has checked it.
```

## (b) Corrections of the same sheet

1. **Verbatim quotation.** The sheet stops before the sentence that names the equation. Replace the quotation by the following text (p. 20; compared with the printed page):

```latex
\begin{quote}
"One of the applications of the present work we believe is to produce new examples of NLS in which (inf. dimensional) invariant tori fill a part of phase space of positive Gibbs measure, hence failing ergodicity properties. Roughly, such examples may be produced considering an equation
\[iu_t+Au+V*\Bigl[\Bigl(\frac{\partial H}{\partial\overline u}\Bigr)(u*V)\Bigr]=0\qquad(3.9)\]
with A a typical multiplier as in (3.2) and where \(\widehat V(n)\ne0\) decays very rapidly."
\end{quote}
```

2. **Definitions.** Replace the line "The quotation does not isolate a separate list of definitions." by:

```latex
\paragraph{Definitions.} Formula (3.2) is on p.~19: "A = Fourier multiplier with \(A_n\sim|n|^2\) for \(n\to\infty\)". The source states a belief ("we believe", "roughly"), not a question.
```

3. **Evidence, first item.** The line "No result produces infinite-dimensional invariant tori of positive Gibbs measure." is wrong for the integrable cubic equation. Replace it by:

```latex
\item\sloppy For the defocusing cubic equation on the circle, which is integrable, the invariant tori have full Gibbs measure: H.~P.~McKean, K.~L.~Vaninsky, "Cubic Schr{\"{o}}dinger: the petit canonical ensemble in action-angle variables", Comm. Pure Appl. Math. 50 (1997), 593--622 (we could read only the summary in K.~L.~Vaninsky, arXiv:solv-int/9607008, Section~2). For nonlinear Schr{\"{o}}dinger equations that are not known to be integrable, no result on invariant tori of positive Gibbs measure was found in the literature.
```

4. **Evidence, second item** (arXiv:2412.02648). Replace it by:

```latex
\item\sloppy L.~Biasco, L.~Corsi, G.~Gentile, M.~Procesi, arXiv:2412.02648 (unrefereed), Theorem~2.3: for the quintic equation on the circle and most convolution potentials, the initial data of almost periodic solutions have positive, asymptotically full, product measure in a ball of Gevrey functions. Gevrey functions are Gibbs-null (the Gibbs measure lives on H$^{1/2-}$), so this is not a statement on the Gibbs measure.
```

5. **Evidence, two new items** (after the item on Bambusi, Maiocchi and Turri):

```latex
\item\sloppy Lattice systems: M.~Vittot, J.~Bellissard, "Invariant tori for an infinite lattice of coupled classical rotators", preprint CPT-85/P.1796 (Marseille, 1985), p.~6, report a theorem from Vittot's thesis (Universit{\'{e}} de Provence, 1985): invariant tori of positive measure with respect to a product of Gaussian laws of the actions, for couplings between the sites \(x\) and \(y\) that decay like \(e^{-B(\log z)^a}\), \(z=\max(x,y)\), \(a>2\). We could not find a copy of the thesis. It does not concern (3.9).
\item\sloppy Full-dimensional tori for the local equation on the circle with random or suitable Fourier multipliers: J.~Bourgain, J. Funct. Anal. 229 (2005), 62--94 (abstract read); H.~Cong, Math. Ann. 390 (2024), 671--719; Z.~Tong, Y.~Li, arXiv:2610.22072 (unrefereed), Theorem~1.2, with \(|u_n|^2\) of size \(|n|^{-M}\), \(M>4\). All these data have Gibbs measure zero; typical data have \(|u_n|^2\) of size \(|n|^{-2}\).
```

6. **What remains.** The sheet has no such paragraph. Insert after the list of evidence, before "Most recent source confirming openness":

```latex
\paragraph{What remains}
For equation (3.9) with a random multiplier of the size of \(|n|^2\) and rapidly decaying real \(\widehat V(n)\) the suggestion is realized in the section ``Our progress''. Open are multipliers that are not random, for example \(A=-\Delta\), and even random multipliers; the local nonlinearity; slower decay of \(\widehat V\); and whether the tori can have full Gibbs measure.
```

7. **Most recent source confirming openness.** With the new items in "Evidence" the second sentence of this paragraph is no longer about the latest work. Replace "The latest related work (BCGP 2024, Gevrey-measure statements only) leaves it untouched." by "The related works above leave it untouched."

8. **Pointer in the status table.** Suggestion: "integrable cubic case: McKean-Vaninsky 1997; arXiv:2412.02648 concerns Gevrey data, which are Gibbs-null; nearest theorem for Gibbs data: arXiv:1805.10072."

## (c) Status files and README

**`project_status.yaml`**, one line under `solved:` (the suggestion as printed is realized; AUDIT.md, Section 2.1):

```yaml
  P141: 'a suggestion, not a question, of the source: for the equation iu_t + Au + V*[(dH/d ubar)(u*V)] = 0 on T^d, every d >= 1, with a random Fourier multiplier A_n = a_n + w_n xi_n of the size of n^2, real V^(n) bounded by C exp(-c (log(2+abs(n)))^gamma) with gamma > 2, and a real polynomial H that is bounded from below and has no terms of degree < 3, infinite-dimensional invariant tori fill a set of positive Gibbs measure for almost every multiplier, and of measure close to 1 for weak coupling or low temperature (low temperature: for H >= 0); for d = 1 and H = Q(abs(u)^2) ergodicity fails also on level sets of mass and momentum; the multiplier A = -Laplacian, even multipliers, the local nonlinearity, slower decay of V^ and full measure stay open; 22 December 2026, passed hostile audit and blind reconstruction'
```

**README, list of the problems with recorded work** (line 131): insert P141 after P129 and change 81 to 82.

**README table**, paragraph for the column with the result (no vertical bars inside, because they would split the table):

> verified (passed hostile audit and blind reconstruction): this realizes a suggestion of Bourgain (1998, p. 20). For his equation iu_t + Au + V*[(dH/d ubar)(u*V)] = 0 on T^d, every d >= 1, with a random Fourier multiplier A_n = a_n + w_n xi_n of the size of n^2, real V^(n) bounded by C exp(-c (log(2+abs(n)))^gamma) for some gamma > 2, and a real polynomial H that is bounded from below and has no terms of degree < 3, for almost every multiplier a compact set of positive Gibbs measure is a disjoint union of infinite-dimensional invariant tori. Its measure is close to 1 for weak coupling or low temperature (low temperature: for H >= 0); without smallness it is positive but extremely small. For d = 1 and H = Q(abs(u)^2) ergodicity fails also on level sets of mass and momentum (without conditioning this is trivial for d = 1, because the momentum is conserved). Nothing is claimed for A = -Laplacian or for the local nonlinearity; slower decay of V^ and full measure stay open; for related lattice systems see Vittot and Bellissard (preprint, 1985) [paper (PDF)](papers/p141-invariant-tori-positive-gibbs-measure.pdf)

**`recorded_results.yaml`** (list of results), title line and keywords; the time is the time of the commit:

```yaml
P141:
  date: '2026-12-22 HH:MM'
  title: 'Infinite-dimensional invariant tori of positive Gibbs measure for nonlinear Schrodinger equations with a smoothed nonlinearity and a random multiplier, in every dimension (suggested by Bourgain in 1998)'
  keywords: [nonlinear Schrodinger equation, Gibbs measure, ergodicity, KAM theory, infinite-dimensional invariant tori, almost periodic solutions, small divisors, random Fourier multipliers]
```

## (d) Remark for the sheet of P164 (`problems/p164-ergodic-properties-gibbs-measures/problem.tex`)

P164 asks for ergodic properties of the Gibbs measures of the nonlinear Schrodinger equation. Our result does not concern this equation: the nonlinearity is smoothed and the multiplier is random. It is a related fact, so I suggest to add it to "Evidence", after the paragraph on nonlinear wave equations, and to leave "No progress yet." in the section "Our progress".

```latex
{\sloppy Added on 22~December 2026: for a related equation the Gibbs measure is not ergodic, also after conditioning. On the sheet of P141 we consider \(iu_t+Au+V*[(\partial H/\partial\overline u)(u*V)]=0\) with a random Fourier multiplier \(A\) of the size of \(|n|^2\) and with rapidly decaying \(\widehat V(n)\). For almost every multiplier infinite-dimensional invariant tori fill a set of positive Gibbs measure. On the circle and for \(H=Q(|u|^2)\) the Gibbs measure conditioned on mass and momentum is then not ergodic, for a set of levels of positive measure (AI-generated proof, not refereed). This says nothing about the nonlinear Schr\"odinger equation itself, where \(A=-\Delta\) and the nonlinearity is local.\par}
```
