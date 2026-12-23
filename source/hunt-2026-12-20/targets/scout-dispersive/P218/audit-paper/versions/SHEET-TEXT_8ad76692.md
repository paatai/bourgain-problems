# SHEET-TEXT: P218 (22 December 2026, version of 15:45 UTC, after the referee report)

Written by the AI agent that writes the paper `papers/p218-eigenvalues-anderson-model-nonresonance.tex`. Proposal only: no sheet and no status file was changed. The LaTeX uses only macros that the sheet already defines. It was compiled in a scratch copy of the sheet (5 pages, no overfull lines, all pages looked at). The wording follows Section 7 of AUDIT.md, Section 7 of AUDIT2.md and Sections 8 and 10 of AUDIT3.md. The fixes S1 to S4 of AUDIT-PAPER-EIGENVALUES.md are entered word for word.

## 0. For the coordinator, before the texts are used

1. **What passed which check.** The label and the last paragraph of (a) say it. Complete blind reconstructions exist for part 1 and part 3 (BLIND.md, BLIND3.md). Attempts at an independent reconstruction of the other parts were stopped by the platform before they gave a result; they were not repeated, and none is planned. After that the whole paper and this text were audited (AUDIT-PAPER-EIGENVALUES.md: all theorems and proofs VALID as printed; the paper VALID WITH MINOR FIXES, which are entered). The referee is not independent for his own remarks R0, R1, R2 and R5, that is, for Theorem 2 of the sheet and for the exponents in Theorem 3 of the sheet; there the independent check is AUDIT-R0.md.
   - Theorem 1 of the sheet (= Theorem 1 and Corollary 2 of the paper; part 1): audit (AUDIT.md) for everything; blind reconstruction (BLIND.md) for Theorem 1 of the paper and, in Corollary 2, for the linear independence over Q and the first bound in (i). The algebraic independence, the inhomogeneous bound in (i), and (iii), (iv) were not in the statement for the reconstruction. They are short consequences of Theorem 1(c) and were only audited.
   - Theorem 2 of the sheet (= Theorem 3(i),(ii) of the paper; R5 of AUDIT2.md): found by the auditor of part 2, checked by the second auditor (AUDIT-R0.md, Part 2: VALID). No blind reconstruction.
   - Theorem 3 of the sheet (= Theorem 4(ii) of the paper, exponents of R0): audited, and R0 to R2 checked by the second auditor (AUDIT-R0.md, Part 1: VALID). No blind reconstruction.
   - The result on the nonlinear equation (= Theorem 7 of the paper; part 3): audit (AUDIT3.md) and blind reconstruction (BLIND3.md, all three parts) for a fixed potential with the necessary properties, and for data around the origin. The sheet text claims no more than that. That almost every potential has the property (P3) rests on Theorem 5(iii) of the paper: audited, no blind reconstruction.
2. **Exponents.** The text has the audited exponent \(T>d(2m+5)\). The optional improvements of AUDIT-R0.md, 2.5, are not used, neither here nor in the paper.
3. **Status.** The text is written for the case that P218 stays OPEN. The half disk then rests on the Diophantine part only (Theorems 1 and 2). The text next to the disk is in (c). It names the localized regime and says that almost-periodic solutions are open.
4. **Exact solutions.** State at 15:37 UTC, as told by the coordinator: the paper for small hopping has passed two hostile audits, and its Theorem A also a blind reconstruction. SHEET-TEXT-5.md joins the results of all three papers; if it is used, it replaces (a) and (c) of this file, and the list (b) stays in use. This file describes the eigenvalue paper alone. If one of the two papers on exact almost-periodic solutions (`p218-almost-periodic-solutions-random-nls`, `p218-almost-periodic-solutions-small-hopping`) passes its checks, three places change: the last sentence of the second paragraph, the end of "Related result on the nonlinear equation", and the paragraph "What these results leave open". Replacement texts are in (e). The label and the status would then have to be decided again. The texts never say that the bounds for the eigenvalues are necessary for almost-periodic solutions.
5. The number of pages (35) is that of the version of the paper after the referee report. It must be compared again if the paper changes.

## (a) Section "Our progress" (replaces everything from `\section{Our progress}` up to the line "Prepared with ...")

```latex
\section{Our progress}
\textbf{Label: partial progress on the Diophantine part of the question. Theorem~1 is verified (passed hostile audit and blind reconstruction). Theorems~2 and~3 passed only a hostile audit; there is no blind reconstruction of them.}

Results of 22~December 2026. In the localized regime we prove a Diophantine property for all finite sets of eigenvalues at once, with a loss that is polynomial in the localization centres. Exact almost-periodic solutions of the nonlinear equation are not constructed here.

\emph{Setting.} Let \(H=\varepsilon\Delta+V\) on \(\Z^d\), \(d\ge1\), with a fixed real \(\varepsilon\ne0\) and independent random variables \(V_x\). An eigenvalue is a number with an eigenfunction in \(\ell^2(\Z^d)\). For \(k\in\Z^m\) and distinct eigenvalues \(E_1,\dots,E_m\) let \(k\cdot E=k_1E_1+\dots+k_mE_m\).

\emph{Theorem 1 (every finite set of eigenvalues, without bounds).} Let the law of every \(V_x\) be absolutely continuous. Then almost surely the following holds for all \(m\) and all distinct eigenvalues \(E_1,\dots,E_m\) of \(H\) with eigenfunctions \(\psi_1,\dots,\psi_m\). The functions \(|\psi_1|^2,\dots,|\psi_m|^2\) are linearly independent. The numbers \(E_1,\dots,E_m\) are algebraically independent over \(\Q\). For every \(\tau>m-1\) there is \(\gamma>0\) with \(|k\cdot E|\ge\gamma|k|^{-\tau}\) for all \(k\in\Z^m\setminus\{0\}\). More generally, for every Lebesgue null set \(B\subset\R^m\) almost surely no \(m\)-tuple of distinct eigenvalues belongs to \(B\).

Localization is not assumed, and the laws may be different and unbounded. The number \(\gamma\) depends on \(V\) and on the eigenvalues, and nothing is said about its size. For some singular laws the last statement is false.

For the next two theorems the \(V_x\) have densities that are bounded by a common constant and vanish outside a common bounded interval.

\emph{Theorem 2 (localized regime).} Suppose that \(H\) has localized eigenfunctions in the usual sense (pure point spectrum and exponential decay of the eigenfunction correlator). This is known for independent and identically distributed \(V_x\) as above for \(d=1\) and every \(\varepsilon\ne0\), and for \(d\ge2\) and small \(|\varepsilon|\). A centre of an eigenfunction is a site where its modulus is maximal. Let \(m\ge1\), \(\tau>m-1\) and \(T>d(2m+5)\). Then almost surely there is \(\gamma>0\) such that
\[
|k_1E_1+\dots+k_mE_m|\ge\gamma\,|k|^{-\tau}\bigl(1+\max_j|x_j|\bigr)^{-T}
\]
for all \(k\in\Z^m\setminus\{0\}\) and all distinct eigenvalues \(E_1,\dots,E_m\) of \(H\) with centres \(x_1,\dots,x_m\). The probability that the best \(\gamma\) is smaller than \(g\) is at most \(Cg^s\) for every \(s<\frac14\), where \(C\) depends on \(s,m,\tau,T\) and on the model. There is also a form for all \(m\) at once: for a constant \(C\) that depends only on the model, almost surely there is \(g>0\) such that
\[
|k_1E_1+\dots+k_mE_m|\ge g\,e^{-Cm^{d+1}\log(m+1)}\bigl(|k|\,(1+\max_j|x_j|)\bigr)^{-Cm}
\]
for all \(m\), all \(k\in\Z^m\setminus\{0\}\) and all distinct eigenvalues.

\emph{Theorem 3 (finite boxes, no localization needed).} Let \(m\ge1\) and \(s<1/(m^2+m+1)\). For all large cubes \(\Lambda\) and all Borel sets \(B\subset\R^m\), the probability that some \(m\)-tuple of distinct eigenvalues of the restriction of \(H\) to \(\Lambda\) belongs to \(B\) is at most \(C|\Lambda|^{4m+1}|B|^s\). The constant \(C\) and the necessary size of the cubes depend on \(m\) and \(s\).

\emph{Related result on the nonlinear equation.} Let \(H\) be as in Theorem~2. For almost every \(V\) and at fixed \(\varepsilon\), solutions of \(iu_t=Hu+\lambda|u|^{2p}u\) with exponentially localized data stay localized for \(|t|\le|\lambda|^{-M}\), for every \(M\), if \(|\lambda|\) is small enough depending on \(V\), \(M\) and the size and the position of the data. There are approximate almost-periodic solutions to every finite order; exact ones are not constructed here. The proof is a normal form that uses a weaker version of Theorem~2. For a fixed potential with the necessary properties the proof passed a hostile audit and a blind reconstruction. That almost every potential has these properties rests on the part that was only audited.

\emph{Ideas of the proofs.} In a cube of side \(L\) there are \(L^d\) independent values of the potential, but for given \(V\) the solutions of the eigenvalue equation in the cube are determined by \(O(L^{d-1})\) numbers. A linear relation between the squares \(|\psi_j|^2\) would be a polynomial identity in independent variables, and this is impossible for distinct eigenvalues. This gives Theorem~1. A quantitative version, together with a bound for negative moments of the Green function, shows that \(\sum_jc_j|\psi_j(y)|^2\) is not small at some site \(y\). Then one moves the eigenvalues by changing \(V_y\) (Theorem~2), or \(m\) values of the potential at the same time (Theorem~3, with a determinant bound of Aizenman and Warzel).

\emph{Credit and what was known.} The bounds of Wegner (one eigenvalue) and Minami (two close eigenvalues) are classical; our proof uses the form of J.-M.~Combes, F.~Germinet and A.~Klein (J. Stat. Phys. 135 (2009) 201--216, Theorem~2.3). For differences of two eigenvalues in the localized regime there is a better bound of F.~Nakano (2006), for special tuples a bound of Liu and Wang (2024), and for square roots of eigenvalues a bound of De Roeck, Huveneers and Pro\'sniak (2025); see the list of previous results. That all eigenvalues are simple and that eigenfunctions have no zeros is due to B.~Simon (Rev. Math. Phys. 6 (1994) 1183--1185). Localization for \(iu_t=Hu+\lambda|u|^{2p}u\), \(d=1\), at fixed \(\varepsilon\) was known for times of order \(\lambda^{-2}\) (S.~Fishman, Y.~Krivolapov, A.~Soffer, J. Stat. Phys. 131 (2008) 843--865). Apart from the special tuples of Liu and Wang, and from a bound of V.~Chulaevsky and Y.~Suhov (Comm. Math. Phys. 283 (2008) 479--489, Theorem~2) that covers \(E_1+E_2-E_3-E_4\) for eigenvalues of finite boxes that are not all close to each other, we found no earlier proof of such bounds for linear combinations of three or more eigenvalues with \(\sum_jk_j=0\).

\emph{What the theorems do not say.} The constants are not explicit. Theorem~2 needs localization and says nothing about singular laws, for example the Bernoulli law. In the theorem on the nonlinear equation the threshold for \(\lambda\) depends on \(V\) and on the data, and for a given \(\lambda\ne0\) nothing is said about very long times.

\emph{What these results leave open.} Exact almost-periodic solutions of the nonlinear equation with infinitely many frequencies, which is the question of Bourgain and Wang; and the best exponents in Theorem~2. The bounds for the eigenvalues alone do not give such solutions.

{\sloppy The proofs are written up in the paper ``Non-resonance of the eigenvalues of the Anderson model, and long-time localization for the non-linear random Schr\"odinger equation at fixed hopping'' (35 pages, 2026, \texttt{papers/}\allowbreak\texttt{p218-}\allowbreak\texttt{eigenvalues-}\allowbreak\texttt{anderson-}\allowbreak\texttt{model-}\allowbreak\texttt{nonresonance.pdf} in the repository). It was generated by an AI system (Grok Bot using Grok Build). Theorem~1 passed a hostile audit and a blind reconstruction by other AI agents. (The statement for the reconstruction contained the linear independence of the eigenvalues over \(\Q\), not their algebraic independence; the latter follows at once from the last statement of the theorem.) Theorems~2 and~3 were audited by other AI agents. Attempts at an independent reconstruction of these parts were stopped by the platform before they gave a result; they were not repeated, and none is planned. The paper is not refereed, and no human has checked it.\par}
```

## (b) Additions to "Previous results" (three new items at the end of the list "Evidence")

```latex
\item\sloppy Added on 22~December 2026: lower bounds for small divisors made of Anderson eigenvalues were known in special cases. (1)~W.~Liu, W.-M.~Wang, "Nonlinear Anderson localized states at arbitrary disorder", Comm. Math. Phys. 405 (2024), 272, arXiv:2201.00173, Theorem 3.5: for \(d=1\), independent \(V_x\) with the same bounded density on \([0,1]\), and finitely many sites that are far from each other. With probability at least \(1-\epsilon\) there are lower bounds for \(|n\cdot\omega|\) and \(|n\cdot\omega+E|\), where \(\omega\) consists of eigenvalues with eigenfunctions near these sites and \(E\) is a further eigenvalue in a box; the size of \(|n|\) and of the box is bounded in terms of the coupling. For some combinations \(n\cdot\omega+E-E'\) with two further eigenvalues see their Theorems 2.5 and 2.6 (finite volume). (2)~W.~De~Roeck, F.~Huveneers, O.~A.~Pro\'sniak, "Long persistence of localization in a disordered anharmonic chain beyond the atomic limit", Comm. Math. Phys. 406 (2025), 155, arXiv:2308.11243, Theorem 5: for \(d=1\), even \(m\), non-zero integers \(\sigma_k\) with \(|\sigma_k|\le m\), and all \(m\)-tuples of different eigenvalues \(\nu_k^2\) in an interval \(\Lambda\), \(\mathbb P(\min|\sum_k\sigma_k\nu_k|\le\eta)\le C_m|\Lambda|^m\eta^{1/(2m(m+1))}\). This concerns the square roots \(\nu_k\), and the proof uses this. (3)~F.~Nakano, "The repulsion between localization centers in the Anderson model", J. Stat. Phys. 123 (2006), 803--810, arXiv:math-ph/0603029, Theorem 1.2: in the localized regime, eigenvalues with centres in a cube of side \(L\) have distances of at least about \(L^{-2d}\) (for a sequence of scales \(L\), up to a slowly varying factor).
\item\sloppy S.~Fishman, Y.~Krivolapov, A.~Soffer, "On the distribution of linear combinations of eigenvalues of the Anderson model", arXiv:0809.0121 (2008, not refereed), state a moment bound for \(1/|\sum c_iE_i|\) for \(d=1\) and the uniform law. As far as we can see the proof is incomplete, and the authors list the bound as an open problem in their survey of 2012 (see above).
\item\sloppy Related: H.~Cong, Z.~Liu, Z.~Zhang, J.~Zhao, "The existence of full dimensional KAM tori for infinite dimensional Hamiltonian systems without external parameters", J. Stat. Phys. 193 (2026), 132. They prove the existence of invariant tori of full dimension for every fixed \(V\), if \(\sum_jI_j^2\) is added to the Hamiltonian in action variables \(I_j\). We could read only the first two pages, and we do not see there that a hopping of fixed size is included.
```

I have read the cited places, except for the third item, where only the first two pages of the paper were accessible.

## (c) Text next to the half disk (ASCII)

> Localized regime only: for the Anderson model on Z^d (i.i.d. potential, bounded density of compact support), almost surely |k_1E_1+...+k_mE_m| >= gamma |k|^{-tau} (1+max|x_j|)^{-T} for all k != 0 in Z^m and all distinct eigenvalues E_j with centres x_j (tau > m-1, T > d(2m+5), gamma = gamma(V,m,tau,T) > 0). This is a result on the Diophantine half of the question; almost-periodic solutions of the non-linear equation stay open. AI-generated; audited by other AI agents, not reconstructed independently; not refereed.

Short form:

> Diophantine bounds for all finite sets of Anderson eigenvalues in the localized regime; almost-periodic solutions stay open (AI-generated, AI-audited, not refereed).

## (d) Sentences that should not be used

"The question of Bourgain and Wang is answered" (by this paper), "solves" or "settles" without the restrictions above; "the Diophantine property needed for KAM is proved"; "the Diophantine property is necessary for almost-periodic solutions"; "a step in the construction of almost-periodic solutions"; "the first Diophantine result for Anderson eigenvalues"; "improves De Roeck, Huveneers and Prosniak" (Theorem 2 says nothing about square roots); any text that hides the localized regime or that the work was made and checked by AI only.

## (e) Replacement texts, only if a paper on exact solutions has passed its checks

Last sentence of the second paragraph:

```latex
Exact almost-periodic solutions of the nonlinear equation are constructed, for small \(|\varepsilon|\), in two other papers of this project; one of them uses localization, but no arithmetic property of the eigenvalues, and the other one uses the bounds for the eigenvalues that are proved here.
```

End of the sentence on approximate solutions in "Related result on the nonlinear equation": "exact ones are the subject of the other papers." In "What these results leave open" delete the first item and the last sentence, and add what the paper on exact solutions leaves open (tori of full dimension, larger hopping). If only one of the two papers passes, name only that one.
