# Combined P334 paper: all changes after the version d47ed5e1

Base: sha256 `d47ed5e166cf501c78d94f20809cabab39c35e1cf71fa5d6fc537800cac43f19` (required and recommended fixes of the comparison; AUDIT.md of `targets/lyapunov-trig-poly`, "Combined version").
Present version: sha256 `814869788f52900a5f26750f95270ced0b292a7acd6d95fc6f90dd9c45ad44a8`.

Every old wording occurs exactly once in the text to which it is applied. The changes are applied in this order.

O1 to O4 are optional corrections from the comparison of the combined version. F1, F2 and F4 are the corrections of the audit of Theorem 3 (`p334-toral/AUDIT.md`, final report, sha256 `2b92f81c224c4d0750a6b44b80b5a3af9be27f06589990af70b326eb7a3d663a`). Its corrections F3 and F6 (R1 and R2 in `p334-toral/CHANGES.md`) were already in the base. F5 is optional and was not taken: it would change part (a) of the theorem, which the blind worker has in its present form, and the additional statement is contained in part (b) and in Corollary 4. The auditor gave the reasons in F1 and F2; the sentences are by X2, and the auditor has not read them yet. No statement of a theorem, proposition or lemma is changed.

## O1. Abstract

Source: comparison of the combined version (AUDIT.md, C.6), optional, accepted.

Old:

    In the proofs, a zero of the exponent gives an invariant section of the projective cocycle.

New:

    In the proofs, a zero of the exponent gives an invariant section (or an invariant pair of sections) of the projective cocycle.

## O2. "Scope" and Section 1.5

Source: comparison of the combined version (AUDIT.md, C.6), optional, accepted.

Old:

    The lower bounds are not explicit, and for $x\mapsto Kx$ they cannot be uniform in the degree of $f$.

New:

    The lower bounds are not explicit, and they cannot be uniform in the degree of $f$.

Old:

    so their exponents at the energy $E=0$ tend to $0$.

New:

    so their exponents at the energy $E=0$ tend to $0$. The same argument works in the model \eqref{eq:model2}, with $\vphi(x)=\cos2\pi x_1$.

## O3. Section 1.5, "Real-analytic functions"

Source: comparison of the combined version (AUDIT.md, C.6), optional, accepted.

Old:

    So for real-analytic functions $f$ the statement of Theorem~\ref{thm:main} is false.

New:

    So for general real-analytic functions $f$ the statement of Theorem~\ref{thm:main} is false.

## O4. Section 1.7, plan of the paper

Source: comparison of the combined version (AUDIT.md, C.6), optional, accepted.

Old:

    These three parts can be read independently of each other.

New:

    These three parts can be read independently of each other; only Remarks~\ref{rem:noanalogue} and~\ref{rem:border} compare them.

## F1. Section 14.1, after the definition of the quadratic form

Source: audit of Theorem 3 (`p334-toral/AUDIT.md`, Section 9, F1).

Old:

    The class $q(\nu)=[Q_\nu]\in\mathbb P^2(\R)$ depends measurably on $\nu$, and $q(g_*\nu)=[Q_\nu\circ g^{-1}]=\rho(g)q(\nu)$ for $g\in SL_2(\R)$, by \eqref{eq:bary}.

New:

    The class $q(\nu)=[Q_\nu]\in\mathbb P^2(\R)$ depends measurably on $\nu$. Indeed, the set of all pairs $(\nu,p)$ with $\nu(\{p\})\ge\frac12$ is closed. So the measures that have an atom of mass at least $\frac12$ form a closed set, and on this set the atoms of mass at least $\frac12$ depend measurably on $\nu$. On the open complement, in the disc model, $b(\nu)$ is the only zero $w$ of the integral $\int\frac{\zeta-w}{1-\bar w\zeta}\,d\nu(\zeta)$ (see \cite[Sections~2 and~5.1]{CS22}, arXiv version), which is continuous in $(\nu,w)$. So the graph of $b$ is closed there, and $b$ is measurable. Moreover $q(g_*\nu)=[Q_\nu\circ g^{-1}]=\rho(g)q(\nu)$ for $g\in SL_2(\R)$, by \eqref{eq:bary}.

## F2a. Section 12, Step 1 of the proof of Proposition 25

Source: audit of Theorem 3 (`p334-toral/AUDIT.md`, Section 9, F2).

Old:

    the linear forms that vanish on $\Phi(\C)$ form a proper subspace. So by Fubini's theorem

New:

    the linear forms that vanish on $\Phi(\C)$ form a proper subspace. The set of all pairs $(x,\psi)$ for which the linear form $\psi$ vanishes on $\Phi^s_x(\C)$ is measurable, because this means that $\psi(\Psi(x+rv^s))=0$ for a.e.\ $r\in\R$; the same is true for $\Phi^u_x$. So by Fubini's theorem

## F2b. Section 15, end of the proof of Lemma 29

Source: audit of Theorem 3 (`p334-toral/AUDIT.md`, Section 9, F2) (the auditor proposed to use the measurable majorant liminf_j area(Phi_{j,x}|D_R); it is used for the bound, and in addition the area itself is shown to be measurable, so that the statement of the lemma stays the same).

Old:

    by the identity theorem the maps for different $R$ agree. The bound for the area follows from Fatou's lemma.

New:

    by the identity theorem the maps for different $R$ agree. As in the proof of Lemma~\ref{lem:cross}, $x\mapsto\Phi_x$ is a measurable map to $\Hol(\C,\PC)$. The area of the restriction to $D_R$ is a continuous function on this space, so $\area(\Phi_x|_{D_R})$ is a measurable function of $x$. It is at most $\liminf_j\area(\Phi_{j,x}|_{D_R})$, and the bound for its integral follows from Fatou's lemma.

## F2c. Section 15, Step 2 of the proof of Proposition 30

Source: audit of Theorem 3 (`p334-toral/AUDIT.md`, Section 9, F2).

Old:

    is equal a.e.\ on $(-R,R)$ to a holomorphic map on $D_R$ has measure at least $\frac14$. These sets decrease with $R$.

New:

    is equal a.e.\ on $(-R,R)$ to a holomorphic map on $D_R$ has measure at least $\frac14$. It is measurable, because the image of $\Hol(D_R,\PC)$ in $L^0((-R,R);\PC)$ is a Borel set, by the theorem of Lusin and Souslin (see the proof of Lemma~\ref{lem:cross}). These sets decrease with $R$.

## F4. Section 16, credit; bibliography

Source: audit of Theorem 3 (`p334-toral/AUDIT.md`, Section 9, F4) (small coupling is discussed in Section 1.6 since the first version).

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
