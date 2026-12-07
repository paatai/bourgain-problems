"""Hand-written sheets for the eight attacked targets.

Labels are taken from the audit files in source/targets/. Nothing here is
marked proved unless that file says so. Where no AUDIT.md exists, the sheet
says so and uses the auditor files that do exist.
"""

from __future__ import annotations

# short strings for the README column. They use the four allowed labels.
OUR = {
    "P024": "verified (passed hostile audit and blind reconstruction): c d^{1/3} <= S(d) <= C sqrt(d); exact exponent open",
    "P057": "verified (passed hostile audit and blind reconstruction): three differences suffice for 2 <= p < 6, so Bourgain's count is not sharp for any p >= 3",
    "P083": "verified (passed hostile audit and blind reconstruction): the constant is of exact order log K",
    "P092": "verified (passed hostile audit and blind reconstruction): (5,2)-Besicovitch sets have positive measure; d >= 6 open",
    "P127": "verified (passed hostile audit and blind reconstruction): the conjecture is false",
    "P129": "verified (passed hostile audit and blind reconstruction): quasi-invariant, locally in time, for every p >= 6, with an explicit density",
    "P179": "verified (passed hostile audit and blind reconstruction): the minimizers are relatively compact in W^{1,3/2} as eps -> 0, up to the boundary",
    "P181": "verified (passed hostile audit and blind reconstruction): the modulus is bounded in H^1 up to the boundary for axially symmetric data, and the general case reduces to the potential term; general data open",
    "P212": "verified (passed hostile audit and blind reconstruction): r(n) = max(n#n, n+1), reducing the problem to the classical invariant n#n",
    "P213": "verified (passed hostile audit and blind reconstruction), partial answers only",
    "P252": "verified (passed hostile audit and blind reconstruction): c_0 <= 1/2; c_0 = 1/2 is conditional on Lewko's sharp prime-field Szemeredi--Trotter theorem (arXiv:2609.27023v3)",
    "P262": "verified (passed hostile audit and blind reconstruction), via Kittle's criterion: absolutely continuous for coupling 1/m at every rational energy, m large; general small coupling open",
    "P272": "verified (passed hostile audit and blind reconstruction): saving exp(-c sqrt(lambda)/(log lambda)^2)",
    "P275": "verified (passed hostile audit and blind reconstruction): O(log^2 p) queries suffice (the p^{o(1)} form); the O(log p) form is open",
    "P285": "verified (passed hostile audit and blind reconstruction): the authors' expected improvement carried out (nu^2-2nu-2-2/(nu-3)) and exceeded (nu^2-2nu-2-3/(nu-4))",
    "P294": "verified (passed hostile audit and blind reconstruction): the suggested check at q = 384 carried out (constant 72), and the optimal constant is 4 (computer-assisted)",
    "P296": "verified (passed hostile audit and blind reconstruction): for quadratic sigma and nu = 3 the exponent is at most 5/3 (so 2 is never sharp), and at least 1 for nine explicit fields; exact exponent open",
    "P297": "verified (passed hostile audit and blind reconstruction): partial results for shifted cubics",
    "P299": "verified (passed hostile audit and blind reconstruction): unconditional, with the optimal exponent 1/2 (Bourgain's Proposition 2 is proved as well)",
    "P302": "verified (passed hostile audit and blind reconstruction): sharp constant and surfaces of revolution (the sphere case is Kerdelhue 2013); tori T^d, d >= 3, open",
    "P328": "verified (passed hostile audit and blind reconstruction): the full conjecture E(S_N) << N^{4+eps}",
    "P369": "verified (passed hostile audit and blind reconstruction): negative answer to Problem 10.3 as stated; the intended weaker forms are open",
    "P410": "verified (passed hostile audit and blind reconstruction): r-variational and jump bounds for every p in (1, infinity), using the unrefereed 2026 bound of Mirek, Szarek and Wrobel, whose proof our audit checked",
    "P416": "verified (passed hostile audit and blind reconstruction): count <= C_k(N^{1/k} + omega(q)); the conjecture Q_k(N) <~ N^{1/k} is open",
    "P417": "verified (passed hostile audit and blind reconstruction): the conjecture holds for every n >= 3",
}

SLUGS = {
    "P092": "besicovitch-52",
    "P127": "abghv-interp",
    "P212": "bb-singular",
    "P213": "bb-singular-op4",
    "P252": "bdfkk-c0",
    "P299": "monotone-pnt",
    "P328": "sl2-energy",
    "P369": "sidon-ave",
    "P417": "siegel-caps",
}

AREAS = {
    "P092": "Geometric measure theory",
    "P127": "Complex analysis",
    "P212": "Partial differential equations and mathematical physics",
    "P213": "Partial differential equations and mathematical physics",
    "P252": "Additive combinatorics",
    "P299": "Number theory",
    "P328": "Number theory",
    "P369": "Harmonic analysis",
    "P417": "Number theory",
}


def _pages() -> dict[str, dict[str, str]]:
    pages: dict[str, dict[str, str]] = {}

    pages["P092"] = {
        "restatement": r"""
An \((n,k)\)-Besicovitch set in \(\R^n\) is a set that contains a translate of every \(k\)-dimensional affine subspace. The question on p.~161 of the paper is whether every such set has positive Lebesgue measure. The case \(k>n/2\) is due to Falconer. Bourgain writes that the statement is most likely true, and that the case \(d\ge 5\) was open. The smallest open case in that list is \((n,k)=(5,2)\): a subset of \(\R^5\) containing a translate of every \(2\)-plane.

The quantitative form used in the attack is a bound for the \(2\)-plane maximal operator on \(\R^5\). Write \(G(5,2)\) for the Grassmannian of \(2\)-planes, with Haar measure. For a nonnegative function \(f\) on \(\R^5\) and a scale \(\delta\), the operator takes the supremum, over rigid motions, of the average of \(f\) on a \(\delta\)-neighborhood of a unit \(2\)-disc, and is then viewed as a function of the direction. Positive measure of every \((5,2)\)-set follows from an \(L^p\) bound for this operator for some finite \(p\), by the usual covering argument.
""",
        "previous": r"""
The literature verdict recorded on 5~December 2026 is still open.

\begin{itemize}
\item Positive measure is known when \((1+\sqrt{2})^{k-1}+k>n\), by R.~Oberlin, Math.\ Z.\ (2010), arXiv:math/0610942. This range does not contain \((5,2)\).
\item Li, arXiv:2610.33734v2 (1~December 2026), records the same range as the best positive-measure result.
\item Full Hausdorff dimension of \((5,2)\)-sets is known: R.~Oberlin, Math.\ Res.\ Lett.\ 14 (2007).
\item The reduction from a Kakeya maximal estimate in \(\R^4\) to positive measure in \(\R^5\) is classical (Bourgain's lift; Wolff's survey; Oberlin's Proposition~3.1 in the 2007 paper; Li's formulation). No published source found in the search applies a post-2017 \(\R^4\) maximal bound to close \((5,2)\).
\end{itemize}
""",
        "progress": r"""
\textbf{Label: gap found.}

There is no file \texttt{AUDIT.md} for this target. The hostile audit of the \(\R^4\) input and the hostile audit of the lift were written separately. They do not combine into a proof.

\paragraph{What was checked.}
Auditor~B re-derived the lift, the conversion from a tube estimate to the maximal inequality the lift needs, and the measure theory. The verdict is valid, and it is conditional only on two cited inputs from Katz--Zahl: display~(111) and Proposition~11 of their paper on the Kakeya maximal function in four dimensions. The same auditor checked Oberlin's published proof of the lift (Math.\ Res.\ Lett.\ 14 (2007), pp.~94--96) and found the \(L^\infty\) step correct there. The corresponding step fails only in the 2005 arXiv version of Oberlin's note, which uses sharp cutoffs; the journal version uses smooth cutoffs. A blind reconstruction of the whole chain was rated valid, with the same dependence on the Katz--Zahl input.

\paragraph{The gap.}
Auditor~A's verdict on that Katz--Zahl input is: unprovable from the texts as cited. Every iteration step of display~(111) passes through Katz--Zahl's Proposition~34. Its proof needs Proposition~37, and the paper omits the step from Proposition~32 to Proposition~37, calling it nearly identical to Proposition~14. That comparison does not work as described: the anisotropic rescaling destroys the per-cube planiness that Proposition~32 uses. Corollary~36 is false as stated (a low-density gap). No fatal error was found, and the auditor sketched a repair (one random cell in each stack, and a trivial bound in a degenerate regime). The sketch was not written out as a proof, and it was not checked by a second reader. The repair is not in this snapshot.

\paragraph{What is not claimed.}
Positive Lebesgue measure of \((5,2)\)-Besicovitch sets is not proved here. A conditional route through an unrefereed local-smoothing manuscript was not used.

The records are \texttt{source/targets/besicovitch-52/AUDITOR\_A.md} and \texttt{AUDITOR\_B.md}.
""",
    }

    pages["P127"] = {
        "restatement": r"""
Let \(\mathbb{D}\) be the open unit disc and \(\mathbb{T}=\partial\mathbb{D}\). Let \(\mathcal{H}^1\) be the space of real functions harmonic in \(\mathbb{D}\) whose gradient extends continuously to the closure, with the norm
\[
\|u\|_{\mathcal{H}^1}=\max\big(|u(1)|,\ \|\partial_\tau u\|_{C(\mathbb{T})},\ \|\partial_n u\|_{C(\mathbb{T})}\big),
\]
where \(\partial_\tau\) and \(\partial_n\) are the tangential and inward normal derivatives. For a closed set \(E\subset\mathbb{T}\), the trace space of \((u|_E,\partial_n u|_E)\) is compared with \(C^1(E)\times C(E)\). The interpolation constant \(b_0(E)\) is the least constant in the corresponding estimate; the paper proves \(b_0(E)=b_1(E)=b_2(E)\) for porous \(E\).

Porosity is normalized arc length: \(E\) is porous if some \(c>0\) has the property that every arc \(I\subset\mathbb{T}\) contains an \(E\)-free subarc \(J\) with \(m(J)\ge c\,m(I)\). The porosity \(\operatorname{por}(E)\) is the largest such \(c\).

The paper proves \(b_0(E)\ge c_0\log(1/\operatorname{por} E)\) for an absolute \(c_0>0\), and asks whether the matching upper bound holds. The conjecture in \S1.5.1 and \S3.4 is
\[
b_0(E)\asymp\log\frac1{\operatorname{por} E}.
\]
Section~0.3.2 asks for functions \(\psi,\Psi\) with \(\psi(\operatorname{por} E)\le b_0(E)\le\Psi(\operatorname{por} E)\) and \(\psi\asymp\Psi\) as the argument tends to \(0\). Vymenets conjectured, for the analytic class \(A^1\), the bound \(O(1/\operatorname{por} E)\).
""",
        "previous": r"""
The literature verdict recorded on 5~December 2026, before this argument was counted, is still open. No paper after 1995 was found that settles the comparison of \(b_0\) with \(\log(1/\operatorname{por})\).

The order \(b_0(E_n)\asymp\log n\) for the \(n\)th roots of unity \(E_n=\{\exp(2\pi i k/n)\}\) is Vymenets' theorem (Algebra i Analiz~7 (1995)), not a new result. The sharp coefficient \(2/\pi\) is discussed in the progress section; its novelty against the literature was not checked.
""",
        "progress": r"""
\textbf{Label: verified (passed hostile audit and blind reconstruction).}

\texttt{source/targets/abghv-interp/AUDIT.md} records the status PROVED. The hostile audit of the constructor's argument is valid, with trivial fixes (one of them replaces an equality by an inequality). The blind reconstruction is valid for the claim and for Theorems~A, B, D and~E. The conjecture is false.

The constants below are those in that audit record. A later write-up states sharper porosities. The audit lists those sharper constants as optional and not separately audited, and no separate audit of the PDF is recorded.

\begin{theorem}[two-sided grids]
For the set built by placing \(N+1\) equally spaced points in each dyadic arc \(\{2^{-j}\le|\theta|\le 2^{1-j}\}\), the porosity lies in \([1/(8N),\,1/(4N+2)]\) and \(b_0\ge 4N\log 2\). Thus \(b_0\) is at least a constant times \(1/\operatorname{por}\), which is larger than any constant times \(\log(1/\operatorname{por})\).
\end{theorem}

\begin{theorem}[Cantor blocks]
Filling those arcs with middle-\(\delta\) Cantor sets gives porosity comparable to \(\delta\) and \(b_0\ge (\log 2)\,\delta^{-2}\), hence
\[
b_0\ge\frac{\log 2}{400}\,\operatorname{por}^{-2}.
\]
In particular Vymenets' proposed bound \(O(1/\operatorname{por})\) for the analytic constant is false, and no pair \(\psi\asymp\Psi\) in the sense of \S0.3.2 exists.
\end{theorem}

\begin{theorem}[roots of unity, two statements]
The \(n\)th roots of unity satisfy \(b_0(E_n)=(2/\pi)\log n+O(\log\log n)\). Adding the Cantor blocks above produces sets of porosity exactly \(1/n\) with \(b_0\ge(\log 2/400)\,n^2\). Porosity does not determine \(b_0\) up to a constant factor.
\end{theorem}

\paragraph{Sketch.}
The lower bounds come from an explicit conjugate-function test. A harmonic function and its conjugate give a quotient whose \(L^1\) size is a lower bound for \(b_0\). On a union of gaps one takes a truncated cotangent, uses \(\cot x-\cot 2x=1/\sin 2x\) to sum the oscillations, and compares the resulting gap energy with the porosity. The upper bound on the roots of unity is a separate computation with the same constant \(2/\pi\); the audit flags that this coefficient was not checked for novelty.

The write-up is \texttt{source/paper/abghv\_interp/abghv\_interp.pdf}. It states the sharper comparisons \(\operatorname{por}=1/(4N+2)\) and \(\operatorname{por}=\delta/6\), and the constant \((\log 2)/36\). Those improvements are not the constants certified in \texttt{AUDIT.md}.
""",
    }

    pages["P212"] = {
        "restatement": r"""
For \(L=(L_{ij})\in\R^{n\times n}\) and a vector field \(u=(u_1,\dots,u_n)\) write \(L(D)u=\sum_{i,j}L_{ij}\partial_j u_i\), and \(\langle L\xi,\eta\rangle=\eta^T L\xi\).

Bourgain and Brezis prove: if \(L^{(1)},\dots,L^{(r)}\) satisfy
\begin{align*}
\max_{1\le s\le r}\lvert\langle L^{(s)}\xi,\eta\rangle\rvert&\neq 0
&&\text{for all }\xi,\eta\in\R^n\setminus\{0\},\\
\det L^{(s)}&=0&&\text{for all }s,
\end{align*}
then \(\|u\|_{L^{n/(n-1)}(\R^n)}\le C\max_s\|L^{(s)}(D)u\|_{L^1}\). Call these conditions \((N)\) and \((S)\). Open Problem~3 asks for the smallest \(r=r(n)\) for which some \(r\)-tuple of matrices satisfies both. The paper gives \(n+1\le r(n)\le 2n-1\).

Condition \((N)\) for a basis of a subspace \(V\subseteq\R^{n\times n}\) means that
\[
(\xi,\eta)\mapsto\big(\langle L^{(s)}\xi,\eta\rangle\big)_{s}
\]
is a nonsingular bilinear map \(\R^n\times\R^n\to\R^{\dim V}\): it vanishes only if \(\xi=0\) or \(\eta=0\). Write \(n\# n\) for the smallest dimension of the target of any nonsingular bilinear map \(\R^n\times\R^n\to\R^k\). Then \(n\# n=n\) if and only if \(n\in\{1,2,4,8\}\), by the theorem of Hopf, Bott--Milnor, Kervaire and Adams. For \(n\ge 3\), Lam's construction gives \(n\# n\le 2n-2\).
""",
        "previous": r"""
Before this argument, the published bounds were \(n+1\le r(n)\le 2n-1\) (Bourgain--Brezis, 2007). Van Schaftingen, J.\ Eur.\ Math.\ Soc.\ 15 (2013), \S6.3.5, restates Open Problem~3 and introduces \(\ell^*(n,m)\), the minimal number of components of an elliptic canceling first-order operator on \(\R^n\) from \(\R^m\) to some \(\R^\ell\). He proves \(\max(n,m+1)\le\ell^*(n,m)\le n+m-1\), notes \(7\le\ell^*(4,6)\le 8\), and that \(r(n)=\ell^*(n,n)\). No other paper was found that determines \(r(n)\).

The values of \(n\# n\) are a classical problem. They are known for small \(n\) from the Hopf--Stiefel condition, nonimmersion theorems, and explicit multiplications, and unknown in general. For example the tables give only \(33\le 20\# 20\le 35\).
""",
        "progress": r"""
\textbf{Label: verified (passed hostile audit and blind reconstruction).}

\texttt{source/targets/bb-singular/AUDIT.md}, final status: T1, T2 and T3 proved; the value table is verified as a cited table, with the in-project values certified directly. Three independent proofs of T1 were checked (a smooth-point argument, a maximal-minors argument, and a Bertini argument). The hostile audits are valid with minor fixes. Both blind reconstructions are valid for T1, and the second is valid for the rectangular formula and for the partial answers to Open Problem~4 listed under P213.

\begin{theorem}
For every \(n\ge 2\), \(r(n)=\max(n\# n,\, n+1)\). Thus \(r(n)=n+1\) for \(n\in\{2,4,8\}\), and \(r(n)=n\# n\) otherwise. Open Problem~3 is equivalent to computing \(n\# n\).
\end{theorem}

\begin{theorem}
For first-order operators, \(\ell^*(n,m)=\max(n\# m,\, m+1)\) when \(n\ge 2\) and \(m\ge 1\). In particular \(\ell^*(4,6)=8\), and \(\ell^*(n,m)=n\# m\) whenever \(m<n\).
\end{theorem}

The certified values are \(r(2),\dots,r(10)=3,4,5,8,8,8,9,16,16\). Upper bounds in the tables for larger \(n\) that were not rebuilt from the original constructions are cited, not re-proved. The identity itself does not require those tables.

\paragraph{Sketch of the minors proof.}
The lower bound is elementary. Condition \((N)\) forces \(\dim V\ge n\# n\). A space of dimension \(n\) satisfying \((N)\) has no nonzero singular matrix, so condition \((S)\) forces \(\dim V\ge n+1\).

For the upper bound, let \(M_1,\dots,M_{n+1}\in\R^{n\times n}\) and let \(G(\xi)\) be the \((n+1)\times n\) matrix with rows \((M_s\xi)^T\). The signed maximal minors \(\nu_s(\xi)\) satisfy
\[
\sum_{s=1}^{n+1}\nu_s(\xi)\,M_s\xi=0
\]
for every \(\xi\), by the Laplace expansion of a repeated column. Each matrix \(N(\xi)=\sum_s\nu_s(\xi)M_s\) is therefore singular. If the \(n+1\) homogeneous polynomials \(\nu_s\) are linearly independent, the matrices \(N(\xi)\) span \(\operatorname{span}\{M_s\}\). Independence is a nonempty Zariski-open condition: it holds for an explicit bidiagonal tuple, whose minors are monomials \(\xi_1^{s-1}\xi_2^{n+1-s}\). Thus a generic subspace of every dimension \(d\ge n+1\) is spanned by its singular elements. Starting from any nonsingular bilinear map into dimension \(\max(n\# n,n+1)\) and moving into that open set gives a space of that dimension satisfying both \((N)\) and \((S)\).

The full write-up, including the rectangular theorem and the fixes required by the audits, is \texttt{source/paper/bb\_singular/bb\_singular.pdf}. The audit record marks that PDF as final.
""",
    }

    pages["P213"] = {
        "restatement": r"""
Let \(V\subseteq\R^{n\times n}\) be a linear subspace and let \(\Sigma_V=\{L\in V:\det L=0\}\). Open Problem~4 asks when \(V=\operatorname{span}\Sigma_V\).

A subspace \(W\) has trivial spectrum if no matrix in \(W\) has a nonzero real eigenvalue. Equivalently, since \(W\) is a cone, no matrix in \(W\) has a nonzero invariant vector. For a general field the same sentence is the definition used by de Seguins Pazzis, with the eigenvalue required to lie in the field.

The attack does not claim a classification in every dimension. It claims the four statements listed below.
""",
        "previous": r"""
No paper was found that answers Open Problem~4 in full. Van Schaftingen, J.\ Eur.\ Math.\ Soc.\ 15 (2013), Proposition~6.2, identifies ``spanned by singular matrices'' with the cancellation condition for the associated first-order operator. The structure of spaces with trivial spectrum is in Quinlan, Linear Algebra Appl.\ 434 (2011), and de Seguins Pazzis, Trans.\ Amer.\ Math.\ Soc.\ 365 (2013). The status note lists a dimension threshold, a classification at the threshold, an odd-dimensional statement, and a complete answer for \(n=2\) as unaudited at the time of that note. The audit of those statements is the progress section.
""",
        "progress": r"""
\textbf{Label: verified (passed hostile audit and blind reconstruction), for partial answers only.}

\texttt{AUDIT.md} says that the following are proved: the criterion O1; the real case of the dimension threshold, including sharpness; the odd-dimensional statement for \(n\ge 3\); and the case \(n=2\). The blind reconstruction marked the extensions that only cite the general-field theorem, and the boundary classification, as unsure. Those cited pieces are not claimed here.

A subspace fails to be spanned by its singular elements if and only if it is a direct sum \(\R A_0\oplus H\) with \(A_0\) invertible and \(A_0+H\) consisting of invertible matrices, if and only if \(A_0^{-1}H\) has trivial spectrum. The short proof is the one in the write-up: the singular elements then lie in \(H\), and conversely a real eigenvalue of an element of \(A_0^{-1}H\) produces a singular matrix on the affine hyperplane.

Over \(\R\), every subspace of dimension at least \(\binom{n}{2}+2\) is spanned by its singular elements. Indeed, a trivial-spectrum complement of dimension \(\binom{n}{2}+1\) would meet the symmetric matrices nontrivially, and a nonzero real symmetric matrix has a nonzero real eigenvalue. The bound is sharp: \(\R I\oplus\operatorname{Skew}_n\) has dimension \(\binom{n}{2}+1\), and \(I+S\) is invertible for every real skew-symmetric \(S\).

If \(n\ge 3\) is odd, then \(V\) fails to be spanned by its singular elements if and only if \(\Sigma_V\) is a linear hyperplane of \(V\). The determinant, restricted to \(V=\R A_0\oplus H\), is a polynomial of odd degree \(n\) on each line \(A_0+\R h\), so it has a real root, which the trivial-spectrum condition forces to be \(t=0\). Thus every matrix of \(H\) is singular.

For \(n=2\): every subspace of dimension at least \(3\) is spanned by its singular elements, and a \(2\)-dimensional subspace is spanned by its singular elements if and only if \(\det|_V\) is identically zero or indefinite.

The general-field form of the dimension bound, and the classification of the equality case \(\dim V=\binom{n}{2}+1\), are quotations from Quinlan and de Seguins Pazzis. The blind reconstruction did not clear them. A complete answer for \(n=3\), beyond the odd-dimensional statement above, is not claimed.

The same PDF as for Open Problem~3 contains these arguments: \texttt{source/paper/bb\_singular/bb\_singular.pdf}.
""",
    }

    pages["P252"] = {
        "restatement": r"""
Let \(p\) be a prime and let \(A,B\subseteq\mathbb{F}_p\). The additive energy is
\[
E(X,Y)=\#\{(x_1,y_1,x_2,y_2)\in X\times Y\times X\times Y:x_1+y_1=x_2+y_2\}.
\]
Bourgain's Theorem~C, in the normalization quoted by Bourgain--Dilworth--Ford--Konyagin--Kutzarova as their Proposition~3, says: if \(|A|\ge|B|\), then for some \(c_0>0\),
\[
\sum_{b\in B}E(A,bA)\ll\Big(\min\Big(\frac{p}{|A|},\,|B|\Big)\Big)^{-c_0}|A|^3|B|.
\]
The sum runs over \(b\in B\), and \(bA=\{ba:a\in A\}\). They ask for the best possible \(c_0\). The same paper records an extension of the shape of the inequality to the range \(|A|<|B|\).

The example \(A=B=\{1,\dots,\lfloor\sqrt{p}\rfloor\}\) gives the upper constraint \(c_0<1\). A larger \(c_0\) is a stronger upper bound.
""",
        "previous": r"""
The question is stated in Bourgain--Dilworth--Ford--Konyagin--Kutzarova, Duke Math.\ J.\ 159 (2011), and in Bourgain, Geom.\ Funct.\ Anal.\ 18 (2009). No paper through 5~December 2026 determines the optimal \(c_0\).

The hostile audit of the later argument checked the published exponents and corrected one citation:
\begin{itemize}
\item Murphy--Petridis, arXiv:1701.01635, prove \(\sum_{\xi\in X}E^+(A,\xi A)\ll|A|^3|X|^{2/3}\) for \(|A|\ll p^{2/3}\) and \(|X|\le|A|^3\). That is \(c_0=1/3\) in that range. The audit says the correct pointer is their Lemma~13 (TeX label \texttt{lem:3}), not ``Lemma~3''.
\item Earlier explicit values, all unconditional and in various ranges: \(1/4\) (Rudnev, as reported by Petridis), \(1/308\) and \(1/2240\) (Glibichuk), and \(1/10430\) (Bourgain--Glibichuk), the constant quoted by BDFKK.
\item Ford--Kutzarova--Shakan (2022) and the STOC version of BDFKK both entertain the possibility that every \(c_0<1\) works.
\end{itemize}
The real-variable analogue of the lower-bound example below, at every scale, is already in Guth--Silier, arXiv:2112.00306. The audit requires the novelty claim to be narrowed to the prime-field consequence for Theorem~C.
""",
        "progress": r"""
\textbf{Label: conditional on Lewko's sharp prime-field Szemer\'edi--Trotter theorem (arXiv:2609.27023v3).}

There is no coordinator file \texttt{AUDIT.md}. A hostile audit (\texttt{AUDITOR1.md}) and an independent blind reconstruction (\texttt{BLIND1.md}) both rated the two theorems below valid. The conditional theorem is only as strong as the unrefereed incidence input. The unconditional obstruction does not use that input.

The incidence theorem used, Lewko, arXiv:2609.27023v3, inequality (main-prime), is: for a prime field,
\[
I(P,L)\le 3\big(|P|\,|L|\big)^{2/3}+|P|+|L|+\frac{|P|\,|L|}{p},
\]
with no size restriction. Miao--Xie, arXiv:2609.35190v2, give the same shape with an absolute implied constant. Both are unrefereed. The auditor read the argument of Lewko's inequality and rated the quotation valid; that is not a refereeing of the preprint.

\begin{theorem}[conditional upper bound]
Assume that incidence bound. For every prime \(p\) and all nonempty \(A\subseteq\mathbb{F}_p\), \(B\subseteq\mathbb{F}_p^\times\),
\[
\sum_{b\in B}E(A,bA)\le 167\,|A|^3|B|^{1/2}+8\,|A|^3+2\,|A|^2|B|+2\,|A|^4|B|/p.
\]
With \(M'=\min(|A|,|B|,p/|A|)\),
\[
\sum_{b\in B}E(A,bA)\le 179\,M'^{-1/2}\,|A|^3|B|.
\]
For \(|A|\ge|B|\) this is Theorem~C with \(c_0=1/2\) and constant \(179\), with no restriction on the sizes.
\end{theorem}

\begin{theorem}[unconditional obstruction]
Let \(m\ge 2\), \(N\ge m^2\) and let \(p>Nm^2\) be prime. Take \(A=\{1,\dots,N\}\) and
\[
B=\{xy^{-1}\bmod p:1\le x,y\le m,\ \gcd(x,y)=1\}.
\]
Then \(|A|\ge|B|\), \(\min(p/|A|,|B|)=|B|\), and
\[
\sum_{b\in B}E(A,bA)\ge 0.0744\,|A|^3|B|^{1/2}.
\]
Hence no \(c_0>1/2\) is admissible.
\end{theorem}

Together: if the incidence theorem holds, the best \(c_0\) is exactly \(1/2\). Unconditionally, \(c_0\le 1/2\).

\paragraph{Sketch.}
Put \(P=A\times A\subseteq\mathbb{F}_p^2\). The sum \(\sum_b E(A,bA)\) equals the sum of \(|\ell\cap P|^2\) over lines whose direction lies in \(B\). Rich lines are counted by the incidence theorem, and a layer-cake sum of those counts produces the square-root factor. The lower bound is an explicit geometric progression of slopes: for \(p\) larger than \(Nm^2\) there is no wrap-around, the ratios \(x/y\) are distinct, and \(E(A,(x/y)A)\) is a product of two interval lengths, at least a constant times \(N^3/\max(x,y)\). Summing over the Farey set of denominators at most \(m\) produces \(|B|^{1/2}\).

No compiled paper PDF for this argument is in the snapshot. The records are \texttt{source/targets/bdfkk-c0/AUDITOR1.md} and \texttt{BLIND1.md}.
""",
    }

    pages["P299"] = {
        "restatement": r"""
Identify \(0\le x<2^n\) with its binary digits \((x_0,\dots,x_{n-1})\in\{0,1\}^n\), where \(x=\sum_j x_j 2^j\). A function \(f\) on the cube is monotone if \(x_j\le y_j\) for every \(j\) implies \(f(x)\le f(y)\). Let \(\Lambda\) be the von Mangoldt function, with \(\Lambda(0)=0\), and write
\[
\mu(f)=2^{-n}\lvert f^{-1}(1)\rvert
\]
for the mean of a Boolean \(f\) over the whole cube. All primes but \(2\) are odd, so one extends a monotone function on the odd subcube \(\{x_0=1\}\) by zero; the extension is monotone, and \(\mu\) is the mean of that extension.

Bourgain's theorem in the journal is a lower bound: if \(f\) is monotone, supported on the odds, and \(\mu(f)>c>0\), then
\[
\sum_{0<x<2^n}\Lambda(x)\,f(x)>2\big(1-o(1)\big)\,2^n\,\mu(f).
\]
The mean of \(\Lambda\) on the odds is \(2+o(1)\), so decorrelation would give the two-sided formula \(2^{n+1}\mu\). On p.~298 he writes that (1.1) is only a lower bound, that an asymptotic formula in this generality is not obvious, and that he leaves it as an open problem.

The Walsh functions are \(w_S(x)=\prod_{j\in S}(1-2x_j)\) for \(S\subseteq\{0,\dots,n-1\}\), and \(\hat g(S)=2^{-n}\sum_x g(x)w_S(x)\).
""",
        "previous": r"""
The lower bound above is Bourgain, J.\ Anal.\ Math.\ 124 (2014), Theorem~1; the arXiv version (arXiv:1211.6760) has a weaker constant. Asymptotic formulas were already known for intervals, for subcubes (prescribed binary digits), and for thresholds of the binary digit sum near \(n/2\). The general monotone case was open on 5~December 2026.

The proof of the lower bound uses a smallness statement for the low-degree Walsh mass of \(\Lambda\), Proposition~2 of the paper. In the normalization of the arXiv text: if \(n_0<n^{4/7}(\log n)^{-2}\), then for large \(n\),
\[
\sum_{\substack{|S|\le n_0\\ S\neq\emptyset,\{0\}}}\lvert\hat\Lambda(S)\rvert^2<e^{-n^{3/7}}.
\]
The journal pages that would contain the proof of this proposition were not available for the audit. The proposition is treated as a hypothesis. It is the same hypothesis Bourgain's own theorem depends on.
""",
        "progress": r"""
\textbf{Label: conditional on Bourgain's Proposition~2.}

\texttt{source/targets/monotone-pnt/AUDIT.md} records Theorem~A, conditional on that proposition, as proved: hostile audit valid, blind reconstruction valid, and a second hostile audit valid for the random-restriction proof that became the primary argument. The error constant in the audit is \(6\). An unconditional floor on the error was added in the paper and was re-audited; the audit calls that floor proved. The asymptotic formula itself is not unconditional.

Write \((P2)\) for the hypothesis that the Walsh tail above, up to degree \(n^{4/7}(\log n)^{-2}\), is \(<e^{-n^{3/7}}\) for all large \(n\).

\begin{theorem}[conditional asymptotic formula]
Assume \((P2)\). For every large \(n\) and every monotone \(f:\{0,1\}^n\to\{0,1\}\) supported on the odd integers,
\[
\Big\lvert\sum_{0<x<2^n}\Lambda(x)f(x)-2^{n+1}\mu(f)\Big\rvert
\le 6\cdot 2^n\,n^{-1/14}(\log n)^3.
\]
There is no density assumption. The threshold \(n_1\) depends on the threshold in \((P2)\) and on the prime number theorem, and may be ineffective.
\end{theorem}

\begin{theorem}[decorrelation, unconditional]
On the cube \(\{0,1\}^m\), for \(G\ge 0\), monotone \(F\) with values in \([0,1]\), and \(\delta\in[0,1]\),
\begin{align*}
\big\lvert\mathbb{E}[GF]-\mathbb{E} G\,\mathbb{E} F\big\rvert
&\le\tfrac12\,\mathbb{E}[G]\big((1+\delta^2)^m-1\big)^{1/2}\\
&\qquad+\tfrac12\Big(\sum_{T\neq\emptyset}(1-\delta)^{|T|}\hat G(T)^2\Big)^{1/2}.
\end{align*}
If \(\delta^2 m\le 1\), the first term is at most \(\mathbb{E}[G]\,\delta\sqrt{m/2}\).
\end{theorem}

The conditional theorem applies this inequality to a smoothed von Mangoldt function. Monotonicity lets one replace \(f\) by a function of a randomly restricted cube; \((P2)\) kills the Walsh mass of \(\Lambda\) up to degree about \(n^{4/7}\); the prime number theorem controls the mean. A second argument, also audited, compares Bourgain's down-shadow with an up-shadow and gives the error \(O\big(2^n\sqrt{I(f)}\,n^{-2/7}\log n\big)\), where \(I(f)\) is the total influence. For monotone \(f\) one has \(I(f)\le\sqrt{n}\).

\begin{proposition}[error floor, unconditional]
For \(n\ge 250\), some explicit monotone \(f\) supported on the odds has error at least \(2^n/(10\sqrt{n})\). More precisely, one of two explicit sets has error at least \((1+o(1))\,2^n/\sqrt{2\pi n}\). The proof uses only Chebyshev's bound on the middle binomial coefficient. So, with or without Proposition~2, the error cannot be \(o(2^n/\sqrt{n})\).
\end{proposition}

Extensions to unate functions and to functions with few negations were rated valid by the first audit, conditionally on \((P2)\), and were not blind-reconstructed. They are not stated as theorems here.

Bourgain's per-pair sieve bound in the arXiv text, display~(3.4), is not uniform. Only an average over pairs is used, and that average is proved. The pointwise form should not be quoted as a theorem.

The full write-up is \texttt{source/paper/monotone\_pnt/monotone\_pnt.pdf}. The audit marks that PDF as final.
""",
    }

    pages["P328"] = {
        "restatement": r"""
Let \(\|\,\cdot\,\|\) be a norm on \(M_2(\R)\cong\R^4\). The statements are independent of the choice up to the value of the implied constant, because any two norms are comparable and the counting function is monotone. The Frobenius norm is the one used in the proofs. Set
\[
S_N=\{\gamma\in\mathrm{SL}_2(\Z):\ \|\gamma\|<N\}
\]
and write \(E(A)\) for the additive energy
\[
E(A)=\#\{(a,b,c,d)\in A^4:a+b=c+d\}.
\]
The conjecture of Bourgain and Kontorovich (Discrete Analysis 2018:6, arXiv:1310.7190, \S6) is that the energy is as small as a four-term arithmetic progression count allows:
\[
E(S_N)\ll_\varepsilon N^{4+\varepsilon}\qquad\text{for every }\varepsilon>0.
\]
The trivial bound, from \(|S_N|\ll N^{2+\varepsilon}\) and the observation that three elements determine the fourth up to a divisor, is \(E(S_N)\ll_\varepsilon N^{5+\varepsilon}\). Their Theorem~1.32 removes a small exceptional set: for every small \(\kappa>0\) there is \(S_N'\) with \(|S_N\setminus S_N'|<N^{2-\kappa}\) and \(E(S_N')\ll N^{4+2\kappa+\varepsilon}\).
""",
        "previous": r"""
On 5~December 2026 the full-ball bound in print was the trivial \(N^{5+\varepsilon}\). Nothing with an exponent strictly below \(5\), for the whole ball \(S_N\), was found. The excised bound of Bourgain--Kontorovich is the published substitute for the conjecture. The cone decoupling used below is Guo--Oh, Math.\ Proc.\ Cambridge Philos.\ Soc.\ 168 (2020), Theorem~1.2.
""",
        "progress": r"""
\textbf{Label: verified (passed hostile audit and blind reconstruction) for the exponent \(13/3\). The endpoint \(4+\varepsilon\) is claimed, audit pending.}

\texttt{source/targets/sl2-energy/AUDIT.md} records as proved:
\begin{itemize}
\item \(E(S_N)\ll_\varepsilon N^{13/3+\varepsilon}\) for the full ball, in any norm;
\item \(N^4\ll E(\Gamma\cap B_N)\ll_\varepsilon N^{4+\varepsilon}\) when \(\Gamma\) is the norm-one group of an order in a quaternion division algebra over \(\Q\), split at infinity, and the same shape for commensurable groups, conjugates, and the cocompact arithmetic Fuchsian groups obtained from totally real fields;
\item for non-cocompact arithmetic groups, only the upper bound \(N^{13/3+\varepsilon}\);
\item the only rational lines on the quadric sections \(\{g:M-g\in\mathrm{SL}_2(\Z)\}\) occur for \(\det M\in\{0,4\}\), and those classes contribute \(N^{3+o(1)}\).
\end{itemize}
The hostile audit closed a gap in the application of Guo--Oh's hypothesis (A) to the determinant cone, with explicit constants (\(\delta\le 10^{-4}\)). The blind reconstruction is valid and gives a second proof by a weighted inequality. A remark in the blind reconstruction, not audited as a separate theorem, extends the excised Bourgain--Kontorovich bound from a small \(\kappa\) to every \(\kappa\in(0,1)\), with exponent \(4+\kappa+\varepsilon\).

\paragraph{Sketch of the \(13/3\) bound.}
Cut \(S_N\) into \(O(\log N)\) dyadic shells. On a shell, excise the matrices that lie on rich cosets of unipotent subgroups, in layers indexed by a density parameter \(\kappa\). A layer at level \(\kappa\) has spacing about \(N^{1-\kappa}\), hence \(\lesssim N^{2-\kappa}\) points, and each decoupling slab holds \(\lesssim N^\kappa\) of them. Cone decoupling costs \(N^{4+\kappa}\) on that layer. The deep set beyond a level \(\kappa_*\) has \(\lesssim N^{2-\kappa_*}\) points, and the representation function \(\max_{M\neq 0}r(M)\ll N^{1+\varepsilon}\) costs \(N^{5-2\kappa_*}\). The maximum of \(N^{4+\kappa_*}\) and \(N^{5-2\kappa_*}\) is minimized at \(\kappa_*=1/3\), which is \(N^{13/3}\). Both inputs are sharp separately: the cone decoupling exponent is sharp, and \(r(2I)\gg N\log N\).

\paragraph{The endpoint, not audited.}
An alternate argument claims the full conjecture \(E(S_N)\ll_\varepsilon N^{4+\varepsilon}\). Every matrix lies on a canonical line \(\{B:Bx=Ax\}\) for a short primitive vector \(x\) given by Minkowski's theorem. The shell splits into layers according to the lengths of \(x\) and \(Ax\). The same cone decoupling is applied at two scales on each layer; the product of the two bounds is \(N^{8}\), so the minimum is \(N^{4+\varepsilon}\). The author's own header on that write-up says it is not proved until a hostile audit and a blind reconstruction are both recorded in \texttt{AUDIT.md}. A blind reconstruction of this two-scale argument was rated valid. No hostile audit of it is in the snapshot, and \texttt{AUDIT.md} does not include it. The endpoint stays \textbf{claimed, audit pending}.

No compiled paper PDF for this target is in the snapshot.
""",
    }

    pages["P369"] = {
        "restatement": r"""
Let \((\Omega,\mu)\) be a probability space. A system \(\phi_1,\dots,\phi_n\in L^2(\mu)\) is orthonormal and \(\psi_2(C)\) when
\[
\Big\|\sum_j a_j\phi_j\Big\|_{\psi_2}\le C\Big(\sum_j|a_j|^2\Big)^{1/2}
\]
for all scalars \(a_j\), with \(\|F\|_{\psi_2}=\inf\{t>0:\mathbb{E}\exp(F^2/t^2)\le 2\}\) (Orlicz norm; the choice of the constant \(2\) only changes \(C\) by a factor). The system is uniformly bounded by \(M\) when \(\|\phi_j\|_\infty\le M\).

Let \(r_j\) be independent random signs, and let \(x_j\) be vectors in a normed space \(X\). Bourgain and Lewko prove
\[
\int\Big\|\sum_j\phi_j\,x_j\Big\|\,d\mu
\lesssim CM\int\Big\|\sum_j r_j\,x_j\Big\|.
\]
Problem~10.3 asks whether, for an orthonormal \(\psi_2(C)\) system that is uniformly bounded by \(M\), this inequality reverses: whether a finite constant \(K=K(C,M)\), independent of \(n\), of the system, and of the vectors, satisfies
\[
\mathbb{E}\Big\|\sum_j r_j x_j\Big\|
\le K\int\Big\|\sum_j\phi_j x_j\Big\|\,d\mu.
\]
The scalar case \(X=\R\) is not a counterexample. The vectors have to be allowed to lie in an arbitrary normed space. A note added to the paper records that an affirmative answer would imply that a Rademacher--Sidon system has Sidon two-fold and three-fold tensors. That tensor question is not settled by a negative answer to the literal inequality.
""",
        "previous": r"""
Problem~10.3 is stated in Bourgain--Lewko, Ann.\ Inst.\ Fourier 67 (2017), arXiv:1504.05290. The status search on 5~December 2026 found no published answer. Pisier proved that the two-fold tensor of a \(\psi_2\) orthonormal system is Sidon, which is a different statement (their Problem~10.2). The same paper of Bourgain--Lewko contains orthonormal \(\psi_2\) systems that fail to be Sidon, with \(\|\sum a_j\phi_j\|_\infty\lesssim(\log n)^{-1/2}\sum|a_j|\).
""",
        "progress": r"""
\textbf{Label: verified (passed hostile audit and blind reconstruction).}

\texttt{source/targets/sidon-ave/AUDIT.md} records the status PROVED. The hostile audit is valid, with eleven minor fixes, and the blind reconstruction is valid. The literal Problem~10.3 has a negative answer.

\begin{theorem}
For every \(n\ge 2\) there is a real orthonormal system of \(n\) functions, bounded by \(\sqrt{2}\), satisfying the \(\psi_2\) condition with constant \(4/\sqrt{3}\), and vectors in a unit ball of \(\ell_\infty^m\) with \(m\le n\), such that the best reverse constant is at least
\[
0.08385\sqrt{\log_2 n}\ge 0.1007\sqrt{\ln n}.
\]
The complex form of the same system has \(\psi_2\) constant \(\sqrt{128/15}\). No finite \(K(C,M)\) works for all \(n\) and all normed spaces.
\end{theorem}

The matching upper bound of order \(\sqrt{\log n}\) is known for this family, and in general one has the following audited bounds. In a Hilbert space, in \(L^p\) for \(1\le p\le 2\), and for scalars, the reverse constant is at most \(\sqrt{2}\,C^2\). On real \(\ell_\infty^m\) it is at most \(2C^2\sqrt{\ln(2m)}\), which is sharp in \(m\) up to the constant because of the theorem above. For a general normed space,
\[
K_n(C,M)\le\min\Big(M\sqrt{n},\ 2C^2\sqrt{(n+1)\ln 2}\Big)
\]
in the real case, and with \(4C^2\) in place of \(2C^2\) in the complex case. The conjecture that the true order is \(\sqrt{\log n}\) for every system is stated in the write-up and is not proved.

\paragraph{Sketch.}
The system is a sequence of independent copies of a stopped random walk, tested against a Walsh--Hadamard matrix of signs, with the vectors equal to the coordinate basis of \(\ell_\infty^m\). The \(\psi_2\) bound and orthonormality are computed directly. The Rademacher side sees the \(\ell_\infty\) norm of a random sign vector, of size about \(\sqrt{\log m}\), while the orthonormal side stays bounded. A second proof, also audited, derives a qualitative negative answer from the non-Sidon \(\psi_2\) systems already constructed by Bourgain and Lewko: a uniform reverse inequality would force every bounded \(\psi_2\) orthonormal system to be Sidon.

The failure persists inside systems that are Sidon for real coefficients, with Sidon constant \(1\). The weaker converses that would bear on the two-fold and three-fold tensor question are formulated in the notes and left open. The deduction ``a negative answer to Problem~10.3 kills the tensor question'' is false, because that deduction used the literal inequality in the wrong direction.

The TeX of a write-up is \texttt{source/paper/sidon\_ave/sidon\_ave.tex}. No compiled PDF of that write-up is in the snapshot. The constants above are those certified in \texttt{AUDIT.md}, after the minor fixes (in particular the constant \(0.08385\), not a larger provisional value).
""",
    }

    pages["P417"] = {
        "restatement": r"""
For an integer \(\lambda\ge 1\) and a dimension \(n\ge 3\), write \(N_n(\lambda)\) for the number of \((n-1)\)-tuples of lattice points on the sphere of radius \(\sqrt{\lambda}\) in \(\Z^n\) that all lie in some common cap of Euclidean radius \(\lambda^{1/(2(n-1))}\):
\begin{align*}
N_n(\lambda)=\#\big\{(x^1,\dots,x^{n-1})\in(\Z^n)^{n-1}:\
&|x^i|^2=\lambda\text{ for all }i,\\
&|x^i-x^j|<\lambda^{1/(2(n-1))}\text{ for all }i\neq j\big\}.
\end{align*}
The conjecture of Bourgain and Demeter, display~(11) of the paper, is that for every \(\varepsilon>0\),
\[
N_n(\lambda)\ll_\varepsilon\lambda^{(n-2)/2+\varepsilon}.
\]
They prove it for \(n=4\). The case \(n=3\) is earlier (Bourgain--Rudnick--Sarnak). For \(n=5\) the conjectured bound is \(\lambda^{3/2+\varepsilon}\), and the trivial bound recorded in the notes is \(\lambda^{7/4+\varepsilon}\).

The exponent \((n-2)/2\) is the size of the full sphere: the representation number \(r_n(\lambda)\) is already of that order on average, and for \(n=5\) the diagonal tuples give \(N_5(\lambda)\ge r_5(\lambda)\gg\lambda^{3/2}\). The \(\varepsilon\) cannot be removed from the conjecture by a power saving.
""",
        "previous": r"""
Proved before this project: \(n=3\) (Bourgain--Rudnick--Sarnak, 2017) and \(n=4\) (Bourgain--Demeter, 2020, the paper cited above). The search through 5~December 2026 found no proof, claim, or restatement of the case \(n\ge 5\).

The \(n=4\) argument uses local densities of \(4\times 4\) Gram matrices represented by the identity form. Those densities are quoted from Bourgain--Demeter, Int.\ Math.\ Res.\ Not.\ (2015), Propositions~4.2 and~4.6. The constructor records a gap at the prime \(2\): the Hensel step in that paper needs a Jacobian that vanishes identically at \(p=2\). The gap is in an input to the published \(n=4\) proof. It is not hidden below.
""",
        "progress": r"""
\textbf{Label: claimed, audit pending.}

The constructor claims the case \(n=5\), and a second proof of the case \(n=4\) that does not use the Chinese-remainder count of Bourgain--Demeter. A killer report says that every load-bearing step survives, including a \(2\)-adic lemma meant to replace the missing Jacobian. No hostile audit and no blind reconstruction are in the snapshot. There is no \texttt{AUDIT.md}. The claims are not proved.

\begin{quote}
\textbf{Claim.} For every \(\varepsilon>0\) and every integer \(\lambda\ge 1\),
\[
N_5(\lambda)\ll_\varepsilon\lambda^{3/2+\varepsilon}.
\]
The argument is unconditional modulo classical inputs that the constructor lists as cited: Siegel's mass formula for the pairs of signatures \((m,n)=(5,4)\) and \((5,2)\); point counts for quadrics over \(\mathbb{F}_p\); Banaszczyk's transference theorem; splitting of primes in quadratic fields; the divisor bound; Hermite and Smith forms over the \(p\)-adics.
\end{quote}

The steps, as claimed and not audited, are: reduce a close tuple to a Gram matrix; bound the number of representations of that Gram matrix by the mass formula and a local-density estimate that is uniform in the matrix and includes \(p=2\); away from a bad plane, bound the gcd of the last column by a character sum and transference; switch rows so that the bad planes of the several choices meet only on degenerate tuples; estimate the degenerate tuples (coincidences, rank \(2\) and \(3\)) by a lower-dimensional mass formula, a circle lemma, and a complement. The bookkeeping is aimed at \(\lambda^{3/2+\varepsilon}\).

The killer's numerical counts, up to \(\lambda\) about \(4\cdot 10^6\), are consistent with this power and are not a proof. The \(2\)-adic lemma is part of the claim. It also supplies a substitute for the \(p=2\) input of the published \(n=4\) theorem; the constructor gives a separate \(n=4\) argument that does not rely on the gapped paragraph. Neither substitute has been audited.

No compiled paper PDF for this claim is in the snapshot. The records are \texttt{source/targets/siegel-caps/CONSTRUCTOR.md} and \texttt{KILLER.md}.
""",
    }
    return pages


PAGES = _pages()
