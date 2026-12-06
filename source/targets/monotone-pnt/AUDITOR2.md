# AUDITOR2: hostile audit of `BLIND1.md`, section "Independent reconstruction" (target `monotone-pnt`)

Role: hostile auditor 2, project BOURGAIN72 (owner Paata Ivanisvili). Written 2026-12-05 13:47 PT.

Object: the random-restriction proof in `BLIND1.md`, section "Independent reconstruction" (its §§0–4 and the
ten-line summary). The proof shows that (P2) and the prime number theorem imply, for every monotone
$f:\{0,1\}^n\to\{0,1\}$ vanishing on even numbers, with $\mu=2^{-n}\sum_x f(x)$,
$\sum_{0<x<2^n}\Lambda(x)f(x)=2^{n+1}\mu+O(2^n n^{-1/14}(\log n)^3)$, two-sided and uniformly in $f$.

Files read: `PROTOCOL.md`, `BLIND1.md`, `NOTE.md`, the arXiv v1 TeX `/agent/work/arxiv/txt/1211.6760v1.txt`, and
a keyword search of `STATUS.md` (only to learn which version of Proposition 2 the project has seen). I did not open
`CONSTRUCTOR.md`, `ALT.md`, `KILLER.md`, any other audit file, or any other worker's code.
Scripts and outputs: `code/auditor2/`.

## Verdict: VALID

The conditional theorem is correct as stated: (P2), exactly as printed in arXiv:1211.6760v1 (2.4), plus the PNT
with classical error, give the two-sided asymptotic formula with error $\le 6\cdot2^n n^{-1/14}(\log n)^3$ for
$n\ge n_1$, uniformly over all monotone $f$ supported on odd numbers. I found no gap. Every identity was re-derived
by hand and checked in exact rational arithmetic, and the key inequality (Proposition A) was also tested against the
exact worst-case monotone $F$, computed by a min-cut. The issues below are wording and precision points; none
changes the result, so no fix is required for validity.

Status tag: CONDITIONAL on (P2) (arXiv v1 statement). The PNT and elementary Fourier–Walsh analysis are the only
other inputs. Auditor rating: VALID.

## Step-by-step audit

### Duty 1: reduction to the odd half-cube

- **Normalisation.** $m=n-1$, $\iota(y)=1+\sum_{j=1}^{n-1}y_j2^j$, $G=\Lambda\circ\iota$, $F=f\circ\iota$. Since
  $f=0$ on even $x$, $\sum\Lambda f=\sum_yG(y)F(y)=2^m\mathbb E[GF]$, and $\mathbb E F=2^{-m}\sum_{x\text{ odd}}f=2\mu$.
  Then $2^m\,\mathbb E G\,\mathbb E F=2^n\mu\,\mathbb E G$. Correct.
- **$\mathbb E G=2+O(e^{-c\sqrt n})$.** The only even $x<2^n$ with $\Lambda(x)\ne0$ are $2^k$, $1\le k\le n-1$, so
  $\sum_{x\text{ odd}<2^n}\Lambda=\psi(2^n-1)-(n-1)\log2$, and the classical PNT gives the claim. Also
  $\Lambda(1)=0$, so $G(0)=0$. Correct. Numerically $\mathbb E G=1.99998$ at $n=27$.
- **$\mathbb E G^2\le2n$.** We have $\mathbb E G^2\le2^{-m}\max\Lambda\cdot\psi(2^n)\le2^{-m}(n\log2)\psi(2^n)
  =2n\log2\,(1+o(1))$. This is correct with room to spare: since $2\log2\approx1.386<2$, the bound holds for large
  $n$. The true size is $\mathbb E G^2=2(n\log2-1)+o(1)$, from $\sum_{x\le X}\Lambda(x)^2=X\log X-X+o(X)$.
  Numerically: $35.428$ at $n=27$, against $2(27\log2-1)=35.430$ and $2n=54$. It holds for every $n\in[8,27]$
  (`out_lambda.txt`, part (b)).
- **Lemma 1, $\hat G(T)=\hat\Lambda(T)-\hat\Lambda(T\cup\{0\})$.** Sign and normalisation are correct:
  $w_T-w_{T\cup\{0\}}=2x_0w_T$, and $2\cdot2^{-n}=2^{-(n-1)}$. For $T\subseteq\{1,\dots,n-1\}$ we have
  $w_T(\iota(y))=w_T(y)$. Checked exactly (int64 Walsh transforms) for random integer functions, $n=2,\dots,14$.
  The identity is linear in the function, so this tests it fully. With the true $\Lambda$ at $n=20$ the maximum
  deviation is $1.7\times10^{-16}$.
- **Transfer of (P2).** If $1\le|T|\le n_0-1$, then $S=T$ and $S=T\cup\{0\}$ both satisfy $|S|\le n_0$ and
  $S\ne\emptyset,\{0\}$. The two families are disjoint (one avoids $0$, the other contains it) and each map is
  injective. So $\sum_{1\le|T|\le n_0-1}\hat G(T)^2\le2\sum_{\text{(P2) range}}\hat\Lambda(S)^2<2e^{-n^{3/7}}$.
  Correct.
- A sharper form is also true but not needed. Since $\hat\Lambda(T)+\hat\Lambda(T\cup\{0\})=2^{1-n}\sum_{x\text{ even}}\Lambda w_T$,
  we get $\hat G(T)=2\hat\Lambda(T)+O(n2^{-n})$. Numerically, at $n=20$,
  $\hat\Lambda(\emptyset)+\hat\Lambda(\{0\})=2.51\times10^{-5}=2^{1-n}(n-1)\log2$ exactly.

### Duty 2: the sandwich

- $F$ is nondecreasing and $(u,v)\le(u,1_J)$ coordinatewise, so $F(u,v)\le F(u,1_J)$. Likewise
  $F(u,v)\ge F(u,0_J)$. Multiply by $G\ge0$ and average.
- $J\subseteq\{1,\dots,n-1\}$, so the digit $x_0=1$ is never changed and every point stays odd. This is why
  working on the half-cube matters: on the full cube, setting $x_0=0$ would leave the support of $G$.
- Both hypotheses are essential, and the numerics show it. With a signed $G$, the averaged sandwich fails in
  142/200 random instances (151/200 for the second seed). A non-monotone $F$ (parity) breaks both the sandwich and
  Proposition A itself, with certified violations at $m=10$, $\delta\in[0.05,0.18]$ (control C1).
- With monotone $F$ and $G\ge0$, the pointwise sandwich (every $J$ and every $y$) and the averaged sandwich held in
  all 21,942 exact instances.

### Duty 3: replacing $G$ by $G_J$, and the factor $\tfrac12$

- **The replacement is exact.** For fixed $J$, $F(\cdot,1_J)$ depends only on $u=y_{J^c}$, so
  $\mathbb E_y[G(y)F(u,1_J)]=\mathbb E_u[G_J(u)F(u,1_J)]$. Equality held in every exact test.
- **Why $\tfrac12$.** $\mathbb E_u G_J=\mathbb E G$, so
  $\mathbb E_u[G_JF_J^+]-\mathbb E G\,A_J^+=\mathbb E_u[(G_J-\mathbb E G)(F_J^+-A_J^+)]$, and Cauchy–Schwarz gives
  at most $\|G_J-\mathbb E G\|_2\,\mathrm{Var}(F_J^+)^{1/2}$. A $[0,1]$-valued function has variance at most
  $A(1-A)\le\tfrac14$. Equivalently: pair the mean-zero factor $G_J-\mathbb E G$ with $F-\tfrac12$, use
  $\|F-\tfrac12\|_\infty\le\tfrac12$, then $\|\cdot\|_1\le\|\cdot\|_2$.
- The constant is sharp. For $G=1+c\,w_{\{j\}}$ and $F$ the dictator $y_j$, the ratio of the left side of
  Proposition A to the minimised right side tends to 1 as $\delta\to0$; the exact worst-case computation gives
  0.9998 (`out_worstcase.txt`).

### Duty 4: the random model and Lemma 2

- **Model.** Each coordinate goes into $J$ (is fixed) with probability $\delta$ and stays free with probability
  $1-\delta$, independently. Averaging $w_T(u,v)$ over $v$ gives $0$ unless $T\cap J=\emptyset$. So
  $G_J=\sum_{T\subseteq J^c}\hat G(T)w_T$ on $\{0,1\}^{J^c}$, and Parseval holds for the uniform measure on
  $\{0,1\}^{J^c}$, whose dimension depends on $J$. Then $\Pr(T\subseteq J^c)=(1-\delta)^{|T|}$.
- **Checks.** Verified exactly both per $J$ (Parseval on $\{0,1\}^{J^c}$) and after averaging over all $J$. The wrong
  damping $\delta^{|T|}$ is detected in every applicable instance (control C3).
- **Bound.** Split at level $n_0$:
  $V(\delta)\le2e^{-n^{3/7}}+(1-\delta)^{n_0}\,\mathbb E G^2\le2e^{-n^{3/7}}+e^{-\delta n_0}\cdot2n=2e^{-n^{3/7}}+2n^{-2}\le3n^{-2}$.
  Correct. The high part keeps $T=\emptyset$, which only weakens the bound, and (P2) is never used above level
  $n_0$.

### Duty 5: the bias term (Lemma 3)

- **Product measure.** With $y$ uniform and $J$ independent, $y\vee1_J$ has independent coordinates, each equal to
  $1$ with probability $\delta+\frac{1-\delta}2=\frac{1+\delta}2$. The density is $D_+=\prod_j(1+\delta(2y_j-1))$,
  with $\mathbb E D_+^2=(1+\delta^2)^m$.
- **$\chi^2$ bound.** $|\mathbb E[(D_+-1)(F-\mathbb E F)]|\le\big((1+\delta^2)^m-1\big)^{1/2}\cdot\tfrac12$. The
  constant $\tfrac12$ is the same variance bound as in duty 3. Monotonicity is not used. For $0_J$, use
  $y\wedge1_{J^c}$ with bias $\frac{1-\delta}2$.
- **Checks.** The identity was verified exactly. The bound was verified exactly in squared form, in both versions
  ($\mathrm{Var}(F)\cdot a$ and $a/4$, where $a=(1+\delta^2)^m-1$). The wrong bias $p=\delta$ is detected in every
  applicable instance (control C4).

### Duty 6: parameters and arithmetic

- **Choice of $n_0$.** $n_0=\lceil n^{4/7}(\log n)^{-2}\rceil-1$ lies strictly below $n^{4/7}(\log n)^{-2}$, so it is
  admissible in (P2). With $\delta=3\log n/n_0$ we get $\delta n_0=3\log n$ exactly, and
  $\delta\le6n^{-4/7}(\log n)^3$ once $n_0\ge\frac12n^{4/7}(\log n)^{-2}$.
- **Smoothing term.** If $\delta^2m\le1$, then $(1+\delta^2)^m-1\le e^{\delta^2m}-1\le2\delta^2m$, using
  $e^t-1\le2t$ on $[0,1]$ by convexity. So $\big((1+\delta^2)^m-1\big)^{1/2}\le\delta\sqrt{2m}\le6\sqrt2\,n^{-1/14}(\log n)^3$.
  The exponent is $-4/7+1/2=-1/14$.
- **Assembly.** $\tfrac12(2.1)(6\sqrt2)=8.91$, and the spectral term is $\le\tfrac{\sqrt3}2n^{-1}$, so the half-cube
  bound is $\le10\,n^{-1/14}(\log n)^3$. Multiplying by $2^{n-1}$ and adding the PNT error $O(2^ne^{-c\sqrt n})$
  gives $\le6\cdot2^nn^{-1/14}(\log n)^3$. Correct.
- **The constant 6 has slack.** Asymptotically $n_0\sim n^{4/7}(\log n)^{-2}$, so the effective constant tends to
  $3/\sqrt2\approx2.12$ (`out_params.txt`).
- **Thresholds** (natural log; `params.py`, grid in $L=\ln n$):

  | Requirement | Holds from |
  |---|---|
  | $n_0\ge\frac12 n^{4/7}(\log n)^{-2}$ | $n\ge e^{6.75}$ |
  | $\delta<1$ | $n\ge e^{16.75}$ |
  | $\delta^2m\le1$ (needed in (3.2)) | $n\ge e^{246.75}$ |
  | bound below the trivial $O(2^n)$ | $n\ge e^{258.5}$ |
  | beats Bourgain's $n^{-1/28}\log n$ | $n\ge e^{323.75}$ |

  The theorem is purely asymptotic, and $n_1$ also inherits the unspecified threshold in (P2). This is not an error,
  because the statement says "$n\ge n_1$".

### Duty 7: two-sidedness, uniformity, omitted contributions

- **Two-sided.** The upper bound uses $1_J$ and the lower bound uses $0_J$, with the same error.
- **Uniform.** The constants do not depend on $f$. Proposition A holds for every monotone $[0,1]$-valued $F$, and
  (P2) is a statement about $\Lambda$ alone.
- **Even $x$.** They contribute nothing, since $f=0$ there. They enter only through $\mathbb E G$, via the term
  $(n-1)\log2$.
- **Prime powers.** They are part of both $\Lambda$ and $\psi$, so they are handled consistently.
- **$x=1$ and $x=0$.** $\Lambda(1)=0$. The point $x=0$ is not odd. The convention $\Lambda(0)=0$ is irrelevant to
  Lemma 1, because the factor $2x_0$ removes all even $x$.
- **$\mu$.** It is the mean over the full cube, so $\mu\le1/2$ and $\mathbb E F=2\mu$.
- **Remark 1** (general monotone $f$ via $f\cdot x_0$; the even part is $\le(n-1)\log2$) is correct.
- **Small $\mu$.** The error is absolute, so tiny $\mu$ is trivially covered. A ratio tending to 1 needs
  $\mu\gg n^{-1/14}(\log n)^3$, which `BLIND1.md` states correctly for $\mu>c$.

## Issues found (none fatal; severity in brackets)

1. **[wording] Summary item 6.** "$\le\delta\sqrt n$" holds only when $\delta^2(n-1)\lesssim1$. For large
   $\delta^2n$ the left side grows exponentially. Under the chosen parameters it holds once $n\ge e^{247}$. Add the
   condition.
2. **[wording] Summary item 7.** It should read "any monotone $F$ with values in $[0,1]$". Proposition A in §2 already
   states this correctly.
3. **[precision] "absolute constants $n_1$ and $C$".** $C$ is absolute. $n_1$ depends on the implicit threshold in
   (P2) (possibly ineffective) and on the PNT constant, and §3 alone forces $n_1\ge e^{247}$. Suggest saying exactly
   that, and noting that the bound is informative only for $n\ge e^{258}$.
4. **[robustness] Base of the logarithm in (P2).** If the $\log$ in (P2) were base 2, the chosen $n_0$ would exceed
   the admissible range by a factor of about $(\ln2)^{-2}\approx2.08$. The fix is to take $n_0$ just below
   $(\ln2)^2n^{4/7}(\ln n)^{-2}$, which gives an asymptotic constant of about $3/(\sqrt2(\ln2)^2)\approx4.4\le6$.
   The weaker form in the paper's introduction ($|S|<n_0$, $n_0\le n^{4/7-\varepsilon}$) still gives
   $O(2^nn^{-1/14+\varepsilon}\log n)$. The power saving is therefore robust; the exact $(\log n)^3$ depends on the
   exact range in (P2).
5. **[scope] Dependence on (P2).** The result is conditional on (P2), whose proof in arXiv v1 is a sketch
   ("Some adjustments of this rather tedious argument ..."). The project has seen only pp. 297–298 of the journal
   version (`STATUS.md` §1b), so the journal form of Proposition 2 is unverified. Any write-up must say
   "conditional on Bourgain's Proposition 2 (arXiv:1211.6760v1, (2.4))". I checked only that the sketch's final
   bound (2.31)–(2.32) is consistent with (2.4) in the stated range of $n_0$; I did not audit the circle-method
   proof.
6. **[numerics remark, not about the proof] Remark 4.**
   - "Observed ratio at most 0.6" reflects non-adversarial $G$. Adversarial $G$ reaches 0.93–0.94 in the random
     exact tests and 0.9998 against the exact worst-case $F$. This is consistent with Proposition A, whose
     $\tfrac12\sqrt V$ term is sharp.
   - The $n=20$ ratios in $[0.94,1.02]$ come from structured $f$ only. The monotone "prime layer" function below has
     ratio $1.28$ at $n=22$ (`out_lambda.txt`, part (d)), because its discrepancy is genuinely of order
     $2^nn^{-1/2}$.
   - Small-$n$ checks with symmetric or structured $f$ are not stress tests.
7. **[pedantic] Small $n$.** An $O(\cdot)$ with $(\log n)^3$ must be read for $n\ge2$. At $n=1$ the right side is $0$,
   while the error is $2$ for $f=\mathbf 1_{x=1}$. `BLIND1.md` states $n\ge n_1$, so this concerns only how
   "uniformly" is phrased in the task.

## Calibration of the strength of the result (context; not part of `BLIND1.md`)

**Remark (auditor; elementary; unaudited).** The error term cannot be $o\big(2^n/\sqrt{n\log n}\big)$, and this
needs no assumption beyond the PNT.
- *Construction.* Put $e(F)=\mathbb E[GF]-\mathbb E G\,\mathbb E F$. Take $F_1=\mathbf 1[|y|>k]$ and
  $F_2=F_1+\mathbf 1[|y|=k,\ G(y)>0]$. Both are monotone. Then
  $e(F_2)-e(F_1)=2^{-m}\sum_{|y|=k}G-\mathbb E G\cdot2^{-m}\#\{|y|=k:G>0\}$.
- *Choosing $k$.* By Hoeffding, layers with $||y|-m/2|>\sqrt{m\log n}$ carry $G$-mass at most
  $2^{m+1}n^{-2}\cdot n\log2$. By pigeonhole, some central $k$ has $2^{-m}\sum_{|y|=k}G\ge(1-o(1))/\sqrt{n\log n}$.
- *The subtracted term is negligible.* Points with $G(y)>0$ and $\iota(y)$ a prime above $2^{n/2}$ have
  $G\ge\frac n2\log2$, and all other points with $G>0$ number at most $(n+1)2^{n/2}$. So the subtracted term is at
  most $\frac{4.2}{n\log2}$ times the first term plus $O(n2^{-n/2})$.
- *Conclusion.* $\max_i|\sum\Lambda f_i-2^{n+1}\mu_i|\ge(\frac14-o(1))\,2^n/\sqrt{n\log n}$.

So, under (P2), the optimal exponent $\theta$ in an error $2^nn^{-\theta+o(1)}$ satisfies $1/14\le\theta\le1/2$.
`BLIND1.md` claims $1/14$, which is consistent with this ceiling. Numerically, at $n=22$, the central layer $k=10$
gives $e(F_2)-e(F_1)=0.303$, against $1/\sqrt{n\log n}=0.121$ (NUMERICAL).

**Worst case for the true $\Lambda$ at small $n$ (NUMERICAL).** The exact maximum over monotone odd-supported $f$
of $|\sum\Lambda f-2^{n+1}\mu|/2^n$, computed by min-cut, is $0.22, 0.20, 0.18, 0.19, 0.21, 0.20, 0.20, 0.19, 0.20,
0.19$ for $n=8,\dots,17$. That is $0.6$–$0.8\,n^{-1/2}$, with near-middle-layer maximisers. These values are far
outside the asymptotic regime of the Theorem, and no exponent can be read off them.

## Numerical checks performed (evidence, not proof)

| Script | What it checks | Result |
|---|---|---|
| `exact_propA.py` (seeds 20261205 and 777) | Every step of Proposition A and Lemmas 2–3, exact rational arithmetic; $m=3,\dots,8$ and $m=10$; 9 monotone families (including $[0,1]$-valued); 7 $G$ families (including a $\Lambda$ proxy and $G$ correlated with $F$); $\delta\in\{\frac1{20},\frac1{10},\frac15,\frac13,\frac12,\frac34\}$ | 21,942 instances, 0 failures. Square roots certified with integer square roots. Max ratio of left to right side 0.94. All four negative controls detect the deliberate errors. |
| `lambda_checks.py` | Lemma 1 (exact for random integer functions, $n\le14$; true $\Lambda$ at $n=20$); $\mathbb E G$ and $\mathbb E G^2$ for $n\le27$; Proposition A's right side for the true $G$ at $n\le22$; error for several monotone $f$ at $n=22$ | All consistent. The bound is not informative at $n\le22$ (minimised right side 1.5–1.8), as `BLIND1.md` says. |
| `worstcase_mincut.py` | Exact supremum over all monotone $F$ (max-weight closure) against the right side of Proposition A minimised over $\delta$, for $m\le12$; exact worst-case error for the true $\Lambda$, $n\le17$ | Ratio $\le0.9998<1$ in every case; worst-case errors as listed above. |
| `params.py` | Arithmetic of §3 in log space: thresholds, constant, $e^t-1\le2t$ | As in the duty 6 table; constant tends to $2.12\le6$. |

## Bottom line for `AUDIT.md`

`BLIND1.md`, "Independent reconstruction": **VALID**, conditional on Bourgain's Proposition 2 (arXiv v1 (2.4))
and the classical PNT. The theorem is two-sided, uniform in $f$, and has error $\le6\cdot2^nn^{-1/14}(\log n)^3$
for $n\ge n_1$; only $n_1$ is ineffective. Non-blocking edits: issues 1–3; issue 4 optional. The scope caveat in
issue 5 must be carried into any write-up.
