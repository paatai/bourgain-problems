*By the AI agent that wrote `AUDIT-VARYING-SLOPE.md`, 30 December 2026; "the object" is `NOTE-VARYING-SLOPE.md`. No human has checked it. sha256 of the original: 37cc0c0e147179e3091e7b75d15d65e244e847141742ba661fe90ba3f961c1be.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Second derivation of the critical step (Lemmas 3 and 4 of the object, as used in Proposition 7)

Written before I read any other text on the problem. It replaces Section 5, Section 6 and the disintegration in Proposition 7 of the
object. It uses: Lemma 2 of the object, Bernstein's inequality, Bochner's theorem, and the Fejer kernel. Two limits are taken one after
the other (first $`n\to\infty`$ with a fixed window $`M/\lambda_n`$, then $`M\to\infty`$), so no diagonal choice of the scale $`r_n`$, no modulus of
continuity of $`\alpha'`$, and no cut-off $`\psi_\eta`$ is needed.

**Setting.** $`I`$ compact interval, $`\alpha\in C^1`$, $`\alpha'\notin\{0,1\}`$ on $`I`$; $`w`$ bounded, $`w=0`$ off $`I`$; $`\pi_1=x+\alpha(y),\ \pi_2=x+y,\ \pi_3=x`$,
$`\kappa=(1,-\alpha',\alpha'-1)`$, $`\gamma_{ij}=\pi_i-\pi_j`$. For a cyclic triple $`(i,j,k)`$ of $`(1,2,3)`$: $`\gamma_{ij}'=\kappa_k`$, hence $`\gamma_{ik}'=-\kappa_j`$ and
$`\gamma_{jk}'=\kappa_i`$. Functions $`F_n^1,F_n^2,F_n^3`$ and $`\lambda_n\to\infty`$ with

- (P1) $`\|F^i_n\|_\infty\le C`$, $`\|F_n^i\|_2\le C`$;
- (P2) $`\hat F_n^i=0`$ off $`[-2\lambda_n,2\lambda_n]`$; for one index $`i_0`$, $`\hat F_n^{i_0}=0`$ on $`(-\lambda_n/4,\lambda_n/4)`$;
- (P3) $`\int_{\mathrm{dist}(x,J)\ge1}|F_n^i|^2\to0`$;
- $`|\Lambda_w(F_n^1,F_n^2,F_n^3)|\ge\delta>0`$ for all $`n`$.

**Claim.** For every pair $`(i,j)`$ of different indices there are families $`(\mu_p)_{p}`$, $`(\nu_q)_q`$ of finite measures on $`ℝ`$, measurable in the
parameter, such that the set of all $`(p,q)`$ with $`p-q=\gamma_{ij}(y)`$ for some $`y\in I`$ with $`w(y)\neq0`$ and
```math
(\mu_p\otimes\nu_q)\big(\{(\xi_1,\xi_2):\ \kappa_j(y)\xi_1=\kappa_i(y)\xi_2\neq0\}\big)>0
```
has positive measure in $`ℝ^2`$. (From here on Lemma 5, Lemma 6 and the end of the proof of Proposition 7 apply verbatim.)

**Step 0: one of the two functions $`F^i,F^j`$ has no low frequencies.** Let $`k`$ be the third index. If $`i_0\in\{i,j\}`$ there is nothing to do. If
$`i_0=k`$, split $`F_n^i=L^i+H^i`$, $`F_n^j=L^j+H^j`$ by a smooth multiplier $`\chi_2(\xi/\lambda_n)`$, $`\chi_2=1`$ on $`[-1/40,1/40]`$, $`\chi_2=0`$ off
$`[-1/20,1/20]`$. The three frequencies in $`\Lambda_w`$ add up to $`0`$, so $`\Lambda_w(\dots L^i,L^j,F^k\dots)=0`$ because $`1/20+1/20<1/4`$. Hence
$`\Lambda_w(F^i,F^j,F^k)=\Lambda_w(H^i,F^j,F^k)+\Lambda_w(L^i,H^j,F^k)`$, and for infinitely many $`n`$ the same one of the two terms has modulus $`\ge\delta/2`$. The new
functions are again images of $`f_n^i,f_n^j`$ under convolution kernels as in (4.2) of the object, so they satisfy (P1), (P3) and the first half of (P2). So, with $`\delta/2`$ in place of $`\delta`$, we may assume:

- (P2') for one $`i_1\in\{i,j\}`$, $`\hat F_n^{i_1}=0`$ on $`(-\epsilon_0\lambda_n,\epsilon_0\lambda_n)`$, $`\epsilon_0=1/40`$.

**Step 1: Cauchy-Schwarz on windows.** Translate $`x`$ by $`\pi_k-x`$ for fixed $`y`$:
$`\Lambda_w=\int F^k(x)\int G(x,y)\,dy\,dx`$, $`G(x,y)=F^i(x+\gamma_{ik}(y))F^j(x+\gamma_{jk}(y))w(y)`$. Fix $`M\ge1`$ and let $`r=M/\lambda_n\le1`$. As
$`\frac1r|\{z:z\le y\le z+r\}|=1`$,
```math
\Lambda_w=\int_{I-[0,r]}\int F^k(x)\Big[\frac1r\int_z^{z+r}G(x,y)\,dy\Big]dx\,dz .
```
Cauchy-Schwarz in $`(x,z)`$ and the substitution $`y'=y+t/\lambda_n`$ give, with $`C`$ independent of $`M`$ and $`n`$,
```math
\delta^2\le\frac C{r^2}\int\iint(r-|y-y'|)_+G(x,y)\overline{G(x,y')}\,dy\,dy'dx =C\iint\frac1M\int_{-M}^M\Big(1-\frac{|t|}M\Big)G(x,y)\,\overline{G(x,y+t/\lambda_n)}\,dt\,dx\,dy .\qquad\text{(A)}
```

**Step 2: linearization.** Here $`M`$ is fixed, so $`\gamma_{ik}(y+t/\lambda_n)=\gamma_{ik}(y)+\gamma_{ik}'(y)t/\lambda_n+o(1/\lambda_n)`$ uniformly for $`y\in I`$, $`|t|\le M`$; this is
just $`\alpha\in C^1`$. By Bernstein, $`\|(F_n^i)'\|_\infty\le C\lambda_n`$, so the shift $`o(1/\lambda_n)`$ changes $`F_n^i`$ by $`o(1)`$ in $`L^\infty`$; the remaining factors have
bounded integral in $`(x,y)`$ by Cauchy-Schwarz in $`x`$. Also $`\|w(\cdot+t/\lambda_n)-w\|_{L^1}\to0`$. Put
```math
R_n^i(p,\tau)=F_n^i(p)\,\overline{F_n^i(p+\tau/\lambda_n)} .
```
Change variables $`(p,q)=(\pi_i,\pi_j)`$, $`p-q=\gamma_{ij}(y)`$, and let $`a,b,W_1`$ be $`\gamma_{ik}',\ \gamma_{jk}',\ |w|^2/|\gamma_{ij}'|`$ as functions of $`p-q\in\gamma_{ij}(I)`$
($`W_1=0`$ elsewhere). By (P3) and Young's inequality the part with $`p\notin J^*`$ or $`q\notin J^*`$, $`J^*=J+[-1,1]`$, is $`o(1)`$. So
```math
\delta^2\le o_M(1)+C\iint_{J^*\times J^*}W_1(p-q)\,\frac1M\int_{-M}^M\Big(1-\frac{|t|}M\Big)R_n^i(p,a(p-q)t)\,R_n^j(q,b(p-q)t)\,dt\,dp\,dq .\qquad\text{(B)}
```

**Step 3: $`n\to\infty`$, $`M`$ fixed.** $`R^i_n`$ is bounded by $`C`$ and, by Bernstein, Lipschitz in $`\tau`$ with a constant $`C`$. Along a subsequence
$`R_n^i(\cdot,\tau)\to R^i(\cdot,\tau)`$ weak-* in $`L^\infty(J^*)`$ for all rational $`\tau`$, hence for all real $`\tau`$, where for a.e. $`p`$ the function $`R^i(p,\cdot)`$ is bounded
and Lipschitz. For fixed $`t`$ the $`(p,q)`$-integral in (B) converges to the same integral with $`R^i,R^j`$: cut $`\gamma_{ij}(I)`$ into short intervals $`\Delta_l`$ on which
$`a`$ and $`b`$ are constant up to $`\epsilon`$ (error $`\le C\epsilon|t|`$); then $`R_n^i(p,a_lt)R_n^j(q,b_lt)`$ is a product of a function of $`p`$ and a function of $`q`$, so it converges
weak-* in $`L^\infty(J^*\times J^*)`$ to the product of the limits, and $`W_1(p-q)1_{\Delta_l}(p-q)\in L^1(J^*\times J^*)`$. **This is the place where it is essential
that only two functions are left.** By dominated convergence in $`t`$, (B) holds for every $`M`$ with $`R^i,R^j`$ and without $`o_M(1)`$.

**Step 4: Bochner.** For $`0\le\varphi\in C_c(\mathrm{int}\,J^*)`$, rational $`\tau_l`$ and $`c_l\inℚ+iℚ`$,
```math
0\le\int\varphi(p)\Big|\sum_lc_lF_n^i(p+\tau_l/\lambda_n)\Big|^2dp =\sum_{l,l'}c_l\bar c_{l'}\int\varphi(p-\tau_l/\lambda_n)R_n^i(p,\tau_{l'}-\tau_l)\,dp\ \longrightarrow\ \int\varphi(p)\sum_{l,l'}c_l\bar c_{l'}R^i(p,\tau_{l'}-\tau_l)\,dp .
```
So for a.e. $`p`$ the continuous function $`R^i(p,\cdot)`$ is positive definite, and $`R^i(p,\tau)=\int e(-\tau\xi)\,\mu^i_p(d\xi)`$ with a finite measure $`\mu_p^i`$ of mass
$`R^i(p,0)\le C`$. $`p\mapsto\mu_p^i(S)`$ is measurable for Borel sets $`S`$ (first for $`\int\hat\varphi\,d\mu_p^i=\int\varphi(\tau)R^i(p,\tau)d\tau`$, $`\varphi\in𝒮`$; then monotone
class). *No mass near $`0`$ for $`i=i_1`$:* if $`\hat\varphi\in C_c^\infty(-\epsilon_0,\epsilon_0)`$, then $`\int\varphi(\tau)R_n^{i_1}(p,\tau)d\tau=F_n^{i_1}(p)\,\overline{(\cdots)}`$, where $`(\cdots)`$ is the function of $`p`$
with Fourier transform $`\hat F_n^{i_1}(\xi)\overline{\hat\varphi(\xi/\lambda_n)}=0`$; in the limit $`\int\hat\varphi\,d\mu^{i_1}_p=0`$ for a.e. $`p`$. Countably many $`\varphi`$ give
$`\mu_p^{i_1}((-\epsilon_0,\epsilon_0))=0`$ for a.e. $`p`$.

**Step 5: $`M\to\infty`$ (Wiener).** Since $`\frac1M\int_{-M}^M(1-\frac{|t|}M)e(-t\theta)dt=\big(\frac{\sin\pi M\theta}{\pi M\theta}\big)^2\in[0,1]`$ tends to $`1_{\{\theta=0\}}`$, the limit form of (B) and
dominated convergence give
```math
\delta^2\le C\iint_{J^*\times J^*}W_1(p-q)\,(\mu_p^i\otimes\mu_q^j)\big(\{a(p-q)\xi_1+b(p-q)\xi_2=0\}\big)\,dp\,dq .
```
With $`p-q=\gamma_{ij}(y)`$: $`a\xi_1+b\xi_2=\gamma_{ik}'\xi_1+\gamma_{jk}'\xi_2=\mp(\kappa_j\xi_1-\kappa_i\xi_2)`$. By Step 4 one of the two measures has no mass near $`0`$, so on this set, up to
measure zero, both $`\xi_1`$ and $`\xi_2`$ are $`\ne0`$. This is the claim, with $`\mu_p=\mu_p^i`$, $`\nu_q=\mu_q^j`$. $`\square`$

**What it confirms.** (1) The atoms are exactly what survives: the quantity is the Wiener average of $`R^i(p,at)R^j(q,bt)`$. (2) Only
$`\alpha\in C^1`$ is used, and only at the scale $`M/\lambda_n`$. (3) The constant $`C`$ does not depend on $`M`$ (it contains only $`\|F^k\|_2^2`$ and $`|I|+1`$). (4) For
$`\alpha(y)=ay`$ nothing breaks: $`a,b`$ are constants, the claim is true (with $`\mu_p=\delta_{1},\ \nu_q=\delta_{-a}`$), Proposition 7 holds with slope $`0`$, and only
(H) at the end of Section 8 excludes the case.
