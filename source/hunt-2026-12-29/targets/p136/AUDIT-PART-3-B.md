*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The remarks R1 to R3 are carried out in `NOTE-PART-3.md`. sha256 of the original report: 022d4c4f1843d3b1363716fcb2f86160424db7eda32e4c18aea4f85a26142651.*

# Audit B of `NOTE-PART-3.md` (Theorem 7): Sections 15.7–15.10 and the table of exponents in Section 18

Object: the first version of `NOTE-PART-3.md`, 68020 bytes, sha256 `d6c18251a426b93ce8cd5b77414d1a01e9c9fdd086be165f5dd96e7d4d8b5a99` (checked).
Date: 30 December 2026. Sections 15.1–15.6 are taken as given (they are the part of the other auditor); I checked only that they are used with the correct hypotheses. I read no other report on this text.

Notation: $`\Lambda=\Lambda_*`$, $`L_1=w^{-1/2}`$, $`\phi`$ = angle between the curve and $`v_i`$.

## 1. Verdicts

| item | verdict |
|---|---|
| 15.7: use of Lemma 10.2, (15.26)–(15.29) | VALID |
| Lemma 15.2 | VALID |
| Lemma 15.3 | VALID |
| (15.33)–(15.35) | VALID |
| Lemma 15.4 (barrier) | VALID |
| Lemma 15.5 (test curves) | VALID |
| Lemma 15.6 (minimal curves) | VALID |
| 15.10, Step 1 (interior minimum) | VALID |
| 15.10, Step 2 (the concatenation is an orbit) | VALID |
| Table of exponents, Section 18 | VALID |
| **The part as a whole** | **VALID** |

What is proved in this part, given 15.1–15.6: for all small $`\varepsilon`$ with $`\Omega(\varepsilon)\le\varepsilon^{-1/10^4}`$ the truncated system (15.10) has a solution on the energy surface $`\mathsf H=\frac18`$ which follows all edges $`0,\dots,N`$, with $`|p-\mu_iv_i|\le\varepsilon^{1/4}`$ on the edge $`i`$ and with total $`\sigma`$-length $`\le C4^m`$. Smallness of $`\varepsilon`$ is absolute in this part.

## 2. Findings

I found no error, no gap and no missing hypothesis. No correction is needed.

*Outcome of the last reading.* After all experiments I read 15.7–15.10 and Section 18 once more from the beginning and recomputed every inequality by hand, together with the places in 15.4–15.6 and in the companions which are used ((15.7), (15.11)–(15.13), (15.15)–(15.17), (15.21)–(15.25), Lemma 10.2 with its proof, and the signs in (15.9)). Nothing new was found; the verdicts did not change.

Four remarks, all optional:

* **R1** (proof of Lemma 15.6(b); presentation). "$`\max|p-\hat p|^3\le C\int|p-\hat p|^2d\sigma`$" uses that the $`\sigma`$-length is $`\ge1`$ and $`|p-\hat p|\le2`$. Both are stated, the step is not. Possible text: "If $`f\ge0`$ has the Lipschitz constant 1 and the maximum $`M\le2`$ on an interval of length $`\ge1`$, then $`f\ge M/2`$ on an interval of length $`\ge M/4`$, so $`\int f^2\ge M^3/16`$."
* **R2** (Step 2; presentation). "Short" can be made explicit: by Lemma 15.6(b) the arc between $`a,b\in\hat\gamma`$ has $`\sigma`$-length $`\le12|z(a)-z(b)|\le12|a-b|`$, so Euclidean length $`\le6.3|a-b|`$; a curve from $`a`$ to $`b`$ with smaller $`ℒ`$ has length $`\le\frac{0.51}{0.49}\cdot6.3|a-b|`$.
* **R3** (Section 18, item 7; explanation only). The precise reason for replacing the whole block is: if only $`\xi_{i_0}`$ were replaced, the upper bound for the new sum would contain $`E_+(\xi_{i_0\pm1})`$ of bad neighbours, which can be as large as $`C_6w^{1/2}(\Lambda^4/100+1)`$, much more than the barrier $`w^{1/2}\Lambda^{-3}`$ at $`i_0`$.
* **R4** (a list of delicate points which the author had made for the auditors, not part of the text). It says that the tightest inequalities compare $`C(m+1)`$ or $`C(m+1)^2`$ with one power of $`\Lambda`$. In the proof of Lemma 15.4 $`C(m+1)`$ is compared with $`\Lambda^{1/2}`$. This is covered by (15.7) with $`C^2`$, as the text says.

## 3. Line-by-line verification

**Quotations.** Lemma 10.2 of Part 2 is restated correctly. Its proof needs: $`\partial D_x`$ is a smooth hypersurface with positive curvature which depends smoothly on $`x`$, $`0`$ is an interior point, and the metric is complete. All this follows from (15.13) and (15.26). The metric is not symmetric; the text respects the orientation everywhere ($`\iota=\pm1`$ in Lemma 15.4, the order of the points in Step 2). The signs in (15.9) agree with (10.8) and with the conventions of Part 1 ($`i\dot u_n=\partial H/\partial\bar u_n`$, $`u_n=\sqrt{I_n}e^{-i\theta_n}`$, so $`\dot\theta=\partial_IH`$, $`\dot I=-\partial_\theta H`$).

**(15.27)–(15.29).** Every mode is in at most $`C`$ harmonics, so $`|\sum\nabla w_k|\le C(m+1)^{1/2}\varepsilon^2`$, and there are at most $`C(m+1)`$ harmonics; this gives (15.27). In (15.28) $`h_i`$ and $`h_{i-1}`$ may contain different terms (levels that change between slow and fast); this costs only the second term. The corrector: $`|\chi_i|\le C(m+1)w\Lambda^3/\omega_f=C(m+1)w^{1/2}\Lambda^{-37}`$, $`|\nabla\chi_i|^2\le C(m+1)w\Lambda^{-74}`$ (vectors of different cells are orthogonal), $`|D^2\chi_i|\le Cw^{1/2}\Lambda^{-37}`$.

**Lemma 15.2.** $`\nabla h_i(p_i)=\mu_iv_i`$ exactly, and $`\mu_iv_i\cdot\nabla\chi_i=-\sum_{𝒪}w_k(p_i)\cos k\cdot x`$ for all $`x\inℍ`$. So the oscillating terms cancel identically at first order, not only on the edge. Remaining errors:

* first order: $`\frac C{g\rho}|w_k||\nabla\chi_i|\le\varepsilon^{1/2}|w_k|`$; second order: $`C|\nabla\chi_i|^2`$; together $`\le w\Lambda^{-70}`$;
* slow amplitudes: at all modes of the four tent harmonics the components of $`v_i`$ are $`0`$ or $`\pm\beta_{i,j}`$, so $`|p_{i,\nu}|/J^0_\nu\le C\Lambda\omega_f+C\Lambda^{102}\varepsilon^2\le\varepsilon^{1/2}`$. The large components $`y_{j+1}`$ and $`2^{-j}z`$ of $`v_i`$ sit on the patterns $`\gamma_j,\zeta_j`$, whose modes do not occur in the tent harmonics;
* terms linear in $`|Q|`$: $`Cw\Lambda^3(m+1)^{1/2}|Q|\le c_2\lambda_*|Q|^2+C(m+1)w\Lambda^{-92}`$.

For $`|Q|\le\frac14`$ all signs are as claimed; (15.31) is correct. Part (b) is correct for all $`x`$.

**Lemma 15.3.** All numbers in the proof are correct (checked by hand and with interval arithmetic), including the choice of $`\tau`$, the bound $`|\tau|\le\frac1{10}`$ and the three cases. A second proof is in Section 5.2.

**(15.33)–(15.35).** Correct; $`\nabla\chi_i`$ is an exact gradient, so its contribution is a boundary term. Errors linear in $`p-p_i`$ occur only through $`\mathsf r=\partial_p\mathsf H(\hat p_i,x)-\mu_iv_i`$ with $`|\mathsf r|^2\le e`$.

**Lemma 15.4.** Correct for every curve of length $`L_1`$. No closeness to a straight line is assumed: $`|\gamma(s)-(\mathsf g+\xi+\iota s\hat n_i)|\le(2L_1ℐ)^{1/2}`$ follows from Cauchy–Schwarz, and if $`ℐ`$ is large there is nothing to prove. The three elementary facts and (15.38) are correct, the latter for all speeds $`b'`$. The identity $`\big||y_{j+1}|-|y_j|\big|=\min|y_{j+1}\pm y_j|`$ and $`y_{m+1}=0`$ give the telescoping. $`c_5`$ is chosen after the absolute constant in (15.37). A second proof is in Section 5.1.

**Lemma 15.5.** Every term was recomputed: $`\int|\tau|^2`$, $`\int\sin^2\phi`$, $`\int\langle𝒮Q,Q\rangle`$, the potential ($`C(m+1)w\Lambda^3L_1|y|^2\le w^{1/2}\Lambda^4|y|^2`$ and the $`Q`$-part with the factor $`\Lambda^{-95}`$), the linear term ($`w^{1/2}\Lambda^{-69}`$), and $`e\,\mathsf l\le w^{1/2}\Lambda^{-31}`$. The hypotheses $`|Q|\le\frac14`$, $`\cos\phi\ge\frac12`$ of (15.35) hold on the test curve.

**Lemma 15.6.** (a) The first-exit argument is correct: gain $`cw^{1/2}\Lambda^{49}`$, loss on the rest of the curve $`\le w^{1/2}\Lambda^{38}`$, available excess $`\le w^{1/2}\Lambda^5`$. (b) (15.40) uses $`\mathsf H(\hat p,x)\le\mathsf E+e`$, which is allowed since $`|Q|<\frac14`$ by (a). Then $`|p-\hat p|\le C(\varepsilon\Lambda^5)^{1/3}\ll\varepsilon^{1/4}`$.

**Step 1.** By maximality the neighbours of the block are good or equal to $`\xi_0=0`$, $`\xi_{N+1}=0`$. Only the $`n+1`$ edges $`i_--1,\dots,i_+`$ change; each bad index of the block is an end of two of them, and the two arcs of length $`L_1`$ on one edge are disjoint. The summation by parts is correct. I confirm the lower bound for old sum minus new sum,
```math
w^{1/2}\big[2\Lambda^{-3}+2(n-1)\Lambda^{-27}-2\Lambda^{-7}-2n\Lambda^{-31}-2(n+1)\Lambda^{-30}-4(n+1)\Lambda^{-36}\big] >0 .
```

**Step 2.** Correct. $`z`$ is strictly increasing on $`\gamma_{i-1}`$ and $`\gamma_i`$, so the section is met in one point, and every uniformly close curve meets it in a point $`x^*`$ near $`\mathsf g_i+\xi_i`$. By Step 1 $`x^*-\mathsf g_i\in𝒢`$. The inequality for $`ℒ(\gamma^*)`$ uses the global distance $`\mathsf d`$. Together with R2 this gives the hypothesis of 15.7(ii).

**Table in Section 18.** All six rows agree with the text. I also redid 58 comparisons of powers from 15.4–15.11 in exact rational arithmetic over the whole range of $`\rho^{-1}\le\Lambda`$, $`(m+1)^2\le\Lambda`$, $`\Lambda^{10^4/3}\le\varepsilon^{-1}`$: no failure.

## 4. Answers to the special questions

**(a) 15.7.** Threshold: the argument works for every separating value between about $`w^{1/2}\Lambda^{36}`$ and $`\varepsilon^{1/2}\Lambda^{-2}`$; $`\omega_f=w^{1/2}\Lambda^{40}`$ is well inside, so levels with $`\beta_{i,j}`$ close to $`\omega_f`$ on either side are harmless. A level may be slow on one edge and fast on the next; each edge uses its own functional $`ℐ_i`$. Between two edges only $`p_i`$ has to match, up to (15.28); the boundary terms $`\chi_i`$ are simply bounded by their size. All sums over levels give at most $`(m+1)^{3/2}`$, or $`(m+1)^4`$ in $`\lambda_*`$ and in the barrier; all are covered by (15.7).

**(b) 15.8.** The lower bound holds for arbitrary curves. In units of $`w^{1/2}`$ the chain of comparisons is: barrier at $`\partial𝒢`$ $`\Lambda^{-3}`$ against $`E_+`$ of the good neighbours $`\Lambda^{-7}`$; barrier outside $`𝒢'`$ $`\Lambda^{-27}`$ against corner gain $`\Lambda^{-31}`$, test curve error $`\Lambda^{-30}`$, corrector $`\Lambda^{-36}`$. The smallest margin between competing terms is $`\Lambda^{-3}`$.

**(c) 15.9, 15.10.** The minimum exists ($`ℱ_*`$ is continuous, $`𝒢`$ is compact) and is not on the constraints. There is no induction, and only one block is replaced. Adjacent bad corners are in the same block. Two different blocks are separated by at least one good index, and the other block is not touched. At the ends the neighbour is $`\xi_0=0`$ or $`\xi_{N+1}=0`$ with $`E_+=0`$. If all corners are bad, all $`N+1`$ edges change and the inequality is the same with $`n=N`$.

**(d) Number of edges.** No error is summed over all edges. Errors are proportional to the number of changed edges and are compared with a gain that is proportional to the same number. Lemma 15.6(b) is proved edge by edge, so $`|p-\mu_iv_i|\le\varepsilon^{1/4}`$ does not deteriorate along the chain. The time is a plain sum: $`\sigma_1\le(N+1)C2^m\le C4^m`$.

**(e) Order of the constants.** $`c_2`$; then $`c_3,C_3`$; then $`c_4,C_4`$; then $`c_5`$ and $`C_6`$; all absolute. $`\varepsilon`$ is chosen last. "Small $`\varepsilon`$" enters only through $`\Lambda\ge\ell^3\to\infty`$ and $`\Lambda\le\varepsilon^{-3/10^4}`$, so it is uniform in $`i`$, in the block, in the types of the levels and in $`\omega`$. No constant is used before it is chosen.

**(f) Numerical attacks.** See Section 6. The chain could not be broken in the range where the inequalities of the text hold. It breaks in the model in two cases, as it should: when $`2^{-m}`$ is not small against $`w^{1/2}`$ (the corner gain wins against the barrier), and when $`𝒮`$ is not stiff against $`w`$ (then the network of lines is no longer the set of maxima of the potential). In the text $`2^{-m}\le w^{1/2}\Lambda^{-32}`$ and $`𝒮\ge\lambda_*=w\Lambda^{98}`$.

## 5. Second derivations

### 5.1 Lemma 15.4, second claim (the step I consider most critical)

Direct proof, without contradiction and without (15.38). Let $`\xi=v(0,y)+Q_0\in𝒢`$, $`r=|y|_\infty\ge\Lambda^{-6}`$, $`ℐ=ℐ_i(\gamma)`$, $`\eta=L_1ℐ`$, $`\delta=(20\eta)^{1/2}`$. By Cauchy–Schwarz every phase $`k\cdot\gamma(s)`$ with $`|k|^2\le10`$ differs by at most $`\delta`$ from its value on the straight line $`\mathsf g+\xi+\iota s\hat n_i`$.

1. *Pigeonhole.* Let $`\kappa=\max_{0\le j\le m}\big||y_{j+1}|-|y_j|\big|`$, attained at $`j`$. Since $`y_{m+1}=0`$, $`\kappa\ge r/(m+1)`$. Let $`a=\varsigma_j\cdot\xi`$, $`b=\varsigma_j'\cdot\xi`$. As $`|y_{j+1}\pm y_j|\ge\kappa\ge\Lambda^{-7}`$ and $`|Q_0|\le\Lambda^{-24}`$, we have $`\kappa':=\kappa/2\le|a|,|b|\le\frac14`$.
2. *Large deviation.* If $`\delta>\kappa'/8`$, then $`\eta\ge\kappa'^2/1280\ge0.3\,\kappa'^4`$, because $`\kappa'\le\frac1{20}`$. From now on $`\delta\le\kappa'/8`$.
3. *The constant phase.* $`\varsigma_j\cdot\gamma(s)`$ has modulo $`2\pi`$ a modulus in $`[\frac78\kappa',\frac14+\frac18\kappa']`$, so $`1-\cos\varsigma_j\cdot\gamma\ge0.3\,\kappa'^2`$ on the whole arc. If $`j`$ is fast, $`ℐ\ge0.3\,w^{1/2}\kappa'^2`$.
4. *The moving phase, $`j`$ slow.* Let $`B`$ be the set of $`s\in[0,L_1]`$ with $`\mathrm{dist}(b+sb',2\piℤ)<\kappa'/4`$. If $`|b'|L_1\le\frac34\kappa'`$, then $`B=\emptyset`$. Otherwise $`B`$ consists of intervals of length $`\le\kappa'/(2|b'|)`$, and each is preceded by its own gap of length $`\ge3\kappa'/(4|b'|)`$: the first one because $`|b|\ge\kappa'`$, the others because $`2\pi-\kappa'/2\ge\frac34\kappa'`$. Hence $`|B|\le\frac{1/2}{1/2+3/4}L_1=0.4L_1`$. Outside $`B`$ the phase $`\varsigma_j'\cdot\gamma`$ has distance $`\ge\kappa'/8`$ from $`2\piℤ`$, so $`1-\cos\varsigma'_j\cdot\gamma\ge\kappa'^2/160`$.
5. *Conclusion.* $`ℐ\ge w\cdot0.6L_1\cdot0.3\kappa'^2\cdot\kappa'^2/160\ge10^{-3}w^{1/2}\kappa'^4`$. In all cases
```math
ℐ_i(\gamma)\ge6\cdot10^{-5}\,w^{1/2}\Big(\frac r{m+1}\Big)^4\ge6\cdot10^{-5}\,w^{1/2}\Lambda^{-2}r^4 .
```

This is uniform in $`i`$, in the speeds, in the types of the levels and in the curve. $`\square`$

*First claim, second view.* Since $`|\nabla\mathsf N(Q)|^2=4\langle𝒮Q,Q\rangle`$ and $`v_i\cdot\nabla\mathsf N(Q)=0`$, the function $`\pm\frac12\mathsf N(Q)`$ is a subsolution for the integrand $`(1-\cos\phi)+\langle𝒮Q,Q\rangle`$. This is (15.36).

### 5.2 Lemma 15.3 without case distinctions

Let $`\eta=\varepsilon^{3/2}`$, $`\hat p=\hat p_i(x)`$, $`b=\partial_p\mathsf H(\hat p,x)=M\hat n+\mathsf r`$. By (15.13), $`(1-\eta)\mathrm{Id}\le\partial_p^2\mathsf H\le(1+\eta)\mathrm{Id}`$. So $`D_x-\hat p`$ lies between the sets $`\{d:b\cdot d+\frac\kappa2|d|^2\le G\}`$ with $`\kappa=1+\eta`$ (inner) and $`\kappa=1-\eta`$ (outer). These are balls with centre $`-b/\kappa`$ and radius $`(|b|^2+2\kappa G)^{1/2}/\kappa`$. Taking support functions,
```math
S_{1+\eta}\leℒ(x,v)-\hat p\cdot v\le S_{1-\eta},\qquad S_\kappa=\tfrac1\kappa\big[(|b|^2+2\kappa G)^{1/2}-|b|\big]+\tfrac1\kappa|b|(1-\cos\phi_b),
```
where $`\phi_b`$ is the angle between $`v`$ and $`b`$. As $`|b|\approx\frac12`$ and $`|G|\le10^{-3}`$, the first bracket is $`\ge cG^+-CG^-`$ and $`\le CG^+`$. Since $`1-\cos\phi=\frac12|v-\hat n|^2`$ and $`\big|\frac b{|b|}-\hat n\big|\le C|\mathsf r|`$, we have $`1-\cos\phi\le2(1-\cos\phi_b)+C|\mathsf r|^2`$ and the same with $`\phi,\phi_b`$ exchanged. With $`|\mathsf r|^2\le e`$ this gives (a), and for $`\cos\phi\ge0`$, where $`1-\cos\phi\le\sin^2\phi`$, it gives (b). $`\square`$

## 6. Numerical attacks (own programs; evidence, not proof)

The programs and their outputs are in `checks/part-3-audit-b`.

| program | what was tried | result |
|---|---|---|
| `lemma152.py` | $`G_i(x)`$ with the true harmonics ($`m=3,5,6`$), 110 digits, 9 configurations, including levels near the threshold ($`\beta_{i,j}/\omega_f`$ from 0.78 to 1.8) | error against the main terms $`\le0.011\times`$ the explicit remainder |
| `jointmetric.py` | true metric $`ℒ(x,v)`$ with momentum dependent coefficients and truncation, $`m=2,3,5`$, 500 random $`(x,v)`$, 60 digits | (15.34) holds with quotient $`\ge0.5`$, (15.35) with quotient $`\le2`$ |
| `lemma154.py` | minimization of $`ℐ_i`$ over curve, start point, speeds, codes and types, $`m\le8`$ | $`ℐ_i\ge0.023\,w^{1/2}r^4`$ in all runs; the lemma needs $`c\,w^{1/2}\Lambda^{-2}r^4`$ |
| `corner2d.py` | one slow resonance, corner between two consecutive directions, Jacobi metric, $`m=8,10,14,20`$ | excess per side between $`4.7\,w^{1/2}r^4`$ and $`0.66(m+1)w^{1/2}r^2`$ |
| `edges.py` | minimal curves of single edges with random ends in all $`y_j`$, $`m=3,\dots,8`$ | excess between $`4.8\,w^{1/2}(r^4+r'^4)`$ and $`1.14(m+1)w^{1/2}(r^2+r'^2)`$ |
| `chain.py`, `chain_runs.py` | complete chains with $`N=4,8,16,32,64`$, many starts with $`\xi_i`$ on the boundary of the box | always the same interior minimum; $`\max\lvert\xi_i\rvert`$ does not grow with $`N`$ |
| `blocks.py` | blocks of 1 to 4 adjacent bad corners replaced by 0, inside the chain and at both ends, $`m=6,7,8`$, 60 cases | the sum always decreases, by at least $`6.1\,n\,w^{1/2}r^4`$ |
| `fullchain.py` | the chain on the full space $`V_1\oplus V_2`$ with the true harmonics and constant amplitudes ($`w/g`$ for the permanent ones), $`Q`$ free at the corners; $`m=3`$ (dimension 158, $`N=4`$), $`m=4`$ (dimension 198, $`N=8`$); starts with $`\lvert Q(\xi_i)\rvert=0.2`$ | for $`w=1`$, $`g\le10^{-3}`$: one interior minimum from all starts, at the same place as on $`V_1`$ ($`\max\lvert y(\xi_i)\rvert`$ between $`0.399`$ and $`0.405`$, on $`V_1`$ $`0.399`$; for $`m=4`$ both $`0.327`$) |

* *Where the crossing happens.* Consecutive directions differ only in the code of level $`m`$. So both edges lie in a 2-plane on which only $`(1-\cos y_m)(1-\cos(y_m-2^{-m}z))`$ is present. In the one-resonance model the minimal curve passes the corner at distance $`|y_m|=(0.98\text{ to }1.23)\,(2^{-m}w^{-1/2})^{1/2}`$. With the parameters of the text this is about $`\Lambda^{-16}`$, far inside $`𝒢'`$ ($`|y|_\infty\le\Lambda^{-6}`$).
* *Where it breaks.* With the box $`|y|_\infty\le\frac1{10}`$ the interior minimum exists for $`2^{-m}/w^{1/2}\le10^{-3}`$, and it is lost at about $`5\cdot10^{-3}`$ ($`m=10`$). For the box $`\frac12`$ it is lost between $`0.08`$ and $`0.16`$ ($`m=6`$). This is the balance "corner gain against barrier" of Step 1. The text has $`2^{-m}/w^{1/2}\le\Lambda^{-32}`$.
* *Full space and stiffness* (`fullchain.py`, `soft_runs.py`). On $`V_1\oplus V_2`$ there is no further flat direction: for $`w=1`$ and $`g=10^{-6},\dots,10^{-3}`$ the minimum is interior and at the same place as on $`V_1`$; for $`m=3`$ the sum is lower by $`2.37\cdot10^3g`$, a shift proportional to $`w^2/\lambda_{\min}(𝒮)`$, as the treatment of the terms linear in $`|Q|`$ in Lemma 15.2 predicts. (For $`w=0.04`$, i.e. $`2^{-m}/w^{1/2}=0.63`$, the minimum is on the boundary in both models.) If the hypothesis $`\lambda_*\gg w`$ is violated on purpose, the picture is lost: for $`g=10^{-2}`$ ($`\lambda_{\min}(𝒮)=0.84\,w`$) a corner reaches the boundary of the box, and for $`g=0.1`$ ($`0.084\,w`$) the curve reaches points where the potential exceeds its value on the network by $`\frac18`$ and the metric degenerates. This is the mechanism of item 5 in Section 18, not an error of the text.
* Starting curves with large random phases in the interior of the edges led to the same minimum or to local minima with a much larger length.
* The law $`r^4`$ in Lemma 15.4 is sharp for arcs of length $`L_1`$.

## 7. Limits of this audit

* 15.1–15.6 (the finite facts, the active harmonics, Lemma 15.1, the tent map directions) are taken as given. I re-implemented the harmonics and confirmed (15.16), (15.17), (15.24), (D1), (D3), (D4) exactly for $`m=1,2,3,5,8`$, but this does not replace audit A.
* 15.11, Sections 14, 16, 17 and the corollaries are not part of this audit.
* In the companions I checked only (10.8) and Lemma 10.2.
* The numerical experiments use reduced or moderately small parameters; the asymptotic range of the text cannot be reached numerically.
