*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-2.md`; the corrections F1 to F8 are made in the published version. sha256 of the original report: 37e0f11e8367ea4b1dac05544853d4c9fe675d77b6720a980017e83072f749bb.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# P156, second part: audit B of Sections 4 and 8–11

30 December 2026.

**Object.** `RESULT-2.md`, sha256 `dcb4515d82daebd112c6230e90d5aa9329ff699a9c55d1866a377d3e66565293` (checked). Line numbers below refer to this file.

**Scope.** Section 4 (Lemmas 14–16, Proposition K), Section 8 (Proposition D), Section 9 (Proposition E), Section 10 (Proposition F, the IDS, Lemma 17, Theorems 1 and 2, Corollary), Section 11 (scope, sources, novelty). Sections 0–3 and 5–7 belong to the other referee. My verdicts take them as given. I read them as well and saw no error, but that is not a verdict.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Lemma 14 (branches) | VALID |
| Lemma 15 (determinants) | VALID |
| Lemma 16 | VALID |
| Proposition K | VALID |
| Proposition D | VALID |
| Proposition E | VALID |
| Proposition F | VALID |
| 10.2: equidistribution, existence of the IDS | VALID |
| Lemma 17 | VALID |
| Theorem 1 | VALID |
| Theorem 2 | VALID |
| Corollary (1) | VALID |
| Corollary (2) | VALID |
| Section 11 | VALID WITH MINOR FIXES |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

The mathematics needs no change. I found no gap, no constant that is used before it is chosen, no hidden dependence and no wrong exponent. All fixes concern sentences of Section 11 on the literature and on the numerical test (F1–F8 below). They do not touch a statement, a constant or a proof. As far as I could find, the theorems are new.

## 2. Findings

Each finding gives the place, what is wrong, how serious it is, and the corrected text.

**F1. Section 11.3, [10], line 618. Minor, wrong fact.**
The note says that Y. Shi, Hexagon 2612.05306v3, has "no modulus of continuity". Lemma 2.5 of that paper (p. 12) is one: "The density of states satisfies ν([E − h, E + h]) ≤ C exp(−c|log h|^ξ), 0 < h < 1/2, on the compact energy interval, after a possible decrease of ξ." The exponent is not specified, so this is no competitor.
*Corrected:* "… and absolute continuity of the IDS there; its Lemma 2.5 gives, on compact energy intervals in this region, the modulus with some exponent $`\xi>0`$ that is not specified."
The next sentence of the note, on the author's own verification, is correct (p. 5: "The author's own verification of the entire proof is still in progress").

**F2. Section 11.2, first bullet, line 593. Minor, credit.**
The note credits the first large deviation estimate for several frequencies to Goldstein and Schlag [6]. It is due to J. Bourgain and M. Goldstein, Ann. of Math. 152 (2000), 835–879. The source [6] says so itself (ESI 845, start of Section 8; its reference [4] is that paper, then a preprint): "In fact, [4] contains a direct proof of a large deviation theorem for monodromy matrices in the case of several frequencies by means of Fourier series." Section 9 and Remark 9.3 say the same and compare the exponents for $`d=2`$. The modulus of continuity is due to [6].
*Corrected:* "… for the skew-shift; for several frequencies the first large deviation estimate is due to Bourgain and Goldstein (Ann. of Math. 152 (2000); known through [6], Sections 8 and 9), and the modulus of continuity to Goldstein and Schlag [6]."

**F3. Section 11.3. Optional additions, no error.**
These papers are close to the subject and are not mentioned. None of them has a better exponent.

* W. Liu, M. Powell, X. Wang, arXiv:2411.00176v1 (31 October 2024): every orbit of length $`N`$ of the skew-shift on $`𝕋^b`$ visits a semialgebraic set of small measure at most $`CN^{1-1/(\tau b\psi(b))+\varepsilon}`$ times, where $`\tau`$ is the Diophantine exponent there; for $`b=2`$ this is $`CN^{1-1/(4\tau)+\varepsilon}`$ (their (22), (24)). This is the natural comparison for C($`N`$) and Lemma 9.
* M. Goldstein, W. Schlag, M. Voda, arXiv:1610.00380v1, Proposition 2.9: exponent $`\sigma/4`$ for several frequencies. Remark 2.10: "essentially proved in [GS01, Prop. 10.2]". So [6] was still the reference in 2016.
* P. Duarte, S. Klein, arXiv:1603.06851v3, Theorem 1.2: weak Hölder continuity for cocycles over torus translations, exponent not specified.
* K. Tao, arXiv:1712.07900v2 (1 May 2018): skew-shift, $`v`$ a function of one angle, exponent not specified.

**F4. Section 11.3, [2], line 608. Very minor, precision.**
The note says that the exponent $`s`$ of arXiv:2606.23316v2 "is not specified". The paper says that its exponents are "positive and explicit in the proof, but are not optimized". Following (4.17), (4.23), (3.20) and (6.24) I get for $`d=1`$ the value $`1/(65536(\kappa+1)(\kappa+3))<2\cdot10^{-6}`$, where $`\kappa`$ is the Diophantine exponent. So the comparison does not change.
*Corrected:* "… with some $`s\in(0,1)`$ that is explicit in the proof but very small."

**F5. Section 11.2, third bullet, line 595. Very minor, missing source.**
The sentence on Bourgain, Goldstein and Schlag, Acta Math. 188 (2002), 41–86, Lemma 3.3, names no source, although 11.2 says that papers without a number are known "through the sources named here". The sentence is true. Section 3 of that paper argues that many lattice points close to an algebraic curve would give many small triangles, which the arithmetic condition excludes; the bound is $`N^{1-\delta_0}`$. *Corrected:* name the place where it was read.

**F6. Section 11.2, third bullet, line 595. Minor, credit.**
The version of the determinant method with two parameters is older than Ann. Inst. Fourier 55 (2005). That paper takes exactly this step from its reference [10] (p. 1511: "Now by [10], Lemma 4.4 and Remark 4.5, …"), and [10] is J. Pila, *Integer points on the dilation of a subanalytic surface*, Quart. J. Math. 55 (2004), 207–223. Also, "I know it from [5]" does not cover the 2005 paper: [5] (arXiv:2312.12890v3) cites Pila–Wilkie and Marmon, but neither of these two papers of Pila.
*Corrected:* "… the version with two parameters (first a few surfaces, then curves) goes back to Pila (Quart. J. Math. 55 (2004), 207–223; Ann. Inst. Fourier 55 (2005), 1501–1516) and Pila and Wilkie (Duke Math. J. 133 (2006)); see also Marmon (J. Math. Sci. 171 (2010)). I know the method from [5]."

**F7. Section 11.3, "Potentials of one angle", line 622. Very minor, precision.**
"These results do not concern (a) or (b)" is slightly too strong. Theorem 1.1 of Ge, You, Zhao, arXiv:2009.08004v1, also covers their operators (1.5), and the special case (1.6) is the operator on $`ℤ`$ with $`d`$ frequencies and the *small* potential $`\lambda^{-1}V`$.
*Corrected:* "These results do not concern (a), nor (b) at large coupling (arXiv:2009.08004v1 also covers $`d`$ frequencies with a small potential, like [9])."

**F8. Section 11.4, first bullet, line 628. Very minor, wording.**
"This is consistent with Lemma 9 and shows how far the bound $`N^{\varepsilon'/2}`$ is from the truth" can mislead. Since $`\varepsilon'\le\frac1{40}`$, we have $`N^{\varepsilon'/2}<1.1`$ for $`N\le1600`$, while three visits are forced in every solved test case. So at the tested $`N`$ the inequality of Lemma 9 is false, and the lemma is only a statement about $`N\ge N_1`$: $`N^{\varepsilon'/2}\ge3`$ needs $`N\ge3^{80}>10^{38}`$. The counts quoted in the note agree with its log file (25081 solved cases, maximum 5, resp. 3).
*Corrected:* "This does not test the inequality of Lemma 9, which concerns $`N\ge N_1`$ with a very large $`N_1`$ (for $`N\le1600`$ we have $`N^{\varepsilon'/2}<1.1`$). It suggests that the number of visits is bounded, so that $`N^{\varepsilon'/2}`$ is far from the truth for large $`N`$."

**Cosmetic remarks.**

* Line 562, proof of Theorem 1: the case that $`|E|>\lambda e_0`$ and $`E'`$ lies in the other component of $`ℝ\setminus[-\lambda e_0,\lambda e_0]`$ is not mentioned. It cannot occur, because $`h\le\frac12<2\lambda e_0`$. Half a sentence is enough.
* Line 614: the statement "$`\frac18-\varepsilon`$ for almost every $`\omega`$" is Theorem 3.6 and Corollary 3.10 of [1] [3.3, 3.6 in v1]. Add these numbers.
* Lines 597 and 629: two references to internal working procedures should be reworded in a public version.

## 3. Answers to the special questions

**(a) Proposition K.**
*Both applications satisfy the hypotheses.*
In Lemma 9, $`\delta=3M(3C_R\delta_0)^{1/M}=CN^{-C_3-A_2-1}\le N^{-C_3}\delta_1`$. (K1) holds because the exceptional $`X'`$ have total length at most $`2M(3C_R\delta_0)^{1/M}<\delta`$. In (K2), Lemma 13 gives $`\ell\le CN^{-A-1}`$, against $`\ell\ge cN^{-A}`$.
In Proposition E, $`N^{C_3}\delta\le\lambda^{C_3q-\frac12q^{4.9}}\le\lambda^{-2q^3}=\delta_1`$. (K1) follows from (9.2) and (9.3), and a failure of (K2) is a $`q`$-datum, which P($`q`$) excludes.

*The order of the constants has no loop.* It is $`\varepsilon\to\kappa\to d_1\to(d,n_1,C_4)\to`$ the exponents $`C(d_1)`$ of the determinant errors $`\to C_5=2d_1+1\to C_6>C(d_1)+1\to C_3\to N_3(T,\varepsilon)`$. The map $`T`$ enters only multiplicative constants, so $`C_3`$ depends on $`\varepsilon`$ only, as claimed. In Lemma 9 the order is $`C_3,r_1\to A_2\to C_*`$.

*Ranges, $`\tau=0`$, large or negative $`\tau`$.* $`|l_j|\le N+1`$ and $`|m_j|\le C(\tau)N^2`$ (at most $`N+1`$ if $`\tau=0`$). The weights $`w(𝖺)=𝖺_1+𝖺_2+2𝖺_3`$ and $`h\le2d_1`$ cover every $`\tau`$; for $`\tau=0`$ they are only wasteful. A large $`|\tau|`$ changes $`N_3`$ and nothing else. (T2) is not used here.

*Determinants.* $`\sum w(𝖺)=4\binom{d_1+3}4\le0.19d_1^4`$ and $`\kappa e_2(n_1)\ge0.36d_1^4`$, so the first determinant is an integer of modulus $`\le CN^{-1}`$. In 4.6 the exponent is at most $`2d_1n_2-9d_1n_2=-7d_1n_2`$.

*Surface, curve, second surface.* $`\Pi_0`$ has at most $`d_1`$ irreducible factors over $`ℚ`$. $`B_1\mapsto B_1^*`$ is a triangular automorphism and is exact at the orbit points. The normalized coefficient $`a_{i_0}`$ is not small by Lemma 16, which excludes $`G_\pm\equiv0`$. $`\Pi`$ and $`\Pi_2`$ are coprime over $`ℚ`$, hence over $`ℝ`$. $`\Pi^*`$ has positive degree in $`u`$. So $`B_2\ne0`$, $`\deg B_2\le4d_1^2=d`$, and $`B_2`$ vanishes *exactly* at the points of $`𝔑_6`$. Lemma 16 then ends the proof. The final count is $`N^{3\kappa}𝒟^{31}\le N^{4\kappa}=N^{\varepsilon'/2}`$.

*Degenerate cases.* Vertical components ($`P`$ has a factor in $`s`$ only) go into $`I_{exc}`$ and cost at most one $`j`$ per zero. Multiple components disappear in the square-free $`P_1`$. Constant $`B`$, $`\deg_w\Pi^*=0`$, $`\deg_u\Pi_2^*=0`$, $`h=0`$, $`|I'|<t_0`$, and empty sets $`𝔑_4`$, $`𝔑_6`$ are all covered.

**(b) Proposition D.**
The proof does not need exactly one resonant site. It allows up to $`b^{\varepsilon'/2}`$ of them and chooses one by the pigeonhole principle in Step 5. Sites at the ends of the block, or next to each other, only change the matrix $`K`$, and $`\|K\|\le3`$ in all cases. Levels at or near critical values of $`v`$ or of $`v(\cdot,y)`$ are covered, because Lemma 8 allows zeros of multiplicity up to $`M`$ and Lemma 13 holds uniformly on a compact parameter set. The bounds are uniform in $`e\in𝒦`$ and in $`z_0`$. The constants are chosen in the order $`(\eta_1,r_1,C_1),M\to c_0\to a_0\to q_D\to q_{\max}\to\lambda_D`$. The last contradiction, $`\lambda^{-2/(5r_1)}\le C_1(3/\lambda)^{1/r_1}`$, is correct.

**(c) Section 10.**
*From few bad blocks to large deviations.* This step is Proposition B inside the induction. C($`N`$) is stated for every $`z`$, LDT for every $`(x_0,y)`$ and $`e\in𝒦`$, so nothing is lost for special $`y`$ or energies. The induction is not circular: $`D(N)`$, $`D_1(N)`$ and all scales $`b(q_i)`$, $`D_1(b(q_i))`$ lie in $`[N_0,N)`$, and the chain $`q_i`$ ends in $`[q_D,q_*)`$.

*Existence of the IDS.* It exists for every $`z`$ and every integer $`\tau`$. (T2) is used only for the equidistribution with $`\tau=0`$. If $`\tau\ne0`$, Weyl's inequality needs only that $`\omega_2`$ is irrational.

*Boundary terms.* At most $`N-1`$ sites $`m`$ have a block that leaves $`[0,L-1]`$; they disappear after division by $`L`$. The bad set is closed and $`J_N`$ is open, so both limits go in the right direction.

*$`E\in\lambda𝒦`$, $`E'`$ arbitrary.* Lemma 17 uses good blocks at the energy $`E`$ only and moves to $`E_\psi\in J_N`$ by a resolvent estimate. $`E'/\lambda`$ need not lie in $`𝒦`$.

*Energies outside the spectrum, small $`h`$.* For $`|E|>\lambda e_0`$ both values of $`k`$ agree. For $`h>\frac12\lambda^{-4N_0}`$ the bound is absorbed in $`C`$, which may depend on $`\lambda`$. For smaller $`h`$ the choice of $`N`$ is correct.

**(d) Corollary (2).**
Yes. The finite set consists of the levels of Proposition 1(iii) and depends on $`v`$ only. $`\varepsilon`$, $`\varrho`$ and $`T`$ enter only $`\lambda_0`$, and $`\varepsilon`$, $`\varrho`$, $`T`$, $`\lambda`$ enter $`C`$.

**(e) Section 11.**
*Is it new?* I found no exponent above $`\frac1{18}`$ for the skew-shift with $`v`$ on $`𝕋^2`$ and none above $`\frac13`$ for two frequencies at large coupling.

*Is more than $`\frac13`$ known for two frequencies?* Not as far as I could find. Goldstein–Schlag–Voda refer to the result of 2001. Duarte–Klein, Powell and Shi do not specify the exponent. Liu has $`\frac18`$, and his Remark 3.7 calls $`\frac13`$ the better bound for $`b=2`$. The $`\frac12`$-Hölder results with several frequencies are for small potentials.

*Credit.* It is fair to Liu, to Bourgain–Goldstein–Schlag, to Goldstein–Schlag, to Bourgain and to Klein. The exceptions are F2 (Bourgain–Goldstein is missing), F5 and F6.

*Is a sentence stronger than what is proved?* No sentence about the theorems is. The scope in 11.1, Remark 1, the example $`v_r`$ and item 3 are correct. The comparison states honestly that (H) is more than "not constant" and that $`\lambda_0`$ depends on $`\varepsilon`$. Inaccurate are only the sentences in F1, F7 and F8.

## 4. How the proofs were checked

I derived every step of my part again, line by line, in several complete passes. The places where an error seemed most likely, and which are correct, are these.

* **Lemma 14.** The recursion for $`U_r`$ and $`\deg U_r\le(2r-1)𝒟`$; the derivative bounds need a constant sign of $`\xi^{(r)}`$ up to order $`\bar r+1`$, and this is provided; $`|I'|\ge t_0/4`$ and distance to $`\partial I_2`$ at least $`|I'|`$; the case $`|w|=B_0`$.
* **Lemma 16.** At most $`2(𝒟+d)^2+1`$ intervals; two points in one of them give length $`\ge2t_0`$ by (4.2); $`|\xi'|\le8C(n_1)/t_0=C_4/t_0`$, which is exactly what (K2) allows.
* **4.5.** The equivalence of norms costs $`\delta_2^{-h}(1+N)^h`$ with $`h\le2d_1`$; this is the reason for the condition on $`C_3`$.
* **Proposition D.** $`5Mc_0=\frac1{4r_1}`$ and $`8Mc_0=\frac2{5r_1}`$; the homotopy in $`\theta`$ (smallest singular value $`\ge\lambda^{3/4}-3`$); $`b^\beta/(2n)\ge q^4`$; $`(\frac{q^2}8-\frac12)c_0\ge3q`$.
* **Proposition E.** $`\deg P\le C(\log N)^{37}\le𝒟`$; both directions of (9.2) follow from Lemma 7 with $`s=\frac12`$ and $`s=\frac14`$; $`\det M_{\Lambda'}=0`$ is caught by the first inequality; $`\ell_1\ge\lambda^{-q}`$ because $`A_1=2A+4`$.
* **Lemma 17.** $`|m-q|\ge\frac N2-1`$; every site is $`q'`$ for at most two $`m`$; $`\lambda^{N/8}\ge32`$.
* **Uniformity (after Theorem 1).** The constants depend on $`T`$ through $`\tau`$, $`A`$, $`c_\omega`$ only. This is correct, because the equidistribution enters only as a limit $`L\to\infty`$.

**Attempts to break the statements, all without success.** $`\tau=0`$ with Liouville $`\omega_1`$; large and negative $`\tau`$; levels at minima and saddles, also with complex branches; constant $`Q`$ in Lemma 13; constant $`B`$ with $`\delta_1=1`$ in (K2); vertical and multiple components; orbits that are symmetric for even $`v`$; potentials $`u(ax+by)`$ (excluded by (H)); $`h`$ near $`\frac12`$; energies outside the spectrum.

**Tests** (evidence, not proof; files in `checks/part-2-audit-b`).

* Exact rational arithmetic for all exponents of 4.4 and 4.6 with $`\varepsilon'\in\{\frac1{40},\frac1{41},\frac1{50},\frac1{100},\frac1{333},\frac3{1000},\frac1{1000},\frac7{10007}\}`$.
* Exact integer points for $`\tau\in\{-7,-1,0,1,2,13\}`$; exact degrees of $`\Pi^*`$ and $`B_2`$ for $`\tau\in\{-2,0,1,3\}`$ and small $`d_1`$.
* Section 8, Step 2: number of zeros of $`\varphi`$ inside the circle for $`\theta=0`$ and $`\theta=1`$, with $`b=6`$, $`\lambda=10^{40}`$ and $`10^{200}`$, $`\tau=0,1`$, also at and near critical levels. The two numbers agree in all 16 cases.
* The recursion of Lemma 14, Lemmas 5 and 15, Weyl's inequality, the function $`v_r`$, and the formula in item 3 of 11.1.
* An independent count of visits: 6033 solved cases, at most 4 visits at the threshold $`N^{-2}`$ and never more than 3 at $`\max(N^{-3},10^{-8})`$.

**Earlier audits of the first part.** I read them after I had formed my opinion. They do not contradict these verdicts.

## 5. Sources and limits

**Opened and compared with Section 11.** Liu, Anal. PDE 15 (2022), 2061–2108 (published version) and arXiv:2007.00578v1; Goldstein–Schlag, ESI 845 (23 February 2000); arXiv:2606.23316v1 and v2; 1802.09678v1; 2310.10472v1; 1204.3086v3; 2312.12890v3; 2009.08004v1; 2606.29154v1; Hexagon 2612.05306v3; Bourgain, C. R. Acad. Sci. Paris 335 (2002), 529–531; Hadj Amor, C. R. Math. 343 (2006), 423–426. All theorem numbers and exponents that the note quotes from them are correct, except for the points in Section 2.

**Opened in addition.** arXiv:1610.00380v1, 1708.09711v1, 1603.06851v3, 1410.0909v2, 1712.07900v2, 1803.02035v2, 2411.00176v1, 2612.36474v1, math/0607302v2; Hexagon 2612.02384v1; Pila, Ann. Inst. Fourier 55 (2005), 1501–1516. Of arXiv:2603.07180v2, 1803.02034v1 and 1807.00233v1 I read the abstract pages only. Of Acta Math. 188 (2002), 41–86, I read parts of Sections 1, 3 and 4 as text from a search tool, not the original pages.

**Not openly available from here, hence not checked at the source.** Bourgain–Goldstein–Schlag, Comm. Math. Phys. 220 (2001) (abstract only); Schlag, Comm. Math. Phys. 223 (2001); Bourgain, J. Anal. Math. 96 (2005) and Lett. Math. Phys. 51 (2000). For Bourgain–Goldstein, Ann. of Math. 152 (2000), and Pila, Quart. J. Math. 55 (2004), I rely on the papers that quote them (F2, F6).

**Limits.** The novelty search used arXiv, Hexagon, Crossref and general web search on 30 December 2026; OpenAlex refused my requests (error 429). It cannot exclude an unindexed result. Nothing is formalized. The tests use small parameters, far below the scales $`N\ge N_0`$ of the proof.
