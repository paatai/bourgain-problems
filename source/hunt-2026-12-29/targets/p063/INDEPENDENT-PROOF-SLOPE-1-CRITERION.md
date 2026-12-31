*Independent proof of parts (a) and (b) of Theorem A of `NOTE-SLOPE-1-CRITERION.md`, written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement, with a short remark on the origin of the question and the advice that $`S`$ must be treated as a set and not as a class modulo null sets. It opened neither this repository nor any other text on the question. The step from (G) to (K) is different from the one in that note. There a single set $`S`$ is extracted from two functions for which the output has a large part of high frequency. Here no Fourier transform is used: for indicator functions $`f`$ and $`g`$ the square of the norm of the difference of two translates of $`T(f,g)`$ is an integral of differences of the numbers $`m_S(z,s)`$, so that (G) applies directly, and general functions are cut into level sets afterwards. The fixed interval in (b) is chosen differently. The quantitative form (c) of Theorem A is not treated. Another AI agent audited this proof in a hostile way (`AUDIT-INDEPENDENT-PROOF-SLOPE-1-CRITERION.md`: valid). It found no error. Its remarks F1 to F7 are carried out by a word or a line each, in the first paragraph, where the claim is quoted now, and in Sections 2.3, 4, 5 and 7; they are not needed for the proof. Section 4 of the report gives second derivations of Proposition 2, of the passage to all $`w'`$ in Lemma 3, and of Lemma 4. The coordinating AI agent read it line by line, too, and found no error. Two further AI agents, which were given the same statement in the same words, also wrote complete proofs; these are not published here and have not been audited. The program for the check of signs in Section 7 is `checks/criterion-independent-proof/check_identities.py`. The text is not refereed, and no human has checked it. Apart from these places and the title, only one phrase in Section 7 on the claim that was given and a last paragraph on the files that were read are changed. The line numbers in the audit refer to the text without this heading (two lines less). sha256 of the original file: d4e475f0516f1cffbd79b15f24c408eb42c7a405805d80004998a26e96962023.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# A criterion for the compactness of bilinear averages along a curve: an independent proof

The claim that was given is the equivalence of (K) and (G) below, with the addition: "Moreover, in (G) it is enough to consider finite unions $`S`$ of bounded intervals with rational end points in a fixed bounded interval (which depends only on $`E`$ and $`\alpha`$)." The claim is true as stated, including the sentence "Moreover ...". The proof below is complete and uses only textbook facts (Tonelli/Fubini, Cauchy-Schwarz, Minkowski, continuity of translations in $`L^2`$, density of step functions, Arzelà-Ascoli, dominated convergence, Fatou, Chebyshev, and the approximation of Borel sets by an algebra of sets).

## 1. Setting and exact theorem

Let $`\alpha\in C^1(ℝ)`$, $`\beta(y)=\alpha(y)-y`$, and let $`E\subsetℝ`$ be bounded and measurable with $`\kappa:=\inf_E|\alpha'|>0`$. Put

```math
T(f,g)(x)=\int_E f(x+\alpha(y))\,g(x+y)\,dy,\qquad m_S(z,s)=\bigl|\{y\in E:\ y-z+s\in E,\ \beta(y)+z\in S,\ \beta(y-z+s)\in S\}\bigr| .
```

Fix an integer $`R`$ with $`|y|\le R`$ and $`|\alpha(y)|\le R`$ for all $`y\in E`$, and put

```math
J=[-1-R,\,2+R),\qquad J_0=[-3-2R,\,3+2R].
```

For an interval $`I`$ let $`𝒮(I)`$ be the (countable) family of all non-empty finite unions of intervals $`[p,q)\subset I`$ with rational $`p<q`$.

**Theorem.** The following are equivalent.

- **(K)** $`\{T(f,g)|_{[0,1]}:\ \|f\|_2\le1,\ \|g\|_2\le1\}`$ is relatively compact in $`L^2[0,1]`$.
- **(G)** For every $`c>0`$ there is $`\delta>0`$ such that for all Borel $`S`$ with $`|S|<\infty`$ and all real $`s`$ with $`|s|\le\delta`$: $`\ |\{z\inℝ:\ |m_S(z,s)-m_S(z,0)|>c\}|\le c|S|`$.
- **(G_fin)** The same as (G), but only for the sets $`S\in𝒮(J_0)`$.

(G) ⟹ (G_fin) is trivial. Section 3 proves (K) ⟹ (G) and Section 4 proves (G_fin) ⟹ (K). If one admits in (G_fin) all finite unions of open, closed or half-open intervals with rational end points in $`J_0`$, the condition lies between (G) and (G_fin), so it is equivalent as well. The functions $`f,g`$ may be real or complex valued; the proof covers both readings of (K).

## 2. Preliminaries

$`\|\cdot\|_2`$ is the norm of $`L^2(ℝ)`$, and $`(D_sF)(x)=F(x-s)-F(x)`$.

**2.1. $`E`$ may be taken Borel, $`|E|>0`$.** Let $`E_0\subset E`$ be Borel with $`|E\setminus E_0|=0`$. Replacing $`E`$ by $`E_0`$ changes no value $`T(f,g)(x)`$ and no value $`m_S(z,s)`$ (the set in the definition of $`m_S(z,s)`$ loses at most the null set $`(E\setminus E_0)\cup((E\setminus E_0)+z-s)`$), and the hypotheses stay true. So let $`E`$ be Borel. If $`|E|=0`$, then $`T=0`$, $`m_S=0`$ and nothing is to prove. So let $`|E|>0`$.

**2.2. Change of variables.** There is a constant $`C_0\ge1`$, depending only on $`E,\alpha`$, such that

```math
\int_E\varphi(x+\alpha(y))\,dy\le C_0\int_{ℝ}\varphi(u)\,du\qquad\text{for all }x\inℝ\text{ and all Borel }\varphi\ge0.\qquad(1)
```

*Proof.* By continuity $`|\alpha'|\ge\kappa`$ on the compact set $`\overline E`$. Since $`\alpha'`$ is uniformly continuous on a compact neighbourhood of $`\overline E`$, there is $`r>0`$ such that $`|\alpha'|\ge\kappa/2`$ on every interval of length $`r`$ that meets $`\overline E`$. Cover $`\overline E`$ by $`N`$ such intervals $`I_1,\dots,I_N`$. On $`I_i`$ the continuous function $`\alpha'`$ has no zero, so it has constant sign, $`\alpha`$ is injective on $`I_i`$, and the substitution $`u=x+\alpha(y)`$ gives $`\int_{E\cap I_i}\varphi(x+\alpha(y))dy\le\frac2\kappa\int\varphi`$. Sum over $`i`$ and take $`C_0=\max(1,2N/\kappa)`$. ∎

**2.3. Bounds for $`T`$.** By (1), applied to indicator functions of Borel null sets (every null set lies in one), changing $`f`$ on a null set changes $`f(x+\alpha(y))`$, for each fixed $`x`$, only for $`y`$ in a null subset of $`E`$. By Cauchy-Schwarz and (1), for every $`x`$,

```math
\int_E|f(x+\alpha(y))\,g(x+y)|\,dy\le C_0^{1/2}\|f\|_2\|g\|_2 .\qquad(2)
```

So $`T(f,g)(x)`$ is defined for every $`x`$ and every pair of classes $`f,g\in L^2`$. It is continuous in $`x`$, because by (1) the maps $`x\mapsto 1_E\,f(x+\alpha(\cdot))`$ and $`x\mapsto1_E\,g(x+\cdot)`$ are continuous from $`ℝ`$ into $`L^2(ℝ)`$. By Tonelli and Cauchy-Schwarz $`\|T(f,g)\|_{L^1(ℝ)}\le|E|\,\|f\|_2\|g\|_2`$. With (2) and $`C_1:=(C_0|E|)^{1/2}`$ this gives

```math
\|T(f,g)\|_2\le C_1\|f\|_2\|g\|_2 .\qquad(3)
```

If $`A,B`$ are Borel sets of finite measure, then $`0\le T(1_A,1_B)(x)\le\min\bigl(\int_E1_A(x+\alpha(y))dy,\int_E1_B(x+y)dy\bigr)\le C_0\min(|A|,|B|)`$ and $`\int T(1_A,1_B)\,dx=\int_E|(A-\alpha(y))\cap(B-y)|\,dy\le|E|\min(|A|,|B|)`$. Hence

```math
\|T(1_A,1_B)\|_2\le C_1\min(|A|,|B|).\qquad(4)
```

Finally $`T(f,g)(x+a)=T(f(\cdot+a),g(\cdot+a))(x)`$ for real $`a`$ (translation invariance).

**2.4. The functions $`F^A_w`$.** For a Borel set $`A`$ and *every* real $`w`$ put

```math
F^A_w(x)=1_E(w-x)\,1_A\bigl(w+\beta(w-x)\bigr).
```

This is a Borel function of $`(w,x)`$ with values $`0,1`$, and $`\|F^A_w\|_2^2=\int F^A_w\,dx\le|E|`$. It depends on the set $`A`$, not only on its class modulo null sets. If $`|A|<\infty`$ and $`g\in L^2`$, then the substitution $`w=x+y`$ (so that $`x+\alpha(y)=w+\beta(y)`$) gives for every $`x`$

```math
T(1_A,g)(x)=\int F^A_w(x)\,g(w)\,dw .\qquad(5)
```

For all real $`w,w',s`$, with $`S=A-w'`$ and $`z=w-w'`$,

```math
\int F^A_w(x)\,F^A_{w'}(x-s)\,dx=m_S(z,s) .\qquad(6)
```

Indeed, put $`x=w-y`$. Then $`F_w^A(x)=1`$ means $`y\in E`$, $`w+\beta(y)\in A`$, that is $`y\in E`$, $`\beta(y)+z\in S`$. Since $`w'-(x-s)=y-z+s`$, $`F^A_{w'}(x-s)=1`$ means $`y-z+s\in E`$, $`w'+\beta(y-z+s)\in A`$, that is $`y-z+s\in E`$, $`\beta(y-z+s)\in S`$.

For $`w'=0`$ we get $`m_S(z,s)=\int F^S_z(x)F^S_0(x-s)dx`$. So $`m_S(\cdot,s)`$ is a Borel function and $`0\le m_S\le|E|`$.

Expanding the product and using the translation invariance of $`dx`$ we get from (6)

```math
\int D_sF^A_w\;D_sF^A_{w'}\,dx=\bigl[m_S(z,0)-m_S(z,s)\bigr]+\bigl[m_S(z,0)-m_S(z,-s)\bigr],\qquad S=A-w',\ z=w-w' .\qquad(7)
```

**2.5. Compactness and translations.** For $`|s|\le1`$ let

```math
\omega_0(s)=\sup\|D_sT(f,g)\|_{L^2[0,1]},\qquad \omega(s)=\sup\|D_sT(f,g)\|_{L^2(ℝ)},
```

both over all $`\|f\|_2\le1`$, $`\|g\|_2\le1`$. If $`x\in[0,1]`$ and $`|s|\le1`$, then $`x`$ and $`x-s`$ lie in $`[-1,2]`$, so only the values of $`f,g`$ on $`[-1-R,2+R]`$ enter (and the single point $`2+R`$ does not matter, by 2.3):

```math
D_sT(f,g)=D_sT(f1_J,g1_J)\quad\text{on }[0,1]\qquad(|s|\le1).\qquad(8)
```

**Lemma 1.** The three statements (K), "$`\omega_0(s)\to0`$ as $`s\to0`$", "$`\omega(s)\to0`$ as $`s\to0`$" are equivalent.

*Proof.* *(K) ⟹ $`\omega_0\to0`$.* By translation invariance the restrictions of the functions $`T(f,g)`$ to $`[-1,0]`$ and to $`[1,2]`$ form, up to a translation, the same set as in (K). So the set $`𝒦`$ of the restrictions to $`[-1,2]`$ is totally bounded in $`L^2[-1,2]`$. Let $`\varepsilon>0`$ and let $`k_1,\dots,k_n`$ be a finite $`\varepsilon`$-net of $`𝒦`$ in $`L^2[-1,2]`$. If $`k\in𝒦`$ and $`\|k-k_i\|_{L^2[-1,2]}\le\varepsilon`$, then $`\|D_sk\|_{L^2[0,1]}\le2\varepsilon+\|D_sk_i\|_{L^2[0,1]}`$ for $`|s|\le1`$, and $`\max_i\|D_sk_i\|_{L^2[0,1]}\to0`$ as $`s\to0`$. So $`\limsup_{s\to0}\omega_0(s)\le2\varepsilon`$.

*$`\omega_0\to0`$ ⟹ $`\omega\to0`$.* Let $`n\inℤ`$. By translation invariance and (8), $`D_sT(f,g)(x+n)=D_sT(f_n,g_n)(x)`$ for $`x\in[0,1]`$, where $`f_n=1_J\,f(\cdot+n)`$, $`g_n=1_J\,g(\cdot+n)`$. So $`\|D_sT(f,g)\|_{L^2[n,n+1]}\le\omega_0(s)\|f1_{J+n}\|_2\|g1_{J+n}\|_2\le\omega_0(s)\|f\|_2\|g1_{J+n}\|_2`$. Square and sum over $`n`$. Every real number lies in exactly $`3+2R`$ of the intervals $`J+n`$, so $`\omega(s)\le(3+2R)^{1/2}\omega_0(s)`$.

*$`\omega\to0`$ ⟹* $`\omega_0\to0`$ is clear, as $`\omega_0\le\omega`$.

*$`\omega_0\to0`$ ⟹ (K).* For $`0<t\le1`$ let $`P_tF(x)=\frac1t\int_0^tF(x-s)\,ds=\frac1t\int_{x-t}^xF`$. For $`F=T(f,g)`$ with $`\|f\|_2,\|g\|_2\le1`$ Minkowski's inequality gives $`\|P_tF-F\|_{L^2[0,1]}\le\sup_{0<s\le t}\omega_0(s)`$. For fixed $`t`$ all these $`P_tF`$ are bounded by $`C_0^{1/2}`$, by (2), and Lipschitz with constant $`2C_0^{1/2}/t`$. By Arzelà-Ascoli their restrictions to $`[0,1]`$ are relatively compact in $`C[0,1]`$, hence in $`L^2[0,1]`$. So for every $`\varepsilon>0`$ the set in (K) lies in the $`\varepsilon`$-neighbourhood of a relatively compact set. It is therefore totally bounded. ∎

## 3. (K) implies (G)

**Proposition 2.** For every Borel set $`S`$ with $`|S|<\infty`$, every $`|s|\le1`$ and every $`c>0`$

```math
\bigl|\{z:\ |m_S(z,s)-m_S(z,0)|>c\}\bigr|\le c^{-2}\,|E|\,\omega(s)^2\,|S| .\qquad(9)
```

*Proof.* Let $`Z`$ be the set on the left; it is Borel. First, $`|Z|<\infty`$: by (1), $`\int F_z^S(x)\,dz=\int_E1_S(x+\alpha(y))dy\le C_0|S|`$ for every $`x`$, so by (6) (with $`w'=0`$) and Tonelli $`\int m_S(z,\sigma)\,dz\le C_0|S|\int F_0^S(x-\sigma)dx\le C_0|E||S|`$ for every $`\sigma`$, and so $`|Z|\le2C_0|E||S|/c`$.

Let $`g(z)=1_Z(z)\,\mathrm{sgn}\bigl(m_S(z,s)-m_S(z,0)\bigr)`$. Then $`\|g\|_2=|Z|^{1/2}`$. Let $`u=T(1_S,g)`$. By (6) with $`w'=0`$, by Fubini (the integrand is bounded by $`1_Z(z)\,|D_sF_0^S(x)|`$, which is integrable) and by (5),

```math
c|Z|\le\int g(z)\,[m_S(z,s)-m_S(z,0)]\,dz=\iint g(z)\,F^S_z(x)\,D_sF^S_0(x)\,dx\,dz=\int u\;D_sF_0^S\,dx=\int D_{-s}u\;F^S_0\,dx .
```

Now $`\|F_0^S\|_2\le|E|^{1/2}`$. Since $`D_{-s}u(x)=-(D_su)(x+s)`$, also $`\|D_{-s}u\|_2=\|D_su\|_2\le\omega(s)\|1_S\|_2\|g\|_2=\omega(s)|S|^{1/2}|Z|^{1/2}`$. By Cauchy-Schwarz $`c|Z|\le\omega(s)\,|S|^{1/2}|Z|^{1/2}|E|^{1/2}`$. If $`|Z|>0`$, divide by $`|Z|^{1/2}`$ and square; this is (9). ∎

Assume (K) and let $`c>0`$. By Lemma 1 there is $`\delta\in(0,1]`$ with $`|E|\,\omega(s)^2\le c^3`$ for $`|s|\le\delta`$. This $`\delta`$ depends on $`c,E,\alpha`$ only, since $`S`$ does not occur in $`\omega`$. By (9) the inequality in (G) holds for all Borel $`S`$ with $`|S|<\infty`$ and all $`|s|\le\delta`$. So (K) ⟹ (G).

## 4. (G_fin) implies (K)

**Lemma 3 (sets).** Assume (G_fin). Let $`0<c\le1`$, let $`\delta(c)\in(0,1]`$ belong to $`c`$ in (G_fin), and let $`|s|\le\delta(c)`$. Then for all $`A,B\in𝒮(J)`$

```math
\|D_sT(1_A,1_B)\|_2^2\le C_2\,c^{1/2}\,|A||B|,\qquad C_2=2+2|E|+4C_1^2 .\qquad(10)
```

*Proof.* For real $`w'`$ let $`\Phi(w')=\int_B\bigl|\int D_sF_w^A\,D_sF_{w'}^A\,dx\bigr|\,dw`$.

*(i) Rational $`w'\in B`$.* Then $`S:=A-w'\in𝒮(J_0)`$, because $`A\subset J`$, $`w'\in J`$ and $`J-J\subset J_0`$. Also $`|S|=|A|`$. By (7) and $`z=w-w'`$,

```math
\Phi(w')\le\sum_{\sigma\in\{s,-s\}}\int_{B-w'}|m_S(z,\sigma)-m_S(z,0)|\,dz .
```

Since $`|\sigma|\le\delta(c)`$, by (G_fin) each integrand exceeds $`c`$ only on a set of measure at most $`c|S|=c|A|`$, and it never exceeds $`|E|`$. So $`\Phi(w')\le2c\,(|B|+|E||A|)`$.

*(ii) All $`w'\in B`$ outside a countable set.* The set $`V=\{v:\ |\{y\in E:\beta(y)=v\}|>0\}`$ is countable, since the sets $`\{y\in E:\beta(y)=v\}`$ are disjoint and $`|E|<\infty`$. Let $`\partial A`$ be the finite boundary of $`A`$. Let $`w_0\in B`$ be outside the countable set $`\{a-v:a\in\partial A,\,v\in V\}`$. As $`B`$ is a finite union of intervals $`[p,q)`$, $`p<q`$, there are rational $`w_n\in B`$ with $`w_n\to w_0`$. Write $`F_w^A(x)=G_w(w-x)`$ with $`G_w(y)=1_E(y)1_A(w+\beta(y))`$. Then

```math
\|F^A_{w_n}-F^A_{w_0}\|_2\le\|G_{w_n}-G_{w_0}\|_2+\|G_{w_0}(\cdot+w_n-w_0)-G_{w_0}\|_2 .
```

The last term tends to $`0`$ by continuity of translations in $`L^2`$. If $`w_0+\beta(y)\notin\partial A`$, then $`1_A`$ is constant near $`w_0+\beta(y)`$ and $`G_{w_n}(y)\to G_{w_0}(y)`$. By the choice of $`w_0`$ this is the case for almost every $`y\in E`$. Since $`0\le G_w\le1_E`$, dominated convergence gives $`\|G_{w_n}-G_{w_0}\|_2\to0`$. By Cauchy-Schwarz and $`\|D_sF\|_2\le2\|F\|_2`$, $`|\Phi(w_n)-\Phi(w_0)|\le4|B||E|^{1/2}\|F^A_{w_n}-F^A_{w_0}\|_2\to0`$. With (i), $`\Phi(w_0)\le2c(|B|+|E||A|)`$. (The exceptional countable set is not needed if $`w_n\ge w_0`$ is chosen. As $`A`$ and $`B`$ are finite unions of intervals $`[p,q)`$, $`1_A`$ is right-continuous and there are rational $`w_n\in B`$, $`w_n\ge w_0`$, $`w_n\to w_0`$; so $`G_{w_n}\to G_{w_0}`$ everywhere on $`E`$.)

*(iii) End of the proof.* By (5), $`D_sT(1_A,1_B)(x)=\int_BD_sF_w^A(x)\,dw`$. By Fubini ($`|B|<\infty`$, $`|D_sF^A_w|\le1`$, and $`D_sF^A_w`$ vanishes outside a set of measure $`\le2|E|`$) and by (ii)

```math
\|D_sT(1_A,1_B)\|_2^2=\int_B\int_B\int D_sF_w^A\,D_sF_{w'}^A\,dx\,dw\,dw'\le\int_B\Phi(w')\,dw'\le2c|B|^2+2c|E||A||B| .
```

If $`|B|\le c^{-1/2}|A|`$, the right side is at most $`(2+2|E|)c^{1/2}|A||B|`$. If $`|B|>c^{-1/2}|A|`$, then by (4) $`\|D_sT(1_A,1_B)\|_2^2\le4C_1^2|A|^2\le4C_1^2c^{1/2}|A||B|`$. ∎

**Lemma 4 (from sets to functions).** For $`|s|\le1`$ let $`\theta(s)=\sup\{\|D_sT(1_A,1_B)\|_2\,(|A||B|)^{-1/2}:\ A,B\in𝒮(J)\}`$, which is finite by (4). Then for every integer $`M\ge0`$

```math
\omega_0(s)\le64(2M+1)\,\theta(s)+256\,C_1\,2^{-M} .\qquad(11)
```

*Proof.* By (8), $`\omega_0(s)\le\sup\|D_sT(f,g)\|_2`$ over $`f,g\in L^2(J)`$ (extended by $`0`$) with norms $`\le1`$. Let $`𝒟`$ be the linear space of the step functions $`\sum_ia_i1_{[p_i,q_i)}`$ (finite sums, $`a_i\inℂ`$, rational $`p_i<q_i`$, $`[p_i,q_i)\subset J`$). It is dense in $`L^2(J)`$. So by (3) we may assume $`f,g\in𝒟`$, $`\|f\|_2,\|g\|_2\le1`$. A function in $`𝒟`$ is constant on each interval of a finite partition of $`J`$ into intervals $`[p,q)`$ with rational end points; so all its level sets $`\{f\in W\}`$, $`0\notin W`$, are empty or in $`𝒮(J)`$.

*(i)* Let $`a,b\in𝒟`$ and $`A,B\in𝒮(J)`$ with $`|a|\le1_A`$, $`|b|\le1_B`$. Then

```math
\|D_sT(a,b)\|_2\le16\,\sup\{\|D_sT(1_{A'},1_{B'})\|_2:\ A'\subset A,\ B'\subset B,\ A',B'\in𝒮(J)\} .
```

Indeed $`a=(\mathrm{Re}\,a)^+-(\mathrm{Re}\,a)^-+\sqrt{-1}\,\bigl((\mathrm{Im}\,a)^+-(\mathrm{Im}\,a)^-\bigr)`$. Let $`h`$ be one of these four positive or negative parts. Then $`h\in𝒟`$ and $`0\le h\le1_A`$. If $`0<t_1<\dots<t_L\le1`$ are the non-zero values of $`h`$ and $`t_0=0`$, then $`h=\sum_{l=1}^L(t_l-t_{l-1})1_{\{h\ge t_l\}}`$, where the coefficients are positive with sum $`\le1`$ and the sets $`\{h\ge t_l\}`$ are in $`𝒮(J)`$ and contained in $`A`$. The same holds for $`b`$. Now use bilinearity and the triangle inequality ($`4\cdot4`$ pairs of parts).

*(ii)* For $`j,k\inℤ`$ let $`A_j=\{2^j\le|f|<2^{j+1}\}`$, $`B_k=\{2^k\le|g|<2^{k+1}\}`$; only finitely many of them are non-empty. Let $`u_j=2^{j+1}|A_j|^{1/2}`$, $`v_k=2^{k+1}|B_k|^{1/2}`$. Then $`\sum_ju_j^2\le4\|f\|_2^2\le4`$ and $`\sum_kv_k^2\le4`$. Apply (i) to $`a=2^{-j-1}f1_{A_j}`$, $`b=2^{-k-1}g1_{B_k}`$, and use for $`A'\subset A_j`$, $`B'\subset B_k`$ the definition of $`\theta`$ on the one hand, and $`\|D_sT(1_{A'},1_{B'})\|_2\le2C_1\min(|A'|,|B'|)`$ from (4) on the other hand. This gives both

```math
\|D_sT(f1_{A_j},g1_{B_k})\|_2\le16\,\theta(s)\,u_jv_k,\qquad \|D_sT(f1_{A_j},g1_{B_k})\|_2\le32\,C_1\min\bigl(2^{k-j}u_j^2,\ 2^{j-k}v_k^2\bigr),
```

because $`2^{j+1}2^{k+1}|A_j|=2^{k-j}u_j^2`$ and $`2^{j+1}2^{k+1}|B_k|=2^{j-k}v_k^2`$.

*(iii)* $`f=\sum_jf1_{A_j}`$ and $`g=\sum_kg1_{B_k}`$ are finite sums, so $`\|D_sT(f,g)\|_2\le\sum_{j,k}\|D_sT(f1_{A_j},g1_{B_k})\|_2`$. For the pairs with $`|j-k|\le M`$ use the first bound: for each of the $`2M+1`$ values $`m=j-k`$, $`\sum_ju_jv_{j-m}\le4`$ by Cauchy-Schwarz, so these pairs contribute at most $`64(2M+1)\theta(s)`$. For the pairs with $`j-k>M`$ use $`32C_12^{k-j}u_j^2`$: their sum is at most $`32C_1\sum_{m>M}2^{-m}\sum_ju_j^2\le128\,C_12^{-M}`$. For $`k-j>M`$ use $`32C_12^{j-k}v_k^2`$ and get the same bound. ∎

**Conclusion.** Assume (G_fin). By Lemma 3, $`\theta(s)\le C_2^{1/2}c^{1/4}`$ for all $`|s|\le\delta(c)`$ and every $`c\in(0,1]`$; that is, $`\theta(s)\to0`$ as $`s\to0`$. By (11), $`\limsup_{s\to0}\omega_0(s)\le256\,C_12^{-M}`$ for every $`M`$. So $`\omega_0(s)\to0`$, and (K) follows from Lemma 1. Together with (K) ⟹ (G) ⟹ (G_fin) the theorem is proved. ∎

## 5. Three remarks (not needed for the claim)

1. *Rational $`s`$ suffice in (G_fin).* For fixed $`S`$, $`|m_S(z,s)-m_S(z,s')|\le\|F^S_0(\cdot-s)-F^S_0(\cdot-s')\|_{L^1}\to0`$ as $`s'\to s`$, uniformly in $`z`$. So if $`s_n\to s`$, then $`\{z:|m_S(z,s)-m_S(z,0)|>c\}`$ is contained in the lower limit of the sets $`\{z:|m_S(z,s_n)-m_S(z,0)|>c\}`$, and its measure is at most the lower limit of their measures. Hence (G_fin) is a statement about countably many pairs $`(S,s)`$.
2. *Weights.* Let $`1_E(y)`$ be replaced by a real, bounded, Borel weight $`\tau`$ of compact support with $`\inf\{|\alpha'(y)|:\tau(y)\ne0\}>0`$, and $`m_S(z,s)`$ by $`\int\tau(y)\tau(y-z+s)1_S(\beta(y)+z)1_S(\beta(y-z+s))dy`$. The same proof works with $`F^A_w(x)=\tau(w-x)1_A(w+\beta(w-x))`$: the bounds $`|E|`$ for $`\|F_w^A\|_2^2`$ and for $`|m_S(z,\sigma)-m_S(z,0)|`$ become $`\|\tau\|_2^2`$ and $`2\|\tau\|_2^2`$, and the constants in (1)-(4) get factors that depend on $`\tau`$. For $`\tau`$ of variable sign, (4) must be read with $`|T(1_A,1_B)|`$.
3. *A second, direct proof of the sentence "Moreover ...", that is, of (G_fin) ⟹ (G).* Let $`\nu(S)=|\{y\in E:\beta(y)\in S\}|=\int F_0^S\,dx\le|E|`$ and $`J_1=[-4R-2,\,4R+2)`$. If $`|s|\le1`$, then $`m_S(z,s)=m_{S\cap J_1}(z,s)`$, because $`y\in E`$ and $`y'=y-z+s\in E`$ give $`|z|\le2R+1`$, $`|\beta(y)+z|\le4R+1`$ and $`|\beta(y')|\le2R`$. As $`|S\cap J_1|\le|S|`$, we may assume $`S\subset J_1`$. The finite unions of rational intervals $`[p,q)\subset J_1`$, together with the empty set, form an algebra that generates the Borel sets of $`J_1`$. Hence there are such unions $`S_n`$ with $`|S\triangle S_n|+\nu(S\triangle S_n)\to0`$. By (6) and (1), for every real $`s`$, $`\int|m_S(z,s)-m_{S_n}(z,s)|\,dz\le C_0|E|\,|S\triangle S_n|+C_0|S_n|\,\nu(S\triangle S_n)\to0`$. Assume now that (G) holds for the finite unions of rational intervals $`[p,q)\subset J_1`$, with some $`\delta(\cdot)\le1`$. If $`|s|\le\delta(c/2)`$, then by Chebyshev's inequality $`|\{z:|m_S(z,s)-m_S(z,0)|>c\}|\le\frac c2|S_n|+o(1)\to\frac c2|S|`$. This is (G) for all Borel sets. Approximation in Lebesgue measure alone would not be enough, since it does not control $`\nu(S\triangle S_n)`$. One line gives the same for $`J_0`$: $`\beta(y)+z=\alpha(y)-y'+s`$, so $`|\beta(y)+z|\le2R+1`$, and $`J_1`$ may be replaced by $`[-3-2R,3+2R)`$. If $`S_n`$ is empty, the inequality for $`S_n`$ is trivial.

## 6. Delicate steps

- **$`S`$ is a set, not a class.** $`m_S(z,s)`$ is a correlation with the one function $`F_0^S`$, that is, with the base point $`w'=0`$ exactly, and $`F_0^S`$ can change if $`S`$ is changed on a null set (when $`\beta_*(1_Edy)`$ has a singular part). In Section 3 this does no harm: $`F_0^S`$ is only used as an element of $`L^2(ℝ)`$ with norm $`\le|E|^{1/2}`$, whatever $`S`$ is, and only $`z`$ is integrated. In Section 4 the sets $`A`$ are honest finite unions of intervals and (G_fin) is applied to the honest translates $`A-w'`$.
- **Rational translates.** $`A-w'`$ has rational end points only for rational $`w'`$, and the rationals are a null set of base points. Lemma 3 (ii) passes to almost every $`w'`$; the map $`w'\mapsto F_{w'}^A\in L^2`$ can be discontinuous, but only at countably many $`w'`$, which come from the atoms of $`\beta_*(1_Edy)`$. In the main proof the passage from $`𝒮(J_0)`$ to all Borel sets goes through (K), so no Borel set has to be approximated inside $`m_S`$; Remark 3 shows how this could be done as well.
- **Reduction of $`L^2`$ functions to sets.** If $`\beta`$ is constant on $`E`$, then $`T(f,g)`$ is not even defined for general $`f\in L^{p_1}`$, $`g\in L^{p_2}`$ with $`1/p_1+1/p_2>1`$. So $`(2,2)`$ is an end point, and one cannot simply interpolate between estimates for sets. The bound (4) with $`\min(|A|,|B|)`$ gives the decay $`2^{-|j-k|}`$ off the diagonal, and near the diagonal Cauchy-Schwarz loses only the factor $`2M+1`$.
- **Uniformity.** In (9) nothing but the factor $`|S|`$ depends on $`S`$. In (10) and (11) the constants depend on $`E,\alpha`$ only, and $`\delta(c)`$ is the one from (G_fin). Both signs $`\pm s`$ are used in (7); (G_fin) covers both.

## 7. What this settles and what it does not

It settles the claim: (K), (G) and (G_fin) are equivalent for every $`\alpha\in C^1`$ and every bounded measurable $`E`$ with $`\inf_E|\alpha'|>0`$, with $`J_0=[-3-2R,3+2R]`$ as the fixed bounded interval. It cannot be an arbitrary bounded interval: for $`\alpha(y)=2y`$, $`E=[0,\frac12]`$, $`I=[5,6]`$ we have $`m_S\equiv0`$ for all $`S\subset I`$, but (K) fails. It does not decide for any new pair $`(\alpha,E)`$ whether these properties hold; in particular it does not decide the case $`\alpha'=1`$ on $`E`$. It says nothing about points where $`\alpha'=0`$.

**Due to others.** The question for which $`\alpha`$ (K) holds is Bourgain's, as quoted to me together with the claim (J. Anal. Math. 50 (1988), 169-181, final remark (2)); I did not consult that paper, and no result from it is used. The method is standard (the $`L^2`$ translation criterion for compactness, proved here in the form needed; a $`T^*T`$ computation; dyadic level sets). No other source was used. I did not search the literature for the criterion and do not claim that it is new.

**Check of signs.** Identities (5), (6), (7), the double-integral formula in Lemma 3 (iii) and the duality identity in Section 3 were also tested in exact integer arithmetic in a discrete model ($`ℤ`$ with counting measure, random $`E,\beta,A,B,s`$, 400 cases). This is no part of the proof.
