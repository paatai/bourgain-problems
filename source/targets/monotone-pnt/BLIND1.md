# BLIND1: blind reconstruction, target `monotone-pnt`

Role: blind reconstructor 1 (project BOURGAIN72, owner Paata Ivanisvili).

Sources read before the section "Independent reconstruction" was written and saved: the task statement (setup,
allowed inputs, claim) and the text of J. Bourgain, "Monotone Boolean functions capture their primes",
arXiv:1211.6760v1. No file under `targets/` or `catalog/` was opened, and no web search on this claim was made,
before that section was saved.

## Independent reconstruction

### Statement proved

Notation as in the task: $0\le x<2^n$ is identified with its binary digits $(x_0,\dots,x_{n-1})$, $x_0$ least
significant; $w_S(x)=\prod_{j\in S}(1-2x_j)$; $\hat g(S)=2^{-n}\sum_x g(x)w_S(x)$; $\Lambda$ is the von Mangoldt
function ($\Lambda(0)=\Lambda(1)=0$); $\psi(X)=\sum_{x\le X}\Lambda(x)$. "Monotone" means nondecreasing for the
coordinatewise order. (A nonincreasing $f$ vanishing on $[x_0=0]$ is identically $0$, since
$f(1,y)\le f(0,y)=0$; and if $f$ is only given as a monotone function on the subcube $[x_0=1]$, extended by $0$,
the proof below applies verbatim, because it only uses that $y\mapsto f(1,y)$ is monotone.)

**Theorem.** Assume (P2). There are absolute constants $n_1$ and $C$ such that for every $n\ge n_1$ and every
monotone $f:\{0,1\}^n\to\{0,1\}$ with $f=0$ on $[x_0=0]$, writing $\mu=2^{-n}\sum_x f(x)$,

$$\Big|\sum_{0<x<2^n}\Lambda(x)f(x)-2^{n+1}\mu\Big|\le C\,2^n\,n^{-1/14}(\log n)^3 .$$

So the claim holds, uniformly in $f$, and the expected error $O(2^n n^{-1/28}\log n)$ follows. One can take
$C=6$ once $n$ is large.

Status tags (protocol): the Theorem is CONDITIONAL on (P2) and on nothing else; every step below is PROVED.

**Inputs actually used.**
- (P2), Bourgain's Proposition 2 exactly as stated in the task: for $n_0<n^{4/7}(\log n)^{-2}$ and $n$ large,
  $\sum_{|S|\le n_0,\,S\ne\emptyset,\{0\}}|\hat\Lambda(S)|^2<e^{-n^{3/7}}$. Used once, in Lemma 1.
- The prime number theorem with classical error, $\psi(X)=X+O(Xe^{-c\sqrt{\log X}})$. Used in (0.4), (0.5).
- The trivial bound $\Lambda(x)\le\log x$. Used in (0.5).
- Elementary Fourier–Walsh analysis on the cube (Parseval), Cauchy–Schwarz, Jensen.

**Allowed inputs not used:** the upper-bound sieve for prime pairs, the Bshouty–Tamon tail bound, Hoeffding's
inequality. Remark 3 explains why they are not needed.

### Ten-line summary

1. Since $f$ vanishes at even $x$, $\sum\Lambda f=2^{n-1}\mathbb E[GF]$ on the half-cube $\{0,1\}^{n-1}$ of digits
   $x_1,\dots,x_{n-1}$, where $G=\Lambda$ on odd numbers and $F=f(1,\cdot)$ is monotone, $\mathbb E F=2\mu$,
   $\mathbb E G=2+O(e^{-c\sqrt n})$ (PNT), $\mathbb E G^2\le 2n$.
2. $\hat G(T)=\hat\Lambda(T)-\hat\Lambda(T\cup\{0\})$, so (P2) gives $\sum_{1\le|T|<n_0}\hat G(T)^2<2e^{-n^{3/7}}$.
3. Let $J\subseteq\{1,\dots,n-1\}$ be random with density $\delta$. Monotonicity and $\Lambda\ge0$ give
   $\mathbb E_J\mathbb E[G\,F(\cdot,0_J)]\le\mathbb E[GF]\le\mathbb E_J\mathbb E[G\,F(\cdot,1_J)]$.
4. $F(\cdot,1_J)$ depends only on $y_{J^c}$, so $\mathbb E[G\,F(\cdot,1_J)]=\mathbb E[G_J\,F(\cdot,1_J)]$, where $G_J$ is
   the average of $G$ over the $2^{|J|}$ completions of $y_{J^c}$.
5. By Cauchy–Schwarz, $|\mathbb E[G_JF_J^\pm]-\mathbb E G\,\mathbb E F_J^\pm|\le\frac12\|G_J-\mathbb E G\|_2$. Also
   $\mathbb E_J\|G_J-\mathbb E G\|_2^2=\sum_{T\ne\emptyset}(1-\delta)^{|T|}\hat G(T)^2\le 2e^{-n^{3/7}}+e^{-\delta n_0}\,2n$.
6. $\mathbb E_J\mathbb E F_J^\pm$ is the mean of $F$ under the product measure with bias $(1\pm\delta)/2$. It differs
   from $\mathbb E F$ by at most $\frac12((1+\delta^2)^{n-1}-1)^{1/2}\le\delta\sqrt n$ (a $\chi^2$-distance bound;
   monotonicity is not needed here).
7. Hence, for any $G\ge0$ and any monotone $F$:
   $|\mathbb E[GF]-\mathbb E G\,\mathbb E F|\le\frac12\mathbb E G\,((1+\delta^2)^{n-1}-1)^{1/2}+\frac12(\sum_{T\ne\emptyset}(1-\delta)^{|T|}\hat G(T)^2)^{1/2}$.
8. Take $n_0\approx n^{4/7}(\log n)^{-2}$ (the largest value (P2) allows) and $\delta=3\log n/n_0$. Then the spectral
   term is $\le 1/n$ and the smoothing term is $\le 9\,n^{-1/14}(\log n)^3$.
9. The two requirements, $\delta n_0\gg\log n$ and $\delta\sqrt n\ll1$, can hold together exactly because
   $n_0\gg\sqrt n\log n$, that is, because (P2) breaks the $\sqrt n$ barrier.
10. Result: $\sum\Lambda f=2^{n+1}\mu+O(2^n n^{-1/14}(\log n)^3)$ in both directions, uniformly in $f$.

### 0. Reduction to the odd half-cube

Let $m=n-1$. Index $\{0,1\}^m$ by $\{1,\dots,n-1\}$ and put $\iota(y)=1+\sum_{j=1}^{n-1}y_j2^j$, the odd integer
with digits $x_0=1$, $x_j=y_j$. Define

$$G(y)=\Lambda(\iota(y))\ \ge 0,\qquad F(y)=f(\iota(y))\in\{0,1\}.$$

On $\{0,1\}^m$, $\mathbb E$ denotes the uniform average, $w_T(y)=\prod_{j\in T}(1-2y_j)$ for
$T\subseteq\{1,\dots,n-1\}$, and $\hat G(T)=\mathbb E[G\,w_T]$. Thus $\mathbb E[G]=\hat G(\emptyset)$ and, by
Parseval, $\mathbb E[G^2]=\sum_T\hat G(T)^2$.

- (0.1) $\sum_{0<x<2^n}\Lambda(x)f(x)=\sum_y G(y)F(y)=2^m\,\mathbb E[GF]$, because $f(x)=0$ for even $x$.
- (0.2) $\mathbb E[F]=2^{-m}\sum_{x\ \mathrm{odd}}f(x)=2\mu$.
- (0.3) $F$ is monotone on $\{0,1\}^m$: $y\le y'$ coordinatewise implies $\iota(y)\le\iota(y')$ digitwise.
- (0.4) $\mathbb E[G]=2^{-m}\big(\psi(2^n-1)-(n-1)\log 2\big)=2+O(e^{-c\sqrt n})$. The only even $x<2^n$ with
  $\Lambda(x)\ne0$ are $2,4,\dots,2^{n-1}$; then apply the PNT.
- (0.5) $\mathbb E[G^2]=2^{-m}\sum_{x\ \mathrm{odd}<2^n}\Lambda(x)^2\le 2^{-m}(n\log 2)\,\psi(2^n)=2n\log2\,(1+o(1))\le 2n$
  for $n\ge n_1$.

Hence $2^m\,\mathbb E[G]\,\mathbb E[F]=2^n\mu\,\mathbb E[G]=2^{n+1}\mu+O(2^ne^{-c\sqrt n})$, using $\mu\le 1/2$. The
Theorem therefore reduces to

$$\text{(0.6)}\qquad |\mathbb E[GF]-\mathbb E[G]\,\mathbb E[F]|\le C'\,n^{-1/14}(\log n)^3\qquad(n\ge n_1).$$

### 1. Spectral input on the half-cube

**Lemma 1.** For $T\subseteq\{1,\dots,n-1\}$, $\hat G(T)=\hat\Lambda(T)-\hat\Lambda(T\cup\{0\})$. Hats on the left are
taken on $\{0,1\}^{n-1}$; hats on the right on $\{0,1\}^n$ with the task's normalisation. Consequently, under
(P2), for every integer $n_0<n^{4/7}(\log n)^{-2}$ and $n$ large,

$$\sum_{T\subseteq\{1,\dots,n-1\},\ 1\le|T|\le n_0-1}\hat G(T)^2<2e^{-n^{3/7}}.$$

*Proof.* For $0\notin T$, $w_{T\cup\{0\}}(x)=(1-2x_0)w_T(x)$, so

$$\hat\Lambda(T)-\hat\Lambda(T\cup\{0\})=2^{-n}\sum_x\Lambda(x)w_T(x)\,2x_0=2^{-(n-1)}\sum_{x\ \mathrm{odd}}\Lambda(x)w_T(x)=\hat G(T),$$

because $w_T(\iota(y))=w_T(y)$ for $T\subseteq\{1,\dots,n-1\}$. Then $(a-b)^2\le 2a^2+2b^2$. If
$1\le|T|\le n_0-1$, both $S=T$ and $S=T\cup\{0\}$ satisfy $|S|\le n_0$ and $S\ne\emptyset,\{0\}$. The sets of the
first kind avoid $0$ and those of the second kind contain $0$, so each admissible $S$ is used at most once. Hence
the sum is at most $2\sum_{|S|\le n_0,\,S\ne\emptyset,\{0\}}\hat\Lambda(S)^2<2e^{-n^{3/7}}$ by (P2). $\square$

(Reading of (P2): it is applied only with $n_0=n_0(n)$ the largest admissible integer. Since the sum in (P2) is
nondecreasing in $n_0$, either reading of "for $n$ large" is enough: uniform in $n_0$, or for this particular
$n_0(n)$.)

### 2. One-sided random restrictions

Fix $\delta\in(0,1)$. Let $J\subseteq\{1,\dots,n-1\}$ be random, containing each $j$ independently with
probability $\delta$; $\mathbb E_J$ denotes expectation over $J$. For fixed $J$ write $y=(u,v)$ with
$u=y_{J^c}\in\{0,1\}^{J^c}$ and $v=y_J\in\{0,1\}^J$, let $\mathbb E_u$ be the uniform average over
$\{0,1\}^{J^c}$, and let $1_J,0_J$ denote the all-ones and all-zeros assignments on $J$. Define functions on
$\{0,1\}^{J^c}$:

$$G_J(u)=2^{-|J|}\sum_{v\in\{0,1\}^J}G(u,v),\qquad F_J^+(u)=F(u,1_J),\qquad F_J^-(u)=F(u,0_J).$$

**Lemma 2 (variance of restricted averages).**
$\mathbb E_J\,\mathbb E_u\big[(G_J(u)-\mathbb E G)^2\big]=\sum_{T\ne\emptyset}(1-\delta)^{|T|}\hat G(T)^2=:V(\delta).$

*Proof.* Averaging $w_T(u,v)$ over $v$ gives $0$ unless $T\subseteq J^c$, so
$G_J=\sum_{T\subseteq J^c}\hat G(T)w_T$ as a function on $\{0,1\}^{J^c}$, with $\hat G(\emptyset)=\mathbb E G$.
Parseval on $\{0,1\}^{J^c}$ gives $\mathbb E_u(G_J-\mathbb E G)^2=\sum_{\emptyset\ne T\subseteq J^c}\hat G(T)^2$.
Finally, $\Pr(T\subseteq J^c)=(1-\delta)^{|T|}$. $\square$

**Lemma 3 (cost of a one-sided restriction).** For every $F:\{0,1\}^m\to[0,1]$ (monotonicity not needed),

$$\big|\mathbb E_J\,\mathbb E_u F_J^{\pm}(u)-\mathbb E F\big|\le\tfrac12\big((1+\delta^2)^m-1\big)^{1/2}.$$

*Proof.* $\mathbb E_J\mathbb E_uF_J^+=\mathbb E_J\mathbb E_yF(y\vee 1_J)$. When $y$ is uniform and $J$ is independent
and $\delta$-random, $y\vee1_J$ has independent coordinates, each equal to $1$ with probability
$\delta+(1-\delta)/2=(1+\delta)/2$. So $\mathbb E_J\mathbb E_uF_J^+=\mathbb E[D_+F]$, where
$D_+(y)=\prod_{j}(1+\delta(2y_j-1))$ is the density with respect to the uniform measure. We have
$\mathbb E D_+=1$ and $\mathbb E D_+^2=\big(\tfrac{(1+\delta)^2+(1-\delta)^2}{2}\big)^m=(1+\delta^2)^m$. Hence

$$|\mathbb E[D_+F]-\mathbb E F|=|\mathbb E[(D_+-1)(F-\mathbb E F)]|\le\|D_+-1\|_2\,\|F-\mathbb E F\|_2\le\big((1+\delta^2)^m-1\big)^{1/2}\cdot\tfrac12,$$

since a $[0,1]$-valued function has variance at most $1/4$. The case of $F_J^-$ is the same, with
$y\wedge 1_{J^c}$ (bias $(1-\delta)/2$) and $D_-(y)=\prod_j(1-\delta(2y_j-1))$. $\square$

**Proposition A (key inequality).** For every $G:\{0,1\}^m\to[0,\infty)$, every monotone
$F:\{0,1\}^m\to[0,1]$ and every $\delta\in(0,1)$,

$$\big|\mathbb E[GF]-\mathbb E[G]\,\mathbb E[F]\big|\le\tfrac12\,\mathbb E[G]\,\big((1+\delta^2)^m-1\big)^{1/2}+\tfrac12\,V(\delta)^{1/2}.$$

*Proof.* Upper bound. For every $J,u,v$ we have $(u,v)\le(u,1_J)$, so by monotonicity $F(u,v)\le F_J^+(u)$.
Since $G\ge0$,

$$\mathbb E[GF]\le\mathbb E_J\,\mathbb E_y\big[G(y)F_J^+(y_{J^c})\big]=\mathbb E_J\,\mathbb E_u\big[G_J(u)F_J^+(u)\big].$$

The identity holds because, for fixed $J$, $F_J^+(y_{J^c})$ does not depend on $y_J$, so one may average $G$
over $y_J$ first. Put $A_J^+=\mathbb E_uF_J^+$. Since $\mathbb E_uG_J=\mathbb E G$,

$$\mathbb E_u[G_JF_J^+]=\mathbb E[G]\,A_J^++\mathbb E_u\big[(G_J-\mathbb E G)(F_J^+-A_J^+)\big]\le\mathbb E[G]\,A_J^++\tfrac12\|G_J-\mathbb E G\|_{L^2(u)},$$

by Cauchy–Schwarz and $\mathrm{Var}(F_J^+)\le1/4$. Average over $J$, use
$\mathbb E_J\|\cdot\|\le(\mathbb E_J\|\cdot\|^2)^{1/2}$ (Jensen) together with Lemma 2, and then Lemma 3 with
$\mathbb E[G]\ge0$:

$$\mathbb E[GF]\le\mathbb E[G]\,\mathbb E_JA_J^++\tfrac12V(\delta)^{1/2}\le\mathbb E[G]\,\mathbb E[F]+\tfrac12\mathbb E[G]\big((1+\delta^2)^m-1\big)^{1/2}+\tfrac12V(\delta)^{1/2}.$$

Lower bound. The same argument with $F(u,v)\ge F(u,0_J)=F_J^-(u)$ and all inequalities reversed gives
$\mathbb E[GF]\ge\mathbb E[G]\,\mathbb E[F]-\tfrac12\mathbb E[G]((1+\delta^2)^m-1)^{1/2}-\tfrac12V(\delta)^{1/2}$.
$\square$

Where each hypothesis enters: $G\ge0$ ($\Lambda\ge0$) and monotonicity of $F$ only in the sandwich
$F_J^-\le F\le F_J^+$; arithmetic only through $V(\delta)$, which involves $G$ alone; Lemma 3 only through
$0\le F\le 1$.

### 3. Choice of parameters; lower and upper bounds

Let $n_0=\lceil n^{4/7}(\log n)^{-2}\rceil-1$, the largest integer below $n^{4/7}(\log n)^{-2}$, and let
$\delta=3\log n/n_0$. For $n\ge n_1$ we have $n_0\ge\frac12n^{4/7}(\log n)^{-2}$, hence
$\delta\le6n^{-4/7}(\log n)^3<1$ and $\delta^2m\le36\,n^{-1/7}(\log n)^6\le1$.

- (3.1) Spectral term. Split $V(\delta)$ at level $n_0$ and use Lemma 1, Parseval and (0.5):
  $$V(\delta)\le\sum_{1\le|T|\le n_0-1}\hat G(T)^2+(1-\delta)^{n_0}\sum_T\hat G(T)^2\le2e^{-n^{3/7}}+e^{-\delta n_0}\,\mathbb E[G^2]\le2e^{-n^{3/7}}+n^{-3}\cdot2n\le3n^{-2}.$$
- (3.2) Smoothing term. $(1+\delta^2)^m-1\le e^{\delta^2m}-1\le2\delta^2m$, since $e^t-1\le2t$ on $[0,1]$. Hence
  $((1+\delta^2)^m-1)^{1/2}\le\delta\sqrt{2m}\le6\sqrt2\,n^{-1/14}(\log n)^3$.

Proposition A with $F$ from §0 and $\mathbb E[G]\le2.1$ (by (0.4)) gives

$$|\mathbb E[GF]-\mathbb E[G]\,\mathbb E[F]|\le\tfrac12(2.1)(6\sqrt2)\,n^{-1/14}(\log n)^3+\tfrac{\sqrt3}{2}\,n^{-1}\le10\,n^{-1/14}(\log n)^3,$$

which is (0.6). Multiplying by $2^m=2^{n-1}$ and combining with (0.1)–(0.4):

$$2^{n+1}\mu-6\cdot2^n n^{-1/14}(\log n)^3\ \le\ \sum_{0<x<2^n}\Lambda(x)f(x)\ \le\ 2^{n+1}\mu+6\cdot2^n n^{-1/14}(\log n)^3\qquad(n\ge n_1).$$

The left inequality is Bourgain's lower bound with the correct constant 2 and a power saving; the right one is
the matching upper bound. For $\mu>c>0$ this reads $\sum\Lambda f=2\big(1+O_c(n^{-1/14}(\log n)^3)\big)2^n\mu$,
which is the asymptotic formula. $\blacksquare$

### 4. Remarks

**Remark 1 (corollary without the support condition).** For any monotone $f$ on $\{0,1\}^n$, the even
integers contribute at most $\sum_{k<n}\Lambda(2^k)\le n\log2$, and $y\mapsto f(1,y)$ is monotone. The same proof
therefore gives
$\sum_{0<x<2^n}\Lambda(x)f(x)=2^{n+1}\,\mathbb E[f\cdot1_{[x_0=1]}]+O(2^nn^{-1/14}(\log n)^3)$.

**Remark 2 (why a direct $L^2$ argument fails, and what replaces it).** $\|G\|_2\asymp\sqrt n$, while
Bshouty–Tamon only gives $\|F_{>d}\|_2\lesssim(\sqrt n/d)^{1/2}$. Pairing the high parts by Cauchy–Schwarz
gives $n^{3/4}d^{-1/2}$, which tends to infinity for every $d\le n^{4/7}$. The one-sided restriction instead puts
the damping $(1-\delta)^{|T|}$ on the side of $G$, so no Fourier tail of $F$ is ever used. The price is paid on
the side of $F$ as $\delta\sqrt n$, the $\chi^2$-distance between the $(1\pm\delta)/2$-biased product measure and
the uniform measure. This price is sharp for this method (majority-type $F$ attain it up to constants), and it is
why the exponent is $1/14=4/7-1/2$.

**Remark 3 (relation to the v1 argument).** Bourgain's $\tilde\Lambda$ is the one-step version of the
down-restriction: delete a single $1$-digit. Bounding $\sum_jx_j$ by $n$ in his (1.5), where typical primes have
about $n/2$ ones, loses a factor 2; this is the constant 1 in v1. Hoeffding would recover that factor. The
one-step smoothing does not damp the high Walsh levels of $\Lambda$, so v1 needs the prime-pair sieve to get
$\|\tilde\Lambda\|_2\lesssim n\sqrt N$ and Bshouty–Tamon for the high part of $f$; the square root lost in that
Cauchy–Schwarz step gives the error $n^{-1/28}\log n$. Switching about $\delta n\approx n^{3/7+o(1)}$ digits at
once kills the high levels of $\Lambda$ spectrally, using only (P2) and $\mathbb E G^2\lesssim n$. The sieve,
Bshouty–Tamon and Hoeffding all become unnecessary, and the error improves to $n^{-1/14}(\log n)^3$.

**Remark 4 (numerical sanity checks; NUMERICAL, not part of the proof).** Floating-point checks only:
- Proposition A and each intermediate step were checked on random nonnegative heavy-tailed $G$ and random
  monotone $F$ (including majority) for $m\le10$ and $\delta\in\{0.02,\dots,0.4\}$. The steps checked were the
  sandwich $F_J^-\le F\le F_J^+$, Lemma 2 computed directly by averaging over all $J$, the identity
  $\mathbb E_J\mathbb E_uF_J^+=\mathbb E_{\mu_{(1+\delta)/2}}F$, Lemma 3, and the final inequality. All held, with
  observed ratio of left side to right side at most $0.6$.
- With the true $\Lambda$ at $n=20$: the identity of Lemma 1 holds to $10^{-16}$; $\mathbb E G=1.9997$;
  $\mathbb E G^2=25.7\le2n\log2=27.7$.
- Also at $n=20$, $\sum\Lambda f/(2^{n+1}\mu)$ lies in $[0.94,1.02]$ for majority, a dictator, an AND, an OR,
  tribes, a threshold function and the top-digit function.
- At $n=20$ the bound itself is not yet informative, because (P2) is asymptotic.

**Remark 5 (points checked for possible failure).**
- Normalisation: $\hat\Lambda$ is the task's $2^{-n}\sum_{0\le x<2^n}$ normalisation, and Lemma 1 is an exact
  identity.
- Range in (P2): only sets with $|S|\le n_0$, $S\ne\emptyset,\{0\}$ are used. That is why the low range on the
  half-cube is $|T|\le n_0-1$, and why the damping is $(1-\delta)^{n_0}$.
- Uniformity: the constants are absolute. The only properties of $F$ used are $0\le F\le1$ and monotonicity.
- The order of averaging in Proposition A is legitimate: all sums are finite.

## Comparison and rating

This section was written after the section above was saved; only then were `CONSTRUCTOR.md` and `ALT.md`
opened. The other files in this directory (`NOTE.md`, `STATUS.md`, `KILLER.md`, `code/`) were not read.

### Ratings

| Item | Rating | Depends on |
|---|---|---|
| The claim: two-sided asymptotic $2^{n+1}\mu+o(2^n)$, uniform in $f$, under (P2) | **VALID** | (P2), PNT |
| `CONSTRUCTOR.md`, Theorems A$'$ and A | **VALID** | (P2), PNT, prime-pair sieve (allowed input), Hoeffding |
| `ALT.md`, Theorems 1–3 and A | **VALID** | (P2), PNT, prime-pair sieve (allowed input), Hoeffding |
| `BLIND1.md` (this file) | VALID (self-check, so not an independent rating) | (P2), PNT |

No wrong step was found in either written proof. The points flagged below are caveats and wording issues, not
gaps.

### How the three proofs differ

- **`CONSTRUCTOR.md`.**
  - Monotonicity enters through two shadows: Bourgain's down-shadow $D$ and a new up-shadow $U$, with
    (S1) $\langle D\Lambda,f\rangle\le\mathbb E[\Lambda|x|f]$ and (S2)
    $\langle U\Lambda,f\rangle\ge\mathbb E[\Lambda(n-|x|)f]$.
  - Exact Walsh identities and the parity model $2a\,x_0$ give the main terms $a(n\mu-I/2)$ and
    $a((n-2)\mu+I/2)$.
  - Low levels are handled by (P2) at level $m+1=n_0$. High levels are handled by Cauchy–Schwarz, using
    $\|U\Lambda\|_2,\|D\Lambda\|_2\ll n$ (pair sieve summed over $(j,k)$ with a Romanoff-type average) and the
    monotone tail bound $\sum_{|S|>m}\hat f^2\le I/(4(m+1))$.
  - Hoeffding on $|x|$ converts the factor $n/2$ into the constant 2.
  - Error: $C2^n\sqrt{I}\,n^{-2/7}\log n\le C2^nn^{-1/28}\log n$.
- **`ALT.md`.**
  - First, an abstract lower bound for any weight $g\ge0$ on odd integers with small low-level mass and a pair
    bound. It uses the down-shadow, a sharpened comparison with $|x|-1$, and Hoeffding on the free digits.
  - Then the reflection $y\mapsto2^n-y$, which complements digits $1..n-1$ of odd $y$ and preserves all
    hypotheses exactly, applied to $h=1-f\circ\varphi$, gives the upper bound.
  - Same arithmetic inputs. Error: $C2^n(\mu\sqrt{\log n/n}+\sqrt{I'}\,n^{-2/7}\log n+1/n)$.
- **`BLIND1.md`.**
  - One-sided random restrictions of many digits at once (density $\delta\approx3\log n/n_0$) sandwich $F$.
  - The high levels of $\Lambda$ are damped by $(1-\delta)^{|T|}$ purely spectrally, using only
    $\mathbb E G^2\ll n$. The cost on the side of $F$ is the $\chi^2$-distance, about $\delta\sqrt n$.
  - No sieve, no Bshouty–Tamon, no Hoeffding. The constant 2 comes directly from the half-cube reduction.
  - Error: $C2^nn^{-1/14}(\log n)^3$.

`ALT.md` Remark 4.4 shows that its reflection route is the up-shadow route in disguise
($Dg'=(U_{\ge1}g)\circ\varphi$ on odd numbers). So the two written proofs are essentially one argument, organised
differently. `BLIND1.md` uses a different mechanism. The one-step shadow is the $\delta\approx1/n$ case of the
restriction average; that is too weak to damp the high levels by itself, which is why the shadow proofs need the
sieve-based $L^2$ bound and a Fourier tail of $f$.

### Checks performed on the written proofs

- **`CONSTRUCTOR.md`**, checked by hand:
  - adjointness (L3.1), (S1)/(S2) (L3.2), and both identities of L4.1, re-derived;
  - L5.1: closed forms of $U\Lambda_0$ and $D\Lambda_0$, and the main terms via $\mathrm{Inf}_0=2\mu$ and
    $\mathbb E[|x|f]=\frac n2\mu+\frac I4$;
  - L6.1: the counting $\sum_{|S|\le m}\widehat{UE}(S)^2\le n^2(\beta^2+\eta(m+1))$, and the high part using
    $m\ge2$;
  - Proposition C: the diagonal term, the reduction to $T(j,k)$ with $u+h<N$, odd shifts, prime powers, and the
    Romanoff lemma C2 ($A(E)\ll\log(E+1)$, Abel summation);
  - the Theorem A$'$ assembly (division by $\frac n2\mp t$, the Hoeffding window $t=\sqrt{2n\log n}$);
  - the Theorem A case analysis, including (8.1) and the tiny-density case.
- **`ALT.md`**, checked by hand:
  - Lemmas 2.1–2.5;
  - the Step 1 table, re-derived: $\frac{n+1}2a-\frac{\sigma_1}2$, $-\frac{n-3}2a+\frac{\sigma_1}2$, $r_j$, $r_j'$;
  - the Step 2 algebra, the Step 3 bookkeeping ($\frac94n^2\delta^2$) and the Step 5 constants;
  - the division in Theorem 2;
  - Lemmas 4.1–4.3 (no carry in $2^n-y$; invariance of $\hat g$ up to sign, $R_g$, $P_D$, $Q$; monotonicity of
    $h$);
  - Theorem 3(a)–(c), Lemmas 5.1–5.2 (including $2^d+1\mid2^{2d}-1$ for $P_+$), and Theorem A.
  - The extensions (Theorem U, Lemma 7.2, Theorem K, Lemma 7.3, Corollary C) were spot-checked and look
    correct; they are outside the claim.
- **Numerical re-verification** (exact rational arithmetic; $n=10$; 12 random monotone odd-supported $f$; random
  integer $g\ge0$). All passed:
  - (S1) and (S2);
  - $\langle U\Lambda_0,f\rangle=(n-2)\mu+I/2$ and $\langle D\Lambda_0,f\rangle=n\mu-I/2$ (with $a=1$);
  - `ALT.md`'s sharpened Lemma 2.3 and its main term $(n-1)\mu-I'/2$, which is consistent with `CONSTRUCTOR.md`'s
    since $I=I'+2\mu$;
  - monotonicity of $h$, and $\langle g',h\rangle=a-\langle g,f\rangle$.

### Steps flagged (none fatal)

1. **Secondary citation of the sieve (both written proofs).** The uniform-in-$h$ prime-pair sieve is quoted
   through secondary sources ([HR74, Thm 3.11] via later papers). It is an allowed input here, so this is not a
   gap for the claim. However, `BLIND1.md` shows the claim needs neither the sieve nor Hoeffding nor
   Bshouty–Tamon: under (P2) it follows from (P2) and the PNT alone. Recommendation: record the restriction
   proof as the primary proof, since it has the fewest dependencies, and keep the shadow proofs for their
   influence-sensitive error.
2. **The exponent $1/28$ is a property of the method, not of (P2).** This concerns `CONSTRUCTOR.md` §10.2 and
   §12 ("where the exponent comes from", (P2$_\theta$) giving $n^{-\theta/2}$) and `ALT.md` Cor. 2$'$. Under the
   same (P2), `BLIND1.md` gets $n^{-1/14}(\log n)^3$; with Walsh control up to level $n^\theta$, the restriction
   method gives $n^{1/2-\theta}(\log n)^{O(1)}$. Their sentences are phrased about their own method, so this is a
   wording caution: $1/28$ should not be presented as the natural exponent.
3. **Weak-hypothesis corollaries.** `CONSTRUCTOR.md` Cor. 7.2 and `ALT.md` Theorem W need only
   $m/\sqrt n\to\infty$ with $\eta(m+1)\to0$. Under that weaker hypothesis, the `BLIND1.md` method would need
   $m/(\sqrt n\log n)\to\infty$, because of the factor $\mathbb E G^2\asymp n$ in its high-level term. This is
   irrelevant under (P2) itself.
4. **Influence-sensitive error.** The written proofs' error $\sqrt I\,n^{-2/7}\log n$ beats the bound in
   `BLIND1.md` when $I\lesssim n^{3/7}(\log n)^4$. The best current statement is the minimum of the two bounds.
   Using the `BLIND1.md` bound for each monotone piece in `ALT.md` Theorem K / Corollary C would raise the
   circuit threshold from $(\frac1{28}-o(1))\log_2n$ to $(\frac1{14}-o(1))\log_2n$ NOT gates.
5. **Hygiene (not mathematical).** The final disclosure line of `ALT.md` names a company. This conflicts with
   this run's instruction that no file contain company names; PROTOCOL permits such a line, so the coordinator
   should decide. I did not edit it, since I was instructed to write only `BLIND1.md`.
6. **Shared dependency.** All three proofs are conditional on (P2), whose arXiv proof is only a sketch
   (`CONSTRUCTOR.md` §2.A). The claim is stated under (P2), so this is within scope.

**Points of agreement.**
- All three proofs give the main term $2^{n+1}\mu$.
- (P2) is used only up to level $n_0$, with $\emptyset$ and $\{0\}$ excluded and the "+1 level" bookkeeping
  respected. The written proofs use level $m+1=n_0$; `BLIND1.md` uses $|T|\le n_0-1$ on the half-cube, so that
  $|T\cup\{0\}|\le n_0$.
- Breaking the $\sqrt n$ barrier is the crux.

**Two slips in arXiv v1, independently confirmed.** Both are reported by the written proofs, and neither affects
`BLIND1.md`.
- (3.9) should read $\frac{n+1}2$. From (3.8),
  $\widehat{\tilde\Lambda}(\emptyset)=\frac n2a-\frac12\hat\Lambda(\{0\})-\frac12\sum_{j\ge1}\hat\Lambda(\{j\})=\frac{n+1}2a+o(1)$.
- The per-pair bound (3.4) is not what a sieve gives. A sieve gives the bound only with the singular-series factor;
  only the average over pairs is bounded, and that average is what the written proofs use.
