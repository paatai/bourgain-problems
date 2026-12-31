# First independent proof, second file: second normal form and the proofs of the theorems (Sections 6 to 10)

*This is the second of two files which are one text. The first file, [`INDEPENDENT-PROOF-1.md`](INDEPENDENT-PROOF-1.md), contains the results (Section 1), Sections 2 to 5 and Section 11: what is settled and what is open, attribution, delicate points. It also says how the text was written and who read it. The audit `AUDIT-OF-INDEPENDENT-PROOF-1.md` is about both files. Text of 30 December 2026, written by an AI agent (Grok Bot using Grok Build). The text is unrefereed, and no human has checked it.*

## 6. Second normal form: removal of the non-resonant $`k`$

In Sections 6 and 7, $`M`$ and $`R`$ are as in Theorem 1, $`C`$ denotes constants depending only on $`M,R,\lambda,C_0`$, "$`\varepsilon`$ small" means $`\varepsilon\le\varepsilon_0(M,R,\lambda,C_0)`$, and
```math
E=M+6,\qquad p=E,\qquad r=3E,\qquad K=32r,\qquad Q=2E;\qquad\text{so }K+4r=36r=108(M+6)=B. \qquad(6.1)
```
Let $`J^0\inℝ^{2\Gamma+1}`$, let $`𝒦\subsetℤ^{2\Gamma+1}`$ be a set with $`𝒦=-𝒦`$ (the resonant vectors) and $`\delta`$ a number with
```math
\varepsilon^{1/4}\le\delta\le1,\qquad|k\cdot J^0|\ge K\delta\ \text{ for all }k\inℤ^{2\Gamma+1}\setminus𝒦\text{ with }|k|_1\le2r. \qquad(6.2)
```
(For $`k=0`$ this says $`0\in𝒦`$.) Families refer to this $`J^0`$. Let $`𝒟(\rho)=\{y\in V_\Gamma:\|y\|<4R,\ |J(y)-J^0|_2<\rho\}`$. For $`J\in B_{8\delta}`$ and $`k\inℤ^{2\Gamma+1}\setminus𝒦`$, $`|k|_1\le2r`$,
```math
|k\cdot J|\ge K\delta-|k|_2\,8\delta\ge32r\delta-16r\delta\ge\delta. \qquad(6.3)
```

**Proposition 6.1.** For $`\varepsilon`$ small there are symplectic real analytic maps $`\Phi_2:𝒟(\frac92\delta)\to𝒟(8\delta)`$ and $`\Phi_2^-:𝒟(4\delta)\to𝒟(\frac92\delta)`$ with $`\Phi_2(\Phi_2^-(y))=y`$ and $`\sum_l\langle l\rangle^2|J_l(\Phi_2^-(y))-J_l(y)|\le C\varepsilon^{7/4}`$ on $`𝒟(4\delta)`$, such that on $`𝒟(\frac92\delta)`$
```math
ℋ\circ\Phi_1\circ\Phi_2=h_0+h_2+Z+ℛ_2,
```
where $`Z=\sum_{3\le j\le r}Z_j`$, $`Z_j\in𝒫_j(5\delta)`$, contains only monomials with $`\Omega(n,m)=0`$ **and** $`k(n,m)\in𝒦`$, $`[Z]_{5\delta}\le C\varepsilon^4`$, and $`\|X_Z\|\le C\varepsilon^2`$, $`\|X_{ℛ_2}\|\le C\varepsilon^E`$ on $`𝒟(\frac92\delta)`$.

*Proof.* For finite sums $`F=\sum_{j\ge3}F_j`$ put $`[F]^*_\rho=\sum_j\varepsilon^{-j/3}[F_j]_\rho`$. Then
```math
[F]_\rho\le\varepsilon\,[F]^*_\rho;\qquad[F]_\rho\le\varepsilon^E[F]^*_\rho\ \text{ if }F\text{ has only components with }j>r=3E; \qquad(6.4)
```
```math
[\{F,G\}]^*_{\rho-\sigma'}\le C(D)\,\sigma'^{-1}[F]^*_\rho[G]^*_\rho\quad\text{if }0<\sigma'\le1\text{ and }F,G\text{ have only components with }3\le j\le D; \qquad(6.5)
```
(6.5) follows from Lemma 3.2, because $`\varepsilon^{-(i+j-1)/3}\le\varepsilon^{-(i+j)/3}=\varepsilon^{-i/3}\varepsilon^{-j/3}`$.

Let $`\sigma=\delta/Q`$ and $`\rho_q=8\delta-3(q-1)\sigma`$, $`1\le q\le Q+1`$, so $`\rho_{Q+1}=5\delta`$. By induction on $`q`$ we construct symplectic $`\Phi^{(q)}:𝒟(\rho_q)\to𝒟(8\delta)`$ with
```math
ℋ\circ\Phi_1\circ\Phi^{(q)}=h_0+h_2+Z^{(q)}+P^{(q)}+ℛ^{(q)}\quad\text{on }𝒟(\rho_q), \qquad(6.6)
```
where $`Z^{(q)},P^{(q)}`$ are finite sums of elements of $`𝒫_j(\rho_q)`$, $`3\le j\le D_q`$ ($`D_q`$ depends only on $`M`$), with $`\Omega=0`$ in all monomials; $`Z^{(q)}`$ contains only monomials with $`j\le r`$ and $`k(n,m)\in𝒦`$; and
```math
[Z^{(q)}]^*_{\rho_q}\le C\varepsilon^3,\qquad[P^{(q)}]^*_{\rho_q}\le C\varepsilon^{3+\frac{q-1}2},\qquad\|X_{ℛ^{(q)}}\|\le C\varepsilon^E\text{ on }𝒟(\rho_q). \qquad(6.7)
```

*$`q=1`$.* $`\Phi^{(1)}=\mathrm{id}`$, $`Z^{(1)}=0`$, $`ℛ^{(1)}=ℛ_1`$, $`P^{(1)}=\sum_{j=3}^p\varepsilon^{2j-2}Z_j`$ from (4.1). Here $`[P^{(1)}]^*\le C\sum_{j\ge3}\varepsilon^{2j-2-j/3}\le C\varepsilon^3`$, and $`2p\ge E`$.

*$`q\to q+1`$, $`1\le q\le Q`$.* Split $`P^{(q)}=P^>+P^{𝒦}+P^\#`$: $`P^>`$ consists of the components with $`j>r`$, $`P^{𝒦}`$ of the monomials with $`j\le r`$, $`k(n,m)\in𝒦`$, and $`P^\#`$ of those with $`j\le r`$, $`k(n,m)\notin𝒦`$; these are real families because $`𝒦=-𝒦`$. Let $`\chi=\chi_q`$ be the family
```math
\chi_{n,m}(J)=\frac{P^\#_{n,m}(J)}{i\lambda\varepsilon^2\,k(n,m)\cdot J}\qquad(j\le r,\ k(n,m)\notin𝒦).
```
It is real, and by (6.3) it is holomorphic on $`B_{\rho_q}`$ with
```math
[\chi]^*_{\rho_q}\le C\varepsilon^{-2}\delta^{-1}[P^{(q)}]^*_{\rho_q}\le C\delta^{-1}\varepsilon^{1+\frac{q-1}2},\qquad[\chi]_{\rho_q}\le C\varepsilon^2/\delta. \qquad(6.8)
```
By (2.7) $`\{h_2,\chi\}=-\frac{\lambda\varepsilon^2}2\{|J|_2^2,\chi\}=-i\lambda\varepsilon^2\sum(k(n,m)\cdot J)\chi_{n,m}(J)v^{(n,m)}=-P^\#`$, and $`\{h_0,\chi\}=\{L,\chi\}=0`$.

*The flow of $`\chi`$.* It preserves $`h_0+L=\|y\|^2`$. By Lemma 3.1(a) and (6.8), $`\sum_l\langle l\rangle^2|\{J_l,\chi\}|\le C\varepsilon^2/\delta\le C\varepsilon^{7/4}`$ on $`𝒟(\rho_q)`$, which is $`<\sigma`$ for small $`\varepsilon`$ because $`\sigma\ge\varepsilon^{1/4}/Q`$. So for $`|s|\le1`$ the flow maps $`U'=𝒟(\rho_{q+1})=𝒟(\rho_q-3\sigma)`$ into $`U''=𝒟(\rho_q-2\sigma)`$ and moves $`J`$ by at most $`C\varepsilon^{7/4}`$ in the norm $`\sum_l\langle l\rangle^2|\cdot|`$. By Lemma 3.1(c) $`\|DX_\chi\|\le C\sigma^{-2}\varepsilon^2/\delta\le C\varepsilon^2/\delta^3\le C\varepsilon^{5/4}\le\frac14`$ on $`U''`$. So Lemma 3.3 applies with $`U=𝒟(\rho_q)`$.

*The new Hamiltonian.* Apply (3.2) with $`i_0=Q`$ to $`\Psi=h_0+h_2+Z^{(q)}+P^{𝒦}+P^\#`$. Since $`\mathrm{ad}_\chi(h_0+h_2)=-P^\#`$, we get $`\Psi\circ\Phi^1_\chi=h_0+h_2+(Z^{(q)}+P^{𝒦})+P^{(q+1)}+ℛ'`$ with
```math
P^{(q+1)}=-\sum_{i=2}^Q\frac1{i!}\mathrm{ad}_\chi^{i-1}P^\#+\sum_{i=1}^Q\frac1{i!}\mathrm{ad}_\chi^i(Z^{(q)}+P^{𝒦}+P^\#),
```
```math
ℛ'=\frac1{Q!}\int_0^1(1-s)^Q\,\Sigma\circ\Phi^s_\chi\,ds,\qquad\Sigma=-\mathrm{ad}^Q_\chi P^\#+\mathrm{ad}_\chi^{Q+1}(Z^{(q)}+P^{𝒦}+P^\#).
```
By (6.5) with $`\sigma'=\sigma/(Q+1)`$ and (6.8), each of the at most $`Q+1`$ successive applications of $`\mathrm{ad}_\chi`$ multiplies $`[\cdot]^*`$ by at most $`C\delta^{-1}\cdot\delta^{-1}\varepsilon^{1+\frac{q-1}2}\le C\varepsilon^{q/2}`$ (as $`\delta^2\ge\varepsilon^{1/2}`$) and decreases the radius by $`\sigma'`$. Hence
```math
[P^{(q+1)}]^*_{\rho_q-\sigma}\le C\varepsilon^{q/2}\varepsilon^3,\qquad[\Sigma]^*_{\rho_q-\sigma}\le C\varepsilon^{qQ/2}\varepsilon^3\le C\varepsilon^{E+3}.
```
By Lemma 3.1(b) (with margin $`\sigma`$), (6.4) and (3.1), on $`𝒟(\rho_{q+1})`$: $`\|X_{ℛ'}\|\le C\sigma^{-1}\varepsilon[\Sigma]^*_{\rho_q-\sigma}\le C\varepsilon^E`$ and $`\|X_{P^>\circ\Phi^1_\chi}\|\le C\sigma^{-1}[P^>]_{\rho_q}\le C\varepsilon^{-1/4}\varepsilon^E[P^{(q)}]^*_{\rho_q}\le C\varepsilon^E`$. So (6.6) and (6.7) hold for $`q+1`$ with $`\Phi^{(q+1)}=\Phi^{(q)}\circ\Phi^1_\chi`$, $`Z^{(q+1)}=Z^{(q)}+P^{𝒦}`$, $`ℛ^{(q+1)}=ℛ'+(P^>+ℛ^{(q)})\circ\Phi^1_\chi`$.

*End of the proof.* Let $`\Phi_2`$ be the restriction of $`\Phi^{(Q+1)}=\Phi^1_{\chi_1}\circ\cdots\circ\Phi^1_{\chi_Q}`$ to $`𝒟(\frac92\delta)`$, $`Z=Z^{(Q+1)}`$, $`ℛ_2=P^{(Q+1)}+ℛ^{(Q+1)}`$. By (6.7) and (6.4) $`[Z]_{5\delta}\le C\varepsilon^4`$. By Lemma 3.1(b) with margin $`\delta/2`$, on $`𝒟(\frac92\delta)`$: $`\|X_Z\|\le C\delta^{-1}\varepsilon^4\le C\varepsilon^2`$ and $`\|X_{P^{(Q+1)}}\|\le C\delta^{-1}\varepsilon[P^{(Q+1)}]^*_{5\delta}\le C\varepsilon^{3/4}\varepsilon^{3+E}\le C\varepsilon^E`$.
Let $`\Phi_2^-=\Phi^{-1}_{\chi_Q}\circ\cdots\circ\Phi^{-1}_{\chi_1}`$. Each factor preserves $`\|y\|`$ and moves $`J`$ by at most $`C\varepsilon^{7/4}<\delta/(2Q)`$ in the norm $`\sum_l\langle l\rangle^2|\cdot|`$. So, starting in $`𝒟(4\delta)`$, all intermediate points are in $`𝒟(\frac92\delta)\subset𝒟(\rho_{q+1})`$, where all these flows are defined for $`|s|\le1`$, and $`\Phi_2(\Phi_2^-(y))=y`$ by the group property. $`\square`$

---

## 7. Data with a resonance gap; proof of Theorem 1

**Proposition 7.1 (a resonance gap at scale $`\delta`$ implies stability at scale $`\delta`$).** Let (6.1) hold, $`\varepsilon`$ small, and let $`v(t)\in V_\Gamma`$ be a solution of the system of $`ℋ`$ with $`\|v(t)\|\le2R`$ for all $`t`$. Suppose that for $`J^0:=J(v(0))`$ there are a subspace $`W\subsetℝ^{2\Gamma+1}`$ and a number $`\delta`$ such that $`|P_WJ^0|_2\le\delta`$ and (6.2) holds with $`𝒦=W\capℤ^{2\Gamma+1}`$. Then
```math
|J(v(t))-J(v(0))|_2\le4\delta\qquad\text{for all }|t|\le\varepsilon^{-M}. \qquad(7.1)
```

*Proof.* Let $`y(t)=\Phi_1^-(v(t))`$. Then $`\|y(t)-v(t)\|\le C\varepsilon^2`$, $`\|y(t)\|<3R`$, $`\Phi_1(y(t))=v(t)`$, so $`y`$ solves the system of $`ℋ\circ\Phi_1`$ for all $`t`$, and
```math
\sum_l\langle l\rangle^2|J_l(v(t))-J_l(y(t))|\le\|v(t)-y(t)\|\,(\|v(t)\|+\|y(t)\|)\le C\varepsilon^2. \qquad(7.2)
```
Consider $`t\ge0`$; negative times are treated in the same way. Let $`t_{\rm ex}`$ be the supremum of the $`t'\in(0,\varepsilon^{-M}]`$ such that $`y(t)\in𝒟(4\delta)`$ for $`0\le t<t'`$. By (7.2) $`|J(y(0))-J^0|_2\le C\varepsilon^2<\delta/20`$, so $`t_{\rm ex}>0`$. For $`0\le t<t_{\rm ex}`$ let $`w(t)=\Phi_2^-(y(t))\in𝒟(\frac92\delta)`$. Then $`y=\Phi_2(w)`$,
```math
\sum_l\langle l\rangle^2|J_l(w(t))-J_l(y(t))|\le C\varepsilon^{7/4}<\delta/20,\qquad|J(w(0))-J^0|_2<\delta/10, \qquad(7.3)
```
and $`w`$ solves the system of $`h_0+h_2+Z+ℛ_2`$.

*(A)* Let $`\xi\inℝ^{2\Gamma+1}`$, $`\xi\perp W`$, $`|\xi|_2=1`$. By (2.7) $`\xi\cdot J`$ commutes with $`h_0`$ and $`h_2`$, and $`\{\xi\cdot J,Z\}=\sum i(\xi\cdot k(n,m))z_{n,m}(J)w^{(n,m)}=0`$, since only $`k(n,m)\in W`$ occur in $`Z`$. So $`\frac d{dt}\xi\cdot J(w)=\{\xi\cdot J,ℛ_2\}(w)`$, and this is at most $`2\|w\|\|X_{ℛ_2}\|\le C\varepsilon^E`$ by (2.6). In the same way $`|\frac d{dt}L(w)|=|\{L,ℛ_2\}(w)|\le C\varepsilon^E`$. As $`t\le\varepsilon^{-M}`$ and $`E-M=6`$,
```math
|P_{W^\perp}(J(w(t))-J(w(0)))|_2\le C\varepsilon^6,\qquad|L(w(t))-L(w(0))|\le C\varepsilon^6. \qquad(7.4)
```

*(B)* $`Z`$ commutes with $`h_0`$ because $`\Omega=0`$ in $`Z`$, and $`h_2`$ commutes with $`h_0`$. Hence $`\frac d{dt}(h_2+Z)(w)=\{h_2+Z,h_0+ℛ_2\}(w)=\{h_2+Z,ℛ_2\}(w)`$, which by (2.5) is at most $`2(\|X_{h_2}\|+\|X_Z\|)\|X_{ℛ_2}\|\le C\varepsilon^{2+E}`$; here $`i(X_{h_2})_l=\lambda\varepsilon^2(2L-J_l)w_l`$. So $`h_2+Z`$ changes by at most $`C\varepsilon^8`$. Since $`|Z(w)|\le C\varepsilon^4`$ (Lemma 3.1(a)) and $`h_2=\lambda\varepsilon^2(L^2-\frac12|J|_2^2)`$, (7.4) gives $`\frac{|\lambda|\varepsilon^2}2\big||J(w(t))|_2^2-|J(w(0))|_2^2\big|\le C\varepsilon^8+C\varepsilon^4`$, so
```math
\big||J(w(t))|_2^2-|J(w(0))|_2^2\big|\le C\varepsilon^2. \qquad(7.5)
```

*(C)* Let $`\Delta=J(w(t))-J(w(0))`$. Then $`|\Delta|_2^2=|J(w(t))|_2^2-|J(w(0))|_2^2-2J(w(0))\cdot\Delta`$, and by (7.3), (7.4)
```math
|J(w(0))\cdot\Delta|\le|P_WJ(w(0))|_2|\Delta|_2+|J(w(0))|_2|P_{W^\perp}\Delta|_2\le\big(|P_WJ^0|_2+\tfrac\delta{10}\big)|\Delta|_2+C\varepsilon^6\le\tfrac{11}{10}\delta|\Delta|_2+C\varepsilon^6 .
```
With (7.5), $`|\Delta|_2^2\le\frac{11}5\delta|\Delta|_2+C\varepsilon^2`$, hence $`|\Delta|_2\le\frac{11}5\delta+C\varepsilon\le\frac{12}5\delta`$ for small $`\varepsilon`$, as $`\delta\ge\varepsilon^{1/4}`$.

By (7.3) $`|J(y(t))-J^0|_2\le\frac\delta{20}+\frac{12}5\delta+\frac\delta{10}<3\delta`$ for $`0\le t<t_{\rm ex}`$, and $`\|y(t)\|<3R`$. By continuity $`y`$ cannot leave $`𝒟(4\delta)`$ before the time $`\varepsilon^{-M}`$, so $`t_{\rm ex}=\varepsilon^{-M}`$. With (7.2) we get (7.1). $`\square`$

**Proof of Theorem 1.** Let (1.1) hold and let $`u(0)`$ satisfy the hypothesis of (a) or of (b). By 2C we may consider a truncated solution; $`v=u^\Gamma/\varepsilon\in V_\Gamma`$ satisfies $`\|v(0)\|\le R`$, $`\|v(t)\|\le2R`$ for all $`t`$ (see 2D), and, for $`J^0:=J(v(0))`$ and $`W_0=\mathrm{span}\{e_n:|n|\le\Gamma,n\notin A\}`$, $`|P_{W_0}J^0|_2\le\sum_{n\notin A}|v_n(0)|^2\le\varepsilon^{1/4}=:\delta_0`$. Lemma 5.1 with $`r,K`$ from (6.1) gives $`W`$ and $`\delta`$ with $`|P_WJ^0|_2\le\delta`$, (6.2) for $`𝒦=W\capℤ^{2\Gamma+1}`$, and
```math
\varepsilon^{1/4}\le\delta\le B^{\#A}\varepsilon^{1/4}\le\varepsilon^\tau\le1. \qquad(7.6)
```
So (7.1) holds. Let $`d_n=J_n(v(t))-J_n(v(0))`$, $`|t|\le\varepsilon^{-M}`$.

(b) By (7.1) and Cauchy–Schwarz $`\sum_{n\in A}\langle n\rangle^2|d_n|\le4a_*(\#A)^{1/2}\delta`$. As $`ℋ`$ and $`L`$ are conserved, (2.9) gives $`|\sum_n\langle n\rangle^2d_n|=\big|\|v(t)\|^2-\|v(0)\|^2\big|\le C\varepsilon^2`$. As $`J_n\ge0`$, $`|d_n|\le d_n+2J_n(v(0))`$, so
```math
\sum_{n\notin A}\langle n\rangle^2|d_n|\le\sum_{n\notin A}\langle n\rangle^2d_n+2\sum_{n\notin A}\langle n\rangle^2J_n(v(0))\le C\varepsilon^2+4a_*(\#A)^{1/2}\delta+2\varepsilon^{1/4}.
```
Hence $`\sum_n\langle n\rangle^2|d_n|\le8a_*(\#A)^{1/2}\delta+2\varepsilon^{1/4}+C\varepsilon^2\le C(1+\#A)^{1/2}a_*\varepsilon^\tau`$ by (7.6). Multiply by $`\varepsilon^2`$ and let $`\Gamma\to\infty`$.

(a) The same argument without the weights, with $`\sum_nd_n=L(v(t))-L(v(0))=0`$ instead of the energy, gives $`\sum_n|d_n|\le8(\#A)^{1/2}\delta+2\varepsilon^{1/4}`$. $`\square`$

---

## 8. Proof of the corollaries

**Corollary 1.** Let $`b=\log B=a_0(M)`$, $`a>b`$, $`\tau:=\frac{a-b}{8(a+b)}\in(0,\frac18)`$. Then $`(\frac14-\tau)\frac ab-\frac14-\tau=\frac{a-b}{4b}-\tau\frac{a+b}b=\frac{a-b}{8b}>0`$. For $`\varepsilon`$ small let $`N\ge0`$ be the largest integer with $`B^{2N+1}\le\varepsilon^{-1/4+\tau}`$, and let $`A=\{n:|n|\le N\}`$, $`\#A=2N+1`$. Then $`B^{2N+3}>\varepsilon^{-1/4+\tau}`$, i.e. $`2(N+1)b>(\frac14-\tau)\log\frac1\varepsilon-b`$, so $`e^{-2a(N+1)}\le e^a\varepsilon^{(\frac14-\tau)a/b}\le e^a\varepsilon^{\frac14+\tau}`$. For $`n=N+1+l`$, $`l\ge0`$, $`\langle n\rangle^2\le2n^2\le2(N+1)^2(1+l)^2`$. Hence
```math
\sum_{|n|>N}\langle n\rangle^2|u_n(0)|^2\le4K_0^2\varepsilon^2(N+1)^2e^{-2a(N+1)}\sum_{l\ge0}(1+l)^2e^{-2al}\le C(a,K_0)(N+1)^2\varepsilon^{2+\frac14+\tau}\le\varepsilon^{2+\frac14}
```
for $`\varepsilon`$ small, as $`N\le\log(1/\varepsilon)`$. Also $`\|u(0)\|\le R\varepsilon`$ with $`R=\max(1,K_0(\sum\langle n\rangle^2e^{-2a|n|})^{1/2})`$. Theorem 1(b) bounds the sum by $`C(2N+2)^{1/2}(1+N^2)\varepsilon^{2+\tau}\le C\varepsilon^{2+\tau/2}`$. So the claim holds with $`\delta=\tau/2`$. $`\square`$

**Corollary 2.** Given $`M`$, apply Corollary 1 with $`a=a_0(M)+1`$, $`K_0=K_a`$. For the last statement: for every integer $`M\ge1`$ there is $`\varepsilon_M>0`$ such that for $`\varepsilon\le\varepsilon_M`$, $`v\in𝒱`$, $`|t|\le\varepsilon^{-M}`$ the sum is at most $`\varepsilon^2/M`$; we may take $`\varepsilon_M`$ strictly decreasing to $`0`$. Let $`T(\varepsilon)=\varepsilon^{-M}`$ for $`\varepsilon_{M+1}<\varepsilon\le\varepsilon_M`$. $`\square`$

---

## 9. Proof of Theorem 2 by compactness

**9A. Set-up.** Use Sections 2–4 with $`R=1`$, $`p=3`$; $`C`$ depends only on $`\lambda,C_0`$. Let $`\|u(0)\|\le\varepsilon`$, $`\varepsilon`$ small, $`v=u^\Gamma/\varepsilon`$, $`y(t)=\Phi_1^-(v(t))`$. As before $`\|y(t)\|<3`$, (7.2) holds, and $`y`$ solves the system of $`h_0+h_2+\varepsilon^4Z_3+ℛ_1`$, $`\|X_{ℛ_1}\|\le C\varepsilon^6`$, $`Z_3=\sum_{(n,m)\in\mathrm{Res}}z_{n,m}y^{(n,m)}`$, $`|z_{n,m}|\le C`$, where $`\mathrm{Res}=\{(n,m)\in𝒵_3:\Omega(n,m)=0\}`$. By (2.7), (2.6) and Lemma 3.1(a), along $`y`$
```math
\frac d{dt}J_l=\varepsilon^4\!\!\sum_{(n,m)\in\mathrm{Res}}\!\!i\,k_l(n,m)z_{n,m}y^{(n,m)}+\{J_l,ℛ_1\},\qquad\sum_l\langle l\rangle^2|\{J_l,ℛ_1\}|\le C\varepsilon^6,\qquad\sum_l\langle l\rangle^2\Big|\frac d{dt}J_l\Big|\le C\varepsilon^4. \qquad(9.1)
```

**9B. High modes.** *For every integer $`N\ge1`$, along $`y`$: $`\ \sum_{|l|>N}\langle l\rangle^2|\frac d{dt}J_l|\le C\varepsilon^4(N^{-1/4}+\varepsilon^2)`$.*

*Proof.* Let $`(n,m)\in\mathrm{Res}`$ with $`k_l(n,m)\ne0`$ for some $`|l|>N`$, and let $`\mu_1\ge\dots\ge\mu_6`$ be the decreasing rearrangement of $`|n_1|,|n_2|,|n_3|,|m_1|,|m_2|,|m_3|`$. We claim $`\mu_3\ge\sqrt N/2`$. Suppose $`\mu_3<\sqrt N/2`$. We have $`\mu_1\ge|l|>N`$; by symmetry let $`\mu_1=|n_1|`$. If $`\mu_2`$ were also the modulus of some $`n_i`$, $`i\neq1`$, then $`m_1^2+m_2^2+m_3^2\le3\mu_3^2<N<n_1^2`$, contradicting $`\Omega=0`$. So, say, $`\mu_2=|m_1|`$, and the other four entries have modulus $`\le\mu_3`$. If $`n_1=m_1`$, then $`k(n,m)=e_{n_2}+e_{n_3}-e_{m_2}-e_{m_3}`$ vanishes at all $`|l|>N`$: contradiction. If $`m_1=-n_1`$, then $`2N<2|n_1|=|m_2+m_3-n_2-n_3|\le4\mu_3<2\sqrt N`$: contradiction. If $`|m_1|\ne|n_1|`$, then $`N<|n_1|+|m_1|\le|n_1^2-m_1^2|=|m_2^2+m_3^2-n_2^2-n_3^2|\le2\mu_3^2<N/2`$: contradiction.

By momentum conservation $`\mu_1\le5\mu_2`$, so $`\langle\mu_1\rangle\le5\langle\mu_2\rangle`$ and $`\sum_l\langle l\rangle^2|k_l|\le6\langle\mu_1\rangle^2\le30\langle\mu_1\rangle\langle\mu_2\rangle`$. Hence the contribution of $`Z_3`$ is at most $`C\varepsilon^4`$ times the sum of $`\langle\mu_1\rangle\langle\mu_2\rangle|y^{(n,m)}|`$ over the $`(n,m)\in𝒵_3`$ with $`\mu_3\ge\sqrt N/2`$. There are at most 120 choices of the positions of $`\mu_1,\mu_2,\mu_3`$ among the six entries. For each choice, fix the entries at the other four positions; the entries at the first two positions then satisfy one linear relation (their sum or their difference is given), and by Cauchy–Schwarz the sum over them of $`\langle\cdot\rangle|y_\cdot|\langle\cdot\rangle|y_\cdot|`$ is $`\le\|y\|^2`$. So each choice contributes at most $`\|y\|^2|y|_1^3\sum_{|c|\ge\sqrt N/2}|y_c|\le C\big(\sum_{|c|\ge\sqrt N/2}\langle c\rangle^{-2}\big)^{1/2}\le CN^{-1/4}`$. The contribution of $`ℛ_1`$ is $`\le C\varepsilon^6`$ by (9.1). $`\square`$

**9C. Compactness.** Suppose Theorem 2 is false for some $`F,S`$. Then there are $`c>0`$, $`\varepsilon_j\to0`$, data $`u^j(0)`$ with $`\|u^j(0)\|\le\varepsilon_j`$ and $`|t_j|\le S\varepsilon_j^{-4}`$ with $`\varepsilon_j^{-2}\sum\langle n\rangle^2|I_n(t_j)-I_n(0)|\ge4c`$. By Lemma 2.1 there are $`\Gamma_j`$ such that the truncated solutions satisfy this with $`3c`$. Let $`y^j`$ be the functions of 9A. By (7.2), for large $`j`$, $`\sum_l\langle l\rangle^2|J_l(y^j(t_j))-J_l(y^j(0))|\ge2c`$. By 9B the part $`|l|>N`$ of this sum is at most $`CS(N^{-1/4}+\varepsilon_j^2)`$; fix $`N`$ such that this is $`\le c`$ for large $`j`$. Then the part $`|l|\le N`$ is $`\ge c`$, and after passing to a subsequence there are a fixed index $`l_*`$ and $`c'>0`$ with
```math
|J_{l_*}(y^j(t_j))-J_{l_*}(y^j(0))|\ge c'\qquad\text{for all }j. \qquad(9.2)
```
Let $`𝒥^j(s)=J(y^j(s/\varepsilon_j^4))\in\ell^1(ℤ)`$, $`|s|\le S`$ (entries $`0`$ for $`|l|>\Gamma_j`$). By (9.1) these curves are Lipschitz in $`\ell^1`$ with a common constant $`C`$. They take values in $`\{x\in\ell^1:x_l\ge0,\ \sum\langle l\rangle^2x_l\le9\}`$, which is compact in $`\ell^1`$. By Arzelà–Ascoli a subsequence converges in $`\ell^1`$, uniformly on $`[-S,S]`$, to a Lipschitz curve $`𝒥`$, and we may assume $`\varepsilon_j^4t_j\to s_*`$. By (9.2) $`𝒥_{l_*}(s_*)\ne𝒥_{l_*}(0)`$. **We show that $`𝒥`$ is constant**, which is a contradiction.

*A set of full measure.* For an integer vector $`k`$ of finite support, $`k\cdot𝒥`$ is a Lipschitz function of $`s`$. At a non-isolated point of its zero set at which it is differentiable, its derivative vanishes; the isolated points of the zero set are countably many. As there are countably many $`k`$, for almost every $`s\in(-S,S)`$:
```math
\text{all }𝒥_l\text{ are differentiable at }s,\text{ and }(k\cdot𝒥)'(s)=0\text{ for every }k\text{ with }k\cdot𝒥(s)=0. \qquad(9.3)
```

*The derivative.* Fix such an $`s`$. For $`(n,m)\in\mathrm{Res}`$ let $`\eta^j_{n,m}(s')=(y^j)^{(n,m)}(s'/\varepsilon_j^4)`$, $`k=k(n,m)`$. By (2.7) $`\{y^{(n,m)},h_0\}=0`$ and $`\{y^{(n,m)},h_2\}=i\lambda\varepsilon^2(k\cdot J)y^{(n,m)}`$, and the derivative of $`y^{(n,m)}`$ in the direction $`\varepsilon^4X_{Z_3}+X_{ℛ_1}`$ is $`O(\varepsilon^4)`$, as $`|y_l|\le3`$. So
```math
\frac d{ds'}\eta^j_{n,m}=i\lambda\varepsilon_j^{-2}(k\cdot𝒥^j)\,\eta^j_{n,m}+g^j,\qquad|g^j|\le C,\quad|\eta^j_{n,m}|\le C. \qquad(9.4)
```
Suppose $`k\cdot𝒥(s)\ne0`$. There are $`h(k)>0`$, $`\kappa>0`$ such that for $`0<h\le h(k)`$ and large $`j`$ we have $`|k\cdot𝒥^j|\ge\kappa`$ on $`[s,s+h]`$. Dividing (9.4) by $`i\lambda\varepsilon_j^{-2}k\cdot𝒥^j`$ and integrating by parts ($`k\cdot𝒥^j`$ is Lipschitz with constant $`6C`$), we get
```math
\int_s^{s+h}\eta^j_{n,m}\,ds'=O(\varepsilon_j^2)\Big(\frac1\kappa+\frac h{\kappa^2}+\frac h\kappa\Big)\to0\qquad(j\to\infty). \qquad(9.5)
```
From (9.1), $`𝒥^j_l(s+h)-𝒥^j_l(s)=\sum_{(n,m)\in\mathrm{Res}}i\,k_l(n,m)\,z^j_{n,m}\int_s^{s+h}\eta^j_{n,m}ds'+O(\varepsilon_j^2h)`$. Here
```math
\Big|z^j_{n,m}\int_s^{s+h}\eta^j_{n,m}\Big|\le Ch\,b_{n,m},\qquad b_{n,m}:=\prod_{i=1}^3\langle n_i\rangle^{-1}\langle m_i\rangle^{-1},\qquad\sum_{(n,m)\in𝒵_3}b_{n,m}<\infty, \qquad(9.6)
```
because $`|y_l|\le3/\langle l\rangle`$, and the last sum is a 6-fold convolution at $`0`$ of the sequence $`\langle\cdot\rangle^{-1}\in\ell^{6/5}`$ (Young: $`6\cdot\frac56=5=6-1`$). Take $`h_i\downarrow0`$ and, by a diagonal procedure, a subsequence of $`j`$ along which $`z^j_{n,m}\int_s^{s+h_i}\eta^j_{n,m}\to\beta^i_{n,m}`$ for all $`(n,m)`$ and $`i`$. By dominated convergence $`𝒥_l(s+h_i)-𝒥_l(s)=\sum i\,k_l(n,m)\beta^i_{n,m}`$, with $`|\beta^i_{n,m}|\le Ch_ib_{n,m}`$, and by (9.5) $`\beta^i_{n,m}=0`$ if $`k(n,m)\cdot𝒥(s)\ne0`$ and $`h_i\le h(k(n,m))`$. Divide by $`h_i`$, pass to a subsequence with $`\beta^i_{n,m}/h_i\to\beta_{n,m}`$ for all $`(n,m)`$, and use dominated convergence again:
```math
𝒥_l'(s)=\sum_{\substack{(n,m)\in\mathrm{Res}\\k(n,m)\cdot𝒥(s)=0}}i\,k_l(n,m)\beta_{n,m}\quad\text{for all }l,\qquad\sum|\beta_{n,m}|<\infty. \qquad(9.7)
```

*Conclusion.* The numbers $`𝒥_l'(s)`$ are bounded in $`l`$. So we may multiply (9.7) by $`𝒥_l'(s)`$ and sum over $`l`$, and by (9.3)
```math
\sum_l|𝒥_l'(s)|^2=\sum_{\substack{(n,m)\in\mathrm{Res}\\k(n,m)\cdot𝒥(s)=0}}i\,\beta_{n,m}\,(k(n,m)\cdot𝒥)'(s)=0 .
```
So $`𝒥_l'=0`$ almost everywhere for every $`l`$, and the Lipschitz functions $`𝒥_l`$ are constant. $`\square`$

---

## 10. Re-centring: proof of Theorems 3 and 4

In this section Section 6 is used with $`M=5`$, that is $`E=11`$, $`r=33`$, $`K=32r`$, $`Q=22`$, $`B=36r`$; these are now absolute constants. $`C`$ and $`c_1`$ denote constants depending only on $`R,\lambda,C_0`$, and "$`\varepsilon`$ small" means $`\varepsilon\le\varepsilon_0(R,\lambda,C_0)`$. For $`x>0`$ let $`𝒯_x(v)=\sum_{|l|\ge x}\langle l\rangle^2|v_l|^2`$. As $`\sum_{|l|\ge x}\langle l\rangle^{-2}\le4/x`$,
```math
\sum_{|l|\ge x}|v_l|\le2x^{-1/2}\,𝒯_x(v)^{1/2}. \qquad(10.1)
```
Let $`N\ge1`$ be an integer. We call $`k\inℤ^{2\Gamma+1}`$ *high* if $`k_l\ne0`$ for some $`|l|>N`$, and *low* otherwise.

**10A. High monomials.** *Lemma 10.1.* Let $`3\le j\le r`$, $`(n,m)\in𝒵_j`$, $`\Omega(n,m)=0`$, $`k(n,m)`$ high, and let $`\mu_1\ge\dots\ge\mu_{2j}`$ be the decreasing rearrangement of the moduli of the $`2j`$ entries of $`(n,m)`$. Then $`\mu_2\ge N/(2r)`$ and $`\mu_3\ge\sqrt N/r`$. Consequently, for $`\|w\|\le4R`$,
```math
\sum|k(n,m)|_1\,|w^{(n,m)}|\le C\,N^{-5/4}\,𝒯_{N/2r}(w)\,𝒯_{\sqrt N/r}(w)^{1/2}, \qquad(10.2)
```
where the sum is over all these $`(n,m)`$ and all $`3\le j\le r`$.

*Proof.* We have $`\mu_1>N`$, and $`\mu_1\le(2j-1)\mu_2`$ by momentum conservation; so $`\mu_2\ge N/(2r)`$. Suppose $`\mu_3<\sqrt N/r`$, and by symmetry let $`\mu_1=|n_1|`$. If $`\mu_2`$ is the modulus of another $`n_i`$, then $`\sum_im_i^2\le j\mu_3^2<N<n_1^2`$, contradicting $`\Omega=0`$. So let $`\mu_2=|m_1|`$; all other entries have modulus $`\le\mu_3`$. If $`n_1=m_1`$, these two entries cancel in $`k(n,m)`$, and $`k(n,m)`$ is not high. If $`m_1=-n_1`$, momentum conservation gives $`2N<2|n_1|\le(2j-2)\mu_3<2\sqrt N`$, a contradiction. If $`|m_1|\ne|n_1|`$, then $`N<|n_1|+|m_1|\le|n_1^2-m_1^2|\le(j-1)\mu_3^2<N`$, a contradiction. For (10.2) fix $`j`$ and the positions of $`\mu_1,\mu_2,\mu_3`$, use $`|k(n,m)|_1\le2r`$, and sum over all values of the entries, dropping the conservation laws: by (10.1) and (2.1) the sum is at most $`C\big(\sum_{|l|\ge N/2r}|w_l|\big)^2\big(\sum_{|l|\ge\sqrt N/r}|w_l|\big)\|w\|^{2j-3}`$. $`\square`$

**10B. The main estimate.** *Proposition 10.2.* Let $`\varepsilon`$ be small, let $`N\ge1`$ be an integer with $`B^{2N+1}\le\varepsilon^{-1/8}`$, and let $`v(t)\in V_\Gamma`$ be a solution of the system of $`ℋ`$ with $`\|v(t)\|\le2R`$ for all $`t`$. Let $`t_0<t_1`$ and $`\alpha\ge\varepsilon^{1/2}`$ be such that
```math
N^{-5/4}\,𝒯_{N/2r}(v(t))\,𝒯_{\sqrt N/r}(v(t))^{1/2}\le\alpha\qquad\text{for }t_0\le t\le t_1. \qquad(10.3)
```
Then
```math
|J(v(t))-J(v(t_0))|_2\le C\big(\varepsilon^4\alpha\,(t-t_0)+\varepsilon^{1/8}\big)\qquad\text{for }t_0\le t\le t_1. \qquad(10.4)
```

*Proof. One step.* We first show that there are $`c_1\in(0,1]`$, depending only on $`R,\lambda,C_0`$, and $`\delta\in[\varepsilon^{1/4},\varepsilon^{1/8}]`$ (depending on $`v(t_0)`$) such that
```math
|J(v(t))-J(v(t_0))|_2\le4\delta\qquad\text{for all }t\in[t_0,t_1]\text{ with }t-t_0\le c_1\delta/(\varepsilon^4\alpha). \qquad(10.5)
```
All constants $`C`$ in this step are independent of $`c_1\in(0,1]`$; $`c_1`$ is chosen after them, and $`\varepsilon_0`$ after $`c_1`$. The system is autonomous, so let $`t_0=0`$. Let $`J^0=J(v(0))`$. Apply Lemma 5.1 in the space $`\mathrm{span}\{e_l:|l|\le\min(N,\Gamma)\}`$ to the restriction of $`J^0`$ to $`|l|\le N`$, with $`A=\{|l|\le N\}`$, hence $`W_0=\{0\}`$, and with $`\delta_0=\varepsilon^{1/4}`$. We get a subspace $`W`$ consisting of vectors supported in $`|l|\le N`$, and $`\delta`$ with $`\varepsilon^{1/4}\le\delta\le B^{2N+1}\varepsilon^{1/4}\le\varepsilon^{1/8}`$, such that $`|P_WJ^0|_2\le\delta`$ and $`|k\cdot J^0|\ge K\delta`$ for all low $`k\inℤ^{2\Gamma+1}\setminus W`$ with $`|k|_1\le2r`$. Let $`𝒦`$ be the set of the integer vectors $`k`$ that are either low and in $`W`$, or high with $`|k\cdot J^0|<K\delta`$. Then $`𝒦=-𝒦`$ and (6.2) holds, so Proposition 6.1 applies.

Define $`y,w,t_{\rm ex}`$ as in the proof of Proposition 7.1, but with $`\min(t_1,c_1\delta/(\varepsilon^4\alpha))`$ in place of $`\varepsilon^{-M}`$; this number is at most $`\varepsilon^{-5}`$. Then (7.2), (7.3), $`|L(w(t))-L(w(0))|\le C\varepsilon^6`$ and (7.5) hold for $`0\le t<t_{\rm ex}`$ with the same proofs, since these use only that $`Z`$ commutes with $`h_0`$ and $`L`$. By (2.7), $`\frac d{dt}J(w)=\Sigma_W+\Sigma_h+\Sigma_{ℛ}`$, where $`\Sigma_W`$ and $`\Sigma_h`$ are the sums of $`i\,k(n,m)z_{n,m}(J(w))w^{(n,m)}`$ over the monomials of $`Z`$ with $`k(n,m)\in W`$ and with high $`k(n,m)`$, respectively, and $`\Sigma_{ℛ}=(\{J_l,ℛ_2\}(w))_l`$. Let $`\Delta=J(w(t))-J(w(0))=\Delta_W+\Delta_h+\Delta_{ℛ}`$ be the corresponding decomposition of the integral over $`[0,t]`$. Then $`\Delta_W\in W`$, and $`|\Delta_{ℛ}|_1\le C\varepsilon^{E-5}=C\varepsilon^6`$ by (2.6).

By (7.2) and (7.3) $`𝒯_x(w)\le 𝒯_x(v)+C\varepsilon^{7/4}`$ for all $`x`$. So by (10.2), $`[Z]_{5\delta}\le C\varepsilon^4`$, (10.3) and $`\alpha\ge\varepsilon^{1/2}`$, the sum of the absolute values of the terms of $`\Sigma_h`$ satisfies
```math
\sum_{k(n,m)\text{ high}}|k(n,m)|_1|z_{n,m}(J(w))||w^{(n,m)}|\le C\varepsilon^4(\alpha+\varepsilon^{7/8})\le C\varepsilon^4\alpha,\qquad\text{hence }|\Delta_h|_1\le C\varepsilon^4\alpha t\le Cc_1\delta. \qquad(10.6)
```
If $`k=k(n,m)`$ is high and occurs in $`Z`$, then $`|k\cdot J(w(0))|\le|k\cdot J^0|+2r\,\delta/10\le2K\delta`$ by (7.3). So (10.6) also gives $`|J(w(0))\cdot\Delta_h|\le C\delta\,\varepsilon^4\alpha t\le Cc_1\delta^2`$. Since $`\Delta_W\in W`$,
```math
|J(w(0))\cdot\Delta|\le|P_WJ(w(0))|_2|\Delta_W|_2+Cc_1\delta^2+C\varepsilon^6\le\tfrac{11}{10}\delta\,(|\Delta|_2+Cc_1\delta+C\varepsilon^6)+Cc_1\delta^2+C\varepsilon^6 .
```
As $`|\Delta|_2^2=|J(w(t))|_2^2-|J(w(0))|_2^2-2J(w(0))\cdot\Delta`$, (7.5) yields $`|\Delta|_2^2\le\frac{11}5\delta|\Delta|_2+Cc_1\delta^2+C\varepsilon^2`$. If $`c_1`$ is chosen small enough (depending only on $`R,\lambda,C_0`$), then $`|\Delta|_2\le\frac{12}5\delta`$ for small $`\varepsilon`$. Now (10.5) follows as at the end of the proof of Proposition 7.1.

*Iteration.* Let $`t\in(t_0,t_1]`$. Apply (10.5) successively on the intervals $`[s_i,s_{i+1}]`$, $`s_0=t_0`$, $`s_{i+1}=s_i+c_1\delta_i/(\varepsilon^4\alpha)`$, where $`\delta_i`$ belongs to $`v(s_i)`$, as long as $`s_{i+1}\le t`$, and finally on the remaining interval, of length $`<c_1\delta_i/(\varepsilon^4\alpha)`$. As $`\delta_i\ge\varepsilon^{1/4}`$, there are finitely many steps. On a full interval the displacement is at most $`4\delta_i=4c_1^{-1}\varepsilon^4\alpha(s_{i+1}-s_i)`$, on the last one at most $`4\varepsilon^{1/8}`$. Summing up we get (10.4). $`\square`$

By time reversal, or by the same proof, the analogous statement holds for $`t\le t_0`$.

**10C. Proof of Theorem 3.** Let $`R=1`$, $`\|v(0)\|\le1`$, $`\|v(t)\|\le2`$, and let $`N`$ be the largest integer with $`B^{2N+1}\le\varepsilon^{-1/8}`$; then $`N\ge c\log(1/\varepsilon)`$ for small $`\varepsilon`$. As $`𝒯_x(v)\le\|v\|^2\le4`$, (10.3) holds for all times with $`\alpha=8N^{-5/4}\ge\varepsilon^{1/2}`$. So by (10.4) $`d:=J(v(t))-J(v(0))`$ satisfies
```math
|d|_2\le C\big(\varepsilon^4|t|N^{-5/4}+\varepsilon^{1/8}\big)\le C\,(1+\varepsilon^4|t|)\,\big(\log\tfrac1\varepsilon\big)^{-5/4}\qquad(t\inℝ). \qquad(10.7)
```
Let $`N_1\ge1`$ be an integer. Then $`\sum_{|l|\le N_1}|d_l|\le(2N_1+1)^{1/2}|d|_2`$ and $`\sum_{|l|>N_1}|d_l|\le N_1^{-2}(\|v(t)\|^2+\|v(0)\|^2)\le5N_1^{-2}`$; with $`N_1=\lceil(\log\frac1\varepsilon)^{1/2}\rceil`$ we get the first estimate of Theorem 3. For the second one, $`\sum_{|l|\le N_1}\langle l\rangle^2|d_l|\le CN_1^{5/2}|d|_2`$, and by 9B and (7.2), applied with the normal form $`\Phi_1`$ of Section 9 ($`p=3`$, $`R=1`$), $`\sum_{|l|>N_1}\langle l\rangle^2|d_l|\le C\varepsilon^4|t|(N_1^{-1/4}+\varepsilon^2)+C\varepsilon^2`$; take $`N_1=\lceil(\log\frac1\varepsilon)^{5/11}\rceil`$ and note $`\frac52\cdot\frac5{11}-\frac54=-\frac5{44}=-\frac14\cdot\frac5{11}`$. Multiply by $`\varepsilon^2`$ and let $`\Gamma\to\infty`$. $`\square`$

**10D. Proof of Theorem 4.** Now $`C`$ may also depend on $`a,K_0`$. Let $`R=\max(1,K_0(\sum\langle n\rangle^2e^{-2a|n|})^{1/2})`$, so $`\|v(0)\|\le R`$, $`\|v(t)\|\le2R`$. Let $`\vartheta=1/(20\log B)`$, $`N=\lfloor\vartheta\log(1/\varepsilon)\rfloor`$; then $`B^{2N+1}\le B\varepsilon^{-1/10}\le\varepsilon^{-1/8}`$ for small $`\varepsilon`$. For $`x\ge1`$ we have $`𝒯_x(v(0))\le Cx^2e^{-2ax}`$. Let $`\Xi(t)=\sup_{0\le t'\le t}|J(v(t'))-J(v(0))|_2`$. As in the proof of Theorem 1(b), conservation of $`ℋ`$ and $`L`$ and (2.9) give for $`x\ge1`$
```math
𝒯_x(v(t))\le 𝒯_x(v(0))+C\varepsilon^2+\sum_{|l|< x}\langle l\rangle^2|J_l(v(t))-J_l(v(0))|\le Cx^2e^{-2ax}+C\varepsilon^2+Cx^{5/2}\Xi(t). \qquad(10.8)
```
Let $`2c_2=\min(a\vartheta/r,\frac18)`$, $`c_3=a\sqrt\vartheta/(2r)`$, $`𝔰=\exp(c_3(\log\frac1\varepsilon)^{1/2})`$, and let $`t_*\le\varepsilon^{-4}𝔰`$ be the largest number with $`\Xi(t_*)\le\varepsilon^{c_2}`$; it exists and is positive, since $`\Xi`$ is continuous and $`\Xi(0)=0`$. By (10.8) with $`x=N/2r`$ and $`x=\sqrt N/r`$, which are $`\ge1`$ for small $`\varepsilon`$, we have for $`0\le t\le t_*`$ and small $`\varepsilon`$
```math
𝒯_{N/2r}(v(t))\le CN^{5/2}\big(\varepsilon^{a\vartheta/r}+\Xi(t_*)+\varepsilon^2\big),\qquad 𝒯_{\sqrt N/r}(v(t))^{1/2}\le CN e^{-a\sqrt N/r},
```
because powers of $`\varepsilon`$ are smaller than $`e^{-a\sqrt N/r}`$. So (10.3) holds on $`[0,t_*]`$ with $`\alpha=CN^{9/4}e^{-a\sqrt N/r}(\varepsilon^{a\vartheta/r}+\Xi(t_*)+\varepsilon^2)+\varepsilon^{1/2}`$ (a number that does not depend on $`t`$), and (10.4) gives
```math
\Xi(t_*)\le C\big(𝔰\alpha+\varepsilon^{1/8}\big)\le C\,𝔰\,N^{9/4}e^{-a\sqrt N/r}\big(\varepsilon^{a\vartheta/r}+\Xi(t_*)+\varepsilon^2\big)+C𝔰\varepsilon^{1/2}+C\varepsilon^{1/8}.
```
Since $`\sqrt N\ge(\vartheta\log\frac1\varepsilon)^{1/2}-1`$, $`𝔰 e^{-a\sqrt N/r}\le C\exp(-c_3(\log\frac1\varepsilon)^{1/2})`$, so the factor in front of the bracket is $`\le\frac12`$ for small $`\varepsilon`$, and $`𝔰\varepsilon^{1/2}\le\varepsilon^{1/4}`$. Hence $`\Xi(t_*)\le C\varepsilon^{2c_2}<\varepsilon^{c_2}`$ for small $`\varepsilon`$, and by continuity $`t_*=\varepsilon^{-4}𝔰`$. Negative times are treated in the same way. Finally, as in the proof of Theorem 1(b) with $`\{|l|\le N\}`$ in place of $`A`$,
```math
\sum_l\langle l\rangle^2|J_l(v(t))-J_l(v(0))|\le CN^{5/2}\Xi(t)+2𝒯_{N}(v(0))+C\varepsilon^2\le C\varepsilon^{c_2}\qquad(|t|\le\varepsilon^{-4}𝔰),
```
as $`𝒯_N(v(0))\le CN^2\varepsilon^{2a\vartheta}`$. Multiply by $`\varepsilon^2`$ and let $`\Gamma\to\infty`$; this is Theorem 4 with $`c=\min(c_2,c_3)`$. $`\square`$
