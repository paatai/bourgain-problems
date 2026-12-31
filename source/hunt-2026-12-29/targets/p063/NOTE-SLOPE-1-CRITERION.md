*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two other AI agents audited this text in a hostile way and independently of each other: `AUDIT-SLOPE-1-CRITERION-A.md` (valid with minor fixes) and `AUDIT-SLOPE-1-CRITERION-B.md` (valid with minor fixes). Their corrections are carried out. No statement was changed, and in the proof of Theorem A only two slips of a few words, in Section 2.1 and at the beginning of the proof of Proposition 3. The proof of Corollary B now uses `NOTE-VARYING-SLOPE.md` in place of two facts from Wang's preprint. The remark at the end of Section 1.2, that at the slope 1 one set $`S`$ encodes two independent sets, is new. The comparison with Wang's Theorem 1.2, the credits, some citations, and sentences in Sections 1, 3 and 4 that said too much were corrected. A second proof of parts (a) and (b) of Theorem A, by an AI agent that was given only the statement, is `INDEPENDENT-PROOF-SLOPE-1-CRITERION.md`, with the audit `AUDIT-INDEPENDENT-PROOF-SLOPE-1-CRITERION.md`. The text is not refereed, and no human has checked it. The line numbers in the audits refer to the text without this heading (two lines less). sha256 of the audited version: 29ad19fd4a3093dacc7113066fdc766011232d3b52adb799be793136d574adfd.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# P063, slope 1: an exact geometric criterion for (K), for every smooth map

*30 December 2026. This text continues `NOTE.md` ("v1"), `NOTE-SLOPE-0.md` ("S0") and `NOTE-SLOPE-1.md` ("S1"). "1K" is `NOTE-SLOPE-1-EXCEPTIONAL-SET.md`, an earlier text of the same author on the exceptional set $`E_s`$ of S1. Theorem A and its proof are self-contained. v1, S0, S1 and 1K are used only for the remark on weights in 1.1, for Corollary B and the comments after it, and in Sections 3 and 4.*

## 1. Results

### 1.1 Setting

$`e(t)=e^{2\pi it}`$, $`\hat F(\xi)=\int F(x)e(-\xi x)dx`$, $`\|\cdot\|`$ is the norm of $`L^2(ℝ)`$, $`|A|`$ is the Lebesgue measure of $`A`$, $`\langle F,G\rangle=\int F\overline G`$. Let $`\alpha\in C^1(ℝ)`$ be real, $`\beta(y)=\alpha(y)-y`$, and let $`E\subsetℝ`$ be bounded and measurable with
```math
\inf_{y\in E}|\alpha'(y)|>0 .\qquad(1.1)
```
The case of interest is $`\alpha'=1`$ on $`E`$. Let
```math
T_E(f,g)(x)=\int_Ef(x+\alpha(y))\,g(x+y)\,dy=\int_Ef(x+y+\beta(y))\,g(x+y)\,dy .
```
**(K)$`_E`$** means: $`\{T_E(f,g)|_{[0,1]}:\|f\|,\|g\|\le1\}`$ is relatively compact in $`L^2[0,1]`$. If $`\tau\in C_c^\infty(ℝ)`$ and $`E\subset\{\tau\ne0\}`$, then (K)$`_E`$ is the property (K) of the weight $`\tau1_E`$, because (K) of a weight depends only on the set where the weight is $`\ne0`$ (1K, Lemma 1(iii); it also follows from (W0) of v1).

### 1.2 The criterion

For a Borel set $`S\subsetℝ`$ with $`|S|<\infty`$ and $`z,s\inℝ`$ let
```math
m_S(z,s)=\bigl|\{y\in E:\ y-z+s\in E,\ \ \beta(y)+z\in S,\ \ \beta(y-z+s)\in S\}\bigr| .\qquad(1.2)
```
So $`z`$ is added to the *value* of $`\beta`$ in the first condition and subtracted from the *argument* of $`\beta`$ in the second one, and $`s`$ is a small perturbation of the argument. With $`w=y-z`$, $`m_S(z,0)`$ is the measure of the set of all $`w`$ such that $`w,w+z\in E`$ and the translate $`w+S`$ contains both points $`\alpha(w)`$ and $`\alpha(w+z)`$. Note that $`m_S(z,s)\le|\{y\in E:\beta(y)+z\in S\}|`$ and that the integral of the right side over $`z\inℝ`$ is $`|E||S|`$; so $`m_S(z,s)\ge c`$ is possible only on a set of $`z`$ of measure $`\le c^{-1}|E||S|`$.

> **(G)$`_E`$** For every $`c>0`$ there is $`\delta>0`$ such that for all Borel sets $`S\subsetℝ`$ with $`|S|<\infty`$ and all $`|s|\le\delta`$
> ```math
> \bigl|\{z\inℝ:\ |m_S(z,s)-m_S(z,0)|>c\}\bigr|\le c\,|S| .\qquad(1.3)
> ```

For a fixed $`S`$ the function $`s\mapsto m_S(z,s)`$ is continuous, uniformly in $`z`$. The content of (G)$`_E`$ is the uniformity in $`S`$.

**Theorem A.** Let $`\alpha\in C^1(ℝ)`$ and let $`E`$ be bounded and measurable with (1.1).

(a) (K)$`_E`$ holds if and only if (G)$`_E`$ holds.

(b) In (G)$`_E`$ it suffices to consider finite unions $`S`$ of intervals with rational end points in $`[-R,R]`$, $`R=1+\sup_E|\beta|+\mathrm{diam}\,E`$.

(c) (Quantitative form.) For $`0<\delta\le1`$ and $`N\ge1`$ let
```math
\gamma(\delta)=\sup_{|s|\le\delta}\ \sup_{S}\ \Bigl(\frac1{|S|}\int_{ℝ}\bigl(m_S(z,s)-m_S(z,0)\bigr)^2dz\Bigr)^{1/2},\qquad(1.4)
```
where $`S`$ runs through the Borel sets with $`0<|S|<\infty`$, and let $`\mathrm{tail}(N)`$ be the supremum of $`|\int T_E(f,g)h|`$ over all $`f,g,h`$ in the unit ball of $`L^2(ℝ)`$ with $`\hat h=0`$ on $`(-N,N)`$. Then (K)$`_E\iff\mathrm{tail}(N)\to0\iff\gamma(\delta)\to0\iff`$ (G)$`_E`$, and
```math
\gamma(\delta)\le C\bigl(\delta^{1/2}+\mathrm{tail}(\delta^{-1/2})\bigr),\qquad\mathrm{tail}(N)\le C\bigl(N^{-1/2}+\gamma(N^{-1/2})\bigr)^{1/9},\qquad(1.5)
```
where $`C`$ depends only on $`|E|`$ and on the constant $`C_E`$ of Lemma 1.

So (K) is a property of the measures of explicit sets; (G)$`_E`$ contains no characters, no $`L^2`$ functions and no operator, and by (b) only countably many sets $`S`$ occur in it. In terms of the operator: to decide (K)$`_E`$ it is enough to test $`T_E(f,g)`$ with $`f=|S|^{-1/2}1_S`$, with all $`g`$, and with the output functions $`h(x)=1_{E(S)}(-x)-1_{E(S)}(s-x)`$, the difference of two close translates of the indicator function of (the reflection of) $`E(S)=\{y\in E:\beta(y)\in S\}`$, a union of level sets of $`\beta`$. At the slope 1 one set $`S`$ encodes two independent sets. Let $`\alpha'=1`$ on $`E`$. Then $`\beta'=0`$ on $`\overline E`$, so $`Z=\beta(\overline E)`$ is a compact null set. For Borel sets $`S_1,S_2`$ with $`|S_1|<\infty`$ put $`S=(S_1\setminus Z)\cup(S_2\cap Z)`$. Then $`|S|=|S_1|`$, $`E(S)=E(S_2)`$, and for almost every $`z`$ and all $`s`$ we have $`m_S(z,s)=|\{y\in E:\ \beta(y)+z\in S_1,\ y-z+s\in E(S_2)\}|`$.

### 1.3 A geometric criterion for all smooth maps

For $`\alpha\in C^\infty(ℝ)`$, $`\tau\in C_c^\infty(ℝ)`$ let $`U=\{\tau\ne0\}`$, $`E_a=\{y\in U:\alpha'(y)=a\}`$, $`𝒜=\{a:|E_a|>0\}`$, and

* (X): for no real $`c,A,B`$ with $`cAB\ne0`$ the relation $`e^{c\alpha(y)}=Ae^{cy}+B`$ holds on a subset of $`U`$ of positive measure (this is (1.3) of v1);
* $`(*)_a`$: $`\ \sup_{\lambda\inℝ}\bigl|\int_{E_a}\tau(y)\,e(\lambda(\alpha(y)-y)+my)\,dy\bigr|\to0`$ as $`|m|\to\infty`$.

**Corollary B.** $`\tau`$ has (K) if and only if (X) holds, $`(*)_a`$ holds for every $`a\in𝒜\setminus\{1\}`$, and, in case $`1\in𝒜`$, (G)$`_{E_1}`$ holds.

*Proof.* The set $`P=U\setminus\bigcup_{a\in𝒜}E_a`$ and the sets $`E_a`$, $`a\in𝒜`$, form a countable partition of $`U`$. So $`\tau`$ has (K) if and only if $`\tau1_P`$ and all $`\tau1_{E_a}`$ have (K) (1K, Lemma 1(iii), (iv); see also (W0) in v1). The set $`\{y\in P:\alpha'(y)=a\}`$ is empty for $`a\in𝒜`$ and null for all other $`a`$. So `NOTE-VARYING-SLOPE.md`, Theorem 1, applies to $`w=\tau1_P`$, and $`\tau1_P`$ has (K) if (X) holds. Conversely, (K) for $`\tau`$ implies (X) by Section 2 of that note. For $`a\in𝒜\setminus\{0,1\}`$, $`\tau1_{E_a}`$ has (K) if and only if $`(*)_a`$ holds, by v1, Theorem A and Lemma 1.2 (whose proof uses only (K) for $`\tau1_{E_a}`$). For $`a=0`$ use S0, Corollary C.1, and for $`a=1`$ Theorem A. (v1, Corollary 1.4, gives the same with the facts (W1), (W2) of Wang's unrefereed preprint in place of `NOTE-VARYING-SLOPE.md`. See also `AUDIT-SLOPE-1.md`, Section 4.3, with Theorem A in place of item (h) there.) $`\square`$

By Theorem A and S1, Theorem E(iii) (or the proof of v1, Lemma 1.2, for the weight $`\tau1_{E_1}`$), $`(*)_1`$ is a consequence of (G)$`_{E_1}`$. By S1, Theorem E(iii), and Theorem A for $`E_s`$, one can replace "(G)$`_{E_1}`$" by "$`(*)_1`$ and (G)$`_{E_s}`$", where $`E_s\subset E_1`$ is the exceptional set of S1. By v1, Theorem B, (G)$`_{E_1}`$ cannot be replaced by $`(*)_1`$.

## 2. Proof of Theorem A

### 2.1 Preliminaries

**Lemma 1.** There is $`C_E<\infty`$ with $`\int_EF(x+\alpha(y))\,dy\le C_E\int F`$ for all Borel functions $`F\ge0`$ and all $`x\inℝ`$.

*Proof.* Let $`2\kappa=\inf_E|\alpha'|`$. The closure of $`E`$ is compact and $`|\alpha'|\ge2\kappa`$ on it, so there is $`\delta>0`$ such that $`|\alpha'|\ge\kappa`$ at all points of distance $`\le\delta`$ from $`E`$. Cover $`E`$ by finitely many disjoint intervals $`J`$ of length $`\le\delta`$ which meet $`E`$. On each $`J`$ the function $`\alpha`$ is strictly monotone, and $`\int_{E\cap J}F(x+\alpha(y))dy\le\kappa^{-1}\int_JF(x+\alpha(y))|\alpha'(y)|dy\le\kappa^{-1}\int F`$. $`\square`$

We always take Borel representatives of functions in $`L^2(ℝ)`$. By Lemma 1 $`T_E(f,g)(x)`$ is then defined for all $`x`$ and does not depend on the representatives. For $`f,g,h\in L^2(ℝ)`$ let
```math
\Lambda(f,g,h)=\int T_E(f,g)\,h\,dx=\int_{ℝ}\int_Ef(z+\beta(y))\,g(z)\,h(z-y)\,dy\,dz\qquad(z=x+y).\qquad(2.1)
```
Cauchy–Schwarz with the factors $`f(z+\beta(y))`$ and $`g(z)h(z-y)`$ on $`E\timesℝ`$ gives the first of the following bounds, duality the second one. Cauchy–Schwarz in $`y`$ for fixed $`x`$ and Lemma 1 give the third one:
```math
|\Lambda(f,g,h)|\le|E|^{1/2}\|f\|\|g\|\|h\|,\qquad\|T_E(f,g)\|\le|E|^{1/2}\|f\|\|g\|,\qquad\sup_x|T_E(f,g)(x)|\le C_E^{1/2}\|f\|\|g\| .\qquad(2.2)
```
(1.1) is used only through Lemma 1: here, and for the definition of $`T_E(f,g)(x)`$ for all $`x`$.

**Lemma 2.** (K)$`_E`$ holds if and only if $`\mathrm{tail}(N)\to0`$ as $`N\to\infty`$.

*Proof.* (This is 1K, Lemma 1(i).) Let $`P_N`$ be the orthogonal projection of $`L^2(ℝ)`$ onto the functions with frequencies in $`[-N,N]`$. Then $`\|T_E(f,g)-P_NT_E(f,g)\|\le\mathrm{tail}(N)`$ if $`\|f\|,\|g\|\le1`$, and $`F\mapsto1_{[0,1]}P_NF`$ is a Hilbert–Schmidt operator. So, if $`\mathrm{tail}(N)\to0`$, the set in (K)$`_E`$ is totally bounded.
Conversely let (K)$`_E`$ hold and let $`𝒦`$ be the closure of $`\{1_{[0,1)}T_E(f,g):\|f\|,\|g\|\le1\}`$, a compact set. Let $`A\ge1`$ be an integer with $`|y|,|\alpha(y)|\le A`$ on $`E`$. $`T_E`$ commutes with simultaneous translations of $`f`$ and $`g`$, and on $`[j,j+1)`$, $`j\inℤ`$, $`T_E(f,g)`$ depends only on the restrictions of $`f`$ and $`g`$ to $`[j-A,j+A+1)`$. If $`a_j`$, $`b_j`$ are the norms of these restrictions, then $`1_{[j,j+1)}T_E(f,g)=a_jb_ju_j(\cdot-j)`$ with $`u_j\in𝒦`$, and $`\sum_ja_jb_j\le2A+1`$ if $`\|f\|,\|g\|\le1`$. So $`\mathrm{tail}(N)\le(2A+1)\sup_{u\in𝒦}\|u-P_Nu\|\to0`$. $`\square`$

### 2.2 The first inequality in (1.5)

We prove a little more. Let $`F_1,F_2:ℝ\toℂ`$ be Borel functions with $`|F_1|,|F_2|\le1`$ and $`|\{F_1\ne0\}|<\infty`$. Put $`u=1_E\,(F_2\circ\beta)`$ and
```math
m(z,s;F_1,F_2)=\int_EF_1(\beta(y)+z)\,\overline{u(y-z+s)}\,dy .
```
So $`m_S(z,s)=m(z,s;1_S,1_S)`$. For $`g\in L^2(ℝ)`$ we have by (2.1)
```math
\int g(z)\bigl(m(z,0;F_1,F_2)-m(z,s;F_1,F_2)\bigr)dz=\Lambda(F_1,g,h),\qquad h(x)=\overline{u(-x)-u(s-x)} .
```
Here $`|\hat h(\xi)|=|1-e(s\xi)||\hat u(\xi)|`$ and $`\|u\|\le|E|^{1/2}`$. Let $`0<\delta\le1`$ and $`|s|\le\delta`$. The part of $`h`$ with frequencies $`|\xi|<\delta^{-1/2}`$ has norm $`\le2\pi\delta^{1/2}|E|^{1/2}`$, the remaining part has norm $`\le2|E|^{1/2}`$. By (2.2), the definition of $`\mathrm{tail}`$ and duality
```math
\|m(\cdot,0;F_1,F_2)-m(\cdot,s;F_1,F_2)\|\le|\{F_1\ne0\}|^{1/2}\bigl(2\pi|E|\delta^{1/2}+2|E|^{1/2}\,\mathrm{tail}(\delta^{-1/2})\bigr)\qquad(|s|\le\delta).\qquad(2.3)
```
With $`F_1=F_2=1_S`$ this is the first inequality in (1.5).

### 2.3 The main step

Let $`K_N(x)=\frac1N\bigl(\frac{\sin\pi Nx}{\pi x}\bigr)^2`$, $`N\ge1`$. This is the Fejér kernel: $`K_N\ge0`$ is even, $`\int K_N=1`$, $`\hat K_N(\xi)=(1-|\xi|/N)_+`$. Let $`Q_Nu=u-K_N*u`$. $`Q_N`$ is the Fourier multiplier $`\min(|\xi|/N,1)`$. So $`Q_N`$ is a self-adjoint operator on $`L^2(ℝ)`$, $`0\le Q_N\le1`$, it commutes with translations and with the reflections $`x\mapsto z-x`$, and $`\sup|Q_Nu|\le2\sup|u|`$. For a Borel set $`S`$ with $`|S|<\infty`$ let $`E(S)=\{y\in E:\beta(y)\in S\}`$ and
```math
D_N(z;S)=\int K_N(s)\bigl(m_S(z,0)-m_S(z,s)\bigr)ds=\int_E1_S(\beta(y)+z)\,\bigl(Q_N1_{E(S)}\bigr)(y-z)\,dy .\qquad(2.4)
```

**Proposition 3.** There is $`c>0`$, depending only on $`|E|`$ and $`C_E`$, such that for every $`N\ge1`$ with $`\lambda:=\mathrm{tail}(N)>0`$ there is a Borel set $`S\subsetℝ`$ with
```math
0<|S|<\infty,\qquad\|D_N(\cdot;S)\|\ge c\,\lambda^9\,|S|^{1/2} .
```

*Proof.* $`N`$ is fixed. $`m\ge0`$ is an integer and $`M,c_0,c_1,c_2`$ are positive numbers; they depend only on $`\lambda`$, $`|E|`$, $`C_E`$, not on $`N`$ and not on the functions. By (2.2) $`\lambda\le|E|^{1/2}`$.

*Step 1 (a pair with a large output).* There are $`f,g`$ with $`\|f\|,\|g\|\le1`$ such that the part of $`T:=T_E(f,g)`$ with frequencies $`|\xi|\ge N`$ has norm $`\ge\lambda/2`$. Let $`H=Q_NT`$. The multiplier of $`Q_N`$ is $`1`$ for $`|\xi|\ge N`$. So by (2.2)
```math
\langle T,H\rangle\ge\tfrac14\lambda^2,\qquad\|H\|\le|E|^{1/2},\qquad\sup|H|\le2C_E^{1/2} .\qquad(2.5)
```

*Step 2 (comparable level sets).* For $`i\inℤ`$ let $`f_i=f1_{\{2^i\le|f|<2^{i+1}\}}`$, $`g_i=g1_{\{2^i\le|g|<2^{i+1}\}}`$. Then $`\langle T,H\rangle=\sum_{i,j}\Lambda(f_j,g_i,\overline H)`$. The series converges absolutely, since $`\int\int_E|f(z+\beta(y))g(z)|dy\,dz\le|E|`$ and $`H`$ is bounded.

(a) *Pairs with $`|i-j|>m`$.* If $`j>i+m`$ and $`f_j(z+\beta(y))g_i(z)\ne0`$, then $`|g(z)|<2^{i+1}\le2^{j-m}\le2^{-m}|f(z+\beta(y))|`$. If $`i>j+m`$ and $`f_j(z+\beta(y))g_i(z)\ne0`$, then $`|f(z+\beta(y))|\le2^{-m}|g(z)|`$. So the sum of $`|\Lambda(f_j,g_i,\overline H)|`$ over all pairs with $`|i-j|>m`$ is at most
```math
2C_E^{1/2}2^{-m}\int\int_E\bigl(|f(z+\beta(y))|^2+|g(z)|^2\bigr)dy\,dz\le4C_E^{1/2}|E|\,2^{-m} .
```
(b) *Pairs with $`|i-j|\le m`$ and $`\|g_i\|>M\|f_j\|`$.* Here $`|\Lambda(f_j,g_i,\overline H)|\le|E|\|f_j\|\|g_i\|\le|E|M^{-1}\|g_i\|^2`$ by (2.2) and (2.5). So the sum over these pairs is at most $`(2m+1)|E|M^{-1}`$.

Let $`m\ge0`$ be the least integer with $`4C_E^{1/2}|E|2^{-m}\le\lambda^2/16`$ and let $`M=16(2m+1)|E|\lambda^{-2}`$. Then the sum over the remaining pairs is at least $`\lambda^2/8`$. Since $`\sum_{|i-j|\le m}\|f_j\|\|g_i\|\le2m+1`$, there is a remaining pair with
```math
|i-j|\le m,\qquad0<\|g_i\|\le M\|f_j\|,\qquad|\Lambda(f_j,g_i,\overline H)|\ge c_0\|f_j\|\|g_i\|,\qquad c_0=\frac{\lambda^2}{8(2m+1)} .\qquad(2.6)
```

*Step 3 ($`f`$ becomes an indicator function).* Write $`f_j=|f_j|e(\psi)`$ with a Borel function $`\psi`$. For $`\theta,\rho\in(0,1)`$ let
```math
S_{\theta,\rho}=\bigl\{t:\ |f_j(t)|>2^{j+1}\rho,\ \psi(t)-\theta\in[0,\tfrac12]+ℤ\bigr\}\subset\{f_j\ne0\} .
```
Since $`\int_0^1e(\theta)1[\psi-\theta\in[0,\frac12]+ℤ]\,d\theta=e(\psi)\int_0^{1/2}e(-v)dv=\frac{e(\psi)}{\pi i}`$ and $`|f_j|<2^{j+1}`$, we have at every point
```math
f_j=2^{j+1}\,\pi i\int_0^1\int_0^1e(\theta)\,1_{S_{\theta,\rho}}\,d\rho\,d\theta .
```
We insert this into $`\Lambda(f_j,g_i,\overline H)`$; Fubini's theorem applies, because $`\overline H`$ is bounded and $`g_i`$ is integrable. So by (2.6) there is a Borel set $`S_*=S_{\theta,\rho}`$ with $`|\Lambda(1_{S_*},g_i,\overline H)|\ge(2\pi)^{-1}2^{-j}c_0\|f_j\|\|g_i\|`$. Put
```math
g_*=g_i/\|g_i\|,\qquad b=2^{-j}\|f_j\|>0,\qquad T_*=T_E(1_{S_*},g_*).
```
On $`\{f_j\ne0\}`$ we have $`|f_j|\ge2^j`$, and on $`\{g_i\ne0\}`$ we have $`|g_i|\ge2^i\ge2^{j-m}`$. Hence
```math
|S_*|\le2^{-2j}\|f_j\|^2=b^2,\qquad\|g_*\|=1,\qquad\|g_*\|_{L^1}\le2^{-i}\|g_i\|\le2^{m-j}M\|f_j\|=2^mM\,b,\qquad|\langle T_*,Q_NT\rangle|\ge\frac{c_0b}{2\pi} .\qquad(2.7)
```
$`Q_N`$ is positive semidefinite, and $`\langle Q_NT,T\rangle\le\|T\|^2\le|E|`$. So by the Cauchy–Schwarz inequality for the form $`\langle Q_N\cdot,\cdot\rangle`$
```math
\langle Q_NT_*,T_*\rangle\ge c_1b^2,\qquad c_1=\frac{c_0^2}{4\pi^2|E|} .\qquad(2.8)
```

*Step 4 (the output becomes a function of $`\beta`$).* By the definition of $`T_*`$ and with $`z'=x+y`$
```math
\langle Q_NT_*,T_*\rangle=\int\overline{g_*(z')}\,J(z')\,dz',\qquad J(z')=\int_E(Q_NT_*)(z'-y)\,1_{S_*}(z'+\beta(y))\,dy .
```
By (2.8) there is $`z'\inℝ`$ with $`|J(z')|\ge c_1b^2/\|g_*\|_{L^1}\ge c_1b/(2^mM)`$. Fix it and put $`S=S_*-z'`$. Then $`1_{S_*}(z'+\beta(y))=1_S(\beta(y))`$, so with $`u=1_{E(S)}`$
```math
J(z')=\int(Q_NT_*)(x)\,u(z'-x)\,dx=\int T_*(x)\,(Q_Nu)(z'-x)\,dx=\int\int_E1_{S_*}(x+y+\beta(y))\,g_*(x+y)\,(Q_Nu)(z'-x)\,dy\,dx .
```
For fixed $`y`$ we substitute $`x=z'+z-y`$. Then $`x+y=z'+z`$ and $`z'-x=y-z`$, and we obtain
```math
J(z')=\int g_*(z'+z)\int_E1_S(z+\beta(y))\,(Q_N1_{E(S)})(y-z)\,dy\,dz=\int g_*(z'+z)\,D_N(z;S)\,dz .\qquad(2.9)
```
As $`\|g_*\|=1`$ and $`|S|=|S_*|\le b^2`$,
```math
\|D_N(\cdot;S)\|\ge|J(z')|\ge c_2\,|S|^{1/2},\qquad c_2=\frac{c_1}{2^mM} .
```
$`|S|>0`$, since otherwise $`\int|D_N(z;S)|dz\le2\int|E(S-z)|dz=2|E||S|=0`$ and $`J(z')=0`$.

*The size of $`c_2`$.* We have $`c_2=\dfrac{\lambda^4}{64(2m+1)^2}\cdot\dfrac1{4\pi^2|E|}\cdot\dfrac{\lambda^2}{16\,(2m+1)|E|\,2^m}`$, and $`2^m\le C\lambda^{-2}`$, $`(2m+1)^3\le C\lambda^{-1}`$ by the choice of $`m`$ and $`\lambda\le|E|^{1/2}`$. So $`c_2\ge c\lambda^9`$. $`\square`$

### 2.4 End of the proof

*The second inequality in (1.5).* For all $`z,s`$ we have $`|m_S(z,s)-m_S(z,0)|\le|E(S-z)|\le|E|`$ and $`\int|E(S-z)|dz=|E||S|`$, where $`E(S-z)=\{y\in E:\beta(y)+z\in S\}`$. So $`\|m_S(\cdot,s)-m_S(\cdot,0)\|\le|E||S|^{1/2}`$. Moreover $`\int_{|s|>\delta}K_N\le2\int_\delta^\infty\frac{ds}{\pi^2Ns^2}\le\frac1{N\delta}`$. By (2.4) and Minkowski's inequality
```math
\|D_N(\cdot;S)\|\le|S|^{1/2}\Bigl(\gamma(\delta)+\frac{|E|}{N\delta}\Bigr)\qquad(0<\delta\le1).
```
Take $`\delta=N^{-1/2}`$ and use Proposition 3.

*The equivalences.* By (1.5) $`\mathrm{tail}(N)\to0`$ if and only if $`\gamma(\delta)\to0`$, and by Lemma 2 the first condition is (K)$`_E`$. For given $`S`$ and $`s`$ let $`Z_c=\{z:|m_S(z,s)-m_S(z,0)|>c\}`$. By the bounds just mentioned
```math
c^2|Z_c|\le\int(m_S(z,s)-m_S(z,0))^2dz\le c\,|E||S|+|E|^2|Z_c| .\qquad(2.10)
```
The first inequality shows that $`\gamma(\delta)\to0`$ implies (G)$`_E`$, the second one shows the converse. (If $`|S|=0`$, then $`m_S(z,\cdot)=0`$ for almost all $`z`$, and (1.3) is trivial.) This proves (a) and (c).

*Proof of (b).* Let $`|s|\le1`$. If $`m_S(z,s)\ne0`$ or $`m_S(z,0)\neq0`$, then $`|z|\le1+\mathrm{diam}\,E`$, and then the conditions in (1.2) concern only points of $`S\cap[-R,R]`$. So $`m_S(z,s)=m_{S\cap[-R,R]}(z,s)`$ for all $`z`$ and $`|s|\le1`$, and in (1.4) one can restrict to $`S\subset[-R,R]`$. Let such an $`S`$ with $`|S|>0`$ be given, let $`\mu(A)=|E(A)|`$ be the image of Lebesgue measure on $`E`$ under $`\beta`$, and let $`\varepsilon\in(0,1)`$. There is a finite union $`I\subset[-R,R]`$ of intervals with rational end points and $`|S\triangle I|+\mu(S\triangle I)\le\varepsilon|S|`$. By (2.1), (2.2) and duality $`\|m(\cdot,s;F_1,F_2)\|\le|E|^{1/2}\|F_1\|\|1_E(F_2\circ\beta)\|`$. We write $`1_S\otimes1_S-1_I\otimes1_I=(1_S-1_I)\otimes1_S+1_I\otimes(1_S-1_I)`$ and obtain
```math
\|m_S(\cdot,s)-m_I(\cdot,s)\|\le|E|(\varepsilon|S|)^{1/2}+|E|^{1/2}(2|S|)^{1/2}(\varepsilon|S|)^{1/2}\le C(\varepsilon|S|)^{1/2},\qquad C=C(|E|,R).
```
So the supremum in (1.4) does not change if $`S`$ is restricted to such unions $`I`$, and (2.10) gives (b). $`\square`$

## 3. Remarks and examples

**3.1 What is used.** $`\alpha`$ enters only through $`\beta|_E`$ and through Lemma 1. So Theorem A holds, with the same proof, for every bounded measurable function $`\beta`$ on a bounded measurable set $`E`$ for which the image of $`1_Edy`$ under $`y\mapsto y+\beta(y)`$ has a bounded density. No smoothness, no flatness and no structure of $`\beta`$ is assumed.

**3.2 All slopes $`\ne0`$ at once.** Let $`\alpha\in C^\infty`$ and $`U_j=U\cap\{|\alpha'|>1/j\}`$, $`j=1,2,\dots`$. Then $`U=E_0\cup\bigcup_jU_j`$, and by 1K, Lemma 1(iii), (iv), S0, Corollary C.1, and Theorem A: *$`\tau`$ has (K) if and only if $`(*)_0`$ holds (if $`|E_0|>0`$) and (G)$`_{U_j}`$ holds for every $`j`$.* This form does not need (X) and the results behind it. Corollary B is more explicit, because off $`E_1`$ it contains only the functional equation (X) and single characters.

**3.3 Sets $`S`$ of bounded complexity never matter.** $`|m_S(z,s)-m_S(z,0)|\le\|1_{E(S)}(\cdot+s)-1_{E(S)}\|_{L^1}`$ for all $`z`$. If $`ℱ`$ is a family of Borel sets for which $`\{1_{E(S)}:S\inℱ\}`$ is relatively compact in $`L^1(ℝ)`$, then the right side tends to 0 as $`s\to0`$, uniformly for $`S\inℱ`$, and (1.3) holds for these $`S`$ without exceptional $`z`$. For instance, let $`ℱ_n`$ be the family of all unions of at most $`n`$ intervals. Every sequence in $`ℱ_n`$ has a subsequence for which the end points of the intervals converge monotonically; then the functions $`1_{S}`$ converge at every point to $`1_{S'}`$ with some $`S'\inℱ_n`$, and the functions $`1_{E(S)}`$ converge in $`L^1`$ by dominated convergence. So $`\{1_{E(S)}:S\inℱ_n\}`$ is compact in $`L^1`$. So a failure of (K)$`_E`$ needs sets $`S`$ with more and more components.

**Example 1 ($`\beta`$ takes countably many values).** Let $`E=\bigcup_jE_j`$ up to a null set, $`\beta=t_j`$ on $`E_j`$ (then $`\alpha'=1`$ almost everywhere on $`E`$, and we remove a null set). Then *all* the functions $`1_{E(S)}=\sum_{j:t_j\in S}1_{E_j}`$ together form a relatively compact set in $`L^1`$ (it is a continuous image of $`\{0,1\}^{ℕ}`$). By 3.3 (G)$`_E`$ holds, so (K)$`_E`$ holds. This is the known fact that pieces with $`\alpha(y)=y+t`$ have no influence on (K); it is contained in Wang, version 2, Corollary 7.2.

**Example 2 (affine pieces).** Let $`E=[0,1]`$, $`\alpha(y)=ay+b`$, $`a\notin\{0,1\}`$. For $`k\ge1`$ let $`S_k=\{t\in[-R,R]:\{kt\}<\frac12\}`$ with $`R`$ as in Theorem A(b). Since $`k\beta(y-z+s)=k\beta(y)-k(a-1)(z-s)`$ and $`k\beta(y)=k(a-1)y+kb`$ is equidistributed mod 1 on intervals as $`k\to\infty`$,
```math
m_{S_k}(z,s)=(1-|z-s|)_+\bigl(\tfrac12-|kaz-k(a-1)s|_{𝕋}\bigr)+o(1)\qquad(k\to\infty)
```
uniformly in $`z`$ and $`|s|\le1`$, where $`|x|_{𝕋}`$ is the distance to $`ℤ`$. For $`s_k=\frac1{2k(a-1)}`$ this gives $`m_{S_k}(z,0)-m_{S_k}(z,s_k)=(1-|z|)_+(\frac12-2|kaz|_{𝕋})+o(1)`$. This is $`\ge\frac1{10}`$ for all $`z\in[0,\frac12]`$ with $`|kaz|_{𝕋}\le\frac18`$ and large $`k`$, that is, on a set of measure $`\frac18+o(1)`$, while $`|S_k|\le2R`$ and $`s_k\to0`$. So (G)$`_E`$ and (K)$`_E`$ fail, as is well known.

**Example 3 (the map of v1, Theorem B).** There $`\alpha\in C^\infty`$, $`E\subset[0,1]`$ is compact, $`\alpha'=1`$ and $`0\le\beta\le1`$ on $`E`$, and $`(*)_1`$ holds. We derive the failure of (K)$`_E`$ from Theorem A. Let $`p_k,q_k,r_k`$ be the parameters of v1, Section 3, $`K_k=kp_k`$, and $`\nu_k(y)=v_k(y)/p_k\in[0,1)`$ with $`v_k(y)=\lfloor p_k\{q_ky\}\rfloor^2\bmod p_k`$. By (3.2) of v1 and the points (1), (2) of its Section 3.3, for $`y\in E`$
```math
q_k\beta(y)\inℤ+[0,\tfrac1{2K_k}],\qquad r_k\beta(y)\inℤ+\nu_k(y)+[0,2^{-k}] .\qquad(3.1)
```
The function $`\nu_k`$ is $`1/q_k`$-periodic, $`q_k\to\infty`$, and $`e(n\nu_k)`$ has mean value $`O(p_k^{-1/2})`$ over a period for every fixed $`n\ne0`$ (Gauss sum). So for every measurable $`B\subset[0,1]`$
```math
|\{y\in B:\nu_k(y)\in J\}|=|B||J|+o(1)\qquad(k\to\infty)\text{ uniformly for all arcs }J\subsetℝ/ℤ .\qquad(3.2)
```
Let
```math
S_k=\{t\in[0,3]:\ \{q_kt\}<\tfrac1{K_k},\ \{r_kt\}<\tfrac12\},\qquad Z_k=\{z\in[0,z_0]:\ \{q_kz\}<\tfrac1{2K_k},\ \{r_kz\}<\tfrac18\},
```
where $`z_0\in(0,1)`$ is chosen such that $`|E\setminus(E+z)|\le\frac1{32}|E|`$ for $`0\le z\le z_0`$. As $`r_k/(q_kK_k)\to\infty`$, $`|S_k|\sim\frac3{2K_k}`$ and $`|Z_k|\sim\frac{z_0}{16K_k}`$. So $`|Z_k|\ge\frac{z_0}{25}|S_k|`$ for large $`k`$. Let $`z\in Z_k`$. By (3.1) the condition $`\beta(y)+z\in S_k`$ is for $`y\in E`$ equivalent to $`\{r_k\beta(y)+r_kz\}<\frac12`$. So $`E(S_k-z)`$ contains $`\{y\in E:\nu_k(y)<\frac38-2^{-k}\}`$, and by (3.2) $`|E(S_k-z)|\le\frac12|E|+o(1)`$ uniformly in $`z\in Z_k`$. In the same way $`E(S_k)=\{y\in E:\{r_k\beta(y)\}<\frac12\}`$ differs from $`\{y\in E:\nu_k(y)<\frac12\}`$ by a set of measure $`o(1)`$.

*Lower bound for $`m_{S_k}(z,0)`$.* We have $`\nu_k(y-z)=\nu_k(y)`$ unless $`\{p_kq_ky\}<p_k\{q_kz\}<\frac1{2k}`$. So by (3.2), uniformly in $`z\in Z_k`$, $`m_{S_k}(z,0)\ge|\{y\in E:\ y-z\in E,\ \nu_k(y-z)=\nu_k(y)<\frac38-2^{-k}\}|\ge\frac38|E|-\frac1{32}|E|-o(1)`$.

*Mean value of $`m_{S_k}(z,s)`$.* Fix $`\delta\in(0,1]`$. Then $`\frac1\delta\int_0^\delta m_{S_k}(z,s)ds=\int_{E(S_k-z)}A_k(y-z)dy`$ with $`A_k(x)=\frac1\delta\int_0^\delta1_{E(S_k)}(x+s)ds`$. By (3.2) $`1_{E(S_k)}\to\frac121_E`$ weakly in $`L^2`$ as $`k\to\infty`$. The functions $`A_k`$ have the Lipschitz constant $`2/\delta`$ and supports in a fixed bounded set. So $`A_k\to\frac1{2\delta}\int_0^\delta1_E(\cdot+s)ds\le\frac12`$ uniformly, and the mean value is at most $`\frac14|E|+o(1)`$, uniformly in $`z\in Z_k`$.

So for $`z\in Z_k`$ and large $`k`$ we have $`\frac1\delta\int_0^\delta(m_{S_k}(z,0)-m_{S_k}(z,s))ds\ge\frac1{16}|E|`$. By Minkowski's inequality $`\gamma(\delta)\ge\frac1{16}|E|(|Z_k|/|S_k|)^{1/2}\ge\frac1{80}|E|z_0^{1/2}`$ for every $`\delta\in(0,1]`$. So (G)$`_E`$ fails and (K)$`_E`$ fails. The sets $`S_k`$ show what happens: $`S_k`$ is almost invariant under the translations by the part of $`\beta`$ that is a multiple of $`1/q_k`$ and it is so thin that $`y\mapsto\nu_k(y)`$ does not change if $`y`$ is translated by the relevant $`z`$. Then the translation of the value and the translation of the argument by $`z`$ do not interfere. $`\square`$

**3.4 Two functions instead of one set, and characters.** By (2.3) a map with (K)$`_E`$ satisfies more than (G)$`_E`$: the same uniform statement holds for $`m(z,s;F_1,F_2)`$ with all Borel functions $`|F_1|,|F_2|\le1`$, $`|\{F_1\ne0\}|<\infty`$ (normalised by $`|\{F_1\ne0\}|`$). So for the proof that (K)$`_E`$ *fails* one may use any such pair, for the proof that it *holds* one set $`S`$ is enough. If $`F_2(t)=e(kt)`$, one tests with the difference of two close translates of $`\overline{(1_Ee(k\beta))(-x)}`$, that is, with a single character of $`\beta`$. In 1K I asked whether for flat $`\beta`$ the high-frequency parts of these characters, with arbitrary $`f,g`$, decide (K). Theorem A does not answer this question. It says that the output functions $`(1_E\,F\circ\beta)(-x)`$ with general $`F`$, even with indicator functions $`F=1_S`$ and with $`f=1_S`$ for the same set $`S`$, decide (K).

## 4. What this does and does not settle

**Settled.**

1. For every smooth map $`\alpha`$ and every $`\tau`$ the property (K) is equivalent to the conditions of Corollary B: the functional equation (X), the conditions $`(*)_a`$ on single characters for the slopes $`a\ne1`$, and the geometric condition (G)$`_{E_1}`$ for the slope 1. The last condition is a uniform statement on the measures of the sets in (1.2) for countably many explicit test sets $`S`$. With the known results this gives a geometric criterion for the property (K) for all smooth maps; no exceptional class is left. At the slope 1 no procedure is given that decides (G). The question of Problem P063 is taken here in the form (K); Wang calls this the projective tensor interpretation. Wang's Theorem 1.2 is an earlier complete criterion of another kind. The proof of Corollary B uses v1, S0 and `NOTE-VARYING-SLOPE.md`, which were written by AI agents and are not refereed. The answer for the decay properties (D<sub>1</sub>), (D<sub>2</sub>) is in S1, Corollary D.2.
2. The criterion is quantitative: $`\mathrm{tail}(N)`$, which tends to 0 if and only if (K)$`_E`$ holds, and $`\gamma(\delta)`$ control each other polynomially (1.5).

**Not settled, and limits of the result.**

1. At the slope 1 the criterion is a supremum over all sets $`S`$. Compared with (K), $`f`$ is reduced to indicator functions, $`h`$ to differences of close translates of indicator functions of sets $`E(S)`$, and $`g`$ is eliminated. It is still a uniform statement over an infinite-dimensional family without a stopping rule, and not a condition on a one- or two-parameter family such as $`(*)_a`$. No map with $`|E_s|>0`$ is known to me for which (K) was proved by means of (G). *(Added on 31 December 2026: for some random maps (K) is now proved by means of (G), and there is a sufficient condition without test sets; see `NOTE-SLOPE-1-SUFFICIENT-CONDITIONS.md`.)* v1, Theorem B, shows that conditions on single characters in all three places do not suffice at the slope 1.
2. The Question at the end of 1K (are the light parts of single characters $`1_Ee(k\beta)`$ sufficient as output functions?) is open. So is every other reduction of the family of the sets $`S`$, for instance to sets $`\{t\in[-R,R]:\{k_it\}\in J_i,\ i\le n\}`$ with a fixed $`n`$.
3. The exponent $`1/9`$ in (1.5) has no meaning.

**New and known.**

* The question is Bourgain's (IHES/M/87/03). The decomposition into the sets $`E_a`$ is due to Z. Wang (Hexagon 2612.09441). For real-analytic curves the relation in (X) occurs in M. Christ and Z. Zhou, arXiv:2203.16725v2, Lemma 2.3; see also `NOTE-VARYING-SLOPE.md`, Section 11. As a condition on sets of positive measure, and as a necessary and sufficient condition in the case $`|\bigcup E_a|=0`$, it is due to Wang; a second proof of that case is in `NOTE-VARYING-SLOPE.md`. His Theorem 1.2 (version 1 of 27 December 2026, unchanged in version 2 of 30 December) is a necessary and sufficient condition for (K) for all smooth maps. At the slope 1 it is a limit of numbers $`F_1(n,H_R)`$. Each of them is given by a finite expression, without an optimization; the length of the expression grows with $`|n|`$. He writes that it "gives neither a finite stopping rule nor a general geometric criterion". (G) is a condition on the measures of sets, but it contains a supremum over all $`S`$, and it has no finite stopping rule either. Theorem A is not derived from his theorem. His Proposition 7.4 (version 2) gives two maps of slope 1 with injective $`\beta`$, one with (K) and one without.
* The truncation of functions at comparable levels $`|f(z+\beta(y))|\approx|g(z)|`$ (Step 2) is standard. Another AI agent proposed it for this question. The passage from a large output to $`\langle Q_NT_*,T_*\rangle`$ and then to a *structured* output function (Step 4) is the usual "dual function" step of the theory of multilinear averages.
* New, as far as I know: Theorem A and Corollary B for the slope 1, that is, the observation that after these steps the output function is a function of $`\beta`$ alone, that the sizes of $`f`$ and $`g`$ are then coupled in the right way (bounded $`H`$, (2.7)), and that $`f`$ can be taken to be an indicator function. I searched only Hexagon and arXiv (29 and 30 December 2026).

## 5. Steps that need special care in a check

1. *Borel sets, not classes.* $`1_S\circ\beta`$ depends on $`S`$ and not only on its class modulo null sets, since the image $`\mu`$ of $`1_Edy`$ under $`\beta`$ can be singular. In Step 3 the level sets are taken of Borel representatives. In the proof of (b) the approximation is made for $`|\cdot|+\mu`$.
2. *Step 2* uses that $`H=Q_NT_E(f,g)`$ is bounded, and this needs slope $`\ne0`$ (Lemma 1). Without the bound for $`H`$ the pairs of levels with $`|i-j|>m`$ cannot be discarded.
3. *Step 2(b)*: pairs with $`\|g_i\|>M\|f_j\|`$ are discarded, but not those with $`\|g_i\|`$ much smaller than $`\|f_j\|`$. This asymmetry is what (2.7) needs: $`\|g_*\|_{L^1}\le2^mMb`$ together with $`|S_*|\le b^2`$.
4. *Normalisation in Step 4*: $`\|D_N(\cdot;S)\|\ge c_1b^2/\|g_*\|_{L^1}\ge c_1b/(2^mM)`$ and $`b\ge|S|^{1/2}`$. The three powers of $`b`$ must match.
5. *The constants* $`m,M,c_0,c_1,c_2`$ do not depend on $`N`$. $`N`$ is fixed in Proposition 3 and enters only through $`\lambda=\mathrm{tail}(N)`$.
6. *Step 4*: $`Q_N`$ is moved from $`T_*`$ to $`1_{E(S)}`$; it commutes with $`x\mapsto z'-x`$ because its multiplier is even. $`z'`$ is absorbed into $`S=S_*-z'`$, which is allowed because the supremum is over all Borel sets.
7. *Lemma 2* is needed because (K) is defined with $`L^2[0,1]`$ and $`\mathrm{tail}`$ with $`L^2(ℝ)`$.
