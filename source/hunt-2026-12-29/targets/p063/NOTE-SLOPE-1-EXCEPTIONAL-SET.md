*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). Another AI agent audited this text in a hostile way (`AUDIT-SLOPE-1-EXCEPTIONAL-SET.md`: valid with minor fixes). Its findings F1, F2 and F3 and its remarks I3, I4 and I5 are carried out, in Sections 1.3, 1.4, 1.5, 2, 5.1, 7 and 8. They concern sentences outside the proofs; no theorem was changed. The text was finished before the criterion in `NOTE-SLOPE-1-CRITERION.md` was found. This criterion characterizes the property (K) on E<sub>s</sub> for all smooth maps; dated additions in italics in Sections 1.1 and 7 say so. The question at the end of Section 7 is still open. Two programs of the author illustrate Lemma 2 and Lemma 7; no proof uses them (`checks/exceptional-set`). No agent that was given only the statements has proved the results of this text again. The text is not refereed, and no human has checked it. The line numbers in the audit refer to the text without this heading (two lines less). sha256 of the audited version: b821ca6c18707185ea9c826895b0d9b897eac96de89b0d5baea80e05ab7f72f3.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# P063, slope 1: the property (K) on the exceptional set E<sub>s</sub>

*30 December 2026. This text continues `NOTE.md` ("v1"), `NOTE-SLOPE-0.md` ("S0") and `NOTE-SLOPE-1.md` ("S1"); "the audit of S1" is `AUDIT-SLOPE-1.md`. It is self-contained; v1 and S1 are quoted by number only where the results are applied to smooth maps α and weights τ.*

## 1. Results

### 1.1 Setting

$`e(t)=e^{2\pi it}`$, $`\hat F(\xi)=\int F(u)e(-\xi u)du`$, $`\|\cdot\|`$ is the norm of $`L^2(ℝ)`$, $`|t|_{𝕋}`$ is the distance of t to $`ℤ`$, $`\{t\}=t-\lfloor t\rfloor`$. A *unit vector* is an element of $`L^2(ℝ)`$ of norm $`\le1`$. "$`\hat h=0`$ off B" means: a.e. on $`ℝ\setminus B`$. C denotes constants whose dependence is stated.

*Notation from v1 and S1.* For $`\alpha\in C^\infty(ℝ)`$, $`\tau\in C_c^\infty(ℝ)`$ let $`U=\{\tau\ne0\}`$, $`E_a=\{y\in U:\alpha'(y)=a\}`$, $`𝒜=\{a:|E_a|>0\}`$. We write (X) for condition (1.3) of v1: *for no real $`c,A,B`$ with $`cAB\ne0`$ the relation $`e^{c\alpha(y)}=Ae^{cy}+B`$ holds on a subset of U of positive measure.* $`(*)_a`$ is the condition $`\sup_{\lambda\inℝ}|\int_{E_a}\tau(y)e(\lambda(\alpha(y)-y)+my)dy|\to0`$ as $`|m|\to\infty`$. By S1, Theorem E, $`E_1=E_d\cup E_R\cup E_s`$: on $`E_d`$ the function $`\alpha(y)-y`$ has countably many values, the image of $`|\tau|1_{E_R}dy`$ under $`\alpha(y)-y`$ is a Rajchman measure, and E<sub>s</sub> is the rest, on which no level set of $`\alpha(y)-y`$ and no part with a Rajchman image has positive measure. S1, Corollary E.1, says: τ has (K) if and only if (X) holds, $`(*)_a`$ holds for all $`a\in𝒜`$, and $`\tau1_{E_s}`$ has (K). This text is about the last condition. *(Added on 30 December 2026: for all smooth maps the last condition is equivalent to the condition (G)$`_{E_s}`$ in `NOTE-SLOPE-1-CRITERION.md`, Theorem A, which was found after this text.)*

On $`E_s\subset E_1`$ only the function $`\beta(y)=\alpha(y)-y`$ counts. So let β be a bounded measurable function and $`w\in L^2(ℝ)`$ with compact support, and put
```math
T_w(f,g)(x)=\int w(y)f(x+y+\beta(y))g(x+y)dy,\qquad\Lambda^w(f,g,h)=\int T_w(f,g)h\,dx=\iint w(y)f(z+\beta(y))g(z)h(z-y)\,dy\,dz .\qquad(1.1)
```
For $`F\in L^2(ℝ^2)`$ Cauchy–Schwarz gives
```math
\Bigl|\iint F(y,z)g(z)h(z-y)\,dy\,dz\Bigr|\le\|F\|_{L^2(ℝ^2)}\|g\|\|h\| .\qquad(1.2)
```
In particular $`|\Lambda^w(f,g,h)|\le\|w\|\|f\|\|g\|\|h\|`$. We say that w *has (K)* if $`\{T_w(f,g)|_{[0,1]}:f,g\text{ unit vectors}\}`$ is relatively compact in $`L^2[0,1]`$. Let
```math
\mathrm{tail}_w(N)=\sup\{|\Lambda^w(f,g,h)|:f,g,h\text{ unit vectors},\ \hat h=0\text{ on }(-N,N)\}.
```

**Lemma 1.** (i) w has (K) if and only if $`\mathrm{tail}_w(N)\to0`$ as $`N\to\infty`$. (ii) $`|\mathrm{tail}_w(N)-\mathrm{tail}_{w'}(N)|\le\|w-w'\|`$. (iii) If w has (K), then so has every $`w'\in L^2(ℝ)`$ which vanishes a.e. on $`\{w=0\}`$. (iv) If $`w=\sum_jw1_{P_j}`$ for a countable measurable partition $`(P_j)`$ of $`ℝ`$, then w has (K) if and only if all $`w1_{P_j}`$ have (K).

By (iii), (K) depends only on β and on the set $`\{w\ne0\}`$. For a bounded measurable set E we say that **(K)$`_E`$ holds** if $`1_E`$ has (K), equivalently, if all $`w\in L^2`$ with $`w=0`$ off E have (K). So $`\tau1_{E_s}`$ has (K) if and only if (K)$`_{E_s}`$ holds, and by (iv) it suffices to look at subsets of intervals of length 1.

### 1.2 A sufficient condition for all maps

For $`W>0`$, a measurable set $`B\subset(-W,W)`$ and $`a\inℤ`$ let
```math
N_{B,W}(a;w)=\sup\{|\Lambda^w(f,g,h)|:\ f,g,h\text{ unit vectors},\ \hat f=0\text{ off }[aW,(a+1)W),\ \hat h=0\text{ off }B\}.
```

**Theorem 1.** Let β be bounded and measurable, $`w\in L^2(ℝ)`$ with compact support, $`N>0`$. Let $`B_l\subset(-W_l,W_l)`$ be countably many disjoint measurable sets which cover $`\{|\xi|\ge N\}`$. Then
```math
\mathrm{tail}_w(N)\le\sqrt3\,\sup_{\kappa\inℝ}\Bigl(\sum_lN_{B_l,W_l}(\lfloor\kappa/W_l\rfloor;w)^2\Bigr)^{1/2}.\qquad(1.3)
```
For a single set $`B\subset(-W,W)`$: $`\ \sup\{|\Lambda^w(f,g,h)|:f,g,h\text{ unit vectors},\hat h=0\text{ off }B\}\le\sqrt3\sup_aN_{B,W}(a;w)`$.

So the output frequencies can be tested block by block, and for each frequency κ of f the contributions of the blocks add up only in $`\ell^2`$. There is no loss over scales. This makes the criteria below exact.

### 1.3 Sums of equidistributed step functions: an exact criterion

**Definition (class 𝒮).** $`\beta:[0,1)\to[0,\infty)`$ is of class 𝒮 if $`\beta=\sum_{l\ge1}\varphi_l`$, and if there are positive integers $`m_l,n_l,Q_l`$ (put $`n_0=Q_0=1`$), numbers $`\omega_l>0`$, a constant $`C_0\ge1`$ and probability measures $`\nu_l`$ with finite support in $`Q_l^{-1}ℤ\cap[0,\omega_l]`$, such that for all $`l\ge1`$:

* (S1) $`\varphi_l`$ has values in $`Q_l^{-1}ℤ\cap[0,\omega_l]`$ and is constant on each interval $`[\frac i{n_l},\frac{i+1}{n_l})`$; $`\ n_{l-1}\mid m_l\mid n_l`$ and $`Q_{l-1}\mid Q_l`$;
* (S2) for every interval $`J=[\frac i{m_l},\frac{i+1}{m_l})\subset[0,1)`$: $`\ \sum_v\bigl||\{y\in J:\varphi_l(y)=v\}|-\nu_l(\{v\})|J|\bigr|\le2^{-l}|J|`$;
* (S3) $`n_{l-1}/m_l+n_l\omega_l+Q_{l-1}\omega_l\le C_04^{-l}`$.

So $`\beta_{l-1}:=\varphi_1+\dots+\varphi_{l-1}`$ ($`\beta_0=0`$) is a step function on the mesh $`1/n_{l-1}`$ with values in $`Q_{l-1}^{-1}ℤ`$, and on each much shorter interval of length $`1/m_l`$ the next increment $`\varphi_l`$ is distributed with the law $`\nu_l`$. As $`n_l`$ and $`Q_l`$ do not decrease, (S3) gives $`\omega_i\le C_04^{-i}/\max(n_l,Q_{l-1})`$ for $`i\ge l`$, hence
```math
\max(n_l,Q_{l-1})\sum_{i\ge l}\omega_i\le2C_04^{-l}.\qquad(1.4)
```
In particular $`Q_{l}\beta\inℤ+[0,C_04^{-l}]`$, so $`e(Q_l\beta)\to1`$ uniformly. For such maps no part of positive measure has a Rajchman image. So, if moreover all level sets of β are null sets, they belong to the exceptional case: $`E_1=E_s`$ up to null sets.

For $`k\inℝ`$ let
```math
\mu_l(k)=\int e(kv)\,d\nu_l(v),\qquad\sigma_l(k)=(1-|\mu_l(k)|^2)^{1/2}=\|e(k\,\cdot)-\mu_l(k)\|_{L^2(\nu_l)},\qquad\gamma_{l,k}(y)=e(k\varphi_l(y))-\mu_l(k),
```
and for $`w\in L^2(ℝ)`$ with $`w=0`$ off $`[0,1)`$ and $`k\in Q_{l-1}ℤ`$ let
```math
N_l(k;w)=\sup_{f,g\text{ unit vectors}}\Bigl\|\int w(y)\,\gamma_{l,k}(y)\,f(\,\cdot+y+\beta_{l-1}(y))\,g(\,\cdot+y)\,dy\Bigr\| .\qquad(1.5)
```
This is the norm of one operator of the same form as T: the map is the step function $`\beta_{l-1}`$, which has finitely many values, and the weight is w times the fluctuation of *one character of one increment*. Since $`\varphi_l\in Q_l^{-1}ℤ`$, only the $`Q_l/Q_{l-1}`$ numbers $`k\in\{0,Q_{l-1},2Q_{l-1},\dots\}`$ with $`k<Q_l`$ matter. Consider also the condition

* (N) (*no rare values*) there is $`C_*`$ with $`\|e(k\,\cdot)-\mu_l(k)\|_{L^4(\nu_l)}\le C_*\sigma_l(k)`$ for all $`l\ge1`$, $`k\in Q_{l-1}ℤ`$.

(N) holds with $`C_*=p_0^{-1/4}`$ if $`\nu_l(\{v\})\ge p_0>0`$ for all l and all v in the support of $`\nu_l`$. It can also hold with unbounded numbers of values (Lemma 2).

**Theorem 2.** Let β be of class 𝒮 and let $`E\subset[0,1)`$ be measurable.

(i) If (K)$`_E`$ holds, then
```math
\lim_{l\to\infty}\ \sup_{k\in Q_{l-1}ℤ}N_l(k;1_E)=0 .\qquad(1.6)
```
(ii) If (N) holds, then (K)$`_E`$ is equivalent to (1.6).

(iii) (Without (N).) If $`\sup\{N_l(k;1_{[0,1)})/\sigma_l(k):k\in Q_{l-1}ℤ,\ \sigma_l(k)>0\}\to0`$ as $`l\to\infty`$, then (K)$`_{[0,1)}`$ holds, and hence (K)$`_E`$ for every E.

So under (N), (K)$`_E`$ fails if and only if there are $`c>0`$, $`l_n\to\infty`$, $`k_n\in Q_{l_n-1}ℤ`$ and unit vectors $`f_n,g_n`$ with
```math
\Bigl\|\int_E\bigl(e(k_n\varphi_{l_n}(y))-\mu_{l_n}(k_n)\bigr)f_n(\,\cdot+y+\beta_{l_n-1}(y))\,g_n(\,\cdot+y)\,dy\Bigr\|\ge c .
```

### 1.4 Periodic increments: a criterion in terms of α and the numbers p<sub>l</sub>, q<sub>l</sub>

**Definition (class 𝒫).** β is of class 𝒫 if it is of class 𝒮 with $`m_l=q_l`$, $`n_l=p_lq_l`$ (p<sub>l</sub>, q<sub>l</sub> positive integers) and
```math
\varphi_l(y)=\lambda_l\bigl(\lfloor p_l\{q_ly\}\rfloor\bigr),\qquad\lambda_l:\{0,\dots,p_l-1\}\to Q_l^{-1}ℤ\cap[0,\omega_l],
```
where $`\nu_l`$ is the distribution of $`\lambda_l(i)`$ for i uniformly distributed in $`\{0,\dots,p_l-1\}`$. (Then $`\varphi_l`$ has the period $`1/q_l`$, and the left side of (S2) is 0.) Consider the conditions

* (P1) $`\eta_l\to0`$, where $`\eta_l`$ is the supremum over $`k\in Q_{l-1}ℤ`$ and $`j\not\equiv0`$ mod $`p_l`$ of $`\Bigl|\frac1{p_l}\sum_{i\bmod p_l}e\bigl(k(\lambda_l(i+j)-\lambda_l(i))\bigr)-|\mu_l(k)|^2\Bigr|`$ ($`i+j`$ is reduced mod $`p_l`$);
* (P2) $`\liminf_{l\to\infty}\sup_{k\in Q_{l-1}ℤ}\sigma_l(k)>0`$.

**Theorem 3.** Let β be of class 𝒫 with (N), (P1), (P2), and let $`E\subset[0,1)`$ be measurable. Then
```math
\text{(K)}_E\iff\lim_{l\to\infty}\ \sup_{\theta\inℝ}\bigl|\{y\in E:\ |q_l\beta(y)-\theta|_{𝕋}\le1/p_l\}\bigr|=0 .\qquad(1.7)
```

If $`\alpha(y)=y+\beta(y)`$ on E, the right side is a condition on α: the image of $`1_Edy`$ under $`q_l(\alpha(y)-y)`$ mod 1 gives little mass to every arc of length $`2/p_l`$. The proof shows that "⇒" needs only (P2), and "$`\Leftarrow`$" only (N) and (P1).

**Lemma 2 (squares).** Let $`p_l`$ be odd primes with $`p_l\to\infty`$, $`r_l`$ positive integers, $`Q_l=r_lp_l`$, $`\omega_l=1/r_l`$, $`Q_{l-1}\mid r_l`$, and $`\lambda_l(i)=\dfrac{i^2\bmod p_l}{r_lp_l}`$. Then (N), (P1), (P2) hold.

These are the increments of v1, Theorem B. The next result shows that both cases of (1.7) occur, for the same primes and the same patterns.

**Corollary 4 (two smooth maps).** Let $`p_1<p_2<\dots`$ be primes with $`p_l\ge16^l`$ and $`v_l(y)=\lfloor p_l\{q_ly\}\rfloor^2\bmod p_l`$. One can choose integers $`q_l,r_l`$ in two ways, $`(q_l^\pm,r_l^\pm)`$, such that there are $`\alpha_\pm\in C^\infty(ℝ)`$ and compact sets $`E_\pm\subset(0,1)`$, $`|E_\pm|\ge\frac12`$, with $`\alpha_\pm(y)=y+\sum_lv_l^\pm(y)/(r_l^\pm p_l)`$ on $`E_\pm`$, and such that for every $`\tau\in C_c^\infty((0,1))`$ with $`|E_\pm\cap\{\tau\ne0\}|>0`$ the following is true. For both maps $`𝒜=\{1\}`$, $`E_1=E_s=E_\pm\cap\{\tau\ne0\}`$ up to null sets, and (X) and $`(*)_1`$ hold. For $`\alpha_+`$ the property (K) holds. For $`\alpha_-`$ it fails.

$`\alpha_-`$ is the map of v1, Theorem B: there $`r_{l-1}p_{l-1}\mid q_l`$, so $`q_l\beta_{l-1}\inℤ`$, and the supremum in (1.7) equals $`|E|`$ for all l. For $`\alpha_+`$ one has $`q_l\beta_{l-1}\equiv v_{l-1}/p_{l-1}`$ mod 1, and the supremum is $`O(1/p_{l-1})`$.

### 1.5 Tests on bounded ranges of output frequencies do not suffice in general

**Theorem 5.** For every increasing function $`\Psi:[1,\infty)\to[1,\infty)`$ there are $`\alpha\in C^\infty(ℝ)`$ and a compact set $`E\subset(0,1)`$, $`|E|\ge\frac12`$, such that for every $`\tau\in C_c^\infty(ℝ)`$ with $`|E\cap\{\tau\ne0\}|>0`$, with $`w=\tau1_{E_1}`$: $`𝒜=\{1\}`$, $`E_1=E_s=E\cap\{\tau\ne0\}`$ up to null sets, (X) and $`(*)_1`$ hold, and
```math
\sup\bigl\{|\Lambda^w(f,g,h)|:\ f,g,h\text{ unit vectors},\ \hat h=0\text{ off }\{N\le|\xi|\le\Psi(N)\}\bigr\}\to0\qquad(N\to\infty),\qquad(1.8)
```
but τ does not have (K).

By (W1) of v1 the same is then true for $`w=\tau`$. So, whatever function Ψ is fixed in advance, (K) is not equivalent to the condition that the suprema over the windows $`[N,\Psi(N)]`$ of output frequencies tend to 0, even if (X) and $`(*)_1`$ are assumed. In the example more and more scales, each with a contribution tending to 0, add up. Its β is of class 𝒫 and satisfies (1.6), so (N) cannot be omitted in Theorem 2(ii).

## 2. Proof of Lemma 1 and Theorem 1

**Lemma 1.** (ii) is (1.2). In (i), (iii), (iv) let $`w=0`$ off a bounded interval I, and let $`A\ge1`$ be an integer with $`|y|+|\beta(y)|\le A`$ on I. $`P_N`$ is the orthogonal projection of $`L^2(ℝ)`$ onto the functions with frequencies in $`[-N,N]`$.

(i) *Let $`\mathrm{tail}_w(N)\to0`$.* For unit vectors $`f,g`$ we have $`\|T_w(f,g)\|\le\|w\|`$ and $`\|T_w(f,g)-P_NT_w(f,g)\|\le\mathrm{tail}_w(N)`$ by duality. The operator $`F\mapsto1_{[0,1]}P_NF`$ is a Hilbert–Schmidt operator on $`L^2(ℝ)`$. So for every N the set $`\{T_w(f,g)|_{[0,1]}\}`$ lies in the $`\mathrm{tail}_w(N)`$-neighbourhood of a relatively compact set. Hence it is totally bounded.

*Let w have (K).* Let $`𝒦`$ be the closure of $`\{1_{[0,1)}T_w(f,g):f,g\text{ unit vectors}\}`$ in $`L^2(ℝ)`$; it is compact. $`T_w`$ commutes with simultaneous translations of $`f,g`$, and $`T_w(f,g)`$ on $`[j,j+1)`$ depends only on the restrictions of $`f,g`$ to $`[j-A,j+A+1)`$. Let $`a_j,b_j`$ be the norms of these restrictions. Then
$`1_{[j,j+1)}T_w(f,g)=a_jb_j\,u_j(\cdot-j)`$ with $`u_j\in𝒦`$, and $`\sum_ja_jb_j\le2A+1`$ for unit vectors $`f,g`$. If h is a unit vector and $`\hat h=0`$ on $`(-N,N)`$, then
```math
|\Lambda^w(f,g,h)|=\Bigl|\sum_ja_jb_j\int u_j(x-j)h(x)dx\Bigr|\le(2A+1)\sup_{u\in𝒦}\|u-P_Nu\| ,
```
and this tends to 0 as $`N\to\infty`$, because $`𝒦`$ is compact.

(iii) Since $`e(\xi y)=e(\xi z)e(-\xi(z-y))`$, we have $`\Lambda^{we(\xi\cdot)}(f,g,h)=\Lambda^w(f,e(\xi\cdot)g,e(-\xi\cdot)h)`$, so $`\mathrm{tail}_{we(\xi\cdot)}(N)\le\mathrm{tail}_w(N-|\xi|)`$ for $`N>|\xi|`$. By (i), $`wm`$ has (K) for all finite sums $`m=\sum_jc_je(\xi_j\cdot)`$, $`\xi_j\inℝ`$. These m are dense in $`L^2(|w|^2dy)`$. If $`w'\in L^2`$ vanishes where $`w=0`$, then $`w'/w\in L^2(|w|^2dy)`$ (put $`0/0=0`$), so $`w'`$ is a limit in $`L^2(ℝ)`$ of functions $`wm`$. By (ii) and (i) $`w'`$ has (K).

(iv) "⇒" is (iii). If all $`w1_{P_j}`$ have (K), then so do the finite sums, and these converge to w in $`L^2`$; use (ii). □

**Theorem 1.** Let $`f,g,h`$ be unit vectors, first $`\hat h=0`$ off $`B\subset(-W,W)`$. Let $`f=\sum_af_a`$, $`\hat f_a=\hat f1_{[aW,(a+1)W)}`$. The function $`z\mapsto\int w(y)f_a(z+\beta(y))h(z-y)dy`$ has its frequencies in $`[aW,(a+1)W)+(-W,W)\subset((a-1)W,(a+2)W)`$. So $`\Lambda^w(f_a,g,h)=\Lambda^w(f_a,g_a,h)`$, where $`g_a`$ is the part of g with frequencies in $`-((a-1)W,(a+2)W)`$, and $`\sum_a\|g_a\|^2\le3`$. Hence
```math
|\Lambda^w(f,g,h)|\le\sum_aN_{B,W}(a;w)\|f_a\|\|g_a\|\|h\|\le\sqrt3\,\|h\|\Bigl(\int|\hat f(\kappa)|^2N_{B,W}(\lfloor\kappa/W\rfloor;w)^2d\kappa\Bigr)^{1/2}.\qquad(2.1)
```
This proves the last statement. In general let $`\hat h=0`$ on $`(-N,N)`$ and $`h=\sum_lh_l`$, $`\hat h_l=\hat h1_{B_l}`$. The sum converges in $`L^2`$, so $`\Lambda^w(f,g,h)=\sum_l\Lambda^w(f,g,h_l)`$. By (2.1) for $`h_l`$, $`B_l`$, $`W_l`$ and Cauchy–Schwarz in l,
```math
|\Lambda^w(f,g,h)|\le\sqrt3\Bigl(\sum_l\|h_l\|^2\Bigr)^{1/2}\Bigl(\int|\hat f(\kappa)|^2\sum_lN_{B_l,W_l}(\lfloor\kappa/W_l\rfloor;w)^2d\kappa\Bigr)^{1/2},
```
which gives (1.3). □

**Remark.** Inserting $`f(z+\beta(y))=\int\hat f(\kappa)e(\kappa z+\kappa\beta(y))d\kappa`$ and the same for h one gets
```math
\Lambda^w(f,g,h)=\iint\hat f(\kappa)\hat h(\xi)\hat g(-\kappa-\xi)\hat u_\kappa(\xi)\,d\kappa\,d\xi,\qquad \hat u_\kappa(\xi)=\int w(y)e(\kappa\beta(y)-\xi y)dy .\qquad(2.2)
```
By Cauchy–Schwarz $`N_{B,W}(a;w)^2\le\sup_{aW\le\kappa<(a+1)W}\int_B|\hat u_\kappa|^2`$. On the other hand $`\sum_l\int_{B_l}|\hat u_\kappa|^2\le\|w\|^2`$ for every single κ. So one can hope for (K) when the norms $`N_{B_l,W_l}`$ gain a factor $`o(1)`$ over these trivial bounds. Lemma 5(c) makes this precise for the class 𝒮. (Of this remark only formula (2.2) is used below, in Section 6.1.)

## 3. Class 𝒮: proof of Theorem 2

### 3.1 Step functions against high and low frequencies

**Lemma 3.** Let $`F\in L^2(ℝ^2)`$, and let $`g,h`$ be unit vectors.

(i) Let $`n\ge1`$ be an integer, $`A\ge n`$, let $`F(\cdot,z)`$ be constant on the intervals $`[\frac in,\frac{i+1}n)`$ for a.e. z, and let $`\hat h=0`$ on $`(-A,A)`$. Then $`\bigl|\iint F(y,z)g(z)h(z-y)dydz\bigr|\le(n/A)^{1/2}\|F\|`$.

(ii) Let $`m\ge1`$ be an integer, $`A>0`$, let $`F(y,z)=0`$ for $`y\notin[0,1)`$, and let $`F(\cdot,z)`$ be constant on the intervals $`J=[\frac im,\frac{i+1}m)`$ for a.e. z. Let ψ be measurable, $`|\psi|\le2`$, $`|\int_J\psi|\le\delta|J|`$ for all these $`J\subset[0,1)`$, and let $`\hat h=0`$ off $`[-A,A]`$. Then $`\bigl|\iint F(y,z)\psi(y)g(z)h(z-y)dydz\bigr|\le(\delta+4A/m)\|F\|`$.

*Proof.* (i) If $`s=\sum_is_i1_{[i/n,(i+1)/n)}\in L^2(ℝ)`$, then $`\hat s(\xi)=P(\xi)\frac{1-e(-\xi/n)}{2\pi i\xi}`$, $`P(\xi)=\sum_is_ie(-i\xi/n)`$, so $`|\hat s(\xi)|\le|P(\xi)|/(\pi|\xi|)`$. P has the period n and $`\int_0^n|P|^2=n\sum|s_i|^2=n^2\|s\|^2`$. Hence
```math
\int_{|\xi|\ge A}|\hat s|^2\le\frac{2n^2\|s\|^2}{\pi^2}\sum_{j\ge0}\frac1{(A+jn)^2}\le\frac{2n^2\|s\|^2}{\pi^2}\Bigl(\frac1{A^2}+\frac1{nA}\Bigr)\le\frac nA\|s\|^2 .\qquad(3.1)
```
For fixed z the function $`y\mapsto h(z-y)`$ has no frequencies in $`(-A,A)`$. So by (3.1) $`|\int F(y,z)h(z-y)dy|\le(n/A)^{1/2}\|F(\cdot,z)\|\|h\|`$. Multiply by $`|g(z)|`$ and integrate.

(ii) For $`y\in J`$ let $`\bar h(y,z)`$ be the mean of $`h(z-\cdot)`$ over J. Then $`|\int_JF(y,z)\psi(y)\bar h(y,z)dy|\le\delta|J||F(J,z)||\bar h(J,z)|\le\delta(\int_J|F(y,z)|^2dy)^{1/2}(\int_J|h(z-y)|^2dy)^{1/2}`$; sum over J. By Poincaré's inequality on the intervals J and $`\|h'\|\le2\pi A\|h\|`$ we have $`\|h(z-\cdot)-\bar h(\cdot,z)\|\le\frac1{\pi m}\|h'\|\le\frac{2A}m`$. Hence $`|\int F(y,z)\psi(y)h(z-y)dy|\le(\delta+4A/m)\|F(\cdot,z)\|`$. Multiply by $`|g(z)|`$ and integrate. □

### 3.2 One scale, one character

In Sections 3.2 and 3.3 β is of class 𝒮. For $`l\ge1`$ put
```math
A_l=2^ln_{l-1},\qquad B_l=\{A_l\le|\xi|< A_{l+1}\},\qquad W_l=Q_{l-1}\lceil A_{l+1}/Q_{l-1}\rceil .
```
$`A_l`$ increases to ∞, because $`n_{l-1}\mid n_l`$. We have $`B_l\subset(-W_l,W_l)`$, $`W_l\in Q_{l-1}ℤ`$ and $`W_l\le2^{l+1}n_l+Q_{l-1}`$, so by (1.4)
```math
W_l\sum_{i\ge l}\omega_i\le C2^{-l} .\qquad(3.2)
```
For $`k\inℝ`$ let $`\mu_{>l}(k)=\prod_{i>l}\mu_i(k)`$; the product converges, since $`|1-\mu_i(k)|\le2\pi|k|\omega_i`$. *Admissible step function* means: a function w with $`w=0`$ off $`[0,1)`$ which is constant on the intervals $`[\frac i{n_{l_0}},\frac{i+1}{n_{l_0}})`$ for some $`l_0=l_0(w)`$. As $`n_l\to\infty`$ by (S3), these functions are dense in $`L^2(0,1)`$. In this section C depends only on $`C_0`$ (and on $`C_*`$, where (N) is used).

**Lemma 4.** Let w be an admissible step function, $`l>l_0(w)`$, $`k\in Q_{l-1}ℤ`$, and let $`f_0,g,h`$ be unit vectors with $`\hat f_0=0`$ off $`[0,W_l)`$ and $`\hat h=0`$ off $`B_l`$. Then
```math
\Bigl|\Lambda^w\bigl(e(k\,\cdot)f_0,\,e(-k\,\cdot)g,\,h\bigr)-\mu_{>l}(k)\iint w(y)\gamma_{l,k}(y)f_0(z+\beta_{l-1}(y))g(z)h(z-y)\,dy\,dz\Bigr|\le C2^{-l/2}\|w\| .
```

*Proof.* Let $`\beta_{>l}=\sum_{i>l}\varphi_i`$. Since $`k\beta_{l-1}(y)\inℤ`$,
```math
\Lambda^w(e(k\cdot)f_0,e(-k\cdot)g,h)=\iint w(y)e(k\varphi_l(y))e(k\beta_{>l}(y))f_0(z+\beta(y))g(z)h(z-y)\,dy\,dz .
```

*Step 1.* As $`\|f_0(\cdot+s)-f_0\|\le2\pi W_l|s|`$ and $`0\le\beta-\beta_{l-1}\le\sum_{i\ge l}\omega_i`$, we may replace $`f_0(z+\beta(y))`$ by $`f_0(z+\beta_{l-1}(y))`$. By (1.2) and (3.2) the error is at most $`C2^{-l}\|w\|`$.

*Step 2.* We replace $`e(k\beta_{>l}(y))`$ by $`\mu_{>l}(k)`$. Use Lemma 3(ii) with $`m=m_{l+1}`$, $`A=A_{l+1}`$, $`\psi=e(k\beta_{>l})-\mu_{>l}(k)`$ and $`F(y,z)=w(y)e(k\varphi_l(y))f_0(z+\beta_{l-1}(y))`$. F is constant in y on the mesh $`1/n_l`$, hence on the mesh $`1/m_{l+1}`$, and $`\|F\|\le\|w\|`$. We claim
```math
\Bigl|\int_J\psi\Bigr|\le2^{-l}|J|\qquad\text{for each interval }J=[\tfrac i{m_{l+1}},\tfrac{i+1}{m_{l+1}})\subset[0,1).\qquad(3.3)
```
Let $`\psi_L=\prod_{l<i\le L}e(k\varphi_i)`$, $`\psi_l=1`$, $`L\ge l`$. $`\psi_L`$ is constant on the mesh $`1/n_L`$, hence on each interval $`J'`$ of length $`1/m_{L+1}`$ of the corresponding grid, and by (S2) $`|\int_{J'}e(k\varphi_{L+1})-\mu_{L+1}(k)|J'||\le2^{-L-1}|J'|`$. J is a union of such intervals $`J'`$. So $`|\int_J\psi_{L+1}-\mu_{L+1}(k)\int_J\psi_L|\le2^{-L-1}|J|`$, and by induction $`|\int_J\psi_L-|J|\prod_{l<i\le L}\mu_i(k)|\le\sum_{l<i\le L}2^{-i}|J|`$. Let $`L\to\infty`$. This proves (3.3). By Lemma 3(ii) the error in Step 2 is at most $`(2^{-l}+4A_{l+1}/m_{l+1})\|w\|\le C2^{-l}\|w\|`$, because $`A_{l+1}/m_{l+1}=2^{l+1}n_l/m_{l+1}\le C_02^{-l-1}`$ by (S3).

*Step 3.* Now $`e(k\varphi_l)=\mu_l(k)+\gamma_{l,k}`$. The part with $`\mu_l(k)`$ is $`\mu_{>l}(k)\mu_l(k)\iint w(y)f_0(z+\beta_{l-1}(y))g(z)h(z-y)dydz`$. Here $`w(y)f_0(z+\beta_{l-1}(y))`$ is constant in y on the mesh $`1/n_{l-1}`$ (as $`l_0\le l-1`$), and $`\hat h=0`$ on $`(-A_l,A_l)`$. By Lemma 3(i) it is at most $`(n_{l-1}/A_l)^{1/2}\|w\|=2^{-l/2}\|w\|`$. □

**Lemma 5.** Let w be an admissible step function and $`l>l_0(w)`$.

(a) For $`a\inℤ`$ and $`k=aW_l`$: $`\ N_{B_l,W_l}(a;w)\le|\mu_{>l}(k)|\,N_l(k;w)+C2^{-l/2}\|w\|`$.

(b) For $`k\in Q_{l-1}ℤ`$: $`\ N_l(k;w)\le C\sup\{|\Lambda^w(f,g,h)|:f,g,h\text{ unit vectors},\hat h=0\text{ off }B_l\}+C2^{-l/2}\|w\|`$.

(c) Let $`L>l_0(w)`$, $`\rho\ge0`$, $`C'\ge0`$, and let $`N_l(k;w)\le\rho\,\sigma_l(k)+C'2^{-l/2}\|w\|`$ for all $`l\ge L`$ and $`k\in Q_{l-1}ℤ`$. Then $`\mathrm{tail}_w(A_L)\le C(\rho+(1+C')2^{-L/2}\|w\|)`$.

*Proof.* By duality $`N_l(k;w)`$ is the supremum of $`|\iint w(y)\gamma_{l,k}(y)f(z+\beta_{l-1}(y))g(z)h(z-y)dydz|`$ over unit vectors $`f,g,h`$ (put $`z=x+y`$ in (1.5)).

(a) If $`\hat f=0`$ off $`[aW_l,(a+1)W_l)`$, then $`f=e(k\cdot)f_0`$ with $`\hat f_0=0`$ off $`[0,W_l)`$. Apply Lemma 4 to $`f_0`$ and $`e(k\cdot)g`$.

(b) $`\gamma_{l,k}`$ depends only on k mod $`Q_l`$, so let $`0\le k<Q_l`$. By (1.4) $`|1-\mu_{>l}(k)|\le2\pi Q_l\sum_{i>l}\omega_i\le C4^{-l}`$, so $`|\mu_{>l}(k)|\ge\frac12`$ if $`l\ge l_1(C_0)`$. For $`l<l_1`$ the claim is trivial, because $`N_l(k;w)\le2\|w\|`$ by (1.2). Let $`l\ge l_1`$ and let $`f,g,h`$ be unit vectors. Split $`h=h'+h''+h'''`$ into the parts with frequencies in $`\{|\xi|<A_l\}`$, $`B_l`$, $`\{|\xi|\ge A_{l+1}\}`$.

*$`h'`$:* Lemma 3(ii) with $`m=m_l`$, $`A=A_l`$, $`F=w(y)f(z+\beta_{l-1}(y))`$, $`\psi=\gamma_{l,k}`$, $`\delta=2^{-l}`$ (by (S2)) gives a contribution $`\le(2^{-l}+4\cdot2^ln_{l-1}/m_l)\|w\|\le C2^{-l}\|w\|`$.

*$`h'''`$:* Lemma 3(i) with $`n=n_l`$, $`A=A_{l+1}`$, $`F=w(y)\gamma_{l,k}(y)f(z+\beta_{l-1}(y))`$ gives $`\le2(n_l/A_{l+1})^{1/2}\|w\|\le2\cdot2^{-l/2}\|w\|`$.

*$`h''`$:* Let $`f=\sum_af_a`$ as in the proof of Theorem 1 with $`W=W_l`$, and $`f_a=e(aW_l\cdot)f_a^\circ`$. Since $`aW_l\beta_{l-1}(y)\inℤ`$, $`f_a(z+\beta_{l-1}(y))=e(aW_lz)f_a^\circ(z+\beta_{l-1}(y))`$. As in the proof of Theorem 1, g can be replaced by $`g_a`$ in the term with $`f_a`$, $`\sum_a\|g_a\|^2\le3`$. So the contribution of $`h''`$ is $`\sum_a\iint w\gamma_{l,k}(y)f_a^\circ(z+\beta_{l-1}(y))\,[e(aW_lz)g_a(z)]\,h''(z-y)dydz`$. By Lemma 4 and $`|\mu_{>l}(k)|\ge\frac12`$ each term is at most $`2(S+C2^{-l/2}\|w\|)\|f_a\|\|g_a\|`$, where S is the supremum in (b). Sum over a by Cauchy–Schwarz.

(c) Let $`\kappa\inℝ`$, $`l\ge L`$, $`a=\lfloor\kappa/W_l\rfloor`$, $`k=aW_l`$. By (a) and the hypothesis, $`N_{B_l,W_l}(a;w)^2\le2\rho^2|\mu_{>l}(k)|^2\sigma_l(k)^2+C(1+C')^22^{-l}\|w\|^2`$. Put $`\mu_{>l-1}=\mu_l\mu_{>l}`$, so $`|\mu_{>l}|^2\sigma_l^2=|\mu_{>l}|^2-|\mu_{>l-1}|^2`$. Since $`|\kappa-k|\le W_l`$ and $`|\mu_i(\kappa)-\mu_i(k)|\le2\pi|\kappa-k|\omega_i`$, (3.2) gives
```math
|\mu_{>l}(k)|^2\sigma_l(k)^2\le|\mu_{>l}(\kappa)|^2-|\mu_{>l-1}(\kappa)|^2+C2^{-l}.
```
The sum of $`|\mu_{>l}(\kappa)|^2-|\mu_{>l-1}(\kappa)|^2`$ over $`L\le l\le M`$ is $`|\mu_{>M}(\kappa)|^2-|\mu_{>L-1}(\kappa)|^2\le1`$. Hence $`\sum_{l\ge L}N_{B_l,W_l}(\lfloor\kappa/W_l\rfloor;w)^2\le C\rho^2+C(1+C')^22^{-L}\|w\|^2`$ for all κ. The sets $`B_l`$, $`l\ge L`$, are disjoint and cover $`\{|\xi|\ge A_L\}`$. So (c) follows from Theorem 1. □

The telescoping sum in (c) is the reason why a gain at each single scale is enough: if the character $`e(\kappa\,\cdot)`$ is far from constant on many increments, then the later ones have already averaged out the earlier ones.

### 3.3 From absolute to relative bounds, and the proof of Theorem 2

**Lemma 6.** Let (N) hold, let w be an admissible step function, $`l>l_0(w)`$, and $`N_l^*=\sup_{k\in Q_{l-1}ℤ}N_l(k;w)`$. Then for $`0<t\le\frac12`$ and $`k\in Q_{l-1}ℤ`$
```math
N_l(k;w)\le\bigl(2N_l^*/t+Ct\|w\|\bigr)\sigma_l(k)+C2^{-l/2}\|w\| .
```

*Proof.* A consequence of (S2): if Δ is a function on $`Q_l^{-1}ℤ`$ with $`|\Delta|\le4`$, then, since $`|w|^2`$ is constant on the intervals J of (S2),
```math
\|w\,\Delta(\varphi_l)\|^2\le\|w\|^2\bigl(\|\Delta\|_{L^2(\nu_l)}^2+16\cdot2^{-l}\bigr).\qquad(3.4)
```
Let $`\sigma=\sigma_l(k)`$, $`\mu=\mu_l(k)`$, $`\nu=\nu_l`$. If $`\sigma\ge t/2`$, then $`N_l(k;w)\le N_l^*\le(2N_l^*/t)\sigma`$. If $`\sigma=0`$, then $`e(k\cdot)-\mu=0`$ ν-a.e. and $`N_l(k;w)\le\|w\gamma_{l,k}\|\le4\cdot2^{-l/2}\|w\|`$ by (1.2), (3.4).

Let $`0<\sigma<t/2`$. Then $`\sigma<\frac14`$ and $`|\mu|>0`$. Let $`n=\lfloor t/\sigma\rfloor\ge2`$; so $`n\sigma\le t`$ and $`1/n\le2\sigma/t`$. The idea is that the character $`e(nk\,\cdot)`$ has a fluctuation of size about $`n\sigma\approx t`$, and that $`n\gamma_{l,k}`$ is its linear part. Write $`\mu=|\mu|e(a)`$ and $`e(kv-a)=e(\zeta(v))`$ with $`\zeta(v)\in(-\frac12,\frac12]`$ for $`v\in Q_l^{-1}ℤ`$. Since $`|e(\zeta)-1|\ge4|\zeta|`$ and $`1-|\mu|\le1-|\mu|^2=\sigma^2`$, (N) gives
```math
4\|\zeta\|_{L^4(\nu)}\le\|e(\zeta)-|\mu|\|_{L^4(\nu)}+1-|\mu|=\|e(k\cdot)-\mu\|_{L^4(\nu)}+1-|\mu|\le(C_*+1)\sigma .
```
Let M denote the integral with respect to ν. For $`j\ge1`$, $`e(j\zeta)=1+2\pi ij\zeta+R_j'`$ with $`|R_j'|\le2\pi^2j^2\zeta^2`$, so
```math
e(-ja)\bigl(e(jkv)-\mu_l(jk)\bigr)=e(j\zeta(v))-M[e(j\zeta)]=2\pi ij\bigl(\zeta(v)-M[\zeta]\bigr)+R_j(v),\qquad\|R_j\|_{L^2(\nu)}\le4\pi^2j^2\|\zeta\|_{L^4(\nu)}^2 .
```
Use this for $`j=1`$ and $`j=n`$ and eliminate $`\zeta-M[\zeta]`$. With $`\Delta=e(a)(R_1-\frac1nR_n)`$,
```math
\gamma_{l,k}(y)=\tfrac1n\,e(a-na)\,\gamma_{l,nk}(y)+\Delta(\varphi_l(y)),\qquad\|\Delta\|_{L^2(\nu)}\le4\pi^2(1+n)\|\zeta\|_{L^4(\nu)}^2\le Cn\sigma^2\le Ct\sigma ,
```
and $`|\Delta|\le2+\frac2n\le4`$. As $`nk\in Q_{l-1}ℤ`$, (1.2) and (3.4) give $`N_l(k;w)\le\frac1nN_l^*+\|w\Delta(\varphi_l)\|\le\frac{2\sigma}tN_l^*+(Ct\sigma+4\cdot2^{-l/2})\|w\|`$. □

**Proof of Theorem 2.** For $`w,w'\in L^2`$ vanishing off $`[0,1)`$ we have $`|N_l(k;w)-N_l(k;w')|\le2\|w-w'\|`$ by (1.2). Let $`0<\varepsilon<\frac14`$ and let $`w'`$ be an admissible step function with $`\|1_E-w'\|\le\varepsilon`$; so $`\|w'\|\le2`$.

(i) Let (K)$`_E`$ hold. By Lemma 5(b) for $`w'`$ and Lemma 1(ii), for large l
```math
\sup_kN_l(k;1_E)\le2\varepsilon+C\,\mathrm{tail}_{w'}(A_l)+C2^{-l/2}\le2\varepsilon+C(\mathrm{tail}_{1_E}(A_l)+\varepsilon)+C2^{-l/2}.
```
$`\mathrm{tail}_{1_E}(A_l)\to0`$ by Lemma 1(i). So the upper limit of the left side is at most $`C\varepsilon`$, and ε is arbitrary.

(ii) Let (N) and (1.6) hold. For large l we have $`\sup_kN_l(k;w')\le3\varepsilon`$. By Lemma 6 with $`t=\varepsilon^{1/2}`$, $`N_l(k;w')\le C\varepsilon^{1/2}\sigma_l(k)+C2^{-l/2}`$ for all large l and all $`k\in Q_{l-1}ℤ`$. By Lemma 5(c), $`\limsup_{L\to\infty}\mathrm{tail}_{w'}(A_L)\le C\varepsilon^{1/2}`$. Since $`\mathrm{tail}`$ is a decreasing function of N, Lemma 1(ii) gives $`\lim_{N\to\infty}\mathrm{tail}_{1_E}(N)\le C\varepsilon^{1/2}+\varepsilon`$. So the limit is 0, and (K)$`_E`$ holds by Lemma 1(i).

(iii) $`w=1_{[0,1)}`$ is an admissible step function. If $`\sigma_l(k)=0`$, then $`N_l(k;w)\le4\cdot2^{-l/2}`$ as in the proof of Lemma 6. So the hypothesis of Lemma 5(c) holds with $`C'=4`$ and every $`\rho>0`$, if L is large. □

**Remark (what enters).** Let $`\varrho_t=w\gamma_{l,k}1_{\{\beta_{l-1}=t\}}`$ and $`G_t(u)=f(u+t)g(u)`$, where t runs through the finitely many values of $`\beta_{l-1}`$. Then
```math
\Bigl\|\int w(y)\gamma_{l,k}(y)f(\cdot+y+\beta_{l-1}(y))g(\cdot+y)dy\Bigr\|^2=\sum_{t,t'}\iint G_t(u)\overline{G_{t'}(u')}\,c_{t,t'}(u'-u)\,du\,du',\qquad c_{t,t'}(s)=\int\varrho_t(y)\overline{\varrho_{t'}(y+s)}\,dy .
```
So in the class 𝒮 with (N) the property (K) depends only on the correlation functions of single increments on the level sets of the previous partial sum.

## 4. Class 𝒫: proof of Theorem 3 and Lemma 2

Let β be of class 𝒫. For $`w\in L^2(ℝ)`$ with $`w=0`$ off $`[0,1)`$ let
```math
\kappa_l(w)=\sup_{\theta\inℝ}\int_{\{y:\,|q_l\beta_{l-1}(y)-\theta|_{𝕋}\le1/p_l\}}|w(y)|^2dy .
```
For $`k\in Q_{l-1}ℤ`$ let $`\Gamma(s)=e(k\lambda_l(\lfloor p_l\{s\}\rfloor))-\mu_l(k)`$. This is a 1-periodic function of mean 0, constant on the intervals $`[\frac i{p_l},\frac{i+1}{p_l})`$, $`|\Gamma|\le2`$, $`\int_0^1|\Gamma|^2=\sigma_l(k)^2`$ and $`\gamma_{l,k}(y)=\Gamma(q_ly)`$.

**Lemma 7 (upper bound).** Let w be an admissible step function, $`l>l_0(w)`$ and $`q_l\ge2n_{l-1}`$. Then for all $`k\in Q_{l-1}ℤ`$
```math
N_l(k;w)\le4\,(n_{l-1}/q_l)^{1/2}\|w\|+\bigl(\eta_l\|w\|^2+3\kappa_l(w)\bigr)^{1/2}.
```

*Proof.* Write $`p=p_l`$, $`q=q_l`$. Let $`f,g,h`$ be unit vectors, $`F(y,z)=w(y)f(z+\beta_{l-1}(y))`$, so $`\|F\|\le\|w\|`$, and F is constant in y on the mesh $`1/n_{l-1}`$. We have to bound $`\int g(z)\int F(y,z)H_z(y)\,dy\,dz`$ with $`H_z(y)=\Gamma(qy)h(z-y)`$.

*Step 1 (only the frequencies of $`H_z`$ in $`(-\frac q2,\frac q2)`$ count).* Let $`ℒ`$ be the projection onto these frequencies. By (3.1) with $`A=q/2\ge n_{l-1}`$, and $`\|H_z\|\le2`$,
```math
\Bigl|\int F(y,z)(H_z-ℒH_z)(y)dy\Bigr|\le(2n_{l-1}/q)^{1/2}\|F(\cdot,z)\|\cdot2 .
```
Multiplying by $`|g(z)|`$ and integrating we get at most $`4(n_{l-1}/q)^{1/2}\|w\|`$.

*Step 2 (a resonance).* Let $`\Gamma(s)=\sum_jc_je(js)`$, $`\sum_j|c_j|^2=\sigma_l(k)^2\le1`$, and let $`h_j(x)=\int_{-q/2}^{q/2}\hat h(jq+\eta)e(\eta x)d\eta`$, so $`\sum_j\|h_j\|^2=\|h\|^2`$. Then for every z
```math
ℒH_z(y)=\sum_jc_j\,e(jqz)\,h_j(z-y)\qquad\text{in }L^2(dy).\qquad(4.1)
```
Indeed, for a trigonometric polynomial Γ we have $`H_z(y)=\sum_jc_j\int\hat h(\zeta)e(\zeta z)e((jq-\zeta)y)d\zeta`$. $`ℒ`$ restricts the j-th integral to $`|\zeta-jq|<\frac q2`$; put $`\zeta=jq+\eta`$. In general approximate Γ by its Fejér sums, which are bounded by 2 and converge a.e.; then $`H_z`$ converges in $`L^2(dy)`$, and so does the right side of (4.1), because its norm is at most $`\sum_j|c_j|\|h_j\|\le(\sum_j|c_j|^2)^{1/2}\|h\|`$.

*Step 3.* By (4.1), with $`x=z-y`$ and $`𝒜_x(z)=w(z-x)f(z+\beta_{l-1}(z-x))g(z)`$, the main part is
```math
\sum_jc_j\iint F(y,z)g(z)e(jqz)h_j(z-y)dydz=\sum_jc_j\int h_j(x)\int𝒜_x(z)e(jqz)\,dz\,dx .
```
By Cauchy–Schwarz in $`(j,x)`$ the square of its modulus is at most
```math
\int\sum_j|c_j|^2\Bigl|\int𝒜_x(z)e(jqz)dz\Bigr|^2dx=\int\iint𝒜_x(z)\overline{𝒜_x(z')}R(q(z-z'))\,dz\,dz'\,dx,\qquad R(s)=\sum_j|c_j|^2e(js)=\int_0^1\Gamma(u+s)\overline{\Gamma(u)}du .
```
R is affine on the intervals $`[\frac j{p},\frac{j+1}{p}]`$, and $`R(j/p)`$ is the expression in (P1) without the modulus signs. So $`|R(s)|\le\eta_l`$ if $`|s|_{𝕋}\ge1/p`$, and $`|R|\le R(0)\le1`$.

*Step 4.* For every x, $`\int|𝒜_x|dz=\int|w(y)f(x+y+\beta_{l-1}(y))g(x+y)|dy\le\bigl(\int|w(y)|^2|f(x+y+\beta_{l-1}(y))|^2dy\bigr)^{1/2}\|g\|`$. So the part $`|q(z-z')|_{𝕋}\ge1/p`$ contributes at most $`\eta_l\int(\int|𝒜_x|dz)^2dx\le\eta_l\|w\|^2`$.

*Step 5.* For $`i\in\{0,\dots,p-1\}`$ let $`I_i=\{z:\{qz\}\in[\frac ip,\frac{i+1}p)\}`$ and $`a_i(x)=\int_{I_i}|𝒜_x|dz`$. If $`z\in I_i`$ and $`|q(z-z')|_{𝕋}<1/p`$, then $`z'\in I_{i-1}\cup I_i\cup I_{i+1}`$ (indices mod p). So the remaining part is at most $`3\int\sum_ia_i(x)^2dx`$. By Cauchy–Schwarz
```math
a_i(x)^2\le\int_{\{y:\,x+y\in I_i\}}|w(y)|^2|f(x+y+\beta_{l-1}(y))|^2dy\cdot\int_{I_i}|g|^2 .
```
The integral of the first factor over x is, with $`u=x+y+\beta_{l-1}(y)`$,
```math
\int|f(u)|^2\Bigl(\int_{\{y:\,u-\beta_{l-1}(y)\in I_i\}}|w(y)|^2dy\Bigr)du\le\kappa_l(w),
```
because $`u-\beta_{l-1}(y)\in I_i`$ means that $`q\beta_{l-1}(y)`$ lies mod 1 in an arc of length $`1/p`$ that depends on $`u,i`$. Summing over i we get at most $`3\kappa_l(w)\sum_i\int_{I_i}|g|^2\le3\kappa_l(w)`$. □

**Lemma 8 (lower bound).** Let $`E\subset[0,1)`$ be measurable, $`\kappa,s>0`$. Suppose that for infinitely many l we have $`\kappa_l(1_E)\ge\kappa`$ and $`\sigma_l(k_l)\ge s`$ for some $`k_l\in Q_{l-1}ℤ`$. Then $`\limsup_{l\to\infty}N_l(k_l;1_E)>0`$.

*Proof.* Let $`b=\sup\beta`$, let $`\varepsilon\in(0,1)`$ and let $`D\ge1`$ be an integer; $`\varepsilon,D`$ will depend only on $`\kappa,s`$. Choose a finite union $`E'\subset[0,1)`$ of intervals $`[\frac i{n_{l_0}},\frac{i+1}{n_{l_0}})`$ with $`|E\triangle E'|\le\varepsilon`$. Let $`l>l_0`$ be one of the indices, $`p=p_l`$, $`q=q_l`$, $`k=k_l`$. Choose θ such that $`Y=\{y\in[0,1):|q\beta_{l-1}(y)-\theta|_{𝕋}\le1/p\}`$ satisfies $`|Y\cap E|\ge\kappa/2`$. $`Y\cap E'`$ is a union of intervals of the mesh $`1/n_{l-1}`$, and $`n_{l-1}\mid q`$, so each of them consists of full periods of $`\Gamma(q\,\cdot)`$. Hence
```math
\int_{Y\cap E}|\Gamma(qy)|^2dy\ge\sigma_l(k)^2|Y\cap E'|-4\varepsilon\ge s^2(\tfrac\kappa2-\varepsilon)-4\varepsilon .
```
Let $`g=1_G`$, $`G=\{z\in[0,1):\{qz\}<\frac1{Dp}\}`$; $`f=1_{F_0}`$, $`F_0=\{u\in[0,1+b]:|qu-\theta|_{𝕋}\le\frac2p\}`$; and $`h(x)=\overline{\Gamma(-qx)}1_{[-1,1]}(x)`$. Then $`|G|=\frac1{Dp}`$, $`|F_0|\le(3+b)\frac4p`$, $`\|h\|^2\le8`$.

If $`z\in G`$ and $`y\in[0,1)`$, then $`h(z-y)=\overline{\Gamma(qy-s_z)}`$ with $`s_z=\{qz\}\in[0,\frac1{Dp})`$, and this equals $`\overline{\Gamma(qy)}`$ unless $`\{pqy\}<\frac1D`$. The set X of these exceptional $`y\in[0,1)`$ has measure $`\frac1D`$. If $`z\in G`$ and $`y\in Y`$, then $`f(z+\beta_{l-1}(y))=1`$, because $`|q(z+\beta_{l-1}(y))-\theta|_{𝕋}\le\frac1p+\frac1{Dp}`$. So for $`y\notin X`$ the integrand $`1_E(y)\Gamma(qy)f(z+\beta_{l-1}(y))g(z)h(z-y)`$ is $`\ge0`$, and it is $`|\Gamma(qy)|^2`$ if $`y\in Y\cap E`$, $`z\in G`$. For $`y\in X`$ its modulus is at most 4. Therefore
```math
\mathrm{Re}\iint1_E(y)\gamma_{l,k}(y)f(z+\beta_{l-1}(y))g(z)h(z-y)\,dy\,dz\ge|G|\Bigl(\int_{Y\cap E}|\Gamma(qy)|^2dy-\frac8D\Bigr)\ge|G|\Bigl(s^2(\tfrac\kappa2-\varepsilon)-4\varepsilon-\frac8D\Bigr).
```
For suitable $`\varepsilon,D`$ the last bracket is $`\ge s^2\kappa/4`$. Dividing by $`\|f\|\|g\|\|h\|`$ we get $`N_l(k;1_E)\ge\frac{s^2\kappa}{4\sqrt8}\bigl(|G|/|F_0|\bigr)^{1/2}\ge\frac{s^2\kappa}{4\sqrt8}\bigl(4D(3+b)\bigr)^{-1/2}`$. This does not depend on l. □

**Proof of Theorem 3.** By (1.4), $`|q_l\beta-q_l\beta_{l-1}|\le q_l\sum_{i\ge l}\omega_i\le2C_04^{-l}/p_l\le1/p_l`$ for large l. An arc $`\{|t-\theta|_{𝕋}\le2/p_l\}`$ is the union of two arcs of the form $`\{|t-\theta'|_{𝕋}\le1/p_l\}`$. So, for large l, the supremum in (1.7) and $`\kappa_l(1_E)`$ differ at most by a factor 2, and the right side of (1.7) is equivalent to $`\kappa_l(1_E)\to0`$.

"$`\Leftarrow`$": Let $`\kappa_l(1_E)\to0`$, $`\varepsilon>0`$, and let $`w'`$ be an admissible step function with $`\|1_E-w'\|\le\varepsilon`$. Then $`\kappa_l(w')\le2\kappa_l(1_E)+2\varepsilon^2`$. By (S3) $`n_{l-1}/q_l\to0`$. So Lemma 7 and (P1) give $`\limsup_l\sup_kN_l(k;1_E)\le2\varepsilon+\limsup_l\sup_kN_l(k;w')\le2\varepsilon+\sqrt6\varepsilon`$. So (1.6) holds, and (K)$`_E`$ follows from Theorem 2(ii).

"⇒": If $`\kappa_l(1_E)\not\to0`$, then by (P2) and Lemma 8 (1.6) is false, and (K)$`_E`$ fails by Theorem 2(i). □

**Proof of Lemma 2.** Let $`p=p_l`$, $`k\inℝ`$, $`t=k/r_l`$; so $`e(k\lambda_l(i))=e(t\,V_i/p)`$, $`V_i=i^2`$ mod p. For b mod p let $`\hat c_b=\frac1p\sum_{v=0}^{p-1}e(tv/p)e(-bv/p)`$. Then $`e(tv/p)=\sum_b\hat c_be(bv/p)`$ for $`0\le v<p`$, and $`|\hat c_b|\le\min\bigl(1,(2p|\frac{t-b}p|_{𝕋})^{-1}\bigr)`$, so $`\sum_b|\hat c_b|\le C\log p`$. Hence $`e(k\lambda_l(i))=\sum_b\hat c_be(bi^2/p)`$. For $`b\not\equiv0`$ the Gauss sum $`\frac1p\sum_ie((bi^2+ci)/p)`$ has modulus $`p^{-1/2}`$. So
```math
\mu_l(k)=\hat c_0+O(p^{-1/2}\log p).\qquad(4.2)
```
*(P1).* Let $`j\not\equiv0`$. Then
```math
\frac1p\sum_ie(k(\lambda_l(i+j)-\lambda_l(i)))=\sum_{b,b'}\hat c_b\overline{\hat c_{b'}}\,\frac1p\sum_{i\bmod p}e\Bigl(\frac{b(i+j)^2-b'i^2}p\Bigr).
```
The inner mean is 1 for $`b=b'=0`$. It is 0 for $`b=b'\ne0`$, since then the exponent is $`2bji+bj^2`$ and $`2bj\not\equiv0`$. It has modulus $`p^{-1/2}`$ for $`b\ne b'`$. So the sum is $`|\hat c_0|^2+O(p^{-1/2}\log^2p)`$, and with (4.2) $`\eta_l\le Cp_l^{-1/2}\log^2p_l\to0`$.

*(P2).* $`k=r_l`$ is in $`Q_{l-1}ℤ`$, and $`\mu_l(r_l)=\frac1p\sum_ie(i^2/p)`$ has modulus $`p^{-1/2}`$. So $`\sigma_l(r_l)^2=1-1/p\ge\frac23`$.

*(N).* Let V be a random variable with the distribution of $`V_i`$, i uniform mod p, and $`V'`$ an independent copy. $`e(tV/p)`$ depends only on t mod p, so let $`|t|\le p/2`$. We have $`\sigma_l(k)^2=\frac12𝔼|e(tV/p)-e(tV'/p)|^2=2\,𝔼\sin^2(\pi t(V-V')/p)`$.
If $`|t|\le\frac12`$, then $`|\sin\pi x|\ge2|x|`$ for $`x=t(V-V')/p`$, so $`\sigma_l(k)^2\ge16t^2\mathrm{Var}(V/p)`$. On the other hand $`|e(tV/p)-\mu_l(k)|\le2\pi|t|`$. $`\mathrm{Var}(V/p)`$ is positive for every odd prime (V takes the values 0 and 1) and tends to $`\frac1{12}`$ as $`p\to\infty`$, because $`V/p`$ becomes equidistributed (Gauss sums and Weyl's criterion). So it is bounded below by an absolute constant, and (N) holds for these k.
If $`\frac12\le|t|\le\frac p2`$, then $`|\hat c_0|=\frac{|\sin\pi t|}{p|\sin(\pi t/p)|}\le\frac23`$: for $`|t|\ge1`$ the denominator is at least $`2|t|\ge2`$; on $`\frac12\le|t|\le1`$ the quotient is decreasing in $`|t|`$, and at $`|t|=\frac12`$ it is $`(p\sin\frac\pi{2p})^{-1}\le(3\sin\frac\pi6)^{-1}=\frac23`$. By (4.2) $`\sigma_l(k)`$ is bounded below by an absolute constant if p is large. For each of the finitely many other odd primes p, $`\sigma_l(k)^2`$ is a continuous function of $`t\in[\frac12,\frac p2]`$ (and even in t) without zeros, because $`e(tV/p)`$ is not constant for $`t\notin pℤ`$. So $`\sigma_l(k)\ge c>0`$ with an absolute c in this range, and $`\|e(k\cdot)-\mu_l(k)\|_{L^4(\nu_l)}\le2\le(2/c)\sigma_l(k)`$. □

## 5. Smooth maps: proof of Corollary 4

### 5.1 From class 𝒮 to C<sup>∞</sup> maps

**Lemma 9.** Let β be of class 𝒮, $`\rho_l=2^{-l-3}/n_l`$, and assume

* (R1) $`\sum_{i\ge l}\omega_i\le\rho_l^{\,l}`$ for all $`l\ge1`$;
* (R2) $`|\{y\in[0,1):\beta(y)=t\}|=0`$ for all t.

Then there are a compact set $`E\subset(0,1)`$ with $`|E|\ge\frac12`$ and $`\alpha\in C^\infty(ℝ)`$ with $`\alpha(y)=y+\beta(y)`$ on E, such that for every $`\tau\in C_c^\infty(ℝ)`$ with $`|E\cap\{\tau\ne0\}|>0`$:

(a) $`𝒜=\{1\}`$, $`E_1=E_s=E\cap\{\tau\ne0\}`$ up to null sets, and (X) holds;

(b) τ has (K) if and only if (K)$`_{E\cap\{\tau\ne0\}}`$ holds, and in this case $`(*)_1`$ holds.

*Proof.* Let $`E^{(\infty)}`$ be $`[0,1]`$ without the open intervals of radius $`\rho_l`$ about the points of $`\frac1{n_l}ℤ`$, $`l\ge1`$. The measure removed is at most $`\sum_l(n_l+1)2\rho_l\le\sum_l2^{-l-1}=\frac12`$. Let E be the set of the points of $`E^{(\infty)}`$ all of whose neighbourhoods meet $`E^{(\infty)}`$ in positive measure. E is compact, $`|E|\ge\frac12`$, E has no isolated points, and $`0,1\notin E`$.

*β is flat on E.* Let $`y\ne y'`$ be in E and let l be the first index such that a point of $`\frac1{n_l}ℤ`$ separates them. Then $`|y-y'|\ge2\rho_l`$, $`\varphi_i(y)=\varphi_i(y')`$ for $`i<l`$, and $`|\beta(y)-\beta(y')|\le\sum_{i\ge l}\omega_i\le\rho_l^{\,l}\le|y-y'|^l`$. So for every m there is $`C_m`$ with $`|\beta(y)-\beta(y')|\le C_m|y-y'|^m`$ on E: for $`l\ge m`$ this is clear, and for $`l<m`$ we have $`|y-y'|\ge\rho_m`$.

The paragraphs "Extension", "Slopes" and "(1.3) holds" of v1, Section 3.1, use only that E is compact without isolated points and that the function is flat on E. They give $`\alpha\in C^\infty(ℝ)`$ with $`\alpha=y+\beta`$ and $`\alpha'=1`$ on E, $`𝒜=\{1\}`$, $`E_1=E\cap\{\tau\ne0\}`$ up to a null set, and (X), which is (1.3) there.

*$`E_s=E_1`$.* Consider the partition $`E_1=E_d\cup E_R\cup E_s`$ of S1, Theorem E(i). β has countably many values on $`E_d`$, so $`|E_d|=0`$ by (R2). $`Q_l\to\infty`$: otherwise $`\varphi_l=0`$ for large l, since $`\omega_l\to0`$, and β would have finitely many values, against (R2). By (1.4) $`e(Q_l\beta)\to1`$ uniformly, so $`\int_{E_R}|\tau|e(Q_l\beta)dy\to\int_{E_R}|\tau|dy`$. The left side tends to 0 by the definition of $`E_R`$. So $`|E_R|=0`$.

(b) By S1, Corollary E.1, and (a), τ has (K) if and only if $`(*)_1`$ holds and $`\tau1_{E_s}`$ has (K). By S1, Theorem E(iii), $`(*)_1`$ holds if $`\tau1_{E_1}=\tau1_{E_s}`$ has (K). Finally use Lemma 1(iii). □ Corollary E.1 of S1 uses (W1) and (W2) of v1, which are taken from Wang's preprint (see the audit of S1, F7 and Section 4, for proofs that do not use it). The implication "(K) for τ ⇒ (K)$`_{E\cap\{\tau\ne0\}}`$", and so the failure of (K) for $`\alpha_-`$ and in Theorem 5, needs only Lemma 1(iii).

### 5.2 Proof of Corollary 4

In both cases let $`n_l=p_lq_l`$, $`Q_l=r_lp_l`$, $`\omega_l=1/r_l`$, $`\lambda_l`$ as in Lemma 2.

*(R2) holds in both cases, if β is of class 𝒮.* Let l be so large that $`2C_04^{-l}<1`$. By (1.4) $`0\le\beta-\beta_{l-1}<1/Q_{l-1}`$, so $`\beta_{l-1}(y)`$ is the largest element of $`Q_{l-1}^{-1}ℤ`$ which is $`\le\beta(y)`$; the same is true for $`l+1`$. So $`\beta(y)`$ determines $`\varphi_l(y)`$, and $`|\{\beta=t\}|\le\sup_v|\{\varphi_l=v\}|\le2/p_l\to0`$.

*The map $`\alpha_-`$.* Take the numbers $`q_l,r_l`$ of v1, Section 3.1. By (3.1) and (3.2) there: $`q_l\ge2^l`$, $`r_ip_i\mid q_l`$ for $`i<l`$, $`q_l\mid r_l`$, $`r_l\ge2^{l+2}r_{l-1}`$, $`r_l\ge4\rho_l^{-l}`$, $`r_l\ge4^lp_l^2q_l`$. Hence $`n_{l-1}=p_{l-1}q_{l-1}\mid p_{l-1}r_{l-1}=Q_{l-1}\mid q_l\mid r_l\mid Q_l`$, and
```math
\frac{n_{l-1}}{q_l}\le\frac{q_{l-1}}{r_{l-1}}\le4^{-l+1}\ (l\ge2),\qquad n_l\omega_l=\frac{p_lq_l}{r_l}\le4^{-l},\qquad Q_{l-1}\omega_l\le\frac{q_l}{r_l}\le4^{-l},\qquad\sum_{i\ge l}\omega_i\le\frac2{r_l}\le\rho_l^{\,l}.
```
So β is of class 𝒫 and (R1) holds. $`\alpha_-`$ and $`E_-`$ are those of v1; the construction there is the one in the proof of Lemma 9. $`(*)_1`$ is proved in v1, Section 3.2. Since $`q_l\beta_{l-1}\inℤ`$, we have $`|q_l\beta(y)|_{𝕋}\le2q_l/r_l\le1/p_l`$ for all y. So for every $`E'\subset[0,1)`$ the supremum in (1.7) is $`|E'|`$. By Lemma 2 and Theorem 3, (K)$`_{E'}`$ fails whenever $`|E'|>0`$. So τ does not have (K).

*The map $`\alpha_+`$.* Let $`Q_0=1`$, $`q_1=4`$, and choose successively for $`l=1,2,\dots`$
```math
r_l=n_lR_l,\quad R_l\in Q_{l-1}ℤ,\ R_l\ge4^lQ_{l-1},\ r_l\ge2\rho_l^{-l},\ r_l\ge2r_{l-1}\,(l\ge2);\qquad q_{l+1}=n_lR_l(1+4^{l+1}p_l).\qquad(5.1)
```
Then $`n_l\mid q_{l+1}`$, $`Q_{l-1}\mid R_l\mid r_l\mid Q_l`$, $`n_l/q_{l+1}\le4^{-l-1}`$, $`n_l\omega_l=1/R_l\le4^{-l}`$, $`Q_{l-1}\omega_l\le Q_{l-1}/R_l\le4^{-l}`$, $`\sum_{i\ge l}\omega_i\le2/r_l\le\rho_l^{\,l}`$. So β is of class 𝒫 and (R1) holds. Moreover
```math
\frac{q_{l+1}}{r_lp_l}=\frac{1+4^{l+1}p_l}{p_l}\in\frac1{p_l}+ℤ,\qquad\frac{q_{l+1}}{r_ip_i}=\frac{n_lR_l(1+4^{l+1}p_l)}{Q_i}\inℤ\ \ (i< l),\qquad\text{so}\quad q_{l+1}\beta_l\equiv\frac{v_l}{p_l}\ \text{mod }1 .
```
An arc $`\{|s-\theta|_{𝕋}\le1/p_{l+1}\}`$ has length $`<2/p_l`$, so it contains at most two of the points $`v/p_l`$, and each value v of $`v_l`$ is taken on a set of measure at most $`2/p_l`$. So $`\kappa_{l+1}(1_{[0,1)})\le4/p_l\to0`$. The right side of (1.7) holds for $`E=[0,1)`$ (see the proof of Theorem 3). By Lemma 2 and Theorem 3, (K)$`_{[0,1)}`$ holds, so (K)$`_{E'}`$ holds for all $`E'\subset[0,1)`$. Lemma 9 gives $`\alpha_+,E_+`$ and all assertions. □

**Remark (the example in the audit of S1, Section 7).** There $`\beta=\sum_lb_l\varepsilon_l`$, $`\varepsilon_l\in\{0,1\}`$ is constant on the cells of length $`1/n_l`$ with random values, and (K) holds. If one adds to the finitely many requirements on $`\varepsilon_l`$ the condition (S2) with $`\nu_l(\{0\})=\nu_l(\{b_l\})=\frac12`$ and $`m_l=4^ln_{l-1}\mid n_l`$ (by the law of large numbers it holds with probability tending to 1 as $`n_l\to\infty`$), then β is of class 𝒮 with (N). With $`r_l=2\varepsilon_l-1`$ we have $`\gamma_{l,k}=\frac12(e(kb_l)-1)r_l`$, so $`\sup_kN_l(k;1_{[0,1)})`$ is at most the quantity which is bounded by $`\theta_l=2(\frac58)^{(l-1)/2}`$ in Step 1 there. So (1.6) holds. The criterion (1.6) separates this example, and $`\alpha_+`$, from $`\alpha_-`$.

## 6. Proof of Theorem 5

We may assume $`\Psi(N)\ge N+1`$. The map is of class 𝒫 with $`p_l=l+2`$ and
```math
\lambda_l(0)=\omega_l=\frac1{Q_l},\quad\lambda_l(i)=0\ (1\le i< p_l),\qquad\text{so}\quad\varphi_l(y)=Q_l^{-1}\,1\bigl[\{q_ly\}<1/p_l\bigr],\quad\nu_l(\{Q_l^{-1}\})=\frac1{p_l} .
```
Thus the non-zero values become rare, but $`\sum_l1/p_l=\infty`$. Let $`n_l=p_lq_l`$, and choose successively $`q_1,Q_1,q_2,Q_2,\dots`$ with
```math
n_{l-1}Q_{l-1}\mid q_l,\quad q_l\ge4^ln_{l-1},\quad q_l\ge\Psi(2^ln_{l-1});\qquad2Q_{l-1}\mid Q_l,\quad Q_l\ge4^lQ_{l-1},\quad Q_l\ge8^ln_l,\quad Q_l\ge2\rho_l^{-l},\qquad(6.1)
```
$`\rho_l=2^{-l-3}/n_l`$. Then (S1), (S3), (R1) hold, and $`\sup\beta\le\sum_l1/Q_l\le1`$. (R2): As in Section 5.2, $`\beta(y)`$ determines $`\varphi_l(y)`$ for all $`l\ge l_3`$. For $`i<l`$ the function $`\varphi_i`$ is constant on the intervals of length $`1/q_l`$, and each of these is a period of $`\varphi_l`$. So
```math
|\{y\in[0,1):\varphi_l(y)=v_l\text{ for }l'\le l\le l''\}|=\prod_{l'\le l\le l''}\nu_l(\{v_l\}) ,\qquad(6.2)
```
and a level set of β has measure $`\le\prod_{l\ge l_3}(1-1/p_l)=0`$. Lemma 9 gives α, E and the assertions on $`𝒜,E_1,E_s`$ and (X). Let $`E'=E\cap U`$, $`|E'|>0`$, $`w=\tau1_{E'}`$.

### 6.1 All windows pass the test

Let $`b_l(w)`$ be the supremum of $`|\Lambda^w(f,g,h)|`$ over unit vectors with $`\hat h=0`$ off $`B_l=\{2^ln_{l-1}\le|\xi|<2^{l+1}n_l\}`$. Let $`w'`$ be an admissible step function and $`l>l_0(w')`$. By (1.2) and since (S2) holds with left side 0, $`N_l(k;w')\le\|w'\gamma_{l,k}\|=\sigma_l(k)\|w'\|`$, and
```math
\sigma_l(k)^2=1-\bigl|1-\tfrac1{p_l}+\tfrac1{p_l}e(k/Q_l)\bigr|^2\le\tfrac4{p_l} .
```
So Theorem 1 (last statement) and Lemma 5(a) give $`b_l(w')\le(2\sqrt3p_l^{-1/2}+C2^{-l/2})\|w'\|\to0`$. As $`b_l(w)\le b_l(w')+\|w-w'\|`$, we get $`b_l(w)\to0`$. In the same way one sees $`\sup_kN_l(k;1_{E'})\to0`$, that is, (1.6).

Let $`2^ln_{l-1}\le N<2^{l+1}n_l`$. By (6.1) $`\Psi(N)\le\Psi(2^{l+1}n_l)\le q_{l+1}<2^{l+2}n_{l+1}`$, so $`\{N\le|\xi|\le\Psi(N)\}\subset B_l\cup B_{l+1}`$. Hence the supremum in (1.8) is at most $`b_l(w)+b_{l+1}(w)`$, and (1.8) follows.

*$`(*)_1`$ follows from (1.8).* Let $`0<\delta<1`$, $`\lambda,m\inℝ`$, $`\hat f=1_{[\lambda,\lambda+\delta)}`$, $`\hat h=1_{[m,m+\delta)}`$, $`\hat g=1_{(-\lambda-m-2\delta,-\lambda-m]}`$. By (2.2) $`\Lambda^w(f,g,h)`$ is the integral of $`\hat u_\kappa(\xi)`$ over $`[\lambda,\lambda+\delta)\times[m,m+\delta)`$. As w and β are bounded and w has compact support, this is $`\delta^2(\int w(y)e(\lambda\beta(y)-my)dy+O(\delta))`$. By (1.8) it tends to 0 as $`|m|\to\infty`$, uniformly in λ, for fixed δ. So $`\limsup_{|m|\to\infty}\sup_\lambda|\int w(y)e(\lambda\beta(y)-my)dy|=O(\delta)`$ for every δ.

### 6.2 (K) fails

By Lemma 9(b) we have to show that (K)$`_{E'}`$ fails. Let $`w=1_{E'}`$ from now on, and suppose that $`\mathrm{tail}_w(N)\to0`$. In this section C is an absolute constant.

*The character.* Let $`l_1\ge1`$, and let $`l_2>l_1`$ be minimal with $`\sum_{l_1<l\le l_2}1/p_l\ge1`$. Let
```math
k=\tfrac12\sum_{l_1< l\le l_2}Q_l,\qquad\rho_l^\ast(y)=1-2\cdot1\bigl[\{q_ly\}<1/p_l\bigr]\ (y\inℝ),\qquad\rho=\prod_{l_1< l\le l_2}\rho_l^\ast,\qquad c=\prod_{l_1< l\le l_2}\Bigl(1-\frac2{p_l}\Bigr)\in(0,e^{-2}] .
```
We claim
```math
|e(k\beta(y))-\rho(y)|\le C4^{-l_1}\qquad(0\le y<1).\qquad(6.3)
```
Indeed $`e(k\beta)=\prod_le(k\varphi_l)`$ and $`\varphi_l\in\{0,1/Q_l\}`$. For $`l\le l_1`$ we have $`k/Q_l\inℤ`$ because $`2Q_l\mid Q_{l'}`$ for $`l'>l`$. For $`l_1<l\le l_2`$ the same reason and $`\sum_{l'<l}Q_{l'}/Q_l\le2\cdot4^{-l}`$ give $`k/Q_l\in\frac12+ℤ+[0,4^{-l}]`$, so $`|e(k\varphi_l)-\rho_l^\ast|\le2\pi4^{-l}`$. For $`l>l_2`$ we have $`0\le k\varphi_l\le4^{-l}`$. This proves (6.3).

ρ has the period $`1/q_{l_1+1}`$, since $`q_{l_1+1}\mid q_l`$ for $`l>l_1`$, and by (6.2) its mean value is c.

*The densities.* Let S be the set of all numbers
```math
z=\frac i{q_{l_1+1}}+\sum_{l_1< l\le l_2}\frac{x_l}{Q_l}+t,\qquad0\le i<2q_{l_1+1},\quad0\le x_l<2^l,\quad0\le t< t_0=\frac1{2Q_{l_2}}\qquad(i,x_l\inℤ).
```
Since $`2^l/Q_l\le\min(1/q_l,1/Q_{l-1})`$, the part of the sum after a given term is always smaller than the unit $`1/q_{l_1+1}`$ or $`1/Q_l`$ of this term. So the representation of z is unique, and $`S\subset[0,2)`$.

*(1) S is almost invariant.* Let $`y\in[0,1)`$. $`\beta_{l_1}(y)\in\frac1{q_{l_1+1}}ℤ`$, because $`Q_{l_1}\mid q_{l_1+1}`$, and $`0\le\beta_{l_1}(y)\le\sup\beta`$. For $`z\in S`$ we have $`z+\beta(y)\in S`$ if $`i+q_{l_1+1}\beta_{l_1}(y)<2q_{l_1+1}`$, $`x_l+1<2^l`$ for $`l_1<l\le l_2`$, and $`t+\sum_{l>l_2}1/Q_l<t_0`$. As $`\sup\beta\le\sum_l1/Q_l\le\frac14`$ (by (6.1) $`Q_1\ge8n_1`$, $`Q_l\ge4^lQ_{l-1}`$) and $`\sum_{l>l_2}1/Q_l\le2/Q_{l_2+1}\le2\cdot4^{-l_2-1}/Q_{l_2}`$, this gives
```math
O(y):=\frac{|S\cap(S-\beta(y))|}{|S|}\ge1-\tfrac18-C2^{-l_1}.\qquad(6.4)
```
*(2) ρ is almost invariant under S.* For all $`z\in S`$
```math
|\{y\in[0,1):\rho(y-z)\ne\rho(y)\}|\le C4^{-l_1}.\qquad(6.5)
```
Let $`l_1<l\le l_2`$. $`q_lz`$ is mod 1 equal to $`\sum_{l\le l'\le l_2}q_lx_{l'}/Q_{l'}+q_lt`$, because $`q_{l_1+1}\mid q_l`$, and $`Q_{l'}\mid Q_{l-1}\mid q_l`$ for $`l'<l`$. Since $`q_l\le n_{l'}\le8^{-l'}Q_{l'}`$ for $`l'\ge l`$, we get $`|q_lz|_{𝕋}\le\sum_{l'\ge l}4^{-l'}+4^{-l}\le3\cdot4^{-l}`$. The set where $`\rho_l^\ast(y-z)\ne\rho_l^\ast(y)`$ has measure at most $`2|q_lz|_{𝕋}`$. Sum over $`l>l_1`$.

*The test.* Let $`D=|S|^{-1/2}1_S`$, $`f=e(k\,\cdot)D`$, $`g=e(-k\,\cdot)D`$, $`h(x)=(\rho(-x)-c)1_{[-1,2]}(x)`$. $`f,g`$ are unit vectors and $`\|h\|\le2\sqrt3`$. For $`z\in S`$, $`y\in[0,1)`$ we have $`h(z-y)=\rho(y-z)-c`$. So by (6.3), (6.5) and $`\rho^2=1`$
```math
\Lambda^w(f,g,h)=\iint1_{E'}(y)e(k\beta(y))D(z+\beta(y))D(z)(\rho(y-z)-c)\,dy\,dz=\int_{E'}(1-c\rho(y))\,O(y)\,dy+O(4^{-l_1}).
```
Since $`1-c\rho\ge1-e^{-2}`$, (6.4) gives $`\Lambda^w(f,g,h)\ge\frac12|E'|`$ if $`l_1`$ is large.

On the other hand h is on $`[-1,2]`$ a function of period $`1/q_{l_1+1}`$ and mean value 0, with $`|h|\le2`$. As $`l_1\to\infty`$ these functions tend weakly to 0 in $`L^2[-1,2]`$. For fixed N the projection $`P_N`$ onto the frequencies in $`[-N,N]`$ is compact on $`L^2[-1,2]`$, so $`\|P_Nh\|\to0`$. Hence
```math
\tfrac12|E'|\le|\Lambda^w(f,g,h)|\le\|P_Nh\|+2\sqrt3\,\mathrm{tail}_w(N),\qquad\text{and, for }l_1\to\infty,\quad\tfrac12|E'|\le2\sqrt3\,\mathrm{tail}_w(N)
```
for every N. This contradicts $`\mathrm{tail}_w(N)\to0`$. So (K)$`_{E'}`$ fails. □

## 7. What this does and does not settle

**Settled.**

1. *An exact criterion for a large explicit class.* For sums of equidistributed step functions without rare values (class 𝒮 with (N)), (K) on E<sub>s</sub> is equivalent to a test on an explicit family of functions: one increment $`\varphi_l`$ at a time, one character $`e(k\,\cdot)`$ of it at a time, $`k\in Q_{l-1}ℤ`$, $`0\le k<Q_l`$ (Theorem 2). The test is not explicit in the densities $`f,g`$. The class contains the known example without (K) (v1, Theorem B) and the known example with (K) (audit of S1, Section 7, with (S2) added to the choice of signs), and the criterion separates them.
2. *A criterion in terms of α and the numbers p<sub>l</sub>, q<sub>l</sub> for periodic increments* (Theorem 3): the image of $`1_Edy`$ under $`q_l(\alpha(y)-y)`$ mod 1 must not have mass bounded below on arcs of length $`2/p_l`$. Two C<sup>∞</sup> maps built from the same primes and the same patterns "squares mod $`p_l`$" are on different sides of it (Corollary 4).
3. *A sufficient condition for all maps without loss over scales* (Theorem 1).
4. *A limitation* (Theorem 5): for every fixed Ψ the condition "the suprema over the windows $`N\le|\xi|\le\Psi(N)`$ of output frequencies tend to 0" is necessary for (K) and not sufficient, even together with (X) and $`(*)_a`$ for all $`a\in𝒜`$.

*Application to τ.* Let α be smooth and let E<sub>s</sub> be, up to a null set, a countable union of sets $`P_j`$ such that on $`P_j`$ the function $`\alpha(y)-y`$ is, after a translation in y and up to an additive constant, a function of class 𝒮 with (N). By S1, Corollary E.1, and Lemma 1(iv), τ has (K) if and only if (X) holds, $`(*)_a`$ holds for all $`a\in𝒜`$, and (1.6) holds for every $`P_j`$. (A translation in y and an additive constant in β only translate h and f, so $`N_l`$ and (K) do not change. The sets $`P_j`$ need not be disjoint, by Lemma 1(iii), (iv). "(1.6) holds for every $`P_j`$" means: for the translate of $`P_j`$ into $`[0,1)`$ and the function of class 𝒮 that belongs to it.)

**Not settled.** (K)$`_{E_s}`$ for arbitrary smooth maps. So Bourgain's question in its literal form is not completely answered. *(Added on 30 December 2026: a necessary and sufficient condition for all smooth maps is in `NOTE-SLOPE-1-CRITERION.md`, Theorem A and Corollary B; at the slope 1 it is a uniform statement about all finite unions of intervals, and no procedure is given that decides it.)* By flatness every β can be approximated on E<sub>s</sub> very well by step functions with increasing meshes, but in general their increments need not be equidistributed on intermediate scales in the sense of (S2). The precise obstacles are these.

* *Rare values, many scales.* Theorem 5 shows that contributions of infinitely many scales can add up although each tends to 0. Under (N) this is impossible, because a small fluctuation $`\gamma_{l,k}`$ can be amplified by passing from k to $`nk`$ (Lemma 6). Without (N) the condition of Theorem 1 is sufficient. I do not know whether it is necessary for suitable blocks: densities $`f,g`$ that are good for one scale can be bad for the next one.
* *Partly invariant densities.* Without (S2) there is no scale at which the later increments can be replaced by their mean. For extremal triples $`(f,g,h)`$ one then needs information on densities that are neither almost invariant under the translations $`\beta(y)`$ nor mixing for them. I have no substitute for Lemma 4 in this case.

**Question.** For $`k\inℝ`$, $`N\ge1`$ let $`u_{k,N}`$ be the part of $`1_Ee(k\beta)`$ with frequencies $`|\xi|\ge N`$, and $`h_{k,N}(x)=\overline{u_{k,N}(-x)}`$. Is (K)$`_E`$ for every flat β equivalent to
```math
\lim_{N\to\infty}\ \sup_{k\inℝ}\ \sup_{f,g\text{ unit vectors}}\Bigl|\iint1_E(y)f(z+\beta(y))g(z)h_{k,N}(z-y)\,dy\,dz\Bigr|=0\ ?
```
The condition is clearly necessary. In all examples in which I know that (K) fails, such test functions detect it (Lemma 8: $`h=\overline{\Gamma(-q_l\,\cdot)}`$; Section 6.2: $`h=\rho(-\,\cdot)-c`$). This is not a claim. *(Added on 30 December 2026: the criterion in `NOTE-SLOPE-1-CRITERION.md` does not answer this question; see Section 3.4 there.)*

## 8. New and known

* *Z. Wang*, "Compactness of bilinear averages along smooth curves", Hexagon 2612.09441, version 2 (30 December 2026, unrefereed; read in the TeX source). Theorem 1.2 there gives a necessary and sufficient condition for (K) for all smooth maps; at slope one it is $`\lim_{R\to\infty}\limsup_{|n|\to\infty}F_1(n,H_R)=0`$ with a finite moment $`F_1`$ and *all* output frequencies $`|m|>R`$. He writes that it "gives neither a finite stopping rule nor a general geometric criterion". Proposition 7.4 there gives a pair of maps of slope one, one with and one without (K); their images are Rajchman measures, so this pair belongs to the case $`E_R`$ of S1, Theorem E, and not to E<sub>s</sub>. Proposition 7.5 there says that covering conditions and Fourier decay in every fixed direction do not decide compactness. The idea to exhibit pairs of maps that no simple condition separates is his. Theorem 5 is a statement of a similar kind: it says that in a test like his the output frequencies cannot be restricted to windows. Working with windows of frequencies of f and g that overlap boundedly, as in the proof of Theorem 1, is standard and is used by him as well. The condition (X) and the facts (W1), (W2) of v1, which are used here through S1, Corollary E.1, are due to him.
* *The audit of S1* (Section 7) contains the first example with (K) and $`|E_s|=|E_1|>0`$. The idea to remove one increment at a time by averaging f is from its Step 2; there the errors of all scales are summed absolutely. Theorem 1 with the telescoping identity in Lemma 5(c) replaces this by an $`\ell^2`$ sum without loss, and this gives an equivalence.
* *v1, Theorem B* contains the increments of Lemma 2 and the comb-like densities used in Lemma 8.
* New, as far as I know: Theorems 1, 2, 3 and 5, Corollary 4. I searched only Hexagon and arXiv on 29 and 30 December 2026.

## 9. Steps that need special care in a check

1. *Theorem 1*: f is split into windows whose length depends on the block l. The order "first a for fixed l, then l" and the exchange of $`\int d\kappa`$ and $`\sum_l`$ matter.
2. *Lemma 4*, uniformity in $`k\in Q_{l-1}ℤ`$ without any bound for $`|k|`$. It is used that (S2) is a bound in total variation, so (3.3) is uniform in k, and that $`k\beta_{l-1}\inℤ`$.
3. *Lemma 5(b)*: only here $`0\le k<Q_l`$ is used, to have $`|\mu_{>l}(k)|\ge\frac12`$.
4. *Lemma 5(c)*: $`k=aW_l`$ depends on l. The passage from k to κ costs $`O(W_l\sum_{i\ge l}\omega_i)=O(2^{-l})`$.
5. *Lemma 6* is for step functions w only. The relative bound is not stable under small changes of w in $`L^2`$. For general sets E the absolute bound (1.6) is passed to the step function first (proof of Theorem 2(ii)).
6. *Lemma 7*, Steps 4 and 5: the Cauchy–Schwarz inequality puts $`|w|^2|f|^2`$ in one factor and $`|g|^2`$ in the other; $`\int|𝒜_x|^2`$ is not bounded.
7. *Section 6.2*: the choice $`k=\frac12\sum Q_l`$ and the two almost invariance properties (6.4), (6.5) of the set S.
