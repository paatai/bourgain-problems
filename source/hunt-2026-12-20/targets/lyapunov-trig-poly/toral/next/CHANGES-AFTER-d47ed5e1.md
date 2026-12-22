# Combined P334 paper: all changes after the version d47ed5e1

Base: sha256 `d47ed5e166cf501c78d94f20809cabab39c35e1cf71fa5d6fc537800cac43f19` (required and recommended fixes of the comparison; `targets/lyapunov-trig-poly/AUDIT.md`, "Combined version").
Present version: sha256 `cd1e962990faf2608a4fc4aef2cf61473abcf6653ceacd69f3b66f1dd70f20f3`.

Every old wording occurs exactly once in the text to which it is applied. The changes are applied in this order. The audit of Theorem 3 is `targets/lyapunov-trig-poly/toral/AUDIT.md` (sha256 `939588fb24bce3033e9549f39fc2e257f62c1e0b4887576ea758863edca54eee`, with Section 12); `CHANGES.md` is in the same folder.

Where the changes come from, and who has read them:

- O1 to O4: optional corrections from the comparison of the combined version.
- F1, F2 and F4: corrections of the audit of Theorem 3. Its corrections F3 and F6 (R1 and R2 in `CHANGES.md`) were already in the base. F5 is optional and was not taken; the additional statement is contained in part (b) and in Corollary 4. The auditor has read F1, F2, F3, F4 and F6 in the version of 15:51 UTC (sha256 `814869788f52900a5f26750f95270ced0b292a7acd6d95fc6f90dd9c45ad44a8`) and found them right (Section 12).
- F4b, O5, O6: the sentence that the auditor asked for in Section 12, and his two proposals there, in his words. The one addition to his words is named at O6.
- T1, T2: the wording of the paper that was recorded before (sha256 `4f9c6702ccf932b73eda6fbbe92841039bbbdd18c4263a156e66a919be80eabd`), which the auditor of that paper has read.
- S, P: written by the worker who wrote the paper. No auditor has read them.

Compared with the version of 15:51 UTC, Theorems 1 and 2 are the only statements that have changed, and the only change in a proof is the one at O5.

## O1. Abstract

Source: comparison of the combined version (`targets/lyapunov-trig-poly/AUDIT.md`, C.6), optional, accepted.

Old:

    In the proofs, a zero of the exponent gives an invariant section of the projective cocycle.

New:

    In the proofs, a zero of the exponent gives an invariant section (or an invariant pair of sections) of the projective cocycle.

## O2. "Scope" and Section 1.5

Source: comparison of the combined version (`targets/lyapunov-trig-poly/AUDIT.md`, C.6), optional, accepted.

Old:

    The lower bounds are not explicit, and for $x\mapsto Kx$ they cannot be uniform in the degree of $f$.

New:

    The lower bounds are not explicit, and they cannot be uniform in the degree of $f$.

Old:

    so their exponents at the energy $E=0$ tend to $0$.

New:

    so their exponents at the energy $E=0$ tend to $0$. The same argument works in the model \eqref{eq:model2}, with $\vphi(x)=\cos2\pi x_1$.

## O3. Section 1.5, "Real-analytic functions"

Source: comparison of the combined version (`targets/lyapunov-trig-poly/AUDIT.md`, C.6), optional, accepted.

Old:

    So for real-analytic functions $f$ the statement of Theorem~\ref{thm:main} is false.

New:

    So for general real-analytic functions $f$ the statement of Theorem~\ref{thm:main} is false.

## O4. Section 1.7, plan of the paper

Source: comparison of the combined version (`targets/lyapunov-trig-poly/AUDIT.md`, C.6), optional, accepted.

Old:

    These three parts can be read independently of each other.

New:

    These three parts can be read independently of each other; only Remarks~\ref{rem:noanalogue} and~\ref{rem:border} compare them.

## F1. Section 14.1, after the definition of the quadratic form

Source: audit of Theorem 3 (`targets/lyapunov-trig-poly/toral/AUDIT.md`, Section 9, F1).

Old:

    The class $q(\nu)=[Q_\nu]\in\mathbb P^2(\R)$ depends measurably on $\nu$, and $q(g_*\nu)=[Q_\nu\circ g^{-1}]=\rho(g)q(\nu)$ for $g\in SL_2(\R)$, by \eqref{eq:bary}.

New:

    The class $q(\nu)=[Q_\nu]\in\mathbb P^2(\R)$ depends measurably on $\nu$. Indeed, the set of all pairs $(\nu,p)$ with $\nu(\{p\})\ge\frac12$ is closed. So the measures that have an atom of mass at least $\frac12$ form a closed set, and on this set the atoms of mass at least $\frac12$ depend measurably on $\nu$. On the open complement, in the disc model, $b(\nu)$ is the only zero $w$ of the integral $\int\frac{\zeta-w}{1-\bar w\zeta}\,d\nu(\zeta)$ (see \cite[Sections~2 and~5.1]{CS22}, arXiv version), which is continuous in $(\nu,w)$. So the graph of $b$ is closed there, and $b$ is measurable. Moreover $q(g_*\nu)=[Q_\nu\circ g^{-1}]=\rho(g)q(\nu)$ for $g\in SL_2(\R)$, by \eqref{eq:bary}.

## F2a. Section 12, Step 1 of the proof of Proposition 25

Source: audit of Theorem 3 (`targets/lyapunov-trig-poly/toral/AUDIT.md`, Section 9, F2).

Old:

    the linear forms that vanish on $\Phi(\C)$ form a proper subspace. So by Fubini's theorem

New:

    the linear forms that vanish on $\Phi(\C)$ form a proper subspace. The set of all pairs $(x,\psi)$ for which the linear form $\psi$ vanishes on $\Phi^s_x(\C)$ is measurable, because this means that $\psi(\Psi(x+rv^s))=0$ for a.e.\ $r\in\R$; the same is true for $\Phi^u_x$. So by Fubini's theorem

## F2b. Section 15, end of the proof of Lemma 29

Source: audit of Theorem 3 (`targets/lyapunov-trig-poly/toral/AUDIT.md`, Section 9, F2) (the auditor proposed to use the measurable majorant liminf_j area(Phi_{j,x}|D_R); it is used for the bound, and in addition the area itself is shown to be measurable, so that the statement of the lemma stays the same).

Old:

    by the identity theorem the maps for different $R$ agree. The bound for the area follows from Fatou's lemma.

New:

    by the identity theorem the maps for different $R$ agree. As in the proof of Lemma~\ref{lem:cross}, $x\mapsto\Phi_x$ is a measurable map to $\Hol(\C,\PC)$. The area of the restriction to $D_R$ is a continuous function on this space, so $\area(\Phi_x|_{D_R})$ is a measurable function of $x$. It is at most $\liminf_j\area(\Phi_{j,x}|_{D_R})$, and the bound for its integral follows from Fatou's lemma.

## F2c. Section 15, Step 2 of the proof of Proposition 30

Source: audit of Theorem 3 (`targets/lyapunov-trig-poly/toral/AUDIT.md`, Section 9, F2).

Old:

    is equal a.e.\ on $(-R,R)$ to a holomorphic map on $D_R$ has measure at least $\frac14$. These sets decrease with $R$.

New:

    is equal a.e.\ on $(-R,R)$ to a holomorphic map on $D_R$ has measure at least $\frac14$. It is measurable, because the image of $\Hol(D_R,\PC)$ in $L^0((-R,R);\PC)$ is a Borel set, by the theorem of Lusin and Souslin (see the proof of Lemma~\ref{lem:cross}). These sets decrease with $R$.

## F4. Section 16, credit; bibliography

Source: audit of Theorem 3 (`targets/lyapunov-trig-poly/toral/AUDIT.md`, Section 9, F4) (small coupling is discussed in Section 1.6 since the first version).

Old:

    We know the papers \cite{Led86,BGV03} and the barycenter paper \cite{DE86} only through \cite{ADZ23} and \cite{AV10}.

New:

    We know the papers \cite{Led86,BGV03} only through \cite{ADZ23} and \cite{AV10}, and the barycenter paper \cite{DE86} only through \cite{ADZ23} and \cite{CS22}.

Old:

    \emph{Limits of Oseledets directions.} The arguments of Sections

New:

    \emph{Regularity along both foliations.} The way from the invariance under holonomies to a meromorphic extension has a well-known model in the theory of the cohomological equation $\Phi\circ g-\Phi=\phi$ over an Anosov diffeomorphism $g$, which goes back to Liv\v{s}ic. The graph of a continuous solution $\Phi$ is invariant under the stable and unstable holonomies of the skew product $(x,t)\mapsto(g(x),t+\phi(x))$. If $g$ and $\phi$ are smooth, it follows that $\Phi$ is smooth along the leaves of both foliations, and then $\Phi$ is smooth by a theorem of Journ\'e; see Wilkinson \cite[Theorem~0.1 and Section~8]{Wil13}. If $g$ and $\phi$ are analytic, then $\Phi$ is analytic. This was proved by de la Llave \cite{Lla97}, with a lemma on functions that are analytic along the leaves of both foliations. In our problem the equation is not linear, the section is at first only measurable, it can have poles, and it has to be extended to all of $\C^2$. In place of such a lemma we use Lemma~\ref{lem:cross} or Appendix~\ref{sec:second}. For linear cocycles over hyperbolic and partially hyperbolic systems there are theorems which say that certain invariant objects are continuous if they are measurable: see Butler \cite[Theorem~1.6]{But18} for conformal structures, and Kalinin and Sadovskaya \cite[Theorem~3.3]{KS13} for sub-bundles, if the cocycle is fiber bunched and has only one exponent. (Of \cite{Lla97} we have seen only the abstract and the first pages. For \cite{Wil13,KS13,But18} we use the numbers of the arXiv versions.)
    
    \emph{Limits of Oseledets directions.} The arguments of Sections

Old:

    \bibitem[Ch26]{Ch26}

New:

    \bibitem[But18]{But18} C.~Butler, \emph{Measurable rigidity of the cohomological equation for linear cocycles over hyperbolic systems}, Israel J. Math. \textbf{227} (2018), no.~1, 27--61; arXiv:1510.07719v5.
    
    \bibitem[Ch26]{Ch26}

Old:

    \bibitem[CS95]{CS95}

New:

    \bibitem[CS22]{CS22} J.~Cantarella and H.~Schumacher, \emph{Computing the conformal barycenter}, SIAM J. Appl. Algebra Geom. \textbf{6} (2022), no.~3, 503--530; arXiv:2004.03958v1.
    
    \bibitem[CS95]{CS95}

Old:

    \bibitem[Led86]{Led86}

New:

    \bibitem[KS13]{KS13} B.~Kalinin and V.~Sadovskaya, \emph{Cocycles with one exponent over partially hyperbolic systems}, Geom. Dedicata \textbf{167} (2013), 167--188; arXiv:1111.3400v2.
    
    \bibitem[Led86]{Led86}

Old:

    \bibitem[SSB08]{SSB08}

New:

    \bibitem[Lla97]{Lla97} R.~de la Llave, \emph{Analytic regularity of solutions of Livsic's cohomology equation and some applications to analytic conjugacy of hyperbolic dynamical systems}, Ergodic Theory Dynam. Systems \textbf{17} (1997), no.~3, 649--662.
    
    \bibitem[SSB08]{SSB08}

Old:

    \bibitem[Zh24]{Zh24}

New:

    \bibitem[Wil13]{Wil13} A.~Wilkinson, \emph{The cohomological equation for partially hyperbolic diffeomorphisms}, in: Cocycles over partially hyperbolic maps, Ast\'erisque \textbf{358} (2013), 75--165; arXiv:0809.4862v2.
    
    \bibitem[Zh24]{Zh24}

## T1. Theorem 1

Source: coordinator, 17:39 UTC: Theorems 1 and 2 as in the recorded paper (sha256 `4f9c6702...`), word for word.

Old:

    Let $K\ge2$ be an integer and let $f$ be a non-constant real trigonometric polynomial on $\T$. For the potentials \eqref{eq:model1} the following holds.

New:

    Let $K\ge2$ be an integer and let $f$ be a non-constant real trigonometric polynomial on $\T$. Let $L_\lambda(E)$ be the Lyapunov exponent for the potential $V_x(j)=\lambda f(K^jx)$.

## T2. Theorem 2; Section 1.5, first paragraph; Section 7, second line

Source: coordinator, 17:39 UTC: Theorems 1 and 2 as in the recorded paper, word for word. The only difference is the letter of the Chebyshev polynomials, which is calligraphic in the combined paper, because U is the function in Theorem 3(c).

Old:

    \begin{theorem}\label{thm:toral}
    For every hyperbolic $A\in SL_2(\Z)$ there is a non-constant real trigonometric polynomial $f$ on $\T^2$ such that $L_1(0)=0$ for the potentials \eqref{eq:model2}. An explicit $f$ is given in \eqref{eq:ftoral}.
    \end{theorem}

New:

    For the second model the corresponding statement is false. Let $\cU_m$ denote the Chebyshev polynomials of the second kind, defined for all integers $m$ by $\cU_m(\cos s)=\sin((m+1)s)/\sin s$; so $\cU_{-1}=0$ and $\cU_{-m-2}=-\cU_m$.
    
    \begin{theorem}\label{thm:toral}
    Let $A\in SL_2(\Z)$ be hyperbolic, with trace $t$. There is a non-constant real trigonometric polynomial $f$ on $\T^2$ such that the Lyapunov exponent for the potential $V_x(j)=f(A^jx)$ is zero at the energy $E=0$. For example, let $w\in\Z^2$ be a non-zero row vector and let $\theta_n=2\pi wA^nx$. Then
    \begin{equation}\label{eq:ftoral}
    f(x)=\cU_{t-2}\Bigl(\cos\frac{\theta_0+\theta_1}2\Bigr)\,\cU_t\Bigl(\cos\frac{\theta_0-\theta_1}2\Bigr)-1
    \end{equation}
    is such a trigonometric polynomial, and so is $-f$.
    \end{theorem}

Old:

    \emph{The functions in Theorem~\ref{thm:toral}.} Let $\cU_m$ denote the Chebyshev polynomials of the second kind, defined for all integers $m$ by $\cU_m(\cos s)=\sin((m+1)s)/\sin s$; so $\cU_{-1}=0$ and $\cU_{-m-2}=-\cU_m$. Let $t$ be the trace of $A$, let $w\in\Z^2$ be a non-zero row vector and let $\theta_n=2\pi wA^nx$. Then
    \begin{equation}\label{eq:ftoral}
    f(x)=\cU_{t-2}\Bigl(\cos\frac{\theta_0+\theta_1}2\Bigr)\,\cU_t\Bigl(\cos\frac{\theta_0-\theta_1}2\Bigr)-1
    \end{equation}
    is a non-constant real trigonometric polynomial on $\T^2$ with $L_1(0)=0$, and so is $-f$. This is proved in Section~\ref{sec:toral}. For Arnold's cat map $A=\begin{pmatrix}2&1\\1&1\end{pmatrix}$ and $w=(1,0)$ we have $f=v-1$ with

New:

    \emph{The functions in Theorem~\ref{thm:toral}.} For Arnold's cat map $A=\begin{pmatrix}2&1\\1&1\end{pmatrix}$ and $w=(1,0)$ the function \eqref{eq:ftoral} is $f=v-1$ with

Old:

    As in Section~\ref{subsec:examples} we fix $w$, and for $x\in\R^2$ we put $\theta_n=2\pi wA^nx$, $n\in\Z$.

New:

    Fix $w$, and for $x\in\R^2$ let $\theta_n=2\pi wA^nx$, $n\in\Z$.

## S. Page size; "Scope", Sections 1.1, 1.3 and 1.5

Source: X2, to keep the three theorems and "What is not settled" on the first two pages after T1 and T2; shorter wording, one sentence moved, no new statement.

Old:

    \usepackage[hmargin=1in,vmargin=0.9in]{geometry}

New:

    \usepackage[hmargin=1in,vmargin=0.85in]{geometry}

Old:

    In the model $x\mapsto Kx$ the exponent is positive at every energy, for every integer $K\ge2$, every $f$ and every coupling $\lambda\ne0$ (Theorem~\ref{thm:main}). In the model $x\mapsto Ax$ this fails for some $f$, for every hyperbolic $A\in SL_2(\Z)$ (Theorem~\ref{thm:toral}); but for all $A$ and $f$ it is true with the exception of at most two couplings $\lambda\neq0$, which are given by one coefficient of $f$ (Theorem~\ref{thm:three}). The lower bounds are not explicit, and they cannot be uniform in the degree of $f$.

New:

    For $x\mapsto Kx$ the exponent is positive at every energy, for all integers $K\ge2$, all $f$ and all $\lambda\ne0$ (Theorem~\ref{thm:main}). For $x\mapsto Ax$ and every hyperbolic $A$ this fails for some $f$ (Theorem~\ref{thm:toral}), but for each $f$ it is true except for at most two couplings $\lambda\neq0$, given by one coefficient of $f$ (Theorem~\ref{thm:three}). The lower bounds are not explicit and cannot be uniform in the degree of $f$.

Old:

    For general real-analytic $f$ positivity at every energy is false in both models (Section~\ref{subsec:examples}).

New:

    For general real-analytic $f$ positivity at every energy can fail in both models (Section~\ref{subsec:examples}).

Old:

    A\in SL_2(\Z)\ \text{hyperbolic}.\label{eq:model2}

New:

    A\in SL_2(\Z)\ \text{hyperbolic, that is, }|\tr A|\ge3.\label{eq:model2}

Old:

    at least of class $C^1$. The matrix $A$ is hyperbolic if and only if $|\tr A|\ge3$. In \eqref{eq:model1} the potential is defined for $j\ge0$, and $H_x$ is an operator on the half-line; in \eqref{eq:model2} it is an operator on $\Z$.

New:

    at least of class $C^1$. In \eqref{eq:model1} the potential is defined for $j\ge0$, and $H_x$ acts on the half-line; in \eqref{eq:model2} it acts on $\Z$.

Old:

    The proofs of the uniform bounds are by compactness. The infimum can be very small: in non-rigorous numerical experiments for $K=2$ and $f(x)=\frac12(\cos2\pi x+\cos4\pi x)$ we found the value $L_1\approx2\cdot10^{-4}$ near $E=-0.23$.

New:

    We have none; the uniform bounds are proved by compactness.

Old:

    The theorems say nothing about functions that are not trigonometric polynomials. In both models there are entire functions $f$ with a zero of the exponent (Section~\ref{subsec:examples}), and we have no criterion. See Remarks~\ref{rem:entire} and~\ref{rem:checks} for what the proofs give for entire functions.

New:

    The theorems say nothing about them. In both models there are entire functions $f$ with a zero of the exponent (Section~\ref{subsec:examples}), and we have no criterion; see also Remarks~\ref{rem:entire} and~\ref{rem:checks}.

Old:

    The same argument works in the model \eqref{eq:model2}, with $\vphi(x)=\cos2\pi x_1$.

New:

    The same argument works in the model \eqref{eq:model2}, with $\vphi(x)=\cos2\pi x_1$. For a given $f$ the infimum can be very small: in non-rigorous numerical experiments for $K=2$ and $f(x)=\frac12(\cos2\pi x+\cos4\pi x)$ we found the value $L_1\approx2\cdot10^{-4}$ near $E=-0.23$.

## F4b. Section 16, "Regularity along both foliations"; bibliography

Source: audit of Theorem 3 (`targets/lyapunov-trig-poly/toral/AUDIT.md`, Section 12, required), word for word.

Old:

    with a lemma on functions that are analytic along the leaves of both foliations. 

New:

    with a lemma on functions that are analytic along the leaves of both foliations. If both foliations are analytic, as they are for a toral automorphism, such a lemma is already in the paper of de la Llave, Marco and Moriy\'on \cite{LMM86}, who also proved the smooth case; see \cite[Section~2]{Lla97}. 

Old:

    (Of \cite{Lla97} we have seen only the abstract and the first pages. 

New:

    (Of \cite{Lla97} we have seen only the abstract and the first pages, and we know \cite{LMM86} only through \cite{Lla97}. 

Old:

    \bibitem[SSB08]{SSB08}

New:

    \bibitem[LMM86]{LMM86} R.~de la Llave, J.~M.~Marco and R.~Moriy\'on, \emph{Canonical perturbation theory of Anosov systems and regularity results for the Livsic cohomology equation}, Ann. of Math. (2) \textbf{123} (1986), no.~3, 537--611.
    
    \bibitem[SSB08]{SSB08}

## O5. Section 14.1 (F1)

Source: audit of Theorem 3 (`targets/lyapunov-trig-poly/toral/AUDIT.md`, Section 12, option 1), word for word.

Old:

    $b(\nu)$ is the only zero $w$ of the integral

New:

    $b(\nu)$ is the only zero $w$ with $|w|<1$ of the integral

## O6. Section 16, "Regularity along both foliations"

Source: audit of Theorem 3 (`targets/lyapunov-trig-poly/toral/AUDIT.md`, Section 12, option 2). The words "and $\phi$ is H\"older continuous" are added by X2, because this is the general hypothesis of Wilkinson's Theorem 0.1, and so is "part III" in the citation.

Old:

    which goes back to Liv\v{s}ic. 

New:

    which goes back to Liv\v{s}ic. If $g$ is smooth and preserves a volume and $\phi$ is H\"older continuous, then a measurable solution $\Phi$ is equal a.e.\ to a continuous one \cite[Theorem~0.1, part~III]{Wil13}. 

## P. Provenance, in place of the GATE mark

Source: coordinator, 17:39 UTC: both gates of Theorem 3 are positive. The sentences on the audit are the prepared ones, with the wording of the auditor in the last one (`targets/lyapunov-trig-poly/toral/AUDIT.md`, Section 12, "Provenance"); the paragraph on the reconstruction is by X2 (`targets/lyapunov-trig-poly/toral/BLIND.md`).

Old:

    \textbf{[GATE for Theorem~3: insert here the results of the hostile audit and of the blind reconstruction, which are not finished yet.]}

New:

    It was first written up as a separate text, which passed a hostile audit by another AI worker on 22 December 2026 (valid with minor corrections, which are included here; the SHA-256 of the audited text begins with \texttt{49d8a4f0}). The auditor has read these corrections as well. The text of Sections~\ref{sec:not}--\ref{sec:unif} and of Appendix~\ref{sec:second} was compared token by token with the audited text; apart from the corrections of the audit, the notation and some standard facts that were moved to Section~\ref{subsec:common} they are the same.
    
    Theorem~\ref{thm:three} also passed a blind reconstruction by a further AI worker, who saw only the statement: the definitions before the theorem and its parts (a)--(d), without the additional remarks that are made there (the index of the lattice in (b), the computation of the energies in (c), the use of (a) in (d)). The worker proved all four parts. Corollary~\ref{cor:cosine} was not part of this statement; it passed the audit only. The reconstruction depends on theorems that it quotes from memory. The two most important ones are Ledrappier's invariance principle \cite{Led86} and a theorem on separately meromorphic functions on crosses, which is of the same kind as the theorem of Jarnicki and Pflug in Section~\ref{sec:cross}. The others are the ergodic theorems of Birkhoff, Kingman, Oseledets and Kac, Markov partitions, the conformal barycenter, the local integrability of $\log|g|$ for real-analytic $g\not\equiv0$, facts on subharmonic functions and on Nevanlinna's characteristic, the second Cousin problem on $\C^2$, the formula of Poincar\'e and Lelong, Stoll's theorem on the growth of analytic sets, the theorems of Lusin and of Lusin--Souslin, and Dufresnoy's criterion for normal families. Our proof uses neither Ledrappier's theorem nor Markov partitions nor Stoll's theorem. Their place is taken by the argument with relative entropy in Section~\ref{sec:measure} and by the growth estimates in Section~\ref{sec:rational}. The algebraic part is essentially the same in both proofs, and part (d) is proved differently. The reconstruction itself has not been audited.
