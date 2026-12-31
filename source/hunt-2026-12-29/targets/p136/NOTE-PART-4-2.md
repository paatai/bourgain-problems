# Part 4, second file: proof of Theorems 8 and 8′ (Section 20)

*This is the second of three files which are one text, Part 4 of the note. The first file, [`NOTE-PART-4.md`](NOTE-PART-4.md), contains the introduction, the results in dimension $`d`$ with all definitions (Section 19), and Sections 23 to 25: what is settled and what is open, what is due to others, references, delicate steps. The third file, [`NOTE-PART-4-3.md`](NOTE-PART-4-3.md), contains Sections 21 and 22 on the circle. Sections 20.1 to 20.4 and Lemma 20.9 are audited in `AUDIT-PART-4-A.md`, Sections 20.5 to 20.8 in `AUDIT-PART-4-B.md`; see the beginning of the first file. Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). The text is not refereed, and no human has checked it.*

## 20. Proof of Theorem 8

### 20.1 Conventions and plan

$`C`$ denotes constants which may depend on $`d,𝖦`$ (with $`\gamma,\tau`$ of (DC)), $`\lambda,C_0`$, and, where it is said, on $`s`$ and on a bound $`K`$ of a norm; $`C`$ may change from line to line. Let $`0<g_-\le g_+`$ be such that $`g_-|\xi|^2\le\langle𝖦\xi,\xi\rangle\le g_+|\xi|^2`$. We put $`\eta=\varepsilon^2`$, $`u=\varepsilon v`$ (this $`v`$ is the original variable, only scaled; no normal form map is involved), $`J_n(v)=|v_n|^2`$. Then $`v`$ satisfies the equations with the Hamiltonian
```math
𝖧_\varepsilon(v)=\varepsilon^{-2}H(\varepsilon v)=\Lambda(v)+\eta H_4(v)+\sum_{j\ge3}\eta^{j-1}F_{2j}(v),\qquad H_4=\frac\lambda2\sum_{n_1+n_2=m_1+m_2}v_{n_1}v_{n_2}\bar v_{m_1}\bar v_{m_2}.\qquad(20.1)
```
We use the conventions of Part 1: $`\{G,K\}=-i\sum_n(\partial_{v_n}G\,\partial_{\bar v_n}K-\partial_{\bar v_n}G\,\partial_{v_n}K)`$, $`\dot G=\{G,𝖧_\varepsilon\}`$. For a monomial $`𝐯=v_{n_1}\cdots v_{n_j}\bar v_{m_1}\cdots\bar v_{m_j}`$ we always assume $`\sum n_i=\sum m_i`$ and write
```math
\Omega=\sum_i\omega_{n_i}-\sum_i\omega_{m_i}=\mathrm{tr}(𝖦S),\qquad S=\sum_in_i\otimes n_i-\sum_im_i\otimes m_i .
```
So $`\{𝐯,\Lambda\}=-i\Omega𝐯`$, and for real numbers $`w_n`$
```math
\Big\{\sum_nw_n|v_n|^2,𝐯\Big\}=i\,g\,𝐯,\qquad g=\sum_iw_{n_i}-\sum_iw_{m_i}.\qquad(20.2)
```
By (DC) either $`S=0`$ or $`|\Omega|\ge\gamma|S|^{-\tau}`$; a monomial with $`\Omega=0`$ (*resonant*) has $`S=0`$.

**Quartic monomials.** Let $`n_1+n_2=m_1+m_2`$, $`p=n_1-m_1`$, $`q=n_1-m_2`$. Then $`S=p\otimes q+q\otimes p`$. So $`S=0`$ only if $`p=0`$ or $`q=0`$, i.e. $`\{n_1,n_2\}=\{m_1,m_2\}`$ (*trivial* quadruples). If the quadruple is not trivial and all indices have modulus $`\le x`$, $`x\ge1`$, then
```math
|\Omega|\ge c\,x^{-2\tau}.\qquad(20.3)
```

*Plan.* In 20.2 we control the norm of $`H^s`$ with a modified energy; this part does not use the convexity and gives the bound $`\|v(t)\|_s\le C`$ only up to $`|t|\sim\eta^{-2}`$, but it gives longer times if the part of the norm which comes from the modes with $`\omega_n\le2\Theta`$, i.e. from $`|n|\le Cx_\Theta`$, is controlled by other means. In 20.3 we introduce a finite dimensional normal form for the modes $`|n|\le N=\varepsilon^{-20/s}`$. In 20.4 we study the resonances of order six. In 20.5 we apply the confinement argument of Section 8.2. In 20.6 everything is put together, and (a) and (b) are proved. Part (c) is proved in 20.7, and Theorem 8′ in 20.8.

### 20.2 The norm of $`H^s`$

**Lemma 20.1 (chains).** *There are $`C_1`$ and an integer $`p_d\ge1`$ which depends only on $`d`$ such that the following holds for all $`\Gamma\ge1`$. Let $`n_0,\dots,n_k\inℤ^d`$ be pairwise different and $`|n_{i+1}-n_i|\le\Gamma`$, $`|\omega_{n_{i+1}}-\omega_{n_i}|\le\Gamma`$ for $`0\le i<k`$. Then $`k\le C_1\Gamma^{p_d}`$.*

*Proof.* Let $`k\ge1`$. For $`0\le i\le k`$ and an integer $`M\ge1`$ let $`V(i,M)`$ be the span of all $`n_j-n_i`$ with $`0\le j\le k`$, $`|j-i|\le M`$.

*Step 1. If $`P`$ is the $`𝖦`$-orthogonal projection onto $`V(i,M)`$, then $`|Pn_i|\le C(M\Gamma)^{2d+1}`$.* For $`f=n_j-n_i`$ with $`|j-i|\le M`$ we have $`|f|\le M\Gamma`$ and $`|2\langle𝖦n_i,f\rangle|=|\omega_{n_j}-\omega_{n_i}-\omega_f|\le C(M\Gamma)^2`$. Let $`f_1,\dots,f_r`$ be a basis of $`V(i,M)`$ which consists of such vectors, and $`𝒜=(\langle𝖦f_a,f_b\rangle)_{a,b}`$. As a quadratic form $`𝒜\ge g_-(f_a\cdot f_b)_{a,b}`$, so $`\det𝒜\ge g_-^r\det(f_a\cdot f_b)\ge g_-^r`$, because the last determinant is a positive integer. The entries of $`𝒜`$ are $`\le C(M\Gamma)^2`$. By Cramer's rule the entries of $`𝒜^{-1}`$ are $`\le C(M\Gamma)^{2(r-1)}`$. Now $`Pn_i=\sum_ax_af_a`$ with $`𝒜x=(\langle𝖦n_i,f_b\rangle)_b`$, hence $`|x|\le C(M\Gamma)^{2r}`$ and $`|Pn_i|\le C(M\Gamma)^{2r+1}`$.

*Step 2. Let $`I\subset\{0,\dots,k\}`$ be an interval such that $`V(i,M)`$ is the same space $`V`$ for all $`i\in I`$. Then $`\#I\le C_2(M\Gamma)^{d(2d+1)}`$.* Since $`n_{i+1}-n_i\in V`$ for $`i,i+1\in I`$, all differences $`n_i-n_{i'}`$, $`i,i'\in I`$, are in $`V`$. So $`n_i-n_{i'}=Pn_i-Pn_{i'}`$ has modulus $`\le C(M\Gamma)^{2d+1}`$, and the points are different.

*Step 3.* Let $`b(M)`$ be the smallest integer larger than $`C_2(M\Gamma)^{d(2d+1)}`$, $`M_0=1`$ and $`M_{e+1}=M_e+b(M_e)`$. Suppose that $`k+1\ge b(M_{d-1})`$. Let $`\mu_e=\min_{0\le i\le k}\dim V(i,M_e)`$. We have $`\mu_0\ge1`$. Let $`0\le e\le d-1`$, $`0\le i^*\le k`$, and let $`I\ni i^*`$ be an interval in $`\{0,\dots,k\}`$ with $`b(M_e)`$ elements. By Step 2 the spaces $`V(i,M_e)`$, $`i\in I`$, are not all equal. They are all contained in $`V(i^*,M_{e+1})`$, because $`n_j-n_i=(n_j-n_{i^*})-(n_i-n_{i^*})`$. Two different spaces of dimension $`\ge\mu_e`$ span a space of dimension $`\ge\mu_e+1`$. So $`\mu_{e+1}\ge\mu_e+1`$ for $`0\le e\le d-1`$, and $`\mu_d\ge d+1`$, which is impossible. Therefore $`k+1<b(M_{d-1})`$, and $`M_{d-1}`$ is bounded by a constant times a power of $`\Gamma`$ whose exponent depends only on $`d`$. $`\square`$

**Lemma 20.2 (clusters).** *Let $`\rho=\frac1{4(p_d+1)}`$. There are $`R_0\ge4`$ and a partition of $`ℤ^d`$ into finite sets (clusters; $`[n]`$ is the cluster of $`n`$) such that*

*(i) if $`|n|\ge R_0`$ and $`n'\in[n]`$, then $`|n'-n|\le|n|^{1/2}`$;*

*(ii) if $`[n]\ne[n']`$, then $`|n-n'|+|\omega_n-\omega_{n'}|>(|n|+|n'|)^\rho`$.*

*Proof.* Join $`n`$ and $`n'`$ by an edge if $`|n-n'|+|\omega_n-\omega_{n'}|\le(|n|+|n'|)^\rho`$, and let the clusters be the connected components of this graph. (ii) is clear. Let $`|n|\ge R_0`$, $`n'\in[n]`$ and suppose $`|n'-n|>|n|^{1/2}`$. Take a path $`n=n_0,n_1,\dots`$ of pairwise different points from $`n`$ to $`n'`$ and let $`l`$ be the first index with $`|n_l-n|>|n|^{1/2}`$. Then $`|n_i|\le2|n|`$ for $`i<l`$, and $`|n_l|\le3|n|`$, because $`\rho\le\frac18`$ and $`|n|\ge R_0`$ is large. So $`n_0,\dots,n_l`$ satisfies the hypothesis of Lemma 20.1 with $`\Gamma=(6|n|)^\rho`$, and $`|n_l-n|\le l\Gamma\le C_1\Gamma^{p_d+1}=C_1(6|n|)^{1/4}<|n|^{1/2}`$ if $`R_0`$ is large. This is a contradiction. If $`n'\in[n]`$, $`|n|<R_0`$ and $`|n'|\ge R_0`$, then (i) for $`n'`$ gives $`|n'|\le R_0+|n'|^{1/2}`$, so $`|n'|\le2R_0`$. Hence all clusters are finite. $`\square`$

**Weights.** Let $`s\ge1`$ and let $`\Theta\ge\Theta_1`$ be a parameter; $`\Theta_1\ge1`$ is a sufficiently large constant which depends on $`d,𝖦`$ only. Let $`\omega^*_n=\max\{\omega_{n'}:n'\in[n]\}`$ and
```math
w_n=\max(\omega_n^*,\Theta)^s-\Theta^s,\qquad W(v)=\sum_nw_n|v_n|^2,\qquad x_\Theta=\Big(\frac\Theta{4g_+}\Big)^{1/2}.
```
$`w`$ is constant on clusters. By Lemma 20.2(i) $`\omega_n\le\omega_n^*\le4\omega_n`$ for $`|n|\ge R_0`$ (if $`R_0`$ is large), and $`\omega_n^*\le4g_+R_0^2\le\Theta_1`$ for $`|n|<R_0`$. Hence
```math
0\le w_n\le4^s\omega_n^s\le C_s|n|^{2s},\qquad w_n=0\ \text{ if }|n|< x_\Theta,\qquad w_n\ge\tfrac12\omega_n^s\ \text{ if }\omega_n\ge2\Theta.\qquad(20.4)
```

**Lemma 20.3.** *Let $`\Theta_1`$ be large. Consider a monomial of degree $`4`$ or $`6`$ with $`g\ne0`$, where $`g`$ belongs to the weights $`w_n`$ as in (20.2). Order its indices, $`|p_1|\ge|p_2|\ge|p_3|\ge\dots`$, and put $`x=|p_1|`$, $`y=\max(1,|p_3|)`$. Then $`x\ge x_\Theta`$, $`|p_2|\ge x/5`$, $`|g|\le C_sx^{2s}`$, and at least one of the following is true:*

*(i) $`x\le C_3\,y^{2/\rho}`$; (ii) $`|\Omega|\ge\frac12x^\rho`$; (iii) $`|g|\le C_sy^{2s}`$ and $`y\ge x_\Theta`$. The constant $`C_3`$ depends only on $`d`$ and $`𝖦`$, not on $`s`$ and $`\Theta`$.*

*Proof.* If $`g\ne0`$, some index has modulus $`\ge x_\Theta`$, so $`x\ge x_\Theta`$. The bound for $`|p_2|`$ follows from $`\sum n_i=\sum m_i`$, and $`|g|\le C_sx^{2s}`$ from (20.4). Suppose that (i) is false. If $`C_3`$ is large enough, then $`8y+4g_+y^2\le\frac14x^\rho`$ and $`5y<x`$. In particular $`|p_3|<|p_2|`$, and $`\{p_1,p_2\}`$ is well defined. The indices $`p_i`$, $`i\ge3`$, contribute at most $`4g_+y^2\le\frac14x^\rho`$ to $`|\Omega|`$. If $`p_1`$ and $`p_2`$ occur with the same sign in $`\Omega`$, then $`|\Omega|\ge g_-x^2-\frac14x^\rho\ge\frac12x^\rho`$, because $`x\ge x_\Theta`$ is large. Suppose that they occur with opposite signs. Then $`|p_1-p_2|\le4|p_3|\le\frac14x^\rho`$. If $`[p_1]\ne[p_2]`$, Lemma 20.2(ii) gives $`|\omega_{p_1}-\omega_{p_2}|\ge\frac34x^\rho`$, so $`|\Omega|\ge\frac12x^\rho`$. If $`[p_1]=[p_2]`$, the two weights cancel in $`g`$, so $`|g|\le\sum_{i\ge3}w_{p_i}\le C_sy^{2s}`$, and since $`g\ne0`$ one of these $`p_i`$ has modulus $`\ge x_\Theta`$. $`\square`$

Let $`\sigma=(4\tau+2)/\rho`$ and $`2s\ge2\tau+1`$. In the situation of Lemma 20.3 the following two inequalities hold:
```math
\Big|\frac g\Omega\Big|\le C_s\,x^{2s-\rho}\,y^\sigma\qquad\text{for non-trivial quartic monomials;}\qquad(20.5)
```
```math
|g|\le C_s\,x^{2s-\rho}\,y^\sigma\qquad\text{for sextic monomials in the cases (i) and (iii).}\qquad(20.6)
```
*Proof.* (20.5): in the case (ii) it is clear. In the case (i) (20.3) gives $`|g/\Omega|\le C_sx^{2s+2\tau}\le C_sx^{2s-\rho}x^{2\tau+1}\le C_sx^{2s-\rho}(C_3y^{2/\rho})^{2\tau+1}`$. In the case (iii) $`|g/\Omega|\le C_sy^{2s}x^{2\tau}\le C_sx^{2s-2\tau-1}y^{2\tau+1}x^{2\tau}=C_sx^{2s-1}y^{2\tau+1}`$, since $`y\le x`$. (20.6): in the case (i) $`x^{2s}\le x^{2s-\rho}x\le C_3x^{2s-\rho}y^{2/\rho}`$, and in the case (iii) $`y^{2s}\le x^{2s-1}y`$. $`\square`$

**The modified energy.** Trivial quartic monomials have $`g=0`$. Let
```math
E_4=\frac\lambda2\sum_{(n,m)\text{ non-trivial}}\frac g\Omega\,v_{n_1}v_{n_2}\bar v_{m_1}\bar v_{m_2},\qquad E_6=\sum_{(n,m)\in𝒩}f_{n,m}\frac g\Omega\,v_{n_1}v_{n_2}v_{n_3}\bar v_{m_1}\bar v_{m_2}\bar v_{m_3},
```
where $`𝒩`$ is the set of all sextic $`(n,m)`$ with $`g\ne0`$ and $`|\Omega|\ge\frac12x^\rho`$. These functions are real: we may assume that $`f_{n,m}`$ is symmetric in the $`n_i`$ and in the $`m_i`$, so that $`f_{m,n}=\overline{f_{n,m}}`$, and $`g/\Omega`$ and $`𝒩`$ do not change if $`n`$ and $`m`$ are exchanged. By (20.2)
```math
\{E_4,\Lambda\}=-\{W,H_4\},\qquad\{E_6,\Lambda\}=-\{W,F_6\}+i\sum_{(n,m)\notin𝒩}f_{n,m}\,g\,𝐯.\qquad(20.7)
```

**Lemma 20.4.** *Let $`s>\sigma+\frac d2`$, $`s\geq\tau+\frac12`$ and $`K\ge1`$. There are $`C=C(s,K)`$ and $`\varepsilon_0(s,K)>0`$, independent of $`\Theta\ge\Theta_1`$, with the following property. Let $`0<\varepsilon\le\varepsilon_0(s,K)`$ and let $`v`$ be a solution on an interval $`[t_0,t_1]`$ with values in $`H^{s'}`$ for all $`s'`$ and with $`\|v(t)\|_s\le K`$. Then*
```math
|W(v(t))-W(v(t_0))|\le C\big(\eta+\eta^2(t-t_0)\,x_\Theta^{-\rho}+\eta^3(t-t_0)\big)\qquad(t_0\le t\le t_1).\qquad(20.8)
```

*Proof.* *A multilinear estimate.* Let $`j\in\{2,3\}`$ and let $`a^{(1)},\dots,a^{(2j)}\in H^s`$ be sequences of non-negative numbers. Then
```math
\sum_{\sum n_i=\sum m_i,\ x\ge x_\Theta}x^{2s-\rho}y^\sigma\prod_{i=1}^ja^{(i)}_{n_i}\prod_{i=1}^ja^{(j+i)}_{m_i}\ \le\ C_s\,x_\Theta^{-\rho}\prod_{i=1}^{2j}\|a^{(i)}\|_s .\qquad(20.9)
```
Indeed $`x^{2s-\rho}\le C_sx_\Theta^{-\rho}\langle p_1\rangle^s\langle p_2\rangle^s`$. There are finitely many possibilities for the positions of $`p_1,p_2,p_3`$. For each of them we estimate the two sequences which belong to $`p_1`$ and $`p_2`$, multiplied with $`\langle\cdot\rangle^s`$, in $`\ell^2`$ and all the others in $`\ell^1`$; for the third one this is $`\sum_n\langle n\rangle^\sigma a_n\le C\|a\|_s`$, because $`s-\sigma>\frac d2`$.

*Consequences.* By (20.5) and the definition of $`𝒩`$ the coefficients of $`E_4`$ and $`E_6`$ are at most $`C_sx^{2s-\rho}y^\sigma`$, and they vanish for $`x<x_\Theta`$. So $`|E_4|+|E_6|\le C(s,K)x_\Theta^{-\rho}`$ if $`\|v\|_s\le K`$. By (20.6) the last sum in (20.7) has the same bound. Let $`𝒢=H_4`$ or $`𝒢=F_{2i}`$, $`i\ge3`$, and $`a_l=|\partial_{\bar v_l}𝒢|=|\partial_{v_l}𝒢|`$. As $`H^s`$ is an algebra, $`\|(a_l)\|_s\le C_s^i\|v\|_s^{2i-1}`$, with $`i=2`$ for $`H_4`$. In $`\{E_4,𝒢\}`$ and $`\{E_6,𝒢\}`$ one factor of each monomial of $`E_4`$, $`E_6`$ is replaced by a derivative of $`𝒢`$, so (20.9) gives
```math
|\{E_4,𝒢\}|+|\{E_6,𝒢\}|\le C(s,K)\,(C_sK^2)^i\,x_\Theta^{-\rho}.
```
Finally, for $`i\ge4`$, $`|\{W,F_{2i}\}|\le C_0^i\,2i\,C_s\sum x^{2s}|𝐯|\le (C_sK^2)^i`$, since $`|p_2|\ge x/(2i-1)`$.

*The derivative.* All series converge absolutely and may be differentiated term by term, because $`v`$ is smooth. With (20.7)
```math
\frac d{dt}\big(W+\eta E_4+\eta^2E_6\big)=\eta^2\Big(i\sum_{(n,m)\notin𝒩}f_{n,m}g𝐯+\{E_4,H_4\}\Big)+\sum_{i\ge4}\eta^{i-1}\{W,F_{2i}\}+\sum_{i\ge3}\eta^i\{E_4,F_{2i}\}+\eta^3\{E_6,H_4\}+\sum_{i\ge3}\eta^{i+1}\{E_6,F_{2i}\}.
```
The first term on the right is $`O(\eta^2x_\Theta^{-\rho})`$, and for small $`\eta`$ the sum of the others is $`O(\eta^3)`$. $`\square`$

(A second derivation of (20.8), without Poisson brackets, is in `AUDIT-PART-4-A.md`, Section 5.1.)

*Remark.* For $`\Theta=\Theta_1`$ this gives $`\|v(t)\|_s\le C`$ for all data with $`\|v(0)\|_s\le K_0`$ and $`|t|\le c\,\eta^{-2}`$, because the low modes are controlled by the mass. (For data which are only in $`H^s`$ one approximates, as in the proof of (b) in 20.6.) The weights must be constant on clusters: for the weights $`\omega_n^s`$ the divisor $`|\Omega|\ge cx^{-2\tau}`$ could not be compensated in this proof if $`y`$ is small.

### 20.3 A finite dimensional normal form for the low modes

*Parameters.* From now on $`s\ge s_0`$, where $`s_0`$ depends only on $`d`$ and $`\tau`$; it is larger than $`10^5(d+\tau+\sigma)`$. ($`\sigma=(4\tau+2)/\rho`$, and $`\rho`$ depends only on $`d`$.) Put
```math
N=\varepsilon^{-20/s},\qquad B_N=\{n\inℤ^d:|n|\le N\},\qquad𝐁=C_4N^{6\tau},
```
where $`C_4`$ is fixed below. As $`s\ge10^5\tau`$ and $`s\ge10^5d`$, for small $`\varepsilon`$
```math
𝐁^{10}N^{10d}\le\eta^{-1/50}.\qquad(20.10)
```
Let $`𝔼_N=ℂ^{B_N}`$ with the norm $`|z|=\sum|z_n|`$; we also use $`\|z\|_s`$. Let $`𝒫_i(N)`$ be the space of the polynomials of the form (19.2) of degree $`2i`$ in the variables $`z_n,\bar z_n`$, $`n\in B_N`$, and let $`|P|`$ be the supremum of the moduli of the coefficients. As in (1.1), (1.2), by the relation $`\sum n_i=\sum m_i`$,
```math
|P(z)|\le|P||z|^{2i},\quad|X_P(z)|\le i|P||z|^{2i-1},\quad\|X_P(z)\|_s\le C_{s,i}|P||z|^{2i-2}\|z\|_s,\quad|\{P,P'\}|\le2ii'|P||P'|\qquad(20.11)
```
for $`P\in𝒫_i(N)`$, $`P'\in𝒫_{i'}(N)`$. Here $`X_P=(-i\partial_{\bar z_n}P)_n`$. Let $`\Lambda_N,ℋ_N`$ be the restrictions of $`\Lambda,𝖧_\varepsilon`$ to $`𝔼_N`$, i.e. all monomials with an index of modulus $`>N`$ are omitted, and $`ℳ_N(z)=\sum_{|n|\le N}|z_n|^2`$.

**Lemma 20.5.** *Let $`R\ge1`$. For $`0<\varepsilon\le\varepsilon_0(s,R)`$ there is a real analytic symplectic map $`\Phi`$ from $`\{|z|<2R\}\subset𝔼_N`$ into $`\{|z|<3R\}`$, whose image contains $`\{|z|\le R\}`$, which commutes with $`z\mapsto e^{i\alpha}z`$, with*
```math
|\Phi(z)-z|\le C\eta𝐁,\qquad\|\Phi(z)-z\|_s\le C\eta𝐁\|z\|_s,\qquad|D\Phi^{\pm1}|_{\ell^1\to\ell^1}\le2,\qquad(20.12)
```
```math
ℋ_N\circ\Phi=\Lambda_N+\eta h_0+\eta^2h_1+\eta^3h_2+\eta^4R_\varepsilon,\qquad h_0=\lambdaℳ_N^2-\frac\lambda2\sum_{|n|\le N}|z_n|^4.\qquad(20.13)
```
*Here $`h_1\in𝒫_3(N)`$, $`h_2\in𝒫_4(N)`$ contain only resonant monomials, $`|h_1|,|h_2|\le𝐁^3`$, and $`|R_\varepsilon|+|X_{R_\varepsilon}|\le C𝐁^4`$ for $`|z|<2R`$. Moreover*
```math
h_1=\big[F_6+\tfrac12\{H_4,\chi_2\}\big]_{\rm res},\qquad\chi_2=\frac\lambda2\sum_{\rm non-trivial}\frac i\Omega z_{n_1}z_{n_2}\bar z_{m_1}\bar z_{m_2}\qquad(20.14)
```
*(all indices in $`B_N`$; $`[\cdot]_{\rm res}`$ is the resonant part). The constants $`C`$ depend on $`s`$ and $`R`$.*

*Proof.* This is the procedure of Lemma 1.1, now with small divisors. For monomials of degree $`\le8`$ with indices in $`B_N`$ we have $`|S|\le8N^2`$, so by (DC) $`\Omega=0`$ or $`|\Omega|^{-1}\le CN^{2\tau}`$. We write $`G\prec B`$ for a sum $`G=\sum_{i\ge2}\eta^{i-1}G_i`$ with $`G_i\in𝒫_i(N)`$, $`|G_i|\le B^{i-1}`$, $`B\geq1`$. For instance $`ℋ_N-\Lambda_N\prec\max(1,|\lambda|,C_0^2)`$. Suppose that $`j\in\{2,3,4\}`$, that the current Hamiltonian is $`\Lambda_N+G`$ with $`G\prec B`$, and that $`G_i`$ is resonant for $`i<j`$. Let $`\chi_j\in𝒫_j(N)`$ have the coefficients $`ic/\Omega`$ on the non-resonant monomials of $`G_j`$ (with coefficient $`c`$) and $`0`$ on the resonant ones. Then $`\chi_j`$ is real, $`|\chi_j|\le CN^{2\tau}B^{j-1}`$, and $`\{\Lambda_N,\chi_j\}=[G_j]_{\rm res}-G_j`$. Let $`\Phi_j`$ be the time one map of the flow of $`\eta^{j-1}\chi_j`$. The part of $`G_i\circ\Phi_j`$ of degree $`2(i+k(j-1))`$ is $`\eta^{k(j-1)}\frac1{k!}\mathrm{ad}^k_{\chi_j}G_i`$, with $`\mathrm{ad}_\chi G=\{G,\chi\}`$, and by (20.11) its coefficients are at most
```math
\frac{\eta^{k(j-1)}}{k!}\prod_{l< k}2j\big(i+l(j-1)\big)\,|\chi_j|^k|G_i|\le\eta^{k(j-1)}C^{i+k}|\chi_j|^k|G_i| .
```
The same holds for $`\Lambda_N\circ\Phi_j-\Lambda_N=\sum_{k\ge1}\frac{\eta^{k(j-1)}}{k!}\mathrm{ad}^{k-1}_{\chi_j}\{\Lambda_N,\chi_j\}`$. So $`(\Lambda_N+G)\circ\Phi_j=\Lambda_N+G'`$ with $`G'\prec CN^{2\tau}B`$, $`G'_i=G_i`$ for $`i<j`$ and $`G'_j=[G_j]_{\rm res}`$. After the steps $`j=2,3,4`$ we have $`G\prec𝐁`$ if $`C_4`$ is large, and $`\Phi=\Phi_2\circ\Phi_3\circ\Phi_4`$. As $`\eta𝐁`$ is small, everything converges for $`|z|\le3R`$; the terms with $`i\ge5`$ form $`\eta^4R_\varepsilon`$. The estimates (20.12) follow from (20.11) for $`X_{\chi_j}`$ and its derivative. The resonant part of $`H_4`$ consists of the trivial quadruples, which gives $`h_0`$. Finally the coefficient of $`\eta^2`$ after the first step is
```math
F_6+\{H_4,\chi_2\}+\tfrac12\{\{\Lambda_N,\chi_2\},\chi_2\}=F_6+\tfrac12\{H_4,\chi_2\}+\tfrac12\{h_0,\chi_2\},
```
and $`\{h_0,\chi_2\}`$ has no resonant part, because $`h_0`$ depends only on $`|z_n|^2`$ and all monomials of $`\chi_2`$ are non-resonant. $`\square`$

*The equation for the low modes.* Let $`K\geq1`$, and let $`v`$ be a solution with $`\|v(t)\|_s\le K`$ on an interval. Let $`\Pi_Nv=(v_n)_{|n|\le N}`$, choose $`R=R(s,K)`$ such that $`|v|_{\ell^1}\le\frac12R`$ for $`\|v\|_s\le K`$, and put
```math
z(t)=\Phi^{-1}(\Pi_Nv(t)).
```
Since $`|v-\Pi_Nv|_{\ell^1}\le C\|v\|_sN^{d/2-s}\le CK\varepsilon^{19}`$, we have $`\frac d{dt}\Pi_Nv=X_{ℋ_N}(\Pi_Nv)+\zeta_1`$ with $`|\zeta_1|\le C\eta\,|v-\Pi_Nv|_{\ell^1}\le\varepsilon^{12}`$, hence
```math
\dot z=X_{ℋ_N\circ\Phi}(z)+\zeta_2,\qquad|\zeta_2|\le2\varepsilon^{12}.\qquad(20.15)
```
By (20.12), (20.10) and $`\|v\|_s\le K`$
```math
|z|\le R,\quad\|z\|_s\le2K,\quad\|z-\Pi_Nv\|_s\le\eta^{0.9},\quad\sum_{|n|\le N}\langle n\rangle^{2s}\big||z_n|^2-|v_n|^2\big|\le C\eta^{0.9}.\qquad(20.16)
```
So up to an error $`O(\varepsilon^{12})`$ in the vector field the low modes are a finite dimensional Hamiltonian system in normal form. We write $`J=J(z)=(|z_n|^2)_{|n|\le N}`$, and $`|J|`$ is the Euclidean norm. The gauge invariance gives $`\{ℳ_N,ℋ_N\circ\Phi\}=0`$, and $`\{\Lambda_N,h_i\}=0`$. With (20.15) and (20.10) we get for all times $`t,t'`$ of the interval
```math
|\Lambda_N(z(t))-\Lambda_N(z(t'))|\le\eta^{3.9}|t-t'|,\qquad|ℳ_N(z(t))-ℳ_N(z(t'))|\le\eta^{5}|t-t'|,
```
```math
\big||J(z(t))|^2-|J(z(t'))|^2\big|\le C\big(\eta^{0.9}+\eta^{2.9}|t-t'|\big).\qquad(20.17)
```
For the last inequality note that $`(ℋ_N\circ\Phi)(z(t))`$ changes at most by $`\eta^5|t-t'|`$, and express $`\eta h_0`$ by (20.13). As in (1.9), this uses the definiteness of $`h_0`$; the other place where it is used is the formula for $`\{h_1^\kappa,h_0\}`$ in the proof of Proposition 20.8 (compare Correction S-6).

### 20.4 Resonances of order six

Resonant monomials of degree six satisfy $`\sum n_i=\sum m_i`$ and $`\sum n_i\otimes n_i=\sum m_i\otimes m_i`$. If an $`n_i`$ is equal to an $`m_j`$, the other four indices satisfy these relations too and form a trivial quadruple. So, as in Section 8.1, the harmonic $`\kappa=\sum_i(e_{m_i}-e_{n_i})`$ is either $`0`$, or no $`n_i`$ equals an $`m_j`$, $`|\kappa|_1=6`$, and $`\kappa`$ determines the monomial up to the order of the factors. Let $`ℛ_6`$ be the set of the harmonics $`\kappa\neq0`$ of the resonant monomials of degree six with indices in $`B_N`$, and
```math
h_1=h_1^0(J)+\sum_{\kappa\inℛ_6}h_1^\kappa .
```
Let $`q_1,\dots,q_6`$ be the six indices of $`\kappa`$ (with multiplicity), $`|q_1|\ge|q_2|\ge\dots\ge|q_6|`$.

**Lemma 20.6.** *Let $`\kappa\inℛ_6`$ and $`x=|q_1|`$. Then $`x\ge1`$, $`|q_2|\ge x/5`$ and $`|q_3|\ge\sqrt x/16`$. The coefficient of the monomial $`h_1^\kappa`$ is at most $`C|q_3|^{4\tau}`$ in modulus, with $`C`$ independent of $`N`$.*

*Proof.* The relations are $`\sum\pm q_i=0`$, $`\sum\pm q_i\otimes q_i=0`$ with three signs $`+`$ and three signs $`-`$. Not all $`q_i`$ vanish, so $`x\ge1`$; and $`x\le5|q_2|`$. Let $`b=|q_3|`$.

*Equal signs of $`q_1,q_2`$.* The trace of the second relation gives $`x^2\le|q_1|^2+|q_2|^2\le3b^2`$, hence $`b\ge x/\sqrt3\ge\sqrt x/16`$.

*Opposite signs.* Let $`\alpha=q_1-q_2`$. Then $`\alpha\ne0`$, because no index cancels, and $`|\alpha|\le4b`$. The second relation gives $`q_1\otimes q_1-q_2\otimes q_2=T`$ with $`|T|\le4b^2`$, that is
```math
q_1\otimes\alpha+\alpha\otimes q_1=T+\alpha\otimes\alpha .
```
Since $`|\xi\otimes\alpha+\alpha\otimes\xi|^2=2|\xi|^2|\alpha|^2+2\langle\xi,\alpha\rangle^2\ge2|\xi|^2|\alpha|^2`$, this equation gives $`\sqrt2\,x|\alpha|\le4b^2+|\alpha|^2`$. If $`b\le x/16`$, then $`|\alpha|\le x/4`$, so $`x\le x|\alpha|\le4b^2/(\sqrt2-\frac14)\le4b^2`$. If $`b>x/16`$, then $`b>\sqrt x/16`$.

*The coefficient.* By (20.14) the coefficient of a resonant sextic monomial in $`h_1`$ is a sum of a bounded number of terms; they are bounded by $`C`$, or by $`C/|\Omega'|`$, where $`\Omega'\neq0`$ is the divisor of a non-trivial quadruple which consists of three of the six indices and of one index $`l`$, which is determined by $`\sum n_i=\sum m_i`$. So all indices of the quadruple have modulus $`\le3x`$, and $`1/|\Omega'|\le Cx^{2\tau}`$ by (20.3). Finally $`x\le256\,b^2`$. $`\square`$

(A second proof of the bound for $`|q_3|`$ in the case of opposite signs, by components, is in `AUDIT-PART-4-A.md`, Section 5.2.)

For $`L\ge1`$ and $`X>0`$ let
```math
\theta_L(z)=\sum_{\kappa\inℛ_6,\ |q_1|>L}|h_1^\kappa(z)|,\qquad𝒯_X(z)=\sum_{X\le|n|\le N}|n|^2|z_n|^2,\qquad𝒮_X(z)=\sum_{X\le|n|\le N}|n|^{4\tau}|z_n| .
```
In the sum $`\theta_L`$ we have $`|q_1||q_2|\ge L^2/5`$ and $`|q_3|\ge\sqrt L/16`$, so $`|z_{q_1}z_{q_2}|\le5L^{-2}|q_1z_{q_1}||q_2z_{q_2}|`$. If $`q_3,\dots,q_6`$ and all signs are given, then $`\pm q_1\pm q_2`$ is given, so $`q_2`$ is an injective function of $`q_1`$. By the Cauchy–Schwarz inequality the sum of $`|q_1z_{q_1}||q_2z_{q_2}|`$ over all pairs $`(q_1,q_2)`$ which belong to these $`q_3,\dots,q_6`$ is at most $`𝒯_{L/5}(z)`$. Therefore
```math
\theta_L(z)\le C\,L^{-2}\,|z|^3\,𝒯_{L/5}(z)\,𝒮_{\sqrt L/16}(z).\qquad(20.18)
```

### 20.5 Confinement

For $`L\ge1`$ let $`B_L=\{n\inℤ^d:|n|\le L\}`$; $`\#B_L\le(3L)^d`$. Let $`A=6\sqrt5`$.

**Lemma 20.7.** *Let $`J\inℝ^{B_N}`$, $`1\le L\le N`$, $`r_0>0`$. There are $`J^*\inℝ^{B_N}`$ and $`r\in[r_0,A^{\#B_L}r_0]`$ such that $`|J^*|\le|J|`$, $`|J-J^*|\le r`$, and for every $`\kappa\inℛ_6`$ with support in $`B_L`$ either $`\kappa\cdot J^*=0`$ or $`|\kappa\cdot J^*|>12r`$.*

*Proof.* This is the proof of Lemma 8.2 with $`B_L`$ instead of $`\{-L,\dots,L\}`$. It only uses that the $`\kappa`$ are integer vectors with $`|\kappa|\le6`$ and support in $`B_L`$; the construction stops after at most $`\#B_L`$ steps, because the dimension of the space $`S_i\subsetℝ^{B_L}`$ is $`i`$. $`\square`$

**Proposition 20.8.** *Let $`s\ge s_0`$, $`K\ge1`$. There are $`C`$ and $`\varepsilon_0>0`$, depending on $`s`$ and $`K`$, such that the following holds for $`0<\varepsilon\le\varepsilon_0`$. Let $`v`$ be a solution with $`\|v(t)\|_s\le K`$ for $`0\le t\le t_1`$, and $`z(t)`$ as in 20.3. If $`1\le L\le N`$ and $`A^{\#B_L}\eta^{1/4}\le1`$, then for* $`0\le t\le t_1`$
```math
|J(z(t))-J(z(0))|\le C\int_0^t\big(\eta^2\theta_L(z(t'))+\eta^{2.4}\big)dt'+3A^{\#B_L}\eta^{1/4}.\qquad(20.19)
```

*Proof.* We repeat the proof of Proposition 8.3 with $`r_0=\eta^{1/4}`$ and with (20.17) instead of (8.1). Let $`t_0\in[0,t_1]`$, and let $`J^*,r`$ be given by Lemma 20.7 for $`J=J(z(t_0))`$; so $`r_0\le r\le1`$. Put
```math
𝒰=\{z\in𝔼_N:|z|<2R,\ |J(z)-J^*|<\tfrac32r\},\qquad𝒩^*=\{\kappa\inℛ_6:|\kappa\cdot J^*|>12r\}.
```
For $`\kappa\in𝒩^*`$, $`z\in𝒰`$ we have $`|\kappa\cdot(J(z)-J^*)|\le9r<\frac34|\kappa\cdot J^*|`$, so $`|\kappa\cdot J(z)|\ge3r`$ and $`\rho_\kappa(z)=\frac{\kappa\cdot J^*}{\kappa\cdot J(z)}\in[\frac47,4]`$. Let
```math
Q=J^*\cdot J(z),\qquad Q_1=-\frac1\lambda\sum_{\kappa\in𝒩^*}\rho_\kappa h_1^\kappa .
```
As in (8.5), $`\{h_1^\kappa,h_0\}=-i\lambda(\kappa\cdot J)h_1^\kappa`$ and $`\{Q,h_1^\kappa\}=-i(\kappa\cdot J^*)h_1^\kappa`$ give
```math
\{Q,h_1\}+\{Q_1,h_0\}=-i\sum_{\kappa\inℛ_6\setminus𝒩^*}(\kappa\cdot J^*)h_1^\kappa .
```
On the right side the harmonics with support in $`B_L`$ do not contribute, and for the others $`|\kappa\cdot J^*|\le12r`$ and $`|q_1|>L`$. So the modulus of the right side is at most $`12\,r\,\theta_L(z)`$. By (20.11), $`|h_1|\le𝐁^3`$ and $`|\partial_{\bar z_l}\rho_\kappa|\le C|\kappa_lz_l|/r`$ we have $`|Q_1|\le C𝐁^3`$ and $`|X_{Q_1}|\le C𝐁^3/r`$; also $`|X_Q|\le C`$. The functions $`Q,Q_1`$ commute with $`\Lambda_N`$. So along the solution, as long as $`z\in𝒰`$, by (20.15), (20.13), (20.10)
```math
\frac d{dt}(Q+\eta Q_1)=\eta^2\big(\{Q,h_1\}+\{Q_1,h_0\}\big)+O\Big(\frac{\eta^3𝐁^{7}}r+\frac{\varepsilon^{12}𝐁^3}r\Big),\qquad\Big|\frac d{dt}(Q+\eta Q_1)\Big|\le12\,r\,\eta^2\theta_L(z)+\frac{\eta^{2.9}}r .
```
With (20.17), $`|\eta Q_1|\le\eta^{0.9}`$ and $`|J-J^*|^2=|J|^2-2Q+|J^*|^2`$ we obtain, as long as $`z(t')\in𝒰`$ for $`t_0\le t'\le t`$,
```math
|J(z(t))-J^*|^2\le r^2+C_5\eta^{0.9}+C_5\frac{\eta^{2.9}(t-t_0)}r+24\,r\,\eta^2\int_{t_0}^t\theta_L(z(t'))dt'.
```
Let $`\varpi(t)=24\eta^2\theta_L(z(t))+C_5\eta^{2.4}`$, a continuous function. Since $`\eta^{2.9}/r\le r\,\eta^{2.9}r_0^{-2}=r\,\eta^{2.4}`$ and $`C_5\eta^{0.9}\le\frac14r_0^2`$ for small $`\varepsilon`$, the right side is at most $`\frac54r^2+r\int_{t_0}^t\varpi`$. From here on the proof of Proposition 8.3 applies literally: as long as $`\int_{t_0}^t\varpi\le\frac r2`$, the solution stays in $`𝒰`$ and $`|J(z(t))-J(z(t_0))|\le\frac52r`$; we start the next step at the time $`t`$ with $`\int_{t_0}^t\varpi=\frac r2`$, and the sum over all steps is at most $`5\int_0^t\varpi+\frac52A^{\#B_L}r_0`$. $`\square`$

(A second derivation of this proposition, which uses neither the conservation of the energy nor the last inequality of (20.17), is in `AUDIT-PART-4-B.md`, Section 4.)

*The tails.* Let $`D(t)=\sup_{0\le t'\le t}|J(z(t'))-J(z(0))|`$, $`1\le L\le N`$ and $`X>0`$. Since $`\Lambda_N(z)`$ is almost conserved by (20.17), and $`\sum_{|n|<L/5}|J_n(z(t))-J_n(z(0))|\le CL^{d/2}D(t)`$, we have
```math
𝒯_{L/5}(z(t))\le C\big(𝒯_{L/5}(z(0))+L^{2+d/2}D(t)+\eta^{3.9}t\big).\qquad(20.20)
```
Next, $`|z_n(t)|\le|z_n(0)|+|J_n(z(t))-J_n(z(0))|^{1/2}`$. We use this for $`|n|<L/5`$; for $`|n|\ge L/5`$ we use the Hölder inequality
```math
\sum_{L/5\le|n|\le N}|n|^{4\tau}|z_n|\le\Big(\sum_{|n|\ge L/5}|n|^2|z_n|^2\Big)^{1/4}\Big(\sum|n|^{2s}|z_n|^2\Big)^{1/4}\Big(\sum_{n\ne0}|n|^{8\tau-1-s}\Big)^{1/2}.
```
With $`\|z\|_s\le2K`$ and $`\sum_{|n|\le L}a_n^{1/2}\le CL^{3d/4}(\sum a_n^2)^{1/4}`$ this gives
```math
𝒮_X(z(t))\le𝒮_X(z(0))+C\big(L^{4\tau+d}D(t)^{1/2}+𝒯_{L/5}(z(t))^{1/4}\big),\qquad C=C(s,K).\qquad(20.21)
```

### 20.6 Proof of (a) and (b)

It suffices to consider $`t\ge0`$; the case $`t\le0`$ is the same. We first treat data whose coefficients $`u_n(0)`$ decrease faster than every power of $`|n|`$; this is so in (a). Then $`v(t)`$ is in $`H^{s'}`$ for all $`s'`$ as long as it exists in $`H^s`$: the vector field $`X_{𝖧_\varepsilon-\Lambda}`$ is analytic for bounded $`|v|_{\ell^1}`$ and small $`\varepsilon`$, and $`\|X_{𝖧_\varepsilon-\Lambda}(v)\|_{s'}\le C(s')\eta\|v\|_{s'}`$ if $`|v|_{\ell^1}`$ is bounded. Let
```math
L=\Big\lfloor c_5\big(\log\tfrac1\eta\big)^{1/d}\Big\rfloor,\qquad X=\sqrt L/16,\qquad (3c_5)^d\log A=\tfrac18 .
```
Then $`A^{\#B_L}\le\eta^{-1/8}`$, and $`L\to\infty`$ for $`\varepsilon\to0`$.

**General step.** *Let $`s\ge s_0`$, $`K\ge1`$, and let $`0<P\le1`$ and $`S_0\geq0`$ be numbers with*
```math
𝒯_{L/5}(z(0))\le P,\qquad𝒮_X(z(0))\le S_0,\qquad P\ge\eta^{1/100}.\qquad(20.22)
```
*There are $`C_6=C_6(s,K)`$ and $`\varepsilon_0(s,K)>0`$, both independent of $`P`$ and $`S_0`$, such that for $`0<\varepsilon\le\varepsilon_0`$ the following holds: if $`\|v(t)\|_s\le K`$ on $`[0,t_1]`$ and $`t_1\le\eta^{-2.1}`$ and*
```math
C_6\,\eta^2t_1\,L^{d/2}\big(S_0+L^{4\tau+d}P^{1/4}\big)\le\tfrac14,\qquad(20.23)
```
*then $`D(t_1)\le\frac12L^{-2-d/2}P`$, and $`𝒯_{L/5}(z(t))\le CP`$ on $`[0,t_1]`$ with $`C`$ depending on $`d,𝖦`$ only.*

*Proof.* Let $`t_2\le t_1`$ be such that $`D(t_2)\le L^{-2-d/2}P`$. By (20.20) $`𝒯_{L/5}(z(t))\le CP`$ for $`t\le t_2`$, because $`\eta^{3.9}t\le\eta^{1.8}\le P`$. By (20.21) $`𝒮_X(z(t))\le S_0+CL^{4\tau+d}P^{1/4}`$, and by (20.18) $`\theta_L(z(t))\le CL^{-2}P(S_0+L^{4\tau+d}P^{1/4})`$. Proposition 20.8 gives
```math
D(t_2)\le C\eta^2t_2L^{-2}P\big(S_0+L^{4\tau+d}P^{1/4}\big)+C\eta^{2.4}t_2+3\eta^{1/8}.
```
By (20.23), with $`C_6`$ equal to this constant $`C`$, the first term is at most $`\frac14L^{-2-d/2}P`$. The other two are at most $`C\eta^{1/8}`$, which is smaller than $`\frac14L^{-2-d/2}P`$ for small $`\varepsilon`$, since $`P\ge\eta^{1/100}`$. So $`D(t_2)\le\frac12L^{-2-d/2}P`$. $`D`$ is continuous and $`D(0)=0`$, and the claim follows. $`\square`$

**Proof of (a).** Let $`|v_n(0)|\le K_0e^{-a|n|^\beta}`$, $`0<\beta\le d`$, and let $`s\ge s_0`$. It is enough to prove (19.4) for these $`s`$. Let $`K=K(s)\ge1`$ be such that $`\|v(0)\|_s\le\frac12K`$. By (20.16) at $`t=0`$
```math
𝒯_{L/5}(z(0))\le C e^{-a(L/5)^\beta}+C\eta^{0.9},\qquad𝒮_X(z(0))\le Ce^{-\frac a2X^\beta}+C\eta^{0.9}.
```
(For the second one use $`\|z-\Pi_Nv\|_s\le\eta^{0.9}`$ and $`s>4\tau+\frac d2`$.) We put
```math
P=e^{-a_1L^\beta},\qquad S_0=e^{-2a_2L^{\beta/2}},\qquad\Theta=P^{-1/(2s)}.
```
Here $`a_1>0`$ is so small that $`a_1<a5^{-\beta}`$ and $`a_1c_5^{d}\le\frac1{100}`$; since $`L^\beta\le L^d\le c_5^d\log\frac1\eta`$, we have $`P\ge\eta^{1/100}`$. And $`a_2>0`$ is so small that $`2a_2<\frac a2\,16^{-\beta}`$ and $`2a_2c_5^{d/2}\leq\frac12`$. Then $`S_0\ge\eta^{1/2}`$, and (20.22) holds for small $`\varepsilon`$; $`a_1,a_2`$ do not depend on $`s`$. Let $`T=\eta^{-2}e^{a_2L^{\beta/2}}`$, which is $`\le\eta^{-2.1}`$ for small $`\varepsilon`$, and let $`T_*\le T`$ be the largest number such that the solution exists and $`\|v(t)\|_s\le K`$ for $`0\le t<T_*`$. For $`t_1<T_*`$ the left side of (20.23) is at most
```math
C_6L^{d/2}\big(e^{-a_2L^{\beta/2}}+L^{4\tau+d}e^{a_2L^{\beta/2}-a_1L^\beta/4}\big),
```
which is smaller than $`\frac14`$ for small $`\varepsilon`$. So by the general step $`D\le L^{-2-d/2}P`$ and $`𝒯_{L/5}(z)\le CP`$ on $`[0,T_*)`$. We estimate $`\Delta_n=\big||v_n(t)|^2-|v_n(0)|^2\big|`$.

* *$`|n|<L/5`$:* by (20.16) $`\sum_{|n|<L/5}\langle n\rangle^{2s}\Delta_n\le C\eta^{0.9}+CL^{2s+d/2}D\le C\eta^{0.9}+CL^{2s}P`$.
* *$`|n|\ge L/5`$, $`\omega_n\le2\Theta`$:* here $`\langle n\rangle^{2s}\le C_s\Theta^{s-1}|n|^2`$, and $`|n|\le N`$, because $`\Theta\le\eta^{-1/(200s)}`$. So $`\sum\langle n\rangle^{2s}\Delta_n\le C\Theta^{s-1}\sup_t\big(𝒯_{L/5}(z(t))+\eta^{0.9}\big)\le C\Theta^{s-1}P\le CP^{1/2}`$.
* *$`\omega_n>2\Theta`$:* by (20.4) $`\sum\langle n\rangle^{2s}\Delta_n\le C_s\big(W(v(t))+W(v(0))\big)`$. By (19.3) $`W(v(0))\le C_s\exp(-c\,\Theta^{\beta/2})\le CP`$, and by Lemma 20.4

  $`\displaystyle W(v(t))\le W(v(0))+C\big(\eta+e^{a_2L^{\beta/2}}x_\Theta^{-\rho}+\eta^{0.9}\big),\qquad x_\Theta^{-\rho}\le C\,\Theta^{-\rho/2}=C\exp\big(-\tfrac{\rho a_1}{4s}L^\beta\big).`$

Altogether, for $`t<T_*`$ and small $`\varepsilon`$,
```math
\sum_n\langle n\rangle^{2s}\big||v_n(t)|^2-|v_n(0)|^2\big|\le C_s\exp(-c'_sL^\beta),\qquad c_s'=\frac{\rho\,a_1}{8s}.\qquad(20.24)
```
For small $`\varepsilon`$ the right side is at most $`\frac14`$, so $`\|v(t)\|_s^2\le\frac14K^2+\frac14<K^2`$. By local existence and continuity $`T_*=T`$. Since $`\frac12c_5(\log\frac1\eta)^{1/d}\le L\leq c_5(\log\frac1\eta)^{1/d}`$ and $`\eta=\varepsilon^2`$, we have $`T\ge\varepsilon^{-4}\exp(c(\log\frac1\varepsilon)^{\beta/(2d)})`$ with a constant $`c`$ which does not depend on $`s`$, and (20.24) is (19.4). $`\square`$

**Proof of (b).** Let $`\varrho=\rho/d`$, $`s\ge s_0`$ and $`\|v(0)\|_s\le K_0`$. First let $`v(0)`$ be a trigonometric polynomial. In this proof $`C'`$ denotes constants which depend on $`s`$ and $`K_0`$, but not on the number $`K\geq1`$, which is chosen below. We have
```math
𝒯_{L/5}(z(0))\le C'L^{-2(s-1)}+C\eta^{0.9},\qquad𝒮_X(z(0))\le C'X^{-(s-4\tau-d/2)}+C\eta^{0.9} .
```
($`C`$ may depend on $`K`$.) So (20.22) holds for small $`\varepsilon`$ with $`P=C'L^{-2(s-1)}`$ and $`S_0=C'L^{-(s-4\tau-d/2)/2}`$. Put $`\Theta=L^2`$ and let $`T=c_7\eta^{-2}L^\rho`$ with $`0<c_7\le1`$. For small $`\varepsilon`$ we have $`T\le\eta^{-2.1}`$, because $`L\le c_5(\log\frac1\eta)^{1/d}`$. Let $`T_*\le T`$ be the largest number such that the solution exists and $`\|v(t)\|_s\le K`$ for $`0\le t<T_*`$. For $`t_1<T_*`$ the left side of (20.23) is at most
```math
C\,L^{\rho+d/2}\big(L^{-(s-4\tau-d/2)/2}+L^{4\tau+d-(s-1)/2}\big),
```
which tends to $`0`$ for $`\varepsilon\to0`$, because $`s\ge s_0`$ is large. So $`D\le L^{-2-d/2}P`$ and $`𝒯_{L/5}(z(t))\le C'P`$ on $`[0,T_*)`$. As in the proof of (a):

* $`\sum_{|n|<L/5}\langle n\rangle^{2s}|v_n(t)|^2\le\|v(0)\|_s^2+C\eta^{0.9}+C'L^{2s+d/2}D\le C'+C\eta^{0.9}`$, since $`L^{2s-2}P=C'`$;
* $`\sum_{|n|\ge L/5,\ \omega_n\le2\Theta}\langle n\rangle^{2s}|v_n(t)|^2\le C'\Theta^{s-1}\big(P+C\eta^{0.9}\big)\le C'+C\eta^{0.8}`$;
* $`\sum_{\omega_n>2\Theta}\langle n\rangle^{2s}|v_n(t)|^2\le C_sW(v(t))\le C'+C(s,K)\big(\eta+c_7L^\rho x_\Theta^{-\rho}+\eta^{0.9}\big)\le C'+C(s,K)(c_7+\eta^{0.9})`$.

So $`\|v(t)\|_s^2\le C_8'+C_9(s,K)(c_7+\eta^{0.8})`$ for $`t<T_*`$. We may assume $`C_8'\ge K_0^2`$. We choose $`K`$ with $`K^2=2C'_8+2`$ (so $`\|v(0)\|_s<K`$ and $`T_*>0`$), then $`c_7`$ with $`C_9c_7\le\frac12`$, and then $`\varepsilon_0`$. It follows that $`\|v(t)\|_s^2\leq C_8'+1<K^2`$ and $`T_*=T`$. For the actions we get with (20.16) for $`t\le T`$
```math
\sum_n\langle n\rangle^2\big||v_n(t)|^2-|v_n(0)|^2\big|\le C\eta^{0.9}+CL^{2+d/2}D+C\sup_{t}𝒯_{L/5}(z(t))+2K^2N^{-2(s-1)}\le C L^{-2(s-1)} .
```
Finally, let $`v(0)\in H^s`$ be arbitrary with $`\|v(0)\|_s\le K_0`$. The solutions with the data $`\Pi_Mv(0)`$, $`M\to\infty`$, exist on $`[0,T]`$ and are bounded by $`K`$ in $`H^s`$. Since the equation is well posed in $`H^s`$ with an existence time which depends only on a bound for the norm, they converge in $`C([0,T];H^s)`$ to the solution $`v`$, and the estimates remain true. This proves (19.5). $`\square`$

*Why $`\varepsilon^{-4}\exp(c(\log\frac1\varepsilon)^{\beta/(2d)})`$.* A force which is not controlled by the geometric lemma comes from a resonance with $`|q_1|>L`$, where $`\#B_L\sim L^d\sim\log\frac1\varepsilon`$ is the largest number of modes for which the constant $`A^{\#B_L}`$ is harmless. The modulus of its third index is at least $`\sqrt L/16`$. The two high modes $`q_1,q_2`$ are paid by the change of the high part of the energy, which is itself controlled by the change of the low actions, so they give no gain in the time. The gain is the size $`e^{-cL^{\beta/2}}`$ of the third mode.

### 20.7 Rapidly decaying data: proof of (c)

Let (19.3) hold with $`\beta>d`$, $`a>0`$, or with $`\beta=d`$, $`a>3^d\log A`$, $`A=6\sqrt5`$. It suffices to consider $`s\ge s_0`$ and $`t\ge0`$. Let $`L`$ and $`c_5`$ be as in 20.6, so $`A^{\#B_L}\le\eta^{-1/8}`$, $`r_0=\eta^{1/4}`$, and
```math
c_8=\frac{5^{-d}}{20},\qquad\delta_1=\frac{\rho\,c_8}{4(s-1)},\qquad\Theta=\eta^{-4\delta_1/\rho}=\eta^{-c_8/(s-1)},\qquad T=\eta^{-2-\delta_1}\le\eta^{-2.1}.
```
Let $`K\ge1`$ with $`\|v(0)\|_s\le\frac12K`$, and let $`T_*\le T`$ be the largest number such that the solution exists and $`\|v(t)\|_s\le K`$ for $`0\le t<T_*`$. Constants may depend on $`s`$.

*Step 1: the data.* We have
```math
\Big(\sum_{L<|n|\le N}J_n(z(0))^2\Big)^{1/2}\le r_0,\qquad𝒯_{L/5}(z(0))\le\eta^{2c_8}\qquad(20.25)
```
for small $`\varepsilon`$. For $`\beta>d`$ this is clear, since $`e^{-cL^\beta}`$ is smaller than every power of $`\eta`$ for every $`c>0`$, and the errors in (20.16) are $`O(\eta^{0.9})`$. Let $`\beta=d`$ and $`3^d\log A<a'<a`$. As $`L^d=(c_5^d+o(1))\log\frac1\eta`$ and $`c_5^d=(8\cdot3^d\log A)^{-1}`$, the first sum for $`v(0)`$ instead of $`z(0)`$ is at most $`Ce^{-2a'L^d}=C\eta^{2a'c_5^d+o(1)}`$, and $`2a'c_5^d>\frac14`$. In the same way $`\sum_{|n|\ge L/5}|n|^2|v_n(0)|^2\le Ce^{-a(L/5)^d}=C\eta^{5^{-d}ac_5^d+o(1)}`$, and $`5^{-d}ac_5^d>5^{-d}/8>2c_8`$.

*Step 2: the actions.* We apply Lemma 2.1 to $`J=J(z(0))`$, with the number $`6`$ in the place of the $`K`$ there and with $`B_L`$ instead of $`[-L,L]`$; the proof is the same. (Only the restrictions of the harmonics to $`B_L`$ matter; there are at most $`\#B_L`$ steps.) By (20.25) we obtain $`J^*\inℝ^{B_N}`$ with support in $`B_L`$ and $`r\in[r_0,A^{\#B_L}r_0]\subset[\eta^{1/4},\eta^{1/8}]`$ with $`|J(z(0))-J^*|\le r`$, $`|J^*|\le|J(z(0))|`$ and
```math
\kappa\cdot J^*=0\quad\text{or}\quad|\kappa\cdot J^*|>12r\qquad\text{for \textbf{all} }\kappa\inℛ_6 .
```
Now we use the first part of the proof of Proposition 20.8 with this $`J^*`$, $`r`$ and $`t_0=0`$. Since $`\kappa\cdot J^*=0`$ for all $`\kappa\inℛ_6\setminus𝒩^*`$, we have $`\{Q,h_1\}+\{Q_1,h_0\}=0`$, and therefore, as long as $`z\in𝒰`$,
```math
|J(z(t))-J^*|^2\le r^2+C_5\eta^{0.9}+C_5\frac{\eta^{2.9}t}r\le r^2+C\eta^{0.55}\qquad(t< T_*),
```
because $`t\le\eta^{-2.1}`$ and $`r\ge\eta^{1/4}`$. As $`\eta^{0.55}`$ is much smaller than $`r_0^2=\eta^{0.5}`$, the solution stays in $`𝒰`$, and
```math
|J(z(t))-J(z(0))|\le\tfrac52r\le3\eta^{1/8}\qquad(0\le t< T_*).
```
With (20.20) and (20.25) $`𝒯_{L/5}(z(t))\le C\big(\eta^{2c_8}+L^{2+d/2}\eta^{1/8}+\eta^{1.8}\big)\le C\eta^{2c_8}`$.

*Step 3: the norm.* We estimate $`\Delta_n=\big||v_n(t)|^2-|v_n(0)|^2\big|`$ as in the proof of (a). The modes $`|n|<L/5`$ contribute at most $`C\eta^{0.9}+CL^{2s+d/2}\eta^{1/8}\le C\eta^{0.1}`$ to $`\sum\langle n\rangle^{2s}\Delta_n`$. The modes with $`|n|\ge L/5`$ and $`\omega_n\le2\Theta`$ satisfy $`|n|\le N`$, and they contribute at most $`C\Theta^{s-1}(\eta^{2c_8}+\eta^{0.9})\le C\eta^{c_8}`$. For the modes with $`\omega_n>2\Theta`$ we use $`W`$: we have $`W(v(0))\le C\exp(-c\,\Theta^{\beta/2})\le C\eta`$ and $`x_\Theta^{-\rho}\le C\Theta^{-\rho/2}=C\eta^{2\delta_1}`$, and Lemma 20.4 gives
```math
W(v(t))+W(v(0))\le C\big(\eta+\eta^2T\,\eta^{2\delta_1}+\eta^3T\big)\le C\eta^{\delta_1}.
```
Since $`\delta_1<c_8<0.1`$, we have proved
```math
\sum_n\langle n\rangle^{2s}\big||v_n(t)|^2-|v_n(0)|^2\big|\le C\eta^{\delta_1}\qquad(0\le t< T_*).
```
For small $`\varepsilon`$ it follows that $`\|v(t)\|_s^2\le\frac14K^2+\frac14<K^2`$, so $`T_*=T`$. This is (c) with $`\delta=2\delta_1`$. $`\square`$

### 20.8 The weaker condition: proof of Theorem 8′

Let (A1) and (A2) hold. We go through the proof of Theorem 8 and say what has to be changed. A monomial is called *resonant* if $`\Omega=0`$. This does not imply $`S=0`$ any more, but by (A2)
```math
\Omega=0\qquad\text{or}\qquad|\Omega|\ge\gamma|S|^{-\tau}.\qquad(20.26)
```
The constants now depend on $`\gamma,\tau`$ of (A2) instead of (DC).

*20.1 and 20.2.* For a quartic monomial $`\Omega=2\langle𝖦p,q\rangle`$. By (A1) this vanishes only for the trivial quadruples, and then (20.26) gives (20.3). In 20.2 the condition (DC) is used only in the form (20.3). So this section is unchanged.

*20.3.* In the proof of Lemma 20.5 the condition (DC) is used only in the form (20.26), for the monomials of degree at most $`8`$, and in the form that all resonant quartic monomials are trivial. So this section is unchanged.

*20.4.* Resonant monomials of degree six satisfy $`\sum n_i=\sum m_i`$ and $`\sum\omega_{n_i}=\sum\omega_{m_i}`$. If an $`n_i`$ is equal to an $`m_j`$, then $`\Omega=0`$ for the other four indices too, so they form a trivial quadruple by (A1). Hence the description of the harmonics is unchanged. Lemma 20.6 is replaced by the following one.

**Lemma 20.9.** *There are $`c_9>0`$, depending only on $`𝖦`$, and $`C`$, depending on $`𝖦,\gamma,\tau,\lambda,C_0`$, such that for $`\kappa\inℛ_6`$ and $`x=|q_1|`$ we have $`|q_3|\ge1`$, $`|q_2|\ge x/5`$ and $`|q_3|\ge c_9\,x^{1/(d+1)}`$, and the coefficient of the monomial $`h_1^\kappa`$ is at most $`C|q_3|^{2(d+1)\tau}`$ in modulus.*

*Proof.* Let $`g_1,\dots,g_m`$ be a basis of the vector space over $`ℚ`$ which is spanned by the numbers $`g_{ij}`$. If we divide the basis vectors by a suitable integer, we have $`𝖦=\sum_{j=1}^mg_j𝖦_j`$ with symmetric *integer* matrices $`𝖦_j`$. For an integer matrix $`S`$ we have $`\mathrm{tr}(𝖦S)=0`$ if and only if $`\mathrm{tr}(𝖦_jS)=0`$ for all $`j`$. So the relations for $`\kappa`$ are
```math
\sum\pm q_i=0,\qquad\sum\pm\langle𝖦_jq_i,q_i\rangle=0\quad(1\le j\le m),\qquad\text{and}\quad\sum\pm\omega_{q_i}=0,
```
with three signs $`+`$ and three signs $`-`$. Let $`b=|q_3|`$. If $`b=0`$, then four of the six indices are $`0`$, and two of these have opposite signs, which is excluded. So $`b\ge1`$. The bound for $`|q_2|`$ is clear.

*Equal signs of $`q_1,q_2`$.* The last relation gives $`g_-x^2\le\omega_{q_1}+\omega_{q_2}\le3g_+b^2`$, so $`x\le Cb\le Cb^{d+1}`$.

*Opposite signs.* Let $`\alpha=q_1-q_2`$. Then $`\alpha\ne0`$ and $`|\alpha|\le4b`$. For every $`j`$ we have $`\langle𝖦_jq_1,q_1\rangle-\langle𝖦_jq_2,q_2\rangle=T_j`$, where $`T_j`$ is determined by $`q_3,\dots,q_6`$ and $`|T_j|\le Cb^2`$. With $`q_2=q_1-\alpha`$ this is
```math
2\langle𝖦_j\alpha,q_1\rangle=T_j+\langle𝖦_j\alpha,\alpha\rangle\qquad(1\le j\le m).\qquad(20.27)
```
The integer vectors $`𝖦_1\alpha,\dots,𝖦_m\alpha`$ span $`ℝ^d`$. Otherwise there would be an integer vector $`\xi\ne0`$ which is orthogonal to all of them, and $`\langle𝖦\alpha,\xi\rangle=\sum_jg_j\langle𝖦_j\alpha,\xi\rangle=0`$ contradicts (A1). So $`d`$ of the equations (20.27) are a system of linear equations for $`q_1`$ whose matrix has integer entries of modulus $`\le Cb`$ and a determinant different from $`0`$, hence of modulus $`\ge1`$. The right sides are at most $`Cb^2`$. By Cramer's rule $`x=|q_1|\le Cb^{d-1}b^2=Cb^{d+1}`$.

*The coefficient.* As in the proof of Lemma 20.6 it is at most $`Cx^{2\tau}\le Cb^{2(d+1)\tau}`$ (if $`x\geq1`$, which is clear from $`x\ge b`$), by (20.14) and (20.3). $`\square`$

Let $`\sigma_1=2(d+1)\tau`$. We now define $`𝒮_X(z)=\sum_{X\le|n|\le N}|n|^{\sigma_1}|z_n|`$. With Lemma 20.9 we obtain, exactly as (20.18),
```math
\theta_L(z)\le C\,L^{-2}\,|z|^3\,𝒯_{L/5}(z)\,𝒮_X(z)\qquad\text{with}\quad X=c_9\,L^{1/(d+1)}.\qquad(20.28)
```

*20.5.* Lemma 20.7, Proposition 20.8 and (20.20) are unchanged. In (20.21) and its proof $`4\tau`$ has to be replaced by $`\sigma_1`$; the last series there converges for $`s\ge s_0`$ (if $`s_0`$ is large enough, depending on $`d`$ and $`\tau`$).

*20.6.* We put $`X=c_9L^{1/(d+1)}`$, use (20.28) instead of (20.18), and replace $`4\tau`$ by $`\sigma_1`$ in (20.23) and in the proofs of the general step, of (a) and of (b). In the proof of (a) we put
```math
S_0=e^{-2a_2L^{\beta/(d+1)}},\qquad T=\eta^{-2}e^{a_2L^{\beta/(d+1)}},\qquad 0<2a_2<\tfrac a2c_9^\beta,
```
and $`e^{a_2L^{\beta/2}}`$ becomes $`e^{a_2L^{\beta/(d+1)}}`$ in the estimate of $`W`$. As $`\beta\le d`$, we have $`L^{\beta/(d+1)}=o(\log\frac1\eta)`$ and $`L^{\beta/(d+1)}=o(L^\beta)`$, so $`S_0\ge\eta^{1/2}`$ and $`T\le\eta^{-2.1}`$ for small $`\varepsilon`$, and all estimates remain true. The time is now $`T\ge\varepsilon^{-4}\exp\big(c(\log\frac1\varepsilon)^{\beta/(d(d+1))}\big)`$. In the proof of (b) we put $`S_0=C'L^{-(s-\sigma_1-d/2)/(d+1)}`$; the left side of (20.23) tends to $`0`$ if $`s_0`$ is large enough, depending on $`d`$ and $`\tau`$. For small $`\varepsilon`$ we have $`T\le\eta^{-2.1}`$, because $`L\le c_5(\log\frac1\eta)^{1/d}`$. The rest is unchanged, in particular the number $`\varrho=\rho/d`$.

*20.7.* In this section neither (DC) nor Lemma 20.6 is used directly, and nothing changes. $`\square`$

---

The text goes on in [`NOTE-PART-4-3.md`](NOTE-PART-4-3.md) (Sections 21 and 22). Sections 23 to 25 are in [`NOTE-PART-4.md`](NOTE-PART-4.md).
