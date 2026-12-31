# Part 4, third file: the circle. Data $`\varepsilon v_0`$ with one fixed profile; entire data (Sections 21 and 22)

*This is the third of three files which are one text, Part 4 of the note. The first file, [`NOTE-PART-4.md`](NOTE-PART-4.md), contains the introduction, the results in dimension $`d`$ (Section 19), and Sections 23 to 25: what is settled and what is open, what is due to others, references, delicate steps. The second file, [`NOTE-PART-4-2.md`](NOTE-PART-4-2.md), contains the proofs in dimension $`d`$ (Section 20). They are not used here. The notation is that of Part 1 (`NOTE.md`, Section 0). Section 21 is audited in `AUDIT-PART-4-C.md`, Section 22 in `AUDIT-PART-4-B.md`; see the beginning of the first file. Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). The text is not refereed, and no human has checked it.*

## 21. Data $`\varepsilon v_0`$ with one fixed profile $`v_0`$ (dimension one)

### 21.1 The theorem

We return to $`d=1`$ and to the setting and notation of Part 1: $`\omega_n=n^2`$, $`H=H_\lambda+F`$, $`F\in𝒫(C_0)`$, $`ℛ_K`$ is the set of all integer vectors $`k`$ with finite support, $`|k|_1\le K`$ and $`\sum k_n=\sum nk_n=\sum n^2k_n=0`$. In Theorem 3 the unstable data depend on $`\varepsilon`$ not only through a factor (Correction T-1). Here we consider data $`\varepsilon v_0`$, where $`v_0`$ is fixed and $`\varepsilon\to0`$. So the threshold for $`\varepsilon`$ may depend on $`v_0`$.

**Definition.** Let $`K\inℕ`$ and let $`J\in\ell^2(ℤ)`$ be real. A number $`r>0`$ is called *$`K`$-good for* $`J`$ if there is a real $`J^*\in\ell^2(ℤ)`$ with
```math
|J-J^*|< r\qquad\text{and, for every }k\inℛ_K,\text{ either } k\cdot J^*=0\text{ or }|k\cdot J^*|>2Kr.\qquad(21.1)
```
Let $`𝒢`$ be the set of all $`v_0\in H^1(𝕋)`$ such that for every $`K\inℕ`$ there are arbitrarily small $`K`$-good numbers for $`J(v_0)=(|v_{0,n}|^2)_{n\inℤ}`$.

The set $`𝒢`$ does not depend on $`\lambda`$ and $`F`$. It depends only on the moduli $`|v_{0,n}|`$.

**Theorem 9.** *Let $`d=1`$, $`\lambda\ne0`$, $`C_0>0`$.*

*(a) Let $`v_0\in𝒢`$, and let $`v^{(\varepsilon)}\in H^1`$ with $`\|v^{(\varepsilon)}-v_0\|_1\to0`$ for $`\varepsilon\to0`$, for instance $`v^{(\varepsilon)}=v_0`$. Let $`u`$ be the solution with $`u(0)=\varepsilon v^{(\varepsilon)}`$. Then for every* $`M`$
```math
\sup_{|t|\le\varepsilon^{-M}}\ \varepsilon^{-2}\sum_n\langle n\rangle^2\big||u_n(t)|^2-|u_n(0)|^2\big|\ \longrightarrow\ 0\qquad(\varepsilon\to0),\qquad(21.2)
```
*uniformly for $`F\in𝒫(C_0)`$.*

*(b) $`𝒢`$ contains all trigonometric polynomials and all $`v_0`$ with $`\sum|v_{0,n}|e^{a|n|}<\infty`$ for all $`a>0`$ (entire functions). If $`X`$ is one of the spaces $`H^s(𝕋)`$, $`s\ge1`$, or $`\{v:\sum|v_n|e^{a|n|}<\infty\}`$, $`a>0`$, then $`𝒢\cap X`$ is a dense $`G_\delta`$ set in $`X`$.*

*(c) Let $`a>0`$ and let $`\mathrm w_0,\mathrm w_1,\dots`$ be positive numbers with $`\mathrm w_{m+1}\le e^{-a}\mathrm w_m`$. Let $`|v_{0,n}|^2=\mathrm w_{|n|}^2X_n`$, where the $`X_n\ge0`$, $`n\inℤ`$, are independent random variables which have densities bounded by one number $`D_0`$, with $`\inf_nP(X_n\le\delta)>0`$ for every $`\delta>0`$ and $`\sup_nEX_n^q<\infty`$ for some $`q>0`$; the phases of the $`v_{0,n}`$ are arbitrary. Then $`v_0\in𝒢`$ almost surely. In particular, for every $`a>0`$,*
```math
v_0(x)=\sum_ne^{-a|n|}g_n\,e^{inx},\qquad g_n\text{ independent standard complex Gaussian variables,}
```
*is almost surely in $`𝒢`$.*

*(d) $`𝒢`$ does not contain all analytic functions: $`v_0(x)=\sum_ne^{-a|n|}e^{inx}`$ is not in $`𝒢`$, for any $`a>0`$. Neither is $`\sum_n\langle n\rangle^{-s}e^{inx}`$, $`s>\frac32`$. If $`|v_{0,n}|^2=\langle n\rangle^{-2s}X_n`$ with $`s>\frac32`$ and with independent, identically distributed random variables $`X_n\ge0`$, $`0<EX_n^2<\infty`$, then $`v_0\notin𝒢`$ almost surely.*

*Comments.* 1. Let $`v_0`$ be a typical analytic function in the sense of (c). Then (21.2) holds for every $`M`$ and every $`F\in𝒫(C_0)`$, in particular for all local equations (0.3). For the function $`F`$ of Theorem 3 this is not uniform in the data: for every $`a>0`$ there are $`M`$ and $`C`$ such that for every small $`\varepsilon`$ some data with $`\sum|u_n(0)|e^{a|n|}\le C\varepsilon`$ violate it up to the time $`\varepsilon^{-M}`$.

2. The hypothesis $`v_0\in𝒢`$ cannot be omitted in (a). For fixed $`a`$ the functions $`u(0)/\varepsilon`$ of Theorem 3 lie in a compact subset of $`H^1`$. So there are an analytic function $`v_0`$, a sequence $`\varepsilon_j\to0`$ and $`v^{(\varepsilon_j)}\to v_0`$ in $`H^1`$ for which (21.2) is false for some $`M`$, and by (a) $`v_0\notin𝒢`$. For $`v^{(\varepsilon)}=v_0`$ we do not know any example of instability.

3. For one fixed $`M`$ the proof of (a) uses only that $`J(v_0)`$ has arbitrarily small $`K`$-good numbers for $`K=6N`$, where $`2N+4>M`$. For the profile $`\sum e^{-a|n|}e^{inx}`$ see Theorem 9′ below. For $`\sum\langle n\rangle^{-s}e^{inx}`$ we have only Corollary 4.1.

4. If $`v^{(\varepsilon)}=v_0`$ is one fixed trigonometric polynomial or one fixed entire function, (21.2) is contained in Corollary 1.2. In $`H^s`$, $`s\ge1`$, the word "typical" has different meanings for category and for measure: $`𝒢\cap H^s`$ is residual, but by the last statement in (d) it is a null set for the Gaussian measures which belong to the random series $`\sum\langle n\rangle^{-s'}g_ne^{inx}`$, $`s'>s+\frac12`$. For random data of finite regularity see the results of [BFG], which are described in Section 24.

5. The proof gives no rate in (21.2), and no bound for the size of $`\varepsilon`$ from which on the actions are stable. As (21.2) is true for every $`M`$, there is a function $`M(\varepsilon)\to\infty`$, which depends on $`v_0`$ (and on $`\lambda,C_0`$ and the family $`v^{(\varepsilon)}`$), such that (21.2) remains true with $`M(\varepsilon)`$ instead of $`M`$; so the time is longer than all powers of $`\frac1\varepsilon`$, but we have no explicit bound for it.

### 21.2 Proof of (a)

If $`r`$ is $`K`$-good for $`J`$ with the point $`J^*`$, then $`\mu r`$ is $`K`$-good for $`\mu J`$ with the point $`\mu J^*`$, $`\mu>0`$. So $`𝒢`$ is invariant under multiplication by positive constants, and we may assume $`\|v_0\|_1\le\frac12`$ (replace $`\varepsilon`$ by a constant multiple of $`\varepsilon`$ and $`M`$ by a slightly larger number). Let $`N\ge1`$ with $`2N+4>M`$ and $`K=6N`$. We use Section 1.3 with this $`N`$: $`u=\Phi(\varepsilon v)`$, $`\eta=\varepsilon^2`$, $`J(t)=(|v_n(t)|^2)_n`$, $`\|v(t)\|_1\le3`$. As $`v(0)=\varepsilon^{-1}\Phi^{-1}(\varepsilon v^{(\varepsilon)})`$, we have $`v(0)\to v_0`$ in $`H^1`$, so
```math
\sum\langle n\rangle^2|J_n(0)-J_n(v_0)|\to0\qquad(\varepsilon\to0).
```

Let $`\delta\in(0,1)`$. We choose $`L_0\ge1`$ with $`\sum_{|n|>L_0}\langle n\rangle^2J_n(v_0)\le\delta`$, and then a $`K`$-good number $`r\le1`$ for $`J(v_0)`$ with $`L_0^{5/2}r\le\delta`$. Let $`J^*`$ be the point which belongs to it; $`|J^*|\le|J(v_0)|+r\le2`$. **$`r`$ and $`J^*`$ do not depend on $`\varepsilon`$.** For small $`\varepsilon`$ we have $`|J(0)-J^*|<r`$ and $`\eta\le r^2`$.

With these $`J^*,r`$ Sections 2.2 to 2.4 of Part 1 apply. In detail: let $`𝒰`$ and $`ℛ^*`$ be defined as there. For $`k\inℛ^*`$ and $`v\in𝒰`$ we have $`|k\cdot J(v)|\ge|k\cdot J^*|-|k||J(v)-J^*|\ge2Kr-\frac32Kr`$, which is (2.1). That $`J^*`$ has finite support is not used in these sections; it is only used that $`J^*`$ is in $`\ell^2`$, with a norm $`\le2`$, so that $`Q=J^*\cdot J`$ and $`X_Q`$ are bounded on $`\{\|v\|_1<4\}`$ and $`|\kappa\cdot J^*|\le C`$ for $`\kappa\inℛ_K`$. So Lemma 2.2 holds, and as in (2.7), as long as $`v\in𝒰`$,
```math
|J(t)-J^*|^2\le|J(0)-J^*|^2+C\Big(\eta+\frac\eta r+|t|\,\eta^{N+2}r^{-2N}\Big),\qquad C=C(N,\lambda,C_0).
```
Here $`|J(0)-J^*|^2<r^2`$. For $`|t|\le\varepsilon^{-M}`$ the bracket is at most $`\eta+\eta r^{-1}+\varepsilon^{2N+4-M}r^{-2N}`$, which tends to $`0`$ for $`\varepsilon\to0`$, because $`r`$ is fixed. So for small $`\varepsilon`$ the right side is smaller than $`\frac32r^2<\frac94r^2`$, the solution stays in $`𝒰`$ for $`|t|\le\varepsilon^{-M}`$, and $`|J(t)-J(0)|\le\frac52r`$. As in 2.5,
```math
\sum_n\langle n\rangle^2|J_n(t)-J_n(0)|\le2\sum_{|n|>L_0}\langle n\rangle^2J_n(0)+C|t|\eta^{N+3}+CL_0^{5/2}r .
```
For small $`\varepsilon`$ the first term is at most $`4\delta`$, the second one is at most $`\delta`$, and the third one is at most $`C\delta`$. By (1.6) the $`\limsup`$ for $`\varepsilon\to0`$ of the left side of (21.2) is at most $`C\delta`$ with $`C=C(N,\lambda,C_0)`$. As $`\delta`$ was arbitrary, (a) is proved. $`\square`$

### 21.3 Proof of (b)

*Trigonometric polynomials.* Let $`J`$ be supported in $`[-p,p]`$. For $`k\inℛ_K`$ we have $`k\cdot J=k'\cdot J`$ with the restriction $`k'`$ of $`k`$ to $`[-p,p]`$. There are only finitely many such $`k'`$, so the numbers $`|k\cdot J|\ne0`$ have a positive lower bound. Hence every sufficiently small $`r`$ is $`K`$-good, with $`J^*=J`$.

*Entire functions.* Let $`K`$ be given and $`A=\sqrt5K`$, $`a>\log A`$. We have $`J_n(v_0)\le Ce^{-2a|n|}`$. For $`L\ge1`$ let $`r_0=e^{-2aL}+(\sum_{|n|>L}J_n^2)^{1/2}\le C'e^{-2aL}`$. Lemma 2.1, whose proof works for every $`K\inℕ`$, gives $`J^*`$ with support in $`[-L,L]`$ and $`r\in[r_0,A^{2L+1}r_0]`$ with $`|J-J^*|\le r`$ and $`k\cdot J^*=0`$ or $`|k\cdot J^*|>2Kr`$ for $`k\inℛ_K`$. The numbers $`k\cdot J^*`$ take finitely many values. So we may replace $`r`$ by a slightly larger number, for which also $`|J-J^*|<r`$. This number is $`K`$-good and at most $`2C'A^{2L+1}e^{-2aL}`$, which tends to $`0`$ for $`L\to\infty`$.

*Category.* For $`K,p\inℕ`$ let $`O_{K,p}`$ be the set of all $`v_0\in X`$ for which $`J(v_0)`$ has a $`K`$-good number $`r<\frac1p`$. If $`r`$ is $`K`$-good for $`J`$ with the point $`J^*`$, then it is $`K`$-good, with the same point, for all $`J'`$ with $`|J'-J^*|<r`$. Since $`v\mapsto J(v)`$ is continuous from $`X`$ to $`\ell^2`$, $`O_{K,p}`$ is open. It contains the trigonometric polynomials, which are dense in $`X`$. By Baire's theorem $`𝒢\cap X=\bigcap_{K,p}O_{K,p}`$ is a dense $`G_\delta`$ set. $`\square`$

### 21.4 Proof of (c)

We may assume $`q\le1`$. First, $`E\sum_n(\langle n\rangle^2J_n)^q\le C\sum\langle n\rangle^{2q}\mathrm w_{|n|}^{2q}<\infty`$, so $`\sum\langle n\rangle^2J_n<\infty`$ almost surely, i.e. $`v_0\in H^1`$. Fix $`K\inℕ`$. We show that almost surely there are arbitrarily small $`K`$-good numbers. For $`p\ge1`$ let
```math
J^*=J\,1_{[-p,p]},\qquad r_p=\delta_1\mathrm w_p^2,
```
and let $`𝒜_p`$ be the event that the following three conditions hold; the numbers $`\delta_1,\delta_2>0`$ and $`l\inℕ`$ are chosen below, independently of $`p`$:

1. $`X_n\le\delta_2`$ for $`p<|n|\le p+l`$;
2. $`\sum_{|n|>p+l}J_n^2\le\delta_2^2\mathrm w_p^4`$;
3. $`|k'\cdot J|>2Kr_p`$ for all integer vectors $`k'\ne0`$ with support in $`[-p,p]`$ and $`|k'|_1\le K`$.

*If $`𝒜_p`$ holds, then $`r_p`$ is $`K`$-good.* Indeed $`\mathrm w_{p+j}\le e^{-aj}\mathrm w_p`$ gives $`|J-J^*|^2=\sum_{|n|>p}J_n^2\le\delta_2^2\mathrm w_p^4\big(1+2\sum_{j\ge1}e^{-4aj}\big)`$, which is $`<r_p^2`$ if $`\delta_2\le c_a\delta_1`$ with a small $`c_a>0`$. For $`k\inℛ_K`$ with restriction $`k'`$ to $`[-p,p]`$ we have $`k\cdot J^*=k'\cdot J`$; this is $`0`$ if $`k'=0`$, and otherwise its modulus is $`>2Kr_p`$.

*The probability of 3.* Let $`k'\ne0`$ be as in 3, $`m=\min\{|n|:k'_n\ne0\}`$ and $`|n_0|=m`$, $`k'_{n_0}\ne0`$. If all $`X_n`$ with $`n\ne n_0`$ are fixed, the condition $`|k'\cdot J|\le2Kr_p`$ restricts $`X_{n_0}`$ to an interval of length at most $`4Kr_p/\mathrm w_m^2`$. So
```math
P\big(|k'\cdot J|\le2Kr_p\big)\le4KD_0\delta_1\frac{\mathrm w_p^2}{\mathrm w_m^2}\le4KD_0\delta_1e^{-2a(p-m)}.\qquad(21.3)
```
For given $`m`$ there are at most $`(4(p-m)+5)^K`$ such vectors, because $`k'`$ is a sum of $`K`$ vectors from the set which consists of $`0`$ and of the $`\pm e_n`$ with $`m\le|n|\le p`$. Hence condition 3 fails with probability at most $`4KD_0\delta_1\sum_{j\ge0}(4j+5)^Ke^{-2aj}`$. We choose $`\delta_1=\delta_1(K,a,D_0)`$ such that this is $`\le\frac12`$, and then $`\delta_2=c_a\delta_1`$.

*The probability of 2.* Since $`\frac q2\le1`$, $`E\big(\sum_{|n|>p+l}J_n^2\big)^{q/2}\le\sum_{|n|>p+l}\mathrm w_{|n|}^{2q}EX_n^q\le C\mathrm w_p^{2q}e^{-2aql}`$. By Markov's inequality condition 2 fails with probability at most $`C\delta_2^{-q}e^{-2aql}`$, and this is $`\le\frac12`$ if $`l`$ is large, uniformly in $`p`$.

*The probability of $`𝒜_p`$.* Condition 1 has a probability $`\ge\pi_0^{2l}`$, $`\pi_0=\inf_nP(X_n\le\delta_2)>0`$. The three conditions concern the disjoint sets $`p<|n|\le p+l`$, $`|n|>p+l`$ and $`|n|\le p`$ of indices, so they are independent, and $`P(𝒜_p)\ge c_0:=\frac14\pi_0^{2l}>0`$ for all $`p`$.

*Zero–one law.* It follows that $`P(\limsup_p𝒜_p)\ge\limsup_pP(𝒜_p)\ge c_0`$. For $`h\inℕ`$ and $`p>h`$ let $`𝒜_p^{(h)}\supset𝒜_p`$ be the event which is defined like $`𝒜_p`$, but in 3 we only take the vectors $`k'`$ with $`k'_n=0`$ for $`|n|\le h`$. If $`𝒜^{(h)}_p`$ holds and $`𝒜_p`$ does not, then $`|k'\cdot J|\le2Kr_p`$ for some $`k'`$ with $`m\le h`$. By (21.3) this has probability at most $`4KD_0\delta_1\sum_{m\le h}(4(p-m)+5)^Ke^{-2a(p-m)}`$, which is summable over $`p`$. By the Borel–Cantelli lemma $`\limsup_p𝒜_p^{(h)}`$ and $`\limsup_p𝒜_p`$ are equal up to a set of probability zero. So $`\limsup_p𝒜_p`$ is, up to a set of probability zero, an event of the $`\sigma`$-algebra generated by the $`X_n`$, $`|n|>h`$, for every $`h`$. By Kolmogorov's argument it is independent of itself, and its probability is $`1`$. So almost surely $`r_p`$ is $`K`$-good for infinitely many $`p`$, and $`r_p\to0`$. The countably many $`K`$ are treated simultaneously. For Gaussian coefficients $`X_n=|g_n|^2`$ has an exponential distribution, which satisfies all conditions. $`\square`$

### 21.5 Proof of (d)

Let $`K\ge8`$. For $`i\ge0`$ let $`k^{(i)}=-e_i+3e_{i+1}-3e_{i+2}+e_{i+3}`$. These vectors are in $`ℛ_8\subsetℛ_K`$, and $`|k^{(i)}|=\sqrt{20}<5`$. Let $`r`$ be $`K`$-good for $`J`$, with the point $`J^*`$. If $`|k^{(i)}\cdot J|\le(2K-5)r`$, then $`|k^{(i)}\cdot J^*|\le(2K-5)r+5r=2Kr`$, and so $`k^{(i)}\cdot J^*=0`$ by (21.1). Suppose that this is so for all $`i\ge i_0`$. Then the sequence $`(J^*_n)_{n\ge i_0}`$ is a polynomial in $`n`$ of degree $`\le2`$; as it is in $`\ell^2`$, it vanishes. Consequently
```math
r>|J-J^*|\ge J_{i_0}.\qquad(21.4)
```

*The profile $`e^{-a|n|}`$.* Let $`B=e^{2a}`$, so $`J_n=B^{-|n|}`$ and $`|k^{(i)}\cdot J|=B^{-i}(1-B^{-1})^3\le B^{-i}`$. Let $`i_0\ge0`$ be the smallest integer with $`B^{-i_0}\le(2K-5)r`$. If $`i_0\ge1`$, then $`B^{-i_0}>(2K-5)r/B`$, and (21.4) gives $`2K-5<B`$. So if $`K\ge\max(8,\frac{B+5}2)`$, we have $`i_0=0`$, and (21.4) gives $`r>1`$ for every $`K`$-good number $`r`$.

*The profile $`\langle n\rangle^{-s}`$.* Here $`J_n=\langle n\rangle^{-2s}`$, and the third differences satisfy $`|k^{(i)}\cdot J|\le C_s(1+i)^{-2s-3}`$. Let $`K=8`$ and let $`i_0\ge0`$ be the smallest integer with $`C_s(1+i_0)^{-2s-3}\le11r`$. If $`i_0\ge1`$, then $`11\langle i_0\rangle^{-2s}<11r<C_si_0^{-2s-3}`$ by (21.4), so $`i_0`$ is bounded by a constant $`C'_s`$, and $`r>\langle C_s'\rangle^{-2s}`$. If $`i_0=0`$, then $`r>1`$. So again the $`8`$-good numbers have a positive lower bound.

*Random profiles of finite regularity.* Let $`J_n=\langle n\rangle^{-2s}X_n`$ and $`K=8`$. Since $`\sum\langle n\rangle^{2-2s}EX_n<\infty`$, $`v_0\in H^1`$ almost surely. Let $`r`$ be $`8`$-good with the point $`J^*`$, and let $`i_0\ge0`$ be the smallest integer with $`J_n\le\frac{11}4r`$ for all $`n\ge i_0`$. As $`J\ge0`$, we have for $`i\ge i_0`$
```math
|k^{(i)}\cdot J|\le\max\big(J_i+3J_{i+2},\,3J_{i+1}+J_{i+3}\big)\le11r=(2K-5)r .
```
So $`J_n^*=0`$ for $`n\ge i_0`$ as above, and $`r^2>\sum_{n\ge i_0}J_n^2`$. If $`i_0\ge1`$, then $`J_{i_0-1}>\frac{11}4r`$, hence $`J_{i_0-1}^2>\frac{121}{16}\sum_{n\ge i_0}J_n^2`$. But almost surely
```math
\frac{J_{i-1}^2}{\sum_{n=i}^{2i}J_n^2}\le C_s\,\frac{X_{i-1}^2}{\sum_{n=i}^{2i}X_n^2}\longrightarrow0\qquad(i\to\infty),
```
because $`\frac1iX_{i-1}^2\to0`$ (Borel–Cantelli) and $`\frac1i\sum_{n=i}^{2i}X_n^2\to EX_0^2>0`$ (law of large numbers). So $`i_0\le I`$ with a random number $`I<\infty`$ which does not depend on $`r`$, and $`r\ge\frac4{11}\sup_{n\ge I}J_n>0`$. $`\square`$

### 21.6 Geometric profiles

The profile $`\sum e^{-a|n|}e^{inx}`$ is not in $`𝒢`$. For small $`a`$ Theorem 1 does not apply to it either, and Corollary 4.1 gives only the time $`\varepsilon^{-4}\exp\big(c\sqrt{\log1/\varepsilon}\big)`$. We show that for every $`a>0`$ the actions are nevertheless stable for times which are longer than $`\varepsilon^{-4}`$ by a power of $`\frac1\varepsilon`$.

**Theorem 9′.** *Let $`d=1`$, $`\lambda\ne0`$, $`C_0>0`$, $`a>0`$.*

*(a) Let $`|v_{0,n}|=e^{-a|n|}`$ for all $`n\inℤ`$; the phases are arbitrary. Let $`M(a)=5`$ if*
```math
e^{-2ay}+e^{-2az}\ne1\qquad\text{for all integers }y,z\ge1,\qquad(21.5)
```
*and $`M(a)=\frac{24}5`$ otherwise. Then for all $`M<M(a)`$ and $`\sigma<1`$ there are $`C,\varepsilon_0>0`$ such that for all $`F\in𝒫(C_0)`$ and $`0<\varepsilon\le\varepsilon_0`$ the solution with $`u(0)=\varepsilon v_0`$ satisfies*
```math
\sum_n\langle n\rangle^2\big||u_n(t)|^2-|u_n(0)|^2\big|\le C\,\varepsilon^{2+\sigma}\qquad\text{for }|t|\le\varepsilon^{-M}.\qquad(21.6)
```

*(b) Let $`|v_{0,n}|=e^{-an}`$ for $`n\ge0`$ and $`v_{0,n}=0`$ for $`n<0`$. Then the same is true for all $`M<6`$ and $`\sigma<1`$.*

*The constants $`C,\varepsilon_0`$ depend only on $`a,\lambda,C_0,M,\sigma`$.*

*Comments.* 1. *The condition (21.5).* If $`y\le z`$ and $`e^{-2ay}+e^{-2az}=1`$, then $`e^{2a}`$ is a zero of the polynomial $`x^z-x^{z-y}-1`$, so it is an algebraic integer. Therefore (21.5) is true if $`a`$ is algebraic, because then $`e^{2a}`$ is transcendental by Lindemann's theorem; and it is true if $`e^{2a}>2`$. For each pair $`(y,z)`$ there is exactly one $`a>0`$ with $`e^{-2ay}+e^{-2az}=1`$, and for $`a\ge\delta>0`$ the equation bounds $`y`$ and $`z`$. So the exceptional $`a`$ form a sequence which tends to $`0`$; the largest ones are $`\frac12\log2`$ and $`\frac12\log\frac{1+\sqrt5}2`$. Examples of profiles in (a) and (b) are the Poisson kernel and the Cauchy kernel,
```math
\sum_{n\inℤ}e^{-a|n|}e^{inx}=\frac{\sinh a}{\cosh a-\cos x},\qquad\sum_{n\ge0}e^{-an}e^{inx}=\frac1{1-e^{-a+ix}} .
```
For $`a=\log2`$ the Poisson kernel is $`\frac3{5-4\cos x}`$; here $`e^{2a}=4>2`$.

2. *Small $`a`$: one fixed profile is better than the class.* By Corollary 7.1 there is, for a certain $`C_0`$, a function $`F\in𝒫(C_0)`$ with the following property: for $`0<a\le10^{-6}`$ and all small $`\varepsilon`$ there are data with $`|u_n(0)|\le C\varepsilon e^{-a|n|}`$ for which an action changes by at least $`\frac1{13}\varepsilon^2`$ within a time $`\le C\varepsilon^{-4-71000a}\le C\varepsilon^{-4.071}`$. By (a) the solutions with the data $`\varepsilon v_0`$ of the fixed profile $`|v_{0,n}|=e^{-a|n|}`$ are stable up to the time $`\varepsilon^{-M}`$ for every $`M<\frac{24}5`$, for the same $`F`$ and the same $`a`$.

3. *Large $`a`$.* Here the method of Theorem 9(a) gives more: *if $`N\ge1`$ and $`288N^2<e^{4a}-1`$, then (21.2) is true for $`|v_{0,n}|=e^{-a|n|}`$ and all $`M<2N+4`$.* Indeed, let $`B=e^{2a}`$, $`J_n=B^{-|n|}`$, $`K=6N`$ and $`J^*=J1_{[-p,p]}`$. Then $`|J-J^*|=B^{-p}\big(\frac2{B^2-1}\big)^{1/2}`$. For $`k\inℛ_K`$ we have $`k\cdot J^*=B^{-p}P(B)`$ with a polynomial $`P`$ whose coefficients are integers and have moduli with a sum $`\le K`$. Let $`P\ne0`$ have the degree $`q`$ and the leading coefficient $`c`$. The hypothesis implies $`B>K`$. So $`|P(B)|\ge|c|B^q-(K-|c|)B^{q-1}\ge1`$ if $`q\ge1`$, and $`|P(B)|=|c|\ge1`$ if $`q=0`$. Hence $`k\cdot J^*=0`$ or $`|k\cdot J^*|\ge B^{-p}`$, and $`r=\vartheta B^{-p}`$ is $`K`$-good for *every* $`p\ge1`$ if $`\big(\frac2{B^2-1}\big)^{1/2}<\vartheta<\frac1{2K}`$. Such $`\vartheta`$ exist, because $`8K^2<B^2-1`$. Now use Comment 3 in 21.1. So the power $`M`$ can be as large as about $`\frac19e^{2a}`$. For the class of all data with $`|u_n(0)|\le C\varepsilon e^{-a|n|}`$ and all $`F\in\bigcup𝒫(C_0)`$ the largest possible power is at most $`C_\delta e^{(1+\delta)a}`$, $`\delta>0`$ (Corollary 6.1). So also for large $`a`$ the fixed profile is stable for longer times than the class.

4. The proof of Theorem 9′ also applies to all data $`u(0)=\varepsilon v`$ with $`\|v-v_0\|_1\le\varepsilon^{\sigma_0}`$, $`0<\sigma_0<1`$. Then (21.6) holds for $`\sigma<\sigma_0`$ and for $`M<4+(M(a)-4)\sigma_0`$ in (a), $`M<4+2\sigma_0`$ in (b).

5. The idea of the proof: at the scale $`r\sim e^{-2aL}`$ we take the truncation of $`J(v_0)`$ to $`[-L,L]`$ as the point $`J^*`$. Then (21.1) is violated by some harmonics $`k`$, which we call critical. But the numbers $`J_n`$, where $`n`$ runs through the indices of a critical $`k`$, have a small product, and so the corresponding terms of the Hamiltonian are small. For the terms of degree six this is an arithmetic property of the resonances (Lemma 21.3). In the higher orders of perturbation theory the relation $`\sum n_i=\sum m_i`$ is enough in (a): a term with a critical harmonic is a bracket of two terms, the product of whose sizes is small compared with the denominator which belongs to it. In (b) the smallness of the terms of degree six is used once more in the higher orders.

### 21.7 Arithmetic lemmas

Let $`B=e^{2a}>1`$.

**Lemma 21.1.** *Let $`K\ge1`$. There is $`c_K=c_K(B)>0`$ with the following property. Let $`\kappa=(\kappa_j)_{j\ge0}`$ be a sequence of integers with $`\sum|\kappa_j|\le K`$ and $`S(\kappa)=\sum_j\kappa_jB^{-j}\ne0`$. Then there is an index $`m`$ with $`\kappa_m\ne0`$, $`\sum_{j<m}\kappa_jB^{-j}=0`$ and $`|S(\kappa)|\ge c_KB^{-m}`$.*

*Proof.* Let $`m(\kappa)`$ be the largest index $`m`$ with $`\kappa_m\ne0`$ and $`\sum_{j<m}\kappa_jB^{-j}=0`$. It exists, because the smallest $`m`$ with $`\kappa_m\ne0`$ has this property. Suppose that the claim is false for $`m=m(\kappa)`$. Then there are $`\kappa^\nu`$, $`\nu=1,2,\dots`$, with $`B^{m(\kappa^\nu)}S(\kappa^\nu)\to0`$. Put $`c_i^\nu=\kappa^\nu_{m(\kappa^\nu)+i}`$ for $`i\ge0`$. These are integers with $`c_0^\nu\ne0`$, $`\sum_i|c_i^\nu|\le K`$, and $`0\ne\sum_ic^\nu_iB^{-i}=B^{m(\kappa^\nu)}S(\kappa^\nu)\to0`$. A subsequence converges for every $`i`$ to a sequence $`c`$ with $`c_0\ne0`$ and $`\sum|c_i|\le K`$, and by dominated convergence $`\sum_ic_iB^{-i}=0`$. Let $`c_i=0`$ for $`i>i_0`$. For large $`\nu`$ we have $`c_i^\nu=c_i`$ for all $`i\le i_0`$, hence $`\sum_{i\le i_0}c_i^\nu B^{-i}=0`$. Since $`\sum_ic_i^\nu B^{-i}\ne0`$, there is a smallest $`i>i_0`$ with $`c_i^\nu\ne0`$. Then $`m(\kappa^\nu)+i`$ has the two properties in the definition of $`m(\kappa^\nu)`$, which contradicts the maximality. $`\square`$

*Notation.* In (a) we speak of the *symmetric case*, in (b) of the *one-sided case*. The problem is homogeneous: we may replace $`v_0`$ by $`v_0/(2\|v_0\|_1)`$ and $`\varepsilon`$ by $`2\|v_0\|_1\varepsilon`$. So from now on $`\|v_0\|_1=\frac12`$ and
```math
J_n:=|v_{0,n}|^2=c_0B^{-|n|}\quad\text{for all }n\ \text{(symmetric case), or for }n\ge0,\text{ and }J_n=0\text{ for }n<0\ \text{(one-sided case)},
```
where $`c_0>0`$ depends only on $`a`$. For $`L\ge1`$ let
```math
J^L=J\,1_{[-L,L]},\qquad r=C_1B^{-L},\qquad b_q=(J_q+r)^{1/2}\quad(q\inℤ),\qquad(21.7)
```
where $`C_1\ge1`$ depends only on $`a`$ and is so large that $`|J-J^L|\le\frac r4`$. Let $`N\ge1`$ and $`K=6N`$. A vector $`k\inℛ_K`$ is called *critical* if $`0<|k\cdot J^L|\le2Kr`$. The indices of $`k`$ are the $`n`$ with $`k_n\ne0`$, counted with the multiplicity $`|k_n|`$, each with the sign of $`k_n`$, and $`\Pi(k)=\prod_nb_n^{|k_n|}`$. Note that a vector $`k\ne0`$ in $`ℛ_K`$ has at least six indices, because all resonant quadruples are trivial. For $`k\inℛ_K`$ let
```math
\hat k_0=k_0,\qquad\hat k_j=k_j+k_{-j}\ \text{(symmetric case)},\quad\hat k_j=k_j\ \text{(one-sided case)}\quad(1\le j\le L),\qquad\hat k_j=0\quad(j>L).
```
Then $`k\cdot J^L=c_0\sum_j\hat k_jB^{-j}`$.

In this section and in Steps 2 and 4 of 21.8 $`C`$ denotes constants which depend only on $`a`$ and $`N`$ and, where coefficients of the $`h_j`$ enter ((21.11), the estimate of $`𝐙_i`$, (21.14)), also on $`\lambda`$ and $`C_0`$. Some letters have two meanings: $`\mathrm w_m`$ denotes the weights in Theorem 9(c), and $`\mathrm w_p,\mathrm w_p'`$ are suprema of sizes in (21.16); $`c_0`$ in 21.4 is not the $`c_0`$ in (21.7); and $`p`$ and $`m`$ are used for several numbers. We have
```math
b_q\le C,\qquad b_q^2\ge r,\qquad b_q^2\le C\,B^{-\min(|q|,L)}\qquad(q\inℤ).\qquad(21.8)
```
We consider monomials $`v_{n_1}\cdots v_{n_d}\bar v_{m_1}\cdots\bar v_{m_d}`$ with $`\sum n_i=\sum m_i`$, $`\sum n_i^2=\sum m_i^2`$ and $`d\le3N`$. The indices of the monomial are the $`n_i`$ and the $`m_i`$. Let $`P=\prod_ib_{n_i}\prod_ib_{m_i}`$, and let $`\kappa\inℛ_K`$ be the harmonic. Every $`n`$ with $`\kappa_n\ne0`$ is an index of the monomial.

**Lemma 21.2.** *(i) $`P\le C\,B^{-|q|}`$ for every index $`q`$ of the monomial with $`|q|\le L`$.*

*(ii) If $`\kappa\cdot J^L\ne0`$, then there is an index $`q`$ of $`\kappa`$ with $`|q|\le L`$ and $`B^{-|q|}\le C|\kappa\cdot J^L|`$; hence $`P\le C|\kappa\cdot J^L|`$. In particular $`P\le Cr`$ if $`\kappa`$ is critical.*

*Proof.* (i) By the relation $`\sum n_i=\sum m_i`$ the moduli of the other indices $`p`$ have a sum $`\ge|q|`$, so $`\sum\min(|p|,L)\ge|q|`$ (if one of the other indices has $`|p|>L`$, then already $`\min(|p|,L)=L\ge|q|`$), and by (21.8) the product of the other $`b_p`$ is $`\le CB^{-|q|/2}`$. Also $`b_q\le CB^{-|q|/2}`$. (ii) Lemma 21.1 for the sequence $`\hat\kappa`$ gives $`m\le L`$ with $`\hat\kappa_m\ne0`$ and $`B^{-m}\le C|\kappa\cdot J^L|`$; one of $`\pm m`$ (one-sided case: $`m`$) is an index of $`\kappa`$. Now use (i). $`\square`$

**Lemma 21.3.** *Let $`k\inℛ_6`$ and $`x=|k\cdot J^L|\ne0`$. With constants which depend only on $`a`$:*

*(i) in the symmetric case $`\Pi(k)\le Cx^{9/5}`$ for every $`a>0`$, and $`\Pi(k)\le Cx^2`$ if (21.5) is true;*

*(ii) in the one-sided case $`b_q^2\le Cx`$ for every index $`q`$ of $`k`$, and so $`\Pi(k)\le Cx^3`$.*

*Proof.* $`k`$ has three indices with the sign $`+`$, three with the sign $`-`$, and no number occurs with both signs. Let $`m\le L`$ be as in Lemma 21.1 for the sequence $`\hat k`$: $`\hat k_m\ne0`$, $`\sum_{j<m}\hat k_jB^{-j}=0`$, $`B^{-m}\le Cx`$. We call an index $`q`$ *inner* if $`|q|<m`$ (one-sided case: $`0\le q<m`$), and otherwise *outer*. By (21.8) $`b_q^2\le CB^{-m}`$ for outer indices (in the one-sided case $`b_q^2=r\le CB^{-m}`$ for $`q<0`$) and $`b_q^2\le CB^{-|q|}`$ for inner ones. There is an outer index of modulus $`m`$ (one-sided case: equal to $`m`$).

*Blocks.* Let $`j_1<j_2<\dots`$ be the $`j<m`$ with $`\hat k_j\ne0`$. If the partial sum of $`\sum_{j<m}\hat k_jB^{-j}`$ up to $`j_i`$ is not $`0`$, its modulus is $`\ge c_6B^{-j_i}`$ by Lemma 21.1; since the whole sum is $`0`$, it is also $`\le6B^{-j_{i+1}}`$, and so $`j_{i+1}-j_i\le C`$. Hence the $`j_i`$ are divided into *blocks* of diameter $`\le C`$, over each of which $`\sum\hat k_jB^{-j}=0`$. For each block $`\sum|\hat k_j|\ge3`$, because $`\pm B^{-j}\pm B^{-j'}\ne0`$ for $`j\ne j'`$. The inner indices are: for each $`j`$ in a block $`|\hat k_j|`$ indices of modulus $`j`$ which all have the sign of $`\hat k_j`$; and, only in the symmetric case, *pairs* $`u,-u`$ with opposite signs, which contribute $`0`$ to the sum of the signs and to the sum of the signed squares. As there are at most five inner indices, there is at most one block. Let $`p`$ be its smallest modulus; its moduli are in $`[p,p+C]`$.

*No block.* Then all inner indices belong to pairs. Two pairs are impossible: the two outer indices $`q_1,q_2`$ would have opposite signs and $`q_1^2=q_2^2`$, so $`q_2=-q_1`$, and $`\hat k_j=0`$ for all $`j\ge m`$. So there are at least four outer indices, and $`\Pi(k)\le CB^{-2m}\le Cx^2`$. In the one-sided case all indices are outer, and (ii) is true.

*A block and five inner indices.* The outer index is $`\pm m`$. The block (three indices and a pair besides it, or five indices) has, as a sum of signs, the opposite of the sign of the outer index. So $`m^2=p^2+O(p+1)`$, and $`p\ge m-C`$.

*A block with four indices, one against three signs.* We may assume that the single sign is $`+`$. It belongs to the smallest modulus $`p`$, the others are $`p+x_1,p+x_2,p+x_3`$ with $`1\le x_i\le C`$. The two outer indices have the sign $`+`$, and $`q_1^2+q_2^2=2p^2+2p\sum x_i+\sum x_i^2`$. In the symmetric case $`|q_1|,|q_2|\ge m`$, hence $`p\ge m-C`$. In the one-sided case moreover $`q_1+q_2=2p+\sum x_i`$, so $`(q_1-q_2)^2=2\sum x_i^2-(\sum x_i)^2`$ and $`q_1,q_2=p+O(1)`$; one of them is $`m`$, so again $`p\ge m-C`$.

*A block with four indices, two against two signs.* We may assume that the signs $`+`$ belong to the moduli $`p,p+w`$ and the signs $`-`$ to $`p+y,p+z`$, where $`w\ge0`$, $`y,z\ge1`$ (indices of the block with equal moduli have equal signs) and $`1+B^{-w}=B^{-y}+B^{-z}`$. Then $`B^{-y-z}-B^{-w}=(1-B^{-y})(1-B^{-z})>0`$, so $`D:=w-y-z\ge1`$. Let $`q_1`$ (sign $`+`$) and $`q_2`$ (sign $`-`$) be the outer indices. Then
```math
q_1^2-q_2^2=-(2Dp+w^2-y^2-z^2)\ne0,\qquad q_1-q_2=:\alpha\ne0 .
```
In the one-sided case $`\alpha=-D`$, so $`q_1+q_2=2p+O(1)`$, $`q_1,q_2=p+O(1)`$ and $`p\ge m-C`$. In the symmetric case $`\alpha=\pm(p+y)\pm(p+z)\mp p\mp(p+w)=A'p+O(1)`$, with four independent signs and $`A'\in\{0,\pm2,\pm4\}`$. If $`A'\ne0`$, then $`|q_1+q_2|\le C`$ (for $`p\le C`$ this is trivial), so $`m\le|q_1|\le2p+C`$, i.e. $`p\ge\frac m2-C`$. If $`A'=0`$, then either $`|\alpha|=D`$ or $`|\alpha|\ge w-|y-z|>D`$; so $`|q_1+q_2|\le2p+C`$, $`|q_1-q_2|\le C`$ and $`p\ge m-C`$.

*A block with three indices and no pair.* We may assume that the sign $`+`$ belongs to $`p`$ and the signs $`-`$ to $`p+y,p+z`$, with $`1=B^{-y}+B^{-z}`$, $`y,z\ge1`$. So this case is excluded by (21.5). Let $`q_1,q_2`$ (sign $`+`$) and $`q_3`$ (sign $`-`$) be the outer indices, $`x_1=q_1-q_3`$, $`x_2=q_2-q_3`$; these are integers $`\ne0`$. With $`e=q_1+q_2-q_3`$ we have $`q_1=e-x_2`$, $`q_2=e-x_1`$ and
```math
2x_1x_2=e^2-(q_1^2+q_2^2-q_3^2)=e^2-\big((p+y)^2+(p+z)^2-p^2\big).
```
In the one-sided case $`e=p+y+z`$, so $`x_1x_2=yz`$, $`|x_1|,|x_2|\le C`$, $`q_1,q_2,q_3=p+O(1)`$ and $`p\ge m-C`$. In the symmetric case $`|e|\le3p+C`$, so $`|x_1x_2|\le4p^2+C(p+1)`$, one of $`|x_1|,|x_2|`$ is $`\le2p+C`$, and one of $`|q_1|,|q_2|`$ is $`\le5p+C`$. Since it is $`\ge m`$, $`p\ge\frac m5-C`$.

*End of the proof.* In the one-sided case $`p\ge m-C`$ in all cases, so $`b_q^2\le CB^{-m}\le Cx`$ for all indices. In the symmetric case: if $`p\ge m-C`$, all indices except at most one pair have $`b_q^2\le CB^{-m}`$, so $`\Pi(k)\le CB^{-2m}`$. If the block has four indices and $`p\ge\frac m2-C`$, then $`\Pi(k)\le CB^{-m}B^{-2p}\le CB^{-2m}`$. In the last case $`\Pi(k)\le CB^{-3m/2}B^{-3p/2}\le CB^{-9m/5}`$. $`\square`$

(A second proof of this lemma is in `AUDIT-PART-4-C.md`, Section 4.1.)

*Remarks.* 1. The exponent $`\frac95`$ cannot be improved in (i) if $`B^{-y}+B^{-z}=1`$ for some $`y,z\ge1`$, for instance if $`B=2`$. For every $`p\ge1`$ the vector $`k`$ with the sign $`+`$ at $`5p+y+2z`$, $`5p+2y+z`$, $`-p`$ and the sign $`-`$ at $`7p+2y+2z`$, $`p+y`$, $`p+z`$ is in $`ℛ_6`$: both sums are $`9p+3y+3z`$, and both sums of squares are $`51p^2+30p(y+z)+5y^2+5z^2+8yz`$. Let $`y\le z`$ and $`L=5p+2y+z`$. Then $`k\cdot J^L=c_0B^{-L}`$ for $`y<z`$ and $`2c_0B^{-L}`$ for $`y=z`$; so $`k`$ is critical, because $`c_0\le1\le C_1`$, and $`\Pi(k)\ge cr^{9/5}`$.

2. For critical harmonics with more than six indices the bound $`\Pi(k)\le Cr`$ of Lemma 21.2(ii) is almost the best possible one. For $`B=2`$, $`p\ge1`$, $`p'=3p+1`$, $`q=4p^2+7p+2`$ the vector $`k=e_p-2e_{-(p+1)}-e_{p'}+e_{p'+1}+e_{-(p'+1)}+e_q-e_{q+1}`$ is in $`ℛ_8`$, and for $`L=q+1`$ we have $`k\cdot J^L=c_0B^{-L}`$; but only two of its eight indices are not $`O(\sqrt L)`$. So the terms of higher order need a different argument, see Step 4 in 21.8.

### 21.8 Stability on a scale which is not good

**Proposition 21.4.** *Let $`N\ge1`$, $`K=6N`$, and let $`v_0,J,J^L,r,b_q`$ be as in 21.7. Let $`\mu=3`$ in the one-sided case; in the symmetric case let $`\mu=2`$ if (21.5) is true, and $`\mu=\frac95`$ otherwise. There are $`c,C>0`$ and $`L_1`$, depending on $`a,N,\lambda,C_0`$, such that for $`L\ge L_1`$ and $`\eta=\varepsilon^2\le c\,r^2`$ the solution with $`u(0)=\varepsilon v_0`$ satisfies*
```math
\sum_n\langle n\rangle^2\big||u_n(t)|^2-|u_n(0)|^2\big|\le C\varepsilon^2L^{5/2}r\qquad\text{for }|t|\le c\,\min\big(\eta^{-2}r^{1-\mu}L^{-6N},\ \eta^{-N-2}r^{2N+1}\big).
```

*Proof.* We use Section 1.3 with this $`N`$ and write $`v(t)`$ for the scaled variable, $`J(v)=(|v_n|^2)_n`$. By (1.6) $`\sum\langle n\rangle^2|J_n(v(0))-J_n|\le C\eta`$. We divide $`ℛ_K`$ into the sets $`ℛ^0=\{k\cdot J^L=0\}`$, $`ℛ^\flat=\{0<|k\cdot J^L|\le2Kr\}`$ (critical) and $`ℛ^\natural=\{|k\cdot J^L|>2Kr\}`$, and put
```math
𝒰=\Big\{v\in H^1:\ \|v\|_1<4,\ |J(v)-J^L|<\tfrac32r,\ \sum_{|n|>L}\langle n\rangle^2|v_n|^2< C_3L^{5/2}r\Big\},
```
with a constant $`C_3\ge1`$ which depends only on $`a,\lambda,C_0,N`$ and is chosen in Step 5; $`c`$ and $`L_1`$ are chosen after $`C_3`$. We assume $`L\ge4C_3^2`$ and $`r\le1`$; then the constants $`C`$ in Steps 1 to 4 do not depend on $`C_3`$. For $`k\inℛ^\natural`$, $`v\in𝒰`$ we have $`|k\cdot(J(v)-J^L)|\le\frac32Kr<\frac34|k\cdot J^L|`$. So $`|k\cdot J(v)|\ge\frac12Kr`$ and $`\rho_k(v)=\frac{k\cdot J^L}{k\cdot J(v)}\in[\frac47,4]`$.

*Step 1: classes of functions.* Let $`ℱ(d,q)`$ be the space of the finite sums of functions
```math
G(v)=\sum_{(n,m)}c(n,m)\,v_{n_1}\cdots v_{n_d}\bar v_{m_1}\cdots\bar v_{m_d}\,\frac{\prod_i\rho_{k^{(i)}(n,m)}(v)}{\prod_{i=1}^q\tilde k^{(i)}(n,m)\cdot J(v)},\qquad\sup|c|<\infty,\quad k^{(i)},\tilde k^{(i)}\inℛ^\natural,
```
over all $`(n,m)`$ with $`\sum n_i=\sum m_i`$, $`\sum n_i^2=\sum m_i^2`$; the number of the factors $`\rho`$ is arbitrary, but below it is bounded in terms of $`N`$. This is the class of Section 2.2 with additional factors $`\rho_k`$. Since $`|k\cdot J^L|\le C`$, such a factor is a bounded coefficient and one more denominator; so the regularity of these functions follows as in Section 2.2 (Correction S-4). The bound $`\rho_k\le4`$ is used only for the size. Since $`\partial_{\bar v_l}\rho_k=-\rho_kk_lv_l/(k\cdot J)`$, a derivative which falls on such a factor has the same effect as one which falls on a denominator. So as in (2.2), (2.3), for functions with bounded coefficients on $`𝒰`$
```math
|G|\le Cr^{-q},\qquad\|X_G\|_1\le Cr^{-q-1},\qquad\{ℱ(d,q),ℱ(d',q')\}\subsetℱ(d+d'-1,q+q')+ℱ(d+d',q+q'+1).\qquad(21.9)
```
Here the first space on the right belongs to the terms where both derivatives fall on monomials; then one index $`l`$ of each monomial is removed (*contraction*). In the terms of the second space no index is removed. For $`j\ge1`$ let $`𝔉_j`$ and $`𝔛_j`$ be the sums of the $`ℱ(d,q)`$ with $`d\le3j`$ and $`q\le2(j-1)`$, respectively $`q\le2j-1`$. As in (2.5), $`\{𝔛_i,𝔉_j\}\subset𝔉_{i+j}`$, $`\{𝔉_i,𝔉_j\}\subset𝔉_{i+j}`$, with at most $`2(i+j)-3`$ denominators in the second case, and $`h_j\in𝔉_j`$.

*Step 2: sizes.* For $`v\in𝒰`$
```math
\sum_{l\inℤ}\frac{|v_l|}{b_l}\le C L .\qquad(21.10)
```
Indeed, for $`|l|\le L`$ we have $`|v_l|^2\le J_l+\frac32r\le\frac32b_l^2`$. For $`|l|>L`$ we have $`b_l\ge r^{1/2}`$ and $`\sum_{|l|>L}|v_l|\le(\frac2L)^{1/2}(C_3L^{5/2}r)^{1/2}\le Lr^{1/2}`$, because $`L\ge4C_3^2`$. A *term* of a function in $`ℱ(d,q)`$ is one summand: a monomial, a bounded coefficient, factors $`\rho`$ and denominators $`\tilde k^{(1)}\cdot J,\dots,\tilde k^{(q)}\cdot J`$. Its *size* is
```math
w(𝐭)=P\,\prod_{i=1}^q|\tilde k^{(i)}\cdot J^L|^{-1},
```
where $`P`$ is the product of the numbers $`b`$ over the indices of the monomial. For $`k\inℛ^\natural`$ and $`v\in𝒰`$ we have $`|k\cdot J(v)|^{-1}=\rho_k(v)|k\cdot J^L|^{-1}\le4|k\cdot J^L|^{-1}`$. So by (21.10)
```math
|G|\le C\,L^{2d}\,\sup_{𝐭}w(𝐭)\quad\text{on }𝒰\text{ for }G\inℱ(d,q)\text{ with bounded coefficients},\qquad(21.11)
```
where $`𝐭`$ runs through the terms of $`G`$; $`C`$ depends also on the number of the factors $`\rho`$ and on the largest number of terms with the same monomial. (For all functions below these numbers are bounded in terms of $`N`$: in a contraction the index $`l`$ is determined by the other indices of one of the two monomials.) The bracket of two terms $`𝐭,𝐭'`$ is a finite sum of terms $`𝐭''`$ of two kinds. In a contraction at an index $`l`$ one index $`l`$ of each monomial is removed; $`𝐭''`$ has the denominators of $`𝐭`$ and $`𝐭'`$, and $`w(𝐭'')=w(𝐭)w(𝐭')b_l^{-2}`$. Otherwise no index is removed, and there is one more denominator $`k\cdot J`$, where $`k\inℛ^\natural`$ occurs already in a denominator or in a factor $`\rho_k`$ of $`𝐭`$ or $`𝐭'`$; then $`w(𝐭'')=w(𝐭)w(𝐭')|k\cdot J^L|^{-1}`$. Since $`b_l^2\ge r`$ and $`|k\cdot J^L|>2Kr`$, in both cases
```math
w(𝐭'')\le r^{-1}\,w(𝐭)\,w(𝐭').\qquad(21.12)
```

*Step 3: the approximate integral.* Let $`Q=J^L\cdot J(v)`$ and $`\mathrm{ad}_\chi G=\{G,\chi\}`$. As in the proof of Lemma 2.2 we construct $`\chi_j\in𝔛_j`$, $`1\le j\le N`$, with
```math
𝐓h=h_0+\sum_{j=1}^N\eta^jY_j+O(\eta^{N+1}),\qquad𝐓=e^{\eta^N\mathrm{ad}_{\chi_N}}\cdots e^{\eta\,\mathrm{ad}_{\chi_1}},\qquad Y_j\in𝔉_j,
```
in the sense of formal power series in $`\eta`$. The only difference is that $`\chi_j`$ removes only the harmonics in $`ℛ^\natural`$: if $`G_j\in𝔉_j`$ is the coefficient of $`\eta^j`$ after the steps $`1,\dots,j-1`$, then $`\chi_j=\sum_{\kappa\inℛ^\natural}\frac i{\lambda\,\kappa\cdot J}G_{j,\kappa}`$, and $`Y_j`$ is the sum of the $`G_{j,\kappa}`$ with $`\kappa\inℛ^0\cupℛ^\flat`$. (All harmonics satisfy $`|\kappa|_1\le6j\le K`$.) By (2.4) $`\{Q,f\}=-i(\kappa\cdot J^L)f`$ if $`f`$ has the harmonic $`\kappa`$. So
```math
\{Q,𝐓h\}=\sum_{j=1}^N\eta^jW_j+O(\eta^{N+1}),\qquad W_j=-i\sum_{\kappa\inℛ^\flat}(\kappa\cdot J^L)\,G_{j,\kappa},\qquad\{𝐓^{-1}Q,h\}=\sum_{j=1}^N\eta^j\,𝐓^{-1}W_j+O(\eta^{N+1}).
```
We have $`\{Q,\chi_j\}=\frac1\lambda\sum_{\kappa\inℛ^\natural}\rho_\kappa G_{j,\kappa}\in𝔉_j`$, and therefore $`𝐓^{-1}Q=Q+\sum_{j\ge1}\eta^jQ_j`$ with $`Q_j\in𝔉_j`$. Let $`\widetilde Q=Q+\sum_{j=1}^N\eta^jQ_j`$. For $`\eta\le r^2`$ we obtain on $`𝒰`$
```math
|\widetilde Q-Q|\le C\sum_{j\ge1}\eta^jr^{-2(j-1)}\le C\eta,\qquad\|X_{\widetilde Q}\|_1\le C .
```
In $`\{\widetilde Q,h\}`$ the coefficients of $`\eta^i`$, $`i\le N`$, are those of $`\{𝐓^{-1}Q,h\}`$, which we call $`𝐙_i`$. The other terms are $`\eta^i\{Q_j,h_{i-j}\}`$ with $`N+1\le i\le2N+1`$, and they are bounded by $`C\eta^ir^{-(2i-3)}\le C\eta^{N+1}r^{-2N+1}`$ for $`j\ge1`$, and by $`C\eta^{N+1}`$ for $`j=0`$.

*Step 4: the critical terms.* Let $`𝒯_1`$ be the set of the terms of $`h_1`$. For $`j\ge2`$ let $`𝒯_j`$ consist of the terms of $`h_j`$ and of all terms of brackets $`\{𝐬,𝐬'\}`$ with $`𝐬\in𝒯_{j-i}`$, $`𝐬'\in𝒯'_i`$, $`1\le i<j`$. Here $`𝒯_i'`$ is the set of all $`𝐬/(\kappa\cdot J)`$, where $`𝐬\in𝒯_i`$ has the harmonic $`\kappa\inℛ^\natural`$. (Constant factors do not matter.) All terms of $`G_j`$ are in $`𝒯_j`$, those of $`\chi_j`$ in $`𝒯'_j`$. Indeed $`G_j`$ is a linear combination of $`h_j`$ and of iterated brackets of some $`h_{j'}`$, $`0\le j'<j`$, with functions $`\chi_i`$, $`i<j`$. For $`j'=0`$ there are at least two brackets, and the first one is $`\{h_0,\chi_i\}=Y_i-G_i=-\sum_{\kappa\inℛ^\natural}G_{i,\kappa}`$. By induction the elements of $`𝒯_j`$ have at most $`2(j-1)`$ denominators, those of $`𝒯_j'`$ at most $`2j-1`$.

*Claim: if $`𝐭\in𝒯_j`$, $`1\le j\le N`$, has a critical harmonic $`\kappa`$, then*
```math
w(𝐭)\le C\,r^{\mu-2(j-1)}.\qquad(21.13)
```
*From this the estimate of $`𝐙_i`$ follows.* The terms of $`\chi_i`$ have sizes $`\le Cr^{-(2i-1)}`$, so by (21.12) $`\mathrm{ad}_{\chi_i}`$ multiplies the sizes by at most $`Cr^{-2i}`$. $`𝐙_i`$ is a finite sum of terms $`C\,\mathrm{ad}_{\chi_{i_1}}\cdots\mathrm{ad}_{\chi_{i_p}}W_j`$ with $`j+\sum i_\nu=i`$, and in $`W_j`$ we have $`|\kappa\cdot J^L|\le2Kr`$. So the terms of $`𝐙_i`$ have sizes $`\le C\,r\,r^{\mu-2(j-1)}r^{-2(i-j)}`$, and by (21.11)
```math
|𝐙_i|\le C\,r^{1+\mu}\,r^{-2(i-1)}L^{6N}\qquad(1\le i\le N).
```
Altogether, for $`\eta\le r^2`$ on $`𝒰`$
```math
|\{\widetilde Q,h\}|\le C\big(\eta\,r^{1+\mu}L^{6N}+\eta^{N+1}r^{-2N+1}\big).\qquad(21.14)
```

*Proof of (21.13) for $`j=1`$.* The monomials of $`h_1`$ have six indices, and a critical $`\kappa`$ has at least six indices. So $`P=\Pi(\kappa)`$, and Lemma 21.3 with $`x\le2Kr`$ gives (21.13).

*$`j\ge2`$, a general bound.* If $`𝐭`$ is a term of $`h_j`$, then $`w(𝐭)=P\le Cr`$ by Lemma 21.2(ii), and $`1\ge\mu-2(j-1)`$. Now let $`𝐭`$ be a term of $`\{𝐬,𝐬'\}`$, $`𝐬\in𝒯_{j-i}`$, $`𝐬'\in𝒯_i'`$, with the harmonics $`\kappa',\kappa''`$ and the products $`P',P''`$. Then $`\kappa=\kappa'+\kappa''`$ and $`\kappa''\inℛ^\natural`$, i.e. $`X:=|\kappa''\cdot J^L|>2Kr\ge|\kappa\cdot J^L|>0`$. So $`0<|\kappa'\cdot J^L|\le2X`$, and Lemma 21.2(ii) gives $`P'\le CX`$ and $`P''\le CX`$. The index $`q`$ of $`\kappa`$ in Lemma 21.2(ii) satisfies $`B^{-|q|}\le Cr`$, and it is an index of $`\kappa'`$ or of $`\kappa''`$; by Lemma 21.2(i) $`P'\le Cr`$ or $`P''\le Cr`$. Therefore
```math
P'P''\le C\,r\,X .\qquad(21.15)
```
If the bracket is not a contraction, then $`𝐭`$ has the product $`P=P'P''`$ and at most $`2(j-1)`$ denominators, and one of them is $`\kappa''\cdot J`$. So $`w(𝐭)\le C\,rX\cdot X^{-1}\cdot r^{-(2(j-1)-1)}=Cr^{2-2(j-1)}`$. If it is a contraction, $`𝐭`$ has at most $`2(j-1)-1`$ denominators, and $`P\le Cr`$ by Lemma 21.2(ii); again
```math
w(𝐭)\le C\,r^{2-2(j-1)}\qquad(j\ge2,\ \kappa\text{ critical}).
```
In the symmetric case $`\mu\le2`$, and (21.13) is proved. (A shorter second derivation of (21.13) for $`j\ge2`$, which also contains the one-sided case for $`j\ge3`$, is in `AUDIT-PART-4-C.md`, Section 4.2.)

*$`j\ge2`$, the one-sided case, $`\mu=3`$.* We need one more factor $`r`$. Every $`𝐭\in𝒯_j`$ is built from terms of $`h_{j_1},\dots,h_{j_p}`$, $`\sum j_\nu=j`$, by $`p-1`$ brackets; let $`s`$ be the number of contractions among them. By induction $`𝐭`$ has at most $`2(p-1)-s`$ denominators. If $`p\le j-1`$ or $`s\ge2`$, then $`w(𝐭)\le Cr\cdot r^{-(2(j-1)-2)}`$ by Lemma 21.2(ii), as desired. So let $`p=j`$ and $`s\le1`$; then only terms of $`h_1`$ are used, and all of them have six indices. If $`s=1`$ and the last bracket is not the contraction, then (21.15) gives $`w(𝐭)\le C\,rX\cdot X^{-1}\cdot r^{-(2(j-1)-2)}`$, as desired. It remains the case that all brackets except possibly the last one are no contractions.

Let $`𝒮_p\subset𝒯_p`$ be the set of the terms which are built from $`p`$ terms of $`h_1`$ without contractions, $`𝒮_p'\subset𝒯_p'`$ the set of the corresponding $`𝐬/(\kappa\cdot J)`$, and let $`\mathrm w_p,\mathrm w'_p`$ be the suprema of the sizes in $`𝒮_p`$, $`𝒮'_p`$, for all harmonics. We claim
```math
\mathrm w_1,\ \mathrm w_1',\ \mathrm w_2,\ \mathrm w_2'\le C,\qquad\mathrm w_p\le Cr^{5-2p},\quad\mathrm w_p'\le Cr^{4-2p}\quad(p\ge3).\qquad(21.16)
```
For $`p=1`$ this is Lemma 21.2(ii). Let $`p=2`$: the term comes from two terms of $`h_1`$ with the harmonics $`k^1`$ (which may be $`0`$) and $`k^2\inℛ^\natural`$ and with the products $`P^1,P^2`$, and with $`X=|k^2\cdot J^L|`$ its size is $`P^1P^2X^{-2}`$, because $`k^2\cdot J`$ is the only denominator which can be repeated. By Lemma 21.3(ii) $`P^2=\Pi(k^2)\le CX^3`$; so $`\mathrm w_2\le C`$. For $`\mathrm w_2'`$ let $`X'=|(k^1+k^2)\cdot J^L|>2Kr`$; we need $`P^1P^2\le CX^2X'`$. If $`X'\ge\frac12X`$, this follows from $`P^2\le CX^3`$; in particular if $`k^1\cdot J^L=0`$. If $`X'<\frac12X`$, then $`0<|k^1\cdot J^L|\le2X`$, so $`P^1,P^2\le CX^3`$ by Lemma 21.3(ii), and by Lemma 21.2, as in the proof of (21.15), one of them is $`\le CX'`$. Now let $`p\ge3`$. By (21.12) $`\mathrm w_p\le Cr^{-1}\max_{1\le i<p}\mathrm w_{p-i}\mathrm w'_i`$, and $`\mathrm w'_p\le Cr^{-1}\mathrm w_p`$. By induction $`\mathrm w_{p-i}\mathrm w_i'\le Cr^{-(2p-6)}`$ in all cases, and (21.16) follows.

For $`j\ge3`$ the remaining terms $`𝐭`$ satisfy $`w(𝐭)\le Cr^{-1}\max_i\mathrm w_{j-i}\mathrm w'_i\le Cr^{5-2j}=Cr^{3-2(j-1)}`$ by (21.12), also if the last bracket is a contraction. Let $`j=2`$, and let $`k^1,k^2`$, $`X`$ be as above, $`\kappa=k^1+k^2`$ critical. Then $`0<|k^1\cdot J^L|\le2X`$, and by Lemma 21.3(ii) $`b_q^2\le CX`$ for all indices $`q`$ of $`k^1`$ and $`k^2`$. If the bracket is no contraction, one of $`P^1,P^2`$ is $`\le Cr`$ and the other one $`\le CX^3`$, so $`w(𝐭)=P^1P^2X^{-2}\le Cr`$. If it is a contraction, the monomial has five indices with the sign $`+`$ and five with the sign $`-`$, and one of the ten, say with the sign $`+`$, is a number $`q\in[0,L]`$ with $`B^{-q}\le Cr`$. If one of the other nine is $`<0`$ or $`>L`$, there are two indices with $`b^2\le Cr`$, and $`P\le Cr(CX)^4`$. Otherwise all are in $`[0,L]`$; let $`p_1,\dots,p_4`$ be the other ones with the sign $`+`$. The five with the sign $`-`$ have the sum $`q+p_1+\dots+p_4`$, so $`P\le CB^{-(q+p_1+\dots+p_4)}\le Cr(CX)^4`$, because $`B^{-p_i}\le Cb_{p_i}^2`$. So $`w(𝐭)=PX^{-1}\le Cr`$. This proves (21.13) for $`\mu=3`$.

*Step 5: confinement.* We have $`\|v(t)\|_1\le3`$ by Section 1.3, and $`v(0)\in𝒰`$, if $`C_3`$ and $`L_1`$ are large and $`\eta\le cr^2`$. By (1.7), (1.9), (21.14) and $`|J(v)-J^L|^2=|J(v)|^2-2Q+|J^L|^2`$ we have, as long as $`v(t)\in𝒰`$,
```math
|J(v(t))-J^L|^2\le|J(v(0))-J^L|^2+C_5\Big(\eta+|t|\big(\eta^2r^{1+\mu}L^{6N}+\eta^{N+2}r^{-2N+1}+\eta^{N+3}\big)\Big).
```
The first term on the right is at most $`(\frac r4+C\eta)^2\le\frac14r^2`$. If $`\eta\le cr^2`$ and $`|t|`$ is in the range of the Proposition, with a small $`c`$, the second one is at most $`\frac14r^2`$. So $`|J(v(t))-J^L|\le r`$ and $`|J(v(t))-J(v(0))|\le\frac52r`$. By (1.8) and the conservation of the mass
```math
\sum_{|n|>L}\langle n\rangle^2|v_n(t)|^2\le\sum_{|n|>L}\langle n\rangle^2|v_n(0)|^2+C\eta+\sum_{|n|\le L}\langle n\rangle^2|J_n(v(t))-J_n(v(0))|\le C\big(L^2B^{-L}+\eta+L^{5/2}r\big)\le\tfrac12C_3L^{5/2}r,
```
if $`C_3`$ is chosen large enough; the constant $`C`$ in this estimate depends only on $`a,\lambda,C_0,N`$ and not on $`C_3`$. By continuity $`v(t)`$ stays in $`𝒰`$ for all these $`t`$, and $`\sum_n\langle n\rangle^2|J_n(v(t))-J_n(v(0))|\le CL^{5/2}r`$. With (1.6) this is the claim. $`\square`$

### 21.9 Proof of Theorem 9′

Let $`M<3+\mu`$ and $`\sigma<1`$ with the number $`\mu`$ of Proposition 21.4; so $`3+\mu`$ is $`5`$ or $`\frac{24}5`$ in (a) and $`6`$ in (b). We choose $`\theta<\frac12`$ with $`4+2\theta(\mu-1)>M`$ and $`2\theta>\sigma`$, and then $`N`$ with $`N(1-2\theta)\ge\mu\theta`$. For small $`\varepsilon`$ let $`L`$ be the smallest integer with $`r=C_1B^{-L}\le\eta^\theta`$. Then $`B^{-1}\eta^\theta<r\le\eta^\theta`$, $`L\le C\log\frac1\eta`$, and $`\eta\le cr^2`$ for small $`\varepsilon`$. Up to powers of $`\log\frac1\eta`$ and constants, Proposition 21.4 gives a change of the weighted sum by at most $`\varepsilon^2\eta^\theta=\varepsilon^{2+2\theta}`$ up to the time
```math
\min\Big(\eta^{-2-\theta(\mu-1)},\ \eta^{-2-N+\theta(2N+1)}\Big)=\eta^{-2-\theta(\mu-1)}=\varepsilon^{-4-2\theta(\mu-1)};\qquad(21.17)
```
the first number is the smaller one by the choice of $`N`$. This gives (21.6) for small $`\varepsilon`$. $`\square`$

*On Comment 4.* If $`u(0)=\varepsilon v`$ with $`\|v-v_0\|_1\le\varepsilon^{\sigma_0}`$, we take $`2\theta<\sigma_0`$. Then $`|J(v)-J|\le C\varepsilon^{\sigma_0}\le\frac r8`$ for small $`\varepsilon`$, and $`\sum_{|n|>L}\langle n\rangle^2|v_n|^2\le C(L^2B^{-L}+\varepsilon^{2\sigma_0})`$. So Step 5 is unchanged, up to constants, and with $`2\theta`$ close to $`\sigma_0`$ we get every $`M<4+(\mu-1)\sigma_0`$.

---

## 22. Entire data: no fixed time scale beyond all powers in the class $`𝒫`$

### 22.1 The theorem

A bounded family of entire data is given by numbers $`(K_a)_{a>0}`$ and the condition
```math
|u_n(0)|\le K_a\,\varepsilon\,e^{-a|n|}\qquad\text{for all }a>0,\ n\inℤ.\qquad(22.1)
```
Corollary 1.2 says that for such data the actions change by $`o(\varepsilon^2)`$ up to the time $`\varepsilon^{-M}`$, for every $`M`$. By Corollary 5.1 the time is longer than all powers, but it depends on the family. One can ask whether exponentially long times, as in the theorems of Nekhoroshev, Bambusi and Pöschel, are possible for all these families. In the class $`𝒫`$ the answer is negative, and the times in Corollary 1.2 cannot be improved if one wants one time scale for all families:

**Theorem 10.** *Let $`\lambda\ne0`$, and let $`F`$ be the function of Theorem 3. Let $`p:(0,1)\to(0,\infty)`$ be any function with $`\limsup_{\varepsilon\to0}p(\varepsilon)=\infty`$. There are numbers $`K_a`$ $`(a>0)`$, a sequence $`\varepsilon_j\to0`$ and solutions $`u^j`$ of the system with the Hamiltonian $`H_\lambda+F`$ such that $`u^j(0)`$ is a trigonometric polynomial,*
```math
|u^j_n(0)|\le K_a\,\varepsilon_j\,e^{-a|n|}\qquad\text{for all }a>0,\ n\inℤ,\ j\ge1,
```
*and*
```math
\big||u_4^j(T_j)|^2-|u_4^j(0)|^2\big|\ge\tfrac1{21}\varepsilon_j^2\qquad\text{for some }0< T_j\le\varepsilon_j^{-p(\varepsilon_j)} .
```

Together with Corollary 1.2 this gives: *for this $`F`$ and a function $`T(\varepsilon)>1`$ the actions of the solutions with the data (22.1) change by $`o(\varepsilon^2)`$ up to the time $`T(\varepsilon)`$ for all families $`(K_a)`$, uniformly in each family, if and only if there is a number $`M`$ with $`T(\varepsilon)\le\varepsilon^{-M}`$ for all small $`\varepsilon`$.* (If there is no such $`M`$, take $`p=\log T/\log\frac1\varepsilon`$.) So no time like $`\exp(\varepsilon^{-b})`$, $`b>0`$, or $`\exp\big(\log\frac1\varepsilon\cdot\log\log\log\frac1\varepsilon\big)`$ is possible for all families. An exponent $`b`$ which depends on the family does not help either: with $`p=\log\log\log\frac1\varepsilon`$ (for small $`\varepsilon`$) we obtain one family $`(K_a)`$ for which no time $`\exp(\varepsilon^{-b})`$, $`b>0`$, is possible. This concerns only the time; the size of the change is another question. The function $`F`$ is not local. For local equations the question is open, and it is also open for data $`\varepsilon v_0`$ with one fixed entire $`v_0`$.

### 22.2 Proof

*Step 1: what the proof of Theorem 3 gives for every $`B`$.* In Sections 4.2 to 4.11 of Part 1 the number $`a`$ is used only for the choice of the integer $`B`$ in (4.5) and in the paragraphs *Time* (for the final form of the bound for $`M`$) and *Data* of 4.11. So these sections prove: *for every integer $`B\ge2`$ there are $`M(B)<\infty`$ and $`\varepsilon_*(B)>0`$, which also depends on $`\lambda`$, such that for every $`0<\varepsilon\le\varepsilon_*(B)`$ there are a number $`m`$, a solution $`w(t)`$ of the system with the Hamiltonian $`\Lambda+Z_4+P`$, and $`0<T\le\varepsilon^{-M(B)}`$ with $`\big||w_4(T)|^2-|w_4(0)|^2\big|\ge0.08\,\varepsilon^2`$; $`w_\nu(t)=0`$ except for the frequencies*
```math
\nu\in\{1,3,5,7\}\cup\{2,4,\dots,10m+10\}\cup\{s\},\qquad s=m+2B+1;
```
*and for* $`0\le t\le T`$
```math
|w_\nu|^2\le2\varepsilon^2\ \ (\nu\le10,\ \nu\ne s),\qquad|w_\nu|^2\le2\varepsilon^2B^{-i}\ \ (10i+2\le\nu\le10i+10,\ \nu\text{ even},\ i\ge1),\qquad|w_s|^2=\varepsilon^2B^{-s/10}.\qquad(22.2)
```
(These are the bounds $`J_\nu\le2J_\nu^0`$ with $`J^0_\nu=1`$ for $`\nu\le7`$ odd, $`J^0_\nu=B^{-i}`$ for $`\nu=10i+2c+2`$, $`0\le c\le4`$, and $`J_s=g=B^{-s/10}`$.) In particular $`\|w(t)\|_1\le C\varepsilon`$ with an absolute constant $`C`$. Let $`\Phi`$ be the map in (4.4). Then $`u=\Phi(w)`$ is a solution for $`H_\lambda+F`$, and $`\big||u_4|^2-|w_4|^2\big|\le C\varepsilon^4`$, so for small $`\varepsilon`$, say again for $`\varepsilon\le\varepsilon_*(B)`$,
```math
\big||u_4(T)|^2-|u_4(0)|^2\big|\ge\tfrac1{20}\varepsilon^2 .
```

*Step 2: the data are bounded in the strip of width $`a`$, uniformly for all $`B\ge e^{20(a+1)}`$.* Let $`|w|_a=\sum_\nu|w_\nu|e^{a|\nu|}`$, and let $`B\ge e^{20(a+1)}`$. Then $`B^{-i/2}\le e^{-10(a+1)i}`$ and $`B^{-s/20}\le e^{-(a+1)s}`$, and (22.2) gives
```math
|w(0)|_a\le\sqrt2\,\varepsilon\Big(9\,e^{10a}+5\sum_{i\ge1}e^{-10(a+1)i}e^{a(10i+10)}\Big)+\varepsilon e^{-s}\le14\,e^{10a}\,\varepsilon .\qquad(22.3)
```
$`\Phi`$ is the time one map of a function $`\chi\in𝒫_2`$ with $`|\chi|\le\frac{|\lambda|}2`$. By (1.1) $`|X_\chi(w)|_a\le|\lambda||w|_a^3`$ for every $`a\ge0`$. So there is $`c_3>0`$, which depends only on $`\lambda`$, such that $`|w|_a\le c_3`$ implies $`|\Phi(w)|_a\le2|w|_a`$.

*Step 3: choice of the sequence.* For $`j\ge1`$ let $`B_j=j+1`$. Since $`\limsup p=\infty`$, we can choose $`0<\varepsilon_j\le\min(\varepsilon_*(B_j),\frac1j)`$ with $`p(\varepsilon_j)\ge M(B_j)`$. Let $`w^j`$ be the solution of Step 1 for $`B=B_j`$, $`\varepsilon=\varepsilon_j`$, with the time $`T_j\le\varepsilon_j^{-M(B_j)}\le\varepsilon_j^{-p(\varepsilon_j)}`$. The flow of $`H_\lambda+F`$ is continuous on small balls of $`H^1`$, uniformly on the compact time interval $`[0,T_j]`$. So we can replace the data $`\Phi(w^j(0))`$ by their truncation to $`|n|\le N_j`$, with a very large $`N_j`$, such that the solution $`u^j`$ with the truncated data satisfies $`\big||u_4^j(T_j)|^2-|u_4^j(0)|^2\big|\ge\frac1{21}\varepsilon_j^2`$. Truncation does not increase the norms $`|\cdot|_a`$.

Let $`a>0`$. There is $`j(a)`$ such that $`B_j\ge e^{20(a+1)}`$ and $`14e^{10a}\varepsilon_j\le c_3`$ for all $`j\ge j(a)`$. For these $`j`$ we have $`|u^j(0)|_a\le|\Phi(w^j(0))|_a\le28e^{10a}\varepsilon_j`$ by Step 2. For the finitely many $`j<j(a)`$ the number $`|u^j(0)|_a`$ is finite, because $`u^j(0)`$ is a trigonometric polynomial. So
```math
K_a:=\max\Big(28\,e^{10a},\ \max_{j< j(a)}\varepsilon_j^{-1}|u^j(0)|_a\Big)<\infty
```
has the required property. $`\square`$

---

The text goes on in [`NOTE-PART-4.md`](NOTE-PART-4.md) with Sections 23 to 25.
