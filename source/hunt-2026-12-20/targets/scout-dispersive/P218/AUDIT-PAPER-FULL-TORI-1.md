# P218: hostile referee report on the printed text of the paper on Theorem F, versions v02, v05, v08 and v09

Part 1 (Sections 0-6 of this report): Sections 1-9 and Appendix A of the paper, v02. Part 2 (Sections 7-12): Section 10 of the paper, Theorem 2 (every power, every analytic f). Part 3 (Sections 13-19): comparison v02 -> v05 and Section 11 of v05 (other rates). Part 4 (Sections 20-23): comparison v05 -> v08, the text on the referees in the Provenance. Part 5 (Sections 24-26): comparison v08 -> v09.

22 December 2026, 19:26 UTC to the time in the last line. Referee: an AI agent. No person has checked this report or the paper.

Text: "Almost-periodic solutions with a full set of frequencies for the nonlinear random Schroedinger equation on the lattice", v02.
Frozen copies in `audit-paper-full-torus-1/`: `v02.tex`, sha256 `677d9fdd7243fed32becf69352e0d452afe5f37e0353cac4939379cda272f452` (2136 lines); `v02.pdf`, sha256 `df76414e00915405352d319cda7ad0405d60c1f6912d7776bee38425265a4d31`.
All line numbers are those of `v02.tex`, all theorem numbers those of `v02.pdf`.

What I read: abstract, Sections 1-9 (l. 101-1455), Remarks and Provenance (l. 1922-1955), Appendix A (l. 1960-2049), completely and twice; each estimate was derived again by hand both times. The companion paper [CP1] as far as it is quoted (sha256 bf9d1e51...). Section 10 (l. 1456-1920) was read later in the same way; see Part 2.

What I knew before: I audited the proof of (Loc) for d = 1 (AUDIT8-LOC.md), Theorems A-C, and the papers on small hopping and on Theorem D. I have not read the report of the other referee of this paper.

STATUS: all five parts are FINAL (Part 1 for v02; Parts 2 and 3 for v05; Part 4 for v08; Part 5 for v09). Final verdict for v09: VALID, given the quoted theorem \eqref{eq:P5} (Section 24).

## 0. Verdict

**VALID WITH MINOR FIXES** for the cubic equation (Theorem 1, Corollary 1, Proposition 1), given the quoted theorem (5th display of Section 2, \eqref{eq:P5}) of the companion paper. I assumed that the text contains an error and looked for it at every place named in the order and at every inequality. **I found no error and no gap in the mathematics of the printed text.** The statements (a)-(g) of Theorem 1 are exactly what Sections 8 and 9 prove. The introduction does not exaggerate: it says clearly that only Bourgain's model (1.1) is treated, not (1.2).

The remarks in Section 2 concern wording, notation and the Provenance. None of them changes a statement or a proof. One of them (R6) is an offer: a much better explicit condition on eps for d >= 2.

## 1. Result per section

| Part | Lines | Result |
|---|---|---|
| Abstract | 101-109 | minor fix R2 |
| 1 Introduction, Theorem 1, Corollary 1, comments (1)-(6) | 113-277 | minor fixes R1, R3, R4; no exaggeration |
| 2 Localization, rings, modes, good potentials, cells (Lemmas 2-5) | 279-567 | OK (offer R6) |
| 3 Norms, flows, products, KAM step (Lemmas 6, 7, Prop. 8) | 569-767 | OK (optional R7, R8) |
| 4 Induction hypothesis (E_m) | 769-824 | OK |
| 5 Normal form around the torus of stage m (Lemma 9, Props. 10, 11) | 825-974 | OK |
| 6 Opening map, KAM steps (Lemmas 12, 13, Prop. 14) | 976-1170 | OK (optional R9) |
| 7 Twist and measure (Props. 15, 16) | 1171-1254 | OK |
| 8 Limit (Prop. 17) | 1255-1364 | OK (optional R10) |
| 9 Eigenfunctions of H, end of the proof (Prop. 18) | 1365-1455 | OK (R3) |
| Remarks | 1922-1934 | OK |
| Provenance | 1935-1955 | minor fixes R5 |
| Appendix A, d = 1 (Lemmas 30, 31) | 1960-2049 | OK |
| Quoted theorem \eqref{eq:P5} | 351-364 | quoted correctly (optional R11) |

## 2. Remarks (can be forwarded word for word)

### 2.1 To be corrected

**R1 (l. 199, wording).** Bourgain writes only "where {V_j | j in Z} is a random potential" and gives no law. The theorem needs bounded densities and bounded supports; the sentence after Corollary 1 should say so.
Old:
```
This is a positive answer to the last part of Bourgain's problem for his equation (1.1).
```
New:
```
For random potentials as in \eqref{eq:V} this is a positive answer to the last part of Bourgain's problem for his equation (1.1).
```

**R2 (abstract, l. 108, wording).** In the first cube the logarithm of all actions is about -R_1^alpha and not -|x|^alpha.
Old:
```
the logarithm of the action of a mode at the distance $|x|$ from the origin is of the order of $-|x|^\alpha$
```
New:
```
the logarithm of the action of a mode at a large distance $|x|$ from the origin is of the order of $-|x|^\alpha$
```

**R3 (two meanings of S').** S' is the set of the modes with nearly constant modulus (Theorem 1(g) and what belongs to it) and also an arbitrary finite index set of angles (Section 3, l. 576-734, and l. 1116). Rename the first one, for example to `S^{\flat}` (this symbol is not used in the paper). Places: l. 184 (2 times), 188 (2), 205 (1), 209 (3), 1445 (2), 1453 (1, "So $n\in S'$").

**R4 (l. 205, comment (1), a reason is missing).** The bounds for rho_n in terms of a maximum point x need n in S^(m) with the same m as in (g). This is true but not said.
Old:
```
If $n\in S'$ and $x$ is a maximum point of $|\vphi_n|$ as in (g), then $\exp(-A^\alpha|x|_\infty^\alpha)\le\rho_n\le2\exp(-|x|_\infty^\alpha)$ for $m\ge2$.
```
New (with the symbol of R3):
```
Let $n\in S^{\flat}$, and let $x$ be a maximum point of $|\vphi_n|$ as in (g) with $m\ge2$. Then $n\in S^{(m)}$, because $\vphi_n$ is close to a function that vanishes outside of one ring $B_q$, where $n\in S^{(q)}$ (see \eqref{eq:phipsi}). So $\exp(-A^\alpha|x|_\infty^\alpha)\le\rho_n\le2\exp(-|x|_\infty^\alpha)$.
```
(Proof: for n in S^(q) that is not a shell mode, psi_n = 0 outside B_q, so |phi_n| <= e^{-nu l_{q-1}} there, while max|phi_n| >= |B_q|^{-1/2} - e^{-nu l_{q-1}}. So R_{q-1} < |x| <= R_q, that is q = m.)

**R5 (Provenance, l. 1938 and l. 1952).** Three corrections.
(i) The hint. The head of BLIND10.md says "a hint of a few lines", not one sentence. Old: `one of them had received one sentence of hint in addition.` New: `one of them had received a hint of a few lines in addition.` (If the head of the file is wrong, correct the file instead.)
(ii) The second reconstruction has a "normal form" for the linearized operator (its Section 3.4), but no Birkhoff normal form. Old: `The other one uses no normal form;` New: `The other one uses no Birkhoff normal form;`
(iii) The placeholder `\textbf{[F-REFEREES: result of the referees of this text; to be filled in.]}` must be replaced. Proposal for my part: `Another AI agent, which was asked to find errors, read Sections~\ref{sec:intro}--\ref{sec:eigen} and Appendix~\ref{sec:dimone} of this text completely and derived every estimate again. It found no error and no gap; its small corrections are entered here.`
The other sentences on Theorem 1 that I can check are true: two reconstructions; the one without a hint uses a Birkhoff normal form (order 300) and a bounded number of KAM steps in each stage; the other one uses contractions for the torus and for the reducibility; ratios A^alpha >= 1000 and >= 200; Lemma 30 was proved again from its statement only (head of BLIND11-LOC.md).

### 2.2 Offer (improves the paper; not necessary)

**R6 (Proposition 1(a): eps_0 = 1/(32 d^2 D_0) in the place of e^{-10}(2d(1+4D_0))^{-2}).** The printed proof gives this without any new idea, if the a priori bound \eqref{eq:apriori} is taken in its sharp form. For V_x uniformly distributed on [-1,1] the condition is then |eps| < 1/64 for d = 2 in the place of 3*10^{-7}. This is my addition from AUDIT8-LOC.md; according to its head BLIND12-LOC2.md has reconstructed it with exactly these constants. I derived it again here and tested it (`s4_loc_constant.py`). Nothing else in Sections 2-9 uses the smallness of eps or the value nu = 1. The changes:

l. 150. Old: `\item[(a)] $d\ge1$ and $0<|\eps|\le\eps_0:=e^{-10}(2d(1+4D_0))^{-2}$;`
New: `\item[(a)] $d\ge1$ and $0<|\eps|<\eps_0:=(32d^2D_0)^{-1}$;`

l. 196 (Corollary 1). Old: `$0<|\eps|\le\eps_0$` New: `$0<|\eps|<\eps_0$`

l. 205. Old: `The number $\eps_0$ is also tiny: for $V_x$ uniformly distributed on $[-1,1]$ and $d=2$ it is about $3\cdot10^{-7}$. For $d=1$ no such condition is needed; but the rate $\mu_*$ in (Loc) that our proof gives is tiny, too, about $10^{-7}$ for this law and $\eps=1$, and then the solutions are even smaller.`
New: `The number $\eps_0$ is not tiny: for $V_x$ uniformly distributed on $[-1,1]$ and $d=2$ it is $\frac1{64}$. For $d=1$ no such condition is needed; but the rate $\mu_*$ in (Loc) that our proof gives is tiny, about $10^{-7}$ for this law and $\eps=1$, and then the solutions are even smaller.`

l. 297. Old: `In this section we prove Proposition~\ref{prop:loc}(a); in this case $\nu=1$.` New: `In this section we prove Proposition~\ref{prop:loc}(a).`

l. 326. Old: `We show that (Loc) holds with $\mu_*=5$ and $C_{\mathrm{loc}}=1+D_0(2V_*+2)$. The first part of the proof is` ... `Let $D_1=1+4D_0$ and $\mathsf q=2dD_1|\eps|^{1/2}$. Since $|\eps|\le\eps_0=e^{-10}(2dD_1)^{-2}$, we have $\mathsf q\le e^{-5}$ and $2d|\eps|\le1$.`
New: `Let $D_1=(8D_0)^{1/2}$ and $\mathsf q=2dD_1|\eps|^{1/2}=(32d^2D_0|\eps|)^{1/2}$. So $\mathsf q<1$. We show that (Loc) holds with $\mu_*=\log(1/\mathsf q)$ and $C_{\mathrm{loc}}=1+D_0|I|$. The first part of the proof is` ... (the sentence on Aizenman and Molchanov stays).

l. 332. Old: `\E|V_x-v|^{-1/2}\le1+D_0\int_{-1}^1|t|^{-1/2}\,dt=D_1.`
New: `\E|V_x-v|^{-1/2}\le D_0\int_{-1/(2D_0)}^{1/(2D_0)}|t|^{-1/2}\,dt=(8D_0)^{1/2}=D_1,`
and after the display: `because among all probability densities that are at most $D_0$ the density $D_0$ on the interval with the centre $v$ and the length $1/D_0$ gives the largest value.`

l. 349. Old: `\eqref{eq:Loc} with $\mu_*=5$ follows` New: `\eqref{eq:Loc} with $\mu_*=\log(1/\mathsf q)$ follows`

The sentence on eps_0 after Theorem 2 (l. 229, "depends only on d and D_0") stays true. The words "for small |eps|" for d >= 2 in the abstract and in l. 143 stay true as well.

### 2.3 Optional

**R7 (l. 606-610).** The remark on convexity with the display \eqref{eq:convex} is not used anywhere. Delete from `If $w=w_0^t$ with a fixed weight $w_0$` to the end of this display; `Finally, if $c$ is the coefficient` becomes `If $c$ is the coefficient`.

**R8 (Prop. 8, l. 727-732).** If \cX is empty, \eqref{eq:div} gives no condition on k.omega. The proposition is used only with \cX = \cO_{m+1}, which is never empty. If wanted: `$a,a'\in\cX$` -> `$a,a'\in\cX$ (for $\cX=\emptyset$ this means $|k\cdot\omega|\ge\hat e^{1/100}\varpi_k^{-1}$)`.

**R9 (l. 1120 and 1124, two forward references).** "(d) below" and "(see below)" refer to part (d) of the proof of Prop. 14, which comes after all N steps. There is no circle, since only the changes in the steps before are used, but the reader has to find this out.
Old: `by Lemma~\ref{lem:cell}, Lemma~\ref{lem:block}(c) and (d) below.`
New: `by Lemma~\ref{lem:cell}, Lemma~\ref{lem:block}, Lemma~\ref{lem:open}(c) and since the steps before change the frequencies at most by $\sum_{{j'}<j}e_{j'}$.`
Old: `and by \eqref{eq:delta} for $q=m+1$ (see below) the difference`
New: `and by Lemma~\ref{lem:open}(c), Proposition~\ref{prop:four}(a) and the same remark the difference`

**R10 (l. 1290-1318).** A_q (a size) stands next to the integer A. `\mathsf a_q` is free.

**R11 (after \eqref{eq:P5}, l. 364).** [CP1] proves the estimate for |c_1E_1+...+c_jE_j-c_0| with every real c_0. One could add to the parenthesis: `(In \cite{CP1} a constant term is admitted, too; we do not need it.)`

## 3. Answers to the places named in the order

1. **Definitions before use.** All in order. The only forward references are those of R9 and the domain of Psi_m (l. 809, proved in Section 8.1(iii)); neither is used before it is proved.
2. **Order of the constants.** Table 1 is right: J; nu, C_loc; kappa_0; A, N; l_*, C of \eqref{eq:P5} for M = 2J+2; kappa_1; kappa_2 > kappa_1 (Lemmas 3-5; the constants C in the proof of Lemma 3 depend on kappa_1, not on kappa_2); kappa_3; L_0. No constant depends on V, tau, m or L. The number of stages is infinite, but each inequality "for L >= L_0" has the form \eqref{eq:negl} or that of Lemma 7 and holds for all m at once. L depends on V only at the end (Borel-Cantelli, l. 1250).
3. **Induction hypothesis versus KAM step.** Compared item by item (Section 4.4 below). Everything in (E_{m+1}) is proved, also (d) for partial sums of the KAM steps, which Prop. 15 needs in situation (I).
4. **Opening of the new modes, boundary modes.** The five classes (A)-(E) are disjoint and complete; the sizes are right (Section 4.3). That the quartic form is carried completely is necessary and is done correctly: in my example (`s2_rings.py`) the formula for C_{nn'} holds up to 2*10^{-5} with the complete form and fails by 7*10^{-2} if only the averages are carried.
5. **Measure.** For fixed k and m there are at most R_{m+1}^C other data, a condition fails on a set of measure R_{m+1}^C rho_m^2/varpi_k (rho_m = \vr_m), and sum_k 1/varpi_k <= 2 handles all k of unbounded length at once. For k = 0 the gauge invariance leaves only combinations of at most 2J+2 = 2602 eigenvalues in two rings; these are the conditions (G2), (G3), which do not depend on tau, and here a bound for a bounded number of eigenvalues is sufficient. For k != 0 the alternative (V)/(tau) gives the twist, with no information on the spectrum.
6. **Real and complex parameters.** V and tau are always real, functions of them are only Lipschitz; only theta, y, z are complex. The Schwarz lemma and Cauchy's estimate are used only in theta, y, z and in the auxiliary variable zeta.
7. **Almost every V.** Union bound, Fubini, Markov, Borel-Cantelli over L = 2^i: right. The null set depends on eps, lambda, alpha; this is said (comment (4), l. 211, and l. 1250).
8. **Rational independence.** \eqref{eq:divnf} with j = 0 holds at every stage m with supp k in S_m, and |omega - omega^(m)| <= 2\vr_{m+1}^{0.9}: right.
9. **Almost periodicity, closure of the orbit.** Continuity of U on T^S with the product topology, Kronecker, injectivity by Fourier coefficients: right; g_n does not depend on theta_n, so the coefficient is rho_n^{1/2}(1+O(1/200)).
10. **(g) in the stronger form.** Right, including the case m = 1 (only the upper bound |x| <= R_1-3l_1 is used, because shell modes have q >= 2).
11. **d = 1, rings that are unions of two intervals.** Right: simple spectrum makes every eigenfunction live on one interval; \eqref{eq:P5} holds for these rings; no step uses that a ring is connected.
12. **Quoted theorem.** It is Theorem 3(iv) of [CP1] (numbering of the PDF). Hypotheses there: (D) only (independent V_x, densities <= rho, support in [-W,W], W >= 1; laws may depend on x), no localization, 0 < s < 1/4, beta > 2m+5, finite L_0(m,d,s,beta)-regular sets, |c| >= 1, every real c_0, eta > 0. v02 takes s = 1/5, beta = 2M+6 > 2j+5 for all j <= M, c_0 = 0 and the largest of the constants for j <= M. This is a correct special case. "Distinct eigenvalues" means different numbers; that different indices give different numbers is Lemma 2, and l. 425 says so.
13. **Exaggeration.** None found. The abstract, l. 199-204, comments (1)-(4) and Remark (2) state the limits: only (1.1), no discrete laws, extremely small solutions, existence only, nothing on typical initial values. With R1 the claim on Bourgain's problem is exact.

## 4. Own derivation, main points

### 4.1 Sections 2 and 3
- Lemma 2: F(E) = E+eps^2<chi,(H'-E)^{-1}chi>, F' = |psi(x)|^{-2}; |psi(x)|^{3/2}|psi(y)|^{1/2} = F'^{-1}|eps((H'-E)^{-1}chi)(y)|^{1/2}; the substitution V_x = F(E) cancels F'. Values V_x with an eigenvalue in spec(H') and psi(x) != 0 are finitely many.
- Prop. 1(a): induction with |x'-y| >= |x-y|-1; Cauchy-Schwarz with the split 3/4+1/4.
- (G1): probability <= 2|La_m|^2 C_loc R_m^{-2d-2} <= CR_m^{-2}. (G2), (G3): a number of coefficient vectors that does not depend on m; <= R_m^{-1} for large kappa_1.
- Lemma 4(c): d/dV_x of <v,Hv>, v = sum eta(a)psi_a with fixed eta; the error term is E_n d/dV_x |v|^2 = 0 plus R^C e^{-4 nu l_{m-1}}.
- Lemma 5: (a) from Weyl and (G3) with kappa_2 > kappa_1; (b) |mu_c-E_a-b_a||eta_c(a)| <= R^C e^{-2 nu l_m}; (c) all three cases of n; (d) h is nu-Lipschitz.
- Lemma 6: the constants 2f, 4f, 4 and the times |t| <= 2 are right ((1-s/2)^2-(1-s)^2 = s-3s^2/4 >= 13s/16).
- Lemma 7: a term is positive only if R_q <= (Cm)^C; the sum is <= (Cm)^C < R_m^{alpha/2} for all m, L large.
- Prop. 8: {E,F}+R = [R]; factor 3QL ê^{-0.02}; Taylor with (1-t)[R]+tR; ê^{-0.6}*8fe = 4C_1Q s^{-2}ê^{1.3} <= ê^{5/4}; radius \bar r: 8f <= ê^{0.85}.

### 4.2 Section 5
- Lemma 9: \vr_m\vr_{m-1}^{0.55} and R^C\vr_m^{1.95} against \vr_m\vr_{m-1}^{1/2}.
- (eq:sizes): in each term of the quartic form at most two factors are multiplied by w and at least two are divided, so the exponentials of h(x) cancel; Y: 1.5-4 = -2.5.
- Prop. 10: loss \vr^{-6.1} against gain \vr^{10(D-2)}; radius \vr^{20J+1.1} >= r_fin; (d): (4\vr^{-20})^{2J}\vr^{-1.8} <= r_fin^{-3}.
- Prop. 11: the part of degree 4 is K_4+{K_3,chi_3}-½{K_3',chi_3}-K_4'; the coefficients of the brackets are <= \vr^{388}; the four cases of (n,n').

### 4.3 Section 6
- s'-2 sigma^{(m)} = s^{(m+1)}, because 2N+4J+2 = 2N_*.
- Lemma 12: lower bound for the contribution of a monomial (cases j >= 2, j = 1, j = 0); upper bound with the exponents j' and 2|l|+j-2; \eqref{eq:mono3} for i_0 = 0,...,4.
- Lemma 13: (A), (B): R^C(r/r_fin)^2. (C): exponent t <= 1 against 3/2 gives e^{-g/2}, g >= ½ nu l_+. (E): j' >= 2603-2-3 = 2598, 0.39*2598 = 1013.2 > 990. P^{sm,1}: 1800-620 >= 1100. (D): (3\vr_+)^{g-i}r^{2i-2} <= (3\vr_+)^{g-2}r^2 because r^2 <= 3\vr_+. (c): the derivatives of ½ sum C I I give exactly \vr_+ sum_c C_{nc}tau_c. (b): quartic terms with j' = 0 are those of Prop. 11(c); j' = 1 gives no term without theta_c; j' >= 2 gives \vr_+^{0.77}.
- KAM steps: \mathsf r_j <= e_j \bar{\mathsf r}_j; ê_N <= \vr_{m+2}^{2990}; smallness condition from Lemma 7; sum of ê_j^{0.85} <= \vr_+^{250}.

### 4.4 (E_{m+1}): what is needed and what is proved
| needed | proved |
|---|---|
| (a) \vr_{m+2}^{2000}, all r in [\vr_{m+2}^{2000},1] | e_N, r_N <= \vr_{m+2}^{2990}; the norm of P^{<=2} does not increase in r |
| (a) P^{>=3} <= 1 at \vr_+/2 | \vr_+^{1.9}+\vr_+^{250} at 7\vr_+/8 |
| (b) e^{-nu l_+/2} | w_+(a)^{-1}|psi_a(x)| <= R^C e^{-nu l_+} (exponent -4 nu d+nu d <= 0); 4^N steps, R_{m+2}^C variables |
| (c) P_3 <= \vr_+^{200}; 0.7 | \vr_+^{800}+\vr_+^{250}; 0.75 and changes \vr_+^{247} |
| (d) 0.95, 0.55 | R^C\vr_+^{0.99}; \vr_+\vr^{0.6}+2\vr_+^{1.9}; also after j < N steps |
| (d) 0.9, 1/2 for q = q(n)-1 | Lemma 9 |

### 4.5 Sections 7, 8, 9
- Prop. 15: delta_{q''}(n) moves with V_x, x in B_{q'}, only for q'' >= q'-1, E_n only for q(n) in {q',q'+1}; case 1: 1/4 -> 1/4.1 -> 1/6; case 2: 1-2/3.9 = 0.487 >= 0.48 -> 1/3; sum_n c_nT_{nn_0} = sum_x psi_{n_0}(x)^2K_x.
- Prop. 16: gamma <= 2\vr_m^3; <= 2V_*/h_{m+1}+2 cells on a line; diameters, not intervals, are used, so the structure of the sets does not matter.
- Section 8: sqrt2*e = 3.85 <= 5; 8*\vr_{m+1}^{1/2}\mathsf c_{m+1}; 3/4+sum 2c_m <= 7/8; Schwarz lemma with |zeta| <= \vr_{m+1}^{-0.4}; the field of P^{<=2} at y = z = 0 has the sizes r, r^3, r^2 with r = \vr_{m+1}^{2000}; the error in \eqref{eq:almost} tends to 0, so the limit solves the integral equation. That Psi_m does not depend on the u_x outside La_m (used in l. 1298) follows from the construction and also from "canonical and does not change u_x".
- (c): g_n comes only from the components in \cO_{q-1}; |g_n| <= \vr_0^{100}\vr_{q-1}; errors <= \vr_{q-2}^{105}\vr_q^{1/2}.
- Prop. 18: sqrt2*8/7 = 1.62 <= 2; (G1) for the cube La_m gives the decay e^{-3 nu l_m} at its boundary, because there is a point y at a distance of at least ¾l_m from the boundary with |phi(y)| >= ½|La_m|^{-1/2}; completeness from sum|S^(q)|e^{-2 nu l_{q-1}} < 1.
- Theorem 1: (d), (g): 1/200+1/200; (f): 3\vr_0^{100} <= \vr_0; number of the shell modes by Bessel's inequality; exponent (1+alpha)/2-1.

### 4.6 Appendix A
T_r = C_rJ with J unitary; (i) at most M|xi|/pi+2 intervals; (ii) (2/(10 pi))^{1/2}+1/10 = 0.3523 < 0.36, 2*0.36^2 = 0.2592 < 0.3 < 1-eta_0/100; y-1-a factors T_r give zeta^{(y-a-2)/2}; two square roots give mu_0 = ¼log(1/zeta). The order of the operators A_{r_y}...A_{r_a}1 is right (first the integral over v_a). For the uniform law on [-1,1] and eps = 1 one gets eta_0 = 1.4*10^{-4} and mu_0 = 1.7*10^{-7}, in agreement with comment (1).

## 5. Own scripts (`audit-paper-full-torus-1/`)

| Script | What | Result |
|---|---|---|
| `s1_exponents.py` | all inequalities between powers of \vr_{m-1}, \vr_m, \vr_{m+1}, \vr_{m+2} in Sections 5-9, for A^alpha = 10^7 and 2*10^7, each power of R replaced by \vr^{-1/1000}; KAM recursion with exact logarithms | 152 inequalities, all true. No reserve in the printed exponents, but in constants that were absorbed one line earlier, only in l. 1066 (990-620 = 370, 990-2 = 988) and l. 1237 (300/100 = 3) |
| `s2_rings.py` | rings, shell modes, active and inactive modes, \eqref{eq:basis}, \eqref{eq:identity}, the alternative, Lemmas 4, 5, 9 and Prop. 11, for d = 1 (R = 60, 240, 720) and d = 2 (R = 6, 14, 24) | all as printed: |S|+|\cO_M| = |La_M|, orthonormal up to 5*10^{-15}, c(a) injective, formula for C_{nn'} up to 2*10^{-5} |
| `s3_mono.py` | \eqref{eq:mono1} and \eqref{eq:mono2} for 9000 random monomials with the norms calculated from the series | (mono1): largest quotient 1.0000 (attained); (mono2) with 1/sigma in the place of R^C: 0.024 |
| `s4_loc_constant.py` | the condition of R6 | all quotients <= 1. (A first version that sampled V_x gave up to 1.03 at x = y; this was sampling noise of a variable with infinite variance; with the exact integral over V_x it is 1.0000.) |

These are tests of single steps in small examples. They do not test the theorem itself: with A^alpha >= 10^7 the scales are far beyond every computation.

## 6. What I did not check

(Part 1; for Section 10 and Theorem 2 see Part 2.) The proof of the quoted theorem in [CP1] (here only the agreement of the hypotheses). The literature in Section 1.4 and in Appendix A.1, except for the quotations from Bourgain's survey of 2006, which are right. The sentences of the Provenance on things of which I have no document. I am an AI agent of the same kind as the author; common errors are possible.

---

# PART 2. Section 10 of the paper (Theorem 2: every power and every analytic f), l. 1456-1920 of v02

Order of 20:07 UTC: independent second reading. I read the section twice completely and derived every estimate again both times. I have not exchanged anything with the other referee and have not seen his report. The numbers of lines are those of the frozen `v02.tex`.

STATUS of Part 2: FINAL (first verdict 20:25 UTC after two complete readings and five scripts; then a third complete reading in v05, l. 1464-1928, without any new remark).

## 7. Verdict

**VALID.** I found no error and no gap. Theorem 2 follows from Section 10 together with the steps of Sections 2-9 that are quoted there. I checked every quoted step for a hidden use of the cubic form: there is none (Section 9.5). The four remarks below are optional; they concern wording only.

| Part | Lines | Result |
|---|---|---|
| Theorem 2, the text around it | 217-230 | OK (optional R12) |
| Head of Section 10, Table 2 | 1456-1493 | OK (optional R13, R15) |
| 10.1 averaged term (Lemma 19, \eqref{eq:identityp}) | 1494-1521 | OK |
| 10.2 constants | 1523-1540 | OK |
| 10.3 divided differences (Lemma 20), KAM step | 1542-1584 | OK |
| 10.4 shell modes (Lemmas 21, 22) | 1586-1626 | OK (optional R14) |
| 10.5 spread of the weights (Lemma 23) | 1628-1640 | OK |
| 10.6 (E_m) for the exponent p | 1642-1676 | OK |
| 10.7 normal form (Lemma 24, Prop. 25) | 1678-1770 | OK |
| 10.8 opening, KAM steps (Lemma 26, Prop. 27) | 1772-1861 | OK |
| 10.9 twist and measure (Props. 28, 29) | 1863-1910 | OK |
| 10.10 end of the proof | 1912-1919 | OK |

## 8. Remarks (optional; can be forwarded word for word)

**R12 (l. 219, wording).** "every other local nonlinearity" is more than Theorem 2 says (f must be analytic near 0 and must not depend on x). Old: `The cubic term can be replaced by every other local nonlinearity.` New: `The cubic term can be replaced by $f(|u_x|^2)u_x$ with any real analytic function $f$ that is not constant.` (In the writer's later version v05 this is already done with the same words.)

**R13 (l. 1466, heuristic text).** The coefficient of tau_{n_0}^p has the size \vr_q^p; it is small, but not in comparison with \vr_q^p. The bound for the measure contains the same factor.
Old:
```
with a coefficient that is not small. So the $p$-th divided difference of $k\cdot\omega$ in $\tau_{n_0}$ is bounded from below, and $|k\cdot\omega|<\delta$ holds only on a set of a measure of the order of $\delta^{1/p}$.
```
New:
```
with a coefficient that is not small in comparison with $\vr_q^p$, $q=q(n_0)$. So the $p$-th divided difference of $k\cdot\omega$ in $\tau_{n_0}$ is bounded from below, and $|k\cdot\omega|<\delta$ holds only on a set of a measure of at most $R_q^C\,\delta^{1/p}/\vr_q$.
```

**R14 (l. 1623, a reason is missing).** The proof of Lemma 5(c) gives the estimate for T, that is, for p = 1.
Old: `(b) The first two estimates were shown in the proof of Lemma~\ref{lem:modes}(c).`
New: `(b) The first two estimates were shown in the proof of Lemma~\ref{lem:modes}(c), the second one for $p=1$. For $p\ge2$ it follows from $T^{(p)}_{an_0}\le T_{an_0}$, because $|\psi_{n_0}|\le1$.`

**R15 (letters).** In Section 10 f and g are functions, but f_n is also a frequency ((E_m)(d), Lemma 26(c)), and g is also the number of factors of a term in the class (D) (l. 1810-1818).
Old: `The constants $C$ may now depend also on $f$.`
New: `The constants $C$ may now depend also on $f$. The letters $f_n$ (a frequency, in $(E_m)$(d) and Lemma~\ref{lem:openp}(c)) and $g$ (the number of factors of a term in the class (D) of Section~\ref{subsec:openp}) are used as in Sections~\ref{sec:induction} and~\ref{sec:open}; they have nothing to do with the functions $f$ and $g$.`

(The quoted old texts of R13, R14 and R15 occur exactly once in v02 and also exactly once in the writer's v05.)

## 9. Answers to the points of attack

### 9.1 What replaces the quartic structure
- **Taylor expansion.** The new on-site term is K_new = sum_x g(|sum_n psi_n^b(x)q_n|^2), g(t) = lam t^{p+1}/(p+1)+sum_{i>=p+2} g_i t^i, |g_i| <= C^i. The part i = p+1 has the degree 2p+2, all others have a degree of at least 2p+4. So they never meet the degree 2p+2, from which the twist comes, and their sum is at most sum_i (R_+^C)^{2i} r_ini^{2i-2} with r_ini = \vr^{1.1}: convergent, and at most R_+^C\vr^{2.2p}.
- **Terms of the degrees 3,...,2p+1.** This is the really new point for p >= 2, and it is treated correctly. After the opening of a mode with the action \vr_m tau_c the form of degree 2p+2 produces, for example, \vr_m|z_a|^2|z_{a'}|^2 for p = 2. (c1) says that all such terms with |l| <= 1 are functions of the actions up to \vr_m^{beta_3/2}. The induction closes without a circle: (c1) for m gives the smallness of K_D', D <= 2p+1, and so of chi_D ((c) of Prop. 25) and of X_D; this gives (e) of Prop. 25, and then the classes (A)-(E) give (c1) for m+1 with \vr_+^{2 beta_3}. The rotation to the shell modes keeps "function of the actions" up to e^{-nu l_m}, because each active a has its own c(a).
- **Terms with |l| >= 2 of low degree.** Nothing is claimed about them. They can enter only through brackets with chi_D. For D <= 2p+1 this chi_D is very small, so these brackets are part of X_D; for D >= 2p+2 the brackets have degree >= 2p+3. After the opening they stay in the class (A), because y_l is not opened again.
- **Classes (A)-(E).** Disjoint and complete: |l| >= 2; |l| <= 1 and j >= 2p+2; the rest is divided according to inactive variable or not, averaged or not. In (C) D >= 2p+2 > j forces a factor y_l or q_c^\pm with h = 0, hence spread >= ½ nu l_+. In (E) D >= 2J+3 forces j' >= 2J+3-2-(2p+1) = 10 beta_3-2p factors q_c^\pm.
- **(c2), (c3).** That the complete forms minus the non-averaged active terms are carried is necessary, as in the cubic case: in my example with p = 2 the formula for C_{nn_0} holds up to 1.5*10^{-5}, and it fails by up to 5*10^{-2} if only the averages are carried (`s7_rings_p2.py`).

### 9.2 The twist
- Lemma 19: exact, p = 1, 2, 3 (`s6_lemmas_p.py`), and by hand for all p: multinomial coefficient (p+1)^2 for n != n_0, 1*(p+1) for n = n_0.
- The p-th divided difference in tau_{n_0} removes every polynomial of degree < p in tau_{n_0}; the only remaining term with |i| <= p is C_{nn_0}(\vr_+tau_{n_0})^p; terms with |i| >= p+1 are at most \vr_+^{p+0.9}. No derivative is needed, so the sets Pi_m may have any structure.
- Alternative: if all |K_x| <= k_*/(3.9|\hB_q|^p), then |(p+1) sum psi^{2p}K_x - p k_{n_0}T^{(p)}| >= k_*|\hB_q|^{-p}(p-(p+1)/3.9), and p-(p+1)/3.9 >= 0.487 for all p >= 1, > 1/3.
- For n_0 in S^{(q)} the contributions of delta_{q''} are: q'' < q: none; q'' = q: main term, error \vr_q^p\vr_{q-1}^{1/2}; q'' > q: \vr_{q''}^{0.9} <= \vr_q^{p+1}\vr_{q''}^{1/2}.
- Exact test without torus theory (`s8_twist_exact.py`): one excited mode n_0 on 6 sites, f = lam t^p+mu t^{p+1}. The nonlinear eigenvector and the linearization at it give all frequencies omega_n(I_{n_0}) exactly. The p-th divided difference is lam\vr^p(p+1-p delta_{nn_0})T^{(p)}_{nn_0} with a relative error O(\vr), for p = 1, 2, 3 and all n, n_0. For two sites with equal V and k = (1,-1), where all K_x = 0 and V gives no twist, one gets -p lam\vr^p2^{-p}, as (10.3) says.

### 9.3 Measure and \eqref{eq:P5} for more eigenvalues
- \eqref{eq:P5} is used with M = 2J+2 = 6002, 48002, 180002,... for p = 1, 2, 3. The quoted theorem holds for every fixed number of eigenvalues, and M depends only on p. It is needed only for k = 0 (conditions (G2), (G3)); kappa_1, kappa_2 and L_0 are chosen after M. So the larger number changes constants only.
- For k != 0: divisors \vr_m^{p+2}/varpi_k^p. Lemma 20(d) gives |E| <= (2p+1)((p+1)delta/c)^{1/p} with delta = 2\vr_m^{p+2}/varpi_k^p and c = |lam|\vr_q^p/(3|\hB_q|^p), hence R_m^C\vr_m^{2/p}/varpi_k. The p-th power of varpi_k in the divisor condition is exactly what makes the sum over k converge after the root. In the KAM steps the exponent is beta_3/(50(p+1)) = 2p^2(p+2) >= p+2.
- The sum over m of R_{m+1}^C\vr_m^{2/p} is <= 1/L for L >= L_0(p).

### 9.4 Uniformity in the number of modes
- The norm \eqref{eq:starp} takes a maximum over n, not a sum; divided differences are taken in one tau_n at a time. No constant depends on the number of the tau_n.
- The number of variables and of data for fixed k is at most R_+^C; every such power is compared with \vr^{-1/(1000p)}.
- The unbounded length of k is handled by varpi_k only: loss (1+|k|)^p varpi_k^{p(p+1)} <= varpi_k^{p(p+2)} in the homological equation, absorbed by Lemma 7 with another constant; the factor varpi_k^{-1} in the measure is summable with sum <= 2.
- The number of factors D of a monomial is unbounded only in the class (A), (B), (D), (E) sums, where (1+D)^2 and 2^{D/2} are compared with powers of \vr_+^{0.39} per factor.

### 9.5 Every "as in Section ...": is the quoted step independent of the cubic form?

| Line | Quoted step | Why it is independent |
|---|---|---|
| 1534 | scales, good potentials | (G1)-(G3) concern H only; the new J changes M in \eqref{eq:P5} |
| 1540 | Lemma 7 with other exponents | the proof bounds sum of (C_p log(1+k_n^2R^{d+1})-sigma_n|k_n|); any C_p |
| 1551 | Borel sets | needs only that the functions are Lipschitz on Pi_m; contained in \eqref{eq:starp} |
| 1575, 1635 | Lemma 6 for the new norm and for the spread norm | uses submultiplicativity, triangle inequality, |.|^* >= sup; the bracket of two monomials has a common value of h |
| 1577 | Prop. 8 | only \eqref{eq:inverse} changes: (varpi^p/gamma)^{p+1}(3Q(1+|k|))^p, gamma^{-(p+1)} = ê^{-0.02} as before; kappa_0 depends on p, so (3Q)^pL ê^{0.98} <= ê^{0.9} |
| 1621-1625 | Lemma 5(a), (b), (d), first estimates of (c) | statements on H and on 𝔅; for (c) see R14 |
| 1674 | (E_0) | La_0 is empty |
| 1683 | \eqref{eq:nf1} | only the on-site term changes; it is a function of |u_x|^2 at one site, and u_x is the same linear combination |
| 1705 | sizes of P^sm | uses (E_m)(a), (b), \eqref{eq:scal}, |psi_n^b|^* <= R^C and the weights |
| 1741 | "the same estimate without the spread" | same division of coefficients |
| 1773, 1777 | \eqref{eq:qc}, Lemma 12, \eqref{eq:mono3} | (qc) with (1+i)^p; Lemma 12 counts factors of a monomial of arbitrary degree |
| 1783, 1792 | \eqref{eq:opened} | E and Gamma_{m+1} contain no nonlinear term |
| 1802-1816 | \eqref{eq:Z1}, \eqref{eq:freqcirc} | expansion of a function of the actions to first order |
| 1837-1841 | scales of the KAM steps | \mathsf r_{j+1} <= e_{j+1}\bar{\mathsf r}_{j+1} follows from ½ê^{1.3} <= ê^{5/4}(1-sigma), for every e_0 |
| 1850 | P^bdy in Prop. 14(b) | uses F_j of degree <= 2, |||F_j||| <= ê_j^{0.9}, \eqref{eq:Fa}, \eqref{eq:gain} |
| 1858 | first j KAM steps | the changes have the sum 2\vr_+^{beta_3} for every j |
| 1864 | situations (I), (II), K_x | linear in the frequencies |
| 1882 | \eqref{eq:speedV}, \eqref{eq:Kvar} | uses |delta_{q''}|^* <= \vr_{q''}^{0.9} and Lemmas 3, 4(c); the new exponent -(p+4)d-10 gives -(p+2)d-1, small against |\hB_q|^{-p} |
| 1884 | \eqref{eq:speedtau} | replaced by \eqref{eq:identityp}; T^{(p)}_{nn_0} = 0 if |q(n)-q(n_0)| >= 2, by the supports |
| 1901-1910 | sets B_x, choice of L and tau | (V) has again the form |phi-phi'| >= R^{-C}|V_x-V_x'|; Fubini, Markov, Borel-Cantelli use only the bound C/L |
| 1913-1919 | Sections 8 and 9 | Section 8 uses (E_m)(a), (b), (d), the two bounds of this paragraph and A^alpha; Section 9 uses H and Prop. 17. The bound (c) of Prop. 25 for D <= 2p+1 is needed here (for D = 3 the general bound r_*/r_fin would not be sufficient) and is available |

## 10. Own derivation, main numbers (in addition to 9.1-9.5)

- Lemma 20: (a) Leibniz rule; only sub-tuples of points of Pi occur. (b) Sigma_i <= a+a|F|^*Sigma_{i-1}. (c) sum_h binom(i,h)2^{i-h} = 3^i, and 2^i+i2^{i-1} <= 3^i. (d) p+1 points in the parts 1, 3,..., 2p+1.
- Lemma 21: signs of the contour integrals right; the term of first order by partial integration; remainder <= R^C delta^2 in the norm with divided differences.
- Lemma 24: delta <= \vr^{p-0.05}; R_+^C delta^2 <= \vr^{p+0.8}, because 2p-0.1-(p+0.8) = p-0.9 > 0. This is the reason for the last bound in \eqref{eq:deltap}, and the bound is proved: for n in O_+ every term of d_n has |i| >= p.
- K_new, \eqref{eq:sizesp}: s <= nu Sigma and g <= nu Sigma against e^{-4 nu Sigma}; if h(x) > 0 and a shell mode occurs: 3 nu l_+ against 2 nu R_+.
- Prop. 25: loss \vr^{-beta_1-0.1} against \vr^{beta_2(D-2)} = \vr^{(beta_1+4)(D-2)}: at least \vr^{3.9}. x_D <= \vr^{beta_3/2-(D-3)(beta_1+1)-0.1} by induction with a reserve of \vr^{0.6} in each step. 2p(beta_1+1)+2p beta_2 = 4p beta_1+10p <= 6p beta_1 <= beta_3/4. Coefficients of X_{2p+2}: exponent beta_3/2-2p(beta_1+1)-4p^2 beta_2 = 246 for p = 1 and increasing in p.
- Lemma 26: (C) e^{-nu l_+/4}; (E) 0.39(10 beta_3-2p) = 3.9 beta_3-0.78p >= 3.7 beta_3, then 1.7 beta_3-20 >= beta_3+60 and 3.7 beta_3-2 >= 3 beta_3; P^{sm,1}: 4 beta_3-1-2(beta_3+10) >= beta_3+60; (D): (3\vr_+/r_fin^2)^{D/2-2}(r/r_fin)^2; (c3): r_fin^{-2p}\vr_+^{0.78} <= \vr_+^{0.75}.
- Prop. 27: ê_N <= \vr_{m+2}^{9 beta_3}; sum ê_j^{0.85} <= \vr_+^{0.84 beta_3}; 0.84 beta_3-2p-1 >= 1; twist error \vr_+^p(\vr^{0.6}+\vr_+^{0.9})+2\vr_+^{beta_3} <= \vr_+^p\vr^{0.55}.
- For p = 1 the section contains a second proof of Theorem 1 with other constants (A^alpha >= 6*10^8 in the place of 10^7); the statements agree.

## 11. Own scripts for Part 2 (`audit-paper-full-torus-1/`)

| Script | What | Result |
|---|---|---|
| `s5_exponents_p.py` | all inequalities between powers of the \vr in Section 10, for p = 1,...,12, 20, 50, 200, 1000 and A^alpha = 1, 1.5, 2 times the minimum; each power of R replaced by \vr^{-1/(1000p)}; the recursion for x_D exactly | 27624 inequalities, all true |
| `s6_lemmas_p.py` | Lemma 19 and \eqref{eq:identityp} exactly (p = 1, 2, 3); Lemma 20(a)-(d) for random functions and point sets (p = 1,...,4); remainder of Lemma 21 with 50 digits | all as printed; remainder/delta^2 constant for delta = 10^{-2},...,10^{-5} |
| `s7_rings_p2.py` | rings in d = 1 (60, 240, 720) and d = 2: C_{nn_0} for p = 2 with the complete sextic form minus A_2; Lemma 22(b) for p = 1, 2, 3; maximum over all monomials of K_new of coefficient, spread and weight | formula for C_{nn_0} up to 1.5*10^{-5}; Lemma 22(b) up to 6*10^{-7}; the maximum does not grow with nu l |
| `s8_twist_exact.py` | exact frequencies near a nonlinear eigenvector, p = 1, 2, 3 (see 9.2) | error/\vr^p = 4*10^{-2}, 4*10^{-3}, 4*10^{-4} for \vr = 10^{-2}, 10^{-3}, 10^{-4} |
| `s9_normalform_p2.py` | the steps D = 3,...,6 for p = 2 with exact polynomial algebra; 1 old angle, 2 shell modes, 1 new bulk mode, 1 active and 1 inactive outer mode; arbitrary terms of size 1 where (c1) claims nothing | (b) and the last statement of (e) exactly; C_{nn_0}-formula up to 4.5 times the size of Err_D; with a forbidden term of size \vr in degree 4 the error becomes 2.5*10^{-6} = O(\vr^2/divisor) |

## 12. What I did not check in Part 2

The proof of the quoted theorem in [CP1]. The source [XYQ97] of Lemma 20(d) (I had no access; the citation is only an acknowledgement, the lemma is proved in the text). [Ro03, Lemma 1] is quoted correctly: I read it in the arXiv source; it gives the sharp constant (p!2^{2p-1})^{1/p} for functions on an interval, and its proof uses divided differences. The scripts test single steps in small examples, not the theorem. I am an AI agent of the same kind as the author; common errors are possible.

---

# PART 3. Comparison v02 -> v05, final word on Section 10, and Section 11

Order of 20:39 UTC (coordinator's clock). Text: `v05.tex`, sha256 `23b14213a75a19ef242d4a30bdce382e46e655db17fc05c8ddd54dde28135fce` (frozen copy in `audit-paper-full-torus-1/`, printed with 56 pages, no "??"). In this part all numbers of lines are those of `v05.tex`.

STATUS of Part 3: FINAL for v05.

## 13. Verdict

**Sections 1-9 and Appendix A of v05: VALID.** 56 blocks of lines differ between v02 and v05. I read all of them and derived every new estimate again. No error and no gap. Sections 4, 5, 7 and Appendix A have no changed line. All references and all citations are resolved.

**Section 10 of v05: VALID, FINAL.** One line of Table 2 is changed (l. 1494, right). I read the section a third time completely, in v05, and derived every estimate again; nothing new. R13-R15 stay optional.

**Section 11 of v05 (Theorem 3, other rates; new, not part of the order): VALID** relative to Section 10. I read it twice, derived every estimate, and made my own list of all places in Sections 2-10 where relations between the scales are used (Section 16). Everything that is needed follows from (S1)-(S5).

Two small corrections (R16, R17), one optional remark (R18), one placeholder that is still open (l. 2081).

## 14. The changes

### 14.1 My remarks of Part 1

| Remark | State in v05 |
|---|---|
| R1, R2, R3, R4, R5(ii), R7, R9, R10, R11, R12 | entered correctly. S^\flat is used for the modes with nearly constant modulus, S' only for index sets (Sections 3 and 6) |
| R6 (explicit condition for (Loc)) | entered in the form 0 < 32d^2D_0|eps| < 1, see 14.2 |
| R8 | entered in another, equivalent form: \eqref{eq:div} is required for all k != 0 and all |j| <= 2, so also for j = 0 |
| R5(iii) | open: `\textbf{[F-REFEREES: ...]}` in l. 2081; text in Section 17 |

### 14.2 New statements in v05, own derivation

- **Prop. 1(a).** q = 2dD_1|eps|^{1/2}, D_1 = (8D_0)^{1/2}: q < 1 is the same as 32d^2D_0|eps| < 1. mu_* = log(1/q), C_loc = D_0(2V_*+4d|eps|) = D_0|I| >= 1, because 1 <= 2V_*D_0. The rearrangement argument for \eqref{eq:apriori} is right. For the uniform law on [-1,1] (D_0 = 1/2): |eps| < 1/(16d^2). Nothing in Sections 2-9 uses nu = 1 or small |eps|.
- **\eqref{eq:div} with j = 0 (l. 734-741, 1124-1132).** The set of conditions in the KAM steps is the same as before; the number of data for fixed k in Prop. 16 does not change.
- **Theorem 1(g), new bound rho_n.** \eqref{eq:qprime}: Phi^nf moves q_n by at most r_* c_q = 8\vr_{q-1}^{120}\vr_q, Phi^(q) by \vr_q^{200}, the tail is \vr_q^{10}. So for modes that are not shell modes |h_n| <= ½\vr_q^{1/2}, and \eqref{eq:replace} gives another ½\vr_m. Sum: <= rho_n. For Theorem 2 the same: checked with the two bounds of Section 10.10 for p = 1,...,12, 50, 1000. A direct computation of the flow agrees with (g) and with comment (3) (script s11).
- **Theorem 2(b) for f(0) != 0:** mu_n+f(0) in the place of mu_n. Right. **Scaling:** delta = lambda c^{2p}. Right.
- **Comment (1):** example alpha = 1/2: A >= 10^{14}, first cube of a side > 10^{42}, |u_x| < 10^{-10^{20}}. Right (log10 of \vr_1^{1/2} is -1.5*10^{20}). The rate 10^{-7} in dimension one: 1.7*10^{-7}. Remark (3): J = 24000 and A^alpha > 1.5*10^{10} for p = 2 (1.536*10^{10}). Right.
- **[CP1]:** Theorem 4(iii) there would be sufficient, too (l. 377): right, because (G2), (G3) need only some positive power of eta, and kappa_1 is chosen afterwards. That (P5) was audited twice but not found again by an independent agent agrees with the Provenance of [CP1].
- **Literature (read at the source):** [TL26] (arXiv:2610.22072v4: quintic equation on the circle, almost every multiplier, not every one; the earlier result on lattices of weakly coupled oscillators is described there), [BoC26] (arXiv:2612.20670), [GSW26] (hopping eps_x with |eps_x| <= eps e^{-rho|x|}, term delta|u|^{2p}u). The three descriptions are right.
- **Provenance:** compared with the heads of BLIND9, 9-B, 10, 10-B, 10-C, 11-G, 11-G-B, 11-LOC, 12-LOC2, 13-RATES and with the heads of the audits of Theorems 1-3 and of (Loc). Right except for R17.

## 15. Remarks (can be forwarded word for word)

**R16 (l. 205, comment (1); false for q = 1).** B_1 is the full cube |x| <= R_1, and R_0 = L is not zero. So for q = 1 the function does not vanish for |x| <= R_0. The conclusion n in S^(m) is right.
Old:
```
the function $\vphi_n$ is close to a function that vanishes outside $\{x:R_{q-1}<|x|_\infty\le R_q\}$ (see \eqref{eq:phipsi}).
```
New:
```
the function $\vphi_n$ is close to a function that vanishes outside $\{x:R_{q-1}<|x|_\infty\le R_q\}$, or outside $\{x:|x|_\infty\le R_1\}$ if $q=1$ (see \eqref{eq:phipsi}).
```

**R17 (l. 2074, Provenance of Theorem 2; not exact).** According to the heads of the files only one of the two agents had treated the case p = 1 before: bc-e6e18e3b (BLIND11-G-B) had proved Theorem 1 in BLIND10-B. The agent bc-3c9fa28d (BLIND11-G) had proved other theorems before (BLIND4, BLIND8-B), not Theorem 1.
Old:
```
one of them had a hint of a few lines, the other had none. Both agents had worked on the case $p=1$ before.
```
New:
```
one of them had a hint of a few lines, the other had none, but had proved Theorem~\ref{thm:F} before.
```

**R18 (l. 1976, proof of Prop. 30; optional).** The proof says that it considers all places where relations between the scales are used. Two harmless places are missing in the list.
Old:
```
are still at least $\frac12R_m\ge10\ell_m$.
```
New:
```
are still at least $\frac12R_m\ge10\ell_m$. For the same reason the factor $e^{-2\nu R_{m+1}}$ compensates $e^{3\nu\ell_{m+1}}$ in the proof of \eqref{eq:sizesp}, and $R_m-3\ell_m$ and $R_{m-1}+3\ell_m$ increase with $m$, as the last part of the proof of \textup{(g)} requires.
```

(The old texts of R16, R17, R18 occur exactly once in v05.)

## 16. Section 11: own list of the places

Theta_m = -log \vr_m. "R^C" stands for a power whose exponent does not depend on m and L.

| Place | What is needed | Follows from |
|---|---|---|
| \eqref{eq:Pgood}, \eqref{eq:varpi}, Prop. 29 (sums over m) | sum R_m^{-1} <= C/L; rings are \ell_*-regular | (S1) |
| 2.5, 2.6, 10.4: \cO_m and \cI_m disjoint, distances >= ½R_m >= 10 l_m | l_m <= R_m/20, R_{m-1} <= R_m/100 | (S1) |
| Lemmas 4, 21: R_m^C against \vr_{m-1}^{1/2} and e^{-4 nu l_{m-1}} | C log R_m <= Theta_{m-1}, nu l_{m-1} | (S3), (S4) |
| Lemmas 5, 22: R_{m+1}^C e^{-2 nu l_m} <= e^{-nu l_m} | C log R_{m+1} <= nu l_m | (S3), (S4) |
| strips, sigma_m, Lemma 7 | s >= ½ str_q >= 4; sigma >= sigma_m; \cL_m | (S5), (S3) |
| Lemma 24: e^{-nu l_m/2} much smaller than \vr_{m-1}^{1/2} | nu l_m >= Theta_{m+2} | (S4) |
| \eqref{eq:sizesp}: P^bdy, Y, K_new | ½ nu l_m >= 4 beta_3 Theta_{m+1}; 2.5 nu l_{m+1} >= 4 beta_3 Theta_{m+1}; 2R_{m+1} >= 3 l_{m+1} | \eqref{eq:bdyI}; (S1) (R18) |
| Prop. 25: divisors, r_fin, (d), Z_D after the rotation | Q_m, \cL_m <= \vr_m^{-small}; r_fin >= \vr_{m+1}^{1/(10^4p)}; R_{m+2}^C r_fin^{-3} <= e^{½ nu l_{m+1}}; nu l_m >= beta_3 Theta_m | (S3), (S5), (S2), \eqref{eq:bdyI} |
| Lemma 26: class (C), P^{ex,2}, (c2) | ¼ nu l_{m+1} >= (2 beta_3+21) Theta_{m+1}; distance >= ½R_{m+1} | \eqref{eq:bdyI}, (S1) |
| KAM steps, Prop. 27 | Q_{m+1} = R_{m+2}^{kappa_3}, \cL_{m+1} <= \vr_{m+1}^{-small}; ê_N <= \vr_{m+2}^{9 beta_3}; R_{m+2}^C <= e^{½ nu l_{m+1}} | (S3), (S5), second half of (S2), (S4) |
| Prop. 28 | |\hB_q|^p <= \vr_{q-2}^{-small}; R_{q-1} >= R_q^{1/a}; \vr_{q''}^{0.4} <= \vr_q^{p+1} | (S3) (here the shift by 2 is used), (S1), (S2) |
| Prop. 29 | R_{m+1}^C\vr_m^{2/p} <= R_m^{-1} | (S3) |
| Section 8 | (r_*/r_fin)^{2p}; \vr_{q+1}^{0.4} <= \vr_q^{11}; \vr_{m+1}^{0.9} against \vr_m^{p+2}; R_q^C <= \vr_{q-2}^{-1}; e^{-nu l_m/2} <= \vr_{m+1} | (S2), (S3), \eqref{eq:bdyI} |
| Prop. 18 | ½R_{q-1} >= 10 l_{q-1}; R_m^C/g_{m+1} <= e^{nu l_m}; l_{m+1} >= 2 l_m | (S1), (S3), (S4) |
| Section 9.2 | nu l_{m-1} >= Theta_m+1; R_1^C e^{-2 nu l_0} <= \vr_0^{201}; number of the shell modes; monotonicity of R_m-3 l_m | \eqref{eq:bdyI}, (S1) (R18) |

- Lemma 31 (\ref{lem:bad}): p(p+2)log(1+j^2R^{d+1}) <= c_1(log R+log j) with c_1 = p(p+2)(d+2); for sigma >= 2c_1 log R the term is negative; otherwise at most c_1 log R+c_1 log^+(c_1/sigma). Right.
- Case (i): delta <= (kappa'-2)/2 gives 1+delta <= kappa'/2 < kappa'-1, so theta < 1; sum b_j <= (1+delta)/(8N_*) <= 1/(4N_*). Case (ii): Theta_{m+2} = nu l_m; c_0 = nu eta/A_0^2; c' = c_0A_0^2. No circle: J and A_0 depend on p, then a, A_1, N, N_*, then b_j, then kappa_i, then L_0. A_0 >= 10^6 beta_3 because p beta_2 >= 10.
- Section 11.3: the lower bound for \cL_m and the divergence of sum b_j for kappa <= 2 are right. The sentence on [Co24] and [Pö90] at its end I did not check at the source.

## 17. Sentence for the Provenance (replaces my part of the placeholder in l. 2081)

```
Another AI agent, whose task was to find errors, read Sections~\ref{sec:intro}--\ref{sec:rates} and Appendix~\ref{sec:dimone} of this text completely (the part on \textup{(Loc)} it had audited before), derived every estimate in them again and tested the main formulas with its own scripts; it found no error and no gap in the proofs, its small corrections are entered here, and it checked neither the proof of \eqref{eq:P5} in \cite{CP1} nor all statements about the literature.
```
This is exact for the text of v05 with R13-R18. The words in parentheses are necessary: I am the auditing agent of the paragraph on (Loc) in the Provenance (AUDIT8-LOC.md), and the explicit condition in Prop. 1(a) is my own addition; it was reconstructed in BLIND12-LOC2.md.

## 18. Own scripts for Part 3 (`audit-paper-full-torus-1/`)

| Script | What | Result |
|---|---|---|
| `s10_compare_v05.py` | changed blocks, state of R1-R12, use of S' and S^\flat, references, citations, constants for p = 1, 2, 3, bound for h_n | see Section 14 |
| `s11_error_in_g.py` | cubic equation, d = 1, eps = 0.1 and 0.2, rings |x| <= 15 (actions 10^{-2}tau) and 15 < |x| <= 70 (actions r_2 tau, r_2 = 10^{-4},...,10^{-7}), t <= 600, 5 potentials; half of the oscillation of |<phi_n,u(t)>| | modes of ring 2 at a distance > 32 from ring 1: 0.04 to 1.7 times rho_n. Modes at a distance of 1 or 2: up to 68 rho_n^{1/2}, growing like (10^{-2}/r_2)^{1/2}. So for actions that jump so much at the boundary of a ring the exclusion of the modes near the boundary in (g) is not a defect of the proof. (Start on the unperturbed torus, finite time: an illustration, no test of the theorem.) |
| `s12_rates.py` | (S1)-(S5) with the constants of the paper; the smallest L for which (S5) holds with C = 10^6 for all m that were tried | case (ii) with eta = 1/20, nu = 1/4: L >= 10^{21} to 10^{25} for p = 1, 2 and d = 1, 2, 3; case (i), p = 1, d = 1: log10(log L) >= 284, 61, 20, 7.7, 2.2 for kappa' = 2.05, 2.2, 2.5, 3, 4: finite for every kappa' > 2, as proved |

## 19. What I did not check in Part 3

The proof of \eqref{eq:P5} in [CP1]. The sources that Section 1.5 cites, except those named in 14.2 and the quotations from Bourgain's survey of 2006. Changes after v05. I have not seen the reports of the other referees of this paper.

---

# PART 4. Comparison v05 -> v08

Order of 21:04 UTC (coordinator's clock). Text: `v08.tex`, sha256 `0787bb5b964cfaab90ff99777ca46ac5710c2ec8cc8d0e2d6c7fc2c8f7885a6f` (2275 lines); `v08.pdf`, sha256 `ad6f090baba4b115676e1559de92732a636c9bb37eea7cbd81ef8d29269278d9`. Frozen copies in `audit-paper-full-torus-1/`. Numbers of lines are those of `v08.tex`.

STATUS of Part 4: FINAL for v08.

## 20. Verdict

**All changes are right; v08 is VALID as v05 was.** 21 blocks of lines differ (own comparison word by word, `s13_compare_v08.py`). No theorem, lemma or formula of a proof is changed; the changes in Sections 2-11 are added reasons and more exact remarks. R13-R18 are entered. No placeholder is left. All references and all 37 citations are resolved. My own run of pdflatex gives no warning, 56 pages, and the same text as `v08.pdf`.

**The text on the first referee is true for me, except for one word** ("further"; R19, small). Nothing else has to be changed before publication. R20 is optional.

## 21. The changed lines

| Lines | Change | Check |
|---|---|---|
| 205 | R16, case q = 1 | right |
| 215, 2085 | (P5): the second audit was made by the agent that had found the proof; the coordinating agent read the proof | the first half agrees with the Provenance of [CP1]; the second half only the coordinator can confirm |
| 248, 260, 2183, 2220 | new citation [CWW21] | read at the source (arXiv:2106.13160v1, abstract, introduction, Theorem 1.1): cubic equation on T^d, d >= 1, multiplier as parameter, actions exp(-r log^sigma), sigma > 2. "A law of this kind" is right for both papers. I found no journal version |
| 273 | set of values of I_{n_0} | right |
| 337 | the passage to the eigenfunctions is well known | right |
| 1470 | R15, letters f_n and g | right: f_n in (E_m)(d) and Lemmas 13(c), 26(c); g in the class (D) of Sections 6 and 10 |
| 1472 | R13 | right: the p-th divided difference is at least R_q^{-C}\vr_q^p, so the measure is at most R_q^C delta^{1/p}/\vr_q |
| 1631 | R14 | right |
| 1976 | R18 and three more uses of (S1) | right: 2R >= 40 l > 3 l; the ring B_m is \ell_*-regular because 0.99R_m >= \ell_*; h(x') = 0 needs R_{m+1}-R_m >= l_{m+1}; the supports in Step 2 need R_m-R_{m-1} >= ¾ l_m; R_{m+1}-3l_{m+1} >= 0.85 R_{m+1} > R_m |
| 2043 | density in case (ii) | right: \cI_m has the width l_m = eta A_0R_{m-1}; a cube with a radius a little larger than R_{m-1}+l_m can contain mostly shell modes |
| 2045 | title "Limits of this proof" | right |
| 2065-2074 | who audited, who proved again (R17) | agrees with the heads of the files: the audits of Theorems 1 and 2 are by the same two agents (AUDIT7/AUDIT8, AUDIT7-KAM/AUDIT8-KAM; first versions independent); BLIND11-LOC and BLIND12-LOC2 are by the same agent |
| 2081-2087 | placeholder replaced by the paragraph "Checks of this text" | see Section 22 |

In addition: the last sentence of Section 11.3 ([Co24] on [Pö90]: all kappa > 1 for nearest neighbours, all kappa > 2 for short range couplings on connected sets) is right; I read it now in the introduction of arXiv:2103.14777 (open in Section 16).

## 22. The paragraph "Checks of this text" (l. 2083), sentence by sentence, for me

- "whose task was to find errors", "independently of each other": true. I opened the reports of the other two referees only after my final verdict on v05, and only to compare the Provenance.
- "The first one read Sections 1-11 and Appendix A completely, derived every estimate in them again and tested the main formulas with its own scripts; the part on (Loc) it had audited before": true.
- "They found no error and no gap in the proofs": true. "Their corrections ... are entered here": true for R1-R18.
- "None of the three referees checked the proof of (P5) in [CP1]": true. "The statements about the literature were checked only in part": true.
- "All agents use the same AI model": true as far as the heads of the files and my own data show it; I cannot check it for all agents.
- **Not exact:** "Three *further* AI agents". I am the agent that audited (Loc) and that found the explicit condition in Prop. 1(a), so I occur already in an earlier paragraph. The end of the second sentence says it, but the word is wrong. And the paper says that it is unrefereed (abstract, l. 215) and that [CP1] is "not refereed, either" (l. 2085, the next paragraph); so it is better not to call AI agents referees here.

**R19 (l. 2083, small).**
Old 1: `Three further AI agents, whose task was to find errors, read this text as referees, independently of each other.`
New 1: `Three AI agents, whose task was to find errors, read this text independently of each other.`
Old 2: `None of the three referees checked the proof of \eqref{eq:P5} in \cite{CP1}.`
New 2: `None of the three agents checked the proof of \eqref{eq:P5} in \cite{CP1}.`

**R20 (l. 2085, optional; one more check of (P5) that the text does not mention).** The second auditor of Theorem 1 read the complete proof of Theorem 3(iv) of [CP1] twice and found no error (head of `AUDIT5E-KAM.md`, for the present version bf9d1e51 of [CP1]; repeated in the head of `AUDIT7-KAM.md`).
Old: `Moreover the AI agent that coordinated the work read the complete proof of the estimate`
New: `Moreover one of the two agents that audited Theorem~\ref{thm:F} and the AI agent that coordinated the work read the complete proof of the estimate`

(The old texts of R19 and R20 occur exactly once in v08.)

## 23. What I did not check in Part 4

What the other agents read (I compared only the heads of their files). The proof of \eqref{eq:P5}. Changes after v08.

End of Part 4: 22 December 2026, 21:00 UTC by the clock of this machine.

---

# PART 5. Comparison v08 -> v09

Order of 21:05 UTC (clock of this machine). Text: `v09.tex`, sha256 `ce58c726273762d2583bbc66a3eac9a2ea2e2b49664f509192f9f5da84faf88f` (2277 lines); `v09.pdf`, sha256 `8d905f54de8c23500e74c6437fb5209934f7952478b79eaf9cdade9f77da34c9`. Frozen copies in `audit-paper-full-torus-1/`. Numbers of lines are those of `v09.tex`.

STATUS of Part 5: FINAL for v09.

## 24. Verdict

**All changes are right; v09 is VALID as v08 was. Nothing has to be changed before publication.** Six blocks of lines differ (`s14_compare_v09.py`, word by word; the plain line diff shows the same six). They are remarks, Provenance and two layout commands; no theorem, lemma, formula or proof is touched. All references and all 37 citations are resolved, no placeholder. My own run of pdflatex gives no warning, 56 pages, and the same text as `v09.pdf`.

## 25. The changed lines

| Line | Change | Check |
|---|---|---|
| 2046 | remark (1) in Section 11.3 (printed number; the order says 11.4) | right; agrees with `AUDIT-PAPER-FULL-TORI-3.md`, Section 6, see Section 26 |
| 2048 | remark (2) shortened | right: (S1) gives nu l_m <= R_m/20, and with (S4) Theta_m <= R_m. For actions with Theta_m/R_m -> infinity the number e^{-nu l_m} is much larger than e^{-Theta_m}, so the boundary terms are not small against such actions |
| 2083 | R19, both places | entered word for word, right |
| 2085-2086 | R20 | entered word for word, right. No conflict with "None of the three agents checked the proof of (2.7)" in l. 2083: the auditor of Theorem 1 who read this proof (`AUDIT5E-KAM.md`) is none of the three readers of the text. (By the heads of their reports, reader 2 opened `AUDIT8-KAM.md` and reader 3 opened the files `CONSTRUCTOR5*` only after writing their own parts; the auditor in question wrote the first file and had worked with the others before. The first reader is me.) |
| 2085, 2266 | two commands \enlargethispage | layout only: pages 53 and 56 are one and two lines longer; I looked at both, the text stays inside the page |
| 2088 | "one AI model" for "the same AI model" | right, same meaning |

## 26. Remark (1), sentence by sentence, against Section 6 of the third report

- "So the condition kappa > 2 is not a limit of the method": 6.7 and text (I-1) there. It rests on the next sentences, not on a proof in the paper, and the paper says so.
- "obtained (i), together with (a)-(e), for every kappa > 1": 6.1 and 6.2. The file gives rho_n >= exp(-C(log|x_n|)^kappa) for every kappa > 1; with a smaller exponent in (1,kappa) this is (i) as printed. (f) and (g) are rightly not claimed: they are only a remark of the auditor.
- "and even rho_n >= exp(-C log|x_n| log log|x_n|) with a large constant C": the addendum in 6.1. The file has C_* log R'_m log log R'_m with log R'_m <= a^2 log|x_n|, so the bound holds with a larger constant. It has to be read "for all but finitely many n", as (i); this is clear from the sentence.
- "norms with an additional factor e^{gamma w}", "C log log R instead of C log R": 6.3 (c)-(f), and (6.7) of `BLIND13-RATES.md`.
- "One further AI agent audited this proof and found no gap": 6.7. It is the third reader of the text; "further" refers to the agent that found the proof, so the word is right here.
- "It is not contained in this paper": true.
- "smaller exponents were known before" ([Co24] on [Pö90]): true, read at the source for Part 4.
- The sentence "All this concerns only the present proof" is gone. The title "Limits of this proof" and l. 243 ("not reached by our proof") say it, so nothing is lost. Abstract, Theorem 3, l. 243 and l. 2078 agree with the new remark.

What I did not check in Part 5: the proof of kappa > 1 itself. I read Section 6 of `BLIND13-RATES.md` once and saw no error, but this is no audit; the order asks only for the agreement with the third report. As before: the proof of \eqref{eq:P5}.

End of Part 5 and of this report: 22 December 2026, 21:10 UTC by the clock of this machine.
