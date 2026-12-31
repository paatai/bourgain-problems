# Part 8. The KdV equation on the circle with an analytic Hamiltonian perturbation of size $`\varepsilon`$: a change of the actions which does not tend to $`0`$

**The perturbation in this part is constructed for this purpose and is not local. The part is about the KdV equation; Kuksin's Problems 7.5 and 7.6, which are about local perturbations of this equation, stay open.**

*Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). Two other AI agents, who had no part in writing the text, audited it. The first auditor examined Sections 42, 43, 45 and 46 (`AUDIT-PART-8-A.md`). This auditor took Proposition 34.1 as given and found no gap, no false statement, and no wrong constant or exponent; the findings concern an example which nobody had checked and which is taken out now, the sources of two formulas, the reason why there is no contradiction to known stability results, two missing half sentences, and the wording. The second auditor examined Section 44, its use in Section 45, and the quotations (`AUDIT-PART-8-B.md`). This auditor found no gap and no wrong statement, formula or constant; one step in the proof of Lemma 44.1 was too short in the audited version, and the other findings concern one reference, the sources of known formulas, and the notation. After the audits the following was changed. An example in 42.2, comment 3, which nobody had checked, is replaced by a short arithmetical remark with a source. The credits for (44.5), (44.26) and (44.28) and four references were added. The paragraph in 46.3 on the KAM theorem, the averaging theorems and Huang's theorem gives reasons now. One step in the proof of Lemma 44.1 was written out (the analyticity of $`w^2`$ on the ray $`(-\infty,\lambda_0]`$). A few half sentences were added, and some sentences were made more exact. No theorem, no exponent and no constant was changed. The text of the step in Lemma 44.1 is due to the author; the second auditor has read it and found it right and complete (`AUDIT-PART-8-B.md`, Section 3). Before the audits two more AI agents read the first version for the author; they found no error and no gap, and their corrections were carried out before the audits. There is no independent second proof of the text as a whole, and no blind reconstruction was made. But the reports contain second derivations of several steps: the first one of (ii) and (iii) in Theorem 16, from the distance of $`𝗁`$ to $`\frac12|P|^2`$ alone; the second one of Lemma 44.1, by the residue at infinity, and of Proposition 44.3, in the plane of the quasi-momentum. Nobody else has checked these derivations, and they do not make a second proof of Theorem 16. Line numbers in the audit reports refer to the audited version (66271 bytes, sha256 `8534aa60e6534f54b9ba68ccd9c161b4354e5fd1e304da8dc8f8edf2042efba1`). The text is not refereed, and no human has checked it.*

(Continuation of Parts 6 and 7. The sections have the numbers 42 to 46, the formulas the numbers (42.x) to (45.x). Used as they are stated in the sources: the global Birkhoff coordinates of the KdV equation, as in Part 6, and properties of the quasi-momentum and of the KdV Hamiltonian from the paper [KMMT] of T. Kappeler, A. Maspero, J. C. Molnar and P. Topalov, see 44.1 and 44.2. Used from Part 6 (`NOTE-PART-6.md`, and `NOTE-PART-6-2.md`, which contains Section 34): the notation of 33.1 and 35.1, Proposition 34.1 with its proof, the formulas (35.4)–(35.7), the formula (36.4) with its check in 36.3, comments 1 and 2 in 33.3, and the arguments of 35.3, 36.2, 36.4 and 36.6 to 36.8. The rest is proved here, by hand.)

**One text in two files.** GitHub does not show more than a certain number of formulas in one page. Therefore Section 44 is in a second file. The two files are one text; the numbers of the sections, of the formulas and of the statements run through.

| Section | File |
|---|---|
| 42. Results | this file |
| 43. The functional | this file |
| 44. The frequencies of KdV | [NOTE-PART-8-2.md](NOTE-PART-8-2.md) |
| 45. Proof of Theorem 16 | this file |
| 46. What this settles, what remains open, and credits | this file |

**What is shown.** This part concerns only the KdV equation on the circle, and only one special perturbation: a functional $`F`$ which is constructed for this purpose, by explicit formulas in the Birkhoff coordinates, and which is not local. Nothing is proved here for local perturbations $`\varepsilon\,\partial_xf(x,u)`$ or for other equations; in particular Kuksin's Problems 7.5 and 7.6, which concern local perturbations, are not decided. In Part 6 the third integral $`𝒥_2`$ of the KdV hierarchy and single actions of suitable solutions changed by a power of $`1/\log\frac1\varepsilon`$ within the time $`\varepsilon^{-1}(\log\frac1\varepsilon)^C`$; the change tended to $`0`$ with $`\varepsilon`$. Here we show, for another functional, that the change can be bounded from below independently of $`\varepsilon`$. For every integer $`p\ge2`$ and every small $`\kappa>0`$ there are smooth solutions of $`u_t+u_{xxx}-6uu_x=\varepsilon\,\partial_x\nabla F(u)`$ which are of size $`O(\sqrt\kappa)`$ in $`H^p`$ for all small $`\varepsilon`$, and along which certain fixed actions change by at least $`0.6\,\kappa`$ and $`𝒥_2`$ changes by at least $`\kappa^2`$ within the time $`\varepsilon^{-1}(\log\frac1\varepsilon)^{C(p)}`$. So a stability theorem for all analytic functionals and for times $`\varepsilon^{-1-b}`$, which is uniform for smooth data in a ball of $`H^p`$ around $`0`$, is impossible even in the sense of $`o(1)`$. (The solutions depend on $`p`$. Their norms in $`H^{p'}`$ with $`p'\ge p+\frac12`$ are not bounded as $`\varepsilon\to0`$.) The new ingredient is an estimate for differences of high order of the KdV frequencies $`n\mapsto\partial H_K/\partial I_n`$ which is uniform in the number of open gaps (Proposition 44.3). Formulas of the type (44.5), which express these frequencies by an Abelian differential on the spectral curve, are known ([KST], Remark 1.2, where they are attributed to A. R. Its and V. B. Matveev; see also [KMo], Lemma 3.2), and (44.28) is Lemma 4.11 of [KMo]; see 46.3.

## 42. Results

### 42.1 The theorem

We use the notation of 33.1 and 35.1: $`𝕋=ℝ/ℤ`$, the spaces $`H^p`$ of functions with mean value $`0`$ and their norms $`\|\cdot\|_p`$, the perturbed equation
```math
u_t+u_{xxx}-6uu_x=\varepsilon\,\partial_x\nabla F(u),\qquad(33.2)
```
the integral $`𝒥_2(u)=\int(\frac12u_{xx}^2+5uu_x^2+\frac52u^4)dx`$ of the KdV equation, and its actions $`I_n(u)`$, $`n\ge1`$. For an integer $`p\ge2`$ let
```math
𝒩_p=\big\{2^{p-2}(2i+1):\ 4^{p+1}\le i<2\cdot4^{p+1}\big\},\qquad C(p)=25\,(2p+3)\,4^{p+1}+31 .\qquad(42.1)
```
For example $`𝒩_2=\{129,131,\dots,255\}`$.

**Theorem 16.** *There is a function $`F:H^0\toℝ`$ with the properties* (F1), (F2) *of Theorem 12 (analytic, bounded on bounded sets, $`\partial_x\nabla F`$ analytic from $`H^p`$ to $`H^p`$ for every $`p\ge0`$, translation invariant) such that the following holds for every integer $`p\ge2`$. There are numbers $`C_p\geq1`$ and $`\kappa_p>0`$, and for every $`0<\kappa\le\kappa_p`$ there are a function $`u_0^*\in H^p`$ and $`\varepsilon_0=\varepsilon_0(p,\kappa)>0`$, and for every $`0<\varepsilon\le\varepsilon_0`$ there are a number*
```math
0< T_\varepsilon\le\varepsilon^{-1}\big(\log\tfrac1\varepsilon\big)^{C(p)}\qquad(42.2)
```
*and a solution $`u^\varepsilon\in C^\infty([0,T_\varepsilon]\times𝕋)`$ of (33.2) with*

* (i) *$`\|u^\varepsilon(t)\|_p\le C_p\,\kappa^{1/2}`$ for $`0\le t\le T_\varepsilon`$, and $`u^\varepsilon(0)\to u_0^*`$ in $`H^p`$ as $`\varepsilon\to0`$;*
* (ii) *$`|I_n(u^\varepsilon(T_\varepsilon))-I_n(u^\varepsilon(0))|\ge0.6\,\kappa`$ for all $`n\in𝒩_p`$;*
* (iii) *$`𝒥_2(u^\varepsilon(T_\varepsilon))-𝒥_2(u^\varepsilon(0))\le-\kappa^2`$.*

$`F`$ is one fixed functional; it depends neither on $`\varepsilon`$ and $`\kappa`$ nor on $`p`$. The solution depends on $`\varepsilon`$, $`\kappa`$ and $`p`$. In $`C([0,T],H^2)`$ the solution of (33.2) with given initial value is unique (36.8).

**Corollary 16.1.** *Let $`F`$ be the functional of Theorem 16, let $`p\ge2`$ be an integer and $`R,b>0`$. There are $`\delta>0`$ and $`\varepsilon_1>0`$ such that for every $`0<\varepsilon\le\varepsilon_1`$ there is $`u_0\in C^\infty(𝕋)`$ with mean value $`0`$ for which the solution $`u`$ of (33.2) with $`u(0)=u_0`$ exists on an interval $`[0,T]`$ with $`T\le\varepsilon^{-1-b}`$ and satisfies*
```math
\sup_{0\le t\le T}\|u(t)\|_p\le R,\qquad|𝒥_2(u(T))-𝒥_2(u_0)|\ge\delta,\qquad|I_n(u(T))-I_n(u_0)|\ge\delta\quad(n\in𝒩_p).
```

*Proof.* Choose $`\kappa\le\min(\kappa_p,\frac12)`$ with $`C_p\kappa^{1/2}\le R`$, and $`\delta=\kappa^2`$. $`\square`$

(For real $`p\ge2`$ use the next larger integer; the norms $`\|\cdot\|_p`$ increase with $`p`$.)

### 42.2 Comments

1. *What is new in comparison with Part 6.* The change in Theorem 12 is at least $`\ell^{-4p-11}`$, $`\ell=\log\frac1\varepsilon`$, and it tends to $`0`$. A stability without a rate was not refuted there (33.3, comment 4(b), and 38.2, item 2). By Corollary 16.1 there is no function $`\omega`$ with $`\omega(\varepsilon)\to0`$ such that $`|𝒥_2(u(t))-𝒥_2(u(0))|\le\omega(\varepsilon)`$ holds for all smooth solutions of (33.2) with this $`F`$ which start in a given ball of $`H^p`$ around $`0`$, and for $`0\le t\le\varepsilon^{-1-b}`$. This concerns the class of all analytic functionals, that is, equation (4.1) of [HK] and Problem 4.18 there. (The first two integrals behave differently: $`𝒥_0`$ is constant, and $`𝒥_1`$ changes at most by $`C\varepsilon`$ for all times, see 33.3, comment 2.)
2. *Kuksin's problem on diffusion.* For the perturbed KdV equation $`\dot u=\frac14\partial_x(u_{xx}+3u^2+\varepsilon f(x,u))`$, with the integrals $`H_j`$ of the KdV hierarchy, S. Kuksin states in [K]: "Problem 7.6 (diffusion). For any $`\varepsilon>0`$ find a smooth solution $`u(t)`$ of (4.8) such that $`|H_j(u(T_\varepsilon))-H_j(u(0))|\ge\delta>0`$ for some $`T_\varepsilon>0`$, where $`j`$ and $`\delta`$ are $`\varepsilon`$-independent." (We read this with solutions which are bounded independently of $`\varepsilon`$, as in his Problem 7.5. He does not write it, but without such a bound the problem is trivial for $`f=u^5`$; see Part 6, 33.3, comment 3.) Theorem 16 has the same form and concerns the same equation, but another class of perturbations: one analytic functional which is not local and is constructed for this purpose takes the place of the local perturbation $`f(x,u)`$. *Problem 7.6 itself is not decided.*
3. *What was to be expected.* If nothing is required of the time $`T_\varepsilon`$, then a statement like (ii) can be expected from Arnold diffusion in finite dimension, with an $`F`$ which depends only on finitely many Birkhoff coordinates and with times like $`\exp(\varepsilon^{-c})`$. (We do not quote a theorem for this.) The point of Theorem 16 is the time (42.2), for one fixed $`F`$ and all small $`\varepsilon`$. It is optimal up to powers of $`\log\frac1\varepsilon`$, because $`|\dot I_n|\le C\varepsilon`$ along the solutions (33.3, comment 1). The invariance (F2) excludes the simplest mechanism, resonant terms of degree four. Let $`j=n`$ stand for a factor $`\zeta_n`$ and $`j=-n`$ for a factor $`\bar\zeta_n`$. There are no integers $`j_1,\dots,j_4\ne0`$ with $`\sum j_k=\sum j_k^3=0`$ and $`j_k+j_l\ne0`$ for all $`k,l`$, because $`(j_1+j_2+j_3)^3-j_1^3-j_2^3-j_3^3=3(j_1+j_2)(j_1+j_3)(j_2+j_3)`$ ([KKr], (2.16), (2.17)). Without (F2) only $`\sum j_k^3=0`$ is needed, and this has solutions, for instance $`12^3+1^3=10^3+9^3`$.
4. *The class $`H^p`$.* The solutions for the index $`p`$ are smooth, but they are bounded independently of $`\varepsilon`$ only in $`H^{p'}`$ with $`p'<p+\frac12`$. In the $`j`$-th group of modes, $`n\sim j`$, the actions are of size $`\kappa\,j^{-2p-3}`$. (For $`p'\ge p+\frac12`$ they are not bounded: otherwise the limit $`u_0^*`$ would belong to $`H^{p'}`$, and $`\Psi(u_0^*)`$ to $`h^{p'}`$. But $`I_n(u_0^*)\ge3\kappa\rho_j`$ for the modes $`n\in S(D_j)\cup S(Y_j)`$ of 45.1, and $`\sum_jj^{2p'+1}\rho_j=\infty`$.) This part does not treat the question whether there are solutions as in Theorem 16 which are bounded in all spaces $`H^{p'}`$, as in Theorem 14 (Part 7, `NOTE-PART-7.md`) for the Benjamin–Ono equation. (It is treated in Part 9, `NOTE-PART-9.md`, for another functional.)
5. *Special initial values.* The initial values converge to the fixed function $`u_0^*`$. For $`u_0^*`$ itself as initial value, or for generic initial values (as in Theorem 15 for the Benjamin–Ono equation), nothing is proved.
6. *$`F`$ is not local.* Suppose that $`F(u)=\int f(x,u)dx`$ for all small smooth $`u`$, with a smooth $`f`$. By 43.3 the part of lowest degree of $`F`$ at $`u=0`$ has the degree $`130`$ and equals $`𝖯_{[130]}(d\Psi(0)u)`$ with $`𝖯_{[130]}=-a_0\sum_jI_{b_j}\,\mathrm{Re}\,\zeta^{Y_{j+1}}\ne0`$ (sum over the chain $`\nu=0`$). It would be $`\int c(x)u^{130}dx`$ with a smooth function $`c`$, and by (F2) we can replace $`c(x)`$ by its mean value $`\bar c`$. For $`u=\cos2\pi x`$ only the mode $`1`$ is present in $`d\Psi(0)u`$, but each monomial of $`𝖯_{[130]}`$ contains $`65`$ different modes. So $`\bar c\int\cos^{130}(2\pi x)\,dx=0`$, $`\bar c=0`$, and $`𝖯_{[130]}\circ d\Psi(0)=0`$. This is a contradiction, because $`d\Psi(0)`$ is invertible.
7. *NLS.* We have not carried out the analogous construction for the defocusing cubic NLS.

### 42.3 Idea

In Part 6 the resonant vectors $`D_j,Y_j`$ annihilate the polynomials of degree $`\le3`$ in $`n`$, so the resonances $`D_j\cdot\partial H_K/\partial I=0`$ hold at $`I=0`$. At $`I\ne0`$ the frequencies contain the further terms $`\partial V_3/\partial I_n=O(|I|^2)`$, which do not decrease fast in $`n`$. In Part 6 we estimated them by $`C|I|^2`$ times a power of $`K`$. With this estimate they are harmless only if $`|I|^2`$ is much smaller than the actions in the last groups. For this reason the actions in Part 6 tended to $`0`$.

Two observations help. *First*, the part of $`\partial V_3/\partial I_n`$ which comes from the modes $`k<\frac n2`$ is an analytic function of $`n`$ on the scale $`n`$. If $`D_j`$ annihilates all polynomials of degree $`\le r`$, then of this part only $`O(n^{-r-2})`$ is left in $`D_j\cdot\partial V_3/\partial I`$. *Secondly*, the part which comes from the modes $`k\ge\frac n2`$ is small, because the actions of these modes are small. Together: if the actions in the $`j`$-th group are of size $`\kappa\rho_j`$ with $`\rho_j\ge j^{-r-2}`$, then $`D_j\cdot\partial V_3/\partial I=O(\kappa^{3/2}\rho_j)`$, which is much smaller than the actions there. The norm in $`H^p`$ is finite if $`\sum j^{2p+1}\rho_j<\infty`$. Both conditions can be satisfied, with $`r=2p+1`$ and $`\rho_j=j^{-2p-3}`$. Vectors with $`r+1`$ vanishing moments are given by the Thue–Morse sequence. For a function $`F`$ which does not depend on $`p`$ we use infinitely many disjoint chains of modes, one for each $`p`$.

The first observation is made precise with the quasi-momentum of the finite gap potentials: the frequency $`\partial H_K/\partial I_n`$ is $`8`$ times the value on the $`n`$-th gap of the real part of an explicit analytic function (Lemma 44.1), which we compare with the third power of the quasi-momentum. The rest of the proof is as in Part 6, with the same Proposition 34.1.

---

## 43. The functional

### 43.1 The Thue–Morse sequence

For $`a\ge0`$ let $`\tau_a=(-1)^{s(a)}`$, where $`s(a)`$ is the sum of the binary digits of $`a`$.

**Lemma 43.1.** *Let $`r\ge0`$, $`B=2^{r+1}`$, $`x_0\inℝ`$, $`h>0`$.*

*(a) $`\sum_{a=0}^{B-1}\tau_a\,a^k=0`$ for $`0\le k\le r`$.*

*(b) Let $`\varrho>0`$, and let $`g`$ be an analytic function with $`|g|\le M_g`$ on the union of the discs of radius $`\varrho`$ around the points of $`[x_0,x_0+(B-1)h]`$. Then*
```math
\Big|\sum_{a=0}^{B-1}\tau_a\,g(x_0+ah)\Big|\le2^{r(r+1)/2}\,(r+1)!\,\Big(\frac h\varrho\Big)^{r+1}M_g .
```

*Proof.* Let $`(T_yg)(x)=g(x+y)`$. Then $`\sum_{a<B}\tau_aT_{ah}=\prod_{i=0}^r(1-T_{2^ih})`$, and $`(1-T_y)g(x)=-\int_0^yg'(x+s)ds`$. So the sum in (b) is
```math
(-1)^{r+1}\int_0^h\int_0^{2h}\cdots\int_0^{2^rh}g^{(r+1)}(x_0+s_0+\dots+s_r)\,ds_r\cdots ds_0 .
```
Here $`s_0+\dots+s_r\in[0,(B-1)h]`$, and $`|g^{(r+1)}|\le(r+1)!\,\varrho^{-r-1}M_g`$ by Cauchy's estimate. This gives (b). For a polynomial $`g`$ of degree $`\le r`$ the integrand is $`0`$; this gives (a). $`\square`$

### 43.2 Chains of modes

For $`\nu=0,1,2,\dots`$ let
```math
r_\nu=2\nu+5,\qquad B_\nu=2^{r_\nu+1}=4^{\nu+3},\qquad L_\nu=2B_\nu+1,\qquad n_\nu(i)=2^\nu(2i+1)\quad(i\ge0).\qquad(43.1)
```
Every integer $`n\ge1`$ has exactly one representation $`n=n_\nu(i)`$. We fix $`\nu`$ and omit it in the notation. For $`j\ge0`$ let
```math
D_j=2\sum_{a=0}^{B-1}\tau_a𝟏_{n(jL+a)},\qquad Y_j=2\sum_{a=0}^{B-1}\tau_a𝟏_{n(jL+B+a)},\qquad b_j=n(jL+2B).\qquad(43.2)
```
$`S(D_j)`$ and $`S(Y_j)`$ are the supports. The $`j`$-th *block* is $`S(D_j)\cup S(Y_j)\cup\{b_j\}=\{n(i):jL\le i<(j+1)L\}`$. By Lemma 43.1(a), applied to polynomials in $`a`$,
```math
\sum_nn^k(D_j)_n=\sum_nn^k(Y_j)_n=0\qquad(0\le k\le r_\nu).\qquad(43.3)
```
The components of $`D_j`$ and $`Y_j`$ are $`\pm2`$ on the supports, so $`|D_j|^2=|Y_j|^2=4B`$.

### 43.3 The functions $`𝖯`$ and $`F`$

We use the notation of 35.1 and 35.2: $`v\in h^0`$, $`\zeta_n=\sqrt{I_n}\,e^{i\varphi_n}`$, $`\zeta^k`$, $`I_S=\prod_{n\in S}I_n`$. For the chain $`\nu`$ let
```math
𝖯_\nu(v)=-\sum_{j\ge0}\Big\{\mathrm{Re}\,\zeta^{D_j-2D_{j+1}}+I_{b_j}\,\mathrm{Re}\,\zeta^{Y_{j+1}}+R_j(v)\Big\},\qquad(43.4)
```
where $`R_j`$ is given by (35.4) with the present vectors $`D_j,Y_j,Y_{j+1}`$. The three kinds of terms are homogeneous in $`v`$ of the degrees $`6B_\nu`$, $`2B_\nu+2`$ and $`10B_\nu`$. Let
```math
𝖯=\sum_{\nu\ge0}a_\nu𝖯_\nu,\quad a_\nu=\exp(-100B_\nu^2),\qquad F=𝖯\circ\Psi .\qquad(43.5)
```
As in (35.6), with $`d_j=D_j\cdot\varphi`$, $`y_j=Y_j\cdot\varphi`$, $`A_j=y_{j+1}-y_j`$ and $`B_j=y_{j+1}+y_j-d_j`$ (this phase $`B_j`$ is not to be confused with the number $`B`$),
```math
-𝖯_\nu=\sum_{j\ge0}\Big\{I_{S(D_j)}I_{S(D_{j+1})}^2\cos(d_j-2d_{j+1})+I_{b_j}I_{S(Y_{j+1})}\cos y_{j+1}+I_{S(D_j)}I_{S(Y_j)}^2I_{S(Y_{j+1})}^2\big[1-(1-\cos A_j)(1-\cos B_j)\big]\Big\}.\qquad(43.6)
```

**Lemma 43.2.** *$`𝖯`$ is a real analytic function on $`h^0`$, bounded on bounded sets. For every real $`p\ge0`$ $`𝖷_{𝖯}`$ is a real analytic map from $`h^p`$ to $`h^p`$, and it is bounded on bounded sets. $`𝖯`$ is invariant under $`\varphi_n\mapsto\varphi_n+\alpha+n\beta`$ $`(\alpha,\beta\inℝ)`$.*

*Proof.* As in the proof of Lemma 35.1 we consider complex sequences $`v`$ with independent variables $`\zeta_n,\bar\zeta_n`$; $`|\zeta_n|,|\bar\zeta_n|\le|v|_{(n)}:=(|v_n|^2+|v_{-n}|^2)^{1/2}\le|v|_0`$. The $`j`$-th term in (43.4) is a sum of at most $`12`$ monomials with coefficients of modulus $`\le1`$ in the variables of the blocks $`j`$ and $`j+1`$. Each monomial has a degree between $`2B+2`$ and $`10B`$, and with respect to the two variables of one mode its degree is $`0`$, $`2`$ or $`4`$. So the $`j`$-th term is bounded by $`12\,(1+|v|_0)^{10B}\max|v|_{(n)}^2`$ with the maximum over the modes of the blocks $`j,j+1`$. The sum over $`j`$ converges absolutely, uniformly on bounded sets (since $`|v|_{(n)}\le|v|_0(2\pi n)^{-1/2}`$ and the degrees are $`\ge2B+2\ge130`$, the $`j`$-th term is $`\le C(1+|v|_0)^{10B}(1+j)^{-2}`$), and $`|𝖯_\nu(v)|\le24(1+|v|_0)^{10B+2}`$.

The derivative $`\partial𝖯_\nu/\partial v_{\pm n}`$ gets contributions from at most two values of $`j`$. It is bounded by $`C(1+|v|_0)^{10B}\max|v|_{(n')}`$ with an absolute constant $`C`$ and the maximum over the modes $`n'`$ of the block which contains $`n`$ and of its two neighbours. If $`n`$ and $`n'`$ belong to neighbouring blocks or to the same block, then $`n\le4Ln'`$: for $`n=n(i)`$, $`n'=n(i')`$ with $`i'\ge jL`$, $`i<(j+2)L`$ the quotient $`\frac{2i+1}{2i'+1}`$ is $`\le4L`$ for $`j=0`$ and $`\le3`$ for $`j\ge1`$. Each $`n'`$ is used for at most $`3L`$ modes $`n`$. Hence
```math
|𝖷_{𝖯_\nu}(v)|_p\le C\,(1+|v|_0)^{10B_\nu}(4L_\nu)^{p+1/2}(3L_\nu)^{1/2}\,|v|_p ,
```
and the sums over $`j`$ converge uniformly on bounded sets of the complex space $`h^p`$, by the same argument as above. Since $`\sum_\nu a_\nu(1+R)^{10B_\nu+2}(4L_\nu)^{p+1}<\infty`$ for all $`R`$ and $`p`$, the series $`\sum a_\nu𝖯_\nu`$ and $`\sum a_\nu𝖷_{𝖯_\nu}`$ converge uniformly on bounded sets, in the complex spaces, too. This proves the first two claims. The last one follows from (43.3) with $`k=0`$ and $`k=1`$. $`\square`$

*(F1) and (F2).* In 35.3 these properties of $`F=𝖯\circ\Psi`$ are derived from the properties 1.–4. of $`\Psi`$ in 35.1 and from the statements of Lemma 35.1. Lemma 43.2 contains the same statements for the present $`𝖯`$. So $`F`$ satisfies (F1) and (F2), and (35.7) holds: $`\partial_x\nabla F(u)=d\Psi(u)^{-1}𝖷_{𝖯}(\Psi(u))`$. As in 35.3, along the solutions $`|\dot I_n|=\varepsilon|\partial𝖯/\partial\varphi_n|\le\varepsilon|v|_0\,|𝖷_{𝖯}(v)|_0`$. By Lemma 43.2 the right side is at most $`\varepsilon`$ times a constant which depends only on $`|v|_0=\|u\|_0`$, and $`\|u\|_0`$ is constant by (F2). So comments 1 and 2 in 33.3 hold for the present $`F`$.

*Invariant subspaces.* We fix $`\nu`$ and $`m\ge1`$, and let
```math
E=\bigcup_{j=0}^mS(D_j)\cup\bigcup_{j=0}^{m+1}S(Y_j)\cup\{b_m\}\qquad(43.7)
```
with the sets of the chain $`\nu`$. The space $`h_E`$ of all $`v`$ with $`v_{\pm n}=0`$ for $`n\notin E`$ is invariant for the Hamiltonian $`H_K(I)+\varepsilon𝖯(v)`$, and on $`h_E`$
```math
-𝖯=a_\nu\Big\{\sum_{j< m}I_{S(D_j)}I_{S(D_{j+1})}^2\cos(d_j-2d_{j+1})+I_{b_m}I_{S(Y_{m+1})}\cos y_{m+1}+\sum_{j=0}^mI_{S(D_j)}I_{S(Y_j)}^2I_{S(Y_{j+1})}^2\big[1-(1-\cos A_j)(1-\cos B_j)\big]\Big\}.\qquad(43.8)
```
Indeed, every monomial of $`𝖯`$ whose modes are not all in $`E`$ contains at least two factors $`\zeta_n,\bar\zeta_n`$ with $`n\notin E`$, so its gradient vanishes on $`h_E`$. For the monomials of the other chains this is clear. For $`\mathrm{Re}\,\zeta^{D_j-2D_{j+1}}`$, $`j\ge m`$, take $`n\in S(D_{j+1})`$; for $`I_{b_j}\,\mathrm{Re}\,\zeta^{Y_{j+1}}`$, $`j\ne m`$, take $`n=b_j`$; for the monomials of $`R_j`$, $`j\ge m+1`$, take $`n\in S(D_j)`$.

---

*Section 44, the frequencies of the KdV equation (Proposition 44.3: an estimate for their differences of high order which is uniform in the number of open gaps; Lemma 44.4: the integral $`𝒥_2`$ as a function of the actions), is in [NOTE-PART-8-2.md](NOTE-PART-8-2.md).*

---

## 45. Proof of Theorem 16

Let $`p\ge2`$ be an integer. We use the notation (44.13), and $`a=a_\nu`$ is the coefficient in (43.5). $`C`$ denotes constants which depend only on $`p`$. First $`\kappa\le\kappa_p`$ is fixed, where $`\kappa_p\le\kappa_1`$ depends only on $`p`$ and will be determined in the proof. Then "small $`\varepsilon`$" means $`0<\varepsilon\le\varepsilon_0(p,\kappa)`$. $`\ell=\log\frac1\varepsilon`$.

### 45.1 Parameters

```math
\rho=\ell^{-M},\quad𝗎=\frac{a\varepsilon}{24B}\kappa^{3B-2}\rho^{3B},\quad𝗐=\frac{a\varepsilon}{24B}\kappa^{5B-2}\rho^{5B},\quad\Lambda=9^{5B}(\kappa\rho)^{-5B},\qquad(45.1)
```
and $`m\ge1`$ is the smallest integer with $`2^m\ge c_*^{-1}\ell^{15}\Lambda^2𝗐^{-1/2}`$ ($`c_*`$ from (A4) in 34.1), $`K=m+2`$. For fixed $`p`$ and $`\kappa`$ all quantities in (45.1) are powers of $`\ell`$ up to constant factors, and up to a factor $`\varepsilon`$ in $`𝗎`$ and $`𝗐`$. So $`m\le\frac1{2\log2}\,\ell+C'\log\ell`$ with some $`C'`$ which depends on $`p`$ and $`\kappa`$, and $`\frac1{2\log2}<0.73`$. For small $`\varepsilon`$
```math
K\le\ell,\qquad\rho_j\ge\rho\ (0\le j\le m+1),\qquad K\Lambda𝗎\,\rho^{-2}\le\varepsilon^{1/2},\qquad K^{2p+2}\rho\le\ell^{-1}.\qquad(45.2)
```

Let $`E`$ be the set (43.7) with this $`m`$. Let
```math
J_n^0=6\rho_j\ \ (n\in S(D_j),\ j\le m,\ \text{or}\ n\in S(Y_j),\ j\le m+1),\qquad J^0_{b_m}=\rho .
```
We write the points of $`ℝ^{2m+3}`$ as in 34.1: $`P=(P_{d_0},\dots,P_{d_m},P_{y_0},\dots,P_{y_{m+1}})`$. For an index $`k=d_j`$ or $`k=y_j`$ let $`\rho_k=\rho_j`$. Let
```math
\Delta(P)=\sum_{j=0}^mP_{d_j}D_j+\sum_{j=0}^{m+1}P_{y_j}Y_j ,\qquad|\Delta(P)|^2=4B|P|^2 .
```

### 45.2 Slow variables

Consider a solution in $`h_E`$ of the system with the Hamiltonian $`H_K(I)+\varepsilon𝖯`$ with $`I_n>0`$ for $`n\in E`$. Let
```math
I_n=\kappa J_n,\qquad\vartheta_n=\varphi_n+(2\pi n)^3t,\qquad\sigma=24B\kappa\,t .
```
All exponents $`k`$ in $`𝖯`$ satisfy $`\sum n^3k_n=0`$ by (43.3). So $`k\cdot\varphi=k\cdot\vartheta`$, and (35.1), (36.4) give as in 36.4
```math
\frac{d\vartheta}{d\sigma}=\frac{\partialℋ}{\partial J},\quad\frac{dJ}{d\sigma}=-\frac{\partialℋ}{\partial\vartheta},\qquadℋ(J,\vartheta)=\frac{|J|^2}{8B}-\frac{V_3(\kappa J)+\varepsilon\,𝖯(\kappa J,\vartheta)}{24B\,\kappa^2}.\qquad(45.3)
```
(For example $`\frac{d\vartheta_n}{d\sigma}=\frac1{24B\kappa}(6I_n-\partial_{I_n}(V_3+\varepsilon𝖯))`$.) $`ℋ`$ depends on $`\vartheta`$ only through $`d_j=D_j\cdot\vartheta`$ and $`y_j=Y_j\cdot\vartheta`$. So the affine space $`\{J^0+\Delta(P)\}`$ is invariant, and with $`J=J^0+\Delta(P)`$ and $`X=(d_0,\dots,d_m,y_0,\dots,y_{m+1})`$
```math
\frac{dP}{d\sigma}=-\partial_Xℋ,\qquad\frac{dX}{d\sigma}=\partial_Pℋ,\qquadℋ=ℋ(J^0+\Delta(P),X).\qquad(45.4)
```
Since $`J^0`$ is constant on the supports and $`\sum_n(D_j)_n=\sum_n(Y_j)_n=0`$, $`J^0\perp\Delta(P)`$ and $`\frac{|J|^2}{8B}=\frac{|J^0|^2}{8B}+\frac12|P|^2`$.

*Truncation.* In contrast to Part 6 we truncate in the variables $`P`$. Let $`\Upsilon_0\in C^\infty(ℝ)`$ have bounded derivatives, $`|\Upsilon_0|\le\frac32`$, and $`\Upsilon_0(r)=r`$ for $`|r|\le1.1`$. Let
```math
\tilde P_k=\rho_k\,\Upsilon_0(P_k/\rho_k),\qquad\tilde J(P)=J^0+\Delta(\tilde P).
```
Since the components of $`D_j,Y_j`$ are $`\pm2`$,
```math
3\rho_j\le\tilde J_n(P)\le9\rho_j\qquad(n\in S(D_j)\cup S(Y_j)),\qquad\tilde J_{b_m}=\rho\le\rho_m .\qquad(45.5)
```
We replace $`J`$ by $`\tilde J(P)`$ in $`V_3`$ and $`𝖯`$, but not in $`|J|^2`$, and subtract the constant which makes the value at $`(P,X)=(0,0)`$ zero. By (43.8) this gives a Hamiltonian $`𝖧(P,X)=𝗁(P)-V(P,X)`$ of the form (34.2) with
```math
\begin{gathered}U_j=\tfrac{a\varepsilon}{24B}\kappa^{3B-2}\tilde J_{S(D_j)}\tilde J_{S(D_{j+1})}^2\ (j< m),\qquad U_m=\tfrac{a\varepsilon}{24B}\kappa^{B-1}\rho\,\tilde J_{S(Y_{m+1})},\qquad W_j=\tfrac{a\varepsilon}{24B}\kappa^{5B-2}\tilde J_{S(D_j)}\tilde J_{S(Y_j)}^2\tilde J_{S(Y_{j+1})}^2,\\ 𝗁(P)=\tfrac12|P|^2-\frac{V_3(\kappa\tilde J(P))-V_3(\kappa J^0)}{24B\,\kappa^2}+\sum_{j=0}^m\big[U_j(P)-U_j(0)+W_j(P)-W_j(0)\big].\end{gathered}\qquad(45.6)
```
As long as $`|P_k|\le1.1\,\rho_k`$ for all $`k`$, (45.4) and (34.3) are the same equations.

### 45.3 The hypotheses of Proposition 34.1

(A1). By (45.5) and $`\rho_j\ge\rho`$ all factors $`\tilde J_n`$ in (45.6) are between $`\rho`$ and $`9`$. So $`U_j\ge𝗎`$ for $`j<m`$, $`U_m\ge\frac{a\varepsilon}{24B}\kappa^{B-1}\rho^{B+1}\ge𝗎`$ and $`W_j\ge𝗐`$. In the other direction $`U_j\le9^{3B}\rho^{-3B}𝗎`$, $`U_m\le9^B\kappa^{-(2B-1)}\rho^{-(3B-1)}𝗎`$ and $`W_j\le9^{5B}\rho^{-5B}𝗐`$. These are $`\le\Lambda𝗎`$, $`\Lambda𝗎`$, $`\Lambda𝗐`$.

(A2). *The contribution of $`V_3`$.* By (45.5) $`I=\kappa\tilde J(P)`$ satisfies (44.14) for every $`P`$, and $`|\tilde J(P)|\le C`$ in $`\ell^2`$. We choose $`\kappa_p`$ so small that $`\kappa|\tilde J(P)|\le r_0`$ for all $`P`$ and all $`\kappa\le\kappa_p`$. So (44.1) can be used, and the function $`\Phi_3(P)=V_3(\kappa\tilde J(P))/(24B\kappa^2)`$ is smooth on $`ℝ^{2m+3}`$. It satisfies $`|\Phi_3|\le C\kappa`$ by (44.1). Let $`S_k=D_j`$ for $`k=d_j`$ and $`S_k=Y_j`$ for $`k=y_j`$. Then
```math
\frac{\partial\Phi_3}{\partial P_k}=\frac{S_k\cdot\partial V_3(\kappa\tilde J)}{24B\,\kappa}\,\Upsilon_0'\Big(\frac{P_k}{\rho_k}\Big),\qquad\frac{\partial^2\Phi_3}{\partial P_k\partial P_l}=\frac{S_k\cdot\partial^2V_3(\kappa\tilde J)S_l}{24B}\,\Upsilon_0'\Big(\frac{P_k}{\rho_k}\Big)\Upsilon_0'\Big(\frac{P_l}{\rho_l}\Big)+\delta_{kl}\,\frac{S_k\cdot\partial V_3(\kappa\tilde J)}{24B\,\kappa\,\rho_k}\,\Upsilon_0''\Big(\frac{P_k}{\rho_k}\Big).
```
By Proposition 44.3 the first derivative is bounded by $`C\kappa^{1/2}\rho_k`$. This is the point where the proposition is used; the bound contains the factor $`\rho_k`$. The second derivative is the sum of two matrices. The first one has an operator norm $`\le C\|\partial^2V_3(\kappa\tilde J)\|\le C\kappa`$, because $`\pi\mapsto\sum_k\pi_kS_k`$ is $`\sqrt{4B}`$ times an isometry. The second one is diagonal, with entries $`\le C\kappa^{-1}\rho_k^{-1}\kappa^{3/2}\rho_k=C\kappa^{1/2}`$.

*The contribution of $`U_j`$ and $`W_j`$.* Each $`\tilde J_n`$ depends on one component of $`P`$ only; its first derivative is bounded by $`C`$ and its second one by $`C\rho^{-1}`$, and $`\tilde J_n\ge3\rho`$ on the supports. So
```math
|\partial_PU_j|\le C\rho^{-1}U_j,\quad|\partial_P^2U_j|\le C\rho^{-2}U_j,\quad|\partial_PW_j|\le C\rho^{-1}W_j,\quad|\partial_P^2W_j|\le C\rho^{-2}W_j.\qquad(45.7)
```
Hence the contributions of these functions to $`𝖧`$ and to its first two derivatives in $`P`$ are at most $`CK\Lambda𝗎\rho^{-2}\le C\varepsilon^{1/2}`$. Together:
```math
\Big|\frac{\partial𝗁}{\partial P_k}-P_k\Big|\le C\kappa^{1/2}\rho_k+C\varepsilon^{1/2},\qquad\|\partial_P^2𝖧-\mathrm{Id}\|\le C\kappa^{1/2}+C\varepsilon^{1/2},\qquad\big|𝗁-\tfrac12|P|^2\big|\le C\kappa+C\varepsilon^{1/2},\qquad(45.8)
```
and $`|𝖧-\frac12|P|^2|`$ and $`|\partial_P𝖧-P|`$ (Euclidean norm) are bounded by $`C\kappa^{1/2}+C\varepsilon^{1/2}`$, since $`\sum_k\rho_k^2\le C`$. So we can choose $`\kappa_p`$, depending only on $`p`$, such that (A2) holds for $`\kappa\le\kappa_p`$ and small $`\varepsilon`$, and such that also
```math
\Big|\frac{\partial𝗁}{\partial P_k}-P_k\Big|\le\frac{\rho_k}{200}+C\varepsilon^{1/2}\le\frac{\rho_k}{100}.\qquad(45.9)
```

(A3). By (45.7) $`|\partial_PV|\le C\rho^{-1}V`$, and $`V\le6K\Lambda𝗎`$. So $`|\partial_PV|^2\le C\rho^{-2}K\Lambda𝗎V\le C\varepsilon^{1/2}V`$.

(A4). $`r_e=(𝗐/𝗎)^{1/4}=(\kappa\rho)^{B/2}\le\ell^{-2}\le\frac1{20K}`$ for small $`\varepsilon`$. $`K\Lambda𝗎`$ and $`K\Lambda\sqrt{𝗐}`$ are $`\varepsilon`$ and $`\varepsilon^{1/2}`$ up to factors which are bounded by powers of $`\ell`$. The last condition follows from the choice of $`m`$ and $`K\le\ell`$.

### 45.4 The orbit, norm, actions, and time

Let $`(P,X)(\sigma)`$, $`0\le\sigma\le\sigma_1\le4\pi4^m`$, be the solution of Proposition 34.1. For small $`\varepsilon`$ we have $`\delta_*\le\frac\rho{100}`$. Since $`\nabla𝗁(P_i)=\mu_iv_i`$, (34.4) and (45.9) give for every component $`k`$
```math
|P_k(\sigma)-\mu_i(v_i)_k|\le0.02\,\rho_k\qquad(\tau_i\le\sigma\le\tau_{i+1},\ 0\le i\le N).\qquad(45.10)
```
The components of $`v_i`$ are $`2^{-j}\le\rho_j`$ and $`\theta_j(x_i)\le2^{-j}\le\rho_j`$, and $`0.70\le\mu_i\le1.02`$ (Section 34.2). So $`|P_k(\sigma)|\le1.04\,\rho_k`$, and the truncation is not active near the orbit: $`\tilde J=J=J^0+\Delta(P)`$, and $`(P,X)(\sigma)`$ is a solution of (45.4). As in 36.6 we get from it, with $`T_\varepsilon=\frac{\sigma_1}{24B\kappa}`$, a solution $`v(t)\in h_E`$, $`0\le t\le T_\varepsilon`$, of the system with the Hamiltonian $`H_K(I)+\varepsilon𝖯`$ with $`I_n(t)=\kappa J_n(24B\kappa t)`$, and $`u^\varepsilon(t)=\Psi^{-1}(v(t))`$ is a solution of (33.2) in $`C^\infty([0,T_\varepsilon]\times𝕋)`$. The curve in 34.6 starts at $`g_0+\xi_0=0`$, so $`X(0)=0`$, and we can choose $`\vartheta(0)=0`$, i.e.
```math
\varphi_n=0\quad(n\in E)\qquad\text{at }t=0.\qquad(45.11)
```

*Norm.* By (45.5) $`J_n\le9\rho_{j(n)}`$, and (44.17) gives $`|v(t)|_p\le C\kappa^{1/2}`$ and $`\|u^\varepsilon(t)\|_p\le C_p\kappa^{1/2}`$. This is the first part of (i).

*Actions.* By 34.1 and 36.7 $`v_0=(2^{-j};0)`$ and $`v_N=(2^{-j};\frac12,\frac12,0,\dots,0)`$ (first the components $`d_j`$, then the components $`y_j`$). By (45.10) with $`\rho_0=1`$ $`|P_{y_0}(0)|\le0.02`$ and $`P_{y_0}(\sigma_1)\ge0.70\cdot\frac12-0.02=0.33`$. For $`n\in S(Y_0)`$ $`J_n=6\pm2P_{y_0}`$, so $`I_n`$ changes by at least $`0.62\,\kappa`$. By (43.2) $`S(Y_0)=\{n_\nu(i):B\le i<2B\}=𝒩_p`$. This proves (ii).

*Time.* By the choice of $`m`$ $`\ 4^m\le4c_*^{-2}\ell^{30}\Lambda^4𝗐^{-1}`$. Hence with a constant $`C'`$ which depends on $`p`$ and $`\kappa`$
```math
T_\varepsilon\le\frac{4\pi4^m}{24B\kappa}\le C'\varepsilon^{-1}\ell^{30}\rho^{-20B-5B}=C'\varepsilon^{-1}\ell^{30+25BM}\le\varepsilon^{-1}\ell^{C(p)}
```
for small $`\varepsilon`$, because $`25BM+31=C(p)`$. This is (42.2).

### 45.5 The change of $`𝒥_2`$

Lemma 44.4 applies to $`u^\varepsilon(t)`$ for all $`t`$. By (43.3) with $`k=5\le r`$ the sum $`\sum(2\pi n)^5I_n=\kappa\sum(2\pi n)^5(J^0+\Delta(P))_n`$ is constant along the solution, and $`\frac12\int u^2dx=𝒥_0`$ is constant by (F2). Moreover, by (43.3) with $`k=2`$
```math
\sum_nn^2J_n^2=\sum_nn^2(J_n^0)^2+4\sum_{j=0}^mN(D_j)P_{d_j}^2+4\sum_{j=0}^{m+1}N(Y_j)P_{y_j}^2,\qquad N(S)=\sum_{n\in\,\mathrm{supp}\,S}n^2 ;
```
the mixed terms vanish, because $`J^0`$ is constant on the supports. So (44.26) gives
```math
𝒥_2(u^\varepsilon(T_\varepsilon))-𝒥_2(u^\varepsilon(0))=-160\,\pi^2\kappa^2\Big[\sum_jN(D_j)P_{d_j}^2+\sum_jN(Y_j)P_{y_j}^2\Big]_{\sigma=0}^{\sigma=\sigma_1}+O(\kappa^{5/2}).\qquad(45.12)
```
We compute the bracket up to $`O(\kappa^{1/2})`$ for small $`\varepsilon`$. By (34.4), (45.8) and $`\nabla𝗁(P_i)=\mu_iv_i`$ we have $`|P_k-\mu_i(v_i)_k|\le C\kappa^{1/2}\rho_k+\rho`$ for small $`\varepsilon`$, with $`i=0`$ at $`\sigma=0`$ and $`i=N`$ at $`\sigma=\sigma_1`$. Since $`N(D_j),N(Y_j)\le C(j+1)^2`$, $`|P_k|,|(v_i)_k|\le2\rho_k`$, $`\sum_j(j+1)^2\rho_j^2\le C`$ and $`\rho K^3\to0`$ as $`\varepsilon\to0`$, we may replace $`P_k`$ by $`\mu_i(v_i)_k`$. By (45.8) and $`𝗁(P_i)=\frac12`$ we have $`|P_i|=1+O(\kappa^{1/2})`$ and $`\mu_i|v_i|=|\nabla𝗁(P_i)|=1+O(\kappa^{1/2})`$ for small $`\varepsilon`$, and $`|v_0|^2\to\frac43`$, $`|v_N|^2\to\frac{11}6`$ as $`\varepsilon\to0`$. So $`\mu_0^2=\frac34+O(\kappa^{1/2})`$, $`\mu_N^2=\frac6{11}+O(\kappa^{1/2})`$ for small $`\varepsilon`$, and the bracket in (45.12) is
```math
\tfrac6{11}\cdot\tfrac14\big(N(Y_0)+N(Y_1)\big)-\big(\tfrac34-\tfrac6{11}\big)\sum_{j=0}^m4^{-j}N(D_j)+O(\kappa^{1/2})=\tfrac6{44}\big(N(Y_0)+N(Y_1)\big)-\tfrac9{44}\sum_{j=0}^m4^{-j}N(D_j)+O(\kappa^{1/2}).
```
Let $`Q=4^\nu L^2B`$. For $`n=n(jL+a)\in S(D_j)`$ we have $`n\le2^\nu(2jL+2B-1)\le2^\nu(2j+1)L`$, so $`N(D_j)\le(2j+1)^2Q`$, and $`\sum_{j\ge0}4^{-j}(2j+1)^2=\frac{164}{27}`$. The mean value of $`2i+1`$ over $`B\le i<2B`$ is $`3B`$, and over $`L+B\le i<L+2B`$ it is $`2L+3B`$. As the mean value of the squares is at least the square of the mean value, and $`\frac{3B}L\ge1.48`$ for $`B\ge64`$,
```math
N(Y_0)+N(Y_1)\ge4^\nu B\big[(3B)^2+(2L+3B)^2\big]\ge\big(1.48^2+3.48^2\big)Q\ge14\,Q .
```
So the bracket is at least $`\big(\frac{84}{44}-\frac9{44}\cdot\frac{164}{27}\big)Q+O(\kappa^{1/2})=\frac23Q+O(\kappa^{1/2})`$. Here $`Q\ge10^6`$ depends only on $`p`$. By (45.12) the difference is $`\le-1000\,Q\kappa^2+C\kappa^{5/2}\le-\kappa^2`$, if $`\kappa_p`$ is small enough. This proves (iii).

### 45.6 The limit of the initial values

Let $`p`$ and $`\kappa`$ be fixed and $`\varepsilon\to0`$. Then $`m\to\infty`$. We consider $`ℝ^{2m+3}`$ as the subspace of $`\ell^2`$, with the indices $`k=d_j,y_j`$, $`j\ge0`$, of all sequences with $`P_{d_j}=0`$ for $`j>m`$ and $`P_{y_j}=0`$ for $`j>m+1`$.

*The limit of $`𝗁`$.* For $`P\in\ell^2`$ let $`\tilde P_k=\rho_k\Upsilon_0(P_k/\rho_k)`$ and let $`\tilde J^\infty(P)`$ be the sequence $`6\rho_j+(\Delta(\tilde P))_n`$ for $`n\in S(D_j)\cup S(Y_j)`$, $`j\ge0`$, and $`0`$ for all other modes. This is a bounded and Lipschitz continuous map from $`\ell^2`$ to $`\ell^2`$. Let
```math
𝗁_\infty(P)=\tfrac12|P|^2-\frac{V_3(\kappa\tilde J^\infty(P))-V_3(\kappa\tilde J^\infty(0))}{24B\kappa^2}.
```
For $`P\inℝ^{2m+3}`$ we have $`|\tilde J(P)-\tilde J^\infty(P)|\le C\big(\sum_{j>m}\rho_j^2\big)^{1/2}+\rho`$. The contribution of the functions $`U_j`$ and $`W_j`$ to $`𝗁`$ is at most $`C\varepsilon^{1/2}`$, see the line before (45.8). So by (44.1) $`\eta_\varepsilon:=\sup_{P\inℝ^{2m+3}}|𝗁(P)-𝗁_\infty(P)|\to0`$ as $`\varepsilon\to0`$, for fixed $`\kappa`$. By (A2) $`𝗁`$ satisfies on $`ℝ^{2m+3}`$
```math
𝗁\big(\tfrac{P+P'}2\big)\le\tfrac12𝗁(P)+\tfrac12𝗁(P')-\tfrac{0.99}8|P-P'|^2,\qquad|𝗁(P)-𝗁(P')|\le2|P-P'|\ \ (|P|,|P'|\le1.9).\qquad(45.13)
```
For $`\varepsilon\to0`$ we get the same inequalities for $`𝗁_\infty`$ and $`P,P'`$ with finitely many components, and by continuity for all $`P,P'\in\ell^2`$. Moreover $`|𝗁_\infty-\frac12|P|^2|\le\frac1{100}`$.

*Convergence of $`P_0`$.* Let $`\omega\in\ell^2`$ have the components $`\omega_{d_j}=2^{-j}`$, $`\omega_{y_j}=0`$. Then $`P\cdot v_0=P\cdot\omega`$ for $`P\inℝ^{2m+3}`$. The set $`\{𝗁_\infty\le\frac12\}\subset\ell^2`$ is closed, convex and bounded. So there is a point $`P^*`$ of this set at which $`P\cdot\omega`$ is maximal. We show that the points $`P_0=P_0(\varepsilon)`$ of 34.1, at which $`P\cdot v_0`$ is maximal on $`\{𝗁\le\frac12\}`$, converge to $`P^*`$ in $`\ell^2`$. Let $`P^{*m}`$ be the orthogonal projection of $`P^*`$ to $`ℝ^{2m+3}`$. Then $`𝗁(P^{*m})\le\frac12+\eta_\varepsilon'`$ with $`0\le\eta'_\varepsilon\to0`$. As $`𝗁`$ is convex and $`𝗁(0)=0`$, $`𝗁(sP^{*m})\le\frac12`$ for $`s=(1+2\eta_\varepsilon')^{-1}`$. Hence $`P_0\cdot\omega\ge sP^{*m}\cdot\omega\to P^*\cdot\omega`$. In the same way $`P':=s'P_0`$ with $`s'=(1+2\eta_\varepsilon)^{-1}`$ satisfies $`𝗁_\infty(P')\le\frac12`$. Let $`q=0.12\,|P'-P^*|^2\le0.5`$ and $`Z=\frac12(P'+P^*)`$. By (45.13) $`𝗁_\infty(Z)\le\frac12-q`$ and $`𝗁_\infty(Z+\frac q2\frac\omega{|\omega|})\le\frac12`$. So $`P^*\cdot\omega\ge Z\cdot\omega+\frac q2|\omega|=\frac12(s'P_0+P^*)\cdot\omega+\frac q2|\omega|`$, i.e. $`q|\omega|\le P^*\cdot\omega-s'P_0\cdot\omega`$, and the upper limit of the right side is $`\le0`$. So $`q\to0`$ and $`P_0\to P^*`$.

*Convergence of the initial values.* By (34.4) $`|P(0)-P_0|\le\delta_*\to0`$. So $`P(0)\to P^*`$, and for every fixed $`n\in S(D_j)\cup S(Y_j)`$, $`j\ge0`$, $`I_n(u^\varepsilon(0))=\kappa(J^0+\Delta(P(0)))_n`$ converges to $`I_n^*:=\kappa(6\rho_j+\Delta(P^*)_n)`$. For $`n\notin\bigcup_j(S(D_j)\cup S(Y_j))`$ let $`I_n^*=0`$. Let $`v^*\in h^p`$ be the sequence with $`v_n^*=\sqrt{2I_n^*}`$, $`v_{-n}^*=0`$. By (45.11) $`\Psi(u^\varepsilon(0))`$ has the components $`\sqrt{2I_n(u^\varepsilon(0))}`$ and $`0`$. Therefore
```math
|\Psi(u^\varepsilon(0))-v^*|_p^2=\sum_n(2\pi n)^{2p+1}\big(\sqrt{2I_n(u^\varepsilon(0))}-\sqrt{2I_n^*}\big)^2 .
```
The terms with $`n\ne b_m`$ tend to $`0`$, and they are bounded by $`C(2\pi n)^{2p+1}\kappa\rho_{j(n)}`$, which is summable by (44.16). The term with $`n=b_m`$ is $`\le CK^{2p+1}\kappa\rho\to0`$. So $`\Psi(u^\varepsilon(0))\to v^*`$ in $`h^p`$, and $`u^\varepsilon(0)\to u_0^*:=\Psi^{-1}(v^*)`$ in $`H^p`$. This completes the proof of Theorem 16. $`\square`$

---

## 46. What this settles, what remains open, and credits

### 46.1 Settled

1. For the perturbed KdV equation (33.2) with analytic functionals $`F`$, the class of equation (4.1) in [HK], a stability theorem for all such $`F`$ and for times $`\varepsilon^{-1-b}`$, which is uniform for all smooth data in a given ball of $`H^p`$ around $`0`$, is impossible for the actions and for $`𝒥_2`$, even in the sense of $`o(1)`$ as $`\varepsilon\to0`$. One fixed $`F`$ is a counterexample for all $`p\ge2`$, all $`b>0`$ and all balls around $`0`$. (For an abstract Hamiltonian system with a strictly convex integrable part, which does not come from KdV, the loss of stability for times $`\varepsilon^{-1-b}`$ is proved by another method in `INDEPENDENT-PROOF-LOSS-OF-STABILITY.md`.) This is a stronger answer to Problem 4.18 of [HK], for this class, than that of Part 6. (The solutions are small. So they lie in the region in which [HK], Section 4.6, suggest a stability of Nekhoroshev type, "at least for initial data in a neighborhood of the origin".) Nothing is said here about a stability which is uniform only on sets of data which are bounded in every $`H^p`$ (46.2, item 2).
2. For the functional $`F`$ of Theorem 16 there are solutions as in Kuksin's Problem 7.6 (diffusion), with $`𝒥_2`$ in the place of $`H_j`$, with $`\delta=\kappa^2`$ and $`T_\varepsilon\le\varepsilon^{-1}(\log\frac1\varepsilon)^{C(p)}`$. Problem 7.6 itself concerns local perturbations and is not decided (46.2, item 1). The trivial time $`\varepsilon^{-1}`$ is optimal up to powers of $`\log\frac1\varepsilon`$ also for changes of a fixed size.

### 46.2 Not settled

1. *Local perturbations.* For $`F(u)=\int f(x,u)dx`$ we prove here neither stability nor instability beyond the trivial time for all smooth data. (For stability with a change $`o(1)`$ up to times $`T(\varepsilon)/\varepsilon`$ with some $`T(\varepsilon)\to\infty`$ see now Part 10B, `NOTE-PART-10B.md`. For all smooth data and times $`\varepsilon^{-1-b}`$, $`b>0`$, we know neither stability nor instability.) This is the class of Kuksin's Problems 7.5 and 7.6; both remain open. The reason is that of 38.2, item 1: in the Birkhoff coordinates a local functional is a series which contains all monomials with coefficients which we cannot choose.
2. *Solutions which are bounded in all* $`H^p`$, uniformly in $`\varepsilon`$ (42.2, comment 4). They are not treated in this part. With the present method one would need cells of growing length, with growing numbers of vanishing moments. Then the numbers $`|D_j|^2`$ are not equal, the kinetic energy in 45.2 is $`\frac12\sum_kc_kP_k^2`$ with different $`c_k`$, and Section 34 has to be changed. This is carried out in Part 9, `NOTE-PART-9.md`, for another functional.
3. *A fixed initial value, or generic initial values, for $`\varepsilon\to0`$.*
4. *Large solutions.* $`\kappa`$ is small; so nothing is said about solutions which stay away from $`0`$.
5. *The defocusing cubic NLS* (42.2, comment 7).
6. *The power of the logarithm and the size of $`\varepsilon_0`$.* No effort was made to make $`C(p)`$ small; $`C(2)=11231`$. Because of the factors $`a_\nu`$ in (43.5) and of this power, $`\varepsilon_0(p,\kappa)`$ is extremely small. The theorem is a statement about $`\varepsilon\to0`$.

### 46.3 Credits

*Used from others:* the Birkhoff coordinates for KdV ([HK], Theorem 3.2, attributed there to T. Kappeler and co-authors); the form of the KdV Hamiltonian near $`0`$ (36.4); the analyticity of $`H^*`$ on $`\ell^2`$, the formula (W4) and the properties of the quasi-momentum ([KMMT], Theorems 1.1 and 2.3, Section 4; the authors write there that their formula for $`H^*`$ was inspired by the paper [KK] of E. Korotyaev and S. Kuksin, which uses conformal mappings). Proposition 34.1 is that of Part 6; for the sources of the variational method see 38.3 and Section 17 of Part 3 (`NOTE-PART-3.md`).

*Classical:* the identity in Lemma 43.1(a) (E. Prouhet; Thue–Morse sequence). As far as we know, formulas which express the KdV frequencies by an Abelian differential of the second kind on the spectral curve are classical, too, and the function $`ℰ`$ in 44.3 is the integral of such a differential. They are attributed to A. R. Its and V. B. Matveev in [KST], Remark 1.2 (we did not open the original paper). A formula for $`\partial H^*/\partial I_n`$ by contour integrals with the quasi-momentum is Lemma 3.2 of [KMo]; it is, in other notation, the last formula in the proof of Lemma 44.1, $`-48\sum k\int v^2\dot v\,d\lambda`$. We prove (44.5), because we need this form of the formula. (44.28) is Lemma 4.11 of [KMo], and the terms of (44.26) are those of Theorem D.1(ii) there; the short proofs are included for completeness. (W3), (44.3) and (W4) are also in [KK], (2.25), (2.14) and Lemma 4.1. We do not claim that (44.5) and (44.28) are new.

*Idea.* The step from Part 6 to the present result (actions $`\kappa\max(2^{-j},(j+1)^{-s})`$ with a fixed $`\kappa`$, and a truncation in the variables $`P`$) was sketched, for $`p=2`$ and with the vectors of Part 6, by another AI agent, who read Sections 33 and 35 to 38 of Part 6 for the author. The sketch names an estimate of the type (44.15) as the missing part, and for larger $`p`$ vectors with more vanishing moments. The Thue–Morse vectors, the infinitely many chains, by which $`F`$ does not depend on $`p`$, and the contents of Section 44 are not in that sketch.

*Not in contradiction:* the KAM theorem ([HK], Theorem 4.1) has a fixed number $`n`$ of open gaps and $`\varepsilon<\varepsilon_0(n)`$; here the number of open gaps grows like $`\log\frac1\varepsilon`$. The averaging theorems ([HK], Section 4) concern typical data and times $`T_0/\varepsilon`$. Huang's theorem quoted in 38.3 (G. Huang, *Long-time stability of KdV actions near finite-gap tori under Hamiltonian perturbations*, arXiv:2610.34601v3 (17 December 2026), Theorem 2.2 and Corollary 7.5) concerns a fixed finite set $`A`$ of open gaps and times $`T_0/\varepsilon`$, and its bound contains the square of the initial size of the other modes. For the solutions of Theorem 16 and a fixed $`A`$ this size does not tend to $`0`$ with $`\varepsilon`$, because the initial values converge to a function with infinitely many open gaps. Moreover the times in the construction satisfy $`\varepsilon T_\varepsilon\to\infty`$. (For small $`\varepsilon`$ we have $`\varepsilon T_\varepsilon\ge\ell^{30}`$: the curve in 34.6 leads from $`g_0=0`$ to $`g_{N+1}`$, so $`d_0`$ grows by $`2\pi2^m(N+1)\ge\pi4^m`$, with a speed $`\le1.02`$ by (A2) and $`𝖧=\frac12`$. So $`\sigma_1\ge3\cdot4^m`$, and $`4^m\ge\ell^{30}𝗐^{-1}\ge\ell^{30}\frac{24B}\varepsilon`$ by the choice of $`m`$ in 45.1.) (The reason given in 38.3, that the solutions tend to $`0`$, does not apply here.)

### 46.4 Exact claims and delicate steps

*Claims.* Theorem 16, Corollary 16.1, Lemma 44.1, Proposition 44.3, Lemma 44.4. No computer-assisted step. The script `check8.py` (folder `checks/part-8`) tests (43.3), (W3), (W4), (44.5), (44.15) for shorter vectors, (44.28) and the numbers in 45.5; it is not needed for the proof.

*Delicate steps.*

1. *Proposition 44.3 with the factor $`\rho_j`$.* The bound (44.1) alone gives $`|D_j\cdot\partial V_3|\le C\kappa^2`$ without this factor. Then the correction of the momentum in the $`j`$-th block could exceed the actions there, which are of size $`\kappa\rho_j`$. The factor is also needed for the second derivative of the truncated $`V_3`$.
2. *The two conditions on $`M`$.* $`\sum j^{2p+1}\rho_j<\infty`$ needs $`M>2p+2`$, and Step 6 needs $`M\le r+2`$. So $`r\ge2p+1`$.
3. *Lemma 44.1.* The variation is taken at fixed $`\lambda`$, not at fixed $`z`$. The endpoint $`z=0`$ and the point $`z=\infty`$ do not contribute, because $`z\dot w`$ is analytic at $`0`$ and $`G\dot wz=O(z^{-3})`$. The normalization of $`ℰ`$ at infinity is that of $`w^3`$.
4. *Step 4 in 44.5.* The terms $`-3\pi n\langle v^2\rangle_n`$ and $`\frac34I_n`$, both of the size $`I_n`$, cancel up to $`O(\kappa^{1/2}I_n)`$; this is the reason for the splitting of $`\partial H^*/\partial I_n`$ into $`-6I_n`$ and $`\partial V_3/\partial I_n`$. The vectors $`D_j`$ are not needed for this.
5. *Step 6 in 44.5.* $`G_<\circ\psi`$ is one function for all modes of the support. It is evaluated at the points $`\pi n`$, which form an arithmetic progression; the midpoints $`c_n`$ of the gaps do not.
6. *Truncation in $`P`$.* With the truncation of Part 6 (in each $`J_n`$ separately) the derivatives of $`V_3(\kappa\tilde J)`$ in $`P_k`$ are not multiples of $`S_k\cdot\partial V_3`$, and Proposition 44.3 could not be used.
7. *Order of the choices.* First $`p`$, then $`\kappa\le\kappa_p`$, then $`\varepsilon\le\varepsilon_0(p,\kappa)`$. The constants $`C`$ in (45.8) do not depend on $`\kappa`$, $`\varepsilon`$ and $`m`$.

### References

* [HK] G. Huang, S. Kuksin, *The KdV equation under periodic boundary conditions and its perturbations*, arXiv:1309.1597v2 (Nonlinearity 27 (2014), no. 9, R61–R88, https://doi.org/10.1088/0951-7715/27/9/R61). Read: Sections 1, 3.2, 3.3, 3.6, 4 (beginning), 4.1, 4.4 (partly), 4.5 (partly), 4.6.
* [K] S. B. Kuksin, *Fifteen years of KAM for PDE*, preprint, ETH Zürich 2002, https://doi.org/10.3929/ethz-a-004447062; published in: Geometry, Topology, and Mathematical Physics, Amer. Math. Soc. Transl. (2) 212 (2004), 237–258, https://doi.org/10.1090/trans2/212/12. Read: Example 4.2 and Problems 7.5, 7.6, in excerpts from the preprint.
* [KMMT] T. Kappeler, A. Maspero, J.-C. Molnar, P. Topalov, *On the convexity of the KdV Hamiltonian*, Comm. Math. Phys. 346 (2016), no. 1, 191–236, https://doi.org/10.1007/s00220-015-2563-x, arXiv:1502.05857v1. Read: Sections 1, 2, 4 of the arXiv version; the numbers of theorems and formulas are those of this version.
* [KK] E. Korotyaev, S. Kuksin, *KdV Hamiltonian as function of actions*, J. Dyn. Control Syst. 22 (2016), no. 4, 661–682, https://doi.org/10.1007/s10883-015-9289-0, arXiv:1110.4475v1. Read: formulas (2.14), (2.25) and Lemma 4.1 of the arXiv version; the numbers are those of this version. It is named in [KMMT] as the source of the idea for the formula for $`H^*`$.
* [KST] T. Kappeler, B. Schaad, P. Topalov, *Qualitative features of periodic solutions of KdV*, Comm. Partial Differential Equations 38 (2013), no. 9, 1626–1673, https://doi.org/10.1080/03605302.2013.814141, arXiv:1110.0455v4. Read: Remark 1.2 of the arXiv version.
* [KMo] T. Kappeler, J.-C. Molnar, *On the wellposedness of the KdV/KdV2 equations and their frequency maps*, Ann. Inst. H. Poincaré C Anal. Non Linéaire 35 (2018), no. 1, 101–160, https://doi.org/10.1016/j.anihpc.2017.03.003; arXiv:1605.06690v1, with the title *On the extension of the frequency maps of the KdV and the KdV2 equations*. Read: Lemma 3.2, Lemma 4.11 and Theorem D.1 of the arXiv version; the numbers are those of this version.
* [KKr] T. Kappeler, J. Kramer, *On number theoretic properties of the KdV frequencies*, Oper. Matrices 18 (2024), no. 3, 641–663, https://doi.org/10.7153/oam-2024-18-38. Read: Section 2.
