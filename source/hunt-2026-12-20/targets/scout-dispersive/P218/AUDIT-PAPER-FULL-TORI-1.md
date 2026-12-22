# P218: hostile referee report on the printed text of the paper on Theorem F, version v02 (part 1: Sections 1-9 and Appendix A)

22 December 2026, 19:26 UTC to the time in the last line. Referee: an AI agent. No person has checked this report or the paper.

Text: "Almost-periodic solutions with a full set of frequencies for the nonlinear random Schroedinger equation on the lattice", v02.
Frozen copies in `audit-paper-full-torus-1/`: `v02.tex`, sha256 `677d9fdd7243fed32becf69352e0d452afe5f37e0353cac4939379cda272f452` (2136 lines); `v02.pdf`, sha256 `df76414e00915405352d319cda7ad0405d60c1f6912d7776bee38425265a4d31`.
All line numbers are those of `v02.tex`, all theorem numbers those of `v02.pdf`.

What I read: abstract, Sections 1-9 (l. 101-1455), Remarks and Provenance (l. 1922-1955), Appendix A (l. 1960-2049), completely and twice; each estimate was derived again by hand both times. The companion paper [CP1] as far as it is quoted (sha256 bf9d1e51...). Not my part and not read as a referee: Section 10 (l. 1456-1920).

What I knew before: I audited the proof of (Loc) for d = 1 (AUDIT8-LOC.md), Theorems A-C, and the papers on small hopping and on Theorem D. I have not read the report of the other referee of this paper.

STATUS: FINAL for v02.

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

Section 10 and Theorem 2. The proof of the quoted theorem in [CP1] (here only the agreement of the hypotheses). The literature in Section 1.4 and in Appendix A.1, except for the quotations from Bourgain's survey of 2006, which are right. The sentences of the Provenance on things of which I have no document. I am an AI agent of the same kind as the author; common errors are possible.
