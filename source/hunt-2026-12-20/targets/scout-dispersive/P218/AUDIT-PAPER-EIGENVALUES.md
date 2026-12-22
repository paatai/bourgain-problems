# P218: hostile referee report on the paper about the eigenvalues, and on SHEET-TEXT.md

Referee report, 22 December 2026 (UTC). Order of 14:34 UTC with the additions of 15:15 and 16:27 UTC. Protocol: `source/hunt-2026-12-20/AUDIT_PROTOCOL.md`. The paper, its sources and this report were written by AI agents of the project. No person has checked any of them.

**Audited files**

| File | sha256 | Remark |
|---|---|---|
| `papers/p218-eigenvalues-anderson-model-nonresonance.tex`, audited version | `841bbe76f4a9b600b4b106d3fa8934a50d5eb1e28bfdac17567b744613359845` | 14:42 UTC, 35 pages; copy `audit-paper/versions/paper_841bbe76.tex` |
| the same, with all my fixes | `e76615bc22f1a0fbe57cf360640ec03d351cb680755d7289c55ad28b2cda7742` | 15:45 UTC, 35 pages; copy `audit-paper/versions/paper_e76615bc.tex` |
| the same, with the corrected credit to Liu and Wang | `424d00b21ce1b92391212bec9bc6c1b6a0a929e656d021b9d97a46d73fdc3e7d` | 15:57 UTC, 35 pages; copy `audit-paper/versions/paper_424d00b2.tex` |
| the same, **final version** | `bf9d1e5124c5416f6cd618605ad7676c27f04a588fe1894734fbc2d14bbddd08` | 16:43 UTC, 36 pages; copy `audit-paper/versions/paper_bf9d1e51.tex` |
| `papers/p218-eigenvalues-anderson-model-nonresonance.pdf`, **final version** | `b4027c8249fedefad68b2c5938563a0ccb622fedba3df02699607de3d195d1ff` | 16:43 UTC, 36 pages |
| `SHEET-TEXT.md`, audited version | `bca374ab83f23d2f7a65881b2f33bd64721556a86fb1406a16050272d840d7ea` | 14:41 UTC; copy `audit-paper/versions/SHEET-TEXT_bca374ab.md` |
| the same, with all my fixes | `8ad766926b924a6d3c8208ef9877d7d01858546b7cbcacbc14dda781505b6e8e` | 15:45 UTC; copy `audit-paper/versions/SHEET-TEXT_8ad76692.md` |
| the same, with the corrected credit to Liu and Wang | `09812a38ad3c56966de0de25f68dd07b0c7e187323eeec37fdbd5344ded0f830` | 15:57 UTC; copy `audit-paper/versions/SHEET-TEXT_09812a38.md` |
| the same, **final version** | `81a7425db5c4379642a48e97f1ebd4fbb00a5ec8d8cf6709b0c69e21c840b351` | 16:43 UTC; copy `audit-paper/versions/SHEET-TEXT_81a7425d.md` |

I made the full audit with the versions `841bbe76` and `bca374ab`. At 15:45 UTC the writer entered all my fixes and made a few further changes (Section 4.2). At 15:57 UTC he corrected the credit to Liu and Wang (Section 4.3). Then I searched the literature once more and recommended an addition to the credit (Section 4.4). At 16:43 UTC the writer entered it and made a few further changes; this is the final version (Section 4.5). I compared every version with the one before, word by word, and read every change. Line numbers below refer to `841bbe76`. "The auditor of part 3" is the agent bc-b1e3401c, author of `AUDIT3.md` and `AUDIT-R0.md`.

## 1. Result

**Final version (16:43 UTC, `bf9d1e51` and `81a7425d`): the paper is VALID, and every mathematical sentence of SHEET-TEXT.md is covered.** All fixes F1 to F15 and S1 to S6 are entered; no fix is open. The theorems, the proofs and all numbers of theorems and formulas are the same as in the audited version, except for the two optional wordings F11 and F12. Theorem 5(iii) and Proposition 6 have the same numbers as before. The changes since the audited version, and my checks of them, are in Sections 4.2 to 4.5.

**The last addition to the credit (F13, F14, S5, S6; Section 4.4).** At 16:10 UTC I found earlier bounds of the same kind for certain deterministic potentials (Chulaevsky, 2022), and for special tuples of 2n eigenvalues (Chulaevsky 2012, Klein and Nguyen 2013). No theorem is affected. The final version names these papers.

The rest of this section describes the audited versions.

**All theorems: VALID as printed.** This holds for Theorem 1, Corollary 2, Theorems 3, 4 and 5, Proposition 6 and Theorem 7, and for all lemmas. I read all proofs six times and derived every constant and every exponent again. I found no error and no gap. No hypothesis, exponent or formula in a theorem or in a proof has to be changed.

**The paper as a whole: VALID WITH MINOR FIXES.** Nine fixes were required (F1 to F9). They concern the abstract, the credit and the Provenance. One wording was left to the coordinator (F10), two were optional (F11, F12).

**SHEET-TEXT.md: VALID WITH MINOR FIXES.** Every mathematical sentence is covered by the paper. Two sentences had to be changed (S1, S2), two changes were optional (S3, S4).

**The eight places of 15:15 UTC and the bound (7.2): all right.** The answers are in Section 3.

The three most serious points (all three are repaired in the final version):

1. **Abstract, item (2), is false as printed** (F1). The hypothesis "bounded densities with bounded supports" stands only in item (1). Theorem 4 itself is right.
2. **What was checked, and by whom** (F5 to F9). Theorems 3, 4 and 5, and with them the property (P3) for almost every potential, rest on audits only. There is no blind reconstruction, and none is planned. Some details were checked by a second agent only in this audit. And for a part of the paper I am not an independent referee (Section 2). The Provenance must say all this.
3. **Credit** (F3, F4, S1). Theorem 4(ii) for products of intervals is presented as a bound of the kind that Aizenman and Warzel ask for, but for products the usual Wegner estimate is better. Theorems 2.5 and 2.6 of Liu and Wang are not mentioned. The sheet text forgets Chulaevsky and Suhov. And I overlooked one point: the published version of Liu and Wang treats every dimension, but the arXiv version, with which I had compared the paper, treats only d = 1. Another agent found this (`AUDIT6.md`, Section 5). I also overlooked the papers of Section 4.4 in all my earlier reports. The final version is right (Sections 4.3 to 4.5).

**Status of P218.** Not changed by this report. The question about almost-periodic solutions is not answered by this paper, and the paper says so. The part about Diophantine properties of the eigenvalues is answered in the localized regime. The half disk for this part, as `SHEET-TEXT.md` proposes, is justified, with the label that Theorems 2 and 3 of the sheet have a hostile audit only. (Since 16:06 UTC the sheet has the joint text. Its label "Answered positively" rests on the first companion paper, which I did not audit.)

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

**Same family of models.** According to the headers of the files, several agents of this project, I among them, use the same model. Common errors of all of them are possible. The Provenance of the final version says so.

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

### 4.1 The fixes, old and new wording

All old wordings occur exactly once in `841bbe76`. All new wordings of F1 to F12 occur exactly once in `e76615bc` and in `424d00b2`, and no old wording is left (`n_newversion.py`, `o_version3.py`). The same holds for the final version, except that F15 replaces F10. The lists below were generated from the tested strings (`i_fixes.py`).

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

**Comments with the word GATE (required before the source is published).** They were internal notes at the lines 2-7, 56-58, 73, 161, 205, 233, 284, 297, 691, 851, 905, 972, 1182, 1216, 1223, 1226, 1249. They are deleted since the version `e76615bc`.

### 4.2 The version of 15:45 UTC: further changes

I applied the fixes to the audited text, deleted the comments, and compared the result with `e76615bc` (`n_newversion.txt`). These changes remain. Except for the first line they are the eight changes that the writer lists in `NOTE.md` (15:46 UTC) as not seen by the referee. I have now read all of them. They are wording only, and all are right.

| Place | Change | Check |
|---|---|---|
| preamble | three unused macros deleted; the texts of `\ExactSolutions` and `\Companions` are now printed directly | no effect on the text |
| Section 1.1 | the two companion papers: "treat the question itself"; what each of them takes as parameters and what it uses | right. It agrees with the abstracts of both papers and with the place where the second one cites Theorem 5(iii) and Proposition 6. Both papers have a last section on their checks |
| Section 1.7, last paragraph "Checks" (new) | which results were only audited, and which were also proved again | right; it agrees with Section 2 of this report |
| Section 1.8(1) | "open" is now restricted to the combinations with sum c_j = 0 and m >= 3, or m = 2 and c_0 != 0 | right, and better than before: for other combinations there are better bounds (Section 1.3, Nakano) |
| Section 1.8(4) | sentence on the companion papers | right |
| Provenance, Theorem 1 | Lemmas 9 and 10 come from the first version of the proof of Theorem 4; that the two proofs fit together was checked by a second agent only in this audit | right (3.7) |
| Provenance, Theorems 3 to 5 | the form of Lemma 15 for all distances is added to the list of my remarks | right (R0) |
| Provenance, Theorem 7 | the proof as printed was checked by a second agent only in this audit | right (3.8) |
| Provenance, Proposition 6 | a separate paragraph: audited, not reconstructed | right |

### 4.3 The version of 15:57 UTC: credit to Liu and Wang

Between 15:45 and 15:57 UTC only Section 1.7 and the bibliography changed (`o_version3.txt`). The abstract, the theorems, the proofs, Sections 1.8 and 1.9 and the Provenance are identical. The writer lists the changes in `NOTE.md` (15:58 UTC) as not seen by the referee. I have now read all of them and compared them with the published version of the paper of Liu and Wang, Comm. Math. Phys. 405 (2024), 272 (file at par.nsf.gov, number 10580475, with the page numbers of the journal). All are right.

| Place | New text | Check at the source |
|---|---|---|
| Section 1.7, first paragraph | for [LW24] the published version is used; the arXiv version treats only d = 1 | right. On arXiv there is only version 1 of January 2022, without a section on arbitrary dimension. The published version has Section 7 |
| "Small divisors", Theorem 3.5 | \|n.omega\| >= 2 delta^(1/8) and \|n.omega+E\| >= 2 delta^(1/8) apart from the trivial zeros, for \|n\| and centres up to about e^(\|log delta\|^(3/4)), for all small delta at once, with probability at least 1-epsilon | right. It is (71), (72) there. The bound for \|n.omega\| alone is the case in which the further eigenvalue is one of the omega_k. "About" is needed, because label and centre of an eigenfunction can differ by a small multiple of the label, see (68) |
| "Small divisors", last sentences on Liu and Wang | Theorems 2.5, 2.6 and 3.5 are stated for d = 1; the proof uses only localization, Wegner and Minami, and works in every dimension | right. Section 7 there assumes A1 (localization with a polynomial factor in the centre), A2 (Wegner), A3 (Minami) and says that the proof of Theorem 1.1 only uses these. The lower bounds are not stated again there, and the paper does not say that they are |
| "Solutions for all times", [LW24] | any eigenfunctions with centres near b given sites; probability at least 1-epsilon; most amplitudes; d = 1 at arbitrary disorder, every d at high disorder; V fixed, the amplitudes are the parameters | right: Theorem 1.1, Theorem 7.1, Remark 16. The old text ("for d = 1, at fixed hopping") was right for the arXiv version only |
| "Solutions for all times", [GSW23], [GSW26] | the same for small eps and small coupling, and for hopping terms that decrease exponentially at infinity; the text says how little of the two papers was read | agrees with the two abstracts; I did not read more either |
| "New" | "(Bounds for these combinations were known for special tuples of eigenvalues, see [LW24] and [CS08] above.)" | right, and better than before |
| Bibliography | new item [GSW23]; remark on the arXiv version at [LW24] | data right (Crossref) |

**Form of this version.** It compiles without warnings (35 pages). The PDF of 15:57 UTC has the same text as my own compilation. I looked at all its pages: no broken formula, nothing in the margins. All 121 labels have the same numbers in all versions. All 37 items of the bibliography are cited, and no citation is undefined.

**Optional suggestion O1 (I do not ask for it).** Wang and Zhang say why they need small hopping, and this is a good motivation for the present paper. Place: Section 1.7, "Long-time localization at small hopping".

Old:
```
and Cong, Shi and Wu \cite{CSW24} for all $d$.
```
New:
```
and Cong, Shi and Wu \cite{CSW24} for all $d$. Wang and Zhang explain why they need small hopping: in the basis of the eigenfunctions they ``would have needed precise information on how the eigenfunctions vary as the potential varies. To our knowledge, this does not seem to be available in the existing literature'' \cite[Section~1]{WZ09}.
```

**Optional suggestion O2.** X. Yuan's survey states in Corollary 1, without a separate proof, that there are many quasi-periodic solutions if -Delta+v has pure point spectrum and the nonlinear term has short range. It is older than [LW24] and could be named in "Solutions for all times", after the words "the first two pages of the second one": ``Yuan \cite[Corollary~1]{Yu14} states, without a separate proof, that there are many quasi-periodic solutions if $-\Delta+v$ has pure point spectrum and the non-linear term has short range.`` Data: X. Yuan, "KAM theorems and open problems for infinite-dimensional Hamiltonian with short range", Sci. China Math. 57 (2014), no. 7, 1479-1486, arXiv:1212.4559. (The companion papers and the sheet cite this survey only as arXiv:1212.4559.)

### 4.4 Addition to the credit: Chulaevsky, Klein and Nguyen

I searched the literature again from 16:05 to 16:20 UTC and found three papers that the version of 15:57 UTC does not name. I read all three at the places cited.

| Source | What is proved | Relation to this paper |
|---|---|---|
| V. Chulaevsky, "Non-local Minami-type estimates for a class of quasi-periodic media", arXiv:2211.14535 (2022, preprint), Theorem 2 | The probability that the eigenvalues with N given centres lie in arbitrary given intervals I_1, …, I_N is at most e^(cN log^2 D) prod \|I_k\|, D the diameter of the set of centres. The potentials are deterministic and contain countably many independent parameters; the hopping is small | A bounded joint density gives lower bounds for all linear forms in that model. But the proof uses that every eigenfunction is concentrated near one site, uniformly (Theorem 1 there). Then the map from N parameters to the N eigenvalues has a derivative close to the identity. For independent, identically distributed V_x with a density this uniform localization fails almost surely (two neighbouring sites with almost equal values are enough). So Theorems 3 to 5 do not follow |
| V. Chulaevsky, "On resonances in disordered multi-particle systems", C. R. Math. Acad. Sci. Paris 350 (2012), 81-85, Theorem 2.1 (in arXiv:1005.3387v4: Theorem 1, for more laws) | The probability that the spectra in two boxes for N particles are close to each other, for Gaussian and some other laws, if no permutation brings the two centres close to each other | Without interaction these are the numbers E_1+…+E_N-E_(N+1)-…-E_(2N) for eigenvalues in 2N boxes. The proof shifts V in a region where one group has more boxes than the other. This is the argument "Which linear forms are easy" of Section 1.3, used on a part of the lattice |
| A. Klein, S. T. Nguyen, "The bootstrap multiscale analysis for the multi-particle Anderson model", J. Stat. Phys. 151 (2013), 938-973, Corollary 2.4 | The same for bounded densities, if one of the 2n boxes is disjoint from all boxes of the other group: probability at most 2n rho eta L^(2nd) for boxes of side L | as before |

For independent V_x none of these results covers eigenvalues whose centres are all close to each other. So "New, as far as we know" stays right for Theorems 3 to 5. The text before the parenthesis in "New" need not be changed.

I recommended the following additions; they are entered in the final version (Section 4.5). I tested them with `p_credit.py`: every old wording occurs exactly once in `424d00b2`; the result compiles without warnings; all items of the bibliography are cited; all 121 labels keep their numbers; the paper has **36 pages** instead of 35.

At 16:30 UTC I read the cited places in the three papers once more. F13, F14 and S5 are right, except for the words "that are not all close to each other" in S5 and in the first sentence of F14. I did not see then that they are not exact; the writer found it (Section 4.5). ("Theorem 1" in F14 is the numbering of the arXiv version, as Section 1.7 announces.) In S6 I changed one phrase of my own: "for a weaker condition on the boxes" was not exact, because Chulaevsky's condition is not weaker for boxes that are disjoint but near each other; it is now "for other positions of the boxes". F15 was new and optional. It has nothing to do with the credit: since 16:22 UTC a third companion paper is in `papers/` (`p218-almost-periodic-solutions-positive-density.tex`), and it still has open marks for its audit.

**F13 (recommended).** Section 1.7, end of "Profiles of eigenfunctions" (line 310). Chulaevsky (2022) has the only bound that I know for the joint law of m eigenvalues in arbitrary intervals, for certain deterministic potentials. He calls it a "non-local Minami-type estimate", so readers may think of it. The text should say why it does not cover independent potentials.

Old:
```
and for $d=1$ near two fixed energies, outside an event of small probability; see also \cite[Lemma~2.10]{Kl11}.
```
New:
```
and for $d=1$ near two fixed energies, outside an event of small probability; see also \cite[Lemma~2.10]{Kl11}. For certain deterministic potentials that contain countably many independent random parameters, and for small $\eps>0$, Chulaevsky \cite[Theorem~2]{Ch22} bounds the probability that the eigenvalues with $m$ given centres $x_1,\dots,x_m$ lie in given intervals $I_1,\dots,I_m$ by $C(x_1,\dots,x_m)\prod_j|I_j|$. For these potentials, outside an event of small probability, every eigenfunction is concentrated near one site, uniformly \cite[Theorem~1]{Ch22}. So the matrix of the profiles is close to the identity. For independent, identically distributed $V_x$ with a density this uniform localization fails almost surely, because there are neighbouring sites with almost equal values of $V$.
```

**F14 (recommended).** Section 1.7, "Small divisors", after the sentence on two particles (line 318). The bound of Chulaevsky and Suhov for two particles was extended to n particles. So bounds for some combinations of 2n eigenvalues were known for every n.

Old:
```
Without interaction this concerns the numbers $E_1+E_2-E_3-E_4$ for eigenvalues $E_j$ of $H_{\Lam_j}$ in boxes $\Lam_j$ that are not all close to each other.
```
New:
```
Without interaction this concerns the numbers $E_1+E_2-E_3-E_4$ for eigenvalues $E_j$ of $H_{\Lam_j}$ in boxes $\Lam_j$ that are not all close to each other. For $n$ particles, that is, for the numbers $E_1+\dots+E_n-E_{n+1}-\dots-E_{2n}$, such bounds are proved by Klein and Nguyen \cite[Corollary~2.4]{KN13}, if one of the $2n$ boxes is disjoint from all the $n$ boxes of the other group, and by Chulaevsky \cite[Theorem~1]{Ch12}, for Gaussian and some other laws, if no permutation brings the centres of the two groups of boxes close to each other. Tuples of eigenvalues whose centres are all close to each other are not covered there.
```

**F13, F14 (recommended).** Section 1.7, "New" (line 338). The parenthesis should name all of these papers.

Old:
```
(Bounds for these combinations were known for special tuples of eigenvalues, see \cite{LW24} and \cite{CS08} above.)
```
New:
```
(Bounds for these combinations were known for special tuples of eigenvalues, see \cite{LW24,CS08,KN13,Ch12} above, and they follow from \cite[Theorem~2]{Ch22} for certain deterministic potentials.)
```

**F13, F14 (recommended).** bibliography, before [CLZZ26] (line 1222). New items. Data compared with Crossref and arXiv.

Old:
```
\bibitem[CLZZ26]{CLZZ26}
```
New:
```
\bibitem[Ch12]{Ch12} V.~Chulaevsky, \emph{On resonances in disordered multi-particle systems}, C. R. Math. Acad. Sci. Paris \textbf{350} (2012), no.~1--2, 81--85; longer version: arXiv:1005.3387.

\bibitem[Ch22]{Ch22} V.~Chulaevsky, \emph{Non-local Minami-type estimates for a class of quasi-periodic media}, arXiv:2211.14535, 2022. Preprint, not refereed.

\bibitem[CLZZ26]{CLZZ26}
```

**F14 (recommended).** bibliography, before [LW24] (line 1268). New item. Data compared with Crossref and arXiv.

Old:
```
\bibitem[LW24]{LW24}
```
New:
```
\bibitem[KN13]{KN13} A.~Klein and S.~T.~Nguyen, \emph{The bootstrap multiscale analysis for the multi-particle Anderson model}, J. Stat. Phys. \textbf{151} (2013), no.~5, 938--973; arXiv:1212.5638.

\bibitem[LW24]{LW24}
```

**F15 (optional).** Section 1.1, paragraph after the quotation (line 85). A third companion paper (positive density of excited modes) is in papers/ since 16:22 UTC. If it is released, "Two companion papers" is not right any more. The new wording is right with and without the third paper.

Old:
```
Two companion papers treat the question itself. The first one \cite{CP1} is about small $|\eps|$ and takes values of the potential as parameters; it uses localization, but no arithmetic property of the eigenvalues of $H$. The second one \cite{CP2} takes the amplitudes as parameters, and it uses Theorem~\ref{thm:infinite}(iii) and Proposition~\ref{prop:good}. Both papers are generated by AI and not refereed; what was checked is said in the last section of each of them.
```
New:
```
The question itself is treated in companion papers. One of them \cite{CP1} is about small $|\eps|$ and takes values of the potential as parameters; it uses localization, but no arithmetic property of the eigenvalues of $H$. Another one \cite{CP2} takes the amplitudes as parameters, and it uses Theorem~\ref{thm:infinite}(iii) and Proposition~\ref{prop:good}. These papers are generated by AI and not refereed; what was checked is said in the last section of each of them.
```

In the final version the first sentence of F14, on two particles, has the exact condition (Section 4.5).

**Optional suggestion O3 (16:33 UTC; not necessary; entered in the final version with one more condition, see Section 4.5).** Chulaevsky and Suhov say already in 2009 that their proof for two particles "is automatically extended to the case of a general n" (Math. Phys. Anal. Geom. 12 (2009), 117-139, arXiv:0811.2530, Section 2, before Lemma 2.1). If a further version is made anyway, F14 could say so. Tested: 36 pages, no warnings.

Old (in F14):
```
For $n$ particles, that is, for the numbers $E_1+\dots+E_n-E_{n+1}-\dots-E_{2n}$, such bounds are proved by Klein and Nguyen \cite[Corollary~2.4]{KN13}, if one
```
New:
```
They write in \cite[Section~2]{CS09} that the proof works for $n$ particles too, that is, for the numbers $E_1+\dots+E_n-E_{n+1}-\dots-E_{2n}$. An explicit bound for them is proved by Klein and Nguyen \cite[Corollary~2.4]{KN13}, if one
```
New item of the bibliography, after [CS08]:
```
\bibitem[CS09]{CS09} V.~Chulaevsky and Y.~Suhov, \emph{Multi-particle Anderson localisation: induction on the number of particles}, Math. Phys. Anal. Geom. \textbf{12} (2009), no.~2, 117--139; arXiv:0811.2530.
```

### 4.5 Final version

| File | sha256 |
|---|---|
| `papers/p218-eigenvalues-anderson-model-nonresonance.tex` | `bf9d1e5124c5416f6cd618605ad7676c27f04a588fe1894734fbc2d14bbddd08` |
| `papers/p218-eigenvalues-anderson-model-nonresonance.pdf` (36 pages) | `b4027c8249fedefad68b2c5938563a0ccb622fedba3df02699607de3d195d1ff` |
| `P218/SHEET-TEXT.md` | `81a7425db5c4379642a48e97f1ebd4fbb00a5ec8d8cf6709b0c69e21c840b351` |

**Verdict: VALID, the paper and every theorem in it. Every mathematical sentence of SHEET-TEXT.md is covered.** I compared the source with `424d00b2` and the sheet text with `09812a38` word by word, and I compiled the paper (`q_final.py`).

**Unchanged.** The abstract and Sections 2 to 8 are identical to `424d00b2`. All 77 environments with theorems, lemmas, proofs and formulas are identical, also those in Section 1. All 121 labels have the same numbers. Theorem 5 and Proposition 6 keep their numbers, so the quotation "Theorem 5(iii) and Proposition 6" in the companion paper on amplitudes (`p218-almost-periodic-solutions-random-nls.tex`, `a1f51a8a…`) is right. I read the quoted statement there once more; it is property (P3) for every choice of centres.

**Form.** 36 pages, no warnings, no overfull lines. The PDF in `papers/` has the same text as my compilation. The bibliography has 41 items; all are cited, and no citation is undefined. The source has no comments any more. `SHEET-TEXT.md` names 36 pages.

**New text, and my checks.** F13, F14, F15, S5 and S6 are entered. The writer also made these changes:

| Place | Change | Check |
|---|---|---|
| Section 1.3 | rings {R/2 < \|x\| <= R} with R >= 2l and unions of l-regular sets are l-regular, with a short reason | right. The side in the direction i has floor(R)-floor(R/2) >= floor(R/2) >= l possible values with the sign of x_i, the other sides have 2floor(R)+1 >= l, and every point y of the cube has \|y\| >= \|y_i\| > R/2. Also tested in small cases (`r_rings.py`) |
| after Theorem 4 | L_0 and the constants do not depend on Lam, and Lam need not be connected; example: all rings with R >= 2L_0 | right. In the statement the constants come before Lam. I read Lemmas 12 to 16 and 21, Proposition 22 and the proof of Theorem 4 again with this question. They use cubes of side L_0 inside Lam, paths inside such a cube, the equation at points of such a cube, and the number \|Lam\|. They never use that Lam is connected |
| Section 1.7, two particles | the condition in [CS08, Theorem 2] is now "if one of the boxes Lam_j is far from both boxes with the other sign"; before it was "in boxes that are not all close to each other" | right, and an error is repaired. Hypothesis (1.9) there is min(\|\|u-u'\|\|, \|\|S(u)-u'\|\|) >= 8L. This says exactly that one of the four centres has distance at least 8L from both centres of the other pair. The old words say too much: for boxes near a, b with the sign + and boxes near a, b with the sign - the theorem gives nothing, also if a is far from b. The old words were in the audited version. I had accepted them, and I had used them in S1 and S5. The writer found the error |
| Section 1.7, n particles | O3, with the condition that the two groups of boxes are "separable" [CS09, Definition 1.2] | right. My suggestion did not name this condition |
| Section 1.8(4) | "of these two only [CP2] uses bounds of this kind" | right; it was necessary because of F15 |
| Provenance, first paragraph | "Several of these agents use the same AI model, so common errors are possible." | right, as ordered |
| Bibliography | [Ch12]: the longer arXiv version (1005.3387v4) has another title; new item [CS09] | right (arXiv, Crossref) |
| `SHEET-TEXT.md`, S5 | the exact condition, as in Section 1.7 | right for both cited theorems. For n = 2 see above. For all n it implies the condition of Klein and Nguyen, that one box is disjoint from all boxes of the other group |
| `SHEET-TEXT.md`, S6 | "where rho is the density of the V_x" | right |
| `SHEET-TEXT.md`, (b), item (1) | the published version of Liu and Wang treats every d; Theorem 7.1 is named | right, see Section 4.3 |
| `SHEET-TEXT.md`, head and notes 5 to 7 | pages, state of the checks, S5 and S6 | right, also what they say about this report |

The optional suggestions O1 and O2 (Section 4.3) are not entered. They are not needed.

**Three remarks for the coordinator.** None of them asks for a change of the paper.
1. The numbers of the theorems must not change after this version.
2. The sheet (`problem.tex`, `1540b2bc…` at 16:54 UTC) names 35 pages for this paper; now it has 36.
3. `CONSTRUCTOR5-section11-density-one.md` uses Theorem 4(iii) as its fact (P5) "for every cube or cubic annulus". There the side of the cube must be at least L_0, and a ring {R/2 < |x| <= R} must have R >= 2L_0. The writer says this in `NOTE.md`, and he is right. I did not check the rest of that file.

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
| Credit | Section 1.7 | S1 and S5 were required (S5 because of Section 4.4); the other sentences are right |
| What the theorems do not say; what they leave open | Section 1.8 | right |
| Last paragraph (paper, checks) | Provenance | right, with S2; the number of pages (36) is that of the final version |

- **(b), additions to "Previous results".** I read the places in Liu-Wang, De Roeck-Huveneers-Prosniak, Nakano and Fishman-Krivolapov-Soffer (2008 preprint). The descriptions are right, also the new item (1) of 15:57 UTC, which I compared with the published version of Liu and Wang. I did not read the paper of Cong, Liu, Zhang and Zhao; the text says that only two pages were accessible. S6 below adds the papers of Section 4.4; it is entered.
- **(c), text next to the half disk.** Right. It names the localized regime, the hypotheses, the missing reconstruction, and that almost-periodic solutions stay open.
- **(d), sentences that should not be used.** I agree with all of them.
- **(e), replacement texts.** Not to be used before a companion paper has passed its checks. "for small |eps|" agrees with the abstracts of both companion papers. I did not audit these papers.
- **Compilation.** With S1 to S4 the texts (a) and (b) compile in a scratch copy of the sheet: 5 pages, no overfull lines, no warnings. The texts (a) and (b) of the final version compile in a copy of the sheet of 16:06 UTC in the same way (6 pages).
- **Version `8ad76692` (15:45 UTC).** S1 to S4 are entered word for word. Otherwise only the notes for the coordinator in the head and in Section 0 changed (what was audited; the state of the companion papers; the joint text). What they say about this audit is right.
- **Version `09812a38` (15:57 UTC).** New are item (1) in (b) and note 6 in Section 0. Both are right. The sentence of S4 is still there.
- **Final version `81a7425d` (16:43 UTC).** S5 and S6 are entered, each with one good change by the writer, and item (1) in (b) is more precise. Section 4.5 has the details. All is right.
- **Joint text and the sheet itself (not in my order).** At 16:06 UTC the coordinator entered the joint text (`SHEET-TEXT-5-without-D.md`, 15:52 UTC) and the list (b) in the sheet (`problem.tex`, sha256 `1540b2bc…`). I read all its sentences about this paper: Theorem 2(a), (b) there, the paragraph on long times, the sentence on credit for the eigenvalues, the state of the checks. They are covered by Corollary 2(i), (ii), Theorem 3(i), Theorem 7(ii) with Proposition 6, and Section 2 above. S1, S2 and S4 are in it. S5 is not needed there, because that text refers to the list of previous results. S6 is useful there; its old wording occurs in the sheet exactly once (7 pages instead of 6, no overfull lines). At 16:54 UTC the sheet was unchanged. It still names 35 pages for this paper; the right number is now 36. The older item (1) on Liu and Wang in the sheet is right too; the new item in `SHEET-TEXT.md` is more precise and can replace it.

**First group (entered at 15:45 UTC):**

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

**Second group (credit; entered at 16:43 UTC with the two changes named below the list; tested with `p_credit.py`, strings of the version `09812a38`):**

**S5 (required).** (a), last sentence of "Credit and what was known" (line 50). The sentence says that no other earlier proof was found. This is no longer true: the bound of Klein and Nguyen for n particles is an earlier proof for some combinations of 2n eigenvalues.

Old:
```
Apart from the special tuples of Liu and Wang, and from a bound of V.~Chulaevsky and Y.~Suhov (Comm. Math. Phys. 283 (2008) 479--489, Theorem~2) that covers \(E_1+E_2-E_3-E_4\) for eigenvalues of finite boxes that are not all close to each other, we found no earlier proof of such bounds for linear combinations of three or more eigenvalues with \(\sum_jk_j=0\).
```
New:
```
For independent \(V_x\) and linear combinations of three or more eigenvalues with \(\sum_jk_j=0\) we found earlier proofs of such bounds only for special tuples of eigenvalues: those of Liu and Wang, and bounds for systems of \(n\) particles, which cover \(E_1+\dots+E_n-E_{n+1}-\dots-E_{2n}\) for eigenvalues of finite boxes that are not all close to each other (V.~Chulaevsky and Y.~Suhov, Comm. Math. Phys. 283 (2008) 479--489, Theorem~2, for \(n=2\); A.~Klein and S.~T.~Nguyen, J. Stat. Phys. 151 (2013) 938--973, Corollary~2.4, for all \(n\)).
```

**S6 (recommended).** (b), first new item, at its end (line 62). The same credit in the list of previous results. The words before (1) stay right.

Old:
```
in the localized regime, eigenvalues with centres in a cube of side \(L\) have distances of at least about \(L^{-2d}\) (for a sequence of scales \(L\), up to a slowly varying factor).
```
New:
```
in the localized regime, eigenvalues with centres in a cube of side \(L\) have distances of at least about \(L^{-2d}\) (for a sequence of scales \(L\), up to a slowly varying factor). (4)~Systems of \(n\) particles without interaction: A.~Klein, S.~T.~Nguyen, "The bootstrap multiscale analysis for the multi-particle Anderson model", J. Stat. Phys. 151 (2013), 938--973, arXiv:1212.5638, Corollary 2.4, bound the probability that \(|E_1+\dots+E_n-E_{n+1}-\dots-E_{2n}|\le\eta\) for some eigenvalues \(E_j\) of \(H\) in boxes \(\Lambda_j\) of side at most \(L\) by \(2n\|\rho\|_\infty\eta L^{2nd}\), if one of the boxes is disjoint from all the boxes with the other sign. For \(n=2\) see already V.~Chulaevsky, Y.~Suhov, Comm. Math. Phys. 283 (2008), 479--489, arXiv:0708.2056, Theorem 2, and for other positions of the boxes, but only for Gaussian and some other laws, V.~Chulaevsky, C. R. Math. Acad. Sci. Paris 350 (2012), 81--85, arXiv:1005.3387. (5)~V.~Chulaevsky, "Non-local Minami-type estimates for a class of quasi-periodic media", arXiv:2211.14535 (2022, not refereed), Theorem 2: for certain deterministic potentials with countably many random parameters and small \(\varepsilon\), the probability that the eigenvalues with \(N\) given centres lie in given intervals \(I_1,\dots,I_N\) is at most \(C\prod_j|I_j|\), where \(C\) depends on the centres.
```

The two changes in the final version: in S5 the words "that are not all close to each other" are replaced by the exact condition ", if one of the boxes is far from all the boxes with the other sign"; in S6 the words "where \(\rho\) is the density of the \(V_x\)" are added. Both are right (Section 4.5).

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
- **Use in the second companion paper.** Its "Theorem A", quoted as Theorem 5(iii) and Proposition 6 of this paper, is exactly property (P3) for all choices of centres. The quotation is right (versions of 14:49 and 16:37 UTC).
- **PDF.** The PDF files of 14:41, 15:45, 15:57 and 16:43 UTC have the same text as my own compilations of the sources. No undefined references, no overfull lines, no e-mail address, no affiliation.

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

**Does anything claim more than was checked?** Before the fixes: the abstract, item (2) (F1); the comparison with Aizenman and Warzel (F3); the Provenance (F5, F7 to F9). The other sentences of the abstract and of the introduction agree with the theorems. "New, as far as we know" is careful enough. For independent V_x I know no earlier proof of Theorem 1(b), (c) for m >= 2, or of Theorems 3 to 5 for the combinations that are named at the end of Section 1.3, except for special tuples (Section 4.4).

**Quotations and descriptions that I compared with the source** (arXiv version or publisher's version):

| Source | Places | Result |
|---|---|---|
| Bourgain-Wang | remark on KAM, "In order to construct …", (1.17) | right; "[Minami]" stands for their "[Mi]" |
| Aizenman-Warzel | Sections 1 and 2, Definition 3.1, Theorem 3.1, Lemma 3.2, "One may wonder …" | quotation right; F3 |
| Minami, in the form of Combes-Germinet-Klein | Theorem 2.3 | right for nested intervals; F11 |
| De Roeck-Huveneers-Prosniak | Theorem 5 with its proof, Section 1.4 "relies crucially" | right, also that the proof works in every dimension (I read the whole proof). The exponent 1/(2m(m+1)) is that of arXiv version 2, which corrects version 1 |
| Liu-Wang, published version | Theorems 1.1, 2.5, 2.6, 3.5, 7.1, Section 7, Remark 16 | F4; the new text is right (Section 4.3) |
| Nakano | Theorem 1.2 | right |
| Fishman-Krivolapov-Soffer 2009, 2012, preprint 2008 | Section 5, "only partly rigorous"; Section 5.1(iv), (66); the whole preprint | right, also the reasons why the proof of the preprint is incomplete |
| Klopp | Lemmas 2.4, 2.10 | right |
| Chulaevsky-Suhov 2008, Kirsch | Theorem 2; Section 3 | right; for the exact condition in the first one see Section 4.5 |
| Chulaevsky-Suhov 2009 | Definition 1.2, Section 2 before Lemma 2.1 | right |
| Chulaevsky 2012 and 2022, Klein-Nguyen | places named in Section 4.4 | right (F13, F14) |
| Mi-Sun-Wang-Zhao | Sections 1.1, 1.3, Theorem 1.1 | right. Its introduction also agrees with what the paper says about [WZ09], [CSZ21], [CSW24], [FKS08], [DHP25] and [CSZZ27] |
| Wang-Zhang, Cong-Shi-Zhang, Hu-Sun | introductions and main theorems | right |
| Yuan, arXiv:1212.4559 | Theorem 1 | agrees with the sentence on [FSW86] |
| Simon; Naboko-Nichols-Stolz | Theorem 1; Theorems 1 to 3 | F2 |
| Stolz, Damanik, Kirsch-Metzger, Klein-Molchanov, Abdul-Rahman-Stolz, Guerrero Alvarez-Lindblad | places cited in the paper | right |
| Bambusi-Grebert, Bernier-Grebert, Dong-Jian-Yuan | Theorem 3.17, Proposition 1.12, Theorem 3.3 | right |
| [FKS08], [BFG88], [GSW23], [GSW26], [CLZZ26] | abstracts only | agree with the text |

**Related results that the paper does not name, and need not name.** Independence of the local statistics near two different energies: Shirley (d = 1), Hislop-Krishna-Shirley (J. Spectr. Theory 11 (2021), for |E-E'| > 4d), Krishna (arXiv:2405.16389, preprint). They concern pairs of eigenvalues near fixed energies, like the results of Klopp, which the paper cites. I read only the abstracts, and of the last one also the theorems. I checked none of the proofs.

**Bibliography.** For all entries with a journal or an arXiv number, I compared title, authors, journal, volume, first page and year with Crossref or arXiv (`j_bibliography.py`). All agree. The same holds for all new items of the later versions.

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
| `n_newversion.py` | the versions of 15:45 UTC against the audited ones: all 16 fixes entered; list of the further changes | right |
| `o_version3.py` | the versions of 15:57 UTC against those of 15:45 UTC: in the paper only Section 1.7 and the bibliography differ | right |
| `p_credit.py` | F13, F14, F15, S5, S6: old wordings occur once, no citation undefined | right |
| `q_final.py` | the final versions against those of 15:57 UTC with F13 to F15, S5, S6: all differences; compilation; numbers of all labels; bibliography; PDF; companion papers | right |
| `r_rings.py` | Section 1.3: 339 rings with R >= 2l are l-regular; Section 4.5: the condition for two particles, 60000 random cases | right |
| `i_fixes.py`, `j_bibliography.py`, `build_report.py` | wording of the fixes; bibliography; this file | – |

## 11. Not checked

- **No independent reconstruction** of Theorems 3, 4 and 5 or of (P3), by me or by anyone else. None is planned. For R0, R1, R2 and R5 I am not independent.
- **Companion papers.** I did not audit `p218-almost-periodic-solutions-small-hopping.tex` and `p218-almost-periodic-solutions-random-nls.tex`. I compared only their titles, their abstracts and the places where they cite this paper. The numbering must stay as it is, because the second one cites Theorem 5(iii) and Proposition 6. Of the third one (`p218-almost-periodic-solutions-positive-density.tex`) I read only the place where it names this paper; it quotes no theorem number.
- **Sources that I did not read:** Fröhlich-Spencer-Wayne 1986 (only through Yuan's survey and [CLZZ26]); Cong-Sun-Zhang-Zhao 2027 and Cong-Shi-Wu 2024 (only through other papers). **Only the abstract:** Fishman-Krivolapov-Soffer 2008 (J. Stat. Phys.); Benettin-Fröhlich-Giorgilli 1988 (read by the auditor of part 3); Geng-Sun-Wang 2023 and 2026 and Cong-Liu-Zhang-Zhao 2026 (the paper itself says that only the abstract or two pages of these three were read).
- **Textbook theorems** were not looked up: Fatou, F. and M. Riesz, Kronecker, Khinchin-Groshev, area formula, Cauchy-Binet, Hadamard, measurability of projections.
- **Constants** were not computed. L_0 is very large. The theorems say nothing about small boxes.
- **No formal verification, and no check by a person.**
- **Novelty** rests on web searches (`AUDIT.md`, `AUDIT2.md`, and again today at 16:05 to 16:20 UTC). The last search found the papers of Section 4.4, which the earlier ones had missed. So other sources may be missing too.

## 12. History

- 14:35 UTC: copies of the first versions (paper `b987baf5…`, 34 pages; sheet text `cbb83723…`). They differ from the audited versions only in one sentence of Section 1.1, in the titles of the two companion papers and in the Provenance.
- 15:15 UTC: the writer's list of eight places arrived. I read Sections 2 to 8 of the version `841bbe76` three times more, with this list.
- 15:35 UTC: first complete version of this file. Then I read four sources again (Klein-Molchanov, Aizenman-Warzel, Naboko-Nichols-Stolz, Section 2 of Liu-Wang) and looked up the fixes of the earlier audits one by one.
- 15:45 UTC: new versions of the paper and of the sheet text, with all fixes. I compared them with the audited versions (Section 4.2).
- 15:50 UTC: `BLIND6-B.md` and `BLIND8.md` are new in the folder. Both are about the companion papers. So it is still true that Theorems 3, 4 and 5 have no blind reconstruction.
- 15:57 UTC: new versions with the corrected credit to Liu and Wang. I compared them with the versions of 15:45 UTC and with the published paper (Section 4.3).
- 16:02 and 16:10 UTC: new versions of the second companion paper. It still cites Theorem 5(iii) and Proposition 6 with the right numbers, and its title agrees with our bibliography.
- 16:05 to 16:20 UTC: new search of the literature; Section 4.4.
- 16:27 UTC: the coordinator had read this report (state of 16:23 UTC) and accepted F13, F14, S5, S6; so there was no separate message with a first verdict.
- 16:30 UTC: second reading of the sources of F13, F14, S5, S6; one phrase in S6 changed; F15 (optional) added.
- 16:43 UTC: final version of the writer. (A version of 16:37 UTC, `96a799dd…`, was replaced by it.)
- 16:48 to 16:58 UTC: comparison with the versions of 15:57 UTC, compilation, second reading of the proof of Theorem 4 and of Theorem 2 in the paper of Chulaevsky and Suhov (Section 4.5). Then the final verdict was sent to the coordinator.
