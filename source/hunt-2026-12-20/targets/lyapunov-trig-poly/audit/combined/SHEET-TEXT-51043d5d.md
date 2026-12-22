# P334: text for the sheet and the README, if Theorem 3 passes both gates

Written by X2, 22 December 2026. Nothing here is valid before the hostile audit and the blind reconstruction of Theorem 3 are finished. If Theorem 3 does not pass, the present sheet stays as it is.

The text belongs to the combined paper in this folder. The style is that of the present section "Our progress". The subsection "Explicit constants for the cosine over the doubling map (9 December 2026)" stays unchanged.

## 1. Sheet: section "Our progress", replaces the subsection "All trigonometric polynomials (22 December 2026)"

```latex
\textbf{Label: verified (passed hostile audit and blind reconstruction).}

\subsection*{All trigonometric polynomials, in both models (22 December 2026)}
The source considers the potentials \(V_x(j)=\lambda f(K^jx)\) on the circle, with an integer \(K\ge2\), and \(V_x(j)=\lambda f(A^jx)\) on the torus \(\T^2\), with a hyperbolic matrix \(A\in SL_2(\Z)\). For trigonometric polynomials \(f\), the class of functions that the source names, the exponent is positive at every energy in the first model for every coupling \(\lambda\ne0\), and in the second model for every \(\lambda\ne0\) with the exception of at most two values, which are given by one coefficient of \(f\). At these two values it can vanish.

Let \(L_\lambda(E)\) be the Lyapunov exponent of the Schr\"odinger operators with these potentials.

\emph{Theorem 1.} Let \(K\ge2\) be an integer and let \(f\) be a non-constant real trigonometric polynomial. For \(V_x(j)=\lambda f(K^jx)\) we have \(L_\lambda(E)>0\) for every \(\lambda\ne0\) and every real \(E\). Moreover, for every \(\lambda_1>0\) the infimum of \(L_\lambda(E)\) over all \(|\lambda|\ge\lambda_1\) and all real \(E\) is positive.

\emph{Theorem 2.} For every hyperbolic \(A\in SL_2(\Z)\) there is a non-constant real trigonometric polynomial \(f\) on \(\T^2\) such that the exponent for \(V_x(j)=f(A^jx)\) vanishes at some energy.

\emph{Theorem 3.} Let \(A\in SL_2(\Z)\) be hyperbolic, and let \(f(x)=\sum_kc_ke^{2\pi ik\cdot x}\) be a non-constant real trigonometric polynomial on \(\T^2\). Let \(k_u\) be the frequency of \(f\) for which \(k\cdot v\) is largest, where \(v\) is an eigenvector of \(A\) for the expanding eigenvalue. For \(V_x(j)=\lambda f(A^jx)\) we have \(L_\lambda(E)>0\) for every real \(E\) and every \(\lambda\) different from \(0\) and \(\pm1/|c_{k_u}|\). On every closed set of couplings that does not contain these three numbers the exponent has a positive lower bound that does not depend on \(E\). At \(\lambda=\pm1/|c_{k_u}|\) there are at most finitely many energies with \(L_\lambda(E)=0\), and for given \(A\) and \(f\) they can be found by linear algebra.

At the two exceptional couplings a zero is possible only under further conditions on \(A\) and \(f\), which fail for generic coefficients and for \(f(x)=\cos2\pi(k\cdot x+\alpha)\), \(k\ne0\). So for \(\lambda\cos2\pi x_1\) over Arnold's cat map the exponent is positive at every energy and every \(\lambda\ne0\), as it is for the cosine over the doubling map. The latter includes \(0<|\lambda|<0.1125\), the range left open by our earlier computer-assisted theorem (below). The proofs use no computer and give no explicit constant; in the first model no lower bound can be uniform in the degree of \(f\).

\emph{Example of a zero.} For Arnold's cat map \(A=\begin{pmatrix}2&1\\1&1\end{pmatrix}\) the exponent vanishes at \(E=1\) for the potential given by
\[2\bigl[\cos2\pi x_1+\cos2\pi x_2+\cos2\pi(2x_1+x_2)+\cos2\pi(3x_1+2x_2)\bigr],\]
because the eigenvalue equation has an explicit bounded solution. In general, the two exceptional couplings are the end of Herman's range: for \(|\lambda|>1/|c_{k_u}|\) positivity at every energy follows from Herman's method, and Theorem~3 adds the range \(0<|\lambda|<1/|c_{k_u}|\), where it was known only in the cases listed below.

\emph{Idea of the proofs.} If the exponent vanishes at some energy, or tends to zero along a sequence of energies, then the projective cocycle has an invariant section. In the first model it depends on \(x\) only, and since \(x\mapsto Kx\) is expanding, it extends to a meromorphic function \(Z\) on the plane with \(Z(Kx)=E-\lambda f(x)-1/Z(x)\). In the second model it is holomorphic along the stable and along the unstable leaves, and by a theorem on separately meromorphic functions it extends to \(\C^2\). A growth estimate shows that in both cases the section is a rational function of exponentials. In the first model counting zeros and poles, and a descent argument, show that no such rational function exists. In the second model it leads to an equation \(U(Ax)+U(A^{-1}x)=\pm(E-\lambda f(x))\,U(x)\) with a trigonometric sum \(U\), and comparing the extreme frequencies on both sides gives \(|\lambda c_{k_u}|=1\).

\emph{The restriction on \(f\) is needed.} By a formula of K.~Bjerkl\"ov (Comm. Math. Phys. 379 (2020) 353--360), \(f=e^{\varphi\circ T}+e^{-\varphi}\) with \(\int\varphi=0\) has a zero of the exponent at \(E=0\), over every ergodic map \(T\). This gives entire functions \(f\) with an exceptional energy over \(x\mapsto Kx\) and over every hyperbolic toral automorphism.

\emph{What was known.} For large \(|\lambda|\) positivity at every energy is Herman's theorem, as the source says. The source proves it for large \(K\), and for sufficiently mixing \(A\), depending on \(f\) and \(\lambda\). For small \(|\lambda|\) it was essentially known when the spectral density of the potential is positive, as it is for the cosine (V.~Chulaevsky and T.~Spencer 1995; C.~Sadel and H.~Schulz-Baldes 2008). For all \(\lambda\ne0\) positivity was known for almost every energy over the doubling map (D.~Damanik and R.~Killip 2005) and, in both models, outside a discrete set of energies, which is empty for generic \(f\) (A.~Avila, D.~Damanik and Z.~Zhang 2023). The first step of the proofs is the known principle that a zero of the exponent produces an invariant section (Ledrappier; Bonatti, G\'omez-Mont and Viana; Avila and Viana; Viana and Yang; Avila, Damanik and Zhang), and the extension to \(\C^2\) uses a theorem of M.~Jarnicki and P.~Pflug (2003). The new steps are the analytic extension of the section, its rationality, and the algebra that follows.

\emph{What stays open.} Explicit lower bounds: the infimum can be very small, numerically about \(5\cdot10^{-7}\) for \(0.2(\cos2\pi x+\cos4\pi x)\) and \(K=2\). A list of all \(A\) and \(f\) for which the exponent vanishes at one of the two exceptional couplings. Functions \(f\) that are not trigonometric polynomials. Anderson localization at all couplings.

The proofs were generated by an AI system (Grok Bot using Grok Build). All three theorems passed a hostile audit and a blind reconstruction by other AI workers. They have not been checked by a human. The proofs are recorded in the project's files.
```

## 2. Sheet: section "Previous results", paragraph "What remains", last sentence

Present: "For the model \(x\mapsto Kx\) and all trigonometric polynomials \(f\) this is settled in the section ``Our progress''."

New:

```latex
For trigonometric polynomials \(f\) this is settled in the section ``Our progress'': for the model \(x\mapsto Kx\) at every coupling, and for hyperbolic toral automorphisms at every coupling with the exception of at most two values.
```

## 3. README

One-line summary:

> Positive Lyapunov exponents at every energy for trigonometric polynomials in both models of Bourgain and Bourgain-Chang (their question on intermediate coupling): over x -> Kx for every coupling lambda != 0, over hyperbolic toral automorphisms for every lambda != 0 except possibly lambda = +-1/abs(c), where c is one coefficient of f; there zeros occur for some f over every such map.

First table (latest results), title cell:

> Positive Lyapunov exponents at every energy for trigonometric polynomials over x -> Kx (every coupling) and over hyperbolic toral automorphisms (every coupling with at most two exceptions, where a zero can occur; examples over every such map); Bourgain and Bourgain-Chang asked about intermediate coupling; earlier (9 December): explicit constants for the cosine over the doubling map

Keywords: the present list, and "separately meromorphic functions, Oseledets directions, Laurent polynomials".

Status cell, both tables:

> verified (passed hostile audit and blind reconstruction): for the model V(j) = lambda f(K^j x) with any integer K >= 2 and any non-constant real trigonometric polynomial f the Lyapunov exponent is positive at every real energy for every lambda != 0, uniformly in E and in abs(lambda) >= lambda_1 > 0 (no explicit constant); this covers the cosine over the doubling map at every coupling. For V(j) = lambda f(A^j x) with A in SL_2(Z) hyperbolic the same holds for every lambda != 0 except possibly lambda = +-1/abs(c), where c is the coefficient of f at the extreme frequency in the expanding direction (uniformly on closed sets of couplings without these values and 0). At these two values a zero occurs for some f over every such A; for given f this can be decided by linear algebra, and for generic coefficients there is none. For real-analytic f positivity at every energy is false in both models (Bjerklov). Earlier: explicit constants for the cosine for abs(lambda) >= 0.1125 (computer-assisted), inf_E L >= 0.02066 for abs(lambda) >= 1 and >= 0.00199 for 0.4 <= abs(lambda) <= 1

## 4. Remarks for the coordinator

- The number 5*10^(-7) is the one of the present sheet; the paper has another example (2*10^(-4) for (1/2)(cos 2 pi x + cos 4 pi x)). Both are non-rigorous.
- The label stands for all three theorems. If only the audit of Theorem 3 is finished, the text should say so for Theorem 3.
