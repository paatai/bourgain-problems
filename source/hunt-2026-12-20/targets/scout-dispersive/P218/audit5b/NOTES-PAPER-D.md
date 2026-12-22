# Independent reading of the paper on Theorem D (positive density of excited modes)

Reader: the agent of AUDIT5B.md and AUDIT5C.md (22 December 2026).
File: `papers/p218-almost-periodic-solutions-positive-density.tex`.
Versions: `223a17c6...` (16:34 UTC, 140675 bytes, 32 pages), read completely twice; `cd97b694...` (17:09 UTC, 145305 bytes, 33 pages), compared word by word with the first one, all changed places read, Sections 5.3 to 7 read once more in this version. I did not read AUDIT-PAPER-POSITIVE-DENSITY.md, AUDIT5D*.md, AUDIT5E*.md, BLIND7-B.md or the constructor's text. Nobody ordered this reading; it does not depend on the other referee.

## 1. Result

**Theorems D and C as printed in cd97b694: VALID. No gap, no error in a statement or in a proof.** One credit is missing (Section 4, fix B1). It concerns Bourgain himself. The same omission is in the small-hopping paper, in the paper with the amplitudes as parameters and, in a worse form, on the sheet of the problem.

## 2. What was checked

| Section | Main points | Result |
|---|---|---|
| 2 | Lemma 1 (Schur complement, induction, q^\|x-y\|); Lemma 2 (V_x = F(E), averaging, C_psi, also when E is an eigenvalue of H'); Lemma 3 (a)-(c), on Z^d with Fatou; Lemma 4; Lemma 5 (W^T W = 1, W^T X = 0, M, M_1, M_2, Lipschitz bounds with only one V_i varied) | OK |
| 3 | Lemma 6, all constants; bracket and gauge invariance | OK |
| 4 | Prop. 7 (b): at most 21\|Lambda\|^2 functions, phi changes at least by 5/8 of the change of V_i, diameter at most 4 gamma/varpi_k; (a): signs in the homological equation, powers of 1/gamma (2 for vectors and for matrices with one weight, 3 with both weights, 6 for the Lipschitz constants), beta^(5/4) | OK |
| 5 | (W1)-(W4), table of scales, losses of the strips, Lemma 8 (products), Lemma 9 (smallest exponent 4(2/3 - 1/100) - 2 = 0.6267 > 0.6), (N1), (N2), Lemma 10, step from m to m+1, Prop. 11 (a)-(d), Kronecker, Fourier-Bohr, measurability | OK |
| 6 | Lemma 12 (with kappa_2 = 14d+13 the three numbers in the proof are of the order R_m^(-9d-9), R_m^(-5d-5), R_m^(-1)), at most R_m^(kappa_2+1) histories when one V_i varies, Prop. 13, (b)-(f), injectivity, Lemma 14 (1)-(4) | OK |
| 7 | Lemma 15, 3/8 > 1/3, 67/80 > 5/6, orthonormality, injectivity, density at 0 | OK |

Places where I tried to break the proof: hidden dependence of S on the varied value V_i (excluded by the count of histories, and the diameter argument needs only two points of a set without structure); the shells Omega_m contain no excited site, so the localization there does not depend on the parameters; S^(m+1) does not meet Lambda_m, so the objects of stage m do not change when V_j, j in S^(m+1), varies; the choice of L before S; "for almost every V" depends on eps, lambda, p, alpha (the paper says so).

## 3. Numerical tests (scripts in this folder)

- `d1b_split_mp.py/.out`, Lemma 5 **inside its range** (q <= e^(-5): |eps| <= 4.5e-7 for d = 1 and 1.1e-7 for d = 2 when V is uniform on [0,1]); 160 digits, no cut-off for small entries; 17 sites (d = 1), 25 sites (d = 2), five examples. The map is unitary, and M_1 = M_2 = 0 for B = Lambda, up to 1e-159. All constants C in (MW), (Wj), (X), (trunc) with the weights of the lemma are at most 0.82, and at most 20 for the Lipschitz constants; the operator norm of the Lipschitz quotient of M is at most 2e-5 |eps|.
- `d1_split.py/.out`, the algebra of Lemma 5 for larger eps (1e-5 to 1e-2, **outside** the range of the lemma): unitarity 4e-15, the formula for M 4e-16. The constants of the decay are at most 10 for eps <= 1e-4. For eps = 0.003 and 0.01 the decay e^(-4|x-j|) fails (constants 9e3 and 4e9), as one expects there.
- `d2_shell.py/.out`, Prop. 7: with a random potential in the shell the weighted solutions stay bounded (vectors for shells of thickness 5, 10, 15, 20; matrices only for 5 and 10); with a constant potential in the shell they grow about like e^l. So the localization in the shell is really used, and it is needed.
- `d3_scales.py/.out`, Section 5.2: 4 <= n <= 7, v_m >= 2 and bounded, loss of the strips at most 0.345 s_q < 1/2 s_q; Lemma 8 with all sites of the box counted as excited, m <= 120. For d = 1, alpha = 1/2 the inequality of Lemma 8 is false for L = 1e20: in the stages 71 to 76 the loss sigma_j of the first ring, which decreases like (m-q+1)^(-2), is smaller than the logarithm of the factor of the outer sites of this ring (m = 71: 561.1 against 6 log(1+R_1^2) + 2 log 2 = 562.3). It is true for L = 1e27. This is no contradiction, since L >= L_0; it shows that L_0 is larger than 1e20 there.

New statements of cd97b694 that I checked:

| Statement | Check |
|---|---|
| eps_0 < 1.3e-6 for d = 1, V uniform on [-1,1] | D_1 = 3, q = 6\|eps\|^(1/2) <= e^(-5) gives \|eps\| <= 1.261e-6: OK |
| all rho_j < exp(-L^alpha) | rho_j <= 2 exp(-(8/3)(2L)^alpha): OK |
| S does not depend on lambda, p, tau | (SmV) contains only V, eps, alpha, L: OK (the lower bound for L depends on lambda and p) |
| L replaced by 2L changes S only in a finite ball | R_m(2L) = R_(m+1)(L), and the rings from the second one on are the same sets: OK |
| (e) with c_j = X_jj in [9/10,1] and h_j | X has orthonormal columns, so X_jj <= 1; (hj): OK |
| L_0 tends to infinity for alpha -> 0 and alpha -> 1 | R^alpha and R^((1-alpha)/2) must be large: OK |
| C_0 is the same constant in (a), in Lemma 3 (c), in Lemma 14 and in Theorem C (i) | OK |
| history = set of V_i that is not an interval | Prop. 7 (b) compares two points only: OK |

It compiles without a warning (33 pages), and the PDF in `papers/` has the same text as my compilation.

## 4. Credits (cd97b694)

Compared with the sources and correct: [Bo05] (abstract), [Bo06] (Theorem 1.1, problem (b), p. 184, Theorem 4.1 with (4.2)), [CLSY18] (Theorem 1.1, (1.8), Remark 1.2), [Co24] (sigma > 2, (1.5) 'firstly given by Bourgain'), [BMP21] (Definition 1.1), [CDZZ26] ((1.6): integer powers of the actions), [DFP26], [BP26] (abstracts), [GSW23] (both quotations are in the abstract), [Au22] (Section 3.1), [Yu12] ((1.5)), [Wa90] (p. 480), [LW24] (Theorems 1.1 and 7.1, Remark 16); the number of the section in '[CP3, Section 1.3]'. The decay that the paper reports for [Po90], e^(-log^b|j|) with b > 1 for couplings of neighbours, agrees with [Bo06, p. 184], [Co24, after (1.10)] and [Yu12]. Not checked by me: the condition O(|I|^a), a > 1, in [Po90].

### B1 (needed): Bourgain's own construction of 1996 is not mentioned

J. Bourgain, *Construction of approximative and almost periodic solutions of perturbed linear Schroedinger and wave equations*, Geom. Funct. Anal. 6 (1996), no. 2, 201-230. Preprint IHES/M/95/80, freely accessible: repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/BOURGAIN/1990-1995/M_95_80/M_95_80_web.pdf

- Second part of the summary: almost periodic solutions of y_tt - y_xx + V(x)y + eps F'(y) = 0 with Dirichlet conditions, for a typical real analytic V; 'The frequencies of these solutions form a full set'; there is 'a strong decay assumption' on the amplitudes.
- Section 6 of the preprint (p. 17): the number of frequencies 'will be increased slowly and the essential point is to make the process work by letting the a_j's go fast enough to zero, without having to decrease the eps (perturbation).' The eigenvalues are the parameters, 'by variation of the potential'. Result: Proposition 6.104.
- Bourgain and Wang refer to it in the passage from which our problem is taken (J. Eur. Math. Soc. 10 (2008), p. 7): 'In [B2], the construction of almost-periodic solutions for 1-D nonlinear Schroedinger and wave equations under Dirichlet boundary conditions was made possible by the precise knowledge of the spectrum of the linear operator and the fact that the perturbation is quartic (in the Hamiltonian).'
- The abstract of [Bo05], which the paper on Theorem D reports, names two papers for the first kind of tori: Bourgain 1996 and Poeschel 2002. The paper names only the second one.
- Cong, Mi, Shi and Wu (DCDS 2019) and Cong (Math. Ann. 2024) call it the first result on almost periodic solutions for Hamiltonian PDEs.
- My own report AUDIT5B.md names it for this idea (Section on novelty). I did not notice its absence when I refereed the small-hopping paper and the sheet text. This was my omission.

It does not touch the novelty: on an interval the eigenvalues are separated and their asymptotic behaviour is known (for the wave equation the frequencies are pi j + O(1/j)); for eps Delta + V on Z^d nothing of this kind is available.

**Paper on Theorem D**, Section 1.3 (patch: `fix-Bo96-positive-density-cd97b694.diff`; the patched file compiles without a warning, 34 pages).
Old: `as in \cite{Po02}, and those that are obtained by treating all modes at once, with an explicit decay.`
New: `as in his paper \cite{Bo96} and in \cite{Po02}, and those that are obtained by treating all modes at once, with an explicit decay, as in \cite{Po90} and \cite{Bo05}. (In \cite[Section~6]{Bo96}, on wave and Schr\"odinger equations on an interval, the linear part $-\partial_x^2+V(x)$ is not diagonal either. There the eigenvalues, whose asymptotic behaviour is known, are the parameters, by variation of the potential.)`
The patch also contains one entry in the list of the sources that were read in part, and the new entry [Bo96]. The writer should look at the summary and at Section 6 of the preprint himself before he prints this.

**Small-hopping paper**, version 8cf1a131, Section 1.3 (patch: `fix-Bo96-small-hopping-8cf1a131.diff`; the patched file compiles without a warning, 27 pages). Text: F27 in AUDIT-PAPER-SMALL-HOPPING.md.

**Sheet of the problem** (`problems/p218-almost-periodic-solutions-nonlinear-random-schro/problem.tex`, line 115; the same sentence in line 58 of SHEET-TEXT-5.md and of SHEET-TEXT-5-without-D.md). The sentence there is wrong, not only incomplete.
Old: `The idea to excite more and more modes with rapidly decreasing amplitudes is due to P\"oschel (2002).`
New: `The idea to excite more and more modes with rapidly decreasing amplitudes was used before by Bourgain himself (Geom. Funct. Anal. 6 (1996) 201--230, second part: almost-periodic solutions of a nonlinear wave equation on an interval, for a typical potential and with a full set of frequencies) and by P\"oschel (2002).`

**Paper with the amplitudes as parameters** (`p218-almost-periodic-solutions-random-nls.tex`, a1f51a8a; I looked only at these places).
Line 214, old: `is an idea of P\"oschel \cite{Po02}.` New: `is an idea that was used by Bourgain \cite[Section~6]{Bo96} and by P\"oschel \cite{Po02}.`
Line 176, old: `see P\"oschel \cite[Main Theorem]{Po02}, Biasco,` New: `see Bourgain \cite[Section~6]{Bo96}, P\"oschel \cite[Main Theorem]{Po02}, Biasco,`
Line 176, old: `In all these papers the frequencies are perturbations of $j^2$, $j\in\Z$.` New: `In all these papers the frequencies are, up to a constant factor, perturbations of $j^2$, $j\in\Z$ (for the wave equation in \cite{Bo96}: of $j$).`
Also the new entry [Bo96] (text in both patches).

### B2 (optional)

- **Du, Tong and Li**, *The persistence of full dimensional invariant tori in parameterized Hamiltonian lattice systems*, Nonlinearity 38 (2025), doi:10.1088/1361-6544/addbba. A sceptical reader may ask about it, because its application (6.79), Corollary 6.1, has the coupling eps sum P_ij(y_i,y_j) cos(x_i - x_j) on Z^n, and in action-angle variables a hopping term has this form with P_ij = 2(I_i I_j)^(1/2). It does not cover the hopping. The hypothesis is |P_ij| <= c exp(-theta log^gamma|i| - theta log^gamma|j|) with theta > w, on the domain sum |y_j| e^(w[j]) < s, [j] = 1 + log^gamma(1+|j|). The square roots are analytic there only if I_j >= s e^(-w[j]). So the hypothesis implies |P_ij| <= C (I_i I_j)^(theta/w) with theta/w > 1, while the hopping term has the exponent 1/2. (For w = 0 all I_j >= s, and the solution is not in l^2.) A possible sentence for Section 1.3: `A recent theorem of Du, Tong and Li \cite[Corollary~6.1]{DTL25} allows couplings of the form $P_{ij}(y_i,y_j)\cos(x_i-x_j)$, but at infinity they must tend to $0$ faster than the product of the actions of the two sites; a hopping term does not.`
- The first theorem of Froehlich, Spencer and Wayne: \cite[Theorem 1.1]{Bo06} refers to their article in Lecture Notes in Phys. 262 (Ascona 1985). The small-hopping paper says so ([FSW86b]); this paper does not.
- 'Finitely many frequencies': the small-hopping paper also names Wang (Canad. Math. Bull. 2026) for solutions of order one at small eps.
- Limit (1): 'for d = 1 and alpha = 1/2 the proof needs L > 10^20' would make 'very large' concrete (Section 3, `d3_scales`).
- Provenance, last but one paragraph: if this reading is to be counted, 'Finally two other AI agents read the text of this paper independently of each other as referees; one of them had audited the first proof of Theorem 2.' The rest can stay.

## 5. Novelty

Five web searches on 22 December 2026, two during the reading and three at 17:27 UTC (full-dimensional tori and infinitely many frequencies for lattice systems; almost-periodic solutions of the lattice equation with random potential and hopping; KAM theorems with a non-diagonal linear part; papers of 2025 and 2026). No competing result among the hits. The search for Theorem A in AUDIT5B.md, Section 5, covers the same literature. A web search cannot prove novelty.

| Paper | Why it does not compete |
|---|---|
| Du, Tong, Li (Nonlinearity 2025) | see B2: the coupling must decay faster than the product of the actions |
| Tong, Li (arXiv:2508.13501v3) | integrable part nondegenerate in the actions, not random; coupling constants eps_n that decrease rapidly in n |
| Wu, Yuan (arXiv:1810.03135) | short range, perturbation of high order in the actions |
| Fontich, de la Llave, Sire (mp_arc 12-26) | translation invariant; the other sites stay near a hyperbolic fixed point; the solutions do not decay |
| Shi, Wang (Forum Math. Sigma 14 (2026), e88) | finitely many frequencies (Theorem 1.1). **Trap:** the search engine reported 'solutions almost-periodic in time' for this paper. The sentence in the paper, after (1.6), is about the uncoupled linear equation (1.5) |
| Hu, Sun (arXiv:2603.09243); Geng, Sun, Wang (Potential Anal. 2026) | finitely many frequencies |

The reservations of the paper about [FSW86] (Section 4.2) and [CLZZ26] remain: I could not read the full texts either. In favour of the paper: Johansson, Kopidakis and Aubry ([JKA10], p. 2) write that Froehlich, Spencer and Wayne proved the existence of such tori 'only in a special family of modified random DNLS-type systems not including eq. (1)', where (1) is the cubic equation with hopping for d = 1.

## 6. Addendum (18:48 UTC): version of 18:22 UTC (sha256 ef6844b0670e5776..., 34 pages)

Word-by-word comparison with cd97b694. All changes are in the abstract, the introduction (Sections 1.2 and 1.3), the Provenance and the list of references; no statement and no proof has changed.
- B1 (Bourgain 1996) is included; the new sentences agree with the source.
- 'L > 10^20 for d = 1, alpha = 1/2' agrees with `d3_scales`; Wang 2026 is described as in the small-hopping paper; 'is not answered here' instead of 'stays open' is right, since companion texts treat the question.
- New: Dong-Jian-Yuan, arXiv:2609.22808. The description (one event of probability one for all finite sets of modes; relative measure of the amplitudes tends to 1) agrees with the abstract on arXiv; I did not read the paper.
- The sentence on the two referees is right as far as it concerns me.
It compiles without a warning, and the PDF in `papers/` has the same text. No new remarks.
