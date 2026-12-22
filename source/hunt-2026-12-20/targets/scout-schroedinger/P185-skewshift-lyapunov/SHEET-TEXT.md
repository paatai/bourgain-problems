# P185: texts for the sheet, the status file and the README

Written 22 December 2026, third version, after the audit (`AUDIT-2-edges.md`: valid with minor fixes; its changes S1 to S6 and its public sentences are entered). Statements: `CONSTRUCTOR-2-edges.md` (Theorem A, Corollary B) and the paper `papers/p185-lyapunov-exponent-skew-shift-edges.tex` (Theorem 1, Corollary 2). The sheet stays OPEN; label of a half disk (list `partial`). There is only one version, "audit only": one attempt of an independent reconstruction of Theorem 1 was stopped by the platform before it gave a result, and it was not repeated. The older remark on uniformity (Theorem of the present sheet) stays; it is moved to the end.

## 1. "Our progress" for problems/p185-skew-shift-positive-lyapunov-exponent-localizati/problem.tex

```latex
\section{Our progress}
\textbf{Partial progress (audited, not independently reconstructed).} For almost every frequency \(\alpha\) there are arbitrarily small couplings \(\lambda>0\) for which the Lyapunov exponent is positive at every energy with \(|E|\ge2+\omega\), where \(\omega>0\) depends on \(\alpha\) and \(\lambda\), and a non-empty part of the spectrum lies at these energies. This result says nothing about energies with \(|E|<2+\omega\), where the bulk of the spectrum lies, nothing about the other small couplings at the same \(\alpha\), and nothing about localization. The question stays open.

The part of the spectrum with \(|E|\ge2+\omega\) consists of all points of the spectrum outside of an interval that is slightly longer than \([-2,2]\). It is small. We prove nothing for energies inside of this interval, which contains the bulk of the spectrum, nothing for all small couplings with a fixed frequency, and nothing on localization.

\emph{Setting.} For \((x,y)\in\T^2\) let
\[
(H\psi)(n)=\psi(n+1)+\psi(n-1)+\lambda\cos\Big(2\pi\big(y+nx+\tfrac{n(n-1)}2\alpha\big)\Big)\psi(n)\qquad\text{on }\ell^2(\Z),
\]
and let \(L(E)\) be the Lyapunov exponent, averaged over \((x,y)\). For irrational \(\alpha\) the spectrum does not depend on \((x,y)\).

\emph{Theorem 1.} Let \(\mu_1>0\), \(0<k_0<k_1\) and \(\delta>0\). There is an \(\eta_0>0\), which depends only on these numbers, with the following property. Let \(p/q\) be a reduced fraction, \(0<\varepsilon=|\alpha-p/q|\le\eta_0/q^2\), \(\lambda=\pi\mu\sqrt q\,\varepsilon\) with \(0\le\mu\le\mu_1\), and \(|E|=2+\pi\varepsilon k^2\) with \(k_0\le k\le k_1\). Then
\[
(k-\delta)\sqrt{\pi\varepsilon}\le L(E)\le(k+\delta)\sqrt{\pi\varepsilon}.
\]

There is no exceptional set of energies. If \(1\le\mu\le2\), then a part of the spectrum lies at these energies: there is an absolute constant \(k_*>0\) such that for small \(q^2\varepsilon\) the spectrum meets \((-\infty,-2-\omega)\) and \((2+\omega,\infty)\) with \(\omega=\pi\varepsilon k_*^2\), and \(L(E)>0\) for all \(|E|\ge2+\omega\).

\emph{Consequences.} Let \(\Lambda^+(\alpha)\) be the set of all \(\lambda>0\) for which there is such an \(\omega>0\): the spectrum meets \((-\infty,-2-\omega)\) and \((2+\omega,\infty)\), and \(L(E)>0\) for all \(|E|\ge2+\omega\).
\begin{itemize}
\item For almost every \(\alpha\), and for every irrational \(\alpha\) with unbounded partial quotients, \(\Lambda^+(\alpha)\) contains a sequence of intervals that converges to \(0\). For almost every \(\alpha\) it has positive lower logarithmic density at \(0\).
\item There are absolute constants \(c',\lambda_0>0\) such that for every fixed \(\lambda\in(0,\lambda_0]\) the set of all \(\alpha\in(0,1)\) with \(\lambda\in\Lambda^+(\alpha)\) has measure at least \(c'\).
\item For \(\lambda\in\Lambda^+(\alpha)\) and almost every \((x,y)\) the operator has no absolutely continuous spectrum outside of \([-2-\omega,2+\omega]\) (theorem of Ishii and Pastur).
\end{itemize}

\emph{Idea of the proof.} The phase \(y\) is made complex. The exponent is a convex function of \(\operatorname{Im}y\). By summation by parts with Gauss sums it has the upper bound of the theorem for \(|\operatorname{Im}y|\le\frac1{2\pi}\). For a lower bound at a suitable small \(\operatorname{Im}y=\frac{\tau}{2\pi}>0\) one compares \(H\) with the operators \(-\frac{d^2}{ds^2}+\mu\cos(s^2+\varphi+i\tau)\) on \(L^2(\R)\), \(\varphi\in\R\). The set of all complex phases for which such an operator has the eigenvalue \(-k^2\) is discrete, and this is the place where the quadratic phase is used. So for suitable \(\tau\) none of these operators has the eigenvalue \(-k^2\). Then \(H-E\) with the complex phase is invertible, and its Green's function decays with the rate of the theorem. By convexity the lower bound carries over to real \(y\).

\emph{What was known.} For small \(\lambda\) there are theorems of Bourgain for frequencies near \(0\) that are chosen after \(\lambda\), with exceptional sets of energies (see the list of evidence: Lecture Notes in Math. 1745 (2000), 37--66, and J. Anal. Math. 87 (2002), 37--75). H.~Kr\"uger has a quantitative version of the first one (preprint 2010, not published), and C.~Wang (2026) extended the second one to other potentials: for every \(\lambda>0\) and special small frequencies this paper proves positivity near the upper end of the spectrum, outside of a small set of energies, and localization in a part of this region. There is also a theorem of H.~Kr\"uger (Discrete Contin. Dyn. Syst., Supplement 2011, 874--880) for frequencies near \(2a/p\), \(p\) prime, and couplings that are small depending on \(p\), also outside of a small set of energies. For the frequencies in the first of these theorems most energies in \([-2,2]\) are covered; this is more than our result gives there. As far as we know, positivity without exceptional energies on a non-empty part of the spectrum, for almost every frequency and arbitrarily small couplings, is new.

\emph{Relation to P192.} For almost every \(\alpha\) and every \(N\) there are arbitrarily small \(\lambda\) for which the spectrum has at least \(N\) gaps near \(-2\) and \(L(E)>0\) at the same energies. So the failure of the interval property (P192) is not a sign of a failure of positivity.

\emph{A remark on uniformity (verified: hostile audit and blind reconstruction).} The following older result of this project shows that no positive lower bound can depend on \(\lambda\) alone. Let \(L_\omega(\lambda)\) be the exponent at \(E=0\) for the potential \(2\lambda\cos2\pi(\frac{n(n-1)}2\omega+ny+x)\).
% keep here from the present text: the enumerated Theorem (1)-(3), "What follows", "Idea of the proof", "Credit",
% and delete there the sentence "It is not progress towards positivity".

\emph{Known before, in short.} For small \(\lambda\), positivity at most energies for small frequencies that depend on \(\lambda\) (J.~Bourgain 2000, 2002; H.~Kr\"uger 2010, unpublished), and for every \(\lambda>0\) and special small frequencies positivity near the upper edge of the spectrum outside of a small set of energies, with localization in a part of this region (C.~Wang 2026, after J.~Bourgain 2002).

\emph{What stays open.} The energies with \(|E|<2+\omega\), in particular all of \([-2,2]\); all small couplings for a fixed frequency; frequencies all of whose partial quotients are small, such as the golden mean; localization at small coupling, also at the energies where \(L>0\) is proved.

{\sloppy The proof is written up in the paper ``Positive Lyapunov exponents near the edges of the spectrum of the skew-shift Schr\"odinger operator at small coupling'' (2026, \texttt{papers/}\allowbreak\texttt{p185-lyapunov-}\allowbreak\texttt{exponent-}\allowbreak\texttt{skew-shift-}\allowbreak\texttt{edges.pdf} in the repository). It was generated by an AI system (Grok Bot using Grok Build). Another AI agent checked it in a hostile audit. One attempt of an independent reconstruction was stopped by the platform before it gave a result, and it was not repeated. The paper is not refereed, and no human has checked it.\par}
```

## 2. Changes in the list of evidence of the sheet

1. Item on C. Wang (Commun. Math. Res., online 27 November 2026, doi:10.4208/cmr.2026-0041). I have now read the paper (open access, Sections 1, 2.1 and 3.1 and the statement of Theorem 1.1), not only the abstract. Two additions are needed, because the present text does not mention the condition on the frequency. Old: "(refereed; only the abstract was read)". New: "(refereed; Sections 1 and 3.1 were read)". After "For every \(\lambda>0\)" insert: "and for a set of frequencies of positive measure (in the proof it is contained in an interval \([N_0^{-3},2N_0^{-3}]\) with a large \(N_0\))". Add at the end: "According to Section~1 of that paper the case of the cosine is due to Bourgain (J. Anal. Math. 87 (2002), 37--75)."
2. New item: "H.~Kr\"uger, `Asymptotic of gaps at small coupling and applications to the skew-shift Schr\"odinger operator', Discrete Contin. Dyn. Syst., Supplement 2011, 874--880 (Sections 1 to 3 read): for a prime \(p\), a small \(\lambda\) that depends on \(p\), and \(\omega\to2a/p\), the measure of the energies with \(L(E)=0\) tends to \(0\) in intervals of length of order \(\lambda/\sqrt p\) around \(2\cos(\pi l/p)\)."
3. New item: "H.~Kr\"uger, `On positive Lyapunov exponent for the skew-shift potential', preprint, April 2010, not published (Introduction and Section 3 read), Theorem 1.1: for small \(\lambda\) and all irrational \(0<\alpha<\alpha_0(\lambda)\) one has \(L(E)\ge\gamma_0\lambda^2\) for the potential \(2\lambda\cos(2\pi\alpha n^2)\) and all \(E\in[-2+\delta,-\delta]\cup[\delta,2-\delta]\) outside a set of measure at most \(\tau\)."
4. Last item ("The conjecture that L(E) > 0 for all coupling ... is open"): no change.

## 3. Status file (problems.yaml), proposal for the text on our progress

"partial progress (passed one hostile audit, not reconstructed independently): for almost every frequency there are arbitrarily small couplings for which the Lyapunov exponent is positive on a non-empty part of the spectrum, namely for all |E| >= 2 + omega with some omega > 0, without exceptional energies; nothing for energies with |E| < 2 + omega, which contain the bulk of the spectrum, nothing for all small couplings, nothing on localization. Also (verified earlier): at E = 0 no positive lower bound can depend on lambda alone. The question stays open."

## 4. README, line for the half disk

"P185, skew-shift: for almost every frequency there are couplings that tend to 0 for which the Lyapunov exponent is positive at all energies near the two ends of the spectrum; the bulk of the spectrum, all small couplings and localization stay open (partial progress, audited, not independently reconstructed)."

## 5. Sentences that should not be used

- "The Lyapunov exponent is positive for small coupling." It is proved only near the two ends of the spectrum and only for special couplings.
- "For most of the spectrum", "for all energies", "for all small couplings", "for Diophantine frequencies" without "almost every".
- "First proof of positivity at small coupling." Bourgain has earlier theorems for small frequencies and most energies.
- "Localization near the edges."
- "Reconstructed independently" or "blind reconstruction" for Theorem 1 or its consequences. (The older remark on uniformity was reconstructed independently.)
- "The exponent is of order \(\lambda^2\)." At these energies it is \((k+o(1))\sqrt{\pi\varepsilon}\), which is of order \(\sqrt{\lambda}\,q^{-1/4}\).
