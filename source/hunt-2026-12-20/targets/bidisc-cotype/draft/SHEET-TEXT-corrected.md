# SHEET-TEXT: P047, partial result

Written on 22 December 2026 by the constructor (AI, Grok Build). Second version, after the final audit (AUDIT.md, 14:49 UTC). Proposal only: no sheet and no status file was changed.
The LaTeX was compiled in a scratch copy of the sheet: 5 pages, no overfull boxes, every page looked at. The YAML lines were read back with a YAML parser.

## 0. For the coordinator, before the texts are used

1. **Label.** "Partial progress (audited, not independently reconstructed)". The audit is positive for Theorems 1, 2, 3 and all corollaries. There is no independent reconstruction, so no text may say "verified" or "blind reconstruction".
2. **Public sentences.** The two sentences accepted by the audit stand word for word at the beginning of (a), with the credit directly after them. The idea sentence of the audit is in the paragraph "Idea of the proof". There "(Proposition 4)" is written "(Proposition 4 of the paper cited below)".
3. **Names of the questions.** The sheet's "Evidence" quotes Bourgain's Problem 1 of 1984, where (a) is cotype 2 and (b) is finite cotype. The kickoff used the opposite letters. The public text therefore says "cotype 2" and "finite cotype" and uses no letters.
4. **Status.** Literature verdict: stays OPEN. Disk: `partial`.
5. **Not used.** The second report (localised and strip versions) is not audited. Nothing from it is in the sheet text or in the paper.

## (a) Section "Our progress" (replaces everything from \section{Our progress} up to the line "Prepared with ...")

```latex
\section{Our progress}
\textbf{Label: partial progress (audited, not independently reconstructed).}

\subsection*{The cotype 2 inequality for functionals of small rank (22 December 2026)}
For all finite sequences \(a_j\), \(b_j\) in \(A(D)^*\), \((\sum\|a_j\|^2\|b_j\|^2)^{1/2}\le C\,\E\|\sum\varepsilon_j\,a_j\otimes b_j\|\) in \(A(D^2)^*\), where \(\E\) is the mean over all signs \(\varepsilon_j=\pm1\) and \(C\) is an absolute constant; for functionals of tensor rank at most \(k\) the cotype 2 inequality holds with the constant \(C(1+\log k)\). This is partial progress only: the same inequality with a constant that does not depend on \(k\) is equivalent to cotype 2 of \(A(D^2)^*\), and both questions (cotype 2 and finite cotype) stay open.

\emph{Credit.} With the maximum over all signs in place of the mean, the first inequality was known for multiples of characters, \(a_j\otimes b_j=\lambda_{mn}e^{-i(mx+ny)}\) with \(m,n\ge0\) (Kislyakov, 1981), and for the tensors \(e^{-imx}\otimes b_m\) with arbitrary \(b_m\in L^1(\T)\), one for each \(m\ge0\) (Bourgain, 1984 and 1985); see ``Evidence''. For functionals \(\sum_\alpha x_\alpha\otimes y_\alpha\) with all \(y_\alpha\) in one fixed reflexive subspace of \(A(D)^*\) the cotype 2 inequality is due to Bourgain (1984).

\emph{Notation.} For \(a,b\in A(D)^*\) let \(a\otimes b\) be the functional on \(A(D^2)\) that maps \(g(z)h(w)\) to \(a(g)\,b(h)\). Its norm is \(\|a\|\,\|b\|\). A functional on \(A(D^2)\) has tensor rank at most \(k\) if it is a sum of \(k\) functionals of this form. So the second inequality says that
\[
\Bigl(\sum_j\|f_j\|^2\Bigr)^{1/2}\le C\,(1+\log k)\;\E\Bigl\|\sum_j\varepsilon_jf_j\Bigr\|_{A(D^2)^*}
\]
if \(f_1,\dots,f_n\in A(D^2)^*\) have rank at most \(k\). Below, \(C\) and \(c\) are absolute constants.

\emph{Consequence for finite cotype.} Suppose that \(\|f_j\|\ge1\) for \(1\le j\le n\) and that \(\|\sum_j\pm f_j\|\le C_0\) for all choices of signs. Then more than half of the \(f_j\) have rank larger than \(\exp(c\sqrt n/C_0-1)\). If \(A(D^2)^*\) does not have finite cotype, then such \(f_j\) exist for every \(n\) with one fixed \(C_0\). So only functionals of very large rank can show this.

\emph{More general families.} (1) The functional \(f_j\) may be a finite sum of tensors \(a\otimes b\) with \(b\) in a subspace \(W_j\subset A(D)^*\) of any dimension that may depend on \(j\). If the restriction maps \(A(D)\to W_j^*\) are \(s\)-summing with constant at most \(K\), \(1<s<\infty\), then the inequality holds with the constant \(C\,s\,(1+\log K)\). (2) The inequality holds with the constant \(C\,(1+\log K)\) if every \(f_j\) is given by integration against a function \(F_j\) on the torus with \(|F_j(x,y)|\le K\,\|f_j\|\,u_j(x)V_j(y)\), where \(u_j\) and \(V_j\) are probability densities. (3) For \(1<p<\infty\) the analogous inequality in \(L^p\) is true without any restriction: if \(H_\varepsilon\in L^p(\T^2)\) and the projection of \(H_\varepsilon\) to the frequencies \((m,n)\) with \(m,n\le0\) is \(\sum_j\varepsilon_jF_j\) for all signs, then \(\|(\sum_j|F_j|^2)^{1/2}\|_p\le C_p\,\|\,\E|H_\varepsilon|\,\|_p\). The analogous statement for \(p=1\) would imply that \(A(D^2)^*\) has cotype 2; it is open.

\emph{Idea of the proof.} The proof follows the scheme of Kislyakov's proof (1987) of an extension theorem of Bourgain for one fixed reflexive subspace. The step that we have not found in the literature is an inequality for random signs and changing subspaces (Proposition~4 of the paper cited below). One lifts \(\sum_j\varepsilon_jf_j\) to an integrable function on the torus and projects first in the variable \(x\), with the help of an outer function. By a theorem of Bourgain the result is controlled in \(L^q\), \(q<1\), with respect to the signs and \(y\). This half of the scheme is due to Bourgain; the paper shows that the constant is of order \(1/(1-q)\). For functionals of rank at most \(k\) one weight in \(y\) can be used for all \(x\). For fixed \(x\) the remaining problem has one variable. It is solved by duality with test functions in \(H^\infty\), which are multiplied by analytic functions that are small where the function to be tested is large. The construction of these factors needs no regularity of the weight. The choice \(1-q\approx1/(1+\log k)\) gives the logarithm. References: S. V. Kislyakov, ``A simplified proof of a theorem of J. Bourgain on extension of operators'' (in Russian), Zap. Nauchn. Sem. LOMI 157 (1987) 146--150; for the part due to Bourgain, M. D\'echamps-Gondim, S\'eminaire Bourbaki 1983/84, exp.~623, Ast\'erisque 121--122 (1985), pp.~177--180, and J. Bourgain, W. J. Davis, Trans. Amer. Math. Soc. 294 (1986) 501--515, Section~1, Corollary~1.4.

\emph{Novelty.} As far as we know the inequality with an absolute constant for arbitrary \(a_j\), \(b_j\), the inequality for rank at most \(k\), and (1), (2), (3) are new. The inequality for elementary tensors does not follow formally from cotype 2 and Grothendieck's theorem for the two factors; an example of Kislyakov shows this (see ``Evidence''). One source was not accessible to us: S. V. Kislyakov, ``Interpolation involving bounded bianalytic functions'', Oper. Theory Adv. Appl. 113 (2000) 135--149. According to its abstract it contains applications to ``free interpolation by Fourier coefficients of bounded bianalytic functions'', so it may extend Bourgain's result on the tensors \(e^{-imx}\otimes b_m\).

\emph{What stays open.} Cotype 2 and finite cotype of \(A(D^2)^*\), and whether the logarithm is needed.

{\sloppy The proofs are written up in the paper ``On the cotype of the dual of the bidisc algebra'' (17 pages, 2026, \texttt{papers/}\allowbreak\texttt{p047-cotype-}\allowbreak\texttt{dual-bidisc-}\allowbreak\texttt{algebra.pdf}). They were generated by an AI system (Grok Bot using Grok Build). Another AI worker audited them line by line with the task to refute them and found no gap. They have not been independently reconstructed (one attempt was stopped by the platform before it gave a result). The paper is not refereed, and no human expert has checked the proofs.\par}
```

## (b) "Evidence" and the lines on the sources

All places cited here and in (a) were read. Page images: Kislyakov 1981 (p. 87), 1987 (all pages), 1991 (pp. 1, 68, 70, 71, 74, 75), 1995 (pp. 62, 64-66); Bourgain 1985 (pp. 282-284); Déchamps-Gondim (pp. 171, 175-180). ESI 711: Section 11 of the PDF. Machine-read text without page images: Bourgain 1984 (Trans. AMS 286), Bourgain-Davis 1986, Pisier 1992. Only the abstract (publisher's page): Kislyakov 2000.

### (b1) Replace the item "No later paper addresses the cotype of duals of polydisc algebras."

Reason: Pisier's Problem 8.5 (1992) contains the cotype 2 question as a special case.

```latex
\item \emph{A second source of the time.} M. D\'echamps-Gondim, ``Analyse harmonique, analyse complexe et g\'eom\'etrie des espaces de Banach (d'apr\`es Jean Bourgain)'', S\'eminaire Bourbaki 1983/84, exp.~623, Ast\'erisque 121--122 (1985) 171--195, p.~177: ``on ne sait pas si \(A(D^n)'\), lorsque \(n>1\), est de cotype 2 ou v\'erifie le th\'eor\`eme de Grothendieck.''
\item \emph{A later source for the question on cotype 2.} G. Pisier, ``Factorization of operator valued analytic functions'', Adv. Math. 93 (1992) 61--125, Section~8, Problem~8.5, asks for which Banach spaces \(X\) the dual of \(A(X)\) has cotype 2, where \(A(X)\) is the disc algebra with values in \(X\). For \(X=A(D)\) this is the question on cotype 2 of this sheet, because \(A(A(D))=A(D^2)\). Pisier does not name the bidisc. (Read in a machine-read text without page images.)
\item We found no later paper that answers one of the two questions for \(A(D^2)^*\).
```

### (b2) In the item on Kislyakov (1995), replace the last sentence ("The passage does not mention cotype; p. 65 notes ... (no counterexample was known).")

Reason: the link to Grothendieck's theorem is stronger than the sheet says.

```latex
The passage does not mention cotype, but there is a link. By p.~65 the dual of a space for which the analogue holds very often has cotype 2 (no counterexample was known), and this is certain if the space is isomorphic to its \(c_0\)-sum. By p.~66 the disc algebra is isomorphic to its \(c_0\)-sum; hence so is \(A(D^2)\), the injective tensor product of \(A(D)\) with itself. So the analogue of Grothendieck's theorem for \(A(D^2)\) would imply that \(A(D^2)^*\) has cotype 2. For related spaces there is a positive result in the same paper (Theorem~2 and the remark after it, p.~66): if \(X\) is a subspace of \(C(S)\), \(S\) compact, with a reflexive annihilator, then the dual of the injective tensor product of \(A(D)\) and \(X\) has cotype 2.
```

### (b3) Two new items at the end of the list

```latex
\item \emph{Known special cases.} S. V. Kislyakov, ``Fourier coefficients of boundary values of functions that are analytic in the disc and bidisc'' (in Russian), Trudy Mat. Inst. Steklov. 155 (1981) 77--94, Theorem 4 (p.~87): if \(a_{mn}\ge0\) and \(\sum a_{mn}^2=1\), then there is \(f\in A(D^2)\) with \(|\widehat f(m,n)|\ge a_{mn}\) for all \(m,n\ge0\) and \(\|f\|_\infty\le C\), where \(C\) is absolute. By duality, \((\sum|\lambda_{mn}|^2)^{1/2}\le C\sup_{\pm}\|\sum\pm\lambda_{mn}e^{-i(mx+ny)}\|_{A(D^2)^*}\). Bourgain presents this theorem in the paper of this sheet (Section~2, Corollary~4, pp.~282--283: the \(\ell^1\)-multipliers of \(A(D^2)\) are the square summable systems; the inequality on which the proof is based is derived in Section~4), and he gives an extension (Proposition~7, p.~284, which is also Corollary~6.2 of his paper in Trans. Amer. Math. Soc. 286 (1984)): for \(b_m\in L^1(\T)\) and \(f_m(y)=\int f(x,y)e^{-imx}\,dx\) the map \(f\mapsto(\int f_mb_m)_{m\ge0}\) is bounded from \(A(D^2)\) to \(\ell^1\) if and only if \(\inf\int(\sum_m|b_m+h_m|^2)^{1/2}<\infty\), where the infimum is taken over all \(h_m\in H^1_0\). This contains the cotype 2 inequality, with the maximum over the signs, for the elementary tensors \(e^{-imx}\otimes b_m\) with arbitrary \(b_m\).
\item \emph{Why there is no formal proof.} S. V. Kislyakov, ``Absolutely summing operators on the disc algebra'' (in Russian), Algebra i Analiz 3:4 (1991) 1--77, Theorem 4.3.5 (p.~74); see also his ``Banach spaces and classical harmonic analysis'', Preprint ESI 711 (1999), Section~11. Let \(E=\Z_+\cup\{-2^n:n\ge0\}\) and let \(C_E(\T)\) be the space of continuous functions with spectrum in \(E\). The duals of \(A(D)\) and of \(C_E(\T)\) have cotype 2, and both spaces satisfy Grothendieck's theorem, but their injective tensor product contains a complemented copy of \(\ell^1\) (spanned by the functions \(z_1^{2^n}z_2^{-2^n}\)). So its dual does not have finite cotype. The algebra \(A(D^2)\) is the injective tensor product of \(A(D)\) with itself.
```

### (b4) Replace the paragraph "Most recent source confirming openness"

Reason: the sentence "none after 1985 found for the cotype question itself" is not correct (Pisier 1992).

```latex
\paragraph{Most recent source confirming openness}
For cotype 2: Pisier (1992), Problem~8.5, which contains the question as the case \(X=A(D)\) without naming the bidisc. For finite cotype: none after 1985 found. (Kislyakov 1995 concerns Grothendieck's theorem.) The status rests on absence of literature.
```

### (b5) Optional: the line "Pointer in the status table"

Old: "Bourgain, Israel J. Math. 48 (1984); Bourgain, Trans. Amer. Math. Soc. 286 (1984), Section 6, Problem 1; Kislyakov, Algebra i Analiz 7:1 (1995), p. 64 (a related question)."
New: "Bourgain, Israel J. Math. 48 (1984); Bourgain, Trans. Amer. Math. Soc. 286 (1984), Section 6, Problem 1; Pisier, Adv. Math. 93 (1992), Problem 8.5 (a general form of the question on cotype 2); Kislyakov, Algebra i Analiz 7:1 (1995), p. 64 (a related question)."

## (c) "What remains" (replaces the present paragraph)

```latex
\paragraph{What remains}
Both questions for the whole space \(A(D^2)^*\). By the section ``Our progress'' the cotype 2 inequality holds for functionals of rank at most \(k\) with the constant \(C(1+\log k)\). That \(A(D^2)^*\) has cotype 2 is equivalent to the same inequality with a constant that does not depend on the rank.
```

## (d) Lines for the status files

`project_status.yaml`, list `partial` (ASCII, like the rest of that file):

```yaml
  P047: 'For all finite sequences a_j, b_j in A(D)*, (sum ||a_j||^2 ||b_j||^2)^(1/2) <= C E||sum eps_j a_j (x) b_j|| in A(D^2)*, where E is the mean over all signs eps_j = +-1 and C is an absolute constant; for functionals of tensor rank at most k the cotype 2 inequality holds with the constant C(1+log k). This is partial progress only: the same inequality with a constant that does not depend on k is equivalent to cotype 2 of A(D^2)*, and both questions (cotype 2 and finite cotype) stay open. With the maximum over the signs the first inequality was known for multiples of characters (Kislyakov, 1981) and for the tensors e^(-imx) (x) b_m (Bourgain, 1984 and 1985); 22 December 2026, AI-generated proof, passed hostile audit (AI), not independently reconstructed, not refereed, not checked by a human'
```

`problems.yaml`, field `our_progress` of P047 (`status` and `status_label` stay OPEN). The star is written `∗` (U+2217) and the norm `‖`, because the README renderer replaces `|` by `/` and Markdown reads two `*` followed by a comma as italics:

```yaml
  our_progress: 'partial progress (audited, not independently reconstructed; AI-generated proof, not checked by a human). For all finite sequences a_j, b_j in A(D)∗, (Σ‖a_j‖²‖b_j‖²)^{1/2} ≤ C E‖Σ ε_j a_j⊗b_j‖ in A(D²)∗, where E is the mean over all signs ε_j = ±1 and C is an absolute constant; for functionals of tensor rank at most k the cotype 2 inequality holds with the constant C(1+log k). This is partial progress only: the same inequality with a constant that does not depend on k is equivalent to cotype 2 of A(D²)∗, and both questions (cotype 2 and finite cotype) stay open. With the maximum over the signs the first inequality was known for multiples of characters (Kislyakov, 1981) and for the tensors e^{-imx}⊗b_m (Bourgain, 1984 and 1985)'
```

`recorded_results.yaml` (the audit was final at 14:49 UTC; the date is yours):

```yaml
P047:
  date: 'YYYY-MM-DD HH:MM'
  title: 'The dual of the bidisc algebra: the cotype 2 inequality for elementary tensors, and for functionals of tensor rank k with the constant C(1 + log k) (partial progress on a question of Bourgain, 1985)'
  keywords: [bidisc algebra, cotype 2, projective tensor product, Riesz projection, Hardy spaces, outer functions]
```

## (e) If the paper is not published together with the sheet

Then use this last paragraph in (a), and write "(see the project's files)" in place of "(Proposition~4 of the paper cited below)":

```latex
The proof was generated by an AI system (Grok Bot using Grok Build) and passed a hostile audit by another AI worker. It has not been independently reconstructed, it is not refereed, and no human expert has checked it. It is recorded in the project's files.
```

## Sentences that should not be used

- "A(D^2)* has cotype 2 up to a logarithm" (there is no bound for general functionals; the logarithm is that of the rank).
- "The question is solved for finite-rank functionals" without the words "with a constant that grows like log k".
- "New theorem" without "as far as we know".
- "The method is new" (the scheme is that of Kislyakov 1987, after Bourgain).
- "Verified", "blind reconstruction", "independently confirmed".
