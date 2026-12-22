# SHEET-TEXT-5: P218, complete section "Our progress" (22 December 2026, first draft, corrected, 15:01 UTC)

Written by the AI agent that wrote the paper `papers/p218-almost-periodic-solutions-small-hopping.tex`. Proposal only: no sheet and no status file was changed. The text joins three results: almost-periodic solutions for small hopping (Theorem 1), the eigenvalue paper (Theorem 2, from SHEET-TEXT.md), and the version with the amplitudes as parameters (Theorem 3, from SHEET-TEXT-4.md). The LaTeX uses only macros that the sheet already defines. I compiled it in a scratch copy of the sheet together with the additions in (d): 6 pages, no overfull lines, all pages looked at.

## 0. Before the texts are used

1. **Which texts this file replaces.** (a) and (c) of SHEET-TEXT.md and of SHEET-TEXT-4.md. Their lists (b) for "Previous results" stay in use, see (d).
2. **Do not copy anything from this file before the marks are filled.** The label, the status line, the texts in (b) and (c) and the yaml entries are written for the case that Theorem 1 passes a hostile audit and a blind reconstruction. That is not known to me now. MARK 1: the label. MARK 2: the results of the checks of Theorem 1. MARK 3: the two yaml texts, the status line and (c). MARK 4: the date in `recorded_results.yaml`. The numbers of pages (24, 35, 24) must be compared with the final versions of the papers.
3. **State of the checks**, as far as I know it.
   - Theorem 1: two hostile audits and two blind reconstructions were started. I have not read their files and do not know their results. The checks concern the source from which I wrote the paper. The text of the paper itself has not been audited; it has the same lemmas in the same order, and I added steps that the source leaves to the reader.
   - Theorem 2(a): audit and blind reconstruction (the reconstruction covers the bound and the linear independence over Q, not the algebraic independence, which is a short consequence).
   - Theorem 2(b), and the bounds in finite boxes: audited, no blind reconstruction.
   - Theorem on long times: audit and blind reconstruction for a fixed potential with the necessary properties; "almost every V" rests on audited bounds.
   - Theorem 3: two audits, and two reconstructions of a slightly weaker statement, for a fixed potential with the necessary properties; "almost every V" rests on Theorem 5(iii) of the eigenvalue paper (a weaker form of Theorem 2(b)), which was only audited.
4. **What rests on what.** Theorem 1 uses nothing from the two other papers. Theorem 3 needs the eigenvalue paper. So the answer to the main question does not depend on the part that was not reconstructed, if Theorem 1 passes.
5. **One open point in the literature.** Section 4.2 of Froehlich, Spencer and Wayne (1986) could contain a statement for a random nonlinear Schroedinger equation with hopping (Yuan, arXiv:1212.4559, p. 3, says so). None of us could read it. The text below and Section 1.3 of the paper say this openly. The word "first" should not be used in public before somebody has read that section.
6. **Colour of the disk (your decision).** The rule for green is "a full solution that passed a hostile audit and a blind reconstruction".
   - For green, if Theorem 1 passes both: the remark of 2008 is about small hopping ("epsilon << 1") and about solutions with infinitely many frequencies, and this is what Theorem 1 gives. For the second half of the question on the sheet, a Diophantine property of the eigenvalues, Theorem 2(a) passed both checks; its constant depends on the eigenvalues in a way that is not controlled.
   - For half: the bound with control of the position, Theorem 2(b), was only audited; the stronger question of 2006 (tori of full dimension) and larger hopping stay open; the point in 5. is not settled.
   - With green, the text in (c) must stand next to the disk. The entry in (b) for `project_status.yaml` can go under "partial" without a change of the words.

## (a) Section "Our progress" (replaces everything from `\section{Our progress}` up to the line "Prepared with ...")

```latex
\section{Our progress}
\textbf{Label: Answered positively (AI-generated proof, audited by AI, not checked by a human)}, for small \(|\varepsilon|\) and in the sense of Bourgain and Wang (2008): almost-periodic solutions with infinitely many frequencies. Tori of full dimension stay open. \textbf{[[MARK 1: this label only if Theorem~1 passes its checks]]}

Results of 22~December 2026, in three papers. Theorem~1 gives almost-periodic solutions for small \(|\varepsilon|\) and almost every potential. Its proof needs no information on the eigenvalues of \(\varepsilon\Delta+V\). Theorem~2 concerns the second half of the question; it is a Diophantine property of these eigenvalues. Theorem~3 uses such a property and gives almost-periodic solutions for a fixed potential, with the amplitudes as parameters.

\emph{Setting.} On \(\Z^d\), \(d\ge1\), let \((\Delta u)_x=\sum_{|y-x|=1}u_y\). The \(V_x\) are independent random variables, and their densities are bounded by a common constant and vanish outside a common bounded interval. Let \(H=\varepsilon\Delta+V\), let \(p\ge1\) be an integer and \(\lambda\ne0\) real. The equation is
\[
iu_t=(\varepsilon\Delta+V)u+\lambda|u|^{2p}u.\tag{NLS}
\]

\emph{Theorem 1 (almost-periodic solutions).} There is \(\varepsilon_0>0\), which depends only on \(d\) and on the bounds for the densities and their supports, such that for \(0<|\varepsilon|\le\varepsilon_0\), all \(p\), all \(\lambda\) and almost every \(V\) the following holds. There are sites \(j_1,j_2,\ldots\in\Z^d\), rationally independent numbers \(\omega_1,\omega_2,\dots\) with \(|\omega_i-V_{j_i}|\le|\varepsilon|\), and a continuous injective map \(U:\T^{\N}\to\ell^2(\Z^d)\) such that for every \(\theta\in\T^{\N}\) the function \(u(t)=U(\theta+t\omega)\) solves (NLS) for all \(t\in\R\). These solutions are almost periodic in time, and all \(\omega_i\) occur among the frequencies of each of them. They decay in space faster than every power of \(|x|\), uniformly in time, and \(\sup_\theta\|U(\theta)\|\) can be made arbitrarily small. With \(b\) sites instead of infinitely many the same proof gives quasi-periodic solutions with \(b\) frequencies, for every \(b\) with the same \(\varepsilon_0\).

\emph{Why no information on the eigenvalues is needed.} Bourgain and Wang expected that it would be needed. The proof is a KAM iteration. Its parameters are the values of \(V\) at the excited sites \(j_i\), and these sites are chosen depending on \(V\). The other modes are governed by the restriction of \(H\) to the complement of \(\{j_1,j_2,\dots\}\). This operator does not contain the parameters. So its eigenvalues stay almost fixed when the parameters move, wherever they are, while the frequencies \(\omega_i\) move. Hence all resonances can be avoided by removing a small set of parameters. The sites are excited one after the other, each one outside a box that contains the earlier ones and with a much smaller amplitude, and every step needs only finitely many modes.

\emph{Theorem 2 (eigenvalues).} (a)~Let the \(V_x\) be independent with absolutely continuous laws; no bounds and no localization are assumed. Then almost surely any distinct eigenvalues \(E_1,\dots,E_m\) of \(H\) are algebraically independent over \(\Q\), and for every \(\tau>m-1\) there is \(\gamma>0\) with \(|k_1E_1+\dots+k_mE_m|\ge\gamma|k|^{-\tau}\) for all \(k\in\Z^m\setminus\{0\}\). (b)~Let the \(V_x\) be as in the setting above, and suppose that \(H\) has localized eigenfunctions in the usual sense (pure point spectrum and exponential decay of the eigenfunction correlator). For identically distributed \(V_x\) this is known if \(|\varepsilon|\) is small, and for \(d=1\) and all \(\varepsilon\ne0\). Let \(m\ge1\), \(\tau>m-1\) and \(T>d(2m+5)\). Then almost surely there is \(\gamma>0\) with
\[
|k_1E_1+\dots+k_mE_m|\ge\gamma\,|k|^{-\tau}\bigl(1+\max_j|x_j|\bigr)^{-T}
\]
for all \(k\in\Z^m\setminus\{0\}\) and all distinct eigenvalues \(E_1,\dots,E_m\) of \(H\), where \(x_j\) is a site at which the modulus of the eigenfunction of \(E_j\) is maximal.

The same paper has bounds in finite boxes without localization, and a theorem on long times: for almost every \(V\) as in (b), solutions of (NLS) with exponentially localized data stay localized for \(|t|\le|\lambda|^{-M}\), for every \(M\), if \(|\lambda|\) is small enough depending on \(V\), \(M\) and the data.

\emph{Theorem 3 (fixed potential).} Let the \(V_x\) in addition be identically distributed, and let \(|\varepsilon|>0\) be small, depending on \(p\), \(d\) and the law of \(V_0\). Then for almost every \(V\) and all \(\lambda\) the following holds. Over every sparse sequence of eigenfunctions of \(H\) that are sufficiently concentrated near one site, and for most choices of small amplitudes that decay exponentially in the position, (NLS) has an invariant torus of infinite dimension close to the torus of the linear equation. The solutions on it are almost periodic in time with infinitely many rationally independent frequencies, and exponentially localized in space, uniformly in time.

So in Theorem~3 the potential is fixed and the sequence of modes is given in advance, and the decay in space is exponential. The proof is longer and uses a lower bound for \(|k_1E_1+\dots+k_mE_m|\) as in Theorem~2(b).

\emph{What this answers, and what it does not answer.} Bourgain and Wang call a solution almost-periodic if it has an infinite number of frequencies. In this sense, and for small \(|\varepsilon|\) as in their paper, the answer is positive. In a survey of 2006 (Illinois J. Math. 50 (2006) 183--188, p.~184) Bourgain had asked for more: ``almost-periodic solutions (on a full set of frequencies)''. This stronger question stays open. In Theorems~1 and~3 only a sparse set of modes is excited, and the tori do not have full dimension. In Theorem~1 the sites cannot be prescribed, and the amplitudes are smaller than every power of the inverse distance from the origin. Nothing is proved for large \(|\varepsilon|\), not even for \(d=1\), where \(H\) is localized for every \(\varepsilon\ne0\), and nothing about typical initial data.

\emph{Credit and what was known.} Finitely many frequencies: Bourgain and Wang (2008), with values of the potential as parameters; for a fixed potential W.~Liu and W.-M.~Wang (2024, \(d=1\)) and J.~Geng, Y.~Sun and W.-M.~Wang (2023). Infinitely many frequencies without the hopping term \(\varepsilon\Delta\): J.~Fr\"ohlich, T.~Spencer and C.~E.~Wayne (1986) and J.~P\"oschel (1990). The idea to excite more and more modes with rapidly decreasing amplitudes is due to P\"oschel (2002). Apart from our papers we found no almost-periodic solutions of (NLS) with \(\varepsilon\ne0\). One reservation: according to X.~Yuan (arXiv:1212.4559, p.~3) the theorem of 1986 can also be applied to a nonlinear Schr\"odinger equation with a random potential and hopping, see Section~4.2 there. We could not read that section. Later authors, among them Bourgain (2006) and Bourgain and Wang (2008), treat this case as open. For the eigenvalues, the bounds of Wegner (one eigenvalue) and Minami (two close eigenvalues) are classical, and lower bounds for linear combinations were known in special cases; see the list of previous results.

{\sloppy The proofs are written up in three papers in the folder \texttt{papers/} of the repository. Theorem~1: ``Almost-periodic solutions of the nonlinear random Schr\"odinger equation for small hopping'' (24 pages, 2026, \texttt{p218-}\allowbreak\texttt{almost-}\allowbreak\texttt{periodic-}\allowbreak\texttt{solutions-}\allowbreak\texttt{small-}\allowbreak\texttt{hopping.pdf}). Theorem~2: ``Non-resonance of the eigenvalues of the Anderson model, and long-time localization for the non-linear random Schr\"odinger equation at fixed hopping'' (35 pages, 2026, \texttt{p218-}\allowbreak\texttt{eigenvalues-}\allowbreak\texttt{anderson-}\allowbreak\texttt{model-}\allowbreak\texttt{nonresonance.pdf}). Theorem~3: ``Almost-periodic solutions of the nonlinear random Schr\"odinger equation with the amplitudes as parameters'' (24 pages, 2026, \texttt{p218-}\allowbreak\texttt{almost-}\allowbreak\texttt{periodic-}\allowbreak\texttt{solutions-}\allowbreak\texttt{random-}\allowbreak\texttt{nls.pdf}). They were generated by an AI system (Grok Bot using Grok Build) and checked by other AI agents, as follows. Theorem~1: \textbf{[[MARK 2: results of the two hostile audits and of the two blind reconstructions]]}. Theorem~2(a) passed a hostile audit and a blind reconstruction. (The statement for the reconstruction contained the linear independence of the eigenvalues over \(\Q\), not their algebraic independence.) Theorem~2(b) was only audited; there is no blind reconstruction of it. Theorem~3: for a fixed potential with the necessary properties the proof passed two hostile audits, and two agents who saw only a slightly weaker statement found their own proofs, one of them after a hint of one sentence. The theorem on long times passed a hostile audit and a blind reconstruction, also for a fixed potential with the necessary properties. In both cases it rests on bounds as in Theorem~2(b), which were only audited, that almost every potential has these properties. The papers are not refereed, and no human has checked them.\par}
```

## (b) Status lines and text for the yaml files

One status line for all purposes **(MARK 3: only if Theorem 1 passed both checks)**:

> Answered positively for small hopping (almost-periodic solutions with infinitely many frequencies, for almost every potential); tori of full dimension stay open. AI-generated proof, audited by AI, not checked by a human.

Entries (they parse as YAML). The marks stand inside the texts on purpose; delete them only when Theorem 1 has passed a hostile audit and a blind reconstruction.

```yaml
# project_status.yaml, under "solved:" (see 0.6)
  P218: '[[MARK 3: only if Theorem 1 passed both checks]] positive answer for small hopping, in the sense of Bourgain and Wang (JEMS 2008), who call a solution almost periodic if it has infinitely many frequencies: if the V_x are independent with uniformly bounded densities and supports, there is eps_0 > 0 such that for 0 < abs(eps) <= eps_0, every integer p >= 1, every real lambda and almost every V the equation i u_t = (eps Delta + V) u + lambda abs(u)^(2p) u on Z^d has arbitrarily small solutions that are almost periodic in time with infinitely many rationally independent frequencies and localized in space, uniformly in time; no information on the eigenvalues is needed; for the second half of the question there is a Diophantine bound for all finite sets of eigenvalues in the localized regime (audited, not reconstructed); tori of full dimension (Bourgain 2006), larger hopping and typical data stay open; 22 December 2026, passed hostile audit and blind reconstruction'

# problems.yaml, entry P218 (status and status_label stay OPEN, they are the literature verdict)
  our_progress: '[[MARK 3: only if Theorem 1 passed both checks]] verified (passed hostile audit and blind reconstruction): the answer is yes for small hopping, in the sense of infinitely many frequencies: for small abs(eps) > 0, every integer p >= 1, every real lambda and almost every V there are arbitrarily small solutions that are almost periodic in time with infinitely many rationally independent frequencies and localized in space, uniformly in time, and no information on the eigenvalues is needed; also a Diophantine bound for all finite sets of eigenvalues in the localized regime (audited, not reconstructed), and from it almost-periodic solutions for fixed V with the amplitudes as parameters; tori of full dimension (Bourgain 2006), larger hopping and typical data stay open'

# recorded_results.yaml
P218:
  date: '2026-12-22 [[MARK 4: Pacific time of the later of the audit and the blind reconstruction of Theorem 1]]'
  title: Almost-periodic solutions with infinitely many frequencies for the nonlinear random Schrodinger equation at small hopping (positive answer to a question of Bourgain and Wang, 2008)
  keywords: [nonlinear random Schrodinger equation, almost-periodic solutions, infinite-dimensional invariant tori, KAM theory, Anderson localization, small divisors, Diophantine properties of eigenvalues]
```

## (c) Text next to the disk (ASCII)

**(MARK 3: only if Theorem 1 passed both checks.)**

> Answered positively for small hopping: for independent V_x with uniformly bounded densities and supports, small |eps| != 0, every integer p >= 1, every real lambda and almost every V, the equation i u_t = (eps Delta + V)u + lambda |u|^{2p} u on Z^d has arbitrarily small solutions that are almost periodic in time with infinitely many rationally independent frequencies and localized in space, uniformly in time. No information on the eigenvalues of eps Delta + V is needed. Not answered: tori of full dimension ("on a full set of frequencies", Bourgain 2006), larger hopping, typical data. AI-generated, audited by other AI agents, not refereed, not checked by a human.

Short form:

> Almost-periodic solutions with infinitely many frequencies exist for almost every V at small hopping (AI-generated, AI-audited, not refereed); tori of full dimension stay open.

## (d) "Previous results"

Take the four items of SHEET-TEXT-4.md (b) and then the three items of SHEET-TEXT.md (b), and put them at the end of the list "Evidence". In the old item "Infinite-dimensional (almost-periodic) solutions for the random NLS were not found." add "(before 22~December 2026)". The section in (a) refers to this list in the paragraph on credit. The literature verdict of the sheet stays OPEN.

## (e) Sentences that should not be used

- "The problem is solved" without "for small hopping" and "in the sense of infinitely many frequencies".
- "Tori of full dimension"; "the problem of Bourgain's survey of 2006 is solved"; "all (most, typical) small solutions are almost periodic"; "nonlinear Anderson localization is proved".
- For Theorem 1: "for every choice of the sites", "exponentially localized" (the decay is only faster than every power), "the amplitudes are exponentially small".
- "The Diophantine property of the eigenvalues is necessary for almost-periodic solutions." Theorem 1 does not use it.
- "First", "for the first time", without the reservation about the paper of 1986.
- Any text that hides that the work was made and checked by AI only.

## (f) If a check fails

1. **Theorem 1 fails, the rest stays.** Delete Theorem 1 and the paragraph "Why no information on the eigenvalues is needed", put Theorem 3 in the place of Theorem 1, and use case (e)1 of SHEET-TEXT-4.md for the other sentences. The answer then depends on the eigenvalue paper, which was not reconstructed.
2. **Theorem 3 or the bound behind it fails, Theorem 1 passes.** Delete Theorem 3, the sentence after it, the last sentence of the first paragraph, and its part of the last paragraph; if the bound itself fails, delete also Theorem 2(b) and the sentence on long times. In "What this answers" write "In Theorem~1" instead of "In Theorems~1 and~3". Label, status line and (c) stay; in the yaml texts delete the words on the eigenvalues that are no longer true.
3. **Theorems 1 and 3 fail.** Use SHEET-TEXT.md (a) to (d) as they are.
