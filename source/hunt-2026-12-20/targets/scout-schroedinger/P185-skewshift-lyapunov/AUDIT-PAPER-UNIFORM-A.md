# P185, printed paper "The Lyapunov exponent of the skew-shift Schrödinger operator at small coupling: almost every frequency", version 1: hostile reading

Auditor A, 22 December 2026. This report was written by an AI agent. I had no part in finding the proof. No human has checked the paper or this report. Times are system clock (UTC); the coordinator's clock is about 17 minutes ahead.

- **Object:** `p185-lyapunov-exponent-skew-shift-almost-every-frequency.tex`, version 1, 820 lines, sha256 `2dccc777da236355beb0e8053962cae4a470a9f79b2ff94665a78fa7a418e0a0`; pdf 19 pages, sha256 `aef531ba68b4ce711ef443a5156294b7aab8f722da9dd1d3e5c7d68901837dd2`. My copies: `audit-paper-uniform-A/v1-frozen.tex`, `v1-frozen.pdf`.
- **Compared with:** the working text `CONSTRUCTOR-5-uniform.md` (`6255fc04d7759a2a283855d0be147ed85afc706ae62d42f393a2c724690f4e39`), which I audited in `AUDIT-7-uniform.md`; [D] = `audit-bulk/CONSTRUCTOR-4-bulk_frozen.md` (`799255cb…`); the bulk paper [LB], version 2 (`e64cec7e24744b0e027c592de6e7ae163a64aaa87ef1240bf70219c320b98423`); the edges paper [LE] (`papers/p185-lyapunov-exponent-skew-shift-edges.tex`, `1f37ae45…`).
- **Not read:** the reports of the second auditor (`AUDIT-8-uniform-second.md`, `PAPER-V1-CHECK.md`, `audit-uniform-2/`). At 21:08 the author's working copy already had another hash (`3c299914…`). Sections 0 to 7 were written before I read any later version, and they are about version 1 only. Section 9 was added afterwards; for it I read the final version and the author's `CHANGES.md`, which quotes the second auditor, but not his reports.
- **My part in the project:** I am one of the two auditors of [D], and the formula for \(|f|\) and a version with explicit constants in [LB] come from me. The new paper does not use them. It only says that [LB, Sections 4 and 5] has a sharper argument.

## 0. Verdict

**VALID WITH MINOR FIXES.** (For the final version `11d84809…` see Section 9: **VALID**, three credit sentences should be changed.) All theorems, lemmas and proofs of version 1 are right as printed. One remark outside of the proofs is false; I overlooked it at first (Section 9.1). I found no gap and no error in Theorem 1, Corollary 2, Lemmas 3 to 6, 8 to 15, 17 to 19 and Propositions 7 and 16. The fixes concern one half-sentence of the abstract, two sentences on computations, one credit, one word in Section 7.2 and one sentence of the Provenance.

| Place | Compared with | Verdict |
|---|---|---|
| 1. Proposition 16 (Section 7.1) and its use in 7.2 | [D] Lemmas 3, 4, Section 5 | **VALID**, proof complete, no other property of \(\alpha\) is used |
| 2. Lemma 4 and (3.1) | Section 1, (A.2) | **VALID** |
| 3. Lemma 17 | Lemma 5.1, density part of 5.4 | **VALID**, for every \(K_0\) on one set of full measure |
| 4. Lemma 19 | Lemma 5.3 | **VALID** |
| Lemmas 3, 5, 6, Prop. 7, Lemmas 8 to 15, 18, Theorem 1, Corollary 2 | Fact 1.1, Parts A, B, C, Section 5 | **VALID**, same content as the audited text; F1 to F5 are entered correctly |
| Abstract | | one statement is stronger than what is proved (R1) |
| Introduction | | true, all limits are said; one credit goes beyond what was read (R4) |
| Section 11 (computations) | tables E.1 to E.7 and the output files | numbers right, but results that do not fit were left out twice (R2, R3) |
| Numbers cited from [LB] and [LE] | version 2 of [LB]; [LE] | all right; one dependence is missing in the Provenance (R5) |

**The three most serious issues** (none touches the validity):

1. *Abstract (R1).* It says that the couplings belong to "those convergents of \(\alpha\) after which the next partial quotient is at least \(1/\eta_0\)". The proof also needs \(\frac{p_k}{q_k}\in\mathcal C_{14}\). So the result is proved for some of these convergents, not for all of them.
2. *Section 11 (R2, R3).* The maxima of the error of the cell matrix are given "without growth in \(q\)", but three more fractions were computed, with maxima up to 15.1, and are not mentioned. For the one exceptional value of \(L\) only the comparison with \(q=1\) is given, which fits; the comparison with \(\frac8{13}\), which does not fit, is left out.
3. *Scope.* Not an error, the paper says it: the couplings are special, \(\eta_0\) is not computed, the excluded energies depend on \(k\), and there is nothing at \(E=0\), near \(\pm2\), for the golden mean and on localization.

## 1. Claim as stated

**Theorem 1.** There are absolute constants \(A_0,C_0\). For \(M\ge1\), \(0<\rho\le\frac14\), \(A_1\ge A_0\), \(0<c_0<1\) there is an \(\eta_0>0\), independent of \(q\), such that for \(\frac pq\in\mathcal C_M\), \(0<q^2|\alpha-\frac pq|\le\eta_0\), \(\lambda=A(q|\alpha-\frac pq|)^{1/2}\), \(A_0\le A\le A_1\), \(E=2\cos\kappa\), \(\sin\kappa\ge c_0\), \(\|\frac{2q\kappa}\pi\|\ge\rho\): \(|L/L_*-1|\le C_0\frac{\log A}A\).

**Corollary 2.** For almost every \(\alpha\) and every \(\mu\in(0,\frac12)\) there are intervals \(J_k=[\lambda_k,\lambda_k/\mu]\), \(\lambda_k\to0\), and finite unions of intervals \(\mathcal X^{(k)}\) of total length at most \(\mu\) with \((1-\mu)L_*\le L\le(1+\mu)L_*\) on \([-2,2]\setminus\mathcal X^{(k)}\) for \(\lambda\in J_k\); these energies carry at least the part \(1-\mu\) of the density of states; no absolutely continuous spectrum there for almost every \((x,y)\); \(\bigcup J_k\) has positive lower logarithmic density at 0.

These are Theorem U and Corollary V of the audited text, with the same quantifiers and the same dependence of the constants.

## 2. Does it answer the question of the sheet?

No, and the paper says so (Section 1.5). The sheet asks for every irrational \(\alpha\), every \(\lambda>0\) and every \(E\), and for localization. The paper is partial progress: almost every \(\alpha\), special small couplings, most energies.

## 3. Step-by-step check

I derived every formula again by hand. "OK" means: right as printed.

### 3.1 Proposition 16 (new text)

1. *Hypotheses.* OK. (7.1) and (i), (ii) are what Section 7.2 gives. The error \(\frac1{100}\) is absolute, and \(s_0,C\) do not depend on \(\alpha,\lambda,\kappa,\ell,T\).
2. *Decomposition and (7.2).* OK. With the phases \(\chi_i\) in the entries, \(a_1a_2-b_1b_2=1=a_3a_4-b_3b_4\), and this is what the second components in (7.2) need.
3. *(7.3).* OK. \(z_K^++z_K^-\equiv2z_K+\chi'\) gives the factor \(e^{2iz}\); \(|\kappa_1|=|b/a|^2=1-|a|^{-2}\) because \(|a|^2-|b|^2=1\).
4. *Step 1, good height.* OK. \(\operatorname{Im}\zeta=-s'\sin(\Gamma+\phi_0)\sinh\tau\); at \(z_b\) the second term of \(h\) is at most \(e^{-3/4}=0.473\), so \(|h(z_b)|\ge\frac12\). Jensen with the radii 13 and 6.4 gives \(N\le Cs\). Half of the radius, 3.2, is larger than \(\sqrt{\pi^2+1/64}=3.144\), so the small disc contains the rectangle. Harnack's constant is 3. A Blaschke factor is at least \(|z-z_j|/(2R)\). The excluded heights have measure at most \(\frac N{8(N+1)}<\frac18\). The constant \(C_2\) is absolute, and \(\tau\) does not depend on \(K,x,y\), because \(f\) does not.
5. *Step 2, cone and growth.* OK. \(|v_2/a_1|\le10|G|/|a|^2\); both error terms are at most \(e^{Cs}|a|^{-2}|G|\), and this is at most \(e^{-s^2/8}|f||G|\) for \(s\ge s_0\). \(|\mathbf e|\le\sqrt{1+e}=1.93\). The bound 0.6 holds for \(s\ge4.5\), so for large \(s_0\) (O4). \(0.6/1.93=0.31\), so 0.29 is right for large \(s_0\), and after the error \(\frac1{100}\) one has at least \(0.27/1.01>\frac1{10}\) and \(\frac{0.99}{20}\ge\frac1{40}\). The phases \(z_{K-1}^+\) of the next cell are arbitrary in this step, so no relation between neighbouring cells is needed.
6. *Passage to the exponent.* OK. The bound holds for every \((x,y)\) with an \(O(1)\) that is uniform, so it passes to the mean. The start vector \((1,0)^T\) is in the cone.
7. *Step 3.* OK. \(|M_\pm|\le3.1|a|\) for \(\tau\le1\); convexity on \([0,1]\) and the division by \(1-\tau\ge\frac12\) give the error \(Cs\log s\).
8. *Section 7.2.* OK. \(\ell=\frac q\eta\), \(\ell L_*=\frac{s^2}4\), \(s\in[s_2,s_1]\). \(T\) is chosen uniformly for these \(s\), then \(\eta_0\); the two errors are at most \(\frac1{200}\) each. \(\mathcal Z_K\) depends only on \(x\), and its ends have distance at most \(Cq\) from an arithmetic progression, so (i) holds. \(\frac{4C\log s}s\le8C\frac{\log A}A\) for \(s\ge\frac A2\ge3\). The reductions are right: \(1-\frac pq\in\mathcal C_{M+1}\) for both forms of the expansion.

### 3.2 Lemma 4 and (3.1) (new text)

1. OK. \(|h\varepsilon|\le\frac{4\eta}q\le\frac1{16q}\), and \(\Delta\ge\frac1L\ge\frac1{9q}\), so counting \(\|h\frac pq+t\|\le2\Delta\) is enough. This repairs F1 for all \(L\le9q\).
2. OK. Distances \(\ge\frac1{2q_i}\) and an arc of length \(4\Delta\) give at most \(8q_i\Delta+1\) points. If \(4\Delta\ge1\), the bound is trivial. The number of pieces is at most \(\frac L{q_i}+1\le\frac{2L}{q_i}\).
3. OK. For \(i=k\) the total is at most \(34L\Delta\). For \(i<k\) it is at most \(52M\Lambda(L)^2L\Delta\), from \(\frac L{q_i}\le2M(1+j)^2\) and \(1+j\le3\Lambda(L)\).
4. (3.1): OK. \(\#J\le\min(8D,8q+1)\le L=\min(8D,9q)\), \(L\ge D\), \(\Lambda(L)\le\Lambda(D)\), and \(\frac{2^i}D\ge\frac1L\).
5. All applications of (3.1) satisfy its conditions (at most \(8D\) integers, inside \([-4q,4q]\), \(D\le2q\)). OK.

### 3.3 Lemma 17 (new text)

1. (8.1): OK, also for \(k=0\).
2. \(\mathcal E_J\): OK. \(\frac{4\pi^2}{6\cdot14}=0.47<\frac12\), so \(\mathsf P(\mathcal E_J)\ge\frac1{8K_0}\) and \(\mathsf m(\mathcal E_J)\ge\frac1{16K_0}\).
3. The shift of the digits is right: with \(a'_i=a_{i+k-J-1}\) one has \(a'_{J+1-j}=a_{k-j}\) and \(a'_{J+2}=a_{k+1}\).
4. The exceptions with \(j>J\): OK. \(\#\{j>J:M(1+j)^2<a_i\}\le\sqrt{a_i}\), and it is 0 for \(a_i\le MJ^2\). The integral is at most \(\frac{C_4}J\) with \(C_4=4.3\).
5. \(J\ge32C_4K_0\) gives the lower density \(\frac1{32K_0}\). \(J\) depends on \(K_0\), and the exceptional null sets are countably many. OK. For \(k>J\ge1\) the convergent is in \((0,1)\), as the definition of \(\mathcal C_M\) needs.
6. Last statement: OK (\(\alpha\) is irrational, so the difference is not 0).

### 3.4 Lemma 19 (new text)

1. Number and length: OK. \(dE\le2\,d\kappa\), and \(2-2\sqrt{1-c_0^2}\le2c_0^2\).
2. \(\kappa_1\): OK. \(\kappa_1\le\arcsin c_0+\frac{\pi\rho}q\le\frac\pi6+\frac\pi4<\frac\pi2\), so \(\sin\kappa_1\ge c_0\). This is where \(c_0\le\frac12\) is used, and it repairs F3.
3. End points: OK. The other excluded intervals lie between \(\kappa_1\) and \(\pi-\kappa_1\), so their end points satisfy \(\sin\kappa\ge c_0\) and \(\|\frac{2q\kappa}\pi\|=\rho\), and Lemma 18 applies there. \(N_\lambda\) is continuous, so open or closed intervals make no difference.
4. Sum: OK. It is even at most \(c_0+3\rho+6C'\eta\).
5. In Corollary 2: \(|\mathcal X^{(k)}|\le0.44\mu\), density of states at most \(0.6\mu\). OK.

### 3.5 The other parts

- Lemma 3, Lemmas 5, 6, Proposition 7 (both cases of the corners, the part \(w_a\), the summation over the scales), Lemma 8: **OK**. Same proofs as Fact 1.1 and Part A.
- Lemma 9 with the exponent \(\frac52\): **OK**; \(\omega\ge0\) and the operator norm are said now (F5b, F5c). Lemmas 10 to 15: **OK**, same as C.1 to C.6; (F3) of Lemma 15 has the corrected form (F5a). The simultaneous shift of \(\alpha\) and \(\frac pq\) (F2) is in Section 2.
- Lemma 18, Theorem 1 and Corollary 2: **OK**. The logarithmic density uses \(q_{k+2}\ge2q_k\) and Lévy's theorem correctly.

## 4. Abstract, introduction, credits, cited numbers

- **Abstract:** every sentence is true except the description of the \(q_k\) (R1). All limits are said: special couplings, \(\eta_0\) not computed, excluded energies depend on \(k\), nothing for the golden mean, at \(E=0\), near \(\pm2\), on localization; AI origin, no human check.
- **Introduction:** true. Section 1.2 ("Limits of Corollary 2") and Section 1.5 say all limits, also the condition \(\mathcal C_{14}\).
- **Credits:** Fiedler, Jurkat and Körner (Theorem 6 gives the bound for single sums): right, I read this theorem for `AUDIT-7`. Cellarosi and Selk: right; version 2 on arXiv is of 22 February 2025. Krüger 2011: right (prime \(p\), \(\alpha\to\frac{2a}p\), coupling small depending on \(p\), intervals of order \(\lambda/\sqrt p\)). Young, Lyons, Gubinelli: right as attribution of the method; I did not open these three papers. Bourgain 2002: the notes of the project on the two pages that were read (`AUDIT-2-edges.md`, Section 6) contain Theorem 2 but nothing about the upper edge, and the two papers of Han, Lemm and Schlag also describe this theorem without the edge (R4). [LB] has the same sentence in its Section 1.5.
- **Numbers of [LB], version 2:** Theorem 1, Corollary 2(c), Theorem 3 with \(\lambda^2\log^{15}\frac1\lambda\), Lemma 4 (convexity), Lemma 5 (cell), Lemma 6 (Landau–Zener), (2.3), (2.6), (3.3), (3.4), Sections 1.5, 2.1, 2.4, 4, 5: all right. The statement that the min-max argument needs \(q\sqrt\lambda\to0\) is right ([LB], proof of Corollary 2). The author is changing [LB] now (new reference to this paper), and the repository still has version 1 of [LB] (`4ceac902…`). So compare the numbers once more with the final build of [LB], and publish both together.
- **[LE]:** both statements in Section 1.4 and the title agree with Corollary 1 of [LE].

## 5. Computations

One core, programs and outputs in `audit-paper-uniform-A/`. They are tests, not a part of the proof.

| Program | Test | Result |
|---|---|---|
| `t1_count.py` | Lemma 4 and (3.1) as printed, 24000 random cases, \(M\in\{1,2,5,14\}\), \(q\le6000\), \(L\) up to \(9q\), \(J\) anywhere in \([-4q,4q]\) | count \(\le9.0\,M\Lambda^2L\Delta\), sum \(\le9.9\,M\Lambda^2\) (worst for \(M=1\), small \(q\)); Lemma 3 and the two bounds in the proof of Lemma 4: no violation |
| `t2_prop16.py` | Proposition 16 with synthetic cells: random \(a,b,F,\chi_i\), adversarial phases, an error matrix of norm \(\frac1{100}\) in each cell | identities to \(10^{-14}\); needed \(C_2\): 1.56 for \(s=2\), 0.38 for \(s=4\), 0.05 for \(s=8\); for \(s\ge4.5\) the cone ratio is at least 0.37 (needed 0.1) and the growth at least 0.15 (needed \(\frac1{40}\)) |
| `t3_excluded.py` | Lemma 19, 20000 random \((q,\rho,c_0)\) | no violation for number, length, \(\kappa_1\), end points and the sum; direct eigenvalue counts for \(q=1,13\) agree (the last case, \(\frac{34}{55}\), was stopped by my time limit) |
| `t4_conv.py` | Lemma 17, four random \(\alpha\) with 24324 digits | (8.1): \(n\mathsf P\in[1,2]\); the digit shift holds for all \(k>6\); density of the good \(k\) for \(K_0=10\): 0.118 to 0.122, for \(K_0=100\): 0.012 to 0.013 |
| `t5_cell_growth.py`, `t5b_small_norm.py` | error of the cell matrix as in Section 11, other seed, 60 choices per fraction for \(\eta=10^{-2}\) | medians 0.98 to 1.40 and 90 % quantiles 3.4 to 4.6 for \(13\le q\le23809\), no trend; single values up to 68. So "no growth in \(q\)" is right for medians and quantiles, and the maximum over 8 choices says little |

In `t3_excluded.py` one of twelve direct counts (\(q=1\), \(\eta=10^{-2}\), \(\rho=0.02\), \(c_0=0.1\)) gives 0.199, more than \(4\rho+c_0=0.18\). This does not contradict Lemma 19, which has the additional term \(C''\eta\); for \(\eta=10^{-3}\) the count is 0.113.

All numbers of Section 11 agree with the author's output files. Two selections have to be corrected (R2, R3). In `test_cell_uniform.py` the case \(q=1\) has \(s=\frac52\), not \(A=5\) (O1).

## 6. Corrections, exact texts

Each OLD text occurs exactly once in version 1 (`fixes_A.py` checks this), and the file with all NEW texts compiles without warnings.

**R1 (line 58, required).**

OLD:

```latex
The couplings are special: they have the size $q_{k+1}^{-1/2}$, where $q_k$ are the denominators of those convergents of $\alpha$ after which the next partial quotient is at least $1/\eta_0$.
```

NEW:

```latex
The couplings are special: they have the size $q_{k+1}^{-1/2}$, where $q_k$ are the denominators of certain convergents of $\alpha$, and the partial quotient after such a convergent is at least $1/\eta_0$.
```

Reason: the proof needs \(\frac{p_k}{q_k}\in\mathcal C_{14}\) too. Section 1.2 says it correctly.

**R2 (line 767, required).**

OLD:

```latex
For $\eta=10^{-2},10^{-3},10^{-4}$ its median is at most $1.67$, $0.35$, $0.148$ and its maximum is at most $10.4$, $1.48$, $0.281$, without growth in $q$.
```

NEW:

```latex
For $\eta=10^{-2},10^{-3},10^{-4}$ its median is at most $1.67$, $0.35$, $0.148$ and its maximum is at most $10.4$, $1.48$, $0.281$. For $\frac{13361}{14652}$, $\frac{10946}{17711}$ and $\frac{876}{23809}$ we took only $\eta=10^{-2},10^{-3}$; the medians are at most $1.93$, $0.39$ and the maxima at most $15.1$, $2.48$. The medians do not grow with $q$. The maxima depend strongly on the choices.
```

Reason: three fractions with larger errors were computed (`uniform/test_cell_uniform.out`) and are not mentioned, and only the medians show no growth.

**R3 (line 769, required).**

OLD:

```latex
In this case $\varrho/\sqrt\eta=2.2$ is small, and for $q=1$ and the same $s,\varrho,\chi'$ we found the same value within the statistical error.
```

NEW:

```latex
In this case $\varrho/\sqrt\eta=2.2$ is small, so the three resonances are not well separated. A longer run gave $\ell L=5.28(9)$ for this case, where the limit formula gives $4.19$. With the same $s,\varrho,\chi'$ and nearly the same $\eta$ we found $5.29(2)$ for $q=1$, $4.43(3)$ for $\frac8{13}$ and $5.47(3)$ for $\frac{89}{144}$.
```

Reason: `uniform/check_outlier.out` has three comparisons with the same \(s,\varrho,\chi'\). Only the one that fits is mentioned. A difference is no contradiction: the limit matrices also depend on two other numbers modulo 1, \(\frac1\eta+\frac{\bar p}q\) and \(\frac{\bar ph}q-\frac\varrho\eta\) (`AUDIT-7`, test 8c), and these were not matched.

**R4 (line 135, required).**

OLD:

```latex
Bourgain \cite{Bo02a} and Wang \cite{Wa26} treat energies near the upper edge of the spectrum for every $\lambda>0$ and sets of frequencies that depend on $\lambda$.
```

NEW:

```latex
For every $\lambda>0$ and a set of frequencies of positive measure that depends on $\lambda$, Bourgain \cite[Theorem~2]{Bo02a} proved that there is some point spectrum, and Wang \cite{Wa26} treats energies near the upper edge of the spectrum.
```

Reason: the two pages that were read say nothing about the upper edge. Section 1.5 of [LB] has the same sentence. (In a search I saw that the audit of [LB], `AUDIT-PAPER-BULK.md`, item R5, asks for a similar change there.)

**R5 (line 772, required).**

OLD:

```latex
The paper depends on Sections~2.1 to 2.4 and Lemma~6 of the companion paper \cite{LB}.
```

NEW:

```latex
The paper depends on Sections~2.1 to 2.4, Lemma~6 and formula (3.4) of the companion paper \cite{LB}.
```

Reason: Section 5.1(d) uses (3.4) of [LB] for the matrix \(\mathcal U_0^T\).

**R6 (line 666, should).**

OLD:

```latex
The second symmetry replaces $\kappa$ by $\pi-\kappa$
```

NEW:

```latex
The symmetry in $E$ replaces $\kappa$ by $\pi-\kappa$
```

Reason: the sentence before names three properties, so "second" is ambiguous.

**O1 (line 767, optional).**

OLD:

```latex
Let $A=5$, $\tau=0.4$ and $0.1\le\varrho\le0.4$.
```

NEW:

```latex
Let $A=5$ (but $s=\frac52$ if $q=1$), $\tau=0.4$ and $0.1\le\varrho\le0.4$.
```

Reason: `test_cell_uniform.py` takes \(A=5\sin\kappa\) for \(q=1\).

**O2 (line 58, optional).**

OLD:

```latex
The number $\eta_0$ is not computed, and it is extremely small. The couplings
```

NEW:

```latex
The number $\eta_0$ is not computed, and our proof gives only an extremely small value. The couplings
```

**O3 (line 113, optional).**

OLD:

```latex
for which $L$ is positive, with the predicted value, on a part of the spectrum
```

NEW:

```latex
for which $L$ is positive, with the predicted value up to a factor between $1-\mu$ and $1+\mu$, on a part of the spectrum
```

**O4 (line 642, optional).**

OLD:

```latex
\ge(1-4e^{-s^2/4})e^{1/2}-1\ge0.6 .
```

NEW:

```latex
\ge(1-4e^{-s^2/4})e^{1/2}-1\ge0.6\qquad\text{for large }s_0.
```

## 7. Text for the Provenance

About my reading of the printed text (one sentence, for version 1):

```latex
An AI agent that had no part in finding the proof, and that had already checked the working text behind this paper in a hostile audit, read version~1 of this paper completely, compared it with that text and checked all formulas again, in full detail for the parts that were written anew (Lemmas~\ref{lem:count}, \ref{lem:conv} and \ref{lem:excluded} and Proposition~\ref{prop:abstract}); it found no gap, and its corrections concern only the abstract, one credit, the wording and Section~\ref{sec:num}.
```

This sentence should stand next to it, because the paper is not fully independent of my earlier work:

```latex
This agent is also one of the auditors of \cite{LB} and found a formula that is used there.
```

If the corrections made after version 1 are not checked by an auditor, the Provenance should not say that "this paper" was checked, only "version 1".

## 8. Not covered

- Any version after `11d84809…` (Section 9).
- The proofs in [LB] and [LE] (audited separately; here I compared only the statements that are cited).
- The papers of Young, Lyons, Gubinelli, Bourgain (2000, 2002), Thouless, Krüger (2010), and the proof of Wang (2026).
- MathSciNet and zbMATH. The paper says that they were not used.
- The sentences of the Provenance on the second auditor and on the coordinator.
- No independent reconstruction. No human has checked anything.

## 9. Added at 21:28: an oversight of mine, and the final version

### 9.1 A false remark in version 1 that I overlooked

Version 1 says after (7.3): "For real phases $f$ can have zeros or be very small." This is false. For real \(z\) the number \(\zeta(z)\) is real, so \(|f(z)|\ge1-|\kappa_1|=|a|^{-2}>0\). In Section 3.1, item 3, I wrote "OK" for this place, and I saw the mistake only when I read the changed text in the author's working copy. The remark is not used in any proof, so the verdict on Proposition 16 does not change. The final version has the right statement: \(f\) has no real zeros, and the value \(|a|^{-2}\) is attained, because \(2z-2\zeta(z)\) changes by \(4\pi\) over a period. (Numerically the minimum is \(|a|^{-2}\) up to \(2\cdot10^{-6}\).)

### 9.2 The final version

Object: tex sha256 `11d8480987b0012250f510c3010eb688984824a0d2ab0e2a38fd152ff83ec0e5` (my copy `working-copy-2121.tex`), pdf `26adfc7cde64d24f643ed25f66ab92d245a291a95ce994af7c14356d418b0371`, 20 pages. I compared it word by word with version 1. There are 21 changed places, and I checked all of them.

- My corrections R1 to R6, O1, O2, O4 are entered (R1 and R3 in other words with the same content); instead of O3 the text says "special, arbitrarily small couplings" and "close to the predicted value", which is as good.
- The only change in a theorem or lemma is "(the null set may depend on $\lambda$)" in Corollary 2. It is right.
- No step of a proof changed. The new words in the proofs (\(C_1\) for \(C_3\) in Lemma 10, "for large \(s_0\)", "for each fixed \(\lambda\)", "For \(q=1\) we get the fraction 0 again") are right.
- The new numbers of Section 11, checked with my own programs and other seeds:

| Printed | My value | Program |
|---|---|---|
| \(\frac L{q\varepsilon}=5.28(9)\) for \(\frac{10946}{17711}\) | 5.272(34) | `t8_exponent.py` |
| 5.29(2) for \(q=1\) | 5.302(2) | same |
| 4.43(3) for \(\frac8{13}\) | 4.467(4) | same |
| 5.47(3) for \(\frac{89}{144}\) | 5.458(7) | same |
| \(\chi_0/2\pi=-0.06,0,0,-0.62\) | \(-0.0592,0,0,-0.6154\) | same |
| difference \(12.4\,\frac\eta q\) for \(s=10\), \(\eta=2\cdot10^{-3}\), \(\frac pq=\frac{25}{32}\), \(\frac{q\kappa}\pi=12.05\) | 12.371(5), 12.371(4) | `t7_dos.py` |

- *"It also depends on the phases \(b_j\), in particular on \(\chi_0\)": right.* I first doubted the words "in particular on \(\chi_0\)", because the limit matrices contain \(\chi_0\) only through \(\chi'\). So I tested it (`t6_phases.py`, `t6b_phases.py`): \(s=4.13\), \(\varrho=0.12\) and \(\chi'\) fixed, \(\frac1\eta\) between 268 and 476, two denominators and three choices of the other phases each. The mean of \(L/L_*\) is 1.14 to 1.27 for \(\chi_0=0\), 0.99 to 1.06 for \(\chi_0=-0.62\cdot2\pi\), 0.98 to 1.07 for \(-0.30\cdot2\pi\), 1.07 to 1.15 for \(-0.80\cdot2\pi\). So at this size of \(\eta\) the value of \(\chi_0\) matters, and it explains the low value for \(\frac8{13}\). This also completes the reason that I gave for R3. For \(\eta\to0\) with fixed \(s,\varrho,\chi'\) this dependence must disappear, by Lemma 15.
- The numbers cited from [LB] agree with the new build `5ec08a5a…` and with the file that is in `papers/` since 21:25 (`584c8000…`; it differs from the build only by one sentence of the Provenance).

### 9.3 Three credit sentences that should still be changed

[LB] was corrected at the same three places after its own audit (`AUDIT-PAPER-BULK.md`, items R2, R3, R4). The two papers appear together and should not contradict each other. None of this concerns a proof. The file with all four new texts compiles without warnings (`fixes_A2.py`, `final-with-N1-N3.tex`, 20 pages).

**N1 (Section 1.1, should).**

OLD:

```latex
It is expected that $L(E)>0$ for all $\lambda>0$, all irrational $\alpha$ and all $E$; see \cite[p.~80]{Bo04}, \cite[p.~114]{Bo05} and \cite[Conjecture~1.1]{HLS}.
```

NEW:

```latex
It is expected that $L(E)>0$ for all $\lambda>0$, all irrational $\alpha$ and all $E$ \cite[Conjecture~1.1]{HLS}; see also \cite[p.~114]{Bo05}, for Diophantine $\alpha$, and \cite[p.~80]{Bo04}, on localization for typical $\alpha$.
```

Reason: only [HLS] says it for all irrational \(\alpha\).

**N2 (Section 1.4, should).**

OLD:

```latex
These papers contain no theorem.
```

NEW:

```latex
As far as we have seen, these papers contain no rigorous proof.
```

Reason: the Provenance says that only the abstract of [Th] was read.

**N3 (Section 1.4, should; two places).**

OLD:

```latex
Kr\"uger has a quantitative version \cite{Kr10}. In \cite{Kr11} he treats
```

NEW:

```latex
Kr\"uger has a quantitative version \cite{Kr10}. If $\alpha$ is also Diophantine, then his exceptional set can be chosen as a finite union of intervals, which are not explicit \cite[Theorem~1.2]{Kr10}. In \cite{Kr11} he treats
```

OLD:

```latex
This is the closest relative of \cite[Theorem~1]{LB} and of Theorem~\ref{thm:main} that we know.
```

NEW:

```latex
For frequencies near fractions $\frac pq\ne0$ this is the closest relative of \cite[Theorem~1]{LB} and of Theorem~\ref{thm:main} that we know.
```

Reason: positivity at every energy outside of finitely many intervals is known for small Diophantine \(\alpha\), by the preprint of 2010. The paper should say it where it names the closest known result. The statement "What is new" stays true, because there the frequency is chosen after \(\lambda\). I take the content of Theorem 1.2 from the new text of [LB]; I did not read the preprint.

### 9.4 Provenance

The sentences on my work in the final version are the texts of Section 7, word for word, and they are true. If N1 to N3 are entered:

OLD:

```latex
its corrections concern only the abstract, one credit, the wording and Section~\ref{sec:num}.
```

NEW:

```latex
its corrections concern only the abstract, some credits, the wording and Section~\ref{sec:num}. It also compared the final version with version~1 and checked all changes.
```

The added sentence is true for `11d84809…` with N1 to N3 and with no other change.

### 9.5 Added after the commit

In the proof of Lemma 18 the remark that the sums over single intervals \(\mathcal H\) have the size \(\log\frac1\eta\) is wrong for the two intervals next to \(m_0\), where the sums are bounded (`t9_drift_sums.py`). The proof uses only that the total is bounded, and this is right. Also, the last sentence on \(\chi_0\) in 9.2 says too much: Lemma 15 shows that this dependence disappears for the matrices of the cells; for the exponent itself it is not proved.

*(Text of the auditor, entered by the coordinator. The paper now says "can have the size".)*
