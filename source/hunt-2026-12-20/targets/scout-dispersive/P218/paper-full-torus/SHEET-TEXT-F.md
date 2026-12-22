# SHEET-TEXT-F: P218, complete section "Our progress" with tori of full dimension (22 December 2026, 20:41 UTC)

Written by the AI agent that wrote the paper on tori of full dimension. Proposal only: no sheet and no status file was changed. The LaTeX uses only macros that the sheet already defines. Compiled in a scratch copy of the sheet: 7 pages (the present sheet: 8 pages), no overfull lines, all pages looked at.

## 0. Before the texts are used

1. **When this file may be used.** When `papers/p218-full-dimensional-tori-random-nls.pdf` is in the folder `papers/`. Until then SHEET-TEXT-5.md stays valid. The number of pages (56) has to be compared with the final file.
2. **What changes.** Theorem 1 is new (tori of full dimension). The old Theorem 1 and its additions 1 and 2 are now Theorem 3, the old Theorem 2 keeps its number and gets a part (c), the old Theorem 3 with the paragraph "One dimension" is now Theorem 4. The older results are shortened; nothing in them is stronger than in SHEET-TEXT-5.md.
3. **State of the checks.**

| Statement | Audits | Proved again from the statement |
|---|---|---|
| Theorem 1, cubic equation | two (AUDIT7.md, AUDIT7-KAM.md): valid, no gap | three: without a hint (BLIND10-B.md), with one sentence of hint (BLIND10.md; BLIND10-C.md, whose proof does not follow the hint) |
| Theorem 1, every other f | two (AUDIT8.md, AUDIT8-KAM.md): valid, no gap | two: without a hint (BLIND11-G-B.md), with a few lines of hint (BLIND11-G.md) |
| Localization, d = 1, every eps != 0 | one (AUDIT8-LOC.md) | one (BLIND11-LOC.md) |
| Localization, 32 d^2 D_0 abs(eps) < 1 | found by the auditor (AUDIT8-LOC.md, Section 4) | one (BLIND12-LOC2.md) |
| Other rates of decay | one (AUDIT8-RATES.md) | one (BLIND13-RATES.md; the request named three critical places; it uses the proof of BLIND11-G.md; its extension to every kappa > 1 is not audited and is not mentioned in the text) |
| Theorem 2(c), used for Theorem 1 | two (AUDIT-R0.md, Part 2; AUDIT2.md for the whole paper, by the agent that had found the bound) | none |
| Text of the paper | three referees, no error and no gap; all their changes are entered in v07 of the paper. Referee 1 (AUDIT-PAPER-FULL-TORI-1.md): Sections 1 to 9 and Appendix A (final for v02), Section 10 (first verdict). Referee 2 (AUDIT-PAPER-FULL-TORI-2.md, final): abstract, introduction, Section 10, Theorem 3 and Section 11. Referee 3 (AUDIT-PAPER-FULL-TORI-3.md): Theorem 3 and Section 11, Proposition 1(a) (localization, 32 d^2 D_0 abs(eps) < 1), Theorem 1(g) | |

4. **The green disk.** The rule in `project_status.yaml` asks for a hostile audit and a blind reconstruction. The answer to the question of Bourgain and Wang (infinitely many frequencies, small hopping) satisfies it without any restriction, by Theorem 3. Theorem 1 satisfies it relative to Theorem 2(c), which was only audited. All texts below say this. So nothing has to be changed back on the disk if a later reader finds an error in Theorem 1 or in Theorem 2(c).
5. **Two sources that a person must read before anyone claims priority:** Froehlich, Spencer and Wayne 1986 (Sections 1, 2 and 4.2) and Cong, Liu, Zhang and Zhao 2026.

## (a) Section "Our progress" (replaces everything from `\section{Our progress}` up to the line "Prepared with ...")

```latex
\section{Our progress}
\textbf{Label: Answered positively (AI-generated proof, audited by AI, not checked by a human)}: for almost every potential there are almost-periodic solutions, even on a full set of frequencies, that is, on invariant tori of full dimension. For \(d\ge2\) the hopping must be small; for \(d=1\) every \(\varepsilon\ne0\) is allowed. For tori of full dimension the proof uses a bound for the eigenvalues, Theorem~2(c), that was found in the same project and that was audited, but not reconstructed independently. For almost-periodic solutions with infinitely many, but not all frequencies and for small \(|\varepsilon|\) there is a second proof that does not need this bound (Theorem~3). The results are of 22~December 2026 and are written up in five papers.

\emph{Setting.} Let \(d\ge1\), let \((\Delta u)_x\) be the sum of the \(u_y\) over the \(2d\) neighbours \(y\) of \(x\in\Z^d\), and let \(|x|=\max_i|x_i|\). The \(V_x\) are independent random variables. Their densities are bounded by a constant \(D_0\), and their values lie in a common bounded interval; they need not be identically distributed. Let \(H=\varepsilon\Delta+V\) with \(\varepsilon\ne0\). The equation is
\[
iu_t=(\varepsilon\Delta+V)u+f(|u|^2)u,\tag{NLS}
\]
where \(f\) is real analytic near \(0\), not constant, and \(f(0)=0\). The equation of Bourgain and Wang is the case \(f(t)=\lambda t^p\) with an integer \(p\ge1\) and a real \(\lambda\ne0\).

\emph{Theorem 1 (tori of full dimension).} Let \(d=1\), or let \(d\ge2\) and \(32\,d^2D_0|\varepsilon|<1\). Let \(0<\alpha<1\). Then for almost every \(V\) the operator \(H\) has an orthonormal basis of eigenfunctions \(\varphi_n\), \(n\in S\), with pairwise different eigenvalues, and (NLS) has arbitrarily small solutions of the following kind. There are numbers \(\rho_n>0\) and rationally independent numbers \(\omega_n\) for \emph{all} \(n\in S\), and a continuous injective map \(U:\T^S\to\ell^2(\Z^d)\), such that for every \(\theta\in\T^S\) the function \(u(t)=U(\theta+t\omega)\) solves (NLS) for all \(t\in\R\) and is almost periodic in time, and for every \(n\in S\) the coefficient of \(e^{-i\omega_nt}\) in \(\langle\varphi_n,u(t)\rangle\) is \(\rho_n^{1/2}e^{-i\theta_n}\), up to an error of at most \(\frac1{100}\rho_n^{1/2}\). Moreover \(|u(t,x)|\le Ce^{-|x|^\alpha/3}\) for all \(t\) and \(x\), and \(-\log\rho_n\) is of the order of \(|x_n|^\alpha\) for large \(|x_n|\), where \(x_n\) is a site at which \(|\varphi_n|\) is maximal.

So every eigenfunction of \(H\) has a positive action and its own frequency, which is close to the eigenvalue; no mode is left out. The \(\rho_n\) can be chosen in intervals \([\rho_n^0,2\rho_n^0]\), outside a set of small relative measure. Other rates of decay are possible, too. For every \(\kappa>2\) there are tori of full dimension with \(\rho_n\ge\exp(-(\log|x_n|)^\kappa)\) for all but finitely many \(n\), and there are others whose solutions are exponentially localized in space, uniformly in time. A polynomial decay of the actions is not reached.

\emph{Idea of the proof.} The proof is a KAM iteration in growing cubes. In every stage all eigenfunctions of \(H\) in the next ring are excited at the same time, with much smaller actions than before. The parameters are the values of \(V\) and the actions. If a combination \(k\cdot\omega\) with \(k\ne0\) is not moved by any value \(V_x\), then it is moved by one of the actions; this follows from an identity for the averaged nonlinear term. So small values of \(k\cdot\omega\) can be avoided without any information on the eigenvalues. Combinations of eigenvalues alone occur, too, but only with a bounded number of eigenvalues, because a Birkhoff normal form of a fixed order is made before a new ring is opened. For these combinations Theorem~2(c) gives a lower bound.

\emph{What this answers, and what it does not answer.} Bourgain and Wang write that their method does not yet extend to the construction of almost-periodic solutions. For their equation, every \(p\ge1\) and small \(|\varepsilon|\) as in their paper such solutions exist for almost every \(V\), and for \(d=1\) this is true for every \(\varepsilon\ne0\). In a survey of 2006 (Illinois J. Math. 50 (2006) 183--188, p.~184) Bourgain had asked for more: ``almost-periodic solutions (on a full set of frequencies)''. For his equation (1.1), that is, for \(d=1\) and the cubic nonlinearity, Theorem~1 gives them for every \(\varepsilon\ne0\), for random potentials as in the setting above. Not answered: his systems (1.2) with more general interactions of finite range; potentials with discrete laws; larger \(|\varepsilon|\) for \(d\ge2\), where localization of all eigenfunctions is not known. The exceptional set of potentials depends on \(\varepsilon\), \(f\) and \(\alpha\). The solutions are extremely small. Nothing is proved about typical initial data, about stability or about the spreading of other solutions.

\emph{Theorem 2 (eigenvalues).} This concerns the second half of the question. (a)~Let the \(V_x\) be independent with absolutely continuous laws; no bounds and no localization are assumed. Then almost surely any distinct eigenvalues \(E_1,\dots,E_m\) of \(H\) are algebraically independent over \(\Q\), and for every \(\tau>m-1\) there is \(\gamma>0\) with \(|k_1E_1+\dots+k_mE_m|\ge\gamma|k|^{-\tau}\) for all \(k\in\Z^m\setminus\{0\}\). (b)~Let the \(V_x\) be as in the setting above, and suppose that \(H\) has localized eigenfunctions in the usual sense (pure point spectrum and exponential decay of the eigenfunction correlator). Let \(m\ge1\), \(\tau>m-1\) and \(T>d(2m+5)\). Then almost surely there is \(\gamma>0\) with
\[
|k_1E_1+\dots+k_mE_m|\ge\gamma\,|k|^{-\tau}\bigl(1+\max_j|x_j|\bigr)^{-T}
\]
for all \(k\in\Z^m\setminus\{0\}\) and all distinct eigenvalues \(E_1,\dots,E_m\) of \(H\), where \(x_j\) is a site at which the modulus of the eigenfunction of \(E_j\) is maximal. (c)~Let the \(V_x\) be as in the setting above; localization is not needed. For every \(m\) there is a constant \(C\) such that for every sufficiently large cube \(\Lambda\) and the restriction \(H_\Lambda\) of \(H\), for all \(c\in\R^m\) with \(\max_i|c_i|\ge1\) and all \(\eta>0\), the probability that \(|c_1E_1+\dots+c_mE_m|\le\eta\) for some distinct eigenvalues \(E_1,\dots,E_m\) of \(H_\Lambda\) is at most \(C(|\Lambda|^{2m+6}\eta)^{1/5}\).

\emph{Theorem 3 (infinitely many frequencies, without arithmetic information on the eigenvalues).} Let \(f(t)=\lambda t^p\), and let \(|\varepsilon|>0\) be smaller than a certain very small number, which depends only on \(d\) and on the bounds for the densities and the supports. Then for almost every \(V\) there are arbitrarily small solutions of (NLS) that are localized in space, uniformly in time, and almost periodic in time with infinitely many rationally independent frequencies. The excited sites depend on \(V\); they can be very sparse, but they can also have a lower density of at least \(1-C|\varepsilon|^{1/8}\). In this proof the parameters are the values of \(V\) at the excited sites. The other modes are governed by the restriction of \(H\) to the other sites, which does not contain these parameters. So no lower bound for combinations of eigenvalues is needed (and none is proved), only localization for small \(|\varepsilon|\). If finitely many sites are given at which \(H\) has well concentrated eigenfunctions, then most small quasi-periodic solutions of the linear equation over these eigenfunctions continue to (NLS).

\emph{Theorem 4 (fixed potential).} Let \(f(t)=\lambda t^p\), let the \(V_x\) in addition be identically distributed, and let \(|\varepsilon|>0\) be small. Then for almost every \(V\) and all \(\lambda\) the following holds. Over every sparse sequence of eigenfunctions of \(H\) that are sufficiently concentrated near one site, and for most choices of small amplitudes that decay exponentially in the position, (NLS) has an invariant torus of infinite dimension close to the torus of the linear equation. So here the sequence of modes and the size of the amplitudes are given in advance. For \(d=1\) there is a version for every \(\varepsilon\ne0\), over special eigenfunctions; they are rare if \(|\varepsilon|\) is large. The proof uses a bound as in Theorem~2(b). With such bounds one gets also long times: for almost every \(V\) as in Theorem~2(b), solutions of (NLS) with exponentially localized data stay localized for \(|t|\le|\lambda|^{-M}\), for every \(M\), if \(|\lambda|\) is small enough depending on \(V\), \(M\) and the data.

\emph{Credit and what was known.} \emph{Finitely many frequencies:} Bourgain and Wang (2008), with values of the potential as parameters; for a fixed potential, with the amplitudes as parameters, W.~Liu and W.-M.~Wang (2024), for \(d=1\) and every \(\varepsilon\ne0\) and also for every \(d\) and small \(|\varepsilon|\), and J.~Geng, Y.~Sun and W.-M.~Wang (2023; we could read only the abstract). \emph{Full dimension without the hopping term \(\varepsilon\Delta\):} J.~Fr\"ohlich, T.~Spencer and C.~E.~Wayne (1986) and J.~P\"oschel (1990), also for more general interactions than in Theorem~1; P\"oschel's actions can decay more slowly. For nonlinear Schr\"odinger equations on the circle with a Fourier multiplier as parameter: J.~Bourgain (J. Funct. Anal. 229 (2005) 62--94), where conditions on small divisors with products over all modes were introduced, which we use, and H.~Cong (Math. Ann. 390 (2024) 671--719) with a slower decay. \emph{Full dimension for a typical potential:} Bourgain himself (Geom. Funct. Anal. 6 (1996) 201--230, second part) for a nonlinear wave equation on an interval, where the eigenvalues are known asymptotically. \emph{With hopping:} M.~Johansson, G.~Kopidakis and S.~Aubry (EPL 91 (2010), 50001) gave numerical evidence for infinite-dimensional tori if \(d=1\). According to S.~Aubry (arXiv:2212.05771, Section~3.1) Fr\"ohlich, Spencer and Wayne conjectured that their theorem remains true for lattice systems whose linear part is completely localized. Apart from our papers we found no almost-periodic solutions of (NLS) with \(\varepsilon\ne0\) and infinitely many frequencies. We make two reservations. According to X.~Yuan (arXiv:1212.4559, p.~3) the theorem of 1986 can also be applied to a nonlinear Schr\"odinger equation with a random potential and hopping, see Section~4.2 there. We could not read that section; later authors, among them Wayne (1990), Bourgain (2006) and Bourgain and Wang (2008), do not treat this case as settled. Of a paper of H.~Cong, Z.~Liu, Z.~Zhang and J.~Zhao (J. Stat. Phys. 193 (2026), 132) on tori of full dimension for every fixed potential we could read only two pages, and we do not know whether its theorem applies to (NLS) written in the basis of the eigenfunctions of \(H\). A person should read these two papers before anyone claims priority. For the eigenvalues, the bounds of Wegner (one eigenvalue) and Minami (two close eigenvalues) are classical; for other special cases of Theorem~2 see the list of previous results.

{\sloppy The proofs are written up in five papers in the folder \texttt{papers/} of the repository. Theorem~1: ``Almost-periodic solutions with a full set of frequencies for the nonlinear random Schr\"odinger equation on the lattice'' (56 pages, 2026, \texttt{p218-}\allowbreak\texttt{full-}\allowbreak\texttt{dimensional-}\allowbreak\texttt{tori-}\allowbreak\texttt{random-}\allowbreak\texttt{nls.pdf}). Theorem~2: ``Non-resonance of the eigenvalues of the Anderson model, and long-time localization for the non-linear random Schr\"odinger equation at fixed hopping'' (36 pages, 2026, \texttt{p218-}\allowbreak\texttt{eigenvalues-}\allowbreak\texttt{anderson-}\allowbreak\texttt{model-}\allowbreak\texttt{nonresonance.pdf}). Theorem~3: ``Almost-periodic solutions of the nonlinear random Schr\"odinger equation for small hopping'' (27 pages, 2026, \texttt{p218-}\allowbreak\texttt{almost-}\allowbreak\texttt{periodic-}\allowbreak\texttt{solutions-}\allowbreak\texttt{small-}\allowbreak\texttt{hopping.pdf}) and, for a positive density of excited sites and for given sites, ``Almost-periodic solutions of the nonlinear random Schr\"odinger equation with a positive density of excited modes'' (34 pages, 2026, \texttt{p218-}\allowbreak\texttt{almost-}\allowbreak\texttt{periodic-}\allowbreak\texttt{solutions-}\allowbreak\texttt{positive-}\allowbreak\texttt{density.pdf}). Theorem~4: ``Almost-periodic solutions of the nonlinear random Schr\"odinger equation with the amplitudes as parameters'' (31 pages, 2026, \texttt{p218-}\allowbreak\texttt{almost-}\allowbreak\texttt{periodic-}\allowbreak\texttt{solutions-}\allowbreak\texttt{random-}\allowbreak\texttt{nls.pdf}). They were generated by an AI system (Grok Bot using Grok Build) and checked by other AI agents. Theorem~1 for the cubic equation passed two hostile audits, and three agents that had not seen the proof proved it again from the statement, one of them without a hint and two with a hint of one sentence. For the other functions \(f\) there were two hostile audits, too, and two new proofs, one without a hint and one with a hint of a few lines; both agents had worked on the cubic case before. The localization that is needed for \(d=1\) and every \(\varepsilon\ne0\) was audited by one agent and proved again from the statement by another one. The condition for \(d\ge2\) was found by this auditor and proved again by a third agent. The other rates of decay were audited by one agent and proved again by another one, from the statement and a list of three critical places. All this is relative to Theorem~2(c), which all these agents used as a hypothesis. It was audited twice, once by the agent that had found it, and not reconstructed. Theorem~2(a) passed a hostile audit and a blind reconstruction (of the linear independence over \(\Q\), not of the algebraic independence). Theorem~2(b) was only audited. Theorem~3, for sparse sites and for a positive density, passed two hostile audits, and in both cases it was reconstructed twice from the statement, once without a hint and once with a hint of one line. The statement on finitely many given sites was only audited. Theorem~4 and the theorem on long times were audited, and for a fixed potential with the necessary properties also reconstructed (Theorem~4 in a slightly weaker form); that almost every potential has these properties rests on bounds as in Theorem~2(b). The papers are not refereed, and no human has checked them.\par}
```

**To be filled in after the final verdicts of the referees (22:30 UTC).** Optional sentence for the last paragraph, directly before "All this is relative to Theorem~2(c)": `Three further agents read the printed text of the paper on Theorem~1 and found no gap.` Use it only if all three final verdicts are positive. With this sentence the sheet still has 7 pages (tested).

## (b) Status line and texts for the yaml files

One status line for all purposes:

> Answered positively: for almost every potential there are almost-periodic solutions, even on a full set of frequencies (invariant tori of full dimension), for small hopping and, in dimension one, for every hopping. AI-generated proof, audited by AI, not checked by a human; for tori of full dimension the proof uses a bound for the eigenvalues that was audited, but not reconstructed.

Entries (they parse as YAML):

```yaml
# project_status.yaml, under "solved:" (line of P218)
  P218: 'positive answer: if the V_x are independent with densities bounded by D_0 and with uniformly bounded supports, then for d = 1 and every eps != 0, and for d >= 2 and 0 < 32 d^2 D_0 abs(eps) < 1, for every nonconstant real analytic f and almost every V the equation i u_t = (eps Delta + V) u + f(abs(u)^2) u on Z^d has arbitrarily small solutions that are almost periodic in time on a full set of frequencies: every eigenfunction of eps Delta + V has a positive action and its own frequency, and the frequencies are rationally independent (invariant tori of full dimension); f(t) = lambda t^p with an integer p >= 1 is the equation of Bourgain and Wang (JEMS 2008), and d = p = 1 is the last item of problem (b) in the survey of Bourgain (2006) for his equation (1.1); the proof passed two hostile audits and two independent reconstructions (three for the cubic equation), relative to a bound for linear combinations of eigenvalues in finite volume from the same project, which was audited twice, but not reconstructed; for small abs(eps) and infinitely many, but not all frequencies there is a second proof without this bound (two hostile audits, two independent reconstructions); not answered: the systems (1.2) of Bourgain with more general interactions, discrete laws, larger hopping for d >= 2, typical data; 22 December 2026, passed hostile audit and blind reconstruction'

# problems.yaml, entry P218 (status and status_label stay OPEN, they are the literature verdict)
  our_progress: 'verified (passed hostile audit and blind reconstruction): the answer is yes. For independent V_x with bounded densities and supports, for small abs(eps) and, if d = 1, for every eps != 0, for every nonconstant real analytic f (in particular lambda abs(u)^(2p) u, p >= 1) and almost every V there are arbitrarily small solutions that are almost periodic in time on a full set of frequencies: every eigenfunction of eps Delta + V has a positive action and its own frequency (invariant tori of full dimension, the last item of problem (b) of Bourgain, 2006, for his equation (1.1)). This proof uses a bound for linear combinations of eigenvalues from the same project that was audited twice, but not reconstructed; for small abs(eps) and infinitely many, but not all frequencies there is a second proof without this bound. Also a Diophantine bound for all finite sets of eigenvalues in the localized regime (audited, not reconstructed), and almost-periodic solutions for fixed V with the amplitudes as parameters. Not answered: more general interactions, discrete laws, larger hopping for d >= 2, typical data'

# recorded_results.yaml
P218:
  date: '2026-12-22 07:28'
  title: Almost-periodic solutions with a full set of frequencies (invariant tori of full dimension) for the nonlinear random Schrodinger equation (positive answer to questions of Bourgain and Wang, 2008, and of Bourgain, 2006)
  keywords: [nonlinear random Schrodinger equation, almost-periodic solutions, invariant tori of full dimension, KAM theory, Birkhoff normal form, Anderson localization, small divisors, Diophantine properties of eigenvalues]
```

The date 07:28 belongs to the first positive answer (infinitely many frequencies, small hopping). If the new result gets its own time in the same time zone (UTC-8): the cubic case had passed all its checks at 10:53, all f at 11:23.

## (c) Text next to the disk (ASCII)

> Answered positively. For independent V_x with uniformly bounded densities (bound D_0) and supports, for every eps != 0 if d = 1 and for 0 < 32 d^2 D_0 |eps| < 1 if d >= 2, for every nonconstant real analytic f and almost every V, the equation i u_t = (eps Delta + V)u + f(|u|^2)u on Z^d has arbitrarily small almost-periodic solutions on a full set of frequencies: they fill invariant tori on which every eigenfunction of eps Delta + V has a positive action and its own frequency, and the frequencies are rationally independent. The case f(t) = lambda t^p, p >= 1, is the equation of Bourgain and Wang (2008); the case d = 1, p = 1 is the last item of problem (b) in Bourgain's survey of 2006 for his equation (1.1). The proof uses a bound for linear combinations of eigenvalues from the same project; this bound was audited twice, but not reconstructed. For small |eps| and infinitely many, but not all frequencies there is a second proof without this bound. Not answered: Bourgain's systems (1.2) with more general interactions, discrete laws, larger hopping for d >= 2, typical initial data. The solutions are extremely small. As far as we know the result is new (search up to 22 December 2026; two sources could be read only in part). AI-generated, audited by other AI agents, not refereed, not checked by a human.

Short form:

> For almost every V there are almost-periodic solutions on a full set of frequencies, for small hopping and, if d = 1, for every hopping (AI-generated, AI-audited, not refereed).

The sentence for the public that both auditors accept is in AUDIT8.md, Section 8. It must be accompanied by: "The proof, and the theorem on the eigenvalues of the linear operator that it uses, were written and checked by AI agents; no person has checked them. The hopping and the solutions must be extremely small, and nothing is said about typical initial data." (With the explicit condition and for d = 1 the words "the hopping" can be deleted.)

## (d) "Previous results"

All items stay as they are; they were true before 22 December 2026. Two optional additions:

1. At the end of the item "Infinitely many frequencies, but without the hopping term": `According to S.~Aubry, arXiv:2212.05771, Section~3.1, the authors of the paper of 1986 conjectured that their theorem remains valid for lattice Hamiltonians whose linear part shows complete Anderson localization.` (We read this section.)
2. In the item "A stronger form of the question": after the quotation `His equation (1.1) there is the cubic equation in dimension \(d=1\); his systems (1.2) have more general interactions of finite range.`

## (e) Sentences that should not be used

- "Solves problem (b) of Bourgain" or "solves the problem of Bourgain and Wang" without the hypotheses (almost every potential; bounded densities and supports; small hopping for d >= 2; his equation (1.1)).
- "For every hopping" without d = 1. "For every nonlinearity" without "f(|u|^2)u with a real analytic f". "For general short range interactions", "for his systems (1.2)".
- "For almost every V and all f (or all eps) at once": the exceptional set depends on eps, f and alpha.
- "The first ..."; "proves the conjecture of Froehlich, Spencer and Wayne"; "tori of full dimension were not known" (without hopping they are known since 1986).
- "Answers the question (1.4) of Bourgain and Wang" (localization for all times); "no spreading"; "stability"; "nonlinear Anderson localization"; "all solutions stay localized".
- "Typical", "generic" or "most" initial data; "positive measure in the phase space". (The measure is on the parameters: most rho in a product of intervals.)
- "Every mode stays present at all times", that is, a lower bound of |<phi_n,u(t)>| for all n: this is proved for a set of modes of density one; for the others only the coefficient of e^{-i omega_n t} is known.
- "Actions exp(-|x|^alpha)", "exp(-(log|x|)^kappa)" or "exp(-c|x|)" without "up to constants in the exponent" or an inequality; "for every rate c"; "optimal"; "polynomial decay is impossible".
- "The proof passed all checks" without the words on Theorem 2(c).

## (f) Later changes

1. **A gap in Theorem 1 or in Theorem 2(c) is found.** Use SHEET-TEXT-5.md again (without the pointer sentences of (g)). The disk stays green because of Theorem 3.
2. **A gap only in the part on the other rates of decay.** Delete in the paragraph after Theorem 1 the sentences from "Other rates of decay are possible, too." to its end, and in the last paragraph the sentence "The other rates of decay were audited ...".
3. **A gap only in the part on general f.** Replace "where f is real analytic near 0, not constant, and f(0) = 0" by "with f(t) = lambda t in Theorem 1", and change "What this answers": for the equation of Bourgain and Wang only p = 1; delete the sentence "For the other functions f ..." in the last paragraph.

## (g) Pointer sentences for the older papers

Line numbers of the files in `papers/` on 22 December 2026, 20:10 UTC. In the first three papers \cite{CP1} is the eigenvalue paper. I tested all changes in scratch copies: the numbers of pages stay the same (27, 34, 31, 36), no overfull lines, no undefined references. Ready patches: `/tmp/p218F/pointers/*.diff` (made with `diff -u old new`), complete new files next to them.

**Sentence for papers 1 to 3** (called POINTER below):

```latex
 (Added on 22~December 2026: tori of full dimension are constructed in \cite{CP4}, for small $|\eps|$ and, if $d=1$, for every $\eps\ne0$. That proof uses an estimate for the eigenvalues of $H$ in finite volume, which is proved in \cite{CP1}.)
```

**Bibliography item for papers 1 to 3** (called ITEM below):

```latex
\bibitem[CP4]{CP4} \emph{Almost-periodic solutions with a full set of frequencies for the nonlinear random Schr\"odinger equation on the lattice}, curated by P.~Ivanisvili, December 2026. Companion paper, generated by AI, not refereed.
```

| Paper | Place of POINTER | Place of ITEM | Also |
|---|---|---|---|
| 1. `p218-almost-periodic-solutions-small-hopping.tex` | line 160, item (3) "Not of full dimension", at the end, after "(on a full set of frequencies)'', is not answered here." | before `\bibitem[CSZ26]` (line 1153), after the `\fi` | the line `\enlargethispage{2\baselineskip}` before `\bibitem[St11]` (line 1181); without it the last reference goes to a new page |
| 2. `p218-almost-periodic-solutions-positive-density.tex` | line 181, item (2) "Not of full dimension", at the end, after "problem~(b) of \cite{Bo06} is not answered here." | before `\bibitem[DFP26]` (line 1343) | |
| 3. `p218-almost-periodic-solutions-random-nls.tex` | line 204, item (1) "Tori of full dimension", after "\cite{Bo06} is not answered", where also the word "here" is added: "is not answered here." | before `\bibitem[CSZ26]` (line 1172), after the `\fi` | `\enlargethispage{2\baselineskip}` before `\bibitem[St11]` (line 1206) |

**4. Optional, for the eigenvalue paper** `p218-eigenvalues-anderson-model-nonresonance.tex` (there CP1 and CP2 are the papers 1 and 3, so the new item is CP3): line 343, item (4), after "of these two only \cite{CP2} uses bounds of this kind.":

```latex
 (Added on 22~December 2026: with the bound of Theorem~\ref{thm:finite}(iv) almost-periodic solutions with a full set of frequencies are constructed in \cite{CP3}.)
```

and before `\bibitem[CS08]` (line 1232) the item above with `\bibitem[CP3]{CP3}`.
