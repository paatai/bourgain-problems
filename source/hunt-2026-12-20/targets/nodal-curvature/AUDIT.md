# AUDIT — P257 (nodal-curvature): total curvature of nodal lines on real-analytic surfaces

Hostile audit, 22 December 2026, 08:36 to 10:11 UTC. AI-generated (Grok Build), like the claim itself. No human specialist
has read the claim or this audit.
Audited text: `CONSTRUCTOR.md`, final version of 22 December 2026 (698 lines, md5 `9aa794db62a0f6d0187f488810185fd2`).
`BLIND.md` was opened only after my own check was finished and Sections 1 to 6 below were written. Changed in these sections
afterwards: Section 5 got a shorter proof with an example taken from `BLIND.md` (the result was there before), the last table of
Section 4 got one more row, items 6 and 39 were corrected in wording, and the credit in Section 6, items 1 and 2, was made more exact.
Scripts and outputs of this audit are in `audit/`, downloads in `audit/refs/`.

**Verdict: VALID WITH MINOR FIXES** (F1 to F6 in Section 8).

I read the proof of Theorems 1 and 2 (Sections 3 to 6 of the claim) line by line three times and found no error and no gap in it.
It rests on two quoted theorems of Donnelly and Fefferman (1988); I read their statements at the source, not their proofs.
`BLIND.md` contains a second complete proof of $K_\varphi\le C_ME^{3/2}$ from the same two theorems; I found no error in it either. The
fixes do not touch the proof. They concern the word "explicit", two side statements in Section 1 of the claim that are false as
written but harmless, missing credit, and a question that Section 8 of the claim leaves open and that has a negative answer.

The three most serious issues:

1. **Scope.** The bound is explicit in $E$ only. $C_M$, $C'_M$, $\varepsilon_M$ are not computed. The theorem answers the "more
   modest" form of Bourgain and Rudnick's question, not $K_\varphi\ll E$.
2. **The route to $K_\varphi\ll E$ proposed in Section 8 of the claim is closed.** The local bound $\int|k_0|\,ds\le CN$, about
   which the text says "We do not know whether it is true", is false. Harmonic polynomials with
   $\int|k_0|\,ds\ge cN\log N$, $N\to\infty$, exist (Section 5 below).
3. **Credit and definition.** Part (b) is Corollary 3.4 of Donnelly and Fefferman, J. Amer. Math. Soc. 3 (1990). The claim says
   that (b) is not new, but it names only a preprint of 2024. The local length bound (i) is known too; only the curvature bound is
   new. And the formula for the polygonal version is stated for the supremum (1.14) as well, where it is false on surfaces with
   positive curvature; the bound itself survives.

Abbreviations.

* **BR** = Bourgain, Rudnick, Ann. Henri Poincaré 12 (2011), arXiv:1012.3843 (TeX and PDF read).
* **CL** = Castrillón López, Fernández Mateos, Muñoz Masqué, "Total curvature of curves in Riemannian manifolds", Differential
  Geom. Appl. 28 (2010), the reference [CL] of BR (read in a text version of the author copy, eprints.ucm.es/21620).
* **DF88** = Donnelly, Fefferman, Invent. Math. 93 (1988) 161–183 (scan read at the cited pages).
* **DF90** = Donnelly, Fefferman, "Nodal sets for eigenfunctions of the Laplacian on surfaces", J. Amer. Math. Soc. 3 (1990) 333–353
  (introduction and Section 3 read in a text extraction with OCR errors).
* **NPS** = Nazarov, Polterovich, Sodin, Amer. J. Math. 127 (2005), arXiv:math/0402412.
* $Z=\{\varphi=0\}$, $S_\varphi=\sum_{p\in\mathrm{Sing}}(k_p-1)$, $H^1$ = length. $C$ is an absolute constant, $C_M$ depends on $(M,g)$.

---

## 1. Claim as stated

* **Theorem 1.** $(M,g)$ compact connected real-analytic Riemannian surface without boundary. There are $\varepsilon_M\in(0,1)$ and
  $C_M,C'_M$, depending only on $(M,g)$, such that for every real eigenfunction $\Delta\varphi+E\varphi=0$ with $E\ge1$
  $$\text{(a)}\quad K_\varphi=\int_{Z\setminus\mathrm{Sing}}|k_g|\,ds_g\le C_ME\int_MN(x)^2dA(x)\le C'_ME^{3/2},\qquad
  \text{(b)}\quad S_\varphi\le C_ME\int_MN\,dA\le C'_ME,$$
  where $r=\varepsilon_ME^{-1/2}$ and $N(x)=1+\log\big(\sup_{B(x,r)}|\varphi|/\sup_{B(x,r/8)}|\varphi|\big)$.
* **Relation (1).** Every version of the total curvature that also counts angles at the singular points satisfies
  $K_\varphi\le K^{poly}_\varphi\le K_\varphi+\pi S_\varphi$. So the bound $C'_ME^{3/2}$ holds for it too.
* **Theorem 2 (local).** Let $q$ be holomorphic in $\{\zeta\in\mathbb C^2:|\zeta|<10\}$, $|q|\le\varepsilon_0$, real on $\mathbb R^2$; let $f$ be real with
  $\Delta f+qf=0$ near the closed unit disc, $M_0=\max_{|z|\le1}|f|$, and $|f(z_1)|\ge e^{1-N}M_0$ for some $|z_1|\le1/4$, $N\ge1$. Put
  $\Gamma=\{|z|<1/2,\ f=0,\ \nabla f\ne0\}$. Then (i) $H^1(\Gamma)\le CN$, (ii) $\int_\Gamma|k_0|\,ds\le CN^2$,
  (iii) $\sum_{|p|<1/2,f(p)=0}(\mathrm{ord}_pf-1)\le CN$.
* **Quoted, not proved:** DF88 Theorem 4.2 (doubling, gives $N\le C_M\sqrt E$) and DF88 Theorem 1.2 (upper bound for the length
  of $Z$).
* **Not claimed:** $K_\varphi\ll E$. The text says so in bold in its status line and again in Section 8.

## 2. Does it answer the sheet's question

Sheet (`problems/p257-*/problem.tex`), quoting BR, Section 1.3, Remark (3): *"… it is not clear to us if there is an estimate
of the type (total curvature bd) for general real-analytic surfaces, or even, more modestly, any explicit bound
$K_\varphi<K(E)$ for the total curvature."* The sheet's question: *"$K_\varphi\ll E$, or any explicit bound $K(E)$."*

| | BR / sheet | Theorem 1 | Match |
|---|---|---|---|
| Surfaces | "general real-analytic surfaces" | every compact connected real-analytic Riemannian surface without boundary, orientable or not | yes |
| Functions | eigenfunctions with eigenvalue $E$ | every real eigenfunction, $E\ge1$ (only finitely many eigenvalues lie below 1) | yes |
| Quantity | total curvature of the nodal set, (1.13), (1.14), (1.15) | $\int_{Z\setminus\mathrm{Sing}}\lvert k_g\rvert ds_g$, and with angles by (1) | yes for (1.13), (1.15); for (1.14) after F2 |
| First form | $K_\varphi\ll E$ | not claimed | **not answered** |
| Second form | "even, more modestly, any explicit bound $K_\varphi<K(E)$" | $K(E)=C'_ME^{3/2}$ | **answered**, if "explicit" means explicit in $E$ |

**Does "explicit" ask for numerical constants?** I read it as "an explicit function of $E$, with a constant that may depend on
the surface", for two reasons. The first form, $K_\varphi\ll E$, has an unspecified constant, and the second form is called more
modest; a bound with an unspecified constant depending on $M$ must therefore be allowed. An earlier version of the remark that
is commented out in the TeX file says "an explicit bound $K_\varphi<k(E)$ for $M$ a compact real-analytic manifold". Under the
stricter reading (computable numbers) nothing is settled: $C_M$ is not computed, the constants in DF88 are not computed there,
and the constant of Lemma 3 as proved is astronomically large ($1/c_2$ is between $10^{367}$ and $10^{734}$). The present sheet
says of its older bound "effectively computable, not computed". I did not check whether this is true for the two quoted theorems,
and the new text should not say it without a check.

**Decision.** Theorem 1 answers the second form of the question, in the sense "explicit in $E$". It is stronger than the bound
$\exp(C_M\sqrt E)$ on the sheet. The first form stays open.

## 3. Step-by-step check

Numbers in brackets such as (11) are those of `CONSTRUCTOR.md`.

### Section 1 of the claim (what total curvature means)

1. **Regular part. OK.** BR define (1.13) for curves in $\mathbb R^3$ and refer to CL for Riemannian manifolds. CL, Theorem 3.4 and
   Corollary 3.5: for $C^2$ curves in any Riemannian manifold the limit over inscribed geodesic polygons is $\int\kappa\,ds$ with
   $\kappa=|\nabla_TT|$, which is $|k_g|$ on a surface. If $Z$ is followed as immersed circles that go straight through the singular
   points, no angle is added.
2. **Formula (1) for the version (1.15). OK.** CL, Corollary 3.6: for piecewise $C^2$ curves the limit is the integral plus the sum of
   the exterior angles. At a zero of order $k$ there are $2k$ arcs with angles $\pi/k$ between neighbours, so $k$ passages, each with
   exterior angle in $[0,\pi-\pi/k]$, in total at most $\pi(k-1)$. This holds for every way to write $Z$ as a union of closed curves.
   The arcs are analytic up to the singular point (implicit function theorem in polar coordinates), so there is no other contribution.
3. **"(1.14)/(1.15)". ERROR in a side statement, harmless.** The text says that also the supremum (1.14) equals the integral plus the
   angles. On a surface with positive curvature this is false, and CL say so (abstract, and the circle of colatitude on $S^2$ after
   their Theorem 4.5). Example: a nodal circle $x_3=x_j\ne0$ of a zonal harmonic has $\int|k_g|ds=2\pi|x_j|$, but small inscribed
   geodesic triangles have total curvature $2\pi-\text{area}$, so the supremum is at least $2\pi$.
   *How to close it:* either use only (1.15), or add the remark that for every inscribed geodesic polygon $P$ with minimising sides
   $K(P)\le C_M(K_\varphi+S_\varphi+H^1(Z))$. (Compare each side with its arc. If the arc is shorter than some $\delta_M$, take normal coordinates at one
   end point; the side becomes a segment, $|k|\,ds$ changes at most by a factor $C_M$ and an additive $C_M\,ds$, and Fenchel's theorem
   in the plane bounds the two angles between side and arc. At most $H^1(Z)/\delta_M$ arcs are longer, each costs at most $2\pi$.) Since
   $H^1(Z)\le C_M\sqrt E$, Theorem 1 holds for the supremum too, with another constant.
4. **"The right end is also what one gets from smooth perturbations". ERROR in a side statement, harmless.** This is right for the
   level lines $\{\varphi=\pm\eta\}$ but not for all perturbations. $\{\mathrm{Re}(z^3-3\varepsilon z)=0\}$, $\varepsilon>0$, is a line and a hyperbola with
   total curvature $4\pi/3$; the right end for $\mathrm{Re}\,z^3$ is $2\pi$. BR perturb inside the eigenspace. There Theorem 1 holds for each
   perturbed function with the same constants, so every limit obeys the bound.
5. **Extrinsic reading.** Not mentioned in the text. For a surface in $\mathbb R^3$ the curvature of a nodal line as a space curve is at most
   $|k_g|+|\mathrm{II}|$; this adds at most $C_MH^1(Z)\le C_M\sqrt E$. The bound is not affected.
6. **Non-orientable surfaces. OK.** Only $|k_g|$, lengths, areas and local charts are used ($*du$ in 3.1 is local). DF88 and NPS do not
   mention orientability. If in doubt, pass to the orientable double cover: $\varphi$ lifts to an eigenfunction with the same $E$, small balls
   are isometric to their lifts, lengths double. So both quoted theorems for the cover give them for $M$.

### Section 3 of the claim (charts and scaling)

7. **3.1, analytic isothermal charts with uniform bounds. OK.** Cauchy–Kovalevskaya applies because no curve is characteristic. The
   power series of $\rho_a$ agree on overlaps: the intersection of two complex balls with real centres is convex and contains the
   real parts of its points. Compactness gives $C_0,\delta_0$ in (3).
8. **3.2, hypothesis (H) after scaling. OK.** $|q|\le t^2E\,C_0\le0.49\,\varepsilon_M^2C_0^2$, and $\hat x+t\zeta$ is within $10t<\delta_0$ of the real disc for
   $|\zeta|<10$. $\varepsilon_M$ depends on $C_0,\delta_0,\varepsilon_0$ and a bound for $\nabla\log\rho_a$, so on $(M,g)$ only.
9. **3.3 and 3.4, metric balls. OK.** $0.7e^{0.01}=0.7071<1$, $e^{0.01}/5.6=0.18037<1/4$, $e^{0.01}/2.8=0.36073<1/2$. So (6) holds, and (7)
   follows with the same radii $r$ and $r/8$ as in the definition of $N$.

### Section 4 of the claim (Theorem 2)

10. **4.1, null coordinates. OK.** $|\zeta|^2=(|w|^2+|w'|^2)/2$, $\Delta=4\partial_w\partial_{w'}$, inclusion (8), $4(Ku)_{ww'}=-Qu$. The reality condition:
    $Q^\#=Q$ gives $(Ku)^\#=K(u^\#)$, and $u=u^\#$ means that $u$ is real on $w'=\bar w$.
11. **Lemma 1, step 1. OK.** $\int_0^1\!\int_0^1(1-\max(s,s'))^{-1/2}ds\,ds'=8/3$, so $|||K|||\le2\varepsilon_0/3$; $|||u_0|||\le3\|g\|$, $|||u_g|||\le6\|g\|$,
    $\sup|Ku_g|\le4\varepsilon_0\|g\|$. $u_g^\#=u_g$ by uniqueness. $k_g$ is continuous on the closed disc by dominated convergence.
12. **Lemma 1, step 2, all boundary values occur. OK.** $L_0$ maps $X$ one-to-one onto real $L^2(\mathbb T)$ and $\|L_0g\|\ge\|g\|$. The
    perturbation has norm at most $4\varepsilon_0\le0.04$. So $L$ is invertible and $\|g\|\le2M_0$. Real linearity is enough.
13. **Lemma 1, step 3, uniqueness. OK.** $d\in L^2(D_1)$ and $d\to0$ in $L^2$ on circles. The Green potential $W$ of $qd$ tends to 0 at the
    boundary. $d-W$ is harmonic, its circle means increase and tend to 0. Schur's test with $\int G\,dA=(1-|z|^2)/4$ gives
    $\|d\|_2\le\frac{\varepsilon_0}4\|d\|_2$.
14. **(9) and the gradient bound. OK.** $12\sqrt{32}=67.9<68$. The complex discs of radius $1/64$ around points of $D_{15/16}$ stay in
    $|x|+|y|\le15/16+\sqrt2/64<31/32$.
15. **Lemma 2. OK.** $|K^j1|\le\varepsilon_0^j/(j!)^2$ on $P_2$, $|a|\le5\varepsilon_0$, derivatives by Cauchy's estimates.
16. **Equation (11), with signs. OK.** $\partial_{\bar z}v=\tfrac12\Delta\psi=-\nabla\log f_0\cdot\nabla\psi=-2\,\mathrm{Re}(\bar av)=-(\bar av+a\bar v)$. Checked numerically for
    non-constant $q$: residual at most $10^{-16}$; with the opposite sign up to $0.5$.
17. **Lemma 3. OK.** $h=u-\sum g(\cdot,a_j)$ is harmonic with boundary values $u\ge0$. Claim 1: $g\ge\log2$ on $|b-t|\le\eta/2$ by comparison with
    a disc, then a Harnack chain of at most $12/\eta+1$ steps in discs that do not contain the pole. Claim 2: both functions vanish on
    $\partial S'$ and are harmonic off the set where they are compared, so the maximum principle applies. (a) and (b) follow from (12).
    The constant is absolute, because $|I|\le2$ and $\eta>1/128$.
18. **4.4 and Lemma 4. OK.** The arguments $b+\tau(\cos\theta,\sin\theta)$, $\tau\in S$, have $|x|+|y|\le31/32$, so $|G|\le1$. $A(z_1)\le\log68+N-1\le5N$.
    The segment from $z_1$ has length at most $19/16$.
19. **Lemma 5, rays from every point of the closed $D_{3/4}$. OK**, also when $z$ is a nodal point or a zero of $v$: the reference points
    $z+t_0e^{i\theta}$ have $t_0\in[1/16,3/16]$ and are averaged, so $f(z)=0$ does no harm. $3/16\le l(\theta)\le27/16$; the factor is
    $8\cdot16=128$. Directions in which $f$ vanishes on the whole segment form a null set by Lemma 4.
20. **Lemma 6, length in small discs with factor $N\rho$. OK.** Crofton constant $1/4$ for $\theta\in[0,2\pi]$; $3/4+(1/64+1/256)^{1/2}=0.8898<15/16$;
    $dt\le16\,\tau\,d\tau$. The factor $\rho$ comes from $|s|<\rho$ only. This proves (i). It uses that singular zeros are isolated,
    which rests on Lemmas 7 and 8 and not on Lemma 6, so there is no circle.
21. **Lemma 7, similarity principle. OK.** $h$ is defined as 0 where $v=0$; there both sides of $\partial_{\bar z}v=hv$ vanish. $|h|\le2|a|\le1$
    everywhere, whatever the zeros of $v$ are. $|s|\le2\cdot15/16<2$. $s$ is continuous with $\partial_{\bar z}s=h$ in the sense of distributions
    and lies in $W^{1,2}_{loc}$; $v$ is $C^1$; so $\partial_{\bar z}(e^{-s}v)=0$ and Weyl's lemma applies (the second proof with Radó's theorem
    is also correct). (c) $|\psi(z_1)|\ge e^{1-N}M_0/2$, $|z_0-z_1|\le3/4$, $(4/3)(e/2)=1.81\ge1$, and the segment lies in $D_{1/2}$. (d) The
    leading part of $\psi$ is harmonic, so $v=kc(z-p)^{k-1}+O(|z-p|^k)$ and $F$ vanishes exactly to order $k-1$.
22. **Lemma 8. OK.** Zeros are counted in the closed $D_{3/4}$ and in $D_{7/8}$; $F$ is bounded on $D_{15/16}$. (15) is an identity for the
    Blaschke factorisation. $|R_1^2-\bar b_jz|\ge14/64$ for $|z|\le5/8$; the bracket for $j>m$ equals
    $(R_1^2-|b_j|^2)/((z-b_j)(R_1^2-\bar b_jz))$, so (16) controls the sum. $|G'/G|=|\nabla U|$ with $U\ge0$ harmonic, and $U\le CU(z_2)$ on
    $D_{3/4}$ by Harnack. So $|R|\le CN$ on $D_{5/8}$.
23. **4.9, part (iii) and the shape at singular points. OK.**
24. **(17), (18). OK.** $|k_0|ds=|d\arg v|$, since the unit normal is $\bar v/|v|$. No $b_j$ lies on $\Gamma$. The middle term is
    $\sum_j\int_0^{2\pi}\#(\Gamma\cap\text{ray from }b_j)\,d\theta\le m\cdot CN$ by the area formula and Lemma 5, which is available because $|b_j|\le3/4$.
25. **Lemma 9. OK.** $D(y,d_y)\subset D_{5/8}$ contains no zero of $F$; $|F'/F|\le CN/d_y$ on $D(y,d_y/2)$. $h$ is smooth near $y$, so the principal
    value formula for $\partial_zs(y)$ holds. With $\delta=d_y/(2N)\le d_y/2$ the inner part is at most $C(\delta^{1/2}+N\delta/d_y)\le C$, the outer part is
    $2\log(2/\delta)$. The integral of $\log(1/d_y)$ over $\Gamma$ needs $H^1\{\min_j|y-b_j|<\rho\}\le\min(CN,CN^2\rho)$, which is Lemma 6 at the points
    $b_j$, and is split at $\rho=1/N$. Result $CN(1+\log N)$.
26. **Degenerate cases. OK.** If $f$ has no zero in $D_{1/2}$, then $\Gamma$ is empty and there is nothing to prove; $z_0$ is used only from 4.7
    on. If $m=0$, then $d_y=1/8$ and the middle term of (18) is absent. If $N$ is close to 1, all bounds are of the form $CN$ or $CN^2$
    with $N\ge1$ and nothing degenerates.

### Section 5 of the claim (geodesic curvature)

27. **(20), conformal change with its sign. OK.** From $\nabla_XY=D_XY+X(\sigma)Y+Y(\sigma)X-\langle X,Y\rangle\nabla\sigma$ the normal part of $\nabla_TT$ is
    $k_0-\partial_\nu\sigma$, and $k_g=e^{-\sigma}(k_0-\partial_\nu\sigma)$. Checked on the Poincaré disc (exact) and on spherical harmonics, where the opposite
    sign gives wrong values (Section 4). The inequality used, $|k_g|ds_g\le(|k_0|+|\nabla\sigma|)ds$, does not depend on the sign.
    $|\nabla\sigma|\le C_Mt\le1$.
28. **(21), (22). OK.** $B(x,r/4)\subset\iota(D_{1/2})$ by step 9. $CN^2+CN\le CN^2$ since $N\ge1$.

### Section 6 of the claim (summation, global inputs)

29. **Continuity of $N$, Lemma 10. OK.** Tonelli and $\mathrm{Area}(B(y,r/4))\ge c_Mr^2$; $r^{-2}=\varepsilon_M^{-2}E$.
30. **First input, (24). OK.** DF88, Theorem 4.2 (ii), p. 174, read: for $\delta<a_6h$, $\max_{B(x,\delta)}|F|\ge e^{-C_9\sqrt\lambda-C_{10}}\max_{B(x,2\delta)}|F|$, for metric
    balls (p. 173), with constants that depend on bounds for the curvature and the diameter. There is no lower limit for $\delta$. Applied
    with $\delta=r/2,r/4,r/8$ it gives exactly the ratio $r:r/8$ of the definition of $N$. NPS Theorem 4.1 is a second source, also read.
31. **Lemma 11. OK.** $Q$ is real on $\mathbb T$ because $\prod_j\sin((\theta-\theta_j)/2)$ has $2p$ factors. $\Psi_1$ is holomorphic with
    $\mathrm{Re}\,\Psi_1=Q\,\mathrm{Re}\,\Phi\ge0$ on $\mathbb T$, $\Psi_1(0)=d_0$. The rest is Carathéodory's inequality and Cauchy's estimates. Not violated in
    4000 random cases.
32. **Lemma 12. OK.** $\partial_{\bar z}\omega=if_0^2\partial_{\bar z}\psi$, and then $\partial_{\bar z}\tilde f=\bar a\,\overline{\tilde f}$. The added term in $S$ is holomorphic in the disc
    and makes $S$ real on $\mathbb T$, so $\mathrm{Re}\,\Phi=e^{-S}f$ there. $2p\le n$. The step from $\tilde f$ back to $f$ uses Lemma 1 on discs of radius
    $\rho/2$, where (H) still holds.
33. **Proposition 3, change of radii. OK.** This step is proved, not only quoted: $B(x,r)\subset\kappa_a^{-1}(D(\hat x,\tau/2))$ and
    $\kappa_a^{-1}(D(\hat x,\tau\rho))\subset B(x,r/8)$ with $\tau=2C_0^{1/2}r$, $\rho=1/(16C_0)$, because $\tau\rho=C_0^{-1/2}r/8$. The circle formula
    $\int\#(Z'\cap\{|y-x|=\tau\})dx=4\tau H^1(Z')$ is right (Monte Carlo: 1.197 for the exact value 1.2). The proof does not depend on
    Roy-Fortin's paper. His Theorem 1 is quoted correctly, and the two slips noted there are real and harmless.
34. **Second input. OK.** DF88, Theorem 1.2, p. 161, read: real-analytic manifold and metric, $H^{n-1}\le c_2\sqrt\lambda$. For bounded $E$ the text gives
    a separate argument, which is right.
35. **6.4. OK.** $\int N^2\le\sup N\cdot\int N\le C_M\sqrt E$. All conditions on $\varepsilon_M$ are upper bounds that depend on $(M,g)$ only.
36. **Remark at the end of Section 6 (second proof of (b)). OK.** $\chi(M)=\sum_j\chi(\Omega_j)-S_\varphi$ for the nodal domains $\Omega_j$, $\chi(\Omega_j)\le1$,
    then Courant and Weyl.
37. **Is analyticity needed?** The proof uses it twice: in Lemma 1, on which every count on a single ray or line depends (Lemmas 3, 5, 6),
    and in the upper bound for $H^1(Z)$. The inequality $\int N\,dA\le C_M(1+E^{-1/2}H^1(Z))$ holds on $C^\infty$ surfaces too (Roy-Fortin). In
    the refereed literature the best upper bound for $H^1(Z)$ on $C^\infty$ surfaces is $CE^{3/4-\beta}$ (Logunov–Malinnikova 2018); an AI preprint
    of September 2026 claims $C\sqrt E$ (Section 6). Without any length bound one still gets $K_\varphi\le C_ME^2$, as the text says.
    $C^\infty$ surfaces are not covered in any case, because of Lemma 1.

### Sections 7 and 8 of the claim

38. **Exact values in Section 7. OK.** I derived the Kac–Rice mean $\sqrt{2E(E-2)}$ again, and it agrees with my own sampling. The
    polygonal value $2\pi E$ of $\sin nx+\sin ny$ and the zonal value $2\pi\sum|x_j|$ are right.
39. **Last sentence of Section 7 and third item of "Not settled" in Section 8. To be corrected**, see Section 5 below (F5).

## 4. Computations

All runs on one core. "Rerun" means a copy of the constructor's script in `audit/rerun/`.

**Rerun.** `localtest.py`, `torus.py`, `sphere.py`, `kacrice.py`: all four outputs are identical to the recorded ones, apart from the
running times. The tables in Section 7 of the claim agree with the outputs.

**Independent checks** (own code, other methods).

| Check | Result | File |
|---|---|---|
| Section 4 for real solutions with non-constant analytic $q$ ($\varepsilon=0.01$ and $1$), 8 cases | (11) holds to $10^{-16}$; $F=e^{-s}v$ is holomorphic (negative Fourier modes $\le5\cdot10^{-7}$; for $v$ up to $2\cdot10^{-2}$); $\lvert s\rvert\le0.11$; extension bound: constant $0.12$ instead of 12; $m/N\le1.2$, $\sup\lvert R\rvert/N\le1.3$, $\int\lvert\nabla s\rvert/N\le0.04$ | `check_local_identities*` |
| Constants and Lemmas 3, 8, 11, 12, circle formula, (20) on the Poincaré disc | all confirmed | `check_lemmas*` |
| Round sphere in conformal coordinates through (20) | zonal $l=8,16$: 30.988, 62.926 (exact); $\mathrm{Re}(x+iy)^l$: 0; random means $15.3\pm0.2$, $58.1\pm0.9$, $156.6\pm1.7$, $388\pm4$ for $l=3,6,10,16$ against $15.49$, $57.97$, $154.14$, $383.25$; with the wrong sign in (20): 26.9, 74.8, 178.3, 413.6 | `check_global*` |
| Flat torus, random, $E=5,25,65,325$ | mean $K/E$ between 4.2 and 4.6, maximum 5.4 | `check_global*` |
| Torus with metric $\rho\,\lvert dx\rvert^2$, $\rho=1+0.35\cos x+0.25\sin(x+2y)+0.2\cos(3y-x)$ (no symmetry), all 377 eigenvalues up to 120 | $K/E\le5.6$, mean 3.6 to 4.1; $K/E^{3/2}$ falls from 3.6 to 0.47 | `check_generic_surface*` |

The last line is the only test on a surface where $K_\varphi\ll E$ is not known. It is consistent with $K_\varphi\ll E$ and says nothing about
exceptional eigenfunctions with large $E$.

**Is $E^{3/2}$ consistent with examples?** Yes; I found no example near it.

| Example | $K_\varphi$ | $\int N^2dA$ |
|---|---|---|
| flat torus, $\sin nx$; $\sin nx+\sin ny$ | $0$; $0$ for the regular part and $2\pi E$ with the angles | bounded |
| any eigenfunction on $\mathbb R^2/\mathbb Z^2$ | $\le8\pi E$ in BR's normalisation (Section 6, item 4) | |
| zonal harmonic | $2\pi\sum\lvert x_j\rvert\sim4l$, order $\sqrt E$ | bounded |
| sectoral harmonic $\mathrm{Re}(x+iy)^l$ | $0$, with $S_\varphi=2(l-1)$ | of order $\log l$ |
| surface of revolution, $u(s)\cos(m\theta+c)$ | meridians and parallels, $2\pi\sum\lvert a'(s_j)\rvert\le C_M\sqrt E$ ($a$ = radius) | |
| random spherical harmonics | mean $\sqrt{2E(E-2)}$ | bounded in the samples |

**Attempts to break $\int|k_0|\,ds\le CN^2$** ($q=0$, $f=\mathrm{Re}\,P$; line crossings with the exact curvature, checked with closed
forms and with the constructor's code).

| Family | largest $K/N^2$ | largest $K/N$ |
|---|---|---|
| $z^n+c^n$ and powers with small lower-order terms, $n\le80$ | 0.31 | 3.8 |
| Chebyshev polynomials $T_n(az)$, shifted and rotated, $n\le64$ | 0.31 | 3.1 |
| sums of 3, 5, 6 exponentials, $L\le80$ | 0.15 | 2.0 |
| search over polynomials of degree 2 to 11 | 0.79 (degree 3 and 5, $N=2.2$ and $3.3$) | 3.2 |
| lattice of zeros times $e^{-inz}$ (`audit/lattice_lower_bound.md`), $N\le679$ | 0.03 | 2.5, grows like $\log N$ |
| nested clusters of zeros (Section 5), $N\le178$ | 0.26 | 6.3, grows like $\log N$ |

The bound $CN^2$ was not broken. $C$ is at least about $0.79$, so the value $0.31$ in Section 7 of the claim is not a bound for all
functions. A cubic polynomial with rounded coefficients and $K/N^2=0.710$, computed by three methods, is in
`audit/explicit_example_out.txt`. For large $N$ all examples have $K/N^2\to0$; I know no example with $K\ge cN^{1+c}$.

## 5. The local bound cannot be improved to $CN$

Section 8 of the claim: *"If int |k| ds <= C N were true in Theorem 2 (ii), Lemma 10 and Proposition 3 would give K_phi <= C_M E
at once. We do not know whether it is true."* It is not true. The following remark is by the referee (AI-generated, checked
numerically, not read by a specialist). It does not affect the claim.

I first proved it with another example (zeros on a lattice, times $e^{-inz}$), before I opened `BLIND.md`; that proof is in
`audit/lattice_lower_bound.md`. The proof below is shorter. Its example is the one used in `BLIND.md`, Section 5, for a numerical test.

**Remark.** There are $c>0$ and harmonic polynomials $f$ (so $q=0$) with exponents $N\to\infty$ in Theorem 2 and
$\int_\Gamma|k_0|\,ds\ge cN\log N$.

*Proof.* Let $0<\delta\le1/12$, $B_0=\{0\}$, $B_{j+1}=(\delta B_j-1)\cup(\delta B_j+1)$. So $B_j$ has $2^j$ points, all with $|b|\le(1-\delta)^{-1}\le12/11$. For
$n=2^k$ put $P(z)=\prod_{b\in B_k}(z-b/32)$, $L=P'/P$, $f_\beta=\mathrm{Re}(e^{i\beta}P)$.

1. On $\{f_\beta=0\}$ the argument of $P$ is constant, so the unit tangent is $\pm\bar L/|L|$ and $|k_0|=|\mathrm{Im}(L'\bar L^2)|/|L|^3$. As
   $|\nabla\arg P|=|L|$, the coarea formula gives
   $$\frac1\pi\int_0^\pi\Big(\int_{\Gamma(f_\beta)}|k_0|\,ds\Big)d\beta=\frac1\pi\int_{D_{1/2}}\frac{|\mathrm{Im}(L'\bar L^2)|}{|L|^2}\,dA.$$
   The integral on the right does not change under dilations.
2. Let $1\le j\le k$. $B_k$ consists of $2^{k-j}$ copies $c+\delta^{k-j}B_j$ of $B_j$. Near one copy write $32z=c+\delta^{k-j}w$, with $w$ in
   $Q=\{\frac12\le|w|\le3,\ |w-1|\ge\frac14,\ |w+1|\ge\frac14\}$. The points of the copy form two groups of $2^{j-1}$ points close to $w=\pm1$. The
   other points form groups of $2^{j+i-1}$ points, $i=1,\dots,k-j$, at distance at least $1.5\,\delta^{-i}$ from $w$. So in the coordinate $w$
   $$L=2^{j-1}\big(L_0(w)+O(\delta)\big),\quad L'=2^{j-1}\big(L_0'(w)+O(\delta)\big),\quad L_0=\frac1{w-1}+\frac1{w+1}=\frac{2w}{w^2-1},$$
   uniformly in $j$, $k$ and the copy. Since $|\mathrm{Im}(L_0'\bar L_0^2)|/|L_0|^2=2|\mathrm{Im}\,w^2|\,/\,(|w|^2|w^2-1|^2)$, the integrand on $Q$ is
   $2^{j-1}$ times this function, up to $2^{j-1}O(\delta)$. Let $\kappa>0$ be the integral of this function over $Q$. Fix $\delta$ so small that every
   copy contributes at least $2^{j-1}\kappa/2$.
3. The sets that belong to different copies or different $j$ are disjoint up to null sets (because $3\delta\le\frac14$) and lie in $|z|<1/2$. For
   each $j$ the $2^{k-j}$ copies give at least $n\kappa/4$, all $j\le k$ together $\frac\kappa4n\log_2n$. So for some $\beta$,
   $\int_{\Gamma(f_\beta)}|k_0|\,ds\ge\frac\kappa{4\pi}n\log_2n$.
4. All zeros of $P$ lie in $|z|<1/16$. On $|z|=1/4$ the argument of $e^{i\beta}P$ increases by $2\pi n$, so $e^{i\beta}P$ is real at some point there, and
   $\max_{|z|\le1/4}|f_\beta|\ge(3/16)^n$. Also $M_0\le(17/16)^n$. So $N\le1+n\log\frac{17}3$. In the same way $M_0\ge(15/16)^n$ and
   $\max_{|z|\le1/4}|f_\beta|\le(5/16)^n$, so $N\ge1+n\log3\to\infty$. $\square$

For small $\delta$ the mean of $\int|k_0|\,ds$ is close to $\frac\pi2n\log_2n$: the function in step 2 has the integral $\pi^2$ over the whole plane
(divided by $\pi$, this is the total curvature $\pi$ of the hyperbolas $\mathrm{Re}(e^{i\beta}(w^2-1))=0$), so each copy gives about $2^{j-1}\pi$.

Numerical values for $\delta=1/12$ ($K$ = mean over $\beta$ of $\int_\Gamma|k_0|\,ds$ by the formula in step 1; $N$ for $\beta=0.3$):

| $n$ | 2 | 4 | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|---|---|
| $N$ | 3.76 | 6.52 | 12.0 | 23.1 | 45.1 | 89.3 | 177.5 |
| $K$ | 3.14 | 11.0 | 31.6 | 82.3 | 203 | 481 | 1115 |
| $K/N$ | 0.84 | 1.69 | 2.63 | 3.57 | 4.49 | 5.39 | 6.28 |
| $K/(N\log N)$ | 0.63 | 0.90 | 1.06 | 1.14 | 1.18 | 1.20 | 1.21 |

Following the curves numerically (six values of $\beta$) gives the means 3.14, 11.0, 31.6 for $n=2,4,8$. `BLIND.md` reports 2.87, 10.7, 31.1,
83.1, 208 for $n\le32$, computed from contour lines for one function each. The estimates in step 2 were tested for $k\le7$ and
$\delta=1/12,\dots,1/96$ (`audit/check_cluster_proof_out.txt`).

Consequences. (1) In the scheme "(21), Lemma 10, Proposition 3" the best conceivable local function is $L(N)=CN\log(N+1)$, which would
give $K_\varphi\le C_ME\log(E+1)$ and not $K_\varphi\ll E$. (2) This does not disprove $K_\varphi\ll E$ for eigenfunctions. (3) "$K/N$ stays below 4.3" in
Section 7 of the claim is a statement about the families listed there; in general $K/N$ is unbounded. (4) The best local function lies
between $cN\log N$ and $CN^2$. I do not know it.

## 6. Literature check

**Novelty of the curvature bound.** I found no earlier bound for $K_\varphi$ on general real-analytic surfaces. Searches (22 December 2026):
arXiv metadata of all years (the only record with "nodal" and "total curvature" is BR; also "geodesic curvature", "tangent directions",
"curvature measure"); works that cite BR (OpenAlex 30, Semantic Scholar 37 records, titles screened); web searches; the list of contents
of the public AI collection openai/math. This is not a proof of novelty.

What is known:

1. **Part (b), $S_\varphi\le C_ME$, is DF90, Corollary 3.4:** if $F$ vanishes at the singular points $p_\nu$ to order $n_\nu+1$, then
   $\sum n_\nu\le c_{13}\lambda$. This holds on every compact surface with smooth metric. It follows there from a stronger local statement
   (Theorem 1.1: $\sum n_\nu\le a_2\lambda^{1/2}$ in balls of radius $a_1\lambda^{-1/4}$). DF90 also mention the proof with Courant's theorem and
   Gauss–Bonnet, which is the remark at the end of Section 6 of the claim, and that the order is sharp. A second proof: R.-T. Dong,
   J. Differential Geom. 36 (1992) 493–506, Theorem 3.3: $\Delta\log q\ge-\lambda+2\min(K,0)+4\pi\sum(k_i-1)\delta_{p_i}$ with
   $q=|\nabla u|^2+\lambda u^2/2$; integrating, $S_\varphi\le\frac1{4\pi}(\lambda\,\mathrm{vol}(M)-2\int\min(K,0))$. The claim says that (b) is not new, but
   cites only the preprint Hofmann–Täufer arXiv:2409.11800 for it. (I could not open the PDF of Dong's paper. I read a text extraction
   with OCR errors and compared it with Section 13.7.4 of Zelditch's book.)
2. **The local length bound (i) is known** on discs of radius about $E^{-1/2}$: formula (4) in Section 3 of the survey of Logunov and
   Malinnikova, arXiv:1908.01639, with references to DF90, NPS and Roy-Fortin. For (iii) I found the statement for balls of radius about
   $\lambda^{-1/4}$ (DF90, Proposition 3.2); for the smaller discs it follows from Dong's inequality by Jensen's formula. New is (ii).
3. **The inputs.** DF88, NPS, Roy-Fortin (arXiv:1408.7101) are quoted correctly. So are Zelditch's book, page 307 and Remark 13.2,
   Eswarathasan–Wigman arXiv:1910.10784, Section 2.2.1, Steinerberger arXiv:1307.2069 and Jin Sun arXiv:2304.09022.
4. **Flat torus, explicit constant.** Z. Rudnick, I. Wigman, J. Spectr. Theory 10 (2020) 927–953, arXiv:1802.09603, Theorem 1.2: on
   $\mathbb R^2/\mathbb Z^2$ at most $8n$ nodal points have a given normal direction $\pm\zeta$ (eigenvalue $4\pi^2n$, all but countably many $\zeta$).
   Integration over $\zeta$ gives $K_\varphi\le8\pi E$ in BR's normalisation. The integration step is mine.
5. **The question was asked again** by N. V. Dang and G. Rivière, J. Eur. Math. Soc. 20 (2018) 3017–3071, arXiv:1509.00228: "Can one obtain at
   least some upper bounds on the conormal cycle of a deterministic nodal set?" In dimension 2 the mass of the conormal cycle is comparable
   to length plus total curvature, so Theorem 1 gives such a bound on analytic surfaces. This supports novelty up to 2018.
6. **Smooth surfaces, length.** OpenAI, "Sharp nodal length on smooth surfaces", 23 September 2026 (openai/math, family 350; AI-generated, not
   refereed), claims $H^1(Z)\le C\sqrt\lambda$ on every closed $C^\infty$ surface, by a bound for the mean growth exponent. I read the text and the
   formal statement `NodalLength.lean`, not the formal proof. It contains nothing on curvature. The claim mentions it without a name. It is
   not needed here.
7. **Not relevant:** Wu–Xiao, arXiv:2610.23836 (October 2026), a counterexample to another question connected with BR (fixed curves in infinitely
   many nodal sets); no statement on total curvature. Kac–Rice results for random functions.

## 7. Comparison with BLIND.md

Read in full after my own check (37947 bytes, md5 `70f8312664adef5df4f1d36f6878eeff`). It is AI-generated too, according to the claim by
another worker who started from the bare statement. The files do not allow me to verify this independence. Its verdict is
RECONSTRUCTED. It proves $K_\varphi\le C(M,g)E^{3/2}$ for the regular part of $Z$.

**Is `BLIND.md` correct?** Yes. I checked its Sections 1 to 3 line by line as well and found no error and no gap: the one-variable lemma
with the constant 14; the extension for continuous boundary values; the positive solution; counts on lines; the similarity principle;
zeros of $F$ and the bound for $\nabla s$; the local curvature bound; the bound of $N$ by the nodal length; charts, scaling, doubling (used a fixed
number $J$ of times), averaging. One line is missing in its Step 1, without harm: the local holomorphic extensions of $\psi_i$ agree where
they overlap (the argument is in 3.1 of the claim). Some constants are checked in `audit/check_blind_out.txt`.

| | `CONSTRUCTOR.md` | `BLIND.md` |
|---|---|---|
| Result | regular part, $S_\varphi$, all versions with angles | regular part only |
| Exponent | $1+\log$ of the ratio for metric balls of radii $r$ and $r/8$ | $\log$ of the ratio for coordinate discs of radii $40r$ and $r$, used as $1+N$ |
| Intermediate bound | $C_ME\int N^2dA$ | $CE\sum_i\int(1+N_i)^2dA+C\sqrt E$, sum over the charts |
| Plan | scaling, positive solution, similarity principle for the gradient, zeros of $F$, counts on lines, average over the centres | the same |
| Extension to complex points | $L^2$ boundary values, weight $(1-m)^{-1/2}$ | continuous boundary values, logarithmic weight, numerical constants |
| One-variable lemma | Green function of a thin neighbourhood of an interval, very large constant (Section 2 above) | discs only, constant 14 |
| $\nabla s$ on $\Gamma$ | principal value, distance to the nearest zero of $F$, result $CN(1+\log N)$ | difference quotients, sum of logarithms over all zeros, result $CN^2$ |
| $\int N\,dA\le C_M$ | Lemmas 11, 12, Proposition 3 | Lemma 7, Proposition 8; the claim took its proof from here |
| Quoted theorems | DF88, 4.2 (ii) and 1.2 | the same |
| Local bound $CN$? | "We do not know whether it is true" | numerics against it, and the guess $C(1+N)\log(2+N)$ |

**What the agreement is worth.** For the local bound (ii), the scaling and the summation there are now two separate write-ups, and each
can be checked without the other. The main idea is the same and both come from AI workers of this project, so this is weaker evidence than
two different proofs would be. For $\int N\,dA\le C_M$ there is only one proof in the two texts; the second source is Roy-Fortin's
theorem. `BLIND.md` does not treat relation (1), part (b) and part (iii); for these the only check is this audit, and (b) is known anyway.
Section 9 of the claim describes the relation between the two texts correctly.

**One disagreement.** `BLIND.md` (Sections 4 and 5) already had numerical evidence that the local bound $CN$ fails:
$K/n$ grows from 1.4 to 6.5 for nested clusters with $n=2,\dots,32$ zeros. `CONSTRUCTOR.md` was rearranged after `BLIND.md` was finished, but
does not mention this and presents the bound $CN$ as open. Section 5 above settles it.

If numerical constants are ever wanted, the local part of `BLIND.md` is the better starting point.

## 8. Verdict

**VALID WITH MINOR FIXES.** Theorems 1 and 2 are proved, given Theorems 1.2 and 4.2 (ii) of DF88.

None of the fixes touches the proof.

* **F1 (explicit).** Status line, Theorem 1 and Section 8: say "explicit in $E$; $\varepsilon_M$, $C_M$, $C'_M$ are not computed". Do not say that they are
  effectively computable without checking the two quoted theorems for this.
* **F2 (definition).** Section 1, "(1.14)/(1.15)": the formula "integral plus exterior angles" holds for (1.15), not for the supremum
  (1.14) if the curvature of $M$ is positive somewhere. Use (1.15) only, or add the remark in item 3. Add one sentence on the extrinsic
  reading for surfaces in $\mathbb R^3$ (item 5).
* **F3 (perturbations).** Section 1, "The right end is also what one gets from smooth perturbations": true for the level lines
  $\{\varphi=\pm\eta\}$, not for all perturbations (item 4).
* **F4 (credit).** Credit (b) to DF90, Corollary 3.4 (second proof: Dong, Theorem 3.3), and the local length bound (i) to DF90, NPS and
  Roy-Fortin. Add Rudnick–Wigman, Theorem 1.2, for the torus; Dang–Rivière for the later question; author, title and date of the AI
  preprint on the length on smooth surfaces. Say that only (ii) and (a) are new.
* **F5 (local bound).** Section 7, last sentence, and Section 8, third item of "Not settled": the local bound $CN$ is false, $K/N$ is
  unbounded, and the constant in (ii) is at least about 0.79. Mention the numerics of `BLIND.md`.
* **F6 (sheet).** In "Our progress" replace the bound $\exp(C_M\sqrt E)$ and the description of its proof by the text in Section 9. The last
  sentence there, "The estimate $K_\varphi\ll E$, or any polynomial bound, remains open on general surfaces", is no longer right; only
  $K_\varphi\ll E$ remains open. The results after "Also:" do not depend on the old bound for general surfaces as far as the sheet shows; I did
  not check them. The 32-page note proves the older bound and should be marked as superseded in this point. In "Previous results",
  Zelditch's survey arXiv:1808.03342 is listed as not checked. The claim reports a search in its TeX file: total curvature occurs only in a
  commented-out line.

**Not checked:** the proofs of the two theorems of DF88 (only statements, definitions and hypotheses); DF90 and Dong's paper in the original
(text extractions only); the proof in the AI preprint on smooth surfaces; the older results on the sheet. The folder
`targets/nodal-curvature-log/` was not opened, as instructed.

## 9. Suggested sheet text

Label: as now, "verified (passed hostile audit and blind reconstruction)". The blind reconstruction covers the bound for the regular
part, not the polygonal version.

> On every compact connected real-analytic Riemannian surface $(M,g)$ without boundary, every real eigenfunction
> $\Delta\varphi+E\varphi=0$, $E\ge1$, satisfies
> $$K_\varphi\le C_M\,E\int_MN^2\,dA\le C'_M\,E^{3/2},\qquad N(x)=1+\log\frac{\sup_{B(x,r)}|\varphi|}{\sup_{B(x,r/8)}|\varphi|},\quad r=\varepsilon_ME^{-1/2},$$
> where $\varepsilon_M,C_M,C'_M$ depend only on $(M,g)$ and are not computed; the bound $C'_ME^{3/2}$ also holds for Bourgain and Rudnick's
> polygonal version. This answers the weaker form of their question, a bound $K_\varphi<K(E)$ that is explicit in $E$, and replaces our earlier
> bound $\exp(C_M\sqrt E)$. The proof bounds the total curvature of the nodal lines in a disc of radius about $E^{-1/2}$ by $CN^2$ (division by a
> positive solution, the similarity principle for the gradient, a count of zeros on lines by Jensen's formula), averages over the centres,
> and uses two theorems of Donnelly and Fefferman (Invent. Math. 93 (1988)): $N\le C_M\sqrt E$, and nodal length at most $C_M\sqrt E$, which gives
> $\int_MN\,dA\le C_M$ (Nazarov–Polterovich–Sodin, Roy-Fortin). That the singular points contribute only $O(E)$ was known
> (Donnelly–Fefferman 1990, Dong 1992). The proof was found and written by AI workers of this project (Grok Build); another AI worker
> reconstructed the bound for the regular part from the bare statement, and an AI referee checked both texts; no specialist has read
> them. Open: $K_\varphi\ll E$ on general surfaces (known on flat tori and on the round sphere); the local bound $CN^2$ cannot be improved to
> $CN$, since there are harmonic polynomials with total curvature at least $cN\log N$. Metrics that are only $C^\infty$ and surfaces with
> boundary are not covered.

## 10. Files

All scripts are AI-generated and were run on one core.

| In `audit/` | Content |
|---|---|
| `check_local_identities*` | the identities of Section 4 of the claim for real solutions with non-constant $q$ |
| `check_lemmas*` | constants, Lemmas 3, 8, 11, 12, circle formula, (20) on the Poincaré disc |
| `check_global*`, `check_generic_surface*` | round sphere, flat torus, torus with a metric without symmetry |
| `local_examples*`, `optimise_local*`, `explicit_example*` | attempts to break $CN^2$ |
| `nested_clusters*`, `check_cluster_proof*` | numbers and tests for the proof in Section 5 |
| `lattice_lower_bound.md`, `lattice_crosscheck*` | first proof for Section 5, with the numbers recomputed by the constructor's code |
| `check_blind*` | spot checks for `BLIND.md` |
| `rerun/` | copies of the constructor's scripts with new outputs |
| `refs/` | downloads, not to be committed (page scans of DF88, citation lists of BR, contents list and two files of openai/math) |
