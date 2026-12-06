# monotone-pnt: ALT (alternate constructor). Abstract lower bound + reflection

Written 2026-12-05, 12:20-12:55 PT, by the alternate constructor (first pass, independent).
Read: PROTOCOL.md, prompts/ROLES.md, NOTE.md, STATUS.md Sections 0-5, Bourgain's arXiv TeX
(/agent/work/arxiv/txt/1211.6760v1.txt). NOT read: STATUS.md Section 6 onwards, CONSTRUCTOR*, KILLER*,
NUMERICS*, and the other workers' code under code/killer and code/numerics.
Code: code/alt/alt_checks.py, outputs code/alt/out_*.txt.

Organization (different from NOTE.md Section 4). (i) A purely abstract theorem: any weight $g\ge0$ on the odd
integers in $(0,2^n)$ with small low-level Walsh coefficients and a pair bound satisfies the sharp lower bound
$\langle g,f\rangle\ge 2a\mu-\text{error}$ against every monotone $f$. (ii) The class of such weights is mapped to
itself by the reflection $y\mapsto 2^n-y$, exactly and with the same constants. (iii) Apply (i) to the reflected
weight and the reflected complement of $f$. This gives the upper bound, hence a two-sided abstract theorem. The PNT is
used only to replace $a=2^{-n}\sum_{x\ \rm odd}\Lambda(x)$ by $1$.

---------------------------------------------------------------------------------------------------------------

## 0. Claim ledger

| # | Statement (short) | Tag | Depends on |
|---|---|---|---|
| Thm 1 | Abstract shadow identity: $\langle Dg,f\rangle=(n-1)a\mu-\frac a2 I'(f)+E$, with $E$ bounded explicitly | PROVED | elementary |
| Thm 2 | Abstract lower bound $\langle g,f\rangle\ge 2a\mu-\dots$ (factor 2) | PROVED | Thm 1, Hoeffding |
| Cor 2' | Task item 1 in the task's form: (A') at a level $\gg\sqrt n$ with $\delta=o(1)$, (B'), (C'), $g\le n\log2$ imply $2^{-n}\sum gf\ge2\mu-o(1)$ uniformly | PROVED | Thm 2 |
| Lem 4.2 | Reflection $g\mapsto g\circ\varphi$ preserves all hypotheses exactly (same $a,\delta,L,\Pi$) | PROVED | elementary |
| Thm 3 | Abstract two-sided bound $\lvert\langle g,f\rangle-2a\mu\rvert\le\dots$ | PROVED | Thm 1, Thm 2, Lem 4.2-4.3 |
| Lem 5.1 | Romanoff-type average $\sum_{d\le D}\prod_{p\mid 2^d-1}(1+c/p)\le T(c)D$ | PROVED | $n/\phi(n)\ll\log\log n$ |
| Lem 5.2 | Pair bounds for $\Lambda$: $P,P_+,Q\ll n^2$ | PROVED modulo a cited textbook sieve theorem (Lemma S) | Lemma S, Lem 5.1 |
| Thm A | $\lvert\sum_{0<x<2^n}\Lambda f-2^{n+1}\mu\rvert\ll 2^n(\mu\sqrt{\log n/n}+\sqrt{I'(f)}\,n^{-2/7}\log n+1/n)$ | CONDITIONAL on Bourgain's Prop. 2 | Thm 3, Lem 5.2, PNT |
| Thm W | Thm A follows from the much weaker hypothesis "$\delta\to0$ at some level $m\gg\sqrt n$" | PROVED (as an implication) | Thm 3, Lem 5.2 |
| Cor A1-A3 | general monotone $f$; ratio $\to1$ for $\mu\ge n^{-1/14}(\log n)^3$; counting primes | CONDITIONAL on Prop. 2 | Thm A (+ level-1 inequality for A2) |
| Thm U | Same as Thm A for unate $f$ (increasing in some digits, decreasing in others) | CONDITIONAL on Prop. 2 | Thm 3, Lem 5.2 ($P_+$ needed) |
| Thm K | $k$ alternations: error $\ll (k+1)n^{-1/28}\log n$ | CONDITIONAL on Prop. 2 | Thm A, Lem 7.2 |
| Cor C | Circuits with $t$ NOT gates: error $\ll 2^{t}n^{-1/28}\log n$; formulas: $\ll (t+1)n^{-1/28}\log n$; threshold $\Theta(\log n)$ is optimal in order | CONDITIONAL on Prop. 2 (optimality remark PROVED) | Thm K, Lem 7.3 |
| F1 | arXiv (3.4) per pair, uniformly in $j\neq k$ | FAILED as stated (not implied by the sieve; contradicts Hardy-Littlewood); only the average is needed (Lem 5.2) | |

"Monotone" always means coordinatewise non-decreasing on $\{0,1\}^n$. Bourgain's hypothesis $\mathbb E[f]>c$ is not
needed anywhere: all bounds are uniform, with additive errors.

---------------------------------------------------------------------------------------------------------------

## 1. Notation

- $N=2^n$, $x=\sum_{j=0}^{n-1}x_j2^j$, $|x|=\sum_j x_j$ (binary digit sum), $e_j=2^j$, $x\oplus e_j$ = flip digit $j$.
  For odd $x$ write $x'=(x_1,\dots,x_{n-1})$, so $|x|-1=|x'|$.
- $\varepsilon_j(x)=1-2x_j$, $w_S=\prod_{j\in S}\varepsilon_j=(-1)^{|x\cap S|}$, $\hat g(S)=2^{-n}\sum_{x=0}^{N-1}g(x)w_S(x)$,
  $\langle u,v\rangle=2^{-n}\sum_{x=0}^{N-1}u(x)v(x)=\sum_S\hat u(S)\hat v(S)$ (Parseval).
- Down-shadow (Bourgain's $\tilde\Lambda$): $Dg(y)=\sum_{j:\,y_j=0}g(y+2^j)$, $0\le y<N$.
- $\mathcal M_{\rm odd}$ = monotone $f:\{0,1\}^n\to\{0,1\}$ with $f(x)=0$ for even $x$. For such $f$:
  $\mu=\mu(f)=\mathbb E f\in[0,\frac12]$, $\mathrm{Inf}_j(f)=2^{-n}\#\{x:f(x)\neq f(x\oplus e_j)\}$,
  $I'(f)=\sum_{j=1}^{n-1}\mathrm{Inf}_j(f)$ (influence of the free digits $1,\dots,n-1$; $I'(f)\le I(f)$).
- Reflection: $\varphi(y)=2^n-y$ for odd $0<y<2^n$.
- Pair functionals of $g:\mathbb Z\to[0,\infty)$ (indices $j,k$ range over $0,\dots,n-1$):
  $R_g(h)=\sum_{z\in\mathbb Z}g(z)g(z+h)$ (so $R_g(-h)=R_g(h)$),
  $P(g)=2^{-n}\sum_{j\ne k}R_g(2^k-2^j)$, $P_+(g)=2^{-n}\sum_{j\ne k}R_g(2^j+2^k)$,
  $P_D(g)=2^{-n}\sum_{j\ne k}\sum_{z:\,z_j=1,\,z_k=0}g(z)g(z-2^j+2^k)$,
  $Q(g)=2^{-n}\sum_{j\ne k}\sum_{z}g(z)g(z\oplus e_j\oplus e_k)$.
  Hypothesis (C') of the task is $P(g)\ll n^2$. Trivially $P_D\le P$ and $P_D\le Q$ (drop constraints, $g\ge0$).
  Also $Q\le 2P+2P_+$: for each $z$, $z\oplus e_j\oplus e_k=z+s2^j+s'2^k$ for one sign pair $(s,s')$, so
  $Q\le 2^{-n}\sum_{j\ne k}\sum_{s,s'=\pm1}R_g(s2^j+s'2^k)=2P_++2P$ (using $R_g$ even).
- $\Lambda_{\rm odd}=\Lambda\cdot 1_{\rm odd}\cdot 1_{(0,N)}$. For $f\in\mathcal M_{\rm odd}$, $\sum_{0<x<N}\Lambda f=N\langle\Lambda_{\rm odd},f\rangle$.

---------------------------------------------------------------------------------------------------------------

## 2. Elementary lemmas (all PROVED)

**Lemma 2.1 (Walsh coefficients of the shadow).** For every $g$ and $S\subseteq\{0,\dots,n-1\}$,
$$\widehat{Dg}(S)=\Big(\frac n2-|S|\Big)\hat g(S)+\frac12\sum_{j\in S}\hat g(S\setminus\{j\})-\frac12\sum_{j\notin S}\hat g(S\cup\{j\}).$$
*Proof.* $Dg(y)=\sum_j\frac{1+\varepsilon_j(y)}2\,g(y\oplus e_j)$ (for $y_j=0$, $y+2^j=y\oplus e_j$). Substitute
$x=y\oplus e_j$: $\varepsilon_j(y)=-\varepsilon_j(x)$, $w_S(y)=(-1)^{[j\in S]}w_S(x)$, $\varepsilon_jw_S=w_{S\triangle\{j\}}$. So
$\widehat{Dg}(S)=\frac12\sum_j(-1)^{[j\in S]}\big(\hat g(S)-\hat g(S\triangle\{j\})\big)$; collect terms. $\square$
(This is arXiv (3.8) after fixing its typo "$=\tilde\Lambda(S)$" to "$\hat\Lambda(S)$". Verified exactly, check E1.)

**Lemma 2.2 (odd support).** If $u(x)=0$ for even $x$, then $\hat u(S\cup\{0\})=-\hat u(S)$ for $0\notin S$
(because $\varepsilon_0=-1$ on odd $x$). In particular $\hat u(\{0\})=-\hat u(\emptyset)$.

**Lemma 2.3 (comparison).** If $g\ge0$ and $f\in\mathcal M_{\rm odd}$, then
$\langle Dg,f\rangle\le 2^{-n}\sum_x g(x)\,(|x|-1)\,f(x)$.
*Proof.* The map $(y,j)\mapsto(x,j)=(y+2^j,j)$ is a bijection from $\{y_j=0\}$ to $\{x_j=1\}$, so
$\langle Dg,f\rangle=2^{-n}\sum_x g(x)\sum_{j:\,x_j=1}f(x-2^j)$. If $x$ is even, every $x-2^j$ ($x_j=1$) is even and the
inner sum is $0$. If $x$ is odd, the term $j=0$ is $f(x-1)=0$ ($x-1$ even), and for $j\ge1$, $f(x-2^j)\le f(x)$ by
monotonicity ($x-2^j\le x$ coordinatewise). So the inner sum is at most $(|x|-1)f(x)$ in both cases. $\square$
(Bourgain's (1.5) uses $|x|$; dropping the $j=0$ term gives the exact centering $(n-1)/2$ below.)

**Lemma 2.4 (Boolean facts).** (a) For $F:\{0,1\}^J\to\{0,1\}$ (Walsh normalized on $\{0,1\}^J$):
$\mathrm{Inf}_j(F)=4\sum_{S\ni j}\hat F(S)^2$, $I(F)=4\sum_S|S|\hat F(S)^2$, and $\sum_{|S|\ge m}\hat F(S)^2\le I(F)/(4m)$.
(b) If $F$ is monotone: $\hat F(\{j\})=-\frac12\mathrm{Inf}_j(F)$ and $I(F)\le 2\sqrt{\mathrm{Var}(F)\,|J|}\le\sqrt{|J|}$.
(c) Let $f\in\mathcal M_{\rm odd}$ and $f_1(x')=f(1,x')$ on $\{0,1\}^{\{1..n-1\}}$. Then
$\hat f(S)=\frac12(-1)^{[0\in S]}\hat f_1(S\setminus\{0\})$, $\mathrm{Inf}_j(f)=\frac12\mathrm{Inf}_j(f_1)$ for $j\ge1$, and
$$\sum_{|S|>m}\hat f(S)^2\le\frac{I'(f)}{4m},\qquad I'(f)\le\sqrt{2\mu(1-2\mu)(n-1)}\le\tfrac12\sqrt{n-1},\qquad \hat f(\{j\})=-\tfrac12\mathrm{Inf}_j(f)\ (j\ge1).$$
*Proof.* (a) $F(x)-F(x\oplus e_j)=2\sum_{S\ni j}\hat F(S)w_S(x)$; square, average, Parseval; the tail bound is
Markov's inequality on the level distribution. (b) $\mathbb E[F\varepsilon_j]=\frac12(\mathbb E[F|x_j=0]-\mathbb E[F|x_j=1])=-\frac12\mathrm{Inf}_j(F)$;
$I(F)=-2\mathbb E[(F-\mathbb EF)\sum_j\varepsilon_j]\le2\sqrt{\mathrm{Var}F}\sqrt{|J|}$. (c) The formula for $\hat f$ is
Lemma 2.2 plus the change of normalization. Each $T\subseteq\{1..n-1\}$ gives $S\in\{T,T\cup\{0\}\}$ with $|S|>m$ at most twice, and
only if $|T|\ge m$. So $\sum_{|S|>m}\hat f(S)^2\le\frac14\cdot2\sum_{|T|\ge m}\hat f_1(T)^2\le\frac{I(f_1)}{8m}=\frac{I'(f)}{4m}$.
Finally $I'(f)=\frac12I(f_1)\le\sqrt{\mathrm{Var}(f_1)(n-1)}$ with $\mathbb Ef_1=2\mu$. $\square$
(No Bshouty-Tamon is needed: the "tail" input is (a)+(b), which is elementary. Check E8.)

**Lemma 2.5 ($L^2$ norm of the shadow).** For $g\ge0$:
$\|Dg\|_2^2:=2^{-n}\sum_yDg(y)^2=2^{-n}\sum_xg(x)^2|x|+P_D(g)$. Hence $\|Dg\|_2^2\le nLa+P_D(g)$ if $0\le g\le L$, $a=\hat g(\emptyset)$.
*Proof.* Expand the square. The diagonal $j=k$ gives $2^{-n}\sum_x g(x)^2|x|$ by the bijection of Lemma 2.3. For $j\ne k$,
$(y,j,k)\mapsto(z,j,k)$, $z=y+2^j$, is a bijection from $\{y_j=y_k=0\}$ onto $\{z_j=1,z_k=0\}$, and $y+2^k=z-2^j+2^k$. $\square$
(Exact equality verified, check E6.)

**Lemma 2.6 (Hoeffding, 1963).** $\#\{x'\in\{0,1\}^r:\ |x'|>r/2+t\}\le 2^re^{-2t^2/r}$ for $t\ge0$. Applied with $r=n-1$
on the odd $x$ ($|x|-1=|x'|$): $\#\{x<N\ \text{odd}:\ |x|-1>\frac{n-1}2+t\}\le 2^{n-1}e^{-2t^2/(n-1)}$.

---------------------------------------------------------------------------------------------------------------

## 3. The abstract lower bound (task item 1)

**Hypotheses (H).** Parameters $n\ge4$, $L>0$, $2\le m\le n-1$, $\delta\ge0$, $\Pi\ge0$. The function $g:\mathbb Z\to[0,L]$
satisfies:
- (H0) $g(x)=0$ unless $x$ is odd and $0<x<N$;
- (H1) [= (A')] $\sum_{1\le|S|\le m+1,\ S\ne\{0\}}|\hat g(S)|^2\le\delta^2$;
- (H2) [= (B')] $a:=\hat g(\emptyset)=2^{-n}\sum_xg(x)$. (Then $\hat g(\{0\})=-a$ exactly, by Lemma 2.2.)
- (H3) [= (C'), weakest form] $P_D(g)\le\Pi$. (Implied by $P(g)\le\Pi$ or by $Q(g)\le\Pi$.)

**Theorem 1 (abstract shadow identity) -- PROVED.** Assume (H). For every $f\in\mathcal M_{\rm odd}$:
$$\langle Dg,f\rangle=(n-1)a\mu-\frac a2I'(f)+E(f),\qquad |E(f)|\le 3n\delta\sqrt\mu+\frac12\sqrt{\frac{(nLa+\Pi)\,I'(f)}m},$$
and $\langle Dg,f\rangle\le 2^{-n}\sum_xg(x)(|x|-1)f(x)$ (Lemma 2.3).

*Proof.* Throughout, $1\le j\le n-1$ and $\sigma_1:=\sum_{j=1}^{n-1}\hat g(\{j\})$; note $|\sigma_1|\le\sqrt{n-1}\,\delta$.

*Step 1 (level $\le2$ table; exact).* Lemma 2.1 together with Lemma 2.2 for $g$ ($\hat g(\{0\})=-a$,
$\hat g(\{0,j\})=-\hat g(\{j\})$, $\hat g(\{0,j,k\})=-\hat g(\{j,k\})$) gives
$$\widehat{Dg}(\emptyset)=\tfrac{n+1}2a-\tfrac12\sigma_1,\qquad \widehat{Dg}(\{0\})=-\tfrac{n-3}2a+\tfrac12\sigma_1,$$
$$\widehat{Dg}(\{j\})=\tfrac a2+r_j,\qquad r_j=\tfrac{n-1}2\hat g(\{j\})-\tfrac12\sum_{k\notin\{0,j\}}\hat g(\{j,k\}),$$
$$\widehat{Dg}(\{0,j\})=-\tfrac a2+r_j',\qquad r_j'=-\tfrac{n-5}2\hat g(\{j\})+\tfrac12\sum_{k\notin\{0,j\}}\hat g(\{j,k\}).$$
For instance, $\widehat{Dg}(\{j\})=(\frac n2-1)\hat g(\{j\})+\frac12\hat g(\emptyset)-\frac12\sum_{k\ne j}\hat g(\{j,k\})$, and the
term $k=0$ equals $+\frac12\hat g(\{j\})$. (Bourgain's (3.9) states $\mathbb E[\tilde\Lambda]=\frac{n-1}2+o(1)$; the correct value is
$\frac{n+1}2+o(1)$, because $-\frac12\hat\Lambda(\{0\})=+\frac12$. All four formulas were verified exactly in rational arithmetic, check E9.)

*Step 2 (main terms).* Let $\mathcal S_{\rm main}=\{\emptyset,\{0\}\}\cup\{\{j\},\{0,j\}:1\le j\le n-1\}$. By Lemma 2.2 for $f$:
$\hat f(\emptyset)=\mu$, $\hat f(\{0\})=-\mu$, $\hat f(\{0,j\})=-\hat f(\{j\})$. By Lemma 2.4(c), $\hat f(\{j\})=-\frac12\mathrm{Inf}_j(f)$. Hence
$$\sum_{S\in\mathcal S_{\rm main}}\widehat{Dg}(S)\hat f(S)=\mu\big(\tfrac{n+1}2a-\tfrac{\sigma_1}2\big)-\mu\big(-\tfrac{n-3}2a+\tfrac{\sigma_1}2\big)+\sum_j\hat f(\{j\})\big(a+r_j-r_j'\big)$$
$$=(n-1)a\mu-\tfrac a2I'(f)\ \underbrace{-\ \mu\sigma_1+\sum_j\hat f(\{j\})(r_j-r_j')}_{=:E_1}.$$
Here $r_j-r_j'=(n-3)\hat g(\{j\})-\sum_{k\notin\{0,j\}}\hat g(\{j,k\})$, so
$\sum_j|r_j-r_j'|^2\le 2(n-3)^2\sum_j\hat g(\{j\})^2+2(n-2)\cdot2\sum_{1\le j<k}\hat g(\{j,k\})^2\le 2n^2\delta^2.$

*Step 3 (non-main levels $|S|\le m$).* Let $S\notin\mathcal S_{\rm main}$, $|S|\le m$. Every set $T$ in Lemma 2.1 ($T=S$,
$S\setminus\{j\}$, $S\cup\{j\}$) satisfies $1\le|T|\le m+1$ and $T\notin\{\emptyset,\{0\}\}$: $S\setminus\{j\}=\emptyset$ or $\{0\}$ forces
$S\in\{\{j\},\{0\},\{0,j\}\}\subseteq\mathcal S_{\rm main}$, and $S\cup\{j\}=\{0\}$ forces $S=\emptyset$. By $(u+v+w)^2\le3(u^2+v^2+w^2)$
and Cauchy-Schwarz,
$|\widehat{Dg}(S)|^2\le3\big[\frac{n^2}4\hat g(S)^2+\frac{|S|}4\sum_{j\in S}\hat g(S\setminus\{j\})^2+\frac{n-|S|}4\sum_{j\notin S}\hat g(S\cup\{j\})^2\big]$.
Summing over such $S$: each $T$ occurs as $S\setminus\{j\}$ for at most $n$ pairs, with weight $|S|\le m$, and as $S\cup\{j\}$ for at most
$|T|\le m+1$ pairs, with weight $\le n$. So
$$\sum_{S\notin\mathcal S_{\rm main},\,|S|\le m}|\widehat{Dg}(S)|^2\le\tfrac34\big(n^2+mn+(m+1)n\big)\delta^2\le\tfrac94n^2\delta^2\qquad(2m+1\le2n).$$

*Step 4 (levels $|S|>m$).* By Cauchy-Schwarz, Lemma 2.4(c) and Lemma 2.5:
$\big|\sum_{|S|>m}\widehat{Dg}(S)\hat f(S)\big|\le\big(\frac{I'(f)}{4m}\big)^{1/2}\|Dg\|_2\le\frac12\sqrt{(nLa+\Pi)I'(f)/m}$.
All main sets have $|S|\le2\le m$, so the three groups (main, Step 3, Step 4) partition all $S$.

*Step 5 (assembly).* By Parseval, $\langle Dg,f\rangle=(n-1)a\mu-\frac a2I'(f)+E(f)$ with $E(f)=E_1+E_{\rm low}+E_{\rm high}$.
Put $\alpha=\sum_j\hat f(\{j\})^2$ and $\beta=\sum_{S\notin\mathcal S_{\rm main},|S|\le m}\hat f(S)^2$; then $\alpha+\beta\le\sum_S\hat f(S)^2=\mu$. So
$|E_1+E_{\rm low}|\le\mu\sqrt{n-1}\,\delta+\sqrt\alpha\,\sqrt2\,n\delta+\sqrt\beta\,\tfrac32n\delta\le\big(\tfrac12+\sqrt{17/4}\big)n\delta\sqrt\mu\le3n\delta\sqrt\mu$
(using $\mu\sqrt{n-1}\le\frac12\sqrt\mu\,n$ for $\mu\le\frac12$, $n\ge2$). $\square$

**Theorem 2 (abstract lower bound, factor 2) -- PROVED.** Assume (H). For every $f\in\mathcal M_{\rm odd}$ and $t\ge0$:
$$\langle g,f\rangle\ \ge\ 2a\mu-\frac1{n-1}\Big[4a\mu t+aI'(f)+6n\delta\sqrt\mu+\sqrt{\tfrac{(nLa+\Pi)I'(f)}m}+(n-1)Le^{-2t^2/(n-1)}\Big].$$
With $t=\sqrt{(n-1)\log n}$:
$\langle g,f\rangle\ge2a\mu-4a\mu\sqrt{\frac{\log n}{n-1}}-\frac{aI'(f)+6n\delta\sqrt\mu+\sqrt{(nLa+\Pi)I'(f)/m}}{n-1}-\frac L{n^2}$.

*Proof (the concentration step).* Split the odd $x$ into $G=\{|x|-1\le\frac{n-1}2+t\}$ and its complement $B$. On $G$,
$(|x|-1)g f\le(\frac{n-1}2+t)gf$. On $B$, $(|x|-1)gf\le(n-1)L$, and $|B|\le2^{n-1}e^{-2t^2/(n-1)}$ (Lemma 2.6). With
Lemma 2.3,
$$\langle Dg,f\rangle\le 2^{-n}\sum_xg(|x|-1)f\le\Big(\frac{n-1}2+t\Big)\langle g,f\rangle+\frac{(n-1)L}2e^{-2t^2/(n-1)}.$$
Combine with Theorem 1: $(\frac{n-1}2+t)\langle g,f\rangle\ge(n-1)a\mu-Y-\frac{(n-1)L}2e^{-2t^2/(n-1)}$, where
$Y=\frac a2I'+3n\delta\sqrt\mu+\frac12\sqrt{(nLa+\Pi)I'/m}$. Divide, using
$\frac{(n-1)a\mu}{(n-1)/2+t}=2a\mu-\frac{4a\mu t}{n-1+2t}\ge2a\mu-\frac{4a\mu t}{n-1}$ ($a\ge0$) and $\frac1{(n-1)/2+t}\le\frac2{n-1}$. $\square$

**Corollary 2' (task item 1 in its original $o(1)$ form) -- PROVED.** Let $g$ satisfy (H0) with $L=n\log2$, $a=1+o(1)$,
$\Pi\le Cn^2$, and (H1) at a level $m+1$ with $m/\sqrt n\to\infty$. Then, uniformly in $f\in\mathcal M_{\rm odd}$,
$2^{-n}\sum_xg(x)f(x)\ge2\mu-O\big(\mu\sqrt{\log n/n}+|a-1|+\delta+n^{1/4}m^{-1/2}+1/n\big)=2\mu-o(1)$.
For Bourgain's range $m+1<n^{4/7}(\log n)^{-2}$ with $\delta\le e^{-n^{3/7}/3}$, the error is $O(n^{-1/28}\log n)$.
*Proof.* Theorem 2 with $t=\sqrt{(n-1)\log n}$. Use $I'(f)\le\frac12\sqrt n$ (Lemma 2.4(c)), so that $aI'/(n-1)\ll n^{-1/2}$ and
$\sqrt{(nLa+\Pi)I'/m}/(n-1)\ll\sqrt{I'/m}\ll n^{1/4}m^{-1/2}$; also $2\mu|a-1|\le|a-1|$. $\square$

*Where the factor 2 comes from.* arXiv (3.2) bounds $|x|\le n$; the shadow pairing is $\approx(n-1)\mu$; on the support of the
weight the free-digit sum is $\le\frac{n-1}2+t$ except on a set of exponentially small cube measure, and the sup bound $L$ makes
that set negligible. Hence the ratio is $\frac{n-1}{(n-1)/2}=2$, not $1$.

---------------------------------------------------------------------------------------------------------------

## 4. Reflection (task item 2) and the two-sided abstract theorem (task item 3)

**Lemma 4.1 (digits of $2^n-y$) -- PROVED.** For odd $0<y<2^n$: $\varphi(y)=2^n-y$ is odd, in $(0,2^n)$, with
$\varphi(y)_0=1$ and $\varphi(y)_j=1-y_j$ for $j\ge1$. Hence $\varphi\circ\varphi=\mathrm{id}$, $|\varphi(y)|=n+1-|y|$,
$\varphi(y\oplus e_j)=\varphi(y)\oplus e_j$ ($j\ge1$), and $y\le y'\Rightarrow\varphi(y)\ge\varphi(y')$ coordinatewise.
*Proof.* $2^n-y=(2^n-1-y)+1$; $2^n-1-y$ has digits $1-y_j$, in particular digit $0$ equal to $0$, so adding $1$ creates no carry. $\square$
(The map $x\mapsto2^n-1-x$ would send odd to even and is NOT usable; cf. NOTE S6.)

For $g$ satisfying (H0) put $g'(y)=g(\varphi(y))$ for odd $y\in(0,N)$, $g'=0$ elsewhere. Equivalently $g'(z)=g(2^n-z)$ for
**all** $z\in\mathbb Z$ (both sides vanish unless $z$ is odd in $(0,N)$). For $\Lambda$: $\Lambda'=(\Lambda_{\rm odd})'$, i.e.
$\Lambda'(y)=\Lambda(2^n-y)$ for odd $y$.

**Lemma 4.2 (all hypotheses are reflection invariant, exactly) -- PROVED.** If $g$ satisfies (H) with parameters
$(n,L,m,\delta,\Pi)$ and mass $a$, so does $g'$, with the same parameters and the same $a$. More precisely:
1. $\hat{g'}(S)=(-1)^{|S\setminus\{0\}|}\hat g(S)$ for every $S$. Hence $\hat{g'}(\emptyset)=a$, the (H1) sums agree level by level, and $0\le g'\le L$.
2. $R_{g'}(h)=R_g(h)$ for all $h$, hence $P(g')=P(g)$, $P_+(g')=P_+(g)$.
3. $P_D(g')=P_D(g)$ and $Q(g')=Q(g)$.

*Proof.* (1) Substitute $x=\varphi(y)$ (a bijection of the odd numbers in $(0,N)$): by Lemma 4.1,
$w_S(\varphi(x))=(-1)^{|S\setminus\{0\}|}w_S(x)$. (2) $\sum_zg(2^n-z)g(2^n-z-h)=\sum_ug(u)g(u-h)=R_g(-h)=R_g(h)$. In
particular, the difference set $\{2^k-2^j\}$ is mapped to $\{2^j-2^k\}$, the same set, so the pair bound keeps the $2^k-2^j$ form.
(3) In $P_D(g')$ and $Q(g')$, the terms with $0\in\{j,k\}$ vanish: $z$ and $z\oplus e_j\oplus e_k$ then have opposite parity. For
$j,k\ge1$ and odd $z$, put $x=\varphi(z)$: $g'(z)g'(z\oplus e_j\oplus e_k)=g(x)g(x\oplus e_j\oplus e_k)$, and the constraint
$z_j=1,z_k=0$ becomes $x_j=0,x_k=1$. Renaming $j\leftrightarrow k$ gives $P_D(g)$; $Q$ has no constraint. $\square$
(Checks E3, E5. Boundary effects: none. $\varphi$ is a bijection of the odd integers of $(0,2^n)$; the points $y=0$ and $2^n$ are even
or out of range, and $\Lambda(1)=0=\Lambda'(2^n-1)$. The even points $y=2^k$, where $\Lambda=\log2$, are removed before reflecting; see 5.1.)

**Lemma 4.3 (reflected test function) -- PROVED.** For $f\in\mathcal M_{\rm odd}$ define $h(y)=1-f(\varphi(y))$ for odd
$y\in(0,N)$ and $h(y)=0$ for even $y$. Then $h\in\mathcal M_{\rm odd}$, $\mathbb Eh=\frac12-\mu$, $I'(h)=I'(f)$, and for every $g$ with (H0),
$$\langle g',h\rangle=a-\langle g,f\rangle.$$
*Proof.* Monotone on odd points: $y\le y'$ odd implies $\varphi(y)\ge\varphi(y')$, so $f(\varphi(y))\ge f(\varphi(y'))$ and $h(y)\le h(y')$.
On the full cube: if $x\le x'$ and $x$ is even, then $h(x)=0\le h(x')$; if $x$ is odd, then $x'$ is odd. Mean:
$2^{-n}(2^{n-1}-|f^{-1}(1)|)$. Influences: for $j\ge1$, $h(y)\ne h(y\oplus e_j)\iff f(\varphi(y))\ne f(\varphi(y)\oplus e_j)$. Pairing:
$\langle g',h\rangle=2^{-n}\sum_{x\ \rm odd}g(x)(1-f(x))=a-\langle g,f\rangle$ with $x=\varphi(y)$. $\square$ (Checks E10, E11.)

**Theorem 3 (abstract two-sided bound) -- PROVED.** Assume (H) and let $f\in\mathcal M_{\rm odd}$.

(a) Black-box form (Theorem 2 applied to $(g',h)$): for every $t\ge0$,
$$\langle g,f\rangle\le 2a\mu+\frac1{n-1}\Big[4a(\tfrac12-\mu)t+aI'(f)+6n\delta\sqrt{\tfrac12-\mu}+\sqrt{\tfrac{(nLa+\Pi)I'(f)}m}+(n-1)Le^{-2t^2/(n-1)}\Big].$$
(b) Refined form (error proportional to $\mu$): for $0\le t\le\frac{n-1}4$,
$$\langle g,f\rangle\le 2a\mu+\frac1{n-1}\Big[8a\mu t+2aI'(f)+11n\delta+2\sqrt{\tfrac{(nLa+\Pi)I'(f)}m}+(n-1)Le^{-2t^2/(n-1)}\Big].$$
(c) Consequently, for $n\ge70$ (so that $t=\sqrt{(n-1)\log n}\le\frac{n-1}4$),
$$\big|\langle g,f\rangle-2a\mu\big|\le 8a\mu\sqrt{\tfrac{\log n}{n-1}}+\frac{2aI'(f)+11n\delta+2\sqrt{(nLa+\Pi)I'(f)/m}}{n-1}+\frac L{n^2}.$$

*Proof.* (a) By Lemma 4.2, $g'$ satisfies (H) with the same constants; by Lemma 4.3, $h\in\mathcal M_{\rm odd}$ with $\mu(h)=\frac12-\mu$
and $I'(h)=I'(f)$. Theorem 2 gives $\langle g',h\rangle\ge2a(\frac12-\mu)-[\dots]/(n-1)$, and $\langle g,f\rangle=a-\langle g',h\rangle$.

(b) Theorem 1 for $(g',h)$: $2^{-n}\sum_yg'(y)(|y|-1)h(y)\ge(n-1)a(\frac12-\mu)-Y_h$, with
$Y_h=\frac a2I'(f)+3n\delta\sqrt{\frac12-\mu}+\frac12\sqrt{(nLa+\Pi)I'(f)/m}$. Write $h=1_{\rm odd}-(1_{\rm odd}-h)$. First,
$2^{-n}\sum_yg'(y)(|y|-1)=\widehat{Dg'}(\emptyset)-a=\frac{n-1}2a-\frac12\sigma_1'$, by Step 1 for $g'$; here
$\sigma_1'=\sum_{j\ge1}\hat{g'}(\{j\})=-\sigma_1$. Second, with $y=\varphi(x)$, Lemma 4.1 gives $|y|-1=n-|x|$, $g'(y)=g(x)$ and $1-h(y)=f(x)$. Hence
$$2^{-n}\sum_xg(x)\,(n-|x|)\,f(x)\ \le\ (n-1)a\mu+\tfrac12|\sigma_1|+Y_h .$$
On $G=\{x\ \text{odd}:|x|-1\le\frac{n-1}2+t\}$ we have $n-|x|=(n-1)-(|x|-1)\ge\frac{n-1}2-t\ge0$, and $n-|x|\ge0$ everywhere. So the left side is at least
$(\frac{n-1}2-t)\big(\langle g,f\rangle-\frac L2e^{-2t^2/(n-1)}\big)$. Divide by $\frac{n-1}2-t\ge\frac{n-1}4$, and use
$\frac{(n-1)a\mu}{(n-1)/2-t}=2a\mu+\frac{4a\mu t}{n-1-2t}\le2a\mu+\frac{8a\mu t}{n-1}$ and $2|\sigma_1|+12n\delta\sqrt{1/2}\le11n\delta$.

(c) Theorem 2 with $t=\sqrt{(n-1)\log n}$, together with (b). The lower-bound error of Theorem 2 is at most the right side. $\square$

**Remark 4.4 (equivalence with an up-shadow).** For odd $y$, $Dg'(y)=(U_{\ge1}g)(\varphi(y))$, where $U_{\ge1}g(x)=\sum_{j\ge1:x_j=1}g(x-2^j)$. So
the reflection route equals the up-shadow route (NOTE S2) applied to $1_{\rm odd}-f$. Part (b) recovers the error $\propto\mu\sqrt{\log n/n}$ of
the direct up-shadow argument. Part (a) is the literal black-box deduction asked for; its Hoeffding error is $\propto(\frac12-\mu)$ instead.

---------------------------------------------------------------------------------------------------------------

## 5. $\Lambda_{\rm odd}$ satisfies (H)

**5.1 Support and size.** $g=\Lambda_{\rm odd}$ satisfies (H0) and $0\le g\le L:=n\log2$ ($\Lambda(x)\le\log x$). The even points with
$\Lambda\ne0$ are $x=2^k$, $1\le k\le n-1$. Removing them changes no pairing with $f\in\mathcal M_{\rm odd}$. It moves the Walsh coefficients by
$\sum_S|\hat\Lambda(S)-\hat g(S)|^2=2^{-n}(n-1)(\log2)^2$ (Parseval). For a general monotone $f$, the even points contribute
$\sum_{k\ge1}\Lambda(2^k)f(2^k)\le(n-1)\log2$, i.e. $O(n2^{-n})$ after normalization.

**5.2 (B') -- PROVED (classical).** $a=2^{-n}\big(\psi(2^n)-n\log2\big)=1+O(e^{-c\sqrt n})$, by the PNT with the de la Vallée Poussin error term.

**5.3 (A') -- CONDITIONAL on Bourgain's Prop. 2.** Prop. 2 (arXiv (2.4)), verbatim: "Let $n_0<n^{4/7}(\log n)^{-2}$. Then for $n$
large enough $\sum_{|S|\le n_0,S\ne\phi,\{0\}}|\hat\Lambda(S)|^2<e^{-n^{3/7}}$." Here $\Lambda$ is restricted to $\{1,\dots,N-1\}$. The sum is
monotone in $n_0$, so the threshold "n large" is uniform in $n_0$. Take
$$m=m(n):=\lceil X\rceil-2,\qquad X=n^{4/7}(\log n)^{-2}\qquad(\text{so } m+1<X,\ m\ge X/2\ \text{for } X\ge4).$$
Then by 5.1 and $(u+v)^2\le2u^2+2v^2$: $\delta^2\le2e^{-n^{3/7}}+2^{1-n}(n-1)(\log2)^2\le3e^{-n^{3/7}}$ for large $n$.
Prop. 2 is only sketched in the paper; see Section 9.

**5.4 (C') -- PROVED modulo Lemma S.**

*Lemma S (cited; upper-bound sieve for prime pairs, uniform in $h$).* For even $h\ne0$ and $x\ge3$,
$\#\{p\le x:\ p+h\ \text{prime}\}\le 8\prod_{p>2}\big(1-\tfrac1{(p-1)^2}\big)\prod_{2<p\mid h}\tfrac{p-1}{p-2}\cdot\frac x{(\log x)^2}\Big(1+O\big(\tfrac{\log\log x}{\log x}\big)\Big)$,
uniformly in $h$. Source: H. Halberstam, H.-E. Richert, *Sieve Methods* (1974), Theorem 3.11, p. 117; due to Bombieri-Davenport and to
Kondakova-Klimov. I did not see the book itself. The statement and the words "uniformly in $h$ provided $h$ is even" are taken from its quotation
as Lemma 2.5 in K. Ramachandra, A. Sankaranarayanan, K. Srinivas, Acta Arith. 75 (1996) 119-131. Since $\frac{p-1}{p-2}\le1+\frac3p$ for $p\ge3$, the
consequence used is: there is an absolute $C_S$ with
$\#\{p\le x: p+h\ \text{prime}\}\le C_S\,F_3(h)\,x/(\log x)^2$ for all $x\ge2$ and even $h\ne0$, where $F_c(h):=\prod_{p\mid h,\,p>2}(1+c/p)$.
For $h<0$ substitute $q=p+h$.

**Lemma 5.1 (Romanoff-type average) -- PROVED.** For $c>0$ let $\ell(r)=\mathrm{ord}_r(2)$ for odd $r$. Then
$T(c):=\sum_{r\ \rm odd\ squarefree}\frac{c^{\omega(r)}}{r\,\ell(r)}<\infty$, and $\sum_{d=1}^DF_c(2^d-1)\le T(c)\,D$ for all $D\ge1$.
*Proof.* $F_c(M)=\sum_{r\mid M,\ r\ \rm sqfree}c^{\omega(r)}/r$, and for odd $r$, $r\mid2^d-1\iff\ell(r)\mid d$. So
$\sum_{d\le D}F_c(2^d-1)=\sum_r\frac{c^{\omega(r)}}r\lfloor D/\ell(r)\rfloor\le D\,T(c)$. For finiteness, let
$A(E)=\sum_{\ell(r)\le E}c^{\omega(r)}/r$ (odd squarefree $r$). Every such $r$ divides $M_E=\prod_{e\le E}(2^e-1)$, so
$A(E)\le\prod_{p\mid M_E}(1+\frac cp)\le\prod_{p\mid M_E}(1-\frac1p)^{-c}=(M_E/\phi(M_E))^c\le(C_0\log\log M_E)^c\le(2C_0\log E)^c$ for $E\ge4$.
Here $(1-u)^{-c}\ge1+cu$, $n/\phi(n)\le C_0\log\log n$ for $n\ge16$ (Hardy-Wright, Thm. 328), and $\log M_E\le E^2\log2$. By Abel summation
($A(E)/E\to0$), $T(c)=\sum_{e\ge1}\frac{A(e)-A(e-1)}e=\sum_{e\ge1}\frac{A(e)}{e(e+1)}<\infty$. $\square$
(Numerically $\frac1D\sum_{d\le D}F_3(2^d-1)\approx2.47,2.56,2.62,2.65,2.66$ for $D=50,100,200,400,600$, while $\max_{d\le D}F_3(2^d-1)$ grows
from $7.5$ to $15$; out_R.txt.)

**Lemma 5.2 (pair bounds for $\Lambda$) -- PROVED modulo Lemma S.** There is an absolute $C_P$ such that for all $n\ge2$,
$P(\Lambda_{\rm odd})\le C_Pn^2$, $P_+(\Lambda_{\rm odd})\le C_Pn^2$, hence $Q(\Lambda_{\rm odd})\le4C_Pn^2$ and $P_D(\Lambda_{\rm odd})\le C_Pn^2$.

*Proof.* Let $g=\Lambda_{\rm odd}$. If $h$ is odd then $R_g(h)=0$, by parity; this covers all $h=\pm2^j\pm2^k$ with $0\in\{j,k\}$. For even $h\ne0$, split $R_g(h)$
into prime pairs and pairs in which $z$ or $z+h$ is a proper prime power $p^a$, $a\ge2$. There are at most
$2\sum_{a=2}^nN^{1/a}\le2nN^{1/2}$ of the latter. With $\log N=n\log2$ and Lemma S,
$$R_g(h)\le(n\log2)^2\Big[C_SF_3(h)\frac N{(n\log2)^2}+2nN^{1/2}\Big]=C_SF_3(h)N+2(\log2)^2n^3N^{1/2}.$$
For $1\le j\ne k\le n-1$: $|2^k-2^j|=2^{\min}(2^{d}-1)$ and $2^j+2^k=2^{\min}(2^{d}+1)$ with $d=|k-j|$. Moreover
$F_3(2^d+1)\le F_3(2^{2d}-1)$, since $2^d+1\mid2^{2d}-1$. Hence, by Lemma 5.1,
$P(g)\le C_S\sum_{j\ne k}F_3(2^{|k-j|}-1)+2n^5N^{-1/2}\le2C_S(n-2)T(3)(n-2)+2n^52^{-n/2}$ and
$P_+(g)\le2C_S(n-2)\sum_{e\le2n}F_3(2^e-1)+2n^52^{-n/2}\le4C_ST(3)n^2+2n^52^{-n/2}$. Finally $n^52^{-n/2}\ll n^2$, and $Q\le2P+2P_+$ (Section 1). $\square$
(Numerically, at $n=12,16,20,24$: $P/n^2=1.42,1.64,1.79,1.89$, $P_+/n^2=1.40,1.57,1.69,1.77$, $Q/n^2=1.67,1.83,1.94,2.00$,
$P_D/n^2=0.42,0.47,0.50,0.52$. These fit $c-d/n$ with $c\approx2.4$ for $P$; out_L_24.txt.)

**F1 (arXiv (3.4) per pair) -- FAILED as stated.** "$\sum_{x<2N}\Lambda(x)\Lambda(x+2^k-2^j)\lesssim N$ for $j\ne k$", with an
absolute constant, does not follow from the cited sieve. The sieve gives $\ll F_1(2^{|k-j|}-1)N$, and this factor is unbounded: for
$d=\mathrm{lcm}(1,\dots,y)\le n$ (possible with $y\asymp\log n$), every odd prime $p\le y+1$ divides $2^d-1$ (as $\mathrm{ord}_p2\le p-1\le y$), so
$F_1(2^d-1)\ge\prod_{3\le p\le y}(1+\frac1p)\gg\log y\asymp\log\log n$. Under the
Hardy-Littlewood prime-pair conjecture (with uniformity) the per-pair statement is false. Only the average over $j\ne k$ is used,
and Lemma 5.2 supplies it.

---------------------------------------------------------------------------------------------------------------

## 6. Theorem A (two-sided asymptotic) and corollaries

**Theorem A -- CONDITIONAL on Bourgain's Prop. 2** (everything else PROVED here, modulo Lemma S and the classical PNT).
There are absolute constants $C,n_*$ such that for all $n\ge n_*$ and every monotone $f:\{0,1\}^n\to\{0,1\}$ vanishing on even
integers, with $\mu=2^{-n}|f^{-1}(1)|$:
$$\Big|\sum_{0<x<2^n}\Lambda(x)f(x)-2^{n+1}\mu\Big|\ \le\ C\,2^n\Big(\mu\sqrt{\tfrac{\log n}n}+\sqrt{I'(f)}\;n^{-2/7}\log n+\tfrac1n\Big)\ \le\ 2C\,2^n\,n^{-1/28}\log n .$$
*Proof.* Apply Theorem 3(c) to $g=\Lambda_{\rm odd}$ with $L=n\log2$, $\Pi=C_Pn^2$ (Lemma 5.2), $m=m(n)$ and $\delta^2\le3e^{-n^{3/7}}$ (5.3),
and $a=1+O(e^{-c\sqrt n})$ (5.2). The terms are as follows.
- $8a\mu\sqrt{\log n/(n-1)}\ll\mu\sqrt{\log n/n}$.
- $11n\delta/(n-1)\ll e^{-n^{3/7}/2}$.
- $2\sqrt{(nLa+\Pi)I'/m}/(n-1)\le2\sqrt{2(a\log2+C_P)}\sqrt{I'/m}\ll\sqrt{I'}\,n^{-2/7}\log n$, since $m\ge X/2$.
- $L/n^2=\log2/n$, and $2\mu|a-1|\ll e^{-c\sqrt n}$.
- $2aI'/(n-1)\ll\sqrt{I'}\,n^{-3/4}$, because $I'\le\frac12\sqrt{n-1}$ (Lemma 2.4(c)); this is absorbed in the previous terms.

The last inequality uses $I'\le\frac12\sqrt n$. $\square$

The constant 2 here (in normalized form, $\langle\Lambda,f\rangle\to 2\mu$) is $\mathbb E_{\rm odd}[f]$, i.e. "statistical decorrelation".
The lower half is the journal Theorem 1 of Bourgain (not new). The upper half answers the open problem quoted in NOTE.md Section 1, conditionally on Prop. 2.

**Theorem W (what is really needed from Prop. 2) -- PROVED as an implication.** Let $\delta_n(r)^2=\sum_{1\le|S|\le r,S\ne\{0\}}|\hat\Lambda(S)|^2$.
Suppose there is $m=m(n)$ with $m/\sqrt n\to\infty$ and $\delta_n(m+1)\to0$. Then
$\sup_{f}\big|2^{-n}\sum\Lambda f-2\mu(f)\big|\ll\sqrt{\log n/n}+\delta_n(m+1)+n^{1/4}m^{-1/2}+1/n\to0$, with the sup over monotone $f$ vanishing on evens.
(Theorem 3(c) with $I'\le\frac12\sqrt n$.) So an $o(1)$ bound suffices. Prop. 2's $e^{-n^{3/7}}$ is far more than needed; what is essential is
breaking the $\sqrt n$ level barrier. For $f$ with $I'(f)\le K$, the level $m\gg K$ suffices.

**Corollary A1 (general monotone $f$) -- CONDITIONAL.** For every monotone $f$ on $\{0,1\}^n$,
$\sum_{0<x<2^n}\Lambda f=2\,\#\{x<2^n\ \text{odd}:f(x)=1\}+O(2^nn^{-1/28}\log n)$. Apply Theorem A to $f\cdot x_0$, which is
monotone and vanishes on evens, and use 5.1. If $f$ does not depend on $x_0$, the main term is $|f^{-1}(1)|$.

**Corollary A2 (ratio $\to1$) -- CONDITIONAL; also uses the level-1 inequality.** Uniformly over monotone $f$ vanishing on evens with
$\mu\ge n^{-1/14}(\log n)^3$: $\sum\Lambda f=2^{n+1}\mu\,(1+O((\log n)^{-1/4}))$.
*Proof.* Level-1 inequality: $W^1[F]\le2\alpha^2\ln(1/\alpha)$ for $F:\{\pm1\}^r\to\{0,1\}$ with mean $\alpha\le\frac12$ (O'Donnell, *Analysis of
Boolean Functions*, Level-1 Inequality, Ch. 5, sharp form Exercise 9.18). Apply it to $f_1$, with $\alpha=2\mu$; if $2\mu>\frac12$ use $I'\le\frac12\sqrt n$. Lemma 2.4(b) then gives
$I'(f)=\frac12I(f_1)\le\sqrt{n-1}\,(W^1[f_1])^{1/2}\le3\mu\sqrt{n\log(e/\mu)}$. Hence
$\sqrt{I'}n^{-2/7}\log n\le\sqrt3\,\mu^{1/2}(\log(e/\mu))^{1/4}n^{-1/28}\log n$. Divide all error terms of Theorem A by $\mu$. $\square$

**Corollary A3 (counting primes) -- CONDITIONAL.** For monotone $f$ vanishing on evens,
$\#\{p<2^n:f(p)=1\}=\frac{2^{n+1}\mu}{n\log2}+O\big(\frac{2^n}n(n^{-1/28}\log n)\big)$; this is $\sim\frac{2^{n+1}\mu}{n\log2}$ under the hypothesis of A2.
Proper prime powers contribute $O(n2^{n/2})$. Then use $0\le\sum_{p<N}f(p)\log\frac Np\le\int_1^N\pi(u)\frac{du}u\ll\frac N{\log N}$ (Chebyshev).

---------------------------------------------------------------------------------------------------------------

## 7. Extensions (task item 4)

### 7.1 Unate functions

**Theorem U -- CONDITIONAL on Prop. 2.** Let $A\subseteq\{1,\dots,n-1\}$. Let $f:\{0,1\}^n\to\{0,1\}$ vanish on even integers, be
non-increasing in each digit $j\in A$, and be non-decreasing in each digit $j\in\{1,\dots,n-1\}\setminus A$ (on the odd subcube). Then the bound of
Theorem A holds for $f$ (with $I'(f)$, and another absolute constant).

*Proof.* $M(u):=f(u\oplus 1_A)$ is monotone and vanishes on evens ($0\notin A$). Also $\mu(M)=\mu(f)$ and $I'(M)=I'(f)$, so
$I'(f)\le\frac12\sqrt{n-1}$. Further $\langle\Lambda_{\rm odd},f\rangle=\langle g_A,M\rangle$ with $g_A:=\Lambda_{\rm odd}\circ\oplus1_A$. Now $g_A$ satisfies (H) with
the same $L,a,\delta$, because $\hat g_A(S)=(-1)^{|S\cap A|}\hat\Lambda_{\rm odd}(S)$. Its pair bound is
$P_D(g_A)\le Q(g_A)=Q(\Lambda_{\rm odd})\le4C_Pn^2$ (flip $z\mapsto z\oplus1_A$; Lemma 5.2, which needs the $2^j+2^k$ bound $P_+$). Theorem 3(c) applies;
$g_A$'s reflection is $g_{\{1..n-1\}\setminus A}$, and Lemma 4.2 covers it in any case. $\square$
(Unate functions can have $n-1$ alternations along a chain: take $f_1=[\sum_{j\in B}x_j-\sum_{j\in A}x_j\ge1]$ with $A,B$ halving the free digits,
along a chain adding digits of $B$ and $A$ alternately. So Theorem U is not covered by Theorem K.)

### 7.2 Functions with few alternations

For $F$ on a cube, $\mathrm{alt}(F)$ is the maximum, over chains $y^{(0)}<\dots<y^{(r)}$, of $\#\{i:F(y^{(i-1)})\ne F(y^{(i)})\}$.

**Lemma 7.2 (Markov-type decomposition) -- PROVED.** If $\mathrm{alt}(F)\le k$ and $F(0)=0$, there are monotone Boolean
$M_1\ge M_2\ge\dots\ge M_k$ with $F=\sum_{i=1}^k(-1)^{i+1}M_i$. If $F(0)=1$, then $F=1-\sum_{i=1}^k(-1)^{i+1}M_i$, the $M_i$ coming from $1-F$.
*Proof.* Let $\alpha(y)$ be the maximal number of value changes of $F$ along chains from $0$ to $y$. Then $\alpha\le k$. It is monotone,
since any chain to $y$ extends to $y'\ge y$. And $\alpha(y)\equiv F(y)-F(0)\pmod2$. Put $M_i=[\alpha\ge i]$. For nested 0/1 values,
$\sum_i(-1)^{i+1}M_i=\alpha\bmod2$. $\square$

**Theorem K -- CONDITIONAL on Prop. 2.** Let $f$ vanish on even integers and suppose $f_1(x')=f(1,x')$ has $\mathrm{alt}(f_1)\le k$. Then
$$\Big|\sum_{0<x<2^n}\Lambda f-2^{n+1}\mu\Big|\le\sum_{i=0}^k\mathrm{Err}(M_i)\le C(k+1)\,2^n\,n^{-1/28}\log n .$$
Here $f=\sum_i\epsilon_i\,x_0M_i(x')$ ($\epsilon_i=\pm1$, $M_0\in\{0,1\}$ constant) is the decomposition of Lemma 7.2 lifted to the
odd subcube. Each $x_0M_i$ is in $\mathcal M_{\rm odd}$, and $\mathrm{Err}(M)=C2^n(\mu(M)\sqrt{\log n/n}+\sqrt{I'(M)}n^{-2/7}\log n+\frac1n)$ is the bound of Theorem A.
*Proof.* Linearity of $f\mapsto\sum\Lambda f-2^{n+1}\mu(f)$ and Theorem A for each piece ($I'\le\frac12\sqrt n$, $\mu\le\frac12$). $\square$
Combination: if $f_1\circ\oplus1_A$ has $\le k$ alternations for some $A$, the same bound holds (pieces are unate, Theorem U).

### 7.3 Circuits with few negations

**Lemma 7.3 (easy direction of Markov's theorem) -- PROVED.** (i) If $F$ is computed by a circuit (AND/OR gates of any fan-in and fan-out,
constants, any size and depth) with at most $t$ NOT gates, then $\mathrm{alt}(F)\le2^{t+1}-1$. (ii) For a formula (fan-out 1) with at most $t$ NOT
gates, $\mathrm{alt}(F)\le2t+1$.
*Proof.* (i) Induction on $t$. A circuit with $t=0$ computes a monotone function, which changes at most once along a chain. For $t\ge1$, pick a NOT
gate with no NOT gate below it; its input $u$ is monotone. Along a fixed chain, $u=0$ on an initial segment and $u=1$ on the final segment. On each
segment the gate is constant, so $F$ agrees there with a circuit with $t-1$ NOT gates. Hence the number of changes is at most
$2(2^t-1)+1$. (ii) Let $d(F)$ be the maximal number of $1\to0$ drops along a chain. Then $d(G\wedge H),d(G\vee H)\le d(G)+d(H)$ chainwise
(a drop of $G\wedge H$ needs a drop of $G$ or $H$), $d(\neg G)\le d(G)+1$, and NOT counts add in a formula. So $d(F)\le t$, and
$\mathrm{alt}\le2d+1$. $\square$ (Consistent with Markov, J. ACM 5 (1958) 331-334: minimal number of NOT gates $=\lceil\log_2(d(f)+1)\rceil$;
formula version: arXiv:0811.0699.)

**Corollary C -- CONDITIONAL on Prop. 2.** If $f:\{0,1\}^n\to\{0,1\}$ is computed by a circuit with at most $t$ NOT gates, then
$$\sum_{0<x<2^n}\Lambda(x)f(x)=2\,\#\{x<2^n\ \text{odd}:f(x)=1\}+O\big(2^{t}\,2^n\,n^{-1/28}\log n\big),$$
with an absolute implied constant. For a formula with at most $t$ NOT gates, the error is $O((t+1)2^nn^{-1/28}\log n)$. So the asymptotic holds uniformly
for circuits with $t\le\frac1{28}\log_2n-2\log_2\log n$ NOT gates and for formulas with $t=o(n^{1/28}/\log n)$ NOT gates.
*Proof.* $f_1$ is computed with $x_0:=1$, which uses no more NOT gates. Apply Lemma 7.3 and Theorem K with $k=2^{t+1}-1$ (resp. $2t+1$), and 5.1 for even $x$. $\square$

**Optimality of the order $\Theta(\log n)$ -- PROVED (unconditional).** By Markov's theorem (upper-bound direction) every Boolean function of $n$ bits is
computable with $\lceil\log_2(n+1)\rceil$ NOT gates. Take $f=1_{\rm odd}\cdot1_{\rm composite}$. Then $2\#\{x\ \text{odd}:f=1\}=2^n(1-O(1/n))$, while
$\sum\Lambda f\le\sum_{p^a<2^n,a\ge2}\log p=O(n2^{n/2})$. So no statement of the form of Corollary C holds for $t\ge\lceil\log_2(n+1)\rceil$. The admissible number of
negations is $\Theta(\log n)$ in order of magnitude, and Corollary C reaches $(\frac1{28}-o(1))\log_2n$.

---------------------------------------------------------------------------------------------------------------

## 8. Corrections to the arXiv text (1211.6760v1) used or found along the way

1. (3.8): "$\big(\frac n2-|S|\big)=\tilde\Lambda(S)$" should read "$\big(\frac n2-|S|\big)\hat\Lambda(S)$". The rest of the formula is correct (Lemma 2.1).
2. (3.9): $\mathbb E[\tilde\Lambda]=\frac{n+1}2+o(1)$, not $\frac{n-1}2$. Harmless for the arXiv lower bound; the main term of (3.18) becomes
   exactly $(n-1)\mathbb E[f]$ (Theorem 1).
3. Formula for $S=\{j\}$: "$\frac12\hat{\tilde\Lambda}(\phi)$" should be "$\frac12\hat\Lambda(\phi)$".
4. (3.4) per pair: see F1. Replace it by the averaged Lemma 5.2.
5. (3.2) $\to$ (3.19): the factor 2 is lost by $|x|\le n$. Use $|x|-1\le\frac{n-1}2+t$ off a Hoeffding-small set, plus $\Lambda\le n\log2$ (Theorem 2).
6. Section 2: "In order to deduce Proposition 1 from Lemma 1" should be Proposition 2.
7. Hypothesis $\mathbb E[f]>c$ is unnecessary; the "tail" input (Bshouty-Tamon) can be replaced by the elementary Lemma 2.4.

---------------------------------------------------------------------------------------------------------------

## 9. What is missing (isolated precisely)

- **M1 (the only gap in Theorem A, U, K, C): a complete proof of Prop. 2**, or of the weaker statement in Theorem W:
  $\sum_{1\le|S|\le m+1,S\ne\{0\}}|\hat\Lambda(S)|^2\to0$ for some $m(n)$ with $m/\sqrt n\to\infty$. The arXiv proof of Prop. 2 is a sketch: it
  relies on Lemma 1 (summarizing [B2] Sections 1-3), and on the bound (2.28), obtained by "some adjustments of this rather tedious argument" from [B1] Sections 4-5.
  I did not attempt it. Candidate complete sources (not checked): Bourgain, "Prescribing the binary digits of primes" (Israel J. Math. 194, 2013) and
  "... II" (Israel J. Math. 206, 2015).
- **M2 (possible unconditional special case; CONJECTURE, not checked).** For $f$ with $I'(f)\le K(n)$, Theorem 3 needs (H1) only at level
  $m\gg K$. A prescribed-digits theorem with error $e^{-cn/r}$ for $r$ prescribed digits, uniform over digit positions, would give
  $\sum_{1\le|S|\le m}|\hat\Lambda(S)|^2\le\binom n{\le m}e^{-2cn/m}\to0$ for $m\le c'\sqrt{n/\log n}$. That would give Theorem A unconditionally for
  $I'(f)=o(\sqrt{n/\log n})$. The precise error terms in the prescribed-digits papers must be checked before any claim.
- Lemma S is a textbook theorem (cited, not reproved); Lemma 5.1 is proved here.

---------------------------------------------------------------------------------------------------------------

## 10. Numerics (NUMERICAL; evidence only). Script: code/alt/alt_checks.py

- **Exact checks** (integer and rational arithmetic, random integer $g\ge0$ on odd integers, random monotone $f$, $n=5..10$, 36 trials, E5-E6 only for $n\le8$;
  out_E.txt, "ALL PASSED"). They cover: E1 Lemma 2.1; E2 Lemma 2.2; E3 reflection signs; E4 $|\varphi(x)|=n+1-|x|$; E5
  $P,P_D,Q$ invariance, $P_D\le P$, $P_D\le Q\le2P+2P_+$; E6 Lemma 2.5 (equality); E7 Lemma 2.3; E8 Lemma 2.4 (tail and level-1
  identities); E9 the four table entries of Step 1 and the decomposition of Step 2; E10-E11 Lemma 4.3. A deliberately wrong sign in E1 fails at 255 of 256 sets,
  and Bourgain's value $\frac{n-1}2$ in (3.9) fails while $\frac{n+1}2$ passes.
- **$\Lambda$ data** ($n\le24$, out_L_24.txt). $a=0.99996$ at $n=24$. Pair sums bounded-looking ($P/n^2\approx1.89$, $Q/n^2\approx2.00$ at $n=24$, slowly
  increasing like $c-d/n$). Low-level Walsh weights small and decreasing: $W_1'=3.6\cdot10^{-6}$, $W_2=9.2\cdot10^{-5}$, $W_3=1.0\cdot10^{-3}$ at
  $n=24$, against total $L^2$ mass $15.6$.
- **Monotone families at $n=22$:** digit-sum thresholds, intervals, tribes, weighted thresholds, up-closures of random points, and up-closures of
  small-weight primes or composites (an attempt to be adversarial). All give $\langle\Lambda,f\rangle/(2a\mu)\in[0.978,1.007]$ (out_L_24.txt, part L2).
- **Term sizes at $n=20$** (out_C_20.txt). $\langle Dg,f\rangle-[(n-1)a\mu-\frac a2I']$ is $\le0.085$, against main terms $\approx3$-$6$. The
  Cauchy-Schwarz bound for the high levels ($\approx3.6$-$5.6$) is very lossy compared with the actual value ($\le0.08$). At $n=20$ the Hoeffding window
  $t=7.5$ is comparable to $(n-1)/2$; the asymptotics are far from visible at this size, as expected for $n^{-1/28}$.

---------------------------------------------------------------------------------------------------------------

## 11. Critical steps for an auditor (where an error would hide)

1. **Step 1 table and Step 2 algebra.** Signs from $\varepsilon_0=-1$ on odd $x$; the main term is $(n-1)a\mu$, the $j\ge1$ coefficient is
   $a\sum_j\hat f(\{j\})=-\frac a2I'(f)$, and $r_j-r_j'=(n-3)\hat g(\{j\})-\sum_k\hat g(\{j,k\})$. (Exact check E9.)
2. **Lemma 2.3 with $|x|-1$** (the $j=0$ term vanishes because $f$ vanishes on evens) and **Hoeffding on the $n-1$ free digits**. This is the only
   place the factor 2 is created; it uses the sup bound $L$.
3. **Step 3 bookkeeping.** For non-main $S$, all sets $S\setminus\{j\},S\cup\{j\}$ avoid $\{\emptyset,\{0\}\}$ and lie in levels $1..m+1$, so (H1) applies with
   level range $m+1$. This is why $m+1<n^{4/7}(\log n)^{-2}$ is required, not merely $m<\dots$.
4. **Step 4.** The tail bound for odd-supported $f$ is $I'(f)/(4m)$ (Lemma 2.4(c)). $\|Dg\|_2^2=$ diagonal $+P_D$ (bijection in Lemma 2.5).
5. **Reflection.** $2^n-y$ complements digits $1..n-1$ (no carry); $g'(z)=g(2^n-z)$ on all of $\mathbb Z$; $P_D(g')=P_D(g)$ with the roles of $j,k$ swapped;
   $h$ monotone on the full cube; $\langle g',h\rangle=a-\langle g,f\rangle$ exactly (no PNT needed until the end).
6. **Pair bound.** Uniformity of Lemma S in $h$ (read the H-R statement; I used a secondary quotation). Squarefree expansion of $F_c$;
   $r\mid 2^d-1\iff\ell(r)\mid d$; Abel summation in Lemma 5.1; $2^d+1\mid2^{2d}-1$ for $P_+$.
7. **Prop. 2 interface.** It is stated for $\Lambda$ on $\{1..N-1\}$, including $\Lambda(2^k)=\log2$ at even points; remove them by Parseval (5.1). Its sum
   excludes exactly $\emptyset,\{0\}$, which matches (H1).
8. **Extensions.** In Theorem U the flip $\oplus1_A$ is not arithmetic, so $P$ is not preserved; $Q$ is preserved, and that needs $P_+$. In Lemma 7.2,
   parity: $\alpha\equiv F-F(0)$. In Lemma 7.3, the inductive step uses a NOT gate with no NOT gate below it.

Disclosure: prepared with Grok Bot and Cursor agents.
