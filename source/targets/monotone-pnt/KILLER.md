# monotone-pnt: KILLER report (first pass)

Written 2026-12-05 12:55-13:05 PT by the KILLER worker. Read: PROTOCOL.md, prompts/ROLES.md, NOTE.md (locked),
STATUS.md (all, esp. Section 6), Bourgain arXiv:1211.6760v1 (TeX). NOT read: CONSTRUCTOR*/ALT*/NUMERICS* files.
Code and raw outputs: `targets/monotone-pnt/code/killer/` (Section 5). Notation as in NOTE.md: $N=2^n$,
$\langle g,h\rangle=2^{-n}\sum_{x<N}gh$, $w_S=\prod_{j\in S}(1-2x_j)$, $\hat g(S)=2^{-n}\sum g\,w_S$,
$Ug(y)=\sum_{j:y_j=1}g(y-2^j)$, $Dg(y)=\sum_{j:y_j=0}g(y+2^j)$; $f$ monotone (increasing), $\mathrm{supp}f\subset[x_0=1]$,
$\mu=\mathbb E f$, $e(f):=\langle\Lambda,f\rangle-2\mu=2^{-n}\sum_x(\Lambda(x)-2)f(x)$.

## 0. Verdict list

| # | Claim / step | Verdict | One-line reason |
|---|---|---|---|
| 1 | S1 lower comparison (Bourgain (1.5)) | SURVIVES | exact digit-flip identity + monotonicity; exact check |
| 2 | S2 reverse comparison $\langle U\Lambda,f\rangle\ge2^{-n}\sum\Lambda(x)(n-\lvert x\rvert)f(x)$ | SURVIVES | direction, neighbours, no carries, range $<2^n$ all correct; exact check |
| 3 | S3 Walsh identities for $\widehat{Ug},\widehat{Dg}$ | SURVIVES | re-derived by hand; exact integer check, $n=8..18$, error 0 |
| 4 | S4 level-$\le2$ table, signs, parity step, uniformity | SURVIVES | table confirmed at $n=20,22,24$; uses $\mathrm{supp}f\subset[x_0=1]$ exactly as claimed; errors depend on $f$ only via $\mu,I(f)$ |
| 5 | Use of Prop. 2 (range, normalization, $K\sqrt n+1\le n_0$) | SURVIVES (usage) / UNCLEAR (input) | usage correct; the input itself is only sketched in the source (inherited, as for Bourgain's own theorem). Only a much weaker form is needed for the qualitative result |
| 6 | Pair sieve (C) for $\lVert U\Lambda\rVert_2\ll n$ | SURVIVES | differences are exactly $2^k-2^j$; diagonal and $j{=}0$ terms harmless; Romanoff average bounded; numerics match the singular series to 1% |
| 7 | Hoeffding split (S5) | SURVIVES | uses only $\Lambda\le n\log2$ and a count of all $x$; no digit statistics of primes needed |
| 8 | Final algebra (main term exactly $2\mu$) and normalization | SURVIVES | no hidden factor; at $n=24$, $1_{\rm odd}$, $x_0x_{n-1}$, intervals and low-digit juntas give ratio within $4\cdot10^{-4}$ of 1 (0.9963 for the sparse class 127 mod 128) |
| 9 | S6 reflection $x\mapsto2^n-x$ | SURVIVES | exact identity $D(\Lambda')(2^n-y)=U\Lambda(y)-\Lambda(y-1)$ checked |
| 10 | **Theorem A** (two-sided asymptotic, uniform, additive error) | **SURVIVES** | no counterexample; it follows from Prop. 2 + (B)-(E) as far as I can check. Exact search over all monotone $f$ ($n\le25$) gives $\sup\lvert e(f)\rvert\approx0.17$ at $n=24,25$ (about $0.85/\sqrt n$), slowly decaying, the same for random-prime models |
| 11 | Corollary: ratio $\to1$ for $\mu\ge n^{-1/14}(\log n)^C$ | SURVIVES as stated | a density floor is genuinely necessary: sparse monotone $f$ with ratio $\approx2.4$ exist at every $n\le21$ ($\mu\approx0.01$); heuristically $\mu=e^{-c n}$ for such $f$ |
| 12 | Side result (new, elementary, UNAUDITED) | — | the uniform error in Theorem A cannot be $o(1/\sqrt{n\log n})$ (PNT + Hoeffding), nor $o(1/\sqrt n)$ given the digit CLT for primes. So the true rate lies between $n^{-1/2}$ and $n^{-1/28}\log n$; numerics suggest $\asymp n^{-1/2}$ |

Nothing is BROKEN. The only genuine gap is the inherited one (Prop. 2 is sketched), plus citation work for the
uniform Selberg sieve. Minor flags are in Section 4.

## 1. Step-by-step checks

### 1.1 S2 (reverse comparison): SURVIVES
- Substitution: $\langle U\Lambda,f\rangle=2^{-n}\sum_y f(y)\sum_{j:y_j=1}\Lambda(y-2^j)$. Put $x=y-2^j$. Because $y_j=1$, the
  subtraction clears digit $j$ with no borrow, so $x$ is the digit flip, $x_j=0$, and $y=x+2^j$ is again a flip
  (no carry) with $y<2^n$. The map $(y,j)\leftrightarrow(x,j)$ is a bijection between pairs with $y_j=1$ and pairs
  with $x_j=0$. Hence $\langle U\Lambda,f\rangle=2^{-n}\sum_x\Lambda(x)\sum_{j:x_j=0}f(x+2^j)$ exactly.
- Direction: $x+2^j\ge x$ coordinatewise, and $f$ is increasing, so $f(x+2^j)\ge f(x)$. With $\Lambda\ge0$ this gives
  $\sum_{j:x_j=0}f(x+2^j)\ge(n-\lvert x\rvert)f(x)$. All $n-\lvert x\rvert$ up-neighbours are counted, including $j=0$
  (irrelevant on odd $x$).
- The zero-extension of $f$ to even $x$ is still increasing, since no odd $x$ lies below an even $y$.
- Exact checks (`check_identities.py`). For $n=10,20$, $x+2^j=x\,|\,2^j<2^n$ when $x_j=0$, and $x-2^j=x\oplus2^j\ge0$
  when $x_j=1$: 0 mismatches. The physical-space sum equals $2^n\langle U\Lambda,f\rangle$ to $10^{-9}$, and the
  slack is $\ge0$ for random up-closures, weighted thresholds, majority and juntas ($n=14,18,20$).
- The slack is $2^{-n}\sum_{x\notin f}\Lambda(x)\#\{j:f(x+2^j)=1\}$, about $I(f)$ (normalized). It is only $O(1/\sqrt n)$
  relative to the main term $n\mu$, but at $n=20$ it is 15-26% of $(n-1)\mu$ for these test functions.

### 1.2 S1: SURVIVES. The same argument with $x-2^j$ ($x_j=1$) and $f(x-2^j)\le f(x)$; exact check as above.

### 1.3 S3 (Walsh identities): SURVIVES
Hand derivation. $Ug(y)=\sum_j y_j\,g(y\oplus e_j)$. Substitute $x=y\oplus e_j$: then $y_j=(1+\varepsilon_j(x))/2$ and
$w_S(y)=(-1)^{[j\in S]}w_S(x)$. Expanding $(1+\varepsilon_j)w_S$ gives
$\widehat{Ug}(S)=(\tfrac n2-\lvert S\rvert)\hat g(S)+\tfrac12\sum_{j\notin S}\hat g(S\cup j)-\tfrac12\sum_{j\in S}\hat g(S\setminus j)$,
and the same with the last two signs flipped for $D$ (Bourgain (3.8), with $\tilde\Lambda(S)$ a typo for $\hat\Lambda(S)$).
Exact integer verification of $2^{n+1}\times$(both identities): random integer $g$ and the prime indicator, $n=8,12,16,18$,
maximal error 0.

### 1.4 S4 (table, signs, parity, uniformity): SURVIVES
- Table (with $\hat\Lambda(\emptyset)=1$, $\hat\Lambda(\{0\})=-1$, all other $\hat\Lambda$ at levels $\le n_0$ negligible):
  $\widehat{U\Lambda}$: $\emptyset\mapsto\frac{n-1}2$, $\{0\}\mapsto-\frac{n-1}2$, $\{j\}\mapsto-\frac12$, $\{0,j\}\mapsto+\frac12$, $\{j,k\}\mapsto0$.
  $\widehat{D\Lambda}$: $\frac{n+1}2,\ -\frac{n-3}2,\ +\frac12,\ -\frac12,\ 0$. Re-derived by hand. Every $S$ with
  $\lvert S\rvert\ge3$ involves only $\hat\Lambda(T)$ with $\lvert T\rvert\ge2$, so it is never $\emptyset$ or $\{0\}$.
- Numerics at $n=24$ (`check_table.py`): $\widehat{U\Lambda}(\emptyset)=11.50010$, $\widehat{U\Lambda}(\{0\})=-11.50006$,
  $\widehat{U\Lambda}(\{j\})\in[-0.5105,-0.4871]$, $\widehat{U\Lambda}(\{0,j\})\in[0.4871,0.5105]$, $\max\lvert\widehat{U\Lambda}(\{j,k\})\rvert=0.023$.
  For $D$: $12.49896$, $-10.49904$, $[0.4895,0.5078]$, $[-0.5059,-0.4914]$, $0.027$. Same picture at $n=20,22$.
  This confirms the STATUS correction of Bourgain (3.9) ($\mathbb E\tilde\Lambda=\frac{n+1}2$, not $\frac{n-1}2$). One more
  harmless typo: in "$\hat{\tilde\Lambda}(\{j\})=\frac12\hat{\tilde\Lambda}(\phi)+\dots$", $\hat{\tilde\Lambda}(\phi)$ should
  be $\hat\Lambda(\phi)$; the value $\frac12$ is right.
- Parity step: $\hat f(\{0\})=-\mu$ and $\hat f(\{0,j\})=-\hat f(\{j\})$ use exactly $\mathrm{supp}f\subset[x_0=1]$. Then
  $\mu\frac{n-1}2+(-\mu)(-\frac{n-1}2)-\frac12\sum_{j\ge1}\hat f(\{j\})+\frac12\sum_{j\ge1}\hat f(\{0,j\})=(n-1)\mu-\sum_{j\ge1}\hat f(\{j\})$.
  Without the support hypothesis the same computation gives $(n-1)\mathbb E[fx_0]-\sum_{j\ge1}\widehat{fx_0}(\{j\})$,
  consistent with the reduction to $fx_0$. With $f$ on even numbers the main term is 0, as it should be.
- Uniformity. Write $\hat\Lambda'=\hat\Lambda-1_{\emptyset}+1_{\{0\}}$, the deviation from the table. Then
  $\sum_{\lvert S\rvert\le m}\lvert\widehat{U\Lambda}(S)-\mathrm{table}(S)\rvert^2\le3n^2\sum_{\lvert T\rvert\le m+1}\lvert\hat\Lambda'(T)\rvert^2$.
  So the whole low-level error is $\le\sqrt3\,n\,\sqrt\mu\,(\sum_{\lvert T\rvert\le m+1}\lvert\hat\Lambda'(T)\rvert^2)^{1/2}$.
  The high-level error is $\le\sqrt{I(f)/(4m)}\,\lVert U\Lambda\rVert_2$, using
  $\sum_{\lvert S\rvert>m}\hat f^2\le\frac1m\sum\lvert S\rvert\hat f^2=\frac{I(f)}{4m}$ (exact for Boolean $f$, since
  $\mathrm{Inf}_j=4\sum_{S\ni j}\hat f(S)^2$) and $I(f)=2\sum_j\lvert\hat f(\{j\})\rvert\le2\sqrt{n\mu(1-\mu)}\le\sqrt n$.
  Both depend on $f$ only through $\mu$ and $I(f)$. Uniform.

### 1.5 Use of Prop. 2: usage SURVIVES; the input itself is UNCLEAR (inherited)
- Normalization ($2^{-n}$, $w_S$ with $\varepsilon_j=1-2x_j$, $\Lambda$ restricted to $[1,N-1]$) matches (2.3)-(2.4).
- Range: the split needs $\hat\Lambda$ up to level $m+1$. With $m=K\sqrt n$ and $K=\frac12n^{1/14}(\log n)^{-2}$ we have
  $m+1<n^{4/7}(\log n)^{-2}$ once $n^{4/7}(\log n)^{-2}>2$, so this is fine. The refined form takes $m=n_0-1$. Note that
  $K>1$ only for $n>e^{150}$ or so, and the stated error $n^{-1/28}\log n$ drops below 1 only for $n>e^{140}$. Theorem A is
  purely asymptotic, and no computation can reach its regime.
- Robustness. By the uniformity bound in 1.4, the qualitative statement needs only
  $\sum_{1\le\lvert T\rvert\le K\sqrt n+1,\ T\ne\{0\}}\lvert\hat\Lambda(T)\rvert^2=o(1)$ for some $K=K(n)\to\infty$, together with
  PNT. That is far weaker than $e^{-n^{3/7}}$ up to level $n^{4/7}$. It still breaks the $\sqrt n$ barrier, so it still
  needs Bourgain's machinery. The input is only sketched ("Some adjustments of this rather tedious argument ...");
  this is the same dependence as Bourgain's published Theorem 1. The journal version's Prop. 2 (pp. 299-307) has not
  been seen.
- Numerical sanity check ($n=20,22,24$). The Walsh mass of $\Lambda$ at each level $k=1..8$ (excluding $\{0\}$) is
  0.18-0.86 times that of a random-prime model; for example $n=24$: level 1 $3.6\cdot10^{-6}$ vs $1.9\cdot10^{-5}$,
  level 3 $1.0\cdot10^{-3}$ vs $1.7\cdot10^{-3}$. There is no structural low-level mass. At $n\le24$ Prop. 2's range is
  empty ($n^{4/7}(\log n)^{-2}<1$), so this is only a consistency check.
- The largest single low-level coefficients at these $n$ (about $10^{-2}$, roughly $10\sigma$) have the shapes
  $\{j\equiv r \bmod 7\}\cup\{\text{one } j\equiv r-1\}$ and the analogue mod 8. They come from the primes $127=2^7-1$
  and $257=2^8+1$ (primes avoid $0 \bmod q$; $\mathrm{ord}_q2$ is small). Heuristically, for $q\approx2^d$ with
  $q\mid2^d\pm1$ such coefficients sit at level about $n/d$ with size about $q^{-1}(2/\pi)^{n/d}\le e^{-1.1\sqrt n}$
  (optimizing over $d$). For fixed small $q$ the low-level coefficients are $e^{-c_qn}$. Either way there is no conflict
  with Prop. 2.

### 1.6 Pair sieve (C): SURVIVES
- $(U\Lambda(y))^2=\sum_{j,k:\,y_j=y_k=1}\Lambda(y-2^j)\Lambda(y-2^k)$.
  - Off-diagonal: with $z=y-2^j-2^k$ (digits $j,k$ of $z$ are 0) the term is $\Lambda(z+2^k)\Lambda(z+2^j)$. Dropping the
    digit constraint is allowed because $\Lambda\ge0$, and the difference is exactly $2^k-2^j$.
  - Diagonal $j=k$: $2^{-n}\sum_x\Lambda(x)^2(n-\lvert x\rvert)\approx\frac{\log2}2n^2$. This is $O(n^2)$, so it is
    harmless for (C), though it is not negligible: it is about 35% of the limit $0.99n^2$.
  - $j=0$ or $k=0$: odd difference, so one entry is even; only powers of 2 contribute, $O(n^3)$ in total.
- Per-pair constant (`pairs_and_reflection.py`, $n=22$): $2^{-n}\sum_z\Lambda(z)\Lambda(z+2^k-2^j)=1.33,\ 3.53,\ 4.61$ for
  $k-j=1,4,12$, against $2C_2F(k-j)=1.320,\ 3.521,\ 4.609$ with $F(m)=\prod_{p\mid2^m-1}\frac{p-1}{p-2}$. This confirms that
  (3.4) cannot hold with an absolute constant.
- Romanoff average (`romanoff.py`, primes $<10^7$): $\frac1M\sum_{m\le M}F(m)=1.767,\,1.915,\,1.933,\,1.936,\,1.9365$ for
  $M=10..2\cdot10^4$, while $\max F$ keeps growing ($5.86$ at $m=15120$).
- Proof sketch of boundedness. Let $g(p)=1/(p-2)$ (squarefree odd $d$) and $A(x)=\sum_{\mathrm{ord}_d2\le x}g(d)$. Every
  such $d$ divides $P_x=\prod_{m\le x}(2^m-1)$, so $A(x)\le\prod_{p\mid P_x}(1+g(p))\ll\log\log P_x\ll\log x$. Partial
  summation then gives $\sum_dg(d)/\mathrm{ord}_d2<\infty$.
- $\lVert U\Lambda\rVert_2/n=0.894,0.902,0.909$ at $n=20,22,24$. The singular-series prediction
  $\frac12[(n-1)(n-2)\overline{\mathfrak S}/2+(n-1)\mathbb E_{\rm odd}\Lambda^2/2]$ gives $0.828n^2$ at $n=24$, against the
  observed $0.827n^2$. The limit is about $0.99n^2$.
- Remaining citation item: an upper-bound sieve uniform in even $0<\lvert h\rvert\le2^{n+1}$ with the singular series
  (Selberg; e.g. Halberstam-Richert Thm 3.11 type). This is standard but must be cited exactly.

### 1.7 Hoeffding split (S5): SURVIVES
$(\frac n2-t)\,2^{-n}\sum_{\lvert x\rvert\le n/2+t}\Lambda f\le\langle U\Lambda,f\rangle$, and
$2^{-n}\sum_{\lvert x\rvert>n/2+t}\Lambda f\le n\log2\cdot e^{-2t^2/n}=\frac{\log2}n$ at $t=\sqrt{n\log n}$. Only the sup of
$\Lambda$ and a count of ALL integers with large digit sum are used. The support of $\Lambda f$ and digit statistics of
primes play no role. The same holds in the lower bound.

### 1.8 Final algebra and normalization: SURVIVES
$\langle\Lambda,f\rangle\le\frac{(n-1)\mu+\frac12I_1+O(\sqrt{I/m}\,n)+\frac{\log2}2}{n/2-t}
=2\mu+O\big(\mu\sqrt{\tfrac{\log n}n}+\tfrac In+\sqrt I\,n^{-2/7}\log n+\tfrac1n\big)$, where $I_1=\sum_{j\ge1}\mathrm{Inf}_j\le I$
and $m=n_0-1$.
The lower bound is the mirror image. This is exactly the NOTE's error term, and the main term is exactly $2\mu$.
- For $f$ not depending on $x_0$, apply Theorem A to $fx_0$ (mean $\mu/2$): $\sum\Lambda f=2^n\mu+O(\cdot)+O(n)$, which is
  the PNT density.
- Tests at $n=24$ (`test_functions.py`), ratio $\langle\Lambda,f\rangle/(2\mu)$: $1_{\rm odd}$ 1.0000; $x_0x_{n-1}$ 0.9999;
  $[a2^n,2^n)\cap$odd for $a=.25,.5,.75,.9$: 0.9999, 0.9999, 0.9997, 0.9999.
- Low-digit juntas ($x_0x_1x_2$, i.e. 7 mod 8; $x_0(x_1\vee x_2)$; $x_0(x_1x_2\vee x_3)$; $x_0\mathrm{maj}(x_1..x_9)$;
  127 mod 128): 0.9999, 1.0000, 0.9999, 0.9996, 0.9963. This matches Dirichlet, since odd classes mod $2^{k+1}$ each get
  $1/2^k$ of $\psi$, so $\sum\Lambda f\approx2^n R/2^k=2^{n+1}\mu$; Theorem A gives the same.

### 1.9 S6 reflection: SURVIVES (not load-bearing)
For odd $y$ and $\Lambda'(y)=\Lambda(2^n-y)$: $D(\Lambda')(2^n-y)=U\Lambda(y)-\Lambda(y-1)$ exactly (max error 0 at $n=22$),
and $\max_S\lvert\hat\Lambda'(S)-(-1)^{\lvert S\setminus0\rvert}\hat\Lambda(S)\rvert=6.3\cdot10^{-6}\approx n2^{-n}$.

## 2. Attempts to break Theorem A itself

### 2.1 Named families (n = 20 and 24): none deviates beyond small-n noise
Normalization tests and juntas: see 1.8. Other families at $n=24$, with $e(f)=\langle\Lambda,f\rangle-2\mu$:

| family | $\mu$ | ratio | $e(f)$ |
|---|---|---|---|
| tribes, width 4 | 0.138 | 0.9994 | $-0.0002$ |
| $x_0x_{n/2}$ (dictator) | 0.25 | 0.9998 | $-0.0001$ |
| $x_0[\lvert x\rvert\ge13]$ (threshold at about $n/2$) | 0.25 | 1.0040 | $+0.0020$ |
| $x_0[\lvert x\rvert\ge15]$ ($n/2+1$ sd) | 0.101 | 1.0076 | $+0.0015$ |
| $x_0[\lvert x\rvert\ge18]$ ($n/2+2$ sd) | 0.0087 | 0.948 | $-0.0009$ |
| $x_0[\lvert x\rvert\ge20]$ ($n/2+3$ sd) | 0.00065 | 0.965 | $-0.00005$ |
| random weighted threshold | 0.273 | 0.9992 | $-0.0004$ |
| up-closure of primes with $\lvert p\rvert=3,4,5$ (small digit sums) | 0.499 | 1.0000, 1.0000, 1.0007 | $\le0.0007$ |
| up-closure of primes with $\lvert p\rvert=14$ | 0.099 | **1.524** | **+0.104** |
| up-closure of primes with $\lvert p\rvert=16$ | 0.025 | **1.986** | +0.049 |
| up-closure of primes whose top half is all ones | 0.0001 | 1.126 | +0.00003 |

The up-closures of small-digit-sum primes are nearly the whole odd cube, so they cannot be counterexamples. The large
deviations come from up-closures of ALL primes on one level $L$ slightly above $n/2$. Their layer $L$ consists only of
primes, so $e(f)\approx2^{-n}\sum_{\lvert p\rvert=L}(\log p-2)\approx\sqrt{2/(\pi n)}$ near $L=n/2$. This is a
$1/\sqrt n$ effect (Section 2.3).

### 2.2 Exact extremal monotone functions (max-flow over ALL up-sets of the odd subcube)
`maxclosure.c` (Dinic on the implicit cube graph; validated against brute force over all up-sets for $d\le5$) computes
$E_\pm(n)=\max_f\pm e(f)$ over every monotone $f$ supported on $[x_0=1]$ (weights rounded to $2^{-16}$).

| $n$ | $E_+$ (its $\mu$, ratio) | $E_-$ (its $\mu$, ratio) | $\sqrt n\,E_+$ |
|---|---|---|---|
| 12 | 0.2088 (0.172, 1.61) | 0.1656 (0.222, 0.63) | 0.72 |
| 16 | 0.1805 (0.254, 1.35) | 0.1974 (0.249, 0.60) | 0.72 |
| 18 | 0.1792 (0.245, 1.37) | 0.1839 (0.255, 0.64) | 0.76 |
| 20 | 0.1794 (0.244, 1.37) | 0.1783 (0.253, 0.65) | 0.80 |
| 21 | 0.1791 (0.205, 1.44) | 0.1765 (0.294, 0.70) | 0.82 |
| 22 | 0.1775 (0.237, 1.38) | 0.1746 (0.255, 0.66) | 0.83 |
| 23 | 0.1725 (0.204, 1.42) | 0.1719 (0.295, 0.71) | 0.83 |
| 24 | 0.1704 (0.244, 1.35) | 0.1744 (0.267, 0.67) | 0.84 |
| 25 | 0.1692 (0.206, 1.41) | 0.1699 (0.294, 0.71) | 0.85 |

So there ARE monotone $f$ with $\mu\approx1/4$ capturing 35-40% more, or 30-35% fewer, primes than $2\mu$ at $n\le25$.
This does not contradict Theorem A, whose error bound exceeds 1 for $n<e^{140}$. The deviation decays slowly, close
to $0.85/\sqrt n$.

### 2.3 These deviations are generic, not arithmetic
Random-prime model: odd $x$ is "prime" independently with probability $2/\log x$, with weight $\log x$; two seeds.

| $n$ | $E_+$ seed 1 / seed 2 | $E_-$ seed 1 / seed 2 |
|---|---|---|
| 20 | 0.1762 / 0.1743 | 0.1779 / 0.1786 |
| 22 | 0.1725 / 0.1707 | 0.1720 / 0.1739 |
| 23 | 0.1683 / 0.1695 | 0.1710 / 0.1699 |

The optimizers have the same densities (0.207 and 0.293 at $n=23$). The true primes are only marginally more extreme
(0.1725 vs 0.169).

Structure (`analyse_extremal.py`, $n=20$).
- The maximizer contains every odd $x$ with $\lvert x\rvert\ge12$, none with $\lvert x\rvert\le9$, 79% of level 11, and
  14.1% of level 10. Of its level-10 points 99.8% are prime, and it holds 98% of the level-10 primes. Its Jaccard
  overlap with $A_{10}$, the up-closure of the level-10 primes, is 0.97.
- The minimizer is every odd $x$ with $\lvert x\rvert\ge12$, plus 84% of level 11 (prime share 0.8%, against 16.5% on
  the level), plus 19% of level 10 (no primes). Its overlap with $B_{11}=T_{11}\setminus P_{11}$ is 0.93.

So the worst case is "fit one middle layer to the primes". A single layer is worth
$2^{-n}\sum_{\lvert p\rvert=L}(\log p-2)\approx2P(x\text{ odd},\lvert x\rvert=L)(1-\frac2{n\log2})\asymp n^{-1/2}$. The
pure one-layer sets $A_L$ and $B_L$ already reach 0.141 and 0.150 at $n=20$, about 80% of the optimum 0.179; the
optimum adds partial neighbouring layers. The factor $(1-\frac2{n\log2})$ (0.76 at $n=12$, 0.875 at $n=23$) accounts
for the drift of $\sqrt nE_+$ from 0.72 to 0.84, since $0.875/0.76=1.15=0.83/0.72$. Monotonicity blocks stacking
several layers: adding a prime one level lower forces about $n/2$ mostly composite up-neighbours into $f$.

### 2.4 Side result: a floor for the uniform error (new, elementary; UNAUDITED)
**Claim.** For large $n$,
$\sup_f\lvert\sum_{x<2^n}\Lambda(x)f(x)-2^{n+1}\mu(f)\rvert\ge(\frac38-o(1))\,2^n/\sqrt{2n\ln n}$ over monotone $f$
supported on $[x_0=1]$. Granting the central limit theorem for binary digit sums of primes (Bassily-Katai 1995),
$\ge c\,2^n/\sqrt n$; with the Drmota-Mauduit-Rivat local theorem, $c\approx\frac12\sqrt{2/\pi}=0.40$.

*Proof.* Let $T_L=\{x\text{ odd}:\lvert x\rvert\ge L\}$ and $P_L=\{p\text{ odd prime}:\lvert p\rvert=L\}$. The set
$B_L=T_L\setminus P_L$ is an up-set: if $x\in B_L$ and $y\ge x$ with $y\in P_L$, then $\lvert y\rvert=L=\lvert x\rvert$
forces $y=x$. Also $e(T_L)-e(B_L)=2^{-n}\sum_{p\in P_L}(\log p-2)$, so
$\max(\lvert e(T_L)\rvert,\lvert e(B_L)\rvert)\ge\frac12\,2^{-n}\sum_{p\in P_L}(\log p-2)$.

Hoeffding over all integers gives $\sum_{\lvert\lvert p\rvert-n/2\rvert>A\sqrt n}\log p\le n\log2\cdot2^{n+1}e^{-2A^2}\le2^n/4$
for $A^2=\frac12\ln(8n\log2)$. Since $\theta(2^n)\sim2^n$ and $\pi(2^n)=O(2^n/n)$, the at most $2A\sqrt n+1$ central
levels carry $\sum(\log p-2)\ge(\frac34-o(1))2^n$. Pigeonhole finishes the proof. With the CLT, use $A=1$ instead. $\square$

Numerics (`one_layer.py`): $e(T_L)=O(10^{-2})$ (PNT for thresholds), while $e(B_L)=-0.144$ at $n=24$, $L=13$. The gap
$2^{-n}\sum_{P_L}(\log p-2)=0.146$ matches $\sqrt{2/(\pi n)}(1-\frac2{n\log2})=0.143$.

Consequence: Theorem A's exponent $1/28$ can at best be improved to $1/2$. CONJECTURE (NUMERICAL, $n\le25$, identical
for random models): $\sup_f\lvert e(f)\rvert\asymp n^{-1/2}$.

### 2.5 Ratio form and sparse $f$
Parametric max-flow: $\max_f\sum(\Lambda-2\lambda)f$ for $\lambda=1.25,1.5,2$, $n=10..21$, primes and random model.
- Monotone $f$ with ratio about 2.4 and $\mu\approx0.01$ exist at every $n\le21$ (primes: $n=21$, $\mu=0.011$, ratio 2.44;
  random model: $n=21$, $\mu=0.012$, ratio 2.39). At $n=24$ the up-closure of the primes with $\lvert p\rvert=16$ has
  ratio 1.99 at $\mu=0.025$.
- Heuristic: the up-closure of the primes on level $\alpha n$ has ratio $\to1+\frac{2\alpha-1}{1-\alpha}$ (2.0 at
  $\alpha=2/3$, matching the data) with $\mu=e^{-c(\alpha)n}$, where $c(2/3)\approx0.057$, invisible at $n\le25$. On level
  $n/2+a\sqrt n$ the ratio minus 1 is about $4a/\sqrt n\to0$ for polynomial densities.
- So the NOTE's corollary (ratio $\to1$ for $\mu\ge n^{-1/14}(\log n)^C$) is consistent. Some density floor is genuinely
  needed (Bourgain's $\mathbb Ef>c$ or the NOTE's floor), but Theorem A's additive form needs none.

## 3. What I tried that did NOT break anything
- Direction of monotonicity; which neighbours are counted; carries and borrows; the range $x+2^j<2^n$.
- Every sign in the table, and the D/U mirror.
- Whether the parity step needs $\hat\Lambda(\{0\})\approx-1$: yes, through PNT $+\,O(n2^{-n})$, confirmed numerically.
- Whether diagonal or $j=0$ pair terms spoil (C): no.
- Whether Hoeffding needs prime digit statistics: no.
- Whether $K\sqrt n+1\le n_0$: yes.
- Whether the main term hides a factor: no.
- Low-digit juntas against Dirichlet; top-digit functions (intervals); thresholds far from $n/2$; tribes; dictators;
  up-closures of sparse prime sets (small and large digit sums).
- Exhaustive extremal search over all monotone $f$ for $n\le25$, plus random-model controls.
- A theoretical hunt for high-level conspiracies (e.g. primes avoiding $0 \bmod 3,5,7$ lives at Walsh levels about
  $c_qn$ with $c_3=3/4$, $c_5=5/8$, $c_7\approx0.58$). These are absorbed by $\lVert U\Lambda\rVert_2\ll n$ via the
  singular series. Monotone $f$ have Walsh mass $\le I/(4m)$ there, and the shadow argument does not care.

## 4. UNCLEAR items and minor flags (for the auditor)
1. **Prop. 2 (inherited).** Sketched proof only. The journal statement was not seen. The qualitative theorem needs only
   $o(1)$ low-level Walsh mass up to level $K\sqrt n$ with $K\to\infty$ (1.5). Implied constants may be ineffective,
   depending on how the exceptional characters are handled in its proof.
2. **(C) citation.** The Selberg upper-bound sieve must be cited in a form uniform in $0<\lvert h\rvert\le2^{n+1}$ with
   $\mathfrak S(h)$, together with the Romanoff-type lemma (proof sketch in 1.6).
3. **Regime.** The stated error is $<1$ only for $n>e^{140}$. At $n\le25$ the worst monotone $f$ deviate by $\pm0.17$
   (35-40% relative at $\mu\approx1/4$). Any write-up should present Theorem A as purely asymptotic and not cite small-$n$
   numerics as "confirmation" of the rate.
4. Typos in the source (harmless): (3.8) $\tilde\Lambda(S)\to\hat\Lambda(S)$; (3.9) $\frac{n-1}2\to\frac{n+1}2$
   (numerically 12.49896 at $n=24$); $\hat{\tilde\Lambda}(\{j\})=\frac12\hat{\tilde\Lambda}(\phi)$ should read
   $\frac12\hat\Lambda(\phi)$; (3.4) per-pair constant depends on $k-j$ (1.6).
5. The hypothesis "$I(f)\le\sqrt n$" in Theorem A is automatic for monotone Boolean $f$ and could be dropped.

## 5. Code (all NUMERICAL; floating point unless marked exact)
In `targets/monotone-pnt/code/killer/`:
- `common.py`: sieve, Walsh transform, digit-flip shadows, closure helpers.
- `check_identities.py`: exact integer S3 identities; flip and range checks; S1/S2 slack.
- `check_table.py 20 22 24`: level-$\le2$ table, Walsh mass by level against the random model, shadow norms.
- `maxclosure.c` with `closure_driver.py` (brute-force validation) and `run_extremal.py MODEL nmin nmax [lam..]`: exact
  extremal monotone $f$.
- `analyse_extremal.py 20`: structure of the extremizers.
- `test_functions.py 20 24`: named families.
- `romanoff.py`: singular-series averages.
- `pairs_and_reflection.py 22`: per-pair sums and the S6 identities.
- `one_layer.py 16 20 24`: the $T_L$ versus $T_L\setminus P_L$ construction.

Raw outputs are in `out_*.txt` (extremal values in `out_extremal_primes_{8_18,19_23,24_25}.txt` and
`out_extremal_cramer{1,2}.txt`, sparse runs in `out_param_*.txt`). Build: `gcc -O3 -march=native -o maxclosure maxclosure.c`;
the binary is a build artifact. One extremal solve takes 2-3 min and 2 GB at $n=24$, and 4-5 min and 4 GB at $n=25$.
