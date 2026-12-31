*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Another AI agent audited this text in a hostile way (`AUDIT-SLOPE-1.md`: valid with minor fixes). The corrections F1 and F3 to F9 of the audit are made in the text; F2 concerns the proof for all smooth maps, which is written out in Section 4 of the audit. The text is not refereed, and no human has checked it. The line numbers in the audits refer to the text without this heading (two lines less). sha256 of the audited version: f8b431669d9b14d555507768524d4dd521f79f69e110f9fc5b7db43b60ea90fa.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# P063, slope 1: decay on the set where α' = 1, and the property (K) there

This file continues `NOTE.md` (quoted as "v1"; Section 5 of v1 is Section 4 there) and `NOTE-SLOPE-0.md` (quoted as "S0"). Both are quoted by number.

## 1. Results

### 1.1 Setting

$`\alpha:ℝ\toℝ`$ is $`C^\infty`$, $`\tau\in C_c^\infty(ℝ)`$, $`\tau\not\equiv0`$, $`e(t)=e^{2\pi it}`$, $`\hat F(\xi)=\int F(u)e(-\xi u)du`$, $`\|\cdot\|`$ is the norm of $`L^2(ℝ)`$. For bounded measurable $`\omega`$ with compact support
```math
T_\omega(f,g)(x)=\int f(x+\alpha(y))\,g(x+y)\,\omega(y)\,dy,\qquad\|T_\omega(f,g)\|\le\|\omega\|\,\|f\|\,\|g\| .\qquad(1.1)
```
The properties (K), (D<sub>1</sub>), (D<sub>2</sub>) of a weight $`\omega`$, the sets $`E_a=\{\tau\ne0,\ \alpha'=a\}`$, $`𝒜=\{a:|E_a|>0\}`$ and the conditions $`(*)_a`$, $`(**)_a`$, (1.3) are as in v1, Section 1.1. Put
```math
\beta(y)=\alpha(y)-y .
```
On $`E_1`$ we have $`\beta'=0`$. For a Borel set $`S\subset E_1`$ let
```math
(*)^S\quad\lim_{|m|\to\infty}\sup_{\lambda\inℝ}\Bigl|\int_S\tau(y)e\bigl(\lambda\beta(y)+my\bigr)dy\Bigr|=0,\qquad (**)^S\quad\lim_{|\lambda|\to\infty}\sup_{\mu\inℝ}\Bigl|\int_S\tau(y)e\bigl(\lambda\beta(y)+\mu y\bigr)dy\Bigr|=0 .
```
Since $`\lambda\alpha(y)+\mu y=\lambda\beta(y)+(\lambda+\mu)y`$, for $`S=E_1`$ these are the conditions $`(*)_1`$ and $`(**)_1`$. A finite measure on $`ℝ`$ is a *Rajchman measure* if its Fourier transform tends to $`0`$ at infinity.

### 1.2 Decay

**Theorem D.** Let $`S\subset E_1`$ be a Borel set, $`|S|>0`$, and let $`(**)^S`$ hold. Then, for $`\omega=\tau1_S`$,
```math
\sup\{\|T_\omega(f,g)\|_{L^2(ℝ)}:\ \|f\|,\|g\|\le1,\ \hat f=0\text{ on }(-N,N)\}\longrightarrow0\qquad(N\to\infty),
```
and the same holds with $`\hat g=0`$ on $`(-N,N)`$ instead of $`\hat f=0`$ on $`(-N,N)`$. Consequently $`\tau1_S`$ has (D<sub>1</sub>), (D<sub>2</sub>) and (K).

**Corollary D.1.** For Borel sets $`S\subset E_1`$ and the weight $`\tau1_S`$: (D<sub>1</sub>) $`\iff`$ (D<sub>2</sub>) $`\iff(**)^S`$. In particular, for $`\tau1_{E_1}`$: (D<sub>1</sub>) $`\iff`$ (D<sub>2</sub>) $`\iff(**)_1`$.

**Corollary D.2 (decay for every smooth map).** For the weight $`\tau`$
```math
(\mathrm D_1)\iff(\mathrm D_2)\iff\text{(1.3) and }(**)_a\text{ for every }a\in𝒜 .
```
For $`a\ne1`$ the condition $`(**)_a`$ is equivalent to $`(*)_a`$ (v1, Lemma 1.1).

### 1.3 The property (K)

**Theorem E.** (i) There is a partition of $`E_1`$ into Borel sets, $`E_1=E_d\cup E_R\cup E_s`$, unique up to null sets, such that

* $`\beta`$ takes only countably many values on $`E_d`$, and $`\{y\in E_R\cup E_s:\beta(y)=t\}`$ is a null set for every $`t`$;
* the image of the measure $`|\tau|1_{E_R}dy`$ under $`\beta`$ is a Rajchman measure;
* for no Borel set $`S\subset E_s`$ with $`|S|>0`$ the image of $`|\tau|1_Sdy`$ under $`\beta`$ is a Rajchman measure, that is, $`\limsup_{|\lambda|\to\infty}|\int_S|\tau|e(\lambda\beta)dy|>0`$ for every such $`S`$.

(ii) $`\tau1_{E_d}`$ has (K). For the weight $`\tau1_{E_R}`$: (K) $`\iff`$ (D<sub>1</sub>) $`\iff`$ (D<sub>2</sub>) $`\iff(*)^{E_R}\iff(**)^{E_R}`$.

(iii) $`\tau1_{E_1}`$ has (K) if and only if $`(*)_1`$ holds and $`\tau1_{E_s}`$ has (K). $`\tau1_{E_1}`$ has (D<sub>1</sub>) if and only if $`(*)_1`$ holds and $`|E_d|=|E_s|=0`$.

**Corollary E.1 (the property (K) for every smooth map, up to the set E<sub>s</sub>).** $`\tau`$ has (K) if and only if (1.3) holds, $`(*)_a`$ holds for every $`a\in𝒜`$, and $`\tau1_{E_s}`$ has (K). In particular, if $`|E_s|=0`$, then
```math
\text{(K)}\iff\text{(1.3) and }(*)_a\text{ for every }a\in𝒜 .
```

So Bourgain's question is answered by (1.3) and conditions on single characters for all maps with $`|E_s|=0`$, for example whenever the image of $`|\tau|1_{E_1}dy`$ under $`\alpha(y)-y`$ is the sum of a discrete measure and a Rajchman measure. On E<sub>s</sub> these conditions are not sufficient: in the
example of v1, Theorem B, (1.3) and $`(*)_a`$, $`a\in𝒜=\{1\}`$, hold but (K) fails, so $`|E_s|>0`$ and $`\tau1_{E_s}`$ does not have (K). Section 4 says what I can prove about E<sub>s</sub> and what the obstacle is.

## 2. Proof of Theorem D and its corollaries

**Change of variables.** Let $`\omega`$ be bounded, measurable, with compact support. For $`f,g,h\in L^2(ℝ)`$ put $`u=x+y`$, then $`y=-s`$:
```math
\int T_\omega(f,g)h=\iint f(x+y+\beta(y))\,g(x+y)\,h(x)\,\omega(y)\,dx\,dy=\iint f\bigl(u+\beta(-s)\bigr)\,h(u+s)\,g(u)\,\omega(-s)\,du\,ds .
```
(The integrals converge absolutely, by (1.1) for $`|f|,|g|,|h|,|\omega|`$.) So with $`\beta^-(s)=\beta(-s)`$, $`\omega^-(s)=\omega(-s)`$ and $`T^-(f,h)(u)=\int f(u+\beta^-(s))h(u+s)\omega^-(s)ds`$
```math
\int T_\omega(f,g)\,h=\int T^-(f,h)\,g .\qquad(2.1)
```

**The set $`-S`$ satisfies the hypotheses of S0, Theorem C'.** Let $`S`$ be as in Theorem D and $`\omega=\tau1_S`$. Let $`C_2\ge1`$ be such that $`|\alpha''|\le2C_2`$ on the smallest interval that contains $`\mathrm{supp}\,\tau`$. As $`\beta'=0`$ on $`S`$, $`|\beta(y)-\beta(y')|\le C_2|y-y'|^2`$ for $`y,y'\in S`$.
We divide $`-S`$ into finitely many Borel sets of diameter $`\le1/(4C_2)`$. Let $`E`$ be one of them with $`|E|>0`$ and $`\varphi=\beta^-|_E`$. Then (E1) and (E2) of S0, Section 1.3, hold. (E3) is the statement
```math
\sup_{\mu\inℝ}\Bigl|\int_Eb(s)e(\lambda\beta^-(s)+\mu s)ds\Bigr|\to0\quad(|\lambda|\to\infty)\qquad\text{for every }b\in L^1(E).
```
To prove it let $`b_1(y)=b(-y)`$ on $`-E\subset S`$, $`b_1=0`$ on $`S\setminus(-E)`$, and let $`\kappa>0`$. Trigonometric polynomials (finite sums $`\sum c_ke(n_ky)`$, $`n_k\inℝ`$) are dense in $`L^1(|\tau|1_Sdy)`$, so there is one, $`q`$, with $`\int_S|b_1-q\tau|\le\kappa`$, and
```math
\sup_\mu\Bigl|\int_Eb(s)e(\lambda\beta^-(s)+\mu s)ds\Bigr|=\sup_\mu\Bigl|\int_Sb_1(y)e(\lambda\beta(y)-\mu y)dy\Bigr|\le\kappa+\sum_k|c_k|\sup_\mu\Bigl|\int_S\tau(y)e(\lambda\beta(y)+\mu y)dy\Bigr| .
```
The last sum tends to $`0`$ by $`(**)^S`$. So S0, Theorem C', holds for $`E`$ and $`\varphi`$.

**Consequence.** The argument "Theorem C' implies Theorem C" in S0, Section 1.3, applies to the weight $`\omega^-=\sum_E\omega^-1_E`$ and the map $`\beta^-`$ on $`-S`$ word for word (it uses only that the weight is in $`L^2`$, that $`\beta^-`$ is bounded on $`-S`$, and Theorem C' for the sets $`E`$). It gives: with $`\|f\|,\|g\|,\|h\|\le1`$,
```math
\delta_N:=\sup\{|\textstyle\int T^-(f,h)g|:\hat f=0\text{ on }(-N,N)\}\to0,\qquad\delta'_N:=\sup\{|\int T^-(f,h)g|:\hat h=0\text{ on }(-N,N)\}\to0 .\qquad(2.2)
```

**Theorem D.** *$`\hat f=0`$ on $`(-N,N)`$.* By (2.1) and (2.2) $`|\int T_\omega(f,g)h|\le\delta_N`$ for all $`\|h\|\le1`$.

*$`\hat g=0`$ on $`(-N,N)`$.* Write $`f=f_1+f_2`$, $`h=h_1+h_2`$, where $`\hat f_1,\hat h_1`$ are the restrictions of $`\hat f,\hat h`$ to $`(-\frac N2,\frac N2)`$. For almost every $`s`$ the function $`u\mapsto f_1(u+\beta^-(s))h_1(u+s)`$ has its Fourier transform supported in $`[-N,N]`$; hence so has
$`T^-(f_1,h_1)`$, and $`\int T^-(f_1,h_1)g=\int(T^-(f_1,h_1))^\wedge(\xi)\hat g(-\xi)d\xi=0`$. So
```math
\Bigl|\int T_\omega(f,g)h\Bigr|\le\Bigl|\int T^-(f_2,h)g\Bigr|+\Bigl|\int T^-(f_1,h_2)g\Bigr|\le\delta_{N/2}+\delta'_{N/2}.
```
*Consequences.* (D<sub>2</sub>) is weaker than the first statement, and (D<sub>1</sub>) follows from it by Cauchy–Schwarz on $`Q`$. (K): let $`P_N`$ be the projection onto the frequencies in $`[-N,N]`$. By the two statements $`\|T_\omega(f,g)-T_\omega(P_Nf,P_Ng)\|\le\epsilon_N`$ for $`\|f\|,\|g\|\le1`$, with
$`\epsilon_N\to0`$. The functions $`T_\omega(P_Nf,P_Ng)`$ have norm $`\le\|\omega\|`$ and frequencies in $`[-2N,2N]`$, so they are uniformly bounded and equicontinuous, and their restrictions to $`[0,1]`$ form a relatively compact set in $`L^2[0,1]`$. So the set in (K) is totally bounded. $`\square`$

**Corollary D.1.** $`(**)^S\Rightarrow`$ (D<sub>2</sub>) is Theorem D (if $`|S|=0`$ all statements are trivial), and (D<sub>2</sub>) $`\Rightarrow`$ (D<sub>1</sub>) is clear. (D<sub>1</sub>) $`\Rightarrow(**)^S`$ is proved like v1, Lemma 1.2: let $`\chi\in C_c^\infty`$ be $`1`$ on an interval that contains $`x+\alpha(y)`$ and $`x+y`$ for $`x\in[0,1]`$,
$`y\in\mathrm{supp}\,\tau`$. With $`f=e(\lambda\cdot)\chi`$, $`g=e(\mu\cdot)\chi`$ we have for $`x\in[0,1]`$
```math
T_{\tau1_S}(f,g)(x)=e((\lambda+\mu)x)\int_S\tau(y)e(\lambda\alpha(y)+\mu y)dy=e((\lambda+\mu)x)\int_S\tau(y)e(\lambda\beta(y)+(\lambda+\mu)y)dy .\qquad(2.3)
```
If $`(**)^S`$ fails there are $`|\lambda_j|\to\infty`$ and $`\mu_j`$ such that the last integral has modulus $`\ge\kappa>0`$. The part of $`\hat f=\hat\chi(\cdot-\lambda_j)`$ on $`(-|\lambda_j|/2,|\lambda_j|/2)`$ tends to $`0`$ in $`L^2`$, and $`\|T_{\tau1_S}(f,g)\|_{L^1[0,1]}\ge\kappa`$. So (D<sub>1</sub>) fails. $`\square`$

**Corollary D.2.** Let P be (D<sub>1</sub>) or (D<sub>2</sub>). By v1, Corollary 1.4, $`\tau`$ has P if and only if (1.3) holds, $`(*)_a`$ holds for every $`a\in𝒜\setminus\{0,1\}`$, and $`\tau1_{E_0}`$, $`\tau1_{E_1}`$ have P. By v1, Lemma 1.1(ii), $`(*)_a\Leftrightarrow(**)_a`$ for $`a\ne1`$. By S0, Corollary C.1, $`\tau1_{E_0}`$
has P if and only if $`|E_0|=0`$ or $`(**)_0`$ holds. By Corollary D.1 $`\tau1_{E_1}`$ has P if and only if $`|E_1|=0`$ or $`(**)_1`$ holds. $`\square`$

## 3. Proof of Theorem E and Corollary E.1

We use (W0) of v1, Section 1.1: each of (K), (D<sub>1</sub>), (D<sub>2</sub>) passes from a weight $`\omega`$ to $`\omega b`$, $`b`$ bounded and measurable; and if $`ℝ=\bigcup P_k`$ is a countable measurable partition and all $`\omega1_{P_k}`$ have the property, so has $`\omega`$. (Proof in v1, Section 1.1; it is elementary.)

**(i) The partition.** Let $`\nu`$ be the image of $`|\tau|1_{E_1}dy`$ under $`\beta`$. It has at most countably many atoms $`t`$; let $`E_d`$ be the union of the sets $`\{y\in E_1:\beta(y)=t\}`$ over these atoms. As $`\tau\ne0`$ on $`E_1`$, $`\{y\in E_1\setminus E_d:\beta(y)=t\}`$ is a null set for every $`t`$.

Let $`ℱ`$ be the family of the Borel sets $`S\subset E_1\setminus E_d`$ for which the image $`\nu_S`$ of $`|\tau|1_Sdy`$ under $`\beta`$ is a Rajchman measure. *(a)* If $`S\inℱ`$ and $`S'\subset S`$ is Borel then $`S'\inℱ`$: $`\nu_{S'}\le\nu_S`$, so $`\nu_{S'}=\rho\nu_S`$ with $`0\le\rho\le1`$; if $`q`$ is a
trigonometric polynomial with $`\int|\rho-q|d\nu_S\le\kappa`$, then $`|\hat\nu_{S'}(\lambda)|\le\kappa+|\widehat{q\nu_S}(\lambda)|`$, and $`\widehat{q\nu_S}`$ is a finite linear combination of translates of $`\hat\nu_S`$. *(b)* If $`S_1,S_2,\dots\inℱ`$ then $`\bigcup S_k\inℱ`$: by (a) we may assume that the $`S_k`$ are
disjoint; then $`\nu_{\bigcup S_k}=\sum\nu_{S_k}`$ converges in total variation, so the Fourier transforms converge uniformly. By (b) there is $`E_R\inℱ`$ of maximal measure. Put $`E_s=E_1\setminus(E_d\cup E_R)`$. If $`S\subset E_s`$ were in $`ℱ`$ with $`|S|>0`$, then $`E_R\cup S\inℱ`$ would have larger measure. Uniqueness: $`E_d`$
is determined up to a null set by its property; if $`E_R',E'_s`$ is another choice, then $`E_R\cap E_s'\inℱ`$ by (a), so it is a null set, and so is $`E_R'\cap E_s`$. $`\square`$

**(ii)** *$`E_d`$.* By (W0) it is enough to consider $`S=\{y\in E_1:\beta(y)=t\}`$. For $`k=\tau1_S\in L^2`$
```math
T_{\tau1_S}(f,g)(x)=\int_Sf(x+y+t)g(x+y)\tau(y)dy=\int F(x+y)k(y)dy,\qquad F=f(\cdot+t)g,\quad\|F\|_{L^1(ℝ)}\le1 .
```
If $`k'\in C_c^1(ℝ)`$, $`\|k-k'\|\le\kappa`$, then replacing $`k`$ by $`k'`$ changes the integral by at most $`\kappa`$ in $`L^2(ℝ)`$ (Minkowski's inequality), and the functions $`x\mapsto\int F(x+y)k'(y)dy`$, $`\|F\|_1\le1`$, are uniformly bounded and equicontinuous, so their restrictions to $`[0,1]`$ form a relatively compact
set. Hence the set in (K) is totally bounded.

*$`E_R`$.* Let $`S=E_R`$. By Corollary D.1 and Theorem D: $`(**)^S\iff`$ (D<sub>1</sub>) $`\iff`$ (D<sub>2</sub>), and these imply (K). (K) implies $`(*)^S`$: if $`(*)^S`$ fails there are $`\lambda_j`$ and $`|m_j|\to\infty`$ such that the integral in $`(*)^S`$ has modulus $`\ge\kappa>0`$; by (2.3) with $`\lambda=\lambda_j`$, $`\mu=m_j-\lambda_j`$ the functions
$`T_{\tau1_S}(f,g)`$ are on $`[0,1]`$ equal to $`e(m_jx)`$ times constants of modulus $`\ge\kappa`$; they tend weakly to $`0`$ in $`L^2[0,1]`$ and have norm $`\ge\kappa`$, so (K) fails. It remains to show $`(*)^S\Rightarrow(**)^S`$. Let $`\kappa>0`$. By $`(*)^S`$ there is $`M`$ such that
$`|\int_S\tau e(\lambda\beta+\mu y)dy|\le\kappa`$ for all $`\lambda`$ and all $`|\mu|\ge M`$. The image of $`\tau e(\mu\,\cdot)1_Sdy`$ under $`\beta`$ has the form $`\rho_\mu\nu_S`$ with $`|\rho_\mu|\le1`$; as $`\nu_S`$ is a Rajchman measure, its Fourier transform tends to $`0`$ at infinity (as in (a)). So $`\int_S\tau e(\lambda\beta+\mu y)dy\to0`$ as
$`|\lambda|\to\infty`$ for each fixed $`\mu`$, and uniformly for $`|\mu|\le M`$, because the integral is Lipschitz in $`\mu`$ with a constant independent of $`\lambda`$. This gives $`(**)^S`$. $`\square`$

**(iii)** $`(*)_1`$ implies $`(*)^S`$ for every Borel set $`S\subset E_1`$: if $`q=\sum c_ke(n_k\cdot)`$ is a trigonometric polynomial with $`\int_{E_1}|1_S-q||\tau|dy\le\kappa`$, then
$`|\int_S\tau e(\lambda\beta+my)dy|\le\kappa+\sum_k|c_k||\int_{E_1}\tau e(\lambda\beta+(m+n_k)y)dy|`$.

*(K).* Let $`\tau1_{E_1}`$ have (K). Then $`\tau1_{E_s}`$ has (K) by (W0), and $`(*)_1`$ holds (the proof is given in (ii), for any $`S`$). Conversely let $`(*)_1`$ hold and let $`\tau1_{E_s}`$ have (K). Then $`(*)^{E_R}`$ holds, so $`\tau1_{E_R}`$ has (K) by (ii); $`\tau1_{E_d}`$ has (K) by (ii); by (W0) $`\tau1_{E_1}`$ has (K).

*(D<sub>1</sub>).* By Corollary D.1 (D<sub>1</sub>) for $`\tau1_{E_1}`$ is equivalent to $`(**)_1`$. By v1, Lemma 1.1(iii), $`(**)_1`$ holds if and only if $`(*)_1`$ holds and $`\nu`$ is a Rajchman measure. If $`\nu`$ is a Rajchman measure it has no atoms (Wiener), so $`|E_d|=0`$, and $`E_1\inℱ`$, so $`|E_s|=0`$. Conversely, if $`|E_d|=|E_s|=0`$, then
$`\nu=\nu_{E_R}`$. $`\square`$

**Corollary E.1.** By v1, Corollary 1.4, $`\tau`$ has (K) if and only if (1.3) holds, $`(*)_a`$ holds for every $`a\in𝒜\setminus\{0,1\}`$, and $`\tau1_{E_0}`$ and $`\tau1_{E_1}`$ have (K). For $`E_0`$ use S0, Corollary C.1, for $`E_1`$ Theorem E(iii). $`\square`$

## 4. The set E<sub>s</sub>

### 4.1 A necessary condition with almost invariant densities

(1.3) and $`(*)_1`$ do not suffice on E<sub>s</sub>. The next proposition describes the mechanism by which (K) fails in the known example.

**Proposition F.** Let $`\tau1_{E_1}`$ have (K), and let $`S\subset E_1`$ be a Borel set. There are $`\epsilon_N\to0`$, depending only on $`\alpha,\tau,S`$, such that for all $`\mu\ge0`$ on $`ℝ`$ with $`\int\mu=1`$, all $`\lambda,\kappa,t\inℝ`$ and all $`N\ge1`$ the function
```math
Q(x)=\int_S\tau(y)e(\lambda\beta(y))\,e(\kappa(x+y))\,\mu(x+y)\,dy
```
satisfies
```math
\Bigl(\int_{|k|\ge N}|\hat Q(k)|^2dk\Bigr)^{1/2}\le\epsilon_N+\|\tau\|_\infty\Bigl(\int_S\|\mu(\cdot+\beta(y)-t)-\mu\|_{L^1(ℝ)}\,dy\Bigr)^{1/2}.\qquad(4.1)
```

*Proof.* By (W0) $`\omega=\tau1_S`$ has (K). *Step 1.* We show
```math
\epsilon_N:=\sup\Bigl\{\Bigl(\int_{|k|\ge N}|\widehat{T_\omega(f,g)}(k)|^2dk\Bigr)^{1/2}:\|f\|,\|g\|\le1\Bigr\}\longrightarrow0 .
```
Let $`f_i=f1_{[i,i+1)}`$, $`g_j=g1_{[j,j+1)}`$. There is an integer $`C`$ such that $`T_\omega(f_i,g_j)=0`$ for $`|i-j|>C`$ and $`T_\omega(f_i,g_j)`$ is supported in $`[i-C,i+C]`$. As $`T_\omega`$ commutes with simultaneous translations, (K) shows that the set of the functions $`T_\omega(f_i,g_j)(\cdot+i)`$, $`\|f_i\|,\|g_j\|\le1`$, $`i,j\inℤ`$, is relatively
compact in $`L^2(ℝ)`$. So $`\int_{|k|\ge N}|\widehat{T_\omega(f_i,g_j)}|^2dk\le\epsilon_N'^2\|f_i\|^2\|g_j\|^2`$ with $`\epsilon'_N\to0`$, and $`\sum_{|i-j|\le C}\|f_i\|\|g_j\|\le(2C+1)\|f\|\|g\|`$. So $`\epsilon_N\le(2C+1)\epsilon'_N`$.

*Step 2.* Let $`P=\mu^{1/2}`$, $`f(u)=e(\lambda u)P(u-t)`$, $`g=e((\kappa-\lambda)\cdot)P`$. These are unit vectors, and
```math
T_\omega(f,g)(x)=\int_S\tau(y)e(\lambda\beta(y))e(\kappa(x+y))P(x+y+\beta(y)-t)P(x+y)\,dy .
```
By Cauchy–Schwarz in $`y`$ and $`|\sqrt a-\sqrt b|^2\le|a-b|`$
```math
\|T_\omega(f,g)-Q\|^2\le\|\tau\|_\infty^2\int\!\!\int_S|P(x+y+\beta(y)-t)-P(x+y)|^2dy\,dx\le\|\tau\|_\infty^2\int_S\|\mu(\cdot+\beta(y)-t)-\mu\|_{L^1}dy .
```
With Step 1 this proves (4.1). $`\square`$

*Discussion.* $`|\hat Q(k)|=|\hat\mu(k-\kappa)|\,|\int_S\tau(y)e(\lambda\beta(y)+ky)dy|`$. The condition $`(*)_1`$ says that the Fourier coefficients of $`\tau1_Se(\lambda\beta)`$ at high frequencies are small one by one. (4.1) says more: they are small in the square mean over the set of all $`k`$ for which $`\hat\mu(k-\kappa)`$ is not small, for every density
$`\mu`$ that is almost invariant under the translations $`\beta(y)-t`$, $`y\in S`$. For such $`k`$ one has $`e((k-\kappa)(\beta(y)-t))\approx1`$ for most $`y\in S`$. This is what happens in v1, Theorem B: there $`S=E\cap J`$ with a short interval $`J`$, $`\mu`$ is the comb $`D_k^2`$ of v1, Section 3.3 (period $`1/q_k`$), cut to an interval of length $`|J|`$ and normalized,
$`\kappa=0`$, $`\lambda=r_k`$, and $`e(r_k\beta(y))\approx c_k(q_ky)`$ on $`E`$, where $`c_k`$ has Fourier coefficients $`\le p_k^{-1/2}`$. The left side of (4.1) is $`\ge c|J|^{1/2}`$ for $`k`$ large (depending on $`N,J`$), and the last term is $`O(|J|)`$, because $`\beta`$ varies by $`O(|J|^2)`$ on $`E\cap J`$. For small $`|J|`$ this contradicts (4.1), and (K) fails.

### 4.2 The obstacle

I could not find a necessary and sufficient condition for (K) on E<sub>s</sub> that is really simpler than (K) itself or than Wang's window test (his Theorem 1.2, (1.7), which by Theorem E is needed only for the weight $`\tau1_{E_s}`$; he states it for smooth $`\tau`$, but his Section 4 uses about the weight only that it is bounded with compact support and vanishes off $`E_1`$). *(Added on 30 December 2026: a condition on the measures of explicit sets is in `NOTE-SLOPE-1-CRITERION.md`, Theorem A.)* The precise point where the method of S0 stops is the following. In the notation of S0, and after the reflection $`y\mapsto-y`$ of Section 2 (which I do not write), let
```math
\Lambda(F,G,H)=\int\!\!\int_SF(x+\beta(y))G(x+y)H(x)\,dy\,dx .
```
By Step 1 of the proof of Proposition F and by the argument of Section 2, (K) for the slope 1 means that $`\Lambda(F,G,H)`$ is small, uniformly for unit vectors $`F,H`$, when $`\hat G=0`$ on $`(-N,N)`$: here $`G`$ is the test function and $`F,H`$ are the two inputs. In S0 the smallness of $`\int_Se(\lambda\beta)`$ for large $`|\lambda|`$ was used to show that extremal $`F`$ and $`H`$ are limits of *bounded* functions (S0, Lemma 4.2); only for
such functions the analysis by frequency windows (S0, Rules 1–3) is available. On E<sub>s</sub> this smallness fails for every subset of positive measure, and the conclusion fails too: in v1, Theorem B, the inputs that violate (K) ($`F_k`$, $`G_k`$ in v1, Section 3.3) are concentrated on the $`1/(q_kK_k)`$-neighbourhood of $`\frac1{q_k}ℤ`$. In general $`F`$ and $`H`$ can concentrate near finite sets $`A`$ of real numbers
that are almost invariant under many translations $`\beta(y)`$, $`y\in S`$, and (K) becomes a statement about the norms of the operators
```math
(a_jS_{t_j}):\quad F\mapsto\sum_ja_j(x)F(x+t_j),\qquad a_j(x)=\int_{S_j}G(x+y)dy,\quad S_j=\{y\in S:\beta(y)\approx t_j\},
```
on $`\ell^2`$ of the countable group generated by the $`t_j`$ (in general of infinite rank), for all high-frequency $`G`$: roughly speaking, these norms are not small when, on some almost invariant finite sets, the coefficients $`a_j(x)`$ correlate with functions of the form $`\overline{F(x+t_j)H(x)}`$. Two natural attempts to simplify this do not help. Restricting to non-negative inputs
is no restriction at all, since every $`f\in L^2`$ is a combination of four non-negative functions of norm $`\le\|f\|`$. Restricting to inputs $`e(\lambda\,\cdot)\mu^{1/2}`$ with almost invariant $`\mu`$ gives the necessary condition of Proposition F; I do not know whether it is sufficient. $`(*)^S`$ is not sufficient, by v1, Theorem B; and no condition of the form
"$`\int_S\tau e(\lambda_j\beta+m_jy)dy\to0`$ for all sequences of a fixed class" is equivalent to (K) for all maps (proof in `AUDIT-SLOPE-1.md`, F1).

## 5. What this does and does not settle

*Settled.* (a) Decay at the slope 1: (D<sub>1</sub>) and (D<sub>2</sub>) for $`\tau1_{E_1}`$ are equivalent to $`(**)_1`$ (Corollary D.1). With v1 and S0 this gives the answer for the decay properties for every smooth map: (1.3) and $`(**)_a`$ for all $`a\in𝒜`$ (Corollary D.2). All decay statements are qualitative; no rate is obtained. (b) (K) for every smooth map with $`|E_s|=0`$: (1.3) and $`(*)_a`$ for all $`a\in𝒜`$ (Corollary E.1). (c) For all
smooth maps, (K) is reduced to the weight $`\tau1_{E_s}`$, where E<sub>s</sub> is the part of $`E_1`$ on which the image of Lebesgue measure under $`\alpha(y)-y`$ is continuous and has no Rajchman part.

*Not settled.* A simple necessary and sufficient condition for (K) of $`\tau1_{E_s}`$ when $`|E_s|>0`$. *(Added on 30 December 2026: see `NOTE-SLOPE-1-CRITERION.md`, Theorem A, for a necessary and sufficient condition.)* Known there: $`(*)^{E_s}`$ is necessary and not sufficient (v1, Theorem B); the inequality of Proposition F is necessary; Wang's window test is necessary and sufficient but not explicit. Both cases occur: $`\tau1_{E_s}`$ does not have (K) in v1, Theorem B, and there are maps with $`|E_s|=|E_1|>0`$ for which it has (K) (`AUDIT-SLOPE-1.md`, Section 7). So the condition on E<sub>s</sub> in Corollary E.1 cannot be replaced by $`|E_s|=0`$.

*New and known.* Theorem D is a change of variables from S0, Theorem C' (the change of variables is already in v1, Section 5, item 5, and the audit of S0, Section 4(h), derives from it that $`(**)_1`$ implies decay for $`\tau1_{E_1}`$). Theorem E combines Theorem D with a standard exhaustion argument for Rajchman measures. That (K) implies the equivalence of (D<sub>1</sub>) with the Rajchman property of the image of $`|\tau|dy`$ under $`\alpha(y)-y`$ is stated by Wang (Proposition 2.1 of Hexagon 2612.09441v1); Theorem E(iii) is consistent with it. Corollaries D.2 and
E.1 depend, through v1, Corollary 1.4, on Wang's Theorems 1.1, 1.2 and Proposition 2.1 (unrefereed). `AUDIT-SLOPE-1.md`, Section 4, proves both corollaries without any result of Wang.
