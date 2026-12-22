# AUDIT 5 of P185: explicit constants inside \((-2,2)\) (Theorem D′)

22 December 2026. Hostile audit by an AI agent (Grok Bot using Grok Build). No human has checked this report. All times are UTC (system clock).

| Text | sha256 | Verdict |
|---|---|---|
| `AUDIT-4-bulk-A.md`, Section 7 (7.1 to 7.7), written by auditor A; copies `audit-explicit/AUDIT-4-bulk-A_frozen.md`, `audit-explicit/SECTION-7_frozen.md` | file `1aac8dd434f7a064702c80aa077212f5b69262b1133afdf8c581b95fcbebcc3a`, Section 7 alone `6902f9e9955d37b221bfa067c4137c46aab8a8a69398818b54f18e81c044f468` | **VALID WITH MINOR FIXES** (Section 7 below) |

It uses Lemma 1, Lemma 2, Section 2.3 and (4.1), (4.2) of `audit-bulk/CONSTRUCTOR-4-bulk_frozen.md` (sha256 `799255cb68085375335ff09be7ed2bb4f21d3ffa1facf3f43a954406521e21b9`). Two auditors have declared that text valid. My verdict is given these parts.

**Not covered:** the draft in `paper-bulk/`. Its file `part5.tex` announces a different and stronger statement (\(A\ge30\), error \(34A^{-5/2}\)) with a new proof. I have not checked it. This verdict must not be quoted for it.

## 1. Verdict: VALID WITH MINOR FIXES

Theorem D′ is right as stated in 7.1, with \(A_0=70\), \(63/A^2\) and \(23/A^2\). I derived every step again by hand and found no gap and no error. Every constant holds in my own interval arithmetic. No step of the proof has to be changed. The fixes concern four sentences outside the proof. The writer may use Theorem D′.

### The three most serious issues

1. **\(\varepsilon_0\) is not computed, and as the proof is written it is extremely small.** (7.3) asks for an absolute error \(\frac1{100}\) in matrices whose norm is about \(e^{s^2/4}\ge10^{132}\). So the constants 70, 63, 23 are explicit, but the range of \(\alpha\) is not. The numerical tests lie in the range of \(A\) only. They must not be called tests in the proved range (fixes F1, F2).
2. **Corollary E (c) in 7.7** needs \(n\ge70\) for the bound \(252/n^2\), because \(A\ge70\) is required (fix F3).
3. **Status.** The new part (Lemma 3′, Steps 1 to 4) was written by one AI agent and checked by one other. Lemmas 1 and 2 were checked by two. There is no independent reconstruction and no human check. The remark 7.10 (\(A^{-5/2}\)) is not proved and must not be printed as a result.

## 2. The sentence that may be printed

> Let \(p/q\) be a reduced fraction, \(0<\rho\le\frac14\) and \(A_1\ge70\); then there is an \(\varepsilon_0=\varepsilon_0(q,\rho,A_1)>0\) (not computed) such that for all real \(\alpha\) with \(0<|\alpha-\frac pq|\le\varepsilon_0\), all \(\lambda=A\sqrt{q\,|\alpha-p/q|}\) with \(70\le A\le A_1\), and all \(E=2\cos\kappa\), \(0<\kappa<\pi\), with \(\|2q\kappa/\pi\|\ge\rho\),
> \[
> -\frac{63}{A^2}\le\frac{L_{\alpha,\lambda}(E)}{L_*(E)}-1\le\frac{23}{A^2},\qquad L_*(E)=\frac{\lambda^2}{4(4-E^2)};
> \]
> in particular \(L_{\alpha,\lambda}(E)\ge0.98\,L_*(E)>0\).

Label: "AI-generated; audited, not independently reconstructed; not checked by a human."

The proof gives a little more, and this form may be printed in addition: under the same hypotheses
\[
-3.88\,q\,\bigl|\alpha-\tfrac pq\bigr|\le L_{\alpha,\lambda}(E)-L_*(E)\le1.397\,q\,\bigl|\alpha-\tfrac pq\bigr| .
\]
This is the last display of Step 4 and (7.10), multiplied by \(\frac1\ell=q\varepsilon\).

## 3. Which parts are needed

For (7.1): 7.2, 7.3, Lemma 3′ (b), (7.9), the part \(\tau=0\) of (7.10), Steps 1 to 4 of 7.6.

Not needed for (7.1): Lemma 3′ (a), the part \(\tau=1\) of (7.10), "Lemma 4 with constants", (7.2), and Lemmas 3 and 4 of the object. I checked the new ones among them too, and they are right.

## 4. Step-by-step table

"Own number" is my own computation (`x1_constants.py`, interval arithmetic, written before I opened the program of auditor A).

| Step | What I did | Own number | Result |
|---|---|---|---|
| 7.2, choice of \(T\) and \(\varepsilon_0\) | \(s\ge\frac A2\ge35\) and \(s\le s_1(q,\rho,A_1)\), so the interval is compact and Lemma 2 gives (7.3) for one \(T\). \(C_1\) in Lemma 1 does not depend on \(T\), so \(\frac{C_1}T\le\frac1{200}\) can be reached; then \(\varepsilon_0\) for the term \(C_{1,T}\sqrt\varepsilon\) | \(s'\ge34.65\); \(\iota\le2.01\cdot10^{-133}\) | OK |
| (7.5) | \(\cos(w+i\tau)=\cos w\cosh\tau-i\sin w\sinh\tau\); \(\log\lvert P\rvert=B\sin w\), \(\log\lvert Q\rvert=-\iota-2\tau-B\sin w\), \(\arg P-\arg Q=2s'\cosh\tau\cos w-\arg\kappa_1-2\Gamma\), \(\Gamma=w-\phi_0\) | relative error \(6\cdot10^{-399}\) (400 digits) | OK |
| Lemma 3′, length of the intervals | \(2s'\cosh\tau\) has to run through a full period | (a) \(6.350>2\pi\); (b) \(6.29>2\pi\) | OK |
| \((-1)^m2s'\cosh\tau\equiv P^*\) | true because \(-P^*\equiv P^*\) mod \(2\pi\) for \(P^*\in\{0,\pi\}\). It would be false for other \(P^*\) | | OK |
| \(\lvert D\rvert\ge1\) | \(\lvert f_1\rvert^2\ge e^{-2\tau-\iota}(2\cosh1-2)\); the quotient \(-\log(1-x)/x\) increases | \(.3995\); \(.4243\); quotient at \(\frac1e\): \(1.24681\) | OK (F4) |
| \(\lvert D\rvert<1\): \(\lvert\sin w\rvert\le t_\tau\) | from \(\lvert2B\sin w+2\tau+\iota\rvert<1\); \(t_\tau\) decreases because \(\tanh\tau\le\tau\) | | OK |
| bound for \(r\) | \(1-\cos\delta\le\frac{\delta^2}2\); both signs of \(m\); (7.8) uses \(\cos(P^*+\beta)\ge0\) and \(r_\tau\le\frac\pi2\) | (a) \(.4831\), (b) \(.7432\), both \(<\frac\pi2\) | OK |
| (b): monotone in \(u\) | \(s'\delta_\tau^2\le(\delta^*/u)^2\); \(\delta^*/u\) increases because \(\arcsin(t)/t\) and \(\frac12+u+\frac\iota2\) increase | \(\lvert f_1\rvert^2\ge.2525>\frac14\) | OK |
| (7.6) for \(\lvert D\rvert\le1\) | lower bound of \(g\) on three intervals | \(.2901,\ .1638,\ .0657\) | OK |
| (7.9) | \(M_\pm\) are bounded entry by entry by rank one matrices of norm \(2\lvert a\rvert\cosh\tau\); \(\lvert\operatorname{Im}\zeta\rvert=s'\sinh\tau\lvert\sin w\rvert\) | largest \(\lVert T_K\rVert/U_K\) in 400 random cases: \(.968\) | OK |
| (7.10) | \(.01+2\log(2\cosh1)\), \(1.01\sinh1\), \(.01+2\log2\) | \(2.2639\), \(1.18695\), \(1.39629\) | OK |
| Lemma 4 with constants | \((1+X)^{-1/2}(X-1)\) increases; the cone closes with \(.39\) | \(.3986\); logarithm \(-.9757\); errors \(6.4+1.3+.04\le12\) | OK |
| (7.2) | the quotient \(\frac{p+\tau q}{1-\tau}\) increases, at \(\frac12\) it is \(2p+q\); so the division by \(1-\tau\) is right | \(5.2314\le5.24\) | OK |
| Step 1: \(p_K\), neighbours | \(\mathcal C_{K+1}\) is to the left of \(\mathcal C_K\) (\(c_K\) decreases in \(K\)). So \(T_{K+1}\) acts first and \(\ell_K\) meets \(\mathbf e_{K+1}\). \(\lvert p_K\rvert\ge e^{2\tau-\iota}-1\ge\tau\) | | OK |
| Step 1: (7.11) | (4.1) and (4.2) are exact identities. All three errors are divided by \(\lvert a_3Gf_1\rvert\) with \(\lvert p_K\rvert\ge\tau\), \(\lvert f_1\rvert\ge\frac12\). The induction closes | exact test with errors of the full allowed size: \(\lVert\mathbf r'\rVert\le3\cdot10^{-67}\omega\), \(\lvert\eta_K\rvert\le3\cdot10^{-67}\) | OK |
| Step 1: start vector | \(\mathbf e_{K_0+1}\) is defined although \(\mathcal C_{K_0+1}\) is not used. Loss \(\log(\lVert\mathbf e_{K_0+1}\rVert\cdot2)\) | \(\le1.34\le2\) | OK |
| Step 1: mean over \(y\) | see 5 (4) | | OK |
| Step 1: end | incomplete cells and the change of variables cost \(O(1)\) for fixed \(\varepsilon\); \(N/n\to\frac1\ell\). Fatou is not needed | | OK |
| Step 2: mean of \(\frac{\lvert D\rvert}2\) | the substitution \(w\to-w\) turns \(\lvert X+c\rvert\) into \(\lvert X-c\rvert\) up to the sign inside | | OK |
| Step 2: mean of \(e^{-\lvert D\rvert}\) | density \(\le\frac2{\sqrt3\pi}\) on \(\lvert t\rvert\le\frac12\); \(\int e^{-\lvert2Bt+c\rvert}dt=\frac1B\); measure \(\frac23\) of the rest; \(B\ge\sqrt{33}\) | \(.40087\le.401\); \(1.25\cdot.401=.50125\) | OK |
| Step 3 | (7.9) at height \(2\tau\le.9402<1\) | | OK |
| Step 4: convexity | \(\mathcal L(\tau)\le\frac12(\mathcal L(0)+\mathcal L(2\tau))\). The terms add up to (7.13): \(4\tau-2\tau=2\tau\); \(3\iota\) is in \(10^{-49}\) | | OK |
| Step 4: numbers | \(\sinh(x)(\cosh x-1)/x^2\) increases; \(\tau-\log\cosh2\tau\) first increases, then decreases | \(2.30446\); \(.08109\); \(.17452\); sum \(3.8759\le3.88\) | OK |
| (7.1) | \(s\ge\frac A2\) | \(62.08\le63\); \(22.352\le23\); \(\frac{63}{4900}=.01286\le.02\) | OK |

The number 3.88 has some room: the right side of (7.13) is at least \(\frac{s^2}4-3.61\) for \(s'\ge33\), and it tends to \(\frac{s^2}4-2\log2-.01\) for \(s'\to\infty\) (`x10_slack.txt`).

## 5. Answers to the places of attack

**(1) Formula (7.5).** Right, with \(\beta=2\phi_0-\arg\kappa_1\) and \(-2w\). The term \(-2w\) comes from \(-2\Gamma=-2w+2\phi_0\). So \(2\phi_0\) sits in \(\beta\). If one wrote \(-2\Gamma\) and the same \(\beta\), the formula would be wrong. The conventions \(s'=s|F_T|\), \(\phi_0=\arg F_T\), \(f_1=e^{i\zeta}+\kappa_1e^{2iz}e^{-i\zeta}\) are those of the object.

**(2) Lemma 3′.** Right. The interval in (b) is long enough by \(6.29-6.2832=.0068\). This is small, but it is an exact inequality (\(2.7^2-1=6.29\)). In (b) the bound \(\frac12\) for \(|f_1|\) has little room in the proof (\(.2525\) against \(.25\)), but in my search the smallest value was \(.879\).

One point is essential and is not said in the text: **\(\tau\) is chosen from \(\beta\), and one \(\tau\) has to serve all cells. So \(\beta\) must be the same for all cells \(K\).** This is true by (2.6) of the object: there is one \(\kappa_1\) for all \(K\), although the Gauss sums depend on \(K\). I tested it on the original operator, see 6.

**(3) 7.5.** Right. The first version is not needed for (7.1).

**(4) 7.6.** Right.
- *Mean over \(y\).* For fixed \(x\) the cells \(\mathcal C_K\) do not depend on \(y\), because \(c_K=\frac12-\frac{\xi+K}{q\varepsilon}\) contains only \(x\). \(\Gamma_K=2\pi y+\)const, so \(z_K^++z_{K+1}^-=4\pi y+2i\tau+\)const with real constants.
- *Jensen.* \(\int_0^1\log|1+ce^{-4\pi iy}|dy=\log^+|c|\), here \(|c|=e^{2\tau-\iota}>1\). So the mean is \(2\tau-\iota\).
- *Slopes, second check.* The slope of \(\ell\mathcal L\) at large heights is an integer times \(\tau\) up to the zeros of \(f_1\). The terms \(2\tau\) from \(p_K\) and \(-\tau\) from \(f_1\) agree with this.
- *Uniformity.* The error in (7.11) is the same for all \(x,y,K\), because Lemma 1 is.

**(5) Order of the quantifiers.** \(q,\rho,A_1\to C_1\to T\to C_{1,T}\to\varepsilon_0\); after that \(p/q,\alpha,A,E\); after that \(\beta\) and \(\tau\). The height \(\tau\) may depend on \(\varepsilon\), because \(\arg\kappa_1\) contains phases that depend on \(\varepsilon\). This is harmless: Lemma 1 holds for all \(|\tau|\le1\) with the same \(\varepsilon_0\), and the limit \(n\to\infty\) is taken for fixed \(\varepsilon\). Nothing is used as uniform in \(A\in[70,A_1]\) that is not proved. The convergence of \(|a_T|\) and the constants \(C_1\) are uniform only on compact intervals of \(s\). This is the reason why \(\varepsilon_0\) depends on \(A_1\), and the text says so. The convexity argument needs \(\mathcal L\) at the three heights for the same \(\varepsilon\) only.

**(6) Corollary E.** See Section 8.

**The six points in 7.9.** 1: (1). 2: (2). 3: (4). 4: (5). 5: yes, \(2\tau\le.9402\). 6: all 53 inequalities of `explicit_iv.py` are true, and they are the right ones; I compared them with my own list of 61.

## 6. Computations

All programs are in `audit-explicit/`. One core, each run under 20 minutes.

1. `x1_constants.py`: 61 inequalities in interval arithmetic (60 digits), 0 false.
2. `x2_model.py`: the matrices \(M_\pm\), \(T_K\) with 400 digits, 400 random cases. (7.5), (4.1), (4.2) hold up to rounding. (7.9) holds. (7.11) with a perturbation of norm \(\frac1{100}\) and a start error of norm \(\omega\) holds with much room.
3. `x3_lemma3.py`: search for a counterexample to Lemma 3′. \(33\le s'\le5000\), 28 values of \(\beta\) with \(\pm\frac\pi2\) included, all admissible \(\tau\) in (b), 16516 cases. A \(\tau\) always exists. Smallest \(|f_1|\): \(.847\) in (a) (proved \(.6\)), \(.879\) in (b) (proved \(.5\)). (7.6) and Step 2 always hold. \(B\) times the mean of \(e^{-|D|}\) is at most \(.321\) (proved \(.401\)).
4. `x4_model_growth.py`: products of 60000 matrices \(T_K\) for \(s=35\) to \(44\). The growth at \(\tau\) agrees with the formula of Step 1 up to \(7\cdot10^{-5}\). The growth at \(2\tau\) is at least \(1.1\) below (7.12). The growth at 0 is between \(-.09\) and \(+.07\) (minus \(\frac{s^2}4\)), so (7.13) holds with a margin of at least \(1.39\).
5. `x5_operator.c`, `x6_cell.py`, `x8_beta_per_cell.py`: exact cell matrices of the original operator (phases exact modulo \(2^{-64}\)).
@@X6@@
6. `x9_growth.py`: growth of the original operator at the heights \(0,\tau,2\tau\).
@@X9@@
7. Copies of `explicit_iv.py` and `explicit_mc.py` (folder `rerun/`): the output is identical to his output, 53 inequalities, "ALL OK".

The computations are floating point except 1. They are tests and not part of the proof.

## 7. Fixes

None of them changes a step of the proof.

**F1 (7.7, third item; and the paper).** Old: "F3 becomes: "\(\varepsilon_0\) is not computed"." New: "F3 becomes: "\(\varepsilon_0\) is not computed. The proof as written gives only an extremely small value, because Lemma 1 is used with an absolute error \(\frac1{100}\), while the norm of the cell matrix is about \(e^{s^2/4}\).""

**F2 (7.8, third item; and the paper).** Old: "inside the range of Theorem D′". New: "for values of \(A\) in the range of Theorem D′. (It is not known whether these \(\varepsilon\) are below \(\varepsilon_0\).)"

**F3 (7.7, second item, part (c)).** Old: "(c): the error is at most \(\frac{252}{n^2}\)." New: "(c): for \(n\ge70\) and \(\frac{70+n}2\le A\le70+n\) one has \(A\ge70\), and the error is at most \(\frac{63}{A^2}\le\frac{252}{(70+n)^2}\le\frac{252}{n^2}\)."

**F4 (7.4).** Old: "at \(x=e^{-1}\) it is \(1.2469\)". New: "at \(x=e^{-1}\) it is \(1.2468\ldots\)". (Harmless.)

**F5 (7.4, recommended).** After "We take this \(\tau\)." add: "By (2.6) the number \(\kappa_1\), and so \(\beta\), is the same for all cells \(K\). So one \(\tau\) serves all cells. It may depend on \(\varepsilon\)."

*A remark on F1, not needed for the theorem.* An error \(\delta|a|^2\) with \(\delta\) small compared with \(\tau^2\) would be enough in Step 1, at a cost of about \(10\,\delta/\tau^2\) per cell. This would need Lemma 1 with a relative error. I have not worked it out.

## 8. Corollary E with the new constants

- **(a)** For \(q=1\), \(0<\rho\le\frac14\), \(A_1\ge70\) there is \(\lambda_0>0\) such that for all \(\lambda\in(0,\lambda_0]\) and all \(\alpha\in[\frac{\lambda^2}{A_1^2},\frac{\lambda^2}{4900}]\): \(L(E)\ge0.98\,L_*(E)\ge\frac{\lambda^2}{17}\) for \(2\sin\frac{\pi\rho}2\le|E|\le2\cos\frac{\pi\rho}2\). Reason: \(1-\frac{63}{4900}\ge.98\), \(L_*\ge\frac{\lambda^2}{16}\), \(\frac{.98}{16}=.06125\ge\frac1{17}\). Here \(\lambda_0\le70\sqrt{\varepsilon_0(1,\rho,A_1)}\). The statement on the density of states (at least \(1-3\rho\)) needs in addition the smallness of \(\lambda_0\) from the proof of the object. This part does not change.
- **(b)** holds with \(A_0=70\). It uses only \(L>0\) and the theorem of Ishii and Pastur.
- **(c)** holds with \(A^{(n)}=70+n\) and the text of F3. The rest of the proof (the set \(\mathcal G\), the lengths) does not change.
- In the introduction "rate \(\frac1\ell(\frac{s^2}4-O(1))\)" is right for the *mean* growth. The pointwise (uniform) rate at these heights is not \(\frac{s^2}4-O(1)\)-sharp and is not claimed.

## 9. What I did not check

- Lemmas 1 and 2 of the object as a full audit. I read their proofs again for the uniformity in \(|\tau|\le1\), the independence of the \(\chi_i\) from \(K,x,y,\tau\), and the independence of \(C_1\) from \(T\), and I saw no problem. The result of two other auditors is used.
- Everything in `paper-bulk/`.
- Priority. Section 7 makes no claim on the literature.
- The remark 7.10. I used it nowhere.

## 10. Files

`audit-explicit/`: frozen copies, `hashes_start.txt`, `x1` to `x10` with outputs, `rerun/`. No file of another agent was changed. No git.
