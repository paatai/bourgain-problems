# P263, P311 (and P183): texts for the sheets, the status files and the README

Second version, 22 December 2026, 13:52 UTC, before the audit. The words in square brackets [AUDIT: ...] must be set when the audit is final. Theorem E (Theorem 1 of Section 1a) has an independent reconstruction (BLIND-E.md); all other theorems have the audit only. Statements: the paper `papers/p311-gap-window-anderson-bernoulli.pdf` (17 pages; correspondence with the working texts in PAPER-VERSION.txt). Both sheets stay open; both problems get a half disk (list `partial`).

## 1. Sheet P263

### 1a. "Our progress" for problems/p263-uniform-high-frequency-contraction-b-cocycle-mea/problem.tex

```latex
\section{Our progress}
\textbf{Label: partial progress. [AUDIT: Passed one hostile audit.] Theorem 1 was also reconstructed independently; Theorems 2 to 4 have the audit only.}

Bourgain wants the contraction (5.6) because it would give absolute continuity and ``a certain smoothness'' of the Furstenberg measure. He sees this as a step to the conjectured Lipschitz regularity of the integrated density of states for small \(\lambda\). We prove such consequences for every small \(\lambda\), without arithmetic conditions, but only at scales above \(\exp(-\lambda^{-1/12})\). We also prove the contraction itself, but only for functions whose frequencies lie in a long window. All smaller scales and all higher frequencies stay open.

\emph{Setting.} Let \(H=\Delta+\lambda V\) with independent signs \(V_n=\pm1\). Let \(\mathcal N(E)\) be its integrated density of states, \(L(E)\) its Lyapunov exponent and \(\nu_E\) the Furstenberg measure on \(P_1(\R)\). Let \(P_\ell f=\sum_g\nu^{(\ell)}_{\lambda,E}(g)\,(f\circ\tau_g)\) be the average in (5.6). Frequencies are counted on the circle \(\R/2\pi\Z\), as in the source; functions and measures on \(P_1(\R)\) have only even frequencies there. Fix \(0<\delta<1\). All constants below depend on \(\delta\).

\emph{Theorem 1 (density of states).} For every \(k\ge1\) there are \(C,\lambda_0>0\) with the following property. If \(0<\lambda<\lambda_0\), then on \([-2+\delta,2-\delta]\) each of the functions \(\mathcal N\) and \(L\) differs by at most \(\exp(-\lambda^{-1/12})\) from a function with \(C^k\) norm at most \(\lambda^{-C}\).

So \(\mathcal N\) behaves like a \(C^k\) function at all scales above \(\exp(-\lambda^{-1/12})\). For \(k=1\) and away from \(E=0\) the statement on \(\mathcal N\) is not new. It follows from a theorem of E.~Hart and B.~Vir\'ag (Comm. Math. Phys. 355 (2017), 839--863, Theorem~1), even at smaller scales.

\emph{Theorem 2 (contraction).} For \(0<\tau<1\) and \(k\ge1\) there are \(m,\lambda_0>0\) such that for \(0<\lambda<\lambda_0\), \(|E|\le2-\delta\) and \(\ell=\lceil\lambda^{-\tau}\rceil\)
\[\|P_\ell f\|_2\le\lambda^k\|f\|_2\qquad\text{if }\hat f(n)=0\text{ unless }\lambda^{-m}\le|n|\le\exp(\lambda^{-\tau/12}).\]

\emph{Theorem 3 (Furstenberg measure).} For every \(k\ge1\) there are \(m,C,\lambda_0>0\) such that for \(0<\lambda<\lambda_0\) and \(|E|\le2-\delta\): \(|\hat\nu_E(n)|\le|n|^{-k}\) for \(\lambda^{-m}\le|n|\le\exp(\lambda^{-1/12})\), and there is a probability density \(p\) with \(C^k\) norm at most \(\lambda^{-C}\) and
\[\Big|\int F\,d\nu_E-\int Fp\,\Big|\le\exp\big(-\tfrac12\lambda^{-1/12}\big)\,\sup|F'|\qquad\text{for all }F\in C^1(P_1(\R)).\]

\emph{Theorem 4 (the cut-off must be large).} Let \(-2<E<2\), \(\ell\ge1\), \(k\ge1\) and \(\eta>0\). For all sufficiently small \(\lambda\) there is \(f\ne0\) with \(\hat f(n)=0\) for \(|n|\le\lambda^{-k}\) and \(\|P_\ell f-f\|_2\le\eta\|f\|_2\). So if (5.6) holds with \(\ell\) independent of \(\lambda\), then \(K(\lambda)\) grows faster than every power of \(1/\lambda\). For \(\ell=\lceil\lambda^{-\tau}\rceil\) a power of \(1/\lambda\) is enough as the lower end of the window, by Theorem~2.

\emph{Ideas of the proofs.} The starting point is a lower bound for \(\|f-\rho_{g_+}f\|_2+\|f-\rho_{g_-}f\|_2\) in the window (see P311). The parallelogram law turns it into a contraction, in the coordinates of Figotin and Pastur, in which \(g_\pm\) are perturbations of size \(\lambda\) of a rotation. For Theorem~1 one follows the random walk on the circle for \(\lambda^{-3}\) steps. This is enough for the convergence to equilibrium up to \(\exp(-\lambda^{-1/12})\), and in this time smooth functions do not reach the frequencies above the window. For Theorem~4 one uses that modulo \(\lambda^k\) the matrices \(g_\pm\) generate a solvable, hence amenable group. An average of a wave packet over a F\o lner set is almost invariant.

\emph{What was known.} Bourgain (arXiv:1307.6867) proved estimates of this type for all high frequencies, and the \(C^k\) smoothness of \(\mathcal N\), for small algebraic \(\lambda\) with conditions on degree, height and conjugates. The way from the lower bound to Theorems 1 to 3 follows his plan. Ch.~Sadel and H.~Schulz-Baldes (Ann. Probab. 38 (2010), 2224--2257) approximate stationary measures by smooth densities with errors that are powers of the coupling. For general small \(\lambda\) we found no earlier result of the type of Theorem 2, and none of the type of Theorem 1 for \(k\ge2\) or for energies near \(0\).

\emph{What stays open.} The contraction for functions with arbitrarily high frequencies, and everything at scales below \(\exp(-\lambda^{-1/12})\). In particular it does not follow that \(\mathcal N\) is Lipschitz or that \(\nu_E\) is absolutely continuous, for any \(\lambda\) for which this was not known (for rational and some algebraic \(\lambda\) see P262). The strong form of (5.6), with \(\ell\) independent of \(\lambda\), is open too.

{\sloppy The proofs are written up in the paper ``The Anderson--Bernoulli model at small coupling: a restricted spectral gap without arithmetic conditions and the density of states at finite scales'' (17 pages, 2026, \texttt{papers/}\allowbreak\texttt{p311-gap-}\allowbreak\texttt{window-}\allowbreak\texttt{anderson-}\allowbreak\texttt{bernoulli.pdf} in the repository). They were generated by an AI system (Grok Bot using Grok Build). [AUDIT: Another AI agent checked all proofs in a hostile audit and found no error.] A third AI agent, which saw only the statement of Theorem~1 and the gap theorem of P311 as a hypothesis, found an independent proof of Theorem~1. Theorems 2 to 4 were audited but not reconstructed independently. The paper is not refereed, and no human has checked it.\par}
```

### 1b. Corrections of the evidence

Second item, old: `Non-arithmetic spectral gaps in SL$_{2}$(R) remain unavailable.` New:

```latex
Non-arithmetic spectral gaps in SL$_{2}$(R) without a loss, for all high frequencies, remain unavailable. With a logarithmic loss no arithmetic condition is needed (for compact groups: P.~Varj\'u, Doc. Math. 18 (2013), 1137--1175, Theorem~6; for the matrices \(g_\pm\): see ``Our progress'' on the sheet P311).
```

Add two items:

```latex
\item\sloppy Added on 22~December 2026. For algebraic \(\lambda\) with conditions on degree, height and conjugates Bourgain proves contraction estimates of this type in arXiv:1307.6867, Section~2 (preprint, 2013), and deduces that the density of states is \(C^k\).
\item\sloppy Added on 22~December 2026 (refereed). E.~Hart, B.~Vir\'ag, ``H\"older continuity of the integrated density of states in the one-dimensional Anderson model'', Comm. Math. Phys. 355 (2017), 839--863, arXiv:1506.06385, Theorem~1: for \(\gamma<|E|<2-\gamma\) the number \(\mathcal N(E+h)-\mathcal N(E)\) is at most \(\frac2{\lambda^3}h^{1-O(\lambda/\gamma)}\). This is a Lipschitz bound with the constant \(C_\gamma\lambda^{-3}\) at all scales \(h\ge e^{-1/\lambda}\). It gives no contraction estimate.
```

### 1c. "What remains"

```latex
\paragraph{What remains}
For a fixed small \(\lambda\) that is not covered by arithmetic conditions: the contraction for functions with arbitrarily high frequencies; the Lipschitz regularity of the integrated density of states; the absolute continuity of the Furstenberg measure. If \(\ell\) must not depend on \(\lambda\): any cut-off \(K(\lambda)\), which then has to grow faster than every power of \(1/\lambda\).
```

## 2. Sheet P311

### 2a. "Our progress" for problems/p311-restricted-spectral-gap-b-transfer-matrices-with/problem.tex

```latex
\section{Our progress}
\textbf{Label: partial progress. [AUDIT: Passed one hostile audit.] Not reconstructed independently.}

For every small \(\lambda\), without any arithmetic condition, the inequality (0.12) holds for functions whose frequencies lie in a long window. For higher frequencies it holds with a loss, a power of the logarithm of the largest frequency. The conjecture itself, for all high frequencies and without a loss, stays open.

\emph{Setting.} Let \(\rho\) be the unitary representation of \(\mathrm{SL}_2(\R)\) on \(L^2\) of the circle, \(\rho_gf=(\tau_{g^{-1}}')^{1/2}f\circ\tau_{g^{-1}}\), and \(g_\pm=\begin{pmatrix}E\pm\lambda&-1\\1&0\end{pmatrix}\). Put \(D(f)=\|f-\rho_{g_+}f\|_2+\|f-\rho_{g_-}f\|_2\). Frequencies are counted on the circle \(\R/2\pi\Z\); functions on \(P_1(\R)\) have only even frequencies there.

\emph{Theorem 1.} Let \(0<\tau<1\) and \(m=\lceil8/\tau\rceil+3\). There is \(\lambda_0(\tau)>0\) such that for all \(0<\lambda<\lambda_0(\tau)\), all real \(E\) and all \(N\ge\lambda^{-m}\) the following holds. If \(\hat f(n)=0\) unless \(\lambda^{-m}\le|n|\le N\), then
\[D(f)\ \ge\ \lambda^\tau(\log N)^{-5}\,\|f\|_2 .\]
Used with \(\tau/2\) in place of \(\tau\), this gives \(D(f)\ge\lambda^\tau\|f\|_2\) for all \(f\) with frequencies between \(\lambda^{-m}\), now with \(m=\lceil16/\tau\rceil+3\), and \(\exp(\lambda^{-\tau/10})\).

\emph{Theorem 2 (the cut-off).} Let \(E=0\) and \(k\ge2\). For all sufficiently small \(\lambda\) there is \(f\ne0\) with \(\hat f(n)=0\) for \(|n|\le\lambda^{-k+1}\) and \(D(f)\le\lambda^{1/(100k)}\|f\|_2\). So if (0.12) holds at \(E=0\) with some \(\tau<\frac1{200}\) for all small \(\lambda\), then \(K(\lambda)\ge\lambda^{2-1/(100\tau)}\), and the order \(1/\tau\) of the exponent \(m\) in Theorem~1 is right.

\emph{Consequences.} Bourgain wants (0.12) in order to prove that the density of states is \(C^k\) for small \(\lambda\). Theorem 1 gives this at finite scales: up to an error \(\exp(-\lambda^{-1/12})\) the integrated density of states is a function with \(C^k\) norm at most \(\lambda^{-C}\), for \(|E|\le2-\delta\). See the sheet P263 for this and for the averages over many steps.

\emph{Ideas of the proofs.} The matrices \(u=g_+g_-^{-1}\) and \(v=g_+^{-1}g_-\) are unipotent and at distance \(2\lambda\) from the identity. Iterated commutators of their powers and the algorithm of Solovay and Kitaev give words of length \(O(\lambda^{-\tau/2}(\log N)^4)\) that are very close to shears of size \(1/N\). Such shears move every function with frequencies near \(N\) by a fixed proportion of its norm. This gives the bound for one dyadic block. Every block is compared with its own words, which almost commute with the projection to the block, and so the blocks can be added up. For Theorem~2 one uses that at \(E=0\) and modulo \(\lambda^k\) the matrices \(g_\pm\) generate a virtually nilpotent group. A sum of translates of a wave packet over a ball of this group is almost invariant, because different translates are almost orthogonal.

\emph{What was known.} For algebraic \(\lambda\) with conditions on degree, height and conjugates (0.12) is Bourgain's theorem in the cited paper. For fixed generators in compact groups, bounds with a loss and without a Diophantine condition are known: D.~Dolgopyat, Israel J. Math. 130 (2002), 157--205, Theorems A.2 and A.3 (with Solovay--Kitaev words; the loss is a power of the frequency), and P.~Varj\'u, Doc. Math. 18 (2013), 1137--1175, Theorem~6 (the loss is a power of the logarithm). As far as we know, the uniformity for \(\lambda\to0\), that is, the constant \(\lambda^\tau\) above the cut-off \(\lambda^{-m}\), and Theorem~2 are new.

\emph{What stays open.} The inequality (0.12) without a loss for frequencies above \(\exp(\lambda^{-\tau/10})\), for a fixed small \(\lambda\) that is not algebraic. This is the usual question of a spectral gap for generators without a Diophantine property. So the smoothness of the density of states at all scales does not follow.

{\sloppy The proofs are written up in the paper ``The Anderson--Bernoulli model at small coupling: a restricted spectral gap without arithmetic conditions and the density of states at finite scales'' (17 pages, 2026, \texttt{papers/}\allowbreak\texttt{p311-gap-}\allowbreak\texttt{window-}\allowbreak\texttt{anderson-}\allowbreak\texttt{bernoulli.pdf} in the repository). They were generated by an AI system (Grok Bot using Grok Build). [AUDIT: Another AI agent checked all proofs in a hostile audit and found no error.] Theorems 1 and 2 were not reconstructed independently. The paper is not refereed, and no human has checked it.\par}
```

### 2b. Corrections of the evidence

Old: `the conjectured restricted gap (0.12) of arXiv:1307.6867 needs a non-commutative Diophantine property for non-algebraic generators. No technique beyond arithmetic heights was found (see P263).`

New:

```latex
\begin{itemize}
\item The known proof of (0.12), without a loss and for all frequencies above \(K(\lambda)\), uses a non-commutative Diophantine property of the generators, and the only available technique for it is that of arithmetic heights (source, Section 4, item 1). Bourgain adds that ``weaker properties (such as positive box dimension at appropriate scales) would suffice''.
\item\sloppy Added on 22~December 2026 (refereed). With a loss of a power of the logarithm of the frequency no Diophantine property is needed. In compact semisimple Lie groups this is P.~Varj\'u, ``Random walks in compact groups'', Doc. Math. 18 (2013), 1137--1175, arXiv:1209.1745, Theorem~6: \(\mathrm{gap}_r(G,\mu)\ge c\,\mathrm{gap}_{r_0}(G,\mu)\log^{-A}r\) with \(A\le2\), for every probability measure \(\mu\). He calls it ``a very interesting open problem'' whether algebraicity can be removed in the theorems of Bourgain and Gamburd. The circle with the action of \(\mathrm{SL}_2(\R)\) is not treated there.
\end{itemize}
```

"Most recent source confirming openness", add: `Searches on 22~December 2026 (arXiv, by keywords and by citations) found no later paper on (0.12) for non-algebraic \(\lambda\).`

### 2c. "What remains"

```latex
\paragraph{What remains}
The inequality (0.12), without a logarithmic loss, for functions with arbitrarily high frequencies and a fixed small \(\lambda\) that is not algebraic. As far as we know, this is open even for almost every \(\lambda\). The best power of \(1/\lambda\) in the cut-off is between \(1/(100\tau)-2\) (at \(E=0\), small \(\tau\)) and \(16/\tau+4\).
```

## 3. Status files and README

`project_status.yaml`, list `partial`:

```yaml
  P263: 'for every small coupling, without arithmetic conditions, and energies away from the band edges: the integrated density of states and the Lyapunov exponent are C^k at all scales above exp(-lambda^(-1/12)), the Furstenberg measure is close to a measure with a C^k density at such scales, and the averages P_l with l = lambda^(-tau) contract functions with frequencies between lambda^(-m) and exp(lambda^(-tau/12)); if l must not depend on lambda, the cut-off has to grow faster than every power of 1/lambda; all smaller scales, in particular the Lipschitz bound, and all higher frequencies stay open; 22 December 2026, [AUDIT: passed one hostile audit]; the statement on the density of states was also reconstructed independently (with the gap of P311 as a hypothesis), the others were not'
  P311: 'the restricted spectral gap (0.12) for every small coupling, without arithmetic conditions, for functions with frequencies between lambda^(-m) and exp(lambda^(-tau/10)), and for all higher frequencies with a loss of a power of the logarithm of the frequency; the cut-off must be a power of 1/lambda with exponent of order 1/tau (lower bound at E = 0); the inequality without a loss for all high frequencies stays open; 22 December 2026, [AUDIT: passed one hostile audit], not reconstructed independently'
```

`problems.yaml`, field `our_progress` (the fields `status` and `status_label` stay OPEN, because they give the literature verdict):

```yaml
# P263
  our_progress: 'partial ([AUDIT: passed one hostile audit]; the statement on the density of states also reconstructed independently, the others audit only): for every small lambda and abs(E) <= 2 - delta the integrated density of states and the Lyapunov exponent are, up to exp(-lambda^(-1/12)), functions with C^k norm at most lambda^(-C); the averages P_l with l = lambda^(-tau) contract functions with frequencies between lambda^(-m) and exp(lambda^(-tau/12)) by the factor lambda^k; with l independent of lambda the cut-off K(lambda) would have to grow faster than every power of 1/lambda. Smaller scales (even a Lipschitz bound) and higher frequencies stay open'
# P311
  our_progress: 'partial ([AUDIT: passed one hostile audit]; not reconstructed independently): for every small lambda, without arithmetic conditions, D(f) >= lambda^tau (log N)^(-5) norm(f) for functions with frequencies between lambda^(-m), m = 8/tau + O(1), and N, so the gap inequality (0.12) holds up to the frequency exp(lambda^(-tau/10)); at E = 0 the cut-off must be at least lambda^(2 - 1/(100 tau)). The inequality without a loss for all high frequencies stays open'
```

`recorded_results.yaml` (the date is that of the final audit, in Pacific time; whether results with the audit only are recorded there is the coordinator's decision):

```yaml
P263:
  date: '2026-12-22 [AUDIT: time]'
  title: 'Smoothness of the density of states of the Anderson-Bernoulli model at small coupling, at all scales above exp(-lambda^(-1/12)), and high-frequency contraction in a long window (partial progress on a question of Bourgain)'
  keywords: [Anderson-Bernoulli model, integrated density of states, Lyapunov exponent, Furstenberg measure, contraction on high frequencies, finite scales, amenable groups, small coupling]
P311:
  date: '2026-12-22 [AUDIT: time]'
  title: 'Spectral gap for the Anderson-Bernoulli transfer matrices at small coupling without arithmetic conditions, in a long window of frequencies (partial progress on a conjecture of Bourgain)'
  keywords: [Anderson-Bernoulli model, transfer matrices, spectral gap, projective action of SL(2), Solovay-Kitaev algorithm, random matrix products, nilpotent groups, small coupling]
```

README, status text for P263: `partial: for every small coupling the integrated density of states is C^k at all scales above exp(-lambda^(-1/12)), and the averages over lambda^(-tau) steps contract functions with frequencies between a power of 1/lambda and exp(lambda^(-tau/12)); smaller scales, even a Lipschitz bound, and higher frequencies stay open` with the link `[paper (PDF)](papers/p311-gap-window-anderson-bernoulli.pdf)`.

README, status text for P311: `partial: the gap (0.12) for every small coupling, without arithmetic conditions, for frequencies between a power of 1/lambda and exp(lambda^(-tau/10)), and with a logarithmic loss for all higher frequencies; the inequality without a loss stays open` with the same link.

README paragraph:

> **P263 and P311, the Anderson-Bernoulli model at small coupling.** Bourgain conjectured that the density of states of the one-dimensional Anderson-Bernoulli model is smooth if the coupling lambda is small, and that a spectral gap for the projective action of the two transfer matrices holds without arithmetic conditions on lambda. He proved both for certain algebraic lambda. The new results hold for all small lambda, but only at finite scales: the gap holds for frequencies between a power of 1/lambda and exp(lambda^(-a)), and with a logarithmic loss above, and the integrated density of states is a C^k function up to an error exp(-lambda^(-1/12)). They do not show that the integrated density of states is Lipschitz for any new lambda. For k = 1 and away from the energy 0 the finite-scale statement was known (Hart and Virag, 2017). The proofs are AI-generated. [AUDIT: They passed a hostile audit by another AI agent.] The result on the density of states was also reconstructed independently, with the gap as a hypothesis; the other results were not. No human has checked the proofs.

## 4. Sheet P183 (proposal) and P262

The question of P183 is "Lipschitz (or better) regularity of the 1D Anderson-Bernoulli IDS at small disorder". Theorem 1 of Section 1a is the version of this question at finite scales, so it belongs to P183 at least as much as to P263. Proposal: the same half disk (list `partial`), with this text. The sheet stays PARTIALLY SOLVED.

### 4a. "Our progress" for problems/p183-lipschitz-ids-anderson-bernoulli-small-disorder/problem.tex

```latex
\section{Our progress}
\textbf{Label: partial progress. [AUDIT: Passed one hostile audit.] Reconstructed independently, with the gap theorem of P311 as a hypothesis.}

For every small \(\lambda\), without arithmetic conditions, the integrated density of states \(\mathcal N\) is as smooth as expected at all scales above \(\exp(-\lambda^{-1/12})\). The Lipschitz property itself, which concerns all scales, stays open.

\emph{Theorem.} Let \(0<\delta<1\) and \(k\ge1\). There are \(C,\lambda_0>0\) such that for every \(0<\lambda<\lambda_0\) each of the functions \(\mathcal N\) and \(L\) (the Lyapunov exponent) differs on \([-2+\delta,2-\delta]\) by at most \(\exp(-\lambda^{-1/12})\) from a function with \(C^k\) norm at most \(\lambda^{-C}\).

For example, for \(h\ge\exp(-\lambda^{-1/12})\) one has \(|\mathcal N(E+h)-\mathcal N(E)|\le3\lambda^{-C}h\), and the \(k\)-th differences of \(\mathcal N\) with step \(h\) are at most \(\lambda^{-C}h^k+2^k\exp(-\lambda^{-1/12})\).

\emph{What was known.} For \(k=1\) and away from \(E=0\) the statement on \(\mathcal N\) follows from the theorem of Hart and Vir\'ag, even for \(h\ge e^{-1/\lambda}\). Bourgain's theorem gives \(C^k\) smoothness at all scales for certain algebraic \(\lambda\). For general small \(\lambda\) we found no earlier result for \(k\ge2\) or for energies near \(0\).

\emph{Idea of the proof.} Bourgain derives the smoothness of \(\mathcal N\) from a spectral gap for the action of the transfer matrices on directions. Without arithmetic conditions we have this gap for frequencies between a power of \(1/\lambda\) and \(\exp(\lambda^{-a})\) (see P311). The random walk on the circle reaches its equilibrium up to \(\exp(-\lambda^{-1/12})\) in \(\lambda^{-3}\) steps, and in this time smooth functions do not reach the frequencies above the window.

\emph{What stays open.} All scales below \(\exp(-\lambda^{-1/12})\), so the Lipschitz property for general small \(\lambda\). This needs a spectral gap for all high frequencies (P263, P311).

{\sloppy The proof is in the paper ``The Anderson--Bernoulli model at small coupling: a restricted spectral gap without arithmetic conditions and the density of states at finite scales'' (17 pages, 2026, \texttt{papers/}\allowbreak\texttt{p311-gap-}\allowbreak\texttt{window-}\allowbreak\texttt{anderson-}\allowbreak\texttt{bernoulli.pdf} in the repository). It was generated by an AI system (Grok Bot using Grok Build). [AUDIT: Another AI agent checked it in a hostile audit and found no error.] A third AI agent, which saw only the statement and the gap theorem of P311 as a hypothesis, found an independent proof. The gap theorem itself was audited but not reconstructed independently. The paper is not refereed, and no human has checked it.\par}
```

### 4b. Evidence of P183

First item, old: `Hart-Virag, CMP 355 (2017), exponent 1 - c$\lambda{}$-type.` New: `Hart-Virag, CMP 355 (2017), 839--863, Theorem~1, exponent \(1-c_\gamma\lambda\) for \(\gamma<|E|<2-\gamma\), with the constant \(2\lambda^{-3}\); for \(h\ge e^{-1/\lambda}\) this is a Lipschitz bound with a constant \(C_\gamma\lambda^{-3}\).`

### 4c. `project_status.yaml`, list `partial`

```yaml
  P183: 'for every small coupling, without arithmetic conditions, and energies away from the band edges, the integrated density of states is a C^k function up to an error exp(-lambda^(-1/12)); for k = 1 and away from the energy 0 this was known (Hart and Virag 2017); the Lipschitz property at all scales stays open; 22 December 2026, [AUDIT: passed one hostile audit] and reconstructed independently (with the gap of P311 as a hypothesis)'
```

### 4d. P262, one line for "What remains"

`Added on 22~December 2026: for every small \(\lambda\) the Furstenberg measure is close, up to \(\exp(-\frac12\lambda^{-1/12})\) in the weak sense, to a measure with a \(C^k\) density (see P263); this does not give absolute continuity.`

## 5. Sentences that must not be used

"Bourgain's conjecture on the restricted spectral gap is proved"; "spectral gap for all small couplings" without the window or the loss; "the density of states is smooth for small coupling" without the scale; "the Furstenberg measure is absolutely continuous"; "the first spectral gap without arithmetic conditions" (Dolgopyat and Varjú have such bounds with a loss in compact groups); "the integrated density of states is Lipschitz at small scales" (neither here nor in Hart and Virág).
