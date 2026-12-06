# monotone-pnt: CONSTRUCTOR. Two-sided prime number theorem for monotone Boolean functions

Role: constructor (first pass; other workers' files for this target were not read). Author of record: Paata Ivanisvili.
First complete version: 2026-12-05 (PT). Numerics: `code/constructor/check_constructor.py`, output in
`code/constructor/output.txt`.

Tags follow PROTOCOL: PROVED / CONDITIONAL / NUMERICAL / FAILED / CONJECTURE. "PROVED" below means that the
constructor claims a complete proof. Under PROTOCOL nothing is final until the hostile audit and the blind
reconstruction have been done.

---------------------------------------------------------------------------------------------------------------------

## 0. Results and status

Notation is fixed in Section 1. Throughout, $\mathcal M_n$ is the class of monotone $f:\{0,1\}^n\to\{0,1\}$ with
$f(x)=0$ for every even $x$. This is exactly Bourgain's class of "monotone Boolean functions on
$\{0,1\}^n\cap[x_0=1]$", extended by $0$. Also $\mu=\mathbb E f$ is the mean over the full cube, and $I=I(f)$ is the
total influence.

**Theorem A (CONDITIONAL on Proposition 2 of [B14]).** There is an absolute constant $C$ such that for every
$n\ge2$ and every $f\in\mathcal M_n$,
$$\Big|\sum_{0<x<2^n}\Lambda(x)f(x)-2^{n+1}\mu\Big|\;\le\;C\,2^n\sqrt{I(f)}\;n^{-2/7}\log n .$$
Because $I(f)\le2\sqrt{n\mu(1-\mu)}\le\sqrt n$ (Lemma D), the right side is at most $\sqrt2\,C\,2^n\mu^{1/4}n^{-1/28}\log n
\le C\,2^n n^{-1/28}\log n$. By the level-1 inequality (Lemma L1) it is also at most
$C'2^n\mu^{1/2}(\log(1/\mu))^{1/4}n^{-1/28}\log n$. No density hypothesis is needed, and the bound is uniform in $f$.

**Theorem A$'$ (PROVED, unconditional reduction).** For every $n\ge170$, every integer $m\ge2$ and every
$f\in\mathcal M_n$:
$$|\langle\Lambda,f\rangle-2\mu|\le\frac{2\nu_n}{n}\sqrt{\frac{I}{m+1}}+4\sqrt{\mu\,(\beta^2+\eta(m+1))}
+\frac{2aI}{n}+8\sqrt{\frac{2\log n}{n}}\,\mu+4|a-1|\mu+\frac{2\log2}{n^3}.$$
Here $a=\hat\Lambda(\emptyset)$, $\beta=\hat\Lambda(\{0\})+a=2^{1-n}(n-1)\log2$, and $\eta(k)$ is the Walsh mass of
$\Lambda$ on levels $1..k$ with $\{0\}$ removed. Also $\nu_n:=\max(\|U\Lambda\|_2,\|D\Lambda\|_2)\le C_2n$ (Proposition C,
which uses an upper-bound sieve and a Romanoff-type lemma).

| Claim | Tag |
|---|---|
| Comparison inequalities S1 (Bourgain's (1.5)) and S2 (new reverse inequality), Lemma 3.2 | PROVED |
| Exact Walsh identities for $\widehat{Dg}$ and $\widehat{Ug}$, Lemma 4.1 | PROVED |
| Parity model $\Lambda_0=2a x_0$: closed-form shadows, level-$\le2$ table, the two main terms, Lemma 5.1 | PROVED |
| $\|U\Lambda\|_2,\|D\Lambda\|_2\le C_2n$ (pair sieve summed over $j\ne k$ with a Romanoff average), Proposition C | PROVED (cites [HR74, Thm 3.11]) |
| Low/high splitting lemma, Lemma 6.1 | PROVED |
| Theorem A$'$ | PROVED |
| Theorem A and Corollaries 9.1-9.4 | CONDITIONAL on Prop. 2 of [B14] |
| Lower-bound half of Theorem A for $\mathbb E f>c$ | CONDITIONAL; priority [B14, journal Theorem 1] |
| Unconditional asymptotic for bounded-influence $f$ (Remark 10.4) | CONJECTURE (route identified, not checked) |
| Numerics, $n\le24$ (Section 13) | NUMERICAL |

**Dependence on Proposition 2.** No complete published proof of [B14, Proposition 2] was found (Section 2.A). The
arXiv text gives a sketch ("we only indicate the main points"; "Some adjustments of this rather tedious argument
..."). We could not access pp. 299-307 of the journal version. Theorem A therefore depends on Proposition 2 in exactly
the way Bourgain's own Theorem 1 does. Theorem A in fact needs much less: the error term above follows from the
polynomial bound $\eta(n_0(n))\le n^{-4/7}$, where $n_0(n)$ is the largest integer $<n^{4/7}(\log n)^{-2}$, instead of
$e^{-n^{3/7}}$. An $o(1)$ error needs only hypothesis (W) of Section 12.

**The proof in one paragraph.** Both shadows of $\Lambda$ have normalized $L^2$ norm $O(n)$ (Proposition C). Their
low-level Walsh coefficients are determined by those of $\Lambda$ (Lemma 4.1), and hence, through Proposition 2, by
the parity model $2x_0$. Pairing with $f$ and splitting the Walsh expansion at level $m\approx n^{4/7}(\log n)^{-2}$
gives
$\langle U\Lambda,f\rangle=(n-2)\mu+I/2+O(n\sqrt{I/m})$ and $\langle D\Lambda,f\rangle=n\mu-I/2+O(n\sqrt{I/m})$
(Bshouty-Tamon type tail). Monotonicity gives $\langle D\Lambda,f\rangle\le\mathbb E[\Lambda|x|f]$ (Bourgain) and
$\langle U\Lambda,f\rangle\ge\mathbb E[\Lambda(n-|x|)f]$ (new). Since $|x|=n/2+O(\sqrt{n\log n})$ off a set of measure
$n^{-4}$ (Hoeffding), these give $\tfrac n2\langle\Lambda,f\rangle\le(n-2)\mu+\dots$ and
$\tfrac n2\langle\Lambda,f\rangle\ge n\mu-\dots$, that is, $\langle\Lambda,f\rangle=2\mu+O(\sqrt{I/m})$.

---------------------------------------------------------------------------------------------------------------------

## 1. Notation (fixed once)

- $n\ge2$, $N=2^n$, $[n]:=\{0,1,\dots,n-1\}$. An integer $0\le x<N$ is identified with its binary digit vector
  $(x_0,\dots,x_{n-1})\in\{0,1\}^n$, $x=\sum_jx_j2^j$, with $x_0$ the least significant digit. "The cube" is
  $\{0,1\}^n=[0,N)$.
- $|x|:=\sum_jx_j$ is the digit sum (Hamming weight). $x\oplus e_j$ is $x$ with digit $j$ flipped. So
  $x\oplus e_j=x+2^j$ if $x_j=0$, and $x\oplus e_j=x-2^j$ if $x_j=1$.
- Order: $x\preceq y$ iff $x_j\le y_j$ for all $j$. A function $f$ is *monotone* iff $x\preceq y\Rightarrow f(x)\le f(y)$.
- $\mathcal M_n:=\{f:\{0,1\}^n\to\{0,1\}\ \text{monotone},\ f(x)=0\ \text{for all even }x\}$, equivalently $f\le x_0$.
  (A monotone function on the subcube $[x_0=1]$ extended by $0$ is monotone on the full cube: if $x\preceq y$ and
  $x_0=1$ then $y_0=1$. Conversely, every element of $\mathcal M_n$ restricts to a monotone function on $[x_0=1]$.)
- Mean over the **full** cube: $\mathbb E g:=2^{-n}\sum_{x<N}g(x)$. Inner product $\langle g,h\rangle:=\mathbb E[gh]$,
  norm $\|g\|_2:=\langle g,g\rangle^{1/2}$. For $f\in\mathcal M_n$, $\mu=\mu(f):=\mathbb Ef=2^{-n}|f^{-1}(1)|\le\tfrac12$.
- Walsh characters: $\varepsilon_j(x):=1-2x_j\in\{\pm1\}$, $w_S:=\prod_{j\in S}\varepsilon_j$ ($w_\emptyset=1$),
  $\hat g(S):=\mathbb E[g\,w_S]$, so $g=\sum_S\hat g(S)w_S$, and Parseval reads $\langle g,h\rangle=\sum_S\hat g(S)\hat h(S)$.
  Also $\varepsilon_jw_S=w_{S\triangle\{j\}}$, and under the uniform measure the $\varepsilon_j$ are independent
  Rademacher variables. (This is [B14]'s normalization (2.2)-(2.3).)
- $\Lambda$ is the von Mangoldt function restricted to $[0,N)$ with $\Lambda(0)=0$ (so $\Lambda(1)=0$ as usual). For
  $0<x<N$ we have $0\le\Lambda(x)\le\log x<n\log2$. Hence $\sum_{0<x<2^n}\Lambda(x)f(x)=N\langle\Lambda,f\rangle$.
- Influences: $\mathrm{Inf}_j(f):=\Pr_x[f(x)\ne f(x\oplus e_j)]$ and $I(f):=\sum_j\mathrm{Inf}_j(f)$ (uniform $x$).
- **Shadows** of $g:\{0,1\}^n\to\mathbb R$:
  $$Dg(y):=\sum_{j:\,y_j=0}g(y+2^j)\quad(\text{down-shadow}),\qquad Ug(y):=\sum_{j:\,y_j=1}g(y-2^j)\quad(\text{up-shadow}).$$
  $D\Lambda$ is Bourgain's $\tilde\Lambda$ ([B14, (1.4), (3.1)]: $\tilde\Lambda=\sum_x\Lambda(x)\sum_{j|x_j=1}
  \delta_{x\setminus\{j\}}$, i.e. $\tilde\Lambda(y)=\sum_{j:y_j=0}\Lambda(y+2^j)$).
- Constants attached to $\Lambda$: $a:=\hat\Lambda(\emptyset)=\mathbb E\Lambda$, $\beta:=\hat\Lambda(\{0\})+a$, and for
  $k\ge1$, $\eta(k):=\sum_{1\le|S|\le k,\ S\ne\{0\}}\hat\Lambda(S)^2$ (with $\eta(k):=\eta(n)$ for $k>n$). Also
  $\nu_n:=\max(\|U\Lambda\|_2,\|D\Lambda\|_2)$.
- $\log$ is the natural logarithm. $C,C_0,C_2,\dots$ denote absolute positive constants. "For $n\ge n_1$" means
  for all $n$ beyond an absolute threshold.

---------------------------------------------------------------------------------------------------------------------

## 2. The inputs, with exact hypotheses and sources

### 2.A Bourgain's Proposition 2 (the only conditional input)

**Verbatim statement** ([B14], arXiv:1211.6760v1, Section 2, TeX source):

> "Considering the restriction of the Von Mangoldt function $\Lambda$ to $\{1, \ldots, N-1\}$ as a function on the
> Boolean cube $\{0, 1\}^n$, the following estimate holds on its Fourier-Walsh spectrum $\{\hat\Lambda (S)\}$.
> \begin{proposition}\label{Proposition2} Let $n_0< n^{4/7} (\log n)^{-2}$. Then for $n$ large enough
> \be\label{2.4} \sum_{|S|\leq n_0, S\not= \phi, \{0\}} |\hat\Lambda(S)|^2 < e^{-n^{3/7}}. \ee \end{proposition}"

The normalization is (2.2)-(2.3) of [B14], which is the one used here. Let $n_0(n):=\lceil n^{4/7}(\log n)^{-2}\rceil-1$
be the largest integer $<n^{4/7}(\log n)^{-2}$. Since $\eta$ is nondecreasing, (2.4) for $n_0=n_0(n)$ implies (2.4)
for all smaller $n_0$. So [B14, Prop. 2] is equivalent to:

> **Hypothesis (P2).** There is $n_A$ such that $\eta(n_0(n))<e^{-n^{3/7}}$ for all $n\ge n_A$.

(Prop. 2 is vacuous unless $n_0(n)\ge1$, which requires $n\gtrsim750$. Its use in Section 8, with
$m=n_0(n)-1\ge2$, requires $n\gtrsim2\cdot10^4$. Theorem A is a purely asymptotic statement.)

**Status of its proof.** [B14] says: "In §2, we prove Proposition 2, a result of independent interest. The argument
is in fact quite similar in many aspects to the analysis in [B1] and we only indicate the main points." The proof
consists of a "technical statement" (Lemma 1) that "summarizes §1, 2, 3 from [B2]", plus a sketch. The key bound (2.28)
is justified by "Some adjustments of this rather tedious argument (noting also that $\mathbb E[f]=0$ here, by
assumption) permit us to obtain an estimate of the form (2.28)". (The labels [B1]/[B2] are swapped relative to the
bibliography; by its description, the paper meant in Lemma 1 is "Prescribing the binary digits of the primes" [B13a].)

**Search for a complete proof (2012 to Dec 2026).** Sources searched: the deep-status record (citations via open
citation graphs, arXiv keyword queries, web searches; see `STATUS.md` Section 4), Bourgain's three companion papers
(read in TeX), and the 2026 paper arXiv:2604.23427. Findings:
- [B13a] (Israel J. Math. 194 (2013) 935-955, arXiv:1105.3895), Theorem: for $|A|=r<c(n/\log n)^{4/7}$ prescribed
  digits, the number of primes $p<2^n$ with those digits is $\sim2^{-r}N/\log N$. This concerns subcubes only. Its
  §1-3 contain the circle-method lemma that [B14] reuses, but no Walsh-mass estimate for $\Lambda$.
- [B13b] (Israel J. Math. 197 (2013) 215-235, arXiv:1112.1423), Theorem 1: for fixed $\lambda>0$ and
  $n_0\sim(\log n)^{-1-c\lambda}n^{2/3}$, $\sum_{|A|\le n_0}|\hat\mu(A)|^2<(\log n)^{-\lambda}$. This is for the
  **Möbius** function only.
- [B15] (Israel J. Math. 206 (2015) 165-182, arXiv:1307.0398), Theorem: the subcube asymptotic for $r<cn$. Its final
  estimate (6.1) has relative error $O(n^{-1/(20\rho)+3}+n^2e^{-\sqrt n}+\dots)$ with $\rho=|A|/n$. Averaging such
  subcube estimates over the $\asymp\binom nk$ sets $S$ of size $k$ needs $|\hat\Lambda(S)|\ll n^{-k/2}$. The term
  $n^2e^{-\sqrt n}$ alone limits this to $k\ll\sqrt n/\log n$, below the $\sqrt n$ barrier, so it cannot replace
  Proposition 2 (see Remark 10.4 for what it can give).
- The papers citing [B14] (Mauduit-Rivat, JEMS 2015; Drmota-Mauduit-Rivat, Duke 2020; [B15]) use it as background
  only. arXiv:2604.23427 (2026) treats the Möbius function and digital characters, not $\Lambda$.
- Journal version of [B14]: pp. 299-307 were not accessible, so we cannot say whether its §2 is more detailed than
  arXiv v1.

**Conclusion.** No complete published proof of Prop. 2, or of any statement implying (W) of Section 12, was found.
**Theorem A is CONDITIONAL on Proposition 2 of [B14].**

### 2.B Prime number theorem

[MV07, Theorem 6.9] (statement, abbreviated): there is a constant $c>0$ such that
$\psi(x)=x+O\big(x/\exp(c\sqrt{\log x})\big)$ (and the same for $\vartheta$, and $\pi(x)=\mathrm{li}(x)+O(\cdot)$),
uniformly for $x\ge2$.

**Lemma B.** (i) $a=\psi(N-1)/N$, hence $|a-1|\le C_Be^{-c_B\sqrt n}$ for all $n\ge2$, and in particular $a\le2$ for
$n\ge n_1$. (ii) $\beta=2^{1-n}(n-1)\log2$ exactly.

*Proof.* (i) $Na=\sum_{0<x<N}\Lambda(x)=\psi(N-1)=\psi(N)-\log2$. Apply [MV07, Thm 6.9] with $\log N=n\log2$.
(ii) $\hat\Lambda(\{0\})=2^{-n}(\sum_{x\text{ even}}\Lambda(x)-\sum_{x\text{ odd}}\Lambda(x))$. The even $x<N$ with
$\Lambda(x)\ne0$ are $x=2^k$, $1\le k\le n-1$, each with $\Lambda=\log2$. So $\sum_{\rm even}=(n-1)\log2$ and
$\hat\Lambda(\{0\})=2^{-n}(2(n-1)\log2-Na)=-a+2^{1-n}(n-1)\log2$. $\square$

### 2.C Pair sieve, Romanoff lemma, and the $L^2$ bound for the shadows

For an integer $h\ge1$ put $g(h):=\prod_{p\mid h,\ p>2}\frac{p-1}{p-2}$. The prime-pair singular series is
$\mathfrak S(h)=2C_{\rm tw}\,g(h)$ for even $h$, with $C_{\rm tw}=\prod_{p>2}(1-(p-1)^{-2})=0.6601\ldots$.

**Sieve input** ([HR74, Theorem 3.11, p. 117]). Quoted from [arXiv:2602.07558, Lemma 2], which reproduces it:
"If $N\to\infty$ and $2\mid h$, then $|\{p:p\le N,\ p+h=p'\text{ and }p,p'\text{ are primes}\}|\le
8\prod_{2<p}\big(1-\frac1{(p-1)^2}\big)\prod_{2<p\mid h}\frac{p-1}{p-2}\cdot\frac N{(\log N)^2}\big(1+O\big(\frac{\log\log
N}{\log N}\big)\big)$, where the implied constant factor used in the $O$-term is absolute and does not depend on $h$."
Cross-check: [Te15, Ch. I.4, Exercise 82] asks the reader to derive a bound of the same shape,
$\{c+o(1)\}g(k)x/(\log x)^2$, from Selberg's sieve, "whenever $x\to\infty$ and uniformly in $k\ge1$", for $p+2k$
(we could not read the constant reliably from the extraction). Bourgain cites "[I-K], Th. 6.7" ([IK04]). According to
[BS07, Lemma 2.2], which reproduces it ("The following statement is Theorem 6.7 of [21] (see also [15, Theorem
5.7])"), that is Brun's sieve bound for $g$ simultaneous linear forms, with constant $2^gg!$ times the singular
series. The extraction we could read is garbled, so we rely on [HR74, Thm 3.11] instead. Only the *shape*
"absolute constant $\times\,g(h)\,x/\log^2x$, uniformly in even $h$" is used.

**Corollary C1.** There is an absolute $C_0$ such that $\#\{p\le x:\ p+h\text{ prime}\}\le C_0\,g(h)\,x/(\log x)^2$ for
all $x\ge2$ and all even $h\ne0$.

*Proof.* By [HR74, Thm 3.11] there is an absolute $x_0$ such that the bound holds with constant $9$ for $x\ge x_0$
(note $\prod_{p>2}(1-(p-1)^{-2})<1$). For $2\le x<x_0$ the count is $\le x\le(\log x_0)^2x/(\log x)^2$, and $g\ge1$. $\square$

**Lemma C2 (Romanoff-type average of the singular series).** For odd $d$ let $\ell(d)$ be the multiplicative order of
$2$ modulo $d$ ($\ell(1)=1$). For odd squarefree $d$ let $w(d):=\prod_{p\mid d}(p-2)^{-1}$ ($w(1)=1$). Then
$$K_R:=\sum_{d\ \text{odd, squarefree}}\frac{w(d)}{\ell(d)}<\infty,\qquad\text{and}\qquad\sum_{r=1}^Rg(2^r-1)\le K_R\,R\quad(R\ge1).$$

*Proof.* (a) For odd $m$, $g(m)=\prod_{p\mid m}(1+\frac1{p-2})=\sum_{d\mid m,\ d\text{ sqfree}}w(d)$. Every prime divisor
of $2^r-1$ is odd.
(b) $d\mid2^r-1\iff\ell(d)\mid r$. Hence $\sum_{r\le R}g(2^r-1)=\sum_dw(d)\,\#\{r\le R:\ell(d)\mid r\}=\sum_dw(d)
\lfloor R/\ell(d)\rfloor\le R\,K_R$.
(c) Finiteness. For an integer $E\ge1$ put $A(E):=\sum_{d\text{ odd sqfree},\ \ell(d)\le E}w(d)$ and $A(0):=0$. Each such
$d$ divides $2^{\ell(d)}-1$, hence divides $Q_E:=\prod_{e=1}^E(2^e-1)$, and being squarefree it divides the radical of
$Q_E$. Therefore
$$A(E)\le\sum_{d\mid\mathrm{rad}(Q_E)}w(d)=\prod_{p\mid Q_E}\frac{p-1}{p-2}.$$
Let $k:=\omega(Q_E)$. All prime factors of $Q_E$ are odd and $Q_E<2^{E(E+1)/2}\le2^{E^2}$, so $3^k\le Q_E$ gives
$k<E^2$. Since $p\mapsto\frac{p-1}{p-2}$ is decreasing, the product over $k$ distinct odd primes is at most the product
over the $k$ smallest odd primes, all of which are $\le p_{k+1}$ (the $(k+1)$-st prime). Mertens' product theorem
gives $\prod_{p\le y}(1-1/p)^{-1}\le C\log y$ ($y\ge2$). Moreover $\frac{p-1}{p-2}=(1-\frac1p)^{-1}(1+\frac1{p(p-2)})$ and
$\prod_{p\ge3}(1+\frac1{p(p-2)})<\infty$, so $\prod_{3\le p\le y}\frac{p-1}{p-2}\le C_3\log y$ for $y\ge3$. Also
$p_{k+1}\le(k+1)^2$ (elementary, from Chebyshev's lower bound for $\pi$). Hence
$A(E)\le C_3\log((k+1)^2+3)\le C_3'\log(E+1)$. Abel summation (all terms nonnegative) gives
$$\sum_{\ell(d)\le E}\frac{w(d)}{\ell(d)}=\sum_{e=1}^E\frac{A(e)-A(e-1)}e=\frac{A(E)}E+\sum_{e=1}^{E-1}\frac{A(e)}{e(e+1)}
\le C_3'\Big(\frac{\log(E+1)}E+\sum_{e\ge1}\frac{\log(e+1)}{e(e+1)}\Big),$$
which is bounded uniformly in $E$. Let $E\to\infty$. $\square$

(Romanoff's original lemma [Rom34] is $\sum_d1/(d\,\ell(d))<\infty$; the proof above is the standard one, with the
weight $w(d)$ in place of $1/d$. NUMERICAL: $\frac1R\sum_{r\le R}g(2^r-1)\in[1.9349,1.9355]$ for $R=2000$.)

**Remark C3 (why (3.4) of [B14] is not usable as stated).** [B14] writes: "Using a simple upper bound sieve (cf.
[I-K], Th. 6.7), one has for $j\ne k$ $\sum_{x<2N}\Lambda(x)\Lambda(x+2^k-2^j)\lesssim N$" (3.4), uniformly in $j\ne k$.
A sieve gives only $\lesssim g(2^k-2^j)N$, and $g(2^r-1)$ is unbounded in $r$. Indeed, for $y\ge3$ let
$r_y:=\mathrm{lcm}\{p-1:3\le p\le y\}$. By Fermat every odd prime $p\le y$ divides $2^{r_y}-1$, so
$g(2^{r_y}-1)\ge\prod_{3\le p\le y}\frac{p-1}{p-2}\gg\log y$, while $\log r_y\le\psi(y)\ll y$. So pairs with
$k-j=r_y\le n-2$ have $g\gg\log\log n$. Under a uniform Hardy-Littlewood prime-pair asymptotic, (3.4) would be false
for such pairs. Unconditionally it is unproven. NUMERICAL: at $n=24$, $T(j,k)/((N-h)g(h))\in[1.315,1.325]$, close to
$2C_{\rm tw}=1.3203$, while $\max T(j,k)/(N-h)=4.6$. Only the **sum over pairs** is needed, and that is what we prove.

**Proposition C.** There is an absolute $C_2$ such that $\|U\Lambda\|_2\le C_2n$ and $\|D\Lambda\|_2\le C_2n$ for all
$n\ge2$ (normalized $L^2$).

*Proof.* Expanding the square,
$$\|U\Lambda\|_2^2=2^{-n}\sum_{y<N}\ \sum_{j,k:\ y_j=y_k=1}\Lambda(y-2^j)\Lambda(y-2^k)=:\mathcal D_U+\mathcal O_U ,$$
where $\mathcal D_U$ is the part with $j=k$ and $\mathcal O_U$ the part with $j\ne k$. Similarly
$\|D\Lambda\|_2^2=\mathcal D_D+\mathcal O_D$ with the condition $y_j=y_k=0$ and $\Lambda(y+2^j)\Lambda(y+2^k)$.

*Diagonal.* Substituting $x=y\mp2^j$, $\mathcal D_U=2^{-n}\sum_j\sum_{x:\,x_j=0}\Lambda(x)^2\le n\cdot2^{-n}\sum_{x<N}
\Lambda(x)^2\le n\cdot(n\log2)\cdot a$. The same bound holds for $\mathcal D_D$.

*Off-diagonal, reduction to pair sums.* For $j<k$ and $y$ with $y_j=y_k=1$, put $z:=y-2^j-2^k$. Then $z_j=z_k=0$,
$y-2^j=z+2^k$ and $y-2^k=z+2^j$. With $u:=z+2^j$ and $h:=2^k-2^j$ we get $u+h=z+2^k$, and
$u+h<z+2^j+2^k=y<N$. Distinct $z$ give distinct $u$. Hence
$$\mathcal O_U\le\frac2N\sum_{0\le j<k<n}T(j,k),\qquad T(j,k):=\sum_{u\ge0,\ u+h<N}\Lambda(u)\Lambda(u+h),\quad h=2^k-2^j .$$
For $D$ take $y$ with $y_j=y_k=0$, $u:=y+2^j$, $u+h=y+2^k<y+2^j+2^k<N$. This gives the same bound for $\mathcal O_D$.

*Odd shifts ($j=0$).* Then $h$ is odd, so one of $u,u+h$ is even. An even prime power is $2^i$ with $1\le i\le n-1$,
and it determines $u$. So $T(0,k)\le2(n-1)(n\log2)^2\le2n^3$.

*Even shifts ($1\le j<k$).* Then $h=2^j(2^r-1)$ with $r=k-j\ge1$, and $g(h)=g(2^r-1)$. Terms in which $u$ or $u+h$ is
a prime power $p^\nu$ with $\nu\ge2$ number at most $2\#\{p^\nu<N:\nu\ge2\}\le2(\sqrt N+nN^{1/3})\le4\sqrt N$ (for
$n\ge n_1$), each $\le(n\log2)^2$. The remaining terms have $u=p$ and $u+h$ both prime. Since $u+h<N$, Corollary C1
with $x=N$ gives
$$T(j,k)\le(n\log2)^2\,C_0\,g(2^r-1)\frac N{(n\log2)^2}+4n^2\sqrt N=C_0\,g(2^{k-j}-1)N+4n^2\sqrt N .$$
*Summation (the Romanoff average).* By Lemma C2, $\sum_{1\le j<k<n}g(2^{k-j}-1)=\sum_{r=1}^{n-2}(n-1-r)g(2^r-1)\le
n\sum_{r\le n}g(2^r-1)\le K_Rn^2$. Therefore
$$\mathcal O_U,\ \mathcal O_D\le\frac2N\Big(2n^4+C_0K_Rn^2N+2n^4\sqrt N\Big)\le2C_0K_Rn^2+1\qquad(n\ge n_1).$$
With $a\le2$ (Lemma B), $\|U\Lambda\|_2^2,\|D\Lambda\|_2^2\le(2\log2+2C_0K_R+1)n^2$ for $n\ge n_1$. For $2\le n<n_1$ use
the trivial bound $\|U\Lambda\|_2,\|D\Lambda\|_2\le\max|U\Lambda|\le n\cdot n\log2$. $\square$

NUMERICAL: $\|U\Lambda\|_2/n=0.909$ and $\|D\Lambda\|_2/n=0.926$ at $n=24$ (increasing slowly in $n$). The average
of $T(j,k)/N$ over all pairs is $1.98$.

### 2.D Bshouty-Tamon, and the elementary facts actually used

**Source statements** ([BT96]; their Boolean functions are $\pm1$-valued, their spectrum is taken under a product
measure $D$ with $\sigma_i=\sqrt{\mu_i(1-\mu_i)}$, and $\|a\|_D=\log\prod_{a_i=1}\sigma_i^{-1}$, which is $|a|$ for
the uniform measure):
- Lemma 4.1: "For any Boolean function $f$, for any product distribution $D$ and for any $i\in[n]$,
  $4\sigma_i^2I_{D,i}(f)=\sum_{a:a_i=1}\tilde f^2(a)$."
- Theorem 4.3 (Main Theorem): "For any product distribution $D$, for any Boolean function $f$, for all positive
  integer $k$, $\sum_{\|a\|\ge k}\tilde f^2(a)\le\frac2kI_D(f)\sqrt{\sum_{i=1}^n(\sigma_i\log\frac1{\sigma_i})^2}\le
  1.062\frac{\sqrt n}kI_D(f)$." Here $I_D(f)=\sqrt{\sum_i(2\sigma_iI_{D,i}(f))^2}$.
- Theorem 4.4 (Alternative Main Theorem): "For any Boolean function $f$ and any product distribution $D$,
  $\sum\{\tilde f(a)^2:\|a\|_D\ge(\frac65)s_D(f)/\varepsilon\}\le\varepsilon$." Here $s_D(f)=\sum_iI_{D,i}(f)$.
- Lemma 4.5: "For any monotone Boolean function $f$, for any product distribution $D$, and for any $i\in[n]$
  $\tilde f(e_i)=-2\sigma_iI_{D,i}(f)$." Remark 5.1.2: "$s_D(f)\le\sqrt n$, for any monotone Boolean function $f$."

[B14, Proposition 1, (1.3)] is the consequence $\sum_{|S|>K\sqrt n}|\hat f(S)|^2\lesssim K^{-1}$. We use the following
self-contained version with explicit constants, in the $\{0,1\}$ normalization.

**Lemma D.** Let $f:\{0,1\}^n\to\{0,1\}$ have mean $\mu$.
- (D1) For every $j$, $\mathrm{Inf}_j(f)=4\sum_{S\ni j}\hat f(S)^2$. Hence $I(f)=4\sum_S|S|\hat f(S)^2$, and for every
  $m\ge0$, $\sum_{|S|>m}\hat f(S)^2\le\frac{I(f)}{4(m+1)}$.
- (D2) If $f$ is monotone, then $\hat f(\{j\})=-\frac12\mathrm{Inf}_j(f)$, and $I(f)=2\sum_j|\hat f(\{j\})|\le
  2\sqrt{nW^1(f)}\le2\sqrt{n\mu(1-\mu)}\le\sqrt n$, where $W^1(f):=\sum_j\hat f(\{j\})^2$.
- (D3) If $f\in\mathcal M_n$, then $\mathrm{Inf}_0(f)=2\mu$ (so $I(f)\ge2\mu$), and $\mathbb E[\,|x|f\,]=\frac n2\mu+\frac{I(f)}4$.

*Proof.* (D1) $f(x)-f(x\oplus e_j)=\sum_S\hat f(S)(w_S(x)-w_S(x\oplus e_j))=2\sum_{S\ni j}\hat f(S)w_S(x)$. Since $f$ is
$\{0,1\}$-valued, $(f(x)-f(x\oplus e_j))^2=\mathbf1[f(x)\ne f(x\oplus e_j)]$. Take expectations and use Parseval. Then
$\sum_{|S|>m}\hat f^2\le\frac1{m+1}\sum_{|S|>m}|S|\hat f^2\le\frac{I}{4(m+1)}$.
(D2) $\hat f(\{j\})=2^{-n}\sum_{x:x_j=0}(f(x)-f(x+2^j))$, and each summand is $0$ or $-1$ by monotonicity. Also
$\mathrm{Inf}_j=2\cdot2^{-n}\#\{x:x_j=0,\ f(x)\ne f(x+2^j)\}$. Then use Cauchy-Schwarz and
$\sum_j\hat f(\{j\})^2\le\sum_{S\ne\emptyset}\hat f(S)^2=\mu-\mu^2$.
(D3) If $f(x)=1$ then $x$ is odd and $f(x-1)=0$. If $x$ is odd and $f(x)=0$, then $f(x-1)=0$. So the pairs
$\{x,x\oplus e_0\}$ on which $f$ changes are exactly those through the $2^n\mu$ points of $f^{-1}(1)$, which gives
$\mathrm{Inf}_0=2\mu$. Finally $x_j=(1-\varepsilon_j)/2$ gives
$\mathbb E[x_jf]=\frac\mu2-\frac12\hat f(\{j\})=\frac\mu2+\frac14\mathrm{Inf}_j$. Sum over $j$. $\square$

### 2.E Hoeffding, and the level-1 inequality

[Hoe63, Theorem 2]: "If $X_1,X_2,\dots,X_n$ are independent and $a_i\le X_i\le b_i$ ($i=1,\dots,n$), then for $t>0$,
$\Pr\{\bar X-\mu\ge t\}\le e^{-2n^2t^2/\sum_{i=1}^n(b_i-a_i)^2}$", where $\bar X=\frac1n\sum X_i$ and
$\mu=\mathbb E\bar X$.

**Lemma E.** (i) For $t>0$: $\#\{x<N:|x|\ge\frac n2+t\}\le Ne^{-2t^2/n}$, and the same holds for $|x|\le\frac n2-t$.
(ii) For real $c_j$ and $t>0$: $\Pr[\sum_jc_j\varepsilon_j\ge t]\le\exp(-t^2/(2\sum_jc_j^2))$.

*Proof.* Under the uniform measure the digits are i.i.d. Bernoulli$(\frac12)$. For (i) apply [Hoe63, Thm 2] with
$X_j=x_j\in[0,1]$ (and use the symmetry $x\mapsto N-1-x$ for the lower tail). For (ii) take $X_j=c_j\varepsilon_j\in
[-|c_j|,|c_j|]$. $\square$

**Lemma L1 (level-1 inequality, explicit).** If $f:\{0,1\}^n\to\{0,1\}$ has mean $0<\mu\le\frac12$, then
$W^1(f)\le\mu^2\big(2\log\frac1\mu+2+\frac1{2\log(1/\mu)}\big)\le6\mu^2\log\frac1\mu$.

*Proof.* Let $\ell:=\sum_j\hat f(\{j\})\varepsilon_j$ and $\sigma^2:=W^1(f)=\mathbb E[f\ell]$ (assume $\sigma>0$),
$L:=\log(1/\mu)\ge\log2$. Since $0\le f\le1$,
$\sigma^2\le\mathbb E[f\ell_+]=\int_0^\infty\mathbb E[f\mathbf1_{\ell>s}]ds\le\int_0^\infty\min(\mu,e^{-s^2/2\sigma^2})ds$
(Lemma E(ii)). Split at $s_0=\sigma\sqrt{2L}$ and use $\int_{s_0}^\infty e^{-s^2/2\sigma^2}ds\le\frac{\sigma^2}{s_0}
e^{-s_0^2/2\sigma^2}=\frac{\sigma^2\mu}{s_0}$. This gives $\sigma^2\le\sigma\mu(\sqrt{2L}+1/\sqrt{2L})$, so
$\sigma^2\le\mu^2(2L+2+\frac1{2L})$. For $L\ge\log2$ we have $2+\frac1{2L}\le(2+\frac1{2\log2})\frac L{\log2}\le3.93L$. $\square$

Consequently, for monotone $f$, (D2) gives $I(f)\le2\sqrt{6n}\,\mu\sqrt{\log(1/\mu)}$ whenever $\mu\le\frac12$.

---------------------------------------------------------------------------------------------------------------------

## 3. Shadows: adjointness and the two comparison inequalities (PROVED)

**Lemma 3.1 (adjointness).** For all $g,h:\{0,1\}^n\to\mathbb R$: $\langle Ug,h\rangle=\langle g,Dh\rangle$ and
$\langle Dg,h\rangle=\langle g,Uh\rangle$.

*Proof.* $\sum_y\sum_{j:y_j=1}g(y-2^j)h(y)=\sum_x\sum_{j:x_j=0}g(x)h(x+2^j)$, substituting $x=y-2^j$. The map
$(y,j)\mapsto(y-2^j,j)$ is a bijection from $\{(y,j):y_j=1\}$ onto $\{(x,j):x_j=0\}$. The second identity is the same
statement with the roles of $g$ and $h$ exchanged. $\square$

**Lemma 3.2 (comparison).** Let $f$ be monotone (real-valued) and $g\ge0$. Then
$$\text{(S1)}\quad\langle Dg,f\rangle\le\mathbb E\big[g\,|x|\,f\big],\qquad\qquad
\text{(S2)}\quad\langle Ug,f\rangle\ge\mathbb E\big[g\,(n-|x|)\,f\big].$$

*Proof.* If $x_j=1$ then $x-2^j\preceq x$, so $Uf(x)=\sum_{j:x_j=1}f(x-2^j)\le|x|f(x)$. If $x_j=0$ then $x\preceq
x+2^j$, so $Df(x)=\sum_{j:x_j=0}f(x+2^j)\ge(n-|x|)f(x)$. Combine with Lemma 3.1 and $g\ge0$. $\square$

(S1) with $g=\Lambda$ is [B14, (1.5)]. (S2) is the new ingredient. It uses only monotonicity and $\Lambda\ge0$.

---------------------------------------------------------------------------------------------------------------------

## 4. Exact Walsh identities for the shadows (PROVED)

**Lemma 4.1.** For every $g:\{0,1\}^n\to\mathbb R$ and every $S\subseteq[n]$:
$$\widehat{Dg}(S)=\Big(\frac n2-|S|\Big)\hat g(S)+\frac12\sum_{j\in S}\hat g(S\setminus\{j\})-\frac12\sum_{j\notin S}\hat g(S\cup\{j\}),$$
$$\widehat{Ug}(S)=\Big(\frac n2-|S|\Big)\hat g(S)-\frac12\sum_{j\in S}\hat g(S\setminus\{j\})+\frac12\sum_{j\notin S}\hat g(S\cup\{j\}).$$

*Proof.* By Lemma 3.1, $\widehat{Dg}(S)=\langle Dg,w_S\rangle=\langle g,Uw_S\rangle$. If $x_j=1$, flipping digit $j$
multiplies $w_S$ by $-1$ when $j\in S$ and leaves it unchanged when $j\notin S$. So
$Uw_S(x)=w_S(x)\big(\sum_{j\notin S}x_j-\sum_{j\in S}x_j\big)$. Writing $x_j=(1-\varepsilon_j)/2$,
$$\sum_{j\notin S}x_j-\sum_{j\in S}x_j=\Big(\frac n2-|S|\Big)-\frac12\sum_{j\notin S}\varepsilon_j+\frac12\sum_{j\in S}\varepsilon_j .$$
Multiplying by $w_S$ and using $\varepsilon_jw_S=w_{S\triangle\{j\}}$ gives
$Uw_S=(\frac n2-|S|)w_S-\frac12\sum_{j\notin S}w_{S\cup\{j\}}+\frac12\sum_{j\in S}w_{S\setminus\{j\}}$. Pairing with $g$
gives the first identity. Similarly $Dw_S(x)=w_S(x)\big(\sum_{j\notin S}(1-x_j)-\sum_{j\in S}(1-x_j)\big)$ with
$1-x_j=(1+\varepsilon_j)/2$, so $Dw_S=(\frac n2-|S|)w_S+\frac12\sum_{j\notin S}w_{S\cup\{j\}}-\frac12\sum_{j\in S}
w_{S\setminus\{j\}}$, and $\widehat{Ug}(S)=\langle g,Dw_S\rangle$. $\square$

The first identity is [B14, (3.8)], where "$\big(\frac n2-|S|\big)=\tilde\Lambda(S)$" is a typo for
"$\big(\frac n2-|S|\big)\hat\Lambda(S)$". In [B14, (3.9)] the value $\frac{n-1}2$ should be $\frac{n+1}2$: indeed
$\widehat{D\Lambda}(\emptyset)=\frac n2a-\frac12\hat\Lambda(\{0\})-\frac12\sum_{j\ge1}\hat\Lambda(\{j\})=\frac{n+1}2a-
\frac\beta2-\frac12\sum_{j\ge1}\hat\Lambda(\{j\})$. This slip only weakens Bourgain's lower bound. NUMERICAL: both
identities hold exactly in integer arithmetic ($n=12$, random integer $g$).

---------------------------------------------------------------------------------------------------------------------

## 5. The parity model $\Lambda_0$ and the level-$\le2$ table (PROVED)

Define $\Lambda_0:=2a\,x_0=a(1-\varepsilon_0)$ and $E:=\Lambda-\Lambda_0$.

**Lemma 5.1.**
1. $\hat E(\emptyset)=0$, $\hat E(\{0\})=\beta$, and $\hat E(S)=\hat\Lambda(S)$ for all other $S$. Hence for every
   $k\ge1$, $\sum_{|T|\le k}\hat E(T)^2=\beta^2+\eta(k)$.
2. $U\Lambda_0(x)=2a\,x_0(|x|-1)$ and $D\Lambda_0(x)=2a\big(x_0(n-|x|)+1-x_0\big)$.
3. Walsh expansions (the level-$\le2$ table):
   $$U\Lambda_0=a(1-\varepsilon_0)\Big(\frac{n-1}2-\frac12\sum_{j\ge1}\varepsilon_j\Big),\qquad
   D\Lambda_0=a\Big(\frac{n+1}2-\frac{n-3}2\varepsilon_0+\frac12\sum_{j\ge1}\varepsilon_j-\frac12\sum_{j\ge1}\varepsilon_0\varepsilon_j\Big).$$
   That is, $(\widehat{U\Lambda_0},\widehat{D\Lambda_0})$ equals $a\cdot(\frac{n-1}2,\frac{n+1}2)$ at $\emptyset$,
   $a\cdot(-\frac{n-1}2,-\frac{n-3}2)$ at $\{0\}$, $a\cdot(-\frac12,\frac12)$ at $\{j\}$ ($j\ge1$),
   $a\cdot(\frac12,-\frac12)$ at $\{0,j\}$ ($j\ge1$), and $0$ for every other $S$. In particular both vanish for
   $|S|\ge3$.
4. For $f\in\mathcal M_n$ with $\mu=\mathbb Ef$ and $I=I(f)$:
   $$\langle U\Lambda_0,f\rangle=a\Big((n-2)\mu+\frac I2\Big),\qquad\langle D\Lambda_0,f\rangle=a\Big(n\mu-\frac I2\Big).$$

*Proof.* 1. $\hat\Lambda_0(\emptyset)=a$, $\hat\Lambda_0(\{0\})=-a$, and $\hat\Lambda_0(S)=0$ otherwise. Then use
Lemma B(ii).
2. For $j\ge1$ with $x_j=1$, $(x-2^j)_0=x_0$. For $j=0$ with $x_0=1$, $(x-1)_0=0$. Hence
$U\Lambda_0(x)=2a\,x_0(|x|-x_0)=2a\,x_0(|x|-1)$. For $j\ge1$ with $x_j=0$, $(x+2^j)_0=x_0$. For $j=0$ with $x_0=0$,
$(x+1)_0=1$. Hence $D\Lambda_0(x)=2a\big(x_0\#\{j\ge1:x_j=0\}+(1-x_0)\big)$, and $\#\{j\ge1:x_j=0\}=n-|x|$ when $x_0=1$.
3. Substitute $x_0=\frac{1-\varepsilon_0}2$, $\sum_{j\ge1}x_j=\frac{n-1}2-\frac12\sum_{j\ge1}\varepsilon_j$ and
$\sum_{j\ge1}(1-x_j)=\frac{n-1}2+\frac12\sum_{j\ge1}\varepsilon_j$ into 2, using $U\Lambda_0=2ax_0\sum_{j\ge1}x_j$ and
$D\Lambda_0=2a(x_0\sum_{j\ge1}(1-x_j)+1-x_0)$, and expand.
4. Since $f=x_0f$, part 2 gives $\langle U\Lambda_0,f\rangle=2a(\mathbb E[|x|f]-\mu)$ and
$\langle D\Lambda_0,f\rangle=2a(n\mu-\mathbb E[|x|f])$. Then apply (D3). $\square$

(Check against [B14, (3.17)] and `STATUS.md` 6.3: $\hat f(\{0\})=-\mu$ and $\hat f(\{0,j\})=-\hat f(\{j\})$ for
$f\in\mathcal M_n$. So 3 gives $\langle D\Lambda_0,f\rangle=a((n-1)\mu+\sum_{j\ge1}\hat f(\{j\}))=a(n\mu-I/2)$. This agrees
with Bourgain's main term once his $\frac{n-1}2$ in (3.9) is corrected to $\frac{n+1}2$.)

---------------------------------------------------------------------------------------------------------------------

## 6. The splitting lemma (PROVED)

**Lemma 6.1.** For every $n\ge2$, every integer $m\ge2$ and every $f\in\mathcal M_n$ (with $\mu,I$ as above),
$$|\langle UE,f\rangle|\le n\sqrt{(\beta^2+\eta(m+1))\,\mu}+\|U\Lambda\|_2\sqrt{\frac I{4(m+1)}},\qquad
|\langle DE,f\rangle|\le n\sqrt{(\beta^2+\eta(m+1))\,\mu}+\|D\Lambda\|_2\sqrt{\frac I{4(m+1)}} .$$

*Proof.* We give the proof for $U$; the proof for $D$ is the same (Lemma 4.1 has the same coefficients up to sign).
By Parseval, $\langle UE,f\rangle=L+H$ with $L:=\sum_{|S|\le m}\widehat{UE}(S)\hat f(S)$ and
$H:=\sum_{|S|>m}\widehat{UE}(S)\hat f(S)$.

*High part.* $U$ is linear, so $UE=U\Lambda-U\Lambda_0$. By Lemma 5.1.3, $\widehat{U\Lambda_0}(S)=0$ for $|S|\ge3$.
Since $m\ge2$, every $S$ in $H$ has $|S|\ge3$, so $\widehat{UE}(S)=\widehat{U\Lambda}(S)$ there. By Cauchy-Schwarz,
Parseval, and (D1),
$$|H|\le\Big(\sum_{|S|>m}\widehat{U\Lambda}(S)^2\Big)^{1/2}\Big(\sum_{|S|>m}\hat f(S)^2\Big)^{1/2}\le\|U\Lambda\|_2\sqrt{\frac I{4(m+1)}} .$$
*Low part.* By Lemma 4.1 applied to $g=E$, $|\widehat{UE}(S)|\le\frac n2|\hat E(S)|+\frac12\sum_{j\in[n]}|\hat E(S\triangle\{j\})|$,
because $|\frac n2-|S||\le\frac n2$. The weights $(\frac n2,\frac12,\dots,\frac12)$ (with $n$ entries equal to $\frac12$)
sum to $n$, so Cauchy-Schwarz gives $\widehat{UE}(S)^2\le n\big(\frac n2\hat E(S)^2+\frac12\sum_j\hat E(S\triangle\{j\})^2\big)$.
For fixed $T$ there are at most $n$ pairs $(S,j)$ with $S\triangle\{j\}=T$, and $|S|\le m$ forces $|T|\le m+1$.
Summing over $|S|\le m$,
$$\sum_{|S|\le m}\widehat{UE}(S)^2\le n\Big(\frac n2+\frac n2\Big)\sum_{|T|\le m+1}\hat E(T)^2=n^2\big(\beta^2+\eta(m+1)\big)$$
by Lemma 5.1.1. Since $\sum_{|S|\le m}\hat f(S)^2\le\mathbb E f^2=\mu$, Cauchy-Schwarz gives
$|L|\le n\sqrt{(\beta^2+\eta(m+1))\mu}$. $\square$

*Where Prop. 2 enters.* Only through $\eta(m+1)$, i.e. at levels $\le m+1$. The extra level comes from the
$S\cup\{j\}$ terms in Lemma 4.1. Theorem A takes $m+1=n_0(n)$, so the borderline is respected exactly (Section 8).

---------------------------------------------------------------------------------------------------------------------

## 7. Theorem A$'$: the unconditional reduction (PROVED)

**Theorem A$'$.** Let $n\ge170$, let $m\ge2$ be an integer, and let $f\in\mathcal M_n$ with $\mu=\mathbb Ef$ and
$I=I(f)$. Then
$$|\langle\Lambda,f\rangle-2\mu|\le\frac{2\nu_n}{n}\sqrt{\frac I{m+1}}+4\sqrt{\mu(\beta^2+\eta(m+1))}+\frac{2aI}n
+8\sqrt{\frac{2\log n}n}\,\mu+4|a-1|\mu+\frac{2\log2}{n^3},$$
where $\nu_n=\max(\|U\Lambda\|_2,\|D\Lambda\|_2)\le C_2n$ (Proposition C), $a$ and $\beta$ are as in Lemma B, and
$\sum_{0<x<2^n}\Lambda f=2^n\langle\Lambda,f\rangle$.

*Proof.* Put $R:=n\sqrt{(\beta^2+\eta(m+1))\mu}+\nu_n\sqrt{I/(4(m+1))}$. Since $\Lambda=\Lambda_0+E$, Lemmas 5.1.4
and 6.1 give
$$\langle U\Lambda,f\rangle\le a\Big((n-2)\mu+\frac I2\Big)+R,\qquad\langle D\Lambda,f\rangle\ge a\Big(n\mu-\frac I2\Big)-R. \tag{7.1}$$
Let $t:=\sqrt{2n\log n}$, so that $e^{-2t^2/n}=n^{-4}$. Also $t\le n/4$, since $32\log n\le n$ for $n\ge170$.

*Upper bound.* By (S2), dropping the nonnegative contribution of $\{|x|\ge\frac n2+t\}$, and since
$n-|x|>\frac n2-t$ on its complement:
$$\langle U\Lambda,f\rangle\ge\Big(\frac n2-t\Big)\mathbb E\big[\Lambda f\mathbf1_{|x|<n/2+t}\big]\ge\Big(\frac n2-t\Big)\langle\Lambda,f\rangle-\frac n2\cdot n\log2\cdot n^{-4},$$
using $\Lambda<n\log2$, $f\le1$, and Lemma E(i). With (7.1):
$$\Big(\frac n2-t\Big)\big(\langle\Lambda,f\rangle-2\mu\big)\le(a-1)n\mu-2a\mu+2t\mu+\frac{aI}2+R+\frac{\log2}{2n^2}.$$
Since $\frac n2-t\ge\frac n4$ and $-2a\mu\le0$,
$$\langle\Lambda,f\rangle-2\mu\le\frac4n\Big(|a-1|n\mu+2t\mu+\frac{aI}2+R\Big)+\frac{2\log2}{n^3}.$$
*Lower bound.* By (S1), $\langle D\Lambda,f\rangle\le\mathbb E[\Lambda|x|f\mathbf1_{|x|<n/2+t}]+\mathbb E[\Lambda|x|f
\mathbf1_{|x|\ge n/2+t}]\le(\frac n2+t)\langle\Lambda,f\rangle+n\cdot n\log2\cdot n^{-4}$. With (7.1):
$$\Big(\frac n2+t\Big)\big(\langle\Lambda,f\rangle-2\mu\big)\ge(a-1)n\mu-2t\mu-\frac{aI}2-R-\frac{\log2}{n^2},$$
hence $\langle\Lambda,f\rangle-2\mu\ge-\frac2n\big(|a-1|n\mu+2t\mu+\frac{aI}2+R\big)-\frac{2\log2}{n^3}$.

*Combination.* $\frac4nR=4\sqrt{(\beta^2+\eta(m+1))\mu}+\frac{2\nu_n}n\sqrt{\frac I{m+1}}$, $\frac4n\cdot2t\mu=
8\sqrt{\frac{2\log n}n}\mu$, and $\frac4n\cdot\frac{aI}2=\frac{2aI}n$. $\square$

**Corollary 7.2 (qualitative form, PROVED).** Suppose that **(W)** holds: there are integers $m(n)\ge2$ with
$m(n)/\sqrt n\to\infty$ and $\eta(m(n)+1)\to0$. Then $\sup_{f\in\mathcal M_n}|2^{-n}\sum_{0<x<2^n}\Lambda f-2\mu(f)|\to0$.

*Proof.* Use $I\le\sqrt n$, $\mu\le\frac12$, $\nu_n\le C_2n$ and $a\to1$ in Theorem A$'$. Every term tends to $0$
uniformly in $f$. $\square$

---------------------------------------------------------------------------------------------------------------------

## 8. Theorem A (CONDITIONAL on Proposition 2 of [B14])

**Theorem A.** Assume Hypothesis (P2) (equivalently [B14, Prop. 2]). There is an absolute constant $C$ such that for
every $n\ge2$ and every $f\in\mathcal M_n$,
$$\Big|\sum_{0<x<2^n}\Lambda(x)f(x)-2^{n+1}\mu(f)\Big|\le C\,2^n\sqrt{I(f)}\,n^{-2/7}\log n .$$

*Proof.* If $f\equiv0$ both sides vanish, so assume $\mu\ge2^{-n}$. Then $I\ge2\mu>0$ by (D3). Put
$\Theta:=\sqrt I\,n^{-2/7}\log n$. We use two elementary consequences of $I\ge2\mu$ and $\mu\le\frac12$:
$$\sqrt\mu\le\sqrt{I/2},\qquad\mu=\sqrt\mu\sqrt\mu\le\sqrt{I/2}\sqrt{1/2}=\sqrt I/2. \tag{8.1}$$
Choose $n_*\ge\max(170,n_A)$ so large that for $n\ge n_*$: $|a-1|\le\min(1,\frac12n^{-2/7})$ (Lemma B);
$n^{4/7}(\log n)^{-2}\ge6$; $4(\beta+e^{-n^{3/7}/2})\le n^{-2/7}\log n$; $4n^{-3/4}\le n^{-2/7}\log n$; and
$4\sqrt2\sqrt{\log n/n}\le n^{-2/7}\log n$.

*Case $n\ge n_*$ and $\mu\ge n^{-5}$.* Take $m:=n_0(n)-1$. Then $m+1=n_0(n)<n^{4/7}(\log n)^{-2}$, so (P2) applies at
level $m+1$ (this is the borderline, respected exactly): $\eta(m+1)<e^{-n^{3/7}}$. Also
$m\ge n^{4/7}(\log n)^{-2}-2\ge\frac12n^{4/7}(\log n)^{-2}\ge3$. Bound the six terms of Theorem A$'$:
1. $\frac{2\nu_n}n\sqrt{\frac I{m+1}}\le2C_2\sqrt{\frac Im}\le2\sqrt2\,C_2\,\Theta$.
2. $4\sqrt{\mu(\beta^2+\eta(m+1))}\le4\sqrt{I/2}\,(\beta+e^{-n^{3/7}/2})\le\Theta$.
3. $\frac{2aI}n\le\frac{4I}n\le4\sqrt I\,n^{1/4}n^{-1}\le\Theta$ (using $a\le2$ and $\sqrt I\le n^{1/4}$).
4. $8\sqrt{\frac{2\log n}n}\mu\le4\sqrt2\sqrt{\frac{\log n}n}\sqrt I\le\Theta$ (by (8.1)).
5. $4|a-1|\mu\le2|a-1|\sqrt I\le\Theta$.
6. $\frac{2\log2}{n^3}\le\Theta$, because $\sqrt I\ge\sqrt{2\mu}\ge\sqrt2n^{-5/2}$ gives
   $\Theta\ge\sqrt2\,n^{-39/14}\log n\ge2\log2\,n^{-3}$.

Hence $|\langle\Lambda,f\rangle-2\mu|\le(2\sqrt2C_2+5)\Theta$.

*Case $n\ge n_*$ and $0<\mu<n^{-5}$.* Since $0\le\Lambda<n\log2$, both $\langle\Lambda,f\rangle$ and $2\mu$ lie in
$[0,n\log2\cdot\mu]$. So $|\langle\Lambda,f\rangle-2\mu|\le n\log2\cdot\sqrt\mu\sqrt\mu\le n\log2\cdot n^{-5/2}\sqrt{I/2}
\le\Theta$.

*Case $2\le n<n_*$.* As in the previous case, $|\langle\Lambda,f\rangle-2\mu|\le(n\log2+2)\mu\le(n\log2+2)\sqrt I/2\le
C'\Theta$ with $C':=\max_{2\le n<n_*}(n\log2+2)n^{2/7}/(2\log n)$.

Multiplying by $2^n$ gives the theorem with $C:=\max(2\sqrt2C_2+5,C')$. $\square$

**What exactly is used from Prop. 2.** Only $\eta(n_0(n))\le\frac18n^{-4/7}(\log n)^2$ for $n\ge n_*$: this is all that
item 2 needs, by (8.1). So Theorem A also holds under the much weaker polynomial bound (P2w) of Section 12.

**Constants.** $C_2$ comes from [HR74] and Lemma C2. It is effective in principle but was not computed. $n_*$ depends
on the unspecified threshold "$n$ large enough" in Prop. 2, so $C$ is not explicit.

**Priority for the lower bound.** The lower half, $\sum\Lambda f\ge2^{n+1}\mu-o(2^n)$ for $\mathbb Ef>c$, is
[B14, journal version, Theorem 1]: "$\sum_{0<x<2^n}\Lambda(x)f(x)>2(1-o(1))2^n\mathbb E[f]$" (arXiv v1 has the
constant $1$). Our proof of that half is a reconstruction in uniform quantitative form, via (S1) and Hoeffding. The
journal's proof (pp. 299-307) was not seen. The **upper** half is what [B14] leaves open (journal p. 298: "we leave
this as an interesting open problem").

---------------------------------------------------------------------------------------------------------------------

## 9. Corollaries (CONDITIONAL on Prop. 2, like Theorem A)

**Corollary 9.1 (arbitrary monotone $f$).** For every monotone $f:\{0,1\}^n\to\{0,1\}$,
$$\Big|\sum_{0<x<2^n}\Lambda(x)f(x)-2\,\#\{x<2^n\text{ odd}:f(x)=1\}\Big|\le C\,2^n\sqrt{I(f)+1}\;n^{-2/7}\log n\le C'2^nn^{-1/28}\log n .$$
If $f$ does not depend on $x_0$, then $2\#\{x\text{ odd}:f(x)=1\}=|f^{-1}(1)|=2^n\mathbb Ef$.

*Proof.* $f':=f\cdot x_0$ is monotone (a product of nonnegative monotone functions), vanishes on even $x$, and has
$2^{n+1}\mu(f')=2\#\{x\text{ odd}:f(x)=1\}$. For $j\ge1$, $\mathrm{Inf}_j(f')=\Pr[x_0=1,\ f(x)\ne f(x\oplus e_j)]\le
\mathrm{Inf}_j(f)$, and $\mathrm{Inf}_0(f')=2\mu(f')\le1$. So $I(f')\le I(f)+1$. Also
$0\le\sum_{x\text{ even}}\Lambda(x)f(x)\le\sum_{k=1}^{n-1}\Lambda(2^k)=(n-1)\log2$. Apply Theorem A to $f'$. $\square$

**Corollary 9.2 (counting primes).** For $f\in\mathcal M_n$ let $\pi_f(n):=\#\{p<2^n\text{ prime}:f(p)=1\}$. Then
$$\Big|\pi_f(n)-\frac{2^{n+1}\mu}{n\log2}\Big|\le C\,2^n\sqrt{I(f)}\,n^{-9/7}\log n .$$

*Proof.* Let $T:=\sum_{p<N}f(p)\log p$. Then $0\le N\langle\Lambda,f\rangle-T\le\psi(N)-\vartheta(N)\le C\sqrt N\log N$
(elementary). For $p>N/n^2$ we have $\log p>n\log2-2\log n$. Hence
$$\frac T{n\log2}\le\pi_f\le\frac T{n\log2-2\log n}+\pi(N/n^2),\qquad\text{so}\qquad
\Big|\pi_f-\frac T{n\log2}\Big|\le\frac{9T\log n}{n^2}+\frac{C N}{n^3}$$
for $n\ge n_1$ (Chebyshev's bound for $\pi$). By Theorem A and (8.1), $T\le N\langle\Lambda,f\rangle\le C N\sqrt I$, so
$9T\log n/n^2\le CN\sqrt I\,n^{-9/7}\log n$. Also $|T-2N\mu|\le CN\Theta+C\sqrt N\log N$. If $\mu\ge n^{-3}$, then
$\sqrt I\ge\sqrt2n^{-3/2}$ and the terms $CN/n^3$, $C\sqrt N\log N/n$ are $\le CN\sqrt I\,n^{-9/7}\log n$. If
$\mu<n^{-3}$, then $\pi_f\le N\mu$ and $\frac{2N\mu}{n\log2}\le N\mu$, so the difference is at most
$N\mu\le N n^{-3/2}\sqrt{I/2}$. $\square$

**Corollary 9.3 (ratio $\to1$ for polynomially small densities).** For $f\in\mathcal M_n$ with $\mu>0$,
$$\Big|\frac{\sum_{0<x<2^n}\Lambda f}{2^{n+1}\mu}-1\Big|\le C\,\mu^{-1/2}\big(\log(1/\mu)\big)^{1/4}n^{-1/28}\log n .$$
In particular the ratio tends to $1$ uniformly over $\{f\in\mathcal M_n:\mu(f)\ge n^{-1/14}(\log n)^3\}$, with error
$\le C(\log n)^{-1/4}$. The same holds for $\pi_f(n)\big/\frac{2^{n+1}\mu}{n\log2}$ by Corollary 9.2.

*Proof.* Divide Theorem A by $2^{n+1}\mu$ and use $\sqrt I\le(2\sqrt6)^{1/2}\mu^{1/2}n^{1/4}(\log\frac1\mu)^{1/4}$
(Lemma L1 with (D2); note $\mu\le\frac12$). For $\mu\ge n^{-1/14}(\log n)^3$ we have $\mu^{-1/2}\le n^{1/28}
(\log n)^{-3/2}$ and $\log(1/\mu)\le\log n$. $\square$
(For comparison: [B14] needs $\mathbb Ef>c$. Using only $I\le2\sqrt{n\mu}$, the ratio tends to $1$ for
$\mu\ge n^{-1/21}(\log n)^{2}$.)

**Corollary 9.4 (uniform $o(1)$ form).** $\sup_{f\in\mathcal M_n}\big|2^{-n}\sum_{0<x<2^n}\Lambda f-2\mu(f)\big|\le
C\,n^{-1/28}\log n$, and more precisely $\le C\mu^{1/4}n^{-1/28}\log n$.

---------------------------------------------------------------------------------------------------------------------

## 10. Remarks

**10.1 Comparison with the error term proposed in NOTE.md / STATUS.md 6.5.** The proposal was
$\sqrt{I}n^{-2/7}\log n+\mu\sqrt{\log n/n}+I/n+1/n$. Theorem A$'$ contains the analogues $\mu\sqrt{\log n/n}$
(Hoeffding split) and $I/n$ (the slacks $I$ in (S1) and $I-2\mu$ in (S2), divided by $n/2$). Both are
$\le\Theta=\sqrt In^{-2/7}\log n$ by (8.1) and $I\le\sqrt n$. The term $1/n$ came from the split at $t=\sqrt{n\log n}$
(exceptional mass $n^{-2}$). Splitting at $t=\sqrt{2n\log n}$ reduces it to $n^{-3}$. Densities below $n^{-5}$ are then
handled by the trivial bound $\Lambda<n\log2$, which is $\le\Theta$ there because $I\ge2\mu$. So **the cleanest correct
error is $C\,2^n\sqrt{I(f)}\,n^{-2/7}\log n$**, and the other three proposed terms are redundant.

**10.2 Where the exponent comes from.** The only lossy step is the high part of Lemma 6.1:
$\|U\Lambda\|_2\asymp n$ (NUMERICAL: about $0.91n$; the main term alone has $\|U\Lambda_0\|_2\approx n/\sqrt2$), and
the tail of $f$ beyond level $m$ is $\le\sqrt{I/4m}$. So the error is $\asymp\sqrt{I/m}$ with
$m\approx n^{4/7}(\log n)^{-2}$, the range of Prop. 2. In [B14]'s notation, $m=K\sqrt n$ with
$K\approx n^{1/14}(\log n)^{-2}$ ((3.16)), and $K^{-1/2}n/n=n^{-1/28}\log n$ is (3.14)/(3.19). Any extension of
Prop. 2 to levels $n^\theta$ with polynomially small mass would give error $\sqrt I\,n^{-\theta/2}(\log n)^{O(1)}$.

**10.3 The reflection route (NOTE S6) is equivalent and is not needed.** For odd $y$, the map $y\mapsto2^n-y$
complements digits $1..n-1$. Up to the terms with $y-1\in\{2^k\}$, $D(\Lambda\circ\phi)\circ\phi=U\Lambda$ on odd
numbers (`STATUS.md` 6.4). We work with $U$ directly, which avoids the parity bookkeeping. The full complement
$x\mapsto2^n-1-x$ sends odd numbers to even ones and does not preserve the class $\mathcal M_n$.

**10.4 An unconditional statement for low-influence $f$ (CONJECTURE: route identified, not checked).**
Theorem A$'$ is unconditional. Suppose that for each fixed $k$, $\eta(k)\to0$ as $n\to\infty$. Then there would be
$m(n)\to\infty$ with $\eta(m(n)+1)\to0$, and Theorem A$'$ would give the asymptotic uniformly over $f\in\mathcal M_n$
with $I(f)=o(m(n))$. That class includes juntas, subcubes, tribes with $I\asymp\log n$, and so on. For $S\ne\emptyset,\{0\}$,
$|\hat\Lambda(S)|$ is at most the largest relative error of the prime counts in the $2^{|S\setminus0|}$ subcubes
$\{x_{S\setminus0}=\alpha\}$ (the main terms cancel). So "$\eta(k)\to0$" follows from prescribed-digit asymptotics with
relative error $o(n^{-k/2})$, uniform in the digit set and pattern, for each fixed number $k$ of digits. [B15, (6.1)]
appears to give relative errors $O_A(n^{-A})+O(n^2e^{-\sqrt n})$ in this regime, after its choice "$\eta_*\sim\log n/n$".
We have not verified the uniformity or the parameter choices, so we make no claim. This is a candidate for the refine
phase.

**10.5 Other slips in arXiv v1 of [B14]** (none affects the argument): "In order to deduce Proposition 1 from
Lemma 1" (before (2.18)) should read Proposition 2; "From (2.25), (2.29), it follows that (2.29)" is circular
labelling; "recalling the assumption on $n_0$ in Proposition 1" (before (2.32)) should be Proposition 2; the
bibliography labels [B1]/[B2] are swapped relative to the text; (3.4), (3.8), (3.9) are discussed above.

**10.6 Necessity of the shadows.** Pairing $\langle\Lambda,f\rangle$ directly via Parseval fails, since
$\|\Lambda\|_2\asymp\sqrt n$ while the tail of $f$ beyond level $m$ is only $\le\sqrt{\sqrt n/4m}$. The shadows trade a
factor $n$ in size for flatness ($\|U\Lambda\|_2\asymp\|U\Lambda\|_1\asymp n$). Both comparison inequalities are then
lossless up to the concentration of $|x|$.

---------------------------------------------------------------------------------------------------------------------

## 11. Claim ledger

| # | Claim | Tag | Where |
|---|---|---|---|
| 1 | Adjointness $\langle Ug,h\rangle=\langle g,Dh\rangle$ | PROVED | L3.1 |
| 2 | (S1) $\langle D\Lambda,f\rangle\le\mathbb E[\Lambda|x|f]$ and (S2) $\langle U\Lambda,f\rangle\ge\mathbb E[\Lambda(n-|x|)f]$ for monotone $f$ | PROVED | L3.2 |
| 3 | Walsh identities for $\widehat{Dg}$, $\widehat{Ug}$ | PROVED | L4.1 |
| 4 | Closed-form shadows of $\Lambda_0$, level-$\le2$ table, $\langle U\Lambda_0,f\rangle=a((n-2)\mu+I/2)$, $\langle D\Lambda_0,f\rangle=a(n\mu-I/2)$ | PROVED | L5.1 |
| 5 | $\beta=2^{1-n}(n-1)\log2$; $|a-1|\le Ce^{-c\sqrt n}$ | PROVED (cites [MV07, Thm 6.9]) | L-B |
| 6 | Romanoff-type lemma $\sum_{r\le R}g(2^r-1)\le K_RR$ | PROVED | L-C2 |
| 7 | $\|U\Lambda\|_2,\|D\Lambda\|_2\le C_2n$ | PROVED (cites [HR74, Thm 3.11]) | Prop C |
| 8 | (3.4) of [B14] uniformly per pair | not provable by sieve; false under uniform Hardy-Littlewood; not used | R-C3 |
| 9 | Tail $\le I/(4(m+1))$; $I\le2\sqrt{n\mu(1-\mu)}$; $\mathrm{Inf}_0=2\mu$; $\mathbb E[|x|f]=\frac n2\mu+\frac I4$ | PROVED | L-D |
| 10 | Level-1 inequality $W^1\le6\mu^2\log(1/\mu)$ | PROVED | L-L1 |
| 11 | Splitting lemma | PROVED | L6.1 |
| 12 | Theorem A$'$ (unconditional reduction) and Corollary 7.2 under (W) | PROVED | §7 |
| 13 | Theorem A: error $C2^n\sqrt{I}n^{-2/7}\log n$ | CONDITIONAL on [B14, Prop. 2] | §8 |
| 14 | Corollaries 9.1-9.4 | CONDITIONAL on [B14, Prop. 2] | §9 |
| 15 | Unconditional asymptotic for $I(f)=o(m(n))$ via prescribed-digit theorems | CONJECTURE | R10.4 |
| 16 | Numerics $n\le24$ | NUMERICAL | §13 |

---------------------------------------------------------------------------------------------------------------------

## 12. The precise missing lemma

The only unproved input is a bound on the low-level Walsh mass of $\Lambda$:

- **(P2)** [B14, Prop. 2]: $\eta(n_0(n))<e^{-n^{3/7}}$ for $n\ge n_A$, with $n_0(n)$ the largest integer
  $<n^{4/7}(\log n)^{-2}$. This is sketched in [B14] but has no complete published proof.
- **(P2w)** (sufficient for Theorem A with the same error term): $\eta(n_0(n))\le\frac18n^{-4/7}(\log n)^2$ for
  $n\ge n_A$. This is polynomial rather than exponentially small.
- **(W)** (sufficient for an $o(1)$ error, Corollary 7.2): there are $m(n)$ with $m(n)/\sqrt n\to\infty$ and
  $\eta(m(n)+1)\to0$.
- **(P2$_\theta$)**: if $\eta(m_n+1)\le n^{-\theta}$ for some $m_n\ge n^\theta(\log n)^{-2}$ with $\theta>\frac12$,
  then Theorem A holds with $n^{-2/7}$ replaced by $n^{-\theta/2}$.

All of these are statements about $\Lambda$ alone (no Boolean function enters). The $\sqrt n$ barrier is exactly
the threshold beyond which the statement is non-trivial (Remark 10.4 and Section 2.A).

---------------------------------------------------------------------------------------------------------------------

## 13. Numerical sanity checks (NUMERICAL; evidence only, not part of any proof)

Script `code/constructor/check_constructor.py`. It uses exact $\Lambda$ by sieve, a fast Walsh-Hadamard transform,
and integer arithmetic where possible. Full output for $n=14,16,18,20,22,24$ is in `code/constructor/output.txt`
(about 5 minutes). Summary: **all checks passed.**
- Lemma 3.1 and Lemma 4.1 (both identities): exact equality in integer arithmetic ($n=12$, random integer $g$).
- Lemma 5.1.2-3 (closed forms and level-$\le2$ table, $a=1$): exact.
- Lemma B(ii): $\beta$ matches $2^{1-n}(n-1)\log2$. Also $a=1.000$ to $4\cdot10^{-5}$ at $n=24$.
- 14 monotone test functions in $\mathcal M_n$ (digit-sum thresholds, intervals $[3N/4,N)$ and $[5N/8,N)$, a
  weighted threshold, tribes, a random monotone 4-DNF, a subcube, majority of the top half, a low-bit DNF, a sparse
  threshold, $f=x_0$). For each: (S1) and (S2) hold; $\mathbb E[f|x|]=\frac n2\mu+\frac I4$ and $\mathrm{Inf}_0=2\mu$
  (exact integers); (D1) at $m\in\{2,3,4,6\}$; (D2); Lemma L1 with constant 6. Both bounds of Lemma 6.1 hold at $m=3$
  for $U$ and $D$, and the Walsh-side sum $\sum_S\widehat{UE}(S)\hat f(S)$ equals
  $\langle U\Lambda,f\rangle-a((n-2)\mu+I/2)$ (likewise for $D$), which confirms Lemma 5.1.4 numerically.
- $\langle\Lambda,f\rangle/(2\mu)$ at $n=24$ lies in $[0.9876,1.0049]$ for the 13 functions with $\mu\ge0.05$. The
  sparse threshold ($\mu=0.0027$) gives $1.12$. The normalized error $|\langle\Lambda,f\rangle-2\mu|/\Theta$ is
  $\le0.0132$ for all functions and all $n\in[14,24]$.
- $\|U\Lambda\|_2/n$ goes $0.855\to0.909$ and $\|D\Lambda\|_2/n$ goes $0.886\to0.926$ ($n=14\to24$).
- Pair sums $T(j,k)$: for $1\le j<k<n$, $T/((N-h)g(h))\in[1.315,1.325]$ at $n=24$, about $2C_{\rm tw}=1.3203$; the
  maximum of $T/(N-h)$ is $4.6$. The average of $T/N$ over all pairs is $1.98$.
- Romanoff: $\frac1R\sum_{r\le R}g(2^r-1)\in[1.9349,1.9355]$ at $R=2000$ (rigorous bracket from primes $\le2\cdot10^5$,
  checked against exact factorization for $r\le40$). The maxima ($2.84$ at $r=8$, $3.89$ at $r=36$, $4.23$ at $r=60$,
  $5.10$ at $r=360$, $5.29$ at $r=1260$) grow slowly along highly composite $r$, as Remark C3 predicts.
- $\eta(k)$ at $n=24$: $3.6\cdot10^{-6},9.5\cdot10^{-5},1.1\cdot10^{-3},7.8\cdot10^{-3},3.6\cdot10^{-2}$ for
  $k=1..5$. **Caveat:** $n_0(n)=0$ for all $n\le24$, so these numerics cannot test Prop. 2 or the exponent $2/7$. They
  test only the exact identities and inequalities and the qualitative statement $\langle\Lambda,f\rangle\approx2\mu$.

---------------------------------------------------------------------------------------------------------------------

## 14. What a hostile auditor should check first

1. **The reverse comparison (S2) and its use** (Lemma 3.2; Section 7, upper bound): the adjointness bijection, the
   direction of monotonicity, the dropped set $\{|x|\ge n/2+t\}$ (nonnegative terms only), and $t\le n/4$ for
   $n\ge170$.
2. **The exact identities** (Lemma 4.1 and Lemma 5.1): the coefficient signs in $\widehat{Ug}$ versus $\widehat{Dg}$,
   the closed forms $U\Lambda_0=2ax_0(|x|-1)$ and $D\Lambda_0=2a(x_0(n-|x|)+1-x_0)$, the vanishing of both above level
   $2$, and the main terms $a((n-2)\mu+I/2)$ and $a(n\mu-I/2)$ via $\mathrm{Inf}_0=2\mu$ and
   $\mathbb E[|x|f]=\frac n2\mu+\frac I4$.
3. **Proposition C** (the only arithmetic input besides the PNT): the reduction of $\|U\Lambda\|_2^2$ to the pair sums
   $T(j,k)$ (including $u+h<N$); the uniformity in $h$ of [HR74, Thm 3.11] as quoted (secondary quotation, see 2.C);
   the treatment of odd $h$ and of prime powers; and Lemma C2 (Romanoff), in particular $A(E)\ll\log(E+1)$ and the
   Abel summation.
4. **Lemma 6.1 and the use of Prop. 2**: Prop. 2 is invoked only at level $m+1=n_0(n)<n^{4/7}(\log n)^{-2}$; the
   counting $\sum_{|S|\le m}\widehat{UE}(S)^2\le n^2\sum_{|T|\le m+1}\hat E(T)^2$; the use of $m\ge2$ for the high part.
   Also check that $\{0\}$ and $\emptyset$ are treated correctly in $\hat E$ ($\hat E(\{0\})=\beta$, not $0$).
5. **The final assembly** (Sections 7-8): the division by $\frac n2\mp t$, the bounds (8.1) from $I\ge2\mu$, the tiny-density
   case $\mu<n^{-5}$, the domination of each term by $\Theta=\sqrt In^{-2/7}\log n$, and the passage from
   $\langle\Lambda,f\rangle$ to $\sum_{0<x<2^n}\Lambda f$ (which uses $\Lambda(0)=0$).

---------------------------------------------------------------------------------------------------------------------

## 15. References

- [B14] J. Bourgain, *Monotone Boolean functions capture their primes*, J. Anal. Math. 124 (2014), 297-307,
  doi:10.1007/s11854-014-0033-6; arXiv:1211.6760v1 (2012). Quotations of the arXiv TeX are from
  `/agent/work/arxiv/txt/1211.6760v1.txt`. Journal pp. 297-298 as recorded in `STATUS.md` 1b.
- [B13a] J. Bourgain, *Prescribing the binary digits of primes*, Israel J. Math. 194 (2013), 935-955; arXiv:1105.3895.
- [B13b] J. Bourgain, *On the Fourier-Walsh spectrum of the Moebius function*, Israel J. Math. 197 (2013), 215-235;
  arXiv:1112.1423.
- [B15] J. Bourgain, *Prescribing the binary digits of primes, II*, Israel J. Math. 206 (2015), 165-182;
  arXiv:1307.0398.
- [BT96] N. H. Bshouty, C. Tamon, *On the Fourier spectrum of monotone functions*, J. ACM 43(4) (1996), 747-770
  (Lemma 4.1, Theorems 4.3-4.4, Lemma 4.5, Remark 5.1.2).
- [HR74] H. Halberstam, H.-E. Richert, *Sieve Methods*, Academic Press, 1974, Theorem 3.11 (p. 117). Quoted via
  arXiv:2602.07558 (2026), *Bounded gaps and perfect power gaps in sequences of consecutive primes*, Lemma 2.
- [Te15] G. Tenenbaum, *Introduction to Analytic and Probabilistic Number Theory*, 3rd ed., Grad. Stud. Math. 163,
  2015, Ch. I.4, Exercise 82.
- [IK04] H. Iwaniec, E. Kowalski, *Analytic Number Theory*, Colloq. Publ. 53, 2004, Theorem 6.7 (cited by [B14]).
- [BS07] W. D. Banks, I. E. Shparlinski, *On values taken by the largest prime factor of shifted primes*, J. Aust.
  Math. Soc. 82 (2007), 133-147, Lemma 2.2 (restates [IK04, Thm 6.7]).
- [MV07] H. L. Montgomery, R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory*, Cambridge Univ. Press,
  2007, Theorem 6.9.
- [Hoe63] W. Hoeffding, *Probability inequalities for sums of bounded random variables*, J. Amer. Statist. Assoc. 58
  (1963), 13-30, Theorem 2.
- [Rom34] N. P. Romanoff, *Über einige Sätze der additiven Zahlentheorie*, Math. Ann. 109 (1934), 668-678.
- [DMR09] M. Drmota, C. Mauduit, J. Rivat, *Primes with an average sum of digits*, Compos. Math. 145 (2009), 271-292
  (special case: digit-sum thresholds near $n/2$).
