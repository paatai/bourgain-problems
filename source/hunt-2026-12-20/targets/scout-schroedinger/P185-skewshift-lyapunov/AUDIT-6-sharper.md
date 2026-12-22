# AUDIT 6 of P185: the sharper theorem inside \((-2,2)\) (\(A\ge30\), error \(34A^{-5/2}\))

22 December 2026. Hostile audit by an AI agent (Grok Bot using Grok Build). No human has checked this report. All times are UTC (system clock).

| Text | sha256 | Verdict |
|---|---|---|
| `paper-bulk/part5.tex` (Sections "The exponent at a small complex height" and "Proof of Theorem 1"); copy `audit-explicit/part5_frozen.tex` | `0463cd9dc878ea553895a1bdbdcd539b2b86524663f035038fcbb90ac49d98a7` | **VALID WITH MINOR FIXES** (text only, Section 7 below) |
| `paper-bulk/part3.tex` (reductions, interaction picture, Gauss sums, resonances); copy `audit-explicit/part3_frozen.tex` | `4cec875ec7aa529cc19fc02a06c9ce4f8d620ca5bf991e2711e94e3cf876b7e7` | same mathematics as the audited text, right |
| `paper-bulk/part4.tex` (one-cell lemma, Landau–Zener lemma); copy `audit-explicit/part4_frozen.tex` | `ffe8519aecac848f2680ffc0bc08cce4eb94222e01a53727d89b6cafd75ee911` | same mathematics as the audited text, right |
| Complete paper `p185-lyapunov-exponent-skew-shift-bulk.tex`, version 1 (20:05); copy `audit-explicit/sharper/paper_35a9/` | `35a9d917746b3572d89ea3119724311820954d0c8d299be32b4d8d418da59028` | **VALID WITH MINOR FIXES** (F6 to F10) |
| Complete paper, version 2 (20:22); copy `audit-explicit/sharper/paper_e64c/` | `e64cec7e24744b0e027c592de6e7ae163a64aaa87ef1240bf70219c320b98423` | **VALID WITH MINOR FIXES** (F8, F9, F10, all in the section on computations; F6 and F7 are done) |
| **Complete paper, final version (21:14)**; copy `audit-explicit/sharper/paper_final/` | `5ec08a5a11ff58454db1c789c1998730f7f9aef2f852d44a8f88f1abc50d60a4` | **VALID.** All fixes F1 to F10 are in the text (Section 12) |

The audited text is `audit-bulk/CONSTRUCTOR-4-bulk_frozen.md` (sha256 `799255cb68085375335ff09be7ed2bb4f21d3ffa1facf3f43a954406521e21b9`). Two auditors have declared it valid.

At 19:40 the writer added the other parts of the paper in `paper-bulk/build/`. I read the parts that state or use the new theorem: `part0.tex` (abstract), `part1.tex`, `part2.tex`, `part6.tex`, `part9_template.tex`, `prov_sharp1.txt`. Copies are in `audit-explicit/sharper/build_frozen/`, hashes in `audit-explicit/sharper/hashes_build.txt`. The files `part4_build.tex` and `part5_build.tex` differed from the audited files only in one line break and three headings (compared with `diff`).

**State of this report: final.** The first verdict (Sections 1 to 7) was sent at 20:02. After that the writer put the fixes into the text and built the complete paper. Section 8 is the verdict on version 2 of the complete paper, with the answers to the four questions of the coordinator and to his four extra places. The texts for the writer are F9 in Section 8.7 and the text for line 806 in Section 8.8. **Section 12 is the final verdict, on the final version of the paper.** In Section 9 I checked the printed proofs of Theorem `thm:mean` and Corollary `cor:dos`. The verdict did not change.

## 1. Verdict: VALID WITH MINOR FIXES

(This is the verdict on the audited text and on versions 1 and 2 of the paper. The final version contains all fixes. Its verdict is VALID, see Section 12.)

The theorem is right as stated:

> \(q\ge1\), \(0<\rho\le\frac14\), \(A_1\ge30\); there is \(\varepsilon_0(q,\rho,A_1)>0\) (not computed) such that for every reduced \(\frac pq\), \(0<\varepsilon=|\alpha-\frac pq|\le\varepsilon_0\), \(\lambda=A\sqrt{q\varepsilon}\), \(30\le A\le A_1\), \(E=2\cos\kappa\) with \(\|2q\kappa/\pi\|\ge\rho\): \(\bigl|\frac{L(E)}{L_*(E)}-1\bigr|\le34A^{-5/2}\).

I derived every step of `part5.tex` again by hand. I found no gap and no wrong constant. No formula of the statement or of the proof has to be changed. The fixes concern the remark after the proof and a few sentences in other parts of the paper. **The writer may choose this theorem as the main version.** Its error is smaller than that of Theorem D′ for all \(A\), and it begins at \(A=30\) instead of \(70\). The price is a smaller \(\varepsilon_0\), which is not computed in both cases. The proof rests on the same two lemmas (one cell, Landau–Zener) as Theorem D′, and it is as safe.

### The three most serious issues

(State of the final verdict.)

1. **\(\varepsilon_0\) is not computed, and it is extremely small, even smaller than in Theorem D′.** The matrix of one cell has a norm of about \(e^{s^2/4}\), and the proof needs it with the absolute error \(\frac1{100}e^{-s_1^2/16}\), where \(s_1=A_1/(2\sin\frac{\pi\rho}{2q})\). All computations are far away from this range of \(\varepsilon\). They are not tests of the theorem. In Table 1 some deviations for \(A=70\) are even larger than the bound of the theorem, because \(\varepsilon=10^{-8}\) is not small enough. The text has to say this (fix F8). The final version says it.
2. **Status.** Sections 4 and 5 of the paper were written by one AI agent and checked by one other AI agent (me). There is no independent reconstruction and no human check. The proof that the power \(A^{-5/2}\) is optimal is my own argument, so I am not an independent referee of it; the writer has checked it. I am also the agent that audited Theorem 3 and Theorem D′. The Provenance of the paper says this, as far as it concerns the paper.
3. **Table 1 of the paper (computations, not part of the proofs).** One entry (\(\frac01\), \(A=70\), \(E=1.414\)) comes from an orbit that is not typical. It is \(613.06\), and the right value is about \(612.4\) (F10). One last digit is wrong (F9). In the final version the text explains the entry, and the digit is corrected.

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

## 8. The complete paper, version 2

| Version | sha256 of the tex file | Frozen copy in `audit-explicit/sharper/` |
|---|---|---|
| Version 1 (20:05, 21 pages) | `35a9d917746b3572d89ea3119724311820954d0c8d299be32b4d8d418da59028` | `paper_35a9/` |
| **Version 2 (20:22, 21 pages). This section is about it** | `e64cec7e24744b0e027c592de6e7ae163a64aaa87ef1240bf70219c320b98423` | `paper_e64c/` |
| Final version (21:14, 22 pages), see Section 12 | `5ec08a5a11ff58454db1c789c1998730f7f9aef2f852d44a8f88f1abc50d60a4` | `paper_final/` |

(Between versions 1 and 2 the folder contained for one minute the state `a92ca098…`. It is version 2 without F6 and F7; copy `paper_a92c/`.)

**Verdict for version 2: VALID WITH MINOR FIXES.** Theorem 1, Corollary 2, Remark 10 and their proofs are right. Three small fixes remain: F8, F9 and F10 (Sections 8.7 and 8.8). All of them are in Section 8 of the paper (floating point computations), which is not part of the proofs. I also agree with those points of the other reader that touch my part (Section 8.8), for example with R1 in the abstract. No formula, no constant of a theorem and no step of a proof has to be changed. The verdict for version 1 is the same, with F6 and F7 in addition.

Line numbers are those of version 2. Numbers and labels: Lemma 4 `lem:convex`, 5 `lem:cell`, 6 `lem:LZ`, 7 `lem:heights`, 8 `lem:bessel`, 9 `lem:growth`, Remark 10 `rem:next`, Theorem 3 `thm:mean`, Corollary 16 `cor:dos`; (2.10) `eq:sumphase`, (4.1) `eq:choiceT`, (4.2) `eq:choiceeps`, (4.6) `eq:modf`, (5.1) `eq:one`, (5.2) `eq:conv`, (5.3) `eq:final`, (5.4) `eq:next`.

### 8.1 Question 1: Sections 1.4, 4 and 5 against the audited text; fixes F1 to F5

I compared the whole paper with the three audited files by a script (`y12_compare_35a9_audited.txt`, `y12_compare_e64c_audited.txt`). These are *all* differences:

| Place in the paper | Difference to the audited file | Result |
|---|---|---|
| Section 2, (2.10) | "\(=\)" is now "\(\equiv\) modulo \(2\pi\)" | right, see 8.3 |
| Section 3, proof of Lemma 5 | one long display is printed in two lines | same content |
| Section 4, three headings | shorter | same content |
| Section 4, sentence before (4.3) | "modulo \(2\pi\)" added | right |
| Remark 10, first part | fix F1, first part | right |
| Remark 10, second part | fix F1, long form, and in version 2 also F6 | right, see 8.2 |

So the step tables in Sections 3 to 5 of this report hold for the paper. I have read the other parts of version 1 as well (they are the build files of 20:06).

Section 1.4 (lines 125 to 134): I read it sentence by sentence. It agrees with the proof. \(|f|\ge0.49\,s\,h_0^2\) is right, because Lemma 7 gives \(\frac12s'h_0^2\) and \(s'\ge s-\varpi\). One cosmetic point, no fix needed: "the inverse \(e^{-s^2/4}\) of the squared norm" is right only up to a bounded factor (the squared norm is about \(4e^{s^2/4}\)).

F1 to F5 are in the text, and they are right: F1 in lines 557 to 565, F2 and F3 in lines 128 to 132, F4 in line 806, F5 in line 826.

### 8.2 Question 2: the power \(A^{-5/2}\) is optimal (end of Remark 10)

The argument is mine (F1, long form). So I am not an independent referee of it. The line-by-line check of the writer (`CHANGES.md`, Section 3) is the only independent check. I read the printed text as if it were by somebody else and derived every step again. **It is right.**

**Is \(\beta\) a continuous function of \(\varepsilon\) on a whole interval?** Yes, on \(0<\varepsilon<\varepsilon_1=(\frac\varrho{2qT})^2\), where the three windows are disjoint. Fix \(\frac pq,\kappa,A,T\). Then \(\mathsf k,\varrho,r,s\) are fixed too. Lemmas 5 and 6 give, with all signs,
\[
\kappa_1=-\frac{\bar b_T^2}{|a_T|^2}\,e^{-2i(\chi_2+\chi_3)+i\chi'},\qquad
\beta\equiv2\phi_0+\pi+2\arg b_T+2(\chi_2+\chi_3)-\chi'\pmod{2\pi}.
\]

- \(\phi_0=\arg F_T\) and \(b_T\) do not depend on \(\varepsilon\), and \(b_T\ne0\), because \(|b_T|^2=|a_T|^2-1>0\).
- \(\chi_2=\chi_3=-\frac{s^2}8\int_{qT\sqrt\varepsilon}^{\varrho-qT\sqrt\varepsilon}\bigl(\cot\pi(\varrho-u)+\cot\pi(\varrho+u)\bigr)du\). The integrand does not contain \(\varepsilon\), and the limits are continuous in \(\varepsilon\). It is essential that Lemma 5 takes the integral here and not the sum of the \(d_n\). The sum would jump when \(\varepsilon\) changes. The proof of Lemma 5 and Remark 10 say this correctly ("differs … from an integral", "are integrals of (3.3)").
- \(\chi'=-\frac{2\pi r\mathsf k}q-\frac{2\pi\varrho^2}{q^2\varepsilon}\) is an admissible choice by (2.6) and (2.9). The phases \(b_j\) of the Gauss sums do not depend on \(\varepsilon\).

**Does the main term run through all values?** Yes. \(\frac{2\pi\varrho^2}{q^2\varepsilon}\) is continuous and decreasing in \(\varepsilon\), and it tends to \(+\infty\) for \(\varepsilon\to0\), because \(\varrho\ge\frac\rho2>0\). The other terms are \(O(\log\frac1\varepsilon)\) with a constant that depends on \(q,\rho,s,T\). So \(\beta\to+\infty\). By the intermediate value theorem \(\beta\) takes every value modulo \(2\pi\) in every interval \((0,\varepsilon')\).

**Are the error terms in (5.4) uniform there?** Yes. For given \(\delta'\) one first makes \(\varpi\) smaller and then chooses \(T\). Both depend only on \(q,\rho,A_1,\delta'\), and (4.1) does not contain \(\varepsilon\). Then \(\varepsilon_0\) is chosen. After that, (4.2), Lemmas 7 to 9, (5.1) and (5.2) hold for *all* \(0<\varepsilon\le\varepsilon_0\), with bounds that contain neither \(\varepsilon\) nor \(\beta\). The height \(h\) may jump between its three values when \(\varepsilon\) changes. This is harmless, because the error \(C(sh_0+\varpi^{1/2})\) is allowed for each of them. I also derived this error again: \(|\Delta S|\le\varpi+5sh_0^2\), and \(N\approx|\Delta S|^{-1}\) gives \(C|\Delta S|^{1/2}\).

**The other steps.**

- The series converges absolutely, so its integral against \(\cos\beta\) over \([0,2\pi]\) is \(\pi J_2(2s)\). Since \(\int_0^{2\pi}|\cos\beta|\,d\beta=4\), its largest modulus is at least \(\frac\pi4|J_2(2s)|\), and \(J_2(2s)=(\pi s)^{-1/2}\bigl(\cos(2s-\frac{5\pi}4)+O(\frac1s)\bigr)\).
- Order of the choices: \(\frac pq\) and \(\kappa\); a large \(A\) with \(|\cos(2s-\frac{5\pi}4)|\ge\frac12\); \(\delta'=c's^{-1/2}\); \(T\); then arbitrarily small \(\varepsilon\) with the best \(\beta\). Result: \(|\frac L{L_*}-1|\ge cs^{-5/2}\) with an absolute \(c>0\). In version 2 the text says this (F6).
- Numbers (`y10_optimal.txt`), for \(s\) in a grid on \([15,400)\): the maximum over \(\beta\) of the modulus of the series, times \(\sqrt s\), is between \(.29\) and \(1.05\) (truncation error at most \(.06\)). The lower bound \(\frac\pi4\sqrt s\,|J_2(2s)|\) is at least \(.20\) where \(|\cos(2s-\frac{5\pi}4)|\ge\frac12\).
- Section 6 shows the oscillation on the original operator.

(Not needed, only a remark: the condition on \(\cos(2s-\frac{5\pi}4)\) can be removed. With \(\cos2\beta\) in place of \(\cos\beta\) one gets the lower bound \(\frac\pi8|J_4(4s)|\). Where \(\cos(2s-\frac{5\pi}4)=0\) we have \(|\cos(4s-\frac{9\pi}4)|=2^{-1/2}\). So \(J_2(2s)\) and \(J_4(4s)\) are not both small, and the statement holds for every large \(A\).)

### 8.3 Question 3: (2.10) holds modulo \(2\pi\)

The correction of the writer is right. I had overlooked this point. The numbers \(b_j\) are phases, so they are fixed only modulo \(2\pi\), and (2.6) is a congruence. I looked for every place where (2.10) or \(\chi'\) is used:

| Lines | Use | Is "modulo \(2\pi\)" enough? |
|---|---|---|
| 403, 412 | \(e^{i(z_K^++z_K^-)}=e^{2iz_K}e^{i\chi'}\), this gives \(\kappa_1=\frac{b_2b_3}{a_1a_3}e^{i\chi'}\) | yes, it is an exponential |
| 565 | formula for \(\chi'\) in Remark 10, "modulo \(2\pi\)" | yes |

After this, \(\chi'\) enters only through \(\beta=2\phi_0-\arg\kappa_1\). And \(\beta\) enters only in \(\cos^2\frac\theta2\) (4.6), in the distance to \(\pi+2\pi\mathbb Z\) (4.7) and in \(\cos(k\beta)\) with integers \(k\) (4.8), (5.4). All of these are periodic.

The means over \(y\) in the proof of Lemma 9 need \(z_K=2\pi y+ih+c\) and \(z_K^++z_{K+1}^-=4\pi y+2ih+c'\). These are exact. They come from the definition (2.9) and not from (2.10). So nothing else changes.

### 8.4 Question 4: Theorem 1, Corollary 2, abstract

- **Theorem 1: right.** It is the statement of Section 2. \(34\cdot30^{-5/2}=.0069\), so \(0.99\) is right, and \(L_*\ge\frac{\lambda^2}{16}\) gives \(\frac{\lambda^2}{17}\).
- **Corollary 2: right**, see Section 4, (6). All numbers have been changed: \(900=30^2\), \(0.99\), \(30+n\), \(\frac{30+n}2\ge30\), \(34(\frac{30+n}2)^{-5/2}\).
- **Abstract: right**, with one exception in its second sentence, which I had overlooked. The other reader found it (R1, see 8.8): the question is open only for irrational \(\alpha\). The numbers of the abstract agree with Theorems 1 and 3.
- **Other places.** The old numbers 70, 63, 0.98, 4900 occur only in the history (Provenance), and 70 for the second half of Table 1. "At least \(30\,Q^{-1/2}\)" for \(\alpha=\frac1Q\) (line 149) is right, because \(q\varepsilon\ge\frac1Q\) for every \(\frac pq\ne\frac1Q\).

### 8.5 Question 4: the two tables

All entries agree with the raw outputs of the writer, except one rounding (F9). Then I computed all values again with my own program (`x5_operator.c`; other \(x\); 16 values of \(y\) at the same time; `y11_tables_a.txt`, `y11_tables_b.txt`).

**\(A=30\)** (22 values: Table 1, Table 2 and the four numbers in the text). They agree. The differences, divided by their standard errors, have the root mean square \(.80\) and the maximum \(2.7\). All entries of Table 1 are inside (5.3) and inside \(34A^{-5/2}\).

**\(A=70\)** (12 values). For these I took two more values of \(x\) (`y15_table_values.py`, `y15_run70.txt`), so each of my values is a mean over 64 starting points. Eleven values agree with the writer (\(|z|\le1.8\)). One does not: \(\frac pq=\frac01\), \(E=1.414\). Bold: my deviation is outside of (5.3).

| \(\frac pq\) | \(E\) | \(\frac{s^2}4\) | writer | own | own minus \(\frac{s^2}4\) | bound \(\frac3{2\sqrt s}\) |
|---|---|---|---|---|---|---|
| 0/1 | 1.782 | 1485.88 | 1485.93 (0.13) | 1485.96 (0.04) | +0.09 (0.04) | 0.17 |
| 0/1 | 1.414 | 612.50 | 613.06 (0.17), \(z=+3.5\) | 612.44 (0.03) | -0.06 (0.03) | 0.21 |
| 0/1 | 0.908 | 385.76 | 385.73 (0.12) | 385.82 (0.03) | +0.06 (0.03) | 0.24 |
| 0/1 | 0.497 | 326.44 | 326.36 (0.15) | 326.30 (0.03) | -0.14 (0.03) | 0.25 |
| 1/2 | 1.721 | 1181.87 | 1182.24 (0.12) | 1182.16 (0.03) | **+0.29 (0.03)** | 0.18 |
| 1/2 | 1.176 | 467.91 | 467.63 (0.13) | 467.75 (0.05) | -0.16 (0.05) | 0.23 |
| 1/2 | 0.558 | 332.10 | 332.16 (0.06) | 332.03 (0.04) | -0.07 (0.04) | 0.25 |
| 1/3 | 1.580 | 815.24 | 815.66 (0.07) | 815.64 (0.03) | **+0.40 (0.03)** | 0.20 |
| 1/3 | 1.323 | 544.28 | 544.17 (0.09) | 544.21 (0.03) | -0.07 (0.03) | 0.22 |
| 1/3 | 0.736 | 354.26 | 354.30 (0.11) | 354.30 (0.03) | +0.04 (0.03) | 0.24 |
| 2/5 | 1.541 | 753.74 | 752.91 (0.23) | 752.96 (0.07) | **-0.77 (0.07)** | 0.20 |
| 2/5 | 0.964 | 398.81 | 398.81 (0.07) | 398.83 (0.03) | +0.02 (0.03) | 0.24 |

*The entry \(\frac01\), \(E=1.414\).* The writer has \(613.06\,(0.17)\), my value is \(612.44\,(0.03)\). The reason is the starting point of his orbit. For \(q=1\) the phase \(z_K\) changes from cell to cell by \(2\pi(\frac12-\frac x\varepsilon)\), because \(\frac1\varepsilon=10^8\) is an even integer. I repeated his random numbers (`y14_orbits.py`): his \(x=0.134322824990\) gives \(\frac x\varepsilon=0.49899\) modulo \(1\). So the phase moves by only \(.001\) to \(.004\) turns per cell, and the phases of all 60 cells lie on an arc of \(15\) percent of the circle. His number is not a mean over \((x,y)\), and the blocks of the orbit are not independent, so the standard error is too small. The mean of \(\log|f|+\log|p_K|\) over the cells of this orbit (model with \(T\to\infty\)) is \(+.34\), and he measured \(\ell L-\frac{s^2}4=+.56\,(.17)\). The mean over all phases is close to \(0\). His program is right: with three other starting points, which I chose before the runs by their phases only, it gives \(612.38\,(.20)\), \(612.19\,(.17)\) and \(612.38\,(.20)\) (`y17_new_orbit.txt`). This is fix F10.

*Weaker effect.* In the rows \(\frac01\), \(E=1.782\) the phases of the cells are close to only eight values. There the model gives a shift of about one standard error, and no fix is needed.

**The table against the bound of the theorem.** The paper prints the bounds \(\frac3{2\sqrt s}\) and \(0.0008\) directly above the table. For \(A=70\) five deviations of the writer are larger than \(\frac3{2\sqrt s}\) (\(\frac01\) with \(1.414\); \(\frac12\) with \(1.721\) and \(1.176\); \(\frac13\) with \(1.580\); \(\frac25\) with \(1.541\)), and two quotients differ from \(1\) by more than \(34A^{-5/2}\) (\(\frac01\) with \(1.414\) and \(\frac25\) with \(1.541\)). My run confirms three of the five deviations and the second quotient. With \(\varepsilon=10^{-9}\) in place of \(10^{-8}\) these three become \(+.11\,(.04)\) for \(\frac25\) (before \(-.77\)), \(+.20\,(.04)\) for \(\frac13\) (before \(+.40\)) and \(+.09\,(.04)\) for \(\frac12\) (before \(+.29\)). The bounds are \(.20\), \(.20\) and \(.18\) (`y13_smaller_eps.txt`). With \(\varepsilon=10^{-10}\) the case \(\frac25\) gives \(+.03\,(.06)\) (`y19_eps10.txt`). So the deviations become smaller with \(\varepsilon\), as the writer expects. They do not contradict the theorem, because \(\varepsilon_0\) is much smaller than \(10^{-8}\). But the text must say that some entries are outside of the bound. This is fix F8.

**Better values.** `y15_tex.txt` contains all lines of Table 1 with my values (64 starting points each) in LaTeX form, and the six values of Table 2, if the writer wants them. They are not needed. My standard errors contain only the variation with \(y\). In the first line of Table 2 (\(q=1\), \(E=0\)) one also sees a small variation with \(x\) (\(8.79\) to \(8.94\)).

### 8.6 The changes of version 2, and the four places named by the coordinator

`y12_compare_e64c_35a9.txt` shows all differences between the two versions. Sections 2 to 5 (except the last sentence of Remark 10), Theorem 3, Section 7 up to Remark 15, the statement of Corollary 16 and both tables are the same. I checked every changed sentence.

**The four places:**

1. *Line 66, \(0.914\,L_*\) at \(E=0\).* **Right, and the citation is right.** I read the formulas in the arXiv version of Sadel and Schulz-Baldes (local copy `audit-average/refs/`). Section 2, Theorem 1(i): \(\gamma=\frac{\lambda^2D(\pi)}8\int_0^\pi\rho(\theta)(1+\cos4\theta)\,d\theta+\dots\). Section 8: \(p=\frac12D(0)+\frac12D(\pi)\cos^2(2\theta)\), \(q=-\frac12D(\pi)\sin(4\theta)\). For independent values \(D(0)=D(\pi)\), so \(q=\frac12p'\) and \(\rho\) is proportional to \(p^{-1/2}\). The integral is \(8\,\Gamma(\frac34)^2/\Gamma(\frac14)^2=.913893\) (`y16_center.txt`). With the variance \(\frac{\lambda^2}2\) we have \(D=\frac12\) and \(\frac{\lambda^2D}8=\frac{\lambda^2}{16}=L_*(0)\).
2. *Lines 123, 147, 154, 156.* **Right.**
   - Line 123: the alternative follows from Theorem 3(3), and \(\Lambda^7/C\) from Corollary 16. For \(\alpha=0\) the potential is \(\lambda\cos\), so \(\lambda<2\) is the subcritical range.
   - Line 147: \(0<|E|<2\) is right. Formula (6) of the source, \(\frac{\lambda^2D(\kappa)}{8\sin^2\kappa}\), needs a positive distance of \(\kappa\) to \(0,\frac\pi2,\pi\). The case \(E=0\) is formula (7) there, with a different constant, and the band edges are formula (8). \(D=\frac12\) gives \(L_*\).
   - Lines 154 and 156: "no lower bound for \(L\) at single energies" is right, and it agrees with the abstract and with lines 102 and 105. "In the cases (i) to (iii)" is right too. The edges paper has \(k\ge k_0>0\), so it does not cover \(E=\pm2\), and there is no conflict. The additions "in \((-2,2)\)" and "in \([-2,2]\)" (S4, S5 in 8.8) are good, because outside of \([-2,2]\) there are lower bounds.
3. *Line 46, the dense \(G_\delta\) set.* **Right.** It is Corollary 2(c). "Which has measure \(0\) in our construction" is right.
4. *\(\mathcal G\) has measure \(0\) (line 586).* **Right.** \(\varepsilon_n(q)\) depends on \(q\) and not on \(p\), so \(\mathcal O_n+1=\mathcal O_n\). From \((30+n)^2q\,\varepsilon_n(q)=\lambda_n(q)^2\le(2nC(2q+3))^{-4}\) we get \(q\,\varepsilon_n(q)\le C'n^{-6}q^{-4}\) with \(C'=(4C)^{-4}\). Since \(\lambda_n(q)\le\frac1n\), we have \(\varepsilon_n(q)\le\frac1{961\,q}<\frac1q\) for every \(n\). So only the at most \(q+1\) fractions in \([0,1]\) matter. "For large \(n\)" is not needed, but it is not wrong. The sum is at most \(2\sum_q2q\cdot C'n^{-6}q^{-5}=4C'n^{-6}\zeta(4)\to0\). \(\mathcal G\) lies in every \(\mathcal O_n\) and also has period \(1\).

**The other changes:**

| Place | Change | Result |
|---|---|---|
| Abstract | \(0<\lvert E\rvert<2\); "no lower bound" in place of "nothing" | right |
| Sections 1.3 and 1.6, limits of Theorem 3 | more careful sentences | right |
| Remark 10, last sentence | F6 | right |
| Corollary 16, beginning of the proof | \(\alpha\) is irrational, the skew-shift is minimal, the spectrum is the support of \(N_\lambda\), definition of a gap | right |
| Corollary 16, end of the proof | a gap longer than \(4at\) that meets \([-2+\delta,2-\delta]\) contains some \([E-at,E+at]\) with \(\lvert E\rvert\le2-\frac\delta2\) | right: on one side of the common point the gap has length more than \(2at\), and \(at\le\frac\delta2\) |
| Provenance | F7; a further agent has checked the proofs of Corollaries 2 and 16 | right. The second part agrees with `AUDIT-PAPER-BULK.md` |

### 8.7 Fixes for the paper

**Still to do in version 2: F8, F9, F10.** (Done in the final version.) All three are in Section 8 of the paper. For line 806 the text in Section 8.8 is better, because it also contains the fix R7 of the other reader. The text for F8 and F10 given here is a shorter form, for the case that R7 is not used.

**F8 and F10 (needed). Section 8 of the paper, end of line 806.** F8: the paper prints the bounds of the theorem directly above Table 1, and a reader who compares them with the columns for \(A=70\) finds entries outside of the bounds. The text must say this and give the reason. F10: one entry is not a mean value. I propose to leave the table as it is (it is the true output of the program) and to say this in the text. Another way is to replace the entry.

Old:

```latex
we found $138.38\ (0.05)$ and $73.34\ (0.04)$ in place of the numbers in the last two lines of the table.
```

New:

```latex
we found $138.38\ (0.05)$ and $73.34\ (0.04)$ in place of the numbers in the last two lines of the table. For $A=70$ some of the deviations in the table are even larger than the bound $\frac3{2\sqrt s}$. This does not contradict Theorem~\ref{thm:main}, because the number $\eps_0$ of our proof is much smaller than $10^{-8}$.

In the line $\frac pq=\frac01$, $E=1.414$ the value for $A=70$ has a further error. For $q=1$ and this $\eps$ the phase $z_K$ changes by almost the same angle from each cell to the next. For the starting point of this computation the angle is very small, and the phases of all $60$ cells lie on an arc of about $15$ percent of the circle. So the orbit does not give the mean over $(x,y)$. A second program, with $64$ other starting points, gave $612.44\ (0.03)$ and the quotient $0.9999$.
```

**F9 (trivial). Table 1, line 794.** For \(\frac pq=\frac12\) and \(\frac\kappa\pi=0.17\) we have \(E=2\cos(0.17\pi)=1.72148\). The entry was rounded twice.

Old:

```latex
$1/2$ & 1.722 & 217.08
```

New:

```latex
$1/2$ & 1.721 & 217.08
```

**Done in version 2: F6 and F7.** F7 (Provenance) is in Section 9. F6 was the last sentence of Remark 10. It should say what "optimal" means, because \(T\) and \(\varepsilon_0\) depend on \(\delta'\).

Old:

```latex
Hence the power $A^{-5/2}$ in \eqref{eq:main} is optimal.
```

New:

```latex
We use \eqref{eq:next}, where $\delta'$ is a small multiple of $s^{-1/2}$. So for fixed $\frac pq$ and $\kappa$ there are arbitrarily large $A$ and, for each of them, arbitrarily small $\eps$ with $\bigl|\frac{L(E)}{L_*(E)}-1\bigr|\ge cs^{-5/2}$. In this sense the power $A^{-5/2}$ in \eqref{eq:main} is optimal.
```

**Side remarks, no fix of version 2.**

- `CHANGES.md`, Section 4 (what Sections 4 and 5 use about the cells): the determinant \(1\) of the exact cell matrices is used too, in the proof of (4.12). This matters only if another paper quotes that list.
- The installed paper `papers/p185-lyapunov-exponent-skew-shift-bulk.tex` (`4ceac902…`, version with Theorem D′) still has the old sentence of F2 in line 127. It disappears when the final version is installed.

### 8.8 The list of the other reader

After my own verdict was complete (21:00) I read the list `audit-paper-bulk/fixes_e64c.md` (R1 to R8, S1 to S8) of the other reader. I compared only the points that touch my part.

- **R7 (line 806) is the same finding as F8.** We found it independently, and our numbers agree. His value for \(\frac01\), \(E=1.414\) is \(612.47\,(.05)\), mine is \(612.44\,(.03)\). He writes that the deviation in the table "seems to be statistical". The exact reason is the orbit (F10). For the quotient \(0.9989\) my values are \(752.96\,(.07)\), \(753.84\,(.04)\) and \(753.76\,(.06)\) for \(\varepsilon=10^{-8},10^{-9},10^{-10}\). They agree with his.
- R7 and my text for F8 and F10 change the same line. **Take the following text for the whole line 806. It replaces R7, F8 and F10.**

```latex
Some of the deviations of $\ell L$ from $\frac{s^2}4$ are larger than the standard error. For $A=70$ two of the quotients ($1.0009$ and $0.9989$) are outside of the first bound, and five of the twelve deviations are larger than the second one. This does not contradict Theorem~\ref{thm:main}, because the number $\eps_0$ of our proof is much smaller than $10^{-8}$. We see three reasons. First, a deviation of the size $s^{-1/2}$, which oscillates with $\eps$, remains for $\eps\to0$, see \eqref{eq:next}; it is always smaller than the second bound. Second, $\eps$ is not small enough. In the case with the quotient $0.9989$ another program gave $752.93\ (0.13)$, $753.77\ (0.05)$ and $753.71\ (0.12)$ for $\eps=10^{-8}$, $10^{-9}$ and $10^{-10}$; the predicted value is $753.74$. Also, for $\frac pq=\frac25$, $A=30$ and the smaller value $\eps=10^{-8}$ we found $138.38\ (0.05)$ and $73.34\ (0.04)$ in place of the numbers in the last two lines of the table. Third, one orbit is not typical. In the case with the quotient $1.0009$ we have $q=1$, and the phase $z_K$ changes by almost the same angle from each cell to the next. For the starting point of this computation the angle is very small, and the phases of all $60$ cells lie on an arc of about $15$ percent of the circle. So this orbit does not give the mean over $(x,y)$. With $64$ other starting points we found $612.44\ (0.03)$ and the quotient $0.9999$.
```

- **R1 (line 46): I agree.** For \(\alpha=0\) and \(0<\lambda<2\) we have \(L(0)=0\).
- **R6 (line 151): the new sentence agrees with Theorem 1** (\(2q+1\) intervals, positive part of the density of states for irrational \(\alpha\) and small \(\lambda\)). I did not check what it says about the preprint of Krüger.
- **R8 (line 826): I agree.** My verdict on Sections 4 and 5 was "valid with minor fixes".
- **S1, S6, S7: I agree.** S6 is in Section 1.4. The norm is \(|a|+|b|\) with \(|a|=e^{s^2/8}\), so it is between \(e^{s^2/8}\) and \(2e^{s^2/8}\). S7 agrees with the end of Remark 10.
- **S2 to S5: I agree.** S2 is more exact than the printed sentence: if \(\sum_qq\,\varepsilon_0(q)<\infty\), then almost every \(\alpha\) has only finitely many \(\frac pq\) with \(|\alpha-\frac pq|\le\varepsilon_0(q)\).
- R2 to R5 and S8 concern the literature. They are not my part.
- F9 is not in his list. It is still needed.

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
- Any statement that is uniform in \(q\) (`CONSTRUCTOR-5-uniform.md`). Other auditors work on it. The final version mentions such a result (abstract, lines 102 and 158). These sentences agree with the statements of the later paper, see Section 12. I did not check its proofs.
- Versions of the paper later than `5ec08a5a…`.

## 11. Files

Folder `audit-explicit/sharper/`: `y1_constants` (all constants, interval arithmetic), `y2_heights` (adversarial test of the lemma on three heights), `y3_bessel` (Bessel lemma), `y4_onecell` (one cell with worst errors, 130 digits), `y5_beta` (drift, Landau–Zener phase), `y6_next`, `y8_small` (next term on the original operator), `y7_author_rows` (next term against the writer's measured rows), `y9_growth_model` (Lemma growth on the model), `y10_optimal` (size of the series), `y11_tables` (Tables 1 and 2 with my own program; outputs `_a` for \(A=30\), `_b` for \(A=70\)), `y12_compare` (text comparison), `y13_smaller_eps` (\(A=70\), \(\varepsilon=10^{-9}\)), `y14_orbits` (phases of the cells on the writer's orbits), `y15_table_values` (better values for the tables; outputs `y15_run70`, `y15_run30`, `y15_tex`), `y16_center` (constant at \(E=0\)), `y17_new_orbit` (writer's program with other starting points), `y18_apply_fixes` (applies F8 to F10 to a copy of version 2 and compiles it), `y20_combined` (the same with the list of the other reader), `y21_final` (all changes of the final version, section by section), `y22_build_final` (own compilation of the final version, labels, citations, tables, minimum of \(|f|\) on the real line); each with `.py` and `.txt`. `y19_eps10.txt` is one run of `x5_operator` with \(\varepsilon=10^{-10}\); its first line gives the parameters. `y11_tables_a_badx.txt` is a first attempt with \(x=.2718\). There \(\frac1\varepsilon\) is an integer and for \(q=1\) all cells of a run have the same phase, so it is not a mean value; I kept it only for the record. Frozen copies: `build_frozen/` (19:40), `build_frozen_2002/`, `build_frozen_2006/`, `num_frozen/`, `paper_35a9/`, `paper_a92c/`, `paper_e64c/`, `paper_final/`, `../part3_frozen.tex`, `../part4_frozen.tex`, `../part5_frozen.tex`; hashes in `hashes_*.txt`. The operator program is `../x5_operator.c`.

## 12. Final version

Written at 21:18 UTC. The writer finished the final version at 21:14. Files in `/home/ubuntu/work/build/p185b/`, copy in `audit-explicit/sharper/paper_final/`:

| File | sha256 |
|---|---|
| `p185-lyapunov-exponent-skew-shift-bulk.tex` | `5ec08a5a11ff58454db1c789c1998730f7f9aef2f852d44a8f88f1abc50d60a4` |
| `p185-lyapunov-exponent-skew-shift-bulk.pdf` (22 pages) | `afb982bf0bc86e12ebe082f13a3d4417ebaf7371a1f673208267885223244f66` |
| `CHANGES.md` | `f99af97e1bf8d4b590e20fcedbd3857b30e39f77978eca340a0d560d192c7582` |

**Final verdict: VALID.** All fixes F1 to F10 are in the text. I found no new error. The verdict is about the abstract, Theorem 1, Corollary 2, Theorem 3, Corollary 16, Remark 10, their proofs and Section 8. The label stays "audited, not independently reconstructed". No human has checked the proofs. The three most serious issues of Section 1 stay as they are; the third one is now explained in the text of the paper.

**How I compared.** A program listed every changed place against version 2 and against version 2 with all accepted fixes (`y21_final.txt`). Against version 2 there are 19 changed places. All of them are in the table of `CHANGES.md`. Sections 2 to 7 are the same letter by letter, so also Sections 4 and 5. I read all changed lines.

**The changed lines of the abstract and of Sections 1.4 and 8** (line numbers of the final version):

| Line | Change | Result |
|---|---|---|
| 46, abstract | "For irrational \(\alpha\) it is open …" (R1) | right |
| 46, abstract | "In this paper we obtain no lower bound … (a later paper treats special intervals of couplings for almost every \(\alpha\))" | right, see [LU] below |
| 126, Section 1.4 | the norm is \(e^{s^2/8}\) up to a bounded factor (S6) | right, the factor is between \(1\) and \(2\) |
| 128, Section 1.4 | new: "\(f\) has no real zeros, but it can be very small at real points" | right. For real \(z\) the number \(\zeta(z)\) is real, so \(\lvert f\rvert\ge1-\lvert\kappa_1\rvert=\lvert a\rvert^{-2}>0\). This value is attained: for \(\tau=0\) the angle \(\theta\) in (4.6) changes by \(-4\pi\) in one period, so it meets \(\pi+2\pi\mathbb Z\). Numbers in `y22_build_final.txt` |
| 796, Table 1 | F9 | right, no other entry of the tables was changed |
| 808, after Table 1 | the text of Section 8.8, word for word | right. A program counted two quotients and five deviations in the printed table. The three values for \(0.9989\) agree with the raw output of the other reader (`audit-paper-bulk/t1_eps.txt`) and with my values |

**Other changed lines that touch the theorems or this audit:**

| Line | Change | Result |
|---|---|---|
| 78 | "For fixed \(\frac pq\) and \(\kappa\) the power \(A^{-5/2}\) cannot be improved" (S7) | right, this is what the end of Remark 10 proves |
| 84 | \(0<m<2q\) (S1) | right |
| 102 | for almost every \(\alpha\) one needs \(\sum_qq\,\varepsilon_0(q)=\infty\) | right, by the lemma of Borel and Cantelli |
| 102, 158 | sentences on the later paper [LU] | right. I compared them with its text (`7d7107a0…`, 21:12). Its Theorem 1 has the condition \(\lvert\alpha-\frac pq\rvert\le\eta_0q^{-2}\) with \(\eta_0\) independent of \(q\), for fractions from an explicit class, and the error \(C_0\frac{\log A}A\). Its Corollary 2 is about almost every \(\alpha\) and intervals of couplings that tend to \(0\). I did not check its proofs |
| 105, 156 | "in \((-2,2)\)", "in \([-2,2]\)", "this paper gives" | right |
| 123 | "As far as Theorem 3 says, all energies …" | right. The addition is needed, because by [LU] there are such couplings with \(L>0\) on a part of the spectrum |
| 828, Provenance | R8, R8b | right. The sentences about my part are right |

Lines 62, 66, 139, 143, 149, 153 and the bibliography are about the literature. I read them, but they are not part of my audit. Two facts I can confirm: line 149 agrees with the introduction of Shamis and Spencer, which I read for `AUDIT-3-average.md`, and the sentence on the gaps in line 62 agrees with the abstract of `papers/p192-skew-shift-spectral-gaps.tex`.

**Build** (`y22_build_final.txt`): my own compilation gives 22 pages, no error, no undefined reference, no overfull box. The text of the delivered PDF is the same as the text of my PDF. All 85 labels have the same numbers as in version 2. Every citation has an entry, and every entry is cited.

**For the installation (not an error of the paper):** line 866 names the file `papers/p185-lyapunov-exponent-skew-shift-almost-every-frequency.pdf`. At 21:15 this file was not in `papers/`. So the two papers should be installed together. The folder `papers/` still contains the old version `4ceac902…` of the present paper.
