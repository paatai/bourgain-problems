# Part 7. The Benjamin–Ono equation on the circle with an analytic Hamiltonian perturbation of size $`\varepsilon`$: changes of the actions which do not tend to $`0`$, and generic initial values

**The perturbation in this part is constructed for this purpose and is not local. The part is about the Benjamin–Ono equation; Kuksin's Problems 7.5 and 7.6, which are about local perturbations of the KdV equation, stay open.**

*Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). Three other AI agents, who had no part in writing the text, audited it. The first auditor examined Lemma 40.2, Proposition 40.4 and Remark 40.5 (`AUDIT-PART-7-A.md`). This auditor took Section 34 of Part 6 as given and found no error and no gap; two short additions to the proof of Proposition 40.4 and one to Remark 40.5 are carried out. The second auditor examined Sections 40.1, 40.3, 40.5 and Theorem 14 (`AUDIT-PART-7-B.md`). This auditor took Propositions 34.1 and 40.4 as given and found no gap, no wrong number and no wrong exponent; one missing and one wrong word in 40.5 are corrected. The third auditor examined Sections 39, 40.6, 40.7 and 41, with Theorem 15, the sources, the literature, and the logic of the whole (`AUDIT-PART-7-C.md`). This auditor found no error in a proof and no false theorem; the findings concern the summary, the meaning of the word "generic", the comparison with the theorem of Bambusi and Gérard, the credits and the references. After the audits the following was changed. The summary was rewritten. The comments 2 to 6 in 39.3 were made more exact; they now say what "generic" means here and why there is no contradiction to the theorem of Bambusi and Gérard, and they contain a short proof that $`F`$ is not local. What is used from Part 6 is stated in 40.4. The credits and the references were completed. In a few sentences the note follows a later version of the author, which is more exact than the text that the third report proposes. No theorem, no exponent and no constant was changed. Two more AI agents read the same version for the author; they found no error in a statement, and some corrections are due to them. There is no independent second proof of the text as a whole, and no blind reconstruction was made. But the reports contain second derivations of several steps: the first and the third one of Step 2 of Proposition 40.4, by commuting Hamiltonians; the second one of (40.17), of the limit in (iv) and of (40.4); the third one of Theorem 15 from Proposition 40.4. Line numbers in the audit reports refer to the audited version (49247 bytes, sha256 `e9fbdf097dabf677d077f3b6baee5dd4b5dd2119b9d7059ea9fd63e6d6fd956c`). Theorems 14 and 15 and Corollary 15.1 are also proved in the paper `papers/p136-drift-of-actions-non-local-perturbations.pdf` (Theorems 4 and 5 and Corollary 6 there), with larger constants in the bounds for the times. The text is not refereed, and no human has checked it.*

(Continuation of Part 6, which is one text in two files: `NOTE-PART-6-2.md` contains Section 34, and `NOTE-PART-6.md` contains Sections 33 and 35 to 38. The sections of this part have the numbers 39 to 41, the formulas the numbers (39.x), (40.x). Used as they are stated in the sources: the global Birkhoff coordinates of the Benjamin–Ono equation of P. Gérard, T. Kappeler and P. Topalov, see 39.1. Used from Part 6: Proposition 34.1 with its proof, which is in `NOTE-PART-6-2.md` and independent of the rest of Part 6. What is needed from it is stated at the beginning of 40.4, so this file can be read without Part 6. The functional is that of 35.2 with small changes; it is defined here again. The rest is proved here, by hand. The theorem of D. Bambusi and P. Gérard on the stability of finite gap states is used only for comparison and, in 39.3, comment 4, as it is stated in [BG].)

**What is shown.** D. Bambusi and P. Gérard proved a Nekhoroshev theorem for analytic Hamiltonian perturbations of size $`\varepsilon`$ of the Benjamin–Ono equation on the circle: solutions which start close to an $`N`$-gap state keep their actions almost constant for exponentially long times. We show that the closeness to a finite gap state cannot be omitted: for one functional $`F`$ the corresponding statement does not hold for all smooth initial values, and for generic initial values it does not hold for all small $`\varepsilon`$. $`F`$ is analytic and translation invariant and satisfies the hypotheses of their theorem. $`F`$ is constructed for this purpose. It is explicit in the Birkhoff coordinates, but it is not local, and nothing is proved for functionals of the form $`\int f(x,u)dx`$ or $`\int f(x,\partial_x^{-1}u)dx`$. Nothing is proved here for the KdV equation, for nonlinear Schrödinger equations, or for local perturbations of any of these equations. For the equation $`u_t=H\partial_x^2u-\partial_x(u^2)+\varepsilon\,\partial_x\nabla F(u)`$ the following holds. (1) There are smooth solutions, bounded in every Sobolev space, for which single actions, and also the integral $`E_4`$ of the unperturbed equation, change by a fixed amount, which does not depend on $`\varepsilon`$, within a time $`\varepsilon^{-1-o(1)}`$. Their initial values converge to a fixed smooth function as $`\varepsilon\to0`$ (Theorem 14). (2) For generic initial values $`u_0`$ in $`H^s`$, $`s\ge2`$, or in $`C^\infty`$ (a dense $`G_\delta`$-set which depends on $`\omega`$) there is a sequence $`\varepsilon_k\to0`$, which depends on $`u_0`$, such that for every $`k`$ some action $`\gamma_{n_k}`$ changes within such a time by more than $`\omega(\varepsilon_k)`$, where $`\omega`$ is any function with $`\omega(\varepsilon)\to0`$ which is given in advance (Theorem 15). The index $`n_k`$ may depend on $`k`$, and the change may tend to $`0`$. Statement (1) is the analogue, for the Benjamin–Ono equation and analytic functionals, of a problem of S. Kuksin on diffusion for the KdV equation. His Problems 7.5 and 7.6 themselves concern KdV with local perturbations and are not decided. In Part 6, for the KdV equation, the change tended to $`0`$ with $`\varepsilon`$, because the Hamiltonian is under control only near the origin. For the Benjamin–Ono equation the Hamiltonian is an explicit quadratic function of the actions, and no smallness is needed.

## 39. Results

### 39.1 The equation and its Birkhoff coordinates

Let $`𝕋=ℝ/2\piℤ`$, $`\langle f|g\rangle=\frac1{2\pi}\int_0^{2\pi}f\bar g\,dx`$, $`\|f\|^2=\langle f|f\rangle`$ and $`\hat u_n=\langle u|e^{inx}\rangle`$. For $`s\inℝ`$ let $`H^s_{r,0}`$ be the space of all real valued $`u`$ on $`𝕋`$ with $`\hat u_0=0`$ and $`\|u\|_s^2=\sum_{n\ne0}|n|^{2s}|\hat u_n|^2<\infty`$, and let $`C^\infty_{r,0}=\bigcap_sH^s_{r,0}`$. The Benjamin–Ono equation is
```math
u_t=H\partial_x^2u-\partial_x(u^2)=\partial_x\nablaℋ_{BO}(u),\qquadℋ_{BO}(u)=\frac1{2\pi}\int_0^{2\pi}\Big(\tfrac12\big(|\partial_x|^{1/2}u\big)^2-\tfrac13u^3\Big)dx,\qquad(39.1)
```
where $`H`$ is the Hilbert transform (the multiplier $`-i\,\mathrm{sgn}(n)`$) and $`\nabla`$ the gradient with respect to $`\langle\cdot|\cdot\rangle`$. The perturbed equation is
```math
u_t=H\partial_x^2u-\partial_x(u^2)+\varepsilon\,\partial_x\nabla F(u).\qquad(39.2)
```
This is the system (2.9) of [BG]. For $`r\ge0`$ let $`h^r`$ be the space of the complex sequences $`\zeta=(\zeta_n)_{n\ge1}`$ with $`|\zeta|_r^2=\sum_{n\ge1}n^{2r}|\zeta_n|^2<\infty`$. We use the following facts.

* (B1) There is a map $`\Phi:u\mapsto(\zeta_n(u))_{n\ge1}`$ which for every $`s>-\frac12`$ is a real analytic diffeomorphism from $`H^s_{r,0}`$ onto $`h^{s+1/2}`$; $`\Phi`$ and $`\Phi^{-1}`$ map bounded sets to bounded sets. ([BG], Theorem 2.1 and the text after it; [GKT], Theorem 1.1; for the bounded sets also [GKT20], Theorem 6 (iii) for $`-\frac12<s<0`$ and Proposition 5 in Appendix A for $`s\ge0`$.)
* (B2) $`\Phi`$ is symplectic: in the coordinates $`\zeta_n`$ an equation $`u_t=\partial_x\nablaℋ(u)`$ becomes $`\dot\zeta_n=i\,\partialℋ/\partial\bar\zeta_n`$. ([BG], (2.4).)
* (B3) With $`\gamma_n=|\zeta_n|^2`$ and $`S_n(\gamma)=\sum_{k\ge n}\gamma_k`$ we have $`\ ℋ_{BO}=\sum_{n\ge1}n^2\gamma_n-\sum_{n\ge1}S_n(\gamma)^2`$. ([GK], Proposition 8.1; [BG], (2.5)–(2.7).)
* (B4) $`\|u\|^2=2\sum_nn\gamma_n(u)`$, and $`\zeta_n(u(\cdot+\tau))=e^{in\tau}\zeta_n(u)`$. ([GK], Proposition 3.1, (2.17) and (4.1).)

The numbers $`\gamma_n(u)=|\zeta_n(u)|^2`$ are the actions ("gaps") of $`u`$. Let $`\Pi`$ be the orthogonal projection of $`L^2(𝕋,ℂ)`$ onto the Hardy space $`\lbrace f:\hat f_n=0\text{ for }n<0\rbrace`$. The Lax operator $`L_uf=-i\partial_xf-\Pi(uf)`$ on the Hardy space has the simple eigenvalues
```math
\lambda_n(u)=n-\sum_{k>n}\gamma_k(u)\qquad(n=0,1,2,\dots)\qquad(39.3)
```
([GK], (3.13)). Since $`L_u1=-\Pi u`$, the function
```math
E_4(u)=\langle L_u^41|1\rangle=\|L_u(\Pi u)\|^2=\|\partial_x\Pi u\|^2+\dots=\tfrac12\|u_x\|^2+\dots
```
is an integral of (39.1); the integrals $`\langle L_u^k1|1\rangle`$ for $`k=2`$ and $`k=3`$ are $`\frac12\|u\|^2`$ and $`ℋ_{BO}(u)`$. So $`E_4`$ plays the role of the integral $`𝒥_2=\int(\frac12u_{xx}^2+5uu_x^2+\frac52u^4)dx`$ of the KdV hierarchy in Part 6: it is the first one for which there is a question, because $`\|u\|`$ and $`ℋ_{BO}+\varepsilon F`$ are constant for (39.2), if $`F`$ is translation invariant.

### 39.2 The theorems

**Theorem 14.** *There is a function $`F`$ with the properties*

* (F1) *for every $`s>-\frac12`$ $`F`$ is real analytic on $`H^s_{r,0}`$ and bounded on bounded sets, and $`u\mapsto\partial_x\nabla F(u)`$ is a real analytic map from $`H^s_{r,0}`$ to $`H^s_{r,0}`$;*
* (F2) *$`F(u(\cdot+\tau))=F(u)`$ for all $`\tau`$;*

*such that the following holds. Let $`\kappa>0`$. There are a function $`u_0^*\in C^\infty_{r,0}`$, which depends only on $`\kappa`$, a number $`\varepsilon_0>0`$, and for every $`0<\varepsilon\le\varepsilon_0`$ a number*
```math
0< T_\varepsilon\le\varepsilon^{-1}\exp\big(205\,(\log\tfrac1\varepsilon)^{1/2}\big)\qquad(39.4)
```
*and a solution $`u^\varepsilon\in C^\infty([0,T_\varepsilon]\times𝕋)`$ of (39.2) with*

* (i) *$`u^\varepsilon(0)\to u_0^*`$ in $`C^\infty`$ as $`\varepsilon\to0`$, and for every $`s`$ the number $`C(s,\kappa)=\sup_{0<\varepsilon\le\varepsilon_0}\sup_{0\le t\le T_\varepsilon}\|u^\varepsilon(t)\|_s`$ is finite;*
* (ii) *$`|\gamma_n(u^\varepsilon(T_\varepsilon))-\gamma_n(u^\varepsilon(0))|\ge0.6\,\kappa`$ for $`n=13,14,15,17,20,22,23,24`$;*
* (iii) *$`|\lambda_n(u^\varepsilon(T_\varepsilon))-\lambda_n(u^\varepsilon(0))|\ge0.6\,\kappa`$ for $`n=13,15,16,20,21,23`$;*
* (iv) *$`E_4(u^\varepsilon(T_\varepsilon))-E_4(u^\varepsilon(0))\le-390\,\kappa^2`$.*

*For every $`s`$ we have $`C(s,\kappa)\to0`$ as $`\kappa\to0`$. For every fixed $`s\ge0`$ all this is also true with $`T_\varepsilon\le\varepsilon^{-1}(\log\frac1\varepsilon)^{408s+643}`$ in place of (39.4), if (i) is required only for the norm $`\|\cdot\|_s`$ with this $`s`$.*

So in every ball of $`H^s`$, however small, and also for large solutions, the change does not tend to $`0`$ with $`\varepsilon`$. $`F`$ is one fixed functional; $`\varepsilon_0`$ depends on $`\kappa`$.

For the second theorem let $`u^\varepsilon(t)`$, $`t\ge0`$, be the solution of (39.2) with $`u^\varepsilon(0)=u_0`$. For $`u_0\in H^s_{r,0}`$, $`s\ge2`$, it exists, and it is unique in $`C([0,T],H^2)`$ for every $`T`$ (Lemma 40.3).

**Theorem 15.** *Let $`F`$ be the functional of Theorem 14. Let $`X=H^s_{r,0}`$ with $`s\ge2`$ and $`𝒯(\varepsilon)=\varepsilon^{-1}(\log\frac1\varepsilon)^{408s+643}`$, or $`X=C^\infty_{r,0}`$ and $`𝒯(\varepsilon)=\varepsilon^{-1}\exp\big((\log\frac1\varepsilon)^{1/2}\big)`$. Let $`\omega:(0,1)\to(0,\infty)`$ be any function with $`\omega(\varepsilon)\to0`$ as $`\varepsilon\to0`$. There is a dense $`G_\delta`$-set $`𝒢\subset X`$ such that for every $`u_0\in𝒢`$ there are $`\varepsilon_k\to0`$, $`t_k\in[0,𝒯(\varepsilon_k)]`$ and $`n_k\ge1`$ with*
```math
|\gamma_{n_k}(u^{\varepsilon_k}(t_k))-\gamma_{n_k}(u_0)|\ \ge\ \max\Big(\omega(\varepsilon_k),\ \tfrac1{10}\gamma_{n_k}(u_0)\Big)\qquad(k=1,2,\dots).\qquad(39.5)
```

**Corollary 15.1.** *There is a dense $`G_\delta`$-set $`𝒢\subset X`$ such that for $`u_0\in𝒢`$ and all $`a,b,C>0`$ the estimate*
```math
|\gamma_n(u^\varepsilon(t))-\gamma_n(u_0)|\le C\varepsilon^a\qquad\text{for all }n\ge1,\ 0\le t\le\varepsilon^{-1-b}
```
*is false for arbitrarily small $`\varepsilon>0`$.*

*Proof.* Theorem 15 with $`\omega(\varepsilon)=1/\log\frac1\varepsilon`$; for small $`\varepsilon`$ we have $`𝒯(\varepsilon)\le\varepsilon^{-1-b}`$ and $`C\varepsilon^a<\omega(\varepsilon)`$. $`\square`$

So for this functional $`F`$ and generic initial values there is no Nekhoroshev estimate which is uniform in $`n`$ and holds for all small $`\varepsilon`$, even if the constants and exponents may depend on the initial value. (An estimate with constants $`C_n`$ which depend on $`n`$ is not excluded, because $`n_k`$ may tend to infinity.)

### 39.3 Comments

1. *The trivial time.* Along solutions of (39.2) we have $`|\frac d{dt}\gamma_n|\le C\varepsilon`$ with $`C`$ depending only on $`\|u(0)\|`$ (see 40.3). So a change of an action by a fixed amount needs at least the time $`c\,\varepsilon^{-1}`$, and the times in Theorem 14 are optimal up to the factor $`\exp(205(\log\frac1\varepsilon)^{1/2})`$, or up to a power of $`\log\frac1\varepsilon`$.
2. *The theorem of Bambusi and Gérard.* Theorem 2.2 of [BG] concerns the system (39.2) for functions $`F`$ which are analytic near the set $`𝒢_N`$ of the $`N`$-gap states ($`\gamma_n\ne0`$ for $`n\le N`$, $`\gamma_n=0`$ for $`n>N`$) in $`H^{1/2}_{r,0}`$ and whose vector field is there an analytic map to $`H^{1/2}_{r,0}`$, both bounded on bounded sets. It says: for all $`N`$ and $`0<E_m<E_M`$ there are positive constants $`\varepsilon_*,C_1,\dots,C_5`$, which depend on $`N,E_m,E_M`$ and $`F`$, such that for $`0<\varepsilon<\varepsilon_*`$ the following holds. If $`E_m\le\gamma_n(u_0)\le E_M`$ for $`n\le N`$ and $`\sum_{n>N}n^2\gamma_n(u_0)<C_1\varepsilon^{1/(2(N+1))}`$, then the actions change at most by $`C_2\varepsilon^{1/(2(N+1))}`$, and $`\sum_{n>N}n^2\gamma_n(u(t))\le C_3\varepsilon^{1/(2(N+1))}`$, for $`|t|\le C_4\exp(C_5\varepsilon^{-1/(2(N+1))})`$. The functional $`F`$ of Theorem 14 satisfies the hypotheses of this theorem for every $`N`$ (40.7). There is no contradiction: for the solutions of Theorem 14 the sum $`\sum_{n>N}n^2\gamma_n(u_0)`$ is, for every fixed $`N`$, bounded from below by a constant $`c_N\kappa>0`$ which does not depend on $`\varepsilon`$. The smallness condition cannot be replaced by $`\sum_{n>N}n^2\gamma_n(u_0)<\delta`$ with a number $`\delta>0`$ which does not depend on $`\varepsilon`$, however small $`\delta`$ is. For given $`N`$ take in (40.10) $`N'`$ with $`24N'\ge N`$, $`\zeta^{low}_n\ne0`$ for $`n\le N`$ and $`\zeta_n^{low}=0`$ for $`n>N`$, and a fixed $`\kappa`$. Then $`\sum_{n>N}n^2\gamma_n(u_0)\le C_\nu\kappa`$ is as small as we like, uniformly in $`\varepsilon`$, but an action changes by at least $`0.68\,\kappa`$ within the time $`\varepsilon^{-1-o(1)}`$. In $`H^s`$, $`s\ge2`$, and in $`C^\infty`$ the set of the initial values for which an estimate as in Corollary 15.1 holds for some $`a,b,C`$ and all small $`\varepsilon`$ is of the first category. In Theorem 14 the number of the gaps $`\gamma_n(u^\varepsilon)\ne0`$ grows like $`\log\frac1\varepsilon`$. [BG] write that their result "has to be confronted with the paper [BK05] in which a mechanism of possible instability of infinite dimensional tori was exhibited"; [BK05] is the paper of J. Bourgain and V. Kaloshin on finite-dimensional systems (see 41.3).
3. *Comparison with Kuksin's problem on diffusion.* For the perturbed KdV equation $`u_t=\frac14\partial_x(u_{xx}+3u^2+\varepsilon f(x,u))`$, with the integrals $`H_j`$ of the KdV hierarchy, S. Kuksin states in [K]: "Problem 7.6 (diffusion). For any $`\varepsilon>0`$ find a smooth solution $`u(t)`$ of (4.8) such that $`|H_j(u(T_\varepsilon))-H_j(u(0))|\ge\delta>0`$ for some $`T_\varepsilon>0`$, where $`j`$ and $`\delta`$ are $`\varepsilon`$-independent." (We read the problem so that the solutions are bounded independently of $`\varepsilon`$, as in his Problem 7.5. Without such a bound it is trivial for $`f=u^5`$; see Part 6, 33.3, comment 3.) Theorem 14 (iv) has the same form, but it is a statement about another equation and another class of perturbations: the Benjamin–Ono equation takes the place of KdV, the integral $`E_4`$ that of $`H_j`$, and one analytic functional which is not local and is constructed for this purpose takes the place of the local perturbation $`f(x,u)`$. In this other setting we get the change for all small $`\varepsilon`$, with bounds for the time and for all Sobolev norms. Theorem 14 is not a contribution to the solution of Problem 7.6 itself: for KdV with a local perturbation and solutions which are bounded in this sense nothing is proved here.
4. *What generic means here.* In the proof of Theorem 15 the moving modes lie higher and higher. (39.5) does not exclude $`n_k\to\infty`$, and then its right side tends to $`0`$, only more slowly than prescribed. The change relative to the size of the action is bounded from below by (39.5). We do not know whether for generic, or for a single, $`u_0`$ the change of one fixed action can be bounded from below for a sequence $`\varepsilon_k\to0`$. Theorem 15 speaks about a sequence $`\varepsilon_k`$, not about all small $`\varepsilon`$: from the theorem of [BG] and the same argument with Baire's theorem it follows that for generic $`u_0`$ there is also a sequence $`\varepsilon'_k\to0`$ along which every action changes by at most $`\frac1k`$ for $`|t|\le(\varepsilon'_k)^{-k}`$. "Generic" is meant in the sense of category; nothing is said about typical initial values in the sense of a measure. For the KdV equation with smoothing Hamiltonian perturbations the actions of typical solutions, for certain measures, are almost constant for times of the order $`\varepsilon^{-1}`$ ([HK], Theorem 4.7, Corollary 4.16 and Section 4.6). This cannot be compared with Theorem 15, whose times are longer by a factor which tends to $`\infty`$.

   *Proof of the statement on the sequence* $`\varepsilon'_k`$. Let $`𝒲_k`$ be the set of the $`u_0\in X`$ for which there is $`\varepsilon\in(0,\frac1k)`$ with $`|\gamma_n(u^\varepsilon(t))-\gamma_n(u_0)|\le\frac1k`$ for all $`n`$ and $`|t|\le\varepsilon^{-k}`$. Let $`v\in X`$ be an $`N`$-gap state. By 40.7 Theorem 2.2 of [BG] applies with $`E_m=\frac12\min_{n\le N}\gamma_n(v)`$, $`E_M=2\max_{n\le N}\gamma_n(v)`$. Take $`\varepsilon<\min(\frac1k,\varepsilon_*)`$ with $`\max(C_1,C_2,C_3)\,\varepsilon^{1/(2(N+1))}\le\frac1k`$ and $`C_4\exp(C_5\varepsilon^{-1/(2(N+1))})\ge\varepsilon^{-k}`$. For this fixed $`\varepsilon`$ the conditions (2.10), (2.11) of [BG] hold in a neighbourhood of $`v`$ in $`H^{1/2}`$, hence in $`X`$, and there (2.12), and for $`n>N`$ also (2.11) and (2.13), give the estimate. So $`𝒲_k`$ contains an open set which contains all finite gap states of [BG], and these are dense in $`X`$. Now apply Baire's theorem. $`\square`$ (Of [BG] only the theorem as it is stated is used, and from it only the existence of some neighbourhood of the finite gap state for each fixed small $`\varepsilon`$.)
5. *Exponentially decaying actions.* Kuksin adds to Problem 7.5, which asks to prove or to disprove a Nekhoroshev theorem for the perturbed KdV equation, that such a statement might be easier for $`u_0`$ which are analytic in a fixed strip. Remark 40.5 below shows for (39.2) that also a uniform exponential decay of the actions $`\gamma_n`$ does not prevent a fixed change within a time $`\varepsilon^{-1-b}`$, if the rate of the decay is small in terms of $`b`$. (We do not discuss how the decay of the actions is related to the analyticity of $`u`$.)
6. *Not local.* $`F`$ is not of the form $`\int f(x,u)dx`$ or $`\int f(x,\partial_x^{-1}u)dx`$ (the main example of [BG]). For these functionals nothing is proved. Proof of the first sentence. Suppose that $`F(u)=\int f(x,u)dx`$ for all small smooth $`u`$, with a smooth $`f`$. The part of degree $`18`$ of $`F`$ at $`u=0`$ is then $`\int c(x)u^{18}dx`$ with a smooth function $`c`$, and by (F2) we may replace $`c(x)`$ by its mean value $`\bar c`$. On the other hand $`\Phi(0)=0`$ by (B4), and $`𝖯`$ is a sum of homogeneous parts of the degrees $`18`$, $`48`$ and $`80`$; so this part is $`𝖯_{18}(d\Phi(0)u)`$ with $`𝖯_{18}=-\sum_c\gamma_{b_c}\,\mathrm{Re}\,\zeta^{Y_{c^+}}\ne0`$. By (B4) $`d\Phi(0)`$ commutes with the translations, so $`(d\Phi(0)u)_n`$ depends only on $`\hat u_n`$. For $`u=\cos x`$ only the mode $`1`$ is different from $`0`$, and $`𝖯_{18}`$ vanishes, because each of its monomials contains nine different modes. Hence $`\bar c\int\cos^{18}x\,dx=0`$, $`\bar c=0`$, and $`𝖯_{18}\circ d\Phi(0)=0`$. This is a contradiction, because $`d\Phi(0)`$ is invertible. For $`\int f(x,\partial_x^{-1}u)dx`$ the proof is the same. (Perturbations which are not local are not unusual in this context. [BG] write about their class that "typically the vector field is non local", and their second example, which gives their equation (2.17), is $`P(u)=2\pi^2|\hat u_1|^2`$; it is translation invariant and not local.)

### 39.4 Idea

By (B3) the Hamiltonian is, in the actions, a linear function minus the quadratic form $`\sum_nS_n(\gamma)^2`$. We use the resonant vectors of Part 6, i.e. the translates of the solution $`\lbrace 0,4,7,11\rbrace`$, $`\lbrace 1,2,9,10\rbrace`$ of the Prouhet–Tarry–Escott problem. They annihilate the linear function. The partial sums $`S_n`$ of such a vector have their support in the same block of $`12`$ modes. Hence the quadratic form is diagonal on the span of such vectors in disjoint blocks: they do not interact. So on a suitable affine subspace the Hamiltonian is *exactly* $`\mathrm{const}-24\kappa^2|P|^2`$, for actions of every size $`\kappa`$, and Proposition 34.1 can be applied to it without any smallness. Moreover a group of blocks in high modes moves independently of all lower modes. This gives, close to every finite gap state, initial values for which the actions in the group change. Theorem 15 follows by Baire's theorem.

---

## 40. Proofs

### 40.1 The functional

Let $`𝟏_n`$ be the unit vector at the mode $`n`$, $`𝐪(t)=\sum_{a\in\lbrace 0,4,7,11\rbrace }𝟏_{t+a}-\sum_{b\in\lbrace 1,2,9,10\rbrace }𝟏_{t+b}`$ as in 35.2, and for $`c=0,1,2,\dots`$
```math
D_c=2\,𝐪(24c+1),\qquad Y_c=2\,𝐪(24c+13),\qquad b_c=24c+4 .
```
The modes $`24c+1,\dots,24c+24`$ form the *cell* $`c`$. The supports $`\mathrm{supp}\,D_c`$, $`\mathrm{supp}\,Y_c`$ are the modes $`24c+n`$ with $`n\in\lbrace 1,2,3,5,8,10,11,12\rbrace`$ and $`n\in\lbrace 13,14,15,17,20,22,23,24\rbrace`$. They are disjoint and do not contain $`b_c`$, which we call the *switch mode* of the cell $`c`$. The numbers $`0,4,7,11`$ and $`1,2,9,10`$ have the same power sums of the orders $`0,1,2,3`$ (see (35.2)), so
```math
\sum_nn^r(D_c)_n=\sum_nn^r(Y_c)_n=0\qquad(r=0,1,2,3).\qquad(40.1)
```

*Chains.* Every integer $`c\ge0`$ can be written in exactly one way as $`c+1=2^\nu(2j+1)`$ with $`\nu,j\ge0`$. Let $`c^+=c+2^{\nu+1}`$, so $`c^++1=2^\nu(2j+3)`$. For fixed $`\nu`$ the cells $`c_j=2^\nu(2j+1)-1`$, $`j=0,1,2,\dots`$, form the *$`\nu`$-th chain*; $`c_j^+=c_{j+1}`$. Every cell belongs to exactly one chain. The chain $`\nu=0`$ consists of the cells $`c_j=2j`$.

For an integer vector $`k`$ with finite support let $`\zeta^k=\prod_{k_n>0}\zeta_n^{k_n}\prod_{k_n<0}\bar\zeta_n^{|k_n|}=\prod_n\gamma_n^{|k_n|/2}\,e^{ik\cdot\varphi}`$, where $`\zeta_n=\sqrt{\gamma_n}\,e^{i\varphi_n}`$. For $`D\in\lbrace D_c,Y_c\rbrace`$ let $`\gamma^{[D]}=\prod_{n\in\,\mathrm{supp}\,D}\gamma_n`$. We put
```math
𝖯(\zeta)=-\sum_{c\ge0}\Big\lbrace \mathrm{Re}\,\zeta^{D_c-2D_{c^+}}+\gamma_{b_c}\,\mathrm{Re}\,\zeta^{Y_{c^+}}+R_c(\zeta)\Big\rbrace ,\qquad(40.2)
```
```math
\begin{aligned}R_c={}&\gamma^{[D_c]}\gamma^{[Y_c]}\gamma^{[Y_{c^+}]}\,\mathrm{Re}\,\zeta^{Y_{c^+}-Y_c}+\gamma^{[Y_c]}\gamma^{[Y_{c^+}]}\,\mathrm{Re}\,\zeta^{Y_{c^+}+Y_c-D_c}\\&-\tfrac12\big(\gamma^{[Y_c]}\big)^2\mathrm{Re}\,\zeta^{2Y_{c^+}-D_c}-\tfrac12\big(\gamma^{[Y_{c^+}]}\big)^2\mathrm{Re}\,\zeta^{D_c-2Y_c}.\end{aligned}
```
With $`d_c=D_c\cdot\varphi`$, $`y_c=Y_c\cdot\varphi`$, $`A_c=y_{c^+}-y_c`$, $`B_c=y_{c^+}+y_c-d_c`$ and the identity (35.5), i.e. $`\cos A+\cos B-\frac12\cos(A+B)-\frac12\cos(A-B)=1-(1-\cos A)(1-\cos B)`$, we get
```math
\begin{aligned}-𝖯=\sum_{c\ge0}\Big\lbrace &\gamma^{[D_c]}\big(\gamma^{[D_{c^+}]}\big)^2\cos(d_c-2d_{c^+})+\gamma_{b_c}\gamma^{[Y_{c^+}]}\cos y_{c^+}\\&+\gamma^{[D_c]}\big(\gamma^{[Y_c]}\big)^2\big(\gamma^{[Y_{c^+}]}\big)^2\big[1-(1-\cos A_c)(1-\cos B_c)\big]\Big\rbrace .\end{aligned}\qquad(40.3)
```

**Lemma 40.1.** *$`𝖯`$ is real analytic on $`h^0`$ and bounded on bounded sets. For every $`r\ge0`$ the vector field $`𝖷_{𝖯}(\zeta)=(i\,\partial𝖯/\partial\bar\zeta_n)_{n\ge1}`$ is a real analytic map from $`h^r`$ to $`h^r`$, Lipschitz continuous on bounded sets, and $`|𝖷_{𝖯}(\zeta)|_r\le C_r(1+|\zeta|_0)^{79}|\zeta|_r`$. Every term in (40.2) is invariant under $`\varphi_n\mapsto\varphi_n+\alpha+n\beta`$ $`(\alpha,\beta\inℝ)`$.*

*Proof.* As for Lemma 35.1. We treat $`\zeta_n`$ and $`\bar\zeta_n`$ as independent complex variables, i.e. we replace $`\bar\zeta`$ by a second sequence, and $`|\zeta_n|`$ by the maximum of the two moduli. The term with the index $`c`$ is a polynomial in the variables of the cells $`c`$ and $`c^+`$, with a fixed number of monomials of the degrees $`48`$, $`18`$ and $`80`$ and with bounded coefficients. A cell occurs only in its own term and in that of its predecessor in the chain. So the term is at most $`C(1+|\zeta|_0)^{78}\max|\zeta_n|^2`$ with the maximum over the two cells. Hence the series converges absolutely, and its partial sums are bounded by $`C(1+|\zeta|_0)^{80}`$. The derivative with respect to $`\bar\zeta_n`$ or $`\zeta_n`$, $`n`$ in the cell $`c`$, is at most $`C(1+|\zeta|_0)^{78}\max|\zeta_{n'}|`$, where $`n'`$ runs through the cell $`c`$, its successor and its predecessor. For these $`n'`$ we have $`n\le72\,n'`$: we have $`n\le24(c+1)`$ and $`n'\ge c'+1`$ for $`n'`$ in the cell $`c'`$, and $`\frac{c+1}{c'+1}\le\frac{2j+1}{2j-1}\le3`$ if $`c'`$ is the predecessor of $`c`$. This gives the estimate for $`𝖷_{𝖯}`$, also in the complexified space. A pointwise limit of analytic functions with a common bound on each bounded set is analytic, and so is a locally bounded map into $`h^r`$ with analytic components. This gives the analyticity of $`𝖯`$ and $`𝖷_{𝖯}`$; by Cauchy's estimate the derivative of $`𝖷_{𝖯}`$ is bounded on bounded sets. The last claim follows from $`\sum k_n=\sum nk_n=0`$ for all exponents $`k`$ in (40.2), see (40.1). $`\square`$

*Remark.* Every monomial in (40.2) contains each of its modes at least twice (see the proof of Lemma 40.3(c)). So its derivative with respect to $`\bar\zeta_n`$ still contains a factor $`\zeta_n`$ or $`\bar\zeta_n`$, and $`|(𝖷_{𝖯}(\zeta))_n|\le C(1+|\zeta|_0)^{78}|\zeta_n|`$. This gives the estimate of the lemma with the exponent $`78`$ and a constant which does not depend on $`r`$, and also $`|\dot\gamma_n|\le C\varepsilon(1+|\zeta|_0)^{78}\gamma_n`$ along the solutions of (40.5).

Let $`F=𝖯\circ\Phi`$. By (B1), (B2) and Lemma 40.1 $`F`$ is real analytic on $`H^s_{r,0}`$ and bounded on bounded sets for every $`s>-\frac12`$, and
```math
\partial_x\nabla F(u)=d\Phi(u)^{-1}\,𝖷_{𝖯}(\Phi(u))\qquad(40.4)
```
is a real analytic map from $`H^s_{r,0}`$ to itself. This is (F1). (For $`-\frac12<s\le0`$ (40.4) follows from $`\lbrace \zeta_n,\zeta_k\rbrace =0`$, $`\lbrace \zeta_n,\bar\zeta_k\rbrace =-i\delta_{nk}`$ and $`\nabla\zeta_n(u)\in H^{s+1}`$ ([GKT], Corollary 4.1 and Proposition 4.1); for $`s>0`$ it is the restriction of the case $`s=0`$. The details are in Section 4.2 of `AUDIT-PART-7-B.md`.) (F2) follows from (B4) and Lemma 40.1.

### 40.2 The quadratic form on the resonant vectors

**Lemma 40.2.** *(a) $`S_n(𝐪(t))=-1`$ for $`n\in\lbrace t+1,t+8,t+9\rbrace`$, $`=1`$ for $`n\in\lbrace t+3,t+4,t+11\rbrace`$, and $`=0`$ for all other $`n\ge1`$.*

*(b) For all real $`p_c,p_c'`$, only finitely many of them $`\ne0`$, $`\ \sum_nS_n(v)^2=24\sum_c(p_c^2+p_c'^2)`$, where $`v=\sum_c(p_cD_c+p_c'Y_c)`$.*

*(c) For every summable sequence* $`\gamma`$
```math
\sum_{n\ge1}S_n(\gamma)S_n(𝐪(t))=\gamma_{t+4}+\gamma_{t+5}+\gamma_{t+6}+\gamma_{t+7}-\gamma_{t+1}-\gamma_{t+2}-\gamma_{t+9}-\gamma_{t+10}.
```

*Proof.* (a) Add the entries $`+1,-1,-1,0,+1,0,0,+1,0,-1,-1,+1`$ of $`𝐪(t)`$ at the modes $`t,\dots,t+11`$ from the right. (b) By (a) $`\sum_nS_n(𝐪(t))^2=6`$, and the support of $`S_\cdot(𝐪(t))`$ is contained in $`\lbrace t,\dots,t+11\rbrace`$. For $`D_c`$ and $`Y_c`$ these intervals are disjoint. (c) The left side is $`\sum_k\gamma_k\sum_{n\le k}S_n(𝐪(t))`$, and by (a) the inner sum is $`-1`$ for $`k\in\lbrace t+1,t+2,t+9,t+10\rbrace`$, $`1`$ for $`k\in\lbrace t+4,\dots,t+7\rbrace`$ and $`0`$ for the other $`k`$. $`\square`$

*The meaning.* By (B3) and (40.1), if $`\gamma^0`$ is a sequence for which the right side of (c) vanishes in each block which is used, then $`ℋ_{BO}(\gamma^0+v)=ℋ_{BO}(\gamma^0)-24\sum_c(p_c^2+p_c'^2)`$.

### 40.3 The flow

Let $`\omega_n(\zeta)=\partialℋ_{BO}/\partial\gamma_n=n^2-2\sum_{k\ge1}\min(k,n)|\zeta_k|^2`$. In the coordinates $`\zeta_n`$ (39.2) becomes
```math
\dot\zeta_n=i\,\omega_n(\zeta)\zeta_n+\varepsilon\,(𝖷_{𝖯}(\zeta))_n\quad(n\ge1),\qquad\text{or}\quad\dot\varphi_n=\frac{\partial𝒦}{\partial\gamma_n},\ \ \dot\gamma_n=-\frac{\partial𝒦}{\partial\varphi_n}\ \ (\gamma_n>0),\qquad𝒦=ℋ_{BO}+\varepsilon𝖯 .\qquad(40.5)
```

**Lemma 40.3.** *Let $`0\le\varepsilon\le1`$. (a) Let $`r\ge\frac12`$. For every $`\zeta(0)\in h^r`$ (40.5) has a unique solution $`\zeta\in C(ℝ,h^r)`$ (in the integrated sense). $`\sum|\zeta_n|^2`$ and $`\sum n|\zeta_n|^2`$ are constant. For fixed $`t`$ the map $`\zeta(0)\mapsto\zeta(t)`$ is continuous on $`h^r`$.*

*(b) Let $`u_0\in H^s_{r,0}`$, $`s\ge2`$, and let $`\zeta`$ be the solution of (40.5) with $`\zeta(0)=\Phi(u_0)`$. Then $`u=\Phi^{-1}(\zeta)\in C(ℝ,H^s)`$ is a solution of (39.2). Every solution in $`C([0,T],H^2)`$ with the same initial value is equal to it on $`[0,T]`$. (c) If $`\zeta_n(0)=0`$, then $`\zeta_n(t)=0`$ for all $`t`$. If $`\zeta_n(0)=0`$ for all large $`n`$, then $`u=\Phi^{-1}(\zeta)\in C^\infty(ℝ\times𝕋)`$.*

*Proof.* (a) Let $`z_n=e^{-in^2t}\zeta_n`$. Then $`\dot z_n=-2i\sum_k\min(k,n)|z_k|^2\,z_n+\varepsilon e^{-in^2t}\big(𝖷_{𝖯}((e^{ik^2t}z_k)_k)\big)_n`$. As $`\sum_k\min(k,n)|z_k|^2\le|z|_{1/2}^2`$, the first term is a map of $`h^r`$ into itself which is Lipschitz continuous on bounded sets; by Lemma 40.1 the same is true for the second one, uniformly in $`t`$, and it is continuous in $`t`$. So there is a unique local solution, which depends continuously on the initial value. By the invariance of each term of $`𝖯`$ we have $`\mathrm{Re}\,\sum_n\bar\zeta_n(𝖷_{𝖯}(\zeta))_n=\mathrm{Re}\,\sum_nn\bar\zeta_n(𝖷_{𝖯}(\zeta))_n=0`$ for $`\zeta\in h^{1/2}`$ (first for each term, then for the sum), so the two sums are constant. From $`\frac d{dt}|z|_r^2\le2\varepsilon|𝖷_{𝖯}(\zeta)|_r|\zeta|_r\le2C_r(1+|\zeta|_0)^{79}|\zeta|_r^2`$ we see that $`|\zeta(t)|_r`$ grows at most exponentially. So the solution is global.

(b) We have $`\zeta\in C(ℝ,h^{s+1/2})\cap C^1(ℝ,h^{s-3/2})`$, and $`\Phi^{-1}:h^{s-3/2}\to H^{s-2}`$ is analytic. So $`u\in C(ℝ,H^s)\cap C^1(ℝ,H^{s-2})`$ and $`u_t=d\Phi^{-1}(\zeta)\big[(i\omega_n(\zeta)\zeta_n)_n\big]+\varepsilon\,\partial_x\nabla F(u)`$ by (40.4). The first term is equal to $`H\partial_x^2u-\partial_x(u^2)`$ for smooth $`u`$ by (B2), (B3), and then for $`u\in H^s`$, because both are continuous maps from $`H^s`$ to $`H^{s-2}`$. *Uniqueness.* Let $`u_1,u_2`$ be two solutions in $`C([0,T],H^2)`$, $`w=u_1-u_2`$ and $`𝒳=\partial_x\nabla F`$. $`𝒳`$ is a $`C^1`$ map on $`L^2_{r,0}`$, and balls of $`H^1`$ are convex and relatively compact in $`L^2`$; so $`\|𝒳(u_1)-𝒳(u_2)\|\le C\|w\|`$. As $`w_t=H\partial_x^2w-\partial_x((u_1+u_2)w)+\varepsilon(𝒳(u_1)-𝒳(u_2))`$, $`\langle H\partial_x^2w|w\rangle=0`$ and $`\langle\partial_x((u_1+u_2)w)|w\rangle=\frac12\langle(u_1+u_2)_xw|w\rangle`$, we get $`\frac d{dt}\|w\|^2\le C\|w\|^2`$ and $`w=0`$.

(c) Every monomial in (40.2) contains each of its modes at least twice, because the components of $`D_c`$, $`Y_c`$ are $`\pm2`$ or $`0`$ and $`\gamma_n=\zeta_n\bar\zeta_n`$. So $`(𝖷_{𝖯}(\zeta))_n=0`$ if $`\zeta_n=0`$. Hence for every set $`M`$ of modes the space $`\lbrace \zeta:\zeta_n=0\text{ for }n\notin M\rbrace`$ is invariant under (40.5). If $`M`$ is finite, $`\zeta(t)`$ is a smooth curve in a finite-dimensional subspace of all $`h^r`$, and $`\Phi^{-1}:h^{s'+1/2}\to H^{s'}`$ is analytic for every $`s'`$. So $`u\in C^\infty(ℝ,H^{s'})`$ for every $`s'`$. $`\square`$

*Comment 1 in 39.3.* By (40.5) and (40.3) $`|\dot\gamma_n|=\varepsilon|\partial𝖯/\partial\varphi_n|\le C\varepsilon(1+|\zeta|_0)^{80}`$, and $`|\zeta|_0^2=\sum\gamma_n\le\frac12\|u\|^2`$ is constant.

### 40.4 Orbits in one chain

*What is used from Part 6.* Let $`m\ge1`$ be an integer and $`K=m+2`$. We write the points of $`ℝ^{2m+3}`$ as $`X=(d_0,\dots,d_m,y_0,\dots,y_{m+1})`$ and $`P=(P_{d_0},\dots,P_{d_m},P_{y_0},\dots,P_{y_{m+1}})`$. Section 34 concerns the linear forms
```math
e_j=d_j-2d_{j+1}\ (0\le j< m),\quad e_m=y_{m+1},\qquad A_j=y_{j+1}-y_j,\quad B_j=y_{j+1}+y_j-d_j\ (0\le j\le m)\qquad(34.1)
```
and Hamiltonians of the form
```math
𝖧(P,X)=𝗁(P)-V(P,X),\qquad V=\sum_{j=0}^mU_j(P)(1-\cos e_j)+\sum_{j=0}^mW_j(P)(1-\cos A_j)(1-\cos B_j)\qquad(34.2)
```
with smooth functions $`𝗁,U_j,W_j`$ on $`ℝ^{2m+3}`$. The hypotheses are, with numbers $`0<𝗐\le𝗎`$ and $`\Lambda\ge1`$, for all $`P`$ and $`X`$ and for $`0\le j\le m`$:

* (A1) $`𝗎\le U_j\le\Lambda𝗎`$ and $`𝗐\le W_j\le\Lambda𝗐`$;
* (A2) $`|𝖧-\frac12|P|^2|\le\frac1{100}`$, $`|\partial_P𝖧-P|\le\frac1{100}`$, $`|\partial_P^2𝖧-\mathrm{Id}|\le\frac1{100}`$ (operator norm);
* (A3) $`|\partial_PV|^2\le10^{-4}V`$;
* (A4) $`r_e:=(𝗐/𝗎)^{1/4}\le\frac1{20K}`$, $`K\Lambda𝗎\le10^{-3}`$, $`K\Lambda\sqrt{𝗐}\le10^{-8}`$ and $`2^{-m}\le c_*K^{-15}\Lambda^{-2}\sqrt{𝗐}`$, where $`c_*=10^{-9}c_1c_2^2`$ with $`c_1=160^{-4}`$ and $`c_2=10^{-4}c_1`$.

For $`x\in[0,\frac12]`$ let $`\theta_0(x)=x`$ and $`\theta_{j+1}(x)=\min(\theta_j(x),2^{-j}-\theta_j(x))`$; then $`0\le\theta_j\le2^{-j}`$. Let $`N=2^{m-1}`$ and $`x_i=i2^{-m}`$ for $`0\le i\le N`$, and let $`v_i`$ be the vector with $`d_j(v_i)=2^{-j}`$ $`(0\le j\le m)`$ and $`y_j(v_i)=\theta_j(x_i)`$ $`(0\le j\le m+1)`$. Let $`P_i`$ be the point of the set $`\lbrace 𝗁\le\frac12\rbrace`$ at which $`P\cdot v_i`$ is maximal. Then $`𝗁(P_i)=\frac12`$ and $`\nabla𝗁(P_i)=\mu_iv_i`$ with $`0.70\le\mu_i\le1.02`$. Proposition 34.1 says: *under the hypotheses (A1)–(A4) there are numbers $`0=\tau_0<\tau_1<\dots<\tau_{N+1}=\sigma_1\le4\pi4^m`$ and a solution $`(P,X)`$ of $`P'=-\partial_X𝖧`$, $`X'=\partial_P𝖧`$ on $`[0,\sigma_1]`$ with $`𝖧=\frac12`$, $`X(0)=0`$ and*
```math
|P(\sigma)-P_i|\le\delta_*:=13\,(K\Lambda\sqrt{𝗐})^{1/3}\qquad\text{for }\tau_i\le\sigma\le\tau_{i+1},\ 0\le i\le N .\qquad(34.4)
```
(The equation $`X(0)=0`$ is not in the statement in Part 6. It is in the proof there: the orbit starts at $`g_0+\xi_0`$ with $`g_0=0`$ and $`\xi_0=0`$, see 34.6.)

*The parameters.* We write $`\ell=\log\frac1\varepsilon`$. Let $`\kappa>0`$, and let $`\rho`$ be one of the functions
```math
\rho=\ell^{-(2s+3)}\ \ (s\ge0\text{ fixed})\qquad\text{or}\qquad\rho=\exp(-\ell^{1/2})\qquad(40.6)
```
of $`\varepsilon`$. "Small $`\varepsilon`$" means $`\varepsilon\le\varepsilon_0`$, where $`\varepsilon_0`$ depends only on $`\kappa`$ and on the choice of $`\rho`$. For every $`A>0`$ we have $`\rho^{-A}\le\varepsilon^{-1/100}`$ and $`\rho\le\ell^{-3}`$ for small $`\varepsilon`$ (depending on $`A`$). Let
```math
𝗎=\frac\varepsilon{48}\kappa^{22}\rho^{24},\qquad𝗐=\frac\varepsilon{48}\kappa^{38}\rho^{40},\qquad\Lambda=\rho^{-41},\qquad(40.7)
```
let $`m\ge1`$ be the smallest integer with $`2^m\ge c_*^{-1}\ell^{15}\Lambda^2𝗐^{-1/2}`$, with $`c_*`$ from (A4) in 34.1, and $`K=m+2`$. Then $`m=\frac12\log_2\frac1\varepsilon+O(\log\ell+\log\frac1\rho)`$, so $`K\le\ell`$ for small $`\varepsilon`$, since $`\frac1{2\log2}<0.73`$. Let $`\rho_j=\max(2^{-j},\rho)`$.

Let $`\nu\ge0`$, and let $`c_j`$ be the cells of the $`\nu`$-th chain. Let
```math
E=\bigcup_{j=0}^m\,\mathrm{supp}\,D_{c_j}\cup\bigcup_{j=0}^{m+1}\,\mathrm{supp}\,Y_{c_j}\cup\lbrace b_{c_m}\rbrace .
```
*Reference actions.* For $`n\in E`$ in the cell $`c_j`$ let
```math
J_n^0=12\rho_j\ \text{ for }\ n\in\lbrace 24c_j+5,\,24c_j+8,\,24c_j+17,\,24c_j+20\rbrace ,\qquad J^0_{b_{c_m}}=\rho,\qquad J_n^0=6\rho_j\ \text{ for all other }n.\qquad(40.8)
```
The four special modes are the modes $`t+4`$, $`t+7`$ for the blocks $`𝐪(t)`$ with $`t=24c_j+1`$ and $`t=24c_j+13`$. For $`P=(P_{d_0},\dots,P_{d_m},P_{y_0},\dots,P_{y_{m+1}})\inℝ^{2m+3}`$ let $`\Delta(P)=\sum_{j=0}^mP_{d_j}D_{c_j}+\sum_{j=0}^{m+1}P_{y_j}Y_{c_j}`$. As in 34.1 let $`N=2^{m-1}`$ and
```math
v_0=(1,\tfrac12,\dots,2^{-m};\,0,\dots,0),\qquad v_N=(1,\tfrac12,\dots,2^{-m};\,\tfrac12,\tfrac12,0,\dots,0).
```

**Proposition 40.4.** *For small $`\varepsilon`$ there are a number $`T`$ with*
```math
0< T\le\varepsilon^{-1}\ell^{31}\rho^{-204}\qquad(40.9)
```
*and a smooth function $`P:[0,T]\toℝ^{2m+3}`$, both depending on $`\varepsilon,\kappa`$ and $`\rho`$ but not on $`\nu`$, with the following properties.*

*(a) $`|P_{d_j}(t)|\le1.04\rho_j`$ and $`|P_{y_j}(t)|\le1.04\rho_j`$ for all $`j`$ and $`t`$. So $`|\Delta(P(t))_n|\le0.35\,J_n^0`$ for $`n\in E`$, and $`\Delta(P(t))_n=0`$ for $`n=b_{c_m}`$.*

*(b) $`|P(0)-\mu_0v_0|\le\frac\rho{50}`$ and $`|P(T)-\mu_Nv_N|\le\frac\rho{50}`$ with numbers $`\mu_0,\mu_N\in[0.70,1.02]`$, and $`\mu_0\to\frac{\sqrt3}2`$, $`\mu_N\to\sqrt{6/11}`$ as $`\varepsilon\to0`$.*

*(c) Let $`N'`$ be an integer with $`0\le N'\le2^\nu-1`$, and let $`\zeta^{low}_n\inℂ`$ for $`1\le n\le24N'`$. Let $`\zeta(t)`$ be the solution of (40.5) with the initial value*
```math
\zeta_n(0)=\zeta_n^{low}\ (n\le24N'),\qquad\zeta_n(0)=\big(\kappa(J^0+\Delta(P(0)))_n\big)^{1/2}\ (n\in E),\qquad\zeta_n(0)=0\ \text{for all other }n.\qquad(40.10)
```
*Then for $`0\le t\le T`$ $`\ |\zeta_n(t)|^2=\kappa\,(J^0+\Delta(P(t)))_n`$ for $`n\in E`$, and $`\zeta_n(t)=0`$ if $`n>24N'`$ and $`n\notin E`$.*

*Proof.* **Step 1: an invariant subspace.** The cells of the $`\nu`$-th chain are $`\ge2^\nu-1\ge N'`$. So the modes $`n\le24N'`$ belong to cells of other chains, and $`E`$ is disjoint from $`\lbrace 1,\dots,24N'\rbrace`$. By Lemma 40.3(c) the space of all $`\zeta`$ with $`\zeta_n=0`$ for $`n\notin\lbrace 1,\dots,24N'\rbrace \cup E`$ is invariant under (40.5). A monomial of (40.2) which does not vanish on this space has all its modes in $`\lbrace 1,\dots,24N'\rbrace`$ or all in $`E`$, because the two cells of a term of (40.2) belong to the same chain. So on the space $`𝖯=𝖯_{low}+𝖯_E`$, where $`𝖯_{low}`$ depends only on the modes $`\le24N'`$ and $`𝖯_E`$ only on those in $`E`$. The modes $`b_{c_j}`$, $`j\ne m`$, and the modes of $`D_{c_j}`$, $`j>m`$, do not belong to $`E`$, and every term which contains one of them vanishes on the space. So the terms of $`𝖯_E`$ are those with $`\cos(d_{c_j}-2d_{c_{j+1}})`$, $`j<m`$, with $`\gamma_{b_{c_m}}\cos y_{c_{m+1}}`$, and with $`A_{c_j},B_{c_j}`$, $`j\le m`$.

**Step 2: the equations in $`E`$.** Let $`d_j=D_{c_j}\cdot\varphi`$, $`y_j=Y_{c_j}\cdot\varphi`$, $`X=(d_0,\dots,d_m,y_0,\dots,y_{m+1})`$, and let $`e_j,A_j,B_j`$ be the forms (34.1). $`𝖯_E`$ depends on the angles only through $`X`$. Put
```math
ℋ(P,X)=\tfrac12|P|^2-\frac\varepsilon{48\kappa^2}\,𝖯_E\big(\kappa(J^0+\Delta(P)),X\big),\qquad(40.11)
```
where we have written $`𝖯_E`$ as a function of the actions and of $`X`$. We claim: *if $`P(t),X(t)`$ satisfy*
```math
\dot P=48\kappa\,\partial_Xℋ(P,X),\qquad\dot X=-48\kappa\,\partial_Pℋ(P,X)\qquad(40.12)
```
*on $`[0,T]`$ with $`X(0)=0`$, and if all $`(J^0+\Delta(P(t)))_n`$, $`n\in E`$, are positive, then the solution of (40.5) with the initial value (40.10) satisfies the assertion of (c).* Let $`\zeta_n(t)`$, $`n\le24N'`$, be the solution of $`\dot\zeta_n=i\big(n^2-2\sum_{k\le24N'}\min(k,n)|\zeta_k|^2-2nM\big)\zeta_n+\varepsilon(𝖷_{𝖯_{low}}(\zeta))_n`$ with $`\zeta_n(0)=\zeta_n^{low}`$ and the constant $`M=\kappa\sum_{n\in E}J_n^0`$. It exists for all $`t`$, because $`\sum_{n\le24N'}|\zeta_n|^2`$ is constant, by the invariance of each term of $`𝖯_{low}`$, as in Lemma 40.3(a). For $`n\in E`$ let $`\gamma_n(t)=\kappa(J^0+\Delta(P(t)))_n`$, and let $`\varphi_n(t)`$ be the solution of
```math
\dot\varphi_n=n^2-2\sum_{k\le24N'}k|\zeta_k(t)|^2-2\sum_{k\in E}\min(k,n)\gamma_k(t)+\varepsilon\,\frac{\partial𝖯_E}{\partial\gamma_n}(\gamma(t),X(t)),\qquad\varphi_n(0)=0 .
```
We compute $`D\cdot\dot\varphi`$ for $`D=D_{c_j}`$ and $`D=Y_{c_j}`$. By (40.1) $`\sum n^2D_n=\sum D_n=0`$, so the first two terms do not contribute. As $`\sum_k\min(k,n)\gamma_k=\sum_{l\le n}S_l(\gamma)`$, the third one gives $`-2\sum_lS_l(\gamma)S_l(D)`$ with $`\gamma=\kappa(J^0+\Delta(P))`$ on $`E`$ and $`\gamma=0`$ elsewhere. The part with $`J^0`$ vanishes by Lemma 40.2(c): for $`D=2𝐪(t')`$ it is $`-4\kappa(12\rho_j+12\rho_j-4\cdot6\rho_j)=0`$; the modes $`t'+5`$, $`t'+6`$ are not in $`E`$, and the mode $`b_{c_m}`$ is $`t'+3`$ in the block of $`D_{c_m}`$ and does not occur. The part with $`\Delta(P)`$ is by Lemma 40.2(b) $`-48\kappa P_{d_j}`$ or $`-48\kappa P_{y_j}`$. Hence
```math
D_{c_j}\cdot\dot\varphi=-48\kappa P_{d_j}+\varepsilon D_{c_j}\cdot\partial_\gamma𝖯_E=-48\kappa\,\partial_{P_{d_j}}ℋ=\dot d_j,
```
and in the same way for $`y_j`$. Therefore $`D_{c_j}\cdot\varphi(t)=d_j(t)`$, $`Y_{c_j}\cdot\varphi(t)=y_j(t)`$ for all $`t`$. Moreover $`\dot\gamma=\kappa\Delta(\dot P)=48\kappa^2\Delta(\partial_Xℋ)=-\varepsilon\Delta(\partial_X𝖯_E)=-\varepsilon\,\partial_\varphi𝖯_E`$. Finally $`\sum_{n\in E}\gamma_n(t)=M`$ by (40.1). So all equations (40.5) are satisfied, and by uniqueness we have found the solution with (40.10).

**Step 3: Proposition 34.1.** Let $`\Upsilon`$ be a smooth function on $`ℝ`$ with values in $`[\frac14,2]`$, bounded derivatives and $`\Upsilon(r)=r`$ on $`[\frac12,\frac32]`$ (as in 36.4), and let $`\tilde J_n(P)=J_n^0\Upsilon(1+\Delta(P)_n/J_n^0)`$, $`n\in E`$. We replace $`J^0+\Delta(P)`$ in (40.11) by $`\tilde J(P)`$ and subtract the constant which makes the value at $`(0,0)`$ zero. By (40.3) this gives a Hamiltonian $`𝖧(P,X)=𝗁(P)-V(P,X)`$ of the form (34.2) with
```math
\begin{gathered}U_j=\tfrac\varepsilon{48}\kappa^{22}\tilde J^{[D_{c_j}]}\big(\tilde J^{[D_{c_{j+1}}]}\big)^2\ (j< m),\qquad U_m=\tfrac\varepsilon{48}\kappa^7\rho\,\tilde J^{[Y_{c_{m+1}}]},\qquad W_j=\tfrac\varepsilon{48}\kappa^{38}\tilde J^{[D_{c_j}]}\big(\tilde J^{[Y_{c_j}]}\tilde J^{[Y_{c_{j+1}}]}\big)^2,\\𝗁(P)=\tfrac12|P|^2+\sum_{j=0}^m\big[U_j(P)-U_j(0)+W_j(P)-W_j(0)\big].\end{gathered}
```
(The three kinds of terms have the degrees $`24`$, $`9`$, $`40`$ in $`\gamma`$, and one divides by $`48\kappa^2`$.) We check the hypotheses for small $`\varepsilon`$; $`C`$ denotes constants which depend only on $`\kappa`$.

(A1). $`\rho\le\tilde J_n\le24`$ for $`n\ne b_{c_m}`$. So $`U_j\ge𝗎`$ for $`j<m`$, $`U_m\ge\frac\varepsilon{48}\kappa^7\rho^9=(\kappa\rho)^{-15}𝗎\ge𝗎`$, $`W_j\ge𝗐`$; and $`U_j\le24^{24}\rho^{-24}𝗎`$, $`U_m\le24^8\kappa^{-15}\rho^{-23}𝗎`$, $`W_j\le24^{40}\rho^{-40}𝗐`$, which is $`\le\Lambda𝗎`$, $`\Lambda𝗎`$, $`\Lambda𝗐`$ for small $`\varepsilon`$. Also $`𝗐=(\kappa\rho)^{16}𝗎\le𝗎`$.

(A2), (A3). Each $`\tilde J_n`$ depends on one component of $`P`$ only, $`|\partial\tilde J_n|\le C`$ and $`|\partial^2\tilde J_n|\le C\rho^{-1}`$. So $`|\partial_PU_j|\le C\rho^{-1}U_j`$, $`|\partial_P^2U_j|\le C\rho^{-2}U_j`$, and the same holds for $`W_j`$. Hence $`𝖧-\frac12|P|^2`$ and its first two derivatives with respect to $`P`$ are at most $`CK\Lambda𝗎\rho^{-2}\le\varepsilon^{1/2}`$, which gives (A2) and
```math
\sup_P|\nabla𝗁(P)-P|\le\varepsilon^{1/2}\le\tfrac\rho{100},\qquad\sup_P\big|𝗁(P)-\tfrac12|P|^2\big|\le\varepsilon^{1/2}.\qquad(40.13)
```
Moreover $`|\partial_PV|^2\le C\rho^{-2}V^2\le C\rho^{-2}K\Lambda𝗎\,V\le10^{-4}V`$.

(A4). $`r_e=(𝗐/𝗎)^{1/4}=(\kappa\rho)^4\le\kappa^4\ell^{-12}\le\frac1{20K}`$. $`K\Lambda𝗎`$ and $`K\Lambda\sqrt{𝗐}`$ are $`\varepsilon`$ and $`\varepsilon^{1/2}`$ up to factors $`\le\varepsilon^{-1/4}`$. The last condition holds by the choice of $`m`$ and by $`K\le\ell`$.

*The orbit.* Let $`(\hat P,\hat X)(\sigma)`$, $`0\le\sigma\le\sigma_1\le4\pi4^m`$, be the solution of $`\hat P'=-\partial_X𝖧`$, $`\hat X'=\partial_P𝖧`$ from Proposition 34.1. It starts at $`\hat X(0)=0`$. For small $`\varepsilon`$ $`\delta_*\le\frac\rho{100}`$, so by (34.4), $`\nabla𝗁(P_i)=\mu_iv_i`$ and (40.13)
```math
|\hat P(\sigma)-\mu_iv_i|\le\tfrac\rho{50}\qquad(\tau_i\le\sigma\le\tau_{i+1},\ 0\le i\le N).\qquad(40.14)
```
The components of $`v_i`$ are $`2^{-j}`$ and $`\theta_j(x_i)\le2^{-j}`$, and $`0.70\le\mu_i\le1.02`$ by 34.2. So the components of $`\hat P`$ are at most $`1.02\cdot2^{-j}+\frac\rho{50}\le1.04\rho_j`$ in absolute value, and $`|\Delta(\hat P)_n|\le2.08\rho_j\le0.35J_n^0`$. Therefore the truncation is not active near the orbit, and $`(\hat P,\hat X)`$ is a solution of $`\hat P'=-\partial_Xℋ`$, $`\hat X'=\partial_Pℋ`$. Since $`ℋ`$ is even in $`X`$, $`P(t)=\hat P(48\kappa t)`$, $`X(t)=-\hat X(48\kappa t)`$ is a solution of (40.12) for $`0\le t\le T:=\frac{\sigma_1}{48\kappa}`$ with $`X(0)=0`$. This proves (a), and (c) by Step 2. By (40.3) and (40.8) the functions $`ℋ(P,X)`$ and $`𝖧(P,X)`$ do not depend on $`\nu`$. We take the same solution of Proposition 34.1 for all $`\nu`$; so $`T`$ and $`P`$ do not depend on $`\nu`$.

(b) follows from (40.14) with $`i=0`$ at $`\sigma=0`$ and $`i=N`$ at $`\sigma=\sigma_1`$ (for $`v_N`$: $`x_N=\frac12`$ gives $`\theta_0=\theta_1=\frac12`$ and $`\theta_j=0`$ for $`j\ge2`$). By (40.13) and $`𝗁(P_i)=\frac12`$ we have $`|P_i|\to1`$, so $`\mu_i|v_i|=|\nabla𝗁(P_i)|\to1`$, and $`|v_0|^2\to\sum4^{-j}=\frac43`$, $`|v_N|^2\to\frac43+\frac12=\frac{11}6`$.

*Time.* By the choice of $`m`$ (for small $`\varepsilon`$ we have $`m\ge2`$)
```math
T\le\frac{4\pi4^m}{48\kappa}\le\frac C\kappa\,\ell^{30}\Lambda^4𝗐^{-1}=C\,\varepsilon^{-1}\ell^{30}\rho^{-164-40}\le\varepsilon^{-1}\ell^{31}\rho^{-204}.\qquad\square
```

*Remark (another way to see the decoupling; it is not used).* Let $`L=24N'`$, let $`\gamma=\gamma_{low}+\gamma_E`$ be the decomposition of the sequence of the actions into the parts on the modes $`\le L`$ and on $`E`$, and let $`M=\sum_{n\in E}\gamma_n`$, $`p=\sum_{k\le L}k\gamma_k`$. Since $`S_n(\gamma)=S_n(\gamma_{low})+M`$ for $`n\le L`$ and $`S_n(\gamma)=S_n(\gamma_E)`$ for $`n>L`$,
```math
ℋ_{BO}(\gamma)=ℋ_{BO}(\gamma_{low})-2Mp-LM^2+\sum_{n\in E}n^2\gamma_n-\sum_{n>L}S_n(\gamma_E)^2 .
```
$`M`$ commutes with $`𝖯_E`$, because $`\sum_nD_n=0`$ for all vectors $`D`$ which are used, and $`p`$ commutes with $`𝖯_{low}`$ by the translation invariance. So $`𝒦`$ is on the invariant subspace a sum of commuting functions, and the coupling $`-2Mp-LM^2`$ only turns phases: all phases in $`E`$ by the same angle, and the low modes by a translation.

### 40.5 Proof of Theorem 14

We use Proposition 40.4 with $`\nu=0`$, i.e. $`c_j=2j`$, and $`N'=0`$, with $`\rho=\exp(-\ell^{1/2})`$ for (39.4) and with $`\rho=\ell^{-(2s+3)}`$ for the last statement. For small $`\varepsilon`$ (40.9) gives $`T\le\varepsilon^{-1}\exp(205\,\ell^{1/2})`$ in the first case and $`T\le\varepsilon^{-1}\ell^{31+204(2s+3)}=\varepsilon^{-1}\ell^{408s+643}`$ in the second one. Let $`u^\varepsilon(t)=\Phi^{-1}(\zeta(t))`$. By Lemma 40.3 it is a solution of (39.2) in $`C^\infty([0,T]\times𝕋)`$. Let $`s\ge0`$, and let $`C_s`$ be constants which depend only on $`s`$.

*(i) Norms.* The modes in the cell $`c_j=2j`$ are $`\le48(j+1)`$, and $`J_n^0+\Delta(P)_n\le17\rho_j`$. So
```math
|\zeta(t)|_{s+1/2}^2=\kappa\sum_{n\in E}n^{2s+1}(J^0+\Delta(P(t)))_n\le C_s\kappa\Big(\sum_{j\ge0}(j+1)^{2s+1}2^{-j}+K^{2s+2}\rho\Big)\le C_s\kappa,\qquad(40.15)
```
because $`\ell^{2s+2}\rho`$ is bounded by $`1`$ in the second case and by a constant $`C_s`$ in the first one, for all $`s`$. Now (B1) gives the bound in (i). By (B4) $`\Phi^{-1}(0)=0`$, and $`\Phi^{-1}`$ is continuous; so $`C(s,\kappa)\to0`$ as $`\kappa\to0`$.

*Limit of the initial values.* Let $`\zeta_n^*\ge0`$ be the numbers with $`\zeta_n^*=0`$ for all $`n`$ which do not belong to one of the sets $`\mathrm{supp}\,D_{2j}`$, $`\mathrm{supp}\,Y_{2j}`$, $`j\ge0`$, and
```math
(\zeta_n^*)^2=\kappa\,2^{-j}\Big(6c_n+\tfrac{\sqrt3}2(D_{2j})_n\Big)\qquad(n\in\,\mathrm{supp}\,D_{2j}\cup\,\mathrm{supp}\,Y_{2j}),
```
with $`c_n=2`$ for the four special modes in (40.8) and $`c_n=1`$ for the others. As $`\zeta_n^*`$ decays exponentially, $`u_0^*:=\Phi^{-1}(\zeta^*)\in C^\infty_{r,0}`$. We have $`|\zeta_n(0)-\zeta_n^*|^2\le|\zeta_n(0)^2-(\zeta_n^*)^2|`$. By Proposition 40.4(b) and $`|\rho_j-2^{-j}|\le\rho`$ this is at most $`\kappa(13\rho+2|\mu_0-\frac{\sqrt3}2|2^{-j})`$ for $`n\in E`$ in the cell $`c_j`$, and at most $`14\kappa2^{-j}`$ for the other $`n`$, where $`j>m`$. Therefore
```math
|\zeta(0)-\zeta^*|_{s+1/2}^2\le C_s\kappa\Big(K^{2s+2}\rho+\big|\mu_0-\tfrac{\sqrt3}2\big|+\sum_{j>m}(j+1)^{2s+1}2^{-j}\Big)\to0 ,
```
and $`u^\varepsilon(0)\to u_0^*`$ in $`H^s`$, in the first case for every $`s`$.

*(ii), (iii).* The cell $`c_0`$ is the cell $`0`$. For $`n\in\,\mathrm{supp}\,Y_0=\lbrace 13,14,15,17,20,22,23,24\rbrace`$ the change of $`\gamma_n`$ is $`\pm2\kappa(P_{y_0}(T)-P_{y_0}(0))`$, and
```math
2\kappa\,|P_{y_0}(T)-P_{y_0}(0)|\ge2\kappa\big(\tfrac12\mu_N-\tfrac\rho{25}\big)\ge0.68\,\kappa\qquad(40.16)
```
for small $`\varepsilon`$. (The limit is $`\sqrt{6/11}\,\kappa=0.738\dots\kappa`$.) By (39.3) $`\lambda_n=n-S_{n+1}(\gamma)`$. By Lemma 40.2(a) the change of $`S_{n+1}(\gamma)`$ for $`n+1\in\lbrace 14,16,17,21,22,24\rbrace`$ comes from $`Y_0`$ only, and it is $`\pm2\kappa(P_{y_0}(T)-P_{y_0}(0))`$, too.

*(iv).* First we express $`E_4`$ by the actions. Let $`u=\Phi^{-1}(\zeta)`$ with only finitely many $`\zeta_n\ne0`$, $`S_n=S_n(\gamma)`$, and $`E_k=\langle L_u^k1|1\rangle`$; $`E_0=1`$, $`E_1=-\langle\Pi u|1\rangle=0`$. By [GK], Proposition 3.1(i), and $`\lambda_n-\gamma_n=n-S_n`$, for small $`\eta>0`$
```math
\langle(1+\eta L_u)^{-1}1|1\rangle=\frac1{1+\eta\lambda_0}\prod_{n\ge1}\Big(1-\frac{\eta\gamma_n}{1+\eta\lambda_n}\Big)=\frac1{1-\eta S_1}\prod_{n\ge1}\frac{1+\eta(n-S_n)}{1+\eta(n-S_{n+1})} .
```
Let $`f(x)=\log(1+\eta x)`$. Taking logarithms and collecting the terms with the same $`S_n`$ we get, as asymptotic expansions for $`\eta\downarrow0`$ ($`u`$ is smooth, so $`1`$ is in the domain of all powers of $`L_u`$),
```math
\log\big(1+\eta^2E_2-\eta^3E_3+\eta^4E_4-\dots\big)=\sum_{n\ge1}\Big\lbrace \big[f(n-S_n)-f(n)\big]-\big[f(n-1-S_n)-f(n-1)\big]\Big\rbrace .
```
The coefficients of $`\eta^4`$ are $`E_4-\frac12E_2^2`$ on the left and $`-\frac14\sum_n\lbrace (n-S_n)^4-n^4-(n-1-S_n)^4+(n-1)^4\rbrace`$ on the right. As $`\lbrace \dots\rbrace =-4(3n^2-3n+1)S_n+(12n-6)S_n^2-4S_n^3`$ and $`\sum_n(n^3-(n-1)^3)S_n=\sum_nn^3\gamma_n`$,
```math
E_4-\tfrac12E_2^2=\sum_{n\ge1}n^3\gamma_n-3\sum_{n\ge1}\big(n-\tfrac12\big)S_n^2+\sum_{n\ge1}S_n^3 .\qquad(40.17)
```
(The coefficients of $`\eta^2`$ and $`\eta^3`$ give $`E_2=\sum n\gamma_n`$ and $`E_3=\sum n^2\gamma_n-\sum S_n^2`$, in agreement with (B4) and (B3).) Along our solution $`E_2=\frac12\|u\|^2`$ is constant by Lemma 40.3, and $`\sum n^3\gamma_n`$ is constant by (40.1). Let $`\gamma=\kappa(J^0+\Delta(P))`$. Consider a block $`𝐪(t')`$, $`t'=24c_j+1`$ or $`24c_j+13`$, let $`p`$ be the component $`P_{d_j}`$ or $`P_{y_j}`$ of $`P`$ which belongs to it, and let $`R`$ be the sum of all $`J_n^0`$ to the right of the block. By Lemma 40.2(a) $`S_{t'+a}(\Delta(P))=2p\,\sigma_a`$, and, without the switch mode, $`S_{t'+a}(J^0)=6\rho_jw_a+R`$ with

| $`a`$ | 1 | 3 | 4 | 8 | 9 | 11 |
|---|---|---|---|---|---|---|
| $`\sigma_a`$ | $`-1`$ | $`1`$ | $`1`$ | $`-1`$ | $`-1`$ | $`1`$ |
| $`w_a`$ | $`9`$ | $`7`$ | $`7`$ | $`3`$ | $`3`$ | $`1`$ |

and $`\sigma_a=0`$ for the other $`a`$. We have
```math
\sum\sigma_a=\sum a\sigma_a=\sum\sigma_aw_a=\sum a\sigma_aw_a=\sum\sigma_aw_a^2=0,\qquad\sum\sigma_a^2=6,\quad\sum a\sigma_a^2=36,\quad\sum\sigma_a^2w_a=30 .
```
So in (40.17) all terms which are linear or cubic in $`p`$ vanish, and the block contributes, up to terms independent of $`P`$,
```math
-3\kappa^2\cdot4p^2(6t'+33)+3\kappa^3\cdot4p^2(180\rho_j+6R)=-\kappa^2p^2(72t'+396)+\kappa^3p^2(2160\rho_j+72R).
```
The switch mode $`b_{c_m}=24c_m+4`$ adds $`\rho`$ to $`S_n(J^0)`$ for $`n\le b_{c_m}`$. In the blocks to the left of it this is contained in $`R`$; in the block of $`D_{c_m}`$ it gives a correction $`\le CK\rho^2`$, because there $`|p|\le1.04\rho`$ and $`t'\le48K`$. Now let $`\varepsilon\to0`$. By Proposition 40.4 $`|p|\le1.04\rho_j`$, $`t'\le48(j+1)`$ and $`R\le C(2^{-j}+K\rho)`$, and $`K^2\rho\to0`$; so the sums over $`j`$ converge to the sums of the limits. At $`t=0`$ these limits are $`P_{d_j}\to\frac{\sqrt3}22^{-j}`$, $`P_{y_j}\to0`$, at $`t=T`$ they are $`P_{d_j}\to\sqrt{6/11}\,2^{-j}`$, $`P_{y_0},P_{y_1}\to\frac12\sqrt{6/11}`$, $`P_{y_j}\to0`$ for $`j\ge2`$. For the blocks of $`D_{c_j}`$ we have $`t'=48j+1`$, $`R\to180\cdot2^{-j}`$, for those of $`Y_{c_j}`$ $`t'=48j+13`$, $`R\to120\cdot2^{-j}`$. With
```math
\sum_{j\ge0}4^{-j}(3456j+468)=2160,\quad\tfrac14(1332+4788)=1530,\quad\sum_{j\ge0}8^{-j}\cdot15120=17280,\quad\tfrac14\big(10800+5400\big)=4050
```
the change of $`E_4`$ tends to
```math
-\kappa^2\Big(\tfrac6{11}(2160+1530)-\tfrac34\cdot2160\Big)+\kappa^3\Big(\tfrac6{11}(17280+4050)-\tfrac34\cdot17280\Big)=-\frac{4320}{11}\kappa^2-\frac{14580}{11}\kappa^3<-392\,\kappa^2 .
```
This gives (iv) for small $`\varepsilon`$, and Theorem 14 is proved. $`\square`$

**Remark 40.5 (exponentially decaying actions).** *Let $`0<b\le\frac1{10}`$, $`\beta=\frac b{115}`$ and $`0<\sigma<\frac{\beta\log2}{96}`$. For every $`\kappa>0`$ and all small $`\varepsilon`$ there are $`T\le\varepsilon^{-1-b}`$ and a solution $`u\in C^\infty([0,T]\times𝕋)`$ of (39.2) with (ii) and $`\sup_{0\le t\le T}\sum_ne^{2\sigma n}\gamma_n(u(t))\le C(b,\sigma)\,\kappa`$.*

*Proof.* We change the parameters in 40.4: $`\rho_j=2^{-\beta j}`$ for all $`j`$, and $`\rho=\rho_{m+1}=2^{-\beta(m+1)}`$, where $`m`$ is again the smallest integer with $`2^m\ge c_*^{-1}\ell^{15}\Lambda^2𝗐^{-1/2}`$; now the right side depends on $`m`$, too. It is $`C\ell^{15}\varepsilon^{-1/2}\rho^{-102}=C'\ell^{15}\varepsilon^{-1/2}2^{102\beta m}`$, and $`102\beta<0.089`$. So $`m`$ exists, $`2^m\le C(\ell^{15}\varepsilon^{-1/2})^{1/(1-102\beta)}`$, $`m\to\infty`$ as $`\varepsilon\to0`$, and $`K\le\ell`$, because $`\frac{0.7214}{0.911}<1`$. As $`\frac1{1-102\beta}\le1+0.98\,b`$, we get $`T\le C4^m\le\varepsilon^{-1-b}`$. The proof of Proposition 40.4 used only $`2^{-j}\le\rho_j\le1`$, $`\rho=\min\rho_j`$, $`\rho\le\ell^{-1/2}`$, and that $`\rho^{-A}`$ for $`A\le30`$ is at most $`\varepsilon^{-1/20}`$. This holds here, since $`\rho^{-30}=2^{30\beta(m+1)}`$ and $`30\beta\le0.027`$, and $`\rho\le2^{-\beta m}\le\varepsilon^{\beta/2}`$, because $`2^m\ge\varepsilon^{-1/2}`$ for small $`\varepsilon`$. The modes in the cell $`c_j=2j`$ are $`\le48j+24`$, so $`\sum_{n\in E}e^{2\sigma n}\gamma_n\le C\kappa\sum_je^{96\sigma j}2^{-\beta j}<\infty`$. $`\square`$

### 40.6 Proof of Theorem 15

For $`k\ge1`$ let $`𝒰_k`$ be the set of all $`u_0\in X`$ for which there are $`\varepsilon\in(0,\frac1k)`$, $`t\in[0,𝒯(\varepsilon)]`$ and $`n\ge1`$ with
```math
|\gamma_n(u^\varepsilon(t))-\gamma_n(u_0)|>\max\big(\omega(\varepsilon),\tfrac1{10}\gamma_n(u_0)\big).
```

*$`𝒰_k`$ is open.* For fixed $`\varepsilon,t,n`$ both sides are continuous functions of $`u_0\in H^2_{r,0}`$ by (B1) and Lemma 40.3(a), and the topology of $`X`$ is at least as fine as that of $`H^2`$.

*$`𝒰_k`$ is dense.* Let $`𝒱\subset X`$ be open and not empty. There are $`s'\ge2`$ ($`s'=s`$ if $`X=H^s_{r,0}`$), $`v\in X`$ and $`\delta>0`$ such that $`\lbrace u\in X:\|u-v\|_{s'}<\delta\rbrace \subset𝒱`$. The finite sequences are dense in $`h^{s'+1/2}`$. So by (B1) there are $`N'\ge0`$ and a sequence $`\zeta^{low}`$ with $`\zeta_n^{low}=0`$ for $`n>24N'`$ and $`\|\Phi^{-1}(\zeta^{low})-v\|_{s'}<\delta`$. We choose $`\nu`$ with $`2^\nu-1\ge N'`$ and $`\rho=\ell^{-(2s'+3)}`$. Let $`\kappa>0`$. For small $`\varepsilon`$ let $`u_0=\Phi^{-1}(\zeta(0))`$ with the initial value (40.10). The modes in the cell $`c_j`$ are $`\le24\cdot2^\nu(2j+1)`$, so as in (40.15)
```math
|\zeta(0)-\zeta^{low}|_{s'+1/2}^2=\kappa\sum_{n\in E}n^{2s'+1}(J^0+\Delta(P(0)))_n\le C_{s'}2^{\nu(2s'+1)}\kappa .
```
Hence we can fix $`\kappa`$, independently of $`\varepsilon`$, so small that $`\|u_0-v\|_{s'}<\delta`$, i.e. $`u_0\in𝒱`$, for all small $`\varepsilon`$. By Proposition 40.4(c) and (40.16) we have for $`n=24c_0+13`$ (here $`J_n^0=6`$ and $`\Delta(P)_n=2P_{y_0}`$)
```math
|\gamma_n(u^\varepsilon(T))-\gamma_n(u_0)|\ge0.68\,\kappa,\qquad\tfrac1{10}\gamma_n(u_0)\le\tfrac\kappa{10}\big(6+\tfrac\rho{25}\big)\le0.61\,\kappa,
```
and by (40.9) $`T\le\varepsilon^{-1}\ell^{408s'+643}\le𝒯(\varepsilon)`$ for small $`\varepsilon`$; if $`X=C^\infty_{r,0}`$, this holds because $`\ell^A\le\exp(\ell^{1/2})`$ for small $`\varepsilon`$. Since $`\omega(\varepsilon)\to0`$, we can choose $`\varepsilon<\frac1k`$ so small that also $`\omega(\varepsilon)<0.6\,\kappa`$. Then $`u_0\in𝒰_k\cap𝒱`$.

$`X`$ is a complete metric space. By Baire's theorem $`𝒢=\bigcap_k𝒰_k`$ is a dense $`G_\delta`$-set, and (39.5) holds for $`u_0\in𝒢`$. $`\square`$

*Remark.* By (39.3) and Lemma 40.2(a) the same proof gives (39.5) with $`|\lambda_{n_k}(u^{\varepsilon_k}(t_k))-\lambda_{n_k}(u_0)|\ge\omega(\varepsilon_k)`$ for the eigenvalues of the Lax operator: in the proof one takes $`n+1=24c_0+14`$; the chains $`\ne\nu`$ and the other blocks of the chain $`\nu`$ do not contribute to the change of $`S_{n+1}(\gamma)`$.

### 40.7 The hypotheses of Theorem 2.2 of [BG]

Let $`N\ge1`$. $`F`$ is analytic on $`H^{1/2}_{r,0}`$ and bounded on bounded sets, and $`𝒳(u)=\partial_x\nabla F(u)`$ is an analytic map from $`H^{1/2}_{r,0}`$ to itself. It remains to find a neighbourhood $`𝒪`$ of $`𝒢_N`$ in $`H^{1/2}_{r,0}`$ such that $`𝒳`$ is bounded on bounded subsets of $`𝒪`$. For $`\zeta\in h^1`$ let $`\zeta=\zeta'+\zeta''`$ be the decomposition into the modes $`\le N`$ and $`>N`$. For $`R=1,2,\dots`$ the set $`\lbrace \zeta:|\zeta'|_1\le R,\ \zeta''=0\rbrace`$ is compact in $`h^1`$, so by (40.4) there are $`\delta_R>0`$ and $`M_R`$ such that $`\|𝒳(\Phi^{-1}(\zeta))\|_{1/2}\le M_R`$ if $`|\zeta'|_1\le R`$ and $`|\zeta''|_1\le\delta_R`$. We may assume that $`\delta_R`$ decreases in $`R`$. Let $`𝒪`$ be the union over $`R`$ of the sets $`𝒪_R=\lbrace \Phi^{-1}(\zeta):|\zeta'|_1<R,|\zeta''|_1<\delta_R\rbrace`$. Let $`ℬ\subset𝒪`$ be bounded; then $`|\Phi(u)|_1\le R_0`$ on $`ℬ`$ for some integer $`R_0`$. If $`u\inℬ\cap𝒪_R`$ with $`R\le R_0`$, then $`\|𝒳(u)\|_{1/2}\le M_R`$; if $`R>R_0`$, then $`|\zeta'|_1\le R_0`$, $`|\zeta''|_1<\delta_R\le\delta_{R_0}`$ and $`\|𝒳(u)\|_{1/2}\le M_{R_0}`$. So $`𝒳`$ is bounded on $`ℬ`$. $`\square`$

The same is true in the complexified spaces, which is what the proof in [BG] uses: $`\Phi`$ and $`\Phi^{-1}`$ extend holomorphically to complex neighbourhoods of the real spaces ([BG], text after Theorem 2.1; [GKT], Theorem 1.1), and $`𝖯`$, $`𝖷_{𝖯}`$ are entire, with bounds on bounded sets (proof of Lemma 40.1). So for every $`R`$ the compact set $`\lbrace |\zeta'|_1\le R,\ \zeta''=0\rbrace`$ has a complex neighbourhood of a radius $`\delta_R>0`$ on which $`F\circ\Phi^{-1}`$ and $`𝒳\circ\Phi^{-1}`$ are holomorphic and bounded.

---

## 41. What this settles, what remains open, and credits

### 41.1 Settled

1. For the perturbed Benjamin–Ono equation (39.2) with the class of functionals of [BG] there is no Nekhoroshev theorem for all smooth initial values in a ball of $`H^s`$: for one fixed $`F`$ in this class single actions, eigenvalues of the Lax operator and the integral $`E_4`$ can change by an amount which does not depend on $`\varepsilon`$, within a time $`\varepsilon^{-1-o(1)}`$.
2. For one fixed $`F`$ in this class every estimate of this kind which is uniform in $`n`$, with any rate which is given in advance, fails for generic initial values, for a sequence $`\varepsilon_k\to0`$. The generic set depends on the rate; for the rates $`C\varepsilon^a`$ one generic set is enough (Corollary 15.1).
3. As a time of stability for all smooth initial values the trivial time $`\varepsilon^{-1}`$ is optimal in this class, up to factors $`\varepsilon^{-o(1)}`$.

### 41.2 Not settled

1. *Local perturbations*, and also $`\int f(x,\partial_x^{-1}u)dx`$. The reasons are those in Part 6, 38.2, item 1: the coefficients of the monomials cannot be chosen. (For the perturbations $`\varepsilon\,\partial_xf(x,u)`$ stability with a change $`o(1)`$ up to times $`T(\varepsilon)/\varepsilon`$ with some $`T(\varepsilon)\to\infty`$ is now proved in Part 10B, `NOTE-PART-10B.md`, for all initial values in a ball of $`H^p`$, $`p\ge3`$ an integer. For times $`\varepsilon^{-1-b}`$, $`b>0`$, the question is open.)
2. *KdV and NLS with a change which does not tend to $`0`$.* There the Hamiltonian is not a quadratic function of the actions, and the vectors $`D_c`$, $`Y_c`$ are resonant only up to errors; see Part 6, 38.2, item 2. (For the KdV equation, with a functional which is not local, see now Part 8, `NOTE-PART-8.md`.)
3. *A change bounded from below for one fixed $`u_0`$ and $`\varepsilon_k\to0`$.* The initial values in Theorem 14 converge to $`u_0^*`$, but they depend on $`\varepsilon`$, and we do not know how the solution with the initial value $`u_0^*`$ itself behaves.
4. *Typical initial values in the sense of a measure.*

### 41.3 Credits

*Used from others.* The Birkhoff coordinates and the formulas (B1)–(B4), (39.3) and the product formula in 40.5 are due to P. Gérard and T. Kappeler, and P. Gérard, T. Kappeler and P. Topalov. The setting (39.2) is that of D. Bambusi and P. Gérard. *Finite dimension:* J. Bourgain and V. Kaloshin [BK05] constructed perturbations of size $`\varepsilon`$ of quasi-convex integrable systems with about $`\log\frac1\varepsilon`$ degrees of freedom for which actions change by an amount of order one within a time which is linear in $`\frac1\varepsilon`$, or $`\varepsilon^{-1-c}`$ (known to us through the abstract and Section 1 of A. Bounemoura, arXiv:1006.2296v2). Their aim was to understand what can be expected for Hamiltonian PDE. As Bounemoura remarks, one cannot take the dimension infinite in these examples. It is possible that they, too, can be carried over by the reduction (40.12). Here one functional $`F`$ works for all small $`\varepsilon`$, and the solutions are bounded in every $`H^s`$. The variational construction in Proposition 34.1 follows ideas of J. Mather, U. Bessi, V. Kaloshin, M. Levi and M. Saprykina; see Part 6, 38.3, and Part 3, Section 17. *Baire's theorem:* the step from instability near a dense set to a residual set is known for Hamiltonian PDE from Z. Hani, arXiv:1210.7509v2, Proposition 1.3, and P. Gérard and S. Grellier, arXiv:1508.06814v1, Section 6.1.

*Related results on stability.* KdV near finite gap tori of any size: T. Kappeler, R. Montalto, arXiv:2009.02721v2, Theorem 1.1 (local semilinear perturbations, non-resonant tori, initial values at a distance $`\le\varepsilon`$, times of the order $`\varepsilon^{-2}`$); G. Huang, arXiv:2610.34601v3, Theorem 2.2 (analytic Hamiltonian perturbations, also resonant tori, times $`0\le t\le T_0/\varepsilon`$, under the assumption of a uniform bound for a higher Sobolev norm; the change of the actions is at most a constant times $`r_0^2+\varepsilon^{2\delta}`$, where $`r_0`$ is the distance to the torus) and Corollary 6.5 (times $`\varepsilon^{-1-\alpha}`$ with a small $`\alpha>0`$, if $`r_0=O(\varepsilon^{1/4})`$). The solutions in the proof of Theorem 15 (Proposition 40.4 (c) with fixed $`\nu`$ and $`\kappa`$) show, for the Benjamin–Ono equation and the longer times $`\varepsilon^{-1-o(1)}`$, that a change of the order $`r_0^2`$ (with constants which depend on $`\nu`$) is possible which does not tend to $`0`$ with $`\varepsilon`$. Small solutions of generalized KdV and Benjamin–Ono equations with a local nonlinearity, under a condition on its Taylor coefficients: J. Bernier, B. Grébert, arXiv:2006.04397v1 (almost all small smooth initial values, bounds for the Sobolev norms for times of the order $`\varepsilon^{-r}`$, where $`\varepsilon`$ is the size of the initial value).

*New here,* as far as we know: that the quadratic form of the Benjamin–Ono Hamiltonian is diagonal on the span of translated Prouhet–Tarry–Escott vectors with disjoint blocks, with exact decoupling of different chains, and Theorems 14 and 15. We found no instability result for Hamiltonian perturbations of the Benjamin–Ono equation, and no result with a change of an action which does not tend to $`0`$ with $`\varepsilon`$ for Hamiltonian perturbations of KdV or of the cubic Schrödinger equation on the circle (for KdV with a functional which is not local see now Part 8, `NOTE-PART-8.md`). (Correction of 31 December 2026: the word "Hamiltonian" was missing in this sentence. For other perturbations such changes are easy to get: with the dissipation $`\varepsilon u_{xx}`$ already the norm in $`L^2`$ decreases by a fixed amount within a time of the order $`\varepsilon^{-1}`$; for KdV see [HK], Section 4.2.)

### 41.4 Exact claims and delicate steps

*Claims.* Theorem 14, Theorem 15, Corollary 15.1, Proposition 40.4, Remark 40.5. No computer-assisted step. The script `check7.py` (folder `checks/part-7`) repeats the integer computations in 40.1, 40.2 and 40.5 and the limit in (iv) exactly; it compares, with 40 digits and for $`(\nu,m)=(0,1),(0,2),(1,1),(1,2),(2,1)`$, the vector field (40.5) computed from the definition (40.2) with the reduced equations (40.12), including low modes; and it tests (B3), (B4), (39.3) and (40.17) numerically with the matrix of $`L_u`$ for trigonometric polynomials. It is not needed for the proof.

*Delicate steps.*

1. *The linear terms vanish.* The part $`\sum S_n(J^0)S_n(\cdot)`$ of the quadratic form must vanish on all $`D_{c_j}`$, $`Y_{c_j}`$. This is the reason for the doubled actions in (40.8) and for the position $`24c+4`$ of the switch mode.
2. *No smallness.* $`\kappa`$ is fixed. (A1)–(A4) hold for small $`\varepsilon`$, because the only deviation of $`𝗁`$ from $`\frac12|P|^2`$ comes from the perturbation itself.
3. *Direction of time.* The quadratic form in (B3) has a negative sign; this is taken into account by the reversed time and the evenness in $`X`$. (A change of the sign in (B2) would change nothing for the same reason.)
4. *Decoupling.* The modes $`\le24N'`$ enter the equations for the phases in $`E`$ only through a term which is the same for all $`n\in E`$, and it drops out because $`\sum_nD_n=0`$.
5. *Positivity of the actions:* (a) of Proposition 40.4.
6. *Continuity of the flow* for fixed $`\varepsilon`$ in 40.6; it is used only qualitatively.
7. *The size of $`\varepsilon_0`$.* In (40.9) one factor $`\ell`$ absorbs the constant $`16\pi c_*^{-2}\kappa^{-39}\approx4\cdot10^{88}\kappa^{-39}`$. So $`\varepsilon_0`$ is extremely small; the theorems are asymptotic statements.

### References

* [BG] D. Bambusi, P. Gérard, *A Nekhoroshev theorem for some perturbations of the Benjamin–Ono equation with initial data close to finite gap tori*, Math. Z. 307 (2024), no. 3, article 54, https://doi.org/10.1007/s00209-024-03539-z, arXiv:2312.02833v1. Read: abstract, Sections 1 and 2.
* [GK] P. Gérard, T. Kappeler, *On the integrability of the Benjamin–Ono equation on the torus*, Comm. Pure Appl. Math. 74 (2021), no. 8, 1685–1747, https://doi.org/10.1002/cpa.21896, arXiv:1905.01849v2. Read: Section 1, Lemma 2.5, (2.17), Section 3 up to (3.13), (4.1), Section 8, Proposition B.1.
* [GKT] P. Gérard, T. Kappeler, P. Topalov, *On the analyticity of the nonlinear Fourier transform of the Benjamin–Ono equation on* $`𝕋`$, Selecta Math. (N.S.) 31 (2025), no. 3, article 57, https://doi.org/10.1007/s00029-025-01053-6, arXiv:2109.08988v1. Read: Section 1, and the statements of Corollary 4.1 and Proposition 4.1 (numbers of the arXiv version).
* [GKT20] P. Gérard, T. Kappeler, P. Topalov, *Sharp well-posedness results of the Benjamin–Ono equation in $`H^s(𝕋,ℝ)`$ and qualitative properties of its solutions*, Acta Math. 231 (2023), no. 1, 31–88, https://doi.org/10.4310/ACTA.2023.v231.n1.a2, arXiv:2004.04857v1. Read: the statements of Theorem 6 and Proposition 5 (numbers of the arXiv version).
* [K] S. B. Kuksin, *Fifteen years of KAM for PDE*, preprint, ETH Zürich 2002, https://doi.org/10.3929/ethz-a-004447062; published in: Geometry, Topology, and Mathematical Physics, Amer. Math. Soc. Transl. (2) 212 (2004), 237–258, https://doi.org/10.1090/trans2/212/12. Read: Example 4.2 and Problems 7.5, 7.6, in excerpts from the preprint.
* [HK] G. Huang, S. Kuksin, *The KdV equation under periodic boundary conditions and its perturbations*, arXiv:1309.1597v2 (Nonlinearity 27 (2014), no. 9, R61–R88, https://doi.org/10.1088/0951-7715/27/9/R61). Read: Theorem 4.7, Corollary 4.16 and Section 4.6.
* [BK05] J. Bourgain, V. Kaloshin, *On diffusion in high-dimensional Hamiltonian systems*, J. Funct. Anal. 229 (2005), no. 1, 1–61, https://doi.org/10.1016/j.jfa.2004.09.006. Read: the abstract.

Further works which are cited in 41.3, with what was read for this note, by its author or by the auditors:

* A. Bounemoura, *An example of instability in high-dimensional Hamiltonian systems*, Int. Math. Res. Not. IMRN 2012, no. 3, 685–716, https://doi.org/10.1093/imrn/rnr043, arXiv:1006.2296v2. Read: Section 1.
* Z. Hani, *Long-time instability and unbounded Sobolev orbits for some periodic nonlinear Schrödinger equations*, Arch. Ration. Mech. Anal. 211 (2014), no. 3, 929–964, https://doi.org/10.1007/s00205-013-0689-6, arXiv:1210.7509v2. Read: Proposition 1.3.
* P. Gérard, S. Grellier, *The cubic Szegő equation and Hankel operators*, Astérisque 389 (2017), https://doi.org/10.24033/ast.1014, arXiv:1508.06814v1. Read: Theorem 9 and Section 6.1.
* T. Kappeler, R. Montalto, *On the stability of periodic multi-solitons of the KdV equation*, Comm. Math. Phys. 385 (2021), no. 3, 1871–1956, https://doi.org/10.1007/s00220-021-04089-9, arXiv:2009.02721v2. Read: Theorem 1.1 and the comments on it.
* G. Huang, *Long-time stability of KdV actions near finite-gap tori under Hamiltonian perturbations*, arXiv:2610.34601v3. Read: Section 1, Theorem 2.2, Theorem 6.4 and Corollary 6.5.
* J. Bernier, B. Grébert, *Long time dynamics for generalized Korteweg–de Vries and Benjamin–Ono equations*, Arch. Ration. Mech. Anal. 241 (2021), no. 3, 1139–1241, https://doi.org/10.1007/s00205-021-01666-z, arXiv:2006.04397v1. Read: the introduction, with Theorem 1.
