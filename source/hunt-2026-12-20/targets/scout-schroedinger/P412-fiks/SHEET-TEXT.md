# Texts for the sheets P412 and P413 (22 December 2026)

For the final version of the paper:

- Title: "Interaction-induced delocalization for two quasi-periodic particles in almost opposite potentials"
- 16 pages, `papers/p412-two-interacting-quasiperiodic-particles.pdf` (and `.tex`)

Each LaTeX block below is the complete section "Our progress". It replaces everything from `\section{Our progress}` up to and including the line "No paper was written; the proofs are recorded in the project's files." The two sheets have no paragraph "What remains". The same content is in the last paragraph but one, "What stays open"; it is correct and unchanged on both sheets.

The status lines (P412: PARTIALLY SOLVED, P413: OPEN) and the labels stay as they are. The sentences follow `AUDIT-PAPER.md`, Section 8, except where the lists of changes say something else.

Test: with these blocks, copies of the two sheets compile without overfull boxes (4 and 3 pages). The sheet P411 agrees with the paper and refers to the sheet P412 for the proof, so it needs no change.

## 1. P412

File: `problems/p412-fiks-conjecture-interaction-induced-delocalizati/problem.tex`

```latex
\section{Our progress}
\textbf{Label: partial progress, verified (passed hostile audit and blind reconstruction).}

There are two results on particles in \emph{opposite} or almost opposite potentials. A strong contact interaction creates absolutely continuous spectrum, and a positive part of a pair moves away ballistically. For exactly opposite potentials and almost every phase, all but countably many contact interactions destroy dynamical localization, and they can be arbitrarily small. Two particles in the same potential are not covered.

\emph{Setting.} As in the paper of Bourgain and Kachkovskiy, let
\[H(\theta_1,\theta_2)=\Delta+\lambda\big(v(n_1\omega+\theta_1)+v(n_2\omega+\theta_2)\big)+U(n_1,n_2)\qquad\text{on }\ell^2(\Z^2).\] Let \(v(\theta)=\cos2\pi\theta\), and \(U=u\,\mathbf 1_{n_1=n_2}\). Since \(v(\theta+1/2)=-v(\theta)\), the two particles see opposite potentials if \(\theta_2=\theta_1+1/2\). Without interaction, \(u=0\), the operator has pure point spectrum and is dynamically localized for \(\lambda>2\), Diophantine \(\omega\) and almost all \((\theta_1,\theta_2)\). This is known (pure point spectrum: S.~Jitomirskaya, Ann. of Math. 150 (1999) 1159--1175; dynamical localization: F.~Germinet, S.~Jitomirskaya, Rev. Math. Phys. 13 (2001) 755--765; S.~Jitomirskaya, H.~Kr\"uger, Comm. Math. Phys. 322 (2013) 877--882).

\emph{Theorem 1 (almost opposite potentials).} Let \(\lambda>0\), let \(\omega\) be Diophantine and let \(|u|>4+2\lambda\). There is \(c>0\), which depends only on \(\lambda\), \(\omega\) and \(u\), such that the following holds for every \(\zeta_*>0\), every \(\theta_1\) and every \(\theta_2\) with \(\|\theta_2-\theta_1-1/2\|\le c\min(1,\zeta_*)\), where \(\|x\|\) is the distance from \(x\) to the nearest integer.
\begin{itemize}
\item[(a)] \(H(\theta_1,\theta_2)\) has non-trivial absolutely continuous spectrum in \((u,u+\zeta_*)\) if \(u>0\), and in \((u-\zeta_*,u)\) if \(u<0\).
\item[(b)] There are \(c_0,c_1,T_0>0\), which depend on \(\lambda,\omega,u\) and \(\theta_2-\theta_1\) but not on \(\theta_1\), such that for every \(k\in\Z\) the wave packet \(\psi_t\) that starts at \(n_1=n_2=k\) satisfies
\[\frac1T\int_0^T\ \sum_{|x-(k,k)|\ge c_0T}|\psi_t(x)|^2\,dt\ \ge\ c_1\qquad\text{for all }T\ge T_0.\]
So the average over \(0\le t\le T\) of its \(p\)-th moment about \((k,k)\) is at least \(c_1(c_0T)^p\) for all \(p>0\).
\end{itemize}
So for \(\lambda>2\) the interaction creates delocalized states for a set of phases of positive measure. The theorem holds for every real analytic \(v\) with \(v(\theta+1/2)=-v(\theta)\), if \(4+2\lambda\) is replaced by the length of the smallest interval that contains the spectrum of \(\Delta+\lambda v(n\omega+\theta)\) on \(\ell^2(\Z)\).

\emph{Theorem 2 (dynamical delocalization).} Let \(\theta_2=\theta_1+1/2\).
\begin{itemize}
\item[(a)] (Known.) Let \(\lambda>2\) and let \(\omega\) be Diophantine. Without interaction, \(u=0\), for almost every \(\theta_1\) all moments of every wave packet that starts at a single site stay bounded in time (see above).
\item[(b)] There is a countable set \(E_*\), which depends on \(\lambda\) and \(\omega\), with the following property. For every \(u\notin E_*\), hence for arbitrarily small \(u\), for almost every \(\theta_1\) and for every \(k\), all moments of order \(p>1\) of the wave packet that starts at \(n_1=n_2=k\) are unbounded in time. This remains true after restriction to an arbitrarily small window of energies around \(E=u\).
\item[(c)] If \(|u|>4+2|\lambda|\), the statement holds for all real \(\theta_1\), \(\omega\) and \(\lambda\), and for large \(T\) the average over \(0\le t\le T\) of the \(p\)-th moment about the starting point is at least \(c_pT^{(p-1)/2}\).
\end{itemize}

\emph{Ideas of the proofs.} Theorem 1: near the energy \(u\) the eigenvalue equation can be reduced to the diagonal \(n_1=n_2\). There the two potentials almost cancel, and what is left is a one-dimensional quasi-periodic equation with a cocycle close to the identity. Eliasson's reducibility theorem, in the form for cocycles (A.~Avila, R.~Krikorian, Ann. of Math. 164 (2006) 911--940, Theorem 2.7; a proof for cocycles is in J.~You, Q.~Zhou, Comm. Math. Phys. 323 (2013) 975--1005, Theorem 1.4), gives Bloch waves on a set of energies of positive measure. A theorem of A.~Avila, B.~Fayad and R.~Krikorian (Geom. Funct. Anal. 21 (2011) 1001--1019, Theorem 1.3) can be used instead, and the blind reconstruction uses neither of the two. Theorem 2: for opposite potentials the sum \(\sum_n(-1)^n\psi(n,n)\) only gains the factor \(e^{-iut}\) in time. A compression argument shows that \(u\) is an eigenvalue of \(H\) for at most countably many \(u\). If it is not, the time averages of \(e^{iut}\psi_t\) tend to zero at every site by the mean ergodic theorem, while the sum stays equal to \(\pm1\). So on average the sum has to be carried by sites that are further and further away.

\emph{Credit and what was known.} A result like Theorem 1 was announced by J.~Bourgain, S.~Jitomirskaya and I.~Kachkovskiy: in the paper of Bourgain and Kachkovskiy, in AMS abstract 1137-47-103 (January 2018, ``Preliminary report'') and in a lecture of Kachkovskiy at the Institute for Advanced Study (15 March 2019), in which the same set of phases and the reduction to the diagonal appear. We know of no published proof, and we have not seen their manuscript. In S.~Jitomirskaya's CV of September 2022 a manuscript of the three authors, ``Localization and delocalization for interacting quasiperiodic particles at large energies'', is listed as available upon request. The effect was first seen numerically, for \(\theta_1=\theta_2\), by S.~Flach, M.~Ivanchenko and R.~Khomeriki (EPL 98 (2012) 66002). For Theorem 2, the conservation law is the two-particle form of the \(\eta\)-pairing of C.~N.~Yang. It is known in physics, also for opposite potentials: X.~Yu, D.~Luo, B.~K.~Clark, Phys. Rev. B 98 (2018) 115106, who also expect delocalized pairs. W.~De Roeck, A.~Hannani, A.~Lerose and N.~Vandenbosch (arXiv:2602.23352v2, 15~December 2026, Theorem 2.3) use the same kind of argument for two interacting particles in a linear potential: the moments of order \(p>1\) are unbounded, although the spectrum is pure point. We found no earlier proof of delocalization for two quasi-periodic particles with a real interaction.

\emph{What the theorems do not say.} In Theorem 1 the energies near \(u\) lie outside the spectrum of the operator without interaction, \(c\) is not explicit, and it is not claimed that the spectrum near \(u\) is purely absolutely continuous. Theorem 2 is a statement on the growth of moments. Its proof gives neither continuous spectrum nor the escape of a positive part of the wave packet. The cause is the sign symmetry between the two potentials, not quasi-periodicity: the same argument works for two particles in opposite random potentials.

\emph{What stays open.} Two particles in the same potential (\(\theta_1=\theta_2\)), the case of the numerical works of Flach, Ivanchenko and Khomeriki and of Frahm and Shepelyansky; phases outside the small neighbourhood in Theorem 1; and delocalized states with energies inside the spectrum of the operator without interaction, for almost every pair of phases.

{\sloppy The proofs are written up in the paper ``Interaction-induced delocalization for two quasi-periodic particles in almost opposite potentials'' (16 pages, 2026, \texttt{papers/}\allowbreak\texttt{p412-two-}\allowbreak\texttt{interacting-}\allowbreak\texttt{quasiperiodic-}\allowbreak\texttt{particles.pdf} in the repository). It was generated by an AI system (Grok Bot using Grok Build). Theorem 2(b), (c) and a slightly weaker form of Theorem 1 passed a hostile audit and a blind reconstruction by other AI agents. The present form of Theorem 1 was checked in an audit of the whole paper by another AI agent, who found no gap. The paper is not refereed, and no human has checked it.\par}
```

Changes against the present sheet:

1. First paragraph. "Pairs that spread ballistically" becomes "a positive part of a pair moves away ballistically", because only this is proved. "Almost every contact interaction, however small" becomes "almost every phase, all but countably many contact interactions": the exceptional set is countable, and the condition on the phase was missing.
2. Setting. "The paper" becomes "the paper of Bourgain and Kachkovskiy", because the sheet now mentions two papers.
3. Theorem 1. The stronger form of the paper: the condition on the phases is linear in \(\zeta_*\), (a) gives a one-sided interval, (b) holds for every \(k\) with constants that do not depend on \(\theta_1\). I added the definition of \(\|x\|\) to the text of `AUDIT-PAPER.md`.
4. Ideas. Eliasson's theorem instead of the theorem of Avila, Fayad and Krikorian; "compression argument" instead of "orthogonality argument".
5. Credit. Two new sentences: the manuscript in Jitomirskaya's CV, and De Roeck, Hannani, Lerose and Vandenbosch.
6. What the theorems do not say. \(c\) instead of \(s_0\).
7. Last paragraph. The paper, and which result passed which check. "Slightly weaker form of Theorem 1" means: the audited statement did not specify the size of \(s_0\) and had (b) for some \(k\) only; the blind reconstruction has (b) for every \(k\), but needs \(\|\theta_2-\theta_1-1/2\|\le c\min(1,\zeta_*)^{3/2}\).

Unchanged: label, Theorem 2, "What stays open".

## 2. P413

File: `problems/p413-localization-excluded-energies-inside-non-intera/problem.tex`

```latex
\section{Our progress}
\textbf{Label: partial progress, verified (passed hostile audit and blind reconstruction).}

This is a partial result, for dynamical localization and for special phases only.

\emph{Setting.} As in the paper of Bourgain and Kachkovskiy, let
\[H(\theta_1,\theta_2)=\Delta+\lambda\big(v(n_1\omega+\theta_1)+v(n_2\omega+\theta_2)\big)+U(n_1,n_2)\qquad\text{on }\ell^2(\Z^2).\] Let \(v\) be continuous and 1-periodic with \(v(\theta+1/2)=-v(\theta)\), for example \(v=\cos2\pi\theta\). Let \(U(n_1,n_2)=f(n_1-n_2)\) with \(f\) bounded, and let \(\theta_2=\theta_1+1/2\).

\emph{Theorem.} If \(f(0)\) lies outside a countable set that depends on \(\theta_1,\omega,\lambda\) and on the values \(f(n)\), \(n\ne0\), then dynamical localization fails in every energy window around the excluded energy \(E=f(0)\): for every \(k\) the moments of order \(p>1\) of the wave packet that starts at \(n_1=n_2=k\), restricted to the window, are unbounded in time. For \(v=\cos2\pi\theta\), irrational \(\omega\), \(\lambda>6\) and \(|f(0)|<2\lambda-12\) this energy lies inside the non-interacting spectrum.

So a version of Theorem 2.3 of Bourgain and Kachkovskiy for \emph{dynamical} localization that covers every pair of phases has to exclude the energies near \(f(0)\), with at most countably many exceptional values \(f(0)\). Theorem 2.3 itself is about Anderson localization in the spectral sense (pure point spectrum with exponentially decaying eigenfunctions), and nothing follows about it.

\emph{Credit.} The proof uses the conservation law for \(\sum_n(-1)^n\psi(n,n)\), which is known in physics (\(\eta\)-pairing). See the sheet of problem P412 for the idea of the proof and the sources. W.~De Roeck, A.~Hannani, A.~Lerose and N.~Vandenbosch (arXiv:2602.23352v2, 15~December 2026, Theorem 2.3) use the same kind of argument for two interacting particles in a linear potential: the moments of order \(p>1\) are unbounded, although the spectrum is pure point. That energies \(|f(0)|<2\lambda-12\) are in the non-interacting spectrum follows from the measure of the spectrum of the almost Mathieu operator (S.~Jitomirskaya, I.~Krasovsky, Math. Res. Lett. 9 (2002) 413--421).

\emph{What stays open.} The type of the spectrum at the excluded energies inside the non-interacting spectrum, for every pair of phases; everything for almost every pair of phases; and potentials that only have the symmetry \(v(\theta_s+\theta)=-v(\theta_s-\theta)\).

{\sloppy The proof is written up in the paper ``Interaction-induced delocalization for two quasi-periodic particles in almost opposite potentials'' (16 pages, 2026, \texttt{papers/}\allowbreak\texttt{p412-two-}\allowbreak\texttt{interacting-}\allowbreak\texttt{quasiperiodic-}\allowbreak\texttt{particles.pdf} in the repository), Theorem 5 and Remark 7. The paper was generated by an AI system (Grok Bot using Grok Build). It was checked by another AI agent, who found no gap. It is not refereed, and no human has checked it.\par}
```

Changes against the present sheet:

1. Setting. "The paper of Bourgain and Kachkovskiy", as for P412.
2. Credit. New sentence on De Roeck, Hannani, Lerose and Vandenbosch.
3. Last paragraph. The paper, Theorem 5 and Remark 7.

Unchanged: label, theorem, the paragraph after it, "What stays open".
