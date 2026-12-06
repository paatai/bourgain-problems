# besicovitch-52 — CONSTRUCTOR report on claim C1

Role: CONSTRUCTOR, first pass. KILLER\*/LIT\* files were not read. Date: 2026-12-05.
Sources (arXiv source files, page scans of Bourgain GAFA 1991) were saved under `/agent/work/bes52c/` and
`/agent/work/bes52/`. The exact-arithmetic check script is `/agent/work/bes52c/code/kz_lemma38_check.py`; it is outside the repo.
Tags: **PROVED** means a complete proof is given in this file. **CITED** gives the exact reference, statement number
and version. **FAILED** means the source or route does not work as stated. **NUMERICAL** means a machine check of
arithmetic only. Every cited statement below was compared with the source text; hypotheses are quoted.

---------------------------------------------------------------------------------------------------------------------

## 0. Verdict and return summary

**Is C1 proved from refereed inputs? YES, subject to the qualifications Q1 and Q2 below and to the five audit
points in §6.**

**Theorem 5.1 (C1).** Let $\gamma$ be the $O(5)$-invariant Borel probability measure on $G(5,2)$ and
$\mathcal N f(L)=\sup_{x\in\mathbb R^5}\int_{x+L}|f|\,d\mathcal H^2$.

1. For every $p>3$ there is $C_p<\infty$ with $\|\mathcal Nf\|_{L^p(G(5,2),\gamma)}\le C_p\|f\|_{L^p(\mathbb R^5)}$ for
   every lower semicontinuous (in particular every continuous) $f\ge 0$ vanishing outside $B(0,1)$. For an arbitrary
   Borel $f\ge0$ vanishing outside $B(0,1)$ the same bound holds with the upper integral $\int^*(\mathcal Nf)^p\,d\gamma$.
2. (Global form.) For every $p>3$, $\mathcal N_{\rm disc}f(L)=\sup_x\int_{x+(L\cap B(0,1))}|f|\,d\mathcal H^2$ satisfies
   $\|\mathcal N_{\rm disc}f\|_{L^p(\gamma)}\le C_p'\|f\|_{L^p(\mathbb R^5)}$ for all $f\in C_c(\mathbb R^5)$.
3. Let $E\subset\mathbb R^5$ be any set and $\mathcal V\subset G(5,2)$ any set with $\gamma^*(\mathcal V)>0$. Suppose
   that for each $L\in\mathcal V$ some translate $x_L+L$ meets $E$ in a set of positive outer $\mathcal H^2$-measure
   (e.g. $E\supset x_L+(L\cap B(0,1))$). Then $|E|^*>0$. In particular every (5,2)-Besicovitch set has positive outer
   Lebesgue measure, and positive Lebesgue measure if it is measurable.

**Q1 (the refereed input and its misprints).** The only non-elementary input is

> [KZ] N. Katz, J. Zahl, *A Kakeya maximal function estimate in four dimensions using planebrushes*,
> Rev. Mat. Iberoam. 37 (2021), no. 1, 317–359, doi:10.4171/RMI/1219.
> The published content equals arXiv:1902.00989 **v2** (the Thanks section thanks "the anonymous referees").

From it I use **eq. (111) of Lemma 40** and **Proposition 11** (arXiv numbering; the journal numbers by section,
e.g. arXiv Lemma 38 = journal "Lemma 7.1" according to the authors' v3 comment). Through these I also rely on
the refereed results [KZ] uses (Wolff 1995; Łaba–Tao 2001; the trilinear part of Guth–Zahl 2018; Katz–Rogers 2018
or Zahl 2018).
- The published proof of (111) contains misprints, listed in App. B. The authors corrected the three that matter
  in arXiv v3 (4 Sep 2025, unrefereed). The corrections change no step of the argument (§3.3).
- The chain also passes through one step that [KZ] state without proof: Proposition 32 ⟹ Proposition 37 ("nearly
  identical" to Proposition 14), which lies behind Proposition 34. I checked that its exponents close, with a factor
  $r^{-2/3}\ge1$ to spare (§3.3, item 7). I did not reconstruct its other details (anisotropic rescaling of cubes,
  preservation of planiness); they are on the audit list.
- I re-checked all the arithmetic of that proof: App. A, NUMERICAL.
- The published main theorem of [KZ] (Theorem 2, $d=3.0598$) is FAILED as stated. Its proof uses a false step (§3.3).
  **It is not used here.**

**Q2 (novelty red flag).** Li (arXiv:2610.33734 v2, 1 Dec 2026, unrefereed) states the lift (his Theorem 1.4) and
applies it in $\mathbb R^3$. He draws no (5,2) conclusion from the known $\mathbb R^4$ estimates, and calls Oberlin's
range $(1+\sqrt2)^{k-1}+k>n$ "the best result so far" (his line 76).
- The ingredient here that is (to my knowledge) new is the conversion in §4. It turns the cardinality factor
  $(\delta^3|\mathbb T|)^{b}$ in [KZ] (111) into a strong-type $L^p\to L^p$ Kakeya maximal estimate with $\alpha<1$.
- An independent second route (§4.7) needs only the unweighted Theorem-2-type form, through an $L^D\to L^1$ version of
  the lift.
- The literature must be searched before anything is claimed outside the project (§7).

**Exact chain of cited theorems** (all refereed; details and versions in §5.2):

1. [KZ] Theorem 15, Assertion RT(3,2,1/2) (Wolff's hairbrush; proof given in [KZ] §3.1). Then RT is monotone in $b$,
   and [KZ] Proposition 14 (hypothesis read as $b\ge(d-1)/3$, App. B1) gives TE(3,2,2/3).
2. [KZ] Lemma 38, first conclusion, iterated as in [KZ] Lemma 40. Its inputs are [KZ] Lemma 33, Proposition 34 (which
   [KZ] derive from Propositions 37 and 32; the step 32 ⟹ 37 is omitted there, §3.3 item 7), and Corollaries 18 and
   20. Corollary 18 comes from [KZ] Theorem 17 = Łaba–Tao, Rev. Mat. Iberoam. 17 (2001)
   375–407, Theorem 1.2. Corollary 20 comes from [KZ] Theorem 19 = Guth–Zahl, Proc. LMS 117 (2018) 192–220, Proposition
   `techVersion3lin`, combined with the polynomial Wolff axioms for direction-separated tubes (Katz–Rogers, GAFA 28
   (2018) 1706–1716, or Zahl, GAFA 28 (2018) 1131–1181).
3. Result: **[KZ] eq. (111)**, Assertion TE$(4-\alpha_*-\varepsilon,\tfrac{75}{28},1-\tfrac{\alpha_*}{3})$ for every
   $\varepsilon>0$, where $\alpha_*=\frac{257-\sqrt{17665}}{128}$.
4. **[KZ] Proposition 11** (the two-ends reduction).
5. Lemmas A, B, B′, C (this file, §4) give (★)$_{p,\alpha}$ with $\alpha<1$ for every $p>3$.
6. Theorem 2.8 (the Bourgain–Oberlin lift, re-proved in full here) and Theorem 2.11 (positivity) give Theorem 5.1.

Standard tools only otherwise: Plancherel and the Fourier slice theorem, Riesz–Thorin, uniqueness of invariant
probability measures on homogeneous spaces of compact groups, Vitali–Carathéodory, regularity of outer measures.

**The five points an auditor must check** are stated in §6.

---------------------------------------------------------------------------------------------------------------------

## 1. Conventions and normalizations

- $|\cdot|$ is Lebesgue measure. $B(x,r)$ is the open ball. $v_k=|B^k(0,1)|$.
  Fourier transform: $\hat f(\zeta)=\int f(x)e^{-2\pi i x\cdot\zeta}dx$.
- $\sigma$ is the normalized (probability) surface measure on $S^3$ or $S^4$. For $\xi\in S^4$, $S(\xi^\perp)=S^4\cap\xi^\perp\cong S^3$,
  and $\sigma_\xi$ is its normalized surface measure. $\gamma$ is the unique $O(5)$-invariant Borel probability measure on $G(5,2)$.
- **Tubes in $\mathbb R^4$.** For $\omega\in S^3$, $a\in\mathbb R^4$ and $0<r\le1$, let
  $T^\omega_r(a)=\{x:\operatorname{dist}(x,[a,a+\omega])<r\}$. Then
  $|T^\omega_r(a)|=v_3r^3+v_4r^4\in[v_3r^3,(v_3+v_4)r^3]$. These are exactly the "$\delta$-tubes" of [KZ] ("the
  $\delta$-neighborhood of a unit line segment in $\mathbb R^4$") and Oberlin's $\delta$-plates for planes of dimension
  1 ("the $\delta$ neighborhood ... of the intersection of $B(a,\frac12)$ with $L+a$").
- **Kakeya maximal function:** $M_\delta g(\omega)=\sup_{a\in\mathbb R^4}|T^\omega_\delta(a)|^{-1}\int_{T^\omega_\delta(a)}|g|$
  for $\omega\in S^3$.
  - $M_\delta g$ is even. It is lower semicontinuous, since each $\omega\mapsto\int_{T^\omega_\delta(a)}|g|$ is
    continuous by dominated convergence; hence it is Borel.
  - Its pushforward to $G(4,1)$ is Li's $\mathcal M^{4,1}_\delta$ up to constants: for ${\rm supp}\,g\subset B(0,1)$, a
    $\delta$-neighbourhood of a full line meets $B(0,1)$ inside two unit tubes, and Li normalizes by $\delta^{-3}$.
  - For a 4-dimensional subspace $W\subset\mathbb R^5$, the same object in $W$ (directions $S(W)$) is written $M^W_\delta$.
- **Plane operators on $\mathbb R^5$:** for $L\in G(5,2)$,
  $\mathcal Nh(L)=\sup_x\int_{x+L}|h|\,d\mathcal H^2$, $\ \widetilde{\mathcal N}h(L)=\sup_x|\int_{x+L}h\,d\mathcal H^2|$,
  $\ \mathcal N_{\rm disc}h(L)=\sup_x\int_{x+(L\cap B(0,1))}|h|\,d\mathcal H^2$.
  If $h$ vanishes outside $B(0,1)$ then $\mathcal Nh=\mathcal N_{\rm disc}h$. For such $h$ this is Bourgain's $f^*$
  (his (3.2), quoted in §2.1), Oberlin's $\mathcal N^2$ and Li's $\mathcal M^{5,2}$.
- **(5,2)-Besicovitch set:** a set $E\subset\mathbb R^5$ containing, for every $L\in G(5,2)$, a translate of the unit disc
  $L\cap B(0,1)$. This is weaker than containing a translate of every plane, so Theorem 5.1 covers both readings.
- **Numbers:** $\alpha_*=\frac{257-\sqrt{17665}}{128}=0.969455126\ldots$, $D_*=4-\alpha_*=3.030544873\ldots$,
  $b_*=1-\frac{\alpha_*}3=0.676848291\ldots=\frac{D_*-1}{3}$.
- $C$ denotes a constant that depends only on the displayed parameters and on fixed bump functions; it may change
  from line to line.

---------------------------------------------------------------------------------------------------------------------

## 2. Step (a): the lift

### 2.1 Exact quotations

**Bourgain**, *Besicovitch type maximal operators and applications to Fourier analysis*, GAFA 1 (1991) 147–187.
Transcribed from page images of the published article.

- p. 149: "Let $\xi\in S_2$ be a unit vector and $\delta>0$. By a $(\xi,\delta)$-tube in $\mathbb R^3$, we mean a cylinder
  $\tau$ of unit length in direction $\xi$ and of thickness $\delta$. [...] For $f$ a locally integrable function of
  $\mathbb R^3$, define $f^*_\delta(\xi)=\sup_\tau\frac1{|\tau|}\int_\tau f(x)dx$ (1.1) where the supremum refers to all
  $(\xi,\delta)$-tubes $\tau$ and $|\tau|$ stands for the measure of $\tau$, i.e. $|\tau|\sim\delta^2$. [...] In this
  section, we will obtain certain a priori bounds on the $f^*_\delta$, of the form
  $\|f^*_\delta\|_{L^p(S_2)}\le K_3(p,\delta)\|f\|_{L^p(\mathbb R^3)}$ (1.2)."
- p. 150: "(1.3) Inequality (1.2) is a local problem in the sense that there is no restriction in assuming that $f$ is
  supported by the unit ball in $\mathbb R^3$. The reader will easily verify this fact." ... "Thus
  $K_3(p,\delta)=O\big((\frac1\delta)^{\frac3p-1+\epsilon}\big)$ for $2\le p\le\frac73$. (1.9)"
- p. 160: "If $L$ is a $k$-plane in $\mathbb R^d$ and $f$ a bounded measurable function with bounded support, define
  $F(L)=\int_Lf(x)dx$ (3.1) [...] Consider the maximal function $f^*(L)=\sup_{x\in\mathbb R^d}F(x+L)$ (3.2) defined on the
  Grassmannian $G(d,k)$." The section opens: "a measurable set in $\mathbb R^4$ containing a translate of any 2-plane
  (or simply intersecting the translate in a set of positive 2-dimensional Lebesgue measure) has positive measure."
- p. 161: "PROPOSITION 3.3. There is an a priori inequality $\|f^*\|_{L^p_{G(4,2)}}\le c(p)\|f\|_p$ (3.4) for $p>2$ and
  assuming $f$ supported by the unit ball in $\mathbb R^4$."
  "(3.5) [...] Unfortunately, the proof is incorrect and although the statement is most likely true, the problem is
  open in general (the case $d\ge5$ is open, to the best of the author's knowledge)."
  "(3.6) In proving Proposition 3.3, we will rely on the $K_3(p,\delta)$ estimate (1.9) and standard Fourier transform
  techniques appearing in the study of Radon transforms."
  "Proof of Proposition 3.3: Take $2<p<\frac73$ and $f$ a bounded measurable function supported by the unit ball
  $B(0,1)$ of $\mathbb R^4$. Write $f=\sum_{j\ge0}f_j$ (3.7) where $f_j=(f*\varphi_j)-(f*\varphi_{j-1})$,
  $\varphi_j(x)=2^j\varphi(2^jx)$ and $\varphi\in\mathcal S(\mathbb R)$ satisfies $\hat\varphi=1$ on $B(0,1)$,
  ${\rm supp}\,\hat\varphi\subset B(0,2)$. (3.8) Fix $g=f_j$ and let $\delta=2^{-j}$. For a unit vector $\xi$, define a
  Radon transform $\bar g_\xi(x)=\int_0^1g(x+t\xi)dt$ for $x\in[\xi]^\perp$. (3.9) Let $\xi,\xi'$ be perpendicular unit
  vectors in $\mathbb R^4$. It follows from the definition of $g$ that
  $|\int_0^1\int_0^1g(x+t\xi+t'\xi')dtdt'|=|\int_0^1\bar g_\xi(x+t'\xi')dt'|\lesssim(|\bar g_\xi|)^*_\delta(\xi')$. (3.10)"
  (Misprints: $2^j\varphi(2^jx)$ should be $2^{4j}\varphi(2^jx)$, and $\mathcal S(\mathbb R)$ should be $\mathcal S(\mathbb R^4)$.)
- p. 162: "Consequently, also $g^*([\xi,\xi'])\lesssim(|\bar g_\xi|)^*_\delta(\xi')$. (3.11) Fixing $\xi\in S_3$, denote
  $S_\xi\simeq S_2$ the 2-sphere $S_3\cap[\xi]^\perp$. One has
  $\|g^*\|_{L^p(G_{4,2})}=\big(\int_{S_3}\int_{S_\xi}|g^*([\xi,\xi'])|^p\sigma_2(d\xi')\sigma_3(d\xi)\big)^{1/p}$ (3.12)
  where, by (1.9), applied in $[\xi]^\perp$, and (3.11)
  $\int_{S_\xi}|g^*([\xi,\xi'])|^p\sigma_2(d\xi')\lesssim(\frac1\delta)^{3-p+\epsilon}\int_{[\xi]^\perp}|\bar g_\xi|^pdx$. (3.13)
  Further $\int_{S_3}\int_{[\xi]^\perp}|\bar g_\xi|^pdx\,d\xi\lesssim\|g\|_\infty^{p-2}\cdot\int_{S_3}\int_{[\xi]^\perp}|\bar g_\xi|^2dx\,d\xi$ (3.14)
  where, taking into account the support of $\hat g=\hat f_j$,
  $\int_{S_3}\int_{[\xi]^\perp}|\bar g_\xi|^2dx\,d\xi\lesssim\delta\|g\|_2^2$ (3.15) (cf. the proof of (1.5) for this fact).
  Hence, (3.14) may be estimated by $\delta\cdot\|f\|_\infty^{p-2}\|f\|_2^2$ (3.16) and (3.12) is therefore bounded by
  $\delta^{1-\frac2p-\epsilon}\|f\|_\infty^{1-\frac2p}\|f\|_2^{\frac2p}$ (3.17) which is summable over $\delta=2^{-j}$,
  since $p>2$. This yields an estimate
  $\|f^*\|_{L^p(G_{4,2})}\le\sum_{j\ge0}\|f_j^*\|_{L^p(G_{4,2})}\le C_p\|f\|_\infty^{1-\frac2p}\|f\|_2^{\frac2p}$. (3.18)
  Hence, for $2<p<\frac73$, $\|f^*\|_{L^p(G_{4,2})}\le C_p\|f\|_{p,1}$. (3.19) Inequality (3.4) then follows from the
  results of [St] and interpolation."

In the notation of §2.3, (3.13) is the $\mathbb R^3$ analogue of (★)$_{p,\alpha}$ with $\alpha=3-p+\epsilon<1$. The
structure of the argument is exactly the lift proved in §2.4.

**Oberlin** (three preprints by R. Oberlin).

- arXiv:math/0512377 v1, *Bounds for Kakeya-type maximal operators associated with k-planes*, published in Math. Res.
  Lett. 14 (2007) 87–97 (I read the arXiv text).
  - Definition: "$\mathcal N^k[f](L)=\sup_{x\in\mathbb R^d}\int_{x+L}f(y)dy$" for $f$ supported in $B(0,1)$, and
    "$\mathcal M^k_\delta[f](L)=\sup_{a\in\mathbb R^d}\frac1{\mathcal L^d(L_\delta(a))}\int_{L_\delta(a)}f(y)dy$".
  - Remark: "A limiting and rescaling argument shows that if $\mathcal N^k$ is bounded for some $p<\infty$ from
    $L^p(\mathbb R^d)$ to $L^1(G(d,k))$, then $(d,k)$ sets must have positive measure."
  - Conjecture: "For $2\le k<d$, $p>\frac dk$, $1\le q\le kp$: $\|\mathcal N^kf\|_{L^q(G(d,k))}\lesssim\|f\|_{L^p(\mathbb R^d)}$."
    For (5,2) this asks for $p>5/2$; C1 ($p>3$) is a partial result.
  - Proposition `bourgainrecursive` (Proposition 3.1): "Suppose $k,p\ge2$ and that a bound for $\mathcal M^{k-1}_\delta$
    on $L^p(\mathbb R^{d-1})$ of the form
    $\|\mathcal M^{k-1}_\delta f\|_{L^p(G(d-1,k-1))}\lesssim\delta^{-\frac\alpha p}\|f\|_{L^p(\mathbb R^{d-1})}$ is known.
    Then if $\alpha\ge1$ we have the bound
    $\|\mathcal M^k_\delta f\|_{L^p(G(d,k))}\lesssim\delta^{-\frac{\alpha-1}p}\|f\|_{L^p(\mathbb R^d)}$ for
    $f\in L^p(\mathbb R^d)$. If $\alpha<1$ we have the bound $\|\mathcal N^kf\|_{L^p(G(d,k))}\lesssim\|f\|_{L^p(\mathbb R^d)}$
    for $f\in L^p(\mathbb R^d)$ supported on $B(0,1)$."
  - Introduced as: "We state a generalization of this result below, omitting a few details from the proof".
- arXiv:math/0511646 v1, *A recursive bound for a Kakeya-type maximal operator*. Same proposition, with
  $\delta^{-\frac{\alpha-1+\epsilon}p}$ in the case $\alpha\ge1$. It is introduced as: "It is proved using Bourgain's
  technique from Propositions 3.3 and 3.20 of [bg] [...] For completeness we will repeat the argument." The proof ends:
  "it only remains to show $\|f\|_{L^\infty}^{1-\frac2p}\|f\|_{L^2}^{\frac2p}\lesssim\|f\|_{L_p}$. This will hold under
  the additional assumption that $f$ is a characteristic function. Sacrificing an $\epsilon$ in the exponent, this is
  sufficient by interpolation. The proof of (negativealpha) is identical except that [...] we must sum to $\infty$
  [...]. This will converge in the end, by our assumption $\alpha<1$."
- arXiv:math/0610942 v1, *Two bounds for the x-ray transform*, Corollary `dksetcorollary`: "The Hausdorff dimension of
  every $(d,k)$ set is at least $d-\frac{d-k}{(1+\sqrt2)^k}$. Furthermore, $(d,k)$ sets have positive measure if
  $(1+\sqrt2)^{k-1}+k>d$." For $(d,k)=(5,2)$ the left side is $3+\sqrt2<5$, so (5,2) is not covered.

**Li**, arXiv:2610.33734, *On the positive Lebesgue measure of $(n,k,t)$-sets* (v1 24 Oct 2026, v2 1 Dec 2026;
unrefereed).

- Definitions (v2, lines 105–112): "$\mathcal M_\delta^{n,k}(f)(V)=\frac1{\delta^{n-k}}\sup_{x\in\mathbb R^n}\int_{\mathcal N_\delta(x+V)}|f|$"
  and "$\mathcal M^{n,k}(f)(V)=\sup_{x\in\mathbb R^n}\int_{x+V}|f|\,d\mathcal H^k$".
- Theorem 1.4 (v2, lines 235–244), introduced with "The idea follows the lifting argument of Bourgain [Bou91] and
  Oberlin [Obe05]": "Suppose $m,n,k$ are positive integers with $n-k=m$ and $k\ge2$. Let $t>k(n-k-1)+1$. Suppose that
  for some $0<\epsilon<t-k(n-k-1)-1$ and some $2\le p<\infty$, we have
  $\|\mathcal M^{m+1,1}_\delta(g)\|_{L^p(G(m+1,1))}\lesssim\delta^{-\epsilon/p}\|g\|_{L^p(\mathbb R^{m+1})}$,
  ${\rm supp}\,g\subset B(0,1)$. Then we have $\|\mathcal M^{n,k}(f)\|_{L^p(\mu)}\lesssim\|f\|_{L^p(\mathbb R^n)}$,
  ${\rm supp}\,f\subset B(0,1)$, where $\mu$ is a $t$-dimensional Frostman measure on $G(n,k)$."
  v1 has the same statement without the two support clauses.
- The next lines in Li: "Since the quantitative Kakeya estimate in $\mathbb R^3$ holds, we have the following sharp
  result when $n=4$, $k=2$. Corollary: $(4,2,t)$-sets have positive measure if $t>3$." No $\mathbb R^4$ application is
  stated.

### 2.2 Status of the published lifts

- Bourgain's Proposition 3.3 is CITED as the model. Its proof is complete modulo routine details (the $L^2$ fact
  (3.15) is "cf. the proof of (1.5)"; restricted type is upgraded by interpolation). It is for $(4,2)$ only.
- Oberlin math/0512377 v1 (the preprint of the MRL paper; I did not see the journal text), proof of Proposition 3.1:
  **FAILED as written** at one step.
  - Lines 525–531 use sharp cutoffs, "$\hat\phi_0=\chi_{B(0,1)}$, and $\hat\phi_j=\chi_{B(0,2^j)}-\chi_{B(0,2^{j-1})}$",
    and then claim "$\|(f_j)_\xi(y)\|_{L^\infty_{\xi,y}}\lesssim\|f\|_{L^\infty(\mathbb R^d)}$ uniformly in $j$".
  - With sharp cutoffs the kernels are not uniformly in $L^1$. The X-ray transform of $f_j$ is the convolution, in
    $\xi^\perp$, of the bounded function $Xf(\xi,\cdot)$ with the X-ray transform of $\phi_j$, which is a sharp-annulus
    kernel in $\mathbb R^{d-1}$ with $L^1$ norm growing in $j$. So the uniform bound does not follow.
  - The proposition itself is true: math/0511646 v1 uses smooth cutoffs, and Lemma 2.5 below is the repaired step.
- Oberlin math/0511646 v1 is unpublished as far as I know. Its proof is essentially complete. The last step goes
  through restricted type plus interpolation, so the conclusion is at exponents in an open range.
- Li Theorem 1.4 is unrefereed and **not used**. Its v2 proof has a gap that can be repaired. Lines 1089–1090 read "by
  the rapid decay of $g$ outside $B(0,2)$, we may apply (maximal\_hypothesis) up to an error term". But the hypothesis
  is assumed only for ${\rm supp}\,g\subset B(0,1)$, while the $(k-1)$-plane transform of $f_j$ is not compactly
  supported. Lemma 2.1 (local implies global) together with the tail split in Lemma 2.7 repairs it.
- **Conclusion:** the lift is re-proved in full in §2.4. Only its idea is attributed to Bourgain and Oberlin.

### 2.3 The $\mathbb R^4$ hypothesis, stated precisely

**(★)$_{p,\alpha}$** (global, strong type, same exponent). There is $C_\star<\infty$ such that for all $0<\delta\le1$ and
all $g\in L^p(\mathbb R^4)$:
$$\|M_\delta g\|_{L^p(S^3,\sigma)}\le C_\star\,\delta^{-\alpha/p}\,\|g\|_{L^p(\mathbb R^4)}.$$

The five specifications asked for in step (a):

- **Normalization:** averages over the open $\delta$-neighbourhood of a unit segment (§1). Infinite-line versions
  normalized by $\delta^{-3}$ (Li) and diameter-1 plates (Oberlin) are equivalent up to absolute constants for
  ${\rm supp}\,g\subset B(0,1)$.
- **Measure on directions:** normalized $\sigma$ on $S^3$, equivalently the invariant probability measure on $G(4,1)$
  ($M_\delta g$ is even).
- **Form:** $L^p\to L^p$ with the same $p$, for the $L^p$ conclusion. A mixed hypothesis $L^q(\mathbb R^4)\to L^r(S^3)$ with
  $r\le q$ also lifts (Theorem 2.8), and the case $r=1$ already gives positivity (§4.7).
- **Global vs local:** equivalent (Lemma 2.1, which is Bourgain's (1.3)).
- **Range:** $2\le p<\infty$, needed for the interpolation in Lemma 2.6; and $\alpha<1$ strictly, needed for the dyadic
  sum.

**Necessary condition (PROVED):** (★)$_{p,\alpha}$ forces $\alpha\ge 4-p$. Test $g=1_{B(0,\delta)}$: then
$M_\delta g\ge c\delta$ everywhere, while $\|g\|_p\approx\delta^{4/p}$. Hence $\alpha<1$ is possible only for $p>3$, which is
the source of "p > 3" in C1.

### 2.4 The lift: statement and complete proof

**Lemma 2.1 (localization; Bourgain's (1.3)).** [PROVED] Let $0<\delta\le1$, $1\le p<\infty$, and suppose
$\|M_\delta g\|_{L^p(S^3)}\le A\|g\|_p$ whenever ${\rm supp}\,g\subset B(0,1)$. Then $\|M_\delta g\|_{L^p(S^3)}\le 8^4A\|g\|_p$
for all $g\in L^p(\mathbb R^4)$. The same holds in any 4-dimensional subspace $W$, with the same constants.

*Proof.* Let $\mathcal Q$ be the grid of half-open cubes of side $1/2$.
1. Each $Q\in\mathcal Q$ lies in a ball of radius $1/2<1$. Since $M_\delta$ commutes with translations, the hypothesis
   applies to $g1_Q$.
2. A tube $T^\omega_\delta(a)$ has diameter $\le1+2\delta\le3$, so it lies in a closed cube of side 3, which meets at most
   $7^4\le8^4$ cubes of $\mathcal Q$.
3. Hence $|T|^{-1}\int_T|g|=\sum_{Q\cap T\neq\emptyset}|T|^{-1}\int_T|g|1_Q\le8^4\max_QM_\delta(g1_Q)(\omega)$. So
   $M_\delta g(\omega)^p\le 8^{4p}\sum_QM_\delta(g1_Q)(\omega)^p$.
4. Integrating: $\|M_\delta g\|_p^p\le8^{4p}A^p\sum_Q\|g1_Q\|_p^p=8^{4p}A^p\|g\|_p^p$. For $W$, transport by an isometry. ∎

**Lemma 2.2 (fat tubes).** [PROVED] For $0<\delta\le r\le1$ and locally integrable $G\ge0$ on $\mathbb R^4$:
$M_rG\le C_0M_\delta G$ pointwise, with $C_0=375(v_3+v_4)/v_3$.

*Proof.*
1. Write $z\in T^\omega_r(a)$ as $z=a+s\omega+v$ with $v\perp\omega$. Then $s\in(-r,1+r)\subset[-1,2]$ and $|v|<r$.
2. Let $\{v_k\}$ be a maximal $\delta/2$-separated subset of $\omega^\perp\cap B(0,r)$. By volume, there are at most
   $(4r/\delta+1)^3\le125(r/\delta)^3$ points.
3. Choose $s_0\in\{-1,0,1\}$ with $s\in[s_0,s_0+1]$, and $k$ with $|v-v_k|<\delta/2$. Then $z\in T^\omega_\delta(a+s_0\omega+v_k)$.
4. So $T^\omega_r(a)$ is covered by $375(r/\delta)^3$ tubes $T^\omega_\delta$, and
   $\int_{T_r}G\le375(r/\delta)^3(v_3+v_4)\delta^3M_\delta G(\omega)$. Divide by $|T_r|\ge v_3r^3$. ∎

**Lemma 2.3 (fibration of $\gamma$).** [PROVED from CITED standard uniqueness] For every Borel $F\ge0$ on $G(5,2)$,
$$\int_{G(5,2)}F\,d\gamma=\int_{S^4}\int_{S(\xi^\perp)}F(\mathrm{span}(\xi,\omega))\,d\sigma_\xi(\omega)\,d\sigma(\xi),$$
and for Borel $\Phi\ge0$ on $S^4$: $\int_{S^4}\int_{S(\xi^\perp)}\Phi(\omega)\,d\sigma_\xi(\omega)\,d\sigma(\xi)=\int_{S^4}\Phi\,d\sigma$.

*Proof.*
1. On the Stiefel manifold $V_2=\{(\xi,\omega):\xi\perp\omega\}$, the iterated integral is a positive normalized
   functional. It is continuous in $\xi$ for continuous integrands, using local continuous choices of isometries
   $\mathbb R^4\to\xi^\perp$.
2. It is $O(5)$-invariant. For $g\in O(5)$, substitute $\xi'=g\xi$ (invariance of $\sigma$); then $\omega\mapsto g\omega$
   maps $S(\xi^\perp)$ isometrically onto $S(\xi'^\perp)$ and carries $\sigma_\xi$ to $\sigma_{\xi'}$.
3. The $O(5)$-invariant probability measure on the homogeneous space $V_2=O(5)/O(3)$ is unique. This is standard: it
   is the pushforward of Haar measure on $O(5)$; for $G(n,m)$ see Mattila, *Geometry of Sets and Measures in Euclidean
   Spaces* (1995), Ch. 3.
4. Pushing forward by $(\xi,\omega)\mapsto\mathrm{span}(\xi,\omega)$ gives an invariant probability on $G(5,2)$, i.e. $\gamma$.
   Likewise the pushforward by $(\xi,\omega)\mapsto\omega$ is $\sigma$.
5. Borel integrands follow by monotone class. ∎

**Littlewood–Paley pieces (smooth).**
- Fix a radial, radially nonincreasing $\phi\in C_c^\infty(\mathbb R^5)$ with $0\le\phi\le1$, $\phi=1$ on
  $\overline{B(0,1)}$ and ${\rm supp}\,\phi\subset B(0,2)$.
- Let $\psi_0=\phi$, and for $j\ge1$ let $\psi_j(\zeta)=\phi(2^{-j}\zeta)-\phi(2^{-j+1}\zeta)$. Then $0\le\psi_j\le1$,
  ${\rm supp}\,\psi_j\subset\{2^{j-1}\le|\zeta|\le2^{j+1}\}$, and $\sum_{j\le J}\psi_j=\phi(2^{-J}\cdot)$.
- Let $K_j=\psi_j^\vee$. For $j\ge1$, $K_j(x)=2^{5j}\Psi(2^jx)$ with $\Psi=(\phi-\phi(2\cdot))^\vee\in\mathcal S$, so
  $\|K_j\|_1=\|\Psi\|_1$ for all $j\ge1$.
- For $f\in L^1$ vanishing outside $B(0,1)$, put $f_j=K_j*f$. Then $f_j\in\mathcal S(\mathbb R^5)$ because
  $\hat f_j=\psi_j\hat f\in C_c^\infty$.
- X-ray transform: $Xh(\xi,y)=\int_{\mathbb R}h(y+t\xi)\,dt$ for $\xi\in S^4$, $y\in\xi^\perp$. On the bundle
  $\mathcal E=\{(\xi,y)\}$ use $d\nu=dy\,d\sigma(\xi)$.

**Lemma 2.4 (X-ray $L^2$ identity).** [PROVED] For $h\in\mathcal S(\mathbb R^5)$:
(a) $\widehat{Xh(\xi,\cdot)}(\eta)=\hat h(\eta)$ for $\eta\in\xi^\perp$ (Fourier transform on $\xi^\perp$);
(b) $\int_{S^4}\int_{\xi^\perp}|Xh(\xi,y)|^2dy\,d\sigma(\xi)=\frac{|S^3|}{|S^4|}\int_{\mathbb R^5}|\hat h(\zeta)|^2|\zeta|^{-1}d\zeta$,
where $\frac{|S^3|}{|S^4|}=\frac{2\pi^2}{8\pi^2/3}=\frac34$.

*Proof.*
1. (a) is Fubini, since $z\cdot\eta=y\cdot\eta$ for $z=y+t\xi$ and $\eta\perp\xi$.
2. For (b), Plancherel on $\xi^\perp$ gives $\int_{\xi^\perp}|Xh|^2=\int_{\xi^\perp}|\hat h|^2$.
3. For Borel $G\ge0$, polar coordinates in $\xi^\perp$ give
   $\int_{\xi^\perp}G=|S^3|\int_0^\infty r^3\int_{S(\xi^\perp)}G(r\theta)d\sigma_\xi(\theta)dr$.
4. Integrate in $\xi$ and use the second identity of Lemma 2.3:
   $\int_{S^4}\int_{\xi^\perp}G=|S^3|\int_0^\infty r^3\int_{S^4}G(r\theta)d\sigma(\theta)dr=\frac{|S^3|}{|S^4|}\int_{\mathbb R^5}G(\zeta)|\zeta|^{-1}d\zeta$. ∎

**Lemma 2.5 ($L^\infty$ bound; the step that needs smooth cutoffs).** [PROVED] If $f$ vanishes outside $B(0,1)$, then
$\sup_{\xi,y}|Xf_j(\xi,y)|\le2\|K_j\|_1\|f\|_\infty$, which is $2\|\Psi\|_1\|f\|_\infty$ for $j\ge1$.

*Proof.* $|Xf_j(\xi,y)|\le\int|K_j(w)|\int_{\mathbb R}|f(y-w+t\xi)|\,dt\,dw\le\|K_j\|_1\cdot2\|f\|_\infty$, because every line
meets $B(0,1)$ in a chord of length $\le2$. ∎

**Lemma 2.6 (X-ray $L^q$ bound).** [PROVED; Riesz–Thorin CITED, standard] For $2\le q<\infty$, $j\ge1$ and $f\in C(\mathbb R^5)$
vanishing outside $B(0,1)$:
$$\int_{S^4}\|Xf_j(\xi,\cdot)\|_{L^q(\xi^\perp)}^q\,d\sigma(\xi)\le\tfrac32\,(2\|\Psi\|_1)^{q-2}\,2^{-j}\,\|f\|_q^q.$$

*Proof.*
1. $L^2$: by Lemma 2.4 and $|\zeta|^{-1}\le2^{1-j}$ on ${\rm supp}\,\psi_j$, $\|Xf_j\|_{L^2(\nu)}^2\le\frac34\,2^{1-j}\|\psi_j\hat f\|_2^2\le\frac32\,2^{-j}\|f\|_2^2$.
2. $L^\infty$: Lemma 2.5.
3. Apply Riesz–Thorin with $\theta=2/q$ to the linear map $f\mapsto Xf_j$, from functions on $B(0,1)$ to functions on
   $(\mathcal E,\nu)$. This first gives the bound for simple $f$.
4. For continuous $f$: approximate uniformly by simple $f_n$. Then $Xf_{n,j}\to Xf_j$ uniformly by Lemma 2.5, and Fatou
   gives the bound. ∎

**Lemma 2.7 (local constancy and tails).** [PROVED] For every $N$ there is $C_N$ such that for all $j\ge1$, all
$f\in C(\mathbb R^5)$ vanishing outside $B(0,1)$, all $\xi\in S^4$ and all $\omega\in S(\xi^\perp)$:
$$\widetilde{\mathcal N}f_j(\mathrm{span}(\xi,\omega))\le C\,M^{\xi^\perp}_{2^{-j}}(G_{j,\xi})(\omega)+C_N2^{-jN}\|f\|_1,\qquad
G_{j,\xi}:=|Xf_j(\xi,\cdot)|\,1_{B(0,4)\cap\xi^\perp}.$$

*Proof.* Write $H=Xf_j(\xi,\cdot)$, a function on $\xi^\perp\cong\mathbb R^4$.

1. **Plane integral as a line integral.** Every translate of $L=\mathrm{span}(\xi,\omega)$ is
   $\{y+u\omega+t\xi\}$ with $y=x'\in\xi^\perp$. By Fubini, $\int_{x+L}f_j\,d\mathcal H^2=\int_{\mathbb R}H(x'+u\omega)\,du$.
2. **Local constancy.** By Lemma 2.4(a), $\hat H$ is supported in $\{|\eta|\le2^{j+1}\}$. Take $\chi\in C_c^\infty(\mathbb R^4)$
   with $\chi=1$ on $B(0,2)$ and set $\chi_j=\chi(2^{-j}\cdot)$. Then $H=H*\check\chi_j$ with
   $\check\chi_j(w)=2^{4j}\check\chi(2^jw)$ (both sides are continuous, integrable, and have the same Fourier transform).
3. Hence $\int_{\mathbb R}H(x'+u\omega)du=\int H(z)k(x'-z)dz$ with $k(v)=\int_{\mathbb R}\check\chi_j(v+u\omega)du$, and
   $$|k(v)|\le2^{3j}\int_{\mathbb R}|\check\chi(2^jv+s\omega)|ds\le C_N2^{3j}(1+2^j\operatorname{dist}(v,\mathbb R\omega))^{-N}.$$
4. **Tail.** Split $|H|=G_{j,\xi}+R$ with $R=|H|1_{|y|\ge4}$. For $|z|\ge2$,
   $|f_j(z)|\le\|f\|_1\sup_{|w|\ge|z|/2}|K_j(w)|\le C_N\|f\|_12^{(5-N)j}|z|^{-N}$. For $y\perp\xi$ with $|y|\ge2$ we have
   $|y+t\xi|^2=|y|^2+t^2$, so $|H(y)|\le C_N\|f\|_12^{(5-N)j}|y|^{1-N}$. Therefore $\|R\|_{L^1(\xi^\perp)}\le C_N\|f\|_12^{(5-N)j}$
   for $N>5$, and the tail contributes at most $C_N2^{3j}\|R\|_1\le C_N\|f\|_12^{(8-N)j}$.
5. **Main part.** Let $\ell=x'+\mathbb R\omega$ and $A_m=\{z\in B(0,4):\operatorname{dist}(z,\ell)<2^{m-j}\}$, $m\ge0$.
   - If $r=2^{m-j}\le1$: $A_m$ lies in the $r$-neighbourhood of the segment $\ell\cap B(0,5)$, which has length $<10$.
     So $A_m\subset\bigcup_{i=1}^{10}T^\omega_r(a_i)$ and $\int_{A_m}G_{j,\xi}\le10(v_3+v_4)r^3M_rG_{j,\xi}(\omega)$.
     By Lemma 2.2 this is at most $10(v_3+v_4)C_0\,2^{3(m-j)}M_{2^{-j}}G_{j,\xi}(\omega)$.
   - If $m>j$: $B(0,4)$ is covered by $K_1$ unit tubes in direction $\omega$, so
     $\int G_{j,\xi}\le K_1(v_3+v_4)C_0M_{2^{-j}}G_{j,\xi}(\omega)$.
   - On $A_m\setminus A_{m-1}$ we have $(1+2^j\operatorname{dist})^{-N}\le2^{-N(m-1)}$. So for $N\ge4$:
     $$2^{3j}\!\int G_{j,\xi}(z)(1+2^j\operatorname{dist}(z,\ell))^{-N}dz\le C\Big(\sum_{m\le j}2^{-N(m-1)}2^{3m}+2^{3j}\sum_{m>j}2^{-N(m-1)}\Big)M_{2^{-j}}G_{j,\xi}(\omega)\le C\,M_{2^{-j}}G_{j,\xi}(\omega).$$
6. Taking the sup over $x'\in\xi^\perp$ gives the claim, after renaming $N$. ∎

**Theorem 2.8 (Lift, general form).** [PROVED] Let $2\le q<\infty$, $1\le r\le q$, $\beta<1/q$. Suppose that for all
$j\ge1$ and all $g\in L^q(\mathbb R^4)$ we have $\|M_{2^{-j}}g\|_{L^r(S^3)}\le C_\star2^{j\beta}\|g\|_{L^q(\mathbb R^4)}$. Then for
every $f\in C(\mathbb R^5)$ vanishing outside $B(0,1)$:
$$\|\mathcal Nf\|_{L^r(G(5,2),\gamma)}\le C\big(1+(1-2^{-(1/q-\beta)})^{-1}\big)\|f\|_{L^q(\mathbb R^5)},\qquad C=C(q,r,\beta,C_\star).$$
In particular, (★)$_{p,\alpha}$ with $p\ge2$ and $\alpha<1$ (local or global form) implies $\|\mathcal Nf\|_{L^p(\gamma)}\le C\|f\|_p$.
This is the case $q=r=p$, $\beta=\alpha/p$, so $\beta<1/q$ is exactly $\alpha<1$.

*Proof.*
1. **Measurability.** $(x,L)\mapsto\int_{x+L}h$ is continuous for $h$ continuous with rapid decay. So $\mathcal Nf$ and
   $\widetilde{\mathcal N}f_j$ are lower semicontinuous, hence Borel.
2. **Decomposition.** Replace $f$ by $|f|$. Since $\sum_{j\le J}f_j=f*2^{5J}\check\phi(2^J\cdot)\to f$ uniformly, with a domination
   $C_N\|f\|_1|y|^{-N}$ for $|y|\ge2$ uniform in $J$, dominated convergence on each plane gives
   $\int_{x+L}f=\sum_j\int_{x+L}f_j$. Hence $\mathcal Nf\le\sum_{j\ge0}\widetilde{\mathcal N}f_j$ pointwise, and by Minkowski
   $\|\mathcal Nf\|_{L^r(\gamma)}\le\sum_j\|\widetilde{\mathcal N}f_j\|_{L^r(\gamma)}$.
3. **The $j=0$ term.** $\widetilde{\mathcal N}f_0(L)\le\|f\|_1\sup_{\text{affine planes }P}\int_P|K_0|\le C\|f\|_q$.
4. **The $j\ge1$ terms.** Apply Lemma 2.3 to $F=(\widetilde{\mathcal N}f_j)^r$ and bound the integrand pointwise by
   Lemma 2.7. The bound $(\xi,\omega)\mapsto M^{\xi^\perp}_{2^{-j}}G_{j,\xi}(\omega)$ is lower semicontinuous on $V_2$,
   since it is a sup over $b\in\mathbb R^5$ of averages over the tube in $\xi^\perp$ through the projection of $b$.
5. Then use the hypothesis in each $\xi^\perp$: it is rotation invariant, and globality is used because ${\rm supp}\,G_{j,\xi}\subset B(0,4)$;
   if only the local form is assumed, use Lemma 2.1 first. Then apply Hölder in $\xi$ ($r\le q$, $\sigma$ a probability
   measure) and Lemma 2.6:
   $$\|\widetilde{\mathcal N}f_j\|_{L^r(\gamma)}\le C\Big(\int_{S^4}\|M^{\xi^\perp}_{2^{-j}}G_{j,\xi}\|^r_{L^r(\sigma_\xi)}d\sigma\Big)^{1/r}+C_N2^{-jN}\|f\|_1
   \le CC_\star2^{j\beta}\Big(\int_{S^4}\|Xf_j(\xi,\cdot)\|_q^q\,d\sigma\Big)^{1/q}+C_N2^{-jN}\|f\|_1$$
   $$\le C\,2^{-j(1/q-\beta)}\|f\|_q+C_N2^{-jN}\|f\|_q .$$
6. **Summation.** Since $\beta<1/q$, the geometric series $\sum_j2^{-j(1/q-\beta)}$ converges. ∎

### 2.5 Extensions, global form, positivity

**Proposition 2.9.** [PROVED] Assume the conclusion of Theorem 2.8 holds with exponents $(q,r)$.
(a) It holds for every lower semicontinuous $f\ge0$ vanishing outside $B(0,1)$, and then $\mathcal Nf$ is lower semicontinuous.
(b) For every Borel $f\ge0$ vanishing outside $B(0,1)$: $\big(\int^*(\mathcal Nf)^rd\gamma\big)^{1/r}\le C\|f\|_q$.

*Proof.*
1. (a) Let $h_n(x)=\min\{n,\inf_y(f(y)+n|x-y|)\}$. These are continuous and increase to $f$.
2. Take $c_n\in C_c(B(0,1))$ with $0\le c_n\uparrow1_{B(0,1)}$, and set $g_n=h_nc_n$. Then $g_n$ is continuous, supported
   in $B(0,1)$, and $g_n\uparrow f$.
3. By monotone convergence on each plane, $\mathcal Ng_n\uparrow\mathcal Nf$ (sup and increasing limits commute). Conclude by
   monotone convergence on $G(5,2)$.
4. (b) By Vitali–Carathéodory (Rudin, *Real and Complex Analysis*, 3rd ed., Thm 2.25) applied to $f^q\in L^1$, there is a
   lower semicontinuous $v\ge f^q$ with $\int v\le\int f^q+\eta$.
5. Put $u=v^{1/q}1_{B(0,1)}$. It is lower semicontinuous, $u\ge f$, and $\mathcal Nf\le\mathcal Nu$. Apply (a) and let $\eta\to0$. ∎

**Proposition 2.10 (global disc form).** [PROVED] Under the conclusion of Theorem 2.8 with $(q,r)=(p,p)$,
$\|\mathcal N_{\rm disc}f\|_{L^p(\gamma)}\le8^5C\|f\|_p$ for $f\in C_c(\mathbb R^5)$.

*Proof.*
1. Use the grid of cubes of side $1/3$ in $\mathbb R^5$. Each cube has half-diagonal $\sqrt5/6<1$, so it lies in a
   translate of $B(0,1)$.
2. A unit disc (diameter 2) lies in a cube of side 2, which meets at most $7^5\le8^5$ grid cubes. Hence
   $\mathcal N_{\rm disc}f\le8^5\max_Q\mathcal N(f1_Q)$.
3. $\mathcal N$ is translation invariant. Apply Proposition 2.9(b) to the translates of $|f|1_Q$; the upper integral is
   monotone and subadditive. ∎

**Theorem 2.11 (positivity).** [PROVED] Assume the conclusion of Theorem 2.8 for some $(q,r)$ with $q<\infty$. Let
$E\subset\mathbb R^5$ and $\mathcal V\subset G(5,2)$ be such that for each $L\in\mathcal V$ there is $x_L$ with
$\mathcal H^{2*}(E\cap(x_L+L))>0$. If $|E|^*=0$, then $\gamma^*(\mathcal V)=0$.

*Proof.*
1. Let $\mathcal V_m=\{L\in\mathcal V:\mathcal H^{2*}(E\cap(x_L+L)\cap B(0,m))>1/m\}$. Since $\mathcal H^2$ on a plane is
   Borel regular, continuity from below holds for outer measure, so $\mathcal V=\bigcup_m\mathcal V_m$.
2. Given $\eta>0$, choose an open $U\supset E$ with $|U|<\eta$. Let $\Phi(y)=y/m$ and $g=1_{\Phi(U\cap B(0,m))}$. This is
   lower semicontinuous, vanishes outside $B(0,1)$, and $\|g\|_q\le(m^{-5}\eta)^{1/q}$.
3. Plane integrals scale by $m^{-2}$, and $\Phi$ maps translates of $L$ to translates of $L$. So for $L\in\mathcal V_m$:
   $\mathcal Ng(L)\ge m^{-2}\mathcal H^2(U\cap B(0,m)\cap(x_L+L))>m^{-3}$.
4. $\mathcal Ng$ is lower semicontinuous (Proposition 2.9(a)), so Chebyshev gives
   $\gamma^*(\mathcal V_m)\le\gamma\{\mathcal Ng>m^{-3}\}\le m^{3r}C^r(m^{-5}\eta)^{r/q}$.
5. Let $\eta\to0$: $\gamma^*(\mathcal V_m)=0$ for each $m$, so $\gamma^*(\mathcal V)=0$. ∎

---------------------------------------------------------------------------------------------------------------------

## 3. Step (b): what Katz–Zahl and Guth–Zahl actually prove

### 3.1 Katz–Zahl, verbatim (arXiv v2 = published content; v3 differences noted)

- **Shadings, $\lambda_Y$** (Def. 5 and the text after it). "A shading of $T$ is a set $Y(T)$ that is a union of
  $\delta$-cubes, each of which intersect $T$." $\lambda_Y=\frac1{|\mathbb T|}\sum_{T\in\mathbb T}\frac{|Y(T)|}{|T|}$.
  $\delta$-cubes are $[0,\delta)^4+v$ with $v\in(\delta\mathbb Z)^4$.
- **Assertion TE(d,a,b)** (v2 = v3): "For $0\le d\le n$, $a>0$, and $0\le b\le1$, define Assertion TE$(d,a,b)$ to be the
  following statement: Let $\delta>0$ and let $(\mathbb T,Y)$ be a set of $\delta$-tubes in $\mathbb R^4$ pointing in
  $\delta$-separated directions and their associated shading. Suppose that $(\mathbb T,Y)$ is $(\varepsilon_1,100)$-two-ends.
  Then for each $\varepsilon>0$, $|\bigcup_{T\in\mathbb T}Y(T)|\ge c\lambda_Y^a\delta^{4-d+\varepsilon}(\delta^3|\mathbb T|)^b$,
  where $c>0$ is a constant that depends only on $d,a,b,\varepsilon,$ and $\varepsilon_1$." Then: "Note that if Assertion
  TE$(d,a,b)$ is true, then Assertion TE$(d,a',b)$ is also true for all $a'\ge a$."
- **Proposition 11** (two-ends reduction; v2 = v3): "Suppose that TE$(d,d,b)$ is true for some $1\le d\le4$ and $0\le b\le1$.
  Then for each $\varepsilon>0$, there exists a constant $c_\varepsilon$ so that the following holds. Let $(\mathbb T,Y)$ be a
  set of tubes pointing in $\delta$-separated directions and their associated shading. Then
  $|\bigcup_{T\in\mathbb T}Y(T)|\ge c_\varepsilon\lambda_Y^d\delta^{4-d+\varepsilon}(\delta^3|\mathbb T|)^b$."
- **Proposition 14** (robust transversality reduction). v2: "Suppose that Assertion RT$(d,a,b)$ is true for some
  $1\le d\le4$, $a\ge0$, and $\frac{4-d}3\le b\le1$. Then Assertion TE$(d,a,b)$ is true." v3: the same with
  "$\frac{d-1}3\le b\le1$". RT is also stated to be monotone: "if Assertion RT$(d,a,b)$ is true, then Assertion RT$(d,a,b')$
  is also true for all $b'\ge b$."
- **Theorem 15:** "Assertion RT(3,2,1/2) is true." The proof, following Wolff and Tao's notes, is given in [KZ].
- **Theorem 19** (Trilinear Kakeya in $\mathbb R^4$, cited from [GZ] with [KR] or [Z]). This is [GZ] Proposition
  `techVersion3lin`, identical in [GZ] v2 and v3:
  "$\int\big(\sum_{T_1,T_2,T_3\in\mathbb T}\chi_{T_1}\chi_{T_2}\chi_{T_3}|v_1\wedge v_2\wedge v_3|^{12/13}\big)^{13/27}\le C_\epsilon\delta^{-1/3-\epsilon}K^{1/9}(\delta^3|\mathbb T|)^{4/3}$",
  with $K$ bounded for direction-separated tubes by [KR]/[Z].
- **Lemma 38**, v2 (published): "Suppose that Assertion TE$(4-\alpha,75/28,1-\alpha/3)$ is true for some
  $3/4\le\alpha\le1$. Then Assertion TE$(4-\alpha',75/28,1-\alpha/3)$ is true and Assertion
  TE$(4-\alpha'',4-\alpha'',1)$ is true, where $\alpha'=\frac{118\alpha^2-121\alpha-189}{378-182\alpha}$,
  $\alpha''=\frac{159}{100}-\frac{63}{100\alpha}$."
  v3: "[...] Define $\alpha'=\frac{-118\alpha^2+121\alpha+189}{378-182\alpha}$, $\alpha''=\frac{159}{100}-\frac{63}{100\alpha}$.
  Then Assertion TE$(4-\alpha'',13/4,1)$ is true. If $\alpha'\le\alpha$, then Assertion TE$(4-\alpha',75/28,1-\alpha'/3)$ is true."
- **Lemma 40**, v2 (published): "Let $\alpha=\frac1{128}(257-\sqrt{17665})$ and let $d_0=3+\frac1{600}(\sqrt{17665}-97)$.
  Then for each $\varepsilon>0$, Assertion TE$(4-\alpha-\varepsilon,\frac{75}{28},1-\alpha/3)$ is true, (111) and
  Assertion TE$(d_0+\varepsilon,d_0-\varepsilon,0)$ is true. (112)"
  v3 keeps (111) verbatim, replaces (112) by "TE$(d_0-\varepsilon,13/4,0)$", and adds (113) "TE$(d_1-\varepsilon,d_1+\varepsilon,0)$"
  with $d_1=3+\frac{2195737-13925\sqrt{17665}}{6959096}$.
  - Proof of (111) (v2): "When $\alpha_1=1$, Assertion TE$_\delta(4-\alpha_1,\frac{75}{28},1-\alpha_1/3)$ is implied by
    Assertion TE$_\delta(3,2,2/3)$, which follows from Theorem 15 and Proposition 14. For each $k\ge1$ suppose that
    Assertion TE$(4-\alpha_k,\frac{75}{28},1-\alpha_k)$ is true, and define $\alpha_{k+1}=\frac{118\alpha_k^2-121\alpha_k-189}{378-182\alpha_k}$.
    Then Lemma 38 implies that Assertion TE$(4-\alpha_{k+1},\frac{75}{28},1-\alpha/3)$ is true. Since
    $\alpha_{k+1}\le\alpha_k$, this implies that Assertion TE$(4-\alpha_{k+1},\frac{75}{28},1-\alpha_{k+1}/3)$ is true.
    Observe that $\alpha_k\searrow\alpha$. [...] We conclude that (111) holds."
- **Theorem 2** (main theorem). v2: "Let $\mathbb T$ be a set of $\delta$-tubes in $\mathbb R^4$ that point in
  $\delta$-separated directions. Then for each $\varepsilon>0$, there exists a constant $C_\varepsilon$ so that
  $\|\sum_{T\in\mathbb T}\chi_T\|_{d/(d-1)}\le C_\varepsilon(\frac1\delta)^{4/d-1+\varepsilon}$, $d=3+\frac1{600}(\sqrt{17665}-97)$."
  v3: "$d=3+\frac{2195737-13925\sqrt{17665}}{6959096}\ge3.049$".
  - Its proof (v2): "Without loss of generality we can assume that $|\mathbb T|\sim\delta^{-3}$ [...] Lemma 40 and
    Proposition 11 imply that $|X|\ge c_\varepsilon\lambda^d\delta^{4-d+\varepsilon}$". This uses (112).

### 3.2 Guth–Zahl, verbatim

[GZ] L. Guth, J. Zahl, *Polynomial Wolff axioms and Kakeya-type estimates in $\mathbb R^4$*, Proc. London Math. Soc. 117
(2018) 192–220; arXiv:1701.07045 (v2, Nov 2017, is the refereed content; v3, Apr 2019, adds a correction).

- Theorem `mainThm`, v2: "Let $\mathbb T$ be a set of $\delta$-tubes in $\mathbb R^4$ that satisfy the polynomial Wolff
  axioms. Then $\|\sum_{T\in\mathbb T}\chi_T\|_{85/57}\lessapprox\delta^{-27/85}$." (dimension $3+1/28$)
- v3: "$\|\sum_{T\in\mathbb T}\chi_T\|_{d/(d-1)}\lessapprox(\frac1\delta)^{n/d-1}$, $d=3+\frac1{40}$", with the addendum: "Added
  April 9, 2019: In a previous version of this manuscript, a variant of Theorem 1 was claimed with exponent $d=3+1/28$
  instead of $d=3+1/40$. The previous version of the manuscript contained an error (an exponent was not propagated
  properly from (WolffBoundOnTubes) to (pointwiseMuBdInsideTube)). This has now been corrected."
- [KZ], footnote 1, says the same: "the correct bound established by that argument is $3+1/40$."
- **Location of the error.** Both labels are in [GZ] §5 ("Volume bounds for unions of plainy tubes", v3 lines 1039 and
  1057). The trilinear Section 4 (Theorem `3linKakeyaR4`, Proposition `techVersion3lin`) is identical in v2 and v3. So
  [KZ] Theorem 19 is unaffected.

### 3.3 What in the published Katz–Zahl paper is valid, and what is not

- **Published Theorem 2 at $d_0=3.0598$: FAILED as stated.**
  - Its proof uses (112) = TE$(d_0+\varepsilon,d_0-\varepsilon,0)$. This comes from the second conclusion of Lemma 38,
    whose v2 proof says "Observe that if $3/4\le\alpha\le1$, then $\alpha''\le3/4$".
  - That is false: $\alpha''(1)=\frac{159}{100}-\frac{63}{100}=\frac{24}{25}$ (NUMERICAL, App. A; also visible by hand).
  - v3 removes this claim. It replaces the exponent $\alpha''-3$ by $-9/4$, obtains TE$(4-\alpha'',13/4,1)$, and lowers the
    maximal-function dimension to $d_1\ge3.0495$. That correction is unrefereed and **is not used** here.
- **(111): valid in the published text after the misprint corrections B1–B4 (App. B).** Status: CITED, plus PROVED for
  the elementary iteration, plus NUMERICAL for the arithmetic. Reasons:
  1. The proof of the first conclusion of Lemma 38 uses only the first entry of the min in (pointwiseMultBoundWrongTubeDependence),
     i.e. $\mu\lessapprox\lambda^{-47/28}\delta^{-\alpha'}(\delta^3|\mathbb T|)^{\alpha/3}$, through (fistMuYpEstimate). It does
     not use the $\alpha''$ estimate.
  2. The complete v2→v3 diff (checked with `diff`) touches only:
     - the abstract, the introduction and the thanks;
     - Proposition 14's hypothesis and its $r$-power (B1);
     - one heuristic remark in [KZ] §3.1 (an exponent in a comparison, used in no proof);
     - the statement of Lemma 38 (B2, B3) and its $\alpha''$ part (B5);
     - inside the proof of the first conclusion of Lemma 38, three bookkeeping lines. The exponent of
       $(\delta^3|\mathbb T'|)$ in the final volume bound becomes $1-\alpha/3$, which is what the preceding display gives
       (v2 printed $1-\alpha'/3$). The check that Proposition 14's corrected hypothesis holds is added. The proviso
       "$\alpha'\le\alpha$" is added (B3);
     - Lemma 40's second and third items, and Theorem 2.

     Apart from Proposition 14 and that remark, Sections 2–6 of [KZ] are unchanged (one added comment line in the TeX
     source aside).
  3. **The iteration (PROVED).** Write $\alpha'(\alpha)-\alpha=\frac{64\alpha^2-257\alpha+189}{378-182\alpha}$. The numerator has
     roots $\frac{257\pm\sqrt{17665}}{128}$, i.e. $\alpha_*$ and $3.046$, and the denominator is $>0$ on $[3/4,1]$. So
     $\alpha'(\alpha)<\alpha$ on $(\alpha_*,1]$.
     - $\frac{d\alpha'}{d\alpha}$ has numerator $21476\alpha^2-89208\alpha+80136>0$ on $[3/4,1]$ (its roots are $1.314$ and $2.84$).
       So $\alpha'$ is increasing and $\alpha'(\alpha)>\alpha'(\alpha_*)=\alpha_*$.
     - Hence $\alpha_1=1$, $\alpha_{k+1}=\alpha'(\alpha_k)$ decreases to $\alpha_*$, and stays in $[3/4,1]$.
  4. **Each step with the corrected Proposition 14.** The proof of Lemma 38 gives RT$(4-\alpha',\frac{75}{28},1-\frac\alpha3)$.
     By monotonicity in $b$ (using $\alpha'\le\alpha$) this gives RT$(4-\alpha',\frac{75}{28},1-\frac{\alpha'}3)$. Proposition 14
     with $b=\frac{d-1}3$ exactly ($d=4-\alpha'$) then gives TE$(4-\alpha',\frac{75}{28},1-\frac{\alpha'}3)$, which is the v3
     statement.
  5. **Base case.** RT(3,2,1/2) implies RT(3,2,2/3), and Proposition 14 with $b=2/3=\frac{d-1}3$ gives TE(3,2,2/3), hence
     TE$(3,\frac{75}{28},\frac23)$. This is valid under both the published and the corrected hypothesis.
  6. **Conclusion.** TE$(4-\alpha_k,\cdot,1-\frac{\alpha_k}3)$ with $\alpha_k\le\alpha_*+\varepsilon$ implies TE$(4-\alpha_*-\varepsilon,\frac{75}{28},1-\frac{\alpha_*}3)$,
     using monotonicity in $d$ (smaller $d$ is weaker) and in $b$ (larger $b$ is weaker).
  7. **A step [KZ] omit (exponents checked here; details CITED).**
     - **Where it sits.** Lemma 38's proof uses Proposition 34 to establish (96) = (pointwiseMultBoundWrongTubeDependence). [KZ] derive
       Proposition 34 from Proposition 37 by random sampling, with proof. They then say that Proposition 37 follows from
       Proposition 32 "through a 'robust transversality reduction' argument nearly identical to that in Proposition
       14. Since the details are nearly identical, we omit them here." This text is the same in v2 and v3.
     - **The bound.** Proposition 32 bounds the union from below by
       $\Phi=\lambda_Y^{4/3}\theta^{2/3}(\theta^3|\Omega|)^{1/3}(\theta^3|\mathbb T|)^{2/3}=\lambda_Y^{4/3}\theta^{11/3}|\Omega|^{1/3}|\mathbb T|^{2/3}$.
       I checked the two places where an argument modelled on Proposition 14 could break; this is where the v2 error in
       Proposition 14 sat.
     - **The power of $r$.** Rescaling a $10r$-tube $S$ to unit size multiplies volumes by $r^{-3}$ and turns
       $\theta$-tubes into $\theta/r$-tubes. Undoing it gives $r^3(\theta/r)^{11/3}=r^{-2/3}\theta^{11/3}$. The factor
       $r^{-2/3}\ge1$ is a gain. (In Proposition 14's notation the bound has $d=10/3$ and total $b=1$, so
       $r^{d-1-3b}=r^{-2/3}$.)
     - **The sum over $S$.** The tubes of $\mathbb T_S$ in one direction are tubes of $\mathbb T$ in that direction, so
       $|\mathbb T_S|/|\Omega_S|\lesssim|\mathbb T|/|\Omega|$. Hence
       $\sum_S|\Omega_S|^{1/3}|\mathbb T_S|^{2/3}\gtrsim(|\Omega|/|\mathbb T|)^{1/3}\sum_S|\mathbb T_S|\gtrapprox|\Omega|^{1/3}|\mathbb T|^{2/3}$.

     So the exponents close, with room to spare. Two details are not addressed in [KZ], and I did not reconstruct them:
     - **Anisotropic cubes.** After rescaling, a $\theta$-cube becomes a box of side $\theta$ along the axis of $S$ and
       $\theta/r$ across it. So a $\theta/r$-cube contains a stack of about $1/r$ such boxes. Proposition 14's proof
       dismisses the same issue with "this minor technicality will not affect our estimates below". The chain uses
       Proposition 14 at every step anyway.
     - **Planiness.** Proposition 32 needs a plane for each cube, i.e. that the family is plany. Planiness survives the
       rescaling box by box: the angle $\theta$ becomes $\lesssim\theta/r$. But different boxes in one stack may carry
       different planes.

     Status: CITED (refereed; proof omitted in the source), with the exponent bookkeeping PROVED here. Audit point 1.
- **Proposition 11: valid as published.** CITED. The misprints in its proof are listed in B6. I checked the exponent
  bookkeeping: the rescaling factor is $r^{4}\cdot r^{-d}\cdot r^{-(4-d)}=1$ up to $r^{-\varepsilon/2}\ge1$; the final factor
  $(|\mathbb T|/|\mathbb T_3|)^{d-b}\ge1$ uses $d\ge1\ge b$; summation over disjoint balls uses $\sum x_i^b\ge(\sum x_i)^b$
  for $b\le1$.

### 3.4 Classification (the questions of step (b))

| Source (version) | Exact form | For which families / functions | $p$ | $\delta$-power | Type | Refereed input usable? |
|---|---|---|---|---|---|---|
| [GZ] Thm `mainThm`, v2 (= published) | $\Vert\sum\chi_T\Vert_{85/57}\lessapprox\delta^{-27/85}$ ($d=3+\frac1{28}$) | all families satisfying the polynomial Wolff axioms (includes direction-separated ones, by [KR]/[Z]) | dual of $p=d$ | $\delta^{-(4/d-1)}$ | unweighted; equivalent to a strong $L^d\to L^1(S^3)$ bound (§4.7) | **FAILED** (false; authors' addendum) |
| [GZ] same, v3 | $d=3+\frac1{40}$ | same | $p=3.025$ | same | same | unrefereed correction |
| [GZ] Prop `techVersion3lin` (v2 = v3) | trilinear, factor $(\delta^3\vert\mathbb T\vert)^{4/3}$ | polynomial Wolff families | – | $\delta^{-1/3-\epsilon}$ | – | yes (only inside [KZ] Thm 19) |
| [KZ] Thm 2, published | $\Vert\sum\chi_T\Vert_{d'}\le C_\varepsilon\delta^{1-4/d-\varepsilon}$, $d=3.0598$ | all direction-separated families | $p=d$ | $\delta^{-(4/d-1)-\varepsilon}$ | unweighted, i.e. $L^d\to L^1(S^3)$ | **FAILED** (uses (112)) |
| [KZ] Thm 2, v3 | $d=3.0495$ | same | | | | unrefereed |
| **[KZ] (111)**, published (= v3) | TE$(4-\alpha_*-\varepsilon,\frac{75}{28},b_*)$ | **all** direction-separated families with two-ends shadings | – | volume $\gtrsim\lambda^{75/28}\delta^{\alpha_*+2\varepsilon}(\delta^3\vert\mathbb T\vert)^{b_*}$ | volume bound for characteristic-function objects, **with cardinality factor** | **YES** (with App. B corrections) |
| **[KZ] Prop 11**, published | TE$(d,d,b)$ implies the bound for all shadings | all direction-separated families | – | – | – | **YES** |
| Lemma B (this file) | $\sigma\{M_\delta1_E>s\}\le C\delta^{-(4-D)-\varepsilon}s^{-D}\vert E\vert$ | all sets $E$ | $D=D_*-\varepsilon_0$ | | restricted weak $(D,D)$ | PROVED |
| Theorem K (this file) | (★)$_{p,\alpha}$, any $\alpha\in(\max(\alpha_*,4-p),1)$ | all $g\in L^p$ | every $p>3$ | $\delta^{-\alpha/p}$ | strong $(p,p)$ | PROVED |

Wolff (Rev. Mat. Iberoam. 11 (1995) 651–674), as recalled in Oberlin math/0610942 v1 lines 125–129, gives in $\mathbb R^4$
an $L^3\to L^{9/2}$ bound. By Hölder this is (★)$_{3,1}$: $\alpha=1$ exactly, which is **borderline** and does not lift.
This is consistent with NOTE §4. The same holds for the Łaba–Tao mixed norms.

---------------------------------------------------------------------------------------------------------------------

## 4. Step (c): conversion of [KZ] into (★)$_{p,\alpha}$ with $\alpha<1$, for every $p>3$

Fix $\varepsilon_0\in(0,D_*-3)$ and put $D=D_*-\varepsilon_0=4-\alpha_*-\varepsilon_0\in(3,4)$, $b_*=1-\alpha_*/3$, $D'=D/(D-1)$.

**Proposition 4.1 (all-shadings bound).** [PROVED from CITED (111) and Proposition 11] For every $\varepsilon>0$ there is
$c>0$ such that for all $0<\delta\le1$, every finite family $\mathbb T$ of $\delta$-tubes pointing in $\delta$-separated
directions, and every shading $Y$:
$$\Big|\bigcup_{T\in\mathbb T}Y(T)\Big|\ge c\,\lambda_Y^{D}\,\delta^{4-D+\varepsilon}(\delta^3|\mathbb T|)^{b_*}.$$

*Proof.*
1. (111) with $\varepsilon=\varepsilon_0$ is TE$(D,\frac{75}{28},b_*)$.
2. A shading lies in the union of the $\delta$-cubes meeting $T$, which has measure $\le C_1|T|$. So $\lambda_Y\le C_1$,
   hence $\lambda_Y^D\le C_1^{D-75/28}\lambda_Y^{75/28}$, and TE$(D,D,b_*)$ holds (the [KZ] monotonicity remark, with the
   constant adjusted).
3. Since $1\le D\le4$ and $0\le b_*\le1$, Proposition 11 applies. ∎

**Corollary 4.2.** [PROVED] [KZ]'s own proof of Theorem 2, with (111) and Proposition 4.1 in place of (112), proves
[KZ] Theorem 2 for every $d<D_*=3.0305\ldots$ from refereed content alone. This is the case $N\sim\delta^{-3}$ of Lemma A.

**Lemma A (cardinality-weighted tube bound).** [PROVED] For every $\varepsilon>0$ there is $C$ such that for every finite
family $\mathbb T$ of $\delta$-tubes in $\delta$-separated directions, with $N=|\mathbb T|$:
$$\Big\|\sum_{T\in\mathbb T}\chi_T\Big\|_{L^{D'}(\mathbb R^4)}\le C\,\delta^{1-\frac4D-\varepsilon}(\delta^3N)^{1-\frac{b_*}D}\le C'\,\delta^{1-\frac4D-\varepsilon}(\delta^3N)^{1/D'}.$$

*Proof.*
1. Following [KZ]'s proof of Theorem 2, but keeping $N$: let $T'$ be the union of the $\delta$-cubes meeting $T$, and
   $F=\sum_T\chi_{T'}\ge\sum_T\chi_T$. $F$ is integer valued, lies in $[0,N]$, and is constant on $\delta$-cubes.
2. For $0\le k\le\log_2N$ let $X_k=\{2^k\le F<2^{k+1}\}$, a union of $\delta$-cubes, and set $Y_k(T)=T'\cap X_k$. This is a
   shading in the sense of [KZ] Def. 5, and $\bigcup_TY_k(T)=X_k$.
3. $\sum_T|Y_k(T)|=\int_{X_k}F\ge2^k|X_k|$, so $\lambda_{Y_k}\ge\frac{2^k|X_k|}{(v_3+v_4)\delta^3N}$.
4. Proposition 4.1 with $\varepsilon'$ gives $|X_k|\ge c\big(\frac{2^k|X_k|}{C\delta^3N}\big)^D\delta^{4-D+\varepsilon'}(\delta^3N)^{b_*}$,
   i.e. $2^{kD}|X_k|^{D-1}\le C\delta^{D-4-\varepsilon'}(\delta^3N)^{D-b_*}$.
5. Taking $D$-th roots: $2^k|X_k|^{1/D'}\le C\delta^{1-4/D-\varepsilon'/D}(\delta^3N)^{1-b_*/D}$.
6. Sum $\|F1_{X_k}\|_{D'}\le2^{k+1}|X_k|^{1/D'}$ over the $\le1+\log_2N\le C\log(2/\delta)$ values of $k$. The logarithm
   is absorbed by taking $\varepsilon'=D\varepsilon/2$.
7. The last inequality holds because $b_*\le1$ and $\delta^3N\le C$. ∎

**Lemma B (restricted weak type $(D,D)$).** [PROVED] For every $\varepsilon>0$ there is $C$ such that for all $0<\delta\le1$,
all measurable $E\subset\mathbb R^4$ with $|E|<\infty$, and all $s>0$:
$$\sigma\{\omega\in S^3:M_\delta1_E(\omega)>s\}\le C\,\delta^{-(4-D)-\varepsilon}\,s^{-D}\,|E|.$$

*Proof.*
1. $\Omega_s=\{M_\delta1_E>s\}$ is open and symmetric, and empty if $s\ge1$. Let $0<s<1$.
2. Choose a maximal subset $\{\omega_1,\dots,\omega_N\}\subset\Omega_s$ with $|\omega_i\mp\omega_k|\ge\delta$ for $i\neq k$
   (projective separation, which implies $\delta$-separated directions in every convention).
3. By maximality $\Omega_s\subset\bigcup_iB(\pm\omega_i,\delta)$, so $\sigma(\Omega_s)\le2c_3\delta^3N$. Also $\delta^3N\le C_{\rm dir}$.
4. Pick tubes $T_i=T^{\omega_i}_\delta(a_i)$ with $|T_i\cap E|>s|T_i|$. By Hölder and Lemma A:
   $$s\,v_3\delta^3N<\sum_i|T_i\cap E|=\int_E\sum_i\chi_{T_i}\le|E|^{1/D}\,C\delta^{1-4/D-\varepsilon}(\delta^3N)^{1-b_*/D}.$$
5. Hence $\delta^3N\le Z^{1/b_*}$ with $Z=C s^{-D}|E|\delta^{D-4-D\varepsilon}$.
6. Since $b_*\le1$: $\min(C_{\rm dir},Z^{1/b_*})\le C_{\rm dir}^{1-b_*}Z$. So $\sigma(\Omega_s)\le CZ$. Rename $\varepsilon$. ∎

**Lemma B′ (restricted weak type at lower exponents).** [PROVED] For every $p_0\in(1,D]$ and $\varepsilon>0$ there is $C$
such that $\sigma\{M_\delta1_E>s\}\le C\delta^{-(4-p_0)-\varepsilon}s^{-p_0}|E|$.

*Proof.*
1. $M_\delta1_E\le|E|/(v_3\delta^3)=:K$, so the level set is empty for $s\ge K$.
2. Let $q=p_0\frac{D-1}{p_0-1}\ge D$. Then $1+q-D=q/p_0$.
3. Lemma B and $s^{-D}1_{s<K}\le K^{q-D}s^{-q}$ give $\sigma\{M_\delta1_E>s\}\le B^q|E|^{q/p_0}s^{-q}$, with
   $B^q=C\delta^{-(4-D)-\varepsilon}(v_3\delta^3)^{D-q}$.
4. With the trivial bound $\le1$ and $\min(1,x^q)\le x^{p_0}$: $\sigma\{\cdot\}\le B^{p_0}s^{-p_0}|E|$.
5. The $\delta$-exponent of $B^{p_0}$ is $-\frac{p_0}q\big[(4-D)+3(q-D)+\varepsilon\big]=-(4-p_0)-\frac{p_0}q\varepsilon$, using the
   identity $\frac{p_0}{q}\big((4-D)+3(q-D)\big)=\frac{4+3q-4D}{1+q-D}=4-p_0$. ∎

**Lemma C (restricted weak type implies strong type above $p_0$).** [PROVED, self-contained] Let $M$ act on functions
on $\mathbb R^4$, with values functions on $(S^3,\sigma)$. Assume $M$ is positive, monotone, positively homogeneous,
countably sublinear on nonnegative functions, $Mg=M|g|$, and $\|Mg\|_\infty\le\|g\|_\infty$. Suppose
$\sigma\{M1_E>s\}\le A^{p_0}s^{-p_0}|E|$ for all $E$ and $s>0$, for some $1\le p_0<\infty$. Then for every $p>p_0$,
$\|Mg\|_{L^p(\sigma)}\le C(p,p_0)A^{p_0/p}\|g\|_{L^p}$. $M_\delta$ satisfies all these hypotheses.

*Proof.*
1. Let $g\ge0$ and $t>0$. Then $Mg\le t/2+M(g1_{g>t/2})$.
2. Let $E_k=\{2^k<g\le2^{k+1}\}$, and let $k_t$ be defined by $t\in[2^{k_t+1},2^{k_t+2})$. Then
   $g1_{g>t/2}\le\sum_{k\ge k_t}2^{k+1}1_{E_k}$.
3. Fix $0<\gamma<\frac{p-p_0}{p_0}$ and weights $\eta_k=(1-2^{-\gamma})2^{-\gamma(k-k_t)}$, which sum to 1.
4. By countable sublinearity, $Mg(\omega)>t$ forces $M1_{E_k}(\omega)>\eta_kt2^{-k-2}$ for some $k\ge k_t$. So
   $\sigma\{Mg>t\}\le\sum_{k\ge k_t}A^{p_0}\eta_k^{-p_0}t^{-p_0}2^{(k+2)p_0}|E_k|$.
5. Multiply by $pt^{p-1}$ and integrate. For fixed $k$, the $t$-integral over $\{k_t\le k\}$ is
   $\le C\sum_{i\le k}2^{(i+2)(p-p_0)}2^{\gamma p_0(k-i)}\le C2^{k(p-p_0)}$, since $\gamma p_0<p-p_0$.
6. Hence $\|Mg\|_p^p\le CA^{p_0}\sum_k2^{kp}|E_k|\le CA^{p_0}\|g\|_p^p$. ∎

**Theorem K.** [PROVED] For every $p>3$ and every $\alpha\in(\max(\alpha_*,4-p),1)$, the hypothesis (★)$_{p,\alpha}$ holds (global form).

*Proof.*
1. Since $4-\alpha<\min(p,D_*)$, choose $p_0$ with $\max(3,4-\alpha)<p_0<\min(p,D_*)$.
2. Then choose $\varepsilon_0>0$ with $p_0\le D=D_*-\varepsilon_0$, and $\varepsilon>0$ with $4-p_0+\varepsilon\le\alpha$.
3. Lemma B′ gives restricted weak type $(p_0,p_0)$ with $A^{p_0}=C\delta^{-(4-p_0)-\varepsilon}$.
4. Lemma C with $p>p_0$ gives $\|M_\delta g\|_p\le C\delta^{-(4-p_0+\varepsilon)/p}\|g\|_p\le C\delta^{-\alpha/p}\|g\|_p$. ∎

The $\varepsilon$-budget is explicit: $\alpha$ can be any number above $\alpha_*$, since $\alpha_*+\varepsilon_0+\varepsilon<1$
leaves room $1-\alpha_*=0.0305$. The dyadic sum in Theorem 2.8 is $\sum_j2^{-j(1-\alpha)/p}<\infty$.

### 4.7 Second, independent route to positivity (unweighted form only)

**Proposition 4.7.** [PROVED] $\|M_\delta g\|_{L^1(S^3)}\le C_\varepsilon\delta^{1-4/D-\varepsilon}\|g\|_{L^D(\mathbb R^4)}$ for all $g$.

*Proof.*
1. Let $g\ge0$, and let $\{\omega_i\}$ be a maximal projectively $\delta$-separated set.
2. If $|\omega-\omega_i|<\delta$, then $T^\omega_\delta(a)\subset T^{\omega_i}_{3\delta}(a)$, so $M_\delta g(\omega)\le27\frac{v_3+v_4}{v_3}M_{3\delta}g(\omega_i)$.
   Hence $\|M_\delta g\|_{L^1}\le C\delta^3\sum_iM_{3\delta}g(\omega_i)$.
3. Choose near-extremal tubes $T_i$ of radius $3\delta$. Then $\delta^3\sum_iM_{3\delta}g(\omega_i)\le C\int g\sum_i\chi_{T_i}\le C\|g\|_D\|\sum_i\chi_{T_i}\|_{D'}$.
4. Split $\{\omega_i\}$ into $O(1)$ subfamilies that are $3\delta$-separated (the graph of $3\delta$-close pairs has bounded
   degree). Apply Lemma A at scale $3\delta$ (or Corollary 4.2).
5. For $\delta>1/3$ use $M_\delta g\le|T_\delta|^{-1/D}\|g\|_D$. ∎

**Consequence.** Apply Theorem 2.8 with $(q,r)=(D,1)$ and $\beta=\frac4D-1+\varepsilon$. The condition $\beta<\frac1D$ is
$D>\frac3{1-\varepsilon}$, which holds. So $\|\mathcal Nf\|_{L^1(\gamma)}\le C\|f\|_{L^D}$, and Theorem 2.11 gives Theorem 5.1(3)
(this is Oberlin's "$L^p\to L^1(G(d,k))$" criterion).

This route uses only (111), Proposition 11, Lemma A with $N\lesssim\delta^{-3}$ (i.e. [KZ]'s own Theorem-2 argument), and
the lift. It avoids Lemmas B, B′, C. It gives positivity but not the $L^p\to L^p$ statement. It would also run on the
unrefereed [GZ] v3 ($d=3+\frac1{40}$) or [KZ] v3 ($d_1=3.0495$), which are not used.

### 4.8 Remarks (not used)

- **(a)** [PROVED, remark] The proof of Proposition 11 also works for TE$(d,a,b)$ with $a\ge d$. The rescaling factor
  becomes $r^{d-a}\ge1$, and the final factor $(|\mathbb T|/|\mathbb T_3|)^{a-b}\ge1$. The bound obtained has $\lambda^a$.
  The argument of Lemmas A and B then gives restricted weak type $(a,a)$ with constant $\delta^{-(4-d)-\varepsilon}$, so
  (★)$_{p,4-d+\varepsilon}$ holds for $p>a$ by Lemma C.
  - Applied to the unrefereed v3 (112), TE$(d_0-\varepsilon,13/4,0)$, this would give $\alpha\approx0.9402$ at $p>13/4$.
  - So STATUS item B2 ("Assertions with $a>d$ do not convert directly") is right for a route to maximal dimension $d$
    at $p=d$, but not for inputs to the lift.
- **(b)** [FAILED as inputs] Wolff 1995 and Łaba–Tao 2001 give $\alpha=1$ (borderline); see §3.4.
- **(c)** [FAILED as a refereed input] [GZ]: the published value is false and the corrected value is unrefereed.

---------------------------------------------------------------------------------------------------------------------

## 5. Step (d): final theorem, dependencies, C2

### 5.1 Final theorem

**Theorem 5.1** (stated in §0). [PROVED]

*Proof.*
1. Theorem K gives (★)$_{p,\alpha}$ with $\alpha<1$ for each $p>3$.
2. Theorem 2.8 with $q=r=p$ gives (1) for continuous $f$; Proposition 2.9 extends it to lower semicontinuous and Borel $f$.
3. Proposition 2.10 gives (2).
4. Theorem 2.11 gives (3); alternatively, §4.7 gives (3). ∎

### 5.2 Dependency list

| # | Step | Tag |
|---|---|---|
| D1 | Assertion RT(3,2,1/2) | CITED: [KZ] Theorem 15 (published; proof in [KZ] §3.1, after Wolff 1995 and Tao's notes) |
| D2 | RT monotone in $b$; Prop 14 with $b=(d-1)/3$ gives TE(3,2,2/3) and then TE$(3,\frac{75}{28},\frac23)$ | CITED: [KZ] Prop 14 (published statement has the misprint B1; v3 has the correct hypothesis) |
| D3 | Lemma 38, first conclusion, in v3 form | CITED: [KZ] Lemma 38 (published proof; misprints B2–B3). Inputs: [KZ] Lemma 33, Prop 34 (from Props 37 and 32; the step 32 ⟹ 37 is omitted in [KZ], exponents checked in §3.3 item 7), Cor 18 (Łaba–Tao, RMI 17 (2001), Thm 1.2), Cor 20 ([KZ] Thm 19 = [GZ] Prop `techVersion3lin` with [KR] Katz–Rogers GAFA 28 (2018) 1706–1716 or [Z] Zahl GAFA 28 (2018) 1131–1181). Arithmetic: NUMERICAL (App. A) |
| D4 | $\alpha_k\searrow\alpha_*$ | PROVED (§3.3) |
| D5 | (111) | CITED: [KZ] Lemma 40, eq. (111), published (misprint B4) |
| D6 | Two-ends reduction | CITED: [KZ] Prop 11, published (misprints B6, harmless) |
| D7 | Proposition 4.1, Corollary 4.2 | PROVED from D5, D6 |
| D8 | Lemmas A, B, B′, C; Theorem K | PROVED |
| D9 | Lemmas 2.1–2.7, Theorem 2.8 (lift) | PROVED (Riesz–Thorin, Plancherel, invariant measures: standard) |
| D10 | Props 2.9, 2.10, Theorem 2.11 | PROVED (Vitali–Carathéodory: Rudin RCA Thm 2.25) |
| D11 | Theorem 5.1 | PROVED from D1–D10 |
| D12 | §4.7 second route | PROVED from D5–D7, Lemma A, Theorem 2.8 |
| – | [KZ] Thm 2 at 3.0598 | FAILED (not used) |
| – | [GZ] Thm `mainThm` at $3+\frac1{28}$ | FAILED (not used) |
| – | Oberlin MRL proof as written | FAILED at the $L^\infty$ step; repaired by Lemma 2.5 (statement true) |
| – | Li Thm 1.4 | unrefereed; not used; proof gap repaired by Lemmas 2.1 and 2.7 |

### 5.3 C2 corollaries (only what I consider solid)

**Lemma F (Frostman measures at frequency $2^j$).** [PROVED] Let $\mu$ be a finite Borel measure on $G(5,2)$ with
$\mu(B(V,\rho))\le\rho^t$, $0<t\le6$. Balls are taken in $d(V,W)=\|\pi_V-\pi_W\|$. Let $p\ge1$ and $N\ge1$. For $j\ge1$ and
$f\in C(\mathbb R^5)$ vanishing outside $B(0,1)$:
$$\int(\widetilde{\mathcal N}f_j)^p\,d\mu\le C\,2^{j(6-t)}\int(\widetilde{\mathcal N}f_j)^p\,d\gamma+C_N2^{-jN}\|f\|_p^p .$$

*Proof.*
1. **Charts.** For $A\in\mathbb R^{3\times2}$ let $V_A=\{(y,Ay):y\in\mathbb R^2\}$. Finitely many rotated copies of
   $\mathcal U=\{V_A:\|A\|<1\}$ cover $G(5,2)$. $\widetilde{\mathcal N}$ commutes with rotations (the $\psi_j$ are radial), and
   rotations preserve the Frostman condition. So it suffices to integrate over $\mathcal U$.
2. In the chart, $\widetilde{\mathcal N}f_j(V_A)=J(A)\sup_{b\in\mathbb R^3}|\int_{\mathbb R^2}f_j(y,Ay+b)dy|$ with $1\le J\le5$.
3. **Cutoff.** Let $\chi\in C_c^\infty(B(0,3))$ with $\chi=1$ on $B(0,2)$, and $P_b(A)=\int\chi(y)f_j(y,Ay+b)dy$. Removing $\chi$
   costs at most $C_N2^{-jN}\|f\|_1$, because $|(y,Ay+b)|\ge|y|\ge2$ off ${\rm supp}\,\chi$.
4. **Band-limiting.** $P_b(A)=\int e^{2\pi i\langle A,\Theta\rangle}d\nu_b(\Theta)$, where $\nu_b$ is the image of
   $\chi(y)\hat f_j(\zeta)e^{2\pi i(y\cdot\zeta'+b\cdot\zeta'')}$ under $\Theta=\zeta''y^{T}$. Since $|\Theta|\le6\cdot2^j$,
   $P_b=P_b*\check\Phi_j$ for $\Phi_j=\Phi(2^{-j}\cdot)$ with $\Phi=1$ on $B(0,6)\subset\mathbb R^6$.
5. Hölder gives $\sup_b|P_b(A)|^p\le C\int\sup_b|P_b(B)|^p\,2^{6j}(1+2^j|A-B|)^{-M}dB$.
6. Integrate in $A$ against the pulled-back $\mu$, which is $t$-Frostman in the chart since the chart is bi-Lipschitz.
   Dyadic shells give $\int2^{6j}(1+2^j|A-B|)^{-M}d\mu(A)\le C2^{j(6-t)}$ for $|B|\le4$, and $\le C2^{(6-M)j}|B|^{-M}$ for
   $|B|\ge4$.
7. **Contributions.** On $|B|\le4$, Lebesgue measure is comparable to $\gamma$ under the chart. On $|B|\ge4$, use
   $\sup_b|P_b|\le C\|f_j\|_\infty\le C2^{5j/p}\|f\|_p$. Take $M$ large. ∎

**Theorem 5.2 (C2: (5,2,t)).** [PROVED] Let $t>5+\alpha_*=5.96946\ldots$ and let $\mu$ be $t$-Frostman on $G(5,2)$.

1. For every $p>3$ with $t>5+\max(\alpha_*,4-p)$: $\|\mathcal Nf\|_{L^p(\mu)}\le C\|f\|_p$ for $f$ vanishing outside $B(0,1)$
   (continuous; then lower semicontinuous and Borel as in Proposition 2.9).
2. Consequently, if $\mathcal V\subset G(5,2)$ is Borel with $\dim_H\mathcal V>5+\alpha_*$, and $E$ contains a translate of the
   unit disc of every $V\in\mathcal V$, then $|E|^*>0$.

*Proof.*
1. Take (★)$_{p,\alpha}$ with $t>5+\alpha$ (Theorem K). Lemma F and the proof of Theorem 2.8 give
   $\|\widetilde{\mathcal N}f_j\|_{L^p(\mu)}\le C2^{j(6-t)/p}2^{-j(1-\alpha)/p}\|f\|_p+C2^{-j}\|f\|_p$. This is summable since
   $6-t-1+\alpha<0$.
2. For (2), use Frostman's lemma for Borel sets (CITED: Mattila 1995, Thm 8.8, in a bi-Lipschitz chart) to get a compact
   $K\subset\mathcal V$ carrying such a $\mu$. Then run the proof of Theorem 2.11 with $\mu$ in place of $\gamma$.
3. Arbitrary (non-Borel) $\mathcal V$: replace $E$ by a null $G_\delta$ set containing it and use radius-1/2 closed discs.
   The resulting direction set is analytic, and Frostman's lemma for analytic sets (via Davies' theorem) applies. This
   extension is standard but I mark it CITED, not re-proved. ∎

**Remark 5.3 ((6,3,t)).** [CONDITIONAL on routine modifications; not part of C1] The same proof with the 2-plane
transform in place of $X$ gives $(6,3,t)$-positivity for $t>7+\alpha_*=7.96946\ldots$ (Wolff's $\alpha=1$ gives only $t>8$).
The modifications are:
- write a 3-plane as $W\oplus\mathbb R\omega$ with $W\in G(6,2)$ and $\omega\in S(W^\perp)$, $W^\perp\cong\mathbb R^4$;
- $\int_{G(6,2)}\int_{W^\perp}|\widehat h|^2=c\int|\hat h(\zeta)|^2|\zeta|^{-2}d\zeta$, a gain of $2^{-2j}$;
- the $L^\infty$ bound $\le\pi\|K_j\|_1\|f\|_\infty$;
- Lemma F with charts $A\in\mathbb R^{3\times3}$, of dimension 9.
The summability condition becomes $9-t<2-\alpha$. (Haar-measure (6,3) is already Bourgain's range.)

| $(n,k)$ | $\dim G(n,k)$ | threshold from this file | status |
|---|---|---|---|
| (5,2) | 6 | Haar (C1); Frostman $t>5+\alpha_*\approx5.9695$ | PROVED |
| (6,3) | 9 | Frostman $t>7+\alpha_*\approx7.9695$ | CONDITIONAL (Remark 5.3) |

---------------------------------------------------------------------------------------------------------------------

## 6. The five points an auditor must check

1. **[KZ] (111) as published.**
   - Verify the proof of the first conclusion of Lemma 38 and of Lemma 40, eq. (111), with the misprint corrections
     B1–B4.
   - Verify that nothing in it uses the false $\alpha''$-part of Lemma 38, (112), or the erroneous [GZ] §5.
   - Supply the step [KZ] omit, Proposition 32 ⟹ Proposition 37 (§3.3 item 7). Its exponents close with a factor
     $r^{-2/3}$ to spare. Still open are the anisotropic-cube technicality, which also affects the published proof of
     Proposition 14, and preservation of planiness within a stack of cubes.
   - Confirm that [KZ] Theorem 19, including the factor $(\delta^3|\mathbb T|)^{4/3}$, is [GZ] Proposition `techVersion3lin`
     (unchanged v2→v3) with $K$ bounded by [KR]/[Z].
   - The v2→v3 diff (§3.3) and App. A are the supporting evidence.
2. **[KZ] Proposition 11 at $(d,b)=(4-\alpha_*-\varepsilon_0,\,1-\alpha_*/3)$.**
   - Hypotheses: $1\le d\le4$ and $0\le b\le1$, with TE$(d,d,b)$ obtained from (111) by monotonicity in $a$ ($\lambda_Y\le C$).
   - Check the proof's bookkeeping (B6), and that its conclusion holds for arbitrary shadings of arbitrary
     direction-separated families with the factor $(\delta^3|\mathbb T|)^b$ kept.
3. **The conversion (§4).**
   - Lemma A ([KZ]'s Theorem 2 proof with $N$ kept).
   - Lemma B (duality with projectively separated directions; $b_*\le1$ enters through $\min(C,Z^{1/b})\le C^{1-b}Z$).
   - Lemma B′ (the exponent identity $\frac{p_0}q((4-D)+3(q-D))=4-p_0$).
   - Lemma C (the dyadic interpolation).
   - The $\varepsilon$-budget $\alpha_*+\varepsilon_0+\varepsilon<1$.
4. **The lift (§2.4).**
   - Smooth Littlewood–Paley pieces: Lemma 2.5 is exactly where the published MRL proof fails.
   - The constant in Lemma 2.4, and Riesz–Thorin in Lemma 2.6.
   - Lemma 2.7: the kernel bound, the tube covering, Lemma 2.2, and the Schwartz tails.
   - The fibration (Lemma 2.3), localization (Lemma 2.1), and the dyadic sum with $\alpha<1$ strictly.
5. **Measure theory, positivity, and novelty.**
   - Proposition 2.9 (lower semicontinuous approximation, Vitali–Carathéodory), Theorem 2.11 (outer measures,
     rescaling by $1/m$).
   - The literature check of §7: is the implication "[KZ]/[GZ] $\Rightarrow$ (5,2)" already known or refuted?

---------------------------------------------------------------------------------------------------------------------

## 7. Novelty red flag (for LIT / KILLER)

**What the literature I read says.**
- Li (Dec 2026, v2) states the lift for $\mathbb R^{m+1}$ Kakeya maximal hypotheses in $L^p\to L^p$ form, and applies it
  only in $\mathbb R^3$.
- His remark (line 269) is "even if we have the sharp Kakeya maximal estimate, we can only get an $L^{n-k+1}$-estimate".
  This concerns the endpoint $p=m+1$ and is not an obstruction.
- He calls Oberlin's 2010 range the best known.

**Plausible reasons the implication was missed.**
1. The $\mathbb R^4$ estimates beyond dimension 3 are stated in the unweighted form ([GZ] `mainThm`, [KZ] Thm 2). That is
   an $L^d\to L^1(S^3)$ bound, not the $L^p\to L^p$ bound Li's Theorem 1.4 asks for.
2. Both published values (3+1/28 and 3.0598) are wrong, and both corrections are unrefereed.

This file answers (1) twice: via the cardinality factor of (111) and Lemmas A–C, and via the $L^1$ lift (§4.7). It
answers (2) by using only (111).

**Suggested searches.**
- "(5,2)" / "(n,k)-Besicovitch" / "k-plane Besicovitch" together with "Katz–Zahl" / "planebrush" / "Guth–Zahl" after 2019.
- Papers citing Bourgain's Proposition 3.3 or Oberlin's Proposition 3.1 after 2018.
- Any statement that "a Kakeya maximal estimate in $\mathbb R^4$ at dimension $>3$ implies (5,2)".

**Suggested attacks.**
- Find a step of §4 that fails for some family. The most delicate are Lemma B's duality and Proposition 4.1's use of
  Proposition 11 with $b_*<1$.
- Find a flaw in the published proof of the first conclusion of Lemma 38 that v3 did not fix.

---------------------------------------------------------------------------------------------------------------------

## Appendix A. NUMERICAL check (exact symbolic and 60-digit arithmetic)

Script: `/agent/work/bes52c/code/kz_lemma38_check.py`, using sympy and mpmath. It re-derives the monomial exponents
in the proof of the first conclusion of [KZ] Lemma 38 and checks the iteration. Output (re-run 2026-12-05, all OK):

- The exponents in (pointwiseThetaBound), (boundInvolvingTheta) and (multiplicityBoundWrongPowerOfTubes) are correct
  ($\theta$ cancels).
- The Wolff interpolation exponents are correct. The resulting $\delta$-exponent equals $-\alpha'$ with the v3 sign.
- $1+\frac{47}{28}=\frac{75}{28}$.
- The fixed points are $\frac{257\mp\sqrt{17665}}{128}=0.969455126473790,\ 3.04616987352621$.
- $\alpha_1,\dots,\alpha_6=1,\ 0.979592,\ 0.972879,\ 0.970618,\ 0.969851,\ 0.969590$. The sequence decreases, stays
  $>\alpha_*$, and $\alpha_{60}-\alpha_*<10^{-12}$.
- The interpolation weights lie in $[0,1]$ on $[\alpha_*,1]$. Exactly: $100a^2-241a+189$ has negative discriminant, and
  $w_2=\frac{21}{25\alpha}\le1$ because $\alpha_*>\frac{21}{25}$.
- The $\lambda$-exponent inequality holds:
  $\text{lamexp}+\frac{321}{196}=-\frac{(\alpha-1)(4844\alpha-5391)}{196(13\alpha-27)}\ge0$ on $[\alpha_*,1]$, and $-\frac{321}{196}>-\frac{47}{28}$.
- $D_*=3.03054487353>3$, $\frac{75}{28}<D_*$, and $b_*=\frac{D_*-1}3$ exactly.
- $\alpha''(1)=\frac{24}{25}$, $\alpha''(\alpha_*)=0.94015$, $\alpha''(\frac34)=\frac34$. So the v2 claim "$\alpha''\le3/4$" fails.

## Appendix B. Misprints in the published [KZ] text (with v3 confirmation)

- **B1.** Proposition 14: the hypothesis "$\frac{4-d}3\le b$" and "$r^{d-4-3b}\ge1$" should read "$\frac{d-1}3\le b$" and
  "$r^{d-1-3b}\ge1$". The factor is $r^3(\delta/r)^{4-d}((\delta/r)^3n)^b=r^{d-1-3b}\delta^{4-d}(\delta^3n)^b$. Corrected in v3.
  Also the displayed exponent "$\frac{4-d}3$" in that proof should be $b$. All uses in [KZ] have $b=\frac{d-1}3$ exactly.
- **B2.** Lemma 38: "$\alpha'=\frac{118\alpha^2-121\alpha-189}{378-182\alpha}$" has the wrong sign; it gives $\alpha'(1)=-\frac{192}{196}$.
  The proof yields $\delta^{(118\alpha^2-121\alpha-189)/(378-182\alpha)}=\delta^{-\alpha'}$ with $\alpha'=\frac{-118\alpha^2+121\alpha+189}{378-182\alpha}$.
  Corrected in v3. Same misprint in the recursion in Lemma 40.
- **B3.** Lemma 38, first conclusion: "TE$(4-\alpha',75/28,1-\alpha/3)$" should read "TE$(4-\alpha',75/28,1-\alpha'/3)$ if
  $\alpha'\le\alpha$". The proof establishes RT$(4-\alpha',75/28,1-\alpha/3)$, which implies RT$(\ldots,1-\alpha'/3)$, and
  Proposition 14 then applies. Corrected in v3. Lemma 40 uses only the corrected form.
- **B4.** Lemma 40 proof: "TE$(4-\alpha_k,\frac{75}{28},1-\alpha_k)$" should read "$1-\alpha_k/3$".
- **B5.** Lemma 38, second conclusion, (112), and Theorem 2's $d=3.0598$: not a misprint but a false step ("$\alpha''\le3/4$").
  Replaced in v3. Not used.
- **B6.** Proposition 11 proof:
  - "$\lambda_{Y_3}\gtrapprox\delta^{-\varepsilon_1}\lambda_Y|\mathbb T|/|\mathbb T_3|$" should be $\delta^{+\varepsilon_1}$;
  - "$|\mathbb T|/|\mathbb T_3|\le1$" should be $\ge1$;
  - "$A:\mathbb R^3\to\mathbb R^3$" should be $\mathbb R^4\to\mathbb R^4$;
  - "$\tilde\delta^d$" in the first display should be $\tilde\delta^{4-d}$;
  - "$B(x_i,r)$" means $B(x_i,r_0)$.
  None affects the argument. Not changed in v3.
- **B7.** Bourgain (3.7): "$\varphi_j(x)=2^j\varphi(2^jx)$, $\varphi\in\mathcal S(\mathbb R)$" should read $2^{4j}$ and
  $\mathcal S(\mathbb R^4)$. Harmless.
