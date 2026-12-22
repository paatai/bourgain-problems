# Audit of the paper "The Lyapunov exponent of the skew-shift Schrödinger operator at small coupling: energies inside (-2,2)" (P185)

22 December 2026. Hostile reading by an AI agent. No human has checked this report. All times are UTC (machine clock).

| Text | sha256 |
|---|---|
| `papers/p185-lyapunov-exponent-skew-shift-bulk.tex` (848 lines, state 19:37), copy `audit-paper-bulk/p185-bulk_frozen-1937.tex` | `4ceac902e35f7d4468af36a71e0af6c5c7ea5f891b6bffbf1e4ee56bd7db593c` |
| `papers/p185-lyapunov-exponent-skew-shift-bulk.pdf` (20 pages), copy `audit-paper-bulk/p185-bulk_frozen-1937.pdf` | `086c48b990712f4d3bc5a6a3247f642778bf67bcf5f0e0c251239805738c3aa4` |

Line numbers (l.) are those of the frozen tex file.

**FIRST VERSION, 20:12 UTC: only Corollary 16, "Limits of Theorem 3", Remark 15 and Corollary 2. The other parts follow.**

## Verdicts

| Part | Verdict |
|---|---|
| Corollary 16 (density of states, gaps) | **VALID** (two sentences are missing in the proof, C1, C2) |
| "Limits of Theorem 3" (l. 122), use of Corollary 16, case alpha = 0 | **VALID WITH MINOR FIXES** (L1 to L3, wording) |
| Remark 15 (intervals of fixed length) | **VALID** |
| Corollary 2 (a), (b), (c) | **VALID WITH MINOR FIXES**: the proofs are right; l. 101 hides that the set G of (c) has measure 0 (K1 to K3) |

## 1. Corollary 16, step by step

| Step | Result |
|---|---|
| \(m(t)=t\,\partial_tL(E+it)=\int\frac{t^2}{(E-u)^2+t^2}dN_\lambda(u)\), increasing in \(t\) | OK (Thouless formula) |
| \(m(t)\log2\le L(E+2it)-L(E+it)\le m(2t)\log2\) | OK, the middle term is \(\int_t^{2t}m(s)\frac{ds}s\) |
| \(m_0(t)\ge\frac t{2\pi}\arctan\frac2t\ge0.17t\), \(0<t\le1\) | OK: one of the two sides of \(E\) in \([-2,2]\) has length \(\ge2\), \(\frac{\arctan2}{2\pi}=0.1762\) |
| \(\partial_t\varsigma=\operatorname{Re}\frac1{2\sin\theta}\le\delta^{-1/2}\) | OK, from \(z=2\cos\theta\) and \(4\lvert\sin\theta\rvert^2\ge\delta\) |
| \(0.11t\le L_0(E+2it)-L_0(E+it)\le\delta^{-1/2}t\), \(0<t\le\frac12\) | OK: \(0.17\log2=0.1178\) |
| change by at most \(C(\lambda^3\Lambda^6t^{-1/2}+\lambda^2t)\) | OK: Proposition 14 is used at \(t\) and \(2t\le1\), and \(L_*(E)\) cancels |
| \(\le C(k_0^{-3/2}+\lambda^2)t\) for \(t\ge k_0\lambda^2\Lambda^4\) | OK |
| (7.9): \(m(t)\le Ct\), \(m(2t)\ge0.1t\) | OK: \(0.1\log2=0.0693\), so the error may be \(0.0406\,t\); a large \(k_0\) and a small \(\lambda\) are enough |
| \(N_\lambda([E-t,E+t])\le2m(t)\le Ct\), upper bound for all \(J\) | OK (\(\lvert J\rvert\le4\): at most four intervals of length 1) |
| rings: \(\sum_j\frac{4t^2}{(2^jat)^2}C2^{j+1}at=\frac{16Ct}a\); rest \(\le64t^2\) | OK: the upper bound is used at scales \(2^{j+1}at\in[k_0\lambda^2\Lambda^4,\frac12]\); in the rest \(\lvert u-E\rvert\ge\frac14\) |
| \(N_\lambda([E-at,E+at])\ge0.05t>0\) | OK |
| lower bound for all \(\lvert J\rvert\ge2at\) | OK (disjoint intervals of length \(2at\)) |
| gaps | OK with C1 and C2 |
| number of gaps | OK: total length \(\ge\frac{\lvert I\rvert}{C\Lambda^4}\) by Theorem 3 (3), each gap has length \(\le C\lambda^2\Lambda^4\). In fact \(\ge\frac{\lvert I\rvert}{C\lambda^2\Lambda^8}\) |
| dependence of the constants | OK: \(k_0,a,\lambda_0\) depend on \(c_\alpha,\delta\) only |

**Own test** (`audit-paper-bulk/c1_dos.c`, Green's function on an exact orbit, floating point): \(D(E,t)=\frac{m(t)}t\) divided by its value for \(\lambda=0\). Scan of \([-1.6,1.6]\) with one energy in every cell of length \(\frac{\lambda^2}4\) (\(\lambda=0.2\)), \(\frac{\lambda^2}2\) (0.1), \(\lambda^2\) (0.05), for the golden mean, \(\sqrt2-1\), \(e-2\), \(\sqrt[3]3-1\) (`c1_scan.txt`), and 300 energies at \(\lambda=0.025\) (`c1_dos.txt`).

| \(t/\lambda^2\) | 0.25 | 1 | 4 |
|---|---|---|---|
| all four frequencies: smallest and largest quotient | 0.71, 1.19 | 0.954, 1.035 | 0.985, 1.004 |
| negative control \(\alpha=10^{-10}\), \(\lambda=0.025\) | 0.013, 3.7 | 0.05, 2.6 | 0.20, 1.39 |

A gap of length \(5\lambda^2\) with centre near a tested energy would give a quotient of about 0.24 at \(t=\lambda^2\). There is none. So the corollary is confirmed, and at these couplings the true constants are close to 1. (For the negative control condition (1.3) holds only with \(c_\alpha<10^{-10}\), so there is no contradiction.)

### Fixes

**C1 (l. 739, first words of the proof; necessary, one sentence).** Old: `Let $|E|\le2-\frac\delta2$ and`. New:

```latex
By \eqref{eq:D} the number $\alpha$ is irrational. So the skew-shift is minimal, the spectrum of $H$ does not depend on $(x,y)$, and it is the support of $N_\lambda$. A gap is a component of its complement in $\R$. Let $|E|\le2-\frac\delta2$ and
```

**C2 (l. 751).** Old: `It also shows that no gap contains such an interval.` New:

```latex
It also shows that no interval $[E-at,E+at]$ with $|E|\le2-\frac\delta2$ is contained in a gap. A gap of length more than $4at$ that meets $[-2+\delta,2-\delta]$ would contain such an interval, because $at\le\frac\delta2$ for small $\lambda$. So the gaps that meet $[-2+\delta,2-\delta]$ have length at most $4at=4ak_0\lambda^2\Lambda^4$.
```

**C3 (l. 751, last sentence; optional).** Old: `the gaps have total length at least $\frac{|I|}{C\Lambda^4}\ge\frac{\lambda^2\Lambda^{11}}C$ in $I$.` New: `the gaps have total length at least $\frac{|I|}{C\Lambda^4}\ge\frac{\lambda^2\Lambda^{11}}C$ in $I$ by Theorem~\ref{thm:mean}(3), and each of them has length at most $C\lambda^2\Lambda^4$.`

## 2. "Limits of Theorem 3" (l. 122) and Remark 15

- The alternative and the number \(\Lambda^7/C\) are right.
- Threshold: \(\lambda^2\Lambda^{15}=4\) has the solution \(\lambda=1.335\cdot10^{-10}\); \(\lambda^2\Lambda^{15}\) has its only maximum at \(e^{-7.5}=5.5\cdot10^{-4}\) and is \(50.4\) at \(\lambda=0.2\). So "only if \(\lambda<1.4\cdot10^{-10}\)" is right.
- \(\alpha=0\): (7.5) holds for \(\alpha=0\) (the difference of the phases contains \((n-m)x\)). Remark 15 is right for \(\alpha=0\): Thouless formula for fixed irrational \(x\), the term of first order has mean 0, the term of second order needs only (7.5), the remainder is \(O_g(\lambda^3)\), and \(L\ge0\) allows to pass to \(\mathbf 1_I\). Direct check: near \(\kappa=\pi x\) the operator has a gap of first order, half width \(\eta=\frac\lambda{4\sin\kappa}\) in \(\kappa\), \(L=\sqrt{\eta^2-(\kappa-\pi x)^2}\), \(\int L\,d\kappa=\frac{\pi\eta^2}2\); the mean over \(x\) of both gaps gives exactly \(\int L_*\,dE\).
- Han, Lemm and Schlag, Section 1, say what is quoted: for irrational rotation number and coupling \(0<\lambda<1\) in their normalization (\(0<\lambda<2\) here) the exponent is 0 on the spectrum. I read the arXiv source.
- The operator for \(\alpha=0\) depends on \(x\), and so do its spectrum and its gaps. The text should say it (L2).

**L1 (l. 104, first sentence of 1.3).** Old: `For almost every fixed $\alpha$ and all small couplings we have only a result on means.` This is not true any more: Theorem 3 (2) and Corollary 16 are not on means of \(L\). New:

```latex
For almost every fixed $\alpha$ and all small couplings we have no lower bound for $L$ at single energies. We have a result on means, an upper bound at every energy, and bounds for the density of states at small scales (Corollary~\ref{cor:dos}).
```

**L2 (l. 122).** Old: `for irrational $x$ and $0<\lambda<2$ its exponent vanishes on the whole spectrum \cite[Section~1]{HLS}. So for $\alpha=0$ the mean value comes only from gaps.` New:

```latex
for every irrational $x$ and $0<\lambda<2$ its exponent vanishes on the whole spectrum of this operator \cite[Section~1]{HLS}. So for $\alpha=0$ and almost every $x$ the mean value comes only from the gaps.
```

**L3 (l. 122, last sentence).** Old: `Also note that $\lambda_0$ depends on $\alpha$ and is tiny: for $\lambda\le0.2$ there is an interval $I$ as in (1) only if $\lambda<1.4\cdot10^{-10}$.` The number \(\lambda_0\) is not computed; what is proved is that part (1) is empty for larger \(\lambda\). New:

```latex
Also note that $\lambda_0$ depends on $\alpha$ and is not computed, and that (1) and (3) are statements on extremely small couplings: for $\lambda\le0.2$ there is an interval $I$ as in (1) only if $\lambda<1.4\cdot10^{-10}$.
```

## 3. Corollary 2, step by step

| Step | Result |
|---|---|
| (6.1) \(N_\lambda(X)\le N_0(X)+Cm\sqrt\lambda\) | OK: \(N_0\) of an interval of length \(\lambda\) is at most \(\frac12\sqrt\lambda\), so even \(C=1\) |
| (a) \(q=1\), \(\varepsilon=\alpha\), \(A=\lambda/\sqrt\alpha\in[70,A_1]\), \(\alpha\le\frac{\lambda^2}{4900}\le\varepsilon_0\) | OK |
| (a) \(\lVert\frac{2\kappa}\pi\rVert\ge\rho\) means \(2\sin\frac{\pi\rho}2\le\lvert E\rvert\le2\cos\frac{\pi\rho}2\) | OK |
| (a) three intervals, \(N_0\)-mass \(2\rho\), \(N_\lambda\)-mass \(\le2\rho+3C\sqrt\lambda\le3\rho\) | OK, the outside of \([-2,2]\) is included |
| (b) Ishii–Pastur on the set \(\{L>0\}\supset[-2,2]\setminus\mathcal X_\rho(q)\) | OK |
| (c) \(\mathcal O_n\) is open and dense, \(\mathcal G=\bigcap_n\mathcal O_n\setminus\mathbb Q\) is a dense \(G_\delta\) set | OK. \(\varepsilon_0\) does not depend on \(p\); this is used |
| (c) \(\lambda\in[\lambda_1,2\lambda_1]\): \(\frac{70+n}2\le A\le70+n\), and \(\frac{70+n}2\ge70\) for \(n\ge70\) | OK |
| (c) error \(\le63(\frac{70+n}2)^{-2}\le\delta\); length \(4\pi\rho_n=\frac\pi{4n}<\frac1n\); mass \(\le\frac1{8n}+\frac1{2n}<\frac1n\) because \(2\lambda_1\le\lambda_n(q)\) | OK |
| (c) \(\lambda_1\le\frac1n\), \(n\) arbitrarily large | OK |

**Finding.** The set \(\mathcal G\) of the proof has Lebesgue measure 0, whatever \(\varepsilon_0\) is. The condition \(C(2q+3)\sqrt{\lambda_n(q)}\le\frac1{2n}\) gives \(q\,\varepsilon_n(q)\le(70+n)^{-2}(2nC(2q+3))^{-4}\). So \(\lvert\mathcal O_n\cap[0,1]\rvert\le2\sum_q(q+1)\varepsilon_n(q)\le C'n^{-6}\to0\). (With \(C=1\): \(1.1\cdot10^{-15}\) for \(n=70\).) Every \(\alpha\in\mathcal G\) has \(\lvert\alpha-\frac pq\rvert<q^{-5}\) for infinitely many \(\frac pq\), so \(\mathcal G\) has Hausdorff dimension at most \(\frac25\). The sentence "Part (c) says nothing about the measure of \(\mathcal G\)" is correct for the statement, but the author can say more, and a reader will take "dense \(G_\delta\)" for "typical".

**K1 (l. 101, first two sentences).** Old: `Part (c) says nothing about the measure of $\cG$. We do not claim it for almost every $\alpha$, because $\eps_0$ depends on $q$ in a way that we do not control.` New:

```latex
The set $\cG$ that we construct has Lebesgue measure $0$. So (c) is a statement on special frequencies, not on typical ones. For almost every $\alpha$ one would need Theorem~\ref{thm:main} with a lower bound for $\eps_0$ in terms of $q$, which we do not have.
```

**K2 (l. 562, before the end of the proof).** Add after "and $n$ can be chosen arbitrarily large.":

```latex
The set $\cG$ has measure $0$: the second condition on $\lambda_n(q)$ gives $q\,\eps_n(q)\le C'n^{-6}q^{-4}$ with an absolute constant $C'$, so the measure of $\mathcal O_n\cap[0,1]$ is at most $2\sum_q(q+1)\,\eps_n(q)\to0$ for $n\to\infty$.
```

**K3 (l. 45, abstract).** Old: `For a dense $G_\delta$ set of frequencies $\alpha$ there are arbitrarily small couplings` New: `For a dense $G_\delta$ set of frequencies $\alpha$, which has measure $0$ in our construction, there are arbitrarily small couplings`.
