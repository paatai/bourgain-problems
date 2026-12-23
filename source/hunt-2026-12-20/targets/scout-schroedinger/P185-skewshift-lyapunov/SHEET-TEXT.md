# P185: texts for the sheet, the status file and the README

Written 22 December 2026, sixth version. New at the first place: the result on energies inside (-2,2) (paper `papers/p185-lyapunov-exponent-skew-shift-bulk.tex`, Theorem 1 and Corollary 2; its Theorem 3 is the remark on means). The result near the ends of the spectrum (paper `papers/p185-lyapunov-exponent-skew-shift-edges.tex`, Theorem 1 and Corollary 2) is now the second one; its text is shortened, its statements are unchanged. The sheet stays OPEN; label of a half disk (list `partial`). Label of all results in this file: "partial result, audited, not independently reconstructed". Status of Theorem 1: a first version (constant \(A_0\) not computed) was valid in two hostile audits (`AUDIT-4-bulk-A.md`, `AUDIT-4-bulk-B.md`). Auditor A found a version with explicit constants (\(A\ge70\), error \(63A^{-2}\)), which was valid in a third audit (`AUDIT-5-explicit.md`). The sharper version that is used here (\(A\ge30\), error \(34A^{-5/2}\)) was valid in a fourth audit (`AUDIT-6-sharper.md`, valid with minor fixes; the fixes are in the paper). Another auditor read the whole paper (`AUDIT-PAPER-BULK.md`, valid with minor fixes; the fixes are in the paper). Theorem 3 of that paper (here the remark on means): one hostile audit (`AUDIT-3-average.md`). Theorem 3 of the text below is Corollary 2 of the paper `papers/p185-lyapunov-exponent-skew-shift-almost-every-frequency.pdf` (with the tex file of the same name): two hostile audits of a longer version of the proof (`AUDIT-7-uniform.md`, `AUDIT-8-uniform-second.md`); label: "partial result, two hostile audits, not independently reconstructed".

## 1. "Our progress" for problems/p185-skew-shift-positive-lyapunov-exponent-localizati/problem.tex

```latex
\section{Our progress}
\textbf{Partial progress (audited, not independently reconstructed).} We have three results on positivity, all of them only for special couplings.
\begin{itemize}
\item \emph{Inside \((-2,2)\).} Near every fraction \(p/q\) and for couplings \(\lambda=A\sqrt{q|\alpha-p/q|}\) with \(30\le A\le A_1\) the Lyapunov exponent is positive, and close to its value for a random potential, at every energy in \([-2,2]\) outside of small explicit intervals around the points \(2\cos\frac{\pi m}{2q}\). Here \(A_1\) is arbitrary, but \(\alpha\) has to be extremely close to \(p/q\), depending on \(q\), \(A_1\) and the size of these intervals.
\item \emph{Near the ends of the spectrum.} For almost every frequency \(\alpha\) there are arbitrarily small couplings for which the exponent is positive at every energy with \(|E|\ge2+\omega\), where \(\omega>0\) depends on \(\alpha\) and \(\lambda\), and a small non-empty part of the spectrum lies there.
\item \emph{Inside \((-2,2)\), for almost every frequency.} For almost every frequency \(\alpha\) there are special intervals of couplings that tend to \(0\) for which the exponent is positive, and close to its value for a random potential, at all energies in \([-2,2]\) outside of a finite union of intervals of small total length. The energies outside of this union carry most of the density of states.
\end{itemize}
All small couplings for a fixed frequency, frequencies all of whose partial quotients are small (such as the golden mean), the excluded energies (such as \(E=0\) and the energies in \([-2,2]\) near \(\pm2\)) and localization stay open. The question stays open.

\emph{Setting.} For \((x,y)\in\T^2\) let
\[
(H\psi)(n)=\psi(n+1)+\psi(n-1)+\lambda\cos\Big(2\pi\big(y+nx+\tfrac{n(n-1)}2\alpha\big)\Big)\psi(n)\qquad\text{on }\ell^2(\Z),
\]
and let \(L(E)\) be the Lyapunov exponent, averaged over \((x,y)\). For irrational \(\alpha\) the spectrum does not depend on \((x,y)\). For \(|E|<2\) let \(L_*(E)=\frac{\lambda^2}{4(4-E^2)}\). For \(E\ne0\) this is the leading term, for small \(\lambda\), of the exponent for a random potential with the same variance (Figotin and Pastur).

\emph{Theorem 1 (energies inside \((-2,2)\)).} Let \(q\ge1\), \(0<\rho\le\frac14\) and \(A_1\ge30\). There is an \(\varepsilon_0>0\), which depends only on \(q,\rho,A_1\), with the following property. Let \(p/q\) be a reduced fraction, \(0<\varepsilon=|\alpha-p/q|\le\varepsilon_0\), \(\lambda=A\sqrt{q\varepsilon}\) with \(30\le A\le A_1\), and \(E=2\cos\kappa\), where \(2q\kappa/\pi\) has distance at least \(\rho\) to the integers. Then
\[
\Big|\frac{L(E)}{L_*(E)}-1\Big|\le\frac{34}{A^{5/2}},\qquad\text{in particular}\quad L(E)\ge\frac{\lambda^2}{17}.
\]
The number \(\varepsilon_0\) is not computed, and the proof gives only an extremely small value. The excluded energies form \(2q+1\) intervals of total length at most \(4\pi\rho\).

\emph{Consequences.}
\begin{itemize}
\item (\(q=1\)) For every \(0<\lambda\le\lambda_0(\rho,A_1)\) and every \(\alpha\in[\lambda^2/A_1^2,\lambda^2/900]\) we have \(L(E)\ge\lambda^2/17\) for all \(E\) with \(2\sin\frac{\pi\rho}2\le|E|\le2\cos\frac{\pi\rho}2\).
\item For irrational \(\alpha\) as in the theorem and almost every \((x,y)\) the absolutely continuous parts of the spectral measures give no mass to the energies of the theorem (theorem of Ishii and Pastur).
\item There is a dense \(G_\delta\) set of irrational \(\alpha\) with the following property. For every \(\delta>0\) there are arbitrarily small \(\lambda_1>0\) such that for all \(\lambda\in[\lambda_1,2\lambda_1]\) we have \(|L(E)/L_*(E)-1|\le\delta\) for all \(E\in[-2,2]\) outside of finitely many intervals of total length at most \(\delta\), and the other energies carry at least the part \(1-\delta\) of the density of states. The set of frequencies that we construct has measure 0.
\end{itemize}

\emph{Idea of the proof.} Near \(p/q\) the potential is a sum of \(q\) waves with slowly moving frequencies. In each cell of length \(\ell=\frac1{q\varepsilon}\) two of them satisfy a Bragg condition. There the equation is close to the hyperbolic system of Landau and Zener, and each passage gives a matrix of norm about \(\exp(\frac{\lambda^2\ell}{32\sin^2\kappa})\). The gains of many cells multiply only if the directions of these matrices fit. For real phases this can fail. If the phase \(y\) gets a small imaginary part, it is true: by a symmetry of Gauss sums the gain is the same explicit function in all cells, and one can choose the imaginary part such that this function is not too small. The exponent is a convex and even function of the imaginary part, and so the result carries over to real \(y\).

\emph{Credit.} The value \(L_*\) is not new. For this potential it was predicted by M.~Griniasty and S.~Fishman (Phys. Rev. Lett. 60 (1988), 1334--1337), and D.~J.~Thouless (Phys. Rev. Lett. 61 (1988), 2141--2143) explained it by local regions in which a Bragg condition holds. New, as far as we know, is the proof, in a special range of parameters.

\emph{Theorem 2 (energies near the ends of the spectrum).} Let \(\mu_1>0\), \(0<k_0<k_1\) and \(\delta>0\). There is an \(\eta_0>0\), which depends only on these numbers, with the following property. Let \(p/q\) be a reduced fraction, \(0<\varepsilon=|\alpha-p/q|\le\eta_0/q^2\), \(\lambda=\pi\mu\sqrt q\,\varepsilon\) with \(0\le\mu\le\mu_1\), and \(|E|=2+\pi\varepsilon k^2\) with \(k_0\le k\le k_1\). Then
\[
(k-\delta)\sqrt{\pi\varepsilon}\le L(E)\le(k+\delta)\sqrt{\pi\varepsilon}.
\]
There is no exceptional set of energies. If \(1\le\mu\le2\), then a part of the spectrum lies at these energies: there is an absolute constant \(k_*>0\) such that for small \(q^2\varepsilon\) the spectrum meets \((-\infty,-2-\omega)\) and \((2+\omega,\infty)\) with \(\omega=\pi\varepsilon k_*^2\), and \(L(E)>0\) for all \(|E|\ge2+\omega\).

\emph{Consequences.} Let \(\Lambda^+(\alpha)\) be the set of all \(\lambda>0\) for which there is such an \(\omega>0\): the spectrum meets \((-\infty,-2-\omega)\) and \((2+\omega,\infty)\), and \(L(E)>0\) for all \(|E|\ge2+\omega\).
\begin{itemize}
\item For almost every \(\alpha\), and for every irrational \(\alpha\) with unbounded partial quotients, \(\Lambda^+(\alpha)\) contains a sequence of intervals that converges to \(0\). For almost every \(\alpha\) it has positive lower logarithmic density at \(0\).
\item There are absolute constants \(c',\lambda_0>0\) such that for every fixed \(\lambda\in(0,\lambda_0]\) the set of all \(\alpha\in(0,1)\) with \(\lambda\in\Lambda^+(\alpha)\) has measure at least \(c'\).
\item For \(\lambda\in\Lambda^+(\alpha)\) and almost every \((x,y)\) the operator has no absolutely continuous spectrum outside of \([-2-\omega,2+\omega]\).
\end{itemize}
The proof also uses a complex phase \(y\). For suitable small \(\operatorname{Im}y\) the operators \(-\frac{d^2}{ds^2}+\mu\cos(s^2+\varphi+i\tau)\) on \(L^2(\R)\), which appear as limits near the resonances, do not have the eigenvalue \(-k^2\), and then the Green's function decays with the rate of the theorem. The part of the spectrum at these energies is small, and the couplings are much smaller than in Theorem~1 (of order \(\sqrt q\,\varepsilon\) and not \(\sqrt{q\varepsilon}\)).

\emph{Theorem 3 (inside \((-2,2)\), almost every frequency; partial result, two hostile audits, not independently reconstructed).} For almost every \(\alpha\) and every \(\mu\in(0,\frac12)\) there are intervals of couplings \([\lambda_k,\lambda_k/\mu]\) with \(\lambda_k\to0\), whose union has positive lower logarithmic density at \(0\), such that for all \(\lambda\) in these intervals
\[
(1-\mu)L_*(E)\le L(E)\le(1+\mu)L_*(E)
\]
at all energies of \([-2,2]\) outside of a finite union of intervals of total length at most \(\mu\), which depends on \(k\), and the energies outside of this union carry at least the part \(1-\mu\) of the density of states. These couplings are special: they have the size \(q_{k+1}^{-1/2}\), up to factors that depend on \(\mu\), where \(p_k/q_k\) runs through certain convergents of \(\alpha\) for which the next partial quotient \(a_{k+1}\) is larger than a constant that depends on \(\mu\), is not computed and is extremely large.

\emph{Idea of the proof.} One proves a version of Theorem~1 in which the condition is \(q^2|\alpha-\frac pq|\le\eta_0\) and \(\eta_0\) does not depend on \(q\), for fractions \(p/q\) from an explicit class. Its error is larger, \(C_0\frac{\log A}A\) for \(A\ge A_0\), with absolute constants that are not computed. In the proof \(q\) sites are one step. Bounds for incomplete quadratic Weyl sums without a loss of \(\log q\), a discrete sewing lemma and an identity for Gauss sums show that these steps behave as in the case \(q=1\), up to one constant phase and small errors. Almost every \(\alpha\) has infinitely many convergents to which this version applies.

\emph{What was known.} For small \(\lambda\) there are theorems of Bourgain for frequencies near \(0\) that are chosen after \(\lambda\), with exceptional sets of energies (see the list of evidence: Lecture Notes in Math. 1745 (2000), 37--66, and J. Anal. Math. 87 (2002), 37--75). H.~Kr\"uger has a quantitative version of the first one (preprint 2010, not published). If the frequency is also Diophantine, then his exceptional set is a finite union of intervals, which are not explicit, and he remarks that he cannot ensure that there is spectrum outside of them. C.~Wang (2026) extended the second one to other potentials: for every \(\lambda>0\) and special small frequencies this paper proves positivity near the upper end of the spectrum, outside of a small set of energies, and localization in a part of this region. There is also a theorem of H.~Kr\"uger (Discrete Contin. Dyn. Syst., Supplement 2011, 874--880) for frequencies near \(2a/p\), \(p\) prime, and couplings that are small depending on \(p\), in short intervals around the points \(2\cos\frac{\pi l}p\), also outside of a small set of energies. So positivity at most energies, and also outside of finitely many intervals of energies, was known for special small frequencies. As far as we know, new are: the predicted value of the exponent, up to a small relative error, at every energy in \([-2,2]\) outside of \(2q+1\) explicit intervals, for \(\alpha-\frac pq\) of the order \(\lambda^2/q\) (Theorem~1); the predicted value outside of finitely many intervals of small total length, for almost every frequency and special intervals of couplings that tend to \(0\) (Theorem~3); and positivity without exceptional energies on a non-empty part of the spectrum for almost every frequency and arbitrarily small couplings (Theorem~2).

\emph{Relation to P192.} For almost every \(\alpha\) and every \(N\) there are arbitrarily small \(\lambda\) for which the spectrum has at least \(N\) gaps near \(-2\) and \(L(E)>0\) at the same energies. So the failure of the interval property (P192) is not a sign of a failure of positivity.

\emph{Remark: the mean over energies (passed one hostile audit; not reconstructed independently).} For almost every frequency \(\alpha\) and every \(\delta\in(0,1)\) there are \(C,\lambda_0>0\), depending on \(\alpha\) and \(\delta\), such that the following holds for all \(0<\lambda\le\lambda_0\). For every interval \(I\subset[-2+\delta,2-\delta]\) of length at least \(\lambda^2\log^{15}\frac1\lambda\) the mean of \(L\) over \(I\) differs from the mean \(m_I\) of \(L_*\) over \(I\) by at most \(C\log^{-1/2}(\frac1\lambda)\,m_I\). Moreover \(L(E)\le C\lambda^2\log^4\frac1\lambda\) for every \(E\in[-2+\delta,2-\delta]\). This does not show that \(L>0\) at any point of the spectrum: as far as this result says, the energies with \(L(E)>0\) could all lie in gaps. It only follows that \(L>0\) on a part of the spectrum in \(I\) of positive measure, or that the gaps fill at least the part \(1/(C\log^4\frac1\lambda)\) of \(I\). For \(\alpha=0\) the mean over a fixed interval has the same limit behavior, although there, for almost every fixed \(x\), the exponent vanishes on the whole spectrum.

\emph{A remark on uniformity (verified: hostile audit and blind reconstruction).} The following older result of this project shows that no positive lower bound can depend on \(\lambda\) alone. Let \(L_\omega(\lambda)\) be the exponent at \(E=0\) for the potential \(2\lambda\cos2\pi(\frac{n(n-1)}2\omega+ny+x)\).

\emph{Theorem.}
\begin{enumerate}
\item If \(\omega=p/q\) in lowest terms with \(q\) odd and \(|\lambda|<0.33/q\), or if \(\omega=0\) and \(|\lambda|\le1\), then \(L_\omega(\lambda)=0\).
\item For these \(p/q\) and \(\lambda\) one has \(L_\omega(\lambda)\to0\) as \(\omega\to p/q\). In particular \(L_\omega(\lambda)\to0\) as \(\omega\to0\) for every \(0<\lambda\le1\).
\item For every function \(F:(0,1)\to(0,\infty)\) there is a dense \(G_\delta\) set of irrational \(\omega\) with
\[
\liminf_{\lambda\to0+}\frac{L_\omega(\lambda)}{F(\lambda)}=0 .
\]
\end{enumerate}

\emph{What follows.} For \(E=0\) and fixed \(0<\lambda\le1\) there is no positive lower bound for the exponent that depends on \(\lambda\) alone, not even if only Diophantine \(\omega\) are admitted. A law \(L_\omega(\lambda)\sim c\lambda^2\) as \(\lambda\to0\) cannot hold for every irrational \(\omega\).

\emph{Idea of the proof.} The potential changes its sign under \(x\mapsto x+\frac12\). For odd \(q\) this symmetry excludes a continuous invariant direction, so the cocycle of the \(q\)-step map is not uniformly hyperbolic, and by A.~Avila's global theory (Acta Math. 215 (2015), 1--54) a positive exponent would have to grow with slope at least \(2\pi/q\) in the imaginary direction, which is impossible for small \(\lambda\). This gives (1). Parts (2) and (3) follow from the upper semicontinuity of the exponent and from Baire's theorem. The blind reconstruction gave a second proof of (1), which does not use Avila's theorems.

\emph{Credit.} For the cosine, (1) is close to known results: R.~Han and W.~Schlag (Adv. Math. 490 (2026), 110832, arXiv:2309.03423, Theorem~1.7) prove it for \(q\ge3\), almost every \(y\) and \(|\lambda|<\lambda_0(p/q)\), and for \(\omega=0\) it follows from J.~Bourgain and S.~Jitomirskaya (J. Stat. Phys. 108 (2002), 1203--1218, Corollary~2). We found no statement of (2) and (3) in the literature, but they need only a few lines more.

\emph{What stays open.} All small couplings for a fixed frequency: Theorem~3 gives only special intervals of couplings. Frequencies all of whose partial quotients are small, such as the golden mean: for them we have no lower bound for the exponent at single energies in \((-2,2)\) and small couplings. The excluded energies, in particular \(E=0\) and \(E=\pm2\). Localization at small coupling, also at the energies where \(L>0\) is proved.

{\sloppy The proofs are written up in three papers of 2026 in the repository: ``The Lyapunov exponent of the skew-shift Schr\"odinger operator at small coupling: energies inside \((-2,2)\)'' (\texttt{papers/}\allowbreak\texttt{p185-lyapunov-}\allowbreak\texttt{exponent-}\allowbreak\texttt{skew-shift-}\allowbreak\texttt{bulk.pdf}; Theorem~1 and the remark on means), ``Positive Lyapunov exponents near the edges of the spectrum of the skew-shift Schr\"odinger operator at small coupling'' (\texttt{papers/}\allowbreak\texttt{p185-lyapunov-}\allowbreak\texttt{exponent-}\allowbreak\texttt{skew-shift-}\allowbreak\texttt{edges.pdf}; Theorem~2) and ``The Lyapunov exponent of the skew-shift Schr\"odinger operator at small coupling: almost every frequency'' (\texttt{papers/}\allowbreak\texttt{p185-lyapunov-}\allowbreak\texttt{exponent-}\allowbreak\texttt{skew-shift-}\allowbreak\texttt{almost-}\allowbreak\texttt{every-}\allowbreak\texttt{frequency.pdf}; Theorem~3). They were generated by an AI system (Grok Bot using Grok Build). Other AI agents checked them in hostile audits. The proof of Theorem~1 with explicit constants uses a formula that was found by one of these agents, and it was checked by another one. One attempt of an independent reconstruction of Theorem~2 was stopped by the platform before it gave a result, and it was not repeated; for Theorems~1 and~3 there was no such attempt. The papers are not refereed, and no human has checked them.\par}
```

## 2. Changes in the list of evidence of the sheet

The three changes of the third version (C. Wang, H. Krüger 2011, H. Krüger 2010) are already in the sheet. New:

1. Item on H. Krüger, preprint of April 2010: add at the end "In the proof \(\alpha_0(\lambda)\) is of order \(\lambda^4\), and with an improvement that is mentioned there of order \(\lambda^2/\log^2\lambda\). If \(\alpha\) is also Diophantine, then the exceptional set can be chosen as a finite union of intervals (Theorem~1.2, proved in Section~5, which was also read); he remarks that he cannot ensure that there is spectrum outside of it."
2. New item, before the last one: "Added on 22 December 2026, prediction in physics. M.~Griniasty, S.~Fishman, ``Localization by pseudorandom potentials in one dimension'', Phys. Rev. Lett. 60 (1988), 1334--1337 (read in a machine-made text): for small \(\lambda\), generic \(\alpha\) and the potentials \(\lambda\cos(\pi\alpha|n|^\nu)\), \(\nu\ge2\), perturbation theory and computations suggest that all states are localized, with the localization length of the random model. D.~J.~Thouless, ``Localization by a potential with slowly varying period'', Phys. Rev. Lett. 61 (1988), 2141--2143 (only the abstract was read), explains this away from \(E=0\) by local regions in which a Bragg condition is satisfied."
3. Last item ("The conjecture that L(E) > 0 for all coupling ... is open"): no change.

## 3. Status file (problems.yaml), proposal for the text on our progress

"partial progress (passed hostile audits, not reconstructed independently), only for special couplings: (1) for frequencies alpha near a fraction p/q (depending on q) and couplings lambda = A sqrt(q|alpha-p/q|), 30 <= A <= A_1, the Lyapunov exponent is positive and close to lambda^2/(4(4-E^2)) at every energy in [-2,2] outside of small explicit intervals around the points 2cos(pi m/2q); (2) for almost every frequency there are arbitrarily small couplings for which it is positive at all energies |E| >= 2 + omega, where a small non-empty part of the spectrum lies; (3) for almost every frequency there are special intervals of couplings that tend to 0 for which the exponent is positive and close to lambda^2/(4(4-E^2)) at all energies in [-2,2] outside of a finite union of intervals of small total length, and the energies outside of this union carry most of the density of states. No lower bound for the exponent at single energies inside (-2,2) for all small couplings with a fixed frequency, none at small couplings for frequencies all of whose partial quotients are small (such as the golden mean), none at E = 0, no result on localization. Also (verified earlier): at E = 0 no positive lower bound can depend on lambda alone. The question stays open."

## 4. README, line for the half disk

"P185, skew-shift: positive Lyapunov exponent for special small couplings: for almost every frequency there are arbitrarily small couplings for which it is positive at all energies in [-2,2] outside of finitely many intervals of small total length, and others for which it is positive near the two ends of the spectrum; all small couplings for a fixed frequency, frequencies such as the golden mean, the excluded energies and localization stay open (partial progress, audited, not independently reconstructed)."

## 5. Sentences that should not be used

- "The Lyapunov exponent is positive for small coupling" without the relation between \(\lambda\) and \(\alpha\). "P185 is solved."
- "For almost every frequency" for energies inside \((-2,2)\) is allowed only for Theorem 3, and only with its two limits: special intervals of couplings that tend to 0 (not all small couplings), and only the energies outside of a finite union of intervals, which changes with the coupling. Not: "for every frequency", "for typical couplings", "with \(A\ge30\)" or another explicit constant for Theorem 3, a value of the bound for \(a_{k+1}\). The set of frequencies in the third consequence of Theorem 1 is a dense \(G_\delta\) set of measure 0.
- "At all energies" without the excluded intervals. "Positivity at most energies" as the new point (this was known for small \(\alpha\), depending on \(\lambda\)).
- "A new formula for the Lyapunov exponent", "first derivation of the value". The value was predicted in 1988.
- An explicit \(\varepsilon_0\), or "proved for \(\varepsilon=10^{-7}\)". The computations in the paper are not part of the proof.
- "First proof of positivity at small coupling." Bourgain has earlier theorems for small frequencies and most energies.
- For the remark on means: "positive for almost every frequency and all small couplings" without the sentence on gaps; "positive on most (or on a positive part) of the spectrum"; "the Figotin--Pastur formula holds" without "in the mean over the energy"; "evidence for the conjecture"; "verified", "confirmed".
- "Localization" in any form; the second consequence of Theorem 1 only excludes absolutely continuous spectrum.
- "Reconstructed independently" or "blind reconstruction" for Theorems 1, 2, 3 or the remark on means. (The older remark on uniformity was reconstructed independently.)
- "The exponent is of order \(\lambda^2\)" near the ends of the spectrum. At the energies of Theorem 2 it is \((k+o(1))\sqrt{\pi\varepsilon}\), which is of order \(\sqrt{\lambda}\,q^{-1/4}\).
