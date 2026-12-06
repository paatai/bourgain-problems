# besicovitch-52 (catalog ZB-028): (d,2)-Besicovitch sets, the case d = 5 -- DEEP STATUS

Role: DEEP STATUS + STATE OF THE ART. Written 2026-12-05 (PT). Downloads are in /agent/work/bes52/ (not committed).
Claim tags: PROVED (in the cited literature), PROVED-SKETCH (argued here, not audited), CONDITIONAL, FAILED,
CONJECTURE.

## 0. Bottom line

1. **Literature verdict: STILL OPEN.**
   - Every source up to Dec 2026 gives R. Oberlin's range $(1+\sqrt2)^{k-1}+k>n$ as the best positive-measure
     result for $(n,k)$-sets. That range excludes $(5,2)$, since $1+\sqrt2+2\approx4.41<5$.
   - The most recent such source is Li, arXiv:2610.33734v2 (2026-12-01); quotes are in Section 2.
   - What the literature does have for $(5,2)$ is **full Hausdorff dimension** (R. Oberlin, MRL 2007, using Wolff's
     $\mathbb R^4$ bound). So the open part is exactly positive measure.
2. **FLAG: the d = 5 case appears to follow from published results by a short argument that no source states.
   This is a potential quick new result and needs a careful audit.**
   - Bourgain's 1991 lift reduces $(5,2)$ to the following estimate (★): a Kakeya maximal bound in $\mathbb R^4$ at
     some dimension $d>3$, i.e. $\|M_\delta g\|_{L^p(S^3)}\lesssim\delta^{-\alpha/p}\|g\|_{L^p(\mathbb R^4)}$ with
     $\alpha=4-d<1$. The lift is formalized as R. Oberlin's Proposition "bourgainrecursive" (MRL 2007) and Li's
     Theorem 1.4 (2026).
   - Wolff's 1995 bound sits exactly at $d=3$ ($\alpha=1+$). That is why the literature stops at full dimension.
   - Since 2018 there are $\mathbb R^4$ statements beyond 3 that have the needed form after a standard conversion:
     - Katz–Zahl's two-ends assertions with $\lambda$-exponent $a\le d$, at $d=3.0305$ and at $d=3.0496$ (their
       Theorem 1.1). The paper is Rev. Mat. Iberoam. 2021; the numbers are from the corrected arXiv v3.
     - Moreira's at 3.06056 (2026, unrefereed).
     - The refereed Guth–Zahl/Zahl/Katz–Rogers bound at 3.025.
   - The conversion is Katz–Zahl's own two-ends reduction plus restricted weak type and interpolation (Section 5,
     B1). For the 3.025 bound it is a rotation or weak-type argument (B3/B4).
   - **No obstruction found.** The $\mathbb R^4$ papers never mention $k$-planes, and the $(n,k)$ papers never use
     post-Wolff $\mathbb R^4$ bounds.
3. **Conditional complete answer.** Suppose the unrefereed manuscript "Local smoothing for the Euclidean wave
   equation" (dated 2026-10-25, not on arXiv) is correct; it claims the Kakeya maximal conjecture with a
   logarithmic loss. Then Li's lift gives every $(n,k)$ with $k\ge2$, i.e. Bourgain's full $(d,2)$ statement.
   No source states this.

## 1. Original statement (verbatim; checked on the page image)

- **Paper:** J. Bourgain, "Besicovitch type maximal operators and applications to Fourier analysis", Geom. Funct.
  Anal. 1 (1991), no. 2, 147–187. DOI 10.1007/BF01896376. The same remark is in IHES preprint M/90/62.
- **Scan used:** Göttingen digitization scan, /agent/work/bes52/gafa1_LOG_0010.pdf. Journal p. 161 is PDF page 16;
  I rendered it and read it at 300 dpi.
- **Location:** Section 3, "Averages over Planes in R^4", Remark (3.5), p. 161, right after Proposition 3.3.
- **Quote:**
  "(3.5) The result of this section may be rephrased in the language of [Fal] by saying that there are no (4, 2)
  “Besicovitch sets”. The case (3, 2) was known and proved by various authors, using either geometric or Fourier
  Analysis techniques. The reader is referred to [Fal] for a survey. In [Fa2] it is claimed that (d, 2) Besicovitch
  sets do not exist in any dimension d. Unfortunately, the proof is incorrect and although the statement is most
  likely true, the problem is open in general (the case d ≥ 5 is open, to the best of the author’s knowledge)."
  - [Fal] is Falconer, The Geometry of Fractal Sets. [Fa2] is Falconer, "Sections of sets of zero Lebesgue
    measure", Mathematika 27 (1980).
- **Context on the same pages (verbatim):**
  - p. 161, first sentence of Section 3: "We will show in this section that a measurable set in R^4 containing a
    translate of any 2-plane (or simply intersecting the translate in a set of positive 2-dimensional Lebesgue
    measure) has positive measure."
  - p. 161, Proposition 3.3: "There is an a priori inequality ‖f*‖_{L^p_{G(4,2)}} ≤ c(p)‖f‖_p (3.4) for p > 2 and
    assuming f supported by the unit ball in R^4."
  - p. 148: "In general, it is shown that there are no Besicovitch (d, k)-sets provided the relation
    d ≤ 2^{k−1} + k (0.3) holds."
  - p. 163, Remark (3.24): "When studying the (d, k)-properties for larger k, it is more efficient to apply geometric
    dimension estimates to sets containing translates of k′-cubes, k′ ≥ 2, rather than using a Kakeya-maximal
    function estimate on a (k − 1)-Radon transform in dimension d − k + 1."
    - The route this remark sets aside (a Kakeya maximal estimate in dimension $d-k+1$) is the one that works for
      $(5,2)$ today.
- **Normalization:**
  - A $(d,k)$ Besicovitch set is a Lebesgue-null set containing a translate of every $k$-plane. Equivalently, up to
    the standard reduction, it contains a translate of the unit $k$-disc in every direction.
  - Bourgain's maximal function is $f^*(L)=\sup_x\int_{x+L}f$ on $G(d,k)$, for $f$ supported in $B(0,1)$.

## 2. Status entry (protocol format)

### ZB-028  (d,2)-Besicovitch sets, d ≥ 5 (target slug: d = 5)  -- STATUS: STILL OPEN

(This is the literature status. FLAG: the case d = 5 appears derivable from published results by a short argument;
see Sections 4–6. It is unaudited and recorded as a candidate quick new result.)

- **Evidence:** best results proved in the literature.
  - **Positive measure:**
    - $(3,2)$: Marstrand 1979.
    - $k>n/2$: Falconer 1980.
    - $2^{k-1}+k\ge n$: Bourgain, GAFA 1991. This includes $(4,2)$ with $N^2$ bounded on $L^p(\mathbb R^4)$ for
      $p>2$, which is sharp, and $(7,3)$ with $p>3$.
    - Simpler proof of Bourgain's range, plus maximal bounds: R. Oberlin, "Bounds for Kakeya-type maximal operators
      associated with $k$-planes", Math. Res. Lett. 14 (2007) 87–97, arXiv math/0512377. Di Plinio–Parissis cite
      it for the range $\tfrac73 2^{k-2}+k\ge n$.
    - $(1+\sqrt2)^{k-1}+k>n$: R. Oberlin, "Two bounds for the x-ray transform", Math. Z. (2010),
      DOI 10.1007/s00209-009-0589-5, arXiv math/0610942. This gives e.g. $(8,3)$ and $(18,4)$; never $(n,2)$ with
      $n\ge5$.
  - **Dimension:**
    - $(d,2)$-sets have Minkowski dimension $\ge(2d+3)/3$ (Alvarez) and Hausdorff dimension $\ge(2d+3)/3$
      (Mitsis, corrigenda). Both are as summarized in Oberlin's MRL paper.
    - Mitsis' 2004 full-dimension claim for $(n,2)$-sets is flawed, per Oberlin (math/0511646) and Rogers (MRL 2006).
    - Oberlin's MRL paper gives, from Wolff's bound, Hausdorff dimension
      $\ge\min\big(d,\max(d-\tfrac{d-k-1}{2^{k-1}}+1,\ d-\tfrac{d-k-1}{2^k})\big)$. This equals $5$ for $(5,2)$
      (full dimension) and $5.5$ for $(6,2)$.
    - Oberlin 2010: $\ge d-(d-k)/(1+\sqrt2)^k$.
  - **Other settings:**
    - Finite fields: Bueti (dimension bounds for $(d,k)$-sets in $F^d$).
    - Curved direction sets in $G(4,2)$: Rogers 2006.
    - Over $\mathbb Z_p$ and $\hat{\mathbb Z}$, every $(n,k)$ with $k\ge2$ holds: Dhar, arXiv:2312.02495.
    - Fractal direction sets: Li, arXiv:2610.33734 (2026):
      - sharp $t>k(n-k-1)+1$ for $2k>n$;
      - for $2k\le n$, conditional on a near-sharp Kakeya estimate in $\mathbb R^{n-k+1}$;
      - unconditional $(4,2,t)$ for $t>3$, via Wang–Zahl.
- **What remains:**
  - In the literature: positive measure for every $d\ge5$, starting with $d=5$.
  - After this report: $d=5$ seems to need only a write-up and audit (Section 5).
  - $d\ge6$ needs a Kakeya maximal bound in $\mathbb R^{d-1}$ at dimension $>d-2$, e.g. $>4$ in $\mathbb R^5$ where
    the best known is about 3.5. That is out of reach unconditionally, but true if the unrefereed Oct 2026 local
    smoothing manuscript is correct (Section 7).
- **Searches done:** full list in Section 10. In short:
  - arXiv API keyword, title and author queries;
  - Semantic Scholar citation graphs of Bourgain 1991 (365 citing records), Oberlin 2005/2007/2010, Katz–Zahl, Li;
  - general web searches and MathOverflow;
  - full TeX of every $\mathbb R^4$ Kakeya paper since 2017, and of Zahl's 2025 survey.
- **Most recent sources confirming openness:**
  - Li, arXiv:2610.33734v2 (2026-12-01), Section 1.1:
    - "The main conjecture is that $(n,k)$-sets have positive Lebesgue measure for $k\geq 2$."
    - "For the range $k\leq n/2$, Bourgain \cite{Bou91} improved Falconer's result to $2^{k-1}+k\geq n$. Oberlin
      \cite{Obe05} then gave a simple proof of Bourgain's result. Later, Oberlin \cite{Obe10} improved it to
      $(1+\sqrt{2})^{k-1}+k>n$, which is the best result so far."
    - Li's abstract on $2k\le n$: "In the range $2k\le n$, where translations can no longer be ignored, we obtain
      the same threshold via a lifting argument, conditional on the quantitative Kakeya estimate in dimension
      $n-k+1$."
  - Lai–Pang–Sethi–Wang, arXiv:2610.10603 (2026-10-07): "Currently, it is still an open problem to decide if an
    $(n,k)$-Besicovitch set exists for $k>1$."
  - Di Plinio–Parissis, arXiv:2610.02483 (2026-10-01; survey), Section 5.3: "it is not known whether
    $(d,n)$-Besicovitch sets exist for any $d>1$, while it is known that they do not exist when $d>n/2$ [38] or
    when $2^{d-1}+d\geq n$ [16], the latter improved to $\tfrac{7}{3}2^{d-2}+d\geq n$ in [64]."
    - In their notation $d$ is the plane dimension; [64] is Oberlin MRL 2007.
  - Pohoata–Zakharov, arXiv:2411.13395 (2024): "it is believed (\cite{Bourgain1991}, Remark 3.5) that already for
    $d= 2$ any $(n,d)$-Besicovitch set must have positive Lebesgue measure."
  - Dhar, arXiv:2312.02495 (2023): "The main conjecture about them is that $(n,k)$-Besicovitch sets do not exist
    for $k\ge 2$. So far, we only know this result for $k\ge \log_2(n)$ due to a work of
    Bourgain~\cite{Bourgain1991BesicovitchTM}."

## 3. The recursion (task 2): which estimate, in which dimension, with which exponents

### 3.1 Operators

- $N^kf(L)=\sup_x\int_{x+(L\cap B(0,1))}|f|$, for $L\in G(d,k)$. This is Oberlin's $\mathcal N^k$ and Bourgain's
  $f^*$.
- $M^k_\delta f(L)=\sup_a|L_\delta(a)|^{-1}\int_{L_\delta(a)}|f|$, the $\delta$-plate maximal operator.
- $M_\delta=M^1_\delta$ is the Kakeya maximal operator, with $G(d,1)\cong S^{d-1}/\pm$.

### 3.2 Statements in the literature

- **Oberlin, MRL 2007 (arXiv math/0512377), Section 3 "The $L^2$ method".** The same proposition is in
  math/0511646, with an extra $\epsilon$ when $\alpha\ge1$. TeX verbatim, with macros \ma $=\mathcal M$,
  \na $=\mathcal N$, \rea $=\mathbb R$:

  ```
  \begin{prop} \label{bourgainrecursive}
  Suppose $k,p \geq 2$ and that a bound for $\ma^{k-1}_\delta$ on $L^p(\rea^{d-1})$ of the form
  \|\ma^{k-1}_\delta f\|_{L^p(G(d-1,k-1))} \lesssim \delta^{-\frac{\alpha}{p}} \|f\|_{{L^p}(\rea^{d-1})}
  is known. Then if $\alpha \geq 1$ we have the bound
  \|\ma^k_\delta f\|_{L^{p}(G(d,k))} \lesssim \delta^{-\frac{\alpha - 1}{p}}\|f\|_{L^{p}(\rea^d)}
  for $f \in L^p(\rea^d)$.
  If $\alpha < 1$ we have the bound
  \|\na^k f\|_{L^{p}(G(d,k))} \lesssim \|f\|_{L^{p}(\rea^d)}
  for $f \in L^{p}(\rea^d)$ supported on $B(0,1)$.
  \end{prop}
  ```

  - Oberlin's attribution (verbatim): "The idea of expressing an average over a $k$-plane as the average over a
    $k-1$-plane of the $x$-ray transform and then ``unraveling'' the integration over $G(d,k)$ into a product
    integral over $\sph^{d-1}$ and $G(d-1,k-1)$ is also due to Bourgain, as he used it in Propositions 3.3 and 3.20
    of \cite{bg}."
- **Li, arXiv:2610.33734v2, Theorem 1.4 (label Kakeya-imply-(n,k,t)).** It is introduced by: "The idea follows the
  lifting argument of Bourgain \cite{Bou91} and Oberlin \cite{Obe05}." TeX verbatim:

  ```
  Suppose $m,n,k$ are positive integers with $n-k=m$ and $k\geq 2$. Let $t>k(n-k-1)+1$. Suppose that for some
  $0<\epsilon<t-k(n-k-1)-1$ and some $2\leq p<\infty$, we have
  \|\mathcal{M}^{m+1,1}_{\delta}(g)\|_{L^p(G(m+1,1))}\lesssim\delta^{-\epsilon/p}\|g\|_{L^p(\R^{m+1})},\;\supp g\subset B(0,1).
  Then  we have
  \|\mathcal{M}^{n,k}(f)\|_{L^p(\mu)}\lesssim\|f\|_{L^p(\R^n)},\;\supp f\subset B(0,1).
  where $\mu$ is a $t$-dimensional Frostman measure on $G(n,k)$.
  ```

- **Specialization to (5,2).** Take $(n,k)=(5,2)$ and $\mu$ the Haar measure on $G(5,2)$, so
  $t=\dim G(5,2)=6>k(n-k-1)+1=5$. The hypothesis then only asks for $\epsilon<1$, which is Oberlin's
  condition $\alpha<1$.

### 3.3 Mechanism for (5,2): the $\mathbb R^5$ analogue of Bourgain p. 161, (3.7)–(3.10)

- **Decomposition.** Write $f=\sum_{j\ge0}f_j$ (Littlewood–Paley). Fix $g=f_j$ and $\delta=2^{-j}$.
- **Plane average as a line average of the X-ray transform.** For orthonormal $\xi,\xi'$,
  $\int\!\!\int g(x+t\xi+t'\xi')\,dt\,dt'=\int\bar g_\xi(x+t'\xi')\,dt'\lesssim(|\bar g_\xi|)^*_\delta(\xi')$, up to
  Schwartz tails.
  - $\bar g_\xi$ is the X-ray transform in direction $\xi$. It lives on $\xi^\perp\cong\mathbb R^4$ and is
    essentially constant at scale $\delta$.
  - $(\cdot)^*_\delta$ is the Kakeya maximal function **in $\mathbb R^4$**, evaluated at
    $\xi'\in S(\xi^\perp)\cong S^3$.
- **Integrate over the fibration** $(\xi,\xi')\mapsto\mathrm{span}(\xi,\xi')$ of $G(5,2)$, using (★) in each
  $\xi^\perp$:
  $\|N^2f_j\|^p_{L^p(G(5,2))}\lesssim\int_{S^4}\|(\bar g_\xi)^*_\delta\|^p_{L^p(S^3)}d\xi
  \le C\delta^{-\alpha}\int_{S^4}\|\bar g_\xi\|^p_{L^p(\xi^\perp)}d\xi$.
- **X-ray gain.**
  - Since $\hat g$ lives where $|\eta|\sim2^j$: $\int_{S^4}\int_{\xi^\perp}|\bar g_\xi|^2\lesssim2^{-j}\|f\|_2^2$
    (Oberlin, Lemma "radontransform").
  - Interpolating with $L^\infty$: $\int_{S^4}\|\bar g_\xi\|_p^p\lesssim2^{-j}\|f\|_p^p$ for $2\le p\le\infty$.
- **Conclusion.** $\|N^2f_j\|_p\lesssim2^{-j(1-\alpha)/p}\|f\|_p$, which is summable in $j$ if and only if $\alpha<1$.

### 3.4 The estimate needed for (5,2)

(★) There exist $p\in[2,\infty)$ and $\alpha<1$ such that
$\|M_\delta g\|_{L^p(S^3)}\le C\delta^{-\alpha/p}\|g\|_{L^p(\mathbb R^4)}$ for $\operatorname{supp}g\subset B(0,1)$.

- Norms: $L^p$ over directions (on $S^3$) and $L^p$ over space ($\mathbb R^4$). A mixed norm $L^q_\omega$ with $q>p$
  only helps through Hölder on the compact $S^3$.
- In standard language: a Kakeya maximal estimate in $\mathbb R^4$ at dimension $d>3$. For example,
  $\|f^*_\delta\|_{L^d(S^3)}\lesssim\delta^{1-4/d-\varepsilon}\|f\|_{L^d}$ gives $\alpha=4-d+d\varepsilon$.
- General rule:
  - $(n,2)$ needs (★) in $\mathbb R^{n-1}$ with $\alpha<1$, i.e. dimension $>n-2$.
  - $(n,k)$ via Li's one-step lift needs $\epsilon<k-1$ in $\mathbb R^{n-k+1}$ (Haar measure), i.e. dimension
    $>n-2k+2$.

### 3.5 Exponent bookkeeping, and why Wolff is exactly the borderline

- **Necessary condition:** $\alpha(p)\ge\max(4-p,0)$. Take $g=1_{B(0,\delta)}$; then $M_\delta g\approx\delta$
  everywhere.
  - So (★) forces $p>3$.
  - The lift can never give $N^2$ on $L^p(\mathbb R^5)$ for $p\le3$, even assuming the full Kakeya conjecture. The
    conjecture is $p>5/2$.
- **What a Kakeya estimate at dimension $d$ gives:**
  - $p\le d$: $\alpha(p)=4-p+O(\varepsilon)$, by interpolation with the trivial $L^1\to L^\infty$ bound $\delta^{-3}$.
  - $p\ge d$: $\alpha(p)=4-d+O(\varepsilon)$, by interpolation with $L^\infty$.
  - So (★) holds if and only if $d>3$, and then it holds at **every** $p>3$.
- **Wolff** (Rev. Mat. Iberoam. 11 (1995)).
  - Exponent pair $(p,q)=(\tfrac{n+2}2,\tfrac{(n-1)(n+2)}n)=(3,\tfrac92)$ in $\mathbb R^4$:
    $\|f^*_\delta\|_{L^{9/2}(S^3)}\lesssim\delta^{-1/3-\varepsilon}\|f\|_{L^3}$.
  - This gives $\alpha=1+3\varepsilon$ for every $p\ge3$, and $\alpha\ge4-p>1$ for $p<3$.
  - So $\sum_j2^{j(\alpha-1)/p}$ diverges. Even an $\varepsilon$-free endpoint ($\alpha=1$) leaves $\sum_j1=\infty$.
  - The mixed norm $q=9/2>p$ cannot help. The lift integrates over $\xi'\in S^3$, and the $L^p$ X-ray gain
    $2^{-j/p}$ is sharp: for $f=e^{i2^jx_1}\varphi$, $|\bar f_\xi|\sim1$ when $\xi$ lies within $2^{-j}$ of $e_1^\perp$.
- **What Wolff plus the lift does give:** $\|M^2_\delta\|\lesssim\delta^{-\varepsilon}$, i.e. **full Hausdorff
  dimension, not positive measure**.
  - This is in the literature: Oberlin's MRL formula above equals 5 at $(5,2)$.
  - Oberlin's thesis says the same for $(8,3)$ with Wolff in $\mathbb R^6$: "By plugging this bound into Bourgain's
    original method, one may see that (8, 3) sets have full Hausdorff dimension, but not positive measure."
- **X-ray versus maximal.**
  - The lift needs the supremum over translates, i.e. the maximal form ($r=\infty$ in space).
  - Mixed-norm X-ray bounds $L^q_\xi L^r_x$ with $r<\infty$ feed Oberlin's other recursion (Prop. "maxopone",
    $\tilde\alpha=r\alpha/(p+r)$). That recursion shrinks $\alpha$ multiplicatively; it is the engine behind
    $(1+\sqrt2)^{k-1}$, which comes from Katz–Tao-type X-ray bounds with $r/p\to1+\sqrt2$.
  - For $k=2$ there is a single step from $M^1_\delta$ to $N^2$, so the input must be a Kakeya **maximal** bound in
    $\mathbb R^4$ with $\alpha<1$.

## 4. The $\mathbb R^4$ inputs (task 3): which have the needed form

Notation (Katz–Zahl):
- **TE(d,a,b):** for two-ends shadings of $\delta$-tubes in $\delta$-separated directions,
  $|\bigcup Y(T)|\ge c\lambda^a\delta^{4-d+\varepsilon}(\delta^3|\mathbb T|)^b$.
  - $b=(d-1)/3$ is Wolff's sharp mixed norm $(d,3d')$; $b=1$ is the diagonal.
- **Two-ends reduction** (Katz–Zahl, Prop. "twoEndsConditionThm"): TE$(d,d,b)$ implies the same bound, with
  $\lambda^d$, for **all** shadings.
- Katz–Zahl note (verbatim): "if Assertion $\mathbf{TE}(d,a,b)$ is true, then Assertion $\mathbf{TE}(d,a^\prime,b)$
  is also true for all $a^\prime\geq a$."
  - **So only assertions with $a\le d$ give maximal estimates.** With $a>d$ one gets Hausdorff dimension only.
- **U(d):** $\|\sum_{T}\chi_T\|_{d/(d-1)}\le C_\varepsilon\delta^{1-4/d-\varepsilon}$ for direction-separated
  families. By duality this is weak type $(d,1)$ for $f^*_\delta$, which as stated is weaker than (★).

| Input | Form actually proved | dim d | α = 4−d | Plugs into (★)? |
|---|---|---|---|---|
| Wolff, RMI 11 (1995) | maximal $L^3\to L^{9/2}(S^3)$, norm $\delta^{-1/3-\varepsilon}$ | 3 | 1+ | **NO**: exactly borderline (Section 3.5) |
| Wolff, mixed-norm X-ray (1998) | X-ray $L^{q_w}(L^{r_w})$ with $\epsilon$ Sobolev loss, $d=3$ only | – | – | **NO**: $\mathbb R^3$ |
| Łaba–Tao, "An X-ray transform estimate in $\mathbb R^n$", RMI 17 (2001) | for $d\ge4$, X-ray $L^{p_w}\to L^{q_w}_\xi L^{r}_x$ with $r=2(d+2)$ and loss $\frac{d-3}{2(d+2)}+\epsilon$ derivatives (Oberlin's summary). In $\mathbb R^4$: $L^3\to L^{9/2}L^{12}$, loss $\frac1{12}+\epsilon$; Hölder on tubes gives the maximal norm $\delta^{-1/4-1/12-\epsilon}=\delta^{-1/3-\epsilon}$ at $p=3$. Katz–Zahl quote its discrete form as $\|\sum\chi_T\|_{3/2}\le C_\varepsilon\delta^{-1/3-\varepsilon}m^{5/36}(\delta^3|\mathbb T|)^{7/9}$ | 3 | 1+ | **NO**: Wolff's exponent again; X-ray form ($r<\infty$) with derivative loss |
| Łaba–Tao, GAFA 11 (2001) | upper Minkowski dimension $>(n+2)/2$ | 3+ | – | **NO**: not a maximal bound |
| Katz–Łaba–Tao, Ann. of Math. (2000) | $\mathbb R^3$ (Minkowski) | – | – | **NO**: $\mathbb R^3$ |
| Guth–Zahl, Proc. LMS 117 (2018) 192–220, with Zahl (GAFA 2018) and Katz–Rogers (GAFA 2018) | U(d) (polynomial Wolff axioms); corrected from $3+1/28$ to $3+1/40$ | 3.025 | 0.975 | **YES**, via B3 or B4 (Section 5) |
| Katz–Zahl, Rev. Mat. Iberoam. 37 (2021) 317–359, doi 10.4171/rmi/1219; arXiv 1902.00989v3 | (i) Lemma "TwoEndsBoundCorrectTubeDependence": TE$(4-\alpha-\varepsilon,\,\tfrac{75}{28},\,1-\tfrac\alpha3)$ with $\alpha=\tfrac{257-\sqrt{17665}}{128}=0.96946$, so $a=2.679<d$ and $b=(d-1)/3$; (ii) Thm 1.1, U($d_1$). I recomputed that $d_1=3.049571$ is exactly the $a=d$ average of (i) and their TE$(4-\alpha'',13/4,1)$, so (ii) is in fact TE$(d_1,d_1,0.8867)$; (iii) TE$(d_0,13/4,\cdot)$ with $d_0=3.0598$ | (i) 3.0305; (ii) 3.0496; (iii) 3.0598 | (i) 0.969; (ii) 0.950 | (i), (ii) **YES via B1**. (iii) **NO**: $a>d$, Hausdorff dimension only. The published abstract claimed maximal dimension 3.059; v3 gives 3.049 |
| Borges–Chan–Chen–Liu–Xi–Zhan, arXiv:2511.22824 (2025) | U($d_0$), $d_0=(159+\sqrt{145})/56$; "we restrict ourselves to the diagonal case" | 3.0543 | 0.946 | **YES**, via B3/B4 (B1 if the underlying assertion is TE$(d_0,d_0,1)$) |
| Moreira, arXiv:2610.06181 (Oct 2026; unrefereed) | TE$(\tfrac{269}{89},\tfrac{179}{89},\tfrac{493}{534})$ and TE$(3.06056,\,3.06056,\,0.94314)$; the second has $a=d$ | 3.0606 | 0.939 | **YES via B1** |
| Rai Choudhuri, arXiv:2610.12480 (Aug 2026; unrefereed) | (i) TE$(4-\alpha_{RC}-\varepsilon,\,2.69,\,1-\tfrac{\alpha_{RC}}3)$ with $\alpha_{RC}=\tfrac{291-\sqrt{10593}}{196}=0.95958$; (ii) TE$(d_0-\varepsilon,\,13/4,\,1)$ with $d_0=\tfrac{13}{4}-\tfrac{12951-54\sqrt{10593}}{41972}=3.07385$. The main theorem is a Hausdorff dimension bound | (i) 3.0404; (ii) 3.0739 | (i) 0.960 | (i) **YES via B1**. (ii) **NO** directly ($a>d$); averages: see B2 |
| Rai Choudhuri, sticky (arXiv:2410.23579) | sticky Kakeya sets only | – | – | **NO** |
| Hickman–Rogers–Zhang (arXiv:1908.05589); Zahl (arXiv:1908.05314) | improvements for $n=5$, $n\ge7$ (HRZ) and $n\ne2,3,4,6$ (Zahl) | – | – | not $\mathbb R^4$. Relevant to $(6,2)$, which needs $>4$ in $\mathbb R^5$: far |
| Wang–Zahl (2025), $\mathbb R^3$ | quantitative Kakeya in $\mathbb R^3$ | – | – | wrong dimension; gives Li's $(4,2,t)$ |
| "Local smoothing for the Euclidean wave equation", manuscript dated 2026-10-25, **unrefereed**, not on arXiv | Corollary 9.1: $\|K_\delta f\|_{L^n(S^{n-1})}\le C_n[\log(2/\delta)]^{4/p_c}\|f\|_{L^n(\mathbb R^n)}$ | all $n$ | 0+ | **YES, CONDITIONAL**: all $(n,k)$, $k\ge2$ (Section 7) |

Katz–Zahl Theorem 1.1, TeX verbatim (arXiv v3, lines 70–76; \maxmlBoundSymbolic
$=3+\frac{2195737-13925\sqrt{17665}}{6959096}$, \maxmlBoundDecimal $=3.049$):

```
\begin{thm}\label{maximalFunctionEstimateBound}
Let $\tubes$ be a set of $\delta$-tubes in $\RR^4$ that point in $\delta$-separated directions. Then for each $\eps>0$, there exists a constant $C_{\eps}$ so that
\begin{equation}\label{maxmlFnBd}
\Big\Vert \sum_{T\in\tubes}\chi_T \Big\Vert_{d/(d-1)} \leq C_{\eps} \Big(\frac{1}{\delta}\Big)^{4/d-1+\eps},
\end{equation}
where $d=\maxmlBoundSymbolic\geq \maxmlBoundDecimal$. Furthermore,  every Besicovitch set in $\RR^4$ has Hausdorff dimension at least $\dimBoundSymbolic\geq \dimBoundDecimal$.
```

Their footnote on Guth–Zahl (verbatim): "Guth-Zahl \cite{GZ} originally claimed \eqref{maxmlFnBdConj} for
$d=3+1/28$, but that proof contained an arithmetic error that has since been corrected; the correct bound
established by that argument is $3+1/40.$"

## 5. The plug-in argument (sketch, tagged)

**Step A [PROVED in the literature].**
- Oberlin's Proposition "bourgainrecursive", or Li's Theorem 1.4 with $\mu$ the Haar measure ($t=6$, so the
  hypothesis is $\epsilon<1$): (★) implies $N^2$ bounded on $L^p(\mathbb R^5)$ for $f$ supported in $B(0,1)$.
- Both proofs take (★) as a black box.

**Step B: converting the published $\mathbb R^4$ statements into (★).**

- **B1 [PROVED-SKETCH; standard]. TE$(d,a,b)$ with $a\le d$ implies (★) for every $p>3$, with
  $\alpha(p)=4-\min(p,d)+O(\varepsilon)$.**
  1. Raise $a$ to $d$ (Katz–Zahl's note), then apply Katz–Zahl's Prop. "twoEndsConditionThm". This gives
     $|\bigcup Y(T)|\ge c_\varepsilon\lambda^d\delta^{4-d+\varepsilon}(\delta^3|\mathbb T|)^b$ for all shadings.
  2. For $E\subset B(0,1)$, take a maximal $\delta$-separated set of directions in
     $\{(1_E)^*_\delta>\lambda\}$, one tube per direction, and shadings $Y(T)=T\cap E$. This gives
     $|\{(1_E)^*_\delta>\lambda\}|\lesssim(\delta^{1-4/d-\varepsilon}|E|^{1/d}/\lambda)^{d/b}$, i.e. restricted weak
     type $(d,d/b)$, with $d/b\ge d$.
  3. Interpolate (Stein–Weiss) with $L^\infty\to L^\infty$ and with $L^1\to L^\infty$ (norm $\delta^{-3}$), then use
     Hölder on $S^3$.
  - Inputs:
    - Katz–Zahl (i): $d=3.0305$ (Rev. Mat. Iberoam. 2021; statement as in v3).
    - Katz–Zahl (ii): $d=3.0496$ (v3 statement; recomputed above).
    - Moreira: $d=3.06056$ (unrefereed).
    - Rai Choudhuri (i): $d=3.0404$ (unrefereed).
  - Moreira does the same passage: "the remark in Definition~$1.2$ of \cite{BCCLXZ} (or Proposition~$11$ of
    \cite{KZ}) implies that the Kakeya maximal estimate holds at dimension" 3.06056.
  - Li calls the analogous passage from a quantitative Kakeya (volume) estimate to a maximal estimate
    "A simple corollary".
- **B2 [FAILED as a direct route]. Assertions with $a>d$ do not convert directly.**
  - Examples: Katz–Zahl (iii), and Rai Choudhuri's main assertion TE$(3.0739,13/4,1)$.
  - The two-ends reduction is only available when $a\le d$. This is why Katz–Zahl's v3 maximal dimension is 3.049
    rather than 3.059.
  - TE assertions can be **averaged**. Since both are volume lower bounds for the same class of shadings,
    TE$(d_1,a_1,b_1)$ and TE$(d_2,a_2,b_2)$ give TE$(\theta d_1+(1-\theta)d_2,\ \theta a_1+(1-\theta)a_2,\
    \theta b_1+(1-\theta)b_2)$. Choose $\theta$ so that $a=d$ (recomputed numerically):
    - Rai Choudhuri (ii) with Wolff's TE$(3,2,\tfrac23)$, $\theta=0.1498$ on Wolff: TE$(3.06279,\,3.06279,\,0.950)$.
    - Rai Choudhuri (ii) with his own (i), $\theta=0.3345$ on (i): TE$(3.06267,\,3.06267,\,0.893)$.
    - Rai Choudhuri (ii) with Moreira's TE$(\tfrac{269}{89},\tfrac{179}{89},\tfrac{493}{534})$, $\theta=0.1484$ on
      Moreira's: TE$(3.06623,\,3.06623,\,0.989)$.
    - Check: Katz–Zahl (i) with their TE$(4-\alpha'',13/4,1)$, $\theta=0.3508$, reproduces their $d_1=3.049571$.
  - Side observation (unrefereed inputs; check normalizations): a Kakeya maximal estimate in $\mathbb R^4$ at
    dimension about 3.066, above Moreira's 3.06056. Moreira cites only Rai Choudhuri's 2024 sticky paper.
- **B3 [PROVED-SKETCH; needs audit]. Only U(d) is available: random rotations.**
  - Given $N$ tubes, take $R\approx\delta^{-3}/N$ independent random rotations about the centre.
  - The union of the rotated families splits into $O(\log1/\delta)$ direction-separated families (Chernoff bound
    plus a union bound over caps).
  - Pointwise $(\sum_iF_i)^{d'}\ge\sum_iF_i^{d'}$, so
    $\|\sum_{T}\chi_T\|_{d'}\lesssim\delta^{1-4/d-2\varepsilon}(\delta^3N)^{1/d'}$.
  - This is weak type $(d,d)$; Marcinkiewicz interpolation then gives (★) for every $p>3$.
- **B4 [PROVED-SKETCH]. Weak-type lift; Haar measure only; no conversion needed.**
  - Apply U(d) in each $\xi^\perp$ and Hölder in $\xi$:
    $|\{(\xi,\xi'):(\bar g_\xi)^*_\delta(\xi')>\mu\}|\lesssim\mu^{-1}\delta^{1-3/d-\varepsilon}\|f\|_d$.
  - This decays geometrically in $j$ when $d>3$. Summing with weights $2^{-\eta j}$ gives
    $|\{N^2f>\lambda\}|\lesssim\lambda^{-1}\|f\|_d$, which is enough for Step C.

**Step C [PROVED in the literature].**
- Oberlin, MRL 2007, introduction (TeX verbatim): "A limiting and rescaling argument shows that if $\na^k$ is bounded
  for some $p < \infty$ from $L^p(\rea^d)$ to $L^1(G(d,k))$, then $(d,k)$ sets must have positive measure."
- The weak-type bound from B4 suffices: apply it to $f=1_{E_\delta\cap B}$.
- See also Li, Section 4.

**Resulting statements** [PROVED-SKETCH; CONDITIONAL on auditing Steps B1/B3; refereed inputs suffice for R1 and
R2]:
- **(R1)** $N^2$ is bounded on $L^p(\mathbb R^5)$, for $f$ supported in $B(0,1)$, for **every** $p>3$. Here $p>3$ is
  the limit of the lift method (Section 3.5).
- **(R2)** Every $(5,2)$-set has positive Lebesgue measure: **there are no (5,2)-Besicovitch sets** (Bourgain's
  $d=5$ case).
- **(R3)** $(5,2,t)$-sets have positive measure for $t>9-d^*$. Li's sharp conjectural threshold is $t>5$;
  $\dim G(5,2)=6$.
  - Katz–Zahl ($d^*=3.0496$): $t>5.9504$. With the fully refereed 3.025: $t>5.975$.
  - Moreira (unrefereed): $t>5.9394$.
  - The B2 average (unrefereed, unchecked): $t>5.9338$.
- **(R4)** $(6,3,t)$-sets have positive measure for $t>11-d^*$, i.e. $7.9504$ (Katz–Zahl), $7.9394$ (Moreira) or
  $7.9338$ (B2 average); $\dim G(6,3)=9$.
  - This is the other $(n,k)$ with $2k\le n$ whose lift lands in $\mathbb R^4$.
  - In the range $2k\le n$, Li states only $(4,2,t)$ unconditionally (his Corollary 1.6).

**Robustness.**
- The weakest Katz–Zahl input, assertion (i) at $d=3.0305$ (an iteration starting from Wolff's TE$(3,2,\tfrac23)$),
  suffices through B1. That route uses only Katz–Zahl's own two-ends reduction with $a\le d$.
- Independently, Guth–Zahl/Zahl/Katz–Rogers at 3.025 suffice through B3 or B4.

## 6. Why do experts still call (5,2) open? (search for an obstruction)

No mathematical obstruction found. The evidence points to an oversight:

1. **Chronology.**
   - The $(n,k)$ machinery dates from Bourgain 1991 and Oberlin 2005–2010. Oberlin computed the Wolff-based
     consequences, full dimension for $(5,2)$ (MRL 2007), when Wolff's dimension 3 was the best in $\mathbb R^4$.
   - The first $\mathbb R^4$ maximal bound beyond 3 is Guth–Zahl (arXiv Jan 2017; published 2018; corrected to
     $3+1/40$), together with Zahl 2018 and Katz–Rogers 2018.
2. **The $\mathbb R^4$ papers never mention $k$-planes or $(n,k)$-sets.** I checked the full TeX of Guth–Zahl,
   Katz–Zahl, Borges et al., Moreira, both Rai Choudhuri papers, Kulkarni (arXiv:2611.41538) and Zahl's 2025 survey
   (arXiv:2512.09397).
3. **The $(n,k)$ papers I read never use $\mathbb R^4$ inputs:** Dhar 2023, Pohoata–Zakharov 2024, Fiedler (J. Geom.
   Anal. 2026), Lai–Pang–Sethi–Wang 2026, the Di Plinio–Parissis survey 2026, and Li 2026.
   - Li's Theorem 1.4 is exactly the needed lift, but it is phrased with a small $\epsilon$ and combined only with
     the near-sharp quantitative estimate (his Theorem 1.5 and Corollary 1.6).
   - With the Haar measure on $G(5,2)$ the hypothesis is only $\epsilon<1$. This specialization is not noted.
4. **Li's two "obstructions" do not apply.**
   - His subsection "Obstruction when $2k\le n$" concerns his $L^2$ method, and Frostman measures of dimension
     exactly $k(n-k-1)+1$ (Prop. "translation-not-remove").
   - His remark "even if we have the sharp Kakeya maximal estimate, we can only get an $L^{n-k+1}$-estimate for the
     operator $\mathcal{M}^{n,k}$" concerns $L^p$ ranges, not positivity.
5. **Form mismatch.**
   - The $\mathbb R^4$ results are stated as tube-counting or two-ends volume bounds, while Oberlin and Li assume the
     operator bound (★).
   - Katz–Zahl's own abstract-level correction (3.059 to 3.049) shows that the passage from volume bounds to maximal
     bounds needs care ($a\le d$). The conversion used here respects it.

**Audit checklist before claiming anything:**
- (a) Oberlin's hypothesis is stated "on $L^p(\mathbb R^{d-1})$". The local version gives the global one by summing
  over unit cubes; check this, and the Schwartz tails of $\bar g_\xi$, in Oberlin's and Li's proofs.
- (b) Katz–Zahl's Prop. "twoEndsConditionThm" for $b<1$ and with the shading density convention ($\lambda_Y$) used in
  B1, step 2.
- (c) Katz–Zahl (i): its base case (Wolff's TE$(3,2,\tfrac23)$ via their robust-transversality reduction), the
  iteration, and whether the published (2021) and v3 versions agree on it. v3 has visible slips that do not affect
  the logic: the proof of Thm 1.1 cites (Ass2) where (Ass3) is meant; it writes "256" for "257" and "$4-d_1=$" for
  "$d_1=$"; and (Ass2)/(Ass3) are written with $b=0$ although the lemma gives $b=1$.
- (d) B3 details, if used: concentration bounds and preservation of the support ball.
- (e) Re-run the Section 3.3 computation with explicit constants.
- (f) Novelty: one more search (talk abstracts, theses). Do not contact anyone.

## 7. Conditional complete answer (unrefereed input)

- The manuscript "Local smoothing for the Euclidean wave equation" is dated 2026-10-25, unrefereed and not on
  arXiv; it circulated online.
  - It claims Sogge's local smoothing conjecture in all dimensions. Its abstract says: "We also prove the Kakeya and
    Nikodym maximal conjectures; in particular, every Euclidean Kakeya set has full Hausdorff dimension."
  - Its Corollary 9.1 gives $\|K_\delta f\|_{L^n(S^{n-1})}\le C_n[\log(2/\delta)]^{4/p_c}\|f\|_{L^n(\mathbb R^n)}$.
- Kulkarni (arXiv:2611.41538, 2026-11-30) treats it as settling Kakeya: "[...] proves Sogge's local smoothing
  conjecture for the wave equation in every dimension. The local smoothing conjecture is known to imply the Kakeya
  conjecture, so that manuscript settles the Kakeya conjecture in all dimensions."
- **[CONDITIONAL]** If the manuscript is correct, Li's Theorem 1.4 hypothesis holds for every $\epsilon>0$, at
  $p=n-k+1$, in every dimension. Hence:
  - every $(n,k)$-set with $k\ge2$ has positive measure. This includes all $(d,2)$, i.e. Bourgain's
    "most likely true" statement.
  - Li's sharp threshold $t>k(n-k-1)+1$ holds for all $2k\le n$ (his Theorem 1.5 becomes unconditional).
  - $N^k$ is bounded on $L^p(\mathbb R^n)$ for $p>\max(2,\,n-2k+2)$, the limit of the lift (to be checked).
- I found no source stating this corollary.

## 8. State of the art (10 lines)

1. $(n,k)$-sets are known to have positive measure for:
   - $k>n/2$ (Falconer 1980; Marstrand 1979 for $(3,2)$);
   - $2^{k-1}+k\ge n$ (Bourgain 1991; $(4,2)$ with $N^2$ on $L^p$, $p>2$, sharp);
   - $(1+\sqrt2)^{k-1}+k>n$ (R. Oberlin 2010), called "the best result so far" by Li in Dec 2026.
2. $(5,2)$ is the smallest case outside these ranges. Bourgain (1991, Remark (3.5), p. 161) calls $(d,2)$ "most
   likely true" and says the case $d\ge5$ is open.
3. Dimension:
   - $(5,2)$-sets have full Hausdorff dimension (Oberlin 2007, from Wolff's bound);
   - $(d,2)$-sets have dimension $\ge(2d+3)/3$ (Mitsis, corrected);
   - Mitsis' full-dimension claim for all $(n,2)$ is flawed.
4. Other fields: Dhar 2023 proves all $(n,k)$ with $k\ge2$ over $\mathbb Z_p$ and $\hat{\mathbb Z}$ (sharp Kakeya
   over $\mathbb Z/N\mathbb Z$ plus Oberlin's lift).
5. Fractal direction sets: Li 2026 proves the sharp $t>k(n-k-1)+1$ for $2k>n$. For $2k\le n$ it is conditional,
   except $(4,2,t)$ with $t>3$ via Wang–Zahl.
6. Mechanism: a Kakeya maximal bound in $\mathbb R^{n-1}$ with $\delta^{-\alpha/p}$ and $\alpha<1$ gives $(n,2)$.
   Wolff's $\mathbb R^4$ bound has $\alpha=1+$, the exact borderline.
7. $\mathbb R^4$ Kakeya maximal bounds beyond 3:
   - Guth–Zahl/Zahl/Katz–Rogers: 3.025 (2018);
   - Katz–Zahl: 3.0496 (2021; v3);
   - Borges et al.: 3.054 (2025);
   - Moreira: 3.0606 (Oct 2026).
   Rai Choudhuri's 3.0739 (Aug 2026) is a Hausdorff bound only.
8. **Flagged plug-in (unaudited, not in the literature):** these bounds give (★) with $\alpha\approx0.94$–$0.975<1$.
   That would give no $(5,2)$-Besicovitch sets, $N^2$ bounded on $L^p(\mathbb R^5)$ for $p>3$, and $(5,2,t)$-sets
   positive for $t>5.951$ ($t>5.940$ using Moreira).
9. Barriers:
   - The lift cannot give $p\le n-2k+2$ ($=3$ for $(5,2)$); the conjecture is $p>n/k$.
   - $(6,2)$ needs dimension $>4$ in $\mathbb R^5$; the best is about 3.5.
10. Conditional: the unrefereed Oct 2026 local smoothing manuscript (Kakeya maximal with log loss), combined with
    Li's Theorem 1.4, gives all $(n,k)$ with $k\ge2$.

## 9. Top 3 feasible new-result ideas (ranked)

1. **"There are no (5,2)-Besicovitch sets" (write and audit).**
   - Theorem: $N^2$ is bounded on $L^p(\mathbb R^5)$ for every $p>3$, for $f$ supported in $B(0,1)$.
   - Corollaries: $(5,2)$-sets have positive measure; $(5,2,t)$ for $t>9-d^*$; $(6,3,t)$ for $t>11-d^*$.
   - Proof: Li's Theorem 1.4 / Oberlin's Proposition, plus B1 with Katz–Zahl (i) or (ii). Fallback: B3/B4 from
     Guth–Zahl 3.025.
   - Effort: a few hours of writing plus the protocol audit (hostile auditor plus blind reconstruction).
   - Main risks: a hidden gap in the conversion, and novelty. Run audit items (a)–(f).
2. **A systematic table of unconditional $(n,k,t)$ thresholds for $2k\le n$** via Li's lift and the best Kakeya
   maximal bound in $\mathbb R^D$, $D=n-k+1$.
   - Threshold: $t>k(n-k-1)+1+(D-d_K(D))$ whenever this is $<k(n-k)$.
   - Examples with Wolff's $d_K(D)=(D+2)/2$, to be improved where better $\mathbb R^5$, $\mathbb R^7$ bounds apply
     (Hickman–Rogers–Zhang, Zahl):
     - $(7,3,t)$: $t>11.5$, versus $\dim G(7,3)=12$;
     - $(8,4,t)$: $t>14.5$, versus 16;
     - $(9,4,t)$: $t>19$, versus 20;
     - $(10,4,t)$: $t>23.5$, versus 24.
   - Optional side note: the averaged $\mathbb R^4$ maximal dimension of about 3.066 (B2).
   - Low risk, modest novelty.
3. **The conditional full resolution, and the lift barrier.**
   - Assuming a Kakeya maximal estimate with polylogarithmic (or $\delta^{-\epsilon}$) loss in $\mathbb R^{n-k+1}$
     (claimed by the unrefereed Oct 2026 manuscript), prove:
     - all $(n,k)$-sets with $k\ge2$ have positive measure;
     - the sharp $(n,k,t)$ thresholds hold for all $2k\le n$;
     - $L^p$ bounds for $N^k$ hold for $p>\max(2,n-2k+2)$.
     Label the result CONDITIONAL.
   - Stretch goal (hard): beat the lift barrier for $(5,2)$, i.e. $N^2$ on $L^p(\mathbb R^5)$ for some $p\le3$.
     The X-ray extremizers (modulated bumps) and the Kakeya extremizers (bushes) differ, so a joint argument might
     gain.

## 10. Searches done (every query; through 2026-12-05)

**arXiv API** (export.arxiv.org/api/query):
- Metadata lookups:
  - `id_list=2610.33734` (v1 2026-10-24, v2 2026-12-01);
  - `id_list=math/0610942`.
- Author and title queries:
  - `au:"Richard Oberlin"` (19 hits); `au:Oberlin_R` returned nothing;
  - `ti:planebrushes` (3 hits);
  - `ti:"polynomial Wolff axioms"` (5 hits).
- Keyword queries (sorted by date, descending):
  - `abs:Besicovitch AND abs:planes`: 21 hits, none on positivity for $(n,k)$.
  - Zero hits: `abs:Besicovitch AND abs:"k-planes"`; `abs:"(d,k)" AND abs:Besicovitch`; `abs:"(n,k)-Besicovitch"`;
    `abs:"Besicovitch sets" AND abs:"k-dimensional"`; `abs:Kakeya AND abs:"k-dimensional planes"`.
  - `abs:"(n,k)-sets"`: nothing relevant.
  - `abs:Kakeya AND abs:"k-plane"`: 6 hits, including Li 2610.33734.
  - `ti:"k-planes" AND abs:Kakeya`: 2 hits, including Bueti math/0609337.
  - `abs:Besicovitch AND abs:Grassmannian`: 1 hit, irrelevant.
  - `ti:Besicovitch AND abs:plane`: 8 hits, irrelevant.
  - `ti:"Local smoothing for the Euclidean wave equation"`: 0 hits.
  - `abs:"local smoothing" AND abs:"wave equation" AND abs:Kakeya`: 2 hits, irrelevant.
- Abstract lookups by id: 2511.22824, 2610.06181, 2610.12480, 2410.23579, 2512.09397, 2508.18257, 2105.11414,
  2312.02495, 2607.00366, 2610.37419, 2606.29993, 1908.05589, 1908.05314, 2610.02483, 2610.10603, 2411.13395,
  2608.22209, 2609.06556.

**Semantic Scholar citations:**
- Bourgain GAFA 1991 (DOI:10.1007/BF01896376): 365 records, filtered to 2017–2026 titles on
  planes/flats/Besicovitch/Grassmann/Radon/X-ray/Kakeya. About 40 titles inspected; none deduces new $(n,k)$
  positivity.
- Oberlin math/0512377: 15 citing.
- Oberlin math/0610942: 13 citing.
- Oberlin math/0511646: 3 citing.
- Katz–Zahl 1902.00989: 16 citing. This found Borges et al., Moreira, Rai Choudhuri ×2, Kulkarni and Zahl's survey.
- Li 2610.33734: 0 citing.

**General web search** (machine summaries ignored; only primary sources used):
- "(5,2)" Besicovitch sets 2-planes R^5 positive measure Kakeya maximal R^4
- Besicovitch sets of 2-planes in R^5 Katz Zahl planebrush consequence k-plane maximal operator
- (n,k)-Besicovitch sets 2026 k-plane maximal function new result
- "(5,2)-sets" OR "(5,2)-Besicovitch" positive Lebesgue measure 2-planes
- mathoverflow Besicovitch sets k-planes (n,k) open problem 2-planes R^5
- Kakeya maximal estimate R^4 dimension greater than 3 implies k-plane Besicovitch R^5 Bourgain lifting Oberlin
  recursion
- site:mathoverflow.net Besicovitch set planes "positive measure" k-dimensional

**MathOverflow:** site search for "Besicovitch k-planes": no thread on $(n,k)$ positivity.

**Full texts read (TeX or PDF):**
- Bourgain GAFA 1991: OCR plus page images of pp. 147–148, 161, 163.
- R. Oberlin: math/0511646, math/0512377 (introduction, dimension formulas, Section 3), math/0610942
  (introduction), and his thesis (web text).
- Li 2610.33734v2: abstract, Section 1, Theorem 1.4, Sections 3–4, and the subsection "Obstruction when $2k\le n$".
- Katz–Zahl v3: Thm 1.1, TE definition, two-ends reduction, the Lemmas, and the proof of Thm 1.1; recomputed
  $d_1$ and $d_0$.
- Guth–Zahl 1701.07045.
- Borges et al. 2511.22824.
- Moreira 2610.06181 (abstract, introduction, the final bootstrap and maximal-estimate section).
- Rai Choudhuri 2610.12480 (introduction, two-ends section, final lemmas).
- Kulkarni 2611.41538.
- Zahl survey 2512.09397.
- Dhar 2312.02495.
- Pohoata–Zakharov 2411.13395.
- Di Plinio–Parissis 2610.02483 (Section 5.3).
- Lai–Pang–Sethi–Wang 2610.10603 (introduction).
- Fiedler, J. Geom. Anal. 2026 (introduction).
- Mitsis, Rev. Mat. Iberoam. 2004 (introduction).
- Rogers, MRL 2006 (introduction).
- The Oct 2026 local smoothing manuscript (abstract, introduction, Corollary 9.1).
