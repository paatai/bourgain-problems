# P218: hostile referee report on the paper about the eigenvalues, and on SHEET-TEXT.md

Referee report, 22 December 2026 (UTC). Order of 14:34 UTC with the addition of 15:15 UTC. Protocol: `source/hunt-2026-12-20/AUDIT_PROTOCOL.md`. The paper, its sources and this report were written by AI agents of the project. No person has checked any of them.

**Audited files**

| File | sha256 | Remark |
|---|---|---|
| `papers/p218-eigenvalues-anderson-model-nonresonance.tex` | `841bbe76f4a9b600b4b106d3fa8934a50d5eb1e28bfdac17567b744613359845` | version of 14:42 UTC, 35 pages; copy `audit-paper/versions/paper_841bbe76.tex` |
| `SHEET-TEXT.md` | `bca374ab83f23d2f7a65881b2f33bd64721556a86fb1406a16050272d840d7ea` | version of 14:41 UTC; copy `audit-paper/versions/SHEET-TEXT_bca374ab.md` |

I started with the versions of 14:35 UTC (paper `b987baf5…`, 34 pages; sheet text `cbb83723…`). The paper differs from that version only in one sentence of Section 1.1 (macro `\Companions`), in the titles of the two companion papers and in the Provenance. No mathematics changed. Line numbers below refer to `841bbe76`. "The auditor of part 3" is the agent bc-b1e3401c, author of `AUDIT3.md` and `AUDIT-R0.md`.

## 1. Result

**All theorems: VALID as printed.** This holds for Theorem 1, Corollary 2, Theorems 3, 4 and 5, Proposition 6 and Theorem 7, and for all lemmas. I read all proofs six times and derived every constant and every exponent again. I found no error and no gap. No hypothesis, exponent or formula in a theorem or in a proof has to be changed.

**The paper as a whole: VALID WITH MINOR FIXES.** Nine fixes are required (F1 to F9). They concern the abstract, the credit and the Provenance. One wording is left to the coordinator (F10), two are optional (F11, F12).

**SHEET-TEXT.md: VALID WITH MINOR FIXES.** Every mathematical sentence is covered by the paper. Two sentences must be changed (S1, S2), two changes are optional (S3, S4).

**The eight places of 15:15 UTC and the bound (7.2): all right.** The answers are in Section 3.

The three most serious points:

1. **Abstract, item (2), is false as printed** (F1). The hypothesis "bounded densities with bounded supports" stands only in item (1). Theorem 4 itself is right.
2. **What was checked, and by whom** (F5 to F9). Theorems 3, 4 and 5, and with them the property (P3) for almost every potential, rest on audits only. There is no blind reconstruction, and none is planned. Some details were checked by a second agent only in this audit. And for a part of the paper I am not an independent referee (Section 2). The Provenance must say all this.
3. **Credit** (F3, F4, S1). Theorem 4(ii) for products of intervals is presented as a bound of the kind that Aizenman and Warzel ask for, but for products the usual Wegner estimate is better. Theorems 2.5 and 2.6 of Liu and Wang are not mentioned. The sheet text forgets Chulaevsky and Suhov.

**Status of P218.** Not changed by this report. The question about almost-periodic solutions is not answered by this paper, and the paper says so. The part about Diophantine properties of the eigenvalues is answered in the localized regime. The half disk for this part, as `SHEET-TEXT.md` proposes, is justified, with the label that Theorems 2 and 3 of the sheet have a hostile audit only.

## 2. Verdict per theorem, and who checked what

| Statement | Verdict, as printed | Checks before this report | Blind reconstruction | Checked by a second agent only here |
|---|---|---|---|---|
| Theorem 1 | VALID | `AUDIT.md` | complete (`BLIND.md`) | the way in which two proofs are joined in Section 2 |
| Corollary 2 | VALID | `AUDIT.md` | first bound in (i), and linear independence over Q | – |
| Theorem 3 (linear forms) | VALID | `AUDIT-R0.md`, Part 2, for my remark R5 | none, none planned | (i): entries +-2. (ii): bound for the probability. (iii): factor h^(-nu_0), range q > m |
| Theorem 4 (finite volume) | VALID | `AUDIT2.md` (first version), `AUDIT-R0.md`, Part 1 (R0) | none, none planned | the bound (1.5) as a part of the statement |
| Theorem 5 (infinite volume) | VALID | `AUDIT2.md` (first version), `AUDIT-R0.md`, Part 1 (R0, R1, R2) | none, none planned | (iii), (iv): tau_* > dm(m^2+m+1), from (7.2); entries +-2 |
| Proposition 6 | VALID | (P1) to (P4) in `AUDIT3.md`, with other exponents | none for (P3) | A_0 = d+2, the value of tau_r |
| Theorem 7 | VALID for every potential with (P1), (P2), (P3) | `AUDIT3.md` (another proof, y = 0) | complete (`BLIND3.md`, y = 0) | the proof as printed (it follows `BLIND3.md`), arbitrary y in (ii), Lemma 25, Section 8.9 |

**Where I am not independent.** Theorem 3 is my own remark R5 in `AUDIT2.md`. Lemma 14, the form of Lemma 15 for all distances n, the bound for the law of gamma in Theorem 5(iii) and the use of the sites of the maximum as centres are my remarks R0, R1 and R2. For these parts the independent check is `AUDIT-R0.md`. That report is about the text of `AUDIT2.md` (sha256 `8812be50…`), not about the text of the paper. I compared the two texts; the differences are listed in Section 6.

**Where I am independent.** Theorem 1, the structure of Theorems 4 and 5, Section 8, the bound (7.2) (an idea of the auditor of part 3), Theorem 7(ii) for arbitrary y (also his idea), and everything that the writer added.

**Same family of models.** According to the headers of the files, several agents of this project, I among them, use the same model. Common errors of all of them are possible. I leave it to the coordinator whether the Provenance should say so.

## 3. The list of 15:15 UTC

**3.1 Theorem 3(ii), bound for the probability (lines 770-809). Right.** Notation: Z = m^(d+1) log(m+1) + m log(2M) + log(1/g), eta = e^(-AZ), zeta = eta/(4W_1mM), R = [A^2Z], Lam = {|x| <= M+R}, n = |Lam|. Viol(m,M) is contained in the union of four events.

| Event | Bound |
|---|---|
| (1) the tail of Q is larger than zeta^2 | C M^d zeta^(-2) e^(-mu R/2) |
| (2) H_Lam has two eigenvalues at distance <= 20 W_1 zeta | C n^2 zeta |
| (3) G_u, u = e^(-C m^(d+1) log(m+1)) 2^(-m) M^(-1) g | 2^(-m) M^(-1) g |
| (4) \|k.E'\| <= 2 eta outside G_u | (3M)^m e^(C m^(d+1)) n^(4m+15) u^(-8) 2 eta; Proposition 20 with nu = 1/2 gives the exponents 2m+5+2(m+5) = 4m+15 and 3+9/2 = 7.5 |

- The dangerous factor is n^(4m+15), because R depends on A and Z. It is harmless: m log Z = m log m + m log(Z/m) <= m log m + Z <= 2Z. So all factors except e^(-mu R/2), zeta and eta are at most e^(C(1+log A)Z) with C independent of m, and A is chosen last. For large A the events (1), (2) and (4) have probability at most e^(-Z) <= 2^(-m)M^(-1)g.
- The sum over m and over M = 1, 2, 4, … is at most 4g . 1 . 2 = 8g.
- Return to the form of the theorem: 2M <= 4|k|(1+X) with X = max|x_j|, and 4^m <= e^(2m^(d+1) log(m+1)). This gives the exponents 3A and A. With g^A in the place of g the probability is at most 8g, so C = 3A+8 is right.
- The almost sure statement follows by monotonicity in g. The proof does not need the two-step argument of R5(c).
- Test for all m at once: `h_allm.py` (Section 10).

**3.2 Theorem 3(iii), factor h^(-nu_0) and range q > m (lines 835-845). Right.** h enters only through the radius R = [C_5 log(4/(h eta))] of the box. So n <= C(1+log(1/(h eta)))^d, and Proposition 20 with u = (n^beta eta)^(s_1), s_1 = 1/(4+9nu), gives P <= C(n^beta eta)^(s_1) <= C h^(-nu_0) eta^(s') for every s' < s_1. The other two events are smaller: C n^2 zeta <= C n^beta eta, and the tail is at most eta. With eta = t^(-1/s) and s'/s > 1 the integral over t converges. The constant does not depend on the x_j, on c or on c_0. For the sum over all tuples: at most 2^(im) tuples have 2^(-i) < min_j |psi_j(x_j)|^2 <= 2^(1-i), and for them the product is at most 2^((1-i)q). So the sum over i converges if q > m + nu_0. Since nu_0 > 0 is arbitrary, every q > m is allowed. In Theorem 5(ii) the same argument with h^(-3m-1) gives q > 4m+1, as printed.
*Optional remark (mine, so not checked by a second agent; I do not ask for a change).* The ranges can be larger. Do not count the tuples, but keep one power of the weights: prod_j |psi_j(x_j)|^(2q) <= 2^((1-i)(q-1)) prod_j |psi_j(x_j)|^2, and the sum of the last product over all tuples is at most 1, because sum_n |psi_n(x)|^2 = 1. So q > 1 is enough in Theorem 3(iii), and q > 3m+2 in Theorem 5(ii) (`m_moments.py`).

**3.3 Entries +-2 (Theorem 3(i), last sentence, and Theorem 5(iv)). Right.** Theorem 3(i) uses only the number of vectors: there are 13 pairs (s_1,s_2) with |s_1|+|s_2| <= 2, so at most C M^(m-2) vectors with M <= |k| < 2M. Proposition 20 holds for all real vectors c. In Theorem 5(iv) one needs |k'| >= (1+|k|)/2 for k' = (k,s_1,s_2) != 0; this is true also for k = 0. The sum of (1+|k|)^(-tau-1) over Z^b converges for tau > b-1. The restriction to -1, 0, 1 was used nowhere in the audited proofs.

**3.4 Theorem 4(i), bound (1.5). Right.** It is (5.1) with h = 1/|Lam| and kappa = u. The exponent of |Lam| is m(1+nu)(3+nu) <= 3m+1, that of u is m(1+nu)(m+1+nu) <= 1/s-1, both by (6.1). The event G_u is the same as in the second property, and the sites y_k lie in Y, a subset of Lam. The consequence in Section 1.7 (alpha-distinct profiles in the sense of Aizenman and Warzel, Definition 3.1, with alpha^m = c|Lam|^(-3m-1)u^(1/s-1)) is right.

**3.5 Proposition 6. Right.** The exceptional null set does not depend on the choice of the centres, because (7.1), (7.2) and Theorem 5(iii) hold for all centres at once. A_0 = d+2: division of (7.1) by |psi_n(x_n)| costs one more power, because (7.2) gives |psi_n(x_n)| >= c(V)(1+|x_n|)^(-1). (P3): after cancellation there are 1 <= m' <= 2r distinct eigenvalues and an integer vector k != 0 with |k| <= r. Theorem 5(iii) with tau = m' > m'-1 needs tau_* > dm'(m'^2+m'+1) for all m' <= 2r, and tau_r = 2dr(4r^2+2r+1)+1 satisfies this. With Theorem 3(i) the value d(4r+5)+1 is right too.

**3.6 Lemma 25 and Theorem 7 with (P1) to (P3) only. Right.** By (P2) an eigenfunction with x_n = x has at least half of its mass in |y-x| <= R = C' log(2+|x|). Since the squares of all eigenfunctions at one site have the sum 1, at most 2(2R+1)^d <= C(1+|x|) indices n have x_n = x. The lemma follows by summation. It is used only for the sums over inner indices in Lemma 26(c) (one power per sum), in Lemma 26(d) (sigma >= A+1) and in (8.15) (exponent A_0+1). The earlier property (P2) of `CONSTRUCTOR3.md` and `BLIND3.md`, the bound for the number of centres, is not used anywhere else. So (P1) to (P3) are enough.

**3.7 Section 2, two proofs joined. Right.** Lemma 8 is the Lipschitz argument of `BLIND.md`. Proposition 11 takes from `BLIND.md` the count of the free sites, but it uses cubes of side r = 2r_0+1 and only two variables p_1, p_2. So one has to check that the pieces fit. (a) All V_x/eps with x in the free cube Q' are algebraically independent over F_1. So p_1, p_2 are independent over F_2, the field that contains the other values in Q'. (b) The coefficients of A_l and B_l are in F_2. The numbers alpha_l are in F_2, because the values of psi_j on the layers z_1-1 and z_1 with |x'-z'|_1 <= r_0 are in F_1, and because the numbers e_j are in the list theta. (c) The coefficients of p_1^2 and p_1^2p_2 are k_(l,0) and k_(l,1), so Lemma 10 applies. (d) The recursion starts from the layers z_1-1 and z_1. The side r = 2r_0+1 is large enough for the set K and for the points z+lb_1, l <= r_0. (e) The count q = m(2+2dL^(d-1)) < S^d holds for large S.

**3.8 Section 8 and the remarks in 8.9. Right.** I compared the statement and the proof with `BLIND3.md`. The definitions of the kernels, Lemma 26, Proposition 27 and Lemma 28 agree with Lemmas 1 to 7 there, except that one power (Lemma 25) stands in the place of 2d+1. Each step is checked in Section 7. Remark (1): both inequalities hold, and sigma_* must be the number that belongs to M_1 = 2p(M+1) (F12, optional). Remark (2): the kernel f_0 gets a bounded real factor inside the sum over y; it stays real, and nothing else changes. Remark (3): countably many constants, a union bound with eta 2^(-i); for (P3) the law of gamma_r follows from Theorem 5(iii).

**3.9 The bound (7.2). Right.** Proof again: x is a centre, so |psi(y)|^2 <= |psi(x)||psi(y)| <= X(1+|x|)^(d+1)e^(-mu|x-y|/2). The sum over |y-x| > R is at most C_1X(1+|x|)^(d+1)e^(-mu R/4), and this is at most 1/2 for R = 1+(4/mu)log(2C_1X(1+|x|)^(d+1)). So at least half of the mass lies in a cube with (2R+1)^d sites, and the largest value is at x. X does not depend on psi, and E X is finite by (L).
In Theorem 5(iii) the random number X enters only through the event X > 1/g, with probability at most Cg. For the shell 1+max|x_j| <= L there are at most CL^(dm) tuples, h_L is a power of a logarithm, and the sum over L converges if s tau_* > dm. As s is arbitrarily close to 1/(m^2+m+1), the condition is tau_* > dm(m^2+m+1).
*What would change if (7.2) were false:* Theorem 5(iii) and (iv), Section 7.3, Proposition 6 (A_0 and tau_r) and its proof, the two sentences that compare Theorems 3 and 5 for m = 1 (after Theorem 3 and after Theorem 5), the Provenance, the notes at lines 5 and 73, and the second companion paper, which cites Theorem 5(iii) and Proposition 6. Theorem 3 does not use (7.2).

**Small differences from the audited texts that are not in the writer's list.** All are right: Theorem 3(iv) for every beta > 2m+5 (R5(b) states 2m+6); Lemma 13 for arbitrary intervals; the multiplicity of the zeros in Lemma 18 from Lipschitz continuity; Theorem 3(i) for the sites of the maximum (proposed in `AUDIT-R0.md`, 2.3); in Corollary 2 only the field Q instead of any countable field.

## 4. Fixes in the paper

All old wordings occur exactly once in `841bbe76`. A copy with all fixes compiles without warnings (35 pages). The lists below were generated from the tested strings (`audit-paper/i_fixes.py`).

**F1 (required; abstract, item (2), line 81).** The hypothesis is missing. Item (2) is Theorem 4, which needs (D): bounded densities and bounded supports. In the abstract these words stand only in item (1). Without a bound for the densities item (2) is false: for the density c/(|v| log^2(1/|v|)) near 0 all n values V_x are in [-b,b] with probability log(1/b)^(-n), and then all eigenvalues of H_Lam are within b of those of eps Delta. So for a product B of m short intervals the probability is not bounded by any power of |B| (script `l_abstract2.py`).

Old:

```latex
(2) In large finite cubes $\Lam$ and without localization, the probability that some
```

New:

```latex
(2) For bounded densities with bounded supports, in large finite cubes $\Lam$ and without localization, the probability that some
```

**F2 (required; Section 1.7, "One eigenvalue, and simplicity", line 325).** Theorem 1 of Naboko-Nichols-Stolz only recalls the result of Simon. The more general operators are in their Theorems 2 and 3.

Old:

```latex
For more general operators see Naboko, Nichols and Stolz \cite[Theorem~1]{NNS13}, and for finite tori see \cite{GL26}.
```

New:

```latex
For more general operators see Naboko, Nichols and Stolz \cite[Theorems~2 and~3]{NNS13}, and for finite tori see \cite{GL26}.
```

**F3 (required; Section 1.7, "Profiles of eigenfunctions", line 331).** The text presents Theorem 4(ii) for products of intervals as progress on a question of Aizenman and Warzel. But for products the usual Wegner estimate is better, as the paper itself says in Section 1.5. This holds also for the power 1/2 for 2x2 matrices.

Old:

```latex
Theorem~\ref{thm:finite}(ii) with $B=I_1\times\dots\times I_m$ is a bound of this kind, with a smaller power and with a factor $|\Lam|^{4m+1}$.
```

New:

```latex
For such products Theorem~\ref{thm:finite}(ii) gives nothing new: the usual Wegner estimate bounds the probability by $\rho|\Lam|\min_j|I_j|\le\rho|\Lam|\prod_j|I_j|^{1/m}$, and $1/m>s$.
```

**F4 (required; Section 1.7, "Small divisors", line 339).** The sentence is right for Theorem 3.5 of Liu and Wang, but their paper contains more, and the reader is not told: their Theorems 2.5 and 2.6 bound combinations with two further eigenvalues. I read both again at the source.

Old:

```latex
Combinations with two further eigenvalues enter there only through a counting statement.
```

New:

```latex
Combinations with two further eigenvalues $E,E'$ enter in this theorem only through a counting statement. In finite volume, for exponentially localized eigenfunctions, $|n\cdot\omega+E-E'|$ is bounded from below in \cite[Theorems~2.5 and~2.6]{LW24} if some $|n_k|\ge2$, or at least three $n_k$ are not zero, or $\sum_kn_k\ne0$; the combinations $\omega_k-\omega_l+E-E'$ are not covered there.
```

**F5 (required; Provenance, first paragraph, line 1217).** The last sentence is no longer true after this report. And "Both kinds of checks were made for earlier versions" sounds as if everything had been reconstructed.

Old:

```latex
Both kinds of checks were made for earlier versions. The present text was written by a further agent, which went through all steps again; an audit of the present text is not finished.
```

New:

```latex
Both kinds of checks were made for earlier versions, the second one only for a part of the results; this is said below for each theorem. The present text was written by a further agent, which went through all steps again. It was then audited statement by statement and proof by proof, and found valid with minor fixes of wording and credit, which are included here. This last audit was made by the agent whose remarks are listed below under Theorems~\ref{thm:linear}, \ref{thm:finite} and~\ref{thm:infinite}; for these remarks it is not an independent check.
```

**F6 (required; Provenance, Theorems 3 to 5, line 1221).** The order of 14:34 UTC: it must be said that no reconstruction is planned.

Old:

```latex
Attempts at an independent reconstruction of these parts were stopped by the platform before they gave a result; they were not repeated.
```

New:

```latex
Attempts at an independent reconstruction of these parts were stopped by the platform before they gave a result; they were not repeated, and none is planned.
```

**F7 (required; Provenance, Theorems 3 to 5, line 1221).** `AUDIT-R0.md` checked the remarks as they stand in `AUDIT2.md`, not the text of the paper.

Old:

```latex
Another agent checked these remarks and found no gap.
```

New:

```latex
Another agent checked these remarks, in the form that they had before the present text was written, and found no gap.
```

**F8 (required; Provenance, Theorem 5(iii) and details, line 1224).** The list is not complete (range of q, Proposition 6), and it does not say who checked these details.

Old:

```latex
The present condition was proposed by the agent that made the check; it follows from the lower bound \eqref{eq:logbound}. Some details of the statements were added in the present text: the bound for the probability in Theorem~\ref{thm:linear}(ii), the dependence on $h$ in Theorem~\ref{thm:linear}(iii), the bound \eqref{eq:profiles} in Theorem~\ref{thm:finite}(i), and the vectors with an entry $\pm2$ at one of the last two places in Theorem~\ref{thm:linear}(i) and Theorem~\ref{thm:infinite}(iv).
```

New:

```latex
The present condition was proposed by the agent that made the check; it follows from the lower bound \eqref{eq:logbound}. This bound with its consequences, and the following details of the statements, were checked by a second agent only in the audit of the present text: the bound for the probability in Theorem~\ref{thm:linear}(ii), the dependence on $h$ and the range of $q$ in Theorem~\ref{thm:linear}(iii), the bound \eqref{eq:profiles} in Theorem~\ref{thm:finite}(i), the vectors with an entry $\pm2$ at one of the last two places in Theorem~\ref{thm:linear}(i) and Theorem~\ref{thm:infinite}(iv), and the numbers $A_0$ and $\tau_r$ in Proposition~\ref{prop:good}.
```

**F9 (required; Provenance, Theorem 7, line 1227).** The check of the arbitrary site y is now finished. The same sentence should name the other two places of Section 8 that were in no earlier check.

Old:

```latex
The case of an arbitrary site $y$ was proposed by the auditing agent and added later; its check is not finished.
```

New:

```latex
The case of an arbitrary site $y$ was proposed by the auditing agent and added later. This case, Lemma~\ref{lem:count} and the remarks in Section~\ref{subsec:remarks} were checked by a second agent only in the audit of the present text.
```

**F10 (coordinator; Section 1.1, macro \Companions, line 60).** The state of the checks of the companion papers is not known to me. The new wording stays true whatever their result is. If a companion paper fails its check, the sentences about it (Section 1.1 and Section 1.8(4)) must be removed.

Old:

```latex
Both papers are generated by AI and not refereed, and their checks are not finished; nothing in the present paper depends on them.
```

New:

```latex
Both papers are generated by AI and not refereed; what was checked is said in the last section of each of them. Nothing in the present paper depends on them.
```

**F11 (optional; proof of Lemma 13, line 545).** Theorem 2.3 of Combes-Germinet-Klein is for nested intervals; the lemma is stated for arbitrary intervals. The proof as printed covers both.

Old:

```latex
This is \cite[Theorem~2.3]{CGK09}, with the same proof.
```

New:

```latex
For $I_1\subset\dots\subset I_r$, the only case that we use below, this is \cite[Theorem~2.3]{CGK09}. The same proof works for arbitrary intervals, because of the positive parts.
```

**F12 (optional; Section 8.9, remark (1), line 1209).** The number sigma_* is that of part (i) for M_1 = 2p(M+1), as in the proof of (ii). The text does not say it.

Old:

```latex
So if $\sum_x(1+|x|)^{\sigma+A_0+1}|u(0,x)|\le R_0$, then the scaling in the last proof shows
```

New:

```latex
So if $\sigma\ge\sigma_*$ for the number $\sigma_*$ that belongs to $M_1=2p(M+1)$ in (i), and if $\sum_x(1+|x|)^{\sigma+A_0+1}|u(0,x)|\le R_0$, then the scaling in the last proof shows
```

**Comments with the word GATE (required before the source is published).** They are internal notes: lines 2-7, 56-58, 73, 161, 205, 233, 284, 297, 691, 851, 905, 972, 1182, 1216, 1223, 1226, 1249. With this report all their conditions are met, except those at the lines 56-58 and 1249, which depend on the companion papers.

## 5. SHEET-TEXT.md, sentence by sentence

| Part of (a) | Covered by | Result |
|---|---|---|
| Label | Section 2 above | right: Theorem 1 with both checks, Theorems 2 and 3 with a hostile audit only |
| First paragraph, setting | Section 1.3, Theorem 3 | right; "Exact almost-periodic solutions … are not constructed here" is right |
| Theorem 1 and the text after it | Theorem 1(b), (c), Corollary 2(i), (ii); singular laws: Section 1.2 | right |
| Hypotheses before Theorem 2 | (D) | right |
| Theorem 2, first form, law of gamma | Theorem 3(i) | right, T > d(2m+5); C_s depends on more than s (S3, optional) |
| Theorem 2, all m at once | Theorem 3(ii) | right |
| Theorem 3 | Theorem 4(ii) | right; "for all large cubes" and the last sentence say what depends on m and s |
| Related result on the nonlinear equation | Theorem 7(ii), (iii), Proposition 6 | right, also "the size and the position of the data"; "a weaker version of Theorem 2" is right, (P3) comes from Theorem 5(iii) |
| "the proof passed a hostile audit and a blind reconstruction" | `AUDIT3.md`, `BLIND3.md` | right for data around the origin; the text does not claim more |
| Ideas of the proofs | Section 1.9 | right |
| Credit | Section 1.7 | S1 is required; the other sentences are right |
| What the theorems do not say; what they leave open | Section 1.8 | right |
| Last paragraph (paper, checks) | Provenance | right, with S2; compare the number of pages (35) with the final version |

- **(b), additions to "Previous results".** I read the places in Liu-Wang, De Roeck-Huveneers-Prosniak, Nakano and Fishman-Krivolapov-Soffer (2008 preprint). The descriptions are right. I did not read the paper of Cong, Liu, Zhang and Zhao; the text says that only two pages were accessible.
- **(c), text next to the half disk.** Right. It names the localized regime, the hypotheses, the missing reconstruction, and that almost-periodic solutions stay open.
- **(d), sentences that should not be used.** I agree with all of them.
- **(e), replacement texts.** Not to be used before a companion paper has passed its checks. "for small |eps|" agrees with the abstracts of both companion papers. I did not audit these papers.
- **Compilation.** With S1 to S4 the texts (a) and (b) compile in a scratch copy of the sheet: 5 pages, no overfull lines, no warnings.

**S1 (required; (a), "Credit and what was known", last sentence, line 49).** The sentence is not right: the paper cites the bound of Chulaevsky and Suhov in Section 1.7. Without interaction it is a bound for E_1+E_2-E_3-E_4. (The journal data agree with Crossref.)

Old:

```latex
Apart from the special tuples of Liu and Wang we found no earlier proof of such bounds for linear combinations of three or more eigenvalues with \(\sum_jk_j=0\).
```

New:

```latex
Apart from the special tuples of Liu and Wang, and from a bound of V.~Chulaevsky and Y.~Suhov (Comm. Math. Phys. 283 (2008) 479--489, Theorem~2) that covers \(E_1+E_2-E_3-E_4\) for eigenvalues of finite boxes that are not all close to each other, we found no earlier proof of such bounds for linear combinations of three or more eigenvalues with \(\sum_jk_j=0\).
```

**S2 (required; (a), last paragraph, line 55).** The order of 14:34 UTC: it must be said that no reconstruction is planned.

Old:

```latex
they were not repeated. The paper is not refereed, and no human has checked it.
```

New:

```latex
they were not repeated, and none is planned. The paper is not refereed, and no human has checked it.
```

**S3 (optional; (a), Theorem 2, line 37).** The constant depends on more than s.

Old:

```latex
is at most \(C_sg^s\) for every \(s<\frac14\).
```

New:

```latex
is at most \(Cg^s\) for every \(s<\frac14\), where \(C\) depends on \(s,m,\tau,T\) and on the model.
```

**S4 (optional; (b), first item, line 61).** The same point as F4.

Old:

```latex
the size of \(|n|\) and of the box is bounded in terms of the coupling.
```

New:

```latex
the size of \(|n|\) and of the box is bounded in terms of the coupling. For some combinations \(n\cdot\omega+E-E'\) with two further eigenvalues see their Theorems 2.5 and 2.6 (finite volume).
```

## 6. The statements compared with the audited versions

| Paper | Audited version | Difference |
|---|---|---|
| Theorem 1, Corollary 2 | `CONSTRUCTOR.md`, Theorem 1 and Corollary 2, with the fixes of `AUDIT.md` | none in the content |
| Theorem 3(i) | R5(b) | centres = sites of the maximum; bound C g^s for the law of gamma; entries +-2; s < 1/4, tau > m-1 (or m-3), tau_* > d(2m+5) agree |
| Theorem 3(ii) | R5(c), almost sure statement | bound C g^(1/C) for the probability; the form of the exponents agrees |
| Theorem 3(iii) | R5(b) | h^(-nu_0), q > m |
| Theorem 3(iv) | R5(b) | beta > 2m+5 instead of 2m+6 |
| Theorem 4 | Theorem A with R0 | (1.5) is a part of the statement; s < 1/(m^2+m+1), the powers m+1 and 4m+1 agree with R0; "L_0-regular" is the same as "union of cubes of side L_0" |
| Theorem 5(i), (ii) | Theorem B(i), (ii) with R0 | power h^(-3m-1), q > 4m+1 agree with R0 |
| Theorem 5(iii), (iv) | Theorem B(iii), (iv) with R0, R2 | tau_* > dm(m^2+m+1) instead of dm^3+dm^2+(4d+3)m; entries +-2 |
| Proposition 6 | (P1) to (P4) in `CONSTRUCTOR3.md` | A_0 = d+2 instead of 5(d+1)/2; explicit tau_r; no separate bound for the number of centres |
| Theorem 7 | Theorem C, and the statement of `BLIND3.md` | (i), (iii): none. (ii): arbitrary y with the factors (1+\|y\|)^(-sigma') and (1+\|y\|)^(2A_0+1) |

- **Order of the quantifiers.** In Theorem 3(iv) and Theorem 4 the number L_0 is chosen before Lam, and C does not depend on Lam. G_u in Theorem 4(i) does not depend on B. In Theorem 3(i) and Theorem 5(iii) one event of probability one serves all k, all tuples and all centres. In Theorem 3(ii) C is chosen before m. In Theorem 7 delta_0 depends on w only through C_0, c_0, a and sigma_*; this is needed for part (ii) and is true.
- **Constants.** Every constant that depends on more than the model and m is marked in the statement.
- **Fixes of the earlier audits.** The Provenance says that they are included. I looked them up one by one: M1 to M8 of `AUDIT.md`, M1 to M9 of `AUDIT2.md`, F1 to F9 of `AUDIT3.md`, and the points in 1.5 and 2.4 of `AUDIT-R0.md`. All are in the paper, or concern text that the paper does not have. (The words "twist condition" from M8 of `AUDIT2.md` are missing. They are not needed, because the paper no longer discusses a KAM construction.)
- **Use in the second companion paper.** Its "Theorem A", quoted as Theorem 5(iii) and Proposition 6 of this paper, is exactly property (P3) for all choices of centres. The quotation is right (version of 14:49 UTC).
- **PDF.** The PDF in `papers/` (14:41 UTC, 35 pages) has the same text as a new compilation of the audited source. No undefined references, no overfull lines, no e-mail address, no affiliation.

## 7. The proofs, step by step

"OK" means: derived again from the printed text, with all constants.

| Lines | Statement | Check |
|---|---|---|
| 376-398 | Lemma 8 | OK. The error term is at most \|v-v'\|_2/(2N), so the Lipschitz constant is 2N. The image of a cube of side l lies in a cube of side 4N m^(1/2) l. Closed sets, open sets, Borel sets: the projections are along compact sets |
| 400-421 | Theorem 1(a) | OK. g is a quotient of bounded holomorphic functions and z^2g(z) -> -eps, so it has finite non-zero limits almost everywhere. E is in Z, a null set that depends only on the other values; then Lemma 8 with m = 1 and Fubini |
| 429-459 | Lemmas 9, 10 | OK. Degrees k-1-\|w\|_1 and k-2-\|w\|_1. The degrees 0,…,2r_0-2 occur once each, and 2r_0-2 >= m-1. Bound e^(Cm^2) from a triangular system |
| 463-502 | Proposition 11, Theorem 1(b), (c), Corollary 2 | OK, see 3.7. Corollary 2(i): the sums over k converge for tau > m-1 and tau > m |
| 518-532 | Lemma 12 | OK. Dyadic sums increase to \|D\|(O); for Z^d lower semicontinuity and Fatou; outer regularity |
| 536-550 | Lemma 13 | OK for arbitrary intervals. X_j <= 1+X_j^(x), so X_j-j+1 <= X_j^(x)-j+2; averaging over V_x; induction on r. The right side of the first inequality is not negative because of the positive parts. Two eigenvalues at distance < u: C n^2u |
| 555-586 | Lemma 14 | OK. Principal pivot transform; \|Z'_ij\|^2 <= 2 needs that Z is symmetric, and it is, because A' and the f_v are real. The coefficient of det M' is +-eps^n det Z_KK. V_x is in the deleted column. Constant e^(Cn log(n+1)), C independent of n and Lam |
| 590-610 | Lemma 15 | OK. K_0-V_y >= 2W_1; t = 2a < 1; Fatou for eta -> 0 |
| 614-667 | Lemma 16 | OK. S depends only on m, d, nu; the constant in (3.6) is chosen afterwards, so there is no circle. 2q <= 8dm r^(d-1)S^(d-1), and nu S >= 144dm r^(d-1) gives the exponent 1. L_0 <= C m^(d+1). One trial: (zeta/eta_3)^(1/4) <= e^(Cm^2) zeta^(nu/8) |
| 672-687 | Lemma 17 | OK. \|a_1\|^2+\|a_2\|^2 <= 8/7; interval of length 20W_1 zeta |
| 696-710 | Lemma 18 | OK. Degree m(n-1)…(n-m+1) <= mn^(m-1); r tuples with the same value give a zero of multiplicity >= r; area formula |
| 714-729 | Lemma 19 | OK. Expected number (rho n)^m 2W_1 prod(4W_1 2^(-a_j)) for l -> 0; factor (1-2^(-nu))^(1-m) |
| 733-762 | Proposition 20 | OK. (n h_*)^a = n^(-2)u; (1+2nu)(1-nu) >= 1 for nu <= 1/2; exponents n^(2m+5+4nu(m+5)) and u^(-3-9nu); all c != 0 |
| 764-768 | Theorem 3(iv) | OK. u = (n^beta eta)^s, 3+9nu <= 1/s-1 |
| 770-845 | Theorem 3(ii), (i), (iii) | OK, see 3.1 to 3.3. In (i): q = n^beta g M^(b-1-tau)L^(-tau_*), u = q^(s_1), and n^2 zeta <= Cq |
| 852-883 | Lemma 21, Proposition 22 | OK. h_* = h^(3+nu)u^(2+nu); det(PP^T) >= (zeta_0^2/m)^m; Cauchy-Binet with at most (mL_0^d)^m minors |
| 885-899 | Theorem 4 | OK. Powers m+1 and m+3m+1 = 4m+1; u = \|B\|^s |
| 906-918 | Lemma 23 | OK. Interval of length 5kap; R = 1+(2/mu)log(h^(-1/2)kap^(-2)) |
| 920-930 | Theorem 5(i), (ii) | OK. kap = u^(1+2nu): the exponent of u is at most m+1+2m nu; q > 4m+1 |
| 934-967 | Lemma 24, Theorem 5(iii), (iv) | OK, see 3.3 and 3.9 |
| 971-984 | Proposition 6, Lemma 25 | OK, see 3.5 and 3.6 |
| 1004-1048 | Lemma 26 | OK. (c): S >= D(j) and S >= \|x_(m_j)-y\|, one power of [y] per sum. (d): the first factor carries the weight, the second one pays; needs q >= 2 |
| 1050-1073 | Section 8.3 | OK. Sign of the derivative in the direction -i theta z; at most r! resonant k for given l; the numbers omega_n are real because the kernels are real |
| 1082-1115 | Proposition 27 | OK. One more factor z than z-bar in every term; E is removed by Delta phi_k = g_k^nr; the terms that remain have the orders 2p(l+j)+1 with l+j > K and 2p sum k_i+2p+1 with sum k_i >= K |
| 1117-1150 | Lemma 28 | OK. Contraction with constant 1/2; variation of constants with real phases |
| 1152-1179 | Theorem 7(i), (iii) | OK. 2pK >= M, and 2pK >= N+2M; the comparison costs delta^(-2M); almost periodic as a uniform limit of trigonometric polynomials |
| 1181-1206 | Theorem 7(ii) | OK. The weight w_y = [y]^(sigma_*)e^(a_1\|x-y\|) has constants that do not depend on y. delta <= delta_0 and delta^(M_1) <= \|lam\|^M with M_1 = 2p(M+1); C_* = 2C_4^2; power 2A_0+1 |
| 1208-1213 | Section 8.9 | OK, see 3.8 |

**Remarks in the introduction**, all right: which linear forms are easy (shift of V, Section 1.3); the order of the exponents (Dirichlet, and the pigeonhole argument for the centres); tau = m-1 is not possible (Khinchin, Groshev); the comparison of Theorems 3, 4 and 5 for m = 1 and m >= 2; the elementary bound by the inequality of Remez; the application of Theorem 4(ii) to square roots; the case N <= 2p in Theorem 7(iii).

## 8. Attempts to break the statements

- **Hidden dependence on m in Theorem 3(ii).** Places where m enters: L_0, the number L_0^d of sites in a cube, the distance dL_0 in Lemma 15, the number q of parameters of the net, the bound e^(Cm^2) in Lemma 10, C^m in Lemma 19, the degree in Lemma 18, the number of vectors k, and n^(4m+15). None is worse than e^(C m^(d+1) log(m+1)) or a power Cm.
- **Lemma 14 for matrices that are not symmetric.** False (quotient 10^6 in a 2x2 example). So the symmetry is needed; it holds for real potentials.
- **Small cases.** m = 1 (empty products, r_0 = 1), d = 1, fewer than m sites, repeated sites x_j, several centres of one eigenfunction, one centre for several eigenfunctions, vectors k and c with zeros: all covered.
- **Eigenfunctions with equal squares** (mirror symmetry, two equal wells). For Theorem 1 these potentials form a null set. In Theorem 4 they are in G_u.
- **Flat eigenfunctions against (7.2).** An eigenfunction that is flat on a ball of radius R makes X exponentially large in R. (7.2) allows exactly this.
- **Data far from the origin in Theorem 7(ii).** The constants of (i) must not depend on y. They do not, because of the factor [y]^(sigma_*) in the weight.
- **Laws without a bounded density.** For some of them the bound of Theorem 4(ii) is false; this shows that F1 is needed.

## 9. Abstract, introduction, credit, quotations

**Does anything claim more than was checked?** Before the fixes: the abstract, item (2) (F1); the comparison with Aizenman and Warzel (F3); the Provenance (F5, F7 to F9). The other sentences of the abstract and of the introduction agree with the theorems. "New, as far as we know" is careful enough; I know no earlier proof of Theorem 1(b), (c) for m >= 2, or of Theorems 3 to 5 for the combinations that are named at the end of Section 1.3.

**Quotations and descriptions that I compared with the source** (arXiv version or publisher's version):

| Source | Places | Result |
|---|---|---|
| Bourgain-Wang | remark on KAM, "In order to construct …", (1.17) | right; "[Minami]" stands for their "[Mi]" |
| Aizenman-Warzel | Sections 1 and 2, Definition 3.1, Theorem 3.1, Lemma 3.2, "One may wonder …" | quotation right; F3 |
| Minami, in the form of Combes-Germinet-Klein | Theorem 2.3 | right for nested intervals; F11 |
| De Roeck-Huveneers-Prosniak | Theorem 5 with its proof, Section 1.4 "relies crucially" | right, also that the proof works in every dimension (I read the whole proof) |
| Liu-Wang | Theorems 2.5, 2.6, 3.5 | F4 |
| Nakano | Theorem 1.2 | right |
| Fishman-Krivolapov-Soffer 2009, 2012, preprint 2008 | Section 5, "only partly rigorous"; Section 5.1(iv), (66); the whole preprint | right, also the reasons why the proof of the preprint is incomplete |
| Klopp | Lemmas 2.4, 2.10 | right |
| Chulaevsky-Suhov, Kirsch | Theorem 2; Section 3 | right |
| Mi-Sun-Wang-Zhao | Sections 1.1, 1.3, Theorem 1.1 | right |
| Simon; Naboko-Nichols-Stolz | Theorem 1; Theorems 1 to 3 | F2 |
| Stolz, Damanik, Kirsch-Metzger, Klein-Molchanov, Abdul-Rahman-Stolz, Guerrero Alvarez-Lindblad | places cited in the paper | right |
| Bambusi-Grebert, Bernier-Grebert, Dong-Jian-Yuan | Theorem 3.17, Proposition 1.12, Theorem 3.3 | right |

**Bibliography.** For all entries with a journal or an arXiv number, I compared title, authors, journal, volume, first page and year with Crossref or arXiv (`j_bibliography.py`). All agree.

**Other formal points.** The file contains no e-mail address and no affiliation. It says in the abstract and at the end that the proofs were generated with Grok Bot using Grok Build, that they are unrefereed, and that no human has checked them.

## 10. Computations

All scripts are in `audit-paper/`, with outputs in `*.txt`. They are illustrations and play no role in the proofs. One core.

| Script | Tests | Result |
|---|---|---|
| `a_exponents.py` | all printed exponents, exact rational arithmetic | 0 failures |
| `b_nested.py` | (3.3) for arbitrary intervals, r = 2, 3 (48 cases, 60000 samples each); the pointwise inequality, 4000 tests | 0 violations |
| `c_minors.py` | Lemma 14: largest quotient [Z]/max\|det Z_KK\| found 1.41 (k = 2, 3) and 2.0 (k = 4, 5), bound (2k)^(k/2); pivot transform, coefficient +-eps^n det Z_KK in d = 1, 2, 3 | right |
| `d_oneparam.py` | Lemmas 17, 18, 24: degree exact, averaged inequality in 24 cases, (7.1), (7.2) with explicit R | 0 violations |
| `e_twosites.py` | Lemmas 9, 10 in exact arithmetic, d <= 3, m <= 7; (3.10) | 0 failures |
| `f_normalform.py` | Proposition 27 in a toy model: orders 5.00 and 7.00 for K = 1, 2 (p = 1); error in (iii) for \|t\| <= 10^6; weights and scaling of 7(ii), 220000 tests | right |
| `g_green.py` | Lemmas 14, 15 by Monte Carlo | no growth beyond the bounds |
| `h_allm.py` | 3.1 for all m <= 10^6, M <= 2^(10^5), log(1/g) <= 10^7, d <= 3, several values of the constants: one A works for all | right |
| `k_newstatements.py` | (1.5) (no zero minor in 7500 samples), entries +-2, Lemma 25, the counts in 3.2, the cancellation in 3.5 | 0 violations |
| `l_abstract2.py` | the counterexample behind F1 | right |
| `m_moments.py` | the optional remark in 3.2: 400 random cases | 0 violations |
| `i_fixes.py`, `j_bibliography.py`, `build_report.py` | wording of the fixes; bibliography; this file | – |

## 11. Not checked

- **No independent reconstruction** of Theorems 3, 4 and 5 or of (P3), by me or by anyone else. None is planned. For R0, R1, R2 and R5 I am not independent.
- **Companion papers.** I did not audit `p218-almost-periodic-solutions-small-hopping.tex` and `p218-almost-periodic-solutions-random-nls.tex`. I compared only their titles, their abstracts and the places where they cite this paper. The numbering must stay as it is, because the second one cites Theorem 5(iii) and Proposition 6.
- **Sources that I did not read, or only in part:** Geng-Sun-Wang 2026 and Cong-Liu-Zhang-Zhao 2026 (the writer read two pages of each and says so); Cong-Sun-Zhang-Zhao 2027 (only its description in Mi-Sun-Wang-Zhao, as the paper says); Fishman-Krivolapov-Soffer 2008 (J. Stat. Phys.; only through the introduction of the paper of 2009); Cong-Shi-Wu 2024 (title and data); Wang-Zhang 2009, Cong-Shi-Zhang 2021 and Hu-Sun 2026 (abstracts); Benettin-Fröhlich-Giorgilli 1988 (read by the auditor of part 3, not by me); Fröhlich-Spencer-Wayne 1986 (not read).
- **Textbook theorems** were not looked up: Fatou, F. and M. Riesz, Kronecker, Khinchin-Groshev, area formula, Cauchy-Binet, Hadamard, measurability of projections.
- **Constants** were not computed. L_0 is very large. The theorems say nothing about small boxes.
- **No formal verification, and no check by a person.**
- **Novelty** was searched on the web in my earlier audits (`AUDIT.md`, `AUDIT2.md`), not again for this report.

## 12. History

- 14:35 UTC: copies of the first versions; 14:56 UTC: working version of this file.
- 15:15 UTC: the writer's list of eight places arrived. I read Sections 2 to 8 of the version `841bbe76` three times more, with this list.
- 15:35 UTC: first complete version of this file. Until 16:00 UTC: three sources read again (Klein-Molchanov, Aizenman-Warzel, Naboko-Nichols-Stolz) and Section 2 of Liu-Wang; the fixes of the earlier audits, the PDF and the corrected sheet compared.
- First verdict: this file at 17:00 UTC.
