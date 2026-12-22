# AUDIT — P257 (nodal-curvature-log): $K_\varphi\le C_ME$ on real-analytic surfaces

Hostile audit, 22 December 2026. AI-generated (Grok Build), like the claim itself. No human expert has read the claim, the paper or this
audit.

**FINAL**, 22 December 2026, 12:49 UTC.

| | |
|---|---|
| **Verdict** | **VALID WITH MINOR FIXES**, for the claim and for the paper. I found no gap and no error in the proofs |
| **Answers the question?** | Yes, in the strong form $K_\varphi\le C_ME$, for all three definitions of total curvature in BR |
| **Covered: claim** | `CONSTRUCTOR.md`, version 5, 22 December 2026, 11:40 UTC, sha256 `2a19b6213f3ec892975cec623b9cb39eb2d4cb906a6cfda4551db8dc9648e579`: Theorems 1, 2, 3, Lemmas 1 to 12 and 14, Proposition 13, the example in 9.3 (Sections 1 to 7; earlier versions: Section 7) |
| **Covered: paper** | `papers/p257-total-curvature-nodal-lines-linear-bound.tex`, 11:38 UTC, sha256 `9e152e0d77fd15b4cce473bf4640600fb81c7ea65494180f518fbee35d2cb372`, and its pdf, sha256 `1c547ad7a5ffe8aee290ccd14333734a482961e3bb9c929664e9416c3745d8b6`: Theorems 1, 2, 3, Propositions 4, 5, Lemmas 6 to 18, the remark after Lemma 18, all formulas, quotations and citations in Section 1 (Section 8; there is also a test that tells whether a later version has the same proofs) |
| **Not covered** | the proof of DF88, Theorem 1.2; the OpenAI manuscript that the paper mentions; a value of $C_M$ (none is given) |
| **Depends on** | DF88, Theorem 1.2 (length of the nodal set $\le C\sqrt E$ on real-analytic manifolds), and textbook facts |
| **Second proof** | `BLIND.md`: a different proof of Theorem 1, of $K_\varphi\le C_ME$ and of Theorem 3 for harmonic functions. Read once, no gap found (Section 8.6) |

**The three most serious issues.**

1. **Inscribed polygons (corrected).** Versions 1 and 2 of the claim used "integral plus exterior angles" for the supremum over inscribed polygons, definition (1.14) of BR. This is false. The bound itself is true for (1.14) too. Lemma 14 of the claim and Lemma 18 of the paper prove it. I checked both.
2. **Credit (open).** The bound $S_\varphi\le C_ME$ for singular points is Corollary 3.4 of DF90, two years before Dong. The paper names only Dong. The link between the curvature of nodal lines and Dong's function is in Zelditch's book, Section 13.2, and is not named either. The writer has prepared the first correction (Section 8.5) and left out the second.
3. **Status (open).** $C_M$ is not computed. Theorem 2 is conditional on DF88. All checks so far are by AI agents: this audit and a blind reconstruction, which found a different proof of the main bound but does not contain the polygons, Theorem 3 with $V\ne0$ and Propositions 4, 5 (Section 8.6). No human expert has read the proof. The paper still has two placeholders ("GATE") for the results of the checks. The sheet still shows the old bound $\exp(C_M\sqrt E)$ and says that it "answers the weaker form".

Abbreviations.

* **BR** = J. Bourgain, Z. Rudnick, Ann. Henri Poincaré 12 (2011), arXiv:1012.3843.
* **CL** = Castrillón López, Fernández Mateos, Muñoz Masqué, "Total curvature of curves in Riemannian manifolds", Differential Geom.
  Appl. 28 (2010), the reference [CL] of BR.
* **DF88** = H. Donnelly, C. Fefferman, Invent. Math. 93 (1988) 161–183. **DF90** = the same authors, J. Amer. Math. Soc. 3 (1990) 333–353.
* **Dong** = R.-T. Dong, J. Differential Geom. 36 (1992) 493–506.
* $Z=\{\varphi=0\}$, $K_\varphi=\int|k_g|$ over the regular part of $Z$, $S_\varphi=\sum_{p\in\mathrm{Sing}}(k_p-1)$, $\mathcal H^1$ = length.
* $r=\kappa E^{-1/2}$ is the scale of the claim, $N$ the growth exponent of (S), $n$ the number of critical points of $w=u/p$ in $\bar D_2$.
* $v=\log(|\nabla\varphi|^2+\frac E2\varphi^2)$, $\mu=\Delta v+C_3E\,dA\ge0$, $\nu(z_0)=\mu(D(z_0,5r))$, $I=\int_{D_2}(1+N)\,dA$, all as in Section 6 of the claim.

---

## 1. Claim as stated

* **Theorem 1 (smooth metrics).** $M$ compact, without boundary, $C^\infty$ metric. There is $C_M$, depending only on $(M,ds^2)$, such that every
  real eigenfunction $\Delta\varphi+E\varphi=0$ with $E\ge1$ satisfies
  $$K_\varphi\le C_M\big(E+\sqrt E\,\mathcal H^1(Z)\big),\qquad S_\varphi\le C_ME .$$
* **Theorem 2 (the question).** If $M$ and the metric are real-analytic, then $K_\varphi\le C_ME$ for every real eigenfunction with $E\ge1$. "The same
  bound, with another $C_M$, holds for the total curvature in the sense of inscribed polygons, both for the supremum (1.14) and for the
  limit (1.15) of the paper of Bourgain and Rudnick (Lemma 14 in section 8). $C_M$ is not computed." (Wording since version 3. Versions 1 and 2
  had a different and partly false sentence here, see Section 2.)
* **Theorem 3 (local bound).** $\Delta u+Vu=0$ near $\bar D_{12}$, $0\le V\le\frac1{400}$, $|\nabla V|\le1$, $N=\log(\max_{\bar D_8}|u|/\max_{\bar D_1}|u|)$. If $u$
  has a zero in $D_1$, then $n\le C(1+N)$ and
  $$\int_{Z_{reg}\cap D_1}|k_0|\,d\mathcal H^1\le C\big(1+N+n\log(2+n)\big)\le C'(1+N)\log(2+N),$$
  with absolute constants.
* **Lemma 14 (inscribed polygons, new in version 3).** For a closed curve $\Gamma$ of finitely many arcs, $C^2$ inside and $C^1$ up to the ends, and every closed geodesic polygon $P$ with minimising sides that is
  inscribed in $\Gamma$: $K(P)\le C\big(\int_\Gamma(|k_g|+1)\,d\mathcal H^1+\sum_i\omega_i\big)$, where $\omega_i$ are the exterior angles of $\Gamma$.
* **Quoted, not proved:** DF88, Theorem 1.2, $\mathcal H^1(Z)\le C_M\sqrt E$ on real-analytic manifolds. It is used only to pass from Theorem 1 to Theorem 2.
  Everything else is proved in the text or is textbook material.
* **Side results, not used in the proof:** Proposition 13 (the logarithm in Theorem 3 is necessary), 9.3 (the order $E$ is attained on the
  flat torus), $K_\varphi\le C_ME^{5/4-\beta}$ for smooth metrics, the tail bound $|\{\nu>s\}|\le Cs^{-3/2}$, the numerical tests in Section 10.

## 2. Does it answer the sheet's question

Sheet (`problems/p257-*/problem.tex`), quoting BR, Section 1.3, Remark (3): *"At the time of this writing, it is not clear to us if there
is an estimate of the type (total curvature bd) for general real-analytic surfaces, or even, more modestly, any explicit bound
$K_\varphi<K(E)$ for the total curvature."* (total curvature bd) is formula (1.16) of BR, $K_\varphi\ll E$. The sheet's question: *"Total curvature of nodal
sets on general real-analytic surfaces: $K_\varphi\ll E$, or any explicit bound $K(E)$."*

| | BR / sheet | Theorem 2 | Match |
|---|---|---|---|
| Surfaces | "general real-analytic surfaces" | every compact real-analytic Riemannian surface without boundary, connected or not, orientable or not (only charts, lengths and $\lvert k_g\rvert$ are used) | yes |
| Functions | eigenfunctions with eigenvalue $E$ | every real eigenfunction with $E\ge1$ | yes. Only finitely many non-zero eigenvalues lie below 1, and a constant rescaling of the metric, which does not change $K_\varphi$, moves them above 1 |
| Quantity | total curvature, (1.13), (1.14), (1.15) | $\int\lvert k_g\rvert$ over the regular part; Lemma 14 for inscribed polygons | yes, for all three definitions (since version 3) |
| Bound | $K_\varphi\ll E$, constant not specified | $K_\varphi\le C_ME$, $C_M$ not computed | **yes, the strong form** |

**Decision.** Theorem 2 answers the question in its strong form. It also contains the "more modest" form, if "explicit" means explicit in $E$.
No number for $C_M$ is given; the text says so since version 3.

**Which definition of total curvature.** BR give three: the integral (1.13); the supremum (1.14) over inscribed polygons; and in a footnote the
limit (1.15) over inscribed polygons whose mesh tends to zero, about which they say "this definition works for curves in arbitrary
Riemannian manifolds [CL]".

* For (1.13) nothing has to be added. If $Z$ is singular, BR approximate by smooth nodal sets in the same eigenspace. Theorem 2 holds for each
  of these with the same constant.
* For (1.15) the formula of the claim is right: CL, Corollary 3.6, for piecewise $C^2$ curves, gives $\int|k_g|$ plus the exterior angles. The
  arcs of $Z$ are smooth up to the singular points. At a zero of order $k$ there are $k$ passages with exterior angles between $0$ and
  $\pi-\pi/k$, so at most $\pi(k-1)$ is added.
* For (1.14) the formula "integral plus exterior angles" is **false in general**. The earlier audit (F2 there) said so for positive curvature.
  Versions 1 and 2 of the claim repeated the mistake: version 1 gave the bound $K_\varphi+\pi S_\varphi$ for "the polygonal version", and the paragraph
  "Corners" of version 2 named "(1.14), (1.15)" together. CL themselves give the example after their Theorem 4.5: on $S^2$ a small geodesic triangle $T$ inscribed in a
  circle of colatitude $\vartheta<\frac\pi2$ has total curvature $2\pi-\mathrm{area}(T)$, which tends to $2\pi$ and is larger than $\int|k_g|=2\pi\cos\vartheta$. For a zonal harmonic of degree $l$
  the supremum version is therefore at least $2\pi l$, while $K_\varphi+\pi S_\varphi=2\pi\sum|x_j|\approx4l$. Positive curvature is not needed: on the flat torus take vertices on a closed geodesic that all lie in
  one half of it. The polygon with minimising sides goes forth and back on this half, so its total curvature is $2\pi$, and the integral is 0.
* The *bound* is true for (1.14) too. Since version 3 it is proved in the new **Lemma 14**. I checked the proof (item 41 below). The extra term in it, $\mathcal H^1(Z)\le C_M\sqrt E$, is needed because of the
  examples just given, and it costs nothing in Theorem 2. **The text is now correct on this point.** (The last sentence after Lemma 14 says that the formula for (1.14) is false "if the curvature of $M$ is positive". "In general" would be better.)

## 3. Step-by-step check

Five complete passes; in each of them I derived every estimate again from the text. The last pass was on the final version (version 5). Section and formula numbers are
those of the claim. Items marked (s) were also checked symbolically (`audit/check_symbolic_out.txt`), items marked (n) numerically (Section 5 of this audit).

### Section 1 (charts, scaling)

1. **Charts. OK.** Isothermal coordinates exist for $C^\infty$ metrics; finitely many charts with $\chi_i(U_i)\supset\bar D_3$ by compactness. No orientation is needed.
2. **Scaling, (S). OK.** $12r\le0.12$, so all discs stay in $D_{5/2}$. $V=\kappa^2e^{2\psi}\le\frac1{400}$, $|\nabla V|\le2\kappa A_0V\le1$, $V\ge\theta=\kappa^2e^{-2A_0}$. $\kappa$ depends on $(M,ds^2)$ only.

### Section 2 (local set-up)

3. **Lemma 1, positive solution. OK.** $\mathcal G1=(144-|z|^2)/4\le36$, $36/400=0.09$, $1/0.91=1.0989$. The second derivatives use $|\nabla V|\le1$.
4. **(2.2)–(2.4), complex gradient. OK (s).** All signs are right, $|q|\le2|A|$ everywhere, whatever the zeros of $g$ are.
5. **(2.5), $g=e^sF$. OK.** $q$ is only bounded, so $s$ is Hölder and not Lipschitz; the text uses exactly this. $F$ is holomorphic by Weyl's lemma.
   $\|\partial s\|_{L^3}\le C$ is the $L^3$ bound for the Beurling transform.
6. **Lemma 2, $n\le H=C_0(1+N)$, Harnack. OK.** The centre of Jensen's formula is the maximum point $x_*\in\bar D_1$, so no zero can spoil it; each zero in
   $\bar D_2$ counts at least $\log2$. On $|z|=7$ all $|z-\zeta_j|\ge5\ge1$. $\log(M_F/|F_1|)$ is a non-negative harmonic function near $\bar D_2$.
7. **Lemma 3, singular points. OK.** Only continuity of $s$ at $\zeta$ is used. The $2k$ arcs leave at equal angles, and $k-1$ is the order of the zero of $F$.

### Section 3 (the functional $\mathcal Q$)

8. **Lemma 4, the two identities. OK (n).** $\rho M'=R$ and $\rho m_*'=B$ hold term by term, and $M$, $m_*$ are continuous. Points $\zeta_k=\zeta_j$ contribute 1 to $M(0+)$ and to
   $m_*$, and 0 to $B$, $R$ and $T$; so multiple points need no extra argument. $M(7/2)\le n+\frac72H$. Hence $\int\mathcal E_j\frac{d\rho}\rho\le\log(n+4H)+\log n$ for every
   configuration. The number of scales does not enter, and this is where a scale-by-scale count would lose a second logarithm.
9. **Lemma 4, pointwise bound. OK (n).** $|z-\zeta_k|\ge\frac12\max(\rho,|\zeta_j-\zeta_k|)$ for $|a_k|\le|a_j|$, $A_1\ge M(\rho)/(2\rho)$, $H\le R/\rho$, constant $2(8+1)=18$. The sum over ordered pairs is
   reduced to $|a_k|\le|a_j|$ by symmetry with the factor 2.
10. **Lemma 4, last line. OK.** $n\le\sqrt H$ and $n>\sqrt H$ are treated separately; so $n\log(n+4H)\le C(n\log(2+n)+H)$, and $\log H$ never multiplies $n$.
11. **Lemma 5(a). OK (n).** There is an index with (3.3) because $T$ is a weighted sum with total weight $A_0$. The constants $5\delta$, $8\delta$, $7\delta$, $9\delta$ and
    $0.86/1.01=0.851\ge\frac34$ are right.
12. **Lemma 5(b). OK (n).** $\operatorname{Im}(a_j\bar a_k)$ is antisymmetric, so only differences $\alpha_j-\alpha_k$ occur, $|\alpha_j-\alpha_k|\le|a_j-a_k||W|$. For $\mathcal Q\ge\delta S_0$ the trivial bound
    $|W'|\le S_0+H\le101\mathcal Q$ is enough.
13. **(3.4), good and bad set. OK (n).** On $\mathfrak G$ either Lemma 5(a) applies and $\operatorname{Re}Y'>0$, or $|W|^2>2S$ and $|Y'|<\frac12$.

### Section 4 (cells)

14. **Lemma 6(a). OK.** $|\nabla(1/\rho)|\le2S\le2\rho^{-2}$.
15. **Lemma 6(b). OK.** In $D(z,c_1\rho(z))$ there is no zero of $F$, $\arg g$ varies by at most $\frac12$, so $Z$ is a graph there. $c_1$ depends on the absolute $B_0$ only.
    $2/\cos\frac12=2.28\le3$.
16. **Lemma 6(c). OK.** $(\frac45)^4\cdot\frac34=0.307\ge\frac14$.
17. **Lemma 6(d). OK.** $|z-z'|<\frac14c_1\rho(z)$ gives $|z-z'|<c_1\rho(z')$. This is where the overlap of the cells is controlled: by (b), not by a covering lemma.

### Section 5 (proof of Theorem 3)

18. **(5.1)–(5.3), equation for $\arg P$. OK (s).** $s$ is $C^1$ near $Z_{reg}$, because $g\ne0$ there.
19. **(5.4), folded angle. OK (n).** $\mathcal A$ is a triangle wave in $\arg P$, so it is 1-Lipschitz. Where $\operatorname{Re}P=0$ the function $\mathcal A(P)$ has an extreme value and
    $\frac d{d\ell}\arg F=0$ by (5.2). (5.4) is an identity up to the two error terms and holds for either sign of $1+\operatorname{Re}Y'$.
20. **Cut-off near the zeros of $W$. OK.** $\{\chi<1\}\subset\mathfrak B$. $|\nabla\chi|\le4(\sqrt2+1)\sqrt S=9.7\sqrt S$. $\mathcal A^\chi$ is continuous across $\{\chi=0\}$ because $\mathcal A$ is bounded.
21. **(5.5), arcs on which $1+\operatorname{Re}(1/W)'$ is small. OK (n).** On $\mathfrak G$ this factor is at least $\frac12$. On $\mathfrak B$ no sign is used: the inequality holds because
    $5.5|W|+6\pi\sqrt S\le25/\rho$, and the length of $Z\cap\mathfrak B$ weighted with $1/\rho$ is paid by $\int\mathcal Q$ in (iv).
22. **5.3, ends of arcs, closed ovals. OK.** A component is a closed subset of $D_{5/4}\setminus\mathrm{Sing}$. Closed curves contribute 0. An end that tends to
    $\partial D_{5/4}$ contributes 0 because of $\Theta$, and the price $\int|\dot\Theta|$ is at most $4\pi\le13$ times the length. An end at a singular point costs at most $\frac\pi2$, and
    there are $\sum2k_p\le4\sum(k_p-1)\le4n$ of them. Infinitely many components do no harm, since each one obeys the inequality separately.
23. **(i), length. OK.** $1/\rho\le2A_1$ and $\int A_1\le C(n+H)$.
24. **(ii), $\nabla s$ on $Z$. OK.** (5.7): $q$ is Hölder in the cell $B(z)$ with the scale $\rho$, so $\partial s_1(z)$ is bounded, and $(s-s_1)'$ has the mean value property. Then
    $\|\partial s\|_{L^3}\|A_1\|_{L^{3/2}}$. This is the only place where the variable coefficient costs something, and it costs $CH$.
25. **(iii), good set. OK.** $W$ has no zero in $B(z)$ because $|W-W(z)|\le\frac1{8\rho}\le\frac12|W(z)|$. The mean value property of $\operatorname{Im}Y'$ removes the need for a pointwise bound of $\mathcal Q$ on
    $Z$.
26. **(iv), bad set. OK.** $\rho^{-2}\le6S\le606\mathcal Q$.
27. **5.5. OK.** Theorem 3 follows, with $n$ and not $N$ in front of the logarithm.

### Section 6 (global part)

28. **Lemma 7, sign and size of $\Delta v$. OK (s, n).** $\Delta v=\frac{2|B|^2}{\Lambda^2}(\Lambda-|\nabla\varphi|^2)-\frac{(E-2K)|\nabla\varphi|^2}\Lambda\ge-(E+2k_M)$ off $\mathrm{Sing}$. $v$ is smooth
    off $\mathrm{Sing}$, also at critical points of $\varphi$ with $\varphi\ne0$, because $\Lambda>0$ there.
29. **Lemma 7, singular part. OK.** $v=2(k_p-1)\log|z-p|+O(1)$, atoms $+4\pi(k_p-1)$, no negative singular part (removable singularity of a subharmonic function that tends
    to $-\infty$). The total mass is 0, tested with the constant 1. This is Dong's Theorem 3.3.
30. **(6.1), (6.2). OK.** $\mu(D_{5/2})\le(E+2k_M)\mathrm{Area}(M)+C_3E|D_{5/2}|$. The flux formula needs only that the circle avoids the finite set $\mathrm{Sing}$.
31. **(6.3). OK.** The constant depends on $\theta$, so on $M$, not on $E$ or $\varphi$.
32. **Lemma 8, $n(z_0)\le C(1+\nu(z_0))$. OK (n).** $G\ge\log\frac{29}{20}=0.372$. $\log10+1+\log2=3.996\le2\pi$. On the chosen circle $\hat v>-\infty$, so (6.4) forces $w\ne0$ on the whole circle, and
    the maximum principle gives the contradiction. It does not matter whether the critical points lie on $Z$.
33. **Lemma 9, $\int_{D(z_0,r)}|\nabla v|\le Cr(1+N(z_0))$. OK (n).** $\frac{6/7}{54/49}=\frac79$. The positive measure $\hat\mu$ enters linearly and is paid by the value at $x_1$. No zero of $u$ in $D_1$
    is needed. $N$ enters linearly, so large $N$ does no harm.
34. **Lemma 10, step 1. OK.** If $z_0\in T_k\cap D(y,R_k)$, then $\mu(D(y,2R_k))\ge2^k$, and the choice of $R_k$ makes the background $\pi C_3E(4R_k)^2\le2^{k-1}$. So the flux through
    every circle of radius between $2R_k$ and $4R_k$ is at least $\frac12\mu(D(y,2R_k))$. All discs lie in $|z|<\frac54+\frac5{16}=1.5625$.
35. **Lemma 10, step 2, overlap of the discs. OK.** There is no covering and no overlap constant. One integrates over all centres $y$ with Lebesgue
    measure, and Tonelli gives the exact factors $\pi R_k^2$ and $16\pi R_k^2$. Result: $\int_{T_k}\nu\le C\frac r{R_k}I\le C(2^{-k/2}+r)I$.
36. **Lemma 10, step 3, the sum. OK.** $\sum_k(k+2)2^{-k/2}<\infty$. The second part is $r(2+k_1)^2$ with $k_1\le C\log(2+E)$, and $E^{-1/2}\log^2(2+E)$ is bounded.
    $k_0$ and $c_2$ depend on $M$ only. $\{\nu<2^{k_0}\}$ contributes at most $C\le CI$, because $N\ge0$.

### Sections 7 and 8

37. **Lemma 11. OK.** $Q$ is real on the circle because the number of sign changes is even. $\operatorname{Re}\Psi_1=Q\operatorname{Re}\Phi\ge0$; the rest is Carathéodory's inequality and Cauchy's
    estimates.
38. **Lemma 12, $N\le C(1+|Z\cap D_{11}|)$. OK (s, n).** $\bar\partial f=(\bar\partial\log p)\bar f$. The reflected term makes $\sigma$ real on $|z|=R$, so $\operatorname{Re}\Phi$ has the signs of $u$ there.
39. **Proof of Theorem 1. OK.** (8.1) is integrated over $z_0\in D_{5/4}$, $r^{-2}=E/\kappa^2$, and $I\le C(1+E^{-1/2}\mathcal H^1(Z))$. $|k_g|\,d\mathcal H^1=|k_0-\partial_{\mathbf n}\psi|\,d\ell$ has the right sign (s, n), and only
    the absolute value is used.
40. **Proof of Theorem 2. OK.** DF88, Theorem 1.2, p. 161, read: compact connected real-analytic manifold with real-analytic metric, $c_1\sqrt\lambda\le\mathcal H^{n-1}\le c_2\sqrt\lambda$. The separate
    argument for bounded $E$ is right.
41. **Inscribed polygons. Versions 1 and 2: ERROR in a side statement, harmless. Since version 3, Lemma 14: OK.** The exterior angle of $P$ at $x_j$ is at most
    $\alpha_{j-1}'+\omega(x_j)+\alpha_j$ (triangle inequality for angles). At most $\mathcal H^1(\Gamma)/\varepsilon_M$ arcs are longer than $\varepsilon_M$, and each costs at most $2\pi$. For a short arc and its
    side the angles may be measured in the conformal chart. A plane arc with total curvature $t<\frac\pi2$ has all its tangents in a convex cone of half-angle $t$, so
    the chord lies in the same cone. A geodesic side has Euclidean curvature at most $A_0$ times its length. (Take $\frac12\varepsilon_M$, or closed balls; trivial.) The arcs of $Z$ are $C^1$ up to
    a singular point, because $\arg g$ converges along each arc (Lemma 3), the $k_p$ passages have exterior angles in $[0,\pi-\pi/k_p]$, and the sum of all is at most $\pi S_\varphi$. $Z$ is a finite
    graph with even degrees, so it is a union of closed curves.
42. **Smooth metrics. OK.** Logunov–Malinnikova, arXiv:1605.02595, inequality (1.1), read: $\mathcal H^1\le C\lambda^{3/4-\beta}$ with a universal $\beta\in(0,\frac14)$. With Theorem 1 this gives $E^{5/4-\beta}$.
    The conditional remark on the unrefereed bound $\mathcal H^1\le C\sqrt E$ for smooth metrics is worded correctly.
43. **Corollary on the tail. OK.** $T_k\ne\emptyset$ implies $2^k\le CE$, so $r\le C2^{-k/2}$ and $|T_k|\le C2^{-3k/2}$.

### Section 9

44. **9.1. OK.** For $f=z^m-a$ the angle of $P$ runs from $-\frac\pi2$ to $\frac\pi2$ on each line, total $\pi(m-1)$ in the whole plane.
45. **Proposition 13. OK (n).** The coarea identity; $|L'-\lambda|\le\lambda/100$ on the annuli $\frac1n<d<c_5(n\log n)^{-1/2}$; $\int_0^{2\pi}(|\sin2\alpha|-0.05)d\alpha=4-0.314=3.686$; $N\le Cn$ by Borel–Carathéodory. A zero $\xi_j=0$
    of $f$ does no harm.
46. **9.3. OK.** $4a(a-1)$ crossings, of which $8a-8$ are exceptional, so $K_{\varphi_\varepsilon}\ge4\pi(a-1)(a-2)-o(1)$ and $K/E\to2\pi$. The order $E$ is attained.

### Is a constant hidden that depends on $E$ or on the eigenfunction?

No. I followed every constant. Sections 2 to 5 and 7: absolute; they use only $0\le V\le\frac1{400}$ and $|\nabla V|\le1$. Section 6: $C_3,c_2,k_0,\theta$ and the constant in (6.3) depend on
$A_0,\kappa,k_M$ and $\mathrm{Area}(M)$. The quantities that depend on $\varphi$ are $N(z_0)$, $n(z_0)$, $\nu(z_0)$ and $\mathcal H^1(Z)$, and they appear only as such.

### What happens where $N$ is large?

$N$ can be of order $\sqrt E$. The proof never uses $\sup N$ (the earlier proof of $E^{3/2}$ did). $N$ enters linearly in Theorem 3, in Lemma 9 and in $I$, and $I\le C(1+E^{-1/2}\mathcal H^1(Z))$ is a bound for the
*mean* of $N$. The only non-linear term is $n\log(2+n)$, and it is replaced by $\nu\log(2+\nu)$, where $\nu$ is an additive quantity (a measure) with total mass $\le CE$.

## 4. Attempts to break it

1. **The round sphere and the flat torus cannot give a counterexample.** On both surfaces $K_\varphi\le C E$ is known, by Bezout's theorem. (a) Sphere: the length of the curve of unit normals of $Z$ is
   $K_\varphi$. By Crofton's formula it is $\pi$ times the mean number of points of $Z$ whose tangent great circle passes through a random point $q$, and this number is at most $2l(l-1)$. So
   $K_\varphi\le2\pi l(l-1)<2\pi E$. BR say that the sphere is easy. (b) Torus $\mathbb R^2/\mathbb Z^2$, $\lambda$ the Laplace eigenvalue: Rudnick and Wigman (arXiv:1802.09603, Theorem 1.2) count at most $\frac2{\pi^2}\lambda$ regular nodal points with
   normal $\pm\zeta$, for all but countably many $\zeta$. Integration over $\zeta$ gives $K_\varphi\le\frac2\pi\lambda$. So the examples below test the *method* (large $N$, many critical points in one disc), not the final bound.
2. **Zonal harmonics.** $Z$ is the union of the circles $x_3=x_j$, $P_l(x_j)=0$. $K_\varphi=2\pi\sum|x_j|\approx4l$, no singular points. Far below $E$.
3. **Sectorial harmonics $\mathrm{Re}(x+iy)^l$ near the poles.** $K_\varphi=0$, $S_\varphi=2(l-1)$. In a chart at a pole, at distance $t$, $N=l\log\frac{t+8r}{t+r}$, up to $O(1)$. This is $l\log8$ at the pole and
   $\approx7\kappa/t$ for $t\gg r$. So $N$ is of order $\sqrt E$ in a disc of radius $\approx r$, and still $\int N\,dA\le C$. $\nu\ge4\pi(l-1)$ only for $|z_0|<5r$. The bound that the proof gives is
   $\approx E+l\log l\approx E$. The large value of $N$ is harmless, because only its mean counts.
4. **Many critical points in one small disc.** $\mathrm{Re}(x+iy)^l+\varepsilon\psi$ with small $\varepsilon$ has about $l-1$ critical points in a disc of radius much smaller than $r$ at each pole. By Theorem 3 one disc
   contributes at most $C\,l\log l\approx C\sqrt E\log E$. One can prescribe zeros of order $s$ at about $l/s$ points of the sphere (each costs $2s-1$ of the $2l+1$ dimensions) and then
   perturb. This gives at most $C\,l\log s$ more. Both are far below $E\approx l^2$, and the numbers in Section 5 below agree.
5. **Flat tori with zeros of high order.** An eigenfunction with $D$ frequencies, restricted to a line on which these have different projections, is a sum of $D$ exponentials, so it vanishes at most to order $D-1$
   (Vandermonde), and $D$ is the number of lattice points on a circle, $E^{o(1)}$. So single zeros are harmless.
6. **Proposition 13 (local curvature $cN\log N$): why is there no contradiction?** It speaks about one disc. Theorem 2 needs $\int\nu\log(2+\nu)\,dA\le CI$, and this can fail only if discs with large $\nu$ carry a
   substantial part of the mass of $\mu$. By Lemma 10 the discs with $\nu\approx s$ carry at most $C(s^{-1/2}+r)I$. The reason: a mass $s$ in a disc of radius $r$ forces $|\nabla v|\gtrsim s/(\varrho r)$ on average at distance $\varrho r$, as long as the
   background $-C_3E\,dA$ has not cancelled it, that is for $\varrho\lesssim\sqrt s$. So the mean of $N$ at distance $\varrho r$ is at least $cs/\varrho$, and each such disc needs
   $r^2\int_1^{c\sqrt s}\frac s\varrho\,\varrho\,d\varrho\approx s^{3/2}r^2$ of $I$. Since $I\le C$, there are at most $CEs^{-3/2}$ such discs, and together they have curvature at most
   $$CEs^{-3/2}\cdot s\log s=CE\,s^{-1/2}\log s ,$$
   which is summable over $s=2^k$. In the example of Proposition 13 itself $N\approx n$ also in the discs around it.
7. **Is there a scaling argument that gives curvature $\approx N\log N$ in many discs at once?** I found none, and by item 6 there is none on a surface where $\mathcal H^1(Z)\le C\sqrt E$. The exact scaling on the flat torus,
   $F_m(x)=F(mx)$ (DF90 use it to show that their Corollary 3.4 is sharp), gives $m^2$ copies of each local picture, but it multiplies $E$ and $K_\varphi$ by $m^2$, so $K_\varphi/E$ does not change. If discs with $s$ critical points stood at the smallest distance that item 6
   allows, $\approx\sqrt s\,r$, all over $M$, then the mean of $N$ would be $\approx\sqrt s$, and by Lemma 12 the nodal length would be $\gtrsim\sqrt s\sqrt E$. This contradicts DF88 for large $s$. It is the only point where analyticity is used, and it is the reason for the term
   $\sqrt E\,\mathcal H^1(Z)$ in Theorem 1.
8. **Is Lemma 10 only just true?** For the periodic arrangement in item 7 both sides of $\int_{T_k}\nu\le C2^{-k/2}I$ are of the same order. So the power $s^{-1/2}$ is what the method can give. There is room: any
   power $s^{-c}$, $c>0$, is enough for the sum.

## 5. Computations

All programs are in `audit/`, with their outputs (`*_out.txt`). They were written for this audit, one core. Floating-point arithmetic, not interval arithmetic: they test the statements and prove nothing.

**5.1 Integrator and its tests** (`nodal_adaptive.c`, `validate_integrator.py`, `validate_random_mean.py`). It cuts the domain into triangles and subdivides until the direction of the gradient changes by less than a given tolerance in each triangle, then adds the angle
changes along the nodal line. The author's program follows single nodal lines instead, so the two methods are different. Tests: $z^m-a$ in $D_1$, $m=2,3,5,8$ (exact value $2(m-1)\arccos a$, error at most $0.04\,\%$); zonal harmonics $l=4,8,16,30$ ($15.099$, $31.001$, $62.936$, $118.903$ against the exact $15.094$, $30.988$, $62.926$, $118.896$); sectorial harmonics ($K<10^{-8}$);
perturbed tesseral harmonics $l=10,20$ ($194.35$, $711.67$ against the exact limits $194.51$, $711.34$ for perturbation $\to0$); random harmonics against the exact mean $\sqrt{2E(E-2)}$ (Kac–Rice): $57.49\pm0.37$, $153.62\pm0.72$, $383.03\pm1.41$ for $l=6,10,16$ (300, 250, 200 samples) against the exact $57.97$,
$154.14$, $383.25$. (A first test with 60 samples had been $2.6$ standard errors low at $l=16$. This did not repeat.) The tolerance used below costs about $-0.13\,\%$. With Bessel functions ($V\ne0$): plane waves $\cos(kx+a)$, $k=3,8,15$, give $K<10^{-13}$ (exact: 0); $J_0(k|z-z_0|)$ gives $14.750$ and $37.849$ for $k=8,20$ against the exact $14.763$, $37.816$ (circles that leave the disc cost this difference).

**5.2 Local bound, harmonic case** (`local_search.py`). $\varrho=K/(1+N+n\log(2+n))$ for $u=\operatorname{Re}\big(e^{i\theta}e^{\lambda z}\prod_{j\le m}(z-\xi_j)\big)$.

* Random restarts and Nelder–Mead for small $m$: the largest $\varrho$ found is $0.60$, $0.81$, $0.82$, $0.75$, $0.76$, $0.83$ for $m=2,3,4,5,6,8$.
* Nested clusters with ratio $\frac1{12}$ and $\lambda=0$: $\varrho=0.47$, $0.83$, $1.00$, $1.12$, $1.12$, $1.25$ for $m=2,4,8,16,32,64$ ($K=489.8$, $N=127.3$, $n=63$ in the last case). It grows slowly, and this has to be so. If the scales are far apart, then at a node with $M$ zeros on each side $f\approx c(z^2-1)^M$, the lines are $2M$ branches of
  hyperbolas $\arg(z^2-1)=\mathrm{const}$, and each turns by $\frac\pi2$. The sum over all nodes is $K\approx\frac\pi2m\log_2m$, while $N=O(m)$. So $\varrho\to\frac{\pi}{2\log2}\approx2.27$: bounded, as Theorem 3 says. It is also a second example for Proposition 13 (the logarithm is necessary), with
  $\lambda=0$. The maxima $0.95$ (table in 10.1) and $1.05$ (search in 10.5) of the claim are not the largest possible values.
* Nested triples with ratio $\frac18$, $\lambda=0$: $\varrho=0.63$, $0.86$, $0.98$, $1.01$ for $m=3,9,27,81$.
* Grids in a field, the example of Proposition 13 (square grid of $m$ zeros, $\lambda=2m$): $\varrho\le0.28$. The mean of $K/(1+N)$ is $0.23$, $0.29$, $0.33$, $0.35$ for $m=4,16,36,64$. It grows by about $0.06$ when $m$ is multiplied by 4, so $K\approx cN\log N$: an independent confirmation of
  Proposition 13. With $\lambda=8m$: $\varrho\le0.11$.
* Random zeros in $D_1$, $\lambda=0$: $\varrho=0.74$, $0.67$, $0.66$, $0.65$ for $m=10,20,40,80$; with $\lambda=3m$: $0.19$, $0.19$, $0.22$, $0.23$. $z^m-a$: $0.66$, $0.67$, $0.61$, $0.55$, $0.50$ for $m=4,8,16,32,64$. No growth. The largest value of all families is $1.25$, for nested clusters.

**5.3 Local bound with $V\ne0$** (`local_V.py`). The same coefficients with $V=\frac1{400}$, the largest value that (S) allows, and with $V=0$: 20 families (random coefficients, nested pairs, random zeros), degree up to 24, $N$ up to 50. $\varrho\le0.97$ with $V$ and $\le0.99$ without.
$K$ changes by at most $0.2\,\%$ in 17 families, by $1.5\,\%$ and $15\,\%$ for nested pairs of degree 8 and 16 (the smallest distance is $0.002$, and there a small perturbation moves the critical points), and by $16\,\%$ in one family where $K$ is very small.

**5.4 Lemmas 4 and 5** (`check_section3.py`). The two identities hold to $5\cdot10^{-15}$. $\mathcal Q$ is at most $0.922$ of the bound in step 2. $\int\mathcal Q/(n\log(n+4H)+H)\le9.45$ for multiple points, lines, grids, nested clusters with ratios $\frac1{12}$ and $10^{-3}$ and points at all scales; this is at most $0.0492$ of the explicit bound.
There is no growth with the number of scales. Adversarial optimisation for $n\le5$: $|W|^2|\operatorname{Im}Y'|/\mathcal Q\le2.60$ (claimed: 101). Good and bad set at 200 000 points: $|W|^2/S\ge0.98$ and $1+\operatorname{Re}Y'\ge0.53$ on $\mathfrak G$ (needed: $0.75$ and $0.5$), $S/\mathcal Q\le99.97$ on $\mathfrak B$ (needed: 101).

**5.5 Inequalities (5.4) and (5.5)** (`check_inequality_55.py`). Harmonic model, 349 913 points in five kinds of configurations, with a random direction of the nodal line; many points near critical points and near zeros of $W$; 104 574 points in the bad set. All derivatives are difference quotients. (5.5) holds at every point. (5.4) holds up to $5\cdot10^{-5}$ (in units of
$1/\rho$), the error of the difference quotients; equality is attained there.

**5.6 Lemmas 7, 8, 9, 12** (`check_lemmas_7_8_9_12.py`). 144 exact solutions of $\Delta u+k^2u=0$, $k=\frac1{20}$, in 12 families (random coefficients; 2 to 25 critical points in one small disc; $z^m-a$, each with the corresponding Bessel functions), degree up to 30, $N$ up to 62.
Lemma 7: $\mu\ge0$ on 1668 random discs; the least value of $\mu/(k^2\cdot\mathrm{area})$ is $3\cdot10^{-5}$. Lemma 8: $n\le0.0793\,(1+\mu)$, both for the mass of $D_5$ (claim) and of $D_7$ (paper, Lemma 13). The number to expect is $\frac1{4\pi}=0.0796$, because a singular point of order $m$ has the mass $4\pi(m-1)$. So the factor 1 in Lemma 13 is safe.
Lemma 9: $\int_{D_1}|\nabla v|\le5.7\,(1+N)$. Lemma 12: $N\le0.103\,(1+|Z\cap D_{11}|)$. No growth with the degree.
(My first version of this test had a mistake: the derivative of the term $m=0$ of the series was missing. It showed a negative $\mu$, by up to $6\,\%$ of $k^2\cdot$ area, on 12 small discs. I repeated these discs with 40 digits, found the mistake in my formula, and tested the corrected formula against difference quotients. The violation is gone. The same term was missing in the mode with Bessel functions
of my integrator; 5.3 and this item were computed again.)

**5.7 Symbolic checks** (`check_symbolic.py`): (2.2)–(2.4), (5.2), (5.3), Lemma 7 for a general jet of $\varphi$ and a general metric, $\bar\partial f=(\bar\partial\log p)\bar f$ in Lemma 12, the formula for the geodesic curvature. All differences are identically 0.

**5.8 $K_\varphi/E$ on the round sphere** (`global_sphere.py`; mean over several samples, one sample for the largest $l$).

| family | $l=10$ | $l=20$ | $l=40$ | $l=80$ | $l=160$ |
|---|---|---|---|---|---|
| $E$ | 110 | 420 | 1640 | 6480 | 25760 |
| random harmonics | 1.386 | 1.414 | 1.411 | 1.401 | 1.408 |
| $\mathrm{Re}(x+iy)^l+10^{-2}\cdot$ random | 0.786 | 0.875 | 0.978 | 1.096 | |
| $\mathrm{Re}(x+iy)^l+10^{-5}\cdot$ random | 0.536 | 0.505 | 0.641 | 0.782 | |
| $\mathrm{Re}(x+iy)^l+10^{-9}\cdot$ random | 0.512 | 0.362 | 0.418 | 0.592 | |
| tesseral, order $\frac l2$, $+10^{-1}\cdot$ random | 1.506 | 1.443 | 1.398 | 1.418 | |
| tesseral, order $\frac l2$, $+10^{-3}\cdot$ random | 1.738 | 1.694 | 1.680 | 1.692 | |
| zonal $+$ sectorial | 1.191 | 0.900 | 0.567 | | |

   No growth with $E$. The limit for random harmonics is $\sqrt2$. The perturbed sectorial harmonics increase with $l$ because the perturbation takes over in larger caps at the poles; they stay below the random value. For $l=10$ and perturbation $10^{-9}$ the curvature is $56.3$, close to $2\pi(l-1)=56.5$: this is the
opening of the two zeros of order $l$. All values are below the bound $2\pi$ of Section 4, item 1.

**5.9 $K_g/E$ for a real-analytic metric without symmetry** (`global_torus_metric.py`, `check_torus_code.py`). Torus with $ds^2=\varrho(x,y)(dx^2+dy^2)$, $\varrho=1+0.3\cos(2x+y)+0.3\sin(x-3y)+0.25\cos y$. Here no algebraic argument is available, so this is a test of the new statement. Galerkin method with $53^2$ trigonometric functions, all 628 eigenfunctions with $E<200$:

| range of $E$ | 0–10 | 10–25 | 25–50 | 50–75 | 75–100 | 100–130 | 130–160 | 160–200 |
|---|---|---|---|---|---|---|---|---|
| number | 30 | 48 | 80 | 80 | 76 | 92 | 96 | 126 |
| mean of $K_g/E$ | 3.90 | 3.45 | 3.27 | 3.40 | 3.22 | 3.31 | 3.34 | 3.33 |
| maximum of $K_g/E$ | 9.03 | 5.82 | 4.76 | 4.72 | 4.48 | 4.70 | 4.58 | 4.57 |

   Mean and maximum do not grow. Checks of the code: two independent curvature computations agree to $10^{-4}$; a smaller basis changes $K_g$ by less than $10^{-3}$. A larger run ($73^2$ functions, all 1256 eigenfunctions with $E<400$) gives the same numbers below $200$ and three new ranges: 200–250: 158 functions, mean $3.17$, maximum $4.59$; 250–300: 156, $3.27$, $4.55$; 300–400: 314, $3.24$, $4.55$. Again no growth.

**5.10 Example 9.3** (`check_example93.py`). $K/E=3.563$ and $3.655$ for $a=5$ ($E=41$, $\varepsilon=0.05$ and $0.01$; the limit for $\varepsilon\to0$ is $4\pi(a-1)(a-2)/E=3.678$); $4.849$ and $4.969$ for $a=10$ ($E=181$; limit $4.999$); $5.489$ for $a=20$ ($E=761$, $\varepsilon=0.05$; limit $5.647$); $5.806$ for $a=40$ ($E=3121$, $\varepsilon=0.05$; limit $5.967$). This confirms the count of crossings and the claim that the order $E$ is attained (also Proposition 5 of the paper).

**5.11 The author's scripts, run again** (`audit/rerun/`, binaries compiled from `scripts/trace.c`).

* `check_prop13`, `check_global`, `check_pointwise` and the family `tree` (28 configurations): same output as the author's, digit for digit.
* Family `lac` (30 configurations, other random samples): quotient at most $0.712$ (author: $0.726$), (5.5) never violated, no arc lost.
* `tree_quad.py`: 16 configurations in extended and in quadruple precision. The number of arcs is the same, $K$ differs by at most $1.3\cdot10^{-5}$ relatively. So rounding is not an issue for these families.
* Families `geom` (one critical point per scale) and `multi` (multiple critical points at several scales): I did not repeat the long runs of his program. I computed 72 configurations of the same kind with my own integrator (`check_geom_multi.py`). Largest quotient: $0.91$, $0.93$, $0.85$, $0.81$, $0.80$, $0.77$ for `geom` with $n=6,10,15,20,30,40$ (author:
  $0.95$, $0.92$, $0.90$, $0.82$, $0.78$, $0.75$), and $0.88$ for `multi` (author: $0.92$). Different samples, same picture, no growth with $n$.

**5.12 The lemmas in the version of the paper** (`check_paper_section3.py`, `check_paper_section4.py`, `check_paper_constants.py`).

* *Section 3*, 203 388 points: $\mathcal Q\le0.92$ of the bound (3.6); $\int L_j'/L_j\le0.983\log(n+2H)$; $|W|^2|\operatorname{Im}Y'|\le1.75\,\mathcal Q$ (claimed: 100); where $\mathcal Q<S/100$: $|W|\ge0.985A$, $|W|^2\ge0.989S$, $\operatorname{Re}Y'\ge0.12$.
* *Section 4*, 526 459 points with a random direction of the line and with $\partial s,\bar\partial s\ne0$, 163 468 of them in $\mathfrak B$: on $\mathfrak G$ $|W|^2\ge0.990S$ and $1+\operatorname{Re}Y'\ge0.54$; on $\mathfrak B$ $|W|^2\le2S$ and $S\le100\mathcal Q$. (4.7) holds up to $5\cdot10^{-5}$ (in units of $1/\varrho$), the error of the difference quotients; equality is attained. **(4.8) holds at every point**; on $\mathfrak B$ the two sides differ by at least $0.50/\varrho$.
  $|\nabla\chi|\le8.46\sqrt S$ (claimed: 10), $|\nabla\varrho|\le1.86$ (2), $\mathcal Q(z')\ge0.74\,\mathcal Q(z)$ ($\frac14$), $0.69\le\varrho(z')/\varrho(z)\le1.31$ ($\frac12$ and $\frac32$).
* *Constants.* I computed 31 groups of explicit numbers in Sections 2 to 8 again. All are right.
* *Lemma 13* with the mass of $D(z_0,7r)$: see 5.6.

## 6. Literature check

**Is the bound known? I found no earlier bound for $K_\varphi$ on general surfaces.** Searches on 22 December 2026: arXiv and the web with many combinations of "nodal", "total curvature", "geodesic curvature", "level lines", "Bourgain–Rudnick question"; the list of
contents of the public AI collection openai/math; the earlier sweep of this project. Something can always be missed.

Read = I read the statement in the source or in a full text. Otherwise I say what I saw.

1. **DF90**, Corollary 3.4 (read): if $F$ vanishes at singular points $p_\nu$ to order $n_\nu+1$, then $\sum n_\nu\le c_{13}\lambda$, on every compact surface with smooth metric. **This is the bound $S_\varphi\le C_ME$**, two years before Dong. DF90 also remark that
   an elementary argument with Courant's nodal domain theorem and Gauss–Bonnet bounds the number of singular points by $C\lambda$. The claim names only Dong for $S_\varphi\le CE$ (F3). DF90 contain nothing on the curvature of nodal lines.
2. **Dong** (read): Theorem 3.3 ($\Delta v\ge\dots$ with atoms), Corollary 3.6, Theorem 4.2 are quoted correctly. Nothing on $\int|k_g|$.
3. **S. Zelditch**, *Eigenfunctions of the Laplacian of Riemannian manifolds* (2017), Section 13.2 (read). The geodesic curvature $\eta$ of a nodal line is $\frac12\partial_\nu\log|\nabla\varphi|^2$. Remark 13.2: $\int_{\partial\Omega}\eta=\frac12\int_\Omega\Delta\log|\nabla\varphi|^2dA$, "It would be
   interesting to bound the right hand side above or below", with a pointer to Dong's function and his lower bound. So the idea to connect the curvature of nodal lines with Dong's function is in print, for the *signed* curvature of one nodal domain. The claim uses the function in
   another way (it counts critical points) and bounds $\int|k_g|$. The source should be named (F3).
4. **The question was asked again** by N. V. Dang and G. Rivière, J. Eur. Math. Soc. 20 (2018), arXiv:1509.00228, end of Section 2.3 (read): "Can one obtain at least some upper bounds on the conormal cycle of a deterministic nodal set?" In dimension 2 the mass of the conormal cycle is comparable to length plus total
   curvature. This supports novelty up to 2018.
5. **Curvature of level lines, local results.** G. Talenti (Ann. Scuola Norm. Sup. Pisa 10 (1983) 587–605; seen through papers that quote it): for harmonic $u$, curvature of the level lines divided by $|\nabla u|$ is the real part of a holomorphic function. This is (5.2) with $s=0$. G. Alessandrini and R. Magnanini
   (same journal 19 (1992) 567–589; read in part): critical points, signed curvature, Gauss–Bonnet. Pointwise bounds away from other nodal lines: L. De Carli and S. M. Hudson (Bull. London Math. Soc. 42 (2010)), S. Steinerberger (arXiv:1307.2069, who calls integrated curvature a natural question), J. Sun (arXiv:2304.09022).
   None of them bounds $\int|k|$ by the growth or by the number of critical points.
6. **Growth and length.** G. Roy-Fortin (Anal. PDE 8 (2015), arXiv:1408.7101), Theorem 1 (read), is quoted correctly. It was announced with a sketch of proof by Nazarov, Polterovich and Sodin (Amer. J. Math. 127 (2005), Section 7.3, inequality (7.1), read). The local length bound (i) of 5.4 is also known (Roy-Fortin, Theorem 2.1.1).
7. **Length on smooth surfaces.** Logunov–Malinnikova, arXiv:1605.02595, (1.1) (read): $C\lambda^{3/4-\beta}$, quoted correctly. "Sharp nodal length on smooth surfaces" (OpenAI, 23 September 2026, not refereed; theorem and introduction read): $C\sqrt\lambda$ on every closed smooth surface. If it is right, Theorem 1 gives $K_\varphi\le C_ME$ for
   every smooth metric. It contains nothing on curvature. The claim says this correctly.
8. **Other names in the request.** F.-H. Lin 1991 and Han–Hardt–Lin 1998 (introduction or abstract): size of nodal and singular sets. H. Hezari, arXiv:1606.02057 (Theorem 1.1 read): length, vanishing order and singular points under small-scale quantum ergodicity. Hofmann–Täufer, arXiv:2409.11800, arXiv:2611.29500, arXiv:2611.37097 (abstracts or
   introductions): singular points, critical sets, length. I. Kukavica 1995: only the bibliographic entry seen. "Cao–Hu": I found no paper of these authors on this subject. None of what I saw has a bound for the total curvature.
9. **Random functions** (Kac–Rice): only mean values, no bound for every eigenfunction.

## 7. Changes in the claim during this audit

| version | time (UTC) | size | sha256 of `CONSTRUCTOR.md` | how it was checked |
|---|---|---|---|---|
| 1 | 09:45 | 53389 | `4036ee1eca35cab5af872e1f2d18b69657ab373d9fb6ce1520c41bfa4abe80c4` | three complete passes |
| 2 | 11:07 | 66313 | `5ffb1c1cc5d0a10654d2c0bff96c6e7dc885bd95f6dc293fd7037e1283a2bdea` | compared line by line with 1; fourth complete pass |
| 3 | 11:15 | 71030 | `c29d86117197e3e8a8a7fd5be4bb3076838437f3a9733573fec023c195f3f339` | compared with 2; Lemma 14 checked |
| 4 | 11:39 | 73071 | `9d71575e3d4d2f8bddcb78afd27bea56334065e18a3d8a737ab2292dbcef531b` | compared with 3 |
| **5** | 11:40 | 73532 | `2a19b6213f3ec892975cec623b9cb39eb2d4cb906a6cfda4551db8dc9648e579` | compared with 4; fifth complete pass, Sections 0 to 12 |

The proof of Theorems 1, 2, 3 and Proposition 13 in Sections 1 to 9 is the same in all versions. What changed:

* **1 → 2.** Remark on the lower bound for the length; wording of "Corners" and of the last sentence of Theorem 2; remark on smooth metrics; corollary on the tail of $\nu$; new Sections 10 (numerics), 11 (hostile reading), 12 (sources).
* **2 → 3.** "Corners" replaced by Lemma 14, after the author had read the draft of this audit. "$C_M$ is not computed." Conditional remark on the unrefereed manuscript on smooth surfaces. Two sources added.
* **3 → 4.** Only 10.4 to 10.6: numerics for Proposition 13, an extremal search, tests for the paper version. The numbers agree with the output files.
* **4 → 5.** Only one paragraph in 10.6. The numbers agree with `check_paper_sec4_out.txt`.

**Final check.** At 12:49 UTC the sha256 of `CONSTRUCTOR.md` was that of version 5 in the table, and the sha256 of the tex and pdf file of the paper were those of Section 8.1. So nothing has changed since the texts that I read.

The paper (tex and pdf of 11:38 UTC) is audited separately in Section 8.

## 8. The paper: audit of the text that will be published

### 8.1 Files, and what the verdict covers

| file | time (UTC) | size | sha256 |
|---|---|---|---|
| `papers/p257-total-curvature-nodal-lines-linear-bound.tex` | 11:38 | 69778 bytes | `9e152e0d77fd15b4cce473bf4640600fb81c7ea65494180f518fbee35d2cb372` |
| `papers/p257-total-curvature-nodal-lines-linear-bound.pdf` | 11:38 | 451037 bytes, 18 pages | `1c547ad7a5ffe8aee290ccd14333734a482961e3bb9c929664e9416c3745d8b6` |

Copies: `audit/paper/paper_v1.tex`, `paper_v1.pdf`. I compiled a private copy of the tex. Its text is identical to the text of the pdf, and there is no undefined reference.

**The verdict covers these statements of the paper:** Theorem 1 (smooth metrics), Theorem 2 (real-analytic metrics, both parts), Theorem 3 (local bound) with the sharper form (4.1), Propositions 4 and 5, Lemmas 6 to 18, the remark after Lemma 18, and all formulas, quotations and citations in Section 1.

**It does not cover:** the proof of DF88, Theorem 1.2, which Theorem 2 uses; the OpenAI manuscript [OAI26]; any value of $C_M$, because none is given; the abstract's words on who checked the proof, which must fit the facts on the day of publication; later versions of the text, except as follows.

**Later versions.** The script `audit/paper/part_hashes.sh FILE.tex` prints the sha256 of two parts of the tex file. In the version that I read they are

* STATEMENTS (Section 1.2, "Results", 55 lines): `4aad5a1c7ee63cf0d2f3176b7f788a912a284cf002aed30e143ff722e894b0bc`
* PROOFS (Sections 2 to 8, 658 lines): `a92f9fd6dcb2cb73efc94ce743326bc429fa1c81daa508c8d35b17c80fd637f8`

If both are unchanged in a later version, then only the introduction, the credits or the last paragraphs have changed, and the mathematical verdict still holds. If one of them differs, the difference has to be read. (The two values after the writer's corrections are in 8.5.)

### 8.2 Step-by-step check of the paper

Three complete passes, the last one at 12:45 UTC on the frozen file. In each of them I derived every estimate again from the printed text, not from the claim. Numbers are those of the paper.

| | place | result | what was checked |
|---|---|---|---|
| P1 | 2.2, (2.1), (S), (2.3) | OK | $\lvert z_0+r\zeta\rvert<2.1$; $V=\varepsilon^2e^{2\psi}\le\frac1{400}$; $\lvert\nabla V\rvert\le2B_1\varepsilon/400$; $V_0$ depends on $M$ only |
| P2 | Lemma 6, (2.4)–(2.7) | OK | norm $36/400=0.09$, $1/0.91<1.1$, $\lvert p-1\rvert<0.1$; equation for $w$; maximum principle |
| P3 | (2.8), (2.9), $g=e^sF$ | OK | signs; $\lvert q\rvert\le2\lvert\beta\rvert$; $s$ is only Hölder, and only this is used; $\partial s\in L^3$ |
| P4 | Lemma 7 | OK | Jensen in $D(x_*,6)\subset D_7$, each zero counts at least $\log2$; $3^{-n}$; $\lvert F_1\rvert\le\lVert F\rVert_7$ because $\lvert z-\zeta_j\rvert\ge5$ on $\partial D_7$; Harnack |
| P5 | Lemma 8 | OK | $2m$ arcs, $C^1$ up to $\zeta$, angles $\pi/m$; the order of vanishing is $m$ |
| P6 | Lemma 9, (3.3)–(3.6) | OK | see 8.3, point 1 |
| P7 | Lemma 10, (3.7), (3.8) | OK | see 8.3, point 2 |
| P8 | Lemma 11 | OK | Lipschitz constant 2; $2/\cos\frac12<3$; $(\frac45)^4\cdot\frac34=0.307\ge\frac14$; the overlap of the cells is controlled by (b) and Tonelli, constant $6c_1$ |
| P9 | (4.4)–(4.7) | OK | signs; $\vartheta(X)$ is 1-Lipschitz in $\arg X$; where $\operatorname{Re}X=0$ both terms vanish; $1+\operatorname{Re}Y'$ may be negative |
| P10 | (4.8) | OK | see 8.3, point 3 |
| P11 | (4.9), ends of arcs, closed ovals | OK | see 8.3, point 3 |
| P12 | (i)–(iv), (4.10) | OK | (i) $1/\varrho\le2A$. (ii) $q$ is Hölder in the cell at the scale $\varrho$; $\lVert\partial s\rVert_{L^3}\lVert A\rVert_{L^{3/2}}\le CH$. (iii) $1/\varrho\le2.2\lvert W\rvert$, so $W$ has no zero in the cell, and the mean value property applies. (iv) $\varrho^{-2}\le6S\le600\mathcal Q$ |
| P13 | Lemma 12 | OK | Bochner; $\lvert\nabla\Lambda\rvert^2=2\lvert J\rvert^2\lvert\nabla\varphi\rvert^2$; atoms $+4\pi(m_x-1)$, no other singular part; total mass 0 |
| P14 | (5.1)–(5.3) | OK | $C_3=(1+2b_M)e^{2B_1}$ uses $E\ge1$; flux formula; the comparison (5.3) needs $V\ge V_0$ and so depends on $M$ |
| P15 | Lemma 13, (5.4) | OK | see 8.3, point 4 |
| P16 | Lemma 14, (5.5), (5.6) | OK | $L\ge0$; $\frac{6/7}{54/49}=\frac79$; $\frac5{44}$; Harnack in $D_5$ for $5<\lvert\zeta\rvert<7$; no zero of $u$ is needed; $N$ enters linearly |
| P17 | Lemma 15, (5.7), (5.8) | OK | see 8.3, point 4 |
| P18 | Lemma 16 | OK | $\Theta$ is real on the circle and has the signs of $\operatorname{Re}\Phi$; Carathéodory; Cauchy; also for $m=0$ |
| P19 | Lemma 17 | OK | $\bar\partial f=(\bar\partial\log p)\bar f$; $\sigma$ is real on $\partial D_R$; $a=\frac1{2R}$, $b=\frac8R\le\frac45$ |
| P20 | 7.1, (7.1)–(7.3) | OK | $n\log(2+n)\le C(1+\nu\log(2+\nu))$ by Lemma 13; integration over all centres, so no overlap constant; $11r<\frac12$; $\lvert\kappa\rvert d\mathcal H^1=\lvert\kappa_0\pm\partial_{\mathbf n}\psi\rvert d\ell$ |
| P21 | 7.2 | OK | DF88, Theorem 1.2, has the hypotheses that are used; the remark on bounded eigenvalues is right |
| P22 | Lemma 18, (7.4)–(7.6), remark | OK | see 8.3, point 5 |
| P23 | 8.1 | OK | (8.1); annuli $\frac1n<d<c_5(n\log n)^{-1/2}$; $4-0.314=3.686>3$; growth: 8.3, point 6 |
| P24 | 8.2 | OK | $4(a-1)(a-2)$ crossings that open, $2\cdot\frac\pi2$ each; $(a-1)(a-2)\ge\frac29a^2\ge\frac19E$ for $a\ge3$; $\frac{4\pi}9>1$ |
| P25 | formulas in 1.2, 1.4 | OK | mean of $\lvert\kappa\rvert$ at most $C\sqrt E$; the two derivatives along the line; no error term for $f=z^m-1$; $\lvert\kappa\rvert=\frac12\lvert\partial_{\mathbf n}v\rvert$ on $Z_{\rm reg}$ |

**Hidden constants.** Sections 2 to 4 and 6: absolute constants. Section 5 and 7: constants that depend on $M$, its metric, the charts and $\varepsilon$. No constant depends on $E$ or on $\varphi$.

### 8.3 The places where the paper differs from the claim

The writer named six places with shorter proofs, and he would attack (4.7)–(4.9), Lemma 13 and Lemma 15 first. I checked them with special care.

1. **Section 3, Lemma 9: one function $L_j$. OK.** $x\lambda'(x)=\min(x,\frac1x)$ and $\lambda\in C^1$. $L_j(0+)\ge2$ because the term $k=j$ is constant and equal to 2; $L_j(\frac72)\le2n+\frac72H$; so the integral in (3.5) is at most $\log(n+\frac74H)$.
   The two bounds are $\sum_{\lvert a_k\rvert\le\lvert a_j\rvert}d_k\lvert a_k\rvert^2\le4L_j'(t_j)-4H$ and $A\ge L_j(t_j)/(4t_j)$. Their quotient gives (3.6) with $8\cdot4=32$. Multiple points give the constant term 2 and nothing else. $\log H$ is never multiplied by $n$: the cases $n^2\le H$ and $n^2>H$ are separate.
2. **Lemma 10 with $\delta=\frac1{100}$, sets $\mathfrak G$, $\mathfrak B$. OK.** $\mathcal Q<\delta S$ gives $H<\delta S$, $H<\delta A$, $T<\delta SA$, since now $A$ and $S$ contain $H$. Then $4/(1-3\delta)=4.12\le5$, $\lvert\delta_1\rvert\le7\delta$, $\lvert\delta_2\rvert\le10\delta$, $\lvert W\rvert\ge0.93A$, $0.86\ge\frac34$. In (b): $2/0.93=2.16\le3$, so the left side is at most $3\mathcal Q$ in the first case and at
   most $S\le100\mathcal Q$ in the second. (3.8) follows. If $W$ vanishes identically, then all points are in $\mathfrak B$, and nothing breaks.
3. **Sections 4.2 to 4.5. OK.** $\lvert\nabla\chi\rvert\le4(\sqrt2+1)\sqrt S=9.66\sqrt S$. On $\mathfrak G$ one has $\chi=1$ near the point, and (4.8) is (4.7) with $1+\operatorname{Re}Y'\ge\frac12$. On $\mathfrak B$ no sign is used: $\frac12\lvert W\rvert+5\lvert W\rvert+5\pi\sqrt S\le16(\lvert W\rvert+\sqrt S)$, because $5\pi=15.71$.
   *Ends of arcs:* a component is a closed subset of $D_{5/4}\setminus\mathrm{Sing}$, so each end leaves every compact subset. The limit set of an end is connected and $\mathrm{Sing}\cap\bar D_{5/4}$ is finite, so either the end converges to a singular point, where $\lvert\vartheta^\chi\rvert\le\frac\pi2$ is all that is needed, or $\eta\to0$ along it. There are $\sum2m_x\le4\sum(m_x-1)\le4n$ ends of the
   first kind. $\vartheta^\chi$ need not converge there; the text uses an upper limit, which is right. Infinitely many components do no harm. Closed ovals contribute 0.
4. **Section 5 with $\nu(z_0)=\mu(D(z_0,7r))$. OK.** *Lemma 13:* $\frac{4/7}{53/49}=\frac{28}{53}$, $\log\frac{53}{28}=0.638>\frac12$, so $2\sum G\ge n$. $\frac{\log14+1+\log2}{2\pi}=0.690\le1$. So there is a circle $\partial D_t$, $1<t<2$, on which $U\le\nu$ at every point. There $\hat v>-\infty$, so $\lvert g\rvert^2+w^2>0$, and $n>C_4+\nu$ forces $w\ne0$ on the whole circle.
   The maximum principle gives the contradiction. Zeros of $F$ and mass of $\mu$ on $\partial D_7$ do no harm.
   *Lemma 15:* $R_k\ge7r$ holds also when $R_k=\frac1{16}$, because $7r\le\frac7{120}<\frac1{16}$. The background is at most $16\pi C_3\varepsilon^2c_2^22^k\le2^{k-1}$. All discs lie in $\lvert z\rvert<\frac54+\frac5{16}<\frac74$. (5.7) and (5.8) hold with exact Tonelli factors $\pi R_k^2$, $16\pi R_k^2$, $49\pi r^2$. $r/R_k\le\max(2^{-k/2}/c_2,16r)$. The number of values of $k$ is at most $C\log(2+E)$, and
   $E^{-1/2}\log^2(2+E)$ is bounded.
5. **Lemma 18 and (7.4)–(7.6). OK.** This is the correct replacement of the wrong paragraph "Corners". If $K_0(\gamma)<\frac\pi2$, all tangent vectors lie in a convex cone of half-angle $K_0(\gamma)$, so the chord does, too. At most $\mathcal H^1(\Gamma)/t_M$ arcs are long, each costs at most $2\pi$. The $m_x$ passages through $x$ have exterior angles in $[0,\pi-\pi/m_x]$, sum at most $\pi S_\varphi$. Theorem 2 needs $\mathcal H^1(Z)\le C\sqrt E\le CE$ here.
   The remark is right: for $\varphi=\sin kx$ the set $Z$ consists of $2k$ closed geodesics of length $2\pi$, a short inscribed triangle on each has total curvature $2\pi$, and the sum is $4\pi k=\mathcal H^1(Z)$, while $K_\varphi=S_\varphi=0$.
6. **Section 8.1, "Growth". OK.** $f(0)=0$, so the Borel–Carathéodory inequality gives $\lvert f(\frac12)\rvert\le2\sup_{D_1}\operatorname{Re}(e^{i\theta}f)\le2a$. Together with $\lvert f(\frac12)\rvert\ge e^{C_5n/2}4^{-n}\ge1$ this is $a\ge\frac12$. $N\to\infty$ follows from Theorem 3 itself. This is not circular, because Theorem 3 is proved before.

### 8.4 First pages: quotations and credits

I compared each of these with the source.

| in the paper | source | result |
|---|---|---|
| two quotations from BR, (1.13)–(1.16), footnote (1.15), Section 1.3, Remark (3) | arXiv v2 | literal, right numbers. "Small perturbation in the eigenspace" and "curve of degree at most $C\sqrt E$" are right |
| DF88, Theorem 1.2 | p. 161 | right: compact, connected, real-analytic manifold and metric |
| Dong, Theorem 3.3, Corollary 3.6, Theorem 4.2; lower bound for the length by Brüning and Yau | full text | right |
| $S_\varphi\le C_ME$ "is [Don92, Corollary 3.6]" | DF90, Corollary 3.4 | **incomplete**: Donnelly and Fefferman proved it two years earlier |
| exponent $\frac34$ "due to Donnelly and Fefferman (see [LM18])" | DF90, Corollary 1.3 | right, but the source itself is not in the bibliography |
| LM18, (1.1), universal $\beta\in(0,\frac14)$ | arXiv v2 | right |
| NPS05, Section 3 and 7.3; RF15, Theorem 1 | arXiv | right |
| CL10, Corollary 3.6 and the example after Theorem 4.5 | E-Prints 21620 | right |
| OpenAI manuscript: closed connected surfaces, 23 September 2026, not refereed, Lean formalization reported | repository and manuscript | right. Its two statements "if this is correct, then ..." are right consequences of Theorem 1 |
| $\lvert\kappa\rvert=\frac12\lvert\partial_{\mathbf n}v\rvert$ on $Z_{\rm reg}$, no source | Zelditch 2017, (13.5) and Remark 13.2 | right; the source should be named |
| "no other bound for general real-analytic surfaces has been published", "as far as we know" | Section 6 of this audit | I found none either |
| "The proof was generated using Grok Bot using Grok Build. It is unrefereed and has not been checked by a human." | | honest, keep it |

### 8.5 The proposed corrections of the writer

`PAPER-CORRECTIONS.md` (state of 12:39 UTC, 9121 bytes, sha256 `28f2c3c4a1e0a4e3095f68e301b1dc832c2bc7d7e9dc5d2a6d413dd3bd003817`) lists replacements that are not yet in the tex file. I read each of them against the sources.

| pair | content | result |
|---|---|---|
| A1, A4 | exponent $\frac34$ at its source: DF90, Corollary 1.3; new entry [DF90] | right |
| A2 | $S_\varphi\le C_ME$: DF90, Corollary 3.4, then Dong | right; this settles F3 (a) |
| A3, A4 | the local bound for the length is known: Logunov–Malinnikova, survey arXiv:1908.01639, Section 3.4, formula (4); new entry [LM19] | right, read: length in a disc of radius $\lambda^{-1/2}$ against the doubling index of the disc of twice the radius |
| A5 (two places) | "in this local bound the logarithm is necessary, already for harmonic functions" | right; this settles the first part of F8 |
| B1 | Yau's conjecture by name; no lower bound for $K_\varphi$, because of $\sin kx$ | right; BR, Section 1.2, say it with $\sin nx$ |
| B2 | the later question of Dang and Rivière; length $2\int_Z\sqrt{1+\kappa^2}\,d\mathcal H^1$ of the unit conormal bundle | right; the two curves $(x,\pm\nu)$ have the speed $\sqrt{1+\kappa^2}$, and $\sqrt{1+\kappa^2}\le1+\lvert\kappa\rvert$ |
| B3 | shorter remark on bounded eigenvalues in 7.2 | right |

The bibliographic data of the three new entries agree with Crossref. All eleven replacements fit the tex file exactly once. The result compiles, 18 pages without B2 and 19 pages with it. In both cases the two part hashes become

* STATEMENTS `756ddb2328a6934b37c29846a49c9c5b4203c18a25c281126fac3de22738603f` (A5 changes one sentence),
* PROOFS `921e49d19bfd192acc79af993532e005bffd90b1f8bebe348899e9322318fc1b` (B3 changes one remark).

**A version of the paper with these two hashes, or with the two hashes in 8.1, has the statements and the proofs that this verdict covers.** Not in the writer's list and still needed: the reference to Zelditch (F3 (b)).

`SHEET-TEXT.md` (state of 12:39 UTC, 12783 bytes, sha256 `e234f2e5866b417b9770e5a7566af3251feea9ea0c99fbbdea11a560e6aa056f`) is a proposal for the sheet. I read all of it. Its mathematical statements agree with the paper. Four remarks.
(1) "Passed hostile audit and blind reconstruction" is right only for the statements that `BLIND.md` contains; the wording that I accept is at the end of 8.6. (2) The two lines for the status file and for the README do not say that no human expert has checked the proof. This should stand there too. (3) The paragraph "Special surfaces" repeats results of 9 December. I can confirm the bound
$2\pi l(l-1)$ on the round sphere (Section 4, item 1); the others were not part of this audit. (4) The remark on Zelditch's survey arXiv:1808.03342 is right: in the TeX file "total curvature" occurs once, in a line that is commented out.

### 8.6 The blind reconstruction

`BLIND.md` (12:42 UTC, 39879 bytes, sha256 `b05ba9b2503a49f5461e466298265903e2861eec7bb5b75d2b7e5d3a602d3d9a`) came into the folder while I was finishing. According to its header another AI agent wrote it that had seen only the statements. I opened it after my last pass through the paper, so it had no influence on Sections 3 and 8.2. I read it once and derived its estimates: **no gap found.** It is not a copy of the proof in the paper:

| step | paper | `BLIND.md` |
|---|---|---|
| local bound | bounded angle $\vartheta(X)$ along each nodal line, functional $\mathcal Q$, integral in polar coordinates around each critical point | Green's formula for a 2-form on $\{u>0\}$; $\lvert H'+H^2/m\rvert\le Q_S$ for a cluster $S$ of $m$ zeros, $H=g'/g$; dyadic squares; good and bad discs |
| $n\le C+\nu$ | Poisson–Jensen formula and maximum principle on a good circle | Jensen's formula with centre at a zero of $u$ on a good circle |
| many critical points are rare | flux, average over all centres, classes $\nu\approx2^k$ | flux, disjoint balls (Vitali), $n\log(2+n)\le C(1+\nu^{3/2})$ |
| common to both | charts, positive solution, $g=e^sF$, Dong's function, growth bounded by sign changes on a circle, DF88 | the same |

So the two critical steps are proved in two different ways. An error in one of these steps would not carry over to the other proof.

**What `BLIND.md` contains:** Theorem 1; the bound $K_\varphi\le C_ME$ of Theorem 2; Theorem 3 for harmonic functions ($V=0$), with the sharper form (4.1). **What it does not contain:** the second part of Theorem 2 (polygons), Theorem 3 with $V\ne0$ in the form of the paper, Propositions 4 and 5. These passed only this audit. A sentence for the sheet and for the paper that says exactly this (numbers of the paper):

> The bound $K_\varphi\le C_ME$, Theorem 1 and, for harmonic functions, Theorem 3 passed a hostile audit and a blind reconstruction by other AI agents. The second part of Theorem 2 (polygons), Theorem 3 with $V\ne0$ and Propositions 4 and 5 passed the audit only. No human has checked the proof.

## 9. Required fixes

None of them touches the proof of Theorems 1, 2, 3.

* **F1 (inscribed polygons). Done**: in the claim by Lemma 14 (version 3), in the paper by Lemma 18. Checked, correct. Optional in the claim: the last sentence after Lemma 14 should say that the formula for (1.14) is false in general, not only for positive curvature. The paper says it correctly.
* **F2 (constant). Done** in the claim (version 3) and in the paper: $C_M$ is not computed.
* **F3 (credit). Open in the claim and in the paper.** (a) $S_\varphi\le C_ME$ is DF90, Corollary 3.4; Dong's Corollary 3.6 is a second proof. The writer's corrections A1, A2 and A4 (Section 8.5) do this for the paper. (b) Zelditch 2017, Section 13.2, (13.5) and Remark 13.2, should be named where the paper gives the formula
  $\lvert\kappa\rvert=\frac12\lvert\partial_{\mathbf n}v\rvert$: he connects the curvature of nodal lines with Dong's function and says that bounds would be interesting. The writer has seen this source and left it out (part E of his list), because the proof does not use the formula. I still ask for it, as a matter of credit: Remark 13.2 names the integral, says that it "would be interesting" to bound it, and points to Dong's function. One sentence is enough, for example: "A formula of this kind, with $\log|\nabla\varphi|^2$, and its relation to Dong's function are in [Zelditch, manuscript of 15 August 2017, (13.5) and Remark 13.2]." (c) Optional: Talenti 1983 for (5.2) of the claim in the harmonic case.
* **F4 (sheet). Open.** `problems/p257-*/problem.tex`, "Our progress", still has the bound $\exp(C_M\sqrt E)$ and says that it "answers the weaker form". The proposal in `SHEET-TEXT.md` is right (Section 8.5).
* **F5 (claim, notation, cosmetic).** $A_0$ is a bound for the metric in Section 1 and $\sum|a_j|$ in Section 3. $k_0$ is the Euclidean curvature and also an integer in Lemma 10. $M$ is the surface and $M(\rho)$ in Lemma 4. $Q$ in Lemma 11 is not $\mathcal Q$. The paper does not have these collisions.
* **F6 (claim, Section 10, cosmetic).** For $f=z^m-a$ the exact curvature in $D_1$ is $2(m-1)\arccos a$; $\pi(m-1)$ is the value in the whole plane. This explains $3.139630$ against $\pi$ for $m=2$. The largest quotient 0.95 of the table is not the largest possible: nested clusters give more (Section 5.2 of this audit).
* **F7 (paper, placeholders). Open.** The two paragraphs "GATE: AUDIT" and "GATE: BLIND RECONSTRUCTION" must be replaced by what has really happened. The words that I accept for the audit: "Another AI agent checked every step of the paper and found no gap." For the reconstruction: "A further AI agent, which had seen only the statements, found a different proof of Theorem 1, of the bound $K_\varphi\le C_ME$ and, for harmonic functions, of Theorem 3." The sentence "The paper is unrefereed and has not been checked by a human" stays.
* **F8 (paper, cosmetic).** Abstract: "for a single disc the logarithm is necessary" is proved for harmonic functions (Proposition 4), so for flat metrics and $V=0$. The writer's correction A5 settles this. Section 1.3 names the older bound $\exp(C_M\sqrt E)$ of the project and the Provenance names $C_ME^{3/2}$; one sentence could name both.

## 10. The public sentence that I accept

> On every compact real-analytic Riemannian surface without boundary there is a constant $C_M$ (not computed) such that the total curvature $\int|k_g|$ of the nodal lines of every real Laplace eigenfunction with eigenvalue $E\ge1$ is at most $C_ME$. This answers the
> question in Remark (3) of Section 1.3 of Bourgain and Rudnick (Ann. Henri Poincaré 12 (2011)) in its strong form. The proof uses the theorem of Donnelly and Fefferman (1988) on the length of nodal lines. It was written by an AI and checked by a
> second AI; a third AI found another proof of the bound. No human expert has checked it, and it is not peer reviewed.

One may add "also in the sense of inscribed polygons", because of Lemma 14 of the claim and Lemma 18 of the paper, and "the order $E$ is attained on the flat torus". Not acceptable: "for smooth metrics" without the length term; "with an explicit constant"; "solved" without the last two sentences.

## 11. Verdict

**VALID WITH MINOR FIXES**, for the claim (version 5) and for the paper (tex file with the sha256 of Section 8.1). Open are F3, F4 and F7; F5, F6 and F8 are cosmetic. None of them is a gap.

* *Claim.* Theorem 1, Theorem 3, Proposition 13, Lemma 14 and the lower bound in 9.3 are proved. Theorem 2 is proved, given Theorem 1.2 of DF88.
* *Paper.* Theorem 1, Theorem 3, Propositions 4 and 5 and Lemmas 6 to 18 are proved. Theorem 2, both parts, is proved, given Theorem 1.2 of DF88.
* Theorem 2 answers the question on the sheet in its strong form.

What this verdict is worth: one AI referee, five passes through the claim and three through the paper, symbolic checks of the identities, numerical checks of the lemmas. In addition there is the second proof in `BLIND.md`, different in the two critical steps (Section 8.6). But all four texts come from the same kind of system, so they may share a blind spot.
The next useful step is a human reader. He or she should start with the short places on which everything rests: Lemma 9 with (3.5) and (3.6); (4.7) to (4.9); Lemma 13; Lemma 15. These are about four pages.
