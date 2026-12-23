# AUDIT — P318 (random-wave-count): upper bounds for the number of nodal domains of random plane waves

Hostile audit, 22 December 2026, 12:04 to 13:47 UTC. AI-generated (Grok Build), like the claim itself. No human specialist has read
the claim or this audit.
Audited text: `audit/CONSTRUCTOR.audited.md`, a copy of `CONSTRUCTOR.md`, Version 1 of 22 December 2026 (486 lines), sha256
`d3b237e3117492f391d6ff666f580526a748b4aa07957016015b58180c30a87d`. Its programs and notes are frozen in `audit/frozen/`.
The author went on working in the folder. Of his later texts I audited only Theorem 3b with the smaller number $0.1743$, now $0.1738$ (`CHANGES.md`,
Change 3, and `scripts/cert4d.py`), at the coordinator's request: **Section 12, verdict VALID**. Sections 1 to 11 are about Version 1. A blind reconstruction (`BLIND.md`)
appeared in the folder at 13:04 UTC. I did not open it.

**Verdict: VALID WITH MINOR FIXES** (F1 to F6 in Section 7). The author has entered all six (version 1.1), and I compared the versions. So no fix of the claim is open.

I read the text twice from beginning to end and derived every formula again. I found no error in the proofs of Theorems 1, 2 and 3, of
the Corollary and of Proposition 7. There is one small gap in a side statement (Section 5.4 of the claim); F6 closes it. My own
programs confirm the number. "Minor" refers to the mathematics only. The corrections of the novelty statements, F1 to F5, are
necessary before the text is used in any way.

The three most serious issues:

1. **The number is not the best known one, and the device behind it is not new.** L. Eriksson (working paper of 15 December 2026, AI-assisted,
   not refereed, it names P318) proves $0.02628<\lim N/n<0.18856$ for the random plane wave. His upper bound uses the same idea as
   Theorem 1(a): an exact derivative along the nodal line is added to the curvature before absolute values are taken. $0.18856$ is
   better than $0.1924$. So two sentences are false: "the inequality with phi, the exact formula, the strictness and the number are
   new" (Section 11, for the inequality and the number), and "no rigorous bound below 0.2251 and no argument of the calibration type
   for c_LS is in the literature" (`NOTE.md`).
2. **A hidden assumption in Section 5.4.** The strictness for a fixed tangent direction is announced in Section 2 without it. The proof
   says "Assume that almost surely k != 0 at all points of Z with tau = +-u". The assumption follows from what is supposed anyway (F6).
3. **Scope and label.** The sheet asks for improvements "related to the application of the Faber-Krahn inequality". The proofs do not use
   that inequality. The only bound in the text that uses it is $0.294$, weaker than the bound of 1962. A smaller number alone is a
   constant-only improvement, which the rules of the hunt exclude. What is left as own progress is qualitative: the exact formula
   and the strictness for all fields and levels. The ergodic part of the exact formula is standard.

Abbreviations.

* **B1** = J. Bourgain, "On Pleijel's nodal domain theorem", [arXiv:1308.4422](https://arxiv.org/abs/1308.4422). **B2** = J. Bourgain, "On toral
  eigenfunctions and the random wave model", [arXiv:1303.2881](https://arxiv.org/abs/1303.2881).
* **ER** = L. Eriksson, "Two-sided bounds for the random plane wave nodal count and a sharp circle criterion", AIRR.SCIENCE,
  [ARR-2026-5EYKERMBNP98WVZJ, v1](https://airr.science/papers/ARR-2026-5EYKERMBNP98WVZJ/versions/v1/), deposited 15 December 2026, 19:30 UTC. The
  record says "Working paper", "no AIRR acceptance or peer review is claimed", "Developed with OpenAI GPT-6.3 Astra".
* **BMM** = D. Beliaev, M. McAuley, S. Muirhead, Probab. Theory Related Fields 178 (2020), [arXiv:1807.10209](https://arxiv.org/abs/1807.10209).
* **NS09**, **NS16** = F. Nazarov, M. Sodin, [arXiv:0706.2409](https://arxiv.org/abs/0706.2409) and [arXiv:1507.02017](https://arxiv.org/abs/1507.02017).
* **AAL** = D. Armentano, J.-M. Azaïs, J. R. León, "On a general Kac-Rice formula for the measure of a level set",
  [arXiv:2304.07424](https://arxiv.org/abs/2304.07424).
* RPW = random plane wave, covariance $J_0(|x-y|)$. $Z=\{f=l\}$, $Q_R=[0,R]^2$, $N_R$ = number of loops of $Z$ in $Q_R$, $c_{LS}$ = loops per unit
  area, $\langle\cdot\rangle$ = mean over $Z$ per unit area, $k$ = curvature, $\theta_T$ = angle by which the tangent turns on an arc of length $T$,
  $K(T)=\langle|\theta_T|\rangle/T$. $N/n$ stands for $4\pi c_{LS}$ of the RPW at level 0.

---

## 1. Claim as stated

For a centred stationary Gaussian field $f$ on $\mathbb R^2$ of class $C^2$ with nondegenerate $\nabla f(0)$ and every level $l$:

* **Theorem 1.** (a) $2\pi c_{LS}\le\langle|k+\varphi'|\rangle$ for every function $\varphi$ of the field seen from a point of $Z$ that is absolutely
  continuous along $Z$. (b) For the window functions $\varphi_T$ one has $k+\varphi_T'=\theta_T/T$, so $2\pi c_{LS}\le K(T)$.
  (c) $K(T)\le\langle|k|\rangle$, $K(T)\to\langle|k|\rangle$ for $T\to0$, $K(T)\to2\pi c_{LS}$ for $T\to\infty$. So
  $2\pi c_{LS}=\inf_\varphi\langle|k+\varphi'|\rangle=\lim_{T\to\infty}\langle|\theta_T|\rangle/T$.
* **Theorem 2.** If $(f_{11},f_{12},f_{22})(0)$ is nondegenerate, then $c_{LS}<\frac1{2\pi}\langle|k|\rangle$ for every $l$. Side statement (Section 5.4): the
  bound by the points with tangent $\pm u$ is strict too, for all $u$ outside at most five lines.
* **Theorem 3.** RPW, $l=0$: $c_{LS}<0.01532$, $4\pi c_{LS}<0.1924$, by $\varphi=-\frac85f_{\tau\tau\tau}\,(|\nabla f|^2+24f_{\tau\tau}^2+16f_{\tau\tau\tau}^2)^{-1/2}$ and a certificate in ball arithmetic.
* **Corollary.** The limit of $N(f_n)/n^2$ for random spherical harmonics, and $\lim N/n$ for Bourgain's toral eigenfunctions in B2, are at most $0.1924$.
* **Proposition 7.** The constraint "every loop has length at least $2\pi j_0$" (Faber–Krahn and isoperimetric inequality) does not improve the
  bound given by a minimising symmetric $\varphi_0$.
* **Not claimed:** the value of the constant, lower bounds, a statement on deterministic domains, a decision on the value $0.0624$.

## 2. Does it answer the sheet's question

Sheet P318 (`problems/p318-*/problem.tex`), quoting B1: *"From a rigorous point of view, it is not unreasonable to expect further improvements
related to the application of the Faber-Krahn inequality for random models …"* Question on the sheet: *"Faber-Krahn type rigorous
improvements for nodal counts of random models"*. What remains, according to the sheet: *"any smaller rigorous bound, in particular an
improvement by a Faber--Krahn argument for random waves, as the quotation suggests."*

| | Sheet / B1 | Claim | Match |
|---|---|---|---|
| Object | $\lim N/n$ in the random wave model | $4\pi c_{LS}$ of the RPW, spherical harmonics, the toral eigenfunctions of B2 | yes |
| Kind of result | "further improvements", rigorous | rigorous bound $0.1924$ after $0.2251$ | yes, but ER has $0.18856$ since 15 December |
| Method | "related to the application of the Faber-Krahn inequality" | curvature of the nodal line and exact derivatives | **no** |
| Faber–Krahn | wanted | gives $0.294$ alone (Section 9), adds nothing to a minimiser (Proposition 7) | a weak and a negative statement |
| Value of the constant (P307) | $(3\sqrt3-5)/\pi$? | nothing | **no** |

**Decision.** The question has no definite end point; it asks for improvements. The claim contains a rigorous improvement of the refereed
bound, but not of the best known bound, and not by the method that the question names. P307 is not touched.

## 3. Step-by-step check

Where the attacks requested by the coordinator ended:

| Attack | Result | Items |
|---|---|---|
| 1. Palm measure, invariance, arcs in a square, loops, $N_R/R^2$ | correct, also for spirals | 5–10 |
| 2. Theorem 1: Hopf, singularities of $\varphi$, integrability, ergodic theorem, $\hat k=0$, limits | correct | 11–15, 30 |
| 3. Theorem 2: support, Claim 2, sign change, exceptional directions | correct; small gap in 5.4 | 17–22 |
| 4. Theorem 3: Kac–Rice, jet law, $\varphi'$, constant, certificate | correct; four own computations | 23–31, Section 4 |
| 5. Known values | consistent | 38, Section 4 |
| 6. Corollary | correct | 32, 33 |
| 7. Novelty | number and inequality for the RPW not new | Section 5 |
| 8. Label | see Section 9 | |

### Sections 1 and 2 of the claim

1. **Normalisation. OK.** Weyl: $n=\text{area}\cdot\kappa^2/(4\pi)$ for wave number $\kappa$. So $N/n=c_{LS}\cdot4\pi$. On $S^2$: $\kappa^2=n(n+1)$, area $4\pi$, eigenvalue
   number $n^2(1+o(1))$, the same factor.
2. **Loops and domains. OK.** Every bounded nodal domain has exactly one outer boundary loop, and every loop is the outer boundary of
   exactly one domain (the one just inside). In $Q_R$ the two counts differ by at most a constant times $1+\#(Z\cap\partial Q_R)$, which is $O(R)$ in the
   mean. On the sphere domains = loops + 1; on the torus the difference is 0 or 1. The text does not say this; one line would help (O4).
3. **(2.1), orientation. OK.** $\nabla f\cdot\tau=0$ gives $D^2f(\tau,\tau)+k|\nabla f|=0$. Test: around a maximum $\{f>l\}$ is on the left, the loop runs
   counterclockwise, $k>0$, $D^2f(\tau,\tau)<0$.
4. **(2.2) and Borel sets. OK.** $B\mapsto E\int_{Z\cap B}F\,ds$ is a translation invariant measure, finite on the unit square.

### Section 3 of the claim

5. **Lemma 1. OK.** (i) If $f(x)=l$, $\nabla f(x)=0$, then at the centre $y$ of the small square $|f(y)-l|\le CMN^{-2}$ (second order, because the gradient
   vanishes at $x$) and $|\nabla f(y)|\le CMN^{-1}$. The bounded density of $(f,\nabla f)$ gives $N^2\cdot N^{-2}\cdot N^{-2}\to0$. (ii) On a side: $N\cdot N^{-2}\cdot N^{-1}\to0$.
   (iii) Area formula in one variable for almost every level; transversal zeros are stable, so $\#(Z_l\cap I)\le\liminf\#(Z_t\cap I)$; Fatou.
6. **Lemma 2 (upper half of Kac–Rice). OK.** The coarea formula gives equality for almost every level. $p\,G$ is continuous at $l$. Compact pieces
   of $Z_l$ are $C^1$ limits of pieces of $Z_{t_j}$, because $\nabla f\ne0$ on $Z_l$; $W\ge0$ is continuous there. So $\int_{Z_l}W\le\liminf\int_{Z_{t_j}}W$ and Fatou
   gives "$\le$". Only this direction is used in the proofs. (3.1): $|\nabla f||k|=|D^2f(\tau,\tau)|$; the conditional law given $f(0)=t$ has a mean affine in $t$
   and a fixed covariance, the set $\nabla f=0$ has measure 0, so $G$ is continuous.
7. **Lemma 3 (counting). OK.** A loop that meets $Q_R$ without lying in it crosses $\partial Q_R$ (it is connected, and touching is excluded by Lemma 1). It
   contributes at most 1. So $N_R\le\int_{Z\cap Q_R}ds/L\le N_R+\#(Z\cap\partial Q_R)$. Finiteness: $2\pi EN_R\le R^2\langle|k|\rangle$. The ergodic theorem is applied to the
   additive process $\int_{Z\cap B}ds/L$, which is stationary and integrable. The boundary term is summable along $R=j^2$; $N_R$ is monotone in $R$.
8. **Lemma 4 (invariance). OK.** $\int_{Z\cap Q_R}F(S_tx)\,ds=\int_{S_t(Z\cap Q_R)}F\,ds$. The symmetric difference of $S_t(Z\cap Q_R)$ and $Z\cap Q_R$ lies within distance
   $|t|$ of $\partial Q_R$, since $S_t$ moves points by at most $|t|$. Its mean length is $O((1+|t|)^2R)$. Loops shorter than $|t|$ do no harm.
9. **The measure $\hat P$. OK.** It is the Palm measure of the length measure, a finite measure. $\langle1\rangle\le p(l)E|\nabla f(0)|<\infty$. If $\langle1\rangle=0$, all
   averages vanish and there is nothing to prove; in fact $\langle1\rangle>0$, because $P(f(0)<l<f(x))>0$ for suitable small $x$ (O1). $k\in L^1(\hat P)$ by (3.1).
10. **Lemma 5 (an arc in a square turns by less than $2\pi$). OK, also for spirals.** Own proof. $\gamma$ runs from $p$ to $q$ in $Q$ and meets $\partial Q$ only at $p,q$;
    $\sigma$ is the boundary arc from $q$ to $p$, counterclockwise. $\gamma\sigma$ is a Jordan curve in $Q$, so its inside is in $Q$ and lies on the left of $\sigma$; the
    curve is counterclockwise. Let $n$ be the outer normal and $t$ the counterclockwise tangent of $\partial Q$. At $q$ the curve comes with direction
    $\cos a\,n+\sin a\,t$, $|a|<\pi/2$, and leaves with $t$: exterior angle $\pi/2-a\in(0,\pi)$. At $p$ it comes with $t$ and leaves with $-\cos b\,n+\sin b\,t$: exterior angle
    $\pi/2-b\in(0,\pi)$. With $c$ corners on $\sigma$, $0\le c\le4$,
    $$\int_\gamma k\,ds=2\pi-\frac{\pi c}2-\Big(\frac\pi2-a\Big)-\Big(\frac\pi2-b\Big)\in(-2\pi,2\pi).$$
    A spiral is no problem: it must come out again, and the Jordan curve theorem does the counting. An arc that touches $\partial Q$ does not occur
    (transversality), and a line that meets $\partial Q$ often is cut into arcs at every meeting point. $p\ne q$ and corners are excluded by Lemma 1.
    Numerical test: Section 4, `a8`. The largest turning found is $0.979\cdot2\pi$, so the constant $2\pi$ cannot be improved much.

### Section 4 of the claim (Theorem 1)

11. **(a). OK.** The tangent map of a simple closed $C^1$ curve has degree $\pm1$ (Hopf). $\varphi$ is absolutely continuous on the compact loop, so $\varphi'$ is integrable on it
    and has integral 0. No integrability of $\varphi$ or $\varphi'$ over the whole of $Z$ is needed: if $\langle|k+\varphi'|\rangle=\infty$ there is nothing to prove.
12. **(b). OK.** $\frac d{ds}\theta_u(S_sx)=k(S_{s+u}x)-k(S_sx)$. Averaging over $u\in[0,T]$ gives $\varphi_T'=\theta_T/T-k$. On a loop shorter than $T$ the window runs around more than
    once; $\varphi_T$ is still a function of the point. $|S_ux-x|\le u$ gives the disc of radius $T$.
13. **(c), $T\to0$. OK.** Fatou and $K(T)\le\langle|k|\rangle$. The latter is the triangle inequality and Lemma 4.
14. **(c), $T\to\infty$. OK.** Birkhoff's theorem in $L^1$ for a measurable flow on a finite measure space. Then $\langle|\theta_T|\rangle/T\to\langle|\hat k|\rangle$. No exchange of limits is
    hidden here: $L^1$ convergence gives the convergence of the $L^1$ norms. On a loop of length $L$ the limit is $\pm2\pi/L$.
15. **(4.1), $\hat k=0$ on unbounded components. OK.** Take for $\hat k$ the upper limit of the averages; it is constant along every component, because $k$ is bounded on compact
    arcs. So $U=\{\hat k>0\}\cap\{\text{unbounded}\}$ is a union of whole components. $Z\cap Q_R\cap U$ consists of arcs with both ends on $\partial Q_R$, at most $\frac12\#(Z\cap\partial Q_R)$ of them.
    By item 10, $R^2\langle\hat k1_U\rangle=E\int_{Z\cap Q_R\cap U}k\,ds\le2\pi\cdot\frac12\,E\#(Z\cap\partial Q_R)=O(R)$. Hence $\langle\hat k1_U\rangle=0$. Both signs. No assumption on the existence or number of
    unbounded components is needed, and ergodicity of $f$ is not needed.
16. **Remarks 4.1 to 4.3. OK.** Monotone along $T,2T,4T,\dots$ only; the text says so.

### Section 5 of the claim (Theorem 2)

17. **Claim 1. OK.** $E(\sum a_{ij}f_{ij}(0))^2=\int q^2\,d\rho$. The hypothesis implies (A2): if $\nabla f(0)$ were degenerate, $\operatorname{supp}\rho$ would lie in one line.
18. **Claim 2. OK.** A relation between the five functionals is a polynomial that vanishes on $\operatorname{supp}\rho$ (test with $\psi=\overline{P}\,1_{|\xi|\le r}$, which is bounded and has
    the right symmetry). Real and imaginary part give (5.2). Excluded directions: $\langle p_1,e\rangle=\pm\langle p_2,e\rangle$, two lines; the cubic form
    $(\alpha u+\beta v)^3-\alpha u^3-\beta v^3$, at most three lines, not identically 0 since the coefficient of $u^2v$ is $3\alpha^2\beta\ne0$. Outside them $a_3=a_0=0$, $a_4=0$, and then
    $a_1=a_2=0$ because $p_1,p_2$ are independent. Total at most five lines.
19. **Claim 3 (support). OK.** Cameron–Martin shift by $h_\psi$; laws equivalent; $P(\|f'-f''\|<\varepsilon)>0$ for independent copies by separability of $C^2(K)$. Any $\psi\in L^2(\rho)$ is
    allowed, so $\rho$ may have atoms, also at 0.
20. **5.3 (sign change). OK.** $h(0)=l$, $h_\tau=0$, $h_\nu=1$, $h_{\tau\tau}=0$ give $k(0)=0$ and $k'(0)=-h_{\tau\tau\tau}=-1$. Only the behaviour near 0 is used, so it does not
    matter whether the level line of $h$ meets a critical point later. For $f$ close to $h$ in $C^2$ there is an arc of length $\ge\delta$ of points whose window $[0,T]$
    contains both signs of $k$. On this set $|\theta_T|<\int_0^T|k|$ strictly. The set has positive mean length and $\langle|k|\rangle<\infty$, so $K(T)<\langle|k|\rangle$.
21. **Comparison with Swerling's bound. OK.** $\int_0^{2\pi}\#\{\tau=u\}\,du=\int|k|\,ds$, so the mean of $F(u)$ over $u$ is $\langle|k|\rangle/\pi$. For isotropic fields $F(u)/2=\langle|k|\rangle/(2\pi)$. I compared this with
    BMM, Proposition 1.15, for the RPW at every level: the same function of $l$. BMM remark that their bound is close to the truth for high
    levels; this does not contradict strictness.
22. **5.4 (fixed direction). GAP, small, closable.** The counting is right: $\sum\operatorname{sgn}k=\pm1$ over the points with $\tau=u$ on a loop; $m$ disjoint pairs $(+,-)$ do not change the
    sum; so at least $1+2m$ such points and at least one with $\tau=-u$. The construction of a pair is right too: the tangent angle is $-\eta s-s^2/2+\dots$, zeros at $s=0$ and
    $s\approx-2\eta$, first $k>0$, then $k<0$. But the proof needs $k\ne0$ at all points with $\tau=\pm u$, almost surely, and only assumes it. Section 2 states the result without this
    assumption. It follows from (A1) and (A2) alone: see F6. (For the constants in $O(\cdot)$ to be uniform take $\psi_\eta=\psi_0+\eta\psi_1$; possible since the functionals are linear.)

### Section 6 of the claim (random plane wave)

23. **(6.1), (6.2), with the derivative of the frame. OK.** $g'=D^2f(\nu,\tau)+\nabla f\cdot\nu'=b$, since $\nu'=-k\tau$ and $f_\tau=0$. $a'=D^3f(\tau,\tau,\tau)+2D^2f(\tau',\tau)=c+2kb$.
    $c'=D^4f(\tau^4)+3D^3f(\tau',\tau,\tau)=e+3kd$. With $k=-\alpha$: $\alpha'=\gamma-2\alpha\beta-\alpha\beta$, $\gamma'=\varepsilon-3\alpha\delta-\beta\gamma$. Also checked symbolically (`a2`) and by the author's finite differences (`rerun/check_formulas_AB_rerun.out`: largest difference $3\cdot10^{-7}$).
24. **Jet law (6.3). OK.** $\Delta f=-f$ and its derivatives are contained in the moments of the unit circle. By hand: $\operatorname{Var}a=\frac38-\frac14=\frac18$, $\operatorname{Var}b=\frac18$,
    $\operatorname{Var}c=\frac5{16}-\frac9{32}=\frac1{32}$, $E[d|g]=-\frac g4$, $\operatorname{Var}d=\frac1{16}-\frac1{32}=\frac1{32}$, $\operatorname{Var}(e|f)=\frac{35}{128}-\frac9{64}=\frac{17}{128}$,
    $\operatorname{Cov}(e,a|f)=-\frac5{16}+\frac3{16}=-\frac18$, so $e=-a+N(0,\frac1{128})$. The other covariances vanish by parity. The same law is Lemma 4 of ER.
25. **(6.4), (6.5). OK.** $\Lambda=(2\pi)^{-1/2}\cdot\frac{\sqrt\pi}2=\frac1{2\sqrt2}$ (Longuet-Higgins' mean length). The weight $|\nabla f|$ turns the density $2ge^{-g^2}$ into $\frac4{\sqrt\pi}g^2e^{-g^2}$. $4\pi c_{LS}\le2\Lambda A=A/\sqrt2$.
26. **$\varphi=0$. OK.** $E|a|=\frac1{\sqrt{4\pi}}$, $E_P\frac1g=\frac2{\sqrt\pi}$, $A=\frac1\pi$. This is Berry's $\langle|\kappa|\rangle=k/\pi$ (J. Phys. A 35 (2002), (38)) and gives $\frac1{\sqrt2\pi}$.
27. **(6.7). OK.** With $x=2\alpha$, $y=4\gamma$, $\delta=-\frac14+\tilde d/g$, $\varepsilon=-\alpha+\tilde e/g$:
    $k+\varphi'=-\frac12(x+x\varphi_y-y\varphi_x)-\beta(3x\varphi_x+y\varphi_y)-6x\varphi_y\,\tilde d/g+4\varphi_y\,\tilde e/g$, and
    $g^2\operatorname{Var}=\frac18(3x\varphi_x+y\varphi_y)^2+\frac{36}{32}x^2\varphi_y^2+\frac{16}{128}\varphi_y^2=\frac{s^2}4$.
28. **(6.8), (6.9). OK.** Density of $(g,x,y)$: $\frac4{\sqrt\pi}g^2e^{-g^2}\cdot\frac{g^2}\pi e^{-g^2(x^2+y^2)}$. Constant: $\frac2{\pi^{3/2}}\cdot\frac8{2^{5/2}\sqrt{2\pi}}=\frac2{\pi^2}$. $dx\,dy=G^{-4}dX\,dY$, $q^{-5/2}=G^5$, one factor $G$ goes
    into $J$ by homogeneity.
29. **Lemma 6. OK.** $J$ is a mixture of $|m\cos w+t\sin w|$, so convex, even, homogeneous, hence nondecreasing in $|m|$ and $|t|$. The closed form was checked to 171 digits.
30. **(2.3), (6.11), (6.12), admissibility. OK.** $D=P/G^2$, $P=1+5X^2$, $G^2+6X^2+6Y^2=6-5G^2$. $\varphi$ is a real-analytic function of the jet where $\nabla f\ne0$, and $\nabla f\ne0$ on all of
    $Z$ almost surely; there is no exceptional loop. $|\nabla\varphi|\le C(1+|x|+|y|)^{-1}$ gives $g|k+\varphi'|\le C(g+|a|+|b|+|d|+|e|)$, so Lemma 2 applies with $m=4$. The factor
    $1/g$ is cancelled by the weight $|\nabla f|$; there is no problem at $g\to0$.

### Section 7 of the claim (certificate)

31. **OK.** I read the program line by line. The domain $(X,v)\in[0,1]^2$ is compact and the integrand is bounded and continuous, so there are no tails and no
    singular points. ($P\ge1$; $\Psi$ is continuous at $(0,0)$ and at $t=0$.) Every cell gets upper bounds of $|\hat m|$, $\hat t$ and $\sqrt{1-X^2}$; by Lemma 6 $\Psi$ of the upper bounds
    is an upper bound. Absolute values: the program takes the upper end of $|\hat m|$, which is right. The cells cover the square. The result is an upper sum, not a
    quadrature. $0.27203/\sqrt2=0.192354<0.1924$ and $0.192354/(4\pi)=0.015307<0.01532$.

### Section 8 of the claim (Corollary)

32. **Spherical harmonics. OK.** NS09, Theorem 1.1, read: $N(f_n)/n^2\to a$ with exponentially small probability of deviation. The identification
    $a=4\pi c_{LS}$ follows from NS16, Theorem 3 with Sections 1.5.2 and 1.6.3 (both read): $N=(\nu\operatorname{vol}(X)+o(1))L^2$, $L=n$, $\operatorname{vol}=4\pi$, limit field RPW.
33. **Toral eigenfunctions. OK.** B2, Proposition 1 and Theorems 2 to 4, read. $-\Delta f=4\pi^2E'f$ with $E'=|\xi|^2$; $n\sim\pi E'$; $N\sim c_{LS}4\pi^2E'$; $N/n\to4\pi c_{LS}$. The remark that $E$ in
    B2's formula $4\pi N_E/E\to\sigma$ is the Laplace eigenvalue is right: B2 says $n\asymp E/(4\pi)$. The input is a theorem of B2, not proved here. With ER's number the same
    argument gives $0.18856$ (O3).

### Section 9 of the claim (Faber–Krahn)

34. **(9.1). OK.** Eigenvalue 1, so $\text{area}\ge\pi j_0^2$; $L^2\ge4\pi\,\text{area}$; $L\ge2\pi j_0=15.110$. The shortest loop in my samples has length 15.16 (`a5`).
35. **Alone it gives $0.294$. OK.** $4\pi\Lambda/(2\pi j_0)=1/(\sqrt2j_0)=0.2940$. This is a Faber–Krahn bound for random waves, better than Pleijel's $0.6917$ and weaker than
    $0.2251$.
36. **$F(t,\varphi)$ and Proposition 7. OK.** On a positive loop the bracket has integral $1-t+tL/L_0\ge1$. $D=\langle1_{Y>0}(1/L_0-k/2\pi+\psi')\rangle$, stationarity of $\varphi_0$ removes $\psi'$ and replaces $k/2\pi$ by $Y$;
    symmetry gives $D=\frac{\langle1\rangle}{2L_0}-\frac{\langle|k+2\pi\varphi_0'|\rangle}{4\pi}\ge\frac{\langle1\rangle}{4\pi}\big(\frac1{j_0}-\frac1\pi\big)>0$. The proposition is conditional: it supposes that a symmetric minimiser exists in $V$. The
    text says so. It speaks about the length of loops only, not about other uses of the Faber–Krahn inequality. So it must not be quoted as
    "Faber–Krahn cannot help".

### Section 10 of the claim (remarks)

37. **10.1. OK.** First variation $\langle\operatorname{sgn}(k)\varphi'\rangle=-2\sum\varphi\operatorname{sgn}k'$ over the zeros of $k$. Symmetric window: $\varphi=\frac{T^2}{24}k'+\dots$
38. **10.2. OK as a conditional remark.** If $4\pi c_{LS}\approx0.0589$, then some $T$ has $2K(T)<0.0624$. It is not evidence for or against the value. See the table in Section 4 for the size of $T$.
39. **10.3. OK**, stated as not proved.

### Sections 11 to 13 of the claim

40. **Quotations. OK.** I compared the quotations from B1, B2, BMM, NS09, NS16, AAL (Theorem 6.1) and Berry with the sources.
41. **Novelty sentence in Section 11, "best … that we found" in Section 1, "before: 0.2251" in the summary. ERROR** (of fact, not of proof). See Section 5, F1 to F4.

## 4. Computations

All runs on one core. My programs are independent of the author's: other formulas, other methods, own code.

| Check | Method | Result | File |
|---|---|---|---|
| Formulas (6.1)–(6.12) | symbolic (sympy), 40-digit comparison | all confirmed | `a2_symbolic.*` |
| The mean itself | Monte Carlo with exact 4-jets of the RPW, $4\cdot10^7$ samples, no use of (6.3)–(6.12) | $E_P\lvert k\rvert=0.318294$ (exact $0.318310$), $A/\sqrt2=0.191897\pm0.000033$ | `a1_jets_mc.*` |
| The integral | three different quadratures of dimension 3, 3, 2 | $A=0.271411924708$, $A/\sqrt2=0.191917212456$, $c_{LS}\le0.0152722865$ | `a3_quad.*` |
| Rigorous enclosure | own interval arithmetic with outward rounding, second order Taylor bounds, two-sided | $A/\sqrt2\in[0.191915009,\,0.191919301]$ | `a4_cert.*` |
| Certificate of the author | rerun, $n=800$, $1600$, $3200$ | identical digits: $\varphi=0$, $n=800$: $0.2257339033$; with $\varphi$, $n=1600$: $0.1923473394$; $n=3200$: $0.1921325104$ | `rerun/cert2d_*` |
| Lemma 5 | arcs of random plane waves in squares, $R=10,25,60$ | see below | `a8_arcs_in_square.*` |
| Best $\varphi(\alpha,\gamma)$ | convex minimisation over 42 basis functions | $A/\sqrt2\to0.19155$; the author says "about 0.1915" | `a9_optimum_2d.*` |
| ER, upper bound | symbolic check of his (6), (8); quadrature; Monte Carlo; his box sum (11) recomputed | value $0.188440$; box sum $0.188559903$ (his text: $\le0.188559904$) | `a6_*`, `a7_*` |

So the constant of Theorem 3 is right, and the bound is about $0.2\,\%$ above the exact value of the integral. $\varphi$ is nearly optimal in its class.

**Consistency with known values.** Everything is in the right order:

| Quantity | Value of $N/n$ | Source |
|---|---|---|
| lower bound | $1.39\cdot10^{-4}$ | Ingremeau–Rivera, [arXiv:1803.02228](https://arxiv.org/abs/1803.02228), Theorem 1.1 |
| lower bound | $0.02628$ | ER, Theorem 1 (proof not checked by me; no conflict with my simulation below) |
| simulations | $0.0589$ | Nastasescu, Konrad, quoted by Beliaev, Probab. Surveys 20 (2023) |
| Bogomolny–Schmit | $0.0624$ | prediction |
| upper bound | $0.18856$ | ER, Theorem 1 (argument and value confirmed) |
| **upper bound** | $\mathbf{0.1924}$ | **the claim** (confirmed) |
| upper bound | $0.2251$ | Swerling 1962, BMM Prop. 1.15, Krishnapur (quoted in B1, B2), Berry 2002 with Hopf's theorem |
| upper bound | $0.294$ | Section 9 of the claim (Faber–Krahn, isoperimetric inequality, mean length) |
| upper bound | $0.6917$ | Pleijel |

**Theorem 1(c) tested** (`a5`). I followed the nodal line of a random plane wave from a point with the Palm law (20000 samples, 300 directions, step 0.08). In the unit $N/n$, $2K(T)$ is the upper bound of
Theorem 1(b), and $\ell(T)=4\pi\langle1/L;\,L\le T\rangle$ counts only the loops of length at most $T$. So $\ell(T)\le4\pi c_{LS}\le2K(T)$ for every $T$.

| $T$ | 0.25 | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|---|---|---|---|
| $2K(T)$ | 0.2245 | 0.2211 | 0.2156 | 0.1910 | 0.1434 | 0.1116 | 0.0867 | 0.0734 | 0.0667 |
| $\ell(T)$ | 0 | 0 | 0 | 0 | 0 | 0.0180 | 0.0450 | 0.0530 | 0.0570 |

The standard error is 0.0015 for $T\le1$, 0.0012 for $T=2$ and at most 0.0009 for $T\ge4$. The upper values start at $0.2251$ and fall, the lower values rise, and the simulated value $0.0589$ stays between them.
This is what Theorem 1 says. Every closed line turned by $\pm2\pi$ (error $4\cdot10^{-15}$). The shortest loop had length $15.16$; inequality (9.1) demands $15.11$. The share of the nodal length on loops of length at
most 128 was $0.336$. My first test with 1000 samples and another seed (`a5_test.out`) gave $2K(128)=0.0586\pm0.0032$. This is 2.5 standard errors lower, and lower than each of the 20 batches of
1000 samples in the long run ($0.0616$ to $0.0759$). I take it as a fluctuation. Both samples together give $0.0663$.

**Lemma 5 tested** (`a8`). I took 120 random plane waves for each square $[0,R]^2$, looked for the zeros on the boundary (sign changes on a grid of step $0.05$, then bisection) and followed the nodal line from each of them until it left the square. Every arc
is counted from both ends. The numbers of zeros agree with the mean values $1080$, $2701$, $6482$ of the theory within the statistical error. A pair of zeros closer than $0.05$ can be missed; then its arcs are not in the table.

| $R$ | arcs | longest | $\max\lvert\int k\,ds\rvert/2\pi$ | share above $\frac12$ | share above $0.9$ | error of the identity in item 10 |
|---|---|---|---|---|---|---|
| 10 | 1090 | 25 | 0.860 | 8.6 % | 0 | $6\cdot10^{-15}$ |
| 25 | 2696 | 135 | 0.950 | 19.0 % | 0.15 % | $1\cdot10^{-14}$ |
| 60 | 6490 | 531 | 0.979 | 26.9 % | 0.40 % | $3\cdot10^{-14}$ |

All values are below 1. In one of the 360 fields the tracer with step $0.04$ jumped to another branch near a saddle point and gave the false value $2.31$. The identity showed the jump (error $4\pi$); with step
$0.01$ the value is $0.69$.

## 5. Literature check and novelty

### 5.1 The inequality with an exact derivative and the number: known for the RPW

ER, read at the source (PDF of 7 pages, sha256 `03abb41f…`), Theorem 1: for $r=18/5$ and $L>r$, $0.02628(1-r/L)^2<4EN(L)/L^2<0.18856$, and
$0.02628<\nu<0.18856$ with $\nu=\lim N/n$ in our notation. Abstract: "For the upper bound we change the signed curvature by an exact derivative
before taking absolute values."

| | ER, Section 4 | Claim |
|---|---|---|
| Inequality | (7): $2\pi N(L)\le\int_{Z\cap B_L}\lvert H/G+\frac d{ds}P(U,V)\rvert ds$, for the RPW | Theorem 1(a), every field and level, every admissible $\varphi$ |
| Function | $P=U(\frac65-\frac43V+\frac13V^2-\frac76U^2)$, $U=f_{\tau\tau\tau}$, $V=f_{\tau\tau\nu}+\frac14\lvert\nabla f\rvert$ | (2.3), a function of $f_{\tau\tau}/\lvert\nabla f\rvert$, $f_{\tau\tau\tau}/\lvert\nabla f\rvert$ |
| Jet law | Lemma 4 | (6.3), the same law |
| Number | $0.18856$ | $0.1924$ |
| Lower bound | $0.02628$ | none |
| Exact formula, unbounded lines | not there | Theorem 1(b), (c) |
| Strictness for other fields and levels | not there | Theorem 2 |
| Faber–Krahn as a constraint | not there | Proposition 7 |

ER is not refereed and AI-assisted, so it has the same standing as the claim. I checked its upper bound (Section 4 and display (11)) and found no error. I did
not check its lower bound. This project has treated such deposits as prior work before (log, P110 and P372). So priority for the device and for a
number below $0.2251$ is ER's. The author states in `CHANGES.md` (Change 2) that he did not know ER before he saw it in my folder, and that the idea of the
exact term came from the coordinator's task text.

### 5.2 The exact formula: a new combination, standard ergodic part

* That the $L^1$ distance of a function $k$ to the coboundaries is the $L^1$ norm of its ergodic average, and that it is approached by the functions $\varphi_T$, is standard. For maps:
  T. Adams, J. Rosenblatt, "Joint coboundaries", [arXiv:1701.03546](https://arxiv.org/abs/1701.03546), Section 2, use $f-A_nf=h-h\circ\tau$ with $h=\frac1n\sum S_kf$, the discrete form of
  Theorem 1(b).
* The geometric part is (4.1): unbounded level lines have mean turning 0. Together with Lemma 3 this gives $2\pi c_{LS}=\lim\langle|\theta_T|\rangle/T$. I did not find this formula, nor (4.1), in the literature.
* Related, but different:
  * I. Kay, P. Swerling, [J. Res. NBS 68D (1964)](https://doi.org/10.6028/jres.068d.105): the tangent angle along a contour as a random process is proposed as a subject; no count of loops.
  * R. Baxter, S. Kelland, F. Wu, [J. Phys. A 9 (1976) 397](https://doi.org/10.1088/0305-4470/9/3/009): polygons in lattice models get their weight from the turning angles at the corners (total $\pm2\pi$).
  * G. Foltin, [arXiv:nlin/0302049](https://arxiv.org/abs/nlin/0302049): mean number of nodal domains of random waves by auxiliary Potts spins (formal limit $q\to1$).
  * H. Biermé, A. Desolneux, [Ann. Appl. Probab. 30 (2020)](https://doi.org/10.1214/19-aap1508): mean of the signed total curvature of level lines. This gives the Euler characteristic, not the number of loops.
  * BMM, Theorem 1.9: another exact, non-local formula for $c_{LS}$, by saddle points.

### 5.3 Strictness

BMM say about the bounds in question that "there is no scope for improving these estimates using the same methods". Theorem 2 does not contradict this (it adds a new term). I found no earlier proof
that Swerling's bound is strict for all fields with nondegenerate Hessian and all levels. For the RPW at level 0 it follows from ER. The proof is soft: a sign change of $k$ has positive
probability.

### 5.4 What is new, as far as I found

1. The exact formula $2\pi c_{LS}=\inf_\varphi\langle|k+\varphi'|\rangle=\lim_T\langle|\theta_T|\rangle/T$ for every level and every field in the class.
2. Theorem 2 and its version for a fixed direction (Section 5.4).
3. Proposition 7 (a negative statement of small scope).

Not new: the bound with $\varphi=0$ (the claim says so); the inequality with $\varphi$ as a method for the RPW; a rigorous number below $0.2251$; the jet law. The Corollary is routine once a number is known.

### 5.5 What I searched

arXiv, web and GitHub code searches of 22 December 2026 for the Nazarov–Sodin constant with "upper bound", for "exact derivative", "calibration", "coboundary", "turning", "winding" with nodal or
level lines, and for Swerling's paper; the public collection openai/math (no text on this constant). ER is the only source with a bound below $0.2251$ that I found. This is not a proof of novelty.
Looked at, without a better bound:

* Kratz, survey, [math/0612577](https://arxiv.org/abs/math/0612577): level curves, length only. Priya, [arXiv:2012.10302](https://arxiv.org/abs/2012.10302), and Rivera–Vanneuville,
  [arXiv:1711.05009](https://arxiv.org/abs/1711.05009): concentration. Beliaev–McAuley–Muirhead, [arXiv:2303.07823](https://arxiv.org/abs/2303.07823): variance. Muirhead–Rivera–Vanneuville,
  [arXiv:2010.11770](https://arxiv.org/abs/2010.11770): percolation. Kurlberg–Wigman, [arXiv:1707.00766](https://arxiv.org/abs/1707.00766): flip points, constants not computed.
* Taylor–Worsley type formulas give the mean Euler characteristic of excursion sets, a signed count. At level 0 in the plane it is 0 (BMM, Corollary 1.12). They give no upper bound.
* Sartori, [arXiv:2208.04208](https://arxiv.org/abs/2208.04208), prints $1/\sqrt{2\pi}\approx0.0225$, a misprint for $1/(\sqrt2\,\pi)=0.2251$.
* de Courcy-Ireland–Eswarathasan, [arXiv:2005.07179](https://arxiv.org/abs/2005.07179), (1.3): $c_{LS}\le1/(2\pi\sqrt3)=0.0919$ by all critical points. In the unit $N/n$ this is $1.155$, so it is weak, but it
  is **not a misprint**. The author's later `NOTE.md` and `CHANGES.md` (1c) call it one, after a note of the project (`lit/refs/X2/notes/c7.md`, P318). My computation: $E|\det D^2f(0)|=\frac1{2\sqrt3}$, the
  density of $\nabla f(0)$ at $0$ is $\frac1\pi$, the product is $\frac1{2\pi\sqrt3}$. Cammarota–Marinucci–Wigman, [arXiv:1409.1364](https://arxiv.org/abs/1409.1364), Proposition 1.1, have the same: $\frac2{\sqrt3}\ell^2$
  critical points and $\frac1{\sqrt3}\ell^2$ extrema on the sphere.
* The wrong number is $\frac1{2\sqrt3}=0.289$ in Nicolaescu, [arXiv:1101.5990](https://arxiv.org/abs/1101.5990), (2.40), which the project quotes in `lit/X2.md` (P318, item (b)). In (2.31) he takes $P_n''(1)=\frac1{16}(n+2)(n+1)n(n-1)$;
  the right factor is $\frac18$. The bound by extrema is $\frac1{\sqrt3}=0.577$. Do not use $0.289$. The claim does not use it.

Not accessible to me: Swerling's paper of 1962 (I rely on BMM, NS09 and Gayet [arXiv:2104.05276](https://arxiv.org/abs/2104.05276)), Pawula's comment on it (IEEE Trans. Inform. Theory 9 (1963) 208–209), Malevich, Krishnapur's note, Nastasescu's
thesis, the Springer chapter 10.1007/978-3-032-29144-8_8. An improvement could in principle stand there; the later literature mentions none.

## 6. Two remarks for the author

1. **On further numbers.** Every new $\varphi$ must be compared with $0.18856$, not with $0.2251$. The author's later number ($0.1743$, now $0.1738$) passes this test; I checked it in Section 12. The credit to ER for the device
   stays. My advice on the label stays too: a better number alone is a constant-only improvement (hunt rule: "no constant-only improvements").
2. **On Remark 10.2** (a certificate for $K(T)$ with large $T$). The remark is right, but it should not be quoted in connection with P307. In my simulation $2K(128)=0.0667\pm0.0008$ is still above the prediction
   $0.0624$. The distance to $0.0589$ is about $1/T$ ($0.0278$, $0.0145$, $0.0078$ for $T=32,64,128$). So $2K(T)<0.0624$ needs $T$ of about 300. That is a functional of the field in a disc of radius about 50 wave
   lengths. A certificate for it is not realistic. The author says the same: "We do not claim that such a computation is feasible."

## 7. Verdict and required fixes

**VALID WITH MINOR FIXES.** Theorems 1, 2, 3, the Corollary and Proposition 7 are proved, given the quoted theorems (Nazarov–Sodin, Bourgain, Birkhoff–Khinchin, Wiener, Hopf, Faber–Krahn). F1 to F5
correct facts about the literature. F6 closes the gap in Section 5.4.

**F1.** First paragraph.
Old: `lim N/n = 4 pi c_LS <= 0.1924          (before: 1/(sqrt2 pi) = 0.2251; simulations: 0.0589).`
New: `lim N/n = 4 pi c_LS <= 0.1924          (refereed literature: 1/(sqrt2 pi) = 0.2251; L. Eriksson, unrefereed, 15 December 2026: 0.18856; simulations: 0.0589).`

**F2.** Section 1.
Old: "The best rigorous upper bound that we found in the literature is 4 pi c_LS <= 1/(sqrt2 pi) = 0.2251: Swerling 1962; Beliaev, McAuley, Muirhead (BMM), arXiv:1807.10209, Proposition 1.15. See
NOTE.md for the search."
New: "The best refereed upper bound that we found is 4 pi c_LS <= 1/(sqrt2 pi) = 0.2251: Swerling 1962; Beliaev, McAuley, Muirhead (BMM), arXiv:1807.10209, Proposition 1.15. A better bound,
4 pi c_LS < 0.18856, together with the lower bound 0.02628, is in L. Eriksson, 'Two-sided bounds for the random plane wave nodal count and a sharp circle criterion', AIRR.SCIENCE,
ARR-2026-5EYKERMBNP98WVZJ, v1, 15 December 2026 (working paper, AI-assisted, not refereed), Theorem 1. Its Section 4 uses the same idea as Theorem 1(a) below: an exact derivative along the nodal
line is added to the curvature before absolute values are taken. The number in Theorem 3 below is weaker."

**F3.** Section 11.
Old: "As far as we know the inequality with phi, the exact formula, the strictness and the number are new."
New: "The inequality with phi, for the random plane wave and a polynomial phi in third derivatives, and a better number are in Eriksson's working paper (Section 1). The identity in Theorem 1(b) and
the limit in (c) are the standard description of the L^1 distance to coboundaries (for maps: Adams, Rosenblatt, arXiv:1701.03546, Section 2), applied to the arc length flow. As far as we know the exact
formula for c_LS (which also needs Lemma 3 and (4.1)), Theorem 2 and Proposition 7 are new."

**F4.** Section 13, first item.
Old: "- a rigorous upper bound 0.1924 for lim N/n of the random plane wave and of the models that follow it, below 1/(sqrt2 pi) = 0.2251;"
New: "- a rigorous upper bound 0.1924 for lim N/n of the random plane wave and of the models that follow it, below 1/(sqrt2 pi) = 0.2251 but above the bound 0.18856 of Eriksson's working paper, so it is
not the best known bound;"

**F5.** `NOTE.md`, end of Section 2.
Old: "Result: as far as we know, no rigorous bound below 0.2251 and no argument of the calibration type for c_LS is in the literature."
New: "Result: this search missed L. Eriksson, AIRR.SCIENCE ARR-2026-5EYKERMBNP98WVZJ (15 December 2026, unrefereed), who proves 4 pi c_LS < 0.18856 for the random plane wave by an argument of the
calibration type. No refereed bound below 0.2251 was found."
In Section 3 of `NOTE.md` replace "It contradicts the feeling expressed in BMM that local methods have no scope for improvement" by "BMM say that there is no scope for improvement by the same methods; an
added exact term is a different local method."

**F6.** Section 5.4.
Old: "Assume that almost surely k != 0 at all points of Z with tau = +-u, as in the derivation of Swerling's bound; this is the usual nondegeneracy of (f, f_u) and F(u) < infinity."
New: "If F(u) = infinity there is nothing to prove, so let F(u) < infinity. By Lemma 8 almost surely k != 0 at all points of Z with tau = +-u; so these points are isolated, and a loop contains only
finitely many of them." And add before Section 6:

> **Lemma 8.** Assume (A1), (A2) and let u be a unit vector. Almost surely k != 0 at every point of Z with tau = u or tau = -u.
>
> *Proof.* Let u* be u turned by a right angle, v_0 = (l,0) and H = (f, f_u): R^2 -> R^2, a C^1 map. By (A2) and stationarity H(x) has a bounded density that does not depend on x (Section 3). The points in question are the
> solutions of H(x) = v_0. At such a point f_{u*} != 0 by Lemma 1, det DH = f_u f_{uu*} - f_{u*} f_uu = -f_{u*} f_uu and |k| = |f_uu|/|f_{u*}|. So k(x) = 0 would mean det DH(x) = 0. Suppose that this happens at some
> point x of a bounded open square K. Let w be a unit vector with DH(x) w = 0, and let M be a bound for |DH| on K. Let B > 0. Since H(x + s w) = v_0 + o(|s|), for all small delta > 0 one has |H - v_0| <= delta on the
> rectangle with centre x, half side B delta in direction w and half side delta/(2M) in the orthogonal direction. Its area is 2 B delta^2/M, and B is arbitrary. So delta^{-2} |{y in K : |H(y) - v_0| <= delta}| -> infinity for
> delta -> 0. But the expectation of this quantity is bounded, because the density is bounded. By Fatou's lemma its lower limit is finite almost surely. So the event has probability 0. Take countably many K. QED

(This is Proposition 2.2 of AAL for $D=d=2$, which can be cited instead. I read the statement and the proof. I wrote the proof out because the printed one takes the lower limit along a special sequence of
$\delta$. Claim 2 is not needed for Lemma 8; it is needed only for the existence of the pairs.)

**F7** (new, 13:15 UTC; notes only). `NOTE.md`, Section 2, table.
Old: "| de Courcy-Ireland--Eswarathasan 2005.07179, (1.3) | the constant printed there is misprinted; not used |"
New: "| de Courcy-Ireland--Eswarathasan 2005.07179, (1.3) | c_LS <= 1/(2 pi sqrt3) = 0.0919 by all critical points, that is N/n <= 1.155; correct, but weak; not used |"
`CHANGES.md`, 1c. Old: "The constants printed in arXiv:2208.04208 and in arXiv:2005.07179, (1.3), are misprinted."
New: "The constant printed in arXiv:2208.04208 (0.0225) is misprinted. The constant in arXiv:2005.07179, (1.3), is correct."
Reason: Section 5.5. A correct paper must not be called wrong. The same remark stands in `lit/refs/X2/notes/c7.md`, lines 184 and 618.

**Status at 13:10 UTC.** The author has entered F1 to F6. `CONSTRUCTOR.md` is now version 1.1 (sha256 `39e5fee167669038029bc2007a46efc588e5740b241976c397a302dedd435c17`). I compared it with Version 1 line by line. F1 to F4 and F6
are entered correctly. The only other changes are the status line, the list of contents and a new Section 14 that lists the fixes. So the verdict holds for version 1.1 without open fixes. F5 is done in `NOTE.md`. F7 is open.

**Optional.** O1. Before "So P^(A) = <1_A>/<1>": "(if <1> = 0 there is nothing to prove)". O2. In the proof of (4.1): "choose k^ as the upper limit of the averages, which is constant on every component". O3. At the
Corollary: "the same argument with Eriksson's bound gives 0.18856". O4. In Section 1: one line on loops and domains (item 2).

## 8. Public sentence

These are the sentences for the number $0.1924$. The sentences with the number of Theorem 3b, $0.1738$, are in Section 12.5; they replace the ones here if Theorem 3b is used.

**Accepted, one sentence:**

> (AI-generated, checked by an AI referee, not refereed.) For stationary Gaussian fields in the plane with nondegenerate second derivatives, the classical bound for the number of level loops by the mean total
> curvature of the level lines (Swerling 1962; $\lim N/n\le0.2251$ for random plane waves) is never sharp, and the exact number is given by the mean turning of the level lines over long arcs; this gives
> $\lim N/n<0.1924$ for random plane waves, which is weaker than the bound $0.18856$ of L. Eriksson (working paper, 15 December 2026).

**Accepted, longer form for the sheet:**

> (AI-generated, checked by an AI referee, not refereed.) For a stationary Gaussian field of class $C^2$ in the plane with nondegenerate gradient, the mean number of closed level lines per unit area equals $\frac1{2\pi}\lim_{T\to\infty}\langle|\theta_T|\rangle/T$, where
> $\theta_T$ is the angle by which the tangent of the level line turns on an arc of length $T$ and $\langle\cdot\rangle$ is the mean over the level lines per unit area. Every $T$ gives an upper bound. The classical bound by the
> total curvature ($T\to0$; for random plane waves $\lim N/n\le1/(\sqrt2\,\pi)=0.2251$, Swerling 1962) is never sharp if the second derivatives of the field are nondegenerate. One explicit correction term gives
> $\lim N/n<0.1924$ for random plane waves. A better bound, $0.18856$, was obtained earlier with a correction term of the same kind by L. Eriksson (working paper, 15 December 2026, AI-assisted, not refereed). The Faber–Krahn
> inequality is not used.

**Not accepted**, in any variant:

* "best known bound", "record", "first improvement since Swerling (1962)", "no bound below 0.2251 was known";
* "a new method (calibration) for nodal counts", without the credit to ER;
* "an improvement of Faber–Krahn type", "answers Bourgain's question", "solves P318";
* "the Faber–Krahn inequality cannot help" (Proposition 7 treats one constraint, for minimisers only);
* "progress on the Bogomolny–Schmit value", "shows that 0.0624 is wrong", "a finite computation decides P307";
* "found independently of Eriksson". The author did not know ER, but he got the idea of the exact term from the task text. Only the coordinator can say where it came from.

## 9. Advice on the label and on the two sheets

**Label of P318.** The number does not justify a half disk: a better number was there, the rules exclude constant-only improvements, and the method is not the one in the question. If the coordinator wants
"partial progress", it can rest only on the exact formula and on Theorem 2, with the sentence of Section 8. My advice: keep P318 open, correct the literature part, and put the sentence of Section 8 under "Our
progress". The decision is the coordinator's. I did not read the blind reconstruction (`BLIND.md`) and say nothing about it; the label "verified" would need one that agrees.

**P318, literature part.**
Old: "No smaller bound and no Faber--Krahn argument for random waves was found."
New: "A smaller bound is in L. Eriksson, 'Two-sided bounds for the random plane wave nodal count and a sharp circle criterion', AIRR.SCIENCE, ARR-2026-5EYKERMBNP98WVZJ, 15 December 2026 (working paper, AI-assisted,
not refereed), Theorem 1: the limit in (9) lies between 0.02628 and 0.18856 for the random plane wave. The upper bound corrects the curvature of the nodal line by an exact derivative; it does not use the
Faber--Krahn inequality. (This project checked the upper bound, not the lower bound.) No Faber--Krahn argument that gives less than 0.2251 was found; with the isoperimetric inequality and the mean nodal length the
Faber--Krahn inequality gives \(1/(\sqrt2\,j_0)=0.294\)."
"What remains", old: "any smaller rigorous bound, in particular an improvement by a Faber--Krahn argument for random waves, as the quotation suggests."
New: "an improvement by a Faber--Krahn argument for random waves, as the quotation suggests; a bound close to the simulated value 0.0589."
"Most recent source confirming openness", old: "none newer than the source (2013)."
New: "L. Eriksson, 15 December 2026 (see above): 'Neither endpoint of the numerical interval in Theorem 1 is proposed to be optimal.'"
The pointer "Beliaev-McAuley-Muirhead 2020 (upper bound 0.2251, after Swerling 1962)" also stands in `source/OPEN_STATUS.md` and `source/catalog/status_PDE.md`.

**P307.** No remark under "Our progress"; it stays "No progress yet". Only the evidence changes. After "… Proposition 1.15)." add: "Better bounds, 0.02628 and 0.18856, are claimed in L. Eriksson, AIRR.SCIENCE,
ARR-2026-5EYKERMBNP98WVZJ, 15 December 2026 (working paper, AI-assisted, not refereed; this project checked the upper bound only)." Both values $0.0624$ and $0.0589$ are inside this interval.

**Status at 13:30 UTC.** These texts are on both sheets since 13:00, and the pointer for P318 is changed in both status files. I read the two sheets again: correct. One old line is left: in `source/OPEN_STATUS.md` and
`source/catalog/status_PDE.md`, section P318, "Most recent source confirming openness: none newer than the source (2013)" should be the sentence of Eriksson quoted above.

## 10. What I did not check

* The proofs of the quoted theorems: NS09, NS16, B2, ergodic theorems, Faber–Krahn.
* ER's lower bound, his rational program and his Lean file. I recomputed his box sum in floating point only.
* The sources listed as not accessible in Section 5.5.
* The author's numbers without certificate (functions of higher jets), and what he wrote after Version 1, except Theorem 3b (Section 12) and the entries of F1 to F6. In particular I did not audit Change 1 of `CHANGES.md` (Proposition 0,
  a second proof of the bound $0.2251$). The claim does not need it: Theorem 1(a) with $\varphi=0$ proves that bound.
* The correctness of the library Arb. My own enclosures `a4` and `a12` do not use it. They rely on IEEE arithmetic and on the arctan of numpy (`a4`) or of the C library (`a12`) within the error allowance stated in the files.

## 11. Files

| In `audit/` | Content |
|---|---|
| `CONSTRUCTOR.audited.md`, `frozen/` | audited text, notes and programs with their outputs |
| `a1_jets_mc.*`, `a2_symbolic.*`, `a3_quad.*`, `a4_cert.*` | Theorem 3: Monte Carlo, symbolic check, quadratures, own rigorous enclosure |
| `a5_turning.*`, `a5_test.out` | Theorem 1(c): $2K(T)$ and the count of short loops, by tracing nodal lines |
| `a6_prior_art_value.*`, `a7_prior_art_box_sum.*` | check of ER's upper bound |
| `a8_arcs_in_square.*` | Lemma 5 on random arcs |
| `a9_optimum_2d.*` | best $\varphi$ depending on $f_{\tau\tau}/\lvert\nabla f\rvert$ and $f_{\tau\tau\tau}/\lvert\nabla f\rvert$ |
| `rerun/` | outputs of the author's programs, run again |
| `frozen-cert4d/` | Theorem 3b: `CHANGES.md` of 13:03 UTC, `cert4d.*` and the author's check programs, frozen |
| `a10_phi2_value.*`, `a11_phi2_mc.*` | Theorem 3b: symbolic check, comparison with the author's program, quadrature, Monte Carlo |
| `a12_phi2_cert.*`, `a13_phi2_jettest.*` | Theorem 3b: own rigorous enclosure, test of the second derivative bounds of both programs |
| `refs/` | downloads (ER), not to be committed |

## 12. The number 0.1743, after the author's third run 0.1738 (added at the coordinator's request, 22 December, 12:56 to 13:47 UTC)

**Verdict: VALID.** I found no error and require no change in the proof. The function is admissible in Theorem 1(a), the integral is right, and two rigorous programs give a bound below $0.1738$: the author's and mine.
The label does not change (Section 12.4).

Audited: Theorem 3b in `CHANGES.md`, Change 3, version of 13:03 UTC (sha256 `3478cb305ead9a46809baf676c4cad4759dbde452b10d836c49645ad0ff0fc35`), and `scripts/cert4d.py` (sha256
`fe1a1ac715c3aff2ce757f5faea3a3834805bb030f9b50dc9af5c51025465f94`). Frozen copies are in `audit/frozen-cert4d/`. I started from the program alone and derived 12.2 and the constant in 12.3 before I saw the author's text.

### 12.1 Statement

RPW, level 0. In the frame $(\tau,\nu)$ let $g=\lvert\nabla f\rvert$, $a=f_{\tau\tau}$, $b=f_{\tau\nu}$, $c=f_{\tau\tau\tau}$, $d=f_{\tau\tau\nu}$, $e=f_{\tau\tau\tau\tau}$, $h=f_{\tau\tau\tau\nu}$ and

$$\varphi_2=\frac{10\,(ab+cd)-2c\sqrt Q}{Q},\qquad Q=3(g+2d)^2+3d^2+36a^2+4b^2+48c^2 .$$

**Theorem 3b.** $\varphi_2$ is admissible, and $4\pi c_{LS}\le2\langle\lvert k+\varphi_2'\rvert\rangle\le0.1737947$.

### 12.2 The function is admissible

$Q=0$ forces $d=0$, then $g=0$. Almost surely $g>0$ on $Z$ (Lemma 1), and $f$ is real-analytic. So $\varphi_2$ is real-analytic along $Z$. That is more than Theorem 1(a) needs. It is also bounded:
$36a^2+4b^2+48c^2+3d^2\ge24(\lvert ab\rvert+\lvert cd\rvert)$ and $48c^2\le Q$ give $\lvert\varphi_2\rvert\le\frac5{12}+\frac1{2\sqrt3}<0.71$. **OK.**

*Kac–Rice (Lemma 2).* $Q$ is a positive definite quadratic form in $(g,a,b,c,d)$ and $\varphi_2$ is homogeneous of degree 0. So its partial derivatives are at most $C/\sqrt Q$. With the formulas of 12.3 this gives
$g\,\lvert k+\varphi_2'\rvert\le C(\lvert f\rvert+g+\lvert a\rvert+\lvert b\rvert+\lvert c\rvert+\lvert d\rvert+\lvert e\rvert+\lvert h\rvert)$, also on the levels near 0. So the assumptions of Lemma 2 hold with the 4-jet. **OK.**

### 12.3 The integral and the certificate

1. *Derivative along $Z$.* From $\tau'=k\nu$, $\nu'=-k\tau$, $k=-a/g$ and $\Delta f=-f$: $g'=b$, $a'=c+2kb$, $b'=d-2ka-kf$, $c'=e+3kd$, $d'=h-3kc$. My own derivation, and an exact symbolic check. **OK.**
2. *Law.* With $A_n=(\partial_\tau+i\partial_\nu)^nf$: $A_2=2a+2ib$, $A_3=4c+i(4d+g)$, $A_4=8(e+a)+i(8h+4b)$. Given $f=0$, $g$ has the density $2ge^{-g^2}$, and the six real and imaginary parts are independent $N(0,\frac12)$
   (derived by hand from the orthogonality of the functions $e^{int}$; the Monte Carlo run `a11` does not use it and agrees). **OK.**
3. *Reduction.* $g(k+\varphi_2')=M_0+P_0\operatorname{Re}A_4+R_0\operatorname{Im}A_4$ with $M_0$ of degree 1 and $P_0,R_0$ of degree 0. Polar coordinates give
   $$4\pi c_{LS}\le\frac{48}{\sqrt2\,\pi^3}\int_{[0,\pi/2]^3\times[0,2\pi]}w\,\mathcal N\bigl(M_0,\sqrt{P_0^2+R_0^2}\bigr),\qquad\mathcal N(m,t)=\int_{-\pi/2}^{\pi/2}\cos^5\beta\,\lvert m\cos\beta+t\sin\beta\rvert\,d\beta .$$
   This is (S.5) of the author, who writes $M=2M_0$, $P=2P_0$, $R=2R_0$ and $24$. I checked (S.0) to (S.8), the two symmetries and the closed form of $\mathcal N$. **OK.**
4. *Lemmas 9 and 10.* $\mathcal N(m,\sqrt{p^2+r^2})$ is a norm and increases with $\lvert m\rvert,\lvert p\rvert,\lvert r\rvert$. For a norm $n$ and a $C^2$ function $V$ on an interval of length $h$,
   $\int n(V)\le\frac h2\bigl(n(V(0))+n(V(h))\bigr)+\frac{h^3}{12}\sup n(V'')$. Both lemmas are right, also the use in four variables one after the other: the mean of $\frac12z(h-z)$ is $\frac{h^2}{12}$, and the grid cells lie in the closed boxes. **OK.**
5. *The program.* I read every line. Rounding is outwards after every operation; $\sin$, $\cos$ and $\arctan$ come from Arb; $Q$ stays positive on all boxes (this is asserted); the terms left out are zero; the weights at the ends are
   right; the table for $\mathcal N$ is interpolated linearly, which is an upper bound for a convex function; the last digits are rounded up. **OK.**

| Check | Result | File |
|---|---|---|
| Item 1, and the formulas for $A_2,A_3,A_4$ | symbolic, difference exactly 0 | `a10` (1) |
| Function `W` of `cert4d.py` against my formulas | 200000 random points, largest difference $8\cdot10^{-17}$ | `a10` (2) |
| Function `norm` against the integral $\mathcal N$ | above it on 400 random points, by at most $7.2\cdot10^{-8}$ (relative) | `a10` (2) |
| Value of the integral, quadrature in other coordinates | $0.17349732$ (test $\varphi=0$: $0.225079079$, exact $0.225079079$) | `a10` (3) |
| Monte Carlo from the definitions, $3\cdot10^7$ samples, $\varphi_2'$ and $k$ as difference quotients along the nodal line | $0.173475\pm0.000032$ | `a11` |
| Bounds for the second derivatives, his and mine | 48000 random tests against difference quotients, all inside the intervals | `a13` |
| **My certificate**, grid $96\cdot96\cdot64\cdot192$ | the integral is in $[0.1731423,\,0.1742075]$ | `a12` |
| **My certificate**, grid $128\cdot128\cdot96\cdot256$ | the integral is in $[0.173363,\,0.173766]$, so $c_{LS}\le0.01382786$ | `a12` |
| Author's program, all three runs repeated | identical digits: $0.2254740$ ($\varphi=0$), $0.1743024$, $0.1737947$ | `rerun/cert4d_*` |

My certificate takes the method (item 4) from his program. The coordinates (the third derivative is the pole), the formulas, the interval arithmetic and the code are mine. I added the midpoint sum, which gives the lower
end. The lower end says only that this $\varphi_2$ cannot give less than $0.1733$. It is not a lower bound for $4\pi c_{LS}$.

*Which digits.* The author's second run proves $0.1743024$. This is larger than $0.1743$, so that run alone does not prove the announced number. His third run proves $0.1737947$, and my fine grid $0.173766$. So
"$<0.1743$" and "$<0.1738$" are both covered by two programs. In 12.5 and 12.6 I use $0.1738$, because it is the number of Theorem 3b, rounded up. $0.1743$ would be right too.

### 12.4 What it means

* $0.1738$ is smaller than the two bounds that I found in the literature: $0.2251$ (Swerling) and $0.18856$ (ER, whose record still has only version 1; looked up at 13:04 UTC).
* The device is ER's. New is only a better function, found by a numerical search. The author says so himself: "It is not a new method and it does not change the label." I agree.
* The number is not a natural limit. By Theorem 1(c) better functions come as close to the true value as one likes, and the author's numerics already show smaller values.
* So the advice of Section 9 stays: no half disk for P318.
* By the Corollary the same number holds for random spherical harmonics and for Bourgain's toral eigenfunctions.

### 12.5 Public sentences with this number

**Accepted, one sentence:**

> (AI-generated, checked by an AI referee, not refereed.) For stationary Gaussian fields in the plane with nondegenerate second derivatives, the classical bound for the number of level loops by the mean total
> curvature of the level lines (Swerling 1962; $\lim N/n\le0.2251$ for random plane waves) is never sharp, and the exact number is given by the mean turning of the level lines over long arcs; for random plane waves a
> computer-assisted estimate gives $\lim N/n<0.1738$, with the device by which L. Eriksson had obtained $0.18856$ (working paper, 15 December 2026).

**Accepted, longer form for the sheet:**

> (AI-generated, checked by an AI referee, not refereed.) For a stationary Gaussian field of class $C^2$ in the plane with nondegenerate gradient, the mean number of closed level lines per unit area equals $\frac1{2\pi}\lim_{T\to\infty}\langle|\theta_T|\rangle/T$, where
> $\theta_T$ is the angle by which the tangent of the level line turns on an arc of length $T$ and $\langle\cdot\rangle$ is the mean over the level lines per unit area. Every $T$ gives an upper bound. The classical bound by the
> total curvature ($T\to0$; for random plane waves $\lim N/n\le1/(\sqrt2\,\pi)=0.2251$, Swerling 1962) is never sharp if the second derivatives of the field are nondegenerate. For random plane waves an explicit
> correction term and a computer-assisted estimate of one integral give $\lim N/n<0.1738$. The device, an exact derivative along the nodal line that is added to the curvature, was used before by L. Eriksson, who obtained
> $0.18856$ (working paper, 15 December 2026, AI-assisted, not refereed). The constant is not optimal; simulations give about $0.0589$. The Faber–Krahn inequality is not used.

**Not accepted**: everything in the list of Section 8. In particular not "best known bound" or "record". If a comparison is wanted: "smaller than the bounds that we found in the literature". Also not: "a new method",
"the limit of the method", "a proof without a computer".

### 12.6 The two sheets

* **P318.** Under "Our progress" put the longer form of 12.5 instead of the one of Section 8. The literature part (Section 9) stays as it is. Below is the same content in the form of the other remarks of the project,
  for the file `problem.tex`. It compiles. Everything in it is covered by this audit. The last paragraph speaks of the hostile audit only; whether the blind reconstruction can be named, and for which of the three
  items, is for the coordinator to say, since I have not read it.
* **P307.** Nothing changes. If you like, add after the sentence on ER: "With the same device this project has the upper bound 0.1738, see P318." Both values $0.0624$ and $0.0589$ are far below it.

```latex
\textbf{Label: a remark. It is not an answer, and it is not an improvement of Faber--Krahn type: the question stays open.}

\sloppy
Let \(f\) be a stationary Gaussian field of class \(C^2\) in the plane with nondegenerate gradient, and let \(Z\) be one of its level sets. Let \(c\) be the mean number of closed components of \(Z\) per unit area, \(\theta_T\) the angle by which the tangent of \(Z\) turns on an arc of length \(T\), and \(\langle\cdot\rangle\) the mean over \(Z\) with respect to length, per unit area.
\begin{enumerate}
\item \(2\pi c\le\langle|\theta_T|\rangle/T\) for every \(T>0\), and \(2\pi c=\lim_{T\to\infty}\langle|\theta_T|\rangle/T\). For \(T\to0\) this is the classical bound by the mean total curvature of \(Z\). For the random plane wave it says that the limit in (9) is at most \(1/(\sqrt2\,\pi)=0.2251\) (Swerling 1962).
\item If the second derivatives of \(f\) are nondegenerate, the classical bound is not sharp, at any level.
\item For the random plane wave the limit in (9) is less than \(0.1738\).
\end{enumerate}

\emph{Credit.} Part 3 uses a device of L.~Eriksson (working paper, see ``Evidence''), who obtained \(0.18856\): an exact derivative along the nodal line is added to the curvature before the absolute value is taken. Only the function is different. It was found by a numerical search, and one integral is bounded with interval arithmetic. The constant is not optimal. The ergodic part of 1 is standard. We did not find the formula in 1 and the statement 2 in the literature.

\emph{What stays open.} An improvement by a Faber--Krahn argument, and a bound close to the simulated value \(0.0589\). The Faber--Krahn inequality is not used here.

The proofs were generated by an AI system (Grok Bot using Grok Build), passed a hostile audit by another AI worker, and have not been checked by a human. They are recorded in the project's files.
```

### 12.7 Not checked here

The library Arb and the processor. The author's numbers for other functions. Whether $\varphi_2$ is the best function of the 3-jet (he does not claim it).
