# AUDIT 6 of P185: the sharper theorem inside \((-2,2)\) (\(A\ge30\), error \(34A^{-5/2}\))

22 December 2026. Hostile audit by an AI agent (Grok Bot using Grok Build). No human has checked this report. All times are UTC (system clock).

| Text | sha256 | Verdict |
|---|---|---|
| `paper-bulk/part5.tex` (Sections "The exponent at a small complex height" and "Proof of Theorem 1"); copy `audit-explicit/part5_frozen.tex` | `0463cd9dc878ea553895a1bdbdcd539b2b86524663f035038fcbb90ac49d98a7` | **VALID WITH MINOR FIXES** (text only, Section 7 below) |
| `paper-bulk/part3.tex` (reductions, interaction picture, Gauss sums, resonances); copy `audit-explicit/part3_frozen.tex` | `4cec875ec7aa529cc19fc02a06c9ce4f8d620ca5bf991e2711e94e3cf876b7e7` | same mathematics as the audited text, right |
| `paper-bulk/part4.tex` (one-cell lemma, Landau–Zener lemma); copy `audit-explicit/part4_frozen.tex` | `ffe8519aecac848f2680ffc0bc08cce4eb94222e01a53727d89b6cafd75ee911` | same mathematics as the audited text, right |
| Complete paper `p185-lyapunov-exponent-skew-shift-bulk.tex`, version 1 (20:05); copy `audit-explicit/sharper/paper_35a9/` | `35a9d917746b3572d89ea3119724311820954d0c8d299be32b4d8d418da59028` | **VALID WITH MINOR FIXES** (F6 to F10) |
| **Complete paper, version 2 (20:22), the version that counts**; copy `audit-explicit/sharper/paper_e64c/` | `e64cec7e24744b0e027c592de6e7ae163a64aaa87ef1240bf70219c320b98423` | **VALID WITH MINOR FIXES** (F8, F9, F10, all in the section on computations; F6 and F7 are done) |

The audited text is `audit-bulk/CONSTRUCTOR-4-bulk_frozen.md` (sha256 `799255cb68085375335ff09be7ed2bb4f21d3ffa1facf3f43a954406521e21b9`). Two auditors have declared it valid.

At 19:40 the writer added the other parts of the paper in `paper-bulk/build/`. I read the parts that state or use the new theorem: `part0.tex` (abstract), `part1.tex`, `part2.tex`, `part6.tex`, `part9_template.tex`, `prov_sharp1.txt`. Copies are in `audit-explicit/sharper/build_frozen/`, hashes in `audit-explicit/sharper/hashes_build.txt`. The files `part4_build.tex` and `part5_build.tex` differed from the audited files only in one line break and three headings (compared with `diff`).

**State of this report: final.** The first verdict (Sections 1 to 7) was sent at 20:02. After that the writer put the fixes into the text and built the complete paper. **Section 8 is the final verdict on the complete paper**, with the answers to the four questions of the coordinator and to his four extra places. In Section 9 I checked the printed proofs of Theorem `thm:mean` and Corollary `cor:dos`. The verdict did not change.

## 1. Verdict: VALID WITH MINOR FIXES

The theorem is right as stated:

> \(q\ge1\), \(0<\rho\le\frac14\), \(A_1\ge30\); there is \(\varepsilon_0(q,\rho,A_1)>0\) (not computed) such that for every reduced \(\frac pq\), \(0<\varepsilon=|\alpha-\frac pq|\le\varepsilon_0\), \(\lambda=A\sqrt{q\varepsilon}\), \(30\le A\le A_1\), \(E=2\cos\kappa\) with \(\|2q\kappa/\pi\|\ge\rho\): \(\bigl|\frac{L(E)}{L_*(E)}-1\bigr|\le34A^{-5/2}\).

I derived every step of `part5.tex` again by hand. I found no gap and no wrong constant. No formula of the statement or of the proof has to be changed. The fixes concern the remark after the proof and a few sentences in other parts of the paper. **The writer may choose this theorem as the main version.** Its error is smaller than that of Theorem D′ for all \(A\), and it begins at \(A=30\) instead of \(70\). The price is a smaller \(\varepsilon_0\), which is not computed in both cases. The proof rests on the same two lemmas (one cell, Landau–Zener) as Theorem D′, and it is as safe.

### The three most serious issues

(State of the final verdict.)

1. **\(\varepsilon_0\) is not computed, and it is extremely small, even smaller than in Theorem D′.** The matrix of one cell has a norm of about \(e^{s^2/4}\), and the proof needs it with the absolute error \(\frac1{100}e^{-s_1^2/16}\), where \(s_1=A_1/(2\sin\frac{\pi\rho}{2q})\). All computations are far away from this range of \(\varepsilon\). They are not tests of the theorem. In Table 1 some deviations for \(A=70\) are even larger than the bound of the theorem, because \(\varepsilon=10^{-8}\) is not small enough. The text has to say this (fix F8).
2. **Status.** Sections 4 and 5 of the paper were written by one AI agent and checked by one other AI agent (me). There is no independent reconstruction and no human check. The proof that the power \(A^{-5/2}\) is optimal is my own argument, so I am not an independent referee of it; the writer has checked it. I am also the agent that audited Theorem 3 and Theorem D′. The Provenance says all this.
3. **Table 1 of the paper (computations, not part of the proofs).** One entry (\(\frac01\), \(A=70\), \(E=1.414\)) comes from an orbit that is not typical. It is \(613.06\), and the right value is about \(612.4\) (F10). One last digit is wrong (F9).

(At the time of the first verdict the second issue was Remark `rem:next`: one sentence referred to the wrong bounds, and its last sentence was not proved. Fix F1 has repaired this.)

## 2. The sentence that may be printed

> Let \(q\ge1\), \(0<\rho\le\frac14\) and \(A_1\ge30\). There is an \(\varepsilon_0=\varepsilon_0(q,\rho,A_1)>0\) (not computed) such that for all reduced fractions \(\frac pq\), all real \(\alpha\) with \(0<|\alpha-\frac pq|\le\varepsilon_0\), all \(\lambda=A\,(q\,|\alpha-\frac pq|)^{1/2}\) with \(30\le A\le A_1\), and all \(E=2\cos\kappa\), \(0<\kappa<\pi\), with \(\|2q\kappa/\pi\|\ge\rho\),
> \[
> \Bigl|\frac{L_{\alpha,\lambda}(E)}{L_*(E)}-1\Bigr|\le\frac{34}{A^{5/2}},\qquad L_*(E)=\frac{\lambda^2}{4(4-E^2)};
> \]
> in particular \(L_{\alpha,\lambda}(E)\ge0.99\,L_*(E)\ge\frac{\lambda^2}{17}>0\).

Label: "AI-generated; audited, not independently reconstructed; not checked by a human."

The text of `thm:main` in `part1.tex` and the sentence in the abstract agree with this. They may be printed as they are.

The proof gives a little more. This form may be printed in addition: under the same hypotheses, with \(s=\frac A{\sqrt{4-E^2}}\),
\[
\bigl|L_{\alpha,\lambda}(E)-L_*(E)\bigr|\le\frac{3}{2\sqrt s}\;q\,\bigl|\alpha-\tfrac pq\bigr| ,\qquad\text{that is}\qquad\Bigl|\frac{L_{\alpha,\lambda}(E)}{L_*(E)}-1\Bigr|\le6\,s^{-5/2}.
\]
This is (`eq:final`), multiplied by \(\frac1\ell=q\varepsilon\).

## 3. Step-by-step table for `part5.tex`

"Own number" is from my own interval arithmetic (`y1_constants.py`: 61 inequalities, 0 false). All numbers are for \(s=15\), which is the worst case; I checked the monotonicity in \(s\).

| Step | What I did | Own number | Result |
|---|---|---|---|
| Setting | \(s\ge\frac A2\ge15\); \(se^{-s^2/16}\) decreases for \(s\ge\sqrt8\) | \(h_0\le7.82\cdot10^{-7}\), \(sh_0\le1.18\cdot10^{-5}\) | OK |
| Choice of \(T\), then \(\varepsilon_0\) (`eq:choiceT`, `eq:choiceeps`) | \(s_1,C_1,\varpi\) depend on \(q,\rho,A_1\) only; see Section 4, (5) | \(g\le1.01h_0^4\), \(\iota\le h_0^3\) | OK |
| (`eq:TKv`), \(f\), \(\kappa_1\) | multiplied out with the two determinant relations and \(z_K^++z_K^-\equiv2z_K+\chi'\) modulo \(2\pi\). Also tested in 480 cells with 130 digits | | OK |
| (`eq:Dtheta`), (`eq:modf`) | \(\lvert P\rvert\lvert Q\rvert=e^{-2\tau-\iota}\), \(\lvert P\rvert/\lvert Q\rvert=e^D\), \(\arg P-\arg Q=\theta\) | | OK |
| Lemma heights: consequences of \(\lvert f\rvert<\delta_0\) | \(\lvert D\rvert\) and \(\lvert2\cos\frac\theta2\rvert\le e^{h+\iota/2}\delta_0\) | distance of \(\theta\) to \(\pi\) at most \(1.587\,\delta_0\) (1.59) | OK |
| \(w\) near \(w_1\) or \(w_2\) | \(D(w_i)=0\), \(D\) is monotone on the segment | \(\lvert\cos w\rvert\ge.9975\); \(.5152\) (.52) | OK |
| change of \(\theta\) on the segment | \(\frac{d\theta}{dw}=-D\coth h+(2h+\iota)\coth h-2\) | \(.268\,\delta_0\) (.3); sum \(1.89\,\delta_0<2\delta_0\) | OK |
| \(\Phi\), \(\sigma'\), \(\Phi'\) | differentiated again; the two terms with \(\sigma'\) combine to a square | \(1.995\,s'h\le\Phi'\le2.001\,s'h\) | OK |
| "each sign excludes at most one height" | differences of \(\Phi\) at two heights against \(2s'h_0^2\) and \(2\pi\) | \(2.985\,s'h_0^2\) to \(8.04\,s'h_0^2\); \(10.1\,s'h_0^2\le10^{-10}\) | OK |
| Lemma bessel, Bessel functions | \((Gu^2+u'^2)'=G'u^2\), limit \(\frac2\pi\) | constant \(1.4773\) (1.48) | OK |
| (`eq:kapteyn`) for \(r<1\) and \(r=1\) | sign, dominated convergence, absolute convergence | | OK |
| Bounds for \(m\) | lower bound from \(\sinh^2\ge0\); upper bound by convexity of \(M\) between \(0\) and \(1\) | \(\sinh1\le1.1753\); \(1+\log2+\frac\iota2\le1.694\) | OK |
| (`eq:pK`), (`eq:small`) | \(\lvert\frac{b_1b_4}{a_1a_3}\rvert=e^{-\iota}\); \(e^{2h-\iota}-1\ge2h-\iota\) | \(\frac g{\delta_0}\le.1443\,h_0^2\) (.15) | OK |
| (`eq:onecell`) | the induction for \(\lVert r\rVert\le\omega\) closes; \(\lVert(T^{\rm ex}_K-T_K)v\rVert\le1.6\varpi\) | \(\lvert\eta_K\rvert\le.615\,h_0\); \(\lVert r'\rVert\le1.051\,\frac g{\delta_0}\le\omega=2\frac g{\delta_0}\); \(\lvert\mu_K\rvert\ge\frac{6.8}{h_0}\) | OK |
| (`eq:PN`) | both inequalities, the right one with \(\det P_j=1\) and the growth of \(\lVert u_j\rVert\) | | OK |
| Means over \(y\) | slopes \(2\pi\) and \(4\pi\) in \(y\); Jensen with radius \(e^{2h-\iota}>1\) | total error \(7.11\,h_0\) (9) | OK |
| (`eq:one`) | rank one bounds for the entries; \(\det=1\), so \(\lVert T_K\rVert\ge1\) | \(2\log(e+e^{-1})=2.2539\) (3) | OK |
| (`eq:conv`) | \(\mathcal L\) convex and even gives both inequalities for \(0<h<1\) | | OK |
| Upper and lower bound for \(\ell L\) | see Section 4, (3) | \(\mathfrak K+h_0(3.6s'+15)\); \(\mathfrak K+h_0(3.601s+23.3)\) (4s+26) | OK |
| (`eq:final`) and the last line | \(1.481+.0003\le\frac32\); \(6\cdot2^{5/2}\) | \(33.942<34\); \(34\cdot30^{-5/2}\le.0069\) | OK |

## 4. Answers to the six questions

**(1) One of three tiny heights.** The lemma is right, for every \(\beta\).

- If \(|f|<\delta_0=\frac12s'h_0^2\) somewhere on the line of height \(h\), then \(\beta+\Phi(h)\) or \(\beta-\Phi(h)\) is closer than \(2\delta_0=s'h_0^2\) to \(\pi\) modulo \(2\pi\). \(\Phi\) grows like \(s'h^2\). Its values at two of the three heights differ by at least \(2.98\,s'h_0^2\), and two values that are bad for the same sign differ, modulo \(2\pi\), by less than \(2s'h_0^2\). So each of the two signs excludes at most one height, and one of three heights remains.
- The number \(\beta\) is the same for all cells because of \(z_K^++z_K^-=2z_K+\chi'\) (`eq:sumphase`). So one height serves all cells and all \(x,y\). It may depend on \(\varepsilon\) and \(T\). This is harmless, because the one-cell lemma is uniform for \(|\tau|\le1\) and \(\varepsilon_0\) is chosen before \(h\).
- What the bound is worth: \(\delta_0\ge7.4\,h_0^2=7.4\,e^{-s^2/8}\). It is compared with \(g\approx e^{-s^2/4}=h_0^4\), and \(\frac g{\delta_0h}\le.15\,h_0\). So the gain \(|\mu_K|\) of one cell is at least \(6.8/h_0\ge8\cdot10^6\).
- The error \(\varpi\le\frac{h_0}{100}\) of the one-cell lemma is **not** compared with \(\delta_0\), and this is right. It does not enter \(\mu_K\) at all. It enters only the new error vector \(r'\), after division by \(\mu_K\), and there only as \(1.6\varpi/|p_K|\le1.6\varpi/h\le.016\). I checked this point with special care, because \(\varpi\) is much larger than \(\delta_0\): the direction of the image is controlled because \(|\mu_K|\) is huge, and the next cell sees it only through \(\ell_Kr\), and \(|\ell_Kr|\le1.5\,\omega\le.5\,h_0^2\) is small compared with \(|p_K|\ge h\).
- Test: \(\beta\) was chosen such that two of the three heights are killed at the same time (\(\min|f|<10^{-40}\delta_0\)). The best height then has \(\min|f|\ge5.98\,\delta_0\). Over all my cases the worst value is \(3.08\,\delta_0\); needed is \(1\,\delta_0\) (`y2_heights.txt`). One cell with the worst directions of the errors: \(\|r'\|\le.051\,\omega\), \(|\eta_K|\le.19\,h_0\) (`y4_onecell.txt`).

**(2) The Bessel series.** Right.

- Absolute convergence: \(\frac1k|J_{2k}(2kS)|\le\pi^{-1/2}k^{-3/2}(S^2-1)^{-1/2}S^{1/2}\). The bound does not contain \(\beta\), so everything is uniform in \(\beta\).
- Interchange: for \(r<1\) the logarithmic series converges uniformly. For \(r\to1\) the integrand has the integrable majorant \(\log2+|\log|1+e^{i\vartheta}||+\frac12\log\frac1r\).
- Constant: \(\mathfrak K(S)\le1.4773\,S^{-1/2}\) for \(S\ge14.9\). Numerically the maximum of \(\sqrt S\,\mathfrak K(S)\) on \([14.9,400]\) is at most \(1.19\), and the maximum over \(\beta\) of the modulus of the series times \(\sqrt S\) is between \(.29\) and \(1.04\) on \([15,60]\) (`y3_bessel.txt`). So the bound \(\frac32s^{-1/2}\) has the right order, and the constant is at most about \(1.5\) times too large.
- The two bounds of the lemma hold in 60 random cases, for \(\tau\) from \(h_0\) to \(1\); the smallest slack is \(.079\).

**(3) From height \(h\) to height \(0\).** The division is by \(1-h\), not by \(h\). It is harmless.

- Upper bound: \(L(E)\le\mathcal L(h)\), because \(\mathcal L\) is even and convex. Nothing is divided.
- Lower bound: \(\mathcal L(h)\le(1-h)L(E)+h\mathcal L(1)\). The large part \(\frac{s^2}4\) of \(\mathcal L(h)\) and of \(\mathcal L(1)\) cancels exactly: \(\frac{s^2}4-h\frac{s^2}4=(1-h)\frac{s^2}4\). What remains is \(h(1.2s'+3)\), of the size \(sh_0\).
- Such a lower bound is possible only because Lemma growth gives \(\ell\mathcal L(h)\) with the error \(O(h_0)\) at a height \(h\approx h_0\). This is the new idea. In Theorem D′ the comparison is between \(h\) and \(2h\) with \(h\approx s^{-1/2}\), and an error \(O(1)\) is lost.
- Test of Lemma growth on the model (`y9_growth_model.txt`): products of 8 cells \(T_K\) with random real shifts, a random perturbation of norm \(\frac{h_0}{100}\) in every cell (the largest value that \(\varpi\) can have), mean over \(y\) with a grid finer than \(h_0\). The growth per cell differs from \(2\log|a|+m(h)+2h-\iota\) by \(9\cdot10^{-8}\) for \(s=8\), \(1.3\cdot10^{-11}\) for \(s=10\), \(7\cdot10^{-14}\) for \(s=11\), and at most \(10^{-14}\) for \(s=12,13\). This holds also at the boundary of the hypothesis, where the minimum of \(|f|\) on the line is only \(1.2\,\delta_0\) to \(2.5\,\delta_0\). The lemma allows \(1.1\,h_0\), so it is far from sharp. (The perturbation changes \(\log|\mu_K|\) by a function that is analytic near the line, and its mean over \(y\) almost vanishes.)

**(4) Arithmetic.** \(|\ell L-\frac{s^2}4|\le1.481s^{-1/2}+h_0(4s+26)\le1.4813s^{-1/2}\) for all \(s\ge15\), because \(h_0(4s+26)\sqrt s\) decreases and is \(2.61\cdot10^{-4}\) at \(s=15\). The factor from \(\frac32s^{-1/2}\) to \(A^{-5/2}\) is \(\frac4{s^2}\cdot\frac3{2\sqrt s}=6s^{-5/2}\le6\cdot2^{5/2}A^{-5/2}=33.942\,A^{-5/2}\). Checked with interval arithmetic, for all \(A\ge30\).

**(5) Order of the quantifiers.** Right. \(q,\rho,A_1\) give \(s_1\), \(C_1\) and \(\varpi\). Then \(T\) is chosen; this uses the uniform convergence in the Landau–Zener lemma on the compact interval \([15,s_1]\) and the fact that \(C_1\) in the one-cell lemma does not depend on \(T\). Then \(\varepsilon_0\) is chosen for \(C_{1,T}\sqrt{\varepsilon_0}\le\frac\varpi2\). Only then come \(\frac pq\), \(\alpha\), \(A\), \(E\), then \(\beta\) and \(h\). The constants of the one-cell lemma do not depend on \(p\), because only \(p\) modulo \(q\) matters.

**(6) The corollary with the new constants** (`cor:main` in `part1.tex`, proof in `part6.tex`). Right.

- (a) \(q=1\), \(\varepsilon=\alpha\), \(A=\lambda/\sqrt\alpha\in[30,A_1]\); \(\lambda\le30\sqrt{\varepsilon_0(1,\rho,A_1)}\) gives \(\alpha\le\frac{\lambda^2}{900}\le\varepsilon_0\). The set of energies is \(2\sin\frac{\pi\rho}2\le|E|\le2\cos\frac{\pi\rho}2\). Mass of the complement: \(2\rho\) for the free operator, at most \(3\rho\) after the perturbation, if \(\lambda_0\) is small.
- (b) Right.
- (c) \(n\ge30\) is needed for \(\frac{30+n}2\ge30\), and it is there. The error is \(34(\frac{30+n}2)^{-5/2}\le\delta\). Length \(4\pi\rho_n=\frac\pi{4n}<\frac1n\); mass at most \(\frac1{8n}+\frac1{2n}<\frac1n\). \(\lambda\le2\lambda_1<\lambda_n(q)\), so the perturbation bound is available.
- \(\mathcal X_\rho(q)\): \(2q+1\) intervals, total length at most \(4\pi\rho\), free density of states \(2\rho\). Right.
- `rem:fixedx` (rational \(\alpha\), fixed \(x\)): right. The limit exists because \(x\) has a finite orbit, and the proof works for fixed \(x\).

## 5. `part3.tex` and `part4.tex` against the audited text

Same mathematics. I compared statement by statement.

| Point | Result |
|---|---|
| Reductions \(\alpha\to-\alpha\), \(E\to-E\); range of \(\varrho\) | same |
| \(\mathcal L\) is even: \(M_n(x,y;-\tau)=\overline{M_n(x,y;\tau)}\) | new, right (real \(\lambda,E\)) |
| Interaction picture, Gauss sums, (`eq:second`), (`eq:zpm`), (`eq:sumphase`) | same, right; (`eq:sumphase`) holds modulo \(2\pi\), see Section 8 |
| Distance of the resonances, (`eq:nonres`) | right; the constant \(\frac\rho5\) is new and correct for small \(\varepsilon\) |
| (`eq:prim`), (`eq:gausssum`) with the condition \(\lVert\dot\varphi\rVert\ge4\varepsilon\) | right; the condition is a useful addition |
| Steps 1 to 3 of the one-cell lemma, six half intervals \(\mathcal H\) | same |
| **Closed form of the drift** (`eq:drift`) | new, right. Derived by hand (\(G(f)+G(-f)=1\), \(\sum_j\cot\pi(t+\frac jq)=q\cot\pi qt\)) and tested against the double sum in 300 random cases: relative difference \(2\cdot10^{-13}\) (`y5_beta.txt`) |
| Landau–Zener lemma | same; also tested numerically (`x7`, `y5`) |

## 6. The next term of \(L\): numerical cross-check on the original operator

The proof gives (`eq:next`): \(\ell L=\frac{s^2}4-\sum_{k\ge1}\frac1kJ_{2k}(2ks)\cos(k\beta)+\) small. For the test I need \(\beta\). From the limit of the Landau–Zener matrices and (`eq:drift`) I get, with \(\nu=\frac{s^2}{8\pi}\) and \(pr\equiv\mathsf k\) modulo \(q\),
\[
\beta\approx\pi+2\arg\Gamma(i\nu)+2\nu\log\frac{\pi q^2\varepsilon}{2\sin^2(2\pi\varrho)}+\frac{2\pi r\mathsf k}q+\frac{2\pi\varrho^2}{q^2\varepsilon}\pmod{2\pi} .
\]
(The same formula is in the writer's program `num/pred.py`. I derived the terms with \(\log\varepsilon\) and \(\frac1\varepsilon\) by hand. The constant part is checked numerically only.)

The last term changes by \(2\pi\) if \(\varepsilon\) changes by the relative amount \(q^2\varepsilon/\varrho^2\). In my cases this is between \(6\cdot10^{-8}\) and \(2\cdot10^{-5}\). So I can take two values of \(\varepsilon\) that are practically equal, one with the largest and one with the smallest predicted term. The measured \(L\) must then be different. This is what I found (`y6_next.txt`; \(X=s^2\sqrt{q\varepsilon}\) measures the distance to the limit \(\varepsilon\to0\); 90 to 320 cells for each of 16 values of \(y\)).

| \(\frac pq\) | \(A\) | \(s\) | \(\varepsilon\) | \(X\) | \(\beta\): formula / fitted from two exact cells | predicted \(\ell L-\frac{s^2}4\) | measured (standard error) |
|---|---|---|---|---|---|---|---|
| \(\frac01\) | 30 | 16.17 | \(1.46\cdot10^{-7}\) | .10 | .024 / .017 | +.115 | +.186 (.016) |
| | | | same | .10 | 4.108 / 4.110 | −.138 | −.088 (.023) |
| \(\frac12\) | 30 | 16.17 | \(7.31\cdot10^{-8}\) | .10 | .017 / .140 | +.115 | +.087 (.019) |
| | | | same | .10 | 4.102 / 4.075 | −.138 | −.022 (.017) |
| \(\frac25\) | 30 | 17.74 | \(2.02\cdot10^{-8}\) | .10 | 3.160 / 3.115 | +.109 | +.233 (.018) |
| | | | same | .10 | 5.255 / 5.288 | −.081 | −.017 (.026) |
| \(\frac01\) | 36 | 19.31 | \(7.19\cdot10^{-8}\) | .10 | .049 / .061 | +.105 | +.104 (.022) |
| | | | same | .10 | 2.144 / 2.155 | −.092 | −.133 (.022) |
| \(\frac01\) | 30 | 16.17 | \(3.66\cdot10^{-8}\) | .05 | .029 / .026 | +.115 | +.129 (.027) |
| | | | same | .05 | 4.113 / 4.110 | −.138 | −.109 (.028) |
| \(\frac12\) | 30 | 16.17 | \(1.83\cdot10^{-8}\) | .05 | .033 / .061 | +.115 | +.067 (.027) |
| | | | same | .05 | 4.117 / 4.128 | −.138 | −.095 (.031) |
| \(\frac23\) | 32 | 17.74 | \(8.41\cdot10^{-9}\) | .05 | 3.140 / 3.028 | +.109 | +.153 (.041) |
| | | | same | .05 | 5.338 / 5.253 | −.132 | −.047 (.040) |
| \(\frac01\) | 32 | 17.00 | \(2.99\cdot10^{-8}\) | .05 | 3.162 / 3.176 | +.040 | +.009 (.031) |
| | | | same | .05 | 5.780 / 5.777 | −.085 | −.036 (.040) |
| \(\frac01\) | 30 | 16.17 | \(9.14\cdot10^{-9}\) | .025 | 6.266 / – | +.115 | +.120 (.020) |
| | | | same | .025 | 4.067 / – | −.137 | −.145 (.022) |
| \(\frac12\) | 30 | 16.17 | \(4.57\cdot10^{-9}\) | .025 | .025 / – | +.115 | +.141 (.013) |
| | | | same | .025 | 4.109 / – | −.138 | −.138 (.035) |

(The last four rows are from `y8_small.txt`, which ended after the first verdict: 180 cells for each of 16 values of \(y\), two values of \(x\). There \(\beta\) was not fitted.)

- The sign is right in all 20 cases. "Same" means: the relative difference of the two values of \(\varepsilon\) is less than \(10^{-6}\) for \(q=1\) and at most \(2\cdot10^{-5}\) for the other cases. So \(\ell L\) really oscillates with \(\varepsilon\), as (`eq:next`) says.
- Root mean square of measured minus predicted: \(.073\) for \(X=.10\), \(.047\) for \(X=.05\) and \(.014\) for \(X=.025\) (standard errors about \(.020\), \(.033\) and \(.024\)). It decreases with \(X\), as it must. Without the next term the numbers are \(.129\), \(.093\) and \(.136\).
- All measured values are inside the bound \(\frac32s^{-1/2}\approx.36\) of the theorem.

This is a cross-check of the formula and not of the proof. All these \(\varepsilon\) are much larger than the \(\varepsilon_0\) that the proof gives.

I also compared the writer's measured rows (`num/a30.out`, `a70.out`, `e8.out`) with the next term (`y7_author_rows.txt`). They do not decide anything: for most rows \(X\ge.14\), and the predicted terms are mostly not larger than the statistical errors.

## 7. Fixes

None of them changes the statement or the proof of the theorem.

**F1 (needed). `part5.tex`, Remark `rem:next`.** The bounds *stated* in Lemma `lem:bessel` contain \(\pm\mathfrak K\), so they are not close to the series. The bounds in its *proof* are. The last sentence is not proved.

Old:

```latex
The bounds of Lemma~\ref{lem:bessel} for $\tau=h$ differ from
```

New:

```latex
In the proof of Lemma~\ref{lem:bessel} we now keep the series \eqref{eq:kapteyn} instead of its bound $\mathfrak K$. This gives a lower and an upper bound for $m(h)$, and both differ from
```

Old:

```latex
The series is $O(s^{-1/2})$, and it is of this order for generic $s$ and $\beta$. So one cannot expect a better power than $A^{-5/2}$ in \eqref{eq:main}.
```

New (short form, recommended today):

```latex
The series is $O(s^{-1/2})$, and it seems to be of this order for typical $s$ and $\beta$. So we do not expect a better power than $A^{-5/2}$ in \eqref{eq:main}, but we do not prove this here.
```

New (long form, with a proof; only if the writer checks it himself, because it is my own addition):

```latex
The series is $O(s^{-1/2})$, and this order is attained. If we multiply it by $\cos\beta$ and integrate over $\beta\in[0,2\pi]$ we get $\pi J_2(2s)$. So its largest modulus is at least $\frac\pi4|J_2(2s)|$, and this is at least $cs^{-1/2}$ if $s$ is large and $|\cos(2s-\frac{5\pi}4)|\ge\frac12$. For fixed $\frac pq,\kappa,A,T$ the number $\beta$ can be chosen as a continuous function of $\eps$, and $\beta-\frac{2\pi\varrho^2}{q^2\eps}=O(\log\frac1\eps)$ for $\eps\to0$, by \eqref{eq:zpm} and \eqref{eq:drift}. So $\beta$ takes every value modulo $2\pi$ for arbitrarily small $\eps$. Hence the power $A^{-5/2}$ in \eqref{eq:main} is optimal.
```

**F2 (needed, both versions of the paper). `part2.tex`, line 5** (also in `papers/p185-lyapunov-exponent-skew-shift-bulk.tex`, line 127). For finite \(T\) the function \(f\) has no real zero: \(|\kappa_1|=e^{-\iota}<1\), so \(|f|\ge1-e^{-\iota}=g>0\) on \(\mathbb R\).

Old:

```latex
and $f$ can have real zeros or be very small at real points.
```

New:

```latex
and $f$ can be very small at real points.
```

**F3 (recommended). `part2.tex`, line 9.** The integral at the height \(h\) is not exactly a series of Bessel functions.

Old:

```latex
The integral is a series of Bessel functions, and it is $O(s^{-1/2})$.
```

New:

```latex
Up to a very small error the integral is a series of Bessel functions, and it is $O(s^{-1/2})$.
```

In line 5 of the same file the lemma gives \(|f|\ge\frac12s'h_0^2\) with \(s'=s|F_T|\), not with \(s\). Write `$|f|\ge\frac13sh_0^2$` there, or \(s'\) with an explanation.

**F4 (recommended for the sharp version). `part9_template.tex`, line 21.** The text explains the deviations by the finite \(\varepsilon\) only. But a deviation of the size \(s^{-1/2}\) remains for \(\varepsilon\to0\).

Old:

```latex
Some of the deviations of $\ell L$ from $\frac{s^2}4$ are larger than the standard error. We think that this is an effect of the finite $\eps$. For example,
```

New:

```latex
Some of the deviations of $\ell L$ from $\frac{s^2}4$ are larger than the standard error. We expect two reasons. A deviation of the size $s^{-1/2}$, which oscillates with $\eps$, remains for $\eps\to0$, see \eqref{eq:next}. The other reason is that $\eps$ is not small enough. For example,
```

**F5 (recommended). `prov_sharp1.txt`.** The same agent has checked Sections `sec:height`, `sec:proof` and Theorem `thm:mean`.

Old:

```latex
They were checked by another AI agent in a further hostile audit, which found them valid. Theorem~\ref{thm:mean} was checked by another AI agent in one hostile audit.
```

New:

```latex
They were checked in a further hostile audit by another AI agent, which found them valid. The same agent checked Theorem~\ref{thm:mean} in one hostile audit.
```

The same holds for `prov_fallback1.txt`, if the fallback is used.

## 8. The build files after the first verdict (state of 20:06)

The writer has put the fixes into `paper-bulk/build/` (20:02 and 20:06). I compared every file with my earlier copies by `diff`. Copies of the new state: `build_frozen_2006/`; hashes: `hashes_build_2006.txt` (`part5_build.tex` is `d88205b1845ba0fdd508602cdbdf259e5537f3aba34948b71d5042e4b807f3fe`). The audited files `part3.tex`, `part4.tex`, `part5.tex` are unchanged.

| Change | Result |
|---|---|
| F2, F3, F4, F5 and the first part of F1 | as proposed, right |
| `part2.tex`: \(\lvert f\rvert\ge0.49\,s\,h_0^2\) on one of the three lines | right, because \(\delta_0=\frac12s'h_0^2\) and \(s'\ge s-\varpi\) |
| (`eq:sumphase`) is now stated modulo \(2\pi\) (`part3_build.tex`; one sentence in `part5_build.tex`) | right. The old text was not exact, because the numbers \(b_j\) are defined only modulo \(2\pi\). **I had overlooked this.** It has no consequence: the sum \(z_K^++z_K^-\) enters only as \(e^{i(z_K^++z_K^-)}\), in \(\kappa_1\). The means over \(y\) contain \(z_K^++z_{K+1}^-\), and there only the form \(4\pi y+2ih+c'\) is used |
| new, shorter abstract | right; all theorems that it states are proved in the paper (I did not check its statements on the literature) |
| second part of F1: the writer took the long form, with a proof, and the introduction now says "The power \(A^{-5/2}\) is optimal" | right, see below |

**The proof of optimality.** The argument is mine (F1, long form), with two sentences added by the writer. So I am not an independent referee of it. I went through the printed text again.

1. If one integrates the series against \(\cos\beta\), only \(k=1\) remains, and \(\int_0^{2\pi}|\cos\beta|\,d\beta=4\). So the maximum over \(\beta\) of the modulus of the series is at least \(\frac\pi4|J_2(2s)|\), and \(J_2(2s)=(\pi s)^{-1/2}\bigl(\cos(2s-\frac{5\pi}4)+O(\frac1s)\bigr)\). Right.
2. From Lemmas `lem:cell` and `lem:LZ`: \(\kappa_1=-\frac{\bar b_T^2}{|a_T|^2}\,e^{-2i(\chi_2+\chi_3)+i\chi'}\). So \(\beta\equiv2\phi_0+\pi+2\arg b_T+2(\chi_2+\chi_3)-\chi'\) modulo \(2\pi\). For fixed \(A,\kappa,T\) the numbers \(\phi_0\) and \(\arg b_T\) do not depend on \(\varepsilon\). With \(u=\bar u_n\) the number \(\chi_2=\chi_3\) is \(-\frac{s^2}8\int(\cot\pi(\varrho-u)+\cot\pi(\varrho+u))\,du\) over \([-\varrho+qT\sqrt\varepsilon,-qT\sqrt\varepsilon]\). It is continuous in \(\varepsilon\) and \(O(\log\frac1\varepsilon)\). Right.
3. \(\chi'\equiv-\frac{2\pi r\mathsf k}q-\frac{2\pi\varrho^2}{q^2\varepsilon}\), because \(\frac\ell q=\frac1{q^2\varepsilon}\). Right. So \(\beta\) tends to \(+\infty\) continuously for \(\varepsilon\to0\), and takes every value modulo \(2\pi\).
4. Conclusion. Fix \(\frac pq\) and \(\kappa\). Take a large \(A\) with \(|\cos(2s-\frac{5\pi}4)|\ge\frac12\). Then choose \(\delta'\) in (`eq:next`) as a small multiple of \(s^{-1/2}\), then \(T\), then \(\varepsilon\) arbitrarily small such that the series has its maximal modulus at \(\beta(\varepsilon)\). This gives \(|\frac L{L_*}-1|\ge cs^{-5/2}\) with an absolute \(c>0\). Right.

The computations agree: the maximum over \(\beta\) of the series times \(\sqrt s\) is at least \(.287\) for all \(s\in[15,60]\) (`y3_bessel.txt`), and Section 6 shows the oscillation on the original operator.

**F6 (recommended). `part5_build.tex`, last sentence of the remark.** It should say what "optimal" means, because \(T\) and \(\varepsilon_0\) depend on \(\delta'\).

Old:

```latex
Hence the power $A^{-5/2}$ in \eqref{eq:main} is optimal.
```

New:

```latex
We use \eqref{eq:next}, where $\delta'$ is a small multiple of $s^{-1/2}$. So for fixed $\frac pq$ and $\kappa$ there are arbitrarily large $A$ and, for each of them, arbitrarily small $\eps$ with $\bigl|\frac{L(E)}{L_*(E)}-1\bigr|\ge cs^{-5/2}$. In this sense the power $A^{-5/2}$ in \eqref{eq:main} is optimal.
```

**What is still to do.** The installed paper `papers/p185-lyapunov-exponent-skew-shift-bulk.tex` (`4ceac902…`, version with Theorem D′) has the old sentence of F2 in line 127. It disappears when the new version is installed. If a text on the uniform version is inserted at the mark `%%UNIFORM`, then the abstract ("We obtain nothing for a typical fixed \(\alpha\) at single energies …") and point (i) of the section "What stays open" have to agree with it.

## 9. `part7.tex` and `part8.tex`: Theorem `thm:mean` and Corollary `cor:dos`

This was not part of the task. I did it because version 1 of the paper says that the proof of the corollary has not been checked. Files: `5b442aaa…` and `3f3c5381…` (the same text as in version 1 of the paper; for the changes in version 2 see Section 8.5).

- **Theorem `thm:mean`, Remark `rem:soft`: right.** Same mathematics as the text that I audited in `AUDIT-3-average.md` (frozen copy `audit-average/CONSTRUCTOR-3-average-frozen-1740.md`). I compared the two texts step by step and derived the steps again: Weyl's inequality, rotating frame, second order expansion with the constants \(.737\), \(.94\) and \(K=30C^2\), upper bound at every energy, invariant direction (\(e^{-.96}=.3829<.39\)), mean values, energies near and outside of \(\pm2\), Poisson formula, parts (1) and (3).
- **Corollary `cor:dos`: right.** The statement and the idea of the proof are mine (remark O1 in `AUDIT-3-average.md`), so I am not an independent referee. The text and its constants are from the writer. I checked them:
  - \(m(t)\) increases, \(m(t)\log2\le L(E+2it)-L(E+it)\le m(2t)\log2\);
  - \(m_0(t)\ge\frac t{2\pi}\arctan\frac2t\ge.176\,t\) for \(|E|\le2\), \(t\le1\) (the sum of the two arctangents is smallest at \(E=\pm2\)); times \(\log2\) this is \(.122\,t\ge.11\,t\);
  - \(\partial_t\varsigma=\operatorname{Re}\frac1{2\sin\theta}\le\delta^{-1/2}\), because \(4|\sin\theta|^2\ge\delta\);
  - Proposition `prop:complex` is used at \(t\) and \(2t\), both in \([k_0\lambda^2\Lambda^4,1]\); \(L_*(E)\) cancels in the difference;
  - the sum over the rings is \(\frac{16Ct}a\); in the rest \(|u-E|>\frac14\), and the integrand is at most \(64t^2\);
  - a gap that meets \([-2+\delta,2-\delta]\) and is longer than \(2at\) contains an interval \([E-at,E+at]\) with \(|E|\le2-\frac\delta2\), and this has positive mass, a contradiction;
  - number of gaps: total length at least \(\frac{\lambda^2\Lambda^{11}}C\), each at most \(C\lambda^2\Lambda^4\) long, so at least \(\Lambda^7/C\).
- In `part1.tex`: "for \(\lambda\le0.2\) there is an interval \(I\) as in (1) only if \(\lambda<1.4\cdot10^{-10}\)" is right. The condition \(\lambda^2\Lambda^{15}<4\) gives \(\lambda<1.34\cdot10^{-10}\).

**F7 (done in version 2). Provenance** (version 1: line 822):

Old:

```latex
Remark~\ref{rem:soft} and the statement of Corollary~\ref{cor:dos} come from this agent; the proof of Corollary~\ref{cor:dos} has not been checked separately.
```

New:

```latex
Remark~\ref{rem:soft}, the statement of Corollary~\ref{cor:dos} and the idea of its proof come from this agent. It has checked the printed proof of Corollary~\ref{cor:dos}; no third agent has done this.
```

(The sentence begins with "The proof that the power \(A^{-5/2}\) is optimal (end of Remark `rem:next`), Remark `rem:soft` and …". This is right and should stay.) Version 2 has this fix without the last clause, because a third agent has now checked the corollary too. This is right.

## 10. What I did not check

- The bibliography and the statements on the literature in Sections 1.1 and 1.5 of the paper; whether the results are new. Exceptions: the constant at \(E=0\) in line 66 and the sentence on Sadel and Schulz-Baldes in line 147. These two I checked at the source.
- The printed text of the fallback (`part5b_1.tex` to `part5b_3.tex`). I audited Theorem D′ in the version of `AUDIT-4-bulk-A.md`.
- Any statement that is uniform in \(q\) (`CONSTRUCTOR-5-uniform.md`). Other auditors work on it. If a text about it is put into this paper, then the abstract ("no lower bound … for a typical fixed \(\alpha\)"), Section 1.6 (i) and the lines after Corollary 2 have to agree with it.
- Versions of the paper later than `e64cec7e…`.

## 11. Files

Folder `audit-explicit/sharper/`: `y1_constants` (all constants, interval arithmetic), `y2_heights` (adversarial test of the lemma on three heights), `y3_bessel` (Bessel lemma), `y4_onecell` (one cell with worst errors, 130 digits), `y5_beta` (drift, Landau–Zener phase), `y6_next`, `y8_small` (next term on the original operator), `y7_author_rows` (next term against the writer's measured rows), `y9_growth_model` (Lemma growth on the model), `y10_optimal` (size of the series), `y11_tables` (Tables 1 and 2 with my own program; outputs `_a` for \(A=30\), `_b` for \(A=70\)), `y12_compare` (text comparison), `y13_smaller_eps` (\(A=70\), \(\varepsilon=10^{-9}\)), `y14_orbits` (phases of the cells on the writer's orbits), `y15_table_values` (better values for the tables; outputs `y15_run70`, `y15_run30`, `y15_tex`), `y16_center` (constant at \(E=0\)), `y17_new_orbit` (writer's program with other starting points), `y18_apply_fixes` (applies F8 to F10 to a copy of version 2 and compiles it); each with `.py` and `.txt`. `y11_tables_a_badx.txt` is a first attempt with \(x=.2718\). There \(\frac1\varepsilon\) is an integer and for \(q=1\) all cells of a run have the same phase, so it is not a mean value; I kept it only for the record. Frozen copies: `build_frozen/` (19:40), `build_frozen_2002/`, `build_frozen_2006/`, `num_frozen/`, `paper_35a9/`, `paper_a92c/`, `paper_e64c/`, `../part3_frozen.tex`, `../part4_frozen.tex`, `../part5_frozen.tex`; hashes in `hashes_*.txt`. The operator program is `../x5_operator.c`.
