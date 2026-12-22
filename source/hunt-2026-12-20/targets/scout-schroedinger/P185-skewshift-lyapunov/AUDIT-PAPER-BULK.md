# Audit of the paper "The Lyapunov exponent of the skew-shift Schrödinger operator at small coupling: energies inside (-2,2)" (P185)

22 December 2026. Hostile reading by an AI agent. Audit only. No human has checked this report. All times are UTC (machine clock).

| Text | sha256 | Verdict |
|---|---|---|
| **final version** (tex, 22 pages, written 21:13), copy `audit-paper-bulk/v4/` | `5ec08a5a11ff58454db1c789c1998730f7f9aef2f852d44a8f88f1abc50d60a4` | **VALID, no further fix (Section 10)** |
| its pdf | `afb982bf0bc86e12ebe082f13a3d4417ebaf7371a1f673208267885223244f66` | same text |
| version 2 of the build folder `p185b` (tex, 21 pages, written 20:22), copy `v3/` | `e64cec7e24744b0e027c592de6e7ae163a64aaa87ef1240bf70219c320b98423` | VALID WITH MINOR FIXES (Sections 1 to 9) |
| its pdf | `57f0e9462596a87f4ba4e58fb5fb70646db65bcdc1b1ff57a3fa961aec959f06` | same text |
| version 1 of `p185b` (20:05), copy `v2/` | `35a9d917746b3572d89ea3119724311820954d0c8d299be32b4d8d418da59028` | replaced |
| installed version `papers/p185-lyapunov-exponent-skew-shift-bulk.tex` (19:37), copy `p185-bulk_frozen-1937.tex` | `4ceac902e35f7d4468af36a71e0af6c5c7ea5f891b6bffbf1e4ee56bd7db593c` | replaced; my first answer (20:12) was about this text |

In Sections 1 to 9 line numbers (l.) are those of version 2 (`e64cec7e...`), and the verdicts are about version 2. All fixes that are asked for there are in the final version. The first version of this report (20:12, sha256 `550d8541...`) is replaced by this one. Its texts C1 to C3, L1 to L3 and K1 to K3 are in version 2, correctly.

## 1. Verdict on version 2

**The paper outside of Sections 1.4, 4 and 5: VALID WITH MINOR FIXES. I found no gap and no error in a proof.** All required fixes concern sentences about the expected behavior, about the literature, about Table 1 and about the checks. The paper does not solve the problem of the sheet, and it says so.

| Part of the paper | Verdict |
|---|---|
| Sections 2 and 3 (preparation, one cell) | **VALID** |
| Section 6, Corollary 2 (a), (b), (c), measure of the set G | **VALID** |
| Section 7.1 to 7.4, Theorem 3 | **VALID** |
| Section 7, Remark 15 (intervals of fixed length) | **VALID** |
| Section 7.5, Corollary 16 (density of states, gaps) | **VALID** |
| "Limits of Theorem 3" (l. 123) | **VALID** |
| Section 5, Remark 11 (fixed x) | **VALID** |
| Abstract | VALID WITH MINOR FIXES (R1) |
| Sections 1.1 to 1.3 (question, results) | VALID WITH MINOR FIXES (R2, R3; S1, S2, S4, S7) |
| Section 1.5 (what was known, what is new) | VALID WITH MINOR FIXES (R4, R5, R6) |
| Section 1.6 (what stays open) | VALID WITH MINOR FIXES (S3, S5) |
| Section 8 (floating point computations) | VALID WITH MINOR FIXES (R7); the tables agree with the output files |
| Bibliography, Provenance | VALID WITH MINOR FIXES (R4c, R8) |
| Sections 1.4, 4 and 5 (not my task, bc-ce29b9c8) | I saw nothing wrong in the proofs. One sentence in 1.4 (S6). All numbers of Sections 4 and 5 recomputed, formula (5.4) tested directly (Section 7 below) |

**The three most serious issues.**

1. **R2, l. 62.** "It is expected that H behaves like a Schrödinger operator with a random potential for every lambda != 0 and irrational alpha." The companion paper P192 of the same day proves that one part of this expectation (no gaps) is false for almost every alpha and arbitrarily small lambda. The sentence is also more than the cited pages say.
2. **R4 and R6, l. 139 and l. 151.** The known result that is closest to Theorem 1 is Theorem 1.2 in Krüger's preprint of 2010: for small Diophantine alpha the exceptional set of energies is a finite union of intervals. The paper cites the preprint but not this theorem, and "What is new" claims positivity at every energy of a part of the spectrum. What is new is the value of L, the explicit intervals, the larger frequencies near every fraction, and that these energies carry a positive part of the density of states.
3. **R7, l. 806.** In Table 1 two of the twelve quotients for A = 70 are outside of the first bound quoted above the table, and five of the twelve deviations are outside of the second one. The text does not say it. My runs with smaller epsilon show that these deviations disappear, so there is no contradiction to Theorem 1.

A smaller point of the same kind is R5 (l. 143): the statement about [Bo02a] is probably true, but the two pages that were read do not contain it.

## 2. Claim as stated

- **Theorem 1.** For reduced p/q, 0 < rho <= 1/4, A_1 >= 30 there is eps_0(q, rho, A_1) > 0: if 0 < eps = |alpha - p/q| <= eps_0, lambda = A sqrt(q eps), 30 <= A <= A_1, E = 2 cos kappa and dist(2 q kappa/pi, Z) >= rho, then |L/L_* - 1| <= 34 A^(-5/2), L_* = lambda^2/(4(4-E^2)).
- **Corollary 2.** (a) The case q = 1 for all alpha in [lambda^2/A_1^2, lambda^2/900]; the good energies carry at least 1 - 3 rho of the density of states. (b) No absolutely continuous spectrum at good energies. (c) A dense G_delta set of frequencies (of measure 0) with |L/L_* - 1| <= delta outside of a small set of energies, for all lambda in [lambda_1, 2 lambda_1] with arbitrarily small lambda_1.
- **Theorem 3.** For almost every alpha and small lambda: (1) means of L over intervals of length >= lambda^2 log^15(1/lambda) are (1 + o(1)) times the means of L_*; (2) L <= C lambda^2 log^4(1/lambda) at every energy of [-2+delta, 2-delta]; (3) L >= L_*/2 on a part >= 1/(C log^4(1/lambda)) of each such interval.
- **Corollary 16.** For the same alpha the density of states is comparable to the length at scales >= C lambda^2 log^4(1/lambda), and gaps that meet [-2+delta, 2-delta] are not longer than this.

## 3. Does it answer the sheet's question?

**No.** The question is whether L(E) > 0 for all lambda > 0 and all E (irrational alpha). Theorem 1 gives this for special pairs (alpha, lambda) and outside of 2q+1 intervals of energies. For a typical fixed alpha the paper has no lower bound at any single energy in (-2,2). The abstract, Section 1.3 and Section 1.6 say this clearly. The words "near rational numbers and special small couplings" and "measure 0 in our construction" in the abstract are right and sober.

## 4. The four points of the message of 20:36

1. **l. 66, "about 0.914 L_*" at E = 0: right.** With the formulas of Sadel and Schulz-Baldes, Section 8 (p = D(0)/2 + D(pi) cos^2(2 theta)/2, q = -D(pi) sin(4 theta)/2), D(0) = D(pi) and energy 0 the stationary density is proportional to (3 + cos 4 theta)^(-1/2), and the constant is the mean of 1 + cos 4 theta, that is 8 (Gamma(3/4)/Gamma(1/4))^2 = 0.913893. This is the known value for the random model at the band centre (Kappus and Wegner). My simulation with independent values lambda cos(2 pi u), lambda = 0.1: 0.9118 (0.0010) at E = 0, 1.0008 (0.0013) at E = 0.5, 0.9998 (0.0011) at E = 1. The citation "Sections 2 and 8" is right (TeX source of the arXiv version).
2. **l. 123, 154, 156, 147: true.** Parts (1) and (3) of Theorem 3 really say nothing about single points, and part (2) is an upper bound. With the announced additions "in (-2,2)" and "in [-2,2]" the sentences also agree with [LE]. The restriction to 0 < |E| < 2 in l. 147 is needed and right.
3. **l. 46, dense G_delta set of measure 0: true** (Section 5.3 below).
4. **K2 with the two additions: right.** O_n has period 1 because eps_n(q) does not depend on p. The first condition on lambda_n(q) gives eps_n(q) <= 1/(961 q), so in every period only the q+1 fractions 0/q, ..., q/q matter, for every n. So "for large n" is not needed, but it is not wrong.

## 5. Step-by-step check

### 5.1 Corollary 16

| Step | Result |
|---|---|
| \(\alpha\) irrational, spectrum = support of \(N_\lambda\), what a gap is (C1) | OK |
| \(m(t)=t\,\partial_tL(E+it)=\int\frac{t^2}{(E-u)^2+t^2}dN_\lambda(u)\), increasing in \(t\) | OK (Thouless formula) |
| \(m(t)\log2\le L(E+2it)-L(E+it)\le m(2t)\log2\) | OK, the middle term is \(\int_t^{2t}m(s)\frac{ds}s\) |
| \(m_0(t)\ge\frac t{2\pi}\arctan\frac2t\ge0.17t\), \(0<t\le1\) | OK: one of the two sides of \(E\) in \([-2,2]\) has length \(\ge2\), \(\frac{\arctan2}{2\pi}=0.1762\) |
| \(\partial_t\varsigma=\operatorname{Re}\frac1{2\sin\theta}\le\delta^{-1/2}\) | OK |
| \(0.11t\le L_0(E+2it)-L_0(E+it)\le\delta^{-1/2}t\), \(0<t\le\frac12\) | OK: \(0.17\log2=0.1178\) |
| change by at most \(C(k_0^{-3/2}+\lambda^2)t\) for \(t\ge k_0\lambda^2\Lambda^4\) | OK: Proposition 14 at \(t\) and \(2t\le1\); \(L_*(E)\) cancels |
| (7.9): \(m(t)\le Ct\), \(m(2t)\ge0.1t\) | OK: \(0.1\log2=0.0693\), so the error may be \(0.0406\,t\) |
| \(N_\lambda([E-t,E+t])\le2m(t)\le Ct\), upper bound for all \(J\) | OK |
| rings: \(\sum_j\frac{4t^2}{(2^jat)^2}C2^{j+1}at=\frac{16Ct}a\); rest \(\le64t^2\) | OK: the upper bound is used at scales between \(k_0\lambda^2\Lambda^4\) and \(\frac12\) |
| \(N_\lambda([E-at,E+at])\ge0.05t>0\), lower bound for all \(\lvert J\rvert\ge2at\) | OK |
| gaps (C2), number of gaps (C3) | OK |
| dependence of the constants | OK: \(k_0,a,\lambda_0\) depend on \(c_\alpha,\delta\) only |

### 5.2 "Limits of Theorem 3" and Remark 15

| Step | Result |
|---|---|
| alternative for every \(I\); at least \(\Lambda^7/C\) gaps in the second case | OK |
| threshold: \(\lambda^2\Lambda^{15}\le4\) with \(\lambda\le0.2\) only for \(\lambda<1.4\cdot10^{-10}\) | OK: the root is \(1.335\cdot10^{-10}\), the only maximum is at \(e^{-7.5}\), the value at 0.2 is 50.4 |
| \(\alpha=0\): almost Mathieu operator with the frequency \(x\), exponent 0 on its spectrum for irrational \(x\), \(0<\lambda<2\) | OK, this is in [HLS], Section 1 (their coupling is half of ours) |
| Remark 15: Thouless formula, first order has mean 0, second order depends on (7.5) only, remainder \(O_g(\lambda^3)\), \(L\ge0\) for the step to \(\mathbf 1_I\) | OK, also for \(\alpha=0\) |
| direct check for \(\alpha=0\): a gap of first order at \(\kappa=\pi x\) with half width \(\eta=\frac\lambda{4\sin\kappa}\) gives \(\int L\,d\kappa=\frac{\pi\eta^2}2\); the mean over \(x\) is exactly \(\int L_*\,dE\) | OK |

### 5.3 Corollary 2 (Section 6)

| Step | Result |
|---|---|
| (6.1) \(N_\lambda(X)\le N_0(X)+Cm\sqrt\lambda\) | OK, also with \(C=1\) |
| (a) \(q=1\), \(A=\lambda/\sqrt\alpha\in[30,A_1]\), \(\alpha\le\frac{\lambda^2}{900}\le\varepsilon_0\) | OK |
| (a) three intervals, \(N_0\)-mass \(2\rho\), \(N_\lambda\)-mass \(\le3\rho\) | OK, the outside of \([-2,2]\) is included |
| (b) Ishii and Pastur | OK |
| (c) \(\mathcal G\) is a dense \(G_\delta\) set | OK; that \(\varepsilon_0\) does not depend on \(p\) is used |
| (c) \(\lambda\in[\lambda_1,2\lambda_1]\) gives \(30\le\frac{30+n}2\le A\le30+n\) for \(n\ge30\); error \(\le34(\frac{30+n}2)^{-5/2}\le\delta\) | OK |
| (c) length \(4\pi\rho_n=\frac\pi{4n}<\frac1n\); mass \(\le\frac1{8n}+\frac1{2n}<\frac1n\), because \(2\lambda_1\le\lambda_n(q)\) | OK |
| measure of \(\mathcal G\): \(q\,\varepsilon_n(q)=\frac{\lambda_n(q)^2}{(30+n)^2}\le\frac1{16C^4n^4(2q+3)^4(30+n)^2}\) | OK, so \(\lvert\mathcal O_n\cap[0,1]\rvert\le C''n^{-6}\) and \(\lvert\mathcal G\rvert=0\) |

### 5.4 Theorem 3 (Sections 7.1 to 7.4)

I derived every line again and compared with `CONSTRUCTOR-3-average.md` and `AUDIT-3-average.md`. The fixes of that audit are in the text.

| Step | Result |
|---|---|
| Lemma 12 (Weyl): differences, \(\frac1{2\lVert h\alpha\rVert}\), at most two points for each \(j\), \(\sum\frac1{jd}\) | OK |
| (7.1) \(0.48t\le\varsigma\le t\delta^{-1/2}\); \(4\lvert\sin\theta\rvert^2\ge\delta\), \(\sin\theta_0\ge\frac{\sqrt\delta}2\) | OK |
| (7.2) rotating frame | OK |
| Lemma 13 (i): the factor \(e^{\pm2\varsigma j}\) is monotone and bounded, because \(\varsigma N\le3\delta^{-1/2}\) | OK |
| Lemma 13 (ii): \(\mathbb S_{m,n}=\mathbb S_{m,k}+\mathbb S_{k,n}+S_{k,n}S_{m,k}\), induction over halves | OK |
| Lemma 13 (iii): expansion of \(D_{m,n}\); \(r^{3/2}+(1-r)^{3/2}\le0.737\) on \([\frac13,\frac12]\); \(0.737K+0.1K+0.1K\le0.94K\) with \(K=30C^2\) | OK |
| part (2): \(N=\lfloor c\lambda^{-2}\Lambda^{-4}\rfloor\), \(\lVert\Pi\rVert\le2\) | OK |
| Proposition 14, invariant direction: \(e^{-2\varsigma N}\le e^{-0.96}<0.39\), contraction, (7.4) | OK; the comparison with a second vector gives the exponent |
| Proposition 14, second order: \(R=R^{(1)}+O(\gamma^2)\), expansion of the logarithm up to \(O(\gamma^3)\) | OK |
| (7.5) pair correlations; \(-\frac12\langle S_{11}^2\rangle=\frac{N\lambda^2}{4(4-z^2)}\); all other means are 0 | OK |
| (7.6) near and outside of \(\pm2\): conjugation with \(s=\sqrt\lambda\), shift of \(N_0\) by \(\lambda\) | OK |
| (7.7), (7.8) with \(t=\lambda^2\Lambda^{13}\): \(\lambda^3\Lambda^6t^{-1/2}=\lambda^2\Lambda^{-1/2}\), \(\sqrt\lambda\,t\ll\lambda^2\Lambda^{-1/2}\) | OK |
| part (1): \(\lvert P_t*\mathbf 1_I-\mathbf 1_I\rvert\le\min(1,\frac td)\), sum over intervals of length \(2t\), energies near \(\pm2\) | OK |
| part (3) from (1) and (2) | OK, constant \(\frac1{64C}\) |

### 5.5 Sections 2 and 3

| Step | Result |
|---|---|
| (2.3) to (2.10): Gauss sums, chirps, slow variables, determinant 1, size of the second differences, phases at the three resonances | OK, derived by hand and tested on random data (`s23_check.txt`, all errors below \(10^{-9}\)) |
| (2.10) "modulo \(2\pi\)" | needed and right; it is used only in exponentials |
| separation of the resonances for \(\lVert\frac{2q\kappa}\pi\rVert\ge\rho\) | OK |
| Lemma 4 (convexity in the complex phase), Lemma 5 (one cell), Lemma 6 (Landau and Zener) | OK; the limit \(\varepsilon\to0\), then \(T\to\infty\) was tested with the exact cell matrix for \(\frac pq=\frac25\) (`s3_cell2.txt`) |
| order of the constants: \(T\) from \(A_1,\rho\), then \(\varepsilon_0\) from \(T,q\) | OK |

### 5.6 Sections 4 and 5 (only what I saw)

I read the new text line by line and followed every step. I found nothing wrong. All numbers were recomputed for \(s=15,20,40,200\) and the three heights (`s45v2_consts.txt`, 215 checks, all right). (5.4) including the phase \(\beta(\varepsilon)\) was tested directly (Section 7). The last sentences of Remark 10 (order \(s^{-1/2}\) is attained, continuity of \(\beta\) in \(\varepsilon\)) are right. The verdict on these sections is the one of `AUDIT-6-sharper.md`.

## 6. Replacement texts

All texts were applied to a copy of version 2 by `fixes_e64c.py`. Every OLD text occurs exactly once in the tex file. The copy `fixed/p185-fixed.tex` compiles without undefined references (22 pages). A few items replace single words of the same sentences that you announced (R1, S4, S5).

**R1 (l. 46), required (announced by you).** For rational $\alpha$ the statement is false: for $\alpha=0$ and $0<\lambda<2$ we have $L(0)=0$, because $E=0$ is in the spectrum of the almost Mathieu operator \cite[Section~1]{HLS}.

OLD:

```latex
It is open whether its Lyapunov exponent $L(E)$ is positive for all $\lambda>0$ and all energies $E$.
```

NEW:

```latex
For irrational $\alpha$ it is open whether its Lyapunov exponent $L(E)$ is positive for all $\lambda>0$ and all energies $E$.
```

**R2 (l. 62), required.** The printed sentence contradicts the companion paper P192 of the same day, which proves that one item of the list, "no gaps", is false for almost every $\alpha$ and arbitrarily small $\lambda$. It also says more than the sources: Bo02a p. 38 has "for almost all $\omega$, say", Bo04 "typically", Bo05 Diophantine $\omega$ and almost every $x$; only HLS has all irrational frequencies, and only for $L>0$.

OLD:

```latex
It is expected that $H$ behaves like a Schr\"odinger operator with a random potential for every $\lambda\ne0$ and irrational $\alpha$. In particular $L(E)$ should be positive for all $\lambda>0$ and all $E$; see \cite[p.~80]{Bo04}, \cite[p.~114]{Bo05} and \cite[Conjecture~1.1]{HLS}.
```

NEW:

```latex
It is expected that for typical $\alpha$ and every $\lambda\ne0$ the operator $H$ behaves in many respects like a Schr\"odinger operator with a random potential; see \cite[p.~38]{Bo02a}, \cite[p.~80]{Bo04} and \cite[p.~114]{Bo05}. In particular $L(E)$ should be positive for all $\lambda>0$ and all $E$. This is in the list of expected properties in \cite[p.~114]{Bo05}, for Diophantine $\alpha$, and it is \cite[Conjecture~1.1]{HLS}, for irrational $\alpha$. (Another item of this list, that the spectrum has no gaps, is false as stated: for almost every $\alpha$ there are arbitrarily small $\lambda>0$ for which there is a gap near $-2$ \cite{SG}.)
```

**R3 (l. 66), required.** The list before this sentence contains \cite{Bo04}, a paper with theorems, and only the abstracts of \cite{Th} and \cite{BrF} were read.

OLD:

```latex
These papers contain no theorem. So the value
```

NEW:

```latex
As far as we have seen, \cite{GF}, \cite{BrF} and \cite{Th} contain no rigorous proof. So the value
```

**R4 (l. 139), required.** Theorem 1.2 of the preprint is the known result that is closest to Theorem 1, and it is not mentioned.

OLD:

```latex
for all $E\in[-2+\delta,-\delta]\cup[\delta,2-\delta]$ outside of a set of measure at most $\tau$. His proof gives
```

NEW:

```latex
for all $E\in[-2+\delta,-\delta]\cup[\delta,2-\delta]$ outside of a set of measure at most $\tau$. If $\alpha$ also satisfies a Diophantine condition, then this set can be chosen as a finite union of intervals \cite[Theorem~1.2]{Kr10}; he remarks that he cannot ensure that there is spectrum outside of it. His proof gives
```

**R4b (l. 139), required (goes with R4).** Conclusion from R4.

OLD:

```latex
So positivity for \emph{most} energies and special frequencies is not new.
```

NEW:

```latex
So positivity for \emph{most} energies and special frequencies is not new, and neither is positivity outside of finitely many intervals of energies.
```

**R4c (l. 856), required (goes with R4; the writer has to read the last page of the file first).** Theorem 1.2 is in the introduction, the remark is at the end of Section 5.

OLD:

```latex
We read the introduction and Section~3, in a copy of the \TeX{} file
```

NEW:

```latex
We read the introduction and Sections~3 and~5, in a copy of the \TeX{} file
```

**R5 (l. 143), required.** The two pages of \cite{Bo02a} that were read state Theorem 2 but say nothing about the upper edge. (It is probably true: part II of the paper, p. 222, says "near the edge of Spec $H$, again using the method described above".) Only what was read may be cited.

OLD:

```latex
Bourgain \cite{Bo02a} and Wang \cite{Wa26} treat energies near the upper edge of the spectrum for every $\lambda>0$ and special sets of frequencies. (We read
```

NEW:

```latex
Bourgain \cite[Theorem~2]{Bo02a} proved that for every $\lambda>0$ there is a set of frequencies of positive measure for which the operator with the potential $\lambda\cos(2\pi\frac{n(n-1)}2\alpha)$ has some point spectrum whose closure has positive measure. Wang \cite[Theorem~1.1]{Wa26} states, for every $\lambda>0$ and a set of frequencies of positive measure, a positive lower bound for $L(E)$ on a short interval with the upper end $2+\lambda$, outside of a small exceptional set; he writes that this extends results of \cite{Bo02a}. (We read
```

**R6 (l. 151), required.** With R4 in mind the sentence says too much about positivity and too little about what is really new (the value, the explicit intervals, the density of states).

OLD:

```latex
the proof that $L$ is positive, with the predicted value, at every energy of a non-empty part of the spectrum inside $(-2,2)$ at small coupling, in the regime $\alpha-\frac pq\asymp\frac{\lambda^2}q$ for every fraction $\frac pq$; and the proof of Theorem~\ref{thm:mean}, with intervals of the length $\lambda^2$ up to logarithms and an upper bound at every energy.
```

NEW:

```latex
the proof that $L$ has the predicted value, up to a relative error of $34A^{-5/2}$, at every energy in $[-2,2]$ outside of $2q+1$ explicit intervals, in the regime $|\alpha-\frac pq|\asymp\frac{\lambda^2}q$ for every fraction $\frac pq$, where for irrational $\alpha$ and small $\lambda$ these energies carry a positive part of the density of states; and the proof of Theorem~\ref{thm:mean}, with intervals of the length $\lambda^2$ up to logarithms and an upper bound at every energy. (Positivity alone, outside of finitely many intervals that are not explicit, is stated in \cite[Theorem~1.2]{Kr10} for small Diophantine $\alpha$.)
```

**R7 (l. 806), required.** A reader who compares Table 1 with the two bounds quoted above it sees that for $A=70$ they are exceeded. The text has to say it.

OLD:

```latex
Some of the deviations of $\ell L$ from $\frac{s^2}4$ are larger than the standard error. We expect two reasons. First, a deviation of the size $s^{-1/2}$, which oscillates with $\eps$, remains for $\eps\to0$, see \eqref{eq:next}. Second, $\eps$ is not small enough. For example,
```

NEW:

```latex
Some of the deviations of $\ell L$ from $\frac{s^2}4$ are larger than the standard error. For $A=70$ two of the quotients ($1.0009$ and $0.9989$) are outside of the first bound, and five of the twelve deviations are larger than the second one. We expect two reasons. First, a deviation of the size $s^{-1/2}$, which oscillates with $\eps$, remains for $\eps\to0$, see \eqref{eq:next}; it is always smaller than the second bound. Second, $\eps$ is not small enough. In the case with the quotient $0.9989$ a second program gave $752.93\ (0.13)$, $753.77\ (0.05)$ and $753.71\ (0.12)$ for $\eps=10^{-8}$, $10^{-9}$ and $10^{-10}$; the predicted value is $753.74$. For the quotient $1.0009$ it gave $612.47\ (0.05)$ for the same $\eps=10^{-8}$, so there the deviation seems to be statistical. Also,
```

**R8 (l. 826), required (after this audit).** The facts have changed.

OLD:

```latex
They were checked in a further hostile audit by another AI agent, which found them valid. The same agent
```

NEW:

```latex
They were checked in a further hostile audit by another AI agent, which found them valid with minor corrections. The same agent
```

**R8b (l. 826), required (after this audit).** I read the complete paper; for Sections 4 and 5 the verdict is the one of `AUDIT-6-sharper.md`, so the text says "no error" and not "valid".

OLD:

```latex
The proofs of Corollaries~\ref{cor:main} and~\ref{cor:dos} were checked by another AI agent in a further hostile audit, which found them valid. This other agent also found that the set $\cG$ of Corollary~\ref{cor:main} has measure $0$.
```

NEW:

```latex
Another AI agent read the complete paper in a further hostile audit. It found no error in the proofs, and its corrections of the text are included. It also found that the set $\cG$ of Corollary~\ref{cor:main} has measure $0$, and it tested \eqref{eq:next} numerically.
```

**S1 (l. 84), recommended.** The computations concern $0<m<2q$; at $\pm2$ the number $L_*$ is not defined.

OLD:

```latex
Computations indicate that the formula fails at the points $2\cos\frac{\pi m}{2q}$, see
```

NEW:

```latex
Computations indicate that the formula fails at the points $2\cos\frac{\pi m}{2q}$ with $0<m<2q$, see
```

**S2 (l. 102), recommended; this corrects my own text K1.** An arbitrary lower bound for $\eps_0$ does not help: if $\sum_qq\,\eps_0(q)<\infty$, then by Borel--Cantelli almost every $\alpha$ satisfies $|\alpha-\frac pq|\le\eps_0(q)$ only finitely often.

OLD:

```latex
For almost every $\alpha$ one would need Theorem~\ref{thm:main} with a lower bound for $\eps_0$ in terms of $q$, which we do not have in this paper.
```

NEW:

```latex
For almost every $\alpha$ one would need Theorem~\ref{thm:main} with numbers $\eps_0(q)$ for which $\sum_qq\,\eps_0(q)$ diverges, roughly $\eps_0(q)\ge q^{-2}$. We do not have this in this paper.
```

**S3 (l. 156), recommended.** Another method could avoid the uniform version.

OLD:

```latex
For this one needs a version of Theorem~\ref{thm:main} that is uniform in $q$,
```

NEW:

```latex
For this it would be enough to have a version of Theorem~\ref{thm:main} that is uniform in $q$,
```

**S4 (l. 105), recommended (announced by you).** Outside of $[-2,2]$ the paper \cite{LE} has lower bounds for almost every $\alpha$ and arbitrarily small couplings.

OLD:

```latex
For almost every fixed $\alpha$ and all small couplings we have no lower bound for $L$ at single energies. We have
```

NEW:

```latex
For almost every fixed $\alpha$ and all small couplings we have no lower bound for $L$ at single energies in $(-2,2)$. We have
```

**S5 (l. 154), recommended (announced by you).** Same reason as S4; $E=\pm2$ is not covered by \cite{LE}.

OLD:

```latex
In the cases (i) to (iii) we have no lower bound for $L$ at single energies, and
```

NEW:

```latex
In the cases (i) to (iii) we have no lower bound for $L$ at single energies in $[-2,2]$, and
```

**S6 (l. 126), recommended (Section 1.4, not my part).** "$(1+o(1))$ up to a bounded factor" is a contradiction in terms.

OLD:

```latex
Its solution operator has the norm $e^{s^2/8}(1+o(1))$ up to a bounded factor, where
```

NEW:

```latex
The norm of its solution operator is $e^{s^2/8}$ up to a bounded factor, where
```

**S7 (l. 78), optional.** The sense is explained only at the end of the remark.

OLD:

```latex
The power $A^{-5/2}$ is optimal, see Remark~\ref{rem:next}.
```

NEW:

```latex
For fixed $\frac pq$ and $\kappa$ the power $A^{-5/2}$ cannot be improved, see the end of Remark~\ref{rem:next}.
```

**S8 (l. 866), needed for R2.** New entry of the bibliography.

OLD:

```latex
\bibitem[Th88]{Th}
```

NEW:

```latex
\bibitem[SG]{SG} \emph{Spectral gaps of the skew-shift Schr\"odinger operator at small coupling}, curated by Paata Ivanisvili, 22 December 2026. Unrefereed and generated with an AI system; file \texttt{papers/p192-skew-shift-spectral-gaps.pdf} in the repository that contains this paper.

\bibitem[Th88]{Th}
```


**Not proposed as text, for your decision.**

- Shamis and Spencer (Comm. Math. Phys. 338 (2015), 705-720) prove lower bounds for L at **large** coupling, for the skew-shift among others, outside of a small set of energies, from the Thouless formula. This is the closest result in method to Section 7.4. `AUDIT-3-average.md` (F3) recommended to cite it, and the paper does not. I read the abstract.
- Kielstra and Lemm (Commun. Math. Sci. 18 (2020), 1305-1314, arXiv:1904.08871) verify numerically the two of the three conditions of [HLSeff] that a computer can test. I read the abstract.
- The Thouless formula is used without a source (Avron and Simon; Craig and Simon).
- Krüger, arXiv:1206.1362 (2012, not published), claims a lower bound near E = 0 for a modified potential. The first P185 paper deals with it. This paper does not mention it, and this is acceptable.

## 7. Computations

Everything here is floating point and not part of a proof. All programs are in `audit-paper-bulk/`.

**(a) Direct test of (5.4).** (5.4) says \(\ell L-\frac{s^2}4\to F(s,\beta)=-\sum_k\frac1kJ_{2k}(2ks)\cos(k\beta)\). I computed \(\beta(\varepsilon)\) from the formulas of Sections 2 to 5, without any fit, and measured \(\ell L-\frac{s^2}4\) for eight values \(\varepsilon_j\), \(\frac1{\varepsilon_j}=\frac1\varepsilon+\frac{jq^2}{8\varrho^2}\), so that \(\beta\) moves once around the circle (`r10_test.c`, `r10_theory.py`, `r10_compare.py`).

| \(p/q\), \(E\), \(s\), \(\varepsilon\) | | \(j=0\) | \(j=1\) | \(j=2\) | \(j=3\) | \(j=4\) | \(j=5\) | \(j=6\) | \(j=7\) | common shift | \(\chi^2\) (8 points); without oscillation |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0/1, 1.414, 20.81, 1e-07 | predicted | +0.098 | +0.088 | +0.044 | -0.079 | -0.130 | -0.134 | +0.023 | +0.079 | | |
| | measured (s.e.) | +0.117 (0.003) | +0.121 (0.025) | +0.054 (0.005) | -0.062 (0.006) | -0.145 (0.005) | -0.135 (0.011) | -0.017 (0.013) | +0.093 (0.005) | +0.004 (0.004) | 23; 678 |
| 0/1, 1.414, 12.96, 1e-07 | predicted | +0.092 | +0.124 | +0.117 | +0.070 | -0.057 | -0.160 | -0.163 | +0.006 | | |
| | measured (s.e.) | +0.054 (0.025) | +0.118 (0.004) | +0.124 (0.003) | +0.075 (0.005) | -0.059 (0.007) | -0.182 (0.025) | -0.144 (0.006) | +0.015 (0.019) | +0.003 (0.004) | 8; 651 |
| 0/1, 1.414, 12.17, 1e-07 | predicted | -0.044 | +0.039 | +0.039 | -0.044 | +0.002 | +0.025 | +0.025 | +0.002 | | |
| | measured (s.e.) | -0.024 (0.022) | +0.065 (0.011) | +0.061 (0.008) | -0.058 (0.014) | -0.009 (0.005) | +0.030 (0.015) | +0.026 (0.004) | +0.002 (0.006) | +0.006 (0.004) | 14; 105 |
| 1/2, 1.176, 12.96, 3e-07 | predicted | +0.067 | -0.067 | -0.160 | -0.163 | +0.011 | +0.094 | +0.124 | +0.116 | | |
| | measured (s.e.) | +0.024 (0.010) | -0.147 (0.011) | -0.212 (0.016) | -0.154 (0.038) | -0.041 (0.011) | +0.032 (0.012) | +0.040 (0.021) | +0.035 (0.007) | -0.062 (0.005) | 208; 407 |
| 1/2, 1.176, 12.96, 3e-08 | predicted | -0.027 | -0.161 | -0.161 | -0.015 | +0.084 | +0.121 | +0.120 | +0.080 | | |
| | measured (s.e.) | -0.043 (0.007) | -0.204 (0.009) | -0.189 (0.010) | -0.081 (0.018) | +0.061 (0.007) | +0.093 (0.009) | +0.104 (0.015) | +0.048 (0.025) | -0.029 (0.004) | 58; 984 |
| 1/2, 1.176, 12.96, 3e-09 | predicted | -0.162 | -0.160 | -0.051 | +0.072 | +0.118 | +0.123 | +0.091 | +0.003 | | |
| | measured (s.e.) | -0.123 (0.039) | -0.105 (0.049) | -0.106 (0.047) | +0.056 (0.032) | +0.178 (0.045) | +0.181 (0.044) | +0.024 (0.042) | +0.000 (0.050) | +0.007 (0.015) | 10; 56 |

(\(\chi^2\) with a standard error of at least 0.01.) Largest difference: 0.084. Bound \(\frac3{2\sqrt s}\) and maximum of \(\lvert F(s,\cdot)\rvert\): 0.33 and 0.14 for \(s=20.81\); 0.42 and 0.17 for \(s=12.96\); 0.43 and 0.09 for \(s=12.17\).

The measured values follow the predicted oscillation in all six runs, and "no oscillation" is excluded in all of them. At \(s=12.17\) the first Bessel term is almost 0 (\(J_2(2s)=-0.011\)). There the term \(k=2\) dominates, and the measured values show its two periods on the circle. For \(\frac pq=\frac12\) all values are shifted by a common amount, which decreases with \(\varepsilon\) and is not significant at \(\varepsilon=3\cdot10^{-9}\) (last but one column). So it is an effect of finite \(\varepsilon\), and \(\varepsilon\to0\) is what (5.4) is about. The test confirms the whole chain of Sections 2 to 5, the size of the next term, and that its sign changes with \(\varepsilon\).

**(b) Table 1 for A = 70** (`t1_eps.c`, `t1_eps.txt`; own program, own random numbers). Deviation \(\ell L-\frac{s^2}4\) with the standard error; the bound is \(\frac3{2\sqrt s}\).

| \(p/q\), \(E\) | table, \(\varepsilon=10^{-8}\) | own run, \(10^{-8}\) | \(10^{-9}\) | \(10^{-10}\) | bound |
|---|---|---|---|---|---|
| 2/5, 1.541 | -0.83 (0.23) | -0.81 (0.13) | +0.04 (0.05), +0.11 (0.09) | -0.03 (0.12) | 0.20 |
| 0/1, 1.414 | +0.56 (0.17) | -0.03 (0.05), -0.01 (0.11) | +0.13 (0.18) | | 0.21 |
| 1/3, 1.580 | +0.42 (0.07) | +0.49 (0.07) | +0.17 (0.11) | +0.02 (0.16) | 0.20 |
| 1/2, 1.722 | +0.37 (0.12) | +0.24 (0.04), +0.20 (0.09) | -0.09 (0.09), +0.27 (0.14) | | 0.18 |
| 1/2, 1.176 | -0.28 (0.13) | -0.22 (0.08) | +0.04 (0.10) | | 0.23 |

So the large deviations are an effect of \(\varepsilon\) (four cases) or statistical (0/1), and for smaller \(\varepsilon\) all values agree with the theorem. The oscillating term of (5.4) is at most 0.12 for all twelve energies at these \(\varepsilon\) (`r10_table1.txt`), so it does not explain them.

**(c) Corollary 16** (`c1_dos.c`, `c1_scan.txt`): density of states at the scale \(t\) divided by its value for \(\lambda=0\), for the golden mean, \(\sqrt2-1\), \(e-2\), \(\sqrt[3]3-1\), \(\lambda=0.2,0.1,0.05\) on \([-1.6,1.6]\) with one energy in every cell of length \(\frac{\lambda^2}4\) to \(\lambda^2\): between 0.954 and 1.035 at \(t=\lambda^2\), between 0.985 and 1.004 at \(t=4\lambda^2\). A gap of length \(5\lambda^2\) would give about 0.24. Negative control \(\alpha=10^{-10}\): 0.05 to 2.6.

**(d) Other:** `s23_check.py`, `s3_cell.c`, `s45v2_consts.py`, `c2_consts.py`, `c3_iid.c` (see Sections 4 and 5). The numbers of Tables 1 and 2 agree with the files in `paper-bulk/num/`.

## 8. Literature check

| Statement | Read | Result |
|---|---|---|
| [HLS] Conjecture 1.1, \(L\ge\log\frac\lambda2\), almost Mathieu operator, quotation in l. 145 | arXiv source | OK |
| [HLSeff], positivity from conditions at a finite scale | arXiv source | OK |
| [GF] prediction (generic \(\alpha\) and \(\nu\), all states localized for \(\nu\ge2\), length of the random model), [Th], [BrF] | [GF]: machine-made text of the letter; the others: abstracts | OK with R3 |
| [Bo04] p. 80, [Bo05] p. 114, [Bo02a] p. 38 | quotations in the project files (first two), free preview (third) | OK with R2 |
| [Bo00] Proposition 5, also in [Kr09] Theorem 2.6 | first pages, preprint | OK |
| [Kr10] Theorem 1.1, orders \(\lambda^4\) and \(\lambda^2/\log^2\lambda\) | TeX file, Sections 1, 3, 5 | OK; Theorem 1.2 is missing (R4) |
| [Kr11], frequencies near \(\frac{2a}p\) | text, (1.4) | OK |
| [Bo02a], [Wa26], upper edge | first two pages; text of [Wa26] | R5 |
| [HS] Theorem 1.7 | arXiv source | OK |
| [CS], [BS], [SSB], [BB] | abstracts; Sections 1, 2, 8; Section 1 | OK |
| [LE] | the statements in the paper | OK |
| newer work (arXiv and web search today: skew-shift, small coupling, Figotin and Pastur) | titles and abstracts | I found nothing that proves \(L\sim L_*\) for the skew-shift; arXiv:2606.23316 (Wang, Peng, Piao) is about large coupling |

Crossref confirms the bibliographic data of all journal articles, and the publisher's pdf those of [Kr11].

## 9. Log

19:57 task. 20:12 first answer (Corollary 16, Corollary 2, l. 122). 20:27 version 1 of the build folder, 20:36 version 2 fixed as the text that counts. 20:36 to 20:54 changed sentences, second derivation of Section 7, constants of Sections 4 and 5, test of (5.4), Table 1, literature, replacement texts. One mistake of my own: the first text K1 said that "a lower bound for eps_0 in terms of q" would be enough for almost every alpha; it is not (S2). 21:14 to 21:20 final version (Section 10).

## 10. Final version

Tex `5ec08a5a11ff58454db1c789c1998730f7f9aef2f852d44a8f88f1abc50d60a4`, pdf `afb982bf0bc86e12ebe082f13a3d4417ebaf7371a1f673208267885223244f66`, 22 pages, written 21:13, copy in `audit-paper-bulk/v4/`. I compared it with version 2 (`e64cec7e...`). Line numbers in this section are those of the final version.

**Final verdict: VALID for everything outside of Sections 1.4, 4, 5 and l. 808. All changes are right, and no further fix is needed.** I also checked the changed lines of the other auditor (l. 126, 128, 796, 808). They are right too.

**What did not change** (`cmp_final.py`, output `v4/compare_v2_final.txt`)

- The two texts differ in 21 places. These are exactly the places in the `CHANGES.md` of the writer.
- Sections 2 to 7 are the same letter by letter (l. 169 to 779; in version 2 l. 167 to 777). No statement, proof or displayed formula was changed.
- All 85 labels have the same numbers. I looked at every place that the later paper [LU] cites by number (Sections 1.5, 2.1, 2.4, 4, 5; Lemmas 4, 5, 6; (2.3), (2.6), (3.3), (3.4); Theorems 1 and 3; Corollary 2(c)). All these numbers are right.
- I compiled the tex. There is no undefined reference and no overfull line, and the text of the writer's pdf is the text of my pdf.
- R1, R3 to R6, R8, S1, S3, S4, S6, S7 are in the text word by word. R2 has the new ending. S2 has a new last sentence on [LU], and three sentences on [LU] follow after S3. S5 says "this paper" in place of "we". R7 is replaced by the text of `AUDIT-6-sharper.md`, Section 8.8. S8 has another order of words.

**Every change**

| Line | Change | Result |
|---|---|---|
| 46 (abstract) | R1; "In this paper we obtain no lower bound ... (a later paper treats special intervals of couplings for almost every alpha)" | right. [LU], corollary: for almost every alpha there are intervals [lambda_k, lambda_k/mu] with lambda_k -> 0 |
| 62 | R2 with the ending "fails according to the unrefereed companion paper [SG]" | right. It is Corollary (a) of [SG]: almost every alpha, arbitrarily small lambda, a gap near -2 |
| 66 | R3 | right |
| 78 | S7 | right |
| 84 | S1 | right |
| 102 | S2, and "a version of this kind, with a larger error, is proved in the later paper [LU]" | right. In Theorem 1 of [LU] the condition is q^2 abs(alpha - p/q) <= eta_0 with eta_0 independent of q, and the error is C_0 (log A)/A. It holds for a class of fractions; l. 158 says so |
| 105 | S4 | right |
| 123 | change of the writer: "As far as Theorem 3 says, all energies in (-2,2) with L(E) > 0 could lie in gaps of the spectrum" | right and necessary. Without the first words the sentence would contradict [LU] for some couplings |
| 126 | S6 | right |
| 128 | "f has no real zeros, but it can be very small at real points" | right. (4.6) with tau = 0 gives abs(f) >= 1 - abs(kappa_1) > 0 on the real line |
| 139 | R4, R4b | right |
| 143 | R5 | right |
| 149, 150 | new paragraph of the writer on Shamis and Spencer | right. I read the introduction and the proof of their Theorem 2 (TeX source of arXiv:1407.6433). Large coupling, Thouless formula, bounds for the density of states, lower bound outside of a small set of energies. The abstract calls the d-dimensional skew shift "the prime example" |
| 153 | R6 | right |
| 156 | S5, now "this paper gives no lower bound for L at single energies in [-2,2]" | right |
| 158 | S3, and three sentences on [LU] | right: larger error, explicit class of fractions, special intervals of couplings that tend to 0, all other small couplings stay open |
| 796 | Table 1, 1.722 -> 1.721 | right: 2 cos(0.17 pi) = 1.72148. The other eleven energies in Table 1 are right too |
| 808 | text of `AUDIT-6-sharper.md`, Section 8.8, word by word | right. My three values are quoted correctly. Two own tests: with the random numbers of the program the phases of the 60 cells lie on an arc of 0.153 of the circle (`orbit60.txt`); the next term of (5.4) is at most 1.05 s^(-1/2) for 15 <= s <= 120, so it is smaller than the second bound 1.5 s^(-1/2) (`next_term.txt`) |
| 828 (Provenance) | R8, R8b | right |
| 858 | R4c | right |
| 866 | new entry [LU] | right. Title, date and file name agree with the tex in `build/p185u/` |
| 868 | new entry [SG] | right |
| 870 | new entry [ShSp15] | right (Crossref: Comm. Math. Phys. 338 (2015), no. 2, 705-720) |

**For the publication (no change of the text).** The bibliography names the file `papers/p185-lyapunov-exponent-skew-shift-almost-every-frequency.pdf`. This file is not in `papers/` yet. It has to be there when this version is published.
