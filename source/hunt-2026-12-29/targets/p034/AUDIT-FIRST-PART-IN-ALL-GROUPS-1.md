*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-FIRST-PART-IN-ALL-GROUPS.md`: Sections 0, 2 and 3, that is, the setting and the quoted theorems, the projection inequality for two sets, and Theorem 1. The verdict is VALID: no gap and no wrong step. The findings F1 to F4 (wording) and F5 (a remark on Section 7) are carried out in the published version. Section 5 contains a second proof of Proposition 4, with an explicit construction in place of Lemmas 2 and 3 and with vectors in place of operators; it was written with knowledge of the text. The same agent wrote `AUDIT-QUESTION-Q-1.md`. The programs and their outputs are in `checks/first-part-in-all-groups-1/`. sha256 of the original report: 56c3e37e0c4bc987b2be942080f13c499bd399020e27f586240d3e396852b181.*

# Audit of `NOTE-FIRST-PART-IN-ALL-GROUPS.md` (first report): Sections 0, 2 and 3 (the new weight, Proposition 4, Theorem 1)

31 December 2026. Written by an AI agent. No human has checked this report.

**Object.** The audited version of `NOTE-FIRST-PART-IN-ALL-GROUPS.md`, 57140 bytes, sha256 `44bd1e4fd023928dd12cc18d5605583c747c304ced3365ae8582ff35acd11da3` (checked). My part is Sections 0, 2 and 3, with the statement of Theorem 1 in Section 1.

**What I did.** I read the whole text, and my part line by line, twice. I derived every step of my part again (Section 4 below). I found a second proof of Proposition 4: it constructs spaces $`W'\subset W`$ with all properties of Lemmas 2 and 3 explicitly and uses no compactness, no derivative of $`J`$ and no operators (Section 5). I computed three examples by hand (Section 6) and wrote four programs, one of them in exact arithmetic (Section 7). I did not look for any other report on the text.

**Result.** I found no gap and no wrong step. Theorem 1 is proved, with $`C_1=3000`$, if Theorem Q of [Q] and Proposition C (a) of [SF] are taken as given. There are five small remarks (Section 2), mostly on the wording; no proof has to be changed.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Section 0: definitions, the two quotations, (0.4) | VALID |
| (2.1)–(2.4) | VALID |
| Lemma 1 | VALID |
| Lemma 2 (a)–(d) | VALID |
| Lemma 3, (2.5) and (2.6) | VALID |
| Remark after Lemma 3 (the supremum need not be attained) | VALID |
| Proposition 4, (2.7) and (2.8) | VALID |
| Remark on subgroups after Proposition 4 | VALID |
| Section 3 and Theorem 1, with $`C_1=3000`$ | VALID |
| **The part as a whole** | **VALID** |

## 2. Findings

None of them is serious.

**F1 (wording).** *Section 1, after Theorem 1:* "It is a special case of Proposition 4 in Section 2.4". This is not exact. Proposition 4 contains neither $`c`$ nor $`q(T)`$, and its error term is $`3\gamma`$. Theorem 1 follows from it by a choice of $`S'`$ and $`S`$ which needs Lemma 1 and (0.4). *Corrected text:* "It follows from Proposition 4 in Section 2.4, which holds for arbitrary sets $`S'\subset S`$ of characters, by a suitable choice of these sets (Section 3)."

**F2 (convention).** *(1.1), (2.7) and part (i) of the proof of Proposition 4:* $`k`$ can be $`0`$, and $`k\log k`$ is not defined there. *Add after (1.1):* "(with $`0\log0=0`$)". The inequality $`k\log k\le k\log\rho(y)`$ in (i) is then right at all points.

**F3 (dependence).** *Section 1, "The function $`k`$ depends on $`\nu`$, $`T`$ and $`c`$, but not on $`a`$".* This is right. In Section 4 the theorem is used for $`T=\mathrm{Act}(M)`$, which is defined by means of $`\nu=\nu^M`$. The theorem allows this, because it holds for all pairs $`\nu,T`$; one sentence would help the reader. *Add (optional):* "The set $`T`$ may depend on $`\nu`$."

**F4 (trivial case).** *Part (iv) of the proof of Proposition 4:* (2.1) is stated for spaces $`\ne\{0\}`$, but $`R=0`$ is possible, for instance for $`S=S'`$. Then $`𝒦_R=0`$ and both estimates are trivial. A half sentence is enough: "(if $`R=0`$, there is nothing to prove)".

**F5 (for information).** *Section 7, "Prescribed diagonals":* "the sets $`\{\rho=\mathrm{const}\}`$ in (2.6) should be unions of the pieces of the so-called principal partition. I have not checked these last two statements in detail". Sections 5.1 to 5.4 below prove a statement of this kind: $`\rho`$ is determined by $`\nu`$ and $`S'`$, and the sets $`\{\rho=\mathrm{const}\}`$ are unions of the pieces $`Y_i`$ of a chain which is defined by the rank function $`X\mapsto\dim(\mathrm{span}(S')|_X)`$. I did not compare this with the definitions in the literature. The text does not need it.

## 3. Answers to seven groups of questions

**(a) (2.1)–(2.3), Lemma 1, the value $`-\infty`$.** Right. $`J(W)<\infty`$ always, because of $`𝒦_W(x,x)\le1/\nu(x)`$. $`J(W)=-\infty`$ if and only if there is a point at which all functions of $`W`$ vanish. For $`W=w\,\mathrm{span}(S)`$ this is impossible, since $`𝒦_W(x,x)\ge w(x)^2/\int w^2d\nu`$. So the value $`-\infty`$ could occur only for the limit spaces, and there Lemma 2 (a) and (b) exclude it. The order of the indices in (2.3) is right.

**(b) Lemma 2.** All points are proved: compactness of the set of projections, $`\dim W'=|S'|`$ (trace), $`\rho>0`$, (c) and (d). $`J(e^\varphi W')\le\Theta(S')`$ is proved **for all** $`\varphi`$, and the proof does not use that $`W'`$ is of the form $`w\,\mathrm{span}(S')`$. The reason is short: multiplication by $`e^\varphi`$ maps the family $`\{w\,\mathrm{span}(S')\}`$ onto itself and is an invertible linear map, so it also maps the limits of such spaces to limits of such spaces. The text proves the continuity with bases and Gram matrices, correctly.

**(c) Lemma 3.** The derivative is right. The derivative of $`(𝒢_t^{-1})_{ji}`$ at $`0`$ is $`-2\int\varphi f_j\overline{f_i}\,d\nu`$, and $`\sum_{i,j}f_i(x)\overline{f_i(y)}\;\overline{f_j(x)}f_j(y)=|𝒦'(x,y)|^2`$. The factor $`2`$ occurs in both terms and does not matter. $`\rho_t(x)`$ is a real analytic function of $`t`$ (the Gram matrix is positive definite for every $`t`$), and $`\rho_0>0`$; so $`J(e^{t\varphi}W')`$ is differentiable at $`0`$. (2.5) follows because $`\varphi`$ is arbitrary and $`\nu(y)>0`$. (2.6) needs no connectedness of the Markov chain: it is an identity for a sum of squares.

**(d) Proposition 4.** Every point is right: $`k`$ is symmetric (by (2.6)), $`k\le\rho(y)`$ and the entropy bound, $`\eta P'=P'\eta`$, (2.9), $`hP'=PhP'`$, the trace in (iii), the two estimates in (iv), $`2/\log2=2.8854<3`$. *$`T`$ may depend on $`\nu`$:* $`\nu`$ is fixed in the whole of Sections 2 and 3. *$`k`$ and $`T`$:* in Proposition 4 $`k`$ is chosen before $`T`$ and $`a`$; it depends on $`\nu`$ and $`S'`$ (and on the choice of a subsequence, in which $`S`$ enters). In Theorem 1 it depends on $`T`$ and $`c`$ through $`S'`$ and $`S`$. It never depends on $`a`$.

**(e) Section 3.** All numbers are right: $`\log_2(2\cdot10^4)=14.2877`$; $`2+14.3-1=15.3`$; $`2/\log2<2.9`$; $`15.3/\log2+2.9=24.973\ldots<26`$; $`97\cdot26=2522`$; $`\gamma\le0.2522\,c<c/3`$, so $`3\gamma\le0.7566\,c`$; $`2522<3000`$. The telescoping sum is right; $`\Theta(\{0\})=0`$ by Lemma 1, and only $`\Theta(\{0\})\ge0`$ is needed. It does not matter whether $`0\in T`$, because $`q(T\cup\{0\})=q(T)`$, $`(T\cup\{0\})_0=T_0`$, and (2.8) is applied to $`T\cup\{0\}`$. The case $`q(T)=0`$ is treated correctly ($`k=1`$, entropy $`0`$).

**(f) The two remarks** are right (Sections 4.4 and 4.6). In [BE], Section 2.3, $`\nu_2(\{(x,x')\})=\nu(x)\nu(x')/\nu([x])`$ for $`x'\in[x]`$; this is $`k\,\nu\otimes\nu`$. The sentence on connected groups after Lemma 3 agrees with the proof of Lemma 4 in [SF].

**(g)** Second derivations: Section 5 (general case, without operators) and Section 6.3 ($`\nu`$ uniform on a coset plus another part, by Fourier series). Own programs: Section 7.

## 4. Derivation of Sections 0, 2 and 3 in my own words

### 4.1. Section 0

$`q(T)=0`$ means that no $`\{t\}`$, $`t\in T`$, is quasi-independent, that is, $`T\subset\{0\}`$; this is also right for elements of order $`2`$, because $`n_t\in\{-1,0,1\}`$ and $`\pm t\ne0`$. $`X(0)=|A|/K=d`$, $`|X|\le d`$, $`\int X=0`$ because of $`0\notin A`$, and $`F`$ is convex with $`F(0)=F'(0)=0`$. The two quotations agree with the sources, with the same hypotheses: $`T`$ is finite, the group is arbitrary, $`q(T)\ge1`$ in Theorem Q, and $`u\ge1`$ is an integer. They give $`\log|uqT_0|\le(1+\lceil\log_2u\rceil)\log|qT_0|\le97(1+\lceil\log_2u\rceil)q`$, which is (0.4). In Section 3 they are used for a finite subset $`T`$ of the finite group $`\Gamma`$ with $`q\ge1`$ and the integer $`u\ge1`$.

### 4.2. Kernels and Lemma 1

For $`f\in W`$ we have $`f(x)=\langle f,k_x\rangle`$ with $`k_x=𝒦_W(\cdot,x)\in W`$. So $`\langle k_y,k_x\rangle=𝒦_W(x,y)`$ and $`\|k_x\|^2=𝒦_W(x,x)`$, and (2.1) and (2.2) follow. For (2.3) one applies the right side to $`h_l`$ and gets $`\sum_{i,j}(𝒢^{-1})_{ji}h_i\langle h_l,h_j\rangle=\sum_i(𝒢𝒢^{-1})_{li}h_i=h_l`$; functions orthogonal to $`W`$ are mapped to $`0`$.

*Lemma 1.* A character in $`S'`$ has norm $`1`$ and modulus $`1`$, so $`𝒦_{\mathrm{span}(S')}(x,x)\ge1`$ and $`\Theta(S')\ge0`$. A larger space has a larger kernel on the diagonal. By Jensen $`J(w\,\mathrm{span}(S))\le\log\int𝒦(x,x)\,d\nu=\log|S|`$.

### 4.3. Lemma 2

Take $`w_n`$ with $`J(w_n\,\mathrm{span}(S'))\to\Theta(S')`$ and a subsequence for which the projections $`P_n'`$ and $`P_n`$ (for $`S'`$ and $`S`$, with the same $`w_n`$) converge. A limit of orthogonal projections is an orthogonal projection, the traces converge, and $`P_nP_n'=P_n'`$ passes to the limit. As $`\nu>0`$ on a finite set, the kernels converge at all points.

(a) If $`\rho(x_0)=0`$, then $`J(W_n')\le\nu(x_0)\log𝒦_{W_n'}(x_0,x_0)+\sum_{x\ne x_0}\nu(x)\log\frac1{\nu(x)}\to-\infty`$, but the limit is $`\Theta(S')\ge0`$. So $`\rho>0`$ and $`J(W')=\Theta(S')`$. (b) $`𝒦_W\ge\rho>0`$ on the diagonal, so $`J(W)=\lim J(W_n)\le\Theta(S)`$. (c) $`\chi w_n\,\mathrm{span}(S')=w_n\,\mathrm{span}(S'+\chi)\subset w_n\,\mathrm{span}(S)`$ is an identity between projections and passes to the limit. (d) If $`f_i`$ is an orthonormal basis of $`W'`$, then $`P_n'f_i\to f_i`$. For large $`n`$ these functions are a basis of $`W_n'`$, and by (2.3) the kernels of $`e^\varphi W_n'=(e^\varphi w_n)\,\mathrm{span}(S')`$ converge to the kernel of $`e^\varphi W'`$, which is positive on the diagonal. So $`J(e^\varphi W')=\lim J(e^\varphi W_n')\le\Theta(S')`$.

### 4.4. Lemma 3 and the remark

By Lemma 2 (a) and (d) the function $`t\mapsto J(e^{t\varphi}W')`$ has its maximum at $`t=0`$. Its derivative there is $`2\int\varphi\,d\nu-2\iint\varphi(y)|𝒦'(x,y)|^2\rho(x)^{-1}d\nu\,d\nu`$ (see (c) above). So (2.5) holds. With $`v=1/\rho`$, (2.1) and (2.5) give
```math
\iint|𝒦'(x,y)|^2(v(x)-v(y))^2\,d\nu\,d\nu=2\int v\,d\nu-2\int v\,d\nu=0,
```
and this is (2.6). The comment on the Markov chain is right.

*Remark after Lemma 3.* If the supremum were attained for $`W=w\,\mathrm{span}\{0,\chi\}`$ on $`ℤ/3`$, the proof of Lemma 3 would apply to $`W`$. $`\rho`$ is not constant, because the constant would be $`2`$, but $`\rho(x_0)\le1/\nu(x_0)<2`$. Three points in at least two level sets: one level set is a single point $`x_1`$. By (2.6) $`1_{\{x_1\}}\in W`$. This function has two zeros, but $`w(\alpha+\beta\chi)\ne0`$ has at most one, because $`\chi`$ is injective. This is a contradiction.

### 4.5. Proposition 4

*(i)* By (2.6) $`\rho(x)=\rho(y)`$ where $`k\ne0`$, so $`k`$ is symmetric. $`\int k(x,y)\,d\nu(y)=1`$ by (2.1), and $`k(x,y)\le\rho(y)`$. Hence $`\iint k\log k\le\iint k(x,y)\log\rho(y)=\int\log\rho\,d\nu=\Theta(S')\le\log|S'|`$.

*(ii)* $`\eta P'=P'\eta`$ is (2.6), and (2.9) is $`\iint|b(x)|^2\rho(x)^{-1}|𝒦'(x,y)|^2d\nu\,d\nu=\int|b|^2d\nu`$. Let $`h=\Pi_Ta`$. Since $`S'+\chi\subset S`$ for $`\chi\in T`$, Lemma 2 (c) and linearity give $`hW'\subset W`$, so $`h\eta P'=hP'\eta=PhP'\eta=Ph\eta P'`$. As $`\|h\|^2=\langle a,h\rangle`$,
```math
\|h\|^2=\langle a\eta P',Ph\eta P'\rangle_{HS}=\langle Pa\eta P',h\eta P'\rangle_{HS}\le\|Pa\eta P'\|_{HS}\,\|h\| .
```
With $`P=P'+R`$ and $`P'R=0`$ this is (2.10).

*(iii)* $`(P'a\eta P')(P'a\eta P')^*=P'aP'\bar a\eta^2P'`$, because $`\eta`$ commutes with $`P'`$ and $`\bar a`$. Its trace is $`\iint a(x)𝒦'(x,y)\bar a(y)\rho(y)^{-1}𝒦'(y,x)\,d\nu\,d\nu=\iint k(x,y)a(x)\overline{a(y)}\,d\nu\,d\nu`$. By the symmetry of $`k`$ this is the integral in (2.8).

*(iv)* $`𝒦_R(x,x)=\rho r`$. On $`E=\{r\le1\}`$ one drops $`P'`$ on the right: $`\|R1_Ea\eta\|_{HS}^2=\int_E𝒦_R(y,y)|a(y)|^2\rho(y)^{-1}d\nu\le\int_Er\,d\nu`$. On $`E^c`$ one drops $`R`$ on the left and uses (2.9): the result is at most $`\nu(E^c)`$. Together $`\|Ra\eta P'\|_{HS}^2\le2\int\min(r,1)\,d\nu\le\frac2{\log2}\int\log(1+r)\,d\nu=\frac2{\log2}(J(W)-J(W'))\le\frac2{\log2}\gamma`$, by Lemma 2 (a) and (b).

### 4.6. The remark on subgroups

For $`S'=S=V`$ and the weight $`w`$ the kernel on the diagonal is $`w(x)^2/\int_{[x]}w^2d\nu`$. By Jensen on each coset $`C`$ of $`V^\perp`$ its logarithm has the integral $`\le\sum_C\nu(C)\log\frac1{\nu(C)}`$, with equality for $`w=1`$. So $`\rho(x)=1/\nu([x])`$ and $`k(x,y)=1/\nu([x])`$ for $`y\in[x]`$. For $`T=V`$ both sides of (2.8) are $`\sum_C\nu(C)^{-1}|\int_Ca\,d\nu|^2`$.

### 4.7. Section 3

Let $`q\ge1`$, $`L=\log\frac2c\ge\log2`$ and $`u=\lceil10^4L/c\rceil\le2\cdot10^4L/c`$. With $`\log_2L\le L/\log2`$ and $`\log_2\frac1c=\frac L{\log2}-1`$ one gets $`1+\lceil\log_2u\rceil\le15.3+2.9L\le26L`$, and so $`\log|uqT_0|\le2522Lq`$. The numbers $`\Theta(jT_0)`$, $`0\le j\le uq`$, are nondecreasing and lie in $`[0,2522Lq]`$. So one of the $`uq`$ increments is at most $`2522L/u\le0.2522c`$. With this $`j`$, $`S'=jT_0`$ and $`S=(j+1)T_0`$, we have $`S'+(T\cup\{0\})\subset S`$. Proposition 4 for $`T\cup\{0\}`$ gives (1.2) with the error $`3\gamma<c`$, and the entropy is at most $`\log|S'|\le2522Lq`$.

$`u`$, $`j`$, $`S'`$, $`S`$ are chosen in this order after $`\nu,T,c`$; no constant is used before it is chosen. The group enters nowhere, only $`q(T)`$ and $`c`$.

## 5. A second proof: Lemmas 2 and 3 by an explicit construction, and Proposition 4 with vectors in place of operators

Let $`S'\subset\Gamma`$ be nonempty, $`n=|S'|`$. For $`X\subset G`$ let $`r(X)`$ be the dimension of the space of the restrictions of the functions in $`\mathrm{span}(S')`$ to $`X`$. So $`r(\emptyset)=0`$, $`r(X)\ge1`$ for $`X\ne\emptyset`$, and $`r(G)=n`$.

**5.1. A chain of sets.** Let $`X_0=\emptyset`$. If $`X_{i-1}\ne G`$, let $`\lambda_i`$ be the minimum of $`(r(X)-r(X_{i-1}))/\nu(X\setminus X_{i-1})`$ over all $`X\supsetneq X_{i-1}`$, and let $`X_i`$ be a minimiser which is minimal with respect to inclusion. Let $`Y_i=X_i\setminus X_{i-1}`$ and $`d_i=r(X_i)-r(X_{i-1})=\lambda_i\nu(Y_i)`$. The chain ends with $`X_l=G`$. We have $`\lambda_1>0`$, and $`\lambda_{i+1}\ge\lambda_i`$: the quotient for $`X_{i+1}`$ over $`X_{i-1}`$ is at least $`\lambda_i`$, and it is a weighted mean of $`\lambda_i`$ and $`\lambda_{i+1}`$. Put $`\Theta^*=\sum_i\nu(Y_i)\log\lambda_i`$.

**5.2. Upper bound: $`J(w\,\mathrm{span}(S'))\le\Theta^*`$ for all $`w>0`$.** Let $`W=w\,\mathrm{span}(S')`$ and $`\tau(X)=\int_X𝒦_W(x,x)\,d\nu=\|1_XP_W\|_{HS}^2`$. The norm of $`1_XP_W`$ is at most $`1`$ and its rank is $`r(X)`$; so $`\tau(X)\le r(X)`$, and $`\tau(G)=n`$. From $`\log s\le s-1`$ with $`s=𝒦_W(x,x)/\lambda_i`$ on $`Y_i`$ and from $`\nu(Y_i)=d_i/\lambda_i`$ we get, by partial summation,
```math
J(W)-\Theta^*\le\sum_i\frac{\tau(Y_i)-d_i}{\lambda_i}=\sum_{i< l}\bigl(\tau(X_i)-r(X_i)\bigr)\Bigl(\frac1{\lambda_i}-\frac1{\lambda_{i+1}}\Bigr)\le0 .
```
The same is true for limits $`W`$ of such spaces, and then equality holds only if $`𝒦_W(x,x)=\lambda_i`$ on $`Y_i`$ for all $`i`$.

**5.3. Weights on one level.** Let $`V_i`$ be the space of the restrictions to $`Y_i`$ of those $`p\in\mathrm{span}(S')`$ which vanish on $`X_{i-1}`$. Then $`\dim V_i=d_i`$, and for $`X\subset Y_i`$ the restrictions of $`V_i`$ to $`X`$ have the dimension $`r_i(X)=r(X_{i-1}\cup X)-r(X_{i-1})`$. By the choice of $`X_i`$, $`r_i(X)>\lambda_i\nu(X)`$ for $`\emptyset\ne X\subsetneq Y_i`$. Let $`u_x\inℂ^{d_i}`$ be the vector of the values at $`x`$ of a basis of $`V_i`$, and for $`t\inℝ^{Y_i}`$ let
```math
M(t)=\sum_{x\in Y_i}e^{t_x}u_xu_x^*,\qquad\Phi(t)=\log\det M(t)-\lambda_i\sum_{x\in Y_i}\nu(x)t_x .
```
By Cauchy–Binet $`\det M(t)\ge c_0\max_B\exp\sum_{x\in B}t_x`$ with $`c_0>0`$, where $`B`$ runs over the sets for which $`(u_x)_{x\in B}`$ is a basis. Let $`t_1\ge\dots\ge t_m`$ be the values in decreasing order, at the points $`x_1,\dots,x_m`$. The greedy basis has $`r_i(\{x_1,\dots,x_j\})`$ elements among the first $`j`$ points. By partial summation, and since $`d_i=\lambda_i\nu(Y_i)`$,
```math
\Phi(t)\ge\log c_0+\sum_{j< m}(t_j-t_{j+1})\bigl(r_i(\{x_1,\dots,x_j\})-\lambda_i\nu(\{x_1,\dots,x_j\})\bigr)\ge\log c_0+\varepsilon(t_1-t_m),\qquad\varepsilon>0 .
```
$`\Phi`$ does not change if a constant is added to $`t`$. So $`\Phi`$ has a minimum. There $`e^{t_x}u_x^*M(t)^{-1}u_x=\lambda_i\nu(x)`$ for all $`x\in Y_i`$. With $`w(x)^2=e^{t_x}/\nu(x)`$ this says that the kernel of $`wV_i\subset L^2(Y_i,\nu)`$ is equal to $`\lambda_i`$ on the diagonal.

**5.4. The spaces $`W'`$ and $`W`$.** Let $`w`$ be the weight on $`G`$ which is given on each $`Y_i`$ by 5.3, and let $`w_N=N^{l-i}w`$ on $`Y_i`$. If $`p\in\mathrm{span}(S')`$ vanishes on $`X_{i-1}`$, but not on all of $`Y_i`$, then $`N^{-(l-i)}w_Np\to1_{Y_i}wp`$ for $`N\to\infty`$. With a basis of $`\mathrm{span}(S')`$ which is adapted to the flag of the spaces $`\{p:p=0\text{ on }X_{i-1}\}`$ it follows that $`w_N\,\mathrm{span}(S')\to W'=\bigoplus_iwV_i`$. In the same way $`w_N\,\mathrm{span}(S)\to W=\bigoplus_iwV_i^S`$ for $`S\supset S'`$, where $`V_i^S`$ is formed with $`\mathrm{span}(S)`$ and the *same* sets $`X_i`$. So:

* $`\rho=𝒦_{W'}(x,x)=\lambda_i`$ on $`Y_i`$, $`J(W')=\Theta^*`$, and with 5.2 $`\Theta(S')=\Theta^*=J(W')`$;
* $`W'\subset W`$ and $`J(W)=\lim J(w_N\,\mathrm{span}(S))\le\Theta(S)`$;
* if $`S'+\chi\subset S`$, then $`\chi W'\subset W`$, because $`\chi p`$ vanishes where $`p`$ vanishes;
* $`𝒦'(x,y)=0`$ if $`x,y`$ lie in different $`Y_i`$; so (2.6) is clear, and (2.5) is $`\lambda_i^{-1}\int_{Y_i}|𝒦'(x,y)|^2d\nu(x)=1`$.

These are all properties of $`W'`$ and $`W`$ which are used in the proof of Proposition 4. By 5.2 every space $`W'`$ which is obtained as in the proof of Lemma 2 has the same $`\rho`$.

**5.5. (2.8) with vectors.** Let $`W'\subset W`$ have these properties (from 5.4 or from Lemmas 2 and 3), and let $`e_y(x)=𝒦'(x,y)\rho(y)^{-1/2}`$. Then $`e_y\in W'`$ and $`\|e_y\|=1`$, and by (2.5) $`\int|e_y(x)|^2d\nu(y)=1`$ for **every** $`x`$. So $`\int\langle b_1e_y,b_2e_y\rangle\,d\nu(y)=\langle b_1,b_2\rangle`$ for all functions $`b_1,b_2`$. For $`h=\Pi_Ta`$ we have $`he_y\in W`$, and
```math
\|h\|^2=\langle a,h\rangle=\int\langle P(ae_y),he_y\rangle\,d\nu(y)\le\Bigl(\int\|P(ae_y)\|^2d\nu(y)\Bigr)^{1/2}\|h\| .
```
Hence $`\|h\|^2\le\int\|P'(ae_y)\|^2d\nu(y)+\int\|R(ae_y)\|^2d\nu(y)`$.

*First integral.* $`\|P'(ae_y)\|^2=\iint\overline{a(x)}\,a(z)\,\overline{e_y(x)}\,e_y(z)\,𝒦'(x,z)\,d\nu(x)\,d\nu(z)`$. By (2.6) $`\int\overline{e_y(x)}e_y(z)\,d\nu(y)=\int𝒦'(z,y)𝒦'(y,x)\rho(y)^{-1}d\nu(y)=\rho(z)^{-1}𝒦'(z,x)`$. So the first integral is $`\iint k(x,z)\,\overline{a(x)}\,a(z)\,d\nu\,d\nu`$.

*Second integral.* Write $`a=a1_E+a1_{E^c}`$ with $`E=\{r\le1\}`$. The part with $`a1_{E^c}`$ is at most $`\int\|a1_{E^c}e_y\|^2d\nu(y)=\int_{E^c}|a|^2d\nu\le\nu(E^c)`$. For the other part let $`(g_l)`$ be an orthonormal basis of $`W\ominus W'`$ and $`b=a1_E`$. Then $`|\langle be_y,g_l\rangle|=\rho(y)^{-1/2}|(P'(\bar bg_l))(y)|`$. By (2.6) $`P'`$ commutes with the multiplication by $`\rho^{-1/2}`$; so
```math
\int\|R(be_y)\|^2d\nu(y)=\sum_l\|P'(\rho^{-1/2}\bar bg_l)\|^2\le\int|b|^2\frac{𝒦_R(x,x)}{\rho(x)}\,d\nu(x)\le\int_Er\,d\nu .
```
The rest is as in (iv). This gives (2.8) again.

**5.6. (2.5) and (2.6) once more, directly for the space $`W'`$ of Lemma 2.** *(2.5):* let $`\varphi=\varepsilon1_{\{y\}}`$ and $`s=e^{2\varepsilon}-1`$. By the formula for the inverse of a rank-one perturbation the kernel of $`e^\varphi W'`$ at $`(x,x)`$ is
```math
e^{2\varphi(x)}\Bigl(\rho(x)-\frac{s\,\nu(y)\,|𝒦'(x,y)|^2}{1+s\,\nu(y)\rho(y)}\Bigr).
```
So $`0\ge J(e^\varphi W')-J(W')=2\varepsilon\nu(y)\bigl(1-\int|𝒦'(x,y)|^2\rho(x)^{-1}d\nu(x)\bigr)+O(\varepsilon^2)`$ for $`\varepsilon`$ of both signs. *(2.6):* by (2.1), Cauchy–Schwarz and (2.5)
```math
\rho(y)^2=\Bigl(\int|𝒦'(x,y)|^2d\nu(x)\Bigr)^2\le\int\frac{|𝒦'(x,y)|^2}{\rho(x)}d\nu(x)\int|𝒦'(x,y)|^2\rho(x)\,d\nu(x)=\int|𝒦'(x,y)|^2\rho(x)\,d\nu(x).
```
Divide by $`\rho(y)`$ and integrate over $`y`$: by (2.5) both sides become $`\int\rho\,d\nu`$. So equality holds for every $`y`$. Hence $`\rho`$ is constant on $`\{x:𝒦'(x,y)\ne0\}`$, and $`y`$ belongs to this set.

## 6. Three examples by hand

**6.1. $`G=ℤ/2`$, $`\nu=(p,1-p)`$, $`S'=\{0\}`$, $`S=T=\Gamma`$.** $`k=1`$, $`\Theta(S')=0`$, $`\gamma=\Theta(S)=H(\nu)`$ (the entropy), and for $`a=(1,-1)`$ the difference $`\|\Pi_Ta\|^2-\iint k\,\bar a\,a`$ is $`4p(1-p)\le H(\nu)/\log2`$. For $`p\ge\frac12`$ we have $`2\int\min(r,1)\,d\nu=4(1-p)`$. So for $`p\to1`$ the factor $`2`$ in the estimate of (iv) by $`2\int\min(r,1)\,d\nu`$ cannot be improved.

**6.2. $`G=ℤ/3`$, $`\nu=(p,s,s)`$ with $`p>\frac12`$, $`S'=\{0,\chi\}`$, $`S=T=\Gamma`$.** This is the case of the remark after Lemma 3. The levels are $`\{x_0\}`$ and $`\{x_1,x_2\}`$, with $`\rho=\frac1p`$ and $`\rho=\frac1{2s}`$; $`\Theta(S')=p\log\frac1p+2s\log\frac1{2s}`$ and $`\gamma=2s\log2`$. For $`a=(1,1,-1)`$ the difference of $`\|\Pi_Ta\|^2=1`$ and $`\iint k\,\bar a\,a=p`$ is $`2s=\gamma/\log2`$. So the constant $`3`$ in (2.8) cannot be replaced by a number below $`1/\log2=1.44\dots`$ (this is not needed).

**6.3. An element of order 2, and $`\nu`$ uniform on a coset plus another part.** Let $`\sigma\in\Gamma`$ have the order $`2`$, $`H=\ker\sigma`$, and let $`\nu`$ have the mass $`p\ge\frac12`$, uniformly distributed on $`H`$, and the mass $`1-p`$, uniformly distributed on $`G\setminus H`$. For $`S\subset\Gamma`$ let $`V(S)`$ be the set of the cosets of $`\{0,\sigma\}`$ which meet $`S`$, and $`V_2(S)`$ the set of those which are contained in $`S`$; so $`|S|=|V(S)|+|V_2(S)|`$.

*$`\Theta`$.* By Jensen on $`H`$ and on $`G\setminus H`$, and by $`\tau(H)\le r(H)=|V(S)|`$ (5.2),
```math
\Theta(S)\le\max\Bigl\{p\log\frac xp+(1-p)\log\frac{|S|-x}{1-p}:\ 0< x<|S|,\ x\le|V(S)|\Bigr\}.
```
The weights which are constant on $`H`$ and on $`G\setminus H`$ show that this is an equality: for them the kernel on the diagonal is $`x/p`$ on $`H`$ and $`(|S|-x)/(1-p)`$ on $`G\setminus H`$ with $`x=|V_2(S)|+\theta\,(|V(S)|-|V_2(S)|)`$, and $`\theta`$ takes all values in $`(0,1)`$. So $`\Theta(S)=\log|S|`$ if $`p|S|\le|V(S)|`$, and $`\Theta(S)=p\log\frac{|V(S)|}p+(1-p)\log\frac{|V_2(S)|}{1-p}`$ if $`p|S|>|V(S)|`$. In the second case the supremum is not attained if $`V_2(S)\ne V(S)`$. In all cases $`\Theta(S)`$ is at least the second expression, if $`V_2(S)\ne\emptyset`$.

*(2.8) in the second case.* Let $`p|S'|>|V(S')|`$ and $`S'+T\subset S`$. Let $`U=V(S')`$, $`U_2=V_2(S')`$; these are sets of characters of $`H`$. In the limit $`\theta\to1`$ we get $`\rho=|U|/p`$ on $`H`$ and $`\rho=|U_2|/(1-p)`$ on $`G\setminus H`$; the first number is smaller than $`|S'|`$ and the second is larger. Moreover
```math
k(x,y)=\frac1{p\,|U|}\Bigl|\sum_{\chi\in U}\chi(x-y)\Bigr|^2\ (x,y\in H),\qquad k(x,y)=\frac1{(1-p)|U_2|}\Bigl|\sum_{\chi\in U_2}\chi(x-y)\Bigr|^2\ (x,y\notin H),
```
and $`k=0`$ otherwise. Let $`\alpha_\chi`$ and $`\beta_\chi`$ be the Fourier coefficients of $`a`$ on $`H`$ and on $`G\setminus H`$. Characters from different cosets of $`\{0,\sigma\}`$ are orthogonal in $`L^2(\nu)`$, and so $`\|\Pi_Ta\|^2\le\sum_{\chi\in V(T)}(p|\alpha_\chi|^2+(1-p)|\beta_\chi|^2)`$. Moreover
```math
\iint k\,\bar a\,a\,d\nu\,d\nu=\sum_\chi\Bigl(p\,\frac{|U\cap(U+\chi)|}{|U|}|\alpha_\chi|^2+(1-p)\frac{|U_2\cap(U_2+\chi)|}{|U_2|}|\beta_\chi|^2\Bigr).
```
For $`\chi\in V(T)`$ we have $`U+\chi\subset V(S)`$ and $`U_2+\chi\subset V_2(S)`$. With $`r_1=|V(S)|/|U|-1`$ and $`r_2=|V_2(S)|/|U_2|-1`$ and with $`\sum|\alpha_\chi|^2\le1`$, $`\sum|\beta_\chi|^2\le1`$ we get
```math
\|\Pi_Ta\|^2-\iint k\,\bar a\,a\,d\nu\,d\nu\le p\min(r_1,1)+(1-p)\min(r_2,1)\le\frac{p\log(1+r_1)+(1-p)\log(1+r_2)}{\log2}\le\frac\gamma{\log2}.
```
This is (2.8) with $`1/\log2`$ in place of $`3`$, by a direct computation with Fourier series.

## 7. Numerical tests

These tests are no part of a proof. The programs and their outputs are in `checks/first-part-in-all-groups-1/`.

1. `exact_blocks.py` (**exact arithmetic**, rational numbers and $`ℚ(i)`$). Groups $`(ℤ/2)^2`$, $`(ℤ/2)^3`$, $`(ℤ/2)^4`$, $`ℤ/4`$, $`ℤ/2\timesℤ/4`$, $`(ℤ/4)^2`$, $`(ℤ/2)^2\timesℤ/4`$; $`344`$ examples. The measure is built from the weights as in Section 5, so that everything is rational. $`\rho`$ has at least two values in $`276`$ examples; $`251`$ examples have an atom larger than $`1/|S'|`$ (the largest atom is $`100/107`$). (2.5), the symmetry of $`k`$, both marginals and $`k\le\rho`$ hold exactly. For $`232664`$ functions $`a`$ with values $`\pm1,\pm i`$ (in the groups with $`4`$ elements and in some of the examples with $`8`$ elements all such functions with $`a(0)=1`$; otherwise all functions with values $`\pm1`$, or functions found by an ascent) both sides of $`\|\Pi_Ta\|^2\le\iint k\,\bar a\,a+2\int\min(r,1)\,d\nu`$ were compared exactly: no violation. $`\Theta(S')`$ and $`\Theta(S)`$ were computed from the rank function of all subsets of $`G`$ (ranks modulo a large prime, exact fractions, logarithms with 40 digits; so these comparisons are up to $`10^{-35}`$): $`J(W')=\Theta(S')`$, $`J(W)\le\Theta(S)`$, the entropy of $`k`$ is at most $`\Theta(S')`$, and (2.8) holds.
2. `given_nu.py`. Here $`\nu`$ is given first: a large atom, or uniform on a coset plus a small part, or some masses multiplied by $`10^{-3}`$ or $`10^{-6}`$, or random. $`210`$ cases in $`11`$ groups with at most $`12`$ elements ($`ℤ/2\timesℤ/2`$, $`ℤ/4`$, $`ℤ/3`$, $`ℤ/6`$, $`(ℤ/2)^3`$, $`ℤ/2\timesℤ/4`$, $`ℤ/8`$, $`(ℤ/3)^2`$, $`ℤ/10`$, $`(ℤ/2)^2\timesℤ/3`$, $`ℤ/12`$).
   * *Direct maximisation of $`J(w\,\mathrm{span}(S'))`$ from random starts, without use of the structure:* the best value is never larger than $`\Theta^*`$ and is always within $`7\cdot10^{-13}`$ of it; at the end (2.5) and (2.6) hold up to $`6\cdot10^{-5}`$. This is a direct test of (2.6) for given $`\nu`$.
   * *50 digits:* the space $`W'`$ of 5.4 satisfies (2.5) up to $`10^{-38}`$; $`\Theta^*-J(w_N\,\mathrm{span}(S'))\le1.1\cdot10^{-23}`$ for $`N=10^{12}`$; $`J(W)\le\Theta(S)`$; (2.8) holds for the largest $`T`$ with $`S'+T\subset S`$, for $`T_0`$ and for $`T`$, with $`18900`$ starting functions $`a`$, each followed by an ascent. The largest value of $`(\|\Pi_Ta\|^2-\iint k\,\bar a\,a)/\gamma`$ is $`1.4427`$, which is $`1/\log2`$ to this accuracy; the text allows $`3`$.
   * The telescoping sum: $`\sum_j\bigl(\Theta((j+1)T_0)-\Theta(jT_0)\bigr)`$ is equal to the entropy of the masses of the cosets of $`\langle T\rangle^\perp`$ up to $`10^{-50}`$, as it should be by the remark on subgroups.
   * A first version of the direct maximisation, in double precision only, gave in one case a value above $`\Theta^*`$. The same weights evaluated with 50 digits gave a value below $`\Theta^*`$. It was a rounding error (weights that differ by a factor $`e^{77}`$). I changed the program; the final evaluation now has 170 digits.
3. `index2.py`: the formula for $`\Theta`$ in 6.3 agrees with the rank function in all $`320`$ cases ($`150`$ of them of the second kind), and so does the estimate in 6.3.
4. `small_checks.py`: the derivative in the proof of Lemma 3 for $`25`$ random subspaces (difference $`2\cdot10^{-24}`$), the rank-one formula in 5.6, the numbers of Section 3, and $`1+\lceil\log_2u\rceil\le26L`$ on a grid of values of $`c`$ (the largest quotient is $`0.78`$).
5. The author's program `t13_projection_inequality.py`: I ran it again; the output is the same as in `t13_output.txt` and agrees with Section 8 of the text.

## 8. What I did not check

* The proof of Theorem Q. It is taken as given; I checked the quotation and the use. Proposition C (a) is also taken as given; I followed its short proof in [SF], Section 5, once more, and it is right in all abelian groups, also with elements of order $`2`$.
* Section 1 except for Theorem 1, and Sections 4 to 8; they are the part of the other auditor. I read Sections 4 and 5.1 twice and followed every step. I found no error there, and Theorem 1 is used under its hypotheses: $`\nu^M`$ has full support, $`T=\mathrm{Act}(M)`$ is a set of characters of a finite group, and $`c\in(0,1)`$ does not depend on $`M`$. This is not a verdict.
* The literature in Section 7 and the question what is new.
