# Part 5, second file: proof of Theorem 11 (Sections 28, 29 and 30.1 to 30.6)

*This is the second of three files which are one text, Part 5 of the note. The first file, [`NOTE-PART-5.md`](NOTE-PART-5.md), contains the introduction, the results (Section 26), the identity for the resonances of order six (Section 27), and Section 32: what is settled and what is open, credits, delicate steps. The third file, [`NOTE-PART-5-3.md`](NOTE-PART-5-3.md), contains Sections 30.7, 30.8 and 31. Sections 28 and 29 are audited in `AUDIT-PART-5-A.md`, Sections 30.1 to 30.6 in `AUDIT-PART-5-B.md`; see the beginning of the first file. Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). The text is not refereed, and no human has checked it.*

## 28. Normal form for the low modes and resonances of order eight

### 28.1 Conventions

From now on (DC) and (26.1) hold. We use the conventions of Section 20.1: $`\eta=\varepsilon^2`$, $`u=\varepsilon v`$, $`J_n(v)=|v_n|^2`$, and $`v`$ satisfies the equations with the Hamiltonian
```math
𝖧_\varepsilon(v)=\Lambda(v)+\eta H_4(v)+\sum_{j\ge4}\eta^{j-1}F_{2j}(v).\qquad(28.1)
```
For a monomial $`𝐯=v_{n_1}\cdots v_{n_j}\bar v_{m_1}\cdots\bar v_{m_j}`$, $`\sum n_i=\sum m_i`$, let $`\Omega=\sum\omega_{n_i}-\sum\omega_{m_i}=\mathrm{tr}(𝖦S)`$, $`S=\sum n_i\otimes n_i-\sum m_i\otimes m_i`$. By (DC) a resonant monomial ($`\Omega=0`$) has $`S=0`$. A quadruple is trivial if $`\{n_1,n_2\}=\{m_1,m_2\}`$, and a non-trivial quadruple with indices of modulus $`\le x`$, $`x\ge1`$, satisfies $`|\Omega|\ge c\,x^{-2\tau}`$ (20.3). $`C`$ denotes constants which may depend on $`d,𝖦,\gamma,\tau,\lambda,C_0`$ and, where it is said, on $`s`$ and on a bound $`K`$ of a norm.

Let $`\rho=\frac1{4(p_d+1)}\le\frac18`$ be the number of Lemma 20.2, and
```math
\sigma_2=\frac{8\tau+2}\rho .
```
We fix $`s_0>10^5(d+\tau+\sigma_2)`$, which depends only on $`d`$ and $`\tau`$. For $`s\ge s_0`$ let
```math
N=\varepsilon^{-20/s},\qquad B_N=\{n\inℤ^d:|n|\le N\},\qquad𝐁=C_4N^{8\tau},
```
with a constant $`C_4`$ which is chosen in the proof of Lemma 28.1. For small $`\varepsilon`$ we have $`𝐁^{15}N^{10d}\le\eta^{-1/50}`$, because $`N^{120\tau+10d}=\eta^{-(1200\tau+100d)/s}`$. The space $`𝔼_N=ℂ^{B_N}`$, the spaces $`𝒫_i(N)`$ of polynomials of degree $`2i`$, the norms $`|z|=\sum|z_n|`$, $`\|z\|_s`$ and $`|P|`$, and $`\Lambda_N,ℋ_N,ℳ_N`$ are defined as in 20.3; the estimates (20.11) hold.

### 28.2 The normal form

**Lemma 28.1.** *Let $`s\ge s_0`$, $`R\ge1`$. For $`0<\varepsilon\le\varepsilon_0(s,R)`$ there is a real analytic symplectic map $`\Phi`$ from $`\{|z|<2R\}\subset𝔼_N`$ into $`\{|z|<3R\}`$ with all the properties which are stated for it in Lemma 20.5 up to and including (20.12) (with the present number $`𝐁`$), such that*
```math
ℋ_N\circ\Phi=\Lambda_N+\eta h_0+\eta^2h_1+\eta^3h_2+\eta^4h_3+\eta^5R_\varepsilon,\qquad h_0=\lambdaℳ_N^2-\frac\lambda2\sum_{|n|\le N}|z_n|^4 .\qquad(28.2)
```
*Here $`h_i\in𝒫_{i+2}(N)`$ contains only resonant monomials, $`|h_i|\le𝐁^{i+1}`$ for $`i=1,2,3`$, and $`|R_\varepsilon|+|X_{R_\varepsilon}|\le C𝐁^5`$ for $`|z|<2R`$. Moreover:*

*(i) $`h_1=h_1^0+h_1^\sharp`$, where $`h_1^0`$ is a function of the actions $`|z_n|^2`$, and every monomial of $`h_1^\sharp`$ has at least two indices of modulus larger than $`N/15`$.*

*(ii) $`h_2=\big[F_8+\frac13\{\{H_4,\chi_2\},\chi_2\}+\frac16\{\{h_0,\chi_2\},\chi_2\}\big]_{\rm res}`$ with $`\chi_2`$ as in (20.14), all indices in $`B_N`$. If $`x`$ is the largest modulus of an index of a monomial, its coefficient in $`h_2`$ is at most $`C(1+x)^{4\tau}`$, with $`C`$ independent of $`N`$.*

*The constants $`C`$ in (20.12) and in the estimate of $`R_\varepsilon`$ depend on $`s`$ and $`R`$; the constant in (ii) does not.*

*Proof.* The procedure is that of Lemma 20.5, with the steps $`j=2,3,4,5`$. For monomials of degree $`\le10`$ with indices in $`B_N`$ we have $`|S|\le10N^2`$, so $`\Omega=0`$ or $`|\Omega|^{-1}\le CN^{2\tau}`$. Each step multiplies the constant $`B`$ in the notation $`G\prec B`$ by at most $`CN^{2\tau}`$. After four steps $`G\prec𝐁`$ with $`𝐁=C_4N^{8\tau}`$, and the terms of degree $`\ge12`$ form $`\eta^5R_\varepsilon`$. As $`\eta𝐁`$ is small, everything converges for $`|z|\le3R`$.

*(i)* By (20.14) and $`F_6=0`$ we have $`h_1=[\frac12\{H_4,\chi_2\}]_{\rm res}`$, where in the bracket (27.4) only those terms occur for which also the index $`l`$ is in $`B_N`$. A resonant monomial with a common index $`n_i=m_k`$ is a function of the actions. Let $`n,m`$ be a resonant sextuple without common index, and $`x`$ the largest modulus of its indices. By (DC) it satisfies (27.1). If $`3x\le N`$, then for all permutations $`|l|=|n_1+n_2-m_1|\le N`$, so no term of (27.4) is missing, and the coefficient is $`0`$ by Proposition 27.2. So for the remaining monomials $`x>N/3`$; and since $`\sum n_i=\sum m_i`$, the second largest modulus is at least $`x/5>N/15`$.

*(ii)* Since $`\{\Lambda_N,\chi_2\}=h_0-H_4`$, the coefficient of $`\eta^3`$ after the first step is
```math
F_8+\tfrac12\{\{H_4,\chi_2\},\chi_2\}+\tfrac16\{\{h_0-H_4,\chi_2\},\chi_2\}=F_8+\tfrac13\{\{H_4,\chi_2\},\chi_2\}+\tfrac16\{\{h_0,\chi_2\},\chi_2\}.
```
(There is no term with $`F_6`$.) The second step adds $`\{h_0,\chi_3\}`$, and the third step removes the non-resonant part. $`\{h_0,\chi_3\}`$ has no resonant part, because $`h_0`$ depends only on the actions and all monomials of $`\chi_3`$ are non-resonant. This is the formula for $`h_2`$.

The coefficient of a monomial $`𝐳`$ of degree eight in $`\{\{H_4,\chi_2\},\chi_2\}`$ is a sum of a bounded number of terms. Each of them belongs to a chain of three quadruples: the eight indices of $`𝐳`$ are distributed to the quadruples, and two neighbouring quadruples have one more index in common, which disappears in the bracket. The two inner indices are determined by the relations $`\sum n_i=\sum m_i`$ of the two quadruples at the ends of the chain, each of which contains three indices of $`𝐳`$; so their moduli are at most $`3x`$. The term is bounded by $`C/|\Omega'\Omega''|`$ with the divisors of two non-trivial quadruples with indices of modulus $`\le3x`$, and by (20.3) this is at most $`Cx^{4\tau}`$ (here $`x\ge1`$, because the quadruples are non-trivial). Since $`\{ℳ_N^2,\chi_2\}=0`$, $`\{h_0,\chi_2\}=-\frac\lambda2\{\sum|z_n|^4,\chi_2\}`$, and each monomial of this function is a monomial of $`\chi_2`$ multiplied with $`|z_n|^2`$ for one of its four indices $`n`$. So the coefficients of $`\{\{h_0,\chi_2\},\chi_2\}`$ are bounded in the same way. The coefficients of $`F_8`$ are bounded by $`C_0^4`$. $`\square`$

### 28.3 The equation for the low modes

Let $`K\ge1`$, and let $`v`$ be a solution with $`\|v(t)\|_s\le K`$ on an interval, $`s\ge s_0`$. As in 20.3 let $`\Pi_Nv=(v_n)_{|n|\le N}`$, choose $`R=R(s,K)`$ with $`|v|_{\ell^1}\le\frac12R`$ for $`\|v\|_s\le K`$, and put $`z(t)=\Phi^{-1}(\Pi_Nv(t))`$. As in (20.16)
```math
|z|\le R,\quad\|z\|_s\le2K,\quad\|z-\Pi_Nv\|_s\le\eta^{0.9},\quad\sum_{|n|\le N}\langle n\rangle^{2s}\big||z_n|^2-|v_n|^2\big|\le C\eta^{0.9},\qquad C=C(s,K).\qquad(28.3)
```

*The errors* (here and in (28.5) $`C=C(s,K)`$). For $`M\ge N/15`$ we have $`\sum_{|n|\ge M}|v_n|\le C(s)KN^{d/2-s}`$, and $`N^{d/2-s}=\varepsilon^{20-10d/s}\le\varepsilon^{19.9}`$. The same is true for $`z`$. So first $`\frac d{dt}\Pi_Nv=X_{ℋ_N}(\Pi_Nv)+\zeta_1`$ with $`|\zeta_1|\le C\eta\,\varepsilon^{19.9}`$. Secondly, in each monomial of a component of $`X_{h_1^\sharp}`$ there remains at least one factor with an index of modulus $`>N/15`$, so $`|X_{h_1^\sharp}(z)|\le C𝐁^2\varepsilon^{19.9}`$. Therefore, for small $`\varepsilon`$,
```math
\dot z=X_{\widehat H}(z)+\zeta_2,\qquad\widehat H=\Lambda_N+\eta h_0+\eta^2h_1^0+\eta^3h_2+\eta^4h_3+\eta^5R_\varepsilon,\qquad|\zeta_2|\le\varepsilon^{20}.\qquad(28.4)
```
So up to this error the terms of order $`\eta^2`$ in the Hamiltonian are a function of the actions. We write $`J=J(z)`$, and $`|J|`$ is the Euclidean norm.

*Almost conserved quantities.* $`h_0,h_1^0,h_2,h_3`$ commute with $`\Lambda_N`$, all functions are gauge invariant, and $`\{\Lambda_N,\eta^5R_\varepsilon\}=O(\eta^5N^2𝐁^5)`$. So for all times $`t,t'`$ of the interval
```math
|\Lambda_N(z(t))-\Lambda_N(z(t'))|\le\eta^{4.9}|t-t'|,\qquad|ℳ_N(z(t))-ℳ_N(z(t'))|\le\eta^9|t-t'|,
```
```math
\big||J(z(t))|^2-|J(z(t'))|^2\big|\le C\big(\eta^{0.9}+\eta^{3.9}|t-t'|\big).\qquad(28.5)
```
For the last inequality note that $`\widehat H(z(t))`$ changes at most by $`\eta^9|t-t'|`$, and that by (28.4)
```math
\eta\Big(\lambdaℳ_N^2-\frac\lambda2|J|^2\Big)=\widehat H-\Lambda_N-\eta^2h_1^0-\eta^3h_2-\eta^4h_3-\eta^5R_\varepsilon ,
```
where the last four terms are $`O(\eta^2𝐁^2)`$. As before, this is where the convexity enters.

### 28.4 Resonances of order eight

Consider a resonant monomial of degree eight with indices in $`B_N`$. It satisfies $`\sum n_i=\sum m_i`$ and $`\sum n_i\otimes n_i=\sum m_i\otimes m_i`$. If an $`n_i`$ is equal to an $`m_j`$, the other six indices satisfy these relations too. Let $`\kappa=\sum_i(e_{m_i}-e_{n_i})`$ be the harmonic. After all common indices are removed, either nothing is left, and $`\kappa=0`$, or six or eight indices are left (four are impossible, because resonant quadruples are trivial). Let $`ℛ=ℛ_N`$ be the set of all $`\kappa\ne0`$ which occur, together with the harmonics of the resonant monomials of degree six (the constants below do not depend on $`N`$). So for $`\kappa\inℛ`$ we have $`|\kappa|_1=2k`$, $`k\in\{3,4\}`$, and the indices $`q_1,\dots,q_{2k}`$ of $`\kappa`$ (with multiplicity) satisfy
```math
\sum_i\pm q_i=0,\qquad\sum_i\pm q_i\otimes q_i=0\qquad(28.6)
```
with $`k`$ signs $`+`$ and $`k`$ signs $`-`$, and no index occurs with both signs. We order them, $`|q_1|\ge|q_2|\ge\dots`$, and write
```math
h_2=h_2^0(J)+\sum_{\kappa\inℛ}h_2^\kappa ,
```
where $`h_2^\kappa`$ is the sum of the terms with the harmonic $`\kappa`$. If $`|\kappa|_1=8`$, this is one monomial; if $`|\kappa|_1=6`$, it is a product of a monomial of degree six and of a linear combination of the $`|z_l|^2`$, $`|l|\le N`$.

**Lemma 28.2.** *Let $`\kappa\inℛ`$ and $`x=|q_1|`$. Then $`x\ge1`$, $`|q_2|\ge x/7`$ and $`|q_3|\ge\sqrt x/24`$. If $`s\ge s_0`$ and $`\|z\|_s\le2K`$, then $`|h_2^\kappa(z)|\le C(s,K)\,|q_3|^{8\tau}\prod_i|z_{q_i}|`$.*

*Proof.* Not all $`q_i`$ vanish, so $`x\ge1`$, and $`x\le7|q_2|`$ by the first relation. Let $`b=|q_3|`$.

*Equal signs of $`q_1,q_2`$.* The trace of the second relation gives $`x^2\le|q_1|^2+|q_2|^2\le4b^2`$, so $`b\ge x/2\ge\sqrt x/24`$.

*Opposite signs.* Let $`\alpha=q_1-q_2`$. Then $`\alpha\ne0`$, because no index cancels, and $`|\alpha|\le6b`$. The second relation gives $`q_1\otimes q_1-q_2\otimes q_2=T`$ with $`|T|\le6b^2`$, that is $`q_1\otimes\alpha+\alpha\otimes q_1=T+\alpha\otimes\alpha`$. Since $`|\xi\otimes\alpha+\alpha\otimes\xi|^2=2|\xi|^2|\alpha|^2+2\langle\xi,\alpha\rangle^2\ge2|\xi|^2|\alpha|^2`$, we get $`\sqrt2\,x|\alpha|\le6b^2+|\alpha|^2`$. If $`b\le x/24`$, then $`|\alpha|\le x/4`$, so $`x\le x|\alpha|\le6b^2/(\sqrt2-\frac14)\le6b^2`$ and $`b\ge\sqrt x/24`$. If $`b>x/24`$, then $`b>\sqrt x/24`$, because $`x\ge1`$.

*The estimate of $`h_2^\kappa`$.* We have $`x\le576\,b^2`$. If $`|\kappa|_1=8`$, the coefficient is at most $`C(1+x)^{4\tau}\le Cb^{8\tau}`$ by Lemma 28.1(ii). If $`|\kappa|_1=6`$, the coefficient of $`|z_l|^2\prod_iz_{q_i}^{(\pm)}`$ is at most $`C(1+x+|l|)^{4\tau}\le Cb^{8\tau}(1+|l|)^{4\tau}`$, and $`\sum_l(1+|l|)^{4\tau}|z_l|^2\le C\|z\|_s^2`$. $`\square`$

For $`L\ge1`$ and $`X>0`$ let
```math
\theta_L(z)=\sum_{\kappa\inℛ,\ |q_1|>L}|h_2^\kappa(z)|,\qquad𝒯_X(z)=\sum_{X\le|n|\le N}|n|^2|z_n|^2,\qquad𝒮_X(z)=\sum_{X\le|n|\le N}|n|^{8\tau}|z_n| .
```
In the sum $`\theta_L`$ we have $`|q_1||q_2|\ge L^2/7`$, $`|q_2|\ge L/7`$ and $`|q_3|\ge\sqrt L/24`$. If $`q_3,\dots,q_{2k}`$ and all signs are given, then $`\pm q_1\pm q_2`$ is given, so $`q_2`$ is an injective function of $`q_1`$. By the Cauchy–Schwarz inequality the sum of $`|q_1z_{q_1}||q_2z_{q_2}|`$ over all pairs $`(q_1,q_2)`$ which belong to these $`q_3,\dots,q_{2k}`$ is at most $`𝒯_{L/7}(z)`$. Therefore, for $`\|z\|_s\le2K`$,
```math
\theta_L(z)\le C(s,K)\,L^{-2}\,𝒯_{L/7}(z)\,𝒮_{\sqrt L/24}(z).\qquad(28.7)
```

*The tails.* Let $`z(t)`$ be as in 28.3 for $`0\le t\le t_1`$, and let $`D(t)=\sup_{0\le t'\le t}|J(z(t'))-J(z(0))|`$, $`1\le L\le N`$, $`X>0`$. As in (20.20) and (20.21) we have, with constants $`C`$ which depend in the first inequality only on $`d,𝖦`$ and in the second one also on $`s,K`$,
```math
𝒯_{L/7}(z(t))\le C\big(𝒯_{L/7}(z(0))+L^{2+d/2}D(t)+\eta^{4.9}t\big),\qquad(28.8)
```
```math
𝒮_X(z(t))\le𝒮_X(z(0))+C\big(L^{8\tau+d}D(t)^{1/2}+𝒯_{L/7}(z(t))^{1/4}\big).\qquad(28.9)
```
*Proof.* (28.8): $`\Lambda_N(z)`$ is almost conserved by (28.5), and $`\sum_{|n|<L/7}|J_n(z(t))-J_n(z(0))|\le CL^{d/2}D(t)`$. (28.9): $`|z_n(t)|\le|z_n(0)|+|J_n(z(t))-J_n(z(0))|^{1/2}`$. We use this for $`|n|<L/7`$, with $`\sum_{|n|<L/7}a_n^{1/2}\le CL^{3d/4}(\sum a_n^2)^{1/4}`$. For $`|n|\ge L/7`$ we use the Hölder inequality
```math
\sum_{L/7\le|n|\le N}|n|^{8\tau}|z_n|\le\Big(\sum_{L/7\le|n|\le N}|n|^2|z_n|^2\Big)^{1/4}\Big(\sum|n|^{2s}|z_n|^2\Big)^{1/4}\Big(\sum_{n\ne0}|n|^{16\tau-1-s}\Big)^{1/2}.\qquad\square
```

## 29. The norm of $`H^s`$

We use the clusters, the weights $`w_n`$, the function $`W=\sum w_n|v_n|^2`$ and the number $`x_\Theta`$ of 20.2, for $`\Theta\ge\Theta_1`$. For a monomial $`V=(n_1,\dots,n_j;m_1,\dots,m_j)`$ with $`\sum n_i=\sum m_i`$ we write $`\Omega(V)`$ and $`g(V)=\sum w_{n_i}-\sum w_{m_i}`$. We say that the indices $`n_i`$ have the sign $`+`$ and the indices $`m_i`$ the sign $`-`$.

### 29.1 A dichotomy

**Lemma 29.1.** *There is $`C_{10}\ge1`$, depending only on $`d`$ and $`𝖦`$, with the following property. Let $`V`$ be a monomial of degree $`4`$, $`6`$ or $`8`$, let $`P,P'`$ be two of its indices (at different places), and let $`x,y\ge1`$ be numbers with $`|P|,|P'|\ge x/7`$ and $`x^\rho\ge C_{10}\,y^2`$, such that all other indices of $`V`$ have modulus $`\le3y`$.*

*(D1) If $`P,P'`$ have equal signs, or if $`[P]\ne[P']`$, then $`|\Omega(V)|\ge\frac12x^\rho`$.*

*(D2) If $`P,P'`$ have opposite signs and $`[P]=[P']`$, then $`|g(V)|\le C_s\,y^{2s}`$.*

*Proof.* The other indices, at most six, contribute at most $`54g_+y^2`$ to $`|\Omega(V)|`$. If the signs are equal, $`|\Omega(V)|\ge\frac{2g_-}{49}x^2-54g_+y^2\ge\frac12x^\rho`$ if $`C_{10}`$ is large (then $`x`$ is large too). Let the signs be opposite. Then $`|P-P'|\le18y`$ by $`\sum n_i=\sum m_i`$. If $`[P]\ne[P']`$, Lemma 20.2(ii) gives
```math
|P-P'|+|\omega_P-\omega_{P'}|>(|P|+|P'|)^\rho\ge(\tfrac27)^{1/8}x^\rho\ge0.8\,x^\rho,
```
so $`|\Omega(V)|\ge0.8\,x^\rho-18y-54g_+y^2\ge\frac12x^\rho`$. If $`[P]=[P']`$, the weights of $`P`$ and $`P'`$ are equal and cancel in $`g(V)`$, and by (20.4) the others give $`|g(V)|\le6\,C_s(3y)^{2s}`$. $`\square`$

We take $`C_{10}`$ so large that $`x^\rho\ge C_{10}y^2`$, $`y\ge1`$, also implies $`100\,y\le x`$.

### 29.2 The correction of degree six

Let $`E_4`$ be as in 20.2: $`E_4=\frac\lambda2\sum e(V)\,v_{n_1}v_{n_2}\bar v_{m_1}\bar v_{m_2}`$, where $`e(V)=g(V)/\Omega(V)`$ for non-trivial quadruples and $`e(V)=0`$ for trivial ones. Let $`𝒬`$ be the set of all ordered sextuples $`(n,m)=(n_1,n_2,n_3;m_1,m_2,m_3)`$ with $`\sum n_i=\sum m_i`$. For $`(n,m)\in𝒬`$ let
```math
l=n_1+n_2-m_1=m_2+m_3-n_3,\quad V_1=(n_1,n_2;m_1,l),\quad V_2=(l,n_3;m_2,m_3),\quad g_i=g(V_i),\quad\Omega_i=\Omega(V_i),
```
and $`g=g(n,m)`$, $`\Omega=\Omega(n,m)`$. Then
```math
g=g_1+g_2,\qquad\Omega=\Omega_1+\Omega_2,\qquad\Delta:=e(V_2)-e(V_1).\qquad(29.1)
```
In this section the sums are over all of $`ℤ^d`$. There is no truncation, so no term of the sum over $`(c,k)`$ is missing. As in (27.4)
```math
\{E_4,H_4\}=-i\lambda^2\sum_{(n,m)\in𝒬}\Delta\,𝐯,\qquad𝐯=v_{n_1}v_{n_2}v_{n_3}\bar v_{m_1}\bar v_{m_2}\bar v_{m_3}.\qquad(29.2)
```
We shall use the map $`\iota(n_1,n_2,n_3;m_1,m_2,m_3)=(m_2,m_3,m_1;n_3,n_1,n_2)`$ of $`𝒬`$ onto itself. It does not change $`l`$; it replaces $`V_1,V_2`$ by $`V_2,V_1`$ with the roles of the $`n`$ and the $`m`$ exchanged. So $`e(V_1)`$ and $`e(V_2)`$ are exchanged, and $`\Delta\circ\iota=-\Delta`$, $`\Omega\circ\iota=-\Omega`$, $`𝐯\circ\iota=\bar{𝐯}`$.

**Lemma 29.2.** *The resonant part of $`\{E_4,H_4\}`$ is zero: for each $`(n,m)\in𝒬`$ with $`\Omega=0`$ the sum of $`\Delta`$ over all sextuples which arise from $`(n,m)`$ by permutations of the $`n_i`$ and of the $`m_i`$ is zero.*

*Proof.* By (DC) $`(n,m)`$ satisfies (27.1). First let no $`n_i`$ be equal to an $`m_k`$. Then for all permutations $`V_1,V_2`$ are non-trivial, and $`\Omega_2=-\Omega_1\ne0`$, so by (27.3)
```math
\Delta=\frac{g_2}{\Omega_2}-\frac{g_1}{\Omega_1}=-\frac g{\Omega_1}=\frac g{2\,\langle𝖦(n_1-m_1),n_2-m_1\rangle}.
```
$`g`$ does not depend on the order of the indices. So the sum over all permutations is a multiple of $`g\sum_{c,k}1/D_{c,k}`$ with $`b(\xi,\xi')=\langle𝖦\xi,\xi'\rangle`$, which is $`0`$ by Lemma 27.1.

If an $`n_i`$ is equal to an $`m_k`$, the other four indices form a trivial quadruple. So the triples $`(n_1,n_2,n_3)`$ and $`(m_1,m_2,m_3)`$ are equal up to the order. Then $`\iota`$ maps the set of all the sextuples in question onto itself, and $`\Delta\circ\iota=-\Delta`$. $`\square`$

*Remark.* So the cancellation of Section 27 is used twice: once for the normal form of the low modes, and once here for the norm, with the arbitrary weights $`w_n`$.

Let
```math
E_6=-\lambda^2\sum_{(n,m)\in𝒬,\ \Omega\ne0}\frac\Delta\Omega\,𝐯 .
```
$`E_6`$ is real, because $`\Delta/\Omega`$ is invariant under $`\iota`$. Since $`\{𝐯,\Lambda\}=-i\Omega𝐯`$, Lemma 29.2 and (29.2) give
```math
\{E_6,\Lambda\}=-\{E_4,H_4\}.\qquad(29.3)
```
The coefficients can be written in the following form. If $`V_1`$ and $`V_2`$ are non-trivial, we insert $`g_2=g-g_1`$ or $`g_1=g-g_2`$ into $`\Delta`$ and get
```math
\frac\Delta\Omega=\frac g{\Omega\,\Omega_2}-\frac{g_1}{\Omega_1\Omega_2}=-\frac g{\Omega\,\Omega_1}+\frac{g_2}{\Omega_1\Omega_2}\qquad(\Omega\ne0).\qquad(29.4)
```
If exactly one of the two quadruples is trivial, then $`\Delta/\Omega=\pm g/\Omega^2`$; if both are trivial, then $`\Omega=0`$.

**Lemma 29.3.** *Let $`2s\ge4\tau+1`$. Let $`(n,m)\in𝒬`$ with $`\Omega\ne0`$ and $`\Delta\ne0`$. Order the six indices, $`|p_1|\ge\dots\ge|p_6|`$, and put $`x=|p_1|`$, $`y=\max(1,|p_3|)`$. Then $`x\ge\frac13x_\Theta`$, $`|p_2|\ge\frac x5`$ and*
```math
\Big|\frac\Delta\Omega\Big|\le C_s\,x^{2s-\rho}\,y^{\sigma_2},\qquad\sigma_2=\frac{8\tau+2}\rho .\qquad(29.5)
```

*Proof.* Since $`\Delta\ne0`$, one of the weights of the seven indices $`n_i,m_i,l`$ is not zero, so one of these indices has modulus $`\ge x_\Theta`$, and $`|l|\le3x`$. In particular $`x>0`$, so $`x\ge1`$, and therefore $`y\le x`$. The bound for $`|p_2|`$ is clear. We always have
```math
|g|,|g_1|,|g_2|\le C_sx^{2s},\qquad|\Omega|\ge c\,x^{-2\tau},\qquad|\Omega_i|\ge c\,x^{-2\tau}\ \text{ if }V_i\text{ is non-trivial},\qquad(29.6)
```
by (20.4), (DC) and (20.3). We shall use several times that for $`0\le e\le4\tau`$
```math
y^{2s}x^{e}\le x^{2s-1}y^{4\tau+1},\qquad(29.7)
```
because $`1\le y\le x`$ and $`2s\ge4\tau+1`$: the left side is $`\le y^{2s}x^{4\tau}=y^{4\tau+1}y^{2s-4\tau-1}x^{4\tau}`$.

*Case A: $`x^\rho<C_{10}y^2`$.* By (29.4) (or $`\Delta/\Omega=\pm g/\Omega^2`$) and (29.6)
```math
|\Delta/\Omega|\le C_sx^{2s+4\tau}\le C_sx^{2s-\rho}x^{4\tau+1}\le C_sx^{2s-\rho}y^{(8\tau+2)/\rho}.
```

From now on $`x^\rho\ge C_{10}y^2`$. So $`|p_3|\le y\le x/100`$, and the two large indices $`p_1,p_2`$ are well defined. All other indices except possibly $`l`$ have modulus $`\le y`$.

*Case B: $`p_1`$ and $`p_2`$ belong to the same quadruple.* Because of $`\iota`$ we may assume that they are in $`V_1`$. Then $`n_3,m_2,m_3`$ have modulus $`\le y`$, so $`|l|\le3y`$ and $`|g_2|\le C_sy^{2s}`$, and $`|\Omega_2|\ge c\,y^{-2\tau}`$ if $`V_2`$ is non-trivial. Lemma 29.1 can be applied to $`V_1`$ and to $`(n,m)`$, with $`P=p_1`$, $`P'=p_2`$, which have the same signs in both.

*B1: opposite signs and $`[p_1]=[p_2]`$.* Then $`|g|,|g_1|,|g_2|\le C_sy^{2s}`$, and by (29.4), or by $`\Delta/\Omega=\pm g/\Omega^2`$ if one of the quadruples is trivial, and by (29.6), (29.7) $`|\Delta/\Omega|\le C_sy^{2s}x^{4\tau}\le C_sx^{2s-1}y^{4\tau+1}`$.

*B2: otherwise.* Then $`|\Omega|\ge\frac12x^\rho`$ and $`|\Omega_1|\ge\frac12x^\rho`$. If $`V_2`$ is non-trivial, the first formula in (29.4) gives $`|\Delta/\Omega|\le C_sx^{2s-\rho}y^{2\tau}`$. If $`V_2`$ is trivial, $`|\Delta/\Omega|=|g|/\Omega^2\le C_sx^{2s-2\rho}`$.

*Case C: one of the two indices $`p_1,p_2`$ is in $`V_1`$ and the other one in $`V_2`$.* Let $`P`$ be the one in $`V_1`$ and $`P'`$ the one in $`V_2`$. The other indices of $`V_1`$ and $`V_2`$, except $`l`$, have modulus $`\le y`$, so $`|l|\ge\frac x5-2y\ge\frac x7`$. Therefore Lemma 29.1 can be applied to $`V_1`$ with the large indices $`P,l`$, to $`V_2`$ with $`l,P'`$, and to $`(n,m)`$ with $`P,P'`$. Note that $`l`$ has the sign $`-`$ in $`V_1`$ and the sign $`+`$ in $`V_2`$.

*C1: $`P,P'`$ have equal signs in $`(n,m)`$ or $`[P]\ne[P']`$.* Then $`|\Omega|\ge\frac12x^\rho`$. For $`i=1,2`$ either $`V_i`$ is trivial and $`e(V_i)=0`$, or $`|\Omega_i|\ge\frac12x^\rho`$ and $`|e(V_i)|\le C_sx^{2s}`$, or $`|g_i|\le C_sy^{2s}`$ and $`|e(V_i)|\le C_sy^{2s}x^{2\tau}\le C_sx^{2s-1}y^{4\tau+1}`$. So $`|\Delta|\le C_sx^{2s}y^{4\tau+1}`$ and $`|\Delta/\Omega|\le C_sx^{2s-\rho}y^{4\tau+1}`$.

*C2: $`P,P'`$ have opposite signs in $`(n,m)`$ and $`[P]=[P']`$.* Then $`|g|\le C_sy^{2s}`$. The index $`l`$ has in $`V_1`$ the opposite sign of $`P`$ if and only if $`P`$ has the sign $`+`$, and in $`V_2`$ the opposite sign of $`P'`$ if and only if $`P'`$ has the sign $`-`$. Since $`P,P'`$ have opposite signs, these two conditions are equivalent. Also $`[l]=[P]`$ if and only if $`[l]=[P']`$. So the same alternative of Lemma 29.1 holds for $`V_1`$ and for $`V_2`$.

*C2a: (D1) for $`V_1`$ and $`V_2`$.* Then $`|\Omega_1|,|\Omega_2|\ge\frac12x^\rho`$; in particular both quadruples are non-trivial, and (29.4), (29.6), (29.7) give
```math
|\Delta/\Omega|\le C_s\big(y^{2s}x^{2\tau}x^{-\rho}+x^{2s}x^{-2\rho}\big)\le C_sx^{2s-\rho}y^{4\tau+1}.
```

*C2b: (D2) for $`V_1`$ and $`V_2`$.* Then $`|g|,|g_1|,|g_2|\le C_sy^{2s}`$, and as in B1 $`|\Delta/\Omega|\le C_sx^{2s-1}y^{4\tau+1}`$, also if one of the quadruples is trivial.

In the cases B and C we use $`4\tau+1\le\sigma_2`$, $`2\tau\le\sigma_2`$, $`\rho\le1`$ and $`y\ge1`$. $`\square`$

*Remark.* The formula (29.4) is essential in the case C2a. The two terms of $`\Delta`$ are of the size $`x^{2s-\rho}`$, and $`1/\Omega`$ can be as large as $`x^{2\tau}`$; but $`\Omega`$ is small only if the two terms nearly cancel.

### 29.3 Almost conservation of the high part of the norm

Let $`F_8=\sum f_{n,m}𝐯`$, with $`f_{n,m}`$ symmetric in the $`n_i`$ and in the $`m_i`$. For octic monomials we use the same notation: $`|p_1|\ge\dots\ge|p_8|`$, $`x=|p_1|`$, $`y=\max(1,|p_3|)`$. If $`g\ne0`$, then $`x\ge x_\Theta`$ and $`|p_2|\ge x/7`$. Let $`𝒩_8`$ be the set of the octic $`(n,m)`$ with $`g\ne0`$ and $`|\Omega|\ge\frac12x^\rho`$, and
```math
E_8=\sum_{(n,m)\in𝒩_8}f_{n,m}\frac g\Omega𝐯,\qquad\{W,F_8\}+\{E_8,\Lambda\}=i\sum_{(n,m)\notin𝒩_8}f_{n,m}\,g\,𝐯.\qquad(29.8)
```
$`E_8`$ is real, and its coefficients are at most $`C_sx^{2s-\rho}`$. In the last sum we have
```math
|g|\le C_sx^{2s-\rho}y^{\sigma_2}.\qquad(29.9)
```
Indeed, if $`x^\rho<C_{10}y^2`$, then $`|g|\le C_sx^{2s}\le C_sx^{2s-\rho}y^2`$. If $`x^\rho\ge C_{10}y^2`$ and $`g\ne0`$, Lemma 29.1 with $`P=p_1`$, $`P'=p_2`$ gives $`|g|\le C_sy^{2s}\le C_sx^{2s-1}y`$.

**Lemma 29.4.** *Let $`s>\sigma_2+\frac d2`$ and $`K\ge1`$. (Then also $`2s\ge4\tau+1`$, because $`\sigma_2\ge8(8\tau+2)`$.) There are $`C=C(s,K)`$ and $`\varepsilon_0(s,K)>0`$, independent of $`\Theta\ge\Theta_1`$, with the following property. Let $`0<\varepsilon\le\varepsilon_0(s,K)`$ and let $`v`$ be a solution on an interval $`[t_0,t_1]`$ with values in $`H^{s'}`$ for all $`s'`$ and with $`\|v(t)\|_s\le K`$. Then*
```math
|W(v(t))-W(v(t_0))|\le C\big(\eta+\eta^3(t-t_0)\,x_\Theta^{-\rho}+\eta^4(t-t_0)\big)\qquad(t_0\le t\le t_1).\qquad(29.10)
```

*Proof.* The estimate (20.9) holds, with the same proof, for $`j\in\{2,3,4\}`$, with $`\sigma_2`$ instead of $`\sigma`$ and with the sum over $`x\ge\frac13x_\Theta`$, because $`|p_2|\ge x/7`$ in all cases and $`s-\sigma_2>\frac d2`$. By (20.5), Lemma 29.3 and the definition of $`𝒩_8`$ the coefficients of $`E_4,E_6,E_8`$ are at most $`C_sx^{2s-\rho}y^{\sigma_2}`$, and they vanish for $`x<\frac13x_\Theta`$. So $`|E_4|+|E_6|+|E_8|\le C(s,K)x_\Theta^{-\rho}`$ for $`\|v\|_s\le K`$. By (29.9) the last sum in (29.8) has the same bound. As in the proof of Lemma 20.4 we get for $`𝒢=H_4`$ (with $`i=2`$) and $`𝒢=F_{2i}`$, $`i\ge4`$,
```math
|\{E_4,𝒢\}|+|\{E_6,𝒢\}|+|\{E_8,𝒢\}|\le C(s,K)(C_sK^2)^ix_\Theta^{-\rho},\qquad|\{W,F_{2i}\}|\le(C_sK^2)^i\quad(i\ge5).
```
Now we differentiate $`W+\eta E_4+\eta^2E_6+\eta^3E_8`$ along the solution. By $`\{W,H_4\}+\{E_4,\Lambda\}=0`$ and (29.3) the terms of the orders $`\eta`$ and $`\eta^2`$ vanish. There remain
```math
\eta^3\Big(i\sum_{(n,m)\notin𝒩_8}f_{n,m}g𝐯+\{E_6,H_4\}\Big)+\eta^4\{E_8,H_4\}+\sum_{i\ge5}\eta^{i-1}\{W,F_{2i}\}+\sum_{i\ge4}\big(\eta^i\{E_4,F_{2i}\}+\eta^{i+1}\{E_6,F_{2i}\}+\eta^{i+2}\{E_8,F_{2i}\}\big).
```
The first term is $`O(\eta^3x_\Theta^{-\rho})`$, and for small $`\eta`$ the sum of the others is $`O(\eta^4)`$. $`\square`$

*Remark.* For $`\Theta=\Theta_1`$ this gives $`\|v(t)\|_s\le C`$ for all data with $`\|v(0)\|_s\le K_0`$ and $`|t|\le c\,\eta^{-3}`$, because the low modes are controlled by the mass; first for trigonometric polynomials $`v(0)`$, and then for all data in $`H^s`$ by the approximation at the end of the proof of (b) in 20.6. So for all $`s`$ which satisfy the hypotheses of the lemma, small data in $`H^s`$ remain of size $`O(\varepsilon)`$ in $`H^s`$ for $`|t|\le c\,\varepsilon^{-6}`$.

## 30. Proof of Theorem 11

The proof has the structure of the proof of Theorem 8 in 20.5–20.7. The confinement argument is now applied to the terms $`h_2`$ of order eight. Only in (b) there is a new step: modes of intermediate size are treated in the normal form variables (Step 2 in 30.4).

### 30.1 Confinement

For $`L\ge1`$ let $`B_L=\{n\inℤ^d:|n|\le L\}`$; $`\#B_L\le(3L)^d`$. In this section $`A=8\sqrt5`$.

**Lemma 30.1.** *Let $`J\inℝ^{B_N}`$, $`1\le L\le N`$, $`r_0>0`$. There are $`J^*\inℝ^{B_N}`$ and $`r\in[r_0,A^{\#B_L}r_0]`$ such that $`|J^*|\le|J|`$, $`|J-J^*|\le r`$, and for every $`\kappa\inℛ`$ with support in $`B_L`$ either $`\kappa\cdot J^*=0`$ or $`|\kappa\cdot J^*|>16r`$.*

*Proof.* This is the proof of Lemma 8.2, for integer vectors $`\kappa`$ with $`|\kappa|\le|\kappa|_1\le8`$ and with the number $`16r`$ instead of $`12r`$. If $`J^{(i)}\perp S_i`$ and $`0<|\kappa\cdot J^{(i)}|\le16r^{(i)}`$, let $`\kappa''`$ be the component of $`\kappa`$ orthogonal to $`S_i`$, $`d_{i+1}=|\kappa''|\le8`$, $`S_{i+1}=S_i\oplusℝ\kappa''`$, and let $`J^{(i+1)}`$ be the projection of $`J^{(i)}`$ to the orthogonal complement of $`\kappa''`$. Then $`|J^{(i+1)}-J^{(i)}|\le16r^{(i)}/d_{i+1}`$, and $`(r^{(i+1)})^2=(r^{(i)})^2(1+256/d_{i+1}^2)\le320\,(r^{(i)})^2/d_{i+1}^2=A^2(r^{(i)})^2/d_{i+1}^2`$ is admissible. The product $`d_1\cdots d_i`$ is at least $`1`$, as the square root of the Gram determinant of $`i`$ linearly independent integer vectors. There are at most $`\#B_L`$ steps. $`\square`$

**Proposition 30.2.** *Let $`s\ge s_0`$, $`K\ge1`$. There are $`C`$ and $`\varepsilon_0>0`$, depending on $`s`$ and $`K`$, such that the following holds for $`0<\varepsilon\le\varepsilon_0`$. Let $`v`$ be a solution with $`\|v(t)\|_s\le K`$ for $`0\le t\le t_1`$, and $`z(t)`$ as in 28.3. If $`1\le L\le N`$ and $`A^{\#B_L}\eta^{1/4}\le1`$, then for* $`0\le t\le t_1`$
```math
|J(z(t))-J(z(0))|\le C\int_0^t\big(\eta^3\theta_L(z(t'))+\eta^{3.4}\big)dt'+3A^{\#B_L}\eta^{1/4}.\qquad(30.1)
```

*Proof.* Let $`r_0=\eta^{1/4}`$, $`t_0\in[0,t_1]`$, and let $`J^*,r`$ be given by Lemma 30.1 for $`J=J(z(t_0))`$; so $`r_0\le r\le1`$. Put
```math
𝒰=\{z\in𝔼_N:|z|<2R,\ |J(z)-J^*|<\tfrac32r\},\qquad𝒩^*=\{\kappa\inℛ:|\kappa\cdot J^*|>16r\}.
```
For $`\kappa\in𝒩^*`$, $`z\in𝒰`$ we have $`|\kappa\cdot(J(z)-J^*)|\le12r<\frac34|\kappa\cdot J^*|`$, so $`|\kappa\cdot J(z)|\ge4r`$ and $`\rho_\kappa(z)=\frac{\kappa\cdot J^*}{\kappa\cdot J(z)}\in[\frac47,4]`$. Let
```math
Q=J^*\cdot J(z),\qquad Q_1=-\frac1\lambda\sum_{\kappa\in𝒩^*}\rho_\kappa h_2^\kappa .
```
The function $`h_2^\kappa`$ is a monomial with the harmonic $`\kappa`$ multiplied by a function of the actions. So as in (8.5) $`\{h_2^\kappa,h_0\}=-i\lambda(\kappa\cdot J)h_2^\kappa`$ and $`\{Q,h_2^\kappa\}=-i(\kappa\cdot J^*)h_2^\kappa`$, and therefore
```math
\{Q,h_2\}+\{Q_1,h_0\}=-i\sum_{\kappa\inℛ\setminus𝒩^*}(\kappa\cdot J^*)h_2^\kappa .\qquad(30.2)
```
On the right side the harmonics with support in $`B_L`$ do not contribute. For the others $`|\kappa\cdot J^*|\le16r`$ and $`|q_1|>L`$. So the modulus of the right side is at most $`16\,r\,\theta_L(z)`$. By $`|h_2|\le𝐁^3`$ and $`|\partial_{\bar z_l}\rho_\kappa|\le C|\kappa_lz_l|/r`$ we have $`|Q_1|\le C𝐁^3`$ and $`|X_{Q_1}|\le C𝐁^3/r`$; also $`|X_Q|\le C`$. The functions $`Q`$, $`h_0`$ and $`h_1^0`$ depend only on the actions, so $`\{Q,h_0\}=\{Q,h_1^0\}=0`$, and $`Q,Q_1`$ commute with $`\Lambda_N`$. Hence by (28.4), as long as $`z\in𝒰`$,
```math
\frac d{dt}(Q+\eta^2Q_1)=\eta^3\big(\{Q,h_2\}+\{Q_1,h_0\}\big)+\eta^4\big(\{Q,h_3\}+\{Q_1,h_1^0\}\big)+O\Big(\frac{\eta^5𝐁^8}r\Big)+O\Big(\frac{\varepsilon^{20}𝐁^3}r\Big),
```
```math
\Big|\frac d{dt}(Q+\eta^2Q_1)\Big|\le16\,r\,\eta^3\theta_L(z)+\frac{\eta^{3.9}}r .
```
This is the point where it is used that $`h_1^0`$ is a function of the actions. With (28.5), $`|\eta^2Q_1|\le\eta^{0.9}`$ and $`|J-J^*|^2=|J|^2-2Q+|J^*|^2`$ we obtain, as long as $`z(t')\in𝒰`$ for $`t_0\le t'\le t`$,
```math
|J(z(t))-J^*|^2\le r^2+C_5\eta^{0.9}+C_5\frac{\eta^{3.9}(t-t_0)}r+32\,r\,\eta^3\int_{t_0}^t\theta_L(z(t'))dt'.\qquad(30.3)
```
Let $`\varpi(t)=32\eta^3\theta_L(z(t))+C_5\eta^{3.4}`$. Since $`\eta^{3.9}/r\le r\,\eta^{3.9}r_0^{-2}=r\,\eta^{3.4}`$ and $`C_5\eta^{0.9}\le\frac14r_0^2`$ for small $`\varepsilon`$, the right side is at most $`\frac54r^2+r\int_{t_0}^t\varpi`$. As long as $`\int_{t_0}^t\varpi\le\frac r2`$, we have $`|J(z(t))-J^*|^2\le\frac74r^2<\frac94r^2`$. So by continuity the solution stays in $`𝒰`$, and $`|J(z(t))-J(z(t_0))|\le\frac52r`$. We start with $`t_0=0`$, and we start the next step at the time $`t`$ with $`\int_{t_0}^t\varpi=\frac r2`$. Each completed step contributes at most $`\frac52r=5\int\varpi`$ (integral over this step), and the last one at most $`\frac52A^{\#B_L}r_0`$. There are finitely many steps, because $`\varpi`$ is bounded and $`r\ge r_0`$. This gives (30.1). $`\square`$

### 30.2 The general step

It suffices to consider $`t\ge0`$. We first treat data whose coefficients $`u_n(0)`$ decrease faster than every power of $`|n|`$; then $`v(t)`$ is in $`H^{s'}`$ for all $`s'`$ as long as it exists in $`H^s`$ (see 20.6). Let
```math
L=\Big\lfloor c_5\big(\log\tfrac1\eta\big)^{1/d}\Big\rfloor,\qquad X=\sqrt L/24,\qquad(3c_5)^d\log A=\tfrac18 .
```
Then $`A^{\#B_L}\le\eta^{-1/8}`$, and $`L\to\infty`$ for $`\varepsilon\to0`$. Let $`D(t)=\sup_{0\le t'\le t}|J(z(t'))-J(z(0))|`$ as in 28.4.

**General step.** *Let $`s\ge s_0`$, $`K\ge1`$, and let $`0<P\le1`$ and $`S_0\ge0`$ be numbers with*
```math
𝒯_{L/7}(z(0))\le P,\qquad𝒮_X(z(0))\le S_0,\qquad P\ge\eta^{1/100}.\qquad(30.4)
```
*There are $`C_6=C_6(s,K)`$ and $`\varepsilon_0=\varepsilon_0(s,K)>0`$, both independent of $`P`$ and $`S_0`$, such that for $`0<\varepsilon\le\varepsilon_0`$ the following holds: if $`\|v(t)\|_s\le K`$ on $`[0,t_1]`$ and $`t_1\le\eta^{-3.1}`$ and*
```math
C_6\,\eta^3t_1\,L^{d/2}\big(S_0+L^{8\tau+d}P^{1/4}\big)\le\tfrac14,\qquad(30.5)
```
*then $`D(t_1)\le\frac12L^{-2-d/2}P`$, and $`𝒯_{L/7}(z(t))\le CP`$ on $`[0,t_1]`$ with $`C`$ depending on $`d,𝖦`$ only.*

*Proof.* Let $`t_2\le t_1`$ be such that $`D(t_2)\le L^{-2-d/2}P`$. By (28.8) $`𝒯_{L/7}(z(t))\le CP`$ for $`t\le t_2`$, because $`\eta^{4.9}t\le\eta^{1.8}\le P`$. By (28.9) $`𝒮_X(z(t))\le S_0+CL^{8\tau+d}P^{1/4}`$, and by (28.7) $`\theta_L(z(t))\le CL^{-2}P(S_0+L^{8\tau+d}P^{1/4})`$. Proposition 30.2 gives
```math
D(t_2)\le C\eta^3t_2L^{-2}P\big(S_0+L^{8\tau+d}P^{1/4}\big)+C\eta^{3.4}t_2+3\eta^{1/8}.
```
By (30.5), with $`C_6`$ equal to this constant $`C`$, the first term is at most $`\frac14L^{-2-d/2}P`$. The other two are at most $`C\eta^{1/8}`$, which is smaller than $`\frac14L^{-2-d/2}P`$ for small $`\varepsilon`$, since $`P\ge\eta^{1/100}`$. So $`D(t_2)\le\frac12L^{-2-d/2}P`$. $`D`$ is continuous and $`D(0)=0`$, and the claim follows. $`\square`$

### 30.3 Proof of (a)

Let $`|v_n(0)|\le K_0e^{-a|n|^\beta}`$, $`0<\beta\le d`$, and let $`s\ge s_0`$. It is enough to prove (26.3) for these $`s`$. Let $`K=K(s)\ge1`$ be such that $`\|v(0)\|_s\le\frac12K`$. By (28.3) at $`t=0`$ and $`s>8\tau+\frac d2`$
```math
𝒯_{L/7}(z(0))\le Ce^{-a(L/7)^\beta}+C\eta^{0.9},\qquad𝒮_X(z(0))\le Ce^{-\frac a2X^\beta}+C\eta^{0.9}.
```
We put
```math
P=e^{-a_1L^\beta},\qquad S_0=e^{-2a_2L^{\beta/2}},\qquad\Theta=P^{-1/(2s)}.
```
Here $`a_1>0`$ is so small that $`a_1<a7^{-\beta}`$ and $`a_1c_5^d\le\frac1{100}`$; since $`L^\beta\le L^d\le c_5^d\log\frac1\eta`$, we have $`P\ge\eta^{1/100}`$. And $`a_2>0`$ is so small that $`2a_2<\frac a2\,24^{-\beta}`$ and $`2a_2c_5^{d/2}\le\frac12`$; then $`S_0\ge\eta^{1/2}`$ for small $`\varepsilon`$. So (30.4) holds for small $`\varepsilon`$; $`a_1,a_2`$ do not depend on $`s`$. Let $`T=\eta^{-3}e^{a_2L^{\beta/2}}`$, which is $`\le\eta^{-3.1}`$ for small $`\varepsilon`$, and let $`T_*\le T`$ be the largest number such that the solution exists and $`\|v(t)\|_s\le K`$ for $`0\le t<T_*`$. For $`t_1<T_*`$ the left side of (30.5) is at most
```math
C_6L^{d/2}\big(e^{-a_2L^{\beta/2}}+L^{8\tau+d}e^{a_2L^{\beta/2}-a_1L^\beta/4}\big),
```
which is smaller than $`\frac14`$ for small $`\varepsilon`$. So by the general step $`D\le L^{-2-d/2}P`$ and $`𝒯_{L/7}(z)\le CP`$ on $`[0,T_*)`$. We estimate $`\Delta_n=\big||v_n(t)|^2-|v_n(0)|^2\big|`$.

* *$`|n|<L/7`$:* by (28.3) $`\sum_{|n|<L/7}\langle n\rangle^{2s}\Delta_n\le C\eta^{0.9}+CL^{2s+d/2}D\le C\eta^{0.9}+CL^{2s}P`$.
* *$`|n|\ge L/7`$, $`\omega_n\le2\Theta`$:* here $`\langle n\rangle^{2s}\le C_s\Theta^{s-1}|n|^2`$, and $`|n|\le N`$, because $`\Theta\le\eta^{-1/(200s)}`$. So $`\sum\langle n\rangle^{2s}\Delta_n\le C\Theta^{s-1}\sup_t\big(𝒯_{L/7}(z(t))+\eta^{0.9}\big)\le C\Theta^{s-1}P\le CP^{1/2}`$.
* *$`\omega_n>2\Theta`$:* by (20.4) $`\sum\langle n\rangle^{2s}\Delta_n\le C_s\big(W(v(t))+W(v(0))\big)`$. By (26.2) $`W(v(0))\le C_s\exp(-c\,\Theta^{\beta/2})\le CP`$, and by Lemma 29.4
```math
W(v(t))\le W(v(0))+C\big(\eta+e^{a_2L^{\beta/2}}x_\Theta^{-\rho}+\eta^{0.9}\big),\qquad x_\Theta^{-\rho}\le C\,\Theta^{-\rho/2}=C\exp\big(-\tfrac{\rho a_1}{4s}L^\beta\big).
```

Altogether, for $`t<T_*`$ and small $`\varepsilon`$,
```math
\sum_n\langle n\rangle^{2s}\big||v_n(t)|^2-|v_n(0)|^2\big|\le C_s\exp(-c'_sL^\beta),\qquad c_s'=\frac{\rho\,a_1}{8s}.\qquad(30.6)
```
For small $`\varepsilon`$ the right side is at most $`\frac14`$, so $`\|v(t)\|_s^2\le\frac14K^2+\frac14<K^2`$. By local existence and continuity $`T_*=T`$. Since $`L\ge\frac12c_5(\log\frac1\eta)^{1/d}`$ and $`\eta=\varepsilon^2`$, we have $`T\ge\varepsilon^{-6}\exp(c(\log\frac1\varepsilon)^{\beta/(2d)})`$ with a constant $`c`$ which does not depend on $`s`$, and (30.6) is (26.3). $`\square`$

### 30.4 Proof of (b)

Let $`s\ge s_0`$ and $`\|v(0)\|_s\le K_0`$. First let $`v(0)`$ be a trigonometric polynomial. In this proof $`C'`$ denotes constants which depend on $`s`$ and $`K_0`$, but not on the number $`K\ge1`$, which is chosen below; $`C`$ may depend on $`K`$. Let
```math
M=\frac s4,\qquad\Theta=L^2,\qquad\Theta_h=N^{1/50},\qquad T=c_7\,\eta^{-3}L^M\quad(0< c_7\le1).
```
For small $`\varepsilon`$ we have $`\Theta_1\le\Theta\le\Theta_h`$ and $`T\le\eta^{-3.1}`$, because $`L^M`$ is at most a power of $`\log\frac1\eta`$; and $`\Theta_h^s=\varepsilon^{-2/5}=\eta^{-1/5}`$. Let $`T_*\le T`$ be the largest number such that the solution exists and $`\|v(t)\|_s\le K`$ for $`0\le t<T_*`$.

We estimate the norm separately for three groups of modes. For $`\omega_n\le2\Theta`$ we use the general step. For $`2\Theta<\omega_n\le2\Theta_h`$ we work with the variables $`z`$, for which only the exact resonances matter. For $`\omega_n>2\Theta_h`$ we use Lemma 29.4.

*Step 1: the modes with $`|n|<L/7`$ or $`\omega_n\le2\Theta`$.* We have
```math
𝒯_{L/7}(z(0))\le C'L^{-2(s-1)}+C\eta^{0.9},\qquad𝒮_X(z(0))\le C'X^{-(s-8\tau-d/2)}+C\eta^{0.9}.
```
So (30.4) holds for small $`\varepsilon`$ with $`P=C'L^{-2(s-1)}`$ and $`S_0=C'L^{-(s-8\tau-d/2)/2}`$. For $`t_1<T_*`$ the left side of (30.5) is at most
```math
C\,L^{M+d/2}\big(L^{-(s-8\tau-d/2)/2}+L^{8\tau+d-(s-1)/2}\big)=C\big(L^{-\frac s4+4\tau+\frac{3d}4}+L^{-\frac s4+8\tau+\frac{3d}2+\frac12}\big),
```
which tends to $`0`$ for $`\varepsilon\to0`$, because $`s\ge s_0`$ is large. So $`D\le L^{-2-d/2}P`$ and $`𝒯_{L/7}(z(t))\le C'P`$ on $`[0,T_*)`$. As in the proof of (a):

* $`\sum_{|n|<L/7}\langle n\rangle^{2s}|v_n(t)|^2\le\|v(0)\|_s^2+C\eta^{0.9}+C'L^{2s+d/2}D\le C'+C\eta^{0.9}`$, since $`L^{2s-2}P=C'`$;
* $`\sum_{|n|\ge L/7,\ \omega_n\le2\Theta}\langle n\rangle^{2s}|v_n(t)|^2\le C'\Theta^{s-1}\big(P+C\eta^{0.9}\big)\le C'+C\eta^{0.8}`$.

*Step 2: the modes with $`2\Theta<\omega_n\le2\Theta_h`$.* For small $`\varepsilon`$ they satisfy $`|n|\le N`$. Let
```math
w^b_n=\min\big(\max(\omega_n,\Theta),2\Theta_h\big)^s-\Theta^s,\qquad W_b(z)=\sum_{|n|\le N}w^b_n|z_n|^2 .
```
So $`0\le w^b_n\le\min(\omega_n,2\Theta_h)^s`$, $`w^b_n=0`$ for $`\omega_n\le\Theta`$, and $`w^b_n\ge\frac12\omega_n^s`$ for $`2\Theta\le\omega_n\le2\Theta_h`$. The function $`W_b`$ depends only on the actions, so it commutes with $`\Lambda_N`$, $`h_0`$ and $`h_1^0`$. Since $`|X_{W_b}(z)|\le(2\Theta_h)^s|z|`$, (28.4) gives for $`t<T_*`$
```math
\Big|\frac d{dt}W_b(z(t))\Big|\le\eta^3\,|\{W_b,h_2\}(z(t))|+C\,\Theta_h^s\big(\eta^4𝐁^5+\varepsilon^{20}\big)\le\eta^3\,|\{W_b,h_2\}(z(t))|+\eta^{3.7}.\qquad(30.7)
```
As in the proof of Proposition 30.2, $`\{W_b,h_2\}=-i\sum_{\kappa\inℛ}(\kappa\cdot w^b)\,h_2^\kappa`$. Let $`\kappa\cdot w^b\ne0`$, let $`q_1,q_2,\dots`$ be the ordered indices of $`\kappa`$, and $`x=|q_1|`$. One of the numbers $`w^b_{q_i}`$ is not $`0`$, so $`x\ge X_\Theta:=(\Theta/g_+)^{1/2}=g_+^{-1/2}L`$; and $`|\kappa\cdot w^b|\le8g_+^s\,x^{2s}`$. By Lemma 28.2 $`x\le7|q_2|`$ and $`x\le576|q_3|^2`$. Hence
```math
x^{2s}\le X_\Theta^{-M}\,x^s\,x^s\,x^M\le C\,L^{-M}\,|q_1|^s\,|q_2|^s\,|q_3|^{2M},
```
and with the estimate of $`h_2^\kappa`$ in Lemma 28.2
```math
\big|(\kappa\cdot w^b)\,h_2^\kappa(z)\big|\le C\,L^{-M}\;|q_1|^s|z_{q_1}|\;|q_2|^s|z_{q_2}|\;|q_3|^{2M+8\tau}|z_{q_3}|\prod_{i\ge4}|z_{q_i}| .
```
We sum over $`\kappa`$ as for (28.7). If $`q_3,q_4,\dots`$ and all signs are given, then $`q_2`$ is an injective function of $`q_1`$, so by the Cauchy–Schwarz inequality the sum over $`(q_1,q_2)`$ is at most $`\|z\|_s^2`$. The sum over $`q_3`$ is at most $`C\|z\|_s`$, because $`s-2M-8\tau=\frac s2-8\tau>\frac d2`$. The other sums are at most $`|z|\le R`$. So
```math
|\{W_b,h_2\}(z(t))|\le C\,L^{-M}\qquad(0\le t< T_*).\qquad(30.8)
```
With (30.7), $`\eta^3T=c_7L^M`$ and $`T\le\eta^{-3.1}`$ we get $`W_b(z(t))\le W_b(z(0))+C(c_7+\eta^{0.6})`$. By (28.3) $`W_b(z(0))\le C'+C\eta^{0.9}`$, and, again by (28.3),
```math
\sum_{2\Theta<\omega_n\le2\Theta_h}\langle n\rangle^{2s}|v_n(t)|^2\le C_sW_b(z(t))+C\eta^{0.9}\le C'+C\big(c_7+\eta^{0.6}\big)\qquad(0\le t< T_*).
```

*Step 3: the modes with $`\omega_n>2\Theta_h`$.* We use Lemma 29.4 with $`\Theta_h`$ in the place of $`\Theta`$; let $`W_h`$ be the function $`W`$ which belongs to $`\Theta_h`$. Since $`x_{\Theta_h}^{-\rho}\le C\,\Theta_h^{-\rho/2}=C\,N^{-\rho/100}=C\,\varepsilon^{\rho/(5s)}`$, we have
```math
W_h(v(t))\le W_h(v(0))+C\big(\eta+c_7L^M\varepsilon^{\rho/(5s)}+\eta^{0.9}\big)\qquad(0\le t< T_*),
```
and the bracket tends to $`0`$ for $`\varepsilon\to0`$, because $`L^M`$ is at most a power of $`\log\frac1\varepsilon`$. By (20.4) $`\sum_{\omega_n>2\Theta_h}\langle n\rangle^{2s}|v_n(t)|^2\le C_sW_h(v(t))\le C'+C\,o(1)`$.

*Step 4: conclusion.* So $`\|v(t)\|_s^2\le C_8'+C_9(s,K)\big(c_7+o(1)\big)`$ for $`t<T_*`$, where $`C_8'`$ does not depend on $`K`$. We may assume that $`C_8'\ge K_0^2`$. We choose $`K`$ with $`K^2=2C'_8+2`$ (so $`\|v(0)\|_s<K`$ and $`T_*>0`$), then $`c_7`$ with $`C_9c_7\le\frac12`$, and then $`\varepsilon_0`$ such that $`C_9\,o(1)\le\frac12`$. It follows that $`\|v(t)\|_s^2\le C_8'+1<K^2`$ and $`T_*=T`$. Since $`L\ge\frac12c_5(\log\frac1\eta)^{1/d}`$, we have $`T\ge c\,\varepsilon^{-6}(\log\frac1\varepsilon)^{s/(4d)}`$. For the actions we get with (28.3) for $`t\le T`$
```math
\sum_n\langle n\rangle^2\big||v_n(t)|^2-|v_n(0)|^2\big|\le C\eta^{0.9}+CL^{2+d/2}D+C\sup_t𝒯_{L/7}(z(t))+2K^2N^{-2(s-1)}\le CL^{-2(s-1)}.
```
For arbitrary $`v(0)\in H^s`$ with $`\|v(0)\|_s\le K_0`$ we approximate as in 20.6: the solutions with the data $`\Pi_{N'}v(0)`$, $`N'\to\infty`$, exist on $`[0,T]`$, are bounded by $`K`$ in $`H^s`$ and converge in $`C([0,T];H^s)`$ to $`v`$. This proves (26.4). $`\square`$

*Remarks.* 1. The choice $`M=\frac s4`$ is only convenient. The proof needs $`s-2M-8\tau>\frac d2`$ and that the left side of (30.5) tends to $`0`$, i.e. $`M<\frac s2-8\tau-\frac{3d+1}2`$. So for $`s\ge s_0`$ every exponent $`\frac Md<\frac{s-16\tau-3d-1}{2d}`$ of the logarithm is possible.

2. In the proof of Theorem 8(b) in Part 4 the function $`W`$ was used for all modes with $`\omega_n>2\Theta`$, $`\Theta=L^2`$. Then the term $`x_\Theta^{-\rho}`$ in Lemma 20.4 (here Lemma 29.4) allows only the exponent $`\varrho=\rho/d`$. The clusters are needed only for the modes which are larger than a power of $`\frac1\varepsilon`$.

### 30.5 Proof of (c)

Let (26.2) hold with $`\beta>d`$, $`a>0`$, or with $`\beta=d`$, $`a>3^d\log A`$, $`A=8\sqrt5`$. It suffices to consider $`s\ge s_0`$ and $`t\ge0`$. Let $`L`$ and $`c_5`$ be as in 30.2, so $`A^{\#B_L}\le\eta^{-1/8}`$, $`r_0=\eta^{1/4}`$, and
```math
c_8=\frac{7^{-d}}{20},\qquad\delta_1=\frac{\rho\,c_8}{4(s-1)},\qquad\Theta=\eta^{-4\delta_1/\rho}=\eta^{-c_8/(s-1)},\qquad T=\eta^{-3-\delta_1}\le\eta^{-3.1}.
```
Let $`K\ge1`$ with $`\|v(0)\|_s\le\frac12K`$, and let $`T_*\le T`$ be the largest number such that the solution exists and $`\|v(t)\|_s\le K`$ for $`0\le t<T_*`$. Constants may depend on $`s`$.

*Step 1: the data.* We have for small $`\varepsilon`$
```math
\Big(\sum_{L<|n|\le N}J_n(z(0))^2\Big)^{1/2}\le r_0,\qquad𝒯_{L/7}(z(0))\le\eta^{2c_8}.\qquad(30.9)
```
For $`\beta>d`$ this is clear, since $`e^{-cL^\beta}`$ is smaller than every power of $`\eta`$ for every $`c>0`$, and the errors in (28.3) are $`O(\eta^{0.9})`$. Let $`\beta=d`$ and $`3^d\log A<a'<a`$. As $`L^d=(c_5^d+o(1))\log\frac1\eta`$ and $`c_5^d=(8\cdot3^d\log A)^{-1}`$, the first sum for $`v(0)`$ instead of $`z(0)`$ is at most $`Ce^{-2a'L^d}=C\eta^{2a'c_5^d+o(1)}`$, and $`2a'c_5^d>\frac14`$. In the same way $`\sum_{|n|\ge L/7}|n|^2|v_n(0)|^2\le Ce^{-a(L/7)^d}=C\eta^{7^{-d}ac_5^d+o(1)}`$, and $`7^{-d}ac_5^d>7^{-d}/8>2c_8`$.

*Step 2: the actions.* We apply the construction of Lemma 2.1 to $`J=J(z(0))`$, with $`B_L`$ instead of $`[-L,L]`$ and with the numbers of Lemma 30.1; that is, we start with the restriction of $`J`$ to $`B_L`$, and only the restrictions of the harmonics to $`B_L`$ matter. By (30.9) we obtain $`J^*\inℝ^{B_N}`$ with support in $`B_L`$ and $`r\in[r_0,A^{\#B_L}r_0]\subset[\eta^{1/4},\eta^{1/8}]`$ with $`|J(z(0))-J^*|\le r`$, $`|J^*|\le|J(z(0))|`$ and
```math
\kappa\cdot J^*=0\quad\text{or}\quad|\kappa\cdot J^*|>16r\qquad\text{for \textbf{all} }\kappa\inℛ.
```
Now we use the first part of the proof of Proposition 30.2 with this $`J^*`$, $`r`$ and $`t_0=0`$. The right side of (30.2) vanishes, and therefore, as long as $`z\in𝒰`$,
```math
|J(z(t))-J^*|^2\le r^2+C_5\eta^{0.9}+C_5\frac{\eta^{3.9}t}r\le r^2+C\eta^{0.55}\qquad(t< T_*),
```
because $`t\le\eta^{-3.1}`$ and $`r\ge\eta^{1/4}`$. As $`\eta^{0.55}`$ is much smaller than $`r_0^2=\eta^{0.5}`$, the solution stays in $`𝒰`$, and $`|J(z(t))-J(z(0))|\le\frac52r\le3\eta^{1/8}`$ for $`0\le t<T_*`$. With (28.8) and (30.9) $`𝒯_{L/7}(z(t))\le C\big(\eta^{2c_8}+L^{2+d/2}\eta^{1/8}+\eta^{1.8}\big)\le C\eta^{2c_8}`$.

*Step 3: the norm.* We estimate $`\Delta_n=\big||v_n(t)|^2-|v_n(0)|^2\big|`$ as in the proof of (a). The modes $`|n|<L/7`$ contribute at most $`C\eta^{0.9}+CL^{2s+d/2}\eta^{1/8}\le C\eta^{0.1}`$ to $`\sum\langle n\rangle^{2s}\Delta_n`$. The modes with $`|n|\ge L/7`$ and $`\omega_n\le2\Theta`$ satisfy $`|n|\le N`$, and they contribute at most $`C\Theta^{s-1}(\eta^{2c_8}+\eta^{0.9})\le C\eta^{c_8}`$. For the modes with $`\omega_n>2\Theta`$ we have $`W(v(0))\le C\exp(-c\,\Theta^{\beta/2})\le C\eta`$ and $`x_\Theta^{-\rho}\le C\Theta^{-\rho/2}=C\eta^{2\delta_1}`$, and Lemma 29.4 gives
```math
W(v(t))+W(v(0))\le C\big(\eta+\eta^3T\,\eta^{2\delta_1}+\eta^4T\big)\le C\eta^{\delta_1}.
```
Since $`\delta_1<c_8<0.1`$, we have proved $`\sum_n\langle n\rangle^{2s}\Delta_n\le C\eta^{\delta_1}`$ for $`0\le t<T_*`$. For small $`\varepsilon`$ it follows that $`\|v(t)\|_s^2\le\frac14K^2+\frac14<K^2`$, so $`T_*=T`$. This is (c) with $`\delta=2\delta_1`$. $`\square`$

### 30.6 A slightly larger class

For $`C_0>0`$ let $`𝒫_*(C_0)`$ be the set of all $`F=\sum_{j\ge3}F_{2j}\in𝒫(C_0)`$ whose part of degree six, $`F_6=\sum f_{n,m}𝐯`$ with $`f_{n,m}`$ symmetric in the $`n_i`$ and in the $`m_i`$, has the following property: *if $`n,m\in(ℤ^d)^3`$ satisfy (27.1), and $`(n_1,n_2,n_3)`$ is not a permutation of $`(m_1,m_2,m_3)`$, then $`f_{n,m}=0`$.* Under (DC) this means that all resonant monomials of $`F_6`$ are functions of the actions. The class (26.1) is contained in $`𝒫_*(C_0)`$. Another example is
```math
F_6=\mu\sum_{S\ne0}u_{n_1}u_{n_2}u_{n_3}\bar u_{m_1}\bar u_{m_2}\bar u_{m_3},\qquad\mu\inℝ,
```
with the sum over all $`n,m`$ with $`\sum n_i=\sum m_i`$ and $`S=\sum n_i\otimes n_i-\sum m_i\otimes m_i\ne0`$, i.e. a local quintic nonlinearity without its resonant part; or the sum over all $`n,m`$ with $`\sum n_i=\sum m_i`$ and with the coefficients $`\mu|S|^2/(1+|S|^2)`$.

**Proposition 30.3.** *Theorem 11 is true for all $`F\in𝒫_*(C_0)`$.*

*Proof.* The sum in (28.1) now starts with $`j=3`$. Only Lemma 28.1 and the proof of Lemma 29.4 have to be changed.

*Lemma 28.1.* By (20.14) $`h_1=[F_6+\frac12\{H_4,\chi_2\}]_{\rm res}`$. The new term $`[F_6]_{\rm res}`$ is a function of the actions and belongs to $`h_1^0`$. In the formula for $`h_2`$ in (ii) there is the additional term $`[\{F_6,\chi_2\}]_{\rm res}`$. A monomial of degree eight in $`\{F_6,\chi_2\}`$ arises from a monomial of $`F_6`$ and a non-trivial quadruple which have one more index in common. The quadruple contains three of the eight indices of the monomial, so its fourth index has modulus $`\le3x`$, and by (20.3) the coefficients of $`\{F_6,\chi_2\}`$ are at most $`Cx^{2\tau}\le C(1+x)^{4\tau}`$. So (i) and (ii) remain true, and the rest of Section 28 does not change.

*Section 29.* Let
```math
E_6^\flat=\sum_{(n,m)\in𝒬,\ \Omega\ne0}f_{n,m}\,\frac g\Omega\,𝐯 .
```
$`E_6^\flat`$ is real, and $`\{W,F_6\}+\{E_6^\flat,\Lambda\}=i\sum_{\Omega=0}f_{n,m}\,g\,𝐯=0`$, because the resonant monomials of $`F_6`$ are functions of the actions and have $`g=0`$. The coefficients of $`E_6^\flat`$ satisfy (29.5) too. Indeed, let $`g\ne0`$ and $`\Omega\ne0`$, and let $`x,y`$ be as in Lemma 29.3; then $`x\ge x_\Theta`$ and $`|p_2|\ge x/5`$. If $`x^\rho<C_{10}y^2`$, then $`|g/\Omega|\le C_sx^{2s+2\tau}\le C_sx^{2s-\rho}x^{2\tau+1}\le C_sx^{2s-\rho}y^{(4\tau+2)/\rho}`$. If $`x^\rho\ge C_{10}y^2`$, we use Lemma 29.1 for $`(n,m)`$ with $`P=p_1`$, $`P'=p_2`$: in the case (D1) $`|g/\Omega|\le C_sx^{2s-\rho}`$, and in the case (D2) $`|g/\Omega|\le C_sy^{2s}x^{2\tau}\le C_sx^{2s-1}y^{4\tau+1}`$ by (29.7).

In the proof of Lemma 29.4 we replace $`E_6`$ by $`E_6+E_6^\flat`$. The terms of order $`\eta^2`$ vanish again. At the order $`\eta^3`$ there are the additional terms $`\{E_4,F_6\}`$ and $`\{E_6^\flat,H_4\}`$, which are $`O(x_\Theta^{-\rho})`$ by the estimate in that proof (it holds for $`𝒢=F_6`$, too). The other new terms, $`\{E_6+E_6^\flat,F_6\}`$, $`\{E_8,F_6\}`$ and $`\{E_6^\flat,F_{2i}\}`$ with $`i\ge4`$, have the orders $`\eta^4`$, $`\eta^5`$ and $`\eta^{i+1}`$. So (29.10) remains true.

*Section 30* uses only (28.3), (28.4) with the properties of $`h_1^0`$ and $`h_2`$, the consequences of these in Section 28, and (29.10). $`\square`$

If, on the other hand, $`F_6`$ has resonant monomials which depend on the phases, then by Proposition 27.2 they appear unchanged in $`h_1`$. Then the right side of the equation for the actions $`|u_n|^2`$ is in general of the order $`\varepsilon^6`$, and the trivial time is $`\varepsilon^{-4}`$.

---

The text goes on in [`NOTE-PART-5-3.md`](NOTE-PART-5-3.md) (Sections 30.7, 30.8 and 31). Section 32 is in [`NOTE-PART-5.md`](NOTE-PART-5.md).
