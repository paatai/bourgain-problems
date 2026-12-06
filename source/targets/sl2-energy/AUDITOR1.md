# sl2-energy: AUDITOR1 report (hostile audit of CONSTRUCTOR.md)

Role: AUDITOR (hostile). Object: `targets/sl2-energy/CONSTRUCTOR.md` (pass 1). Context read: `NOTE.md`, `STATUS.md`,
`KILLER.md`, BK = Bourgain–Kontorovich arXiv:1310.7190v3 §6 (`/agent/work/arxiv/txt/1310.7190v3.txt`, l.1925–2510).

Sources downloaded (read-only) to `/agent/work/sl2energy/auditor1/`:
* arXiv:1602.05861 v1, v2 (C. Oh, single author) and v3 (S. Guo, C. Oh; journal-ref Math. Proc. Cambridge Philos. Soc.
  168 (2020) 249–259). Files `oh_v1.tex`, `oh_v2.tex`, `oh_v3.tex`.
* arXiv:math/0407346v2 (I. Łaba, M. Pramanik, *Wolff's inequality for hypersurfaces*; v2 of 23 Jul 2004). File
  `lp.tex`.
* arXiv:1409.1634v2 (J. Bourgain, C. Demeter, *Decouplings for curves and hypersurfaces with nonzero Gaussian
  curvature*; v2 is the "final version, incorporating referee's suggestions"). File `bdsrc/main.tex`.
* Journal data are quoted only where the arXiv record carries a journal reference (Guo–Oh). For the other two papers
  only the arXiv versions above were read.

Code: `code/auditor1/` (independent of `code/constructor/` and `code/killer/`; shares nothing). Logs: `code/auditor1/runs/`.
Tags as in PROTOCOL: numerics are evidence, not proof. Every step I rate as proved is proved in this file or in
CONSTRUCTOR.md, with exact identities checked symbolically.

---------------------------------------------------------------------------------------------------------------------

## 0. Verdicts

| claim | verdict |
|---|---|
| **C1** $E(\mathcal S_N)\ll_\varepsilon N^{13/3+\varepsilon}$ (full ball, any norm) | **VALID WITH FIXES.** One serious gap (S1: Lemma 4.2(2) was only sketched), which this report closes in §2; minor fixes M1–M5 and M10. No fatal issue. |
| **C2** $N^4\ll E(\Gamma\cap B_N)\ll N^{4+\varepsilon}$ for $\Gamma=\mathcal O^1$, $B/\mathbb Q$ division, split at $\infty$; plus the extensions | **VALID WITH FIXES.** It inherits S1 (repaired) through Prop. 4.7. Minor fixes M6–M8. |
| **C3** (a) rational lines only for $D\in\{0,4\}$; (b) these classes give $N^{3+o(1)}$; (c) the decomposition | **VALID.** One minor wording fix (M9). |

Components (CONSTRUCTOR ledger):

| item | verdict | notes |
|---|---|---|
| Thm GO (cited) | statement **verified verbatim** against arXiv v3 Thm 1.2 (the version carrying the journal reference; the published text itself was not accessible, §6); hypotheses hold for $S^\natural$ (§1, §2) | n = 3, p = 4 is the included endpoint |
| Lemma 4.2(1) (conical surface, curvature) | VALID | LP's nondegeneracy condition is misquoted; it is irrelevant (M1) |
| Lemma 4.2(2) (A1–A4, overlap, $\Xi_a$) | **sketched in CONSTRUCTOR (S1); COMPLETED here (§2)** | explicit constants for $\delta\le10^{-4}$ |
| Prop. 4.3 | VALID | requires $\lambda_j\delta\le10^{-4}$ with my constants, which affects $N_0$ (M5) |
| Lemma 4.4, (4.1) | VALID | "$\le0.79$" is false at $N=720$ (the sum is 0.7915); "<1" holds. The sharp form is $\det(x-y)=\det w+u_nu_r$ (M4) |
| Lemma 4.6, Prop. 4.7 (F3) | VALID WITH FIXES | $N_0$ must also force $5N^{-2}\le\delta_0$ and $N\ge N_1(\Lambda)$ (M5) |
| Cor. 4.8, Lemma 2.3, Lemma 2.4 | VALID | |
| Lemmas 3.2 (F1), 3.3 (F1*), 3.4, 3.5 (F2) | VALID | numerics consistent; Lemma 3.4 is sharp (equality occurs) |
| Lemma 5.1 (F4), Cor. 5.2 | VALID, all cases | |
| Lemma 2.1 (F5), Lemma 2.5 | VALID | |
| Thm 6.1 (layers), Cor. 6.3, Cor. 6.4 | VALID | bookkeeping re-derived, including $j=1$ and $m=1$ |
| §7: (Q1)–(Q4), Lemmas 7.1, 7.2, Thm 7.3, Props 7.4, 7.5, Cor. 7.6 | VALID WITH FIXES | M6 ($N_0(n)$ in Prop. 7.5), M7 (Takeuchi attribution), M8 (non-cocompact wording) |
| §8: Props 8.1, 8.2, Cor. 8.3 | VALID | M9 |
| C4 / §9 | not graded (OPEN by the constructor's own tag); the arithmetic in §9 is correct | |

**Bottom line.** Neither of the two load-bearing external dependencies breaks:
* the cited cone decoupling theorem: its exact hypotheses are met, once Assumption (A) is proved for the chart, which §2
  does;
* the elementary counting: I re-derived every lemma, and three independent codes (constructor, killer, this audit)
  agree exactly on all overlapping numerics.

---------------------------------------------------------------------------------------------------------------------

## 1. The cited theorem: exact statements, versions, hypotheses

### 1.1 Statements across versions

* **arXiv:1602.05861v3 (Guo–Oh; carries the journal reference), Theorem 1.2** (`oh_v3.tex` l.179–186), verbatim:
  "Let $n\ge2$. Let $S$ be a conical surface in $\mathbb R^{n+1}$. Under Assumption $(A)$, if
  $\mathrm{supp}(\hat f)\subset\mathcal N_\delta S$, then for $p\ge2+\frac4{n-1}$, we have
  $\|f\|_{L^p(\mathbb R^{n+1})}\le C_{p,\epsilon}\delta^{\frac np-\frac{n-1}2-\epsilon}\big(\sum_{a\in\mathcal M_\delta}\|\Xi_a*f\|^p_{L^p(\mathbb R^{n+1})}\big)^{1/p}$
  for every $\epsilon>0$."
  CONSTRUCTOR §4.1 quotes this exactly.
* **Definitions in v3** (l.109–148), all as CONSTRUCTOR quotes them:
  * $L_0$ is an affine $n$-plane not through 0, and $E_0\subset L_0$ is a "smooth compact surface of dimension $n-1$" with
    non-vanishing Gaussian curvature;
  * l.177: "principle curvatures might have different signs";
  * $S=\{tx:x\in E_0,t\in[C_1,C_2]\}$, and $\mathcal M_\delta$ is a $\delta^{1/2}$-separated subset of $E_0$;
  * Assumption (A) consists of A1–A4, with all constants independent of $\delta$ and $\mathcal M_\delta$, together with
    the partition $\hat\Xi_a$, $\|\Xi_a\|_1\sim1$;
  * the quantifier (l.132) is "**For each small** $\delta>0$ and each $a\in S$". So (A) is needed only for
    $\delta\le\delta_*$, for some fixed $\delta_*$. v2's "For each $\delta>0$" cannot hold literally for any truncated
    cone: for $\delta>C$, $\mathcal N_\delta S$ is not covered by plates of long side $C$ centred on $E_0$. This is a
    second reason to cite v3;
  * A1 (l.135–136) reads $C_1\Pi_{a,\delta}\subset\mathcal N_\delta S\cap\{x:(x-a)\cdot n_a\le\delta\}$.
* **arXiv v1 and v2 (Oh), Theorem 1.1.** The same inequality, with these differences:
  * centres lie in $\mathcal M_{c\delta}$ for a parameter $c>0$, and the constant is $\lesssim_{\epsilon,c}$;
  * centres sit at mid-height;
  * A2 is phrased as covering plus "$|\{a: x\in\Pi_{a,\delta}\}|<C_2$ for every $x$".

  v1 and v2 differ only in an author-name correction in the prose (checked by `diff`). BK cite v2 Thm 1.1, while
  CONSTRUCTOR uses v3/published Thm 1.2. That is the right choice, because the $c$-parameter of v2 then plays no role.
* **Published text.** The journal page could not be fetched (404, then a timeout). The numbering "Theorem 1.2" is
  checked against v3, which carries the journal reference. No erratum or corrigendum was found by search.
* **What v3's proof rests on.** It cites [BD1] = arXiv:1409.1634, Theorem 1.1 (`bdsrc/main.tex` l.139–147): for a
  compact $C^2$ hypersurface in $\mathbb R^n$ with nonzero Gaussian curvature, the $\ell^p$ decoupling bound
  $\delta^{\frac np-\frac{n-1}2-\epsilon}$ holds for $p\ge\frac{2(n+1)}{n-1}$. The hyperbolic paraboloid is included
  explicitly (l.121–123 and l.156–157), so the input for an indefinite cross-section is available.
* **Caveat.** v3 §3 (l.425–426) says "we will only write down the relevant estimates and omit most of the details".
  The detailed proof of the same statement is Oh v2 §2. I did not re-verify the internal proof of a refereed published
  theorem; see §6.

### 1.2 Hypotheses for $S^\natural$ (CONSTRUCTOR Lemma 4.2)

The setup is $n=3$, $L_0=\{\xi_1=30\}$ and $E_0=\{30e(u):|u|\le3\}$.

* **Curvature.** $E_0$ is the graph $y_3=y_1y_2/30$ over a disc. $\det D^2F=-1/900\ne0$, and the Gaussian curvature
  is $-h^{-2}(1+|u|^2)^{-2}$ (exact, `geom_aud.py` Part E). The hypothesis "non-vanishing Gaussian curvature" holds,
  and mixed signs are explicitly allowed.
* **Compactness with boundary.** "Smooth compact surface" must include surfaces with boundary. Every closed surface in
  $\mathbb R^3$ has a point of positive curvature, so a closed $E_0$ with $K\ne0$ is convex, and GO's explicit
  mixed-sign case would be empty. $E_0$ here is a compact disc patch, which is admissible.
* **Cone parameters.** $C_1=0.95<1<1.05=C_2$, so the centres in $E_0$ are at height $t=1$, in the interior of the
  radial range.
* **p range.** $p=4=2+\frac4{n-1}$, the endpoint, which is included.

### 1.3 Łaba–Pramanik: what is and is not there

* **Nondegeneracy condition (LP l.131–140).** It is *printed* as $|\langle u,(D^2_xF)u\rangle|\ge c_0|u|^2$. For an
  indefinite Hessian this fails at null vectors. Here $u=(1,0)$ gives the value 0 (`geom_aud.py`). So LP's condition,
  read literally, forces a definite Hessian, which contradicts LP's own next sentence ("we do not require the Hessian to
  be positive definite ... e.g. hyperboloids"). LP evidently mean a nonsingular Hessian, $|D^2F\,u|\ge c_0|u|$, which
  is what CONSTRUCTOR wrote, attributing it to LP. → **M1**.
* **LP's Assumption (A)** (l.213–245) is not literally "identical" to GO's, despite GO's l.148:
  * the angular-separation item is printed with "$\ge c\delta^{1/2}$", a typo for "$\le$";
  * the consistency item is quantified only over centres $b\in\mathcal M_\delta\cap\Pi_{a,\sigma}$, which is weaker
    than GO's A4 for all $a,b\in S$.

  CONSTRUCTOR verifies GO's version, which implies LP's (once the typo is corrected), so there is no gap.
* **No proof of (A) for indefinite cones.** LP *assert* that conical surfaces satisfy (A) ("Then $S$ satisfies the
  following conditions", l.209), but prove (A) only for $k$-cones with strictly convex $E_i$ (§7, l.1888–2108). So
  (A) for the indefinite cone $\{\det=0\}$ is not citable; Lemma 4.2(2) is genuinely needed. → S1 and M2.

### 1.4 The literal reading of A1 (an issue in GO's wording, harmless here)

GO define $\Pi_{a,\delta}$ "for each $a\in S$" and then state A1 without a quantifier. Read for every $a\in S$, A1 is
false for **every** truncated conical surface, including circular cones:
* for $a$ at the top edge ($t=C_2$), $C_1\Pi_{a,\delta}$ contains $a+\frac{C_1C}2f_r$, at distance about $\frac{C_1C}{2}$
  from $S$;
* when $E_0$ has boundary, a centre on $\partial E_0$ gives points at distance $\asymp C_1C\delta^{1/2}\gg\delta$.

So A1 can only mean $a\in\mathcal M_\delta$, which is how LP use their analogue. CONSTRUCTOR's choice of mid-height
centres in $E_0'=\{30e(u):|u|\le3-\delta^{1/2}/40\}$ is exactly what makes A1 true at all centres (§2.3). → **M3**.

---------------------------------------------------------------------------------------------------------------------

## 2. Lemma 4.2(2) completed: Assumption (A), bounded overlap, and the partition functions

This section replaces the "Sketch of 2" in CONSTRUCTOR. Throughout, $0<\delta\le\sigma\le10^{-4}$, so $\delta^{1/2}\le0.01$.

### 2.0 Notation and exact identities

**Coordinates and the cone.**
* $\xi=(\xi_1,\xi_2,\xi_3,\xi_4)\leftrightarrow\begin{pmatrix}\xi_1&\xi_2\\\xi_3&\xi_4\end{pmatrix}$, $Q=\det$, and
  $R\xi=(\xi_4,-\xi_3,-\xi_2,\xi_1)$.
* $e(u)=(1,u_1,u_2,u_1u_2)$ and $Re(u)=(u_1u_2,-u_2,-u_1,1)$.
* $S=S^\natural=\{s\,e(u):28.5\le s\le31.5,\ |u|\le3\}$.
* The centres $\mathcal M_\delta$ form a maximal $\delta^{1/2}$-separated subset of $E_0'=\{30e(u):|u|\le r_\delta\}$,
  where $r_\delta=3-\delta^{1/2}/40$.

**Frame and plates.**
* For $a=s\,e(u)\in S$: $f_r(a)=e(u)/|e(u)|$, $n_a=Re(u)/|e(u)|$, and the middle plane is
  $P_a=\{n_a,f_r(a)\}^\perp$ (2-dimensional). The middle projection $P^{\rm mid}_a$ is the orthogonal projection onto
  $P_a$.
* The plate is
  $\Pi_{a,\delta}=a+\{\alpha n_a+\beta_1f_1+\beta_2f_2+\gamma f_r:|\alpha|\le9\delta,\ |\beta_i|\le9\delta^{1/2},\ |\gamma|\le9\}$,
  with $(f_1,f_2)$ **any** orthonormal basis of $P_a$. Dilations $\lambda\Pi$ are taken about $a$.
* For basis-free bookkeeping put
  $Z_a(\rho_n,\rho_m,\rho_r)=a+\{w:|w\cdot n_a|\le\rho_n,\ |P^{\rm mid}_aw|\le\rho_m,\ |w\cdot f_r|\le\rho_r\}$. Then
  $$Z_a(\lambda9\delta,\lambda9\delta^{1/2},\lambda9)\subset\lambda\Pi_{a,\delta}\subset Z_a(\lambda9\delta,\lambda9\sqrt2\,\delta^{1/2},\lambda9).$$
* The projective chart is $\pi(x)=(x_2/x_1,x_3/x_1)$, so $\pi(s\,e(u))=u$.

**Exact identities.** All are checked symbolically in `geom_aud.py` Part E.

* (E1) $Re(u)\cdot e(v)=(u_1-v_1)(u_2-v_2)$. This is the exact normal offset of a cone point from the tangent space at
  another.
* (E2) With $\Delta=u-v$: $e(u)-e(v)=(0,\Delta_1,\Delta_2,v_2\Delta_1+v_1\Delta_2+\Delta_1\Delta_2)$. Hence
  $|\Delta|\le|e(u)-e(v)|\le(\sqrt{1+|v|^2}+|\Delta|/2)|\Delta|$, which is $\le3.37|\Delta|$ for $|v|\le3$ and
  $|\Delta|\le0.4$.
* (E3) For $x_1\ne0$: $x-x_1e(\pi(x))=(0,0,0,\det x/x_1)$. So $x_1e(\pi(x))$ is an explicit cone point at distance
  $|\det x|/|x_1|$, and it lies in $S$ iff $x_1\in[28.5,31.5]$ and $|\pi(x)|\le3$.
* (E4) Properties of $R$:
  * $R$ is symmetric and orthogonal, $R^2=I$, $\det R\xi=\det\xi$, and $\nabla\det=R$;
  * $\det(x+y)=\det x+\det y+x\cdot Ry$ and $|\det\xi|\le|\xi|^2/2$;
  * on the cone: $Ra=|a|n_a$, $Rn_a=f_r(a)$, and $\det n_a=\det f_r=0$.
* (E5) If $w=\alpha n_a+m+\gamma f_r(a)$ with $m\in P_a$, then $\det w=\det m+\alpha\gamma$ **exactly**. The cross
  terms vanish because $n\cdot Rm=f\cdot m=0$, $f\cdot Rm=n\cdot m=0$ and $n\cdot Rf=1$.
* (E6) $\det(a+w)=|a|\,\alpha+\det m+\alpha\gamma$.

**Further facts.**

* (F-a) $1\le|e(u)|\le5.5$ for $|u|\le3$.
* (F-b) Frame Lipschitz bounds. $|x/|x|-y/|y||\le2|x-y|/|y|$ and $R$ is orthogonal, so for $|u|,|v|\le3$ and
  $|u-v|\le0.4$:
  $$|n(u)-n(v)|=|f_r(u)-f_r(v)|\le6.74|u-v|.$$
* (F-c) Inverse Gauss map. $u=(-n_3/n_4,-n_2/n_4)$, with $n_4=1/|e(u)|\ge1/5.5$ along segments of normals. Hence
  $|u-v|\le5.5(1+5.5)|n(u)-n(v)|=35.75\,|n(u)-n(v)|$. The numerical minimum of $|n(u)-n(v)|/|u-v|$ is 0.103.
* (F-d) **Lemma P.** $\pi$ is $\sqrt{17}/c$-Lipschitz on the convex set $U_c=\{x_1\ge c,\ |(x_2,x_3)|\le4x_1\}$. The
  bound comes from $\|D\pi\|\le x_1^{-1}(1+|\pi|^2)^{1/2}$.
* (F-e) **Packing.** A $\rho$-separated subset of a disc of radius $R$ in $\mathbb R^2$ has at most $(1+2R/\rho)^2$
  points.
* (F-f) **Centre separation in $u$.** For centres $a\ne b$ with $|u_a-u_b|\le0.4$:
  $\delta^{1/2}<|a-b|=30|e(u_a)-e(u_b)|\le101.1|u_a-u_b|$, so $|u_a-u_b|>\delta^{1/2}/101.1$.

### 2.1 Lemma L (localisation of a plate in the chart)

**Statement.** Let $a=s_ae(u_a)\in S$, $\lambda\in\{1,2\}$ and $x\in\lambda\Pi_{a,\delta}$. Then
$$|\pi(x)-u_a|\le\frac{\sqrt{17}\cdot12.82\,\lambda}{s_a-9\lambda-0.26}\,\delta^{1/2}.$$
In particular:
* for centres and $\lambda=2$: $|\pi(x)-u_a|\le9.1\,\delta^{1/2}$;
* for centres and $\lambda=1$: $\le2.6\,\delta^{1/2}$;
* for arbitrary $a\in S$ and $\lambda=1$: $\le2.8\,\delta^{1/2}$.

**Proof.**
* Write $x=y+w'$ with $y=a+\gamma f_r(a)$, $|\gamma|\le9\lambda$, and $w'=\alpha n_a+m$, where $|\alpha|\le9\lambda\delta$
  and $|m|\le9\sqrt2\lambda\delta^{1/2}$.
* Then $y=(s_a+\gamma/|e(u_a)|)\,e(u_a)$, so $\pi(y)=u_a$ and $y_1\ge s_a-9\lambda\ge10.5$.
* $|w'|\le12.82\lambda\delta^{1/2}\le0.26$, so the segment $[y,x]$ lies in $U_{s_a-9\lambda-0.26}$, because
  $|(y_2,y_3)|=|u_a|y_1\le3y_1$.
* Apply Lemma P. $\square$

Numerically the largest value of $|\pi(x)-u_a|/\delta^{1/2}$ over doubled plates is 2.13, against the bound 9.1.

### 2.2 A2: covering, with room to spare

**Claim.** For $x\in\mathcal N_\delta S$ there is $a\in\mathcal M_\delta$ with
$x\in Z_a(1.06\delta,\ 5.83\delta^{1/2},\ 8.31)\subset0.95\,\Pi_{a,\delta}$.

**Choice of centre.**
* Write $x=p+z$ with $p=s\,e(u)\in S$ and $|z|\le\delta$.
* Pull $u$ radially to $u'$ with $|u'|\le r_\delta$; this moves it by at most $\delta^{1/2}/40$.
* By maximality there is $a=30e(u_a)\in\mathcal M_\delta$ with $|30e(u')-a|\le\delta^{1/2}$. By (E2),
  $|u'-u_a|\le\delta^{1/2}/30$.
* So $\Delta=u-u_a$ has $|\Delta|\le\frac7{120}\delta^{1/2}<0.0584\,\delta^{1/2}$.

**Components.** Write $x-a=(s-30)e(u_a)+s\,(e(u)-e(u_a))+z$.
* normal: by (E1), $|n_a\cdot(x-a)|=|s\Delta_1\Delta_2/|e(u_a)|+n_a\cdot z|\le31.5\cdot\frac{0.0584^2}2\delta+\delta\le1.06\delta$;
* mid: $|P^{\rm mid}_a(x-a)|\le31.5\,(3.163)\,(0.0584)\,\delta^{1/2}+\delta\le5.83\,\delta^{1/2}$;
* long: $|f_r(a)\cdot(x-a)|\le1.5\cdot5.5+5.83\,\delta^{1/2}\le8.31$.

All three are below $0.95\cdot9=8.55$ in their respective units, which proves the claim.

**Numerics** (worst case over every admissible centre, $2\cdot10^5$ samples per $\delta$, including boundary
points, $\delta=10^{-3},\dots,10^{-8}$). The largest normalised components are 0.111 (normal), 0.378 (mid) and 0.935
(long, at $\delta=10^{-3}$). At $\delta=10^{-4}$ the long component reaches 0.922, against the proved bound
$8.31/9=0.923$, so the long-side estimate is essentially sharp. It comes from the corner $|s-30|=1.5$, $|e(u_a)|=5.5$.

### 2.3 A1 with $C_1=1/200$ (at centres; see §1.4)

**Setup.** Let $a=30e(u_a)\in\mathcal M_\delta$ and $x=a+\alpha n_a+m+\gamma f_r\in C_1\Pi_{a,\delta}$, so that
$|\alpha|\le0.045\delta$, $|m|\le0.0637\delta^{1/2}$ and $|\gamma|\le0.045$.

**Steps.**
* $|x_1-30|\le0.0457$.
* Lemma P on $U_{29.95}$ gives $|\pi(x)-u_a|\le0.1377\cdot0.0642\,\delta^{1/2}<\delta^{1/2}/40$, so $|\pi(x)|<3$.
* By (E6), $|\det x|\le165\cdot0.045\delta+\frac{0.0637^2}{2}\delta+0.045^2\delta\le7.43\delta$.
* By (E3), $p=x_1e(\pi(x))\in S$ and $|x-p|=|\det x|/x_1\le0.249\,\delta$.
* Finally $(x-a)\cdot n_a=\alpha\le0.045\delta$.

**Conclusion.** $C_1\Pi_{a,\delta}\subset\mathcal N_{\delta/4}S\cap\{(x-a)\cdot n_a\le\delta\}$. This is stronger than
GO's A1, which only asks for $\mathcal N_\delta S$. Every bound above scales correctly up to $\delta=1$, with
$|\pi(x)-u_a|\le0.016\,\delta^{1/2}$ and $|x-p|\le0.249\,\delta$. So A1 in fact holds for all $\delta\le1$.

This replaces the sketch's inverse-function-theorem step with an explicit cone point. The sketch's numbers (its
$1/6.5$ projection bound and the $0.003\delta$ offset) are correct but unquantified at the inverse-function-theorem
step.

**Numerics.** The maximum of $|\det x|/(x_1\delta)$ is 0.2476 for $\delta=10^{-2},\dots,10^{-8}$, and the maximum of
$|\pi(x)|$ is $<3$.

### 2.4 Finite overlap of the doubled plates

**Claim.** Every $x\in\mathbb R^4$ lies in at most $K_{\rm ov}=3.4\cdot10^6$ plates $2\Pi_{a,\delta}$,
$a\in\mathcal M_\delta$. A fortiori the same holds for the $\Pi_{a,\delta}$ themselves.

**Proof.**
* If $x\in2\Pi_a$, then $|u_a-\pi(x)|\le9.1\delta^{1/2}$ by Lemma L.
* By (F-f), the corresponding $u_a$ are $\delta^{1/2}/101.1$-separated.
* By (F-e), their number is at most $(1+2\cdot9.1\cdot101.1)^2\le3.4\cdot10^6$, independently of $\delta$. $\square$

**Numerics.** I used the densest admissible centre set, the $u$-grid of spacing $\delta^{1/2}/30$, which is
$\delta^{1/2}$-separated by (E2). The maximum counts were 3580, 4399 and 2510 for $\delta=10^{-4},10^{-6},10^{-8}$:
bounded and $\delta$-independent.

### 2.5 A3

**Claim.** Fix any $C_2$, and take $\delta$ small enough that $35.75C_2\delta^{1/2}\le0.2$. If
$|n_a-n_b|\le C_2\delta^{1/2}$, then $|u_a-u_b|\le35.75C_2\delta^{1/2}$ by (F-c). All such $u_b$ lie in one disc of
radius $35.75C_2\delta^{1/2}$, so they are pairwise within 0.4, where (F-f) applies. By (F-e) and (F-f), the number of
such $b\in\mathcal M_\delta$ is at most $(1+7229\,C_2)^2$.

For larger $\delta\le10^{-4}$ (only relevant if $C_2>0.56$), the count is at most
$\#\mathcal M_\delta\le(1+6\cdot101.1\,\delta^{-1/2})^2$. (A $\delta^{1/2}$-separated set of centres has
$\delta^{1/2}/101.1$-separated $u$-values in the disc of radius 3, by (F-f) applied locally.) That bound is a
constant on any range $\delta\ge\delta_1>0$. So A3 holds for every $C_2$, with a constant depending on $C_2$.

**Numerics** ($C_2=1$, grid set): the counts are about $6$–$7\cdot10^4$ for every $\delta$.

### 2.6 A4 with $C_3=126$ (for all $a,b\in S$ and arbitrary middle bases)

**Setup.**
* Let $x\in\Pi_{a,\delta}\cap\Pi_{b,\sigma}$. Lemma L gives $|\Delta|=|u_a-u_b|\le2.8(\delta^{1/2}+\sigma^{1/2})\le5.6\sigma^{1/2}$.
* Take $y=a+w\in\Pi_{a,\delta}$ with $w=\alpha n_a+m+\gamma f_r(a)$.

**Components in $b$'s frame.**
* normal: $|(y-b)\cdot n_b|\le\underbrace{s_a|\Delta_1\Delta_2|/|e(u_b)|}_{\le494\sigma\ \text{(E1)}}+\underbrace{|\alpha|}_{\le9\sigma}+\underbrace{|m||n_b-n_a|}_{\le480.5\sigma}+\underbrace{9|\Delta_1\Delta_2|}_{\le141.1\sigma\ \text{(E1)}}\le1125\sigma=125\cdot9\sigma$.
* mid: $P^{\rm mid}_ba=s_aP^{\rm mid}_b(e(u_a)-e(u_b))$ and $P^{\rm mid}_bf_r(a)=P^{\rm mid}_b(f_r(a)-f_r(b))$. So
  $|P^{\rm mid}_b(y-b)|\le31.5\cdot3.37\cdot5.6\sigma^{1/2}+9\delta+12.73\delta^{1/2}+9\cdot6.74\cdot5.6\sigma^{1/2}\le947\sigma^{1/2}=105.3\cdot9\sigma^{1/2}$.
* long: $\le|a-b|+|w|\le3\cdot5.5+5.95+9.13\le31.6=3.52\cdot9$.

**Conclusion.** $\Pi_{a,\delta}\subset Z_b(125\cdot9\sigma,105.3\cdot9\sigma^{1/2},3.52\cdot9)\subset126\,\Pi_{b,\sigma}$.

**Numerics.** Over genuinely intersecting pairs, with random middle bases, all heights $s_a,s_b$, and seven
$(\delta,\sigma)$ pairs from $(10^{-8},10^{-2})$ to $(10^{-4},10^{-4})$, the empirical $C_3$ is at most 4.67.

### 2.7 The partition functions $\Xi_a$ (asserted in CONSTRUCTOR; constructed here)

**Bump functions.**
* Fix $\chi\in C^\infty_c((-1,1))$ with $0\le\chi\le1$ and $\chi=1$ on $[-0.95,0.95]$.
* Fix $\theta\in C^\infty(\mathbb R)$ with $\theta=0$ on $(-\infty,\frac12]$ and $\theta=1$ on $[1,\infty)$. Put
  $\Theta(t)=\theta(t)/t$, which is $C^\infty$ on $\mathbb R$.
* For a centre $a$, let $A_a(t)=a+\sum_iH_it_iF_{a,i}$ be the affine bijection $[-1,1]^4\to\Pi_{a,\delta}$, where
  $H=(9\delta,9\delta^{1/2},9\delta^{1/2},9)$ and $F_a$ is the frame.
* Put $\phi_a=\chi^{\otimes4}\circ A_a^{-1}$, $\Phi=\sum_{a\in\mathcal M_\delta}\phi_a$ and $\hat\Xi_a=\phi_a\,\Theta(\Phi)$.

**Properties.**
* Support and partition: $\mathrm{supp}\,\hat\Xi_a\subset\Pi_{a,\delta}$. By §2.2, $\Phi\ge1$ on
  $\mathcal N_\delta S$, so $\sum_a\hat\Xi_a=\theta(\Phi)=1$ there.
* Upper bound on $\|\Xi_a\|_1$:
  * The plates $\Pi_b$ meeting $\Pi_a$ have $|u_a-u_b|\le5.2\delta^{1/2}$ (Lemma L). There are at most
    $1.11\cdot10^6$ of them.
  * The linear part of $A_b^{-1}A_a$ has entries $(F_{b,i}\cdot F_{a,j})H_j/H_i$. These are at most 35.1 in modulus
    by (E1) and (F-b): the dangerous entries $(n_b,f_j(a))$, $(n_b,f_r(a))$ and $(f_i(b),f_r(a))$ are
    $O(\delta^{1/2})\cdot\delta^{-1/2}$, $O(\delta)\cdot\delta^{-1}$ and $O(\delta^{1/2})\cdot\delta^{-1/2}$.
  * Hence $g_a:=\hat\Xi_a\circ A_a=\chi^{\otimes4}\cdot\Theta\big(\sum_b\chi^{\otimes4}\circ A_b^{-1}A_a\big)$ has
    $\|g_a\|_{C^5}$ bounded uniformly in $a$ and $\delta$.
  * So $\|\Xi_a\|_1=\|\check g_a\|_1\le C\|g_a\|_{C^5}$, because an affine change of variables preserves the $L^1$
    norm of the inverse Fourier transform.
* Lower bound: $\|\Xi_a\|_1\ge\hat\Xi_a(a)=1/\Phi(a)\ge1/K_{\rm ov}$.

So $\|\Xi_a\|_1\sim1$. $\square$

**Conclusion of §2.** Assumption (A) holds for $S^\natural$ with $C=18$, $C_1=1/200$, every $C_2$, $C_3=126$, overlap
$\le3.4\cdot10^6$ and $\|\Xi_a\|_1\sim1$, for all $\delta\le10^{-4}$, with centres in $E_0'$. This is GO's "for
each small $\delta>0$" (§1.1). Theorem GO therefore applies to $S^\natural$ at every scale $\le10^{-4}$. Prop. 4.3 applies it at scale $\lambda_j\delta\le171\delta$, so
Prop. 4.3 holds with $\delta_0=10^{-4}/171$ (→ M5).

---------------------------------------------------------------------------------------------------------------------

## 3. Audit of the remaining items

### 3.1 Prop. 4.3 (charts and scales). VALID

* Chart rule (Lemma 4.1): the largest entry of a rank-one $m$ is at least $|m|/2$. In chart $(1,+)$ this gives
  $s=m_1\in[\frac16,1]$ and $|u|\le|m|/m_1\le2$.
* Scales: $\lambda_js\in[28.5,31.35]\subset[28.5,31.5]$, and $s_0=\frac16$, $1.1s_{18}=1.02\ge1$ cover the range.
* The $G_8$ maps are orthogonal and preserve $\det$.
* Change of variables: $\hat g=\lambda_j^{-4}\hat f(T\cdot/\lambda_j)$, so $\mathrm{supp}\,\hat g=\lambda_jT^{-1}\mathrm{supp}\hat f$
  and $\|g\|_4=\lambda_j^{-1}\|f\|_4$ on both sides.
* Rescaled sides: $18\delta$, $18\delta^{1/2}\lambda_j^{-1/2}\in[1.38,3.37]\delta^{1/2}$ and $18/\lambda_j\in[0.105,0.632]$,
  all $\le C_*$ in the right units.

### 3.2 Lemma 4.4 and (4.1). VALID; the printed constant is slightly off, and there is a sharp form

* **Value at $N_0$.** With $\delta=5N^{-2}$, $\ell_n=36\delta$, $\ell_m=\delta^{1/2}/4$ and $\ell_r=1/720$, the four
  terms of (4.1) at $N=720$ are $0.3125+0.25+0.19775+0.03125=0.7915>0.79$. The printed "$\le0.79$" is false at $N=N_0$,
  while "$<1$", the only thing used, holds. → **M4**.
* **Sharp form.** By (E4)–(E5), $\det(x-y)=\det w+u_nu_r$ exactly. The terms $\sqrt2\ell_n\ell_m$ and $\ell_n^2/2$ of
  Lemma 4.4 vanish, because $B(n_a,w)=\frac12Rn_a\cdot w=\frac12f_r\cdot w=0$ and $Q(n_a)=0$. Hence
  $$N^2|\det(x-y)|\le N^2(\ell_m^2+\ell_n\ell_r)=\tfrac5{16}+\tfrac14=\tfrac9{16}\quad\text{for every }N.$$
  This is attained: the sampled maximum is exactly 0.5625 at $N=720,\dots,10^6$, and the scaled float residual of the
  identity is at most $3.1\cdot10^{-10}$ (the identity itself is exact, (E5)).

### 3.3 Lemma 4.6 and Prop. 4.7 (F3). VALID WITH FIXES (M5)

* **Lemma 4.6.** $\|F_P\|_4^4=N^4\int\psi(y/N)^4|g|^4$ with $g$ $\Lambda^*$-periodic. The fundamental-domain counting
  gives $c_1N^8E\le\|F\|^4\le c_2N^8E$ for $N\ge N_1(\Lambda)$.
* **Prop. 4.7, step by step.**
  * Step 1: $m_g/N\in K_i$, because $e^t\ge\|g\|/\sqrt2\ge N/(2\sqrt2)>N/3$ and $e^t\le\|g\|<N$ (KAK,
    $m_g=e^tk_1E_{11}k_2$).
  * Step 2: $|g/N-m_g/N|=e^{-t}/N\le2\sqrt2N^{-2}\le4N^{-2}$, and the bump $\psi(\cdot/N^2)$ adds radius $N^{-2}$. So
    $\mathrm{supp}\hat F\subset\mathcal N_{5N^{-2}}(K_i)$.
  * Step 3: a point within $N^{-2}$ of a box whose half-sides are all $\ge N^{-2}$ lies in the doubled box. Young's
    inequality with $\|\Xi\|_1\le C_\sharp$.
  * Step 4: the sub-boxes partition $2\Pi$ (half-open); Hölder with $K_0$ terms.
  * Step 5: $P_{i,\Pi,\sigma}\subset P\cap N\sigma$ and energy is monotone.
* **Properties (o), (i), (ii)** re-derived.
* **The $N_0$ fix.** $N_0=40C_*$ is not enough as stated:
  * the family $\mathfrak B_N$ needs $5N^{-2}\le\delta_0$, where $\delta_0$ comes from Prop. 4.3;
  * (iii) needs $N\ge N_1(\Lambda)$ from Lemma 4.6.

  So take $N_0=\max\{40C_*,(5/\delta_0)^{1/2},N_1(\Lambda)\}$. With the constants of §2 this is $\ge2925$. Smaller $N$
  are trivial: $E(P)\le C(N_0)\le C(N_0)\sum_\beta E(P\cap\beta)$ when $P\ne\emptyset$.

### 3.4 Slab occupancy. VALID

* **Lemma 2.3(b)** re-proved independently:
  * Translate so that $y_1=I$. Then $y_i=I+n_i$ with $n_i$ nilpotent.
  * $\det(n_2-n_3)=\mathrm{tr}(n_2n_3)=-s_2s_3(\bar u_2^Tu_3)^2$.
  * So pairwise $\det=0$ forces $u_2\parallel u_3$, i.e. collinearity.
* **Lemma 2.4**: $\|B-A\|=|s||u||Au|\ge\sigma(A)$.
* **Cor. 4.8**: $|Y\cap\beta|\le1+2N/L$. The segment is in fact much shorter, of length at most $N\,\mathrm{diam}(\sigma)\approx N/700$.

**Numerics** (`lattice_aud spacing`): over all 137,112 pairs $A\ne B\in\mathcal S_{30}$ with $\det(A-B)=0$, there
were no violations of $\|A-B\|^2\ge\max(\sigma(A)^2,\sigma(B)^2)$, in either the direct or the transposed form, and
5424 cases attain equality. The same holds at $N=12$ and $20$. So Lemma 3.4 is sharp.

### 3.5 Counting: Lemmas 3.2, 3.3, 3.4, 3.5. VALID

* **Lemma 3.2.**
  * Primitive reduction; rows have at most $1+2N/|\rho|$ completions.
  * Short rows contribute $\le8L^2+128NL$.
  * Long rows in a dyadic class: $H>L/2>K/2$ gives $1+4H/K\le9H/K$; with $32K^2$ choices of $k$ and $3L/K$ of $y$,
    the class has $\le864LH$ rows and contributes $\le2592NL$.
  * There are $(1+\log_2N)^2$ classes, giving the total $2728NL(1+\log_2N)^2$.
  * The column case follows by transposition.
* **Lemma 3.3.** $\#\{(u,w):|u||w|<L\}\le256L^2(1+\log_2L)$ and
  $\sum(|u||w|)^{-1}\le2048L(1+\log_2L)$. With $L\le N$ this gives $\#X''\le4352NL(1+\log_2N)$, for **every**
  $\kappa\in(0,1)$.
* **Lemma 3.5.** I re-verified by hand the identity $rv_1-(br-as)(av_2-cv_1)=a\langle A,M\rangle-rv_1(\det A-1)$ and
  both witness vectors.
  * Edge case: $v_1=0$ or $r=0$ makes a factor vanish, which also contradicts the strict inequalities.
  * The equivalence $X''\subset X$ follows via Lemma 2.4.

**Numerics** (`lattice_aud xcount`, exact; integer $L$ avoids boundary rounding). Over 10 $(N,L)$ pairs up to
$N=343$, $L=49$:
* $\#(X''\setminus X_{BK})=0$ always;
* $\#X''/(NL\log_2N)\in[1.67,5.64]$, far below 4352.

### 3.6 Lemma 5.1 (F4). VALID in all cases

* **Normalisation.** The maps $J\cdot$, $\cdot J$ and $J\cdot J$ give $(1,1)$-entries $-s$, $q$ and $-u$, so we may
  assume $p\ne0$. These maps are norm-preserving bijections of $SL_2(\mathbb Z)$.
* **Identity (I3)** holds on $X_M$, and the map $g\mapsto(a,X,Y)$ is injective when $p\ne0$.
* **Size.** $|R(a)|<2N^4+4N^4+4N^2\le13N^4$.
* **$R(a)=0$.** This needs $D(D-4)$ to be a square, i.e. $D\in\{0,4\}$ (the factor pairs of 4). For $D=0$,
  $R=-p^2\ne0$, so only $D=4$ and $a=p/2$ remain. Then $b=q/2$ or $c=s/2$, and the linear equation leaves
  $\le2N+1$ solutions each.
* **Total.** $r(M)\le2N\cdot2T+4N+2\le4NT+6N$. ✓

**Numerics** (`lattice_aud energy`, $N=10,\dots,50$):
* $\max_{M\ne0}r$ is attained at a matrix of determinant 4: at $M=-2I$ for $N\ge14$, and at $N=10$ at another
  determinant-4 matrix. It lies between $6.3N$ and $10.0N$, growing slowly, consistent with $\frac6\pi N\log N$
  (KILLER);
* the bound $4NT+6N$ holds with a large margin;
* over $\det M\notin\{0,4\}$, $\max r\le7.84N$.

### 3.7 Theorem 6.1 bookkeeping. VALID

* **Partition.** The layers $Q_1,\dots,Q_m,Q_\infty$ partition $P$, since $X''$ decreases in $\kappa$.
* **Layer $j$.**
  * $|Q_j\cap\beta|\le1+2N^{\kappa_j}\le3N^{\kappa_j}$.
  * $\sum_\beta|Q_j\cap\beta|^3\le9N^{2\kappa_j}C_0|Q_j|$.
  * $|Q_j|\le\#X''(\kappa_{j-1})$, with $|Q_1|\le136N^2$ (i.e. $\kappa_0=0$).
  * Exponent: $2+\varepsilon+2\kappa_j+2-\kappa_{j-1}=4+\kappa_j+\frac1{3m}+\varepsilon\le\frac{13}3+2\varepsilon$.
  * For $j=1$ the exponent is $4+\frac2{3m}+\varepsilon\le4+3\varepsilon$, which is also fine when $m=1$ is forced by
    a large $\varepsilon$.
* **Deep part.** $(1+CN^{1+\varepsilon})(4352N^{5/3}\log N)^2=N^{13/3+\varepsilon+o(1)}$.
* **Shells and constants.** There are $1+\log_2N$ shells and $(m+1)^3$ is a constant. The final exponent is
  $13/3+3\varepsilon$, renamed. ✓
* **Optimisation (§6.2).** $\max(4+\kappa,5-2\kappa)$ is minimised at $\kappa=1/3$. ✓
* **Cors. 6.3 and 6.4.** These follow from the same tools. ✓

### 3.8 C2 (§7). VALID WITH FIXES

* **(Q1)–(Q4)** are correct.
  * (Q2) is the standard integrality argument.
  * (Q3): $x\bar x=\mathrm{nrd}\,x$ in a division algebra.
  * (Q4) is classical (cited).
* **Lemma 7.1.** $\det(\iota\gamma-\iota\gamma')=\mathrm{nrd}(\gamma-\gamma')\in\mathbb Z$ has modulus $<1$, so it is 0,
  so $\gamma=\gamma'$. For this order $\mathrm{trd}$ is even, so in fact $|\mathrm{nrd}(\gamma-\gamma')|\ge2$
  (observed in `quat_aud.py`).
* **Lemma 7.2.**
  * Upper bound: each member of $\mathfrak B_N$ contains $\le1$ point, by (o).
  * Lower bound: $SL_2(\mathbb R)=\iota\Gamma F$ and $\mathrm{Haar}(B_N)\asymp N^2$.
* **Thm 7.3.** $E(P)\le CN^{2+\varepsilon}\#\mathfrak B_N$. ✓
* **Prop. 7.4.** $E(\Gamma'\cap B_N)\le k^4E(\iota\Gamma\cap B_{CN})$ via F5 and linearity; conjugation distorts norms
  boundedly. ✓
* **Prop. 7.5.**
  * Integrality: $N_{F/\mathbb Q}(\mathrm{nrd})=\det\iota_1\prod_{j\ge2}|\iota_j|^2$, with $|\iota_j(\gamma-\gamma')|\le2$.
  * The product trick in $\mathbb R^{4n}$ is sound: the $y$-frequencies are bounded, the decoupling is applied for each
    $y$ with unimodular coefficients, and the energy in $\Lambda\subset\mathbb R^{4n}$ equals the energy in
    $\mathcal O$, which equals $E(\iota_1P)$.
  * The "shrink by $4^{-n}$" step needs $N_0(n)$ (→ **M6**).
* **Cor. 7.6.** The class "orders in $B/F$, $F$ totally real, split at exactly one real place, $B\ne M_2(\mathbb Q)$"
  is, by definition, the set of groups whose commensurability class gives the cocompact arithmetic Fuchsian groups.
  For $F\ne\mathbb Q$, $B$ is automatically a division algebra (ramified at $n-1\ge1$ real places), and cocompactness
  holds iff $B$ is a division algebra.
  * Takeuchi's trace criterion is not what is used (→ **M7**).
  * The non-cocompact statement is an upper bound only (→ **M8**).

**Numerics** (`quat_aud.py`, exact):
* $(-1,3)_{\mathbb Q}$ is ramified at $\{2,3\}$ and $(-1,7)_{\mathbb Q}$ at $\{2,7\}$; the control $(-1,2)$ is split;
* $\iota$ is multiplicative, $\det\iota=\mathrm{nrd}$, and the Frobenius formula holds (symbolic);
* there is no nonzero $x\in[-25,25]^4$ with $\mathrm{nrd}\,x=0$;
* $\#\Gamma_N$ and $E(\Gamma_N)$ match `qenergy.c` exactly for all 5 test cases, with $E/\#^2\approx4.6$–$7.8$;
* no lattice point of $\Gamma_{40}$ ($m=3$) lies strictly between two others on a line.

### 3.9 C3 (§8). VALID

* **Prop. 8.1.**
  * The line conditions $\det W=0$, $\langle g_1,W\rangle=0$ and $\langle M-g_1,W\rangle=0$ follow from expanding both
    determinants in $t$.
  * $w^Tg_1^{-1}v=0=w^T(M-g_1)^{-1}v$, so $y=\lambda x$ with $\lambda\in\mathbb Q^\times$, and $h$ has eigenvalue
    $\lambda^{-1}$.
  * $D=2+\mathrm{tr}\,h=2+\lambda+\lambda^{-1}$, a rational root of a monic integer polynomial, so $\lambda=\pm1$.
  * Three collinear points force the whole line into $X_M$ (degree $\le2$, three values).
* **Prop. 8.2.**
  * $g^{-1}g'=\pm(I+n)$ with $n=su\bar u^T$.
  * First moment by line counting: $\#(\ell\cap\mathcal S_N)\le4N/(|u||w|)$ for step $<2N$.
  * The second-moment lower bound comes from the family $mE_{11}$, using $(2N-3)(4N-7)\ge2(2N-4)^2$ (→ **M9**).
* **Cor. 8.3.** ✓

**Numerics.** For every $M$ with $\det M\notin\{0,4\}$ and every pair $g_1\ne g_2\in X_M$, I tested
$\det(g_1-g_2)\ne0$. This is stronger than "no collinear triples". There were no failures over $6.6\cdot10^5$ to
$4.3\cdot10^8$ pairs per $N$ ($N=10,14,20,28,36,44$). For $\det M\in\{0,4\}$ such pairs exist in quantity, as the
theory predicts.

---------------------------------------------------------------------------------------------------------------------

## 4. Issue list

### Fatal

None.

### Serious

* **S1. Lemma 4.2(2) was only a sketch** (CONSTRUCTOR l.330–375, self-tagged "sketched"). It is load-bearing: it is the
  only verification of the hypotheses of the single deep citation, LP do not prove (A) for indefinite cones (§1.3), and
  F3, C1, C2 and Cor. 6.3 all depend on it. As written:
  * the overlap, A3 and A4 claims are $O(\cdot)$ statements resting on unquantified "bi-Lipschitz" facts;
  * A1 uses an unquantified inverse-function step;
  * the existence of the partition functions $\Xi_a$ is asserted.

  **Status: CLOSED by §2 of this report.** §2 gives a complete proof with explicit constants: $C_1=1/200$,
  $C_3=126$, overlap $\le3.4\cdot10^6$, A3 count $\le(1+7229C_2)^2$, uniform $\|\Xi_a\|_1\sim1$, for
  $\delta\le10^{-4}$. The sketch's ideas were correct. **Fix:** replace the sketch by §2, or cite this report.

### Minor

* **M1.** Lemma 4.2(1) says $E_0$ "satisfies LP's nondegeneracy condition $|(D^2F)v|\ge c_0|v|$". LP print
  $|\langle u,D^2F\,u\rangle|\ge c_0|u|^2$, which **fails** for $E_0$: $u=(1,0)$ gives 0. The operative hypothesis is
  GO's "non-vanishing Gaussian curvature", which holds. **Fix:** quote LP exactly and note the misprint, or delete the
  clause.
* **M2.** Citation precision about (A):
  * GO's claim that (A) is "identical to [LP]" is inexact (LP's consistency is over centres only, and the
    angular-separation item has a ≥/≤ typo);
  * LP only *assert* (A) for conical surfaces;
  * Oh v2's statement carries a parameter $c$ ($\mathcal M_{c\delta}$, constant $\lesssim_{\epsilon,c}$), which
    CONSTRUCTOR's comparison omits.

  None of this creates a gap, because GO's (stronger) version is the one verified. **Fix:** one sentence in §4.1.
* **M3.** A1 read literally ("for each $a\in S$") is false for every truncated cone (§1.4). It must be read at centres
  $a\in\mathcal M_\delta$, which is how CONSTRUCTOR's construction (mid-height, pulled into $E_0'$) works. **Fix:**
  state this reading explicitly.
* **M4.** (4.1) "$\le0.79$" is false at $N=N_0=720$ (the sum is 0.7915); "<1" holds. **Fix:** write "$<0.8$", or use
  the exact identity $\det(x-y)=\det w+u_nu_r$, which gives $\le9/16$ for all $N$ and removes the $N$-dependence of
  (4.1).
* **M5.** Prop. 4.7's $N_0=40C_*$ must also guarantee $5N^{-2}\le\delta_0$ (Prop. 4.3) and $N\ge N_1(\Lambda)$
  (Lemma 4.6). With §2's constants, $\delta_0=10^{-4}/171$ and $N_0\ge2925$. Small $N$ are trivial.
* **M6.** Prop. 7.5's "shrink the sub-box parameters in (4.1) by $4^{-n}$" leaves the term $50C_*^2/N^2$ (from
  $\ell_n^2$; the normal side is not cut) unshrunk. For $n\ge4$ this needs $N\ge N_0(n)\asymp2^n$, or cutting the
  normal side as well. It is harmless, since constants may depend on $\Gamma$, and it disappears with the sharp
  identity of M4: then $(5/16)16^{-n}+(1/4)4^{-n}<4^{1-n}$.
* **M7.** Cor. 7.6 attributes the reduction to "Takeuchi's characterization". What is used is the definition of
  arithmetic Fuchsian groups (commensurability with some $\iota_1(\mathcal O^1)$) plus "cocompact $\iff B$ division"
  (Katok Ch. 5). Takeuchi (1975) is a trace criterion and is not needed. **Fix:** cite the definition (Katok §5.2) and
  Takeuchi only as background.
* **M8.** Cor. 7.6: "non-cocompact arithmetic groups ... get $N^{13/3+o(1)}$". Only the upper bound
  $\ll N^{13/3+\varepsilon}$ is proved; the lower bound is $N^4$. **Fix:** write "$\ll_\varepsilon N^{13/3+\varepsilon}$".
* **M9.** Prop. 8.2's lower bound $\frac83(2N-4)^3$ uses integer ranges $|a|,|m-a|\le N-2$, so it needs integer
  $N\ge3$. **Fix:** write $\lfloor N\rfloor$.
* **M10.** Cosmetic slack, with no effect: Prop. 4.7 over-cuts the middle sides ($\lceil8C_*\rceil$ pieces of a side
  $\le6.8\delta^{1/2}$) and the long side, and Lemma 3.2's count of dyadic classes is generous.

---------------------------------------------------------------------------------------------------------------------

## 5. Independent checks (all in `code/auditor1/`)

| script | what it checks | exact? | result |
|---|---|---|---|
| `geom_aud.py` Part E | every identity used in §2: (E1)–(E6), $R$-properties, $\det\le|\cdot|^2/2$, curvature, failure of LP's printed condition | yes (sympy) | all OK |
| `geom_aud.py` Part N | A1 ($C_1=1/200$), A2 covering (worst case over centres), overlap (grid centre set), A3, A4 (intersecting pairs, random middle bases), Lipschitz constants, (4.1) and the sharp identity, for $\delta=10^{-2}$ to $10^{-8}$ | float64, evidence | consistent with §2; $\delta$-independent |
| `lattice_aud.c energy N` | $E(\mathcal S_N)$; $\max r$; generic $X_M$ have no pair with $\det(g_1-g_2)=0$; Lemma 5.1 with $T=\max_{n\le13N^4}\tau(n)$ (divisor sieve) | yes (int64) | $E$ matches the constructor at $N=10,14,20,28,36$ and KILLER at $N=25,40,50$ (114,881,748; 786,888,180; 1,955,586,372); 0 generic violations up to $N=44$ |
| `lattice_aud.c xcount N L` | $\#X''$ by direct $\sigma$-search (pruned by $\|u\|^2<NL$), $\#X_{BK}$ by (6.22), $X''\subset X_{BK}$, Lemma 3.3 bound | yes | 0 violations; ratios 1.7–5.6 versus 4352 |
| `lattice_aud.c spacing N` | Lemma 3.4 for all pairs with $\det(A-B)=0$ (and the transposed form); exact $\sigma$ | yes | 0 violations; equality attained |
| `quat_aud.py` | Hilbert symbols; anisotropy; $\iota$ multiplicative; independent $\#\Gamma_N$, $E(\Gamma_N)$; $\min|\mathrm{nrd}(\gamma-\gamma')|$; collinearity | yes | matches `qenergy.c`; min is 2; 0 collinear |
| constructor code, re-run (binaries built in `/agent/work/sl2energy/auditor1/cbuild/`) | `identities.py`; `xcount 60 0.5`, `rcheck 14 1`, `qenergy 40 3`, `qenergy 40 7` | — | `ALL IDENTITIES OK`; outputs byte-identical to the constructor's raw logs `/agent/work/sl2energy/constructor/{xcount,rcheck,qenergy}_run1.txt` |

**Reproduce** (from `targets/sl2-energy/code/auditor1/`):

```bash
python3 geom_aud.py                        # about 3.5 min; log: runs/geom_aud_run1.txt
gcc -O2 -o lattice_aud lattice_aud.c -lm
for N in 10 14 20 28 36 44 25 40 50; do ./lattice_aud energy $N; done      # N=50 needs about 2 GB RAM
for p in "30 21" "30 10" "30 5" "64 16" "64 8" "125 25" "125 11" "216 36" "216 15" "343 49"; do ./lattice_aud xcount $p; done
for N in 12 20 30; do ./lattice_aud spacing $N; done                      # log: runs/lattice_aud_run1.txt
python3 quat_aud.py                        # about 10 s; log: runs/quat_aud_run1.txt
```

A caveat already noted by KILLER applies: at every computable $N$, $X''(1/3)$ is most of $\mathcal S_N$ (88% at
$N=343$). The numerics test the lemmas' inequalities and identities, not the asymptotic regime of the layers.

---------------------------------------------------------------------------------------------------------------------

## 6. Residual risks (not errors in CONSTRUCTOR)

1. **Internal proof of the cited theorem.** The internal correctness of GO Thm 1.2 was not re-verified (refereed,
   published). Its v3 proof is a sketch referring to §2, and the full single-author proof is Oh v2 §2. The cited
   statement, its hypotheses and the hypothesis check are verified here.
2. **Classical citations.** Borel–Harish-Chandra/Godement cocompactness and the Haar-measure count are standard and
   cited, not re-derived.
3. **Published text not accessed.** Version agreement between v3 and the journal is inferred from the arXiv journal
   reference.
4. **Explicit constants.** The constants in §2 are deliberately crude, chosen for provability, and the numerics show
   large slack. Nothing depends on their size.
